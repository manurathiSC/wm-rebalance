# Sub-sector pack: AI & Data Center Value Chain Theme (SCNM_0027) / review group `inside_dc`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: cooling, compute_it, connectivity. Holdings in this group: BBOX, BHARTIARTL, BLUESTARCO, KRN, NETWEB. Universe names: 14.

Benchmark Nifty 500. Returns file for context: `ai_dc_theme/rebalance_2026Q4/data/returns_SCNM_0027.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| compute_it | 1 | LTTS | eligible | 69.7 | True |  |
| compute_it | 2 | ESDS | eligible | 56.2 | True |  |
| compute_it |  | E2E | blocked | 56.9 | False | BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442) |
| connectivity | 1 | HFCL | override | 64.1 | True | ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09. |
| connectivity | 2 | STLTECH | override | 60.4 | True | ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09. |
| connectivity | 3 | RAILTEL | override | 59.4 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| connectivity | 4 | TATACOMM | eligible | 57.8 | False |  |
| connectivity |  | TEJASNET | blocked | 18.9 | False | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2) |
| cooling | 1 | VOLTAS | eligible | 38.3 | True |  |

## 2. Sub-sector `cooling`: Cooling and thermal management

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_cooling_orders` (shared): DC / commercial cooling orders: named DC projects; commercial projects order book
- `segment_growth_margin` (shared): Segment growth and margin: projects / commercial refrigeration segment
- `capacity_additions` (shared): Capacity: heat exchanger / chiller capacity additions (KRN)

Nudge questions: Room-AC seasonality dominates Blue Star and Voltas results. Isolate the projects and commercial cooling segment.

Macro indicators listed: DC MW additions; liquid-cooling adoption news (global read-across)

### Sub-sector note (`config/subsector_notes/ai_dc/cooling.md`; lasting; items marked proposed are not yet approved)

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

### Workbook 1: members (3) and peer table of the shared KPIs (`cooling/peer_table.csv`, 9 rows)

Members: BLUESTARCO (held); KRN (held); VOLTAS (eligible)

**capacity_additions**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no Q2 chiller or heat exchanger capacity figure printed |
| KRN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall |
| VOLTAS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no capacity addition figure; Chennai/Sri City facility to run on a 12-mon |

**dc_cooling_orders**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | Q2 FY27 | 2,000 | Rs cr | not stated |  | BLUESTARCO/concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc6 | 2026-11-05 | ok | concall summary, no page; current data centre order book about Rs 2,000 cr with another Rs 2,000 cr  |
| KRN | held | H1 FY27 | 180 | Rs cr | not stated |  | KRN/screener/Q2FY27/transcript_Oct_2026.txt: p.4 | 2026-10-30 | definition_changed | H1 data centre achieved (verbal), not Q2 orders; order book not disclosed; H1 FY26 about 38; Previou |
| VOLTAS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no named data-centre order or DC order value; projects order pad (K10) is |

**segment_growth_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | Q2 FY27 | 16.3% | % | not stated |  | BLUESTARCO/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-10-30 | ok | EMP/CACS segment revenue growth YoY; EBIT margin 6.9% on same page; commercial refrigeration not rep |
| KRN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall |
| VOLTAS | eligible | Q2 FY27 | 2.5%-3% | % | not stated |  | VOLTAS/concall/Q2FY27/Plan_VOLTAS_Q2FY27_6af686a4513529 | 2026-11-12 | ok | Segment B net margin for the quarter after one-off and other debits, per Plan summary; no Segment B  |

### Workbook 2: peer quarterly P&L (`cooling/peer_pnl.csv`, 24 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | 2422.0 | 2925.0 | 4072.0 | 3378.0 | 2931.0 | +21.0% |
| KRN | held | 152.0 | 153.0 | 179.0 | 252.0 | 319.0 | +109.9% |
| VOLTAS | eligible | 2347.0 | 3071.0 | 4888.0 | 4674.0 | 2707.0 | +15.3% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | 7.5 | 7.5 | 8.0 | 5.2 | 6.9 | -0.6 |
| KRN | held | 19.7 | 20.3 | 19.0 | 19.4 | 15.4 | -4.3 |
| VOLTAS | eligible | 1.4 | 4.7 | 3.8 | 4.9 | 3.2 | +1.8 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | 99.0 | 81.0 | 227.0 | 103.0 | 124.0 | +25.3% |
| KRN | held | 18.0 | 23.0 | 23.0 | 33.0 | 36.0 | +100.0% |
| VOLTAS | eligible | 32.0 | 84.0 | 113.0 | 213.0 | 48.0 | +50.0% |

### Workbook 3: valuation (`cooling/valuation.csv`, 99 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BLUESTARCO | held | 36102.1 | 38.97 | 67.5905 | 87.43 | 1.309 | 10.5211 | 0.47 | -89.7 | 36012.5 | 924.0 | 26.0121 |
| KRN | held | 6356.0 | 40.08 | 55.2543 | 142.79 | 2.667 | 11.0733 | 0.0 | 176.5 | 6532.5 | 163.0 | 26.0121 |
| VOLTAS | eligible | 38511.7 | 66.07 | 82.3726 | 86.51 | 1.109 | 6.0399 | n/m out | -529.9 | 37981.7 | 574.8 | 22.4092 |
| **median (all in range)** | | 36102.1 | 40.08 | 67.59 | 87.43 | 1.31 | 10.52 | 0.23 | -89.7 | 36012.5 | 574.8 | 26.01 |
| **trimmed min** | | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=2) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) |
| **trimmed max** | | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=2) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) |
| **full min** | | 6356.0 | 38.97 | 55.25 | 86.51 | 1.11 | 6.04 | 0.0 | -529.9 | 6532.5 | 163.0 | 22.41 |
| **full max** | | 38511.7 | 66.07 | 82.37 | 142.79 | 2.67 | 11.07 | 0.47 | 176.5 | 37981.7 | 924.0 | 26.01 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/BLUESTARCO/screener/page.html top rati / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/BLUESTARCO/quarterly.csv Operating Pro / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`cooling/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| DC MW additions |  |  |  |  |  |  | to fetch |
| liquid-cooling adoption news (global read-across) |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`cooling/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers |  | config/subsector_notes/ai_dc/cooling.md section 3 |  | DC MW additions; rack density and liquid-cooling adoption; metal prices for the product makers. |
| Reading the phase |  | config/subsector_notes/ai_dc/cooling.md section 3 |  | DC order book growth and the projects-segment margin, with room-AC seasonality removed (proposed). |
| Current reading |  | config/subsector_notes/ai_dc/cooling.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 6.9 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 7.5 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 21.0 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 50.0 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`cooling/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/cooling/cooling_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `compute_it`: Compute, AI infrastructure and systems integration

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `ai_gpu_revenue` (shared): AI systems / GPU revenue: AI/HPC systems revenue; GPU capacity (E2E)
- `order_book` (shared): Order book: order book incl. government AI mission orders
- `gross_ebitda_margin` (shared): Gross / EBITDA margin: hardware pass-through lowers margins; track the trend
- `receivable_days_concentration` (shared): Receivables and concentration: debtor days; top-customer share

Nudge questions: Lumpy, few customers. One large order can make a quarter. Use H1/TTM, not one quarter. | Netweb fails the model's liquidity hard check (88.1% of days traded vs a 90% cut-off, Dec-26 workbook). Show it on the card.

Macro indicators listed: IndiaAI mission GPU tenders and allocations; NVIDIA data-centre revenue (global read-across); hyperscaler capex (MSFT, GOOGL, AMZN, META quarterly)

### Sub-sector note (`config/subsector_notes/ai_dc/compute_it.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: compute_it (Compute, AI infrastructure, systems integration)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed). Scope and KPIs: `config/sectors/ai_dc.yaml` layers.compute_it.

Members: NETWEB (held), BBOX (held), LTTS, ESDS (lead), E2E.
- NETWEB: HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90). Show it on the card.
- BBOX: held (candidate_status.csv shows no Dec-26 fail). Added Sep-26 with no recorded reason; ai_dc.yaml overrides_to_resolve asks the manager to re-check and log it.
- E2E: BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442)

## 1. What it is and how it makes money
- Servers and AI systems makers (Netweb), data-centre systems integrators (Black Box), GPU clouds (E2E, ESDS) and engineering services (LTTS). Revenue is project and order based, thin margin on pass-through hardware, working-capital heavy.
- Example: Netweb's AI Systems revenue was Rs 7,731 Mn, 58.4% of Q2 FY27 revenue (deck p.5). Black Box DC share is 20% of Q2 FY27 revenue, guided to about 30% in FY27 (deck p.5; concall Pos).

## 2. The KPIs that matter
From ai_dc.yaml (compute_it.kpis):
1. AI systems / GPU revenue (E2E: GPU capacity), on H1 or trailing four quarters, not one quarter.
2. Order book, including government AI-mission orders. Black Box backlog USD 1,044 mn at Sep-26 (deck p.6).
3. Gross and EBITDA margin trend (hardware pass-through lowers it).
4. Receivable days and top-customer concentration (Netweb top 5 customers 76.5% of revenue, LEARN section 5.2).
5. For GPU clouds (proposed): depreciation life against EBITDA.

## 3. The cycle
- Drivers: IndiaAI mission GPU allocations; hyperscaler capex; GPU product cycles.
- Reading the phase: order book vs revenue billed; does the next large order arrive before the current one is billed out (LEARN section 5.2).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: compute_systems_integration. P/E against the 5-year average EPS and the order book; cross-check EV/EBITDA, ROCE, receivable days; not P/B, and not EV/EBITDA alone (net cash and working capital swing it).
- **Main method (proposed):** as the default, using H1 or TTM earnings. For GPU clouds (E2E, ESDS) use EV/EBITDA less depreciation, i.e. EBIT, because FY26 depreciation exceeded EBITDA at E2E (LEARN section 5.2) (proposed).
- **Cross-check:** EV/EBITDA; ROCE; receivable days; cash conversion.
- **Not used:** P/B; EV/EBITDA alone; one-quarter P/E.
- **Normal range:** current peer range (d), market cap 2-Dec-26: P/E LTM 35.65x-100.0x, n=5 (BBOX, E2E, LTTS, NETWEB, ESDS). EV/EBITDA TTM 24.69x-48.37x, n=3 (BBOX, LTTS, NETWEB). P/E on 5y average EPS 3.43x-574.12x, n=5, too wide to anchor on. Source `valuation_metrics.csv`. Historical range: no history yet.

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) order book and growth, (2) AI/DC revenue share on H1 or TTM, (3) margin trend, (4) cash conversion and receivable days.
- Valuation shown beside, never as a mark.
- Filters: liquidity (Netweb fails it), promoter pledge (E2E blocked), theme-fit tier, model eligibility.

## 6. Red flags and traps
- One large order making a quarter; revenue falling once it is billed out (LEARN section 5.2, ICICI Securities FY28E on Netweb).
- Customer concentration; receivables and inventory rising; borrowing funding working capital (Black Box CFO Rs 115 cr on EBITDA Rs 335 cr in H1, LEARN section 5.2).
- GPU depreciation life of 6 years against a faster technology cycle.
- Hiring ahead of revenue (Black Box about 1,000 hires, profile BBOX deck p.5).

## 7. Hypothesis template
"[Company]'s AI revenue is [x]% of sales, with the top 5 customers at [y]%. The price (~[z]% EPS growth for ten years) needs the next large order before the current one is billed out. It breaks if trailing revenue falls once [named order] completes, inventory rises, or borrowing funds working capital." (LEARN section 5.2)

## 8. Macro to watch
- IndiaAI mission GPU tenders and allocations (IndiaAI / MeitY announcements).
- NVIDIA data-centre revenue (NVIDIA quarterly results, read-across).
- Hyperscaler capex (MSFT, GOOGL, AMZN, META quarterly results).

## 9. What changed this quarter
Dec-26 is the setup quarter.
- Black Box: Q2 USD 55 mn US hyperscaler DC order; backlog USD 1,044 mn, +88% YoY (deck p.6). Stock +23.7% between 17-Sep and 3-Dec (LEARN section 6).
- Netweb: AI Systems 58.4% of Q2 revenue (deck p.5); fails the liquidity check (Dec-26 workbook).

### Workbook 1: members (5) and peer table of the shared KPIs (`compute_it/peer_table.csv`, 16 rows)

Members: BBOX (held); NETWEB (held); E2E (blocked); ESDS (eligible); LTTS (eligible)

**Banners (print each, unchanged, on every line that mentions the name):**

- NETWEB: HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)
- E2E: BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442)

**ai_gpu_revenue**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BBOX | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-13 | not_disclosed | searched deck and concall: no AI or GPU systems revenue; data centre share is K04 |
| NETWEB | held (banner) | Q2 FY27 | 7,731 | Rs Mn | not stated |  | NETWEB/screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-24 | ok | AI Systems revenue; no GPU capacity figure printed; Quarterly AI Systems revenue for Q2 FY26 and Q1  |
| ESDS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; GPU revenue not split out (within IaaS); 8,208 B300 GPU count on p.12 is  |
| LTTS | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-19 | not_disclosed | No GPU or AI systems revenue printed; concall summary gives AI-led revenue about 9.5% of quarterly r |

**gross_ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BBOX | held | Q2 FY27 | 29.6% | % | consolidated |  | BBOX/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | ok | Gross profit margin Q2 FY27 (prior-year Q2 30.2%); EBITDA margin Q2 9.0% on same page; Gross Profit  |
| NETWEB | held (banner) | Q2 FY27 | 14.9% | as printed | not stated |  | NETWEB/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | ok | operating EBITDA margin; no gross margin printed; Same printed line as op_ebitda_margin (current 14. |
| ESDS | eligible | Q2 FY27 | 41.8% | % | consolidated |  | ESDS/screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11-02 | ok | copied from ebitda_margin (same item); no gross margin printed |
| LTTS | eligible | Q2 FY27 | 32.4% | % | consolidated |  | LTTS/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-19 | ok | Gross margin; EBITDA margin 19.3% on same page |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BBOX | held | Q2 FY27 | 1,044 | USD mn | not stated |  | BBOX/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-13 | ok | Copied from K05 (order backlog Sep-26); py not printed (no Sep 25 backlog); pq is Jun 26 total on th |
| NETWEB | held (banner) | 30 Sep 2026 | 26,290 | Rs Mn | not stated |  | NETWEB/screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10-24 | ok | SHARED; company-defined; 30 Sep 2025 and 30 Jun 2026 order book not printed; searched deck and conca |
| ESDS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no order book figure; single contract value on p.12 (USD 1,250 million) i |
| LTTS | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-19 | not_disclosed | No order book figure printed; deck p.7 says backlog improving year on year; searched deck and concal |

**receivable_days_concentration**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BBOX | held | Q2 FY27 | 908 | Rs cr | consolidated |  | BBOX/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-13 | ok | Trade receivables at 30 Sep 2026 (Mar-26: 1,153); top-10 clients 48% of revenue (deck p.8); Trade re |
| NETWEB | held (banner) | Q2 FY27 | 62 | days | not stated |  | NETWEB/screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-24 | ok | receivable days at Sep 2026; top-5 share H1 FY27 76.5% is on K14; Only Mar'25, Mar'26, Sep'26 printe |
| ESDS | eligible | Q2 FY27 | 82 | days | not stated |  | ESDS/screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11-02 | ok | Days Sales Outstanding, last column of DSO row (Q2FY27); top-customer share not disclosed |
| LTTS | eligible | Q2 FY27 | 78 | days | not stated |  | LTTS/concall/Q2FY27/Pos_LTTS_Q2FY27_6ae01d1661c4c8ff4b3 | 2026-10-25 | ok | DSO from concall summary; top 10 clients 26.7% LTM (deck p.14) |

### Workbook 2: peer quarterly P&L (`compute_it/peer_pnl.csv`, 27 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BBOX | held | 1585.0 | 1660.0 | 1691.0 | 1718.0 | 1936.0 | +22.1% |
| NETWEB | held | 304.0 | 805.0 | 774.0 | 820.0 | 1323.0 | +335.2% |
| ESDS | eligible |  |  | 168.0 | 134.0 | 138.0 |  |
| LTTS | eligible | 2713.0 | 2787.0 | 2858.0 | 2940.0 | 3040.0 | +12.1% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| BBOX | held | 9.0 | 8.9 | 9.7 | 8.7 | 9.0 | +0.0 |
| NETWEB | held | 14.8 | 12.2 | 12.5 | 14.8 | 14.9 | +0.1 |
| ESDS | eligible |  |  | 61.3 | 41.8 | 42.0 |  |
| LTTS | eligible | 17.5 | 17.9 | 18.2 | 18.6 | 19.3 | +1.8 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BBOX | held | 56.0 | 50.0 | 65.0 | 56.0 | 73.0 | +30.4% |
| NETWEB | held | 31.0 | 73.0 | 71.0 | 85.0 | 137.0 | +341.9% |
| ESDS | eligible |  |  | 68.0 | 29.0 | 31.0 |  |
| LTTS | eligible | 329.0 | 303.0 | 333.0 | 357.0 | 549.0 | +66.9% |

### Workbook 3: valuation (`compute_it/valuation.csv`, 121 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BBOX | held | 15607.4 | 24.69 | 64.2175 | 88.45 | 1.396 | 12.1278 | 0.09 | 70.1 | 15677.5 | 635.0 | 20.3717 |
| NETWEB | held | 25132.6 | 48.37 | 68.6904 | 254.03 | 3.839 | 34.7473 | 0.07 | -317.9 | 24814.8 | 513.0 | 44.0397 OUTLIER |
| E2E | blocked | 10760.3 | n/m out | 91.7146 | 574.12 | 6.153 | 6.3857 | n/m out | -222.0 | 10538.3 | n/m out | 20.3717 |
| ESDS | eligible | 13169.9 | n/m out | 100.0 | 3.43 | n/m out | 24.2245 | 0.0 | n/m out | n/m out | 170.8 | 20.3717 |
| LTTS | eligible | 46881.2 OUTLIER | 29.06 | 35.6484 | 39.37 | 1.292 | 7.2429 | n/m out | -2789.8 | 44091.4 | 1517.4 | 20.5769 |
| **median (all in range)** | | 15607.4 | 29.06 | 68.69 | 88.45 | 2.62 | 12.13 | 0.07 | -269.95 | 20246.15 | 574.0 | 20.37 |
| **trimmed min** | | 10760.3 | too few peers (n=3) | 35.65 | 3.43 | too few peers (n=4) | 6.39 | too few peers (n=3) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | 20.37 |
| **trimmed max** | | 25132.6 | too few peers (n=3) | 100.0 | 574.12 | too few peers (n=4) | 34.75 | too few peers (n=3) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | 20.58 |
| **full min** | | 10760.3 | 24.69 | 35.65 | 3.43 | 1.29 | 6.39 | 0.0 | -2789.8 | 10538.3 | 170.8 | 20.37 |
| **full max** | | 46881.2 | 48.37 | 100.0 | 574.12 | 6.15 | 34.75 | 0.09 | 70.1 | 44091.4 | 1517.4 | 44.04 |
| **outlier tickers** | | LTTS | too few peers (n=0) | none | none | too few peers (n=0) | none | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | NETWEB |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/BBOX/screener/page.html top ratios Div / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/BBOX/quarterly.csv Operating Profit (s / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`compute_it/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| IndiaAI mission GPU tenders and allocations |  |  |  |  |  |  | to fetch |
| NVIDIA data-centre revenue (global read-across) |  |  |  |  |  |  | to fetch |
| hyperscaler capex (MSFT, GOOGL, AMZN, META quarterly) |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`compute_it/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers |  | config/subsector_notes/ai_dc/compute_it.md section |  | IndiaAI mission GPU allocations; hyperscaler capex; GPU product cycles. |
| Reading the phase |  | config/subsector_notes/ai_dc/compute_it.md section |  | order book vs revenue billed; does the next large order arrive before the current one is billed out (LEARN section 5.2). |
| Current reading |  | config/subsector_notes/ai_dc/compute_it.md section |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 17.1 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 14.8 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 22.1 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 66.9 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`compute_it/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/compute_it/compute_it_workbook.xlsx` (do not read it; it is the same data).

## 4. Sub-sector `connectivity`: Connectivity (telecom, fibre, optical and network equipment)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_enterprise_revenue` (shared): DC / enterprise revenue: Nxtra MW and revenue (Bharti); data / enterprise segment (Tata Comm)
- `order_book` (shared): Order book (equipment makers): order book; DC/optical share
- `ebitda_margin` (shared): Margin: EBITDA margin trend

Nudge questions: Bharti's price is driven by mobile ARPU. The DC case rests on Nxtra's MW; tier it on that.

Macro indicators listed: fibre / optical demand (global hyperscaler capex); BharatNet tenders

### Sub-sector note (`config/subsector_notes/ai_dc/connectivity.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: connectivity (telecom, fibre, optical and network equipment)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed). Scope and KPIs: `config/sectors/ai_dc.yaml` layers.connectivity.

Members: BHARTIARTL (held), TATACOMM, HFCL, STLTECH, TEJASNET, RAILTEL.
- HFCL: ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
- STLTECH: ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
- RAILTEL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- TEJASNET: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2)

## 1. What it is and how it makes money
- Two kinds of member. Telcos and carriers (Bharti, Tata Communications) earn subscription and enterprise data revenue and own a DC arm (Nxtra at Bharti). Equipment makers (HFCL, STL, Tejas) sell fibre, optical and network gear against orders. RailTel sells government network and DC services.
- Bharti's price follows mobile ARPU; the DC case rests on Nxtra's MW (ai_dc.yaml nudge).
- Example: Nxtra land purchase Rs 2,900 cr in Q2 FY27, potential 400-500 MW, capex lumpy for 12-18 months (profile BHARTIARTL, broker p.2 and concall Plan, Q2 FY27).

## 2. The KPIs that matter
From ai_dc.yaml (connectivity.kpis):
1. DC / enterprise revenue: Nxtra MW and revenue (Bharti); data and enterprise segment (Tata Comm).
2. Order book for equipment makers, with the optical or DC share.
3. EBITDA margin trend.
4. Theme-fit tier, tiered on Nxtra MW for Bharti, not group revenue (theme_fit note).
5. Funding of DC capex against group net debt (proposed). Bharti net debt ex-leases Rs 88,277 cr, up Rs 6,425 cr QoQ (profile BHARTIARTL, broker p.3, Q2 FY27).

## 3. The cycle
- Drivers: mobile tariff and ARPU (telcos); global hyperscaler capex and optical demand (equipment); BharatNet tenders (RailTel, equipment).
- Reading the phase: for telcos, ARPU trend and Nxtra MW progress separately; for equipment makers, order book vs revenue (proposed).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: Bharti profile uses volume_asset_owner (EV/EBITDA, cross-check EV per unit of capacity and P/E on 5-year average EPS). No default exists for equipment makers.
- **Main method (proposed):** two tracks. Telcos and carriers: EV/EBITDA, with Nxtra valued separately by EV per MW when disclosed (sum of the parts). Equipment makers: P/E on 5-year average EPS read with the order book (equipment_upcycle default).
- **Cross-check:** P/E on 5-year average EPS (telcos); EV/EBITDA (equipment makers).
- **Not used:** P/B (book is historic cost); P/E LTM alone for equipment makers (lumpy earnings).
- **Normal range:** current peer range (d), market cap 2-Dec-26: EV/EBITDA TTM 11.23x-127.54x, n=5 (BHARTIARTL, HFCL, RAILTEL, STLTECH, TATACOMM). The width mixes telcos with small equipment makers, so read within each track. P/E LTM 23.35x-45.18x, n=5. Source `valuation_metrics.csv`. Historical range: no history yet.

## 5. Ranking and filters
- Rank on fundamentals (proposed): telcos: (1) Nxtra MW and revenue, (2) EBITDA margin trend, (3) DC capex funding; equipment makers: (1) order book and growth, (2) optical/DC share, (3) margin, (4) receivables.
- Valuation shown beside, never as a mark.
- Filters: theme-fit tier (Bharti tiered on Nxtra); ASM and liquidity flags; override and blocked banners above.

## 6. Red flags and traps
- Reading a telco's ARPU move as a DC signal (LEARN section 6: Bharti +11.6% was telecom, not DC).
- Bare-metal GPU leasing risk named by Bharti's management: froth and counterparty risk (profile BHARTIARTL, concall Neg).
- Equipment makers with ASM or pledge flags; order book that is government-driven and lumpy.
- DC capex lumpy for 12-18 months while group debt rises.

## 7. Hypothesis template
"[Company] is held for [Nxtra MW / optical orders]. The DC share is [x]% of [revenue/orders]; the price is driven by [ARPU / order book]. It holds if [MW or order] milestones land by [date]; it breaks if DC capex lifts net debt without contracted MW, or the order book shrinks." (proposed)

## 8. Macro to watch
- Global hyperscaler capex: quarterly results of MSFT, GOOGL, AMZN, META (company filings).
- BharatNet tenders (Bharat Broadband Network Ltd / DoT notices).
- TRAI telecom subscription and ARPU data (TRAI monthly reports) for telcos (accepted by manager 2026-12-12).

## 9. What changed this quarter
Dec-26 is the setup quarter.
- Bharti: Nxtra land purchase Rs 2,900 cr in Q2; equity proceeds about US$ 800 mn in hand (profile BHARTIARTL, broker p.2, Q2 FY27).
- Bharti rose 11.6% vs layer peers -12.4% between 17-Sep and 3-Dec (LEARN section 6).

### Workbook 1: members (6) and peer table of the shared KPIs (`connectivity/peer_table.csv`, 15 rows)

Members: BHARTIARTL (held); HFCL (override); RAILTEL (override); STLTECH (override); TATACOMM (eligible); TEJASNET (blocked)

**Banners (print each, unchanged, on every line that mentions the name):**

- HFCL: ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
- RAILTEL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- STLTECH: ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
- TEJASNET: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2)

