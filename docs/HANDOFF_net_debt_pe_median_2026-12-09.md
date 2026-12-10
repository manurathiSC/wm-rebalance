# Handoff: fix net debt and `pe_median` across the rebalance pipeline

> **DONE 2026-12-09 (afternoon), all of A1-A5, B1-B10, C1-C3, D2-D7.**
> - **New command:** `rebal.py db-freeze` (lib/rebal/dbfreeze.py) writes `cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.csv` (3,067 rows). `inputs.yaml` gains `db_rebal_date`.
> - **Acceptance:** all six match within ±1 cr: POWERGRID 131,937, NTPC 243,120, IRB 17,281, GMRAIRPORT 35,737, LT 37,411, CGPOWER −3,101. UltraTech: 55.5x and 1.30.
> - **Opt-in:** only Infra `cement` prints `pe_on_5y_avg_eps` (proposed; manager to confirm). It prints for ULTRACEMCO and for GRASIM, which is reviewed under cement.
> - **Packs:** no pack says "5y median"; every company pack's net debt is dated; the 7 trusts are blank with a reason; banks/NBFCs show "n/m" (none in tier B this cycle).
> - **`stock_master.csv`:** 0 changed cells in the existing columns; the 21 rows with no DB row are all trusts.
> - **Not in the handoff:**
>   - The Drive workbook was modified on 9-Dec 12:24 and its sheets are renamed (`data_dump`, `non_model_values`). `workbook` now refuses a changed file, and `workbook --from-frozen` rebuilt `stock_master.csv` from the 8-Dec freeze.
>   - Ten more evidence files quoted the old field and were reworded: ANANTRAJ, BBOX, CGPOWER, CUMMINSIND, ENRIN, KRN, NTPC, POWERGRID, SIEMENS, TDPOWERSYS.
>   - v2 data files: `learn/2026Q4/data/*_2026-12-09_v2.csv` (v1 kept).

- **Date:** 2026-12-09.
- **For:** the agent that built the Dec-26 cycle (stages 0-5: workbook freeze, `stock_master.csv`, packs) and the learning files.
- **Status:** facts below were checked read-only against the cockpit DB and the frozen workbook on 2026-12-09. Nothing in the pipeline has been changed yet. Only two things were changed:
  - the shared learning guide moved to `learn/LEARN_valuation_by_business_type.md`;
  - its section 14 now describes both fields correctly.
- **Approved by the manager:**
  - net debt must come from DB `rebal_data_bank`;
  - `pe_median` is the GICS industry-group median P/E, not the stock's own history.

**Rules that still apply:**
- DB read-only via `lib/rebal/sources.py`, and never print credentials.
- Never edit `.xlsm`.
- Freeze every pull with its date.
- Every number carries a source and a date.
- Valuation is context, never a mark.
- Keep `CLAUDE.md` and `AGENTS.md` in sync where both exist.

---

## 1. What is wrong, in one paragraph each

**Net debt.** `net_debt_latest_cr_derived` is not a vendor field. Our code builds it at `lib/rebal/workbook.py:120-121`, and `config/common_fields.yaml:40` records the same formula: `(AE+Stdebt+Ltdebt_fi0 − cash_and_st_investments_fi0) / 1e7`.
- `AE+Stdebt+Ltdebt_fi0` is **not total debt**. It is a current-liabilities item: it is always below `total_current_liabilities_fi0`, and is probably accrued expenses + short-term debt + the current part of long-term debt.
- It misses long-term borrowings. On 278 of 1,108 workbook stocks the error is more than 10% of market cap.
- Utilities, roads, airports and IPPs are worst hit. IRB, GMR Airports and NHPC show "net cash" when they carry large net debt.
- Every Dec-26 pack prints it as "Net debt (latest)".

**`pe_median`.** It is the median P/E of the stock's **GICS industry group**: 25 groups, exactly one value per group. It is not the stock's own history.
- `packs.py:143` prints it as "(5y median …)", so every pack tells the stock-card agent the wrong thing.
- Example: CG Power "P/E 93.5 (5y median 26.0)" reads as 3.6x its own history. In fact it is 3.6x the median of all Capital Goods: defence, building products, machinery, EPC, electrical.
- `pe_median_dist` = `pe / pe_median − 1`, so it carries the same meaning.

