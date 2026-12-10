# metal_tracker (AGENTS.md) - quarterly rebalance review for SCTR_0008 Metal Tracker

> **Keep in sync:** `CLAUDE.md` and `AGENTS.md` in this folder carry the same content. Change both in the same step; the only differences are the title and the line naming the other file.
> Sibling file: `CLAUDE.md`. This quarter's step-by-step is in `PLAN.md`.

## What this folder is
Every rebalance (Mar, Jun, Sep, Dec) the manager reviews the Metal Tracker smallcase (scid `SCTR_0008`):
1. **Holdings review** - for each current stock: how it did last quarter on price and fundamentals, how much of that was the commodity and how much was the company, whether it delivered last quarter's watch items, and a HOLD / HOLD-REVIEW / EXIT suggestion.
2. **New candidates** - is the stock eligible for the metal theme, then how it compares with the weakest holding.
3. **Automation** - the repeatable parts run as one pipeline per quarter; judgement stays with the manager.

The manager makes the final decisions. We suggest; we never decide.

This tracker follows the way of working proven in `../realty_tracker/` (read its `CLAUDE.md` for the shared rules and data-source detail). Where Metal differs, this file says so.

## Status of the rules in this file
Realty's rules were confirmed by the manager on 2026-12-01 to 12-04. **Nothing below is confirmed for Metal yet** except what is marked CONFIRMED. Items marked DRAFT are carried over from Realty or proposed here; ask before relying on them (questions are in `PLAN.md` section 3). When the manager answers, change the label to CONFIRMED with the date.

## Decisions
- **CONFIRMED (global, all trackers):** output is add / hold / remove only. **Never suggest weights.**
- **CONFIRMED (global, 2026-12-07):** for every reviewed stock, holding or candidate, show the eligibility checks (ASM / GSM, promoter pledge, liquidity, PTT, MF-SDP) and the model's fail comments. Source and columns: `../DATA_SOURCES_Dec2026.md` section 4.
- **DRAFT** benchmark: Nifty Metal.
- **DRAFT** hard cut-off: `rebal_data_bank.mcap_rank` <= 1000. Liquidity shown for every new addition, no floor.
- **DRAFT** basket size: no fixed target (Realty: fewer than 15 is ideal). Today: 12 stocks.
- **OPEN** theme boundary. Pipes and tubes are held today (APLAPOLLO, WELCORP). Names needing a call: coal (BHARATCOAL), forgings (RKFORGE), wires (Usha Martin, Bansal Wire), recyclers (Gravita, Jain Resource Recycling), gold / precious (DECNGOLD), defence alloys (MIDHANI), ferro-alloys (IMFA), industrial-minerals miners (Ashapura).
- **DRAFT** QS from S3 only; WB is not available in Dec26 (same as Realty).

## Hard rules (same as Realty)
- **Every number carries a source and an as-of date.** First step of every run is the freshness audit. Mark a source STALE when its as-of date is before the results quarter behind the rebalance (Dec -> Q2, Mar -> Q3, Jun -> Q4, Sep -> Q1 of next FY). Flag, never silently fix, disagreements between sources.
- Use only facts found in a source. Leave a cell blank with confidence NONE rather than invent.
- Freeze each quarter's inputs, with the pull date, in `rebalance_<YYYY>Q<n>/data/`. Sources get reloaded (data-bank dates, Drive files); a review must be reproducible.
- Read-only: never write to a DB table (including `company_comment`), never edit `.xlsm` workbooks, never print credentials. Copy to Drive only after the manager agrees; never overwrite there without asking.
- Charts always have hover: crosshair, chips with timestamp and y-value, tooltip listing every series at that x.
- Do not judge a stock on a cyclical commodity move alone; state how much of the return was the commodity.
- Flag, do not resolve, conflicts between a comment verdict and a weight move (Sep26: APL Apollo, Tata Steel).

