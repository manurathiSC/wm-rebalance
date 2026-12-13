# Sub-sector pack: AI & Data Center Value Chain Theme (SCNM_0027) / review group `power_for_dc`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: power_backup, renewable_power_for_dc. Holdings in this group: CUMMINSIND. Universe names: 12.

Benchmark Nifty 500. Returns file for context: `ai_dc_theme/rebalance_2026Q4/data/returns_SCNM_0027.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| power_backup | 1 | POWERICA | eligible | 55.3 | True |  |
| power_backup | 2 | KIRLOSENG | eligible | 44.4 | True |  |
| power_backup | 3 | TATAPOWER | eligible | 36.5 | False |  |
| renewable_power_for_ | 1 | SUZLON | eligible | 57.3 | True |  |
| renewable_power_for_ | 2 | SAATVIKGL | eligible | 55.6 | True |  |
| renewable_power_for_ | 3 | WAAREEENER | eligible | 47.6 | False |  |
| renewable_power_for_ | 4 | SWSOLAR | override | 34.6 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| renewable_power_for_ | 5 | INOXGREEN | override | 28.4 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| renewable_power_for_ | 6 | INOXWIND | eligible | 27.5 | False |  |
| renewable_power_for_ |  | WAAREERTL | blocked | 58.7 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2) |
| renewable_power_for_ |  | CLEANMAX | blocked | 50.2 | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90) |

## 2. Sub-sector `power_backup`: Power supply and backup (gensets, engines, power for DCs)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_share_powergen_orders` (shared): DC share of power-gen orders: DC orders / share of the power-gen segment; HHP gensets
- `powergen_segment_growth` (shared): Power-gen segment growth: segment revenue YoY
- `ebitda_margin` (shared): EBITDA margin: vs guidance

Nudge questions: Genset demand from DCs vs CPCB-IV norm pre-buying: separate the two.

Macro indicators listed: DC MW additions (power demand per MW); CPCB emission norm transitions

### Sub-sector note (`config/subsector_notes/infra/capital_goods.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Industrial capital goods with infra and power end-markets (adjacent ring)

Portfolio: Infra (SCTR_0005). Sub-sector id: `capital_goods`. Cycle: 2026Q4 (setup quarter). Business type: equipment_upcycle. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (5): CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX. Held in Infra: none. Approved profiles: CUMMINSIND.

## 1. What it is and how it makes money
Makers of gensets, engines, boilers and gears. They are in the universe only if at least 40% of revenue comes from power, infra or construction end-markets (config rule, checked in the deck). Source: LEARN_infra_analysis.md 3.5; profile CUMMINSIND.

## 2. The KPIs that matter, and why
- Order inflow and book, as for heavy_electrical (config; Cummins discloses no order book, visibility two to three months, LEARN 3.5).
- Power-gen and infra share of revenue vs the 40% gate (config; Cummins `data_centre_share_of_power_gen`).
- EBITDA / operating margin vs guidance (config; `operating_margin`, `gross_margin`).
- Domestic vs export sales split (Cummins `exports_sales`).

