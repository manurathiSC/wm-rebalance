# Global Long-Short ETF Model

| | |
|---|---|
| SCID | SCUSMX_0002 |
| Folder slug | `global_long_short_etf_model` |
| Theme-review id | `systematic_long_short_equity` (wm-research theme_review_20261001/themes) |
| Registry | [`portfolios.json`](../../portfolios.json) |

Launched 2026-11-04 at 20% each. Research origin: wm-research theme review theme `systematic_long_short_equity` (that file picked CLSE/ORR/MKTN/FLSP with FTLS as alternate).

**Launch:** [launch_2026-11-04/README.md](launch_2026-11-04/README.md) has the upload file and copies of the research behind it.

**Current review:** [rebalance_2026Q4/review_log.md](rebalance_2026Q4/review_log.md) (in progress, started 04-Dec-2026).

## Holdings snapshot (27-Nov-2026)

From [US_ETF_Universe_2026-11-27.xlsx](../../data/universe/US_ETF_Universe_2026-11-27.xlsx), "Windmill holdings" tab. Weights are as of the file date, not live.

| ETF | Name | Weight |
|---|---|---|
| MKTN | Federated Hermes MDT Market Neutral ETF | 20.0% |
| ORR | Militia Long/Short Equity ETF | 20.0% |
| CLSE | Trust For Professional Managers - Convergence Long/Short Equity ETF | 20.0% |
| FLSP | Franklin Liberty Systematic Style Premia ETF | 20.0% |
| FTLS | First Trust Long/Short Equity ETF | 20.0% |

## What goes in this folder

- `profile.md`: what the smallcase is about, sub-themes, why each ETF is held. **Not written yet.**
- `description.pdf`: the current client-facing description. **Not found yet** (not on the Drive or in the repos as of 04-Dec-2026).
- `icon.png`: smallcase icon (from the Drive).
- `launch_2026-11-04/`: the launch upload (`cons_1126.csv`) and `research/`, copies of the wm-research theme files the launch rested on. The wm-research originals stay the working copy.
- `rebalance_<YYYY>Q<n>/`: one folder per rebalance (rationale, constituent upload CSV, and `data/`, `scripts/`, `report/` for work done only for this smallcase).
- `new_entrants/<YYYY-MM-DD>/`: runs of `tools/new_entrants/screen_new_entrants.py` (`hits.csv`, `run_info.json`, `decisions.csv`, `report.md`).
