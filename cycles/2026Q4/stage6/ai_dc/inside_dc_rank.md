# AI & DC (SCNM_0027), group inside_dc: ranking, weakest holding, shortlist (Q2FY27, cycle 2026Q4)

Ranking is on fundamentals only (shared-KPI table and peer P&L of `inside_dc_view.md`), following each note's section 5, which is **proposed (not approved)**. Valuation is in its own column as context: it never moves a rank. Valuation source: pack valuation matrix, market cap 2026-12-02. No weights.
Left out: E2E [BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442)] (blocked), TEJASNET [BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2)] (blocked). Every override or HOLD-REVIEW name carries its banner on each line.

## 1. cooling
Rule: (1) DC order book and growth, (2) projects-segment margin, (3) cash conversion, (4) capacity added. Capacity is `not_disclosed` for all three.

| rank | ticker | held? | fundamentals evidence | P/E on 5y avg EPS (main) | EV/EBITDA TTM (cross-check) |
|---|---|---|---|---|---|
| 1 | BLUESTARCO | held | only name with a measured DC order book (about Rs 2,000 cr, FY27 target raised to Rs 4,000 cr); EMP/CACS margin 6.9% (py 8.8%); revenue +21.0%; net cash fell Rs 610.57 cr QoQ (card, d) | 87.43x | 38.97x |
| 2 | KRN | held | DC revenue Rs 116 cr vs Rs 18 cr (verbal, no order book); revenue +109.9%; EBITDA margin -4.3 pp; FY26 operating cash flow Rs -113.80 cr | 142.79x | 40.08x |
| 3 | VOLTAS | candidate (eligible) | DC orders and capacity `not_disclosed`; Segment B net margin 2.5%-3% (not comparable); revenue +15.3%, EBITDA margin +1.8 pp from 1.4% | 86.51x | 66.07x |

Close call at 1 vs 2: KRN leads on DC growth, Blue Star on having a measured order book and a margin figure (rule point 1 asks for the order book). Valuation did not enter.
**Weakest holding: BLUESTARCO** on card marks: two R marks (`emp_ebit_margin`, `unitary_ebit_margin`, both non-shared company KPIs), margin leg R inside `segment_growth_margin`, falling order book (-6.9% QoQ, card (d)). KRN has no R mark. (Not price.)

## 2. compute_it
Rule: (1) order book and growth, (2) AI/DC revenue share on H1 or TTM, (3) margin trend, (4) cash conversion and receivable days.

| rank | ticker | held? | fundamentals evidence | P/E on 5y avg EPS (main) | EV/EBITDA TTM (cross-check) |
|---|---|---|---|---|---|
| 1 | BBOX | held | backlog USD 1,044 mn (about Rs 9,975 cr, +88% YoY, +10.0% QoQ); DC 20% of revenue; EBITDA margin flat 9.0%; revenue +22.1%; cash conversion 34.3%, borrowings +46.4% (card) | 88.45x | 24.69x |
| 2 | NETWEB [HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)] | held (HOLD-REVIEW) | AI systems 58.4% of revenue; order book Rs 2,629 cr (+4.9% QoQ), L1 -23.1%; revenue +335.2%, margin flat 14.9%; top 10 customers 85.2%; net cash -89.1%; CCC 94 days | 254.03x (outlier in the peer range) | 48.37x |
| 3 | LTTS | candidate (eligible) | order book `not_disclosed` (deck: "improving"); AI-led about 9.5% of revenue; EBITDA margin 19.3% (+1.8 pp); revenue +12.1%; DSO 78 | 39.37x | 29.06x |
| 4 | ESDS | candidate (eligible) | AI/GPU, order book `not_disclosed`; EBITDA margin 42.0% (data from Mar-26 only, no YoY); DSO 82; no top-customer share | 3.43x (flagged n/m in the matrix) | n/m |

Rank 1 vs 2 is close: NETWEB [HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)] leads on rule point 2 and growth, BBOX on rule point 1 (larger order book, measured growth) and on net debt. Tie-broken on the rule order.
**Weakest holding: NETWEB [HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)]** on card marks: no R, but more A marks than BBOX (about 14 against about 10, counted from the cards) including concentration (top 5 76.5% vs 62.2%), net cash, borrowings, inventory days; plus the HOLD-REVIEW call. BBOX has no R either. Close; the manager's view on liquidity may change this. (Not price.)

