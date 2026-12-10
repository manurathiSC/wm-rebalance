"""Drifted weights for SCUSMX_0002 (Long-Short ETF basket).

Method: buy-and-hold from the launch date (index = 100 on 2026-11-04).
    drifted_w_i(t) = w0_i * P_i(t)/P_i(t0) / sum_j w0_j * P_j(t)/P_j(t0)
Validation: the implied basket index 100 * sum_i w0_i * P_i(t)/P_i(t0) is
compared against the live smallcase index, for both close and adjusted_close.
"""
import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path.home() / "Repos" / "wm-research"))
from common.data_sources.eodhd import fetch_prices  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CACHE = DATA / "eodhd_prices"

WEIGHTS = {  # starting weights from the smallcase constituent screen
    "ORR": ("Discretionary Long-Short", 0.20),
    "MKTN": ("Market Neutral", 0.20),
    "FLSP": ("Market Neutral", 0.20),
    "FTLS": ("Systematic Long-Short", 0.20),
    "CLSE": ("Systematic Long-Short", 0.20),
}

idx = pd.read_csv(DATA / "SCUSMX_0002_index.csv")
idx["date"] = pd.to_datetime(idx["_id.date"], format="%Y/%m/%d")
idx = idx.set_index("date")["index"].sort_index()
t0, t1 = idx.index[0], idx.index[-1]

w0 = pd.Series({k: v[1] for k, v in WEIGHTS.items()})
results = {}
for col in ["close", "adjusted_close"]:
    px = pd.DataFrame({t: fetch_prices(t, cache_dir=str(CACHE), column=col,
                                       force=(col == "close"))
                       for t in WEIGHTS}).sort_index()
    px = px.loc[t0:t1]
    rel = px / px.loc[t0]
    implied = 100 * (rel * w0).sum(axis=1)
    cmp = pd.DataFrame({"live": idx, "implied": implied}).dropna()
    err = (cmp["implied"] - cmp["live"])
    results[col] = (px, rel, implied, cmp, err)
    print(f"[{col}] implied vs live index: max |diff| {err.abs().max():.3f} pts, "
          f"end {cmp['implied'].iloc[-1]:.3f} vs {cmp['live'].iloc[-1]:.3f}")

best = min(results, key=lambda c: results[c][4].abs().max())
px, rel, implied, cmp, err = results[best]
print(f"\nUsing {best} prices (closest to live index)\n")

growth = rel.loc[t1]
drift = w0 * growth / (w0 * growth).sum()
out = pd.DataFrame({
    "segment": [WEIGHTS[t][0] for t in w0.index],
    "start_weight_pct": w0 * 100,
    f"px_{t0.date()}": px.loc[t0],
    f"px_{t1.date()}": px.loc[t1],
    "return_pct": (growth - 1) * 100,
    "drifted_weight_pct": drift * 100,
    "drift_pp": (drift - w0) * 100,
})
out.index.name = "ticker"
seg = out.groupby("segment")[["start_weight_pct", "drifted_weight_pct", "drift_pp"]].sum()

pd.set_option("display.width", 160)
print(out.round(3).to_string())
print("\nBy segment:")
print(seg.round(3).to_string())
print(f"\nBasket return {t0.date()} -> {t1.date()}: {implied.loc[t1] - 100:.3f}% "
      f"(live index {idx.loc[t1] - 100:.3f}%)")

out.round(4).to_csv(DATA / f"SCUSMX_0002_drifted_weights_{t1.date()}.csv")
cmp.assign(diff=err).round(4).to_csv(DATA / "SCUSMX_0002_index_check.csv")
