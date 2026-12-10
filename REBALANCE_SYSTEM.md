# Quarterly rebalance system: India portfolios (DRAFT for manager sign-off, 2026-12-08)

How the quarterly review of the four Indian portfolios runs as one repeatable pipeline: fixed inputs, fixed data contract, deterministic code for data, agents for judgement, the manager for decisions. Built from what Realty (SCTR_0010) and Metal (SCTR_0008) did in Dec-26, and extended to Infra (SCTR_0005) and AI & Data Centre (SCNM_0027).

US ETF portfolios stay in `US ETF/` and are out of scope.

Status: **DRAFT**. Section 9 lists the decisions needed before building. Nothing in the existing `metal_tracker/` or `realty_tracker/` folders has been changed.

---

## 1. Portfolios

| Key | scid | Name | Holdings (16/17-Sep-26) | Benchmark | Sub-sector config | Status |
|---|---|---|---|---|---|---|
| metal | SCTR_0008 | Metal Tracker | 12 | Nifty Metal | `config/sectors/metal.yaml` (to port from `metal_tracker/CLAUDE.md`) | running (Dec-26 rules DRAFT) |
| realty | SCTR_0010 | Realty Tracker | 6 developers + 6 REITs | Nifty Realty | `config/sectors/realty.yaml` (to port from `realty_tracker/CLAUDE.md`) | running |
| infra | SCTR_0005 | Infra Tracker | 15 | Nifty 500 (decided 2026-12-08) | `config/sectors/infra.yaml` | **new, DRAFT** |
| ai_dc | SCNM_0027 | AI & Data Center Value Chain Theme | 14 | Nifty 500 (decided 2026-12-08) | `config/sectors/ai_dc.yaml` | **new, DRAFT** |

Every portfolio has a maximum of 15 stocks (decided 2026-12-08).

The registry is in `config/portfolios.yaml`.

**Overlap matters.** Some stocks sit in more than one portfolio:
- KEI, Techno Electric, CG Power and Siemens are in both Infra and AI & DC.
- Anant Raj is in both Realty and AI & DC.
- APAR and Polycab are Infra holdings and are also in the AI & DC universe.

Each stock's evidence is therefore built **once per cycle** and shared. Each portfolio then judges it through its own lens: Anant Raj as a developer for Realty, and as data-centre capacity for AI & DC. Section 5.7 covers how conflicting calls are flagged.

---

## 2. The cycle at a glance

Cycle id = `<YYYY>Q<n>` of the rebalance month. `2026Q4` is the Dec-26 rebalance on Q2 FY27 results; `2027Q1` is Mar-27 on Q3 FY27.

| # | Stage | Who | Output | Gate |
|---|---|---|---|---|
| 0 | Inputs and freshness audit | manager fills `inputs.yaml`; code checks it | `freshness.md` | **G0**: proceed despite stale items? |
| 1 | Universe review, per portfolio, by sub-sector | code; an agent tags ambiguous names | `universe_changes.md` | **G1**: approve adds, drops and re-tags |
| 2 | Data pull (frozen local snapshot) | code | `cycles/<c>/stocks/<T>/…` | - |
| 3 | Gap check and gap fill | code finds gaps; an agent fills them (screener.in, then filings/web) | `gaps.csv`, filled values with sources | - |
| 4 | Evidence packs (verbatim, no synthesis) | code | `stocks/<T>/pack.md` | - |
| 5 | Returns and attribution | code | `returns_<scid>.csv` | - |
| 6 | Sub-sector (macro) view | agent | `subsector_view_<scid>.md` | - |
| 7 | Holdings: test the thesis, card, call | one agent per stock, plus a checker | `decisions_<scid>.md`, scorecards | **G2**: manager reads holdings first |
| 8 | Candidates: funnel, then deep cards for the shortlist | code funnel; agents for cards | `candidates_<scid>.md` | - |
| 9 | Reports | code templates; agent writes prose | decision-first report set | - |
| 10 | Manager decisions, logged | manager decides; code logs | `decision_log.csv`, next cycle's watch list | **G3**: decisions final |

Stage 6 comes before holdings, not after (your step 7). The agent can only say whether a stock's move is stock-specific once it knows what the whole sub-sector did. The same page is still delivered as the "broader picture".

---

## 3. Inputs the manager gives each cycle (the only manual step at the start)

`cycles/<cycle>/inputs.yaml` (template in `config/inputs_template.yaml`):

```yaml
cycle: 2027Q1
rebalance_date:                   # blank at the start; asked at stage 10 (decision log); used in no calculation
cutoff_date:                      # end date of every return; blank = the workbook's price date (decided 2026-12-08)
results_quarter: Q3FY27
results_cutoff: 2027-01-15        # docs older than this are STALE
last_rebalance: {SCTR_0008: 2026-12-15, SCTR_0010: 2026-12-15, SCTR_0005: 2026-12-15, SCNM_0027: 2026-12-15}
drive_folder: "G:/.shortcut-targets-by-id/…/Rebalance support/Mar 2027/"
model_workbook: summary_data_<ts>_mf_2_5_non_model.xlsx   # the ONLY model file: numbers + eligibility (decided 2026-12-08)
other_files:                                              # optional; used if present
  negative_list: Negative list.xlsm
  data_bank: Rebalance data bank.xlsm                     # REIT/InvIT numbers only
watchlist:                                                # names you want looked at regardless of screens
  infra: [RVNL, GMRAIRPORT]
  ai_dc: [E2E]
portfolios: [metal, realty, infra, ai_dc]                 # which to run this cycle
```

Code checks the inputs before anything runs:
- the files exist;
- the workbook's sheets and headers match the data contract (headers are looked up **by name**);
- the dates are consistent;
- the workbook's own `date` column is reported next to the cut-off.

---

## 4. Data contract (locked; full list in `config/common_fields.yaml`)

Every stock in any universe gets the same common fields. Each value carries `source`, `as_of` and `pulled_on`.