## 3. The cycle
- Drivers and phase reading: Data-centre and infra genset demand, emission-norm changes (pre-buying inflates demand), input costs. Phase read (proposed): separate pre-buying from underlying demand; margin held below its recent level for two quarters is a late-cycle signal.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: P/E against the 5-year average EPS, read with order growth (default `equipment_upcycle`).
- Cross-check: EV/EBITDA; LTM vs 5-year average EPS (default).
- What not to use, and why: P/E LTM alone; P/B (default).
- Adjustment from the default: Default kept; where no order book is disclosed, read with end-market sales growth instead (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E on 5-year average EPS: 32.60x to 72.37x, median 54.51x, n=5 (CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX)
  - EV/EBITDA (TTM): 19.78x to 47.88x, median 29.28x, n=5 (CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX)
  - P/E (LTM): 20.22x to 52.73x, median 48.75x, n=5 (CUMMINSIND, ELECON, KIRLOSENG, POWERICA, THERMAX)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Infra and power share vs the 40% gate; (2) Sales or order growth in those end-markets; (3) Operating margin trend; (4) Export mix.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; the 40% gate must be confirmed from the deck. A holding here needs an explicit reason (ring: adjacent).

## 6. Red flags and traps
- Emission-norm pre-buying (config; not quantified in sources this quarter).
- Margin squeezed by input costs in orders already priced (LEARN 3.5, Cummins Q2).
- Counting data-centre demand twice with the AI & DC portfolio.

## 7. Hypothesis template
> [Company]'s infra/power share is [x]% (gate: 40%). Value depends on [end-market] demand and margin holding near [y]%. It breaks if margin stays below [y] for two quarters or the end-market share drops. (LEARN 3.5 frame)

## 8. Macro to watch
- Data-centre and infra genset demand (bottom-up from decks)
- CPCB emission norm changes for gensets (CPCB notifications)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Cummins India operating margin fell to 15.3% in Q2 FY27 on input costs, from 21.4% in FY26 (LEARN 3.5; profile CUMMINSIND).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Sub-sector note (`config/subsector_notes/ai_dc/power_backup.md`; lasting; items marked proposed are not yet approved)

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

### Workbook 1: members (4) and peer table of the shared KPIs (`power_backup/peer_table.csv`, 12 rows)

Members: CUMMINSIND (held); KIRLOSENG (eligible); POWERICA (eligible); TATAPOWER (eligible)

**dc_share_powergen_orders**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | Q2 FY27 | between 30% and 40% | % | not stated |  | CUMMINSIND/screener/Q2FY27/transcript_Nov_2026.txt: p.8 | 2026-11-16 | ok | DC share of power-gen sales, not orders (same statement as K10); searched deck and concall; year-ago |
| KIRLOSENG | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; data centre order delayed, no share or value given |
| POWERICA | eligible | Q2 FY27 | ~20% | % | not stated |  | POWERICA/screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-05 | definition_changed | data centre share of Q2 FY27 generator set revenue, not of orders |
| TATAPOWER | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-11 | not_disclosed | Not in deck or concall; searched deck and concall |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | Q2 FY27 | 15.3 | % | not stated |  | CUMMINSIND/broker/Q2FY27/Main_CUMMINSIND_Q2FY27_2e88e18: p.2 | 2026-11-17 | ok | Printed as OPM (%) in broker table; no separate EBITDA line in pack; OPM row, same line as current v |
| KIRLOSENG | eligible | Q2 FY27 | 11.0% | % | standalone |  | KIRLOSENG/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | ok | standalone quarterly P&L; same item as K03, copied |
| POWERICA | eligible | Q2 FY27 | 15.2% | % | consolidated |  | POWERICA/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-05 | ok | reported EBITDA margin |
| TATAPOWER | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-11 | not_disclosed | Consolidated margin not printed; segment margins only (p50, p51) |

**powergen_segment_growth**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | Q2 FY27 | 2% | % | not stated |  | CUMMINSIND/screener/Q2FY27/transcript_Nov_2026.txt: p.3 | 2026-11-16 | ok | Domestic power-gen sales down 2% YoY (call p.3); broker p.1 also says power-gen down 2%; searched de |
| KIRLOSENG | eligible | Q2 FY27 | 17% | % | standalone |  | KIRLOSENG/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | ok | standalone Powergen YoY as printed; Q2 FY26 678 to Q2 FY27 792 |
| POWERICA | eligible | Q2 FY27 | 14% | % | not stated |  | POWERICA/screener/Q2FY27/transcript_Nov_2026.txt: p.5 | 2026-11-16 | definition_changed | Cummins-powered genset YoY per transcript p5; deck gives generator set segment H1 YoY 12.7% on p33 |
| TATAPOWER | eligible | Q2 FY27 |  |  | consolidated |  | TATAPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.42 | 2026-11-11 | not_disclosed | Growth % not printed; thermal, coal and hydro revenue 5,883 vs 2,336 Q2 FY26 on this page |

### Workbook 2: peer quarterly P&L (`power_backup/peer_pnl.csv`, 32 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | 3170.0 | 3055.0 | 3011.0 | 3426.0 | 3301.0 | +4.1% |
| KIRLOSENG | eligible | 1951.0 | 1873.0 | 2116.0 | 2000.0 | 2284.0 | +17.1% |
| POWERICA | eligible | 832.0 | 763.0 | 801.0 | 780.0 | 848.0 | +1.9% |
| TATAPOWER | eligible | 15545.0 | 13948.0 | 14900.0 | 19051.0 | 19636.0 | +26.3% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | 21.9 | 20.8 | 21.3 | 18.0 | 15.3 | -6.6 |
| KIRLOSENG | eligible | 19.6 | 17.7 | 17.8 | 15.0 | 14.8 | -4.8 |
| POWERICA | eligible | 15.5 | 10.2 | 10.5 | 13.6 | 14.9 | -0.6 |
| TATAPOWER | eligible | 21.2 | 21.9 | 17.4 | 20.3 | 18.7 | -2.5 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | 622.0 | 486.0 | 649.0 | 609.0 | 507.0 | -18.5% |
| KIRLOSENG | eligible | 159.0 | 109.0 | 155.0 | 111.0 | 130.0 | -18.2% |
| POWERICA | eligible | 84.0 | 98.0 | 45.0 | 64.0 | 71.0 | -15.5% |
| TATAPOWER | eligible | 1245.0 | 1194.0 | 1416.0 | 1401.0 | 1652.0 | +32.7% |

### Workbook 3: valuation (`power_backup/valuation.csv`, 110 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | held | 118746.9 | 47.88 | 52.7298 | 72.37 | 1.43 | 14.0112 | 1.53 | -3937.3 | 114809.6 | 2398.0 | 26.0121 |
| KIRLOSENG | eligible | 25112.3 | 24.38 | 48.7466 | 62.48 | 1.28 | 6.9367 | n/m out | 4284.8 | 29397.1 | 1205.8 | 26.0121 |
| POWERICA | eligible | 6044.8 | 19.78 | 20.2159 | 40.31 | 2.178 | 3.0359 | n/m out | -862.5 | 5182.3 | 262.0 | 26.0121 |
| TATAPOWER | eligible | 103225.4 | 16.93 | 24.0147 | 29.98 | 1.242 | 2.6155 | n/m out | 63472.4 | 166697.9 | 9844.6 | 18.3366 |
| **median (all in range)** | | 64168.85 | 22.08 | 36.38 | 51.39 | 1.35 | 4.99 | 1.53 | 1711.15 | 72103.35 | 1801.9 | 26.01 |
| **trimmed min** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=1) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **trimmed max** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=1) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **full min** | | 6044.8 | 16.93 | 20.22 | 29.98 | 1.24 | 2.62 | 1.53 | -3937.3 | 5182.3 | 262.0 | 18.34 |
| **full max** | | 118746.9 | 47.88 | 52.73 | 72.37 | 2.18 | 14.01 | 1.53 | 63472.4 | 166697.9 | 9844.6 | 26.01 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/CUMMINSIND/screener/page.html top rati / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/CUMMINSIND/quarterly.csv Operating Pro / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`power_backup/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| DC MW additions (power demand per MW) |  |  |  |  |  |  | to fetch |
| CPCB emission norm transitions |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`power_backup/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Peer median EBITDA margin, latest quarter | 15.1 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 20.4 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 10.6 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -16.9 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`power_backup/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/power_backup/power_backup_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `renewable_power_for_dc`: Renewable power and equipment sold to DCs

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_green_power_orders` (shared): DC / C&I green-power orders: named DC or C&I captive orders (MW)

Nudge questions: These are renewable-energy companies first. Unless they name DC customers, they belong in Infra, not here.

Macro indicators listed: C&I renewable PPAs signed by DC operators

### Sub-sector note (`config/subsector_notes/infra/renewable_equipment.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Renewable equipment (wind turbines, solar modules and cells, O&M)

Portfolio: Infra (SCTR_0005). Sub-sector id: `renewable_equipment`. Cycle: 2026Q4 (setup quarter). Business type: policy_protected_manufacturer. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (10): EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, SWSOLAR, UTLSOLAR, VIKRAMSOLR, WAAREEENER. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Makers of wind turbines and solar modules and cells, selling into a market protected by ALMM lists and duties, plus some exports. Margin depends on module price, policy support and capacity utilisation. Source: LEARN_infra_analysis.md 3.6.

## 2. The KPIs that matter, and why
- Order book (GW or MW) and customer mix (config).
- Execution: MW delivered or commissioned vs guidance (config).
- Manufacturing capacity and backward integration on schedule (config).
- EBITDA margin vs guidance and its normalised level; how much rests on policy (config; LEARN 3.6).
- Receivables and working-capital days (config).

## 3. The cycle
- Drivers and phase reading: Domestic demand from tenders, ALMM and duty changes, US tariffs and credits, global module prices, industry capacity additions. Phase read (proposed): peak when margins sit above management's own 'normalised' level, industry capacity is rising fast and the P/E is low on earnings far above the 5-year average. Policy dependence is the first question (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `policy_protected_manufacturer`).
- Cross-check: P/E on 5-year average EPS; margin with and without the protection from the deck (default).
- What not to use, and why: P/E LTM on peak margins (protection can be withdrawn); P/B (default). A low P/E here is a warning, not a bargain (LEARN 3.6).
- Adjustment from the default: Default kept.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 5.69x to 189.08x, median 14.61x, n=9 (EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, UTLSOLAR, VIKRAMSOLR, WAAREEENER)
  - P/E on 5-year average EPS: 37.05x to 217.42x, median 51.27x, n=8 (EMMVEE, INOXGREEN, PREMIERENE, SAATVIKGL, SUZLON, UTLSOLAR, VIKRAMSOLR, WAAREEENER)
  - P/E (LTM): 13.30x to 33.71x, median 22.00x, n=10 (EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, SWSOLAR, UTLSOLAR, VIKRAMSOLR, WAAREEENER)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book and execution vs guidance; (2) EBITDA margin vs normalised level; (3) Share of margin from policy (from the deck); (4) Receivable days.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; several names are recent listings with short history (5-year EPS may be missing).

