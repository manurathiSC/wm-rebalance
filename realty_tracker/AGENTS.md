# realty_tracker (AGENTS.md) - quarterly rebalance review for SCTR_0010 Realty Tracker

> **Keep in sync:** `CLAUDE.md` and `AGENTS.md` in this folder carry the same content. Change both in the same step; the only difference is the line naming the other file.
> Sibling file: `CLAUDE.md`.

## What this folder is
Every rebalance (Mar, Jun, Sep, Dec) the manager reviews the Realty Tracker smallcase (scid `SCTR_0010`):
1. **Holdings review** - for each current stock, how it did last quarter on price and on fundamentals, why, whether it delivered on last quarter's watch items, and a HOLD / HOLD-REVIEW / EXIT suggestion.
2. **New candidates** - is the stock eligible for the realty theme, then how it compares with the weakest holding.
3. **Automation** - the repeatable parts run as one pipeline per quarter; judgement stays with the manager.

The manager makes the final decisions. We suggest; we never decide.

## Confirmed decisions (2026-12-01)
- Output is **add / hold / remove only. Never suggest weights** (the weighting model sets them).
- Eligibility: **market-cap rank <= 1000** (`rebal_data_bank.mcap_rank`) is the hard cut-off. Liquidity has no threshold, but **show liquidity numbers (ADTV etc.) for every new addition**.
- Basket size: no fixed target; **fewer than 15 stocks** is the ideal.
- REIT sleeve is **not fixed** (it was ~41% after Sep26).
- Benchmark: **Nifty Realty**.
- Theme boundary: developers (residential / commercial / mall operators), listed office / retail REITs, and the GICS "Real Estate Operating Companies" names: coworking (WeWork India, Smartworks, Indiqube), industrial parks (Horizon Industrial Parks), student housing (Elevate Campuses) and Nesco, all **in scope** (confirmed 2026-12-01). Aditya Birla Real Estate (ABREL) is in scope, "a good addition" (2026-12-03). SM REIT schemes (PropShare, BSE only, ~Rs 10 lakh a unit) are not investable.
- **Universe:** Real Estate GICS names in the latest `rebal_data_bank` date with `mcap_rank` <= 1000, plus the in-scope operating companies, plus listed REITs. REITs are not in the data bank. Find them by ISIN security-type code `25` (characters 8-9, e.g. INE0410**25**011) across DB tables, and take liquidity from `liquidity_check.avg_liq_in_cr`. Saved as `data/candidate_universe_<date>.csv`. `rebal_data_bank` dates get replaced on reload (30-Nov became 2-Dec), so freeze every pull. **Out of scope:** hospitality, data-centre developers, InvITs, contractors / EPC, building materials.
- QS and WB scores are refreshed by the manager before each rebalance; check `as_of` and flag any that are older than the results quarter.
- **QS source of truth is S3**, not the cockpit view (which lags): `s3://wm-sagemaker-data/aiQSPanel_output/{TICKER}/combined/score_<as_of>.json`, AWS profile `682914319924_WmReadOnlyPermissionSet` (run `aws sso login` if the token expired). `scripts/fetch_qs_s3.py` pulls the latest and previous file per holding. Always report how many of the 6 dimensions were scored (`na_dimensions`) and any `caps_applied`; a QS built on 2 of 6 dimensions (news only) is not comparable with a full one.
- **WB is not used in Dec26** (could not be calculated; data missing upstream; manager 2026-12-02). Use QS only.
- Bagmane Prime Office REIT (added 2026-09-16) still has no written rationale; write it in the Dec26 cycle.

## Data sources (in order of preference)
> **Dec26 cross-tracker lookup:** `../DATA_SOURCES_Dec2026.md` maps every data point to its source for this quarter's rebalance, including the Dec 2026 Drive support files (model workbook, data bank workbook, negative list). It also lists the eligibility checks (ASM / GSM, pledge, liquidity, PTT, MF-SDP, fail comments) to report for every stock. Valid for Dec26 only.

