"""$1M turnover-liquidity check for every ETF discussed in the rebalance (register + blocked list).

Replicates wm_utils/rebal_day_utils/checks/liquidity/turnover_liquidity (US ETF variant:
liquidity_check_us_etfs.percentage_of_turnover) with the CollateAll pass rule:
    daily impact      = 100 * 1,000,000 / daily turnover
    liquid day        = impact < 25            (day traded > $4M)
    liq_perc_days_rpt = 100 * liquid days / days in window      pass >= 90
    liq_one_mil_perc  = 100 * 1,000,000 / mean daily turnover    pass <= 20   (mean > $5M)
    liq_max_rpt       = worst daily impact                       pass <= 50   (worst day > $2M)
Missing days count as not liquid (denominator = all dates in the window), as in production.

Data: production reads TR.TURNOVER from us_liquidity_check_raw_data, but the RDS host timed out on
30-Nov-2026 (VPN). Proxy used instead: Yahoo Finance daily consolidated volume x typical price
(high+low+close)/3. Window = last 66 US trading days, matching the '1 Cr' columns in the universe file,
so the mean turnover can be reconciled against its avg_liq_in_millions column.

Also reports the largest order size that would pass all three rules:
    min(20% of mean turnover, 50% of worst-day turnover, 25% of the turnover exceeded on 90% of days)

Outputs: ../data/turnover_liquidity_1m.csv, ../data/turnover_daily_66d.csv
"""
import datetime as dt
import pathlib
import sys
import time
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import requests

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from decisions import R, BLOCKED  # noqa: E402

OUT = HERE.parent / "data"
ROOT = HERE.parents[2]                      # .../US ETF
UNIVERSE = ROOT / "data" / "universe" / "US_ETF_Universe_2026-11-27.xlsx"
TRADE = 1_000_000
THRESH, DAYS_MIN, AVG_MAX, WORST_MAX = 25, 90, 20, 50
N_DAYS = 66
END = pd.Timestamp("2026-11-25")      # last full US session before the run (27-Nov was a shortened session, excluded)

tickers = list(dict.fromkeys([r["ticker"] for r in R] + [b[0] for b in BLOCKED]))

H = {"User-Agent": "Mozilla/5.0"}
frames = []
for t in tickers:
    for attempt in range(3):
        try:
            r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=6mo&interval=1d",
                             headers=H, timeout=20)
            j = r.json()["chart"]["result"][0]
            break
        except Exception as e:  # noqa: BLE001
            if attempt == 2:
                print("FAILED", t, e); j = None
            time.sleep(1.5)
    if j is None:
        continue
    q = j["indicators"]["quote"][0]
    d = pd.DataFrame({"date": [dt.datetime.utcfromtimestamp(x).date() for x in j["timestamp"]],
                      "high": q["high"], "low": q["low"], "close": q["close"], "volume": q["volume"]})
    d["date"] = pd.to_datetime(d["date"])
    d["ticker"] = t
    frames.append(d)
    time.sleep(0.3)

daily = pd.concat(frames)
daily = daily[daily.date <= END]
daily["turnover"] = daily.volume * (daily.high + daily.low + daily.close) / 3

# window = last 66 sessions on the US calendar (taken from the most-traded fund so no date is skipped)
cal = sorted(daily.loc[daily.ticker == "CIBR", "date"].unique())[-N_DAYS:]
daily = daily[daily.date.isin(cal)]
wide = daily.pivot(index="date", columns="ticker", values="turnover").reindex(cal)
wide.index.name = "date"
# zero-volume day: impact is infinite -> not liquid, worst day = inf (fails), exactly as production would
impact = 100 * TRADE / wide.replace(0, np.nan)
impact = impact.where(wide != 0, np.inf)

n = len(cal)
res = pd.DataFrame({
    "days_in_window": n,
    "days_with_data": wide.notna().sum(),
    "liquid_days": (impact < THRESH).sum(),
    "mean_turnover_usd_m": wide.mean() / 1e6,
    "median_turnover_usd_m": wide.median() / 1e6,
    "worst_day_turnover_usd_m": wide.min() / 1e6,
    "worst_day": wide.idxmin().dt.date.astype(str),
})
res["liq_perc_days_rpt"] = 100 * res.liquid_days / n
res["liq_one_mil_perc_rpt"] = 100 * TRADE / (res.mean_turnover_usd_m * 1e6)
res["liq_max_rpt"] = impact.max()
res["pass_days"] = res.liq_perc_days_rpt >= DAYS_MIN
res["pass_avg"] = res.liq_one_mil_perc_rpt <= AVG_MAX
res["pass_worst"] = res.liq_max_rpt <= WORST_MAX
res["passes_1m"] = res.pass_days & res.pass_avg & res.pass_worst
p10 = wide.quantile(0.10)           # turnover exceeded on ~90% of days
res["max_order_passing_usd_m"] = np.minimum.reduce([0.20 * wide.mean(), 0.50 * wide.min(), 0.25 * p10]) / 1e6
res["fails"] = res.apply(lambda x: ", ".join(k for k, ok in [("days", x.pass_days), ("avg", x.pass_avg),
                                                               ("worst", x.pass_worst)] if not ok), axis=1)

# reconcile with the universe file (same 66-day idea, ~1 Cr order)
uni = pd.read_excel(UNIVERSE, sheet_name="ETF Universe", header=1)
uni = uni.drop_duplicates("ticker").set_index("ticker")
res["universe_avg_liq_usd_m"] = uni.reindex(res.index)["avg_liq_in_millions"]
res["mean_vs_universe_pct"] = 100 * (res.mean_turnover_usd_m / res.universe_avg_liq_usd_m - 1)

res.index.name = "ticker"
res = res.reset_index().round(4)
res.to_csv(OUT / "turnover_liquidity_1m.csv", index=False)
wide.reset_index().to_csv(OUT / "turnover_daily_66d.csv", index=False)

pd.set_option("display.width", 250)
print(f"window {cal[0].date()} -> {cal[-1].date()}  ({n} sessions)")
print(res[["ticker", "mean_turnover_usd_m", "worst_day_turnover_usd_m", "worst_day", "liq_perc_days_rpt",
           "liq_one_mil_perc_rpt", "liq_max_rpt", "passes_1m", "fails", "max_order_passing_usd_m",
           "mean_vs_universe_pct", "days_with_data"]].sort_values("mean_turnover_usd_m").to_string(index=False))