---

## 2. Verified facts (use these; re-check only if the DB date changes)

### 2.1 `rebal_data_bank` (cockpit Postgres)
- **No `net_debt` column and no P/E column.** There are 196 columns.
- **Only 12 `rebal_date` snapshots**, from 2026-08-28 to 2026-12-04 (3,067 rows on 4-Dec). It cannot give a multi-year P/E history on its own.
- **Debt and cash fields** (values in rupees; divide by 1e7 for Rs cr):

| Field | Date field | Date on 4-Dec-26 | What it is |
|---|---|---|---|
| `total_debt_outstanding_2026` | `total_debt_outstanding_date_2026` | 2026-03-31 | **Total borrowings at FY26 year-end.** Equals `total_outstanding_debt_value`. `debt_to_equity_2026` = this ÷ `total_equity_2026` (POWERGRID 148,071 / 100,494 = 1.473, matches). |
| `total_debt_outstanding_2021..2025` | `..._date_<Y>` | FY-ends | Same series, earlier years (gives a 5-year net-debt trend). |
| `cash_and_st_investments_fi0` | `..._fi0_date` | 2026-09-30 (most names) | Latest cash. |
| `cash_and_st_investments_fi-1` | `..._fi-1_date` | varies; **empty for 2,617 of 3,067 rows** | Previous interim period. |
| `cash_and_st_investments_fi-2` | `..._fi-2_date` | 2026-03-31 for 2,348 rows | Usually the FY26 year-end cash. |
| `AE+Stdebt+Ltdebt_fi0` (= `ae_st_debt_lt_debt_value`) | `..._fi0_date` | 2026-09-30 | Current-liabilities item. **Do not use as debt.** |
| `total_current_liabilities_fi0` | `..._fi0_date` | 2026-09-30 | For reference only. |

- **There is no total debt after 31-Mar-26 in the DB.** A Sep-26 net debt has to come from the company's half-year balance sheet (PPT or screener.in gap-fill), not the DB.

### 2.2 Correct net debt: the rule
```
net_debt_fy_cr  = (total_debt_outstanding_2026 − cash_same_date) / 1e7
cash_same_date  = the first of cash_and_st_investments_fi0 / fi-1 / fi-2 whose *_date == total_debt_outstanding_date_2026
net_debt_fy_date = total_debt_outstanding_date_2026            (31-Mar-26 for Dec-26)
if no cash field has that date: net_debt_fy_cr = blank, flag "no same-date cash"; do NOT fall back to fi0 silently
financials (gics_industry_group_name in Banks, Financial Services, Insurance): net_debt = "n/m"
```
Also carry these alongside it:
- `gross_debt_fy_cr`;
- `cash_latest_cr` and `cash_latest_date` (the fi0 figure);
- `net_debt_trend` from the 2021-2026 series, with each year's cash taken at the matching date where available.

### 2.3 Acceptance numbers (from the 4-Dec-26 DB rows; ±1 cr rounding)

| Ticker | Old pack value | Total debt 31-Mar-26 | Cash 31-Mar-26 (fi-2) | **New net debt 31-Mar-26** |
|---|---|---|---|---|
| POWERGRID | 10,793 | 148,071 | 16,133 | **131,938** |
| NTPC | 28,235 | 271,005 | 27,885 | **243,120** |
| IRB | −313 | 19,996 | 2,714 | **17,282** |
| GMRAIRPORT | −4,814 | 43,283 | 7,545 | **35,738** |
| LT | −38,188 | 125,497 | 88,086 | **37,411** (includes L&T Finance; value the parts) |
| CGPOWER | −3,190 | 119 | 3,220 | **−3,101** |

### 2.4 `pe_median` = GICS industry-group median (verified)
- I joined all 1,190 workbook rows with a `pe_median` to `rebal_data_bank.gics_industry_group_name` (4-Dec-26). Every group has exactly one value, with no exceptions.
- `pe_median_dist` = `pe / pe_median − 1` (CG Power 93.49 / 26.01 − 1 = 2.594, matches).
- The upstream table is probably `negative_list_raw_data` (it has `pe`, `pe_median`, `pe_median_dist`). It timed out on every query on 9-Dec, so what period the median covers is **not confirmed**. It is not today's median of the workbook rows: Capital Goods today is 32.6 against 26.0.

