# Sub-sector note: Ports and marine infrastructure

Portfolio: Infra (SCTR_0005). Sub-sector id: `ports`. Cycle: 2026Q4 (setup quarter). Business type: volume_asset_owner. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (3): ADANIPORTS, GPPL, JSWINFRA. Held in Infra: ADANIPORTS, JSWINFRA. Approved profiles: ADANIPORTS, JSWINFRA.

## 1. What it is and how it makes money
Own and run ports and terminals and earn volume x tariff, plus logistics and marine services. Source: LEARN_infra_analysis.md 3.11; profiles ADANIPORTS, JSWINFRA.

## 2. The KPIs that matter, and why
- Cargo volume (MMT) vs the FY guide and market share (config; JSW Infra `port_cargo_mt`).
- Capacity additions (MTPA) and acquisitions (config; Adani `capacity_target_mntpa`).
- EBITDA margin or per tonne, by segment (config; Adani `domestic_ebitda_margin`).
- Leverage: net debt / EBITDA (config; Adani `net_debt_to_ebitda`).

## 3. The cycle
- Drivers and phase reading: Trade growth, container rates, own capacity vs utilisation, third-party vs captive cargo, acquisitions. Phase read (proposed): expansion while volumes track the guide run-rate and new berths are on schedule; strain when utilisation is near full with no new capacity or when market share slips. Use the latest monthly print, not just the quarter (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `volume_asset_owner`).
- Cross-check: EV per unit of capacity or volume; P/E on 5-year average EPS (default). Sum of the parts for multi-segment owners (LEARN 3.11).
- What not to use, and why: P/B (book is historic cost, default).
- Adjustment from the default: Default kept.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 12.32x to 31.63x, median 19.25x, n=3 (ADANIPORTS, GPPL, JSWINFRA)
  - P/E on 5-year average EPS: 22.68x to 66.93x, median 45.27x, n=3 (ADANIPORTS, GPPL, JSWINFRA)
  - P/E (LTM): 14.99x to 57.51x, median 31.35x, n=3 (ADANIPORTS, GPPL, JSWINFRA)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Cargo volume vs guide and market share; (2) EBITDA per tonne or margin; (3) Capacity on schedule vs utilisation; (4) Net debt / EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; keep group governance news (Adani) separate from operations on the card (config nudge).

## 6. Red flags and traps
- Growth from acquisitions while domestic growth is low.
- Captive cargo presented as market growth.
- Leverage rising after acquisitions.
- Only 3 names have values.

## 7. Hypothesis template
> [Port] grows volume [x]% against the market's [y]% at EBITDA per tonne of Rs [z]; growth needs [new capacity] on schedule because utilisation is [u]%. It breaks if monthly volumes run below the guide run-rate, market share keeps slipping, or leverage rises above [2.5x]. (LEARN 3.11 frame)

## 8. Macro to watch
- IPA major-port cargo monthly (Indian Ports Association)
- India merchandise exports and imports (Ministry of Commerce EXIM data)
- Container freight rates (Drewry WCI or equivalent; name the publisher)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Adani Ports blended EBITDA per tonne Rs 394 to Rs 478 in two years, domestic share 27.6% (LEARN 3.11; evidence file).
- JSW Infra price rests on FY28 EBITDA of Rs 5,000 cr vs Rs 2,604 cr in FY26; third-party cargo 45% (LEARN 3.11).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
