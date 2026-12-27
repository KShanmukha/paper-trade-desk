import json
import math
import time
from datetime import datetime, timezone, timedelta
import pandas as pd
import yfinance as yf
import ALL_SECTORS_List

BATCH_SIZE = 80
BARS_COUNT = 350
OUTPUT_FILE = "prices.json"

# Optional pretty names for sectors from ALL_SECTORS_List.py
SECTOR_LABELS = {
    "weights_ems_electronics": "EMS - Electronics",
    "weights_pharma_api_crams": "Pharma - API & CRAMS",
    "weights_pharma_smallcap": "Pharma - Small Cap",
    "weights_it_large_cap": "IT - Large Cap",
    "weights_it_small_cap": "IT - Small Cap",
    "weights_it_product_platform": "IT - Product & Platform",
    "weights_nbfc_non_deposit": "NBFC - Non Deposit",
    "weights_nbfc_deposit_taking": "NBFC - Deposit Taking",
    "weights_bfsi_diversified": "BFSI - Diversified",
    "weights_ev_battery": "EV & Battery",
    "weights_fmcg_personal_care": "FMCG - Personal Care",
    "weights_fmcg": "FMCG",
    "weights_qsr": "QSR",
    "weights_auto_oem": "Auto OEM",
    "weights_ems_waste_recycling": "Waste & Recycling",
    "weights_dyes_pigments": "Dyes & Pigments",
    "weights_wires_cables": "Wires & Cables",
    "weights_paper_board": "Paper & Board",
    "weights_media_entertainment": "Media & Entertainment",
}


def format_sector_name(var_name: str) -> str:
    if var_name in SECTOR_LABELS:
        return SECTOR_LABELS[var_name]
    clean = var_name.replace("weights_", "").replace("_", " ").title()
    return clean


def get_ticker_sector_map():
    """Map every unique ticker in ALL_SECTORS_List.py to its highest-weight sector."""
    ticker_sector = {}
    ticker_weight = {}

    for name, value in vars(ALL_SECTORS_List).items():
        if name.startswith("weights_") and isinstance(value, dict):
            sec_label = format_sector_name(name)
            for ticker, weight in value.items():
                if ticker not in ticker_weight or weight > ticker_weight[ticker]:
                    ticker_weight[ticker] = weight
                    ticker_sector[ticker] = sec_label

    return ticker_sector


def fetch_batch(tickers):
    """Download 2 years of daily OHLC data so EMA 200 converges accurately."""
    return yf.download(
        tickers=tickers,
        period="2y",
        interval="1d",
        group_by="ticker",
        auto_adjust=True,
        threads=True,
        progress=False,
    )


def extract_ticker_df(data, ticker):
    """Safely extract a single ticker's OHLC DataFrame from yfinance output."""
    if data is None or data.empty:
        return None
    if isinstance(data.columns, pd.MultiIndex):
        if ticker in data.columns.get_level_values(0):
            return data[ticker].copy()
        return None
    return data.copy()


def safe_round(val):
    if val is None or pd.isna(val) or math.isinf(float(val)):
        return None
    return round(float(val), 2)


