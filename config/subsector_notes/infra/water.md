# Sub-sector note: Water and wastewater (adjacent ring)

Portfolio: Infra (SCTR_0005). Sub-sector id: `water`. Cycle: 2026Q4 (setup quarter). Business type: order_book_contractor. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (1): WABAG. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Water and wastewater EPC plus operation and maintenance (O&M). EPC is lumpy and receivable-heavy; the O&M part is annuity-like. Source: LEARN_infra_analysis.md 3.14.

## 2. The KPIs that matter, and why
- Order inflow and book, as for EPC (config).
- EBITDA margin (config).
- Receivable days including contract assets (LEARN 3.14: WABAG 101 days company measure vs about 240 or 452 days from brokers).
- O&M share of the book (LEARN 3.14).

## 3. The cycle
- Drivers and phase reading: Government water spending (Jal Jeevan, AMRUT), overseas desalination awards, payment cycles. Phase read (proposed): treat cancellations and receivable days as the main gauge.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: Order-book cover with P/E (default `order_book_contractor`).
- Cross-check: EV/EBITDA; P/E on 5-year average EPS; working-capital days (default).
- What not to use, and why: P/B (asset-light, default).
- Adjustment from the default: Default kept; the O&M share can support a higher multiple on that part (LEARN 3.14).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E (LTM): one name only, 27.05x (WABAG); not a range
  - EV/EBITDA (TTM): one name only, 22.00x (WABAG); not a range

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book quality and cancellations; (2) EBITDA margin; (3) Receivable days (all definitions); (4) O&M share.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; one-name sub-sector: no within-group ranking is possible.

## 6. Red flags and traps
- Cancelled orders still in the reported book (LEARN 3.14: Yanbu desalination).
- Different receivable-day definitions.

## 7. Hypothesis template
> As for EPC, plus: O&M share [x]% supports a higher multiple; it breaks on cancellations or if receivables keep rising. (LEARN 3.14 frame)

## 8. Macro to watch
- Jal Jeevan Mission and AMRUT spending (Ministry of Jal Shakti / MoHUA dashboards)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- WABAG order book Rs 20,207 cr, with the Rs 23.3 bn Yanbu order still in the book after Motilal Oswal reported its cancellation on 27-Nov-26 (LEARN 3.14). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
