# Sub-sector note: Railways and government construction PSUs

Portfolio: Infra (SCTR_0005). Sub-sector id: `rail_govt`. Cycle: 2026Q4 (setup quarter). Business type: order_book_contractor (project PSUs); equipment_upcycle-like for rolling-stock makers (proposed). Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (8): BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Rail and government construction, much of it awarded by nomination, plus wagon and coach makers. Orders come from Railways and ministries and are priced either competitively or on a management fee. Source: LEARN_infra_analysis.md 3.10.

## 2. The KPIs that matter, and why
- Order book / TTM revenue; nomination vs competitive share (config).
- Execution: revenue vs guide, wagon and coach deliveries (config).
- EBITDA margin vs history (config).

## 3. The cycle
- Drivers and phase reading: Railway and government capex, budget allocations, tender flow, mix of nomination and competitive wins. Phase read (proposed): a price move on budget headlines with no EPS growth is sentiment, not cycle; check order book in progress, not only total. Competitive bids carry lower margin (LEARN 3.10).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: Order-book cover with P/E (default `order_book_contractor`), read against EPS growth. Rolling-stock makers: P/E on 5-year average EPS with order growth (proposed).
- Cross-check: EV/EBITDA; P/E on 5-year average EPS; working-capital days (default).
- What not to use, and why: P/B (asset-light, default). A multiple read alone: the sub-sector's P/E 34.6x came with -1% three-year EPS growth (LEARN section 2).
- Adjustment from the default: Default kept; EPS growth beside the multiple is the key addition (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E (LTM): 18.93x to 120.42x, median 34.59x, n=8 (BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH)
  - EV/EBITDA (TTM): 10.32x to 92.87x, median 26.35x, n=8 (BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH)
  - P/E on 5-year average EPS: 14.19x to 98.79x, median 39.80x, n=8 (BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book in progress / revenue; (2) Competitive vs nomination share (margin); (3) Execution vs guide; (4) EBITDA margin trend.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (IRCON and JWL are `blocked`; RVNL and RITES are overrides at Dec-26); exclude forgings (config).

## 6. Red flags and traps
- Multiple resting on budget headlines.
- Total order book vs book actually in progress (LEARN 3.10, RVNL).
- Rising competitive-bid share compressing margin.

## 7. Hypothesis template
> [PSU]'s multiple rests on [budget allocation / order wins], not delivered EPS. It holds only if the competitive-bid share does not rise faster than margin can absorb and the book turns into revenue at [x]% a year. (LEARN 3.10 frame)

## 8. Macro to watch
- Railway capex (Union Budget; CGA monthly accounts)
- Wagon and coach tenders (Indian Railways e-procurement)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- RVNL: about Rs 40,000 cr of a Rs 93,000 cr book in progress (Q1 call), 1-year return -41% (LEARN 3.10). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
