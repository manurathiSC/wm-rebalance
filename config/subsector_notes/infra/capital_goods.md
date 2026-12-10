# Sub-sector note: Industrial capital goods with infra and power end-markets (adjacent ring)

Portfolio: Infra (SCTR_0005). Sub-sector id: `capital_goods`. Cycle: 2026Q4 (setup quarter). Business type: equipment_upcycle. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (5): CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX. Held in Infra: none. Approved profiles: CUMMINSIND.

## 1. What it is and how it makes money
Makers of gensets, engines, boilers and gears. They are in the universe only if at least 40% of revenue comes from power, infra or construction end-markets (config rule, checked in the deck). Source: LEARN_infra_analysis.md 3.5; profile CUMMINSIND.

## 2. The KPIs that matter, and why
- Order inflow and book, as for heavy_electrical (config; Cummins discloses no order book, visibility two to three months, LEARN 3.5).
- Power-gen and infra share of revenue vs the 40% gate (config; Cummins `data_centre_share_of_power_gen`).
- EBITDA / operating margin vs guidance (config; `operating_margin`, `gross_margin`).
- Domestic vs export sales split (Cummins `exports_sales`).

## 3. The cycle
- Drivers and phase reading: Data-centre and infra genset demand, emission-norm changes (pre-buying inflates demand), input costs. Phase read (proposed): separate pre-buying from underlying demand; margin held below its recent level for two quarters is a late-cycle signal.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: P/E against the 5-year average EPS, read with order growth (default `equipment_upcycle`).
- Cross-check: EV/EBITDA; LTM vs 5-year average EPS (default).
- What not to use, and why: P/E LTM alone; P/B (default).
- Adjustment from the default: Default kept; where no order book is disclosed, read with end-market sales growth instead (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E on 5-year average EPS: 32.60x to 72.37x, median 54.51x, n=5 (CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX)
  - EV/EBITDA (TTM): 19.78x to 47.88x, median 29.28x, n=5 (CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX)
  - P/E (LTM): 20.22x to 52.73x, median 48.75x, n=5 (CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Infra and power share vs the 40% gate; (2) Sales or order growth in those end-markets; (3) Operating margin trend; (4) Export mix.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; the 40% gate must be confirmed from the deck. A holding here needs an explicit reason (ring: adjacent).

## 6. Red flags and traps
- Emission-norm pre-buying (config; not quantified in sources this quarter).
- Margin squeezed by input costs in orders already priced (LEARN 3.5, Cummins Q2).
- Counting data-centre demand twice with the AI & DC portfolio.

## 7. Hypothesis template
> [Company]'s infra/power share is [x]% (gate: 40%). Value depends on [end-market] demand and margin holding near [y]%. It breaks if margin stays below [y] for two quarters or the end-market share drops. (LEARN 3.5 frame)

## 8. Macro to watch
- Data-centre and infra genset demand (bottom-up from decks)
- CPCB emission norm changes for gensets (CPCB notifications)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Cummins India operating margin fell to 15.3% in Q2 FY27 on input costs, from 21.4% in FY26 (LEARN 3.5; profile CUMMINSIND).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
