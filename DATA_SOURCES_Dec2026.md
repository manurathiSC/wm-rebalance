# DATA_SOURCES_Dec2026 - where to find each data point for the **Dec 2026 rebalance only**

For the agent reviewing a tracker or non-model smallcase in the **Dec 2026 rebalance** (results quarter Q2 FY27). Look up the data point you need in section 1, then read the entry for that source in section 3. Tracker-specific rules (theme boundary, mark rules, report layout) stay in each tracker's own `CLAUDE.md` / `PLAN.md`; this file only says **where data lives, how fresh it is, and what trips people up.**

**Scope: this quarter only.** File names, as-of dates, cut-offs and "what is stale" below are a snapshot taken on 2026-12-07 while doing SCTR_0010 Realty. They will not hold for Mar27: next quarter's files, runs and gaps will differ, so build a fresh version then (the source *types* in section 3 are a starting point). Re-verify a source before relying on a number that matters.

## 0. Ground rules (apply to every source)
- **Every number carries a source and an as-of date.** First step of every run: a freshness audit (section 5).
- **Read-only.** Never write to the DB, never edit the `.xlsm` workbooks, never print credentials. Copy outputs to Drive only after the manager agrees.
- **Freeze every pull** into the tracker's `rebalance_<YYYY>Q<n>/data/` with the pull date. Sources get reloaded and replaced (`rebal_data_bank` dates, Drive files).
- **Flag conflicts between sources; do not silently pick one.**
- Use only facts found in a source. Blank + "no source" beats an invented value.
- **Excel files:** read with `python -I` and `openpyxl` (`read_only=True, data_only=True`). `data_only` returns the values cached at the last Excel/add-in refresh, so check the sheet's own date cell. Look columns up **by header name, never by position** (positions differ between runs). Big files (15-20 MB) take minutes.
- The manager decides. We suggest add / hold / remove and **never suggest weights.**

## 1. "I need X" -> go here