### 4.1 Numbers: the model workbook (input of record)
This is `summary_data_<ts>_mf_2_5_non_model.xlsx`, the only model file we use. Sheet `data_dump_model` (header on row 9, about 1,200 listed stocks) holds every field below, including the eligibility flags. These fields were checked on 2026-12-08: they match DB `rebal_data_bank` exactly, apart from the two exceptions below.

**Rank used for the "rank ≤ 1000" universe rule: `mcap_rank_trading_universe`.** The file has two rank columns:
- `mcap_rank` uses market cap as of the shareholding date (20-Nov in Dec-26);
- `mcap_rank_trading_universe` uses the latest close (2-Dec) among stocks trading that day. It is fresher.

Names within ±50 of 1000 are flagged as boundary cases. The rank only decides whether a stock can enter a portfolio's universe (stage 1); it plays no other role.

**What the Dec-26 file contains:**
- **1,213 stocks**, all trading on 2-Dec. `model_values` shows 1,552 rows, but 339 of them are empty.
- Every stock has a trading rank (1–2,217), so ranks 1–1,000 are exactly **1,000 stocks**. 22 stocks have no `mcap_rank`.
- By GICS sector, those 1,000 are: Industrials 211, Consumer Discretionary 159, Materials 155, Financials 135, Health Care 97, Consumer Staples 57, IT 56, Utilities 43, Real Estate 38, Communication 32, Energy 15.
- 659 of the 1,000 pass all seven hard checks.
- Listed InvITs (PGINVIT, IRBINVIT, CUBEINVIT, NHIT, etc.) are in the file with a trading rank.

**Hard checks that trigger a dedicated review:** see `config/review_triggers.yaml`. `summary_data_check_pass` equals the AND of 7 columns on all 1,213 rows: `trading_on`, `ptt_fail`, `asm_flag`, `gsm_flag`, `liquidity_check_pass`, `promoter_pledge_flag` and `mf_sdp_check_all_cap`.

| Block | Fields |
|---|---|
| Identity | ticker, RIC, ISIN, GICS sector/industry/sub-industry, `Smallcase Prop Indicator`, business description, `mcap_scaled_in_cr`, `mcap_rank`, `mcap_rank_trading_universe` |
| Eligibility (always shown) | `ptt_fail`, `asm_flag`, `gsm_flag`, `liquidity_check_pass`, `promoter_pledge_flag`, `mf_sdp_check_all_cap`, `summary_data_check_pass`, `fail_comment_merged`, `count_of_all_checks_failing` |
| Annual P&L and balance sheet, FY22–26 | `total_revenue_*`, `operating_profit_*`, `operating_profit_margin_*`, `net_income_*`, `eps_*`, `total_equity_*`, `total_capital_*`, `debt_to_equity_*` |
| Quarterly | `prev_17_net_income`, `prev_17_eps_incl_extra` (oldest to newest), TTM sums, 1-year and 3-year TTM CAGR |
| Cash flow and debt | `cash_from_operating_activities_*`, `free_cash_flow_*`, `total_debt_outstanding_*` (FY-end only), `total_cash_interest_paid_*`, cash at the latest quarter-end (`cash_and_st_investments_fi0`). `AE+Stdebt+Ltdebt_fi0` is a current-liabilities item, **not debt** (2026-12-09) |
| Valuation | `pe`, `pe_median` (**GICS industry-group median P/E, not own history**), `pe_median_dist` (= pe / pe_median − 1), `raw_fwd_pe`, `fwd_pe_1y/2y_via_smart_estimate`, `dcf_g_high`, `52_week_high`, `52wk_dist`, `close_current`, `pct_change_1m/3m/6m/1y` |
| Estimates | `eps_smart_estimate_2027–29`, `eps_median_*`, `total_revenue_median_*`, `fcf_median_*`, `fy1/fy2` growth estimates |
| Shareholding (latest quarter vs previous) | promoter, promoter pledge, pledged, MF, FII, DII, insurance, retail: level and change |
| Street | `num_recommendations`, `buy/hold/sell_ratio` now and 3 months ago, `rec_days_since_new`, `num_mfs_holding` |
| Quant scores | quality, STG, LTG, value, RS 1y, momentum: score, bucket, rank, percentile, bottom-quartile flag |
| Liquidity | `avg_liq_in_cr`, `liq_*`, intraday liquidity min/median |
| Other smallcases | `scid`, `drifted_weight_details` |

**Two fixes are built into the extractor:**
1. **ROE and ROCE are recomputed.** In the workbook, `roe_YYYY` holds the previous year's value (JSW Steel `roe_2026` = 4.46, which is FY25; the true FY26 figure is 24.86). We compute `net_income_Y / avg(total_equity_Y, total_equity_Y-1)` instead. ROCE is excluded until its formula is confirmed.
2. **Quarterly net income is profit attributable to owners** and can differ from reported PAT (Shyam ₹493 cr vs ₹511 cr). The card states which figure it uses.

**Not in the workbook**, so taken from elsewhere:
- prices on rebalance dates, daily series and index levels;
- quarterly revenue and EBITDA;
- operating KPIs;
- EBITDA and D&A (needed for EV/EBITDA);
- target prices;
- REIT and InvIT fundamentals (IndiGrid has no rank or fundamentals in the workbook).

### 4.2 Subjective and text data (fixed locations)
**S3 is the primary source; SQL is the fallback** (decided 2026-12-08). The SQL tables are not always refreshed. The S3 outputs are written as each document is processed, in **folders named by results quarter** (`{TICKER}/{QnFYyy}/`).

So we **select by quarter folder, never by date filter**:
- the cycle's `results_quarter` folder (e.g. `Q2FY27`) for this quarter;
- the previous quarter's folder for comparison.

A missing folder is a gap (stage 3), not an empty result. Bucket: `s3://wm-sagemaker-data/`. Profile `682914319924_WmReadOnlyPermissionSet`. Layout checked on KEI, 2026-12-08:

| Data | S3 (primary) | Files in the quarter folder | SQL fallback | Pulled for |
|---|---|---|---|---|
| QS combined score + 6 dimensions + `rationales`, `na_dimensions`, `caps_applied` | `aiQSPanel_output/{T}/combined/score_<as_of>.json` (latest + previous); parts: `concall/{Q}/`, `broker/{Q}/`, `news/score_<as_of>.json` | one JSON per part; concall part also has a free-text `sector` label | DB `company_qs_latest` (lags) | score: universe; rationales: tier B |
| Concall | `aiConcall_output/{T}/{Q}/` | `OverallSummary_*.txt`, `Pos_*.json`, `Neg_*.json`, `Plan_*.json`, `Exec_*.json`, `Clusters_*.json`, `Main_*.json` (chunked transcript), `TTMetaData_*.json` (call time, PDF URL) | screener.in Transcript + PPT (`rebal.py gapfill`). DB `concall_data` is a copy of S3, not a fallback | tier B |
| Broker reports | `aiBrokerReport_output/{T}/{Q}/` | per report: `Metadata_*.json` (broker, rating, TP), `Main_*.json` (date, rating, TP, previous TP, CMP, `investment_hypothesis`, `catalysts`, `risk_factors`, page summaries, themes) | DB `broker_report_documents`, `broker_report_content` | tier B |
| Investor presentation | `aiPPT_output/{T}/{Q}/PPT_*.json` | structured deck; check the deck type (results deck vs investor day) | local `wm-quaterly-ppt/output/<T>/<Q>/` | tier B |
| News themes | not in S3 (only the QS news score) | - | DB `news_themes`, filtered on dates since the last rebalance; this is the one date-filtered source | tier B |
| Manager's comments | DB `company_comment` (read only) | tier B |
| Prices, index levels | DB `merged_historical_data_with_rics`, `index_price_data` | universe |
| Weights, rebalance history, portfolio index | Redash 1235 (`scidList`), 2396 (`scids`) | portfolio |
| Last cycle's thesis, watch items, decisions | `<portfolio>/thesis_register.csv`, `decision_log.csv` (new, section 5.4) | holdings + past candidates |

**Tier A** = every name in a portfolio universe. These are cheap fields: workbook, QS score and prices.
**Tier B** = holdings, plus shortlisted candidates, plus the watchlist. These get the full text pull.

### 4.3 Sub-sector data points
These are defined per sub-sector in `config/sectors/<key>.yaml`. Each KPI has a definition, a primary source and a mark rule. Examples: order inflow and book-to-bill for EPC, EBITDA/t for cement, MW contracted for DC platforms. They usually come from the PPT JSON, the concall or filings, and are listed as gaps when missing.

---

## 5. Stage design

### 5.1 Universe (stage 1): our own sub-sectors, then discovery each cycle
Sector tags are **not** used as a filter (decided 2026-12-08). The workbook has 130 Prop Indicator tags and 137 GICS sub-industries (full list: `config/reference/sector_tags_workbook_2026-12-03.csv`). They mix businesses: "Industrial Machinery" spans 10 GICS sub-industries, and "Electrical Components" spans 8. They also mis-tag: in Dec-26, KPIL was "Power Generation", Mazagon Dock was "Ports" and Travel Food was "Airports". The workbook's own `SCTR_0005` flag leaves out NTPC, Power Grid and IndiGrid.

**One time (now):** we define each sub-sector by hand in `config/sectors/<key>.yaml`, with:
- a short **definition** and an **inclusion test**, written as questions: e.g. "Does the company make or install equipment that carries power from generation to the grid? Is that more than X% of revenue?";
- **seed members**, agreed with you name by name and stored in `<portfolio>/universe.csv`.

**Every cycle: discovery.** The aim is to find stocks that should now be in a sub-sector. There is no clustering run and no taxonomy filter. Three fast, cheap passes:
1. **Wide net, mechanical, about 1 minute.** All names in the workbook with rank ≤ 1000 that are not yet in the universe, scored against each sub-sector's keyword list. A name is a lead if any of these is true:
   - its business description matches;
   - its latest concall summary (`OverallSummary`) or QS `sector` label matches;
   - it is named as a peer or competitor in a holding's concall or broker report;
   - it is a new listing inside the rank cap.

   **How the list gets short, measured on the Dec-26 file:**
   1. Of 1,213 stocks, 1,000 are within the rank cap. Seed members are removed.
   2. Only clearly unrelated GICS sectors are dropped (Financials, Health Care, Consumer Staples). This is used to exclude, never to include.
   3. Phrases are matched only in the **principal-activity text**: the first ~350 characters of the two business descriptions.
   4. A lead needs 2 or more phrase hits, or 1 hit on a distinctive sub-sector (cement, ports, airports, data centre…).

   **Result:** **62 leads for Infra and 34 for AI & DC** (measured before gas infra and power markets were excluded; the Infra count will be a little lower). Matching the full descriptions instead gave 241 and 79, because companies mention ports and power in passing. The leads include noise, such as tyre makers caught by "off-highway"; the agent step removes it. They also include real misses, such as ESDS (a data-centre operator), listed InvITs, Ceigall and Dilip Buildcon. The prototype is `lib/prototypes/lead_scan.py` (input: `lib/prototypes/extract_checks.py` output); it moves into `lib/rebal` with the phrase lists stored in each sector config. Peers named in calls and broker reports, QS sector labels and new listings add a few more leads.
2. **Agent judgement, minutes.** For each lead, an agent reads the business description, the concall summary and the PPT segment split. It answers the sub-sector's inclusion test with a one-line reason and the revenue share it relies on. Its verdict is one of: fits sub-sector X (core / adjacent), not relevant, or unsure.
3. **Check existing members too.** Has a member's business mix changed: a demerger, a new segment, a pivot? Is a holding still passing the inclusion test?

The output is `universe_changes.md`:
- proposed adds with the reason;
- proposed drops and re-tags;
- boundary names (rank 950–1050);
- holdings now out of scope;
- sub-sectors with no holding.