## 6. Red flags and traps
- Margin that rests on a policy end date.
- Low P/E at peak earnings.
- Industry cell and module capacity growing faster than demand.
- Policy incentive counted as core margin (LEARN 3.6: Waaree, US incentive).

## 7. Hypothesis template
> [Company] earns [x]% margin against a normalised [y]%; the price already assumes normalisation (P/E on 5-year average EPS [z]x). It holds if margin stays above [y] as industry capacity grows; it breaks on a policy change or if margin falls below normalised. (LEARN 3.6 frame)

## 8. Macro to watch
- MNRE monthly capacity additions
- ALMM list changes (MNRE orders)
- Module and cell price trend (industry price trackers; name the publisher)
- US and EU trade actions on solar (USTR/USITC, EU notices)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Suzlon margin 14.8% against 18.6% a year ago, with 16.5-17% called normalised; Waaree margin down over five quarters (LEARN 3.6; evidence files; Q2 FY27).
- Sub-sector median forward P/E 11.7x, the lowest in Infra (LEARN section 2). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Sub-sector note (`config/subsector_notes/ai_dc/renewable_power_for_dc.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: renewable_power_for_dc (DC lens)

Base note: config/subsector_notes/infra/renewable_equipment.md

Status: draft for S1 approval. All other sections are in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.renewable_power_for_dc.

Mapping choice: five of the eight members (SUZLON, INOXWIND, INOXGREEN, WAAREEENER, SAATVIKGL, SWSOLAR; Infra universe subsector renewable_equipment) are equipment or EPC makers, so the base is renewable_equipment, not renewable_ipp. Exceptions: CLEANMAX is an Infra renewable_ipp name (judge on `infra/renewable_ipp.md`); WAAREERTL is listed under Infra epc. No member is held.
- INOXGREEN: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SWSOLAR: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- WAAREERTL: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)
- CLEANMAX: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90)

## DC lens
**Theme fit and DC share as a KPI**
- Default tier is low (ai_dc.yaml tier_default). KPI: named DC or C&I green-power orders or PPAs (MW, customer, date). Without them the name belongs in Infra, not here (ai_dc.yaml nudge).
- Our sources name no DC power purchase agreements for these companies this quarter (LEARN_ai_dc_analysis.md section 5.9).
- A low-tier name can be held only with a dated DC order in the last 2 quarters (theme_fit rule).

**DC-specific red flags**
- "GW DC" meaning direct-current solar capacity, not data centres. Grade D (evidence_grades rule).
- C&I captive orders counted as DC orders when the buyer is not a data centre.
- Margin normalisation and policy risk (ALMM, duties) dominate the price, not DC (LEARN section 5.9).

**Valuation adjustment (proposed):** none; use the Infra method (policy_protected_manufacturer default: EV/EBITDA, margin with and without protection). Do not give a DC premium. Peer range (d), market cap 2-Dec-26: EV/EBITDA TTM 11.18x-189.08x, n=7 (INOXGREEN, INOXWIND, SAATVIKGL, SUZLON, WAAREEENER, WAAREERTL, CLEANMAX); P/E LTM 17.80x-86.00x, n=8. Source `valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company] has [x] MW of named DC or C&I power orders from [customers], [y]% of its order book. Theme fit holds only if a dated DC order appears in two quarters; otherwise judge it in Infra." (proposed)

**Macro to add:** C&I renewable PPAs signed by DC operators (company announcements; ai_dc.yaml).

**What changed this quarter:** Dec-26 setup quarter. No sourced DC-specific change for this layer (LEARN section 5.9).

### Workbook 1: members (8) and peer table of the shared KPIs (`renewable_power_for_dc/peer_table.csv`, 6 rows)

Members: CLEANMAX (blocked); INOXGREEN (override); INOXWIND (eligible); SAATVIKGL (eligible); SUZLON (eligible); SWSOLAR (override); WAAREEENER (eligible); WAAREERTL (blocked)

**Banners (print each, unchanged, on every line that mentions the name):**

- INOXGREEN: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SWSOLAR: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- WAAREERTL: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)
- CLEANMAX: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90)

**dc_green_power_orders**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INOXGREEN | override (banner) | Q2 FY27 |  |  |  |  |  | 2026-11-13 | not_disclosed | No DC or C&I captive green-power order named or sized in deck or concall summaries; searched deck an |
| INOXWIND | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no DC or C&I captive order MW printed; C&I customers named without MW |
| SAATVIKGL | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |
| SUZLON | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched broker and concall; no MW of named DC or C&I captive orders; DevCo 900 MW and Renom 178 MW  |
| SWSOLAR | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | No DC or C&I captive order named; Q2 orders were a 534 MW Rajasthan BOS project and 2 x 308 MWh BESS |
| WAAREEENER | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; 1,700+ MW PPA (p.32) is utilities and C&I PPAs, not captive orders |

