# Sub-sector note: Telecom towers (adjacent ring)

Portfolio: Infra (SCTR_0005). Sub-sector id: `telecom_towers`. Cycle: 2026Q4 (setup quarter). Business type: contracted_cash_flow. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (1): INDUSTOWER. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Own towers and lease space to mobile operators on long contracts. Revenue is tenancies x rent per tenant, so it is rental-like. Source: LEARN_infra_analysis.md 3.15.

## 2. The KPIs that matter, and why
- Tenancies, towers and tenancy ratio (config; LEARN 3.15: ratio 1.63x).
- Rent per tenant (LEARN 3.15).
- Receivables: collections from weaker telcos (config).
- Pre-Ind AS EBITDA (LEARN 3.15).

## 3. The cycle
- Drivers and phase reading: Telecom capex and 5G rollout, tenant exits and renewals, collections from weaker telcos. Phase read (proposed): from net tenancy additions and rent per tenant trend.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA, pre-Ind AS where disclosed (default `contracted_cash_flow`).
- Cross-check: DCF of contracted rent; remaining contract life (default). Terminal value share of the DCF (LEARN 3.15: 43% of EV, (d)).
- What not to use, and why: P/E (depreciation and amortisation distort, default).
- Adjustment from the default: Default kept; yield is dropped as primary because the company is not an InvIT (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): one name only, 10.42x (INDUSTOWER); not a range
  - P/E (LTM): one name only, 14.07x (INDUSTOWER); not a range

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Net tenancy additions; (2) Rent per tenant; (3) Collections from weaker telcos.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; one-name sub-sector.

## 6. Red flags and traps
- Large tenant renewal discounts.
- Collections failing.
- Ind AS vs pre-Ind AS EBITDA mix-ups.

## 7. Hypothesis template
> [Towerco] adds tenancies at [x] a quarter with rent per tenant [stable/falling]; value is a DCF of contracted rent. It breaks if a telco's renewals come with large discounts or collections fall. (LEARN 3.15 frame)

## 8. Macro to watch
- Telecom capex and 5G rollout (TRAI quarterly performance indicators; operator filings)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Indus Towers: tenancy ratio 1.63x, rent per tenant Rs 41,036 a month, -1.6% YoY (LEARN 3.15; evidence file). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