**G1:** you approve, and `universe.csv` is updated with `since` and `reason`. Each quarter, only the changes need review.

**Built 2026-12-08 (step 2):**
- `python -I rebal.py universe --cycle <c>` (needs G0 signed): seeds check + scan + one triage packet per review group, in `cycles/<c>/stage1/<p>/`. Rules and keywords per sub-sector: `config/sectors/<p>_discovery.yaml` (definition, inclusion test, keywords, distinctive flag, `ignore_phrases` such as "off-highway"). Also leads: `agent_review` / `leads_to_review` / `low_fit_review` names in the sector config, new listings (IPO within 365 days) with any keyword hit, and for AI & DC a data-centre phrase anywhere in the full description.
- Triage agents follow `agents/lead_triage.md` and write `stage1/<p>/triage/<batch>.csv`.
- `universe-review` merges them into `universe_changes.md` (the G1 page) and `universe_proposed.csv` (column `include` pre-filled yes / no / review). `universe-apply` (needs G1 signed) writes `<portfolio>/universe.csv` with `since`, `reason`, `source`, `last_reviewed`.
- Dec-26 scan: Infra 66 leads, AI & DC 38 (after removing "off-highway" and single-word "cement" noise).

The business-similarity pipeline (`wm-aiReports/business-similarity`) is **not** a dependency. It embeds every transcript (OpenAI batch), needs a separate sector-taxonomy file, and its last output is from July. Its S3 embedding cache can be read as an extra hint where it already exists for a ticker.

### 5.2 Data pull (stage 2): pull everything locally
Recommendation: **yes, pull locally and freeze per cycle**, for every source, before any agent runs. Reasons:
- **Reproducible.** Sources get replaced (`rebal_data_bank` dates, Drive files, S3 rescoring), and the Dec-26 work already hit this.
- **One freshness audit** covers everything.
- **Faster and cheaper.** Agents read local files instead of running many DB and MCP calls per stock.
- **Overlapping stocks are pulled once.**

Layout: `cycles/<c>/stocks/<TICKER>/` holds:
- `numbers.json` (workbook)
- `quarterly.csv` (8–12 quarters of P&L lines)
- `qs.json` (current + previous)
- `concall.md`
- `broker.md`
- `news.md`
- `ppt.json`
- `prices.csv`
- `comments.md`
- `gaps.json`
- `pack.md`

Portfolio-level files (weights, index, returns) go under `<portfolio>/rebalance_<c>/data/`.

### 5.3 Gap check and fill (stage 3)
Code checks each tier-B stock against the common fields and its sub-sector's KPIs. It writes `gaps.csv` with columns `ticker, field, why_needed, tried, status`. Typical gaps:
- no TTM;
- no Q-latest result;
- no PPT or concall;
- QS older than the results cut-off;
- a KPI not disclosed.

Fill order:
0. **Concall transcript and PPT gaps: screener.in** (`rebal.py gapfill`, built 2026-12-09 on the approach of `wm-quaterly-ppt/screener_pipeline`). For every holding or watchlist name whose S3 concall or PPT for the results quarter is not "ok", it reads the company's screener.in Concalls list, takes the latest call held 1–3 months after the quarter end, and downloads the Transcript and PPT PDFs (with text) to `stocks/<T>/screener/<Q>/`. Log: `stage2/screener_fill.csv`. No entry in the window means the company has not posted it; the card shows the gap. **DB `concall_data` and finlens are copies of S3 and are never a fallback** (manager, 2026-12-09).
1. **screener.in** (default) for quarterly P&L lines: revenue, EBITDA/OPM, PAT, 8–12 quarters. It covers names with no PPT. Values are frozen as `quarterly.csv` with the source URL and the pull date.
2. **Company filings / IR / NSE-BSE** for operating KPIs, which screener does not carry: order book, volumes, MW, pre-sales.
3. **Tickertape MCP** as a cross-check or fallback for numbers. **finlens is not a gap-fill source** (manager, 2026-12-09): it is a view over the same S3 outputs (concall, broker, PPT, QS) and the same DB tables, so a document missing from S3 is missing from finlens too. Use it only to search inside material we already have.
4. **Otherwise the field is left blank and marked "no source".** A value is never invented.

**screener.in pilot done 2026-12-09 (D6):** the public company page has a 13-quarter Quarterly Results table; no login is needed. `rebal.py quarterly` freezes each page once per cycle (`stocks/<T>/screener/page.html`) and writes `stocks/<T>/quarterly.csv`. Net profit is checked against the workbook's last 8 quarters (`stage3/quarterly_check.csv`). Dec-26, 54 names: 26 match; 21 differ, most because screener shows total profit while the workbook shows the owners' share (minority interest: L&T, Bharti, Grasim, NTPC, Prestige, Phoenix, RITES), plus one-offs such as Siemens Jun-26; 7 trusts have no workbook series. The workbook stays the number of record; a difference is shown on the card. Screener's consolidated page can be broken (MOIL mixed 2018–20 with 2026), so the page with the longer unbroken run of recent quarters is used (MOIL: standalone).

### 5.4 Hypothesis: the thesis register (stages 7–8)
The main structural change: **a thesis is written once, then tested each quarter, not rewritten.**

`<portfolio>/thesis_register.csv` has one row per (stock, version) with these columns:
- `thesis`: one line on why this stock is in this portfolio and what role it plays in its sub-sector;
- `drivers`: 2–4 "what must be true" statements, each tied to a sub-sector KPI;
- `kill_criteria`: what would make us exit;
- `watch_items`;
- `set_on`, `status` (intact / weakened / broken / retired), `last_tested`.