def compute_stock_payload(df, sector_name):
    """Compute LTP, daily change, accurate EMAs, coil spread, and 60-day OHLC+EMA bars."""
    required = ["Open", "High", "Low", "Close"]
    if not all(col in df.columns for col in required):
        return None, None

    df = df[required].dropna()
    if len(df) < 30:
        return None, None

    close = df["Close"].astype(float)
    df["ema20"] = close.ewm(span=20, adjust=False).mean()
    df["ema50"] = close.ewm(span=50, adjust=False).mean()
    df["ema100"] = close.ewm(span=100, adjust=False).mean()
    df["ema200"] = close.ewm(span=200, adjust=False).mean()

    latest = df.iloc[-1]
    prev_close = float(df["Close"].iloc[-2]) if len(df) > 1 else float(latest["Close"])
    ltp = float(latest["Close"])
    if ltp <= 0:
        return None, None

    chg_pct = ((ltp - prev_close) / prev_close * 100.0) if prev_close > 0 else 0.0

    ema20 = float(latest["ema20"])
    ema50 = float(latest["ema50"])
    ema100 = float(latest["ema100"])
    ema200 = float(latest["ema200"])

    # Tightness of EMA 20, 50, 100, 200 coil as % of LTP
    emas = [ema20, ema50, ema100, ema200]
    coil_spread_pct = (max(emas) - min(emas)) / ltp * 100.0

    # 6-month (126-day) weighted return for RS percentile ranking
    idx_6m = max(0, len(df) - 126)
    idx_3m = max(0, len(df) - 63)
    p_6m = float(df["Close"].iloc[idx_6m])
    p_3m = float(df["Close"].iloc[idx_3m])
    ret_6m = ((ltp - p_6m) / p_6m) if p_6m > 0 else 0.0
    ret_3m = ((ltp - p_3m) / p_3m) if p_3m > 0 else 0.0
    rs_raw = 0.6 * ret_3m + 0.4 * ret_6m

    # Last 60 trading days of OHLC + EMA values for the chart
    tail = df.tail(BARS_COUNT)
    bars = []
    for dt, row in tail.iterrows():
        date_str = dt.strftime("%Y-%m-%d") if hasattr(dt, "strftime") else str(dt)[:10]
        vals = [
            safe_round(row["Open"]),
            safe_round(row["High"]),
            safe_round(row["Low"]),
            safe_round(row["Close"]),
            safe_round(row["ema20"]),
            safe_round(row["ema50"]),
            safe_round(row["ema100"]),
            safe_round(row["ema200"]),
        ]
        if None not in vals:
            bars.append([date_str] + vals)

    if not bars:
        return None, None

    payload = {
        "sector": sector_name,
        "ltp": round(ltp, 2),
        "chg_pct": round(chg_pct, 2),
        "ema20": round(ema20, 2),
        "ema50": round(ema50, 2),
        "ema100": round(ema100, 2),
        "ema200": round(ema200, 2),
        "coil_spread_pct": round(coil_spread_pct, 2),
        "rs": 50,  # filled after universe ranking
        "bars": bars,
    }
    return payload, rs_raw


def main():
    ticker_sector_map = get_ticker_sector_map()
    tickers = sorted(ticker_sector_map.keys())
    print(f"Found {len(tickers)} unique tickers across sectors.")

    results = {}
    rs_scores = {}

    for i in range(0, len(tickers), BATCH_SIZE):
        batch = tickers[i : i + BATCH_SIZE]
        print(f"Fetching batch {i // BATCH_SIZE + 1}/{(len(tickers) - 1) // BATCH_SIZE + 1} ({len(batch)} tickers)...")
        try:
            data = fetch_batch(batch)
            for ticker in batch:
                try:
                    df = extract_ticker_df(data, ticker)
                    if df is None:
                        continue
                    item, rs_raw = compute_stock_payload(df, ticker_sector_map[ticker])
                    if item is not None:
                        results[ticker] = item
                        rs_scores[ticker] = rs_raw
                except Exception:
                    continue
        except Exception as e:
            print(f"Batch error: {e}")

        time.sleep(2)  # Stay friendly with Yahoo Finance rate limits

    # Convert raw momentum scores into 1–99 Relative Strength (RS) percentiles
    if rs_scores:
        sorted_tickers = sorted(rs_scores.keys(), key=lambda t: rs_scores[t])
        total = len(sorted_tickers)
        for rank, ticker in enumerate(sorted_tickers):
            pct = int(round(((rank + 1) / total) * 98)) + 1
            results[ticker]["rs"] = max(1, min(99, pct))

    ist = timezone(timedelta(hours=5, minutes=30))
    output = {
        "updated_at": datetime.now(ist).strftime("%Y-%m-%d %H:%M IST"),
        "count": len(results),
        "stocks": results,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, separators=(",", ":"))

    print(f"Saved {len(results)} stocks with 60-day OHLC + EMA bars to {OUTPUT_FILE}.")


if __name__ == "__main__":
    main()