1. **Cockpit Postgres** (the DB behind the rebalance cockpit). Credentials are the `PG_PRICE_*` variables in `C:\Users\manur\Repos\wm-aiReports\.env`. Always open read-only sessions and never print credentials. Tables:
   | Table | Holds |
   |---|---|
   | `smallcase_info` | smallcase-level metadata (scid, name, created, last_rebalanced, active, ...) |
   | `smallcase_meta` | current constituents (sid, ticker, ISIN, shares, weight, segment) |
   | `smallcase_series` | index / NAV time series (`scid, daily_date, daily_index`) |
   | `sc_holdings_drifted_weight` | drifted weights, price returns, CAGR per holding per rebalance |
   | `rebal_data_bank` | fundamentals at each `rebal_date` (GICS, mcap and mcap_rank, growth, margins, ROE/ROCE, D/E, FCF, broker ratios, quote_id, RIC). 196 columns; the most heavily used table. **Has developers only, no REITs** (as of Nov 2026). |
   | `return_data` | returns per ticker (1M, 3M, 6M, 1Y, 2Y, 3Y, 5Y, YTD, Inception) |
   | `broker_report_documents` + `broker_report_content` | broker reports; filter `processing_status = 'completed'` |
   | `concall_data` | earnings calls (`fy_period`, `broadcast_time`, ...) |
   | `news_themes` | news themes with positive / negative / neutral |
   | `negative_list_raw_data` | negative list (surveillance and exclusions) per `rebal_date` |
   | `company_qs_latest` / `company_wb_latest` | views over `company_qs_score` / `company_wb_score` (defined in `rebalance/schema.sql`) |
   | `company_comment` | the only table the cockpit app writes to (user comments) |
2. **Cockpit JSON API** `http://10.30.5.236:8507` (needs office network / VPN; goes down at times): `/api/smallcases/SCTR_0010`, `/api/smallcases/SCTR_0010/companies/<ticker>`, `/api/companies/<ticker>/concalls?sid=<sid>`, `/broker?scid=`, `/news?scid=`, `/api/companies/<sid>/comments?scid=`.
3. **Redash (first basic check every quarter; see the global `~/.claude/CLAUDE.md`):**
   - **Query 1235** "Rebalance history by scid" (param `scidList=SCTR_0010`): full constituent and weight history since 2014 (52 rebalances to 2026-09-16). The `ticker` column is the BSE ticker.
   - **Query 2396** "scid Historical Indices" (param `scids=SCTR_0010`): daily live index of the smallcase (from 2019-01-02 = 100).
   - Dec26 pulls are frozen as `data/redash1235_rebalances_SCTR_0010_2026-12-04.csv` and `data/redash2396_index_SCTR_0010_2026-12-04.csv`.
   - SCTR_0010 returned **+9.02%** from 16-Sep to 1-Dec-2026 (384.40 → 419.07), against Nifty Realty +17.79%.
