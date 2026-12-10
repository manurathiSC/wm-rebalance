# Global Cleantech

| | |
|---|---|
| SCID | SCUSNM_0010 |
| Folder slug | `global_cleantech` |
| Theme-review id | none |
| Registry | [`portfolios.json`](../../portfolios.json) |

Q4-2026 rebalance (decided 01-Dec-2026): KROP replaced by MOO; sub-theme renamed "Sustainable agriculture & agribusiness". See `rebalance_2026Q4/`.

## Holdings snapshot (27-Nov-2026)

From [US_ETF_Universe_2026-11-27.xlsx](../../data/universe/US_ETF_Universe_2026-11-27.xlsx), "Windmill holdings" tab. Weights are as of the file date, not live.

| ETF | Name | Weight |
|---|---|---|
| EVX | VanEck Environmental Services ETF | 21.8% |
| PHO | Invesco Water Resources ETF | 19.3% |
| KROP | Global X AgTech & Food Innovation ETF | 18.8% |
| FAN | First Trust Global Wind Energy ETF | 12.9% |
| LIT | Global X Lithium & Battery Tech ETF | 8.2% |
| TAN | Invesco Solar ETF | 6.7% |
| HYDR | Global X Hydrogen ETF | 6.2% |
| QCLN | First Trust NASDAQ® Clean Edge® Green Energy Index Fund | 6.0% |

## What goes in this folder

- `profile.md`: what the smallcase is about, sub-themes, why each ETF is held.
- `description.pdf`: the current client-facing description.
- `rebalance_<YYYY>Q<n>/`: one folder per rebalance (rationale, constituent upload CSV, and `data/`, `scripts/`, `report/` for work done only for this smallcase).
- `new_entrants/<YYYY-MM-DD>/`: runs of `tools/new_entrants/screen_new_entrants.py` (`hits.csv`, `run_info.json`, `decisions.csv`, `report.md`).
