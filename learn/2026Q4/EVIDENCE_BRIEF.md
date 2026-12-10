# Brief: valuation-evidence notes for the learning guides (Dec-26, results quarter Q2 FY27)

## Why these notes exist
We are writing learning guides that teach how to value and judge stocks in each infra / AI-data-centre sub-sector, using real Indian stocks as worked examples (model: `metal_tracker/LEARN_metal_analysis.md`, read sections 1-6 for the tone and depth). Agents will later use the guides to form hypotheses when new quarterly data arrives. Your job is the evidence for a few example stocks: the numbers that matter for valuing that kind of business, with a source and date on every number. You do not write the guide.

## What to produce
One file per stock: `learn/2026Q4/evidence/<TICKER>.md` (ticker as given, `&` kept, e.g. `GVT&D.md`). Use this layout and keep it factual (target 80-200 lines):

```
# <TICKER> <full name>: valuation evidence, Q2 FY27
Business type: <as assigned in your task>; sub-sector: <...>
Sources used: <list with dates>

## 1. How it makes money (3-6 lines, with segment split numbers)
## 2. Sub-sector KPIs (table: KPI | Q2 FY27 | Q1 FY27 or prior | YoY / vs guidance | source, page/date)
## 3. Visibility (order book, book-to-bill, contracted MW/PPAs, regulated equity / RAB, concession life, works in hand: whatever applies)
## 4. Cash and balance sheet (CFO vs EBITDA, working-capital or receivable days, net debt as the COMPANY states it with date, capex plan)
## 5. How the street values it (one row per broker report: broker | date | rating | method: multiple x metric x year, or DCF with WACC / terminal growth, or SOTP parts with each part's multiple | the EPS/EBITDA estimate behind it | target price)
## 6. What the price seems to assume (quotes or paraphrase from broker/call text on re-rating, premium, peak margins, cycle; with source)
## 7. Traps in this stock's numbers (one-offs, other income, pass-through revenue, demerger/merger base effects, regulatory timing, accounting changes, segment vs consolidated)
## 8. Hypothesis: thesis / catalysts / risks (2-4 each, sourced)
## 9. Gaps (what you looked for and could not find)
```

## Where to look (in this order)
1. **Held stocks have a frozen pack:** `cycles/2026Q4/stocks/<TICKER>/pack.md` (workbook fundamentals, quarterly P&L, concall summary/positives/negatives/plans, broker extracts, QS rationales, news). Raw files beside it: `broker/<Q>/Main_*.json` (search them for "target", "valuation", "EV/EBITDA", "P/E", "SOTP", "DCF", "WACC", "multiple"), `concall/<Q>/Main_*.json`, `ppt/<Q>/PPT_*.json`, `screener/Q2FY27/*.txt` (raw PPT text with pages). Read the pack first, then search the raw files for what the pack lacks.
2. **finlens MCP** (load schemas first with ToolSearch, e.g. `select:mcp__plugin_finlens_ConcallSearch__get_source_data,mcp__plugin_finlens_ConcallSearch__get_broker_data,mcp__plugin_finlens_ConcallSearch__get_presentation_data,mcp__plugin_finlens_ConcallSearch__discover_data,mcp__plugin_finlens_ConcallSearch__search_across_sources`). Use `discover_data` to check which quarters exist before asking. Main route for stocks with no pack.
3. Tickertape MCP only as a cross-check.

## Rules
- **Every number carries source + date (and page or doc id where you have it).** No number from memory. If a source does not give it, leave it out and list it under Gaps.
- Prefer Q2 FY27 (quarter ended 30-Sep-2026). Use Q1 FY27 or older only when Q2 is missing, and say so.
- Check the document type: investor-day decks are sometimes tagged as results decks; check the period on the cover.
- **Do not compute market multiples** (P/E, P/B, EV/EBITDA from price): the lead builds those centrally from the model workbook. You may quote multiples that a broker states.
- Quote broker valuation methods exactly (multiple, metric, year). The method is what the guide teaches.
- Read-only everywhere. Write only your evidence files in `learn/2026Q4/evidence/`. Do not touch `cycles/`, tracker folders, configs, or any DB. Never print credentials.
- Plain English, short sentences. No marks, no buy/sell opinion of your own.

## What to return (your final message)
`done`, the list of files written, then for each stock 2-3 bullet "teaching facts" (the most instructive sourced numbers for how this business is valued), then flags (source conflicts, missing quarters). Keep it under 60 lines.
