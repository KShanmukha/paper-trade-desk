import json
import time
from datetime import datetime, timezone, timedelta
import yfinance as yf
import ALL_SECTORS_List

BATCH_SIZE = 100
OUTPUT_FILE = "prices.json"


def get_unique_tickers():
    tickers = set()
    for name, value in vars(ALL_SECTORS_List).items():
        if name.startswith("weights_") and isinstance(value, dict):
            tickers.update(value.keys())
    return sorted(tickers)


def fetch_batch(tickers):
    return yf.download(
        tickers=tickers,
        period="1y",
        interval="1d",
        group_by="ticker",
        auto_adjust=True,
        threads=True,
        progress=False,
    )


def compute_metrics(df):
    close = df["Close"].dropna()
    if len(close) < 20:
        return None

    ltp = float(close.iloc[-1])
    prev = float(close.iloc[-2]) if len(close) > 1 else ltp
    chg_pct = ((ltp - prev) / prev * 100.0) if prev else 0.0

    ema20 = float(close.ewm(span=20, adjust=False).mean().iloc[-1])
    ema50 = float(close.ewm(span=50, adjust=False).mean().iloc[-1])
    ema100 = float(close.ewm(span=100, adjust=False).mean().iloc[-1])
    ema200 = float(close.ewm(span=200, adjust=False).mean().iloc[-1])

    emas = [ema20, ema50, ema100, ema200]
    coil_spread_pct = ((max(emas) - min(emas)) / ltp * 100.0) if ltp else 0.0

    return {
        "ltp": round(ltp, 2),
        "chg_pct": round(chg_pct, 2),
        "ema20": round(ema20, 2),
        "ema50": round(ema50, 2),
        "ema100": round(ema100, 2),
        "ema200": round(ema200, 2),
        "coil_spread_pct": round(coil_spread_pct, 2),
    }


def main():
    tickers = get_unique_tickers()
    results = {}

    for i in range(0, len(tickers), BATCH_SIZE):
        batch = tickers[i : i + BATCH_SIZE]
        try:
            data = fetch_batch(batch)
            for ticker in batch:
                try:
                    df = data[ticker] if len(batch) > 1 else data
                    metrics = compute_metrics(df)
                    if metrics:
                        results[ticker] = metrics
                except Exception:
                    continue
        except Exception as e:
            print(f"Batch error: {e}")
        time.sleep(2)

    ist = timezone(timedelta(hours=5, minutes=30))
    payload = {
        "updated_at": datetime.now(ist).strftime("%Y-%m-%d %H:%M IST"),
        "count": len(results),
        "stocks": results,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, separators=(",", ":"))

    print(f"Saved {len(results)} stocks to {OUTPUT_FILE}.")


if __name__ == "__main__":
    main()