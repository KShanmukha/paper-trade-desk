import json
import math
import random
import time
from datetime import datetime, timezone, timedelta

import numpy as np
import pandas as pd
import yfinance as yf
import ALL_SECTORS_List

# =============================================================================
# Configuration
# =============================================================================
BATCH_SIZE = 50
BATCH_DELAY_S = 2.0
FETCH_PERIOD = "3y"                  # ~750 daily bars so EMA 200 + 250-bar sigmoid converge accurately
BARS_COUNT = 350                     # Bars saved per stock for frontend charts
OUTPUT_FILE = "prices.json"
EXCLUDE_BSE_TICKERS = True           # Skip .BO tickers so universe stays pure NSE (.NS)

# Core Qualification Rules (ALL 3 must pass for `qualified = True`)
FILTER_ONLY_QUALIFIED = True         # True = `stocks` contains ONLY qualified setups; False = keep all with flags
COIL_4EMA_MAX_PCT = 5.0              # Tight 4-EMA braid (EMA 20/50/100/200) max spread <= 5.0%
COIL_3EMA_MAX_PCT = 3.2              # Staircase fallback: upper 3-EMA (20/50/100) <= 3.2% near rising EMA 200
COIL_3EMA_MAX_GAP_E200_PCT = 12.0    # Max distance from upper 3-EMA braid to EMA 200 for staircase coil
MIN_PRICE_VS_EMA200_RATIO = 0.97     # Price must hold within 3% of or above EMA 200 (no breakdown below EMA 200)

# Positive EMA 200 Sigmoidal Curve Parameters (Daily)
SIGMOID_W = 250                      # Primary lookback window on EMA 200 (falls back to 180 if shorter)
SIGMOID_M = 40                       # Rolling OLS log-slope segment length
SIGMOID_R_PRE_MIN = 0.10             # Minimum prior log-rise (~10.5%+) on EMA 200 before plateau
SIGMOID_S_PEAK_MIN = 0.0005          # Minimum steepest middle-leg daily log-slope
SIGMOID_RATIO_MAX = 0.55             # Recent slope / peak slope <= 0.55 (flattening upper plateau)
SIGMOID_S_RECENT_MIN = -0.0003       # Floor so EMA 200 is not rolling over sharply
SIGMOID_DD_MAX = 0.03                # EMA 200 must stay within 3% of its window high

# 200-Bar Lookback Gain Requirement
LOOKBACK_BARS_200 = 200              # Compare latest Close against Close 200 trading bars back
MIN_GAIN_200_BARS_PCT = 10.0         # Must be at least +10.0% higher than 200 bars ago

# Optional pretty names for sectors from ALL_SECTORS_List.py
SECTOR_LABELS = {
    "weights_ems_electronics": "EMS - Electronics",
    "weights_pharma_api_crams": "Pharma - API & CRAMS",
    "weights_pharma_smallcap": "Pharma - Small Cap",
    "weights_it_large_cap": "IT - Large Cap",
    "weights_it_mid_cap": "IT - Mid Cap",
    "weights_it_small_cap": "IT - Small Cap",
    "weights_it_ites": "IT / ITeS",
    "weights_it_product_platform": "IT - Product & Platform",
    "weights_nbfc_non_deposit": "NBFC - Non Deposit",
    "weights_nbfc_deposit_taking": "NBFC - Deposit Taking",
    "weights_bfsi_diversified": "BFSI - Diversified",
    "weights_ev_battery": "EV & Battery",
    "weights_fmcg_personal_care": "FMCG - Personal Care",
    "weights_fmcg": "FMCG",
    "weights_qsr": "QSR",
    "weights_auto_oem": "Auto OEM",
    "weights_auto_ancillary": "Auto Ancillary",
    "weights_ems_waste_recycling": "Waste & Recycling",
    "weights_dyes_pigments": "Dyes & Pigments",
    "weights_wires_cables": "Wires & Cables",
    "weights_paper_board": "Paper & Board",
    "weights_media_entertainment": "Media & Entertainment",
    "weights_public_bank": "Public Banks",
    "weights_capital_markets": "Capital Markets",
    "weights_psu": "PSU",
    "weights_defence": "Defence",
}


def format_sector_name(var_name: str) -> str:
    if var_name in SECTOR_LABELS:
        return SECTOR_LABELS[var_name]
    return var_name.replace("weights_", "").replace("_", " ").title()


def get_ticker_sector_map():
    """Map every unique ticker in ALL_SECTORS_List.py to its highest-weight sector."""
    ticker_sector = {}
    ticker_weight = {}

    for name, value in vars(ALL_SECTORS_List).items():
        if name.startswith("weights_") and isinstance(value, dict):
            sec_label = format_sector_name(name)
            for ticker, weight in value.items():
                if EXCLUDE_BSE_TICKERS and str(ticker).upper().endswith(".BO"):
                    continue
                if ticker not in ticker_weight or weight > ticker_weight[ticker]:
                    ticker_weight[ticker] = weight
                    ticker_sector[ticker] = sec_label

    return ticker_sector