| Data point | Primary source | Cross-check / fallback |
|---|---|---|
| Scid <-> smallcase name | `C:\Users\manur\.claude\reference\smallcase_scid_map.csv` (global `~/.claude/CLAUDE.md`) | - |
| Constituents and weights, full rebalance history | Redash **1235** (`scidList`) | DB `smallcase_meta` (current), `sc_holdings_drifted_weight` |
| Daily index / return since last rebalance | Redash **2396** (`scids`) | DB `smallcase_series`; `return_data` (per ticker) |
| Benchmark index (Nifty Realty, etc.) | finlens `get_index_prices` | Tickertape `in_index_*` |
| Market cap, `mcap_rank` (rank <= 1000 rule) | DB `rebal_data_bank` (universe ~3,000) | Data bank workbook (REITs), finlens `get_shareholding_data` |
| GICS sector / sub-industry | DB `rebal_data_bank` | `securities_universe_*.xlsx`, model files (`GICS Sub industry_eikon`) |
| Annual fundamentals (margins, ROE/ROCE, D/E, FCF, growth) | DB `rebal_data_bank` | Data bank workbook `Data board`; finlens `get_fundamentals` |
| Latest-quarter P&L (revenue, EBITDA, PAT) | company PPT JSONs (`wm-quaterly-ppt`), finlens `get_earnings_data` | company IR / NSE / BSE filings; `Quarterly results_*.xlsx` (check period per sheet) |
| Last 4 / 17 quarters of net income (non-REIT) | model workbook `data_dump_model`: `prev_4_net_income`, `prev_17_net_income` | PPT JSONs |
| REIT market cap, rank, liquidity, eligibility | model workbook `model_values` | Data bank workbook `Data board` / `Main board` |
| REIT KPIs (NOI, DPU, occupancy, LTV, leasing) | REIT IR pages (databook, press release, transcript) | finlens; PPT JSONs (check deck type) |
| **Eligibility hard checks and issue comments** (section 4) | model workbook `model_values` | - |
| Liquidity / ADTV | model `avg_liq_in_cr` + `liq_*` columns | DB `liquidity_check.avg_liq_in_cr`; finlens `get_liquidity_profile` |
| ASM / GSM | model `asm_flag`, `gsm_flag` | `ASM stocks.xlsm`, `GSM stocks.xlsm`; finlens `get_surveillance_status` |
| Negative list / exclusions | `Negative list.xlsm` (one tab per quarter) | DB `negative_list_raw_data` (filter `rebal_date`) |
| Promoter pledge, shareholding | model `promoter_pledge_flag`, `pledged_shareholding_pct_t` | finlens `get_shareholding_data`; Tickertape `in_stock_ownership_read`; `shareholding_*.xlsx` |
| QS (AI quality score) | **S3** `aiQSPanel_output` (section 3D) | DB `company_qs_latest` (lags) |
| **Management narrative: call summary, positives, negatives** | DB `concall_data` (`summary`, `possum`, `negsum`), frozen by `dump_text.py` as `### Summary / ### Positives / ### Negatives` | finlens `get_source_data(source='concall', facets=summary,positive,negative)`; transcript PDFs for names with no DB call |
| **Street thesis, catalysts, risks, valuation basis** | frozen broker text (`broker_report_content`): recommendation rationale, catalyst and risk lines, valuation exhibit | finlens `get_source_data(source='broker')`; broker PDFs |
| **QS evidence** (investment hypothesis in short form) | S3 `aiQSPanel_output/{TICKER}/combined/score_<as_of>.json` key `rationales`: `mgs` management, `rss` call risks, `bos` brokers' opinion, `brs` brokers' risks, `nps` / `nns` news; plus score vs previous | DB `company_qs_latest` (score only, lags) |
| WB score | DB `company_wb_latest` | not available in Dec26 |
| Quant-model scores (quality, STG, LTG, value, momentum, RS) | model `Scores` section | `quality_score_*_rebal.xlsx` |
| Broker ratings, target prices, reports | DB `broker_report_*`; finlens `get_broker_data` | `Reports\*.pdf`; model `buy_ratio` etc. |
| Concall text | DB `concall_data`; finlens | LSEG transcripts in `Reports\` |
| News | DB `news_themes`; finlens `get_news_data` | cockpit `/news` |
| Mutual-fund holding | finlens `get_mf_holdings`; model `num_mfs_holding` | data bank workbook `Mutual fund holding %` |
| Which other smallcases hold the stock | model `drifted_weight_details`, `SCID present in`, one column per scid | Redash 1235 for each scid |
| Last quarter's rationale and watch items | previous `rebalance_<q>/report/` ("Next quarter" block of each card) | Drive tracker folder; `trackerSC\rationale_review\` |
| Manager's comments on a stock | DB `company_comment` (read only) | cockpit `/api/companies/<sid>/comments` |

## 2. Quick start (Dec26)
1. Open the Dec 2026 Drive support folder (section 3E) and list it by modified date; new files may have landed since 2026-12-07.
2. Run the freshness audit (section 5); report what is stale before building anything.
3. Pull and freeze: Redash 1235 and 2396; DB universe; model workbook rows for every holding and candidate; QS from S3; PPT JSONs; filings.
4. Report the eligibility columns (section 4) for every stock, holdings and candidates.
5. Write the decision pack in the tracker's layout.

## 3. Source catalogue

### A. Cockpit Postgres (primary quantitative source)
- **Access:** read-only. Credentials are the `PG_PRICE_*` variables (`HOST, PORT, DBNAME, USER, PASSWORD`) in `C:\Users\manur\Repos\wm-aiReports\.env`. Use `psycopg2`, `set_session(readonly=True)`, `set statement_timeout`. Never print credentials.
- **Tables:** `smallcase_info`, `smallcase_meta`, `smallcase_series`, `sc_holdings_drifted_weight`, `rebal_data_bank`, `return_data`, `broker_report_documents` + `broker_report_content` (filter `processing_status='completed'`), `concall_data`, `news_themes`, `negative_list_raw_data`, `company_qs_latest` / `company_wb_latest` (views), `liquidity_check`, `company_comment` (the only one the app writes to; do not write).
- **`rebal_data_bank` (checked 2026-12-07):** 196 columns, one row per stock per `rebal_date`, ~3,000-3,100 rows each. Latest date 2026-12-04 (3,067 rows, loaded 6-Dec).
  - Filter by `rebal_date` and set a timeout; the table is large and slow.
  - **Dates get replaced on reload** (30-Nov became 2-Dec). Freeze pulls.
  - Developers only; **no REITs.** Find REITs by ISIN security-type code `25` (characters 8-9) across tables.
  - Annual series end FY26 (31-Mar-2026); no FY27. The latest balance-sheet fields (`..._fi0_date`) read 2026-09-30 for the Dec26 realty names.
  - **No quarterly P&L columns** (revenue is annual only). Get Q-results from PPTs / finlens / filings.
  - Sparse (< 50% filled): the `fi-1` prior-period fields, FCF and EPS estimates 2025-2029, broker ratio fields (~900 of 3,067). `announce_date_to_rebal_date_delta` and `target_date_to_announce_date_delta` are empty.
  - `mcap_rank` here is the rank the "<= 1000" rule uses (see section 6).
  - **Debt and net debt (checked 2026-12-09):** `total_debt_outstanding_<Y>` is total borrowings at FY-end only (latest 31-Mar-26); latest cash `cash_and_st_investments_fi0` is 30-Sep-26. Net debt = FY-end debt − the cash field with the **same date** (usually `fi-2`); never FY debt − Sep cash. `AE+Stdebt+Ltdebt_fi0` is a current-liabilities item, not debt. Frozen by `rebal.py db-freeze`.
  - **No P/E column** and only ~12 snapshots (Aug-Dec 2026): no own-history P/E from here. `eps_2022..2026` + `eps_actvalue_ltm` give P/E on 5-year average EPS.
- **`stock_funda_data_qtr` / `stock_funda_data_ann`:** very old tables; do not use (manager, 2026-12-09).
- **`concall_data.broadcast_time`** is the transcript filing date, not the call date (2-5 days later).

### B. Cockpit JSON API
`http://10.30.5.236:8507` (office network / VPN; goes down at times). Endpoints: `/api/smallcases/<scid>`, `/api/smallcases/<scid>/companies/<ticker>`, `/api/companies/<ticker>/concalls?sid=`, `/broker?scid=`, `/news?scid=`, `/api/companies/<sid>/comments?scid=`. Sections can be stale (Dec26: QS/WB, performance series, REIT concalls), so check the as-of of each.