### Workbook 2: peer quarterly P&L (`renewable_power_for_dc/peer_pnl.csv`, 56 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| INOXGREEN | override | 82.0 | 78.0 | 69.0 | 43.0 | 89.0 | +8.5% |
| INOXWIND | eligible | 1119.0 | 1207.0 | 1244.0 | 814.0 | 1354.0 | +21.0% |
| SAATVIKGL | eligible | 768.0 | 1257.0 | 1608.0 | 511.0 | 903.0 | +17.6% |
| SUZLON | eligible | 3871.0 | 4236.0 | 5493.0 | 3829.0 | 4876.0 | +26.0% |
| SWSOLAR | override | 1749.0 | 2092.0 | 1946.0 | 1590.0 | 1528.0 | -12.6% |
| WAAREEENER | eligible | 6066.0 | 7565.0 | 8480.0 | 7932.0 | 7518.0 | +23.9% |
| WAAREERTL | blocked | 775.0 | 851.0 | 1102.0 | 924.0 | 1058.0 | +36.5% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| INOXGREEN | override | 6.1 | 24.4 | -4.3 | -2.3 | 40.4 | +34.3 |
| INOXWIND | eligible | 20.4 | 23.4 | 16.1 | 18.7 | 15.1 | -5.3 |
| SAATVIKGL | eligible | 14.1 | 12.0 | 6.7 | 6.7 | 4.9 | -9.2 |
| SUZLON | eligible | 18.6 | 17.4 | 17.5 | 15.5 | 14.8 | -3.8 |
| SWSOLAR | override | 0.2 | 3.2 | 7.5 | 5.0 | 3.7 | +3.5 |
| WAAREEENER | eligible | 23.2 | 25.5 | 18.6 | 18.2 | 17.8 | -5.4 |
| WAAREERTL | blocked | 20.4 | 18.7 | 18.8 | 18.7 | 15.1 | -5.3 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| INOXGREEN | override | 28.0 | 25.0 | 28.0 | 41.0 | 44.0 | +57.1% |
| INOXWIND | eligible | 121.0 | 127.0 | 106.0 | 64.0 | 69.0 | -43.0% |
| SAATVIKGL | eligible | 83.0 | 97.0 | 60.0 | 5.0 | 20.0 | -75.9% |
| SUZLON | eligible | 1279.0 | 445.0 | 1114.0 | 305.0 | 394.0 | -69.2% |
| SWSOLAR | override | -478.0 | 2.0 | 142.0 | 53.0 | 17.0 |  |
| WAAREEENER | eligible | 878.0 | 1107.0 | 1126.0 | 892.0 | 754.0 | -14.1% |
| WAAREERTL | blocked | 116.0 | 120.0 | 156.0 | 119.0 | 81.0 | -30.2% |

### Workbook 3: valuation (`renewable_power_for_dc/valuation.csv`, 154 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CLEANMAX | blocked | 15362.4 | 33.19 | 86.0002 OUTLIER | 648.42 OUTLIER | 7.816 | 3.3121 | n/m out | 12116.9 OUTLIER | 27479.2 | 827.8 | 18.3366 |
| INOXGREEN | override | 4631.2 | 189.08 OUTLIER | 33.7104 | 217.42 | 6.871 | 2.7114 | n/m out | -523.1 | 4108.1 | 21.7 | 26.0121 |
| INOXWIND | eligible | 9289.3 | 14.61 | 29.94 | n/m out | n/m out | 1.4554 | n/m out | 833.2 | 10122.5 | 692.8 | 26.0121 |
| SAATVIKGL | eligible | 5266.6 | 11.18 | 23.4905 | 37.05 | 1.686 | 3.8695 | n/m out | 609.1 | 5875.7 | 525.5 | 14.5 |
| SUZLON | eligible | 50381.4 | 17.49 | 22.3025 | 43.53 | 1.889 | 5.3237 | n/m out | -1131.5 | 49249.9 | 2816.1 | 26.0121 |
| SWSOLAR | override | 3859.3 | n/m out | 18.8028 | n/m out | n/m out | 5.9396 | n/m out | -143.1 | 3716.2 | n/m out | 26.0121 |
| WAAREEENER | eligible | 69962.6 OUTLIER | 14.17 | 18.9475 | 45.97 | 2.616 | 4.8459 | n/m out | -4271.4 OUTLIER | 65691.2 | 4634.6 OUTLIER | 14.5 |
| WAAREERTL | blocked | 8291.4 | 11.51 | 17.8023 | 44.91 | 2.523 | 8.8739 | 0.0 | -242.7 | 8048.7 | 699.0 | 26.0121 |
| **median (all in range)** | | 8790.35 | 14.61 | 22.9 | 45.44 | 2.57 | 4.36 | 0.0 | -192.9 | 9085.6 | 699.0 | 26.01 |
| **trimmed min** | | 3859.3 | 11.18 | 17.8 | 37.05 | 1.69 | 1.46 | too few peers (n=1) | -1131.5 | 3716.2 | 21.7 | 14.5 |
| **trimmed max** | | 50381.4 | 33.19 | 33.71 | 217.42 | 7.82 | 8.87 | too few peers (n=1) | 833.2 | 65691.2 | 2816.1 | 26.01 |
| **full min** | | 3859.3 | 11.18 | 17.8 | 37.05 | 1.69 | 1.46 | 0.0 | -4271.4 | 3716.2 | 21.7 | 14.5 |
| **full max** | | 69962.6 | 189.08 | 86.0 | 648.42 | 7.82 | 8.87 | 0.0 | 12116.9 | 65691.2 | 4634.6 | 26.01 |
| **outlier tickers** | | WAAREEENER | INOXGREEN | CLEANMAX | CLEANMAX | none | none | too few peers (n=0) | CLEANMAX WAAREEENER | none | WAAREEENER | none |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`renewable_power_for_dc/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| C&I renewable PPAs signed by DC operators |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`renewable_power_for_dc/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Peer median EBITDA margin, latest quarter | 15.1 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 18.6 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 21.0 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -36.6 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`renewable_power_for_dc/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/renewable_power_for_dc/renewable_power_for_dc_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### CUMMINSIND (`cycles/2026Q4/cards/CUMMINSIND.md`, `CUMMINSIND.json`)

Checker verdict: **pass** (0 issues; `checks/CUMMINSIND.json`).

# Cummins India Ltd (CUMMINSIND): ai_dc HOLD-REVIEW

**Thesis (one line):** Cummins India makes diesel gensets and engines and says data centres are 30-40% of its domestic power-generation sales (concall p.8); the AI & DC seat holds if data-centre genset demand stays strong while price hikes win back a margin that fell to 15.3% (proposed thesis, setup quarter).
**Quarter in one line:** The numbers weakened and the company gave no outlook: OPM 15.3% vs 21.9% a year ago, operating profit -27.1% (broker p.2), domestic power-gen sales -2% YoY and -8% QoQ (concall p.3) on total sales +4.1% (d: 3,301 / 3,170); the price fell too (ai_dc lens -13.4%).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity % of days Rs 10 lakh < 25% of the day's value 100 vs >= 90, Rs 10 lakh as % of average daily value 0.034 vs < 20, as % of least-traded day 0.1221 vs < 50 (lookback 31-Aug to 30-Nov-2026); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` is not_found, the flag shows 1); MF holding 14.3326% vs >= 2.5; default probability (SDP) 0.0105 vs < 0.2. All pass, so no dedicated review. No banner (status `held` in `stage1/ai_dc/candidate_status.csv`). Soft checks failing, context only (workbook fail comment): change_1m got -0.0379 vs cut-off -0.03469; change_6m -0.2475 vs -0.21094; stg_score 0.7707 vs 1.1653; value_score 0.3851 vs 0.49325; momentum_score 0.6007 vs 0.70165. Liquidity: average Rs 294.2 cr a day.

