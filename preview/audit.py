"""Read only check: recompute every stored weekday return and compare it."""
import sys
import pandas as pd
sys.path.insert(0, ".")
from portfolio import calc_portfolio_return as c

perf = pd.read_csv(c.OUTPUT_PATH)
tickers = ["SPY"] + sorted(x[2:] for x in perf.columns if x.startswith("r_"))
closes = {t: c.fetch_closes(t, "2026-04-01", pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m-%d")) for t in tickers}
closes["SPY"] = c.drop_open_session(closes["SPY"])
pd.DataFrame(closes).to_csv("preview/closes.csv", index_label="date")
rows = []
for _, r in perf.iterrows():
    for t in tickers:
        old = r["benchmark_return_pct"] if t == "SPY" else r[f"r_{t}"]
        if pd.isna(old) or c.is_weekend(r["date"]):
            continue
        new = c.return_for_date(closes[t], r["date"], closes["SPY"].index)
        if new is None or abs(new - old) > 0.02:
            rows.append({"date": r["date"], "ticker": t, "stored": old, "recomputed": new, "weight": None if t == "SPY" else r[f"w_{t}"]})
pd.DataFrame(rows, columns=["date", "ticker", "stored", "recomputed", "weight"]).to_csv("preview/stored_vs_recomputed.csv", index=False)
print("preview saved,", len(rows), "differences")
