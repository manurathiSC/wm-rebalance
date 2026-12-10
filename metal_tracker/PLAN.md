# PLAN - Dec 2026 rebalance, SCTR_0008 Metal Tracker

Written 2026-12-07 (replaces the 2026-12-01 draft). Standing rules are in `CLAUDE.md` / `AGENTS.md` (read first). Where each data point lives for this quarter: `../DATA_SOURCES_Dec2026.md`. The working pattern is the one proven on `../realty_tracker/`.

**Goal:** a decision pack the manager can act on: for each of the 12 holdings a HOLD / HOLD-REVIEW / EXIT suggestion with the reasons, and a short list of new candidates, each compared with the weakest holding. The manager decides. No weights.

## 1. Where we stand (checked 2026-12-07)

| Item | State |
|---|---|
| Metal tracker folder | Nothing built. This plan plus `CLAUDE.md` / `AGENTS.md` are the only files. |
| Basket | Unchanged since the last rebalance on **2026-09-16**; 12 stocks (DB `smallcase_meta`): APLAPOLLO 11.89%, SHYAMMETL 10.59%, WELCORP 9.50%, JSL 9.41%, JSWSTEEL 9.27%, HINDALCO 8.46%, NMDC 8.14%, JINDALSTEL 7.93%, SAIL 6.78%, MOIL 6.70%, NATIONALUM 6.33%, TATASTEEL 5.00%. |
| Results quarter behind this rebalance | **Q2 FY27** (period ending 30-Sep-2026). |
| `rebal_data_bank` | Latest `rebal_date` **2026-12-04** (the 2026-12-01 draft said 11-20). Metals & Mining: 154 names, **55 with mcap_rank <= 1000** (12 held, 43 candidates). Balance sheet to 30-Sep-26; annual P&L to FY26 only; no quarterly P&L. |
| Cockpit performance series | Ends **2026-10-19** -> STALE. Use Redash 2396 for the index. |
| Model workbook (eligibility flags) | `summary_data_..._model_final.xlsx`, model date 2026-12-02, in the Drive "Rebalance support / Dec 2026" folder. Not yet read for the Metal names. |
| QS (S3) | Not pulled. **The AWS SSO token has expired**, so the manager must run `aws sso login` first. WB is not available in Dec26. |
| Q2 FY27 company data (PPTs, concalls) | Not checked for Metal names. Realty's PPT pipeline (`wm-quaterly-ppt` -> S3 / finlens) was loaded for Realty on 2026-12-03; confirm it covers the 12 holdings and the candidates. |
| Open flag from Sep26 | Comment verdict and weight move conflict for APL Apollo and Tata Steel (Tata Steel is at 5.00%, the lowest weight). Flag, do not resolve. |
| Rebalance date | **About 2026-12-15** (manager, 2026-12-07); data cut-off Friday 2026-12-04. Neither model file carries that date (mf_2_5: 2026-11-20 with prices to 12-02; model_final: 2026-12-02); the DB data bank is 2026-12-04. Confirm which model run is the cut-off. |
| AWS SSO | Logged in (manager, 2026-12-07). |
| Freshness audit (Gate 1) | Done 2026-12-07: `rebalance_2026Q4/report/freshness_audit_2026-12-07.md`. Q2 decks loaded for 24 of 26 names, but 4 holding decks (APLAPOLLO, TATASTEEL, WELCORP, MOIL) are not results decks; NMDC and MOIL have no Q2 concall. Waiting on the manager (section 5 of the audit). |
| Return attribution (Phase 3, steps 10) | Done 2026-12-07: `rebalance_2026Q4/report/return_attribution_2026-12-07.md`. Basket -3.84% vs Nifty Metal -7.23% (16-Sep to 3-Dec). APL Apollo (-25.7%, -3.05 pp) after the 23-Nov Tata Steel transaction is the story; Shyam Metalics +28.7% the offset. Commodity context table (step 9) has no price source yet. |
| Holdings review (Phase 3, steps 11-13) | Done 2026-12-07 on draft rules: `report/metal_decisions_Q2FY27.md` (read first), `metal_scorecards_Q2FY27.md`, `data_qa_Q2FY27.md`, `data/marks_Q2FY27.csv`, per-stock evidence in `data/evidence/`. 4 HOLD, 8 HOLD-REVIEW; 5 decisions (D1-D5) wait on the manager. Missing results decks, transcripts and filings were fetched from company IR pages into `data/filings/` (the manager had no data for them). NMDC and MOIL have no Q2 concall; MOIL has no results deck. Candidates (Phase 4), commodity context table, HTML report and rationale CSV are not done. |
| Narrative (added 2026-12-08) | Concall summary/positives/negatives, QS rationales, broker thesis/catalysts/risks read for all 18 stocks: `data/narrative/<TICKER>_narrative_*.md` (packs) and `_synthesis_*.md`; blocks embedded in every card; new rule 10 in CLAUDE.md/AGENTS.md. No marks or calls changed. WB still unchecked (needs AWS login or manager's word). |
| Candidates (Phase 4) | Done 2026-12-08 for the 6 scope-clear names that pass the model: `report/metal_candidates_Q2FY27.md` (decisions C1-C4 pending), `data/marks_candidates_Q2FY27.csv`, evidence in `data/evidence/`. Suggestion: shortlist Kalyani Steels (conditional), watch Maharashtra Seamless, pass on Godawari, Jindal SAW, Ratnamani, Venus Pipes; no replacement of MOIL. The 7 scope-pending names and VSSL are not scored (wait on M2). |
| Learning guide | Done 2026-12-08: `LEARN_metal_analysis.md` (valuation method by sub-sector, cycle position, 12 stocks on the yardsticks, checklist), with `data/valuation_table_2026-12-08.csv`. Open question for the manager: add the valuation table to each scorecard as a context block (not a mark)? |
| Eligible list | Done 2026-12-07: `rebalance_2026Q4/report/metal_eligible_list_2026-12-07.md` (22 pass the mf_2_5 model: 9 of 12 holdings + 13 candidates). No Q2 FY27 PPT exists yet for any of the 55 names; the manager is downloading them. |

## 2. Steps

Each phase ends at a gate. Do not pass a gate without the manager's go.

### Phase 0 - set-up (no manager input needed; start now)
1. Create `rebalance_2026Q4/{data,scripts,report}/` and `config/`. Create `.gitignore` entries only if the manager agrees to a git repo (see "Repo housekeeping" in the hand-over note).
2. Reuse the Realty scripts by copying them into `rebalance_2026Q4/scripts/` (`fetch_qs_s3.py`, `freshness_check.py`, `dump_text.py`, `price_block.py`) and parameterising scid, tickers, rebal date. Move all of them to `../lib/` once the second tracker is working (do not refactor Realty mid-cycle).
3. Pull and freeze, with today's date in each file name: Redash 1235 and 2396 for `SCTR_0008`; the universe (55 names) from the DB; the current basket with `segment`; the quarter context prices from finlens (Nifty Metal and each holding, 16-Sep to latest).

### Phase 1 - freshness audit  -> **Gate 1: audit sent to the manager**
4. For each holding (and later each candidate) record the as-of date of: fundamentals, returns, drifted weights, QS (and `na_dimensions`), concalls, broker reports, news, comments, PPT (Q2 FY27 present? deck type?), performance series.
5. Mark each STALE if before Q2 FY27. Flag disagreements between cockpit, DB, finlens and Redash.
6. Read the model workbook (`model_final`, sheet `model_values`) for the 12 holdings and the 43 candidates: `trading_on_<date>`, `ptt_fail`, `asm_flag`, `gsm_flag`, `liquidity_check_pass`, `promoter_pledge_flag`, `mf_sdp_check_all_cap`, `summary_data_check_pass`, `summary_data_check_fail_comment`, `count_of_all_checks_failing`, `fail_comment_merged`. Look columns up by header name. Freeze as `data/model_eligibility_<model date>_run-<run date>.csv`. The workbook is 15-20 MB; allow minutes.
7. List missing company filings (a "Q2 FY27" deck may be an investor-day deck; real results are on the company IR page / NSE). Freeze them under `data/filings/<TICKER>/`.

### Phase 2 - manager decisions on rules  -> **Gate 2: section 3 answered**
8. Send the questions in section 3. Build nothing that depends on an answer until it is given. Update `CLAUDE.md` / `AGENTS.md` (both) with each answer and the date.

### Phase 3 - holdings review (12 stocks)
9. **Context table** for the quarter (LME Al / Zn / Cu / Ni, HRC, coking coal, iron ore, China steel exports, trade-remedy decisions). Source and date each number.
10. **Return attribution** since 2026-09-16: Nifty Metal move + sub-industry move + stock-specific residual, and each stock's contribution to the basket.
11. **KPI scorecards** per stock (KPIs in `CLAUDE.md`), marked G / A / R with source and as-of for every number. Pull from PPT JSONs, concall text, finlens, filings. Cross-check PPT vs concall on every number that moves a mark; log disagreements as `DQ-n`.
12. **Promise vs delivery:** read last quarter's watch items from `Metal_SCTR_0008_rationale_review.csv` (Drive) and score each one; write next quarter's watch items and exit / review triggers per stock.
13. Apply the action rule mechanically, then sense-check; name the weakest holding.

### Phase 4 - candidates (43 names, then a short list)
14. Gate: theme scope (per decision M2), then eligibility flags from step 6, then pledge classification. FLAG, do not silently drop.
15. Score the survivors on the same scorecard; head-to-head with the closest holding and the weakest holding. Aim for a short list (about 3-6), not 43 write-ups.
16. `business-similarity` only for borderline scope, after `--dry-run` and the manager's OK.

### Phase 5 - reports and sign-off  -> **Gate 3: manager review**
17. Write, in this order, in `rebalance_2026Q4/report/`:
    - `metal_decisions_Q2FY27.md` (one page, read first): bottom line, decisions with a suggestion each, one row per stock (call, why hold, main worry, next-quarter trigger), the traffic-light grid, defaults applied, open data checks.
    - `metal_scorecards_Q2FY27.md`: side-by-side comparison table first, price table, then one card per stock.
    - `data_qa_Q2FY27.md`: `DQ-n` items.
    - `candidates_Q2FY27.md`.
18. Also: an HTML report with hover charts (see `CLAUDE.md`), an xlsx of the tables, and `Metal_SCTR_0008_rationale_review.csv`-format rows for the new quarter (existing columns).
19. After the manager approves: copy outputs to the Drive tracker folder (confirm path first; never overwrite). Update `CLAUDE.md` / `AGENTS.md` with what changed.

### Phase 6 - after the rebalance
20. Record the manager's final calls and any overrides of our suggestion with the reason (this is the evidence base for tuning the rules).
21. Turn steps 3-18 into one command, `run_quarter.py --scid SCTR_0008 --rebal-date YYYY-MM-DD`, in `../lib/`.

## 3. Questions for the manager (Gate 2)

| # | Question | Default if no answer |
|---|---|---|
| M1 | ANSWERED 2026-12-07: rebalance about 15-Dec, cut-off Fri 4-Dec. Still open: which model run and MF cut-off (2 or 2.5) apply to trackers. | Use mf_2_5_non_model, show model_final beside it. |
| M2 | **Theme boundary.** In or out: pipes and tubes (held today), coal (BHARATCOAL), forgings (RKFORGE), wires (Usha Martin, Bansal Wire), recyclers (Gravita, Jain Resource Recycling), gold / precious (DECNGOLD), defence alloys (MIDHANI), ferro-alloys (IMFA), industrial-minerals miners (Ashapura)? | Pipes in; the rest out. Candidates in the unclear list are shown as "scope pending" instead of being dropped. |
| M3 | Confirm or edit the draft mark rules in `CLAUDE.md` (volume, realisation / spread, capacity, net debt / EBITDA, cash flow). Is the draft action rule right? | Use the draft, marked as unconfirmed on the decisions page. |
| M4 | Benchmark Nifty Metal; hard cut-off mcap_rank <= 1000; liquidity shown not floored; basket size (no target, or a maximum)? Is a sub-industry mix fixed (steel / non-ferrous / mining)? | Draft values in `CLAUDE.md`. |
| M5 | Two or three past cases where the numbers said one thing and the manager did another, and why. (Prepared from Redash 1235 history; Sep26 APL Apollo and Tata Steel are the first.) | Skip; rules are untuned. |
| M6 | Is the Q2 FY27 PPT / concall data for the Metal names loaded in S3 / finlens (as was done for Realty on 2026-12-03)? If not, who loads it, and by when? | Fall back to company IR filings. |
| M7 | Notes_Dec26 (Google Doc in the Dec 2026 support folder) may hold instructions for Metal. Can the manager share the relevant lines (it cannot be read from the file system)? | Read via the Google Docs connector if the manager shares it. |

## 4. What the manager has to do (blocking items)
1. Run `aws sso login` (profile `682914319924_WmReadOnlyPermissionSet`); the token has expired, so QS pulls fail until then.
2. Answer M1-M7 (M1, M2 and M6 are blocking; the rest have defaults).
3. Confirm the Drive path before any copy-out (suggested: `...\Sectoral indices smallcase\SCTR_0008 Metal Tracker\`).

## 5. What can run in parallel
- Phase 0 and the pulls in step 3 start today.
- Steps 4-7 (audit) start as soon as the pulls are frozen.
- Realty decisions (D1-D4) and the Realty candidate-report rewrite are independent of Metal; the Metal run only copies its scripts.
- Candidate scorecards (Phase 4) wait on M2 only for the unclear names; the clearly in-scope ones (steel, aluminium, copper, zinc, mining) can start after Gate 1.

## 6. Risks
- Q2 FY27 data for Metal names may be missing from S3 / finlens (Realty's was loaded only on 2026-12-03). Mitigation: check at Gate 1; fall back to IR filings.
- The model workbook is large and slow; read it once and freeze.
- Commodity-driven returns: attribute before judging (rule in `CLAUDE.md`).
- The cockpit API times out often; use the DB.
- Rule drift: Realty's rules changed three times in one week. Expect the same; keep rules only in `CLAUDE.md` / `AGENTS.md`, never inside reports.