### KPI marks (ai_dc: power_backup; against the company's own guidance and trend)
The company gives no numeric guidance for margins, sales or data centres (guidance rows, 16-Nov-2026), so marks rest on the row's py / pq and the other cited trend sources named in each row. Segment lines have py / pq "not disclosed" in section B; the call gives the % change, and broker PL Capital (16-Nov-2026, p.3, Exhibit 3, company data) prints the rupee values, which I use as a cited source. Q1 FY27 comparators marked "manager note" come from the DB `company_comment` of 16-Sep-2026 (pack s.9), which is a note, not a company document. Rupee unit: PL prints Rs mn; I convert to Rs cr (d, divide by 10).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| EBITDA margin (`ebitda_margin`; core, ai_dc) | yes | R | 15.3% (operating profit Rs 506 cr) | py 21.9% (Q2 FY26); pq 18.0% (Q1 FY27); down 6.6 pp YoY and 2.7 pp QoQ (d). Q1 FY27 was also below its year ago: 18.0% vs 21.5% (d: 616 / 3,426 vs 624 / 2,907, pack s.2), so worse YoY two quarters running. Guidance: none, "I can't provide any forward-looking statements in terms of where margins will go" | B `ebitda_margin` Q2 FY27, broker p.2, 17-Nov-2026; concall p.4, 16-Nov-2026 |
| Operating margin, OPM (`operating_margin`) | no | R | 15.3% | same line as `ebitda_margin` (B note: printed as OPM); py 21.9%; pq 18.0% | B `operating_margin`, broker p.2 |
| Gross margin (`gross_margin`) | no | R | 32.1% | py 36.5% (Q2 FY26), down 4.4 pp (d); pq 33.5% (Q1 FY27). Q1 FY27 was down 350 bps YoY (manager note, pack s.9), so worse YoY two quarters running. Guidance: none | B `gross_margin`, broker p.2; pack s.9 |
| Power-gen segment growth (`powergen_segment_growth`; core, ai_dc) | yes | A | domestic power-gen sales Rs 1,308 cr, -2% YoY (row value prints "2%"; the call says "a 2% decrease over last year") | pq -8% QoQ (concall p.3). py Rs 1,340 cr (Q2 FY26) and pq Rs 1,424 cr (Q1 FY27), PL p.3 (13,400 and 14,240 Rs mn, d). Q1 FY27 was +35% YoY (manager note) = 14,240 / 10,560 - 1 = +34.8% (d; 10,560 = 23,960 - 13,400, PL p.3). H1 FY27 +14.0% (PL p.3). No guidance. A, not R: R needs a second worse-YoY quarter or a guidance miss; this is the first fall in the trend shown | B `powergen_segment_growth`, `power_gen_domestic_sales`, concall p.3, 16-Nov-2026; PL p.3 |
| DC share of power-gen sales (`dc_share_powergen_orders`; core, ai_dc) | yes | A | "between 30% and 40%" of power-gen sales (a sales share, not orders) = Rs 392-523 cr (d: 30% and 40% of 1,308) | py / pq "not disclosed" in B. Q1 FY27 40% of power-gen sales = Rs 570 cr (d: 40% x 1,424; manager note), so Q2 DC revenue is lower than Q1 at every point of the range: -8% to -31% (d). Management says the share "changes" each quarter and that quarter on quarter "is really not the right way to think about this" (p.11). No guidance | B, concall p.8, p.11, p.14; PL p.1, p.3; pack s.9 |
| Data-centre share of power-gen (`data_centre_share_of_power_gen`) | no | A | "between 30% and 40%" | same statement as the row above; no py / pq in B | B, concall p.8 |
| Total sales (`total_sales`) | no | A | Rs 3,301 cr | py 3,170 (Q2 FY26), +4.1% (d); pq 3,426 (Q1 FY27), -3.6% (d). Q1 FY27 was +18% YoY (pack s.2); H1 FY27 +10.7% (d: 6,727 / 6,077 - 1) | B `total_sales`, broker p.2; pack s.2 |
| Distribution sales (`distribution_sales`) | no | A | Rs 900 cr, +13% YoY, +2% QoQ | py Rs 796 cr (PL p.3, 7,960 mn); H1 +13.5% (PL p.3). Q1 call summary (pack s.4, paraphrase) has management expecting around 20% distribution growth this year; Q2 is below that pace and the pace was not restated on the Q2 call | B `distribution_sales`, concall p.3-4; PL p.3; pack s.4 |
| Industrial domestic sales (`industrial_domestic_sales`) | no | A | Rs 406 cr, +5% YoY, -11% QoQ | py Rs 387 cr (PL p.3, 3,870 mn); H1 +7.3% (PL p.3). Management calls rail, marine and compressor softness timing (p.13-14, p.16) | B `industrial_domestic_sales`, concall p.4; PL p.3 |
| Exports (`exports_sales`) | no | A | Rs 555 cr, +2% YoY, +6% QoQ | High-HP exports Rs 268 cr -4% YoY, -10% QoQ; low-HP Rs 226 cr +3% YoY, +25% QoQ (concall p.4). Guidance (qualitative): "we still expect a solid export performance going forward" (p.8). H1 +0.7% (PL p.3) | B `exports_sales`, concall p.3; PL p.3 |
| Profit before tax (`pbt`; low weight) | no | A | Rs 641 cr | py 824 (-22.2%); pq 787 (-18.5%). Before the exceptional item (Rs 55 cr, broker p.2): 586 vs py 766 (-23.5%) and pq 697 (-15.9%) (d). Q1 FY27 PBT 787 vs 785 a year ago, flat (pack s.2) | B `pbt`, broker p.2; pack s.2 |
| Adjusted PAT (`adjusted_pat`; low weight) | no | A | Rs 453 cr | py 564 (-19.8%); pq 519 (-12.9%, broker p.2) | B `adjusted_pat`, broker p.2 |
| Profit, reported (`code_net_profit`; low weight) | no | A | Rs 507 cr; EPS Rs 18.3 | py 622, EPS 22.45 (-18.5%, d); pq 609, EPS 21.98 (-16.7%, d) | B `code_net_profit`, `code_eps_quarter`, screener.in 09-Dec-2026 |
| Export mix by region (`export_geography_mix`) | no | n/d | Europe 29%, LAU 28%, Asia-Pacific 22%, Middle East 15% (sum 94%; rest not stated) | py / pq / pye "not disclosed"; no guidance: no basis, no grade | B, concall p.9 |
| Industrial split (`industrial_split`) | no | n/d | construction 131, rail 117, compressor 54, mining 49, marine 27 (Rs cr; concall p.10) | py / pq not disclosed; no guidance: no basis, no grade | B, concall p.10 |
| Order inflow and book (`order_inflow_book`; infra KPI in pack s.10) | yes | n/d | not disclosed | status not_disclosed: "searched broker and concall: no order inflow figure" | B row empty, 17-Nov-2026 |
| Power / infra share of revenue (`power_infra_share`; infra KPI in pack s.10) | yes | n/d | not disclosed | status not_disclosed; not derived | B row empty, 17-Nov-2026 |
| Balance sheet: net cash (`code_total_debt`, `code_cash_st_investments`) | no | A | Net cash Rs 3,937 cr at 31-Mar-2026 (debt 36.51, cash 3,974 same date); cash and short-term investments Rs 3,838.45 cr at 30-Sep-2026 | cash down Rs 136 cr (3.4%, d) in H1 FY27; Sep-26 debt not in pack; gross debt FY25 30, FY26 37 (pack s.1). No debt of note | B `code_total_debt`, `code_cash_st_investments`, DB freeze 04-Dec-2026 |
| Cash flow: operating cash flow (no B row) | no | n/d | news says OCF about Rs 1,020 cr (+37% YoY) and FCF about Rs 930 cr (+48%), period not stated | no B row, no company document in pack, so no basis: n/d; context only | DB news 18-Nov-2026 (pack s.8, s.5 NPS) |

