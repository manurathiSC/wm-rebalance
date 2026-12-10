# AI & DC sub-sector note: cooling (Cooling and thermal management)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed). Scope and KPIs: `config/sectors/ai_dc.yaml` layers.cooling.

Members: BLUESTARCO (held), KRN (held), VOLTAS.
- KRN: held (candidate_status.csv shows no Dec-26 fail). The launch override (intraday liquidity minimum 2.1% vs 20%) is listed under overrides_to_resolve in ai_dc.yaml and is still to be re-checked and logged by the manager.

## 1. What it is and how it makes money
- Chillers, precision air-conditioning, heat exchangers and projects that remove heat from DC halls.
- Blue Star and Voltas earn mostly from room ACs (seasonal); DC cooling sits in the projects and commercial segment (ai_dc.yaml nudge). KRN makes heat exchangers and sells to Daikin and others; copper and aluminium are passed through (LEARN_ai_dc_analysis.md section 5.5).
- Example: Blue Star management puts DC revenue at about Rs 2,000 cr, with a three-year path to Rs 4,000 cr; the basis (revenue or order book) is unsettled in the concall (profile BLUESTARCO, Q2 FY27 concall Pos and Plan). KRN DC revenue Rs 116 cr in Q2 FY27, spoken on the call, not a reported segment (profile KRN, concall Oct-26 p.15).

## 2. The KPIs that matter
From ai_dc.yaml (cooling.kpis):
1. DC / commercial cooling orders: named DC projects and the commercial projects order book.
2. Segment growth and margin: projects and commercial refrigeration (isolate it from room ACs).
3. Capacity: heat-exchanger or chiller capacity added (KRN).
4. DC share of revenue, for theme-fit tier (theme_fit).
5. Cash conversion (proposed): KRN's FY26 CFO was negative against positive EBITDA (LEARN section 5.5).

## 3. The cycle
- Drivers: DC MW additions; rack density and liquid-cooling adoption; metal prices for the product makers.
- Reading the phase: DC order book growth and the projects-segment margin, with room-AC seasonality removed (proposed).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: equipment_upcycle (KRN profile). The Blue Star profile says order_book_contractor; the two differ because Blue Star mixes consumer ACs and projects.
- **Main method (proposed):** P/E against the 5-year average EPS, read with DC order growth (equipment_upcycle default). For Blue Star, read it on the projects segment, not the room-AC business.
- **Cross-check:** EV/EBITDA; LTM vs 5-year average EPS.
- **Not used:** P/E LTM alone (flatters at a cycle peak); P/B (default). Adjustment (proposed): strip a one-off such as a warranty write-back from segment margin before using it (Blue Star PEIS 23.7% EBIT margin, LEARN section 5.5).
- **Normal range:** current peer range (d), market cap 2-Dec-26: P/E on 5y average EPS 86.51x-142.79x, n=3 (BLUESTARCO, KRN, VOLTAS). EV/EBITDA TTM 38.97x-66.07x, n=3. P/E LTM 55.25x-82.37x, n=3. Source `valuation_metrics.csv`. Historical range: no history yet.

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) DC order book and its growth, (2) projects-segment margin (ex one-offs), (3) cash conversion, (4) capacity added on schedule.
- Valuation shown beside, never as a mark.
- Filters: theme-fit tier; liquidity; model eligibility (`candidate_status.csv`).

## 6. Red flags and traps
- Room-AC seasonality driving the result and hiding the DC part.
- Metal pass-through: margin falls when copper rises (KRN EBITDA margin 15.27% vs 19.9%, LEARN section 5.5).
- Technology gap: Blue Star says it has no liquid-cooling technology yet (LEARN section 5.5; profile BLUESTARCO flag).
- A DC share that is only spoken on a call, not reported.
- Negative operating cash flow while revenue grows.

## 7. Hypothesis template
"[Company]'s DC business is Rs [x] cr ([y]% of revenue), in the [projects/product] segment, at an estimated [m]% margin. It holds if DC revenue grows to [target] and the segment margin moves toward [m]. It breaks if DC execution slips, or if cash conversion stays negative while revenue grows." (LEARN section 5.5)

## 8. Macro to watch
- DC MW additions (JLL, CBRE, Colliers India reports).
- Liquid-cooling adoption: global read-across from news and vendor results.
- LME copper and aluminium (London Metal Exchange) for product makers.

## 9. What changed this quarter
Dec-26 is the setup quarter.
- Blue Star rose 13.3% and KRN fell 24.6% between 17-Sep and 3-Dec (LEARN section 6, returns_SCNM_0027.csv).
- KRN DC revenue Rs 116 cr vs Rs 18 cr a year earlier (concall Oct-26 p.15).
