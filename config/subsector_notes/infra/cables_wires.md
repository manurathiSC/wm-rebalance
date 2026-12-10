# Sub-sector note: Cables, wires and conductors

Portfolio: Infra (SCTR_0005). Sub-sector id: `cables_wires`. Cycle: 2026Q4 (setup quarter). Business type: commodity_converter. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (8): APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND. Held in Infra: APARINDS, KEI, POLYCAB. Approved profiles: APARINDS, KEI, POLYCAB.

## 1. What it is and how it makes money
Convert copper and aluminium into power cables, building wires, conductors and specialty products, and sell to utilities, industry and retail. Money is the margin over the metal, so volume and mix matter more than revenue. Source: LEARN_infra_analysis.md 3.7.

## 2. The KPIs that matter, and why
- C&W volume growth, not value (config; copper inflates value) (profile ids vary: Polycab `wc_revenue_growth`, APAR `conductor_volume`).
- Mix: institutional vs retail, export share (config; `exports_share`, `export_mix`).
- EBITDA margin vs the company's own band (config; `ebitda_margin`).
- Capacity and capex on schedule, utilisation (config).
- Working-capital days vs normal (config; Polycab `working_capital_days_closing`).

## 3. The cycle
- Drivers and phase reading: Power and real-estate capex, utility orders, copper and aluminium prices, channel inventory, new entrants. Phase read (proposed): strong while volume grows in double digits excluding metal and margin sits in or above the band; a late sign is working capital far below normal (it reverts) or margin returning to the band without volume making up. Strip the copper effect from revenue growth before marking (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `commodity_converter`).
- Cross-check: EV per tonne or per unit of capacity; P/E on 5-year average EPS (default). EV per tonne is rarely disclosed for cables, so P/E on 5-year average EPS is the usual cross-check (proposed).
- What not to use, and why: P/E LTM alone (flatters at a margin peak) (default).
- Adjustment from the default: Default kept; EV per tonne replaced by ex-metal volume growth read next to the multiple (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 22.02x to 122.71x, median 24.30x, n=8 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND)
  - P/E on 5-year average EPS: 29.14x to 573.85x, median 66.62x, n=8 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND)
  - LTM EPS vs 5-year average EPS: 1.44x to 8.18x, median 1.94x, n=7 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES)
  - P/E (LTM): 17.93x to 76.88x, median 34.15x, n=7 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Volume growth ex-metal; (2) EBITDA margin vs own band; (3) Working-capital days vs normal; (4) Capacity added on schedule.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; the config excludes consumer electricals (Havells, V-Guard), EMS and electrodes.

## 6. Red flags and traps
- Revenue growth mostly from copper.
- Working capital far below normal.
- Acceptances counted as net cash (LEARN 3.7: KEI).
- New large-group entrants cutting prices.
- The EV/EBITDA maximum in the range is likely a distorted EBITDA base; read the median.

## 7. Hypothesis template
> [Company] grows cable volume at [x]% (ex-metal) with margin at [y]% against a normal band of [a-b]%. The price assumes margin near today's level. It breaks if volume growth falls below [x] once copper stabilises, or margin returns to the band without volume making up. (LEARN 3.7 frame)

## 8. Macro to watch
- LME copper and aluminium prices
- Power and real-estate capex (CGA monthly capex; RERA launches)
- Competitive entry news (company announcements)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Peer group fell about 14-15% between 16-Sep and 3-Dec-26; KEI fell 10-11.5% on results day on a wires and cables margin of 11.3% vs 12.0% expected (LEARN 3.7; returns_SCTR_0005.csv).
- UltraTech launched an Ultravolt wires business on 3-Sep-26 (LEARN 3.7).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