Red marks: 3 rows (`ebitda_margin`, `operating_margin`, `gross_margin`; the first two are the same OPM line). Core KPIs for the rule (ai_dc power_backup): `ebitda_margin` R, `powergen_segment_growth` A, `dc_share_powergen_orders` A, so one core KPI is R. n/d: export mix, industrial split, order inflow and book, power / infra share, cash flow.

### Guidance and earnings quality
- **Guidance: not raised, not cut; not given.** "I can't provide any forward-looking statements in terms of where margins will go" (MD Gbile Adewunmi, concall p.4). Demand: "we expect demand across our key end markets to remain resilient" (MD, p.17), and also "Persistent geopolitical uncertainty, plus commodity and inflationary pressures, are expected to continue in the near term" (MD, p.17). Pricing: "we are responding through phased pricing actions combined with operational efficiencies and cost control measures" (MD, p.3). Broker Mirae says management "refrained from offering guidance" (p.1; broker's words, not the company's). No FY27 sales or margin guide in any Q2 document (B guidance row `not_disclosed`).
- **Misses in the last 4 quarters:** not countable as numeric misses (no numeric guidance in the Q2 documents). Two soft items: (1) the manager note of 16-Sep-2026 says management guided in June to double-digit FY27 revenue; that call is not in the pack and was not restated on 16-Nov-2026; H1 FY27 sales are +10.7% (d), so it is not broken. Whether silence is a withdrawal is for the manager. (2) The Q1 call summary (pack s.4, paraphrase) has about 20% distribution growth; Q2 is +13% (concall p.3-4).
- **Pricing lag got longer, not shorter.** At Q1 the lag was "at least a quarter" (pack s.4, paraphrase). At Q2 the MD says "we are just seeing higher-than-expected cost increase come" and that it "is going to take a while for pricing to start showing up" (p.15). Analyst Rahul Gajare asked (p.10) about engine price hikes being single-digit while alternator makers raised more; the MD declined the breakdown. Management attributes the gross-margin drop mostly to cost: "most of the deterioration was on inflationary commodity costs" (MD, p.5), with mix a relatively small part.
- **One-offs, other income, tax.** Other income per broker p.2 (no deck; broker is the main document): Rs 137 cr vs py 123, pq 137; screener.in shows 192 (B `code_other_income`), which is 137 + the exceptional line 55 (d), so screener folds the exceptional item into other income; broker figure used. Other income is 21.4% of PBT (d: 137 / 641) vs py 14.9% (d: 123 / 824). The exceptional item Rs 55 cr (py 58, pq 90, broker p.2) sits inside PBT 641 and PAT 507 (641 - 134 tax = 507, d); adjusted PAT is 453. Its nature is not in the pack. Tax rate 20.9% vs py 24.5% (broker p.2) cushions PAT: PAT -19.8% against PBT -22.2%. Other expenditure Rs 319 cr is +20.6% YoY and +7.2% QoQ (broker p.2). Management first said "I would not describe it anything as specific one-offs at this time" (MD, p.7); the CFO (Soma Ghosh) then said "we have had one major one-off on the corporate cost allocations, the management cross charges", "only in the other expenses", and it was not quantified (p.7). Depreciation Rs 54 cr vs py 49; interest Rs 3 cr (B code rows). After-quarter news: favourable tax appeals order of Rs 220.6 million (Rs 22.06 cr, d) on 09-Dec-2026, and a tax demand of Rs 254.6 million remanded for re-computation on 04-Dec-2026 (news, pack s.8); both small against PBT 641 (the first is 3.4% of it, d: 22.06 / 641).
- **Profit vs cash.** FY26 workbook CFO Rs 1,734 cr vs net income Rs 2,362 cr = 0.73x (d, pack s.1). For FY27, news (18-Nov-2026, period not stated) has OCF about Rs 1,020 cr and FCF about Rs 930 cr, from working-capital improvement; if that is H1 it is 91% of H1 reported profit (d: 1,020 / (609 + 507)). No company cash-flow page in the pack; treat as context.
- **Net debt direction.** Net cash Rs 3,937 cr at 31-Mar-2026 (FY-end, used for valuation); cash and short-term investments Rs 3,838.45 cr at 30-Sep-2026, lower by Rs 136 cr (d). An analyst on the call (Ankur Periwal, p.13) put cash at "INR38 billion-INR40 billion", which agrees with 3,838 cr = Rs 38.4 bn (d). The MD said capex philosophy has "not major changes" (p.13).
- **Receivables / working capital:** no days in the pack; only the news line on working-capital improvement.

### Return since the last rebalance
ai_dc lens: -13.4% (17-Sep-2026 to 03-Dec-2026); vs benchmark -19.5 pp (benchmark implied +6.1%, d: -13.4 + 19.5); contribution -0.97 pp; sub-sector -18.7 pp; stock-specific -0.8 pp (check: -18.7 + -0.8 = -19.5). Source: pack s.3, `returns_SCNM_0027.csv`.
**Stock-specific cause:** the stock-specific part is only -0.8 pp: no cause found for it. The large move is dated: on 05-Nov-2026 the stock "plunged" 14.7% to a nine-month low after the Q2 results (results date 04-Nov-2026, workbook; news 05-Nov-2026), and the same news item adds a global selloff in AI data-centre stocks. The attribution places that fall in the sub-sector part; power_backup has one held name (this stock, `ai_dc.yaml`), so the sub-sector part may largely be this stock's own move. I do not stretch a cause onto the -0.8 pp.

