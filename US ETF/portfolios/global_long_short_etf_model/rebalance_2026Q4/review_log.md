# Global Long-Short ETF Model (SCUSMX_0002): rebalance review log, Q4-2026

**Status: in progress, no decision yet.** First quarterly review since launch (04-Nov-2026, 20% in each of five ETFs). Work so far, 04-Dec-2026: holdings check against the research file, drifted weights, a new-ETF screen of the 27-Nov universe, and fractional checks.

| Segment | ETF | Start weight | Drifted weight (03-Dec) | Fractional / tradable (Redash, 03-Dec) |
|---|---|---|---|---|
| Discretionary Long-Short | ORR | 20.00% | 20.63% | Yes / Yes |
| Market Neutral | MKTN | 20.00% | 19.87% | Yes / Yes |
| Market Neutral | FLSP | 20.00% | 20.46% | Yes / Yes |
| Systematic Long-Short | FTLS | 20.00% | 19.60% | Yes / Yes |
| Systematic Long-Short | CLSE | 20.00% | 19.44% | Yes / Yes |

---

## 1. Holdings against the research file

All five holdings are members of the wm-research theme review `systematic_long_short_equity` (theme_review_20261001).

- **ORR, MKTN, FLSP, CLSE** are the theme review's four picks.
- **FTLS** was the theme review's alternate to CLSE, not a pick. The two correlate 0.70, and FTLS tracks the market more closely (0.79 with QUS against 0.61 for CLSE). The live basket holds both in the Systematic Long-Short segment at 40% combined.
- **FLSP** sits under Market Neutral in the smallcase. The theme review gave it its own subsection (Multi-Asset Style Premia) because much of its risk is in bond, commodity and currency trades.

## 2. Drifted weights (04-Nov → 03-Dec-2026)

Buy-and-hold from launch: drifted weight = start weight × (price 03-Dec ÷ price 04-Nov), rescaled to 100%. EODHD close prices.

| ETF | Price 04-Nov | Price 03-Dec | Return |
|---|---|---|---|
| ORR | 38.66 | 39.25 | +1.53% |
| FLSP | 29.11 | 29.32 | +0.72% |
| MKTN | 28.88 | 28.25 | −2.18% |
| FTLS | 76.24 | 73.54 | −3.54% |
| CLSE | 32.53 | 31.12 | −4.33% |

- By segment: Discretionary 20.63%, Market Neutral 40.34%, Systematic 39.04%. The largest single drift is 0.63 points (ORR).
- **Check:** the index rebuilt from these weights tracks the live index (`SCUSMX_0002_index.csv`) within 0.004 points every day. It ends at 98.438 against the live 98.436, −1.56% since launch. Close and adjusted prices give the same result: no distributions in the window.

## 3. New ETFs in the 27-Nov universe

The theme review screened the old universe of 5,210 ETFs. `US_ETF_Universe_2026-11-27.xlsx` has 6,244, of which **1,034 are new** (304 leveraged or inverse, left out).

- The screen (names, objectives, shelves; search rebuilt from the theme review's `screen_note`) found **57 hits**.
- **1 was already decided:** NTRL is the old MARB, screened out by the theme review as merger arbitrage.
- **56 are open.** Most are clearly out of scope: structured buffer funds (Corgi), VIX notes, options-hedged S&P 500 funds, bitcoin funds.
- **Possible long/short funds to decide:**

| ETF | What it is | First traded (EODHD) | Note |
|---|---|---|---|
| DIVA | Long/short hedged dividend index, longs about twice the shorts | 23-Nov-2026 | $1.85M a day; TT AUM $3.9M vs market cap $606M (AUM stale) |
| WSLS | WisdomTree Efficient Long/Short US SmallCap | 08-Oct-2026 | Near-zero trading; the theme review screened the similar WTLS as too small |
| JLVP | JPMorgan US Large Cap Value Plus (holds shorts) | 31-Jul-2026 | $29M, near-zero trading |
| HXE | Equity fund filed as market neutral | 21-Aug-2026 | $33M; objective too generic, needs the issuer page |
| DFND | Siren long/short dividend fund | 2016 | Last EODHD price 29-Dec-2025 and inactive in Redash: probably closed |

**Still to do:** decide every open hit (`decisions.csv` + `report.md` in the run folder, via the `etf-new-entrants` skill).

## 4. Fractional checks

**Team rule** (`wm-research/common/etf/fractional_eligibility.py`: price > $10, latest volume > 25k, 30-day average volume > 25k, AUM > $50M):
- Only **VXX** and **DGP** of the 57 pass, and both are out of scope (a VIX futures note and a 2x gold note).
- **DIVA** is the closest long/short fund. It fails 30-day average volume (about 8 sessions of history) and AUM, and the AUM figure looks stale.
- Every other plausible long/short fund fails three or four criteria.

**Switched on today** (Redash DS 45 `universe` collection `flags`, updated 03-Dec):
- Only DGP is fractional among the 57.
- NTRL can be traded but not in fractions.
- DIVA, JLVP, HXE and WSLS have no tradable flag (not set up for trading).

**Correction to the research file:** Redash shows all five live holdings as fractional and tradable. The October broker export (`etfData_20261013.csv`) used by the theme review said only CLSE was. The theme review's fractional-only recommendation (CLSE alone) rested on that stale flag.

## Open items

1. Decide the 56 open new-ETF hits; DIVA, HXE, JLVP and WSLS first.
2. Recheck DIVA after it has a full 30 days of trading and a correct AUM.
3. Decide whether FTLS stays beside CLSE or is replaced, given the theme review picked CLSE alone.
4. Decide the weights: rebalance to 20% each or leave the drift (at most 0.63 points).
5. Screen fix proposed (not yet made): exclude leveraged notes filed outside the Leveraged / Inverse shelf (DGP got through as "Alternatives / Other").

---

## Files

| What | Where |
|---|---|
| Drift script | [scripts/long_short_drift.py](scripts/long_short_drift.py) |
| Live index (to 03-Dec) | [data/SCUSMX_0002_index.csv](data/SCUSMX_0002_index.csv) |
| Drifted weights | [data/SCUSMX_0002_drifted_weights_2026-12-03.csv](data/SCUSMX_0002_drifted_weights_2026-12-03.csv) |
| Rebuilt vs live index | [data/SCUSMX_0002_index_check.csv](data/SCUSMX_0002_index_check.csv) |
| New-ETF screen hits | [../new_entrants/2026-12-04/hits.csv](../new_entrants/2026-12-04/hits.csv) |
| Fractional rule + Redash flags | [../new_entrants/2026-12-04/fractional_eligibility.csv](../new_entrants/2026-12-04/fractional_eligibility.csv) |
| Screen and fractional tools | [../../../tools/new_entrants/](../../../tools/new_entrants/) |
| Research file | `wm-research/US_ETF/selection_engine/category_selection/artifacts/runs/theme_review_20261001/themes/systematic_long_short_equity.json` |
