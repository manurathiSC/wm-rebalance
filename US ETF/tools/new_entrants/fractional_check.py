"""Fractional-order eligibility for every ticker in a new-entrants run (hits.csv).

Uses the team's official check: wm-research/common/etf/metrics.fetch_metrics
(TT Global Markets viewtrade_universe + universe via Redash DS 45, latest volume from yfinance; VPN needed)
and common/etf/fractional_eligibility.check_fractional.
Rule (Oct-2026): LTP > $10, latest volume > 25,000, 30d avg volume > 25,000, AUM > $50M.

Shown next to it: tt_fraction / tt_tradable from the universe file, the broker flag from the latest
etfData_*.csv (both are what is switched on today, not the rule), and market cap / AUM from the same TT
record (far from 1 = the TT AUM is stale or wrong, e.g. a fund that just converted from a mutual fund).

Usage:
  python fractional_check.py <run_folder>            # reads <run_folder>/hits.csv
  python fractional_check.py <run_folder> --tickers A,B
Output: <run_folder>/fractional_eligibility.csv
"""
import argparse
import contextlib
import io
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path.home() / "Repos" / "wm-research"))
from common.etf.metrics import fetch_metrics  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("run_folder")
ap.add_argument("--tickers")
a = ap.parse_args()
run = Path(a.run_folder)
hits = pd.read_csv(run / "hits.csv", encoding="utf-8-sig")
tickers = [t.strip().upper() for t in a.tickers.split(",")] if a.tickers else hits.ticker.tolist()
meta = hits.set_index("ticker")

rows = []
for t in tickers:
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            m = fetch_metrics(t)
    except Exception as e:  # noqa: BLE001
        m, err = None, f"fetch error: {e}"
    else:
        err = "not in viewtrade_universe" if m is None else ""
    h = meta.loc[t] if t in meta.index else {}
    base = {"ticker": t, "name": h.get("name"), "tt_fraction_universe": h.get("tt_fraction"),
            "tt_tradable_universe": h.get("tt_tradable"), "broker_fractional": h.get("broker_fractional"),
            "broker_tradable": h.get("broker_tradable")}
    if m is None:
        rows.append({**base, "eligible": None, "fail_reasons": err})
        print(f"{t:6} {err}", flush=True)
        continue
    c = m["checks"]
    rows.append({**base, "last_price": m["last_price"], "latest_volume": m["volume"],
                 "avg_volume_30d": m["avg_volume_30d"], "median_volume_30d": m["median_volume_30d"],
                 "aum_m": m["aum_m"], "market_cap_m": m["market_cap_m"], "mcap_over_aum": m["mcap_over_aum"],
                 "pass_ltp": c["ltp"]["pass"], "pass_latest_vol": c["latest_vol"]["pass"],
                 "pass_avg_vol_30d": c["avg_vol_30d"]["pass"], "pass_aum": c["aum_m"]["pass"],
                 "eligible": m["fractional_eligible"], "fail_reasons": ", ".join(m["fail_reasons"]),
                 "vol_note": m.get("vol_note")})
    print(f"{t:6} eligible={m['fractional_eligible']!s:5} {', '.join(m['fail_reasons'])}", flush=True)

# Live switches: TT Global Markets `universe` collection (Redash DS 45), refreshed daily. This is the source
# of truth for what is enabled today; the etfData_*.csv broker export and the universe xlsx tt_fraction lag it.
from common.data_sources.redash import query as redash_query  # noqa: E402
flags = pd.DataFrame(redash_query({"collection": "universe", "query": {"ticker": {"$in": tickers}},
                                   "fields": {"ticker": 1, "type": 1, "exchange": 1, "flags": 1, "updatedAt": 1, "_id": 0}},
                                  ds_id=45))
flags = flags.rename(columns={"flags.fractionOrderAllowed": "redash_fractional", "flags.tradable": "redash_tradable",
                              "flags.active": "redash_active", "flags.buyAllowed": "redash_buy",
                              "flags.sellAllowed": "redash_sell", "updatedAt": "redash_updated"})
res = pd.DataFrame(rows).merge(flags.drop_duplicates("ticker"), on="ticker", how="left")
out = run / "fractional_eligibility.csv"
res.to_csv(out, index=False, encoding="utf-8-sig")
print("wrote", out)