## 3. connectivity
Rule (note, proposed): telcos: (1) Nxtra MW and revenue, (2) EBITDA margin trend, (3) DC capex funding. Equipment makers: (1) order book and growth, (2) optical/DC share, (3) margin, (4) receivables. The two tracks are not directly comparable; the combined order below is a judgement from the shared KPIs and the P&L (order book and growth for equipment, MW and margin for the telco), and the shortlist test uses it.

| rank | ticker | track | fundamentals evidence | main method (note) | cross-check |
|---|---|---|---|---|---|
| 1 | STLTECH [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.] | equipment | order book Rs 35,274 cr (about 3.5x Q2 revenue annualised, d); revenue +144.6%; margin +19.6 pp (three margin definitions, 27.1%-33.5%); DC 33% of H1 revenue (row note) | P/E 5y avg 357.25x | EV/EBITDA 127.54x |
| 2 | HFCL [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.] | equipment | order book Rs 28,911 cr (about 2.8x, d); revenue +143.7%; margin +6.6 pp to 24.8%; DC/enterprise revenue `not_disclosed` | P/E 5y avg 87.54x | EV/EBITDA 46.75x |
| 3 | BHARTIARTL | telco (held) | Nxtra 200-250 MW (no prior, no revenue); EBITDA margin 57.4% (+0.7 pp); revenue +16.7%; net debt ex leases up Rs 6,425 cr QoQ (card) | EV/EBITDA 11.23x (held, outside the range) | P/E 5y avg 84.19x (not used for a holding company) |
| 4 | RAILTEL [⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.] | equipment | order book Rs 12,248 cr (d); margin 15.4%; no P&L in the pack (no growth or YoY); DC/enterprise `not_disclosed` | P/E 5y avg 29.35x | EV/EBITDA 14.71x |
| 5 | TATACOMM | telco | all three shared KPIs `not_disclosed` (no DC figure, no order book, no KPI margin); P&L: revenue +9.6%, margin 21.3% (+2.1 pp) | EV/EBITDA 33.18x | P/E 5y avg 37.16x |

Within tracks: telcos BHARTIARTL > TATACOMM; equipment STLTECH > HFCL [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.] > RAILTEL [⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.]. STLTECH vs HFCL is close (bigger order book and margin gain vs a more stable margin definition). Valuation (STLTECH 127.54x EV/EBITDA) did not enter.
**Weakest holding: BHARTIARTL** (the only holding in connectivity). Card marks: no R; ambers on Nxtra capacity (long-dated guidance), churn, net debt; HOLD.

## 4. Shortlist for wave-2 cards (max 3 per group, 2 per sub-sector)

Funnel defaults: LTTS, ESDS, VOLTAS, HFCL [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.], STLTECH (5, above the cap of 3). Top-half test on my own ranks: cooling 3 ranked, top half = rank <= 2; compute_it 4 ranked, <= 2; connectivity 5 ranked, <= 3.

| ticker | sub-sector | funnel default | own rank | outcome |
|---|---|---|---|---|
| VOLTAS | cooling | yes | 3 of 3 | **dropped**: not in the top half; no other eligible name in cooling to swap in |
| LTTS | compute_it | yes | 3 of 4 | **dropped**: not in the top half (order book and AI share not disclosed or small); the only other eligible name (ESDS) ranks 4, so no swap |
| ESDS | compute_it | yes | 4 of 4 | **dropped**: shared KPIs mostly `not_disclosed`; cannot rank in the top half |
| STLTECH [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.] | connectivity | yes | 1 of 5 | **kept** |
| HFCL [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.] | connectivity | yes | 2 of 5 | **kept** |

Result: **2 names, both connectivity**. Cooling and compute_it have no shortlisted candidate this cycle. RAILTEL [⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.] (rank 4) and TATACOMM (rank 5) are not defaults and fail the top-half test, so they are not swapped in. E2E [BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442)] and TEJASNET [BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2)] are blocked, never shortlisted.
Measured against the weakest holding: BHARTIARTL for both (the only holding in connectivity; the candidates sit in that sub-sector).
Wave-2 cards for HFCL [⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.] and STLTECH must show the override banner.
Note for the manager: the empty shortlists in cooling and compute_it are a result of the proposed top-half rule on thin data (most peer KPIs `not_disclosed`), not a finding that VOLTAS, LTTS or ESDS are weak businesses.

## 5. D-items
None. No label is sector-wide, and only sector-wide labels make D-items. NETWEB [HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)]'s HOLD-REVIEW rests on a failed hard check (liquidity), not a KPI.
