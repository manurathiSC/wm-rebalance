# Brief: sub-sector notes (map step 8 end / revision step D), cycle 2026Q4

A sub-sector note is the **lasting** "how to read this sub-sector" note. It is not this quarter's verdict, and it holds no portfolio weights.

## Inputs (read only what you need)
- `docs/DESIGN_revision_stock_first_2026-12-09.md` section 7a, "Sub-sector note" (agreed 10-Dec), is binding.
- `learn/LEARN_valuation_by_business_type.md`, plus the portfolio's own LEARN guide if it has one (`metal_tracker/LEARN_metal_analysis.md`, `realty_tracker/LEARN_realty_analysis.md`).
- `config/business_types.yaml` (default valuation per business type, `status: proposed`) and `config/valuation_metrics.yaml`.
- The sector config, if one exists: `config/sectors/<p>.yaml` (subsectors / layers, review_groups, KPIs, macro indicators).
- Member stock profiles `config/stock_profiles/<T>.yaml`, for holdings only, since those are all that exist. Use them for the KPIs companies actually disclose and for real examples. Don't copy numbers into the note unless they come with source + date.
- Who is in which sub-sector: `infra_tracker/universe.csv` and `ai_dc_theme/universe.csv` (columns subsector, review_group, ring); holdings/eligibility in `cycles/2026Q4/stage1/<p>/candidate_status.csv`. Metal and Realty: their tracker folder (`CLAUDE.md`, `PLAN.md`, `rebalance_2026Q4/data/`).
- The current peer valuation metrics: `cycles/2026Q4/data/valuation/valuation_metrics.csv`. This is long format; each value carries status, source and date.

## The nine sections (use these headings, in this order)
1. What it is and how it makes money
2. The 3-5 KPIs that matter, and why (name the KPI id where a sector config or profile already has one)
3. The cycle: drivers, how to read the phase, current reading (current reading only from a sourced fact, else "not set: to be read from the sub-sector workbook")
4. Valuation: main method, cross-check, what not to use and why, normal range
5. Ranking and filters
6. Red flags and traps
7. Hypothesis template (a fill-in sentence frame for a stock card)
8. Macro to watch, with sources (name the publisher and series, e.g. "CEA monthly generation report"; no values unless sourced)
9. What changed this quarter (Dec-26 is the setup quarter: say so, and list only sourced items)

## Rules
- **Valuation (section 4):** start from the business-type default in `config/business_types.yaml`, and adjust for the sub-sector with a one-line reason. "Normal range" means the current peer range from `valuation_metrics.csv`. Label it "current peer range (d), market cap 2-Dec-26", and give n and the tickers. Write "no history yet" for any historical range. Never invent a range.
- **Ranking (section 5): rank on fundamentals, and show valuation beside the ranking, never as a mark.** Name the 2-4 fundamentals used and the filters (e.g. liquidity check, model eligibility).
- Mark every new judgement you add with **(proposed)**. Content taken from a LEARN guide or sector config cites that file and section.
- Every number has a source (document + page, or file + field) and a date. No web search. Don't invent numbers.
- Never suggest portfolio weights. Don't name buys or sells.
- About 1-2 pages per note. Plain English, short sentences.
- Write only under `config/subsector_notes/<p>/`. Don't edit profiles, configs or any other file. Don't commit. Don't touch the DB. Files under `cycles/*/stocks/` are downloaded data; you don't need them.

## Also write `config/subsector_notes/<p>/_s1_summary.csv`
This is for the manager's approval sheet. One row per note, with columns:
`subsector,note_file,valuation_primary,cross_check,not_used,normal_range,ranking_fundamentals,ranking_filters,members_holdings`
