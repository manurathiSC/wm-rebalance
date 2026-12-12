# Sub-sector note: Multi-metal group, mostly long steel (Metal, SCTR_0008)

Lasting note, not this quarter's verdict. No weights, no buy or sell calls. New judgements are marked **(proposed)**.
Member (holding, approved profile): SHYAMMETL (n=1). **Placement (proposed):** LEARN_metal_analysis.md s.1 and s.5.2 treat Shyam separately; metal_tracker/CLAUDE.md puts it in the integrated / flat steel row. The manager can fold it into `integrated_steel.md`.

## 1. What it is and how it makes money
Shyam makes pellets, sponge iron, ferro-alloys, carbon and stainless steel, aluminium foil, and runs captive power (LEARN s.1, s.5.2). Each segment earns a different EBITDA per tonne, so the blended figure moves with mix as well as price (LEARN s.5.2). The growth case is volume and moving to higher-value products.

## 2. The KPIs that matter
1. **Sales volume growth** (`sales_volume`, lakh tonnes) against the company's own growth guidance.
2. **Operating EBITDA** and EBITDA per tonne by segment (`operating_ebitda`, `ebitda`); do not compare the blended figure with a pure steel maker.
3. **Value-added share of mix** (stainless and foil realisation ids: `stainless_realisation`, `foil_realisation`).
4. **ROCE / ROE** (`roce_roe`) and **capex returns** (`capex`, `cfo`): growth capex must earn its cost of capital (LEARN s.5.2).
5. **Net debt** (`net_debt`) and `captive_power_share`, `nwc_days`.
Mark thresholds are not settled: **depends on open rule M3**.

## 3. The cycle
- **Drivers:** carbon-steel and stainless prices, ferro-alloy prices, power cost (captive), and the company's volume growth.
- **How to read the phase:** read each segment's EBITDA per tonne against its own history, and last-12-month EPS against the 5-year average (`ltm_vs_5y_avg_eps`).
- **Current reading:** not set: to be read from the sub-sector workbook. Sourced fact: Q2 FY27 profit was lifted by a depreciation change (written-down-value to straight-line, Rs 110 cr vs Rs 265 cr last quarter), explaining Rs 155 cr of the Rs 189 cr rise in pre-tax profit (LEARN s.5.2, Q2 FY27 evidence).

## 4. Valuation
- **Default** (business_types.yaml, commodity_converter, proposed): EV/EBITDA primary; EV per tonne and P/E on 5-year average EPS as cross-checks.
- **Adjustment (proposed):** EV per tonne is not usable (multi-metal, no single tonne). Use EV/EBITDA with P/E on 5-year average EPS and ROCE beside it.
- **Not used:** EV per tonne; blended EBITDA per tonne against steel-only peers; P/E LTM alone.
- **Normal range:** current peer range (d), market cap 2-Dec-26, n=1 (SHYAMMETL): no range from one name. Its own point: EV/EBITDA TTM 13.3x; P/E on 5-year average EPS 31.0x; LTM vs 5-year average EPS 1.15x; P/B 3.2x (valuation_metrics.csv). Historical range: no history yet.

## 5. Ranking and filters
- **Rank on fundamentals (proposed), when peers exist:** volume growth against guidance; EBITDA at constant depreciation; ROCE; net debt / EBITDA. Valuation shown beside, never a mark.
- **Filters:** liquidity; model eligibility (**depends on open rule M1**); ASM/GSM (**D2**); pledge; scope (**depends on open rule M2**: ferro-alloy and wire names such as IMFA, Usha Martin, Bansal Wire are undecided and would be its natural peers).

## 6. Red flags and traps
- Profit lifted by accounting: compare profit at constant depreciation (LEARN s.5.2).
- Blended EBITDA per tonne compared with steel-only firms (LEARN s.8 trap 6).
- Almost no broker coverage in our DB: one UBS target-price raise via news only (LEARN s.5.2). The valuation has no independent check.
- Premium multiple depends on 20-26% volume growth continuing (LEARN s.5.2).

## 7. Hypothesis template
"We hold SHYAMMETL because [volume growth / value-added share] should reach [figure, page] by [date], funded from [internal cash]. It is wrong if [volume growth falls below X, or ROCE below X, or EBITDA at constant depreciation falls for two quarters]."

## 8. Macro to watch (publisher and series; no values) (accepted by manager 2026-12-12)
Same steel inputs as the integrated note (Ministry of Steel / JPC, domestic prices), plus ferro-alloy price trackers, LME aluminium for the foil segment, and coal and power price notices.

## 9. What changed this quarter
Dec-26 is the setup quarter. Sourced: depreciation method change in Q2 FY27 (LEARN s.5.2); UBS target raise to Rs 1,550 reported in news (LEARN s.5.2); no other changes recorded.