| GICS industry group | `pe_median` | | GICS industry group | `pe_median` |
|---|---|---|---|---|
| Automobiles & Components | 28.18 | | Household & Personal Products | 35.35 |
| Banks | 9.58 | | Insurance | 34.10 |
| Capital Goods | 26.01 | | Materials | 19.67 |
| Commercial & Professional Services | 20.58 | | Media & Entertainment | 17.43 |
| Consumer Discretionary Distribution & Retail | 18.60 | | Pharma, Biotech & Life Sciences | 33.69 |
| Consumer Durables & Apparel | 22.41 | | Real Estate Mgmt & Development | 23.63 |
| Consumer Services | 29.67 | | Semiconductors & Equipment | 14.50 |
| Consumer Staples Distribution & Retail | 34.96 | | Software & Services | 20.37 |
| Energy | 18.64 | | Technology Hardware & Equipment | 44.04 |
| Financial Services | 16.81 | | Telecommunication Services | 21.06 |
| Food, Beverage & Tobacco | 18.59 | | Transportation | 21.06 |
| Health Care Equipment & Services | 51.59 | | Utilities | 18.34 |
| (no group) | 18.19 | | | |

### 2.5 The stock's own historical P/E: what the DB can and cannot give

> **Decided by the manager on 2026-12-09: route (a) only.**
> - Build no own-history P/E series or band.
> - Compute `pe_on_5y_avg_eps` and `ltm_vs_5y_avg_eps` for every stock in `stock_master.csv` (cheap; the data is there).
> - **Print them in a pack only when the stock's sub-sector lists them in config.** Only a couple of sub-sectors will use them: proposed Infra `cement` now, and the Metal sub-sectors when `metal.yaml` is ported (manager to confirm the list).
> - Route (b) below is recorded for reference only; do not build it.
>
> Background: `rebal_data_bank` has **no P/E column** and only 3 months of snapshots, so it cannot give a P/E history on its own.

| Route | Source | What you get | Status |
|---|---|---|---|
| **(a) P/E on 5-year average EPS** | `rebal_data_bank`: `eps_2022..eps_2026`, `eps_actvalue_ltm`; price from the workbook `close_current` (or mcap / shares) | `pe_on_5y_avg_eps = price / mean(eps_2022..2026)` and `ltm_vs_5y_avg_eps = eps_actvalue_ltm / mean(...)` | **Works now.** `metal_tracker/rebalance_2026Q4/scripts/valuation_table.py:41-47` already computes `pe_on_5yr_avg_x` this way. |
| (b) Rebuild quarterly P/E | Quarter-end close from DB `ohlcv_eikon` (not inspected yet) ÷ TTM EPS from `prev_17_eps_incl_extra` (workbook / `negative_list_raw_data`) | About 13 quarterly P/E points (4 years) | **Not chosen (2026-12-09).** Do not build. |

> **Do not use** DB `stock_funda_data_qtr` or `stock_funda_data_ann`. They have a P/E column, but the manager confirmed on 2026-12-09 that they are very old tables.

Why it is limited to a few sub-sectors:
- **What it answers:** "are today's earnings normal?", not "is the stock dearer than usual?".
- **Where it fits:** cyclicals, whose EPS swings around a level. UltraTech: trailing EPS is 1.30x its 5-year average, so P/E on average EPS is 55.5x against 42.8x trailing.
- **Where it misleads:** fast growers. CG Power's EPS rose from 2.93 to 8.73 over FY22 to LTM, so its 147x on average EPS says nothing useful.
- **Guards:**
  - blank if any of the five years is missing or the average EPS is 0 or below;
  - print the five EPS values beside it.

---

## 3. Every place that needs changing

### A. Code (fix once; everything downstream inherits)