## Way of working (learned from Realty)
1. **Freshness audit first**, sent to the manager before anything is built.
2. **Freeze, then analyse.** Pulls go to `data/` as dated files; scripts read only from `data/`.
3. **Marks are against the stock's own guidance and trend, not against peers.** Rules live in this file; reports only show the marks.
4. **Decision-first reports.** `<sleeve>_decisions_<Q>.md` (one page, read first) -> `<sleeve>_scorecards_<Q>.md` (evidence) -> `data_qa_<Q>.md` (`DQ-n` source conflicts). Layout in `../realty_tracker/CLAUDE.md` "Report layout". No revision markers inside cells; changelog at the end of the file.
5. **Triggers in advance.** Every card ends with next quarter's exit / review trigger, so the next run is a check, not a debate.
6. **Check the document type** before citing a deck as results (investor-day decks get tagged as results decks). Real filings sit on company IR pages and NSE / BSE.
7. **Check source quirks before trusting a column** (period tags, annual vs quarterly, two different mcap ranks). List: `../DATA_SOURCES_Dec2026.md` section 6.
8. **Missing documents: fetch the official ones, do not wait.** Company IR pages and direct `nsearchives.nseindia.com/corporate/...` links download with curl; NSE and BSE search pages and APIs return 403 to scripts. Freeze to `data/filings/<TICKER>/<TICKER>_Q2FY27_<type>_<source>_<date>.pdf` and check the period inside the file before citing it. Processed-deck JSON can be the wrong document (Dec26: four holdings), so open the cover slide first.
9. **One data file drives the reports.** Marks and card text live in `scripts/scorecard_data.py`; `scripts/build_reports.py` writes `data/marks_Q2FY27.csv`, the decisions page and the scorecards, so the grid, cards and CSV cannot drift. Per-stock evidence (numbers with pages, no marks) is written first into `data/evidence/<TICKER>_evidence_Q2FY27.md`; marks are applied afterwards by one person against one rule set.
10. **Narrative before marks (added 2026-12-08).** Numbers alone miss the investment hypothesis, catalysts and risks. For every stock, holding or candidate, fetch and read, before any mark is final: (a) the **concall Summary, Positives and Negatives** (DB `concall_data`: `summary`, `possum`, `negsum`; `scripts/dump_text.py` freezes them); (b) the **QS dimension rationales** (S3 JSON `rationales`: `mgs` management narrative, `rss` risks from the call, `bos` brokers' opinion, `brs` brokers' risks, `nps` news positives, `nns` news negatives), with each score against the previous QS; (c) the **broker thesis, catalysts, risks and valuation basis** (frozen broker text; multiple, year, target); (d) **news themes**; (e) **WB**: check DB `company_wb_latest` and S3 `aiWBAnchor_output` as-of dates and say 'n/a' only after checking. Freeze them as `data/narrative/<TICKER>_narrative_Q2FY27.md` (`scripts/build_narrative_packs.py`). Every card then carries a **Hypothesis, catalysts and risks** block that says where management's or the street's view agrees with, or offsets, a mark and where QS and the marks disagree. Marks stay rule-based and backward-looking; the narrative block is how the manager sees what the numbers do not show.