### The story
1. **Investment hypothesis.** Management (MD): "our data center continues to be about between 30% and 40% of our power gen sales" (p.8) and "demand is moving, is much more robust given the AI boom than anybody would have expected" (p.4). Street (all Buy): Mirae Asset Sharekhan 17-Nov-2026 TP Rs 5,200, a downgrade (previous TP not printed; Q1 report TP 6,300); Motilal Oswal 16-Nov-2026 TP Rs 5,600 (previous 6,200), 45x P/E on Dec-28 estimates; PL Capital 16-Nov-2026 TP Rs 5,236 (previous 5,334) and 05-Nov-2026 TP Rs 5,334 (previous 5,414). Mirae model: revenue / PAT CAGR 16% / 14% over FY26-29E (broker p.1). What has to be true: price hikes taken at the start of Q2 (Mirae p.1) feed through to margin by Q3 FY27 (PL 05-Nov-2026, per QS), data-centre demand holds above the 30% floor, and QSK60 supply constraints ease.
2. **Catalysts.** Q3 FY27 results, by 14-Feb-2027 (regulatory deadline): first test of the price hikes (PL expects benefit by Q3 FY27, 05-Nov-2026). Q4 / FY27 results by 30-May-2027 (regulatory deadline). Undated: QSK60 capacity ramp (MD: "we continue to work aggressively on increasing our capacity", p.4, no numbers); rail, marine and compressor timing recovery ("it's not a fundamental change in demand, it's just more of a timing issue", MD, p.16); BESS conversion.
3. **Risks, ranked.** (a) Margin: OPM 15.3% and gross margin 32.1%, with orders in hand executed "at contracted prices" (MD, p.11); number to watch: Q3 OPM vs 15.3%. Broker Mirae p.1: "As project delivery cycles can be 6-8 months longer, margins could take a hit in coming quarters". (b) Data-centre revenue slipping: Rs 392-523 cr vs about Rs 570 cr in Q1 (d); the MD cited "a difference in mix" in what was delivered (p.15); number: DC share and power-gen YoY at Q3. (c) Data-centre cycle: "In the medium to long term, there may be, there may not be any impact. It is really difficult to say" (MD, p.9). (d) Competition: Mirae p.2 "Competition in powergen space is aggressive."; analyst Aditya Mongia asked about a "pricing premium of 10%-15%" (his figure) and the MD said "There's a lot of assertions that you're making there on the numbers, which I will not speak to" (p.12). (e) QSK60 supply: capacity "is also with our suppliers" (MD, p.4); lead time not shared (p.11). (f) High-HP exports -4% YoY, -10% QoQ (p.4).
4. **QS (6.5, previous 6.7, as of 01-Dec-2026) vs our marks.** BOS 7 (8), BRS 8 (8), NPS 7 (7), NNS 4 (5); MGS and RSS are NA (no S3 concall score; the call transcript is from screener.in), so QS averages 4 of 6 dimensions. They agree on the margin problem (NNS 4 cites the 658 bps fall). They disagree on direction: BOS 7 and "all brokers maintain Buy" lean on price hikes restoring margin, while the marks show margin worse two quarters running with no company margin outlook.
5. **Bear case the marks miss, and what is in no source.** (i) Street is ahead of management: brokers model recovery (Mirae FY27E OPM 18.0%, broker p.1) while management declines any margin view. (ii) Sources conflict on guidance: DB news 18-Nov-2026 says "The company anticipates high-teen revenue growth for powergen and double-digit/low-teen growth for industrial segments over the next 2-3 financial years" and that margins recover to "nearly 20%"; the call transcript has no such statement (p.4, p.17), speaker not identified, and QS says Motilal Oswal forecasts a Powergen CAGR of 19%, so this is probably a broker view. Both shown, not resolved. (iii) News 18-Nov-2026 says Kotak, BofA, PhillipCapital and Nomura "downgraded ratings or cut earnings"; the four reports in the pack are all Buy. (iv) Street counts differ: workbook 21 recommendations, buy ratio 0.714 (15 of 21, d; 3 months ago 0.524); news 18-Nov-2026 "17 out of 22". (v) In no source: DC order value, MW, named customer or order book; the price-hike percentage (declined, p.6); the nature of the Rs 55 cr exceptional item; the size of the cross-charge one-off; QSK60 capacity figures. **Profile may be stale (BESS):** containers launched, enquiries rising, conversion slow; MD: "We are not there in any numbers at this point" (p.16); Mirae p.2: conversion to order book "is very slow". It does not change the thesis: no revenue, so it is upside optionality only.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/E on 5-year average EPS read with end-market sales growth; cross-check: EV/EBITDA TTM and LTM vs 5-year average EPS. Not used: P/E LTM alone, P/B (profile).
- P/E on 5-year average EPS 72.37x (mean EPS FY22-26 Rs 59.19); LTM EPS Rs 84.63 is 1.43x that mean (DB freeze 04-Dec-2026); P/E LTM 52.73x; forward P/E 1y 52.1x and 2y 42.1x; P/B 14.01x (workbook, 02-Dec-2026).
- EV/EBITDA TTM 47.88x: EV Rs 114,809.6 cr = market cap Rs 118,746.9 cr + FY-end net debt Rs -3,937.3 cr (31-Mar-2026); TTM EBITDA Rs 2,398 cr (Dec 2025 to Sep 2026, screener.in). Net debt is the FY-end figure because Sep-26 debt is not in the pack (cash at 30-Sep-2026 is Rs 3,838 cr, not used in the code figure). That TTM still holds three quarters before the Q2 margin: Q2 EBITDA x 4 = Rs 2,024 cr (d: 506 x 4), which gives 56.7x (d: 114,809.6 / 2,024). Dividend yield 1.53% (screener.in, 09-Dec-2026).
- End-market growth (primary input, not computed by code): domestic power-gen Rs 1,308 cr, -2% YoY. Data centres are 30-40%, so Rs 392-523 cr (d). The year-ago DC share is not disclosed (an analyst said about 30%; the MD replied "I think it's just going to be around that", p.14), so power-gen ex-DC growth cannot be computed from company numbers. The total fell Rs 32 cr YoY (d: 1,340 - 1,308), so if non-DC grew, as the CFO said ("we did actually better from a non-D.C. growth", p.8) and the MD said ("growing pretty well", p.11), DC revenue must have fallen by more than Rs 32 cr YoY (d). Analyst Rahul Gajare's mid-teen ex-DC growth at a 30% share (p.11) does not follow from these numbers; shown, not resolved.
- Question the numbers raise: at 72x the 5-year average earnings, with LTM earnings only 1.43x that mean and Q2 EBITDA down 27% YoY, what margin and growth does the price need? The broker FY27E has revenue Rs 14,153 cr and OPM 18.0% (broker p.1; its FY26 OPM prints 21.4% vs the workbook's 20.6%, d: 2,502 / 12,143, so the basis differs). Against H1 revenue Rs 6,727 cr and OPM 16.7% (d), that needs H2 revenue of Rs 7,426 cr, +22.4% on H2 FY26 (d: 7,426 / 6,066), at an H2 OPM of about 19.2% (d), versus 15.3% in Q2. Does the pricing and the data-centre ramp deliver both?
- Price Rs 4,283.80 (02-Dec-2026); change 1m -3.8%, 3m -16.1%, 6m -24.8%, 1y -4.4%; 29.8% below the 52-week high. Mirae TP Rs 5,200 vs its CMP Rs 4,052 (17-Nov-2026) is +28.3% (d).
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 51.00% (0.00 pp), MF 14.33% (+1.78 pp), FII 19.48% (-1.71 pp); pledge n/a. Street: 21 recommendations, buy ratio 0.714 (3 months ago 0.524) (workbook).

### Data gaps
- Investor presentation for Q2 FY27 not posted (pack gap `ppt`); concall not in S3, so the screener.in transcript is used (no S3 summary, positives / negatives / plans / executed files for Q2). The broker is the main document where the deck is missing, as the pack's B notes say.
- Not disclosed: `order_inflow_book`, `power_infra_share` (B rows empty); no order book; no DC order value, MW or customer; no FY27 sales or margin guidance; lead time and QSK60 capacity numbers not shared. `code_pledged_pct` not_found (flag shows 1).
- No py / pq in B for the segment lines, DC share, export mix and industrial split (status "not disclosed"); the segment py / pq come from PL p.3 and the Q1 DC figures from the manager note (pack s.9), neither a company document. `powergen_segment_growth` prints "2%" without the sign; the call says decrease. Q1 PBT before exceptionals: manager note says Rs 721 cr, B gives 787 - 90 = 697 (d); shown, not resolved. No Sep-26 debt, no cash-flow statement, no working-capital days. Nature and tax effect of the Rs 55 cr exceptional item not in the pack. News OCF / FCF has no stated period.
- Mirae (p.1) says "Sales of high-HP products rose due to strong demand seen from data centres" in the same paragraph where it says power-gen sales fell 2%; high-HP domestic sales are not split in the pack.
- Settled in the profile and not reopened: Q2 PBT 641 (broker p.2) vs 601 (concall p.3).

## Lens: ai_dc
**Role:** held (start weight 7.30%). **Sub-sector:** power_backup (review group power_for_dc).
**Theme fit:** tier **medium** (derived: DC is 30-40% of power-gen domestic sales Rs 1,308 cr = Rs 392-523 cr = 12.1%-16.1% of Rs 3,247 cr company sales (d), inside the 5-20% band; concall p.3, p.8). Grades: concall **A**, PPT **D**, broker **A**, news **A**.
- Concall (Q2 FY27 transcript, call 16-Nov-2026, `screener/Q2FY27/transcript_Nov_2026.txt` p.8): MD Gbile Adewunmi: "our data center continues to be about between 30% and 40% of our power gen sales". A: DC share quantified (a range). The CFO split the rest of power gen: low-HP Rs 98 cr, mid-range Rs 236 cr, heavy duty Rs 142 cr, "and the remaining is all the data center business, including the high horsepower" (p.8), which is Rs 832 cr (d: 1,308 - 476), so the DC number is inside that remainder and is not given alone.
- PPT: D, no Q2 FY27 deck posted (pack s.7).
- Broker (PL Capital, 16-Nov-2026, p.1, `Main_CUMMINSIND_Q2FY27_c35b394ab8af96365f4182a0.json`): "data centers continued to contribute 30-40% of power generation sales". A: restates the call's range. Mirae (17-Nov-2026, p.2): "For the DC business, high-HP gensets are used for both co-location and hyperscalers." B.
- News (DB `news_themes`, 18-Nov-2026, "Strong Demand & Future Growth Drivers"): "data centers (accounting for 30-40% of powergen sales with a strong inquiry pipeline)". A by the rule (a number), but it repeats the call and adds no new evidence.
- Dated DC order: none named (MD: "We cannot talk specifically about any particular customers", p.9). Not needed for the rule at tier medium.
**Rule result:** HOLD-REVIEW because "one core KPI R" fired: `ebitda_margin` R, worse YoY two quarters running (15.3% vs 21.9%; Q1 18.0% vs 21.5%, d). Not EXIT: the other core KPIs are A (`powergen_segment_growth`, `dc_share_powergen_orders`), so there are not two core R; the "R second quarter running AND guidance cut or withdrawn" line is not met because the company gave no margin guidance to cut (p.4). Theme fit holds at tier medium, with A grades. All hard checks pass. **Call: HOLD-REVIEW**
**Why:** DC is still 30-40% of power-gen sales with demand described as robust, but margin has fallen two quarters running with no company outlook and the price hikes have not yet shown in the numbers. **Main worry:** OPM 15.3% (-658 bps YoY, broker p.2) while DC revenue is below Q1 at every point of the stated range (Rs 392-523 cr vs about Rs 570 cr, d).
**Next-quarter triggers (1-3, from break_signals):**
1. Operating margin (`ebitda_margin`, shared: yes; break signal "OPM down 658 bps to 15.3%"): Q3 FY27 OPM below 15.3% despite the price hikes, at Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> REVIEW (third quarter of R). Gross margin (`gross_margin`, shared: no) below 32.1% is the early sign. Rests on a shared KPI, so the portfolio stage can raise a D-item.
2. Power-gen growth (`powergen_segment_growth`, shared: yes; break signal "Power-gen domestic -2% YoY and -8% QoQ"): domestic power-gen sales down YoY again in Q3 FY27, at results by 14-Feb-2027 (regulatory deadline) -> EXIT (a second core KPI R, with `ebitda_margin`, meets "two or more core KPIs R"). Shared KPI: D-item.
3. DC share (`dc_share_powergen_orders`, shared: yes; profile `company_leads_with`): DC share below 30% (the floor of the range given on 16-Nov-2026, p.8), or no share given at the Q3 call, at results by 14-Feb-2027 (regulatory deadline) -> REVIEW. Shared KPI: D-item.
**Thesis:** status proposed (first cycle). Drivers: (1) DC genset demand holds: `dc_share_powergen_orders` stays at 30% or more of power-gen sales; (2) power-gen sales return to YoY growth: `powergen_segment_growth`; (3) price hikes restore margin: `ebitda_margin` and `gross_margin` rise from 15.3% and 32.1%; (4) QSK60 supply eases so DC deliveries are not capped (no KPI: guidance `guidance_capacity_qsk60_suppliers`, qualitative). Kill criteria: `ebitda_margin` below 15.3% and power-gen sales down YoY in the same quarter (two core KPIs R); DC share below 30% with no named or dated DC order for two quarters (tier would move to low); an explicit withdrawal of the FY27 double-digit revenue outlook. Proposed new thesis: none needed, the thesis is not broken.