### C. Redash (first basic check, any scid)
Via the Redash MCP (`mcp__redash__execute_parameterized_query`, `maxAge: 0`). Full recipe is in the global `~/.claude/CLAUDE.md`.
- **1235** "Rebalance history by scid", param `scidList`. Fields `scid, date (YYYY-MM-DD), sid, ticker (BSE ticker), name, ISIN, weight (fraction), skipped, availableDate`. Oldest first.
- **2396** "scid Historical Indices", param `scids`. Fields `_id.scid, _id.date (YYYY/MM/DD), index`. Newest first; may start later than inception and lag a day.
- Results are large and saved to a file by the MCP; parse with `python -I` (path `result.query_result.data.rows`).

### D. QS from S3 (source of truth for QS)
`s3://wm-sagemaker-data/aiQSPanel_output/{TICKER}/combined/score_<as_of>.json`. AWS profile `682914319924_WmReadOnlyPermissionSet`; run `aws sso login` if the token expired. Always report `na_dimensions` (how many of 6 dimensions scored) and `caps_applied`, **and read the `rationales` per dimension: they are the call's positives and negatives, the brokers' thesis and risks, and the news in one place**; a QS built on 2 of 6 dimensions is not comparable with a full one. The realty tracker has `scripts/fetch_qs_s3.py`.

