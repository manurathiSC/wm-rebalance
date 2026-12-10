# Sub-sector note: Cement

Portfolio: Infra (SCTR_0005). Sub-sector id: `cement`. Cycle: 2026Q4 (setup quarter). Business type: commodity_converter. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (14): ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, GRASIM, INDIACEM, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO. Held in Infra: ULTRACEMCO. Approved profiles: ULTRACEMCO.

## 1. What it is and how it makes money
Convert limestone, coal or pet coke and power into cement and sell by the tonne. Profit is EBITDA per tonne x volume, so realisation and cost per tonne matter more than revenue. Source: LEARN_infra_analysis.md 3.13; profile ULTRACEMCO.

## 2. The KPIs that matter, and why
- Volume growth vs industry (config; UltraTech `consolidated_volume`).
- Capacity utilisation (config; `capacity_utilisation`).
- EBITDA per tonne vs the same quarter last year (config; `op_ebitda_ebitda_per_t`).
- Realisation and cost per tonne: power, fuel, freight (config; `grey_realisation`, `grey_fuel_cost_per_t`).
- Capacity additions and net debt through the capex cycle (config; `consolidated_net_debt`).

## 3. The cycle
- Drivers and phase reading: Housing and infra demand, regional price discipline, fuel costs, new capacity. Phase read (proposed): compare EBITDA per tonne to the same quarter last year (Q2 is seasonally weakest) and to the company's nine-quarter range, not quarter on quarter. Is volume share gained by price cuts (EBITDA/t falls) or by new capacity (EBITDA/t holds)? (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `commodity_converter`).
- Cross-check: EV per tonne of capacity; P/E on 5-year average EPS (default). The sector config proposes the opt-in metrics `pe_on_5y_avg_eps` and `ltm_vs_5y_avg_eps` for cement (2026-12-09; manager to confirm).
- What not to use, and why: P/E LTM alone (flatters at a margin peak) (default).
- Adjustment from the default: Default kept; EV per tonne is useful here because capacity is disclosed.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet. Left out of the ranges: GRASIM (holding company, valued in parts; design 7a).
  - EV/EBITDA (TTM): 8.78x to 47.47x, median 18.81x, n=11 (ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, JKCEMENT, JKLAKSHMI, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)
  - P/E on 5-year average EPS: 15.49x to 142.70x, median 49.91x, n=10 (BIRLACORPN, DALBHARAT, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)
  - P/B: 0.86x to 6.05x, median 1.69x, n=13 (ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, INDIACEM, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)
  - P/E (LTM): 12.60x to 73.07x, median 31.90x, n=13 (ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, INDIACEM, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Volume growth vs industry; (2) EBITDA per tonne vs same quarter last year; (3) Cost per tonne trend; (4) Net debt / EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; Grasim is `agent_review` and is a holding-company case (SOTP, no single group P/E, overlay).

## 6. Red flags and traps
- Quarter-on-quarter comparisons.
- Acquisitions inside YoY growth (use like-for-like).
- New businesses blurring cement EBITDA per tonne (LEARN 3.13).
- Grasim-type holding companies.

## 7. Hypothesis template
> [Cement maker] grows volume [x]% against the industry's [y]% while holding EBITDA per tonne at Rs [z] (same quarter last year); value assumes [EBITDA/t target] and EV/EBITDA of [m]x. It breaks if volume share is bought with lower EBITDA per tonne, or fuel costs rise without price increases. (LEARN 3.13 frame)

## 8. Macro to watch
- Core-sector cement production index (Office of the Economic Adviser, DPIIT, monthly)
- Cement price channel checks (broker notes; name the source)
- Pet coke and coal prices (Argus/Platts or equivalent; name the publisher)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- UltraTech EBITDA per tonne Rs 974 in Q2 FY27 vs Rs 909 a year ago; target Rs 1,400 by Mar-28 (LEARN 3.13; evidence file).
- Sub-sector median RoE 8.1%, P/B 1.91x (LEARN section 2).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
