# Sub-sector note: EPC and construction (diversified, power T&D EPC, buildings)

Portfolio: Infra (SCTR_0005). Sub-sector id: `epc`. Cycle: 2026Q4 (setup quarter). Business type: order_book_contractor. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (16): AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LCCPROJECT, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT. Held in Infra: LT, NCC, TECHNOE. Approved profiles: LT, NCC, TECHNOE.

## 1. What it is and how it makes money
Contractors that win projects, build against an order book and bill by progress. Earnings follow order inflow and execution; cash follows working capital. L&T and Techno Electric also hold other businesses and are partly sum-of-the-parts cases. Source: LEARN_infra_analysis.md 3.8.

## 2. The KPIs that matter, and why
- Order inflow vs FY guide (config; profile ids `order_inflow`, `order_inflow_rs_bn`).
- Order book / revenue and its quality: slow-moving share, one-client share (config; `order_book`, `order_book_rs_bn`).
- Revenue and EBITDA margin vs guidance (config; `ebitda_margin_pct`, `core_ebitda_margin`).
- Working capital: NWC % of revenue, receivables, unbilled, retention (config; `nwc_pct`, `receivable_days`, `retention_money`).
- Net debt trend (config; `net_debt_consol`).

## 3. The cycle
- Drivers and phase reading: Union and state capex, awarding pace, election-year effects, funding availability, commodity costs, payment cycle. Phase read (proposed): healthy when inflow meets guide and NWC is flat; stress when NWC rises two quarters running, the revenue guide is cut, or orders are cancelled. Compare inflow with the sub-sector, not only the company's past (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: Order-book cover (order book / revenue) with P/E (default `order_book_contractor`).
- Cross-check: EV/EBITDA; P/E on 5-year average EPS; working-capital days (default). Sum of the parts for L&T and Techno Electric (LEARN 3.8; proposed).
- What not to use, and why: P/B, because it is asset-light (default). P/E without checking cash conversion (LEARN section 2 reading 4).
- Adjustment from the default: Default kept; cash conversion (CFO vs EBITDA) added beside the multiple (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E (LTM): 5.76x to 98.62x, median 18.80x, n=15 (AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT)
  - EV/EBITDA (TTM): 4.19x to 28.29x, median 13.27x, n=15 (AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT)
  - P/E on 5-year average EPS: 12.80x to 694.64x, median 36.14x, n=16 (AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LCCPROJECT, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book / revenue and book quality; (2) Execution vs revenue guide; (3) EBITDA margin vs guide; (4) NWC days and CFO vs EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (several names are `blocked`); exclude engineering services (config).

## 6. Red flags and traps
- Retention and unbilled revenue rising faster than revenue.
- One client above 30% of the book.
- State-funded water schemes (JJM).
- Guide cuts: the price may fall less than earnings (LEARN 3.8, KEC).

## 7. Hypothesis template
> [Contractor] has [x] years of book with [y]% slow-moving or funding-dependent; margin [m]% against guide [g]%; NWC [d] days. It holds if inflow meets guide and NWC does not rise. It breaks if NWC rises two quarters running, the revenue guide is cut, or orders are cancelled. (LEARN 3.8 frame)

## 8. Macro to watch
- Union capex YTD vs budget (CGA monthly accounts)
- State capex (CAG state finance accounts)
- Bottom-up order inflow of the sub-sector

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- KEC (not held): working capital 138 to 155 days, revenue guide cut to 8-10% from 12-15% (LEARN 3.8; evidence file).
- Holding comparison table: LEARN 3.8 (L&T, NCC, Techno Electric, Q2 FY27).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
