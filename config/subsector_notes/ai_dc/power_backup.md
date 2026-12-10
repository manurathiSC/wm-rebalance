# AI & DC sub-sector note: power_backup (DC lens)

Base note: config/subsector_notes/infra/capital_goods.md

Status: draft for S1 approval. All other sections are in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.power_backup.

Members here: CUMMINSIND (held), KIRLOSENG, POWERICA (all map to Infra capital_goods), TATAPOWER (maps to Infra power_generation; judge its core on `infra/power_generation.md` and read only the DC supply link here).

## DC lens
**Theme fit and DC share as a KPI**
- KPI: DC share of power-generation orders or sales, and HHP (high horsepower) genset orders (ai_dc.yaml power_backup.kpis).
- Cummins: DC is 30-40% of power-gen sales, about 12-16% of total sales (LEARN_ai_dc_analysis.md section 1); management says the share changes each quarter (profile CUMMINSIND, concall Nov-26 p.8, p.14).

**DC-specific red flags**
- Ex-DC growth: Macquarie's point on the Cummins call is that at 40% DC share, power generation excluding DC could be negative (LEARN section 5.4). Always compute power-gen growth with and without DC (proposed).
- Genset demand from DCs vs CPCB-IV pre-buying: separate the two (ai_dc.yaml nudge).
- HHP genset competition: "better availability of powergen nodes from peers" (Mirae, LEARN section 5.4).
- Tata Power: DC is a power-sale customer, not a business line; tier on named DC supply agreements only (proposed).

**Valuation adjustment (proposed):** none to the method; use the Infra capital_goods method. Flag when the price (Cummins about 23% EPS growth for ten years, LEARN section 5.4) rests on a DC share that management will not narrow. Peer range (d), market cap 2-Dec-26: P/E LTM 20.22x-52.73x, n=4 (CUMMINSIND, KIRLOSENG, TATAPOWER, POWERICA); EV/EBITDA TTM 16.93x-47.88x, n=4. Source `valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company]'s DC share is [x-y]% of power generation; the price needs ~[z]% growth. It holds if DC orders keep growing and power generation ex-DC grows; it breaks if DC growth is all that keeps power generation flat." (LEARN section 5.4)

**Macro to add:** DC MW additions (power demand per MW); CPCB emission norm transitions (Central Pollution Control Board notifications).

**What changed this quarter:** Dec-26 setup quarter. Cummins fell 13.4% vs layer peers -12.5% between 17-Sep and 3-Dec: the layer moved (LEARN section 6).
