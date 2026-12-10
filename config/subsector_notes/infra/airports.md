# Sub-sector note: Airports

Portfolio: Infra (SCTR_0005). Sub-sector id: `airports`. Cycle: 2026Q4 (setup quarter). Business type: volume_asset_owner (non-aero) with a regulated aero side (LEARN type 1). Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (1): GMRAIRPORT. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Airport operators earn aero charges set under AERA tariff orders, plus non-aero revenue (retail, real estate, parking). Aero is regulated; non-aero follows passenger volume. Source: LEARN_infra_analysis.md 3.12.

## 2. The KPIs that matter, and why
- Passenger traffic growth (config; DGCA).
- Non-aero revenue growth and share (config).
- Tariff orders: AERA orders received or pending (config).
- Net debt (LEARN 3.12).

## 3. The cycle
- Drivers and phase reading: Passenger growth, AERA control-period orders, concession terms, non-aero mix. Phase read (proposed): from traffic vs prior year and whether tariff orders are pending. Aero yield above the allowed level is clawed back in the next control period (LEARN 3.12).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA, built as a sum of the parts (aero plus non-aero) (default `volume_asset_owner`; LEARN 3.12; proposed that the SOTP is the method).
- Cross-check: DCF at a stated cost of capital; EV per passenger (proposed).
- What not to use, and why: P/E (219x for the one name, meaningless after interest and depreciation, LEARN 3.12); P/B.
- Adjustment from the default: Method choice is large: LEARN 3.12 shows FY27E EV/EBITDA of 13.1x vs 25.2x from two brokers' methods. Always state the method (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): one name only, 35.77x (GMRAIRPORT); not a range
  - P/E (LTM): one name only, 219.38x (GMRAIRPORT); not a range

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Passenger traffic growth; (2) Non-aero revenue growth; (3) Tariff order status; (4) Net debt.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (GMR Airports is an override at Dec-26). Only one name, so no ranking is possible within the sub-sector.

## 6. Red flags and traps
- Aero yield above the allowed level (claw-back).
- Method-dependent valuation.
- Single-name sub-sector.

## 7. Hypothesis template
> [Airport] grows passengers [x]% and non-aero [y]%; aero earnings follow AERA orders. It breaks if traffic slows, a tariff order cuts the allowed yield, or the claw-back is larger than modelled. (LEARN 3.12 frame)

## 8. Macro to watch
- DGCA monthly domestic and international passenger traffic
- AERA tariff orders (AERA website)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- GMR Airports: broker FY27E EV/EBITDA 13.1x vs 25.2x depending on method (LEARN 3.12). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