## Data sources
Same as Realty. Full table list: `../realty_tracker/CLAUDE.md` "Data sources". Dec26 lookup of where every data point lives: `../DATA_SOURCES_Dec2026.md` (valid for Dec26 only).
- **Cockpit Postgres:** `PG_PRICE_*` in `C:\Users\manur\Repos\wm-aiReports\.env`, read-only session, `statement_timeout`. `rebal_data_bank` and `negative_list_raw_data` are slow; always filter by `rebal_date` and select only needed columns. `smallcase_meta` columns: `constituent_ticker, constituent_name, constituent_isin, weight, segment, sid, last_rebalanced`.
- **Redash:** 1235 (`scidList=SCTR_0008`) rebalance history; 2396 (`scids=SCTR_0008`) daily index. MCP saves large results to a file; parse with `python -I`.
- **QS:** S3 `aiQSPanel_output/{TICKER}/combined/score_<as_of>.json`, profile `682914319924_WmReadOnlyPermissionSet` (`aws sso login` first). Report `na_dimensions` and `caps_applied`. Reuse `../realty_tracker/rebalance_2026Q4/scripts/fetch_qs_s3.py`.
- **Cockpit API** `http://10.30.5.236:8507` (VPN; unreliable; prefer the DB).
- **finlens MCP** for concall / presentation / broker text, stock and index prices (Nifty Metal), surveillance, liquidity, eligibility.
- **Drive:** `G:\.shortcut-targets-by-id\0B7f_UMMZHM_JNXljMVVXY2VPcHM\Investment Research_N\Smallcases\Sectoral indices smallcase\SCTR_0008 Metal Tracker\` holds `Metal Tracker_<Mon><YY>.csv` (latest `Metal Tracker_Sep26.csv`), the `.xlsm` workbooks (never edit) and `Metal_SCTR_0008_rationale_review.csv`. The rationale CSV columns are the output format for this quarter's rationale too:
  `tracker, rebalance_date, ticker, name, action, weight_prev, weight_new, history_skipped, existing_sheet_text, proposed_rationale, evidence_source, confidence, notes`
- **Dec 2026 Drive support folder** (model workbook with the eligibility flags, data-bank workbook, negative list, ASM / GSM): see `../DATA_SOURCES_Dec2026.md` section 3E.

## Metal KPIs (why generic cockpit columns are not enough)
Metal earnings follow commodity prices and spreads, so a price move is mostly sector beta. EPS growth and P/E mislead at cycle peaks and troughs. Marks are on spreads, volumes and cost position against the company's own guidance and trend.

| Sub-industry | Holdings | KPIs |
|---|---|---|
| Integrated / flat steel | JSWSTEEL, TATASTEEL, JINDALSTEL, SAIL, SHYAMMETL | sales volume (mt) YoY / QoQ; realisation/t; EBITDA/t; coking-coal and iron-ore cost/t; capacity utilisation; capacity added (mtpa) against schedule; net debt / EBITDA; Tata Steel Europe losses |
| Stainless | JSL | volume; EBITDA/t; export share; nickel / ferro-chrome cost |
| Pipes and tubes | APLAPOLLO, WELCORP | volume against guidance; EBITDA/t; value-added mix; order book (Welspun); working-capital days |
| Aluminium | HINDALCO, NATIONALUM | LME aluminium; cost of production/t (power, coal, alumina); Novelis shipments and EBITDA/t (Hindalco); alumina realisation (Nalco); capex |
| Mining | NMDC, MOIL | production and sales volume; realisation/t and monthly price changes; royalty / levies; capex |
| All | - | return since last rebalance vs Nifty Metal and the basket; contribution to basket return; broker rating mix and target-price changes; negative news; surveillance; liquidity; net debt trend |

**Quarter context table** (used to attribute returns): change in LME aluminium, zinc, copper, nickel; domestic HRC; coking coal; iron ore; China steel exports; any safeguard / anti-dumping duty decision. Source and date every number.

**Return attribution** for each holding: sector move (Nifty Metal) + sub-industry move (steel vs pipes vs aluminium vs mining) + stock-specific residual. Explain the residual in a few sourced sentences.

## Mark rules (DRAFT; 🟢 G / 🟡 A / 🔴 R)
Not confirmed. Write the thresholds below with the manager (PLAN.md decision M3) before the first scorecard; Realty's rules were refined over three iterations, so expect changes. Marks are against the company's own guidance and prior quarter / year.

| KPI | 🟢 G | 🟡 A | 🔴 R |
|---|---|---|---|
| Volume | At or above guidance run-rate, and up YoY | Up YoY but below guidance run-rate; or guidance not given | Down YoY, or guidance cut |
| Realisation vs cost (EBITDA/t or spread) | Up YoY and QoQ | Up on one of the two | Down on both |
| Capacity / capex delivery | On schedule | Slips by 1 quarter | Slips by 2+ quarters, or capex cut that breaks the growth case |
| Balance sheet (net debt / EBITDA) | < 2x, or falling | 2-3x, or rising from < 2x | > 3x and rising |
| Cash flow (OCF after capex) | Positive and not lower YoY | Negative while growth capex is on schedule | Negative with no growth to show for it |
| Profit (low weight) | Growing, clean | Mixed, or flattered by one-offs | Falling sharply |

- **Return vs Nifty Metal since last rebalance and liquidity are context, not marks.**
- **Draft action rule (from Realty):** EXIT on any one of governance (pledge above cut-off), ASM / GSM, theme drift, or a core KPI missed two quarters running together with a guidance cut. HOLD-REVIEW on a one-quarter miss, or a red flag together with underperformance. A candidate replaces a holding only if it clearly beats the weakest holding (to avoid churn).
- Realty's lesson: write down in advance how conflicts are resolved (Q vs H1, headline vs like-for-like) and record the default applied in the decisions page.

## Candidate gate (DRAFT)
- Universe: `rebal_data_bank` at the latest `rebal_date`, `gics_industry_name = 'Metals & Mining'`, `mcap_rank <= 1000` (55 names on 2026-12-04: 12 held, 43 candidates), plus any in-scope names the manager adds from outside that GICS industry. Freeze as `data/candidate_universe_<date>.csv`.
- GICS tags are too coarse (NMDC, MOIL, coal / forging / wire names are all "Steel"). Use `smallcase_meta.segment` for holdings and your own sub-industry label for candidates; keep the label list in `config/` once it exists.
- **FLAG** (shown beside the stock, not a silent drop) on any of: ASM / GSM; promoter pledge above 10% of promoter holding (classify pledge vs non-disposal undertaking); MF-SDP fail; latest PPT older than the results quarter; unresolved scope; shareholding that contradicts listing status. Liquidity always shown.
- `business-similarity` (`C:\Users\manur\Repos\wm-aiReports\business-similarity`) is a tie-breaker for borderline scope only; run `--dry-run` first and get the manager's OK before spending (about $0.07 for ~55 transcripts).
- Merit: same scorecard as holdings, then head-to-head with the closest holding and the weakest holding.

## Layout
- `LEARN_metal_analysis.md` - the learning guide: how each metal sub-sector is valued (EV/EBITDA, SOTP, cost curve, royalty, order book), cycle position, our 12 stocks on the yardsticks, and a quarterly valuation checklist. Read it before judging a multiple. Valuation is **context, not a mark** (manager decision pending, PLAN.md).
- `rebalance_<YYYY>Q<n>/` - one folder per rebalance (Dec26 = `rebalance_2026Q4`) with `data/` (frozen, dated files), `scripts/`, `report/`.
- `config/` (to create) - Metal-specific lists: sub-industry map, KPI list, theme-boundary decisions.
- `scripts/` (Dec26): `freshness_check.py`, `fetch_qs_s3.py`, `dump_text.py`, `price_block.py` (copied from Realty), plus `ppt_inventory.py`, `freeze_ppt.py`, `parse_redash.py`, `return_attribution.py`, `valuation_table.py`, `scorecard_data.py`, `build_reports.py`, `candidates_data.py`, `build_candidates.py`, `build_narrative_packs.py`.
- Shared code moves to `../lib/` once a second tracker reuses it (Metal is the second user of the Realty scripts).