| # | File:line | Change |
|---|---|---|
| A1 | new: DB freeze step (add to `lib/rebal/cli.py` command `workbook`, or a new command such as `db-freeze`) | Pull from `rebal_data_bank` at the cycle's `rebal_date` (Dec-26 = 2026-12-04): ticker, `gics_industry_group_name`, `total_debt_outstanding_2021..2026` + dates, the three `cash_and_st_investments_*` + dates, `eps_2022..2026`, `eps_actvalue_ltm`, `total_equity_2026`, `mcap_scaled_in_cr`. Freeze to `cycles/<c>/data/db/rebal_data_bank_valuation_<rebal_date>.csv`. Query by `rebal_date` with the existing 120 s timeout. One query for all tickers took about 45 s on 9-Dec. |
| A2 | `lib/rebal/workbook.py:13` (docstring), `:120-121` | Replace `net_debt_latest_cr_derived` with the rule in 2.2, reading the frozen DB file from A1. New columns: `net_debt_fy_cr`, `net_debt_fy_date`, `gross_debt_fy_cr`, `cash_latest_cr`, `cash_latest_date`, `net_debt_flag`. Also add `gics_industry_group`, `eps_5y_avg`, `pe_on_5y_avg_eps`, `ltm_vs_5y_avg_eps`. Remove the old column, or keep it renamed `ae_stdebt_ltdebt_cr_DO_NOT_USE`. |
| A3 | `lib/rebal/packs.py:143` | Rewrite the line. Example for POWERGRID: `Net debt Rs 131,938 cr at 31-Mar-26 (total debt 148,071 − cash 16,133, DB rebal_data_bank 4-Dec-26); cash Rs 14,206 cr at 30-Sep-26; P/B 2.59; P/E 16.1 vs GICS industry-group (Utilities) median 18.3 — not own history; fwd P/E 1y / 2y 15.5 / 14.5`. Add `P/E on 5y avg EPS <x>; LTM EPS / 5y avg <y> (EPS FY22-26: …)` **only** when the stock's sub-sector lists these metrics in its sector yaml (e.g. `valuation: {metrics: [pe_on_5y_avg_eps, ltm_vs_5y_avg_eps]}` under Infra `cement`). **Never print the words "5y median" for `pe_median`.** |
| A4 | `lib/rebal/universe.py`, `lib/rebal/review.py`, `.claude/workflows/rebal-review.js` | grep found no use of either field. Re-grep after A2 in case a new consumer appears. |
| A5 | `learn/2026Q4/scripts/valuation_examples.py:13, :163, :182` and its net-debt block | `:163` rename `pe_5y_median` → `pe_industry_group_median`. `:182` drop `net_debt_workbook_cr`, or keep it only as a "wrong field" demo column. Switch net debt from "FY26 debt − Sep-26 cash" (mixed dates) to the same-date rule in 2.2. Re-run and write a new dated CSV; keep the old one. |

### B. Config and system docs

| # | File:line | Change |
|---|---|---|
| B1 | `config/common_fields.yaml:21` | Keep `AE+Stdebt+Ltdebt_fi0` only if needed, commented "current-liabilities item, not debt". |
| B2 | `config/common_fields.yaml:22` | Comment `pe_median` / `pe_median_dist`: "GICS industry-group median P/E; not own history". |
| B3 | `config/common_fields.yaml:40` | Replace the `net_debt_latest` formula with the 2.2 rule and its source (`rebal_data_bank`). Add the `pe_on_5y_avg_eps` and `ltm_vs_5y_avg_eps` formulas. |
| B4 | `config/common_fields.yaml:42` `do_not_use` | Add `AE+Stdebt+Ltdebt_fi0` (as debt) and `pe_median` (as own history). |
| B5 | `REBALANCE_SYSTEM.md:114` | Describe `pe_median` as the industry-group median. |
| B6 | `REBALANCE_SYSTEM.md:363` | Say `stock_master.csv` net debt now comes from the DB freeze (A1), on a same-date basis. |
| B7 | `DATA_SOURCES_Dec2026.md` sections 3A and 6 | Add both gotchas: "DB has total debt only at FY-end; latest cash is Sep-26; match dates" and "`pe_median` is the industry-group median". Also add `stock_funda_data_qtr` / `stock_funda_data_ann` as "very old tables; do not use" (manager, 2026-12-09). |
| B8 | `config/sectors/infra.yaml:70, :166, :245` | `source: "PPT, workbook net debt"` → `"PPT (half-year balance sheet); DB net debt at FY-end (same date)"`. |
| B9 | `agents/checker.md` | New check (an issue in the first cycle, not a fail): the card must not call `pe_median` "own history" or "5-year median", and must not use a net-debt figure that isn't the pack's same-date figure or a dated company figure. |
| B10 | `agents/stock_card.md:58`, `config/hypothesis_nudge.md:15` | One line: "Net debt: use the pack's FY-end figure or the company's latest dated figure; say which." |