def fetch_batch(tickers, max_retries=3):
    """Download 3 years of daily OHLC data with automatic HTTP 429 rate-limit backoff."""
    last_err = None
    for attempt in range(1, max_retries + 1):
        try:
            data = yf.download(
                tickers=tickers,
                period=FETCH_PERIOD,
                interval="1d",
                group_by="ticker",
                auto_adjust=True,
                threads=True,
                progress=False,
            )
            if data is not None and not data.empty:
                return data
            last_err = None
        except Exception as e:
            last_err = e
            err_s = f"{type(e).__name__}: {e}".lower()
            is_rl = ("429" in err_s) or ("rate limit" in err_s) or ("too many requests" in err_s)
            if is_rl and attempt < max_retries:
                cool = 45.0 * attempt + random.uniform(2.0, 8.0)
                print(f"  [Rate-Limit Guard] Cooling down {cool:.0f}s before retry {attempt + 1}/{max_retries}...")
                time.sleep(cool)
                continue
        if attempt < max_retries:
            time.sleep(BATCH_DELAY_S * attempt * 2 + random.uniform(0.3, 1.0))
    if last_err is not None:
        raise last_err
    return None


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


# =============================================================================
# Core Quantitative Logic: EMA Coiling + Sigmoidal EMA 200 + 200-Bar >= +10%
# =============================================================================
def ols_slopes(log_vals: np.ndarray, m: int) -> np.ndarray:
    """Fast vectorized rolling OLS slope over window m."""
    out = np.full(len(log_vals), np.nan)
    if len(log_vals) >= m:
        x = np.arange(m, dtype=float) - (m - 1) / 2.0
        w = x / np.dot(x, x)
        out[m - 1 :] = np.correlate(log_vals, w, mode="valid")
    return out