4. **finlens MCP** (concall, presentation and broker text, prices, Nifty Realty index, surveillance, liquidity, eligibility) for anything the cockpit lacks, above all REIT KPIs.
5. **Drive** `G:\.shortcut-targets-by-id\0B7f_UMMZHM_JNXljMVVXY2VPcHM\Investment Research_N\Smallcases\Sectoral indices smallcase\SCTR_0010 Realty Tracker\`: tracker workbooks, rebalance CSVs and `Realty_SCTR_0010_rationale_review.csv` (last quarter's rationale and watch items; built in `C:\Users\manur\Repos\trackerSC`).

## Hard rules
- **Every number carries a source and an as-of date.** The first step of every run is the freshness audit. Flag a section as STALE when its as-of date is before the results quarter behind the rebalance (Q2 FY27 -> Dec26, Q3 -> Mar27, Q4 -> Jun27, Q1 FY28 -> Sep27). Flag, never silently fix, disagreements between sources (cockpit vs DB vs finlens vs Redash).
- Use only facts found in a source. Leave a cell blank with confidence NONE rather than invent.
- Freeze each quarter's inputs in `rebalance_<YYYY>Q<n>/data/` so the review can be reproduced.
- Charts always have hover: a crosshair, chips with the timestamp and y-value, and a tooltip listing every series at that x.
- Do not write to `company_comment` or any DB table. Do not edit the `.xlsm` workbooks; outputs are review files the manager approves.
- Copy outputs to Drive only after the manager agrees, and never overwrite there without asking.

## Realty KPIs (why the generic cockpit columns are not enough)
Developers recognise revenue on handover (Ind AS 115), so P&L, EPS growth, ROE and FCF lag or mislead. REITs are valued on NOI and yield, not EPS.
- **Developers:** pre-sales value and YoY and against FY guidance run-rate; collections against the average pre-sales of the last ~3 years (never the same period's pre-sales; collections arrive over construction milestones) and the collection rate against receivables from sold units; cash runway (receivables + unsold stock - cost to complete); realisation per sq ft; launches done against planned (GDV); business development / land added (GDV); net debt (cash) and OCF; P&L at low weight.
- **Office / retail REITs:** NOI YoY; DPU YoY and yield; committed occupancy; msf leased and re-leasing spread; LTV and cost of debt; acquisitions.
- **Mall operators (Phoenix):** consumption growth, rental income, how fast new malls are filling up.
- **All:** return since last rebalance against Nifty Realty and the basket; contribution to return; broker rating mix and target-price changes; negative news and surveillance; liquidity.

## Developer mark rules (🟢 G / 🟡 A / 🔴 R)
Each KPI is marked against the stock's own guidance and trend, not against peers.

| KPI | 🟢 G | 🟡 A | 🔴 R |
|---|---|---|---|
| Pre-sales | H1 ≥ 45% of FY guide, or Q2 YoY ≥ +15% | H1 30-45% of guide, with the guide reiterated and H2 launches named | H1 < 30% of guide, or Q2 YoY ≤ −10% |
| Collections (lag-aware) | Growing ≥ 15% YoY, or ≥ 100% of the 3-year average pre-sales run-rate | Flat to +15%, or on track to guide | Falling YoY |
| Realisation | Up YoY | Up QoQ but down or unknown YoY | Down YoY and QoQ |
| Launches vs plan | On plan | Slips by 1 quarter, or H2 back-ended | Launches that matter for the guide pushed out of the year |
| BD / land | ≥ 60% of FY guide by H1, or clearly value-accretive additions | Some additions, but no guide or no GDV | None, or additions that raise governance concerns |
| Balance sheet | Net cash, or net debt falling | Net debt up but ≤ 0.5x equity | Net debt rising fast, or > 0.5x equity |
| Operating cash flow | Growing YoY, or on guide | Flat or unclear | Falling YoY |
| P&L (low weight) | Growing, clean | Mixed, or flattered by one-offs | Falling sharply |

- **Phoenix (mall operator):** the first three rows become consumption, retail rental and rent-to-consumption / renewal spreads. Launches becomes new-mall leasing.
- **Open rule questions (Dec26 defaults, pending the manager):**
  - When Q2 and H1 disagree on pre-sales, H1 governs (Prestige: Q2 +20%, H1 −24%, marked 🟡).
  - Collections ≥ 100% of the run-rate with near-flat YoY growth are marked 🟡, not 🟢 (Sobha).
  - If the manager confirms these, write them into the table above.
- **Proposed rewrite of three rows (2026-12-04, decision D4, pending the manager).** This follows the method in `LEARN_realty_analysis.md`.
  - **Collections:**
    - Lag ratio = H1 collections × 2 ÷ average pre-sales of the last 3 FYs. Judge it against the company's own last-FY ratio, because levels differ by payment plan.
    - 🟢 if the lag ratio is ≥ 95% of its own last-FY level, collections are growing YoY, and the collection rate (collections ÷ receivables on sold units) has not fallen 2 quarters running.
    - 🔴 if the lag ratio is < 90% of its own last-FY level **and** collections are falling YoY.
    - 🟡 otherwise.
  - **BD / land:**
    - 🟢 if H1 GDV added is ≥ 1x H1 pre-sales, or ≥ 60% of the FY guide, or the additions are clearly value-accretive.
    - 🟡 if there are some additions, but < 1x pre-sales and no guide, or GDV is not disclosed.
    - 🔴 if there are none, or they raise governance concerns.
    - Always record the deal type (outright / JDA / JV / revenue share) and land cash spent; these are not marked.
  - **Operating cash flow:** mark on **H1 cash after land** (company OCF before land minus land/BD spend), and state each company's interest and tax basis.
    - 🟢 if it is positive and not lower YoY.
    - 🟡 if it is negative while pre-sales are growing (that is land investment), or positive but lower YoY.
    - 🔴 if it is negative while pre-sales are falling, or OCF before land is down > 25% YoY.
  - **Effect on Dec26:** Godrej OCF 🟢 → 🟡; Sobha OCF 🔴 → 🟡. No other marks and no calls change.

## REIT mark rules (🟢 G / 🟡 A / 🔴 R)
Each KPI is marked against the REIT's own trend and guidance, and against the thresholds below. A star (*) means the mark rests on stale data (an older quarter); "n/d" means not disclosed in any source.

| KPI | 🟢 G | 🟡 A | 🔴 R |
|---|---|---|---|
| NOI YoY | Headline ≥ +10%, and same-store / like-for-like ≥ +7% where disclosed | +3% to +10%; or headline ≥ +10% but same-store +3% to +7% | < +3%, or falling |
| DPU YoY | ≥ +8% | 0% to +8% | Down YoY (a DPU cut) |
| Distribution yield (latest quarterly DPU × 4 ÷ price; valuation, low weight) | ≥ 6.5% | 5.5%-6.5% | < 5.5% |
| Occupancy (committed where reported) | ≥ 93% and flat or up YoY | 88%-93%; or down 1-3 pp YoY | < 88%; or down > 3 pp YoY |
| Leasing & re-leasing spread | Spread ≥ 10% (or, with no spread reported, new-lease premium to market ≥ 5%), and leased area held or rose QoQ | Only one of the two; or quarterly volume / spread not disclosed | Negative spread; or leased area down > 1 pp QoQ |
| Balance sheet | LTV ≤ 30% and average cost of debt ≤ 7.5% | LTV 30%-35%; or cost 7.5%-8%; or either not disclosed | LTV > 35%; or cost > 8% |
| Growth (acquisitions / pipeline) | An accretive acquisition closed, or a pre-leased delivery, in or just after the quarter, plus a named pipeline | Pipeline only; no execution in the quarter | Dilutive deal; pipeline cut; related-party terms questioned |
| Guidance | FY guide reiterated or raised, with H1 ≥ 45% of FY | No FY guide (or long-range targets only) | Guide cut |
| Price vs REIT sleeve (since rebalance; context) | ≥ +2 pp | −2 to +2 pp | ≤ −2 pp |
| News & brokers (context) | No negative item; brokers positive | Minor or closed negative item; Hold, or coverage stale | Open material negative event; downgrade to Sell / Underweight |
| Liquidity (ADTV, context) | ≥ 15 cr | 8-15 cr | < 8 cr |

- **Nexus (retail):** occupancy is leased / trading occupancy, and leasing is replaced by tenant sales (consumption) growth plus re-leasing spread.
- **Action rule (applied mechanically, then sense-checked):**
  - **HOLD:** no 🔴 on any fundamental row (NOI, DPU, occupancy, leasing, balance sheet, growth, guidance), and Q2 evidence covers at least NOI plus either DPU or occupancy.
  - **HOLD (provisional):** as HOLD, but two or more of NOI, DPU, occupancy and leasing are stale or n/d. Re-mark once the filings are frozen.
  - **HOLD-REVIEW:** one fundamental 🔴, or a thesis watch item missed.
  - **EXIT:** any one of the following:
    - two or more fundamental 🔴
    - a DPU cut YoY
    - LTV above 40%
    - a governance event at the manager or sponsor
  - **Context only:** price, yield, liquidity, QS and brokers name the weakest holding but do not on their own move a REIT to review.
- **Benchmark caveat:** Nifty Realty is a developer-heavy price index and REITs are low-beta yield instruments. Compare REITs with each other ("vs REIT sleeve") and add back the distribution when judging the holder's return.

## Candidate gate and operating-company mark rules
- **Model eligibility checks (manager, 2026-12-07): report for every stock, holdings and candidates.**
  - **Source:** the model workbook `summary_data_<ts>_model_final.xlsx`, sheet `model_values` (see `../DATA_SOURCES_Dec2026.md` § 4). Freeze the rows as `data/model_eligibility_<model date>_run-<ts>.csv` (Dec26: model date 2026-12-02).
  - **Columns:** trading, PTT, ASM, GSM, liquidity, pledge, MF / SDP (1 = pass, 0 = fail); `summary_data_check_pass` ("Eligible"); the hard-check fail comment; and the "All issues" count and comment.
  - **How to show it:** one table per report, with the fail reason as value against cut-off, never only a count. For REITs, "nan" means missing data, not a failed test.
  - **A fail is a decision input.** The model's cut-offs (Dec26): promoter pledge 39.4% of promoter holding or 17.1% of shares; mutual funds ≥ 2% (0.5% for small caps); default probability < 0.20; the liquidity tests; ASM / GSM; the PTT list.
  - **Check before accepting a fail.** Vendor "pledge" fields can include contractual lock-ins (Oberoi, Dec26: a lock-in for Alpha Wave under a shareholders' agreement, shown as "Others" in the SAST filing). The two REIT holdings that fail the pledge check (BIRET, NXST) are unverified (DQ-96).
- **Gate** (pending manager confirmation since 2026-12-03; Dec26 proposal C1: use the model's hard checks above as the gate, in place of the 10% / 0.20 thresholds below, which remain as extra flags):
  - **Hard cut:** market-cap rank ≤ 1000.
  - **FLAG** on any one of:
    - an ASM or GSM listing
    - a promoter pledge above 10% of promoter holding (check whether it is a pledge or an NDU)
    - a StarMine 1-year default probability (SDP) of 0.20 or more
    - a latest PPT older than the results quarter
    - unresolved scope
    - shareholding that contradicts listing status
  - **Shown, but not a flag:** liquidity (always shown) and coverage gaps.
- **Merit:** developers, and ABREL, use the developer mark rules. Then compare **head-to-head with the weakest holding** in the same sleeve: Brigade for developers and operating companies, the suggested weakest REIT for REITs.
- **Coworking** (WEWORK, SMARTWORKS, INDIQUBE):

  | KPI | 🟢 | 🟡 | 🔴 |
  |---|---|---|---|
  | Capacity | ≥ +20% YoY | +10-20% | < +10% |
  | Mature occupancy | ≥ 88%, flat or up | 85-88%, or down ≤ 200 bp | < 85%, or down > 200 bp |
  | Revenue growth | ≥ +25% | +15-25% | < +15% |
  | Cash / IGAAP EBITDA margin | ≥ 18% and up | flat, or 15-18% | < 15%, or falling |
  | Net debt (ex leases) | net cash, or < 0.5x cash EBITDA | 0.5-1.5x | > 1.5x |
  | Lock-in cover (locked-in client revenue ÷ locked-in rent) | ≥ 2x | 1.5-2x, or client lock-in shorter than landlord's | < 1.5x, or not disclosed |
  | FCF after capex | positive | slightly negative, with OCF ≥ EBITDA | clearly negative |

- **Annuity** (HORIZONIND, NIRLON, NESCO):

  | KPI | 🟢 | 🟡 | 🔴 |
  |---|---|---|---|
  | Area / pipeline | operational area ≥ +10% YoY, or funded pipeline ≥ 50% of current area | pipeline not yet funded or approved | none |
  | Occupancy | ≥ 93% | 90-93% | < 90% |
  | Rental / NOI / EBITDA growth | ≥ +10% | +3-10% | < +3% |
  | Net debt / annualised EBITDA | < 2x | 2-4x | > 4x |

- **Student housing** (ELEVATE):

  | KPI | 🟢 | 🟡 | 🔴 |
  |---|---|---|---|
  | Signed bed additions | ≥ 10% of owned beds | some | none |
  | Occupancy | ≥ 93% | 88-93% | < 88% |
  | Rent growth (same-store) | ≥ 6% | contracted escalators only | falling |
  | Margin | stable or up | down ≤ 300 bp | down > 300 bp |
  | Leverage | < 2x | 2-4x | > 4x |

- **Sources for candidates that look "stale":** a candidate's real results filing is usually on its own IR page even when the cockpit and finlens only hold an investor-day deck (Horizon, Dec26). Look there before marking a name STALE. Freeze under `data/filings/<TICKER>/`.
- **Pledges:** classify every flagged pledge before ranking it. A non-disposal undertaking (Oberoi, being checked) differs from a margin-style pledge against promoter debt (WeWork). Record the pledgee, the debt and any release plan.

## Report layout (every quarter, every sleeve)
The manager wants decisions first (2026-12-04): "a lot of data... very little decision-making I can do right now".
- **`<sleeve>_decisions_<Q>.md` (read first, one page):**
  - the bottom line
  - the decisions the manager has to take, each with a suggestion and a one-line reason
  - one row per stock: call, why hold, main worry, next-quarter trigger
  - the traffic-light grid
  - the defaults applied to items that change no call
  - open data checks
- **`<sleeve>_scorecards_<Q>.md` (evidence):**
  - It opens with a **side-by-side comparison table**: KPIs as rows, stocks as columns, each cell holding the mark and the one number it rests on (never a paragraph). Rows run call, KPIs, 🔴 count, QS, broker buy ratio. The manager asked for this table on 2026-12-04.
  - Next comes the price table.
  - Then **one card per stock in a fixed order of parts**:
    - a one-line thesis
    - price
    - a vertical KPI table (KPI | mark | number | source)
    - brokers and QS
    - last quarter's watch items
    - open flags
    - next quarter's triggers and watch list
    - sources

  Each fact appears once in the cards; the comparison table repeats only each KPI's headline number. Next quarter's run reads the "Next quarter" block of each card to score that quarter's watch items.
- **`data_qa_<Q>.md`:** source conflicts, DB mis-tags and dropped unsourced figures, as `DQ-n` IDs that the cards cite.
- No revision markers inside cells; put a short changelog at the end of the file. The mark rules live in this file, not in the reports.

## Layout
- `rebalance_<YYYY>Q<n>/` - one folder per rebalance (Dec26 = `rebalance_2026Q4`) with `data/` (frozen snapshot), `scripts/`, `report/`.
- Shared code moves to `lib/` once a second quarter reuses it.

## Known data gaps (as of 2026-12-01)
- `rebal_data_bank` has no REIT rows. The manager will fetch REIT data and load it into the DB (said 2026-12-01); until then, use finlens or filings for REITs. Once the rows exist, apply the mcap-rank rule to REITs as to stocks.
- Bagmane has no QS, WB, broker, concall, news or returns anywhere in the cockpit.
- REIT concalls in the cockpit are FY25; KRT has none.
- DLF broker report dated 2026-10-18 is tagged period `Q2FY26` (probably should be `Q2FY27`).
- QS 2026-12-01 (S3): Sobha and Prestige scored without a Q2FY27 concall (4 of 6 dims); Embassy / Nexus / BIRET / Mindspace on news only (2 of 6); KRT and Bagmane NA. Godrej capped at 3.9 (uncapped 6.5) for a "CBI enforcement action", but the CBI FIR dates from Feb 2025 and is only background in the 2026-10-02 article; the new event is the revocation of Godrej Eternia's environmental clearance (Chandigarh). **Manager decision 2026-12-02: use QS 6.5 for Godrej in Dec26.**
- **Investor presentations (PPTs):** the manager loads them each quarter through `C:\Users\manur\Repos\wm-quaterly-ppt` (output `output/<TICKER>/<QnFYyy>/PPT_*.json` + `Metadata_*.json`, which hold the doc_id and source_url) into S3 and the finlens S3 Vector index (`C:\Users\manur\Repos\wm-s3Vector`). Freeze the quarter's files into `data/ppt/` with `ppt_index.csv`, and cite doc_id + page. Dec26 (2026-12-03): Q2 FY27 PPTs exist for all holdings and candidates, except MINDSPACE, BAGMANE and NESCO (Q1 FY27 only) and DBREALTY (Q1 FY26). The "Q2FY27" decks for KRT, NXST and HORIZONIND are Blackstone Connect investor-day decks (24-Nov-2026), not results decks. Q2 numbers missing from them (KRT DPU; NXST NOI and DPU) have to come from filings. Check what kind of deck each one is before citing it as Q2. **REITs:** the real Q2 earnings decks, press releases, databooks and call transcripts are on each REIT's IR page and on NSE (NSE / BSE may block automated access; the IR pages work). Freeze them in `data/filings/<TICKER>/` every quarter. Dec26 has 77 PDFs, and the extracted values are in `reit_q2_trend_guidance_{A,B}_2026-12-04.csv`. Embassy's re-leasing spread is only in its supplementary databook.
- finlens was unreachable on 2026-12-02 but is healthy again from 2026-12-03 (the manager added the vectors for all documents). Prestige still has no Q2 FY27 concall there. Fallback when it is down: `scripts/dump_text.py` freezes each ticker's quarter concall, broker and news text from the DB into `data/text/<TICKER>.md`; extract KPIs from those files and cite `ann_id` / `doc_id` + page / news `id`. Company filings (NSE/BSE) go in `data/filings/` (BSE archive path `xml-data/corpfiling/AttachHis/`).
- `concall_data.broadcast_time` is the transcript filing date, not the call date (2-5 days later).