Each quarter the stock agent:
1. Reads the stock's evidence pack, the sub-sector view (stage 6), the register row, last quarter's card ("next quarter" block) and the decision log.
2. Marks each sub-sector KPI G/A/R against the **company's own guidance and trend**, using the rules in the config. Valuation is context, not a mark.
3. Tests each driver and each watch item: resolved, open or broken. It cites the source.
4. Explains the return (5.5): how much came from the sector or sub-sector, and how much from the stock. For the stock-specific part it gives the dated reason, or "no cause found".
5. Compares the street view and QS with our marks: agree, or disagree and why.
6. Applies the mechanical rule (from the eligibility flags and red-mark count), then makes the call:
   - holdings: HOLD / HOLD-REVIEW / EXIT;
   - candidates: ADD / WATCH / REJECT.

   **It never suggests weights.**
7. Writes the next-quarter triggers and updates the register row's status. It proposes a new thesis version only if the old one is broken.

The general prompt every stock agent follows is in `config/hypothesis_nudge.md`; sub-sector prompts are in each sector config.

A **checker agent** then reviews every card. It checks that:
- every number has a source and date;
- marks follow the rules;
- no weights are mentioned;
- eligibility flags are shown;
- the call is consistent with the marks, or the deviation is explained.

### 5.5 Performance vs benchmark, returns and attribution (stage 5)
**End date of every return (decided 2026-12-08):** `cutoff_date`, which defaults to the workbook's `price_close_date`; a non-trading day moves back to the last day with stock and benchmark closes. Start = the last rebalance (DB `smallcase_meta` / Redash 1235). Never the planned rebalance date, so numbers do not move while the manager decides. The header shows both dates, and any gap to the workbook's price date.

**Portfolio vs benchmark (first block of every decisions page):**
- **Periods:** since the last rebalance, the last 3 months, 1 year, 3 years and since inception.
- **For each period:** portfolio return, benchmark return, excess return.
- **Since the last rebalance:** maximum drawdown for both, the best and worst stocks, and the top 3 contributors and detractors.
- **Sources:**
  - Portfolio: Redash 2396 daily index (`scids`).
  - Benchmark: DB `index_price_data`. It has daily `NIFTY 500`, `NIFTY METAL`, `NIFTY REALTY` and `NIFTY INFRA` from 2005 to 4-Dec-26. Cross-check the two end-points against niftyindices.com historical data; scraping is allowed. In a 2026-12-08 test, the old `getHistoricaldatatabletoString` endpoint returned a web page instead of data, so the current endpoint must be found when building. If the two sources differ, the card shows both.
- **Benchmarks:** Metal = Nifty Metal; Realty = Nifty Realty; Infra and AI & DC = Nifty 500.

**Per stock:**
- Stock return from DB closes on both dates. Contribution = start weight × return.
- Attribution per stock:
  - **benchmark**;
  - **sub-sector**: the equal-weight average of the stock's approved sub-sector peers, excluding the stock, minus the benchmark;
  - **stock-specific**: what is left.

  Peer groups now come from `universe.csv` instead of hard-coded lists.
- The stock-specific part is lined up against dated events:
  - results-day reaction (T-1 to T+3);
  - broker rating or TP changes;
  - news themes;
  - corporate actions.

### 5.6 Sub-sector view (stage 6): one page per sub-sector
- **Bottom-up, from data we already hold:**
  - medians across the sub-sector universe: revenue and PAT growth, margin change, QS change and price return vs benchmark;
  - aggregated operating KPIs (order inflow, volumes) where they are disclosed;
  - management tone across the calls (count of guidance raised, kept or cut).
- **Top-down:** the 3–5 macro indicators listed in the sector config (e.g. CEA power demand, the CGA capex run-rate, port cargo, hyperscaler capex). Each is fetched from the web with its source and date.
- **Street:** sector themes from broker reports.
- **Our coverage:** sub-sectors with no holding, and concentration by sub-sector using current weights. Weights are shown, not suggested.

### 5.7 Candidates (stage 8): the funnel
1. **Pool:**
   - universe adds from stage 1;
   - un-held universe names;
   - the manager's watchlist;
   - automatic "attention" triggers: a new listing inside the rank cap, a QS jump of 2 or more, a top-decile quant score, or a sub-sector with no holding.