### E. Drive: "Rebalance support" folder, Dec 2026 (this quarter's working files)
Folder: `G:\.shortcut-targets-by-id\0B7f_UMMZHM_JNXljMVVXY2VPcHM\Investment Research_N\Smallcases\Rebalance support\Dec 2026\`. The manager drops the quarter's files here. Contents as checked 2026-12-07:

| File | As of | What it holds | Notes |
|---|---|---|---|
| `summary_data_<ts>_model_final.xlsx` | model date **2026-12-02** | The eligibility + scores table: ~1,200 stocks x ~165 columns on sheet `model_values` | **Freshest run; use this first.** Header at row 5, band names row 4, cut-offs row 3, "passing cases" row 2. REITs included (Embassy, Bagmane, Mindspace, Brookfield, Nexus, KRT). |
| `summary_data_2026-12-03_mf_2_model.xlsx` | 2026-11-20 | Same model, MF cut-off 2 | Not opened in detail. |
| `summary_data_2026-12-03_mf_2_5_non_model.xlsx` | 2026-11-20 (prices to 2-Dec) | Same model, MF cut-off 2.5; sheets `model_values`, `model_formula`, `data_dump_model` (582 raw columns) | Older than `model_final`. `data_dump_model` has the quarterly net-income lists. |
| `Rebalance data bank.xlsm` | Data board **2026-11-27** | `Main board` (RIC, market cap, industry group), `Data board` (~186 fields), promoter holding, MF holding, PSU list, `Qualiy_Score` | **Has REITs with market cap and fundamentals** (the DB lacks them). Older than the DB's 4-Dec. |
| `Quarterly results_Naveen.xlsx` | saved 5-Dec | Quarterly revenue / profit YoY by sheet (`Industrials`, `Consumption`, `Banks`, `Others`, `All Others`, `Auto Tracker`, `Spl Chemical`) | **Period differs per sheet.** Realty rows in `All Others` are Jun-2026 vs Jun-2025 (Q1 FY27, **not** Q2). `Others` / `Consumption` read Sep-2025. Check `Period end date` before using. |
| `Negative list.xlsm` | Dec 2026 | Tab per quarter (`Dec2026`, `Sep2026`, ...), plus `Universe` and `Rating and MF sort` | Screen flags, not fundamentals. |
| `ASM stocks.xlsm`, `GSM stocks.xlsm` | 28-Nov | Surveillance lists | Searched by company name only; confirm tickers you care about. |
| `securities_universe_2026_11_28.xlsx` | 28-Nov | Full securities universe with GICS and business descriptions; sheet `Permitted to Trade Category` | Cross-check for the universe and PTT. |
| `quality_score_dec_2026_rebal.xlsx` | Dec 2026 | Quant-model quality score (sheets `Current`, `Raw`, `Format`) | **Not the `aiQSPanel` QS.** REIT rows are partial. |
| `shareholding_2026_12_01_Sept26.xlsx`, `shareholding_2026_09_01_June26.xlsx`, `Shareholding_BSE.xlsm` | Sep-26 / Jun-26 | Shareholding patterns | Not opened. |
| `Balance sheet strength_Banks_Dec2026.xlsx` | 28-Nov | Bank balance-sheet strength | Not opened. |
| `Reports\*.pdf` | Oct-Dec | Broker notes and LSEG call transcripts, named `<RIC>-<date>-<broker>-...`; `DONE_` prefix means already processed | Dec26 set covers autos, chemicals, FMCG; **none for realty.** |
| `Notes_Dec26.gdoc` | 7-Dec | Manager's notes | A Google Docs shortcut; cannot be read from the file system. Use the Google Docs connector or ask the manager. |

### F. Drive: tracker folders
`...\Smallcases\Sectoral indices smallcase\SCTR_00xx <Name>\` holds each tracker's workbooks, rebalance CSVs and rationale review CSV (for example `Realty_SCTR_0010_rationale_review.csv`). Other smallcase groups sit beside it in `Smallcases\` (Non model smallcase, Smart Beta, Third Party, etc.). The older rationale builders and CSVs for Realty / Metal / Infra live in `C:\Users\manur\Repos\trackerSC` (plain `_N.xlsm` there are copies of the Auto tracker; the real workbooks are `*_N_Mar26.xlsm`).

### G. finlens MCP (`mcp__plugin_finlens_ConcallSearch__*`)
Concall, presentation and broker text, prices, index prices, shareholding, surveillance, liquidity, eligibility, MF holdings, factor scores. Best for anything the DB lacks, above all REIT KPIs. Check the quarter coverage with `discover_data` before assuming a Q2 call exists (Prestige had none for Q2 FY27 on 2026-12-04). If it is down, `scripts/dump_text.py` in the realty tracker freezes concall / broker / news text from the DB.

### H. Tickertape MCP (`mcp__claude_ai_Tickertape_Beta__*`)
Resolve the SID first (`in_resolve_sid_read`), then `in_stock_overview_read`, `in_stock_ownership_read` (holdings, pledge), `in_stock_analysis_read` (scorecard, red flags), `in_index_*`. Useful as an independent cross-check (used to confirm Oberoi's pledge).

### I. Investor presentations and filings
- **PPT pipeline:** `C:\Users\manur\Repos\wm-quaterly-ppt` (output `output/<TICKER>/<QnFYyy>/PPT_*.json` + `Metadata_*.json` with doc_id and source_url), loaded to S3 and the finlens index by `C:\Users\manur\Repos\wm-s3Vector`. Freeze the quarter's files into `data/ppt/` with an index CSV; cite doc_id + page.
- **Check deck type before citing as results:** investor-day decks get tagged as results decks (KRT, NXST, HORIZONIND in Dec26).
- **Filings:** company IR pages and NSE / BSE (BSE archive path `xml-data/corpfiling/AttachHis/`). NSE / BSE may block automated access; IR pages work. Freeze under `data/filings/<TICKER>/`. Look here before marking a name STALE.

## 4. Eligibility checks: report for EVERY stock in any tracker (manager, 2026-12-07)
Source: the model workbook, sheet `model_values` (use `model_final`, newest). Show these columns next to every holding and every candidate, with the comment text, not only a count:

| Section | Columns |
|---|---|
| Eligibility hard checks | `trading_on_<date>`, `ptt_fail`, `asm_flag`, `gsm_flag`, `liquidity_check_pass`, `promoter_pledge_flag`, `mf_sdp_check_all_cap` |
| Eligible | `summary_data_check_pass` |
| Eligible fail reasons | `summary_data_check_fail_comment` |
| All issues | `count_of_all_checks_failing`, `fail_comment_merged` |

- **Reading the flags:** 1 = pass / clear, 0 = fail / flagged (the "passing cases" row at the top counts passes per check; the 0s coincide with real breaches). Confirm for `ptt_fail`, `asm_flag`, `gsm_flag`. `ptt` is probably "permitted to trade" (the universe workbook has a `Permitted to Trade Category` sheet).
- `summary_data_check_pass` reflects the hard checks. `fail_comment_merged` also lists soft score items (quality, STG, value, growth CAGR vs cut-off) that do not flip the pass flag.
- **REITs:** several measures (`sdp_gt100`, `roe`, `fwd_pe_1y`, net-income CAGR) read "nan" because the model cannot compute them. `count_of_all_checks_failing` is therefore high (17-21) for REITs. Treat "nan" as missing data, not a failed test.
- Each file's `date` and `trading_on_<date>` differ; state both. The flags and cut-offs change between runs (the MF cut-off was 2 in `model_final`, 2.5 in the `mf_2_5` variant), so name the file you used.
- **Dec26 realty read (model_final, 2-Dec):** hard-check fails are Lodha (MF-SDP), Brookfield India REIT and Nexus Select (promoter pledge); all others clear; no ASM / GSM among the 13 realty tickers checked.

## 5. Freshness audit (Dec26)
The results quarter behind this rebalance is **Q2 FY27 (period ending 30-Sep-2026).** Mark a source STALE when its as-of is before that quarter. What was current on 2026-12-07:

| Source | As of | Q2 FY27 present? |
|---|---|---|
| DB `rebal_data_bank` | 2026-12-04 | balance sheet yes (fi0 = 30-Sep-26); annual P&L to FY26 only; no quarterly P&L |
| Model workbook `model_final` | 2026-12-02 | eligibility and scores yes; REIT fundamentals blank |
| Data bank workbook | 2026-11-27 | REIT fundamentals present; check field dates (one Bagmane date field read 2025-03-31) |
| Quarterly results workbook | saved 5-Dec | realty rows are Q1 FY27, **no** |
| QS (S3) | per ticker `as_of` | check `as_of` and `na_dimensions` |
| WB | n/a in Dec26 | not available |
| Cockpit performance series | ended 2026-10-19 on 1-Dec | stale |
| PPTs | per ticker | check the deck type and quarter; some names Q1 only |

## 6. Cross-source gotchas
- **Two different mcap ranks.** `rebal_data_bank.mcap_rank` (about 3,000 names) is what the "<= 1000" rule uses. `mcap_rank_trading_universe` in the model files is a rank within the ~1,200-name tradable universe. Do not mix them or apply the rule to the wrong one. Embassy is 239 on the model basis.
- **Tickers:** Redash 1235 `ticker` is the BSE ticker; the model and data bank use RICs (`DLF.NS`); finlens and Tickertape use their own ids (resolve SIDs first).
- **`rebal_date` replaced on reload** (DB) and Drive files are overwritten; the candidate universe CSV from 2-Dec was already behind the DB's 4-Dec snapshot.
- **QS is not "Quality score".** QS = `aiQSPanel` (S3, 6 dimensions). The `quality_score` column in the model and the `quality_score_*_rebal.xlsx` file are the quant model's score.
- **"Quarterly results_Naveen.xlsx"**: different sheets cover different quarters; never assume Q2.
- **Broker tags:** a DLF report dated 2026-10-18 was tagged `Q2FY26` (probably `Q2FY27`); check period tags.
- **Model variants:** `mf_2_model`, `mf_2_5_non_model` and `model_final` are different runs; pick by date and cut-off and say which.
- **Derived quarterly net income:** `prev_4_net_income` appears to hold the last four quarters (announcement dates for DLF and Godrej are in October, which suggests Q2 is included); decode and confirm before quoting.

- **`pe_median` is the GICS industry-group median P/E** (25 groups, one value each; period not confirmed), not the stock's own history; `pe_median_dist` = pe / pe_median − 1 (2026-12-09).
- **Net debt dates:** DB debt is FY-end, DB cash is Sep-26: match the dates (see 3A). A Sep-26 net debt comes from the company's half-year balance sheet.

## 7. Shelf life
- Valid for the Dec 2026 rebalance only. If the manager adds or replaces a file during this cycle, edit the matching row in section 3E and note the date.
- Do not carry the file names, dates, cut-offs or Dec26 findings into Mar27; rebuild from the live sources then.
- Trackers working from this file in Dec26: `realty_tracker/` (SCTR_0010), `metal_tracker/` (SCTR_0008, plan only).
