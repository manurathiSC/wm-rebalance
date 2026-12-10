"""Fractional-order eligibility for every ETF discussed in the rebalance (register + blocked list), using the team's
official check: wm-research/common/etf/fractional_eligibility.py via common/etf/metrics.fetch_metrics
(TT Global Markets viewtrade_universe + universe via Redash DS 45, latest volume from yfinance; VPN needed).

Rule (Oct-2026): LTP > $10, latest volume > 25,000, 30d avg volume > 25,000, AUM > $50M.

Latest volume is taken as the 25-Nov-2026 session (Yahoo volume); the verdict used downstream is eligible_on_25nov.
The raw metrics.py verdict (eligible_official) is kept in the CSV for audit only and is not shown in any output.
The universe file's tt_fraction flag is shown alongside.

Output: ../data/fractional_eligibility.csv
"""
import contextlib
import io
import pathlib
import sys
import warnings
warnings.filterwarnings("ignore")
import pandas as pd
import requests

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(pathlib.Path.home() / "Repos" / "wm-research"))
from decisions import R, BLOCKED  # noqa: E402
from common.etf.metrics import fetch_metrics  # noqa: E402
from common.etf.fractional_eligibility import check_fractional, MIN_LATEST_VOL  # noqa: E402

OUT = HERE.parent / "data"
ROOT = HERE.parents[2]                      # .../US ETF
UNIVERSE = ROOT / "data" / "universe" / "US_ETF_Universe_2026-11-27.xlsx"
FULL_SESSION = "2026-11-25"
tickers = list(dict.fromkeys([r["ticker"] for r in R] + [b[0] for b in BLOCKED]))


def yahoo_volume(t, day):
    j = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1mo&interval=1d",
                     headers={"User-Agent": "Mozilla/5.0"}, timeout=20).json()["chart"]["result"][0]
    s = pd.Series(j["indicators"]["quote"][0]["volume"],
                  index=pd.to_datetime(j["timestamp"], unit="s").normalize().strftime("%Y-%m-%d"))
    return s.get(day)


uni = pd.read_excel(UNIVERSE, sheet_name="ETF Universe", header=1)
uni = uni.drop_duplicates("ticker").set_index("ticker")

rows = []
for t in tickers:
    with contextlib.redirect_stdout(io.StringIO()):
        m = fetch_metrics(t)
    if m is None:
        rows.append({"ticker": t, "error": "not in viewtrade_universe"}); continue
    v25 = yahoo_volume(t, FULL_SESSION)
    alt = check_fractional(m["last_price"], v25, m["avg_volume_30d"], m["aum_m"])
    rows.append({
        "ticker": t, "last_price": m["last_price"], "latest_volume": m["volume"],
        "volume_25nov": v25, "avg_volume_30d": m["avg_volume_30d"], "median_volume_30d": m["median_volume_30d"],
        "aum_m": m["aum_m"],
        "eligible_official": m["fractional_eligible"], "fail_reasons_official": ", ".join(m["fail_reasons"]),
        "eligible_on_25nov": alt["eligible"], "fail_reasons_25nov": ", ".join(alt["fail_reasons"]),
        "tt_fraction_universe": bool(uni.at[t, "tt_fraction"]) if t in uni.index else None,
    })
    print(f"{t:6} official={m['fractional_eligible']!s:5} {', '.join(m['fail_reasons']):28} "
          f"25-Nov={alt['eligible']!s:5} tt_fraction={rows[-1]['tt_fraction_universe']}", flush=True)

df = pd.DataFrame(rows)
df.to_csv(OUT / "fractional_eligibility.csv", index=False)
print("wrote", OUT / "fractional_eligibility.csv")