**dc_enterprise_revenue**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | Q2 FY27 | 200-250 | MW | not stated |  | BHARTIARTL/broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c35: p.2 | 2026-11-09 | ok | Nxtra current capacity, 12% market share; ambition 1 GW; Nxtra revenue not printed; searched deck an |
| HFCL | override (banner) | Q2 FY27 |  | as printed | not stated |  |  | 2026-12-09 | not_disclosed | searched deck and concall; only connectivity revenue expectation in concall (see connectivity_revenu |
| RAILTEL | override (banner) | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | no separate data-centre or enterprise revenue printed; IP-1 includes DC |
| STLTECH | override (banner) | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | no Q2 FY27 data-centre revenue in Rs; concall gives 33% share of H1 FY27 revenue (see dc_share_of_re |
| TATACOMM | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no DC or enterprise revenue figure |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | Q2 FY27 | 57.4 | % | consolidated |  | BHARTIARTL/broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c35: p.4 | 2026-11-09 | ok | consolidated EBITDA margin, up 71 bps YoY; India wireless 61% (K03); Exhibit 1, EBITDA Margin row |
| HFCL | override (banner) | H1 FY27 | 24.75% | % | consolidated |  | HFCL/screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-09 | ok |  |
| RAILTEL | override (banner) | Q2 FY27 | 15.4 | % | consolidated |  | RAILTEL/broker/Q2FY27/Main_RAILTEL_Q2FY27_02682e5878361: p.3 | 2026-10-30 | ok | EBITDA (%) row, consolidated table |
| STLTECH | override (banner) | Q2 FY27 | 33.5% | % | consolidated |  | STLTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-23 | ok | reported EBITDA %; operational margin 27.1% on p.26 |
| TATACOMM | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no quarterly P&L table in deck pages 1-9 |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-09 | not_disclosed | searched broker and concall; operator, no order book |
| HFCL | override (banner) | 30-Sep-26 | 28,911 | Rs cr | consolidated |  | HFCL/screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-12-09 | ok | Total order book; products 19,751 and EPC 9,160 |
| RAILTEL | override (banner) | Q2 FY27 | 1,22,480 | INR mn | not stated |  | RAILTEL/broker/Q2FY27/Main_RAILTEL_Q2FY27_02682e5878361: p.3 | 2026-10-30 | ok | projects order book, Q2FY27 column of broker table |
| STLTECH | override (banner) | 30 Sep 2026 | 35,274 | INR cr | not stated |  | STLTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-23 | ok | open order book / backlog at H1FY27; also deck p.3 |
| TATACOMM | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; company does not report an order book |

### Workbook 2: peer quarterly P&L (`connectivity/peer_pnl.csv`, 40 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | 52145.0 | 53982.0 | 55383.0 | 58539.0 | 60878.0 | +16.7% |
| HFCL | override | 1043.0 | 1211.0 | 1824.0 | 1915.0 | 2542.0 | +143.7% |
| RAILTEL | override |  |  |  |  |  |  |
| STLTECH | override | 1034.0 | 1257.0 | 1441.0 | 1910.0 | 2529.0 | +144.6% |
| TATACOMM | eligible | 6100.0 | 6189.0 | 6554.0 | 6583.0 | 6688.0 | +9.6% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | 56.7 | 57.0 | 56.9 | 56.9 | 57.4 | +0.7 |
| HFCL | override | 18.2 | 18.8 | 17.2 | 21.6 | 24.8 | +6.6 |
| RAILTEL | override |  |  |  |  |  |  |
| STLTECH | override | 12.5 | 9.5 | 13.5 | 20.2 | 32.1 | +19.6 |
| TATACOMM | eligible | 19.2 | 19.8 | 19.6 | 18.7 | 21.3 | +2.1 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | 8651.0 | 8503.0 | 9247.0 | 10012.0 | 10710.0 | +23.8% |
| HFCL | override | 72.0 | 102.0 | 184.0 | 246.0 | 394.0 | +447.2% |
| RAILTEL | override |  |  |  |  |  |  |
| STLTECH | override | 4.0 | -17.0 | 59.0 | 197.0 | 517.0 | +12825.0% |
| TATACOMM | eligible | 183.0 | 364.0 | 259.0 | 130.0 | 336.0 | +83.6% |

### Workbook 3: valuation (`connectivity/valuation.csv`, 132 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: BHARTIARTL.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BHARTIARTL | held | 1339136.2 out | 11.23 out | 43.1833 out | 84.19 out | 2.239 out | 8.9841 out | 1.17 out | 126907.9 out | 1466044.1 out | 130524.0 out | 21.0621 out |
| HFCL | override | 27660.3 | 46.75 | 31.8803 | 87.54 | 2.758 | 5.6556 | n/m out | 684.3 | 28344.6 | 606.3 | 21.0621 |
| RAILTEL | override | 7904.7 | 14.71 | 23.3529 | 29.35 | 1.258 | 3.4952 | n/m out | -1677.9 | 6226.8 | 423.4 | 21.0621 |
| STLTECH | override | 33063.7 | 127.54 | 43.7351 | 357.25 | 7.694 | 14.5784 | n/m out | 1500.0 | 34563.7 | 271.0 | 44.0397 |
| TATACOMM | eligible | 49874.1 | 33.18 | 45.1844 | 37.16 | 0.821 | 14.4687 | n/m out | 11070.3 OUTLIER | 60944.5 | 1837.0 | 21.0621 |
| TEJASNET | blocked | 7136.8 | n/m out | n/m out | n/m out | n/m out | 2.435 | n/m out | 3569.1 | 10705.9 | n/m out | 44.0397 |
| **median (all in range)** | | 27660.3 | 39.97 | 37.81 | 62.35 | 2.01 | 5.66 |  | 1500.0 | 28344.6 | 514.85 | 21.06 |
| **trimmed min** | | 7136.8 | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | 2.44 |  | -1677.9 | 6226.8 | too few peers (n=4) | 21.06 |
| **trimmed max** | | 49874.1 | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | 14.58 |  | 3569.1 | 60944.5 | too few peers (n=4) | 44.04 |
| **full min** | | 7136.8 | 14.71 | 23.35 | 29.35 | 0.82 | 2.44 |  | -1677.9 | 6226.8 | 271.0 | 21.06 |
| **full max** | | 49874.1 | 127.54 | 45.18 | 357.25 | 7.69 | 14.58 |  | 11070.3 | 60944.5 | 1837.0 | 44.04 |
| **outlier tickers** | | none | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | none |  | TATACOMM | none | too few peers (n=0) | none |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/BHARTIARTL/screener/page.html top rati / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/BHARTIARTL/quarterly.csv Operating Pro / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`connectivity/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| fibre / optical demand (global hyperscaler capex) |  |  |  |  |  |  | to fetch |
| BharatNet tenders |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`connectivity/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers |  | config/subsector_notes/ai_dc/connectivity.md secti |  | mobile tariff and ARPU (telcos); global hyperscaler capex and optical demand (equipment); BharatNet tenders (RailTel, equipment). |
| Reading the phase |  | config/subsector_notes/ai_dc/connectivity.md secti |  | for telcos, ARPU trend and Nxtra MW progress separately; for equipment makers, order book vs revenue (proposed). |
| Current reading |  | config/subsector_notes/ai_dc/connectivity.md secti |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 28.5 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 18.7 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 80.2 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 265.4 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`connectivity/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/connectivity/connectivity_workbook.xlsx` (do not read it; it is the same data).

## 5. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### BBOX (`cycles/2026Q4/cards/BBOX.md`, `BBOX.json`)

Checker verdict: **pass** (0 issues; `checks/BBOX.json`).

# Black Box Ltd (BBOX): ai_dc HOLD

**Thesis (one line):** An India-origin systems integrator (about 84% of FY26 revenue is network, connectivity and managed-services integration) that is turning into a hyperscaler data-centre services provider: data centre was 20% of Q2 FY27 revenue (17% in FY26) and the company guides about 30% for FY27, on a USD 1,044 mn backlog. Proposed (first cycle, no earlier thesis).
**Quarter in one line:** The numbers moved, not only the price: record Q2 FY27 revenue Rs 1,936 cr (+22% YoY, +13% QoQ), PAT Rs 73 cr (+31% YoY), backlog USD 1,044 mn (+10.0% QoQ, d), FY27 guidance kept ("On track and confident to achieve the stated FY27 guidance", deck p.16); against that, operating cash to EBITDA is 34.3% (d), borrowings are up 46.4% since Mar-26 (d) and the guide needs a much stronger H2.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All seven hard checks pass (pack s.1). Values vs cut-off: liquidity % of days 100 vs >= 90; Rs 10 lakh as % of average daily traded value 0.1191 vs < 20; as % of least-traded day 0.7037 vs < 50; MF holding 3.3184% vs >= 2.5; default probability (SDP) 0.1062 vs < 0.2; promoter pledge and total pledge n/a (blank = none reported; pledge row `code_pledged_pct` is not_found) vs < 39.4469 and < 17.1442; PSU check 1 (not PSU). Average traded value Rs 83.9705 cr/day. Context, not a trigger: the workbook's soft check lists value_score 0.3969 vs cut-off 0.49325 (bottom quintile on value). `config/sectors/ai_dc.yaml` (08-Dec-2026) listed BBOX as "ASM I in May, clean in Sep"; in the Dec-26 workbook ASM = 1 (clear). No dedicated review needed.

### KPI marks (compute_it; against the company's own guidance and trend)
Shared? = the pack marks the KPI as shared. Deck pages are the PDF page markers used by the pack (deck p.9 = consolidated P&L, p.10 = balance sheet, p.11 = cash flow, p.16 = guidance). "(d)" = derived from cited numbers.
| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye (section B) | Source (period, file, page) |
|---|---|---|---|---|---|
| AI systems / GPU revenue (ai_gpu_revenue) | yes | n/d | not disclosed | Row status not_disclosed: no AI or GPU systems revenue in deck or concall. The data-centre share is the proxy (see dc_revenue_share). No basis, no grade | Q2 FY27, pack s.B / s.10 |
| Order book (order_book) | yes | G | USD 1,044 mn at 30-Sep-2026 | pq 949 (Jun-26, p.6), +10.0% (d 95/949); pye 792 (31-Mar-2026, p.6), +31.8% (d 252/792). py not in B: deck headline "Backlog crosses $1 bn, up 88% YoY" (deck p.6; concall Exec file: USD 555 mn a year earlier, d 1,044/555 - 1 = 88.1%). FY27 exit guide USD 1,300-1,400 mn (deck p.16): needs +24.5% to +34.1% (d 256/1,044, 356/1,044) in H2 | Q2 FY27, deck p.6 and p.16, 13-Nov-2026 |
| Gross / EBITDA margin (gross_ebitda_margin) | yes | A | Gross margin 29.6% (EBITDA margin 9.0%) | py 30.2% (Q2 FY26), pq 30.5% (Q1 FY27), p.9: gross margin down 0.6 pp YoY and 0.9 pp QoQ (d). Q1 FY26 gross margin is 30.9% (d (906 - 478)/(2,971 - 1,585)) vs Q1 FY27 30.5% (d 524/1,719): lower YoY two quarters running on the gross line alone. EBITDA margin is flat YoY (9.0% vs 9.0%) and H1 is +50 bps, so the pair is mixed, not worse on both: marked A, a judgement for the manager (gross line alone would be R under the default rule). FY27 EBITDA margin guide 9.3-9.4% (deck p.16) | Q2 FY27, deck p.9, 13-Nov-2026 |
| Receivables and concentration (receivable_days_concentration) | yes | A | Trade receivables Rs 908 cr at 30-Sep-2026; top 10 clients 48% of revenue (H1 FY27) | pye Rs 1,153 cr (31-Mar-2026, p.10), -21.2% (d 245/1,153). Days on annualised quarterly sales (d): 42.8 at Sep-26 (908 / (1,936 x 4) x 365) vs 62.2 at Mar-26 (1,153 / (1,691 x 4) x 365, Q4 sales from quarterly.csv) vs 33.5 at Mar-25 (567 / (1,545 x 4) x 365, deck p.25). But contract assets doubled Rs 280 cr to Rs 562 cr (+Rs 282 cr, d) and management says collections run 90-105 days against 60-day terms (concall Neg file, summary, no page). Concentration: no prior value, so not graded | Q2 FY27, deck p.10, p.8, p.25; concall Neg file |
| Revenue (revenue_cr) | no | G | Rs 1,936 cr | py 1,585 (Q2 FY26, p.9), +22.1% (d); pq 1,719 (Q1 FY27, p.9), +12.6% (d). Guide FY27 Rs 7,800-8,000 cr (p.16): H1 Rs 3,655 cr is 46.9% / 45.7% of it (d); H2 needs Rs 4,145-4,345 cr (d), i.e. 53.1-54.3% of the year (d) vs H2 FY26 share 53.0% (d (6,322 - 2,971)/6,322), so no unusual seasonality asked | Q2 FY27, deck p.9, p.16 |
| EBITDA margin (ebitda_margin) | no | A | H1 FY27 9.2% (Q2 9.0%) | py H1 FY26 8.7% (p.9), +50 bps; Q2 flat at 9.0% YoY and down from 9.3% in Q1 FY27 (p.9). Guide FY27 9.3-9.4% (p.16) is above H1: H2 needs about 9.4-9.6% (d (725 - 335)/(7,800 - 3,655), (750 - 335)/(8,000 - 3,655)); management target 10% in Q4 FY27 (deck p.5). Back-ended | H1 FY27, deck p.9, p.5, p.16 |
| PAT (pat_cr) | no | A | H1 FY27 Rs 129 cr (Q2 Rs 73 cr) | py H1 FY26 Rs 103 cr (p.9), +25% (deck); Q2 py 56, pq 56 (p.9). Guide FY27 Rs 300-325 cr (p.16): H1 is 43.0% / 39.7% of it (d); H2 needs Rs 171-196 cr (d), +33% to +52% over H1 (d 171/129, 196/129). Back-ended | H1 FY27, deck p.9, p.16 |
| DC revenue share (dc_revenue_share) | no | A | 20% of Q2 FY27 revenue (about Rs 387 cr, d 20% x 1,936) | py / pq not disclosed. FY26 17% (deck p.5). Guide about 30% of FY27 revenue = Rs 2,340-2,400 cr on the revenue guide (d 30% x 7,800, 30% x 8,000). The step from 20% to 30% depends on H2 hyperscaler revenue ("As hyperscaler revenue flows through in H2", deck p.5). Q1 FY27 share not disclosed | Q2 FY27, deck p.5 |
| Order backlog (order_backlog_usd_mn) | no | G | USD 1,044 mn | Same row as order_book above | Sep-26, deck p.6 |
| Order bookings (order_bookings_usd_mn) | no | A | USD 298 mn in Q2 FY27; H1 USD 637 mn | py / pq not disclosed in B. FY26 USD 1,003 mn (deck p.16). Q1 FY27 USD 339 mn (d 637 - 298), so Q2 is -12% QoQ (d 41/339). Guide FY27 USD 1,325-1,450 mn (p.16): H1 is 48.1% / 43.9% of it (d); H2 needs USD 688-813 mn (d), +8% to +28% over H1 (d). On the deck's own rate (USD 1 = Rs 95.51, p.5), Q2 revenue is about USD 203 mn (d 1,936/95.51), so bookings were 1.47x revenue (d 298/202.7) | Q2 FY27, deck p.5, p.16 |
| Operating cash flow (operating_cf_cr) | no | A | H1 FY27 Rs 115 cr | py H1 FY26 Rs 97 cr (p.11), +18.6% (d) while H1 EBITDA is +29.3% (d 335/259 - 1). Working-capital outflow Rs -200 cr vs Rs -135 cr (p.11). FY26 Rs 84 cr, FY25 Rs -88 cr (deck p.26) | H1 FY27, deck p.11, p.26 |
| Cash conversion, operating cash / EBITDA (cash_conversion) | no | A | 34.3% (d 115/335); concall says 35% to 36% (small gap, deck-based figure used) | py H1 FY26 37.5% (d 97/259); FY26 14.7% (d 84/570). Better than FY26, worse than H1 a year ago. Management expects the ratio "to rise substantially by the exit of Q4" per the concall Plan file (summary, paraphrase, no number) | H1 FY27, deck p.9, p.11, p.16, p.26; concall Neg / Plan files |
| Headcount (headcount) | no | n/d | About 4,000 at Mar-26 (only count printed) | No later count. Company statement: about 300 hired in the last 2 months, about 700 more in 6-9 months (deck p.5); concall says 700-800 more. Plan, not a result | Mar-26, deck p.34, p.5 |
| Balance sheet: net debt (code_total_debt, code_cash_st_investments, deck p.10) | no | A | Net debt including leases Rs 285 cr at 30-Sep-2026 (d: borrowings 1,185 + 26 + leases 266 + 74 = 1,551, less cash 610 + financial assets 656 = 1,266, which matches DB cash and short-term investments 1,265.81) | Mar-26 Rs 70 cr (pack C; total debt 1,153 - cash 1,083), up Rs 215 cr (d). Excluding leases: net cash Rs 256 cr at Mar-26 to Rs 55 cr at Sep-26 (d). Borrowings Rs 827 cr to Rs 1,211 cr, +46.4% (d 384/827). Goodwill Rs 381 cr to Rs 963 cr (+582, d). Net debt / TTM EBITDA 0.45x (d 285/635) | Sep-26, deck p.10, 13-Nov-2026; DB freeze 04-Dec-2026 |
| Cash flow (see operating_cf_cr, cash_conversion) | no | A | H1 operating Rs 115 cr; investing Rs -276 cr; financing Rs +229 cr | py H1 FY26 operating 97, investing -18, financing -18 (p.11). The investing outflow (acquisition) was funded by debt | H1 FY27, deck p.11 |
| Profit (low weight): net profit (code_net_profit) | no | G | Rs 73 cr | py 56 (Q2 FY26), pq 56 (Q1 FY27); EPS Rs 4.09 vs 3.27 py (quarterly.csv, 09-Dec-2026; deck prints 3.28, rounding) | Q2 FY27, quarterly.csv; deck p.9 |

### Guidance and earnings quality
- **Guidance kept.** Revenue Rs 7,800-8,000 cr (+23-27%), EBITDA Rs 725-750 cr, PAT Rs 300-325 cr, exit backlog USD 1,300-1,400 mn, bookings USD 1,325-1,450 mn (deck p.16). Deck: "On track and confident to achieve the stated FY27 guidance" (p.16). CFO Deepak Kumar Bansal: "We are confident of achieving our FY27 guidance of 23-27% revenue growth and 38-50% PAT growth" (deck p.7, with an en dash in the original). The Q1 FY27 summary (pack s.4) already reiterated Rs 7,800-8,000 cr; the Q2 summary says management is "targeting the upper end" (paraphrase of Plan / Pos files, no page). Not raised, not cut. Misses or cuts in the last 4 quarters: none found; the pack has no earlier card or guidance history before the Q1 FY27 reiteration.
- **Where the guide is back-ended.** PAT needs Rs 171-196 cr in H2 (d) against Rs 129 cr in H1; this is the hardest line. Revenue and EBITDA asks (H2 revenue 53-54% of the year, margin 9.4-9.6%) are milder. Management ties the H2 step to hyperscaler revenue ramping (deck p.5). The Q1 FY27 summary (pack s.4) says large hyperscaler programmes convert over a longer period and often spill into FY28 (paraphrase): that is the timing risk.
- **Organic vs acquired growth (profile may be stale, Brazil).** 2S Inovacoes (Brazil) added Rs 177 cr of H1 revenue (deck p.14), 4.8% of H1 (d 177/3,655). Without it H1 growth is +17.1% (d 3,478/2,971 - 1) against the +23% headline. Q2 split of the Brazil revenue is not in the pack. It does not change the data-centre thesis (the DC story is US hyperscaler work), but it lowers the quality of the headline growth, raised goodwill by Rs 582 cr (d) to 68% of total equity (d 963/1,416) and was funded by debt.
- **One-offs, other income, tax.** Deck other income Rs 3 cr in Q2 (py 1, pq 4; deck p.9) is used; the screener "Other Income" of -9 appears to net the exceptional loss (deck over screener). Exceptional loss Rs -13 cr in Q2 (py -14, pq -19) and Rs -31 cr in H1 (py -27), which is 21.8% of H1 PBT (d 31/142); it recurs every year (FY25 Rs -66 cr, FY26 Rs -63 cr, deck p.24). Its nature is not in the pack. Tax Rs 14 cr in H1 vs Rs 3 cr (p.9): effective rate 9.9% (d 14/142) vs 2.8% (d 3/106), so PAT (+25%) grew slower than PBT (+34%). Finance cost Rs 50 cr vs 39 py (+28%, d) and depreciation Rs 35 cr vs 29 py (+21%, d), both faster than the "broadly flat" interest and depreciation management expects over the next two to two and a half years (concall Plan file, summary): watch item. Deck EBITDA Q1 FY27 is Rs 160 cr vs screener operating profit Rs 149 cr: deck used.
- **Profit vs operating cash flow.** H1 PAT Rs 129 cr vs operating cash flow Rs 115 cr (89%, d 115/129), but EBITDA converts at only 34.3% (d); working-capital outflow Rs 200 cr vs Rs 135 cr (+48%, d). Contract assets Rs 562 cr (Mar-26: 280) and current contract liabilities Rs 844 cr (Mar-26: 535) both rose sharply (deck p.10): billing and advances are moving, not just collections. Concall (Neg file, summary, speaker not identified): "Customer payment terms are 60 days, but initial receipts are only arriving after 90 to 105 days due to setup, mobilization, and reconciliation frictions."
- **Net debt direction.** Up: Rs 70 cr (31-Mar-2026, pack C) to Rs 285 cr (30-Sep-2026, deck p.10, later dated figure, used where stated), including leases; borrowings +46.4%.
- **Equity.** Preferential issue Rs 386 cr, 75% received at end Mar-26; equity share capital Rs 36 cr (deck p.23 footnote, p.25), unchanged at Rs 36 cr at 30-Sep-2026 (deck p.10): no new share issue visible in H1.

### Return since the last rebalance
+23.7% (17-Sep-2026 to 03-Dec-2026), vs benchmark +17.6 pp (so the benchmark is about +6.1%, d 23.7 - 17.6). Split (pack s.3): sub-sector -10.6 pp, stock-specific +28.1 pp (the parts sum to 17.5 pp, rounding); contribution to the portfolio 1.78 pp. Dated events in the window: news 14-Oct-2026 on the USD 131 mn hyperscaler order (not new: the Q1 FY27 call summary of 20-Aug-2026 already mentions it); Q2 FY27 results 13-Nov-2026 (record revenue, PAT +31%); news 23-Nov-2026 RBI penalty of Rs 12.6 mn. The pack has no price reaction for those days, so the link from the results to the +28.1 pp is plausible but not shown: no single proven cause found. Price context (pack s.1, 02-Dec-2026): 1m +10.3%, 3m +22.1%, 6m -16.8%, 1y +64.6%, 20.3% below the 52-week high.

### The story
1. **Investment hypothesis.** Management (CFO, deck p.7): "We are confident of achieving our FY27 guidance of 23-27% revenue growth and 38-50% PAT growth"; whole-time director Sanjeev Verma (deck p.7): "Our data centre business is a powerful growth engine". Street: no Q2 FY27 broker report in S3; workbook has 2 recommendations, buy ratio 1 (3 months ago 1), no target prices. What has to be true: (a) bookings reach USD 688-813 mn in H2 (d); (b) H2 revenue reaches about Rs 4,145-4,345 cr (d), including the USD 131 mn hyperscaler account being mobilised (concall Exec / Plan file Q2 FY27, no page; news id 105328); (c) the 1,000 extra hires (300 done, 700 planned, deck p.5) are absorbed so the margin rises to about 9.4-9.6% in H2; (d) cash conversion improves from 34.3% as management says.
2. **Catalysts.** H2 FY27 hyperscaler revenue ramp (Oct-2026 to Mar-2027); Q3 FY27 results by 14-Feb-2027 (regulatory deadline, no company date in the pack); FY27 results by 30-May-2027 (regulatory deadline); the planned 700 hires over 6-9 months from 13-Nov-2026 (May to Aug 2027, d); FY28 booking talks "already underway" (Plan / Pos files, paraphrase); acquisitions: Rs 6,000 cr of inorganic revenue is an intention, no close committed this FY (profile, deck p.14).
3. **Risks, ranked.** (a) Cash and working capital: operating cash / EBITDA 34.3%, working-capital outflow Rs 200 cr, contract assets Rs 562 cr; the number to watch is FY27 operating cash flow against H1 Rs 115 cr. (b) H2 delivery risk: PAT Rs 171-196 cr needed in H2 (d); a slip of the hyperscaler ramp into FY28 would show in Q3 revenue below Q2's Rs 1,936 cr. (c) Cost ahead of revenue: about 1,000 hires on a base of about 4,000 (+25%, d), gross margin already down 0.6 pp YoY. (d) Concentration: top 10 clients 48% of revenue, North America 66% (deck p.8); the USD 131 mn and USD 55 mn orders are from unnamed US hyperscalers and it is not stated whether they are the same customer. (e) Leverage and acquisitions: borrowings +46.4%, goodwill 68% of equity, Rs 6,000 cr inorganic aim. (f) Governance: RBI penalty Rs 12.6 mn (23-Nov-2026), i.e. Rs 1.26 cr (d), 0.07% of Q2 revenue (d); nature not in the pack.
4. **QS vs our marks.** QS 7.2 (previous 8.0, as of 01-Dec-2026): MGS 8 (8), RSS 6 (6), NPS 8 (8), NNS 7 (10); BOS and BRS NA (no broker score). The whole 0.8 fall is the news-negative score (the RBI penalty, which the QS text calls "bounded, non-severe" in its own wording of the rationale); our marks have no R. Agree: RSS 6 names the same working-capital drag our cash marks show. Disagree: QS drops for a small penalty while our marks see no red; QS has no view on the H2-heavy PAT ask, which is our main reservation.
5. **Bear case and gaps.** The stock is priced on a guide that needs H2 PAT about 33-52% above H1 (d) while cash conversion is 34.3% and net debt is rising; FII holding fell 0.90 pp in the quarter (pack s.1); the DC share rise to 30% is a forecast that rests on hyperscaler accounts the sources do not name. Exceptional losses of Rs 63-66 cr a year (FY25, FY26) sit below EBITDA and have no stated nature. Nothing in the sources on who the hyperscaler customers are, on the Brazil purchase price, or on the RBI penalty's cause.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: pe_on_5y_avg_eps and order_book_cover; cross-check: ev_ebitda_ttm, receivable_days, roce (profile; pb not used). Status in the pack: PROPOSED; the manager approves at S1.
- Pack C (02-Dec-2026): mcap Rs 15,607.4 cr; P/E LTM 64.22x; P/E on 5-year average EPS 88.45x (mean EPS FY22-26 Rs 9.936; LTM EPS is 1.396x that mean); EV/EBITDA TTM 24.69x (EV Rs 15,677.5 cr using FY-end net debt Rs 70.1 cr at 31-Mar-2026; EBITDA TTM Rs 635 cr to Sep-2026); P/B 12.13x (on Mar-26 equity); dividend yield 0.09% (screener, 09-Dec-2026). With the later deck net debt (Rs 285 cr at 30-Sep-2026, incl. leases, d): EV Rs 15,892.6 cr (d 15,607.4 + 285.2), EV/EBITDA 25.03x (d). Forward P/E 50.5x (1y) / 29.1x (2y) (pack s.1).
- Order-book cover (computed by hand, code has not): backlog about Rs 9,975 cr (deck p.6) is 1.25x the top of the FY27 revenue guide (d 9,975/8,000) and 1.42x TTM revenue of Rs 7,005 cr (d 1,660 + 1,691 + 1,718 + 1,936, quarterly.csv); deck says average backlog tenure is about 18 months (p.6).
- Questions the numbers raise: at 64.2x LTM earnings the price needs FY27 PAT of Rs 300-325 cr to land; the 1y forward P/E of 50.5x implies PAT of about Rs 309 cr (d 15,607.4/50.5), inside the guide, and the 2y forward P/E of 29.1x implies about Rs 536 cr (d 15,607.4/29.1), 2.5x FY26 PAT of Rs 218 cr (d 536.3/218; deck p.24). Management's net margin goal is 6-6.5% in two to three years (Plan file) while H1 PAT margin is 3.5% (deck p.9): does the price assume the margin nearly doubles, and on what revenue? Workbook FY1 revenue growth 23.6% sits inside the 23-27% guide; FY1 EPS growth 25.4% is below the +38-50% PAT guide (basis and share count not stated; the workbook FY26 EPS is Rs 15.97 vs deck basic EPS Rs 12.78, deck p.24, shown not resolved), so street may sit behind management on profit: an opportunity if the guide is met.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 69.95% (0.00 pp), MF 3.32% (-0.08 pp), FII 3.78% (-0.90 pp); pledge not reported. Street: 2 recommendations, buy ratio 1.

### Data gaps
- ai_gpu_revenue: not_disclosed (deck and concall searched); the card uses the data-centre share instead.
- Broker: no Q2 FY27 broker report in S3 (BOS / BRS NA); no target prices.
- Investor deck is not in S3: the screener.in PPT text (13-Nov-2026) is used. Concall files are S3 summaries (no page numbers, no transcript quotes); transcript PDF: https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/90326.pdf. Pack header gives the call as 19-Nov-2026 (broadcast time); the Exec file says the call was held on 14-Nov-2026; results date 13-Nov-2026 used.
- py / pq not disclosed in B for dc_revenue_share, order_bookings, cash_conversion, headcount and the order-backlog py; trend taken from deck headline (88% YoY) or derived (d). Q1 FY27 DC share not disclosed, so H1 DC revenue cannot be computed. Receivable concentration (top 10 = 48%) has no prior value.
- Conflicts shown: H1 PAT growth deck +25% vs concall summary +16% (deck used); H2 bookings "close to $1 billion" (Plan file) vs FY27 bookings guide USD 1.31-1.5 bn that implies about USD 673-863 mn in H2 (d 1,310 - 637, 1,500 - 637) (deck guide used); cash conversion 34.3% (d) vs 35-36% (concall), small gap; Q1 EBITDA deck 160 vs screener 149, and other income deck 3 vs screener -9 (deck used); workbook FY26 EPS 15.97 vs deck 12.78 (not used in any mark).
- Not in the pack: nature of the exceptional item (Q2 Rs -13 cr; FY25, FY26 about Rs -66, -63 cr), the RBI penalty cause, Brazil purchase price and acquisition date, Q2 split of Brazil revenue, identity of the hyperscalers, capacity, dividend plan (not_disclosed).
- Net debt: deck Sep-26 (Rs 285 cr incl. leases, d) vs pack C Mar-26 (Rs 70 cr); no conflict, different dates. Pledge: not_found (blank = none reported).
- No thesis register, previous card or decision log exists (setup quarter); the thesis is proposed.

## Lens: ai_dc
**Role:** held (start weight 7.49%). **Sub-sector:** compute_it (review group inside_dc).
**Theme fit:** tier proposed **high** on the measure "DC/AI share of revenue": 20% of Q2 FY27 revenue (17% in FY26) sits on the edge of the 20-50% band, and DC is the largest named growth driver with dated orders (USD 55 mn multi-site order in Q2, deck p.6; USD 250 mn+ of DC bookings in H1, deck p.5; USD 131 mn hyperscaler account being mobilised, Q2 FY27 concall Exec / Plan file (no page) and news id 105328, 14-Oct-2026, not in the deck). At 17% (FY26) the share alone would be medium, so the manager should confirm the tier. Grades: concall A, PPT A, broker D, news A.
- Concall A: "Data center revenue contribution rose to 20% of Q2 revenue from about 17% in FY26, and management expects it to increase to around 30% in FY27." (Pos file, Q2 FY27, item "Hyperscale Data Center Opportunity and Market Tailwinds"; S3 summary, no page).
- PPT A: "Q2 data center revenue contribution touched 20%; 17% in FY26" and "Data center order bookings added in H1 crossed $250 mn" (deck p.5, Q2 FY27, 13-Nov-2026).
- Broker D: no Q2 FY27 broker report.
- News A: "Black Box Ltd. secured a significant data-center order valued at $131 million from a US-based hyperscaler." (news_themes id 105328, 14-Oct-2026, pack s.8; the order was already mentioned in the Q1 FY27 call summary of 20-Aug-2026).
The tier does not rest on C / D evidence only. "DC" here is data centre.
**Rule result:** HOLD because no rule line fired: core KPIs (ai_gpu_revenue n/d, order_book G, gross_ebitda_margin A, receivable_days_concentration A) show no R; all seven hard checks pass; tier is not below medium; no governance event of the listed kinds (the RBI penalty of Rs 12.6 mn is not an auditor, accounts, fraud or pledge event; its nature is not in the pack). **Call: HOLD** (equals the rule).
**Why:** Backlog is a record USD 1,044 mn, DC share is rising towards the 30% target and the FY27 guide is kept. **Main worry:** the guide is back-ended (H2 PAT Rs 171-196 cr vs Rs 129 cr in H1, d) while cash conversion is 34.3% and borrowings are up 46.4%.
**Next-quarter triggers (from break_signals):**
1. Order book (`order_book`, shared yes): backlog at 31-Dec-2026 below USD 1,044 mn (Sep-26), or the FY27 bookings guide (USD 1,325-1,450 mn, `guidance_fy27_order_booking`) cut; Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> REVIEW. If the FY27 revenue guide (`guidance_fy27_revenue`) is also cut, the rule gives EXIT. The KPI is shared, so a D-item is raised if the EXIT rests on it.
2. EBITDA margin (`ebitda_margin`, shared no; gross margin `gross_ebitda_margin` is shared yes): Q3 FY27 EBITDA margin below 9.0% (the Q2 level), with about 1,000 hires added ahead of revenue (profile break signal); by 14-Feb-2027 (regulatory deadline) -> REVIEW.
3. Cash conversion (`cash_conversion`, shared no): FY27 operating cash / EBITDA below 34.3% (the H1 level), against management's statement that it will rise substantially by the Q4 exit; also a rise in contract assets above Rs 562 cr without matching collections; FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
**Thesis:** proposed. Drivers: (1) DC revenue share and DC bookings towards about 30% of FY27 revenue (dc_revenue_share, order_bookings_usd_mn); (2) backlog to USD 1,300-1,400 mn by Mar-27 (order_book); (3) EBITDA margin up from 9.0% to 9.3-9.4% for FY27 and 10% in Q4 (ebitda_margin, gross_ebitda_margin); (4) cash conversion and working capital improving (cash_conversion, receivable_days_concentration). Kill criteria: FY27 revenue guide cut below Rs 7,800 cr together with a backlog below USD 1,044 mn at 31-Dec-2026; DC share below 20% in Q3 or Q4 FY27; FY27 operating cash / EBITDA below 34.3% with contract assets still rising; PAT guide cut below Rs 300 cr. No new thesis needed.

### BHARTIARTL (`cycles/2026Q4/cards/BHARTIARTL.md`, `BHARTIARTL.json`)

Checker verdict: **pass** (0 issues; `checks/BHARTIARTL.json`).

# Bharti Airtel Ltd (BHARTIARTL): ai_dc HOLD

**Thesis (one line):** A telecom holding company whose AI & DC seat rests on Nxtra (200-250 MW today, about 12% share, ambition 1 GW over the next few years), funded by an India wireless business at 61% EBITDA margin and a 0.70x net debt to EBITDAaL balance sheet (proposed thesis, setup quarter).
**Quarter in one line:** Numbers improved on the year-ago and previous-quarter trend (revenue Rs 60,878 cr, +16.7% YoY; EBITDA margin 57.4%; record postpaid adds of 1.2 mn); the soft spots are mobile net adds (0.7 mn) and blended churn (2.9% vs 2.6% in Q1); the price is up 11.6% since 17-Sep-2026.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity: % of days Rs 10 lakh < 25% of the day's value 93.2203 vs >= 90, Rs 10 lakh as % of average daily value 0.0067 vs < 20, as % of least-traded day 0.0187 vs < 50 (lookback 31-Aug to 30-Nov-2026; average Rs 1,482.9 cr per day); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` is not_found, flag shows 1); MF holding 12.294% vs >= 2.5; default probability (SDP) 0.0291 vs < 0.2; PSU check 1 (not PSU; context only). The workbook fail comment is empty. All pass, no dedicated review, no banner (held; the status file shows no OVERRIDE / BLOCKED / HOLD-REVIEW line).

### KPI marks (connectivity; against the company's own guidance and trend)
The company gives no numeric guidance for the year (guidance row `guidance_full_year_numbers`: not_disclosed, 12-Nov-2026). Marks rest on py / pq / pye in section B where filled; where all three B cells are empty, the trend is the %-change or bps change printed in the cited broker text, and the row says so. No Q2 FY27 investor deck was posted, so there is no deck figure; the screener lines are used for the P&L rows. Sub-sector KPIs (pack s.10) come first.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| DC / enterprise revenue: Nxtra capacity (`dc_enterprise_revenue`) | yes | A | 200-250 MW, 12% market share (Nxtra revenue not printed) | Guidance: 1 GW "over the next few years" (`guidance_nxtra_capacity`, no year); today = 20% to 25% of 1 GW (d: 200/1,000 and 250/1,000). py / pq not disclosed. A because guidance is long-dated with no interim number, so progress cannot be tested | B Q2 FY27, ICICI Direct broker 09-Nov-2026 p.2; concall Plan 12-Nov-2026 |
| Order book (equipment makers) (`order_book`) | yes | n/d | not disclosed | status not_disclosed: an operator, no order book. No basis, no grade | B row empty, 09-Nov-2026 |
| Margin: consolidated EBITDA margin (`ebitda_margin`) | yes | G | 57.4% | py 56.7% (Q2 FY26, +0.7 pp (d)); pq 56.9% (Q1 FY27, +0.5 pp (d)); broker prints +71 bps YoY, +51 bps QoQ. Operating profit Rs 34,946 cr vs py 29,561 (+18.2% (d)) and pq 33,303 (+4.9% (d)) | B Q2 FY27, broker p.4 Exhibit 1; `code_operating_profit` screener 09-Dec-2026 |
| ARPU, India wireless (`arpu_india`) | no | G | Rs 270.8 | pq Rs 264 (Q1 FY27; +2.6% (d)); py Rs 255.7 (Q2 FY26; +5.9% (d)). Helped by one extra day and the base-plan price change from Rs 299 to Rs 349 (broker p.2). Guidance qualitative only (upgrades, postpaid, roaming, top-ups) | B Q2 FY27, broker p.4 Exhibit 1 and p.2 |
| Wireless subscribers (`wireless_subscribers`) | no | A | 377.2 mn | pq 376.5 mn (+0.7 mn (d)); py 364.2 mn (+13.0 mn (d), +3.6%). Adds were modest: broker p.2 calls 0.7 mn "modest"; news (09-Nov-2026) puts Q1 FY27 net adds at 3.3 mn | B Q2 FY27, broker p.4 Exhibit 1, p.2; news theme 09-Nov-2026 |
| India wireless EBITDA margin (`wireless_ebitda_margin`) | no | G | 61% (EBITDA Rs 18,874 cr / revenue Rs 30,943 cr = 61.0% (d)) | py and pq cells empty in B (levels not printed); trend from broker text: up 23 bps QoQ (p.1, p.2). No YoY in the pack | B Q2 FY27, broker p.1, p.2 |
| Postpaid net adds (`postpaid_net_adds`) | no | G | 1.2 mn; base 3.12 crore | py / pq cells empty in B. Broker p.1 prints "highest ever in a quarter"; postpaid base +13.5% YoY (p.2) | B Q2 FY27, broker p.1, p.2 |
| 4G/5G net adds (`g4_5g_net_adds`) | no | n/d | 2.9 mn (4G/5G data base 304.6 mn) | no guidance; py / pq not disclosed; no other trend printed. No basis | B Q2 FY27, broker p.1 |
| Data usage per customer (`data_usage_per_customer`) | no | G | 36.5 GB per month | py / pq cells empty in B; broker p.2 prints +6.2% QoQ (implied pq 34.4 GB (d: 36.5 / 1.062)) | B Q2 FY27, broker p.2 |
| Blended churn (`blended_churn`) | no | A | 2.9% | pq 2.6% (Q1 FY27), worse by 0.3 pp (d); py not disclosed. Management attributes it to the tariff intervention and Northeast weather and expects it to normalise (`guidance_next_quarter_q3`). A, not R: the R test (worse YoY two quarters running) cannot be run | B Q2 FY27, broker p.2; concall Neg 12-Nov-2026 |
| Consolidated revenue (`consolidated_revenue`) | no | G | Rs 60,878 cr | py Rs 52,145 cr (+16.7% (d)); pq Rs 58,539 cr (+4.0% (d)) | B Q2 FY27, broker p.4 Exhibit 1 |
| Africa revenue (`africa_revenue_inr`) | no | G | Rs 18,817 cr (US$ 1.97 bn) | py / pq cells empty in B; broker p.3: Rs revenue +7.1% QoQ, US$ revenue +6.3% QoQ and +25.7% YoY; constant currency +6.7% QoQ (p.1) | B Q2 FY27, broker p.3 |
| Africa EBITDAaL margin (`africa_ebitdaal_margin`) | no | A | 39.8% | py / pq cells empty in B; broker p.3: down 50 bps QoQ, up 160 bps YoY (mixed) | B Q2 FY27, broker p.3 |
| Airtel Business revenue (`enterprise_revenue`) | no | G | Rs 5,878 cr | py / pq cells empty in B; broker p.2: +3.8% QoQ, +11.4% YoY. Segment EBITDA margin 43%, down 102 bps QoQ, up 138 bps YoY (p.2) | B Q2 FY27, broker p.2 |
| DTH subscribers (`dth_subscribers`) | no | A | 1.56 crore | pq / py / pye not disclosed; broker p.2: down 2.8% QoQ; over 4 lakh digital TV customers lost in Q2 (concall Neg). Weakest line; DTH is 1.3% of revenue (d: 771 / 60,878). A not R: only a QoQ comparator | B Q2 FY27, broker p.2 |
| Broadband subscribers (`broadband_subscribers`) | no | G | 1.54 crore | py / pq / pye not disclosed; broker p.2: +4.6% QoQ, +28.9% YoY, net adds 6.76 lakh; ARPU Rs 509, down 2.6% QoQ (break signal) | B Q2 FY27, broker p.2 |
| Capex for the quarter (`capex_q2`) | no | A | Rs 12,467 cr (India Rs 9,908 cr) | pq Rs 13,396 cr (-6.9% (d)); py not printed. Guidance: core capex "aligned with existing guidance", no number; data-centre capex to be lumpy over 12-18 months | B Q2 FY27, broker p.3; concall Plan |
| Balance sheet: net debt excluding leases (`net_debt_ex_leases`) | no | A | Rs 88,277 cr at 30-Sep-2026 | up Rs 6,425 cr QoQ on dividend payouts (broker p.3); implied pq 88,277 - 6,425 = 81,852 (d). py / pye not disclosed | B 30-Sep-26, broker p.3 |
| Balance sheet: net debt to EBITDAaL (`leverage_net_debt_ebitdaal`) | no | G (context) | 0.70x consolidated; India excluding passive 0.96x | B py / pq / pye not disclosed; concall summary says leverage "improved" with no prior figure. Check: 88,277 / (31,500 x 4) = 0.70 (d) | B Q2 FY27, concall OverallSummary 12-Nov-2026 |
| Cash flow: operating free cash flow (concall, no kpi_id) | no | G (context) | over Rs 19,000 cr (EBITDAaL ~Rs 31,500 cr less capex Rs 12,467 cr = 19,033 (d)) | no prior value in B; India excluding passive about Rs 13,000 cr | concall Pos 12-Nov-2026; pack s.4 |
| Profit (low weight): net profit (`code_net_profit`) | no | G | Rs 10,710 cr; EPS Rs 14.24 | py Rs 8,651 cr (+23.8% (d)), pq Rs 10,012 cr (+7.0% (d)); EPS py 11.91, pq 13.09 | B, screener.in 09-Dec-2026 |

Red marks: none. Amber: Nxtra capacity (long-dated guidance), wireless subscribers, churn, Africa margin, DTH, capex, net debt. n/d: order book (operator), 4G/5G net adds (no basis).

### Guidance and earnings quality
- **Guidance: kept, nothing numeric to raise or cut.** No company number for the full year (`guidance_full_year_numbers`: not_disclosed, 12-Nov-2026). Qualitative guidance: core capex "aligned with existing guidance"; Nxtra to 1 GW "over the next few years"; ARPU to rise through upgrades, postpaid, international roaming and top-ups (`guidance_arpu_direction`); Hexacom tariff-related churn to normalise and Q3 to improve (`guidance_next_quarter_q3`); dividends to rise over time. The Q1 FY27 summary said annual capex around the US$4 billion level (pack s.4); the Q2 call gave no new number. Misses or cuts in the last 4 quarters: not countable (no numeric guidance in the pack).
- **Street ahead of management on tariffs (a risk).** The broker bakes in "~10% tariff hike in H1FY28" (broker p.1-2, 09-Nov-2026; broker assumption, not company guidance). News (27-Oct-2026 theme) has management confident of 4-5% annual ARPU growth without tariff hikes; news (27-Nov-2026) has Jefferies expecting a hike in April of next year.
- **Other income, depreciation, tax:** other income Rs 806 cr is 5.2% of PBT Rs 15,428 cr (d), py Rs 809 / Rs 12,322 = 6.6% (d); PBT before other income Rs 14,622 cr vs py Rs 11,513 cr, +27.0% (d), so growth is operating. Depreciation Rs 14,617 cr (py 13,182, +10.9% (d)); interest Rs 5,707 cr (py 4,866, +17.3% (d); pq 5,956, -4.2% (d)). Tax plus minorities: PBT less net profit = 15,428 - 10,710 = Rs 4,718 cr, 30.6% of PBT (d), py 3,671 / 12,322 = 29.8% (d). No one-off is named in the Q2 documents. Screener net profit Rs 10,710 cr is the total profit; the broker's adjusted PAT is Rs 9,015 cr (+11.9% QoQ, +32.7% YoY, p.1); the two are different definitions and are shown, not reconciled. The workbook's net income differs from screener on 8 of 8 quarters (pack s.2; likely minority interest).
- **Profit vs cash:** Q2 operating free cash flow above Rs 19,000 cr after Rs 12,467 cr capex (concall). FY26 workbook CFO Rs 122,230 cr vs net income Rs 26,695 cr (4.6x (d), large depreciation) and FCF Rs 74,661 cr (pack s.1). A Q2 CFO figure is not in the pack.
- **Net debt direction:** up. Net debt excluding leases Rs 88,277 cr at 30-Sep-2026, +Rs 6,425 cr QoQ because of dividend payouts (broker p.3, 09-Nov-2026); leverage nonetheless 0.70x (concall). Basis conflict, shown not resolved: the code figure for valuation is FY-end 31-Mar-2026 net debt Rs 126,907.9 cr (debt 195,412 less cash 68,504); the broker's EV uses cash and investments of Rs 30,722 cr (FY26) against the database's Rs 68,504 cr at the same date. Cash and short-term investments were Rs 74,296.6 cr at 30-Sep-2026 (DB freeze 04-Dec-2026), +Rs 5,793 cr vs 31-Mar-2026 (d). Used here for direction: the company's 30-Sep-2026 figure ex leases; used for the valuation numbers: the FY-end figure, labelled.
- **Receivables / working capital:** not in the pack.

### Return since the last rebalance
- AI & DC lens: 11.6% (17-Sep-2026 to 03-Dec-2026); vs benchmark +5.4 pp; contribution 1.16 pp (pack s.3, `returns_SCNM_0027.csv`). Split: sub-sector -18.5 pp, stock-specific +24.0 pp (check: -18.5 + 24.0 = 5.5 vs 5.4, rounding).
- **Stock-specific cause (dated):** the Q2 FY27 results of 05-Nov-2026, when shares rose more than 3% on the print (QS positives, news 05-06-Nov-2026), explain about 3 of the 24.0 pp (d, rough). Later positives: Buy notes with targets about Rs 2,380-2,395 (19-Nov and 27-Nov-2026), Jefferies top pick (27-Nov-2026), Macquarie (07-Dec-2026, after the return window). No cause found for the rest of the 24.0 pp; the weak link is not stretched. The large gap is mostly the sub-sector term; the sub-sector agent explains that.

### The story
1. **Investment hypothesis.** Management (Soumen Ray, Group CFO, opening remarks, Main file p.3, call transcript filed 12-Nov-2026): "Nxtra continues to deliver strong revenue growth, driven by capacity expansion and new contract wins." The mobile thesis: ARPU upgrades and postpaid (concall Plan). Street: ICICI Direct, 09-Nov-2026, Buy, TP Rs 2,400 on SOTP, CMP Rs 2,055 (+17%, broker); Q1 FY27 notes PL Capital Buy TP 2,275 and Axis Direct Buy TP 2,530 (pack s.6). What has to be true: wireless ARPU keeps rising without losing subscribers, leverage stays low while the data-centre build (400-500 MW on the new land, 1 GW ambition) is funded, and Nxtra's capacity and revenue become reportable.
2. **Catalysts.** Q3 FY27 results (by 14-Feb-2027, regulatory deadline): churn, ARPU and any Nxtra update. Tariff action: the broker assumes H1 FY28, Jefferies expects April 2027 (news 27-Nov-2026), the company has not committed. Assam data-centre MoU (25-26-Nov-2026): 40 MW with first-phase Rs 7.05 bn (26-Nov-2026 news), completion by 2028 (25-Nov-2026 news), Guwahati scheduled for March 2028. Vishakhapatnam build-out with lumpy capex over the next 12 to 18 months (concall p.8). Airtel Money Africa, listed in London in October 2026 at about US$ 7 bn (broker p.3), and the possible FTSE 100 entry (news 26-Nov-2026).
3. **Risks, ranked.** (a) Mobile continuity: blended churn 2.9% vs 2.6% (broker p.2); net adds 0.7 mn (broker p.2) and news (03-Dec-2026) of a 2.4 mn fall in active subscribers in October, attributed to the mid-August tariff intervention that was rolled back in early November (the news base of 489.09 mn does not match the broker's 377.2 mn; definitions not stated). Number to watch: Q3 churn vs 2.9%. (b) Capex and funding for the data-centre build: net debt ex leases +Rs 6,425 cr QoQ; CFO says "we will not shy away from investing in the new businesses to drive growth" (concall p.6) and cannot give a capex per MW. (c) GPU leasing: Gopal Vittal (Executive Vice Chairman, p.8) calls bare-metal leasing "a commoditized business and right now there is froth and that is just a capex to opex game", and adds "Counterparty risks remain". (d) Tariff hike delay, the broker's own named risk (broker p.1). (e) Home broadband margin and DTH losses (broker p.2). (f) Enterprise EBITDA margin 43%, down 102 bps QoQ (broker p.2).
4. **QS vs our marks.** QS 7.5 (previous 7.2; as_of 01-Dec-2026): MGS 8 (8), RSS 8 (5), BOS 8 (8), BRS 7 (8), NPS 8 (8), NNS 6 (6). They agree on operations: our marks are mostly G with no R. They disagree on risk: RSS rose from 5 to 8 because management expects normalisation, while our marks keep churn and net adds at A. NNS 6 reflects the Rs 299 plan reversal and weak net adds, which the A marks on subscribers and churn capture.
5. **Bear case the marks miss.** The theme case rests on Nxtra, but Nxtra revenue, EBITDA and contracted MW are not in any source, so the DC contribution to the stock cannot be sized; the stock is priced and moved by mobile ARPU. Airtel Money Africa traded below its 196p issue price after stabilisation (news 02 and 06-Nov-2026) before a 1.7% rise on 26-Nov-2026. Net debt rose in a quarter of record cash generation because of dividends, and dividends are guided up. Material and in no source: Nxtra revenue, utilisation and customer names; stakes in Airtel Africa, Indus Towers and Hexacom; any capex number for the data-centre build.
   **Profile-may-be-stale item (Airtel Finance):** lending launched in Q2 with monthly disbursement about Rs 770 cr (concall Pos, 12-Nov-2026). It does not change the AI & DC thesis (it is not a data-centre business); disbursement is a run rate, not revenue, and loan book and credit quality are not in the pack, so it is a watch item for the telecom thesis only.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: sum of the parts and EV/EBITDA TTM (profile; EV/EBITDA is a reference for the India core). Not used: single group P/E or P/E on 5-year average EPS (holding company, manager 09-Dec-2026) and P/B.
- **Computed by code (section C, price date 02-Dec-2026):** market cap Rs 1,339,136.2 cr; FY-end net debt Rs 126,907.9 cr (31-Mar-2026); EV Rs 1,466,044.1 cr (d: 1,339,136.2 + 126,907.9); TTM EBITDA Rs 130,524 cr (Dec 2025 to Sep 2026, screener); **EV/EBITDA TTM 11.23x** (d: 1,466,044.1 / 130,524). With the later 30-Sep-2026 net debt excluding leases (Rs 88,277 cr; a different basis, leases left out): EV 1,427,413.2 / 130,524 = 10.94x (d). Dividend yield 1.17% (screener, 09-Dec-2026).
- **Not computed:** the sum of the parts and Nxtra EV per MW need Nxtra revenue or EV and the stakes in Airtel Africa, Airtel Money Africa, Indus Towers and Hexacom, none of which is in the pack (profile `needs_input`). The group P/E lines in section C (P/E LTM 43.2x, 84.2x on 5-year average EPS, P/B 8.98x) are shown only because they are in the pack; the profile's method does not use them.
- **Questions the numbers raise:** how much of Rs 14.7 lakh crore (EV, d) sits in India wireless (Q2 EBITDA Rs 18,874 cr, p.2) and how much in Nxtra, whose earnings are unreported; does the price already count the 10% tariff hike the broker assumes for H1 FY28 and a wireless margin of 61.5% to 62% in FY28 (broker p.1-2, assumption); and what return on the data-centre capex does the 1 GW build need when capex per MW is not given.
- Price Rs 2,146.30 (02-Dec-2026); 1m 8.8%, 3m 14.3%, 6m 17.7%, 1y 2.1%; 1.2% below the 52-week high. Broker TP Rs 2,400 is +11.8% (d: 2,400 / 2,146.30) against that price, +16.8% (d) against the broker's CMP of Rs 2,055.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 50.09% (-0.01 pp), MF 12.29% (+0.44 pp), FII 25.45% (-1.04 pp); pledge n/a. The broker's Sep-26 table shows FII 21.6% (broker p.1); the two do not match and the definitions are not stated (shown, not resolved). Street: 32 recommendations, buy ratio 0.906 (3 months ago 0.903).

### Data gaps
- Investor presentation Q2 FY27 not posted (pack gap: ppt). Deck is the preferred source and is missing, so broker (ICICI Direct, 09-Nov-2026) and concall numbers stand in.
- B rows with py / pq (and pye) empty, marked only on broker-text trend: `wireless_ebitda_margin`, `postpaid_net_adds`, `data_usage_per_customer`, `africa_revenue_inr`, `africa_ebitdaal_margin`, `enterprise_revenue`, `dth_subscribers`, `broadband_subscribers`, `net_debt_ex_leases`, `leverage_net_debt_ebitdaal` (comparison is "improved" in the concall summary only). `g4_5g_net_adds`: no basis, n/d. `order_book`: not_disclosed. `dc_enterprise_revenue`: MW only; Nxtra revenue, EBITDA, contracted MW and customer names not printed. `code_pledged_pct`: not_found.
- Nxtra capacity: 200-250 MW from broker p.2 and the CFO's phrasing in the transcript (p.6, text spacing garbled); the 400-500 MW is the land's potential, not built capacity.
- Quote conflict shown, not resolved: asked how much DC capacity is in-house versus external, CFO Soumen Ray (p.9) said "Nothing is external capacity." and "We have not leased capacity to sell it to somebody else." That sits oddly against "new contract wins" (p.3) and may refer to GPU capacity; the transcript is unclear and it is not used for grading.
- Conflicts shown, not resolved: Assam investment Rs 12 bn (25-Nov-2026 news, Guwahati about Rs 7 bn) vs Rs 7.05 bn first phase with Guwahati Rs 2.5 bn (26-Nov-2026 news; 2.0 + 2.55 + 2.5 = 7.05 (d)); call date 12-Nov-2026 (pack header) vs the transcript cover note filed 12-Nov-2026 for the call "dated November 6, 2026"; cash Rs 30,722 cr (broker FY26) vs Rs 68,504 cr (DB, 31-Mar-2026); ARPU QoQ +2.7% (broker, rounded 271 / 264) vs +2.6% (d, 270.8 / 264).
- Net debt split between holding company and subsidiaries, and the stakes, are not in the pack (profile `needs_input`).
- The 49 older news items in the file were not read.

## Lens: ai_dc
**Role:** held (start weight 10.00%). **Sub-sector:** connectivity (review group inside_dc). Note from the sector file: BHARTIARTL is also listed under `agent_review` for the dc_platforms layer (Nxtra vs telecom), currently placed in connectivity.
**Theme fit:** tier **medium (proposed; the manager confirms the basis)**. Grades: concall **A**, PPT **D** (Q2 FY27 deck not posted), broker **A**, news **A**.
- Concall (Q2 FY27 transcript, `Main_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json`, p.8): Gopal Vittal (Executive Vice Chairman) said "the land that we have acquired gives us the optionality of over time putting in at least a 400–500-megawatt plant"; the CFO (p.6) put the build-out as 200-250 MW to 1 GW. A: MW quantified.
- Broker (ICICI Direct, Q2 FY27, 09-Nov-2026, p.2): "The ₹2,900 crore land purchase in Q2 offers potential to develop 400–500MW."; the same page gives 200-250 MW, 12% market share, 1 GW ambition. A: MW quantified.
- News (DB news theme, 26-Nov-2026): "Upon completion of all three facilities, Bharti Airtel's total data center capacity in Assam will reach 40MW, with a cumulative first-phase investment of Rs7.05bn." A: MW and rupee value, an MoU and a build under way, not a customer order.
- PPT: not posted, D.
- Why medium and what is open: the tier text is written on revenue share or orders, and Nxtra revenue is not disclosed, so the share cannot be computed. The sector note says to tier Bharti on Nxtra's MW, but the tiers carry no MW cut-offs. If the manager tiers on revenue share and Nxtra is under 5% of revenue, the tier would be low, the rule would read EXIT (no DC customer order, only investments, in the last 2 quarters), and under the S2 decision of 11-Dec-2026 the call would become HOLD-REVIEW. I propose medium because capacity is quantified in all three sources, DC is where incremental capex is directed ("incremental spend is now toward fibre to strengthen transport, homes, sub-sea infrastructure and data centers", broker p.3), and revenue growth comes from "new contract wins" (CFO, p.3). This is a design point for the manager, not settled here.
**Rule result:** HOLD because no core KPI is R (Nxtra capacity A, EBITDA margin G, order book n/d), all hard checks pass, tier medium with A-grade evidence, no governance event, no guidance cut. **Call: HOLD**
**Why:** Nxtra is quantified (200-250 MW, land for 400-500 MW, Assam 40 MW dated 26-Nov-2026) and the cash engine behind it is stronger than a year ago (margin 57.4%, leverage 0.70x). **Main worry:** the DC contribution cannot be sized because Nxtra revenue and EBITDA are not reported, while mobile churn (2.9%) and a tariff hike the company has not committed to drive the stock.
**Next-quarter triggers (1-3, from break_signals and the theme rule):**
1. Nxtra disclosure (`dc_enterprise_revenue`, shared: yes): Q3 FY27 deck or call gives no Nxtra MW, revenue or contracted capacity update, leaving the tier unevidenced, by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. Blended churn (`blended_churn`, shared: no; break signal "up to 2.9% from 2.6% in Q1"): Q3 FY27 churn above 2.9% (threshold proposed) at Q3 FY27 results, 14-Feb-2027 (regulatory deadline) -> REVIEW.
3. Net debt (`net_debt_ex_leases`, shared: no; break signal on net debt and lumpy data-centre capex): net debt excluding leases above Rs 88,277 cr at 31-Dec-2026 together with consolidated net debt to EBITDAaL above 0.70x (the Q2 level; threshold proposed) at Q3 FY27 results, 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) Nxtra capacity builds toward 1 GW and becomes reportable (`dc_enterprise_revenue`); (2) the India wireless cash engine keeps funding it (`ebitda_margin`, `arpu_india`); (3) churn normalises as management expects (`blended_churn`); (4) leverage stays low through the build (`leverage_net_debt_ebitdaal`). Kill criteria (proposed): two core KPIs R; no Nxtra MW or revenue disclosure for a further quarter, which would push the tier to low with no dated DC customer order; consolidated EBITDA margin back below the year-ago 56.7% with ARPU down QoQ; leverage ex passive back above 1x (0.96x now).

### BLUESTARCO (`cycles/2026Q4/cards/BLUESTARCO.md`, `BLUESTARCO.json`)

Checker verdict: **pass** (0 issues; `checks/BLUESTARCO.json`).

# Blue Star (BLUESTARCO): ai_dc HOLD

**Thesis (one line):** Blue Star holds its AI & DC seat as the cooling and MEP contractor with a quantified, growing data-centre order flow (about Rs 2,000 cr of DC orders by H1 FY27 and a Rs 4,000 cr FY27 booking target, up from Rs 3,000 cr at Q1), carried by a room-AC and refrigeration business whose margin is the weak point (proposed thesis, setup quarter).
**Quarter in one line:** Revenue +21.0% YoY to Rs 2,930.95 cr, but margins did not recover: unitary EBIT margin 2.3% (Q1 2.9%, py 6.2%), EMP/CACS EBIT margin 6.9% (py 8.8%), H1 EBITDA down 1.5% YoY; net profit +25.4% includes a Rs 23.02 cr MedTech sale gain (ex-gain about +2.1% (d)); the DC order target was raised and the price is up 13.3% since the rebalance.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1, lookback 31-Aug to 30-Nov-2026): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity: % of days Rs 10 lakh < 25% of the day's value 100 vs >= 90, Rs 10 lakh as % of average daily value 0.1077 vs < 20, as % of least-traded day 0.5894 vs < 50 (liquidity overall 1 vs 1); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` not_found, flag shows 1); MF holding 21.6501% vs >= 2.5; default probability (SDP) 0.0295 vs < 0.2. All seven pass, so no dedicated review. No banner (held; `stage1/ai_dc/candidate_status.csv` status "held", no OVERRIDE / BLOCKED / HOLD-REVIEW line). Soft check failing, context only (workbook fail comment): value_score 0.4099 vs cut-off 0.49325 (bottom quintile).

### KPI marks (cooling, review group inside_dc; against the company's own guidance and trend)
Notes on basis. (a) Section B marks the deck's pq cells "not disclosed" for most lines. Where the Q1 FY27 call (07-Aug-2026, `concall/Q1FY27/Main_BLUESTARCO_Q1FY27_6a7e8e124f55f13979cb1235.json`) prints the Q1 figure, I cite it as pq with its page; those are cited sources, not section B rows. (b) The Q2 call took place on 30-Oct-2026 (transcript footer "October 30, 2026"); the pack's 05-Nov-2026 is the date the transcript was filed.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| **Sub-sector KPIs (pack s.10)** | | | | | |
| DC / commercial cooling orders (`dc_cooling_orders`) | yes | A | about Rs 2,000 cr of DC orders in hand by H1 FY27 (B row 2,000, Q2 FY27) | Guidance: FY27 DC order booking "may be Rs. 4,000 cr" (Q2 call p.9); the Q1 call said about Rs 3,000 cr for the year (Q1 p.4), so the target is raised (+1,000, (d)). Progress: 2,000 / 4,000 = 50% in H1 (d). pq: about Rs 1,500 cr of DC inflow in Q1 (Q1 p.4), so Q2 added about Rs 500 cr (d, 2,000 - 1,500; basis of the two statements not confirmed to match). py: not disclosed. Back-ended: another Rs 2,000 cr is needed in H2 | B `dc_cooling_orders` (Q2 FY27); Q2 call p.9, p.10; Q1 call p.4; PL Capital p.2 (30-Oct-2026) |
| Segment growth and margin (`segment_growth_margin`) | yes | A | EMP/CACS revenue +16.3% (Rs 1,935.99 cr); EBIT margin 6.9% | Growth leg: pq +15.1% (Q1: Rs 1,625 cr vs 1,412 cr, Q1 p.5), py +16.3% is this quarter's own; improving, guided "revenue growth should be picking up from Q3 onwards" (Q2 p.3). Margin leg: 6.9% vs py 8.8%, Q1 6.8% vs 7.9% a year earlier (Q1 p.5): worse YoY two quarters running (R by the rule, see `emp_ebit_margin`). Growth G, margin R, net mixed = A | B `segment_growth_margin` (16.3%), `emp_revenue`, `emp_ebit_margin`; deck p.12; Q1 call p.5 |
| Capacity (`capacity_additions`) | yes | n/d | not disclosed | status not_disclosed: no Q2 chiller or heat-exchanger capacity figure in deck or concall. No basis, so no grade | B row empty (searched deck and concall) |
| **Company KPIs (profile)** | | | | | |
| Revenue from operations (`revenue_from_operations`) | no | G | Rs 2,930.95 cr, +21.0% YoY | py 2,422.37 (Q2 FY26); pq not disclosed in deck (screener Q1 FY27 Rs 3,378 cr is the seasonal peak, not a like-for-like pq). Growth rate improved: Q1 +13.3% (Q1 p.5) to Q2 +21.0%. See `h1_revenue` for the full-year guide | B, deck p.10 (30-Oct-2026); pack s.2 |
| H1 revenue (`h1_revenue`) | no | A | Rs 6,308.87 cr, +16.7% (d 6,308.87 / 5,404.62) | py 5,404.62 (H1 FY26). Guidance "revenue growth of 25% for the full year" (Q2 p.6; perimeter in the transcript is unclear, the question was about room AC volume, see Guidance). If 25% is group revenue: FY26 Rs 12,402 cr (workbook) x 1.25 = 15,502 (d); H2 needs 15,502 - 6,309 = 9,194, i.e. +31.4% on H2 FY26 of 6,997 (d). Back-ended | B, deck p.16; workbook (pack s.1) |
| EBITDA excl. other income (`ebitda_excl_oi`) | no | A | Rs 202.58 cr, +10.5% YoY; margin 202.58 / 2,930.95 = 6.9% (d) | py 183.41 (margin 7.6% (d)); H1 377.53 vs 383.41, -1.5%, margin 6.0% vs 7.1% (d). pq not disclosed in deck. Up in value, margin below the year-ago level | B, deck p.10, p.16 |
| Carried-forward order book (`order_book`) | no | A | Rs 7,229.22 cr at 30-Sep-2026 | py Rs 7,120 cr at 30-Sep-2025, +1.5% (d, deck p.10 prints +1.5%); 31-Mar-2026 Rs 6,923 cr, +4.4% (d); pq Rs 7,764 cr at 30-Jun-2026 (Q1 p.5), -6.9% (d, 7,229.22 / 7,764 - 1): billing outran inflow in Q2. No order-book guidance | B `order_book`; Q2 call p.4; Q1 call p.5; deck p.10 |
| EMP/CACS revenue (`emp_revenue`) | no | A | Rs 1,935.99 cr, +16.3% | py 1,664.21; pq Rs 1,625 cr (Q1 p.5). Guidance: "revenue growth should be picking up from Q3" (Q2 p.3, opening remarks; speaker label not in the extract, handed over to Nikhil Sohoni after). Deck: subdued in projects on execution delays. Pick-up not yet tested | B, deck p.12; Q2 call p.3, p.4 |
| EMP/CACS EBIT margin (`emp_ebit_margin`) | no | R | 6.9% (segment result Rs 133.15 cr, -9.5%) | py 8.8%; pq 6.8% (Q1 p.5; Emkay p.1 says 6.9%, about +10 bps QoQ). Q1 was also below its py (6.8% vs 7.9%): worse YoY two quarters running. H1 (d): (111 + 133.15) / (1,625 + 1,935.99) = 6.9% vs py H1 8.4%. Guided band 7% to 7.5% (Q2 p.11); the Q1 call said 6.5% to 7% (Q1 p.3): both shown, not resolved. Management expects an indication in Q4 | B, deck p.12; Q2 call p.11, p.12; Q1 call p.3, p.5; Emkay p.1 |
| Unitary revenue (`unitary_revenue`) | no | G | Rs 897.66 cr, +29.4% | py 693.81; pq Rs 1,689.3 cr (Q1 p.6, +12.8%). Growth accelerated and is above the "as high as 25%" RAC guide | B, deck p.13; Q1 call p.6 |
| Unitary EBIT margin (`unitary_ebit_margin`) | no | R | 2.3% (segment result Rs 20.74 cr, -51.4%) | py 6.2%; pq 2.9% (Q1 p.6; py 5.8%): worse YoY two quarters running and lower than Q1 although the Q1 call expected "marginal" Q2 improvement (pack s.4 Q1 summary). Guidance: at least 6.5% for FY27, "a tough thing" (Q2 p.7). H1 (d): (50 + 20.74) / (1,689.3 + 897.66) = 2.7% vs py H1 5.9%. Analyst asked about "8% plus" needed in H2 (Q2 p.5); Emkay p.1 says >8% in 2H | B, deck p.13; Q2 call p.5, p.7; Q1 call p.6 |
| Professional equipment EBIT margin (`professional_ebit_margin`) | no | A | 23.7% | py 9.6%; pq 15.1% (Q1 p.6). Helped by a warranty-provision write-back after the MedTech sale (deck p.14); segment is 3.3% of revenue (d, 97.30 / 2,930.95). One-off lift | B, deck p.14; Q2 call p.5 |
| Room AC primary growth (`rac_primary_growth`) | no | G | about 42% in Q2 (primary sales) | Guidance: RAC revenue growth "as high as 25%" for FY27 (Q2 p.3); H1 primary about 28% to 29% (Q2 p.2). py, pq not disclosed. Ahead of the full-year guide; management says it held share (Q2 p.2) | B (concall summary, no page); Q2 call p.2, p.3 |
| RAC cumulative price vs cost (`rac_cumulative_price`) | no | A | price about 13% vs cost inflation about 18% (gap about 5%) | Trend: at Q1 only about 5% of a planned 13% was passed through (pack s.4 Q1 summary); now about 13% cumulative. Whether the October hike is inside the 13% differs by source: B note says not in; Emkay p.1 says "including ~5% in Oct-26". Both shown. Guidance: 5% hike from 1-Oct-2026, still short of cost | B (concall Neg); Emkay p.1; PL p.2 |
| Outsourced product mix (`outsourced_product_mix`) | no | n/d | about 15% | Guidance "as high as 30%" has no date; py, pq, pye not disclosed. Nothing yet to meet or miss, so no basis to grade | B (concall Plan); Q2 call p.17 |
| **Balance sheet** | | | | | |
| Net cash (`net_cash`) | no | A | net cash Rs 289.43 cr at 30-Sep-2026 (B -289.43) | py net borrowings Rs 417.06 cr (+706.49 swing (d)); 31-Mar-2026 net cash Rs 89.7 cr (pack s.C, DB FY-end); pq net cash Rs 900 cr at 30-Jun-2026 (Q1 p.5): down Rs 610.57 cr in Q2 (d). Better than year-ago and year-end, lower than Q1 | B `net_cash`, deck p.17; Q2 call p.4; Q1 call p.5 |
| Net debt / equity (`net_debt_equity`) | no | G | -0.08x | py 0.13x (H1 FY26); pq and pye not printed. YoY only; see net cash for the QoQ fall | B, deck p.17 |
| Net worth (`net_worth`) | no | G | Rs 3,486.70 cr | py 3,110.96, +12.1% (d) | B, deck p.17 |
| Capital turns (`capital_turns`) | no | A | 4.0x | py 4.0x: flat | B, deck p.17 |
| **Cash flow** | | | | | |
| Operating cash flow (FY, workbook; no row in B) | no | A (low weight) | no H1 FY27 cash-flow row in the pack | FY26 CFO Rs 154 cr vs FY25 Rs 688 cr, -77.6% (d); FY26 FCF Rs -175 cr vs Rs 316 cr (workbook, pack s.1). FY26 CFO is 29% of FY26 net income Rs 528 cr (d, 154 / 528) | workbook `stock_master.csv`, 02-Dec-2026 |
| **Profit (low weight)** | | | | | |
| Net profit (`net_profit`; `code_net_profit`) | no | A | Rs 123.91 cr, +25.4% (includes Rs 23.02 cr exceptional gain) | py 98.78; ex-gain 123.91 - 23.02 = 100.89, +2.1% (d); PBT before exceptionals Rs 134.28 cr vs 132.16, +1.6%; H1 PBT before exceptionals -12.1% (259.70 vs 295.40). pq (screener) Rs 103 cr | B, deck p.10, p.16 |
| EPS, not annualised (`eps_q2`) | no | A | Rs 6.03 | py Rs 4.80 (deck; screener prints 4.82, deck used, gap small). Includes the one-off gain | B, deck p.10 |

Red marks: 2 (`emp_ebit_margin`, `unitary_ebit_margin`). Amber: DC orders, segment growth and margin, H1 revenue, EBITDA, order book, EMP revenue, professional margin, RAC price pass-through, net cash, capital turns, cash flow, profit, EPS. n/d: capacity, outsourced mix.

### Guidance and earnings quality
- **Guidance changes since Q1 (07-Aug-2026 call vs 30-Oct-2026 call).** Raised: DC order booking for FY27, about Rs 3,000 cr (Q1 p.4: "We expect the order inflow for the full financial year from data center MEP projects to be around Rs.3,000 Crore") to "the order booking may be Rs. 4,000 cr" (Q2 p.9). Kept, tone harder: unitary margin at least 6.5% for FY27 (Q1: "visibility to close the year with an operating margin of over 6.5% for segment II", Q1 p.3; Q2: "We are working towards 6.5% margin for the full year which is a tough thing and lot of work needs to be done", p.7, and "Our immediate task is to get to 6.5%.", p.17). The Q1 remark that 7% to 7.5% would be ideal (Q1 p.4) is not repeated; Q2 p.17 says "no guidance at the moment" on upside. Differences shown, not resolved: EMP/CACS margin band 6.5% to 7% (Q1 p.3) vs "continues to be 7% to 7.5%" (Q2 p.11); DC revenue Rs 4,000 cr horizon FY29 (Q1 p.4: "by FY29") vs "in 3-year time" and "Blue Star FY-30" (Q2 p.9); FY27 DC revenue about Rs 1,350 to 1,400 cr (Q1 p.4, p.9) vs "Rs. 2,000 cr now" (Q2 p.9, basis unclear; the analyst's reading of "Rs. 5,000 cr of order book currently, about Rs. 2,000 cr is DC" and "Rs. 2,000 cr of top line fiscal '27" was answered "Correct." by B. Thiagarajan, Q2 p.10). Order book basis conflict: the Rs 5,000 cr in that question is below the group order book of Rs 7,229 cr, so it is a different perimeter, not stated.
- **Revenue guidance perimeter.** Management: "I have a feeling that the revenue growth of 25% for the full year will be definitely possible because at least 5% should come from the price increase." (Q2 p.6, B. Thiagarajan, in reply to an analyst question on H2 room AC volume). The Plan summary and profile read it as group revenue; PL p.2 reads it as industry growth. Shown, not resolved. Capex: Nikhil Sohoni guided "around Rs. 300 cr, you can say at the max" (Q2 p.15).
- **Misses and cuts, last 4 quarters.** Cuts: none found. One near-term miss: at Q1 the pack's summary says management expected only marginal improvement in Q2; unitary margin fell from 2.9% to 2.3%. Pass-through shortfall: Q1 about 5% of a planned 13% hike passed through; Q2 reached about 13% cumulative against about 18% cost (PL p.2). Earlier quarters: not in the pack.
- **Other income and one-offs.** The deck prints no other-income line. Screener other income is Rs 39 cr (py 10, Q1 30); the deck's PBT before exceptionals (134.28) plus the exceptional gain (23.02) is 157.30, the same as screener PBT of 157 (d), so screener's other income appears to include the Rs 23.02 cr gain: 39 - 23.02 = about 16 (d), versus py 10. Deck figures are used for profit; this reading is mine, not a company statement. MedTech: sold for "total consideration of Rs. 35.6 cr" (Q2 p.5, speaker not identified in the extract); FY26 MedTech revenue Rs 41 cr (Nikhil Sohoni, Q2 p.16) = 0.3% of FY26 revenue (d, 41 / 12,402). Also in H1: Rs 9.17 cr property-sale gain (deck p.16).
- **Depreciation and tax.** Depreciation Rs 68 cr vs py 43, +58% (d; screener, pack s.2). PL's call note: "Higher depreciation and amortisation expenses were driven by capitalised product development and R&D expenditure for international and other businesses, along with lease-related depreciation on new offices and warehouses." (PL p.2). Implied tax: PBT 157 - net profit 124 = 33, 21.0% of PBT vs py 25.0% (d, screener integers, approximate). EBITDA less depreciation 202.58 - 68 = 134.6 vs py 183.41 - 43 = 140.4, -4.1% (d).
- **Profit vs operating cash flow.** No H1 FY27 cash-flow figure in the pack. FY26: CFO Rs 154 cr against net income Rs 528 cr (workbook). Management put a Rs 77 cr provision write-back in the cash-flow statement down to routine warranty and incentive reversals (analyst's figure, Q2 p.14; Nikhil Sohoni's explanation, same page). PL and Emkay both list working-capital and inventory build as a cash risk.
- **Net debt direction.** Net cash Rs 289.43 cr at 30-Sep-2026 (deck p.17), against net borrowings Rs 417.06 cr a year earlier, but down from net cash Rs 900 cr at 30-Jun-2026 (Q1 p.5). The Q2 call explains only the YoY change ("better management of working capital and lower working capital levels", p.4). The Q2 fall of Rs 610.57 cr (d) is not explained in any source in the pack.
- **Receivables / working capital.** Days not in the pack.

### Return since the last rebalance
- ai_dc lens: +13.3% (17-Sep-2026 to 03-Dec-2026); vs benchmark +7.1 pp (benchmark about +6.2% (d, 13.3 - 7.1)); sub-sector -15.2 pp; stock-specific +22.3 pp (check: -15.2 + 22.3 = 7.1). Contribution 0.8 pp (6.00% start weight x 13.3% = 0.8 (d)). Source: pack s.3 (`returns_SCNM_0027.csv`).
- **Stock-specific cause (dated), partial.** News in the pack: 09-Oct-2026 UBS initiated at Buy, shares +2.8%; 30-Oct-2026 weak unitary margin, shares -4.9% and Investec to Sell, TP Rs 1,485; 19-Nov-2026 lower copper prices, shares +5% (pack s.5, s.8). Those three one-day moves net to about +2.9 pp (d, 2.8 - 4.9 + 5.0; moves are not additive exactly). The remaining roughly 19 pp of the +22.3 pp stock-specific part: no cause found. The post-results move was negative, so results do not explain the gain. Price rose from Rs 1,633 (Emkay CMP, 01-Nov-2026) to Rs 1,756 (02-Dec-2026), +7.5% (d).

### The story
1. **Investment hypothesis.** Management (B. Thiagarajan, role not shown in the extract): "Now the data center segment growth is unprecedented." (Q2 p.9). Street: Emkay 01-Nov-2026 Buy, TP Rs 2,000 (previous 1,900); PL Capital 30-Oct-2026 Accumulate, TP Rs 1,783 (previous 1,797 per its own page 1; its Q1 FY27 file shows Accumulate TP 1,653, both shown); UBS 09-Oct-2026 Buy, TP Rs 2,000; Investec 30-Oct-2026 Sell, TP Rs 1,485 (UBS and Investec from news, pack s.5). What has to be true: DC order booking reaches about Rs 4,000 cr in FY27 and converts on 8 to 9 month jobs (Q2 p.11); EMP/CACS billing picks up from Q3 at 7% to 7.5% margin; unitary margin gets back to at least 6.5% for the year, which analysts read as 8% or more in H2.
2. **Catalysts (dated).** Festival season, Diwali to year-end 2026, and pre-summer sales in February and March 2027, which management names as the two windows that will determine the full-year margin (Q2 p.2); Q3 FY27 results by 14-Feb-2027 (regulatory deadline): EMP billing pick-up, unitary margin, DC order update; management's own reading point for segment margin is Q4 (Q2 p.12), results by 30-May-2027 (regulatory deadline); the Rs 2,000 cr of further DC orders guided for H2.
3. **Risks, ranked (number that would show it).** (a) Unitary margin: Q3 print at or below 2.3% (B). (b) Project execution: EMP revenue growth falling below 16.3% in Q3 despite the guide to pick up, billing was "sluggish" on delays (Q2 p.4). (c) DC order pace: Q2 added about Rs 500 cr (d) after about Rs 1,500 cr in Q1, and the group order book fell Rs 534.78 cr QoQ (d, 7,764 - 7,229.22). (d) Cash conversion: net cash fell Rs 610.57 cr QoQ (d); FY26 CFO Rs 154 cr. (e) Demand: management flagged a weak monsoon and rising rates (Q2 p.5 outlook). (f) Technology gap: "The liquid cooling, even for Indian market, as of now, we don't have the technology." (Q2 p.15); no US data-centre participation.
4. **QS vs marks.** QS 5.9 (previous 3.9; as_of 01-Dec-2026): MGS 8 (8), RSS 5 (5), BOS 8 (7), BRS 6 (6), NPS 7 (2), NNS 3 (9). QS was capped at 5.9 (uncapped 6.2) by the NNS cap. They agree that DC momentum is real (MGS 8, BOS 8) and that margins are the risk (RSS 5, BRS 6). They disagree on direction: QS rose 2.0 points overall, driven by news positives (NPS 2 to 7) even as news negatives worsened (NNS 9 to 3), while the marks show two reds on margin and a falling order book. The NNS cap rests on the e-waste item below, which no mark captures.
5. **Bear case the marks miss.** (i) E-waste recycling probe: Indian tax authorities faulted Blue Star for relying on fabricated recycler records, share of wrongly claimed credit about $186,600, company ceased dealings with the vendor (news 30-Sep-2026; QS applies a fraud auto-cap). Not one of the listed governance triggers (auditor, regulator order on accounts, promoter fraud, pledge), so it does not move the rule; shown for the manager. The same news item (pack s.8) puts the wrongly claimed credits at $714,000 across the case, naming Haier and Godrej & Boyce as well. (ii) Earnings are leaning on non-operating items in Q2: net profit ex-gain +2.1% (d), H1 PBT before exceptionals -12.1%. (iii) The DC share of revenue is not measured on one basis (see Data gaps). (iv) Street FY27E EPS growth is small: PL FY27E EPS Rs 28.3 vs FY26 Rs 27.6, +2.8% (PL p.1); workbook FY1 EPS growth 4.7%. Material but in none of the sources: Q2 segment-1 order inflow (deck prints only "Order enquiry remains strong, we expect significant growth in order inflows."), the H1 cash-flow statement, and the reason net cash fell in Q2. **Profile may be stale (MedTech sale, completed 31-Aug-2026):** it does not change the thesis. MedTech was 0.3% of FY26 revenue (d), the Rs 23.02 cr gain is a one-off already stripped above, and the write-back lifts only the 3.3%-of-revenue professional segment. The profile's note that the sale price was not in the documents is now filled: Rs 35.6 cr (Q2 p.5).

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: order-book cover and P/E on 5-year average EPS; cross-check: EV/EBITDA TTM and LTM EPS vs 5-year average EPS. Not used: P/E LTM alone, P/B (profile).
- P/E on 5-year average EPS 87.43x (mean EPS FY22-26 Rs 20.0857); LTM EPS is 1.309x that mean (EPS LTM Rs 26.3, DB freeze 04-Dec-2026); P/E LTM 67.59x; forward P/E 1y 63.8x and 2y 47.1x; P/B 10.52x; dividend yield 0.47% (workbook and screener, 02-Dec-2026 and 09-Dec-2026). P/E LTM and P/B are shown as context only (profile: not used as the lead).
- EV/EBITDA TTM: code value 38.97x uses FY-end net cash Rs 89.7 cr (31-Mar-2026). I use the later company figure: net cash Rs 289.43 cr (deck p.17, 30-Sep-2026): EV 36,102.1 - 289.43 = Rs 35,812.7 cr (d), over TTM EBITDA Rs 924.0 cr (Dec 2025 to Sep 2026, screener) = 38.76x (d). Market cap Rs 36,102.1 cr at 02-Dec-2026.
- Order-book cover (d): Rs 7,229.22 cr over TTM revenue Rs 13,306 cr (2,925 + 4,072 + 3,378 + 2,931, pack s.2) = 0.54x; over H1 FY27 EMP/CACS revenue annualised (1,625 + 1,935.99) x 2 = 7,122 it is 1.02x (d). The order book includes non-DC work and its perimeter versus segment 1 is not stated, so this is a rough read.
- What the numbers ask: at 87x the 5-year average EPS and 63.8x one-year forward, the price needs FY28 EPS growth near 40% (PL FY28E EPS Rs 39.7, +40.2%; workbook FY2 EPS growth 41.8%). The question is whether that comes from a unitary margin back at 6.5% or more and from DC orders converting at the guided 10% to 12% standalone margin, when H1 PBT before exceptionals fell 12.1%.
- Price Rs 1,756.00 (02-Dec-2026); change 1m 7.9%, 3m 17.8%, 6m 11.1%, 1y -0.5%; 13.5% below the 52-week high. Broker TPs against that price (d): PL Rs 1,783 is 1.5% above; Emkay and UBS Rs 2,000 are 13.9% above; Investec Rs 1,485 is 15.4% below.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 36.50% (0.00 pp), MF 21.65% (+0.03 pp), FII 12.29% (-0.46 pp); pledge n/a. Street: 26 recommendations, buy ratio 0.5 (3 months ago 0.5).

### Data gaps
- Investor presentation not on S3 (pack gap `ppt_s3`); filled from the screener.in PDF text (deck revised 30-Oct-2026 for a typo on p.9, a divider slide).
- `capacity_additions`: not_disclosed. `code_pledged_pct`: not_found. Capex per DC MW and DC revenue are not disclosed.
- No py / pq in B for most deck lines ("not disclosed"): Q1 values were taken from the Q1 call and cited above. Order-book date: deck p.10 labels its comparator "30 Sep 2026" while the transcript (Q2 p.4) says 30-Sep-2025; the figure Rs 7,120 cr is the same, the transcript date is used for the year-ago comparator.
- DC revenue basis not settled: "Rs. 2,000 cr now" revenue vs order book of about Rs 2,000 cr (profile flag, left open); also "around Rs.10,000 cr to Rs. 12,500 cr worth of orders may get finalized" (Q2 p.9) reads as a market pool in context, not Blue Star's own booking, but the transcript does not say so (Q2 p.9). DC order target for the future: Rs 4,000 cr booking by FY27 vs "order book possibility of around Rs. 3,000 cr which will grow in 3-year time to Rs. 6,000 cr" (Q2 p.14): not reconciled.
- Segment EBIT for the valuation sum-of-parts is not in the profile; H1 cash flow, Sep-2026 gross debt and working-capital days not in the pack.
- The profile's valuation line "no broker report in the pack" is out of date: two Q2 broker reports are in pack s.6.
- Manager comment 16-Sep-2026 (SCNM_0027) calls the Q1 position "net cash improved to Rs 900 cr"; the Q1 transcript p.5 says the same (net cash Rs 900 cr at 30-Jun-2026). The DB freeze shows cash Rs 900 cr and debt Rs 810 cr at 31-Mar-2026 (net cash Rs 89.7 cr). Different dates, not a conflict.
- Section 5 and 6 numbers from QS, PL and Emkay are third-party; none is used as a KPI mark.

## Lens: ai_dc
**Role:** held (start weight 6.00%). **Sub-sector:** cooling (review group inside_dc).
**Theme fit:** tier **medium** (DC share about 12.9% to 16.1% of revenue (d), basis unclear, so inside the 5% to 20% band). Grades: concall **A**, PPT **D**, broker **A**, news **B**.
- Concall (Q2 FY27, call of 30-Oct-2026; `Main_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c42454500.json`, page 9 of 17; speaker B. Thiagarajan, role not shown in the extract): "We have indicated that we are already close to Rs. 2,000 cr worth of orders we have, and we will do another Rs. 2,000 cr, the order booking may be Rs. 4,000 cr." A: DC order value quantified. Also page 4: "Electromechanical projects during the quarter, the order inflows were mainly from data centers, while the inquiry inflows are good from factories as well." (Q2 FY27 page 4 of 17).
- PPT (Q2 FY27 deck, 30-Oct-2026): D. No data-centre passage in the deck text; page 12 only says "Order enquiry remains strong, we expect significant growth in order inflows." with no DC mention.
- Broker (PL Capital, 30-Oct-2026, `Main_BLUESTARCO_Q2FY27_7fecb3e4ba4b8e99f61a6637.json`, page 2): "Management expects Data centre EMP order booking to reach INR 40bn in FY27, with nearly INR 20bn already secured in H1FY27 and another INR 20bn expected in H2FY27." A. This is the broker's account of management's statement; it agrees with the call (INR 40bn = Rs 4,000 cr).
- News (DB `news_themes` id 109204, 29-Oct-2026): "Blue Star expects revenue growth momentum to continue in the second half, supported by a healthy data-centre project pipeline" B: DC named, no number. A second item (11-Nov-2026) names Blue Star among data-centre cooling suppliers; its market-size figures are the market's, not Blue Star's.
- The tier is the manager's to confirm: reading "DC is the largest named growth driver with dated orders" for the projects segment could support **high**; I use medium because the DC revenue share is below 20% on either basis.
**Rule result:** HOLD because no core KPI is R (dc_cooling_orders A, segment_growth_margin A, capacity_additions n/d), all hard checks pass, the tier is medium with dated DC orders (H1 FY27), the tier has not fallen (setup quarter), and no governance event of the listed kinds (the e-waste tax-credit item is not an auditor, accounts-order, promoter-fraud or pledge event). **Call: HOLD**
If the manager counts only the margin leg of `segment_growth_margin` (R, as for `emp_ebit_margin`), that is one core KPI R and the rule gives HOLD-REVIEW. I read the KPI as growth and margin together, which is mixed.
**Why:** DC orders are quantified and the FY27 target was raised from about Rs 3,000 cr to Rs 4,000 cr, with 50% booked in H1 (d). **Main worry:** margins: two red marks (unitary 2.3% against a 6.5% full-year target, EMP/CACS 6.9% against a 7% to 7.5% band), and Q2 DC bookings slowed to about Rs 500 cr (d) from about Rs 1,500 cr in Q1.
**Next-quarter triggers (1-3, from break_signals; thresholds proposed):**
1. Unitary EBIT margin (`unitary_ebit_margin`, shared: no): Q3 FY27 margin at or below 2.3% (the Q2 print), or the "at least 6.5%" FY27 target cut or withdrawn, in the Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. DC orders (`dc_cooling_orders`, shared: yes): cumulative FY27 DC order booking below Rs 3,000 cr (the Q1-call target) disclosed in the Q3 FY27 results or call by 14-Feb-2027 (regulatory deadline), or no new dated DC order in Q3 -> REVIEW. A second quarter with no dated DC order (FY27 results by 30-May-2027, regulatory deadline) would put the theme-fit EXIT rule in play.
3. EMP/CACS revenue (`emp_revenue`, shared: no; margin sits in shared `segment_growth_margin`): Q3 FY27 revenue growth below 16.3% (Q2) against the guide that growth is to pick up from Q3 (Q2 p.3), or segment EBIT margin below 7% when management gives its Q4 indication, Q3 results by 14-Feb-2027 and FY27 results by 30-May-2027 (both regulatory deadlines) -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) DC orders track the FY27 booking target (`dc_cooling_orders`); (2) EMP/CACS billing picks up from Q3 and margin reaches 7% to 7.5% (`segment_growth_margin`, `emp_ebit_margin`); (3) the order book stops falling (`order_book`, Rs 7,229.22 cr); (4) unitary margin recovers toward 6.5% so group earnings carry the DC build (`unitary_ebit_margin`). Kill criteria: FY27 DC order booking below Rs 3,000 cr, or no dated DC order for two quarters; EMP/CACS FY27 margin below 6.5% (the floor of the Q1-call band) with order book below Rs 6,923 cr (31-Mar-2026); two core KPIs R.

### KRN (`cycles/2026Q4/cards/KRN.md`, `KRN.json`)

Checker verdict: **pass** (0 issues; `checks/KRN.json`).

# KRN Heat Exchanger and Refrigeration Ltd (KRN): ai_dc HOLD

**Thesis (one line):** KRN is held in AI & DC cooling as a heat-exchanger maker whose data-centre cooling revenue (Rs 116 cr in Q2 FY27, about 36% of revenue, (d) 116 / 319.14) is its largest named growth driver, with export and the new Neemrana plant behind it; proposed (first cycle, no earlier thesis).
**Quarter in one line:** The numbers moved, not only the price: revenue Rs 319.14 cr (+109.86% YoY) and data-centre revenue Rs 116 cr (py Rs 18 cr) beat the trend, but EBITDA margin fell to 15.27% (py 19.90%), EBITDA in rupees was flat on Q1 (Rs 48.75 cr vs (d) Rs 49.06 cr) despite revenue +26.5% (d), and the cash-flow and working-capital problem of FY26 is still unresolved in the documents.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All hard checks pass (pack s.1), shown as value vs cut-off: liquidity % of days 96.6102 vs >= 90; Rs 10 lakh as % of average daily traded value 0.204 vs < 20; Rs 10 lakh as % of least-traded day 3.714 vs < 50 (lookback 31-Aug-2026 to 30-Nov-2026; average traded value Rs 49.0103 cr/day); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` row is not_found); MF holding 3.3459% vs >= 2.5; default probability (SDP) 0.1033 vs < 0.2. Fail comment: empty. No dedicated review is needed.
Context, not triggers (pack s.1 "all checks failing, incl. soft"): bottom-quintile flags on quality score (got 0.7325 vs cut-off 0.98185) and momentum score (0.67 vs 0.70165); soft price flags change_1m -0.1536 vs -0.03469, change_3m -0.3643 vs -0.17797, 52-week distance -0.4244 vs -0.3603. Forward estimates (FY1 / FY2 EPS growth, forward P/E, 3y NI CAGR) are blank (nan) in the workbook.
The ai_dc sector file notes KRN was kept at launch despite an intraday liquidity minimum of 2.1% vs 20% (config/sectors/ai_dc.yaml). That column is not in the pack, so it is not re-compared; the three Dec-26 liquidity tests above pass.

### KPI marks (cooling; against the company's own guidance and trend)
Shared? = the pack marks the KPI as shared. Where section B shows "not disclosed" for pq, the Q1 FY27 figure is derived (d) as H1 FY27 less Q2 FY27 from deck p.28 / concall figures; arithmetic shown. Profile section A is the settled record; no conflict from it is reopened.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py (section B) | Source (row period, file, page) |
|---|---|---|---|---|---|
| DC / commercial cooling orders (dc_cooling_orders) | yes | G | H1 FY27 data-centre revenue about Rs 180 cr. Row status is definition_changed: this is DC revenue achieved (verbal), not orders; no order book is disclosed | py Rs 38 cr (H1 FY26, concall p.4). Guidance: none for a figure. pq not disclosed; derived Q1 FY27 about Rs 64 cr (d, 180 - 116), so Q2 Rs 116 cr is about +81% QoQ (d, 116 / 64). Marked on trend (improving YoY and QoQ) with the definition change stated | H1 FY27, transcript_Oct_2026.txt p.4 (30-Oct-2026) |
| Segment growth and margin (segment_growth_margin) | yes | n/d | not disclosed | no row value, no guidance, no py / pq / pye (status not_disclosed; product-wise revenue split to be mailed by management, concall p.10, p.15) | Q2 FY27, row status not_disclosed |
| Capacity additions (capacity_additions) | yes | n/d | not disclosed (no MW / unit figure) | no row value, no py / pq / pye. Management gives only a plan: Bangalore facility named without size or cost (concall p.11) | Q2 FY27, row status not_disclosed |
| Revenue (revenue) | no | G | Rs 319.14 cr (consolidated) | py Rs 152.07 cr (Q2 FY26), +109.86%. pq not disclosed in B; derived Rs 252.31 cr (d, 571.45 - 319.14), QoQ +26.5% (d, 319.14 / 252.31). Guidance FY27 about Rs 1,250 cr or more, earlier about Rs 1,200 cr; H1 Rs 571.45 cr | Q2 FY27, deck p.28; guidance concall p.5 (30-Oct-2026) |
| EBITDA margin (ebitda_margin) | no | A | 15.27% | py 19.90% (Q2 FY26), down 4.63 pp (d). pq not disclosed in B; derived 19.44% (d, (97.81 - 48.75) / (571.45 - 319.14) = 49.06 / 252.31), down 4.17 pp (d). Management: Q3 about flat, Q4 slightly up, plus or minus 1-2 points. Worse YoY in one quarter only (Q1 FY27 derived 19.44% vs Q1 FY26 derived 15.26%, d from deck p.28) and the 17-18% FY27 figure was the analyst's | Q2 FY27, deck p.28; concall p.4, p.6 |
| Net profit (pat; low weight) | no | G | Rs 36.11 cr | py Rs 18.02 cr, +100.38%. pq not disclosed in B; derived Rs 32.90 cr (d, 69.01 - 36.11), QoQ +9.8% (d). Part of the growth is a lower tax rate and higher other income (see earnings quality) | Q2 FY27, deck p.28 |
| Export share (export_share) | no | G | 22.01% of H1 FY27 revenue (Rs 125.8 cr, +192% YoY) | py 16% (H1 FY26, concall p.3); pye 16.57% (FY26). Guidance: export revenue FY27 about Rs 250 cr, raised from Rs 200 cr (H1 is 50.3% of it, d 125.8 / 250); 50% export for fin & tube only by FY28 | H1 FY27, deck p.29; concall p.3, p.4, p.7 |
| Data-centre revenue (data_centre_revenue) | no | G | Rs 116 cr (Q2 FY27); about 36% of revenue (d, 116 / 319.14) | py Rs 18 cr (Q2 FY26, concall p.15), +544% (d, 116 / 18). pq not disclosed; derived about Rs 64 cr (d). No guidance figure; analyst asked whether a similar CAGR is expected, speaker answered "Yes. As of now, yes." (p.16) | Q2 FY27, transcript_Oct_2026.txt p.15 (30-Oct-2026) |
| Capacity utilisation (capacity_utilisation) | no | n/d | no actual disclosed; "around 50%" is the FY27 target | py, pq, pye not disclosed (FY26 utilisation not printed). Guidance is the target itself (FY27 about 50%, FY28 about 80%); there is no actual to mark against it | FY27, transcript_Oct_2026.txt p.7 |
| Operating cash flow (operating_cash_flow) | no | A | FY26 Rs -113.80 cr (annual; no H1 FY27 cash flow in the pack) | py Rs 21.44 cr (FY25); worse YoY for one year only. Guidance: working capital and cash flow positive "by end of this year" (FY27), back-ended and conditional on inventory control, factoring and buyer credit. Marked A (guidance back-ended), not R, because the R rule needs a miss or worse YoY two periods running; this is the weakest line on the card | FY26, deck p.31; guidance concall p.6, p.12 |
| Top customer share (top_customer_share) | no | n/d | Daikin about 20% (verbal, FY27) | no guidance; py, pq, pye not disclosed (searched deck and concall). No basis | FY27, transcript_Oct_2026.txt p.7 |

Red marks: 0. Core KPIs (the three cooling KPIs of config/sectors/ai_dc.yaml): one G, two n/d.

Balance sheet and cash flow context (break signals; deck figures, no mark, not profile KPIs): inventories Rs 272.91 cr at FY26 vs Rs 95.85 cr at FY25 ((d) +185%); trade receivables Rs 174.71 cr vs Rs 92.96 cr ((d) +88%); current borrowings Rs 187.10 cr vs Rs 32.04 cr ((d) about 5.8x); trade payables Rs 158.23 cr vs Rs 55.32 cr; all deck p.32. Revenue grew (d) +39.6% in FY26 (600.06 / 429.85, deck p.31) while inventory grew +185%.

### Guidance and earnings quality
- **Guidance: raised on exports, kept-to-slightly-up on revenue, no margin guide of its own.** Export: "now we are expecting more than INR200 crores, it can be reached around INR250 crores" (Santosh Kumar Yadav, transcript p.4). Revenue: an analyst (Vinit Agarwal) asked about about Rs 1,250 cr or more for FY27 and management replied "I think we can achieve what you said" with a caveat on force majeure or a US trade disruption (p.5). Margin: an analyst (Mohit Chugh) asked about 17-18% for FY27; management said Q3 flat and "maybe quarter 4 will be slightly up" (p.4), then confirmed Q3 similar to Q2 and Q4 1-2 points higher (analyst Deepak Poddar's reading, answered "Yes", p.6). The 17-18% number is the analyst's, not management's.
- **What the revenue guide needs:** FY27 about Rs 1,250 cr less H1 Rs 571.45 cr leaves (d) Rs 678.55 cr for H2, an average (d) Rs 339.28 cr a quarter vs Rs 319.14 cr in Q2, about +6.3% (d). Margin: Q3 flat at 15.27% would sit below the H1 17.12% (deck p.28); a full-year 17-18% needs Q4 well above Q3, which management's "slightly up" does not say.
- **Misses or cuts in the last 4 quarters:** cannot be counted; no earlier-quarter guidance documents are in the pack (setup quarter, no earlier card). Known direction: export guide raised from Rs 200 cr; revenue guide from about Rs 1,200 cr (concall p.5).
- **Why margin fell (management's words, p.4):** freight about 1.8-2%, material cost about 1.8-2%, Daikin price up about 30% with KRN's bottom line fixed, plus business promotion; "almost 3% to 4%" in total. Raw material is (d) 70.5% of Q2 revenue (224.87 / 319.14, deck p.28) vs (d) 68.6% a year ago (104.29 / 152.07). Other expenses (d) 7.3% of revenue vs 4.8% (23.37 / 319.14; 7.26 / 152.07).
- **Quality of profit (deck p.28):** other income Rs 7.49 cr vs Rs 2.39 cr a year ago (deck figure used; screener shows 7 and 2); management says it is mostly "interest what we achieved by FD from QIP money" and that PLI / RIPS incentives are not yet booked (p.6). PBT before other income Rs 38.37 cr vs Rs 24.55 cr, +56.3% (d), against net profit +100.38%. Tax Rs 9.75 cr on PBT Rs 45.86 cr is (d) 21.3% vs (d) 33.1% a year ago (8.92 / 26.94), so a lower tax rate and higher other income account for part of the profit doubling. Depreciation Rs 7.32 cr vs Rs 4.85 cr; finance costs Rs 3.05 cr vs Rs 0.86 cr.
- **Profit vs cash:** FY26 net profit Rs 76.47 cr vs operating cash flow Rs -113.80 cr (deck p.31). No H1 FY27 cash flow or balance sheet is in the deck; an analyst noted "in your presentation, nowhere it is mentioned about the working capital" (Vinit Agarwal, p.6). Management expects improvement by end FY27 (p.6, p.12).
- **Net debt direction:** at 31-Mar-2026, debt Rs 187.31 cr (pack B, DB) and net debt Rs 176.5 cr (pack C, DB basis); the deck shows cash and bank balance Rs 46.44 cr at the same date (p.32), which gives (d) Rs 140.87 cr (187.31 - 46.44). The two cash figures differ and are both shown; the deck figure is the one to prefer if the gap matters. Latest cash Rs 176.92 cr at 30-Sep-2026 (DB freeze, 04-Dec-2026) but debt at 30-Sep-2026 is not in the pack, so net debt at the results date cannot be computed. Share capital is Rs 62.16 cr at FY26 (deck p.32) and the deck shows 6,54,58,486 shares at face value Rs 10 (p.33): (d) 6.216 cr shares at FY26 vs 6.546 cr now, about +5.3% (d), consistent with the QIP management mentions (p.6); date of the count is not stated.
- **Receivables / working capital:** see the balance sheet context above; the FY26 build is large and the H1 FY27 position is unknown.

### Return since the last rebalance
-24.6% (17-Sep-2026 to 03-Dec-2026), -30.7 pp vs the benchmark (pack s.3, returns_SCNM_0027.csv). Split: benchmark contribution -1.5 pp, sub-sector 3.7 pp, stock-specific -34.4 pp. Stock-specific cause: no cause found. Dated facts only, no link claimed: results were out on 29-Oct-2026 / call on 30-Oct-2026 with the margin at 15.27% (py 19.90%); the deck shows price Rs 1,207.50 on 29-Oct-2026 (p.33) and the workbook close is Rs 971.00 on 02-Dec-2026 ((d) -19.6% over that span); workbook changes 1m -15.4%, 3m -36.4%, distance from 52-week high -42.4%. The pack holds no results-day price reaction, no broker action and no news item that explains the fall (the only news item since 17-Sep-2026 is the results release, 29-Oct-2026, +0.1 / -0.0).

### The story
1. **Investment hypothesis.** Management (Komal Yadav, opening, p.2-3): "Data centers, in particular, have become an important part of our business." Santosh Kumar Yadav on the AI-cycle question from an analyst (Mohit Chugh, p.5): "As of now, we don't have any slowdown, particularly in our product." Street: no broker report in the pack; the workbook shows 2 recommendations, buy ratio 0.5 (3 months ago 0.5), no ratings or target prices (pack s.1, 6). What has to be true: data-centre revenue keeps growing from the Rs 116 cr quarter (rolling orders, open "only for 1 or 2 months", p.5, so visibility is short); Neemrana reaches about 50% utilisation in FY27 and about 80% in FY28 (p.7); margin recovers from 15.27% as freight and pass-through lags ease; the inventory and receivables build turns into cash by end FY27.
2. **Catalysts.** Q3 FY27 results (by 14-Feb-2027, regulatory deadline): margin vs the "about flat" guide, DC revenue vs Rs 116 cr. NABL certification for the in-house laboratory in 4-5 weeks from 30-Oct-2026 (p.14, management). Plant approval visit for railway cab air conditioning in about 2 weeks from 30-Oct-2026 (p.8). BIS copper-tube rules from the month after the call (p.9). FY27 results (by 30-May-2027, regulatory deadline): cash flow and working capital promised "by end of this year".
3. **Risks, ranked, with the number that shows each.** (a) Working capital and cash: FY26 operating cash flow Rs -113.80 cr, inventory +185% (d). (b) Margin: Q2 15.27% vs 19.90%; Q3 guided flat. (c) Customer and pass-through dependence: Daikin about 20% of revenue with a fixed bottom line (p.7); raw material 70.5% of revenue (d). (d) Short order visibility: no order book, rolling orders 1-2 months, firm projects 3-4 months (p.5); the DC perimeter is not defined. (e) US trade risk: US is 43.75% of export revenue (deck p.29) and management caveats the revenue guide for a US trade disruption (p.5). (f) Copper-tube supply under BIS: imports of the tube capped at 50% of last year for domestic use (p.13).
4. **QS vs our marks.** QS 9.0 as of 07-Sep-2026, target quarter Q1 FY27, built on 2 of 6 dimensions (news positives NPS 8, news negatives NNS 10; management, risk and broker dimensions NA); no previous QS. It predates the Q2 FY27 results, so it cannot see the margin fall or the DC step-up; it neither confirms nor contradicts the marks. Its news items (capital infusion into the subsidiary, June-quarter results) say nothing on data centres.
5. **Bear case not in the marks.** Growth is bought with capital: inventory, receivables and borrowings all grew faster than revenue in FY26 and the equity base was enlarged by a share issue; Q2 EBITDA in rupees did not grow on Q1 (d, 48.75 vs 49.06) while revenue did; profit growth is helped by tax and other income; the DC share rests on a verbal, undefined figure, with no order book and a large share of one customer group whose price rose while KRN's margin did not (p.4). Not in any source: why the stock fell 34.4 pp more than the benchmark effect; the product-wise revenue split, new-customer revenue and the H1 FY27 balance sheet (management said it would mail the split, p.10, p.15).

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/E on the 5-year average EPS and data-centre order growth; cross-check: EV/EBITDA TTM and LTM EPS vs the 5-year average; not used: P/E LTM alone, P/B. Reason: equipment maker in a DC and HVAC capacity upcycle; part of margin is raw-material pass-through (profile, pack s.C). `dc_order_growth` is not computed: only DC revenue (Q2 Rs 116 cr, H1 about Rs 180 cr) is available, no order book or history.
Numbers (pack s.C, workbook price date 02-Dec-2026): market cap Rs 6,356 cr; P/E LTM 55.25x (LTM EPS Rs 18.1336, DB 04-Dec-2026); P/E on 5-year average EPS 142.79x (mean EPS FY22-26 Rs 6.8); LTM EPS is 2.667x the 5-year average; EV/EBITDA TTM 40.08x (EV Rs 6,532.5 cr = market cap + net debt Rs 176.5 cr at 31-Mar-2026; EBITDA Rs 163.0 cr for Dec 2025 to Sep 2026, screener operating profit); with the deck's FY26 cash the same sum gives about 39.9x (d, (6,356 + 140.87) / 163.0); P/B 11.07x; dividend yield 0.0%. Net debt used is the FY-end figure, before the later cash build; no later dated debt figure exists in the pack.
Questions the numbers raise: the price pays 142.8x the earnings of the last five years' average, so it assumes that the LTM profit (Rs 115.03 cr, 2.667x the average) is a new base rather than a peak, which depends on the DC revenue holding near Rs 116 cr a quarter and margin returning toward the 17-18% range an analyst floated. At 55.3x LTM earnings with the Q3 margin guided flat at about 15%, does the market expect FY28 utilisation of about 80% and the 30% growth management mentioned (p.11, p.8) to arrive? And the 40x EV/EBITDA uses a margin that fell 4.63 pp in a year.
Shareholding (workbook, 20-Nov-2026 vs 31-Aug-2026): promoter 65.69% (0.00 pp), MF 3.35% (+0.22 pp), FII 8.98% (+0.12 pp), pledge none reported. Deck p.33: institutions 16.96% as on 30-Sep-2026. Street: 2 recommendations, buy ratio 0.5 (3m ago 0.5); no Q2 FY27 broker report in S3.

### Data gaps
- Concall and deck are screener.in fills (no S3 concall summary or deck); QS is stale (as_of 07-Sep-2026, target Q1 FY27, only 2 of 6 dimensions); no broker report this quarter.
- `segment_growth_margin` and `capacity_additions`: not disclosed (no basis, n/d). `code_pledged_pct`: not found (blank = none reported).
- `dc_cooling_orders`: definition_changed; H1 DC revenue, not orders; no order book; the DC perimeter (domestic vs export, product mix) is not stated by the company. Q1 FY27 DC revenue is derived from "about" Rs 180 cr less Rs 116 cr, so approximate.
- pq not disclosed in the deck rows: Q1 FY27 revenue, EBITDA margin, PAT and DC revenue derived from H1 less Q2 (the pack's screener P&L Jun 2026 gives revenue 252, net profit 33, rounded; consistent).
- H1 FY27 balance sheet and cash flow not in the deck; net debt at 30-Sep-2026 not computable (debt missing; cash Rs 176.92 cr from DB).
- Cash at 31-Mar-2026 differs between the deck (Rs 46.44 cr, p.32) and the DB-based net debt (implied about Rs 10.8 cr, (d) 187.31 - 176.5); shown, not resolved.
- Revenue split by product, new-customer revenue: not disclosed; management to mail (p.10, p.15). Capex plan and Bangalore facility size: not stated. Revenue potential at 100% utilisation: management declined to size it (p.7).
- Guidance history for the last 4 quarters and any previous card or thesis register: none (setup quarter), so missed-guidance count is not possible.
- No results-day price move in the pack; intraday liquidity (the May-26 override metric) not in the pack. Date of the deck's share count (p.33) not stated. News theme item of 29-Oct-2026 is labelled "Q3 Financial Results" but is the September quarter (Q2 FY27).

## Lens: ai_dc
**Role:** held (start weight 6.09%). **Sub-sector:** cooling (review group inside_dc, universe.csv).
**Theme fit:** tier **high** (DC is the largest named growth driver with dated figures; (d) 116 / 319.14 = 36.4% of Q2 FY27 revenue, (d) 180 / 571.45 = 31.5% of H1 FY27 revenue; base is company revenue, DC perimeter not stated by the company). Evidence grades: concall **A**, PPT **B**, broker **D**, news **D**.
- Concall A: "So data center revenue -- so data center Q2 revenue contributed around -- yes, Q2 is INR116 crores." (Santosh Kumar Yadav, transcript_Oct_2026.txt p.15, Q2 FY27 call 30-Oct-2026); and "So total, if you see in particularly data center in H1, we almost achieved around INR180 crores." (p.4).
- PPT B: "Data centre cooling is becoming an important growth engine for KRN, and customers are planning and placing orders well in advance." (ppt_Oct_2026.txt p.25, Chairman's statement, Q2 and H1 FY27 deck, 30-Oct-2026); no DC number in the deck.
- Broker D: no Q2 FY27 broker report in the pack. News D: the news items in the pack (29-Oct-2026 results release; QS positives on the subsidiary funding) do not mention data centres.
**Rule result:** HOLD because none of the rule lines fired: no core KPI is R (dc_cooling_orders G; segment_growth_margin and capacity_additions n/d), all hard checks pass, tier high with grade A evidence, no governance event in the sources. **Call: HOLD**
**Why:** DC revenue rose from Rs 18 cr to Rs 116 cr YoY in the quarter, so the reason KRN is in this portfolio holds with a number behind it. **Main worry:** growth is absorbing cash (FY26 operating cash flow Rs -113.80 cr, inventory +185% (d)) and Q2 margin fell to 15.27% (py 19.90%) with the fix promised only by end FY27.
**Next-quarter triggers (from break_signals):**
1. EBITDA margin (ebitda_margin, shared no): Q3 FY27 below 13.27% ((d) 15.27 minus 2 points, the low end of management's plus-or-minus 1-2 band) or freight / pass-through lag still cited for Q4; deadline 14-Feb-2027 (regulatory deadline, Q3 FY27) -> REVIEW.
2. Working capital and cash (operating_cash_flow, shared no): FY27 operating cash flow still negative, or inventory above Rs 272.91 cr (FY26) at 31-Mar-2027, against management's "you will see some positive things about working capital for sure" (p.6); date 30-May-2027 (regulatory deadline, FY27 results) -> REVIEW.
3. DC revenue (dc_cooling_orders / data_centre_revenue, shared yes): Q3 FY27 DC revenue below Rs 116 cr (Q2 level), or below 20% of revenue (tier falling from high to medium); date 14-Feb-2027 (regulatory deadline) -> REVIEW. This rests on a shared KPI.
**Thesis:** status **proposed** (first cycle). Drivers: (1) DC revenue growth, kpi data_centre_revenue / dc_cooling_orders (Rs 116 cr in Q2 FY27, py Rs 18 cr); (2) Neemrana ramp to about 50% utilisation in FY27 and about 80% in FY28, kpi capacity_utilisation (target only); (3) export shift, kpi export_share (22.01% H1 FY27; export revenue guide about Rs 250 cr); (4) margin and cash recovery, kpi ebitda_margin and operating_cash_flow. Kill criteria: two core KPIs R; DC revenue lower for two quarters running, or DC below 5% of revenue (tier low); FY27 revenue guide cut below about Rs 1,200 cr; FY27 operating cash flow negative again with inventory still rising; governance event. Proposed new thesis: not needed (thesis not broken).

### NETWEB (`cycles/2026Q4/cards/NETWEB.md`, `NETWEB.json`)

Checker verdict: **pass** (0 issues; `checks/NETWEB.json`).

# Netweb Technologies India Ltd (NETWEB): ai_dc HOLD-REVIEW
HOLD-REVIEW (pack header, status held): fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90).

**Thesis (one line):** India's high-end compute maker (AI systems 58.4% of Q2 FY27 revenue, plus HPC and private cloud) that rides sovereign-AI and GPU-infrastructure demand; proposed (first cycle).
**Quarter in one line:** The numbers moved, not only the price: record Q2 FY27 revenue Rs 13,233 Mn (py 3,037; pq 8,197; deck p.11) at a flat operating EBITDA margin of 14.9% (py 15.0%, pq 14.7%), FY27 Rs 4,000 cr target reaffirmed, while working capital, inventory, borrowings and customer concentration all worsened and net cash fell from Rs 1,244 Mn (Mar-26) to Rs 136 Mn (Sep-26) even after a Rs 12,000 Mn QIP.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | **0** | 1 | 1 | **0** |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; **liquidity: % of days Rs 10 lakh < 25% of the day's traded value 88.1356 vs >= 90 (FAIL, 1.86 pp short, d 90 - 88.1356)**; Rs 10 lakh as % of average daily traded value 0.0168 vs < 20 (pass); as % of the least-traded day 0.045 vs < 50 (pass); liquidity overall 0 vs 1; promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported); MF holding 6.6807% vs >= 2.5; default probability (SDP) 0.036 vs < 0.2. Soft checks (not hard, pack s.1): value_score 0.3724 vs 0.49325 (bottom quintile); net_income_3y_cagr nan.

**Dedicated review (liquidity)**
- Which / how far: liq_perc_days 88.1356 vs >= 90; 1.86 pp short. Lookback 31-Aug-2026 to 30-Nov-2026 (pack s.1).
- New or repeat: repeat. `config/sectors/ai_dc.yaml` coverage note (08-Dec-2026) lists Netweb among the May-26 model hard-check fails; this is the Dec-26 workbook's same check. No earlier card or frozen extract exists, so the May-26 value is not known.
- Temporary or structural: the two size tests pass by a wide margin (average traded value Rs 595.2 cr/day; Rs 10 lakh is 0.0168% of it vs < 20; 0.045% of the least-traded day vs < 50). Only the share-of-days test fails, narrowly. Reads as a marginal fail, possibly temporary after a quarter of heavy price swings (7% one-day fall on 06-Nov-2026, 8% rise on 11-Nov-2026, news); the pack gives no earlier-quarter value to prove it.
- Independent cross-check: not done (DB liquidity_check is not in the pack). Gap.
- Suggested call: HOLD-REVIEW (equals the rule result); the manager decides.

### KPI marks (compute_it; against the company's own guidance and trend)
Shared? = the pack marks the KPI as shared. Where B has no py / pq / pye, the comparator is marked "pack s.4" (previous-quarter summary of the concall) or is a figure the deck prints on the cited page. Mark rule: G = met or beat own guidance, or improving YoY and QoQ; A = mixed or in line; R = missed or cut guidance, or worse YoY two quarters running.
| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye (section B) | Source (row period, file, page) |
|---|---|---|---|---|---|
| AI systems / GPU revenue (ai_gpu_revenue) | yes | G | Rs 7,731 Mn, 58.4% of revenue (d 7,731 / 13,233) | py / pq not disclosed in B. Deck: +1,068.1% YoY (p.5). Q1 FY27 Rs 5,105.70 Mn (pack s.4), so +51.4% QoQ (d 7,731 / 5,105.70 - 1). No guidance | Q2 FY27, ppt_Oct_2026.txt p.5, 24-Oct-2026 |
| Order book (order_book) | yes | G | Rs 26,290 Mn at 30-Sep-2026 | pq 25,069.35 Mn (30-Jun-2026, pack s.4), +1,220.65 Mn (d), +4.9% (d). py not disclosed. Order book + L1: 32,815 Mn (d 26,290 + 6,525) vs 33,549.82 Mn at Jun-26 (d 25,069.35 + 8,480.47) | 30-Sep-2026, deck p.15, 24-Oct-2026 |
| Gross / EBITDA margin (gross_ebitda_margin) | yes | A | 14.9% operating EBITDA margin (no gross margin printed) | py 15.0% (Q2 FY26), pq 14.7% (Q1 FY27), p.11; H1 FY27 15.1%. Management: operating EBITDA margins "of around 14%" (concall Exec file, pack s.4). Flat vs py (-0.1 pp, d), +0.2 pp vs pq (d); mixed | Q2 FY27, deck p.7 / p.11, 24-Oct-2026 |
| Receivables and concentration (receivable_days_concentration) | yes | A | Receivable days 62 (Sep-2026); top 5 customers 76.5% of H1 FY27 revenue | pye 86 days (Mar-26, p.20), 24 days lower (d). py / pq not disclosed. Days improved but top-5 share is 76.5% vs 62.2% FY26: mixed | Sep-2026, deck p.20; H1 FY27, deck p.13 |
| Revenue from operations (revenue_from_operations) | no | G | Rs 13,233 Mn | py 3,037 (Q2 FY26); pq 8,197 (Q1 FY27); p.11. FY27 target Rs 4,000 cr: H1 Rs 21,430 Mn (p.11), so H2 needs Rs 18,570 Mn (d 40,000 - 21,430), below H1 | Q2 FY27, deck p.7 / p.11 |
| Operating EBITDA margin (op_ebitda_margin) | no | A | 14.9% | py 15.0%; pq 14.7% (p.11) | Q2 FY27, deck p.7 / p.11 |
| AI systems revenue (ai_systems_revenue) | no | G | Rs 7,731 Mn | as ai_gpu_revenue above | Q2 FY27, deck p.5 |
| L1 position (l1_position) | no | A | Rs 6,525 Mn | pq 8,480.47 Mn (pack s.4), down 1,955.47 Mn (d), -23.1% (d). py not disclosed | 30-Sep-2026, deck p.15 |
| Pipeline (pipeline) | no | G | Rs 111,518 Mn | pq 104,100 Mn (pack s.4), +7,418 Mn (d), +7.1% (d). Guidance: conversion "roughly 60%", gradual (guidance_pipeline_conversion) | 30-Sep-2026, deck p.15 |
| Top 10 customer share (top10_customer_share) | no | A | 85.2% of H1 FY27 revenue from operations | pye 76.4% (FY26, p.13), up 8.8 pp (d). py (H1 FY26) not disclosed | H1 FY27, deck p.13 |
| Top 5 customer share (top5_customer_share) | no | A | 76.5% | pye 62.2% (FY26, p.13), up 14.3 pp (d) | H1 FY27, deck p.13 |
| Repeat customer revenue (repeat_customer_revenue) | no | A | 94.4% | FY26 75.6% (row note, deck p.13; B cells empty). Higher repeat share is also a concentration signal | H1 FY27, deck p.13 |
| New customers onboarded (new_customers_onboarded) | no | A | 49 in H1 FY27 (profile's settled deck figure) | FY26 131 (pye cell, p.13); FY24 171, FY25 147 (deck p.13). H1 pace 98 a year (d 49 x 2) vs 131, so slower | H1 FY27, deck p.13 |
| ROCE annualised (roce_annualised) | no | G | 38.6% (Sep-2026, company-defined, H1 x 2) | pye 37.5% (Mar-26, p.12), +1.1 pp (d). py / pq not disclosed | Sep-2026, deck p.12 |
| ROE annualised (roe_annualised) | no | A | 31.4% (Sep-2026, company-defined) | pye 32.9% (Mar-26, p.12), -1.5 pp (d); equity base grew with the QIP (net worth Rs 21,041 Mn vs 7,233 Mn, deck p.12) | Sep-2026, deck p.12 |
| PAT (pat) | no | G | Rs 1,367 Mn | py 314 (Q2 FY26); pq 853 (Q1 FY27); p.11. H1 2,220 vs FY26 2,058 | Q2 FY27, deck p.7 / p.11 |
| PAT margin (pat_margin) | no | A | 10.2% on total income | py 10.3%; pq 10.3% (p.11) | Q2 FY27, deck p.7 / p.11 |
| Cash conversion cycle (cash_conversion_cycle) | no | A | 94 days (Sep-2026) | Guidance 90 to 110 days (guidance_working_capital_cycle; within range). pye 84 (Mar-26, p.12), +10 days (d); Mar-25 73 (p.20) | Sep-2026, deck p.12 / p.20 |
| Inventory days (inventory_days) | no | A | 117 days | pye 86 (Mar-26, p.20), +31 days (d). Management calls the build intentional for the order book (concall summary) | Sep-2026, deck p.20 |
| Net cash / debt (net_cash_debt) | no | A | Net cash Rs 136 Mn (bracket = net cash) at 30-Sep-2026 | pye net cash 1,244 Mn (Mar-26, p.12): net cash down 1,108 Mn (d), -89.1% (d), after a Rs 12,000 Mn QIP | Sep-2026, deck p.12 |
| Total borrowings (total_borrowings) | no | A | Rs 3,213 Mn | pye 2,717 (Mar-26, p.12), +496 Mn (d), +18.3% (d) | Sep-2026, deck p.12 |
| Cash flow | no | n/d | No quarterly or H1 cash flow row in B or the pack | No basis for H1. Context: FY26 CFO 171 cr vs net income 206 cr, CFO / NI 83% (d 171 / 206) (pack s.1) | pack s.1 workbook |
| Profit (low weight): net profit (code_net_profit) | no | G | Rs 137 cr (screener standalone; deck PAT Rs 1,367 Mn above) | py 31 (Q2 FY26); pq 85 (Q1 FY27) | quarterly.csv, 09-Dec-2026 |

### Guidance and earnings quality
- **Guidance kept.** The concall summary (OverallSummary, 29-Oct-2026; a summary of the call, not the transcript, no page) says: "Management reaffirmed its FY27 revenue target of INR4,000 crores and said the second half should be judged through order-book visibility rather than simple quarter-to-quarter comparisons" (guidance_fy27_revenue). H1 is Rs 2,143 cr (deck p.11), so H2 needs Rs 1,857 cr (d 4,000 - 2,143), below H1: the target is back-ended only through lumpiness, not in the arithmetic. Growth ambition: "continues to target 30% to 40% CAGR over the next two to three years" (guidance_growth_ambition, Plan file). Working-capital guide kept: "90 to 110 day range" (guidance_working_capital_cycle, Neg file). Vera Rubin commercial sales "by January" (year not stated).
- **Misses in the last 4 quarters:** the pack holds no earlier guidance history and no earlier card; none found, and no basis to count.
- **One-offs and other income (deck p.11, deck over screener):** other income Rs 129 Mn vs 9 (py) and 85 (pq); against PBT of 1,826 Mn that is 7.1% (d 129 / 1,826). Finance cost Rs 238 Mn vs 9 (py) and 115 (pq), so it doubled in a quarter while net cash fell; depreciation 37 vs 34 (py) and 33 (pq). No tax or one-off item flagged in the pack.
- **Profit vs cash:** no H1 cash flow in the pack. Inventory days rose from 86 to 117 and the CCC from 84 to 94, so the profit rise (H1 PAT Rs 2,220 Mn vs FY26 PAT Rs 2,058 Mn, deck p.11) is not yet matched by cash. Equirus (reported in news, 11-Nov-2026) says Netweb needs to "tighten its working capital and FCF generation on a consistent basis".
- **Net debt direction:** net cash Rs 136 Mn at 30-Sep-2026 (deck p.12, the company's later dated figure, used) vs Rs 1,244 Mn at 31-Mar-2026 (deck p.12). The pack's DB figure (net cash Rs 317.9 cr at 31-Mar-2026, section C) is on a different basis and is not used where the deck prints the line. Rs 4,256 Mn of QIP proceeds is unutilised (deck p.21; Rs 7,667 Mn of the Rs 9,705 Mn working-capital allocation used) and borrowings rose 18.3% since Mar-26. Net cash fell by 89.1% (d) in the half in which Rs 12,000 Mn was raised; the QIP money is being absorbed by working capital.
- **Receivables:** 62 days vs 86 at Mar-26 (deck p.20), improved; the concall summary (Pos file) says debtors are healthy with no bad debt or collection stress (speaker not identified).

### Return since the last rebalance
-2.4% (17-Sep-2026 to 03-Dec-2026), vs benchmark -8.6 pp (so the benchmark is about +6.2%, d -2.4 + 8.6). Split (pack s.3): sub-sector -4.0 pp, stock-specific -4.5 pp (parts sum to -8.5 pp, rounding). Contribution -0.17 pp. Cause of the stock-specific part: no single company-specific cause found. News 06-Nov-2026 reports a 7% one-day and 15% seven-day fall, attributed to a global AI / tech sell-off and valuation concerns (P/E 58 to 70x), so it is partly sector-driven; news 11-Nov-2026 reports an 8% rebound. The results (24-Oct-2026) were record, so the price did not follow the numbers. Price 3m change -17.7%, distance from 52-week high -27.3% (pack s.1, 02-Dec-2026).

### The story
1. **Investment hypothesis.** Management, CMD Sanjay Lodha, deck p.5: "Our ability to sustain margins while scaling, reflects strong execution and operational discipline amid rising demand for high-performance computing and AI infrastructure" and the order book and L1 are "providing strong revenue visibility for the coming quarters". Concall summary (Plan file, 29-Oct-2026, not a transcript): management is "aiming to capture potentially more than half of the program's outlay over the five-year rollout" of NSM 2.0. Street: BofA initiated Buy, TP Rs 5,000, projecting a 40% revenue CAGR FY26 to FY29 (news 11-Nov-2026); ICICI Securities Buy TP Rs 5,990 and IIFL Capital Buy TP Rs 5,700, both for Sep 2027 (news 18-Nov-2026); ICICI's Q1 FY27 TP was Rs 5,360 (pack s.6), so it was raised. Workbook: 3 recommendations, buy ratio 1. The street 40% CAGR sits at the top of management's 30% to 40% ambition. What has to be true: AI-system orders keep converting (about 60%), margin stays near 14 to 15%, and inventory turns into billing so that the CCC stays within 90 to 110 days.
2. **Catalysts.** Vera Rubin commercial sales "by January" (year not stated; assume Jan-2027, Plan file); Q3 FY27 results by 14-Feb-2027 (regulatory deadline, no company date in the pack); deployment of the Rs 4,256 Mn unutilised QIP money (deck p.21); NSM 2.0 and the C-DAC India AI GPU empanelment (initial target 10,000 GPUs, no date given); BFSI wins (SBI, IDFC First Bank named as customers, concall summary).
3. **Risks, ranked.** (a) Concentration: top 10 = 85.2%, top 5 = 76.5% of H1 revenue (FY26 76.4% / 62.2%). (b) Working capital and cash: CCC 94 days, inventory 117 days, borrowings Rs 3,213 Mn, net cash Rs 136 Mn; a CCC above 110 breaks guidance. (c) AI-systems dependence 58.4% of Q2 revenue, with GPU supply and the Nvidia cycle outside the company's control. (d) Order-book lumpiness: L1 fell to Rs 6,525 Mn from Rs 8,480.47 Mn. (e) The 1.86 pp shortfall on the liquidity hard check.
4. **QS vs our marks.** QS 8.0 (previous 7.8, as of 01-Dec-2026); MGS 8 (9), RSS 8 (8), NPS 8 (8), NNS 8 (7); BOS and BRS NA (no broker score). Agree on growth and visibility. Disagree on emphasis: the QS RSS rationale reads the inventory build as "operational, not distress-driven", while our marks put CCC, inventory, borrowings, net cash and concentration at A rather than G; QS does not weigh the concentration jump or the fall in net cash.
5. **Bear case and gaps in sources.** The H2 target (Rs 1,857 cr) is below H1, so the stock already prices a record H1 that may be the peak of a lumpy order cycle; one customer group is 76.5% of revenue; net cash fell 89.1% in a half-year with a QIP inside it; the profile mentions no capex plan and no dividend. The promoter holding fell 2.82 pp to 64.16% (see below); the pack gives no cause. Street ahead of management: workbook FY1 revenue growth 106.6% (basis not stated) on FY26 revenue Rs 2,184 cr is about Rs 4,512 cr (d 2,184 x 2.066), above the Rs 4,000 cr guide; if FY1 is FY27, that is a risk. The workbook FY1 EPS growth of 13.0% looks stale next to LTM EPS 63.89 already 76.2% above FY26 EPS 36.25 (d 63.89 / 36.25 - 1); estimate dates are not in the pack. Nothing found in any source on a Vera Rubin timing risk beyond management's statement.

**Profile may be stale (Taiwan subsidiary):** the Board approved a 100% owned Taiwan R&D subsidiary (Plan file). It is R&D only, with no revenue line or size in the pack, so it does not change the thesis; it adds hardware design capacity and some cost.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: pe_on_5y_avg_eps and order_book_cover; cross-check: ev_ebitda_ttm, receivable_days, roce. Profile note: pe_on_5y_avg_eps is very wide for this stock and is a weak anchor; the manager is to confirm it stays primary.
- Pack s.C (02-Dec-2026): mcap Rs 25,132.6 cr; P/E LTM 68.69x; P/E on 5-year average EPS 254.03x (mean EPS FY22-26 16.64); LTM EPS 63.89 = 3.84x the 5-year mean EPS; EV/EBITDA TTM 48.37x (EV Rs 24,814.8 cr; EBITDA TTM Rs 513 cr, Dec-2025 to Sep-2026; DB net cash Rs 317.9 cr at 31-Mar-2026); P/B 34.75x; dividend yield 0.07%. Forward P/E 58.5x (1y) / 47.5x (2y) (pack s.1).
- With the later deck net cash (Rs 136 Mn = Rs 13.6 cr at 30-Sep-2026, deck p.12) instead: EV Rs 25,119.0 cr (d 25,132.6 - 13.6), EV/EBITDA 48.96x (d 25,119.0 / 513.0).
- Order-book cover (computed by hand; code has not): Rs 26,290 Mn is 1.23x H1 revenue (d 26,290 / 21,430) and 0.66x the FY27 target (d 26,290 / 40,000); with L1, 0.82x (d 32,815 / 40,000). Receivable days 62 and ROCE 38.6% (deck p.12 / p.20) are the other cross-checks, not computed by code.
- Questions the numbers raise: at 68.7x LTM earnings, does the price assume the H1 profit level (already above FY26) repeats and grows? Do the order book plus L1 (Rs 32,815 Mn) support H2 revenue of Rs 18,570 Mn, and what happens to the multiple if H2 profit is flat on H1? The guided target implies 83.1% growth over FY26 revenue Rs 2,184 cr (d 4,000 / 2,184 - 1) against the workbook's 106.6% street growth, so the street may sit above the guide.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 64.16% (-2.82 pp), MF 6.68% (+1.21 pp), FII 9.47% (+0.20 pp); pledge not reported. The promoter fall is consistent with QIP dilution, but the pack has no share count to confirm it. Street: 3 recommendations, buy ratio 1.

### Data gaps
- Broker: no Q2 FY27 broker report in S3 (BOS / BRS NA); broker views above come from news.
- Investor deck is not in S3; the screener.in PPT text (ppt_Oct_2026.txt) was used, dated 24-Oct-2026. The H1 revenue shares of HPC vs private cloud (17.4% / 17.7%) and of HPS, data centre servers and software (1.0%, 1.3%, 2.65%) cannot be mapped to labels from the extracted text (profile).
- py not disclosed in B for ai_systems_revenue, order_book, l1_position, pipeline, borrowings, CCC, inventory days, ROCE, ROE, net cash and the customer shares; pq not disclosed for the same. The Q1 FY27 AI revenue, order book, L1 and pipeline comparators come from the concall's previous-quarter summary (pack s.4), not from B. Marks lean on pye (Mar-26) where B has it.
- Cash flow: no H1 FY27 cash flow in the pack; cash_flow is n/d.
- New customers: the concall summary says 449 for H1 and the deck says 49; the profile settled it on the deck figure (deck p.13 also prints 498 for FY24 to H1 FY27).
- Net cash: deck p.12 Rs 136 Mn (net cash) at Sep-26 and Rs 1,244 Mn at Mar-26; the DB's Mar-26 net cash is Rs 317.9 cr and its Sep-26 cash and short-term investments Rs 1,133.69 cr (code_cash_st_investments), against deck free cash Rs 3,464 Mn. The definitions differ (deck net debt includes lease liabilities); deck number used, not reconciled.
- Pledge: not_found (blank = none reported).
- Capex plan and dividend: not disclosed (guidance rows). Physical AI and quantum monetisation: not given.
- Liquidity cross-check (DB liquidity_check) not in the pack. No earlier card, thesis register or decision log exists (setup quarter).

## Lens: ai_dc
**Role:** held (start weight 6.89%). **Sub-sector:** compute_it (review group inside_dc).
**Theme fit:** tier proposed pure_play on the measure "DC/AI share of revenue": AI Systems is 58.4% of Q2 FY27 revenue (d 7,731 / 13,233; deck p.5) and 59.9% of H1 (d 12,836 / 21,430; deck p.10). Caveat for the manager: that share is AI systems, not a DC-labelled figure. The DC-labelled line, data centre servers, is one of the small H1 shares on deck p.10 (1.0%, 1.3% or 2.65%; mapping not recoverable), so at most 2.65% (d), which would be tier low on a strict DC reading; the rule lets a low-tier holding stay only with a dated DC order in the last 2 quarters, and none is named in the pack. Grades: concall B, PPT B, broker D, news C. PPT quote (deck p.5, CMD commentary, Q2 FY27, 24-Oct-2026): "global cloud service providers (CSPs), data centre operators, enterprises, and Neocloud providers are expanding GPU-intensive infrastructure to support the growing computational demands of AI training, inference and other AI-driven applications, with India emerging as an important destination for their expansion plans" (DC operators named as a demand source, no number: B). Concall quote (Plan file, Q2 FY27, 29-Oct-2026, bullet 2, summary file, no page number): "Global cloud providers, CSPs, data center operators, and enterprises are expected to continue expanding GPU-intensive infrastructure for AI training and inference, with India emerging as a key destination for this expansion." (B, same point, no number). Broker: no Q2 report (D). News: "India's expanding AI infrastructure requirements" (11-Nov-2026), AI infrastructure with no DC passage (C). The tier does not rest on C / D evidence only.
**Rule result:** HOLD-REVIEW because "any hard check fails (model workbook; D9, 2026-12-08)": liquidity_check_pass, liq_perc_days 88.1356 vs cut-off 90. No core KPI is R (core KPIs: ai_gpu_revenue G, order_book G, gross_ebitda_margin A, receivable_days_concentration A). **Call: HOLD-REVIEW** (equals the rule).
**Why:** AI-system revenue and order book are growing and guidance is kept, but the hard check fails and the cushion on cash, inventory and concentration is thinner than the headline.
**Main worry:** Customer concentration (top 10 = 85.2%) plus a CCC of 94 days, borrowings up 18.3% and net cash down to Rs 136 Mn from Rs 1,244 Mn, on a stock at 68.7x LTM earnings.
**Next-quarter triggers (from break_signals):**
1. Cash conversion cycle above 110 days (top of the 90 to 110 guide, from 94), `cash_conversion_cycle`, shared no, in the Q3 FY27 deck, by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. Order book (`order_book`, shared yes) below Rs 26,290 Mn at 31-Dec-2026, or the FY27 Rs 4,000 cr revenue target (`guidance_fy27_revenue`) cut or an H2 shortfall flagged; Q3 results by 14-Feb-2027 (regulatory deadline) -> REVIEW.
3. Top 10 customer share (`top10_customer_share`, shared no) above 85.2% for FY27, or FY27 revenue below Rs 4,000 cr; FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
**Thesis:** proposed. Drivers: (1) AI systems revenue and share (ai_gpu_revenue); (2) order book plus L1 converting at about 60% (order_book, pipeline); (3) operating EBITDA margin around 14 to 15% (gross_ebitda_margin); (4) working capital inside 90 to 110 days (cash_conversion_cycle). Kill criteria: FY27 revenue target cut together with an order book below Rs 26,290 Mn; CCC above 110 days for two quarters; operating EBITDA margin below 13% (FY26 margin 13.0%, deck p.11; Q1 range 13% to 14%, pack s.4). No new thesis needed.