2. **Hard checks:** model eligibility, the negative list and theme fit. Failures are listed with their reason and stop here (blocked; confirmed by the manager 2026-12-08), unless the manager overrides a name. The blocked list appears first on the G1 page (section 5b) and again on the candidates page, where overrides are given.
   - The status of every universe name is written to `cycles/<c>/stage1/<p>/candidate_status.csv` (held / eligible / blocked / override, the failed check, value vs cut-off, override date, and a ready `banner` line). Later stages read this file; they do not re-derive it.
   - **An overridden name still fails its check.** Its banner ("⚠ OVERRIDE: fails <check> (<value> vs cut-off <cut-off>); allowed as a candidate by the manager on <date>.") is printed on every md report where the name appears (manager's request, 2026-12-09). See 5.8.
3. **Cheap rank within each sub-sector**, from tier A only:
   - quality, growth, momentum and value percentiles;
   - QS;
   - TTM and estimate growth.
4. **Shortlist:** the top N per sub-sector (default 2), plus the watchlist. These get a tier-B pull and a full card, as in 5.4.

The candidates page compares each shortlisted name with the **weakest holding in the same sub-sector**, because that is the real choice: swap, add alongside, or leave.

**Cross-portfolio consistency check.** It flags any stock that gets EXIT on business grounds in one portfolio but HOLD or ADD in another, so the manager sees the conflict.

### 5.8 Reports (stage 9): decision-first
These are the formats used for Realty and Metal in Dec-26, per portfolio:

| File | Content |
|---|---|
| `decisions_<scid>_<Q>.md` | 1-page brief: bottom line; decisions with a recommendation and a one-line reason; one row per stock (call, reason, worry, trigger); traffic-light grid |
| `candidates_<scid>_<Q>.md` | shortlist vs the weakest holding per sub-sector, and the rejected names with reasons |
| `subsector_view_<scid>_<Q>.md` | 5.6 |
| `scorecards_<scid>_<Q>.md` | evidence per stock: marks, sources, return explanation, eligibility flags, narrative block |
| `data_qa_<scid>_<Q>.md` | DQ-n issues; nothing here changes a call |
| `rationale_<scid>_<Q>.csv` | add/hold/remove rationale lines in the Drive workbook format, copied to Drive only after you agree |

**Overrides are always visible (2026-12-09).** Any stock with status `override` in `candidate_status.csv` carries its `banner` line, unchanged:
- in `decisions_*.md`: in its row of the per-stock table, and in a "Overridden hard checks" list right under the bottom line;
- in `candidates_*.md` and `scorecards_*.md`: at the top of its card and next to its name in every table;
- in `subsector_view_*.md`: next to its name.

HOLD-REVIEW holdings and blocked names show their own banner the same way. The G1 page already does this: an override list at the top, plus a "Candidate status" column in sections 1, 2 and 5.

### 5.9 Decision log (stage 10)
You decide after reading. The agent first asks for the actual rebalance date (written to `inputs.yaml` and every row), then records each decision in `<portfolio>/decision_log.csv`, with these columns:
- `cycle, scid, rebalance_date, ticker, our_call, your_decision, agreed (y/n), your_reason, triggers_next, logged_on`.

Code then:
- sets the next cycle's watch items and updates the thesis register (retiring exits, adding adds);
- at the next cycle, scores past calls: did EXIT names underperform their sub-sector? This is where we learn which rules work.

---

## 6. Automation

- **Built 2026-12-08 (step 1):** `python -I rebal.py init | workbook | freshness | pull | regress | status --cycle 2026Q4` (launcher at the repo root; code in `lib/rebal/`: `config`, `sources`, `inputs`, `workbook`, `freshness`, `pull`, `regress_dec26`). Outputs:
  - `cycles/<c>/data/workbook/`: `data_dump_model.csv` (all 582 columns), `model_values.csv` (with band rows), `stock_master.csv` (data contract + derived ROE / P/B / last 8 quarters' net income + `review_trigger`, plus net debt on one date, latest cash, gross-debt trend and P/E on 5-year average EPS from the DB freeze `cycles/<c>/data/db/rebal_data_bank_valuation_<rebal_date>.csv`, `rebal.py db-freeze`, inputs `db_rebal_date`; handoff 2026-12-09), `manifest.json`. If the Drive workbook changes after the freeze, `workbook` refuses; `workbook --from-frozen` rebuilds `stock_master.csv` from the frozen CSV;
  - `cycles/<c>/stage0/`: `freshness.md` + `.csv` (S3 by quarter folder, DB beside it), `portfolio_level.csv` (benchmark freshness);
  - `cycles/<c>/stocks/<TICKER>/`: frozen QS, concall, broker (incl. `UNKNOWN/` period), PPT for the results quarter and the one before, DB fallbacks, news since the last rebalance, manager comments, `manifest.json`;
  - `cycles/<c>/status.yaml` (stages run) and `approvals.yaml` (gates).
  The Dec-26 regression (`stage0/regress_dec26.md`) reproduces the hand-frozen Metal/Realty files: workbook 200,145 cells, ROE lag 4/4 years, hard checks 55/55, PPT 25/25 and QS 47/47 files byte-equal, concall coverage identical.
- **Built 2026-12-09 (step 3), run in this order after `pull`:**
  1. `gapfill`: concall transcript + PPT from screener.in where S3 lacks the results quarter (`stage2/screener_fill.csv`; hand notes in `stage2/screener_notes.yaml`). Dec-26: 40 names checked, 9 concalls and 24 PPTs filled; quarter check on every transcript.
  2. `quarterly`: 13-quarter P&L per tier-B stock from screener.in, checked against the workbook (5.3).
  3. The coordinator runs Redash 1235 (`scidList`) and 2396 (`scids`) for all cycle scids through the Redash MCP, then `redash-freeze --file1235 <saved result> --file2396 <saved result>` (dated CSVs in `cycles/<c>/data/redash/`; no Redash key in code).
  4. `returns`: per portfolio, in `<portfolio>/rebalance_<c>/data/`: `returns_<scid>.md` (performance block: periods, drawdown, best/worst, contributors, attribution table, sub-sector medians), `returns_periods_<scid>.csv`, `returns_<scid>.csv`, `universe_returns_<scid>.csv`. REITs and InvITs are priced from DB `mcap_based_universe` (price only). Dec-26 Metal reproduces the hand-built figures exactly (−3.84% vs Nifty Metal −7.23%).
  5. `packs`: `stocks/<T>/pack.md` (verbatim evidence: workbook numbers + eligibility, quarterly P&L, returns, concall, QS rationales, brokers, PPT, news, comments, the sub-sector KPIs to mark, the candidate-status banner) and `gaps.json`; all gaps in `stage3/gaps.csv`. Packs are 20–80 KB.
- **Built 2026-12-09 (step 4): agents, skills, workflow.**
  - Briefs: `agents/lead_triage.md`, `gap_fill.md`, `stock_card.md` (card md layout with `## Lens: <portfolio>` sections + card json schema), `subsector_view.md` (Part A view before the cards, Part B rank + shortlist after), `checker.md`, `portfolio_brief.md`.
  - Rules: `config/action_rules.yaml` (mechanical rule per portfolio: Realty confirmed, Metal draft, Infra / AI & DC DRAFT).
  - Code: `review-plan` (`cycles/<c>/review/plan.json`: groups, holdings, one entry per stock with its lenses), `funnel` (`stage8/<p>/funnel.md`: un-held universe ranked within each sub-sector on workbook percentiles + QS; blocked names listed), `assemble` (scorecards from the cards), `log-decisions` (after G3: `decision_log.csv`, `thesis_register.csv`, rebalance date into `inputs.yaml`).
  - Workflow `.claude/workflows/rebal-review.js`, args `{plan, mode, portfolios, tickers, shortlist, card_model}`. `wave1`: each group's view, then its holding cards (checker on HOLD-REVIEW / EXIT / ADD / override / failed check, one fix round), then that group's rank + shortlist, with no global barrier. `wave2`: candidate cards + checks, then one portfolio brief per portfolio. Dry-run with stand-in agents passed.
  - Skills: `/rebal-cycle <c>` (stages 0-5 and gates G0, G1), `/rebal-review <p>` (stages 6-9, G2 between the waves), `/rebal-log <p>` (stage 10 after G3).
  - Outputs: views and ranks `cycles/<c>/stage6/<p>/`; cards `cycles/<c>/cards/<T>.md|json`; checks `cycles/<c>/checks/`; reports `<folder>/rebalance_<c>/report/`.
- **Code (deterministic, re-runnable):** one package, `lib/rebal/`, with a CLI that takes a cycle and a portfolio (planned commands below; the built ones are above):
  - `python -m rebal init --cycle 2027Q1`: check inputs, freshness audit
  - `python -m rebal universe --cycle 2027Q1 --portfolio infra`
  - `python -m rebal pull --cycle 2027Q1`: union of all tickers across portfolios; tier A/B
  - `python -m rebal gaps | packs | returns --cycle … --portfolio …`
  - `python -m rebal report --portfolio …` and `python -m rebal log-decisions --portfolio … --file decisions.csv`

  It replaces the per-tracker copies of `freshness_check.py`, `fetch_qs_s3.py`, `dump_text.py`, `build_narrative_packs.py` and `return_attribution.py`, and the ad-hoc Excel reads. Every stage writes a manifest (inputs, row counts, as-of dates), and re-running a stage overwrites only its own outputs.
- **State lives in files, not in a chat** (agreed 2026-12-08):
  - each cycle has `cycles/<c>/`, with `status.yaml` (stages done, gates signed, agents run, failures) and `approvals.yaml` (gates);
  - any new chat starts with `/rebal-cycle <c>`, reads `status.yaml` and carries on from there;
  - the main chat only coordinates (runs code, starts agents, checks gates). It never reads packs or cards itself.
- **Agents (judgement only).** The work is split by stock and grouped by sub-sector (agreed 2026-12-08):

  | Agent | How many | Reads | Writes |
  |---|---|---|---|
  | **Lead triage** (stage 1) | one per review group | the group's one-line lead table (description excerpt, rank, hard checks, key numbers) | in / out / ask-manager per lead, with a reason |
  | **Gap fill** (stage 3) | one per batch of gaps | the gap list | filled values with source and date |
  | **Stock** (stages 7–8) | one per stock | only that stock's pack: workbook row, concall, broker, PPT, QS, news, last card, thesis line, its sub-sector KPIs and nudges | the stock card (fixed template, `.md` + `.json`) |
  | **Sub-sector** (stage 6) | one per review group | the group's cards, macro indicators, lead table | sub-sector page: macro view, KPI comparison, ranking, which candidates get a full card |
  | **Checker** | only on HOLD-REVIEW, EXIT and ADD calls | the card plus its source files | pass/fail on citations, numbers, evidence grades |
  | **Portfolio** (stage 9) | one per portfolio | sub-sector pages, holding cards, performance block, review triggers | the decision-first brief |

  - **Why the stock is the unit of work:** a sub-sector agent reading raw packs for 10+ stocks runs out of context; ten 1–2 page cards fit. Failed agents are re-run alone.
  - **Overlap stocks get one card:** a shared facts section, then one short lens section per portfolio (e.g. KEI: "T&D and C&W cycle" for Infra, "DC share" for AI & DC). Both portfolios' sub-sector agents read the same card.
  - **Two waves:** wave 1 = full cards for every holding. Code then screens candidates (rank cap, hard checks; failures listed, not hidden); the sub-sector agent picks a few per group from the lead table; wave 2 = full cards for that shortlist only.
  - **Review groups** (small sub-sectors merged so one agent covers about 5–15 seed names) are in each sector config under `review_groups`.
  - **Briefs:** every agent type has one fixed brief with its output template in `agents/` (`lead_triage.md`, `gap_fill.md`, `stock_card.md`, `subsector_view.md`, `checker.md`, `portfolio_brief.md`). An agent's whole context is its brief, the configs and the file paths to its data. It returns only "done, output path, flags".
  - **Models:** stock, triage and gap-fill agents can run on a cheaper model; sub-sector, checker and portfolio agents on the strongest.
  - **Size (estimate):** Infra about 30–35 cards, 9 sub-sector agents, 1 portfolio agent; all four portfolios about 90–110 cards a quarter.
- **Skills:**
  - `/rebal-cycle <cycle>` runs the code stages 0–5 and stops at each gate;
  - `/rebal-review <portfolio>` runs stages 6–9 by starting a saved workflow script (fan-out of the agents above). If it breaks halfway, it resumes without redoing finished cards;
  - `/rebal-log <portfolio>` runs stage 10.
- **Gates** live in `cycles/<c>/approvals.yaml`. A stage after a gate will not run until you sign the gate; you can review and sign from any chat.
- **What carries over between quarters** (the only things besides `inputs.yaml` that differ each cycle): `thesis_register.csv`, `decision_log.csv`, the previous cycle's frozen extract (new vs repeat hard-check fails), last cards (watch items), `universe.csv`.
- **Dec-26 is the setup quarter for Infra and AI & DC:** write the first theses, approve the first universe, settle the TD Power, KRN and Black Box exceptions. From Mar-27 every quarter is the same job.
- **Ground rules carried over:**
  - read-only DB;
  - never edit `.xlsm` files;
  - never print credentials;
  - Excel is read with `python -I` + openpyxl (read-only, data-only), with headers looked up by name;
  - Drive copies only after agreement;
  - no weights;
  - every number has a source and date;
  - conflicts are flagged, not silently resolved;
  - `CLAUDE.md` and `AGENTS.md` are kept in sync.

---

## 7. Metal and Realty: proposed changes (optional)
They already work. To run them on the shared engine:
1. Move their sub-sector KPI and mark tables from `CLAUDE.md` into `config/sectors/metal.yaml` and `realty.yaml`. `CLAUDE.md` keeps only portfolio-specific rules.
2. Take numbers from the workbook extract (with recomputed ROE) instead of separate DB pulls. Realty REITs and InvITs keep their IR and data-bank sources.
3. Start each one's `thesis_register.csv` from the Dec-26 cards, and `decision_log.csv` from the Dec-26 decisions once you make them.
4. Metal's rules are still DRAFT (open questions M1–M7). Sign-off is needed before Mar-27.

---

## 8. Build order (once section 9 is answered)
1. **DONE 2026-12-08.** `lib/rebal`: inputs check, workbook extract (with the ROE fix), freshness and pull. Tested on the Dec-26 inputs: reproduces the Dec-26 frozen files (section 6).
2. **BUILT 2026-12-08, awaiting G1.** Infra and AI & DC universe files from the approved sector configs (G1 on the Dec-26 workbook); see 5.1.
3. **BUILT 2026-12-09.** Gaps (with the screener.in pilot), packs and returns; see the "Built 2026-12-09 (step 3)" block in section 6.
4. **BUILT 2026-12-09.** The six agent briefs in `agents/` (section 6) with their output templates, and the `/rebal-*` skills and the review workflow script; see "Built 2026-12-09 (step 4)" in section 6. **Open before the trial:** the Infra / AI & DC action rules in `config/action_rules.yaml` are DRAFT.
5. Trial: stock-card agent + checker on 3 holdings per new portfolio; tune the template; then everything.
6. Port Metal and Realty to the configs (with their own `review_groups`). Seed the thesis registers and decision logs.

---

## 9. Decisions

### Answered 2026-12-08
| # | Decision |
|---|---|
| D1 | No filtering on sector tags. Sub-sectors are defined by hand with seed members, then discovered each cycle by the agent (5.1). Clustering is not a dependency. **Open: sign-off on the sub-sector lists themselves.** |
| D3 | Benchmark = Nifty 500 for Infra and for AI & DC. |
| D4 | The rank for the ≤ 1000 cap is `mcap_rank_trading_universe` from the mf_2_5 file. |
| D5 | Only `mf_2_5_non_model` is used; `model_final` is dropped. |
| D6 | screener.in may be scraped; no login needed. |
| D7 | Maximum of 15 stocks, always, for every portfolio. |
| D8 | A stock may get different calls in two portfolios when the reason is theme fit; a business-quality exit is flagged in the other portfolio. |
| D9 | Netweb is shown and marked HOLD-REVIEW for failing the model's liquidity hard check. |
| - | S3 is the primary source for concall, broker, PPT and QS, selected by quarter folder; SQL is the fallback. News stays on SQL. |
| - | Every decisions page opens with portfolio vs benchmark performance. |
| D1b | Sub-sector lists signed off 2026-12-08: Infra with power exchanges/trading (IEX, PTC) excluded; AI & DC as drafted. Seed members still pass G1 when `universe.csv` is first built. |
| D2 | AI & DC theme fit by evidence matching (agreed 2026-12-08): hold only names where DC is a material and evidenced part of the business (disclosed DC revenue or order share, DC capacity in MW, or named DC orders), re-checked each quarter. Every evidence grade needs a quoted DC passage with source (`config/sectors/ai_dc.yaml` → `evidence_grades`). |
| D9b | Review triggers confirmed 2026-12-08: failing any of the 7 hard checks or `summary_data_check_pass` triggers a dedicated review (`config/review_triggers.yaml`). |

### Still open
None. Next step is the build (section 8).

### Superseded proposals (kept for the record)
| # | Decision | Recommendation |
|---|---|---|
| D1 | **Infra boundary.** Core = power (generation, renewable IPPs, transmission), electrical equipment, cables, EPC, roads, rail, ports, airports, cement. Adjacent = capital goods, gas pipelines, water, telecom towers. Excluded = logistics, pipes (Metal covers them), defence shipyards, consumer electricals, telecom services, oil refining, hospitals and airlines, even though some are in the Nifty Infrastructure index. | Core + adjacent in the universe; holdings mostly from core |
| D2 | **AI & DC theme fit.** Each name gets a data-centre exposure tier: Pure play / High / Medium / Low, from DC share of revenue or orders and explicit DC orders or capacity. Holdings must be Medium or better; Low only with dated DC orders. | as stated. Bharti, Siemens and Cummins need their tier evidenced each quarter |
| D3 | **Benchmarks.** Infra: Nifty Infrastructure. AI & DC: there is no direct index. | Nifty 500 as the market benchmark, plus an equal-weight basket of the approved AI & DC universe as the theme benchmark |
| D4 | **Which rank decides the ≤ 1000 cap.** It is ≤ 1000 for all four portfolios, but the sources disagree at the edge: RATNAVEER is 925 in the DB, 1005 on workbook `mcap_rank` and 970 on `mcap_rank_trading_universe`. | Use the workbook's `mcap_rank_trading_universe` (the model's own rank) and flag names within ±50 as boundary |
| D5 | **Which model run** each cycle (Dec-26: `mf_2_5_non_model` vs `model_final`, which differ on MF cut-off) | `mf_2_5_non_model` for numbers and eligibility; show `model_final` beside it |
| D6 | **screener.in**: OK to scrape? Is a login available? | 5-name pilot first; Tickertape as fallback (finlens has no data beyond S3/DB) |
| D7 | **Stock-count limits.** Realty's rule is fewer than 15. Infra holds 15 today and AI & DC holds 14. | a maximum of 15 for both new portfolios |
| D8 | **Overlap policy**: may one stock have different calls in two portfolios? | yes, if the reason is theme fit; a business-quality EXIT in one portfolio is flagged for the other |
| D9 | **Netweb (AI & DC holding)** fails the model's hard checks: liquidity, 88.1% of days traded vs the 90% cut-off. It also fails 3-year NI CAGR (no data) and value score. Do tracker/theme portfolios follow the model's hard checks? | treat as for Realty/Metal: show it and treat as HOLD-REVIEW |
