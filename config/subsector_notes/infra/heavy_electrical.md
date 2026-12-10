# Sub-sector note: Heavy electrical and T&D equipment

Portfolio: Infra (SCTR_0005). Sub-sector id: `heavy_electrical`. Cycle: 2026Q4 (setup quarter). Business type: equipment_upcycle. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (16): ABB, ATLANTAELE, BHEL, CGPOWER, ENRIN, GVT&D, KANOHAR, POWERINDIA, QPOWER, SCHNEIDER, SHILCTECH, SIEMENS, TARIL, TDPOWERSYS, TRITURBINE, VOLTAMP. Held in Infra: CGPOWER, ENRIN, SIEMENS. Approved profiles: CGPOWER, ENRIN, GVT&D, SCHNEIDER, SIEMENS, TDPOWERSYS.

## 1. What it is and how it makes money
Makers of transformers, switchgear, HVDC, motors and turbines for utilities, industry and data centres. They book orders, build over 12-24 months and bill on delivery. Profit follows order inflow, price and capacity. Source: LEARN_infra_analysis.md 3.4.

## 2. The KPIs that matter, and why
- Order inflow YoY and export share (config; profile ids `order_inflow`, `new_orders`, `orders_quarter`).
- Order book and book-to-bill (config; `order_backlog`, `order_book`).
- Revenue execution vs order book and guidance (config).
- EBITDA margin vs band, and gross vs EBITDA margin to tell price from operating leverage (config; LEARN 3.4).
- Working capital days and advances (config).

## 3. The cycle
- Drivers and phase reading: Grid and industrial capex, data-centre demand, exports, copper and CRGO steel, transformer lead times and new industry capacity. Phase read (proposed): upcycle while inflow exceeds revenue and gross margin is stable or rising; late cycle when gross margin falls with flat EBITDA margin (price fading), inflow falls below revenue for two quarters, or management talks of pricing pressure. Separate the domestic T&D cycle from exports and from data-centre demand (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: P/E against the 5-year average EPS, read with order growth (default `equipment_upcycle`).
- Cross-check: EV/EBITDA; LTM vs 5-year average EPS (default). Reverse P/E (years of growth the price needs) as context (LEARN 3.2).
- What not to use, and why: P/E LTM alone (flatters at a cycle peak); P/B (default).
- Adjustment from the default: Default kept. Add: where a company has distinct segments (CG Power: power systems, industrial, semiconductor), value the parts (LEARN 3.4 broker SOTPs) (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E on 5-year average EPS: 38.87x to 377.46x, median 147.20x, n=13 (ATLANTAELE, BHEL, CGPOWER, GVT&D, KANOHAR, POWERINDIA, QPOWER, SCHNEIDER, SHILCTECH, TARIL, TDPOWERSYS, TRITURBINE, VOLTAMP)
  - LTM EPS vs 5-year average EPS: 1.21x to 4.13x, median 2.51x, n=12 (ATLANTAELE, BHEL, CGPOWER, GVT&D, POWERINDIA, QPOWER, SCHNEIDER, SHILCTECH, TARIL, TDPOWERSYS, TRITURBINE, VOLTAMP)
  - EV/EBITDA (TTM): 18.48x to 125.57x, median 48.25x, n=15 (ATLANTAELE, BHEL, CGPOWER, ENRIN, GVT&D, KANOHAR, POWERINDIA, QPOWER, SCHNEIDER, SHILCTECH, SIEMENS, TARIL, TDPOWERSYS, TRITURBINE, VOLTAMP)
  - P/E (LTM): 29.47x to 161.55x, median 66.63x, n=15 (ABB, ATLANTAELE, BHEL, CGPOWER, ENRIN, GVT&D, POWERINDIA, QPOWER, SCHNEIDER, SHILCTECH, SIEMENS, TARIL, TDPOWERSYS, TRITURBINE, VOLTAMP)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order inflow vs revenue (book-to-bill); (2) Order book / revenue; (3) EBITDA margin and gross-margin trend; (4) Working capital days.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; override/blocked names flagged; use fiscal year-ends carefully (Siemens 18-month FY26, Siemens Energy India Oct-Sep year).

## 6. Red flags and traps
- Siemens' 18-month FY26 after demerger; check before YoY.
- TD Power 1:2 split: pre-split targets.
- Related-party export orders that lapse (GE Vernova T&D).
- Margin peak: gross margin falling while EBITDA margin flat.
- Same names appear in AI & DC; do not count the same demand twice.

## 7. Hypothesis template
> [Company]'s price needs about [x]% EPS growth for ten years. Thesis: book-to-bill stays above [1.0-1.2] and EBITDA margin holds near [y]%. It breaks if gross margin falls with flat EBITDA margin, if inflow stays below revenue for two quarters, or if management cites pricing pressure or new competitor capacity. (LEARN 3.4 frame)

## 8. Macro to watch
- Aggregate order inflow of the sub-sector (bottom-up from company decks)
- CEA National Electricity Plan, transmission (CEA)
- Transformer lead times (broker/industry commentary, name the source)
- Copper (LME) and CRGO steel prices

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Pricing signals in Q2 FY27 calls: 'slight pressure' (GE Vernova T&D MD), transformer prices 'plateaued' (analyst on the Siemens Energy India call) (LEARN 3.4; evidence files under learn/2026Q4/evidence/).
- Sub-sector median P/E 66.6x, P/B 17.8x (LEARN section 2, workbook 2-Dec-26).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