def eval_ema200_sigmoid(ema200_arr: np.ndarray) -> dict:
    """
    Detect a positive sigmoidal S-curve on daily EMA 200:
      prior rise -> steep middle leg -> flattening upper plateau (not rolling over).
    """
    out = {"sigmoid_pass": False, "sigmoid_score": 0.0}
    fin = ema200_arr[np.isfinite(ema200_arr) & (ema200_arr > 0)]
    if len(fin) < 120:
        return out

    # Prefer full 250-bar window; gracefully adapt if stock has 180-249 valid EMA200 bars
    if len(fin) >= SIGMOID_W:
        W, m = SIGMOID_W, SIGMOID_M
    elif len(fin) >= 180:
        W, m = 180, 32
    else:
        W, m = len(fin), max(20, len(fin) // 6)

    L = np.log(fin[-W:])
    sl = ols_slopes(L, m)[m - 1 :]
    if len(sl) == 0 or not np.all(np.isfinite(sl)):
        return out

    i_peak = int(np.argmax(sl))
    s_recent = float(sl[-1])
    s_peak = float(sl[i_peak])
    i_min = int(np.argmin(L[:-m]))
    R_pre = float(L[-m - 1] - L[i_min])
    ratio = s_recent / s_peak if s_peak > 1e-12 else np.nan
    dd = float(L.max() - L[-1])
    peak_age = int(len(sl) - 1 - i_peak)

    neg_scale = max(abs(SIGMOID_S_RECENT_MIN) * 2.0, 1e-5)
    s_rpre = float(np.clip(R_pre / max(SIGMOID_R_PRE_MIN * 2.2, 0.05), 0.0, 1.0))
    s_spk = float(np.clip(s_peak / max(SIGMOID_S_PEAK_MIN * 2.5, 1e-4), 0.0, 1.0))
    s_flat = (
        float(np.clip(1.0 - max(0.0, ratio - 0.10) / 0.65, 0.0, 1.0))
        if np.isfinite(ratio)
        else 0.0
    )
    s_noroll = 1.0 if s_recent >= 0 else float(np.clip(1.0 + s_recent / neg_scale, 0.0, 1.0))
    s_dd = float(np.clip(1.0 - dd / 0.05, 0.0, 1.0))

    score = 100.0 * (0.25 * s_rpre + 0.20 * s_spk + 0.25 * s_flat + 0.15 * s_noroll + 0.15 * s_dd)
    if s_recent < SIGMOID_S_RECENT_MIN:
        score = min(score, 35.0)

    passed = bool(
        R_pre >= SIGMOID_R_PRE_MIN
        and s_peak >= SIGMOID_S_PEAK_MIN
        and np.isfinite(ratio)
        and ratio <= SIGMOID_RATIO_MAX
        and s_recent >= SIGMOID_S_RECENT_MIN
        and dd <= SIGMOID_DD_MAX
        and peak_age >= max(8, m // 3)
    )
    out["sigmoid_pass"] = passed
    out["sigmoid_score"] = round(score, 1)
    return out


def compute_stock_payload(df, sector_name):
    """
    Compute LTP, EMAs, RS raw score, and the 3 core setup checks:
      1. EMA Coiling (tight 4-EMA braid <= 5.0% OR staircase 3-EMA braid <= 3.2% near EMA 200)
      2. Positive Sigmoidal EMA 200 curve
      3. Latest Close >= +10.0% higher compared to 200 trading bars back
    Returns: (payload, rs_raw, ltp_snapshot)
    """
    required = ["Open", "High", "Low", "Close"]
    if not all(col in df.columns for col in required):
        return None, None, None

    df = df[required].dropna()
    if len(df) < 30:
        return None, None, None

    close = df["Close"].astype(float)
    df["ema20"] = close.ewm(span=20, adjust=False).mean()
    df["ema50"] = close.ewm(span=50, adjust=False).mean()
    df["ema100"] = close.ewm(span=100, adjust=False).mean()
    df["ema200"] = close.ewm(span=200, adjust=False).mean()

    latest = df.iloc[-1]
    prev_close = float(df["Close"].iloc[-2]) if len(df) > 1 else float(latest["Close"])
    ltp = float(latest["Close"])
    if ltp <= 0:
        return None, None, None

    chg_pct = ((ltp - prev_close) / prev_close * 100.0) if prev_close > 0 else 0.0

    ema20 = float(latest["ema20"])
    ema50 = float(latest["ema50"])
    ema100 = float(latest["ema100"])
    ema200 = float(latest["ema200"])

    # Lightweight snapshot so open Supabase positions always have live LTP & EMA100 trailing SL
    ltp_snapshot = {
        "sector": sector_name,
        "ltp": round(ltp, 2),
        "chg_pct": round(chg_pct, 2),
        "ema100": round(ema100, 2),
        "ema200": round(ema200, 2),
    }

    # --- 1. EMA Coiling Check (4-EMA braid OR staircase 3-EMA pinch above EMA 200) ---
    emas4 = [ema20, ema50, ema100, ema200]
    emas3 = [ema20, ema50, ema100]
    min4, max4 = min(emas4), max(emas4)
    min3, max3 = min(emas3), max(emas3)

    # Max pairwise EMA spread % (exact MarketAlpha definition)
    coil_spread_pct = ((max4 / min4) - 1.0) * 100.0 if min4 > 0 else 999.0
    coil_3ema_pct = ((max3 / min3) - 1.0) * 100.0 if min3 > 0 else 999.0
    gap_to_e200_pct = ((min3 / ema200) - 1.0) * 100.0 if ema200 > 0 else 999.0

    price_above_e200 = ema200 > 0 and (ltp >= ema200 * MIN_PRICE_VS_EMA200_RATIO)
    full_4ema_coil = coil_spread_pct <= COIL_4EMA_MAX_PCT
    staircase_3ema_coil = (
        coil_3ema_pct <= COIL_3EMA_MAX_PCT
        and -2.0 <= gap_to_e200_pct <= COIL_3EMA_MAX_GAP_E200_PCT
    )
    ema_coil_pass = bool(len(df) >= 205 and price_above_e200 and (full_4ema_coil or staircase_3ema_coil))

    # --- 2. Sigmoidal EMA 200 Check ---
    # Use min_periods=200 EMA200 series for true warmup-free sigmoid geometry
    ema200_strict = close.ewm(span=200, adjust=False, min_periods=200).mean().to_numpy(dtype=float)
    sig = eval_ema200_sigmoid(ema200_strict)
    sigmoid_pass = sig["sigmoid_pass"]
    sigmoid_score = sig["sigmoid_score"]

    # --- 3. At Least +10% Higher Compared to 200 Bars Back ---
    if len(df) > LOOKBACK_BARS_200:
        p_200 = float(df["Close"].iloc[-(LOOKBACK_BARS_200 + 1)])
        ret_200_pct = ((ltp - p_200) / p_200 * 100.0) if p_200 > 0 else None
    else:
        ret_200_pct = None
    gain_200_pass = bool(ret_200_pct is not None and ret_200_pct >= MIN_GAIN_200_BARS_PCT)

    # Master Qualification Flag (ALL 3 criteria must be True)
    qualified = bool(ema_coil_pass and sigmoid_pass and gain_200_pass)

    # 6-month (126-day) weighted return for universe-wide RS percentile ranking
    idx_6m = max(0, len(df) - 126)
    idx_3m = max(0, len(df) - 63)
    p_6m = float(df["Close"].iloc[idx_6m])
    p_3m = float(df["Close"].iloc[idx_3m])
    ret_6m = ((ltp - p_6m) / p_6m) if p_6m > 0 else 0.0
    ret_3m = ((ltp - p_3m) / p_3m) if p_3m > 0 else 0.0
    rs_raw = 0.6 * ret_3m + 0.4 * ret_6m

    # Skip building heavy 350-bar chart payload if filtering and stock did not qualify
    if FILTER_ONLY_QUALIFIED and not qualified:
        return None, rs_raw, ltp_snapshot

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
        return None, rs_raw, ltp_snapshot

    payload = {
        "sector": sector_name,
        "ltp": round(ltp, 2),
        "chg_pct": round(chg_pct, 2),
        "ema20": round(ema20, 2),
        "ema50": round(ema50, 2),
        "ema100": round(ema100, 2),
        "ema200": round(ema200, 2),
        "coil_spread_pct": round(coil_spread_pct, 2),
        "coil_3ema_pct": round(coil_3ema_pct, 2),
        "ema_coil_pass": ema_coil_pass,
        "sigmoid_score": sigmoid_score,
        "sigmoid_pass": sigmoid_pass,
        "ret_200_pct": round(ret_200_pct, 2) if ret_200_pct is not None else None,
        "gain_200_pass": gain_200_pass,
        "qualified": qualified,
        "rs": 50,  # filled after universe-wide ranking
        "bars": bars,
    }
    return payload, rs_raw, ltp_snapshot


def main():
    ticker_sector_map = get_ticker_sector_map()
    tickers = sorted(ticker_sector_map.keys())
    print(f"Found {len(tickers)} unique NSE tickers across sectors.")

    results = {}
    rs_scores = {}
    all_ltp = {}

    n_batches = (len(tickers) - 1) // BATCH_SIZE + 1 if tickers else 0
    for i in range(0, len(tickers), BATCH_SIZE):
        batch = tickers[i : i + BATCH_SIZE]
        print(f"Fetching batch {i // BATCH_SIZE + 1}/{n_batches} ({len(batch)} tickers)...")
        try:
            data = fetch_batch(batch)
            for ticker in batch:
                try:
                    df = extract_ticker_df(data, ticker)
                    if df is None:
                        continue
                    item, rs_raw, snap = compute_stock_payload(df, ticker_sector_map[ticker])
                    if snap is not None:
                        all_ltp[ticker] = snap
                    if rs_raw is not None:
                        rs_scores[ticker] = rs_raw
                    if item is not None:
                        results[ticker] = item
                except Exception:
                    continue
        except Exception as e:
            print(f"Batch error: {e}")

        if i + BATCH_SIZE < len(tickers):
            time.sleep(BATCH_DELAY_S + random.uniform(-0.3, 0.5))

    # Compute true market-wide 1–99 RS percentiles across ALL scanned tickers before output
    if rs_scores:
        sorted_tickers = sorted(rs_scores.keys(), key=lambda t: rs_scores[t])
        total = len(sorted_tickers)
        for rank, ticker in enumerate(sorted_tickers):
            pct = max(1, min(99, int(round(((rank + 1) / total) * 98)) + 1))
            if ticker in results:
                results[ticker]["rs"] = pct

    qualified_tickers = sorted(
        [t for t, v in results.items() if v.get("qualified")],
        key=lambda t: (-results[t]["rs"], results[t]["coil_spread_pct"]),
    )

    ist = timezone(timedelta(hours=5, minutes=30))
    output = {
        "updated_at": datetime.now(ist).strftime("%Y-%m-%d %H:%M IST"),
        "scanned_count": len(all_ltp),
        "qualified_count": len(qualified_tickers),
        "count": len(results),
        "filter_rules": {
            "ema_coil_4ema_max_pct": COIL_4EMA_MAX_PCT,
            "ema_coil_3ema_max_pct": COIL_3EMA_MAX_PCT,
            "sigmoid_ema200": True,
            "min_gain_200_bars_pct": MIN_GAIN_200_BARS_PCT,
            "filter_only_qualified": FILTER_ONLY_QUALIFIED,
        },
        "qualified_tickers": qualified_tickers,
        "stocks": results,
        "all_ltp": all_ltp,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, separators=(",", ":"))

    print(
        f"Scanned {len(all_ltp)} tickers -> {len(qualified_tickers)} qualified "
        f"(EMA Coil + Sigmoidal EMA200 + >=+{MIN_GAIN_200_BARS_PCT:.0f}% vs 200 bars back). "
        f"Saved {len(results)} stocks to {OUTPUT_FILE}."
    )


if __name__ == "__main__":
    main()