### C. Generated outputs to rebuild (Dec-26)

| # | What | How |
|---|---|---|
| C1 | `cycles/2026Q4/data/workbook/stock_master.csv` | Re-run the `workbook` stage after A1-A2. |
| C2 | All **54** `cycles/2026Q4/stocks/<T>/pack.md` (each has the "Net debt (latest) … (5y median …)" line) | Re-run the `packs` stage. Trusts (BAGMANE, BIRET, EMBASSY, INDIGRID, KRT, MINDSPACE, NXST) print blanks today; keep them blank with the reason "trust: IR numbers". |
| C3 | `cycles/2026Q4/stage3/gaps.csv` rows 87, 136, 152, 236, 246, 254 (GRASIM, LT, NCC, TECHNOE, ULTRACEMCO, WAAREERTL `kpi:Net debt`) | No change; the stock agent still extracts the company's figure. Note in the gap row that the pack now has the FY-end DB figure. |
| C4 | Stage 6-9 outputs | None exist yet (`cycles/2026Q4/stage8/*/funnel.*` doesn't use either field; there is no `cards/`). Fix before running `/rebal-review`. |

### D. Learning files (written on 9-Dec with the old fields)

| # | File:line | Change |
|---|---|---|
| D1 | `learn/LEARN_valuation_by_business_type.md` §14 | **Done 9-Dec.** |
| D2 | `learn/LEARN_valuation_by_business_type.md` §3.4 (EV/EBITDA tables) and §12 (SOTP rows using net debt) | Recompute EV and EV/EBITDA with the same-date net debt from the new CSV (A5); update the numbers and the date note. |
| D3 | `infra_tracker/LEARN_infra_analysis.md` (EV/EBITDA and leverage numbers in §1-§3, e.g. transmission, roads, airports, generation) | Same as D2. Grep `EV/EBITDA`, `net debt`, `(d)`. |
| D4 | `ai_dc_theme/LEARN_ai_dc_analysis.md` §4 (implied DC value uses EV for Bharti, Anant Raj) | Same as D2. |
| D5 | `learn/2026Q4/evidence/NCC.md:63` | "vs a 5-year median 26.0" → "vs the Capital Goods industry-group median 26.0". |
| D6 | `learn/2026Q4/evidence/ADANIPOWER.md:74`, `INDUSTOWER.md:77`, `NTPCGREEN.md:46` | They describe the old field as "vendor net debt". Reword to "our old derived field (current liabilities only)" and add the same-date DB figure. |
| D7 | `realty_tracker/LEARN_realty_analysis.md:336` ("approximate net debt; the DB date-mixing caveat applies") | Recompute with the same-date rule; keep the caveat text as the lesson. |
| D8 | Metal | No change. Metal uses company-reported net debt (`candidates_data.py`, `scorecard_data.py`) and its own `pe_on_5yr_avg_x`. |

---

## 4. Order of work and checks

1. A1 → A2 → B1-B4 → C1. **Check:** POWERGRID, NTPC, IRB, GMRAIRPORT, LT and CGPOWER match table 2.3 (±1 cr).
2. A3 → C2. **Checks:**
   - `grep -rl "5y median" cycles/2026Q4/stocks/*/pack.md` returns nothing;
   - every pack's net-debt line carries a date;
   - banks and NBFCs show "n/m".
3. A5 → D2-D7.
4. B5-B10.
5. **Final grep:** `net_debt_latest_cr_derived` and `AE+Stdebt` appear only in `do_not_use` / deprecation notes.
6. Report back:
   - the changed-files list;
   - the six acceptance numbers;
   - the sub-sectors that print `pe_on_5y_avg_eps`, and their UltraTech values (55.5x and 1.30 on 4-Dec-26 data) as a check.
