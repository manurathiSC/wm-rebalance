# Sub-sector pack: AI & Data Center Value Chain Theme (SCNM_0027) / review group `build_dc`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: dc_platforms, construction_mep. Holdings in this group: ANANTRAJ, TECHNOE. Universe names: 8.

Benchmark Nifty 500. Returns file for context: `ai_dc_theme/rebalance_2026Q4/data/returns_SCNM_0027.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| construction_mep | 1 | POWERMECH | eligible | 62.1 | True |  |
| construction_mep | 2 | LT | eligible | 50.5 | True |  |
| construction_mep | 3 | KEC | eligible | 36.0 | False |  |
| dc_platforms | 1 | RELIANCE | eligible | 65.4 | True |  |
| dc_platforms | 2 | LODHA | override | 61.0 | True | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| dc_platforms | 3 | ADANIENT | eligible | 41.8 | False |  |

## 2. Sub-sector `dc_platforms`: Data-centre platforms (operators, developers, landlords)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_capacity_mw` (shared): DC capacity: MW operational / under construction / planned; additions vs the stated plan
- `dc_contracted_mw` (shared): Contracted / pre-leased capacity: MW contracted or leased; named hyperscaler or enterprise customers
- `dc_revenue_ebitda` (shared): DC revenue / EBITDA: DC segment revenue and EBITDA where disclosed; rent per MW
- `dc_capex_funding` (shared): Capex and funding: capex per MW; funding (equity, JV, debt)

Nudge questions: Announced MW is not contracted MW. Mark on contracted and commissioned capacity. | For developers (Anant Raj, Lodha), judge DC on its own numbers. The Realty Tracker judges the housing business.

Macro indicators listed: India DC capacity and additions (MW; JLL/CBRE/Colliers reports); hyperscaler India region announcements; state DC policies (land, power tariff)

### Sub-sector note (`config/subsector_notes/ai_dc/dc_platforms.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: dc_platforms (Data-centre platforms: operators, developers, landlords)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed) need the manager. Source for layer scope and KPIs: `config/sectors/ai_dc.yaml` layers.dc_platforms. Theme rules: same file, theme_fit.

Members: ANANTRAJ (held), ADANIENT, RELIANCE, LODHA (override banner below). Leads under review: ESDS (listed in compute_it in the universe), RAILTEL. BHARTIARTL (Nxtra) sits in connectivity.
- LODHA: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. (candidate_status.csv)

## 1. What it is and how it makes money
- Companies that own or build data-centre capacity and rent it out (colocation, cloud). Revenue is rent per MW plus power and services, under multi-year contracts.
- In India most members are holding companies or developers where DC is one arm (Anant Raj, Reliance, Adani, Lodha). Judge the DC arm on its own numbers; the Realty Tracker judges the housing business (ai_dc.yaml nudge).
- Example: Anant Raj's DC and cloud revenue is Rs 115.41 cr, 17.4% of Q2 FY27 revenue (d), with 28 MW IT load live (deck p.8, p.10; profile ANANTRAJ, 28-Oct-26).

## 2. The KPIs that matter
From ai_dc.yaml (dc_platforms.kpis):
1. DC capacity: MW operational / under construction / planned, and additions against the stated plan.
2. Contracted or pre-leased MW, with named customers. Announced MW is not contracted MW.
3. DC revenue and EBITDA, and rent per MW, where disclosed.
4. Capex per MW and how it is funded (equity, JV, debt).
5. Theme-fit tier (theme_fit in the config): pure_play, high, medium, low, on MW or DC revenue share.
Why: price follows MW delivered on time. Dates slip (LEARN_ai_dc_analysis.md section 5.1: Anant Raj 63 MW moved from Dec-26 to end-FY27).

## 3. The cycle
- Drivers: hyperscaler and AI demand for capacity; power and land availability; state policy; funding cost.
- Reading the phase: MW contracted vs MW built vs MW planned; are pre-leasing and commissioning keeping pace with the plan (proposed).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default (`config/business_types.yaml`): rent_owner / contracted_cash_flow (NAV, distribution or EV/EBITDA on contracts). Members are mostly holding companies or developers, so the holding_company overlay applies: sum of the parts, not one group multiple.
- **Main method (proposed):** sum of the parts. Value the DC arm on contracted MW (DCF of contracted rent, or EV per contracted MW against build cost); value the rest with its own yardstick (realty: NAV, see the Realty note). Reason: group P/E mixes unlike businesses (overlay rule).
- **Cross-check (proposed):** implied DC value = market price minus value of the non-DC parts, compared with the DC business's MW and revenue (LEARN_ai_dc_analysis.md section 4).
- **Not used:** group P/E or P/E on 5-year average EPS (holding_company overlay); P/B; EV/EBITDA on group numbers as a DC measure (inventory and non-DC income distort it).
- **Normal range:** current peer range (d), market cap 2-Dec-26, group level, not DC-only: EV/EBITDA TTM 16.22x-28.46x, n=4 (ADANIENT, ANANTRAJ, LODHA, RELIANCE). P/E LTM 22.80x-62.26x, n=4. Source `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Historical range: no history yet. There is no DC-only range yet.
- Profile valuation sections for ANANTRAJ are TO_BE_SET; this note does not set them.

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) contracted plus operational MW, (2) delivery against the stated MW plan, (3) DC revenue and EBITDA where disclosed, (4) funding of the capex plan.
- Valuation (implied DC value) is shown beside the ranking, never as a mark.
- Filters: theme-fit tier (holdings must be medium or better); liquidity and model eligibility from `candidate_status.csv`; overrides shown as banners.

## 6. Red flags and traps
- Announced or planned MW counted as contracted.
- Schedule slips repeated (LEARN section 5.1: Anant Raj, Techno, L&T capacity conflicts across documents).
- Funding the build with debt or equity dilution; capex per MW rising.
- DC revenue mixed with other segments, or "DC" meaning direct current (evidence_grades rule).
- A demerger or listing story (Anant Raj's Ashok Cloud scheme, NOCs awaited, deck p.10) changing what the holder owns.

## 7. Hypothesis template
"[Company]'s DC arm has [x] MW live and [y] MW contracted; the price implies about Rs [z] a share for DC against a broker DCF of Rs [w]. The thesis holds if [target MW] is live by [date] with named tenants. It breaks on another slip, funding stress, or no contracted MW disclosed again." (LEARN_ai_dc_analysis.md section 5.1)

## 8. Macro to watch
- India DC capacity and additions in MW: JLL, CBRE, Colliers India data-centre reports (ai_dc.yaml).
- Hyperscaler India-region announcements (company press releases).
- State DC policies on land and power tariff (state government notifications).

## 9. What changed this quarter
Dec-26 is the setup quarter; this note has no prior version.
- Anant Raj DC revenue Rs 115.41 cr in Q2 FY27; 28 MW live; 63 MW target by end-FY27 (deck p.8, p.10, 28-Oct-26).
- Anant Raj fell 24.7% between 17-Sep and 3-Dec on DC plan delays (LEARN_ai_dc_analysis.md section 1, from returns_SCNM_0027.csv).

### Workbook 1: members (4) and peer table of the shared KPIs (`dc_platforms/peer_table.csv`, 16 rows)

Members: ANANTRAJ (held); ADANIENT (eligible); LODHA (override); RELIANCE (eligible)

**Banners (print each, unchanged, on every line that mentions the name):**

- LODHA: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

**dc_capacity_mw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | Q2 FY27 | 28 | MW | not stated |  | ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af: p.10 | 2026-10-28 | ok | operational IT load 28 MW; 63 MW expected by end FY27 and 357 MW by FY2031-32 (p.10); Year-ago or pr |
| ADANIENT | eligible | Q2 FY27 | 94.6 | MW | not stated |  | ADANIENT/concall/Q2FY27/Pos_ADANIENT_Q2FY27_6aeaa91fbf0 | 2026-11-03 | ok | operational as of Nov 2026; Plan file gives 120-150 MW by end FY27 |
| LODHA | override (banner) | Q2 FY27 | 3.5 | GW | not stated |  | LODHA/ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac: p.29 | 2026-11 | ok | planned: Phase 1 of 3.5 GW out of 5 GW power; no operational MW printed; 1 GW BTS power shell planne |
| RELIANCE | eligible | Q2 FY27 | 44 MW | MW | not stated |  | RELIANCE/concall/Q2FY27/Plan_RELIANCE_Q2FY27_6aea237abf | 2026-11-01 | ok | Concall plan: completing 44 MW of capex in next 4-6 months and planning additional 120 MW, with hype |

**dc_capex_funding**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | Q2 FY27 | 4,500 | Rs cr | not stated |  | ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af: p.29 | 2026-10-28 | ok | approx. direct investment for the 50 MW Andhra Pradesh DC (2 phases); funding split not printed; Val |
| ADANIENT | eligible | Q2 FY27 | 20/80 to 30/70 | equity-debt sp | not stated |  | ADANIENT/concall/Q2FY27/Plan_ADANIENT_Q2FY27_6aeaa91fbf | 2026-11-03 | ok | funding printed as equity-debt structure; no capex per MW printed |
| LODHA | override (banner) | Q2 FY27 | 6 | US$ mn per MW | not stated |  | LODHA/ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac: p.29 | 2026-11 | ok | capex printed as ~US$ 6 mn/MW for turnkey shell; deck p.32 DC balance investment INR 100.0–110.0 bn, |
| RELIANCE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |

**dc_contracted_mw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck (concall not in pack); no contracted or pre-leased MW printed |
| ADANIENT | eligible | Q2 FY27 | 1.2 | GW | not stated |  | ADANIENT/concall/Q2FY27/Pos_ADANIENT_Q2FY27_6aeaa91fbf0 | 2026-11-03 | ok | cumulative contracted, printed in GW as above 1.2 GW; customers not named |
| LODHA | override (banner) | Q2 FY27 | 1+ | GW | not stated |  | LODHA/ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac: p.5 | 2026-11 | ok | AWS, STT and Digital Edge already developing 1+ GW as printed; customers named |
| RELIANCE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |

**dc_revenue_ebitda**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | Q2 FY27 | 115.41 | Rs cr | not stated |  | ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af: p.8 | 2026-10-28 | ok | DC revenue Q2 FY27 (H1 205.41 Rs cr); no DC EBITDA or rent per MW printed; Current value copied as p |
| ADANIENT | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; deck not in pack; Plan says DC financials not yet disclosed |
| LODHA | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no DC segment revenue or EBITDA reported; rent is future guidance (G08, G |
| RELIANCE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |

### Workbook 2: peer quarterly P&L (`dc_platforms/peer_pnl.csv`, 32 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | 631.0 | 642.0 | 647.0 | 631.0 | 662.0 | +4.9% |
| ADANIENT | eligible | 21249.0 | 24820.0 | 32439.0 | 32924.0 | 37216.0 | +75.1% |
| LODHA | override | 3798.0 | 4672.0 | 4714.0 | 4997.0 | 4467.0 | +17.6% |
| RELIANCE | eligible | 254623.0 | 264905.0 | 294059.0 | 309468.0 | 330601.0 | +29.8% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | 26.6 | 26.5 | 25.8 | 29.0 | 29.9 | +3.3 |
| ADANIENT | eligible | 15.6 | 14.7 | 11.5 | 15.2 | 14.8 | -0.8 |
| LODHA | override | 29.2 | 30.3 | 30.0 | 38.5 | 33.3 | +4.1 |
| RELIANCE | eligible | 18.0 | 17.4 | 15.0 | 15.4 | 17.1 | -0.9 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | 138.0 | 144.0 | 149.0 | 149.0 | 156.0 | +13.0% |
| ADANIENT | eligible | 3414.0 | 5727.0 | -167.0 | -1462.0 | 1221.0 | -64.2% |
| LODHA | override | 790.0 | 958.0 | 1008.0 | 1373.0 | 1014.0 | +28.4% |
| RELIANCE | eligible | 22092.0 | 22290.0 | 20589.0 | 23196.0 | 29550.0 | +33.8% |

### Workbook 3: valuation (`dc_platforms/valuation.csv`, 110 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANANTRAJ | held | 16091.9 | 20.26 | 26.8405 | 52.26 | 1.963 | 2.7799 | 0.22 | -1545.7 | 14546.2 | 718.0 | 23.6302 |
| ADANIENT | eligible | 357234.3 | 24.82 | 62.2563 | 69.07 | 0.542 | 4.4143 | 0.05 | 87057.0 | 444291.3 | 17901.0 | 26.0121 |
| LODHA | override | 129120.4 | 28.46 | 29.6835 | 60.11 | 2.022 | 5.5449 | n/m out | 1114.8 | 130235.2 | 4575.5 | 23.6302 |
| RELIANCE | eligible | 1872091.4 | 16.22 | 22.7998 | 27.18 | 1.192 | 2.0708 | n/m out | 96666.0 | 1968757.4 | 121342.0 | 18.6446 |
| **median (all in range)** | | 243177.35 | 22.54 | 28.26 | 56.19 | 1.58 | 3.6 | 0.14 | 44085.9 | 287263.25 | 11238.25 | 23.63 |
| **trimmed min** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=2) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **trimmed max** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=2) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **full min** | | 16091.9 | 16.22 | 22.8 | 27.18 | 0.54 | 2.07 | 0.05 | -1545.7 | 14546.2 | 718.0 | 18.64 |
| **full max** | | 1872091.4 | 28.46 | 62.26 | 69.07 | 2.02 | 5.54 | 0.22 | 96666.0 | 1968757.4 | 121342.0 | 26.01 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/ADANIENT/screener/page.html top ratios / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/ADANIENT/quarterly.csv Operating Profi / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`dc_platforms/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| India DC capacity and additions (MW; JLL/CBRE/Colliers repor |  |  |  |  |  |  | to fetch |
| hyperscaler India region announcements |  |  |  |  |  |  | to fetch |
| state DC policies (land, power tariff) |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`dc_platforms/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers |  | config/subsector_notes/ai_dc/dc_platforms.md secti |  | hyperscaler and AI demand for capacity; power and land availability; state policy; funding cost. |
| Reading the phase |  | config/subsector_notes/ai_dc/dc_platforms.md secti |  | MW contracted vs MW built vs MW planned; are pre-leasing and commissioning keeping pace with the plan (proposed). |
| Current reading |  | config/subsector_notes/ai_dc/dc_platforms.md secti |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 23.5 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 22.3 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 23.7 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 20.7 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`dc_platforms/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/dc_platforms/dc_platforms_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `construction_mep`: DC construction, MEP and structures

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_order_inflow_book` (shared): DC order inflow and book: DC-related orders (MEP, EPC, pre-engineered buildings)
- `own_dc_assets_mw` (shared): Own DC assets (Techno): MW built / operated in the DC platform
- `execution_margin` (shared): Execution and margin: as for Infra EPC

Nudge questions: Techno Electric is both an EPC contractor and a DC developer. Mark the two separately.

Macro indicators listed: DC MW under construction

### Sub-sector note (`config/subsector_notes/infra/epc.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: EPC and construction (diversified, power T&D EPC, buildings)

Portfolio: Infra (SCTR_0005). Sub-sector id: `epc`. Cycle: 2026Q4 (setup quarter). Business type: order_book_contractor. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (16): AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LCCPROJECT, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT. Held in Infra: LT, NCC, TECHNOE. Approved profiles: LT, NCC, TECHNOE.

## 1. What it is and how it makes money
Contractors that win projects, build against an order book and bill by progress. Earnings follow order inflow and execution; cash follows working capital. L&T and Techno Electric also hold other businesses and are partly sum-of-the-parts cases. Source: LEARN_infra_analysis.md 3.8.

## 2. The KPIs that matter, and why
- Order inflow vs FY guide (config; profile ids `order_inflow`, `order_inflow_rs_bn`).
- Order book / revenue and its quality: slow-moving share, one-client share (config; `order_book`, `order_book_rs_bn`).
- Revenue and EBITDA margin vs guidance (config; `ebitda_margin_pct`, `core_ebitda_margin`).
- Working capital: NWC % of revenue, receivables, unbilled, retention (config; `nwc_pct`, `receivable_days`, `retention_money`).
- Net debt trend (config; `net_debt_consol`).

## 3. The cycle
- Drivers and phase reading: Union and state capex, awarding pace, election-year effects, funding availability, commodity costs, payment cycle. Phase read (proposed): healthy when inflow meets guide and NWC is flat; stress when NWC rises two quarters running, the revenue guide is cut, or orders are cancelled. Compare inflow with the sub-sector, not only the company's past (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: Order-book cover (order book / revenue) with P/E (default `order_book_contractor`).
- Cross-check: EV/EBITDA; P/E on 5-year average EPS; working-capital days (default). Sum of the parts for L&T and Techno Electric (LEARN 3.8; proposed).
- What not to use, and why: P/B, because it is asset-light (default). P/E without checking cash conversion (LEARN section 2 reading 4).
- Adjustment from the default: Default kept; cash conversion (CFO vs EBITDA) added beside the multiple (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E (LTM): 5.76x to 98.62x, median 18.80x, n=15 (AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT)
  - EV/EBITDA (TTM): 4.19x to 28.29x, median 13.27x, n=15 (AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT)
  - P/E on 5-year average EPS: 12.80x to 694.64x, median 36.14x, n=16 (AFCONS, AHLUCONT, CEMPRO, DBL, ENGINERSIN, KEC, KPIL, LCCPROJECT, LT, NCC, POWERMECH, SKIPPER, TECHNOE, TRANSRAILL, WAAREERTL, WELENT)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book / revenue and book quality; (2) Execution vs revenue guide; (3) EBITDA margin vs guide; (4) NWC days and CFO vs EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (several names are `blocked`); exclude engineering services (config).

## 6. Red flags and traps
- Retention and unbilled revenue rising faster than revenue.
- One client above 30% of the book.
- State-funded water schemes (JJM).
- Guide cuts: the price may fall less than earnings (LEARN 3.8, KEC).

## 7. Hypothesis template
> [Contractor] has [x] years of book with [y]% slow-moving or funding-dependent; margin [m]% against guide [g]%; NWC [d] days. It holds if inflow meets guide and NWC does not rise. It breaks if NWC rises two quarters running, the revenue guide is cut, or orders are cancelled. (LEARN 3.8 frame)

## 8. Macro to watch
- Union capex YTD vs budget (CGA monthly accounts)
- State capex (CAG state finance accounts)
- Bottom-up order inflow of the sub-sector

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- KEC (not held): working capital 138 to 155 days, revenue guide cut to 8-10% from 12-15% (LEARN 3.8; evidence file).
- Holding comparison table: LEARN 3.8 (L&T, NCC, Techno Electric, Q2 FY27).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Sub-sector note (`config/subsector_notes/ai_dc/construction_mep.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: construction_mep (DC lens)

Base note: config/subsector_notes/infra/epc.md

Status: draft for S1 approval. All other sections are in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.construction_mep.

Members here: TECHNOE (held), LT, POWERMECH, KEC (all map to Infra epc); INTERARCH (over the rank cap, 1102).

## DC lens
**Theme fit and DC share as a KPI**
- KPI: DC order inflow and DC share of the book (MEP, EPC, pre-engineered buildings); for Techno, MW built and operated in its own DC platform (ai_dc.yaml construction_mep.kpis).
- Techno: DC is 3% of the EPC backlog; Chennai Phase 1 is live at 24 MW; cumulative DC capex Rs 658 cr; 250 MW plan by FY32 (LEARN_ai_dc_analysis.md section 5.8; profile TECHNOE, deck p.17-18, 30-Sep-26). DC revenue is not disclosed in the deck. L&T: DC sits inside "Others" with semiconductor design, Rs 0.7 bn in Q2 (LEARN section 5.8).

**DC-specific red flags**
- Techno is two businesses: mark the EPC contractor and the DC platform separately (ai_dc.yaml nudge).
- Platform capex with no DC revenue shown, funded by an EPC business whose cash conversion is weak (Techno FY26 CFO -Rs 590 cr, LEARN section 5.8).
- Source conflicts: Chennai campus 24 MW in the deck vs 36 MW in a broker report (LEARN section 5.8). Use the deck number.
- Dates: Techno's 250 MW moved from "by 2030" to "by FY32"; L&T capacity 32 MW vs 30 MW across documents.

**Valuation adjustment (proposed):** for Techno and L&T, value the DC platform separately (DCF of contracted rent or EV per MW, as in `dc_platforms.md`) and the EPC business with the Infra epc method; do not apply one multiple to both. Peer range (d), market cap 2-Dec-26: P/E LTM 18.62x-32.35x, n=4 (LT, POWERMECH, TECHNOE, KEC); EV/EBITDA TTM 9.11x-16.82x, n=4. Source `valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company]'s DC exposure is [x]% of the book plus [y] MW of its own platform. It holds if DC orders grow as a share of inflow and the platform meets its MW dates. It breaks if the EPC business's cash conversion weakens." (LEARN section 5.8)

**Macro to add:** DC MW under construction (JLL/CBRE/Colliers).

**What changed this quarter:** Dec-26 setup quarter. Techno -0.7% vs layer peers -4.5% between 17-Sep and 3-Dec; no Q2 call and no Q2 broker report found (LEARN sections 5.8, 6).

### Workbook 1: members (4) and peer table of the shared KPIs (`construction_mep/peer_table.csv`, 12 rows)

Members: TECHNOE (held); KEC (eligible); LT (eligible); POWERMECH (eligible)

**dc_order_inflow_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| TECHNOE | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck (concall not in pack); order book mix on p.10 has a Data Centre slice but its value (3 |
| KEC | eligible |  |  |  | not stated |  |  | 2026-11-02 | not_disclosed | searched deck and concall; no data-centre order figure printed |
| LT | eligible | Q2 FY27 |  |  |  |  |  | 2026-10 | not_disclosed | searched deck and concall; no DC order value printed |
| POWERMECH | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no data centre order figure (management only says exploring data centres) |

**execution_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| TECHNOE | held | Q2 FY27 | 16.38% | % | consolidated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | ok | consolidated core EBITDA % as for S04; no separate EPC margin printed; Same consolidated Core EBITDA |
| KEC | eligible | Q2 FY27 | 5.0% | % | consolidated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-02 | ok | Same figure as ebitda_margin; PAT margin 0.5% on same page |
| LT | eligible | Q2 FY27 | 5.7% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.31 | 2026-10 | ok | Infrastructure and Utilities segment EBITDA margin (Q2 FY26 6.2%); Infrastructure and Utilities segm |
| POWERMECH | eligible | Q2 FY27 | 8%-9% | % | not stated |  | POWERMECH/screener/Q2FY27/transcript_Dec_2026.txt: p.17 | 2026-11-13 | ok | Industrial and infrastructure construction EBITDA: management said less than 10%, 8%-9% level (verba |

**own_dc_assets_mw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| TECHNOE | held | Q2 FY27 | 24 | MW | not stated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | ok | Chennai Phase 1 live; also Gurgaon EDC 0.4 MW and Mumbai EDC 0.8 MW live; Noida Phase 0 500 kW opera |
| KEC | eligible |  |  |  | not stated |  |  | 2026-11-02 | not_disclosed | searched deck and concall; no Techno or data-centre MW figure printed |
| LT | eligible | Q2 FY27 | 30 MW | MW | not stated |  | LT/concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acf | 2026-11-02 | ok | concall plan summary: current 30 MW Chennai facility; deck silent; build status unclear; Prior-perio |
| POWERMECH | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall |

### Workbook 2: peer quarterly P&L (`construction_mep/peer_pnl.csv`, 32 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| TECHNOE | held | 843.0 | 872.0 | 1010.0 | 630.0 | 1108.0 | +31.4% |
| KEC | eligible | 6092.0 | 6001.0 | 6390.0 | 5024.0 | 5468.0 | -10.2% |
| LT | eligible | 67984.0 | 71450.0 | 82762.0 | 67942.0 | 78750.0 | +15.8% |
| POWERMECH | eligible | 1238.0 | 1420.0 | 2111.0 | 1624.0 | 1609.0 | +30.0% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| TECHNOE | held | 13.2 | 14.4 | 13.1 | 15.9 | 16.3 | +3.1 |
| KEC | eligible | 7.1 | 7.2 | 7.0 | 5.8 | 5.0 | -2.1 |
| LT | eligible | 12.5 | 12.9 | 12.6 | 12.0 | 11.2 | -1.3 |
| POWERMECH | eligible | 11.8 | 11.3 | 10.7 | 10.3 | 10.9 | -0.9 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| TECHNOE | held | 104.0 | 119.0 | 115.0 | 93.0 | 158.0 | +51.9% |
| KEC | eligible | 161.0 | 127.0 | 193.0 | 73.0 | 30.0 | -81.4% |
| LT | eligible | 4678.0 | 3825.0 | 6133.0 | 4988.0 | 5949.0 | +27.2% |
| POWERMECH | eligible | 78.0 | 100.0 | 153.0 | 89.0 | 88.0 | +12.8% |

### Workbook 3: valuation (`construction_mep/valuation.csv`, 110 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TECHNOE | held | 10409.4 | 15.07 | 21.4404 | 34.97 | 1.743 | 2.5041 | 0.74 | -2288.7 | 8120.7 | 539.0 | 26.0121 |
| KEC | eligible | 7868.9 | 9.11 | 18.6201 | 18.31 | 1.12 | 1.2775 | n/m out | 4588.9 | 12457.8 | 1367.2 | 26.0121 |
| LT | eligible | 577884.8 | 16.82 | 32.3461 | 46.4 | 1.429 | 5.2876 | 0.9 | 37410.8 | 615295.5 | 36572.0 | 26.0121 |
| POWERMECH | eligible | 7729.2 | 10.62 | 19.3149 | 29.31 | 1.517 | 3.0691 | n/m out | -943.5 | 6785.7 | 638.8 | 26.0121 |
| **median (all in range)** | | 9139.15 | 12.84 | 20.38 | 32.14 | 1.47 | 2.79 | 0.82 | 1822.7 | 10289.25 | 1003.0 | 26.01 |
| **trimmed min** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=2) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **trimmed max** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=2) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **full min** | | 7729.2 | 9.11 | 18.62 | 18.31 | 1.12 | 1.28 | 0.74 | -2288.7 | 6785.7 | 539.0 | 26.01 |
| **full max** | | 577884.8 | 16.82 | 32.35 | 46.4 | 1.74 | 5.29 | 0.9 | 37410.8 | 615295.5 | 36572.0 | 26.01 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`construction_mep/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| DC MW under construction |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`construction_mep/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Peer median EBITDA margin, latest quarter | 11.1 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 12.2 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 22.9 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 20.0 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`construction_mep/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/construction_mep/construction_mep_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### ANANTRAJ (`cycles/2026Q4/cards/ANANTRAJ.md`, `ANANTRAJ.json`)

Checker verdict: **pass** (0 issues; `checks/ANANTRAJ.json`).

# Anant Raj Ltd (ANANTRAJ): ai_dc HOLD

Source key: **deck** = `stocks/ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json` (investor presentation, cover letter 28-Oct-2026; results deck for Q2 / H1 FY27, checked on the cover); **pack s.N** = pack section N; **B row** = `kpi_values.csv` row in pack section B; **mgr comment** = DB `company_comment` 15-Sep-2026 (Manu, SCNM_0027; the text restates broker views, so those are broker statements as relayed, not verified here); **news** = pack s.5 / s.8. No Q2FY27 concall and no Q2FY27 broker report exist, so no management quote from a call is possible.

**Thesis (one line):** (proposed, setup quarter) A Delhi-NCR developer whose data-centre and cloud arm (28 MW live, 63 MW targeted by end FY27, to be demerged into Ashok Cloud) is the DC-theme exposure, funded by the cash of the residential business.
**Quarter in one line:** Profit and margin moved up and DC revenue grew (Rs 115.41 cr, deck p.8), but group revenue growth slowed to 4.87% YoY (deck p.8) and operating DC capacity did not change (28 MW, deck p.10); the stock-specific price fall was large (-27.4 pp, pack s.3).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): liquidity % of days 100 vs >= 90; Rs 10 lakh as % of average daily traded value 0.0854 vs < 20; as % of least-traded day 0.3658 vs < 50; MF holding 3.0844% vs >= 2.5; default probability 0.0594 vs < 0.2; promoter pledge and total pledged: n/a (blank = none reported) vs < 39.4469 / < 17.1442. No hard check fails, so no dedicated review. Context only: the workbook fail comment lists soft screens that fail (3m change -0.2393 vs cut-off -0.17797; quality score 0.9776 vs 0.98185; rs1yr 0.656 vs 0.7344; momentum 0.5387 vs 0.70165); these are not hard checks.

### KPI marks (dc_platforms; against the company's own guidance and trend)
Core KPIs are the four sub-sector KPIs (pack s.10, config/sectors/ai_dc.yaml). Marks follow `mark_rule_default`: G = met guidance or improving YoY and QoQ; A = in line or mixed, back-ended; R = missed or worse two quarters running. No peer comparison is made.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py (from section B) | Source (row period, file, page) |
|---|---|---|---|---|---|
| DC capacity (`dc_capacity_mw`) | yes | A | 28 MW operational IT load (Oct 2026) | Guidance 63 MW by end FY27, 357 MW by FY2031-32. py not disclosed, pq not disclosed. Needs 35 MW more in the year: 63 - 28 = 35 (d). Deck says "expansion progressing as scheduled". Mgr comment says about four quarters at 28 MW (not a deck number) | B row dc_capacity_mw, Q2 FY27, deck p.10 (split 21 + 7 MW p.29) |
| Contracted / pre-leased (`dc_contracted_mw`) | yes | n/d | not disclosed | py / pq: none. Searched deck only (no concall) | B row dc_contracted_mw, status not_disclosed |
| DC revenue / EBITDA (`dc_revenue_ebitda`) | yes | G (revenue); EBITDA n/d | Rs 115.41 cr DC revenue Q2 FY27; H1 Rs 205.41 cr | pq: Q1 = 205.41 - 115.41 = 90.00 (d, both deck p.8), so +28.2% QoQ (d). py not in B (deck does not print it); news (25-Sep-2026, speaker not identified) gives Q2 FY26 Rs 35.47 cr. No DC EBITDA or rent per MW printed | B row dc_revenue_ebitda, Q2 FY27, deck p.8; news pack s.8 |
| Capex and funding (`dc_capex_funding`) | yes | A | Rs 4,500 cr approx. direct investment, 50 MW Andhra Pradesh, 2 phases = Rs 90 cr per MW (d, 4,500 / 50) | Funding split not printed; no py / pq. Cash Rs 2,150.39 cr at 30-Sep-2026 (B row code_cash_st_investments). News says expansion to be funded by internal accruals; mgr comment: Rs 3,000 cr capex = Rs 1,000 cr available + Rs 2,000 cr accruals | B row dc_capex_funding, deck p.29 |
| Revenue Q2 (`revenue_q2`) | no | A | Rs 661.53 cr | py 631 (Q2 FY26, p.5); pq 631 (Q1 FY27, code_sales, quarterly.csv); +4.87% YoY (deck p.8). YoY growth slowed: 23, 20, 20, 7, 5 % over the last five quarters (pack s.2). No revenue guidance | B row revenue_q2, deck p.8 |
| EBITDA Q2 (`ebitda_q2`) | no | G | Rs 215.37 cr (includes other income) | py 178 (Q2 FY26, p.5); +21.04% YoY (deck p.8). pq not disclosed. Ex other income: operating profit 198 vs py 168, pq 183 (code_operating_profit) | B row ebitda_q2, deck p.8 |
| EBITDA margin (`ebitda_margin_q2`) | no | G | 31.72% | py 27.76% (p.8); operating margin 30% vs py 27%, pq 29% (code_opm_pct) | B row, deck p.8 |
| PBT Q2 (`pbt_q2`) | no | G | Rs 187.78 cr | deck py not disclosed; code_pbt 188 vs py 164, pq 185 | B rows pbt_q2 (deck p.8), code_pbt |
| PAT Q2 (`pat_q2`) | no | G | Rs 156.49 cr | py 138 (p.5); +13.25% YoY; code_net_profit pq 149 | B row pat_q2, deck p.8 |
| PAT margin (`pat_margin_q2`) | no | G | 23.05% | py 21.56% (p.8); pq not disclosed | B row, deck p.8 |
| DC revenue Q2 (`dc_revenue_q2`) | no | G | Rs 115.41 cr = 17.4% of revenue (d, 115.41 / 661.53) | see `dc_revenue_ebitda` | B row, deck p.8 |
| DC revenue H1 (`dc_revenue_h1`) | no | n/d | Rs 205.41 cr | py and pq not in B (no comparator printed); disclosed, not marked | B row, deck p.8 |
| Revenue H1 (`revenue_h1`) | no | A | Rs 1,293 cr | py 1,223 (H1 FY26, p.6): +5.7% (d, 1,293 / 1,223). Deck p.8 text prints 1,223.20 for H1 with a garbled YoY; chart p.6 agrees with Q1 + Q2 (631 + 662 = 1,293, d), so the chart value is used | B row, deck p.6 |
| EBITDA H1 (`ebitda_h1`) | no | G | Rs 418.11 cr | py 339 (p.6): +23.3% (d, 418.11 / 339). Deck prints +23.49% | B row, deck p.8 |
| PAT H1 (`pat_h1`) | no | G | Rs 305.68 cr | py 264 (p.6): +15.8% (d). Deck prints +15.75% | B row, deck p.8 |
| Operational DC capacity (`operational_dc_capacity`) | no | A | 28 MW | same row as `dc_capacity_mw` | B row, deck p.10 |
| DC capacity target FY27 (`dc_capacity_target_fy27`) | no | A | 63 MW (target) | The guidance itself; marked with `dc_capacity_mw` (back-ended: 35 MW still to add). No py / pq | B row, deck p.10, p.33 |
| ROE (`roe`) | no | A | 9.6% (FY26) | py 10.2% (FY25, p.7), lower | B row, deck p.7 |
| ROCE (`roce`) | no | G | 9.3% (FY26) | py 8.8% (FY25, p.7), higher | B row, deck p.7 |
| Net debt (`net_debt`) | no | G | Rs 50 cr (FY25, last bar in deck) | py Rs 306 cr (FY24, p.7). Stale; later dated figure: net cash Rs 1,546 cr at 31-Mar-2026 (pack s.1) | B row, deck p.7 |
| Dividend (`dividend_pct_fv`) | no | G | 50% of FV (FY26) | py 36.50% (FY25, p.7) | B row, deck p.7 |
| Land bank (`land_bank`) | no | n/d | about 320 acres (Oct 2026) | no comparator printed | B row, deck p.14 |
| Completed area (`completed_area`) | no | n/d | 11.30 msf | no comparator printed | B row, deck p.14 |
| Commercial leasable claim (`commercial_leasable_claim`) | no | n/d | 1.92 msf "fully leased" (deck p.34) | Conflict inside the deck: p.23-24 listed operating leasable areas sum to 0.12 + 0.44 + 0.07 + 0.09 = 0.72 msf (d), and Panchkula is only part leased (profile flag). Both shown, not resolved. No basis: no guidance and py / pq / pye all not disclosed, so n/d | B row, deck p.34 vs p.23-24 |
| Balance sheet | no | G | Net cash Rs 1,546 cr at 31-Mar-2026 (debt 681, cash 2,226); cash Rs 2,150.39 cr at 30-Sep-2026 | Gross debt FY25 482 -> FY26 681 (pack s.1); no Sep-2026 debt in pack | pack s.1; B rows code_total_debt, code_cash_st_investments |
| Cash flow | no | A | FY26 CFO -435 cr, FCF -638 cr | FY25 CFO 97, FCF 20 (workbook, pack s.1); no H1 FY27 cash flow in pack | pack s.1 |
| Profit (low weight) | no | G | Net profit Rs 156 cr, EPS Rs 4.36 | py 138 / 4.02; pq 149 / 4.16 (code_net_profit, code_eps_quarter, quarterly.csv, screener.in, 09-Dec-2026) | B rows code_* |

Red marks: 0. Core KPI marks: one n/d, two A, one G.

### Guidance and earnings quality
- **Guidance:** no revenue or profit guidance in the deck (B row guidance_revenue_and_profit_guidance, not_disclosed). DC guidance **kept**: 63 MW by end FY27 and 357 MW by FY2031-32 (deck p.10: "Expected aggregate IT load capacity by end of FY 2026–27 | 63 MW"). Other dated items: Aashray II (Tirupati) completion June 2027 (p.20); Ashok Tower FY2029 (p.23); another group housing licence "expected to be received in Q3 of the current year" (p.9); Phase V approvals Q4 FY27 (p.9). Misses or cuts in the last four quarters: no prior card or deck in the pack to count; mgr comment says the 28 MW level has not moved for about four quarters while the headline target rose (broker/manager view, not a deck fact).
- **Other income and one-offs:** deck EBITDA includes other income (deck footnote p.5). Other income Rs 17 cr vs py 10, pq 19 (code_other_income); operating profit 198 + other income 17 = 215 (d), matching the deck's 215.37. So about 8% of deck EBITDA is other income (d, 17 / 215). Depreciation Rs 26 cr vs py 11, pq 16 (code_depreciation): up 15 cr YoY (d), consistent with DC assets coming into use (inference, not stated). Interest Rs 1 cr vs py 3. Tax implied 188 - 156 = 32 cr, about 17% of PBT (d) vs 164 - 138 = 26 cr, about 16% (d) a year ago.
- **Quality of the revenue mix:** DC revenue is 115.41 of 661.53, so non-DC revenue is 546.12 cr (d). A year ago, non-DC was about 631 - 35.47 = 595.5 cr (d; DC py from news, speaker not identified, group revenue rounded), so non-DC revenue fell about 8% YoY (d, 546.12 / 595.5 - 1). Q1 FY27 non-DC was 631 - 90.00 = 541 (d). The group's growth rests on the DC arm; the residential and other revenue did not grow YoY on these numbers. (Mixed sources; indicative.)
- **Profit vs cash flow:** FY26 net income Rs 557 cr vs operating cash flow -435 cr (pack s.1); no half-year cash flow in the pack. Developer revenue booked on completion, so a gap is expected; the size of the gap is the point to watch.
- **Net debt direction:** net cash Rs 1,546 cr at 31-Mar-2026 (debt 681 minus cash 2,226); cash Rs 2,150 cr at 30-Sep-2026, down 76 (d, 2,226 - 2,150) over the half; no Sep-2026 debt figure in the pack. Gross debt rose 482 (FY25) to 681 (FY26). The deck's own net debt chart ends at FY25 (Rs 50 cr, p.7); the pack's later dated figure is used.
- **Receivables and working capital:** not in the pack.

### Return since the last rebalance
-24.7% (17-Sep-2026 to 03-Dec-2026); vs benchmark -30.9 pp; portfolio contribution -1.58 pp (pack s.3, returns_SCNM_0027.csv). Split: benchmark +6.2% (d, -24.7 - (-30.9)), sub-sector -3.4 pp, stock-specific -27.4 pp (sum 6.2 - 3.4 - 27.4 = -24.6, rounding). Cause of the stock-specific part: **no cause found** in the pack. The 28-Oct-2026 results were positive on profit (PAT +13.25%) but revenue growth slowed (+4.87%); the workbook shows 1-month change -0.0% and 3-month -23.9% at 02-Dec-2026, so most of the fall came before about 02-Nov-2026, before the post-results window (the pack has no daily price path, so this is not a dated cause). Price 447.15 on 02-Dec-2026, 31.1% below the 52-week high (pack s.1).

### The story
1. **Investment hypothesis.** Management (deck p.10, p.12): 28 MW live, 63 MW by end FY27, 357 MW by FY2031-32; demerger of the DC and cloud business into Ashok Cloud, 1 share for 1 share. No call, so no management quote. Street: Motilal Oswal Buy, TP Rs 710 in two Q1 FY27 reports (pack s.6; report dates not in pack); TP is 58.8% above the 02-Dec-2026 price (d, 710 / 447.15 = 1.588). Nomura cut its target to Rs 650 from Rs 700 on 24-Jun-2026 on cloud ramp delays and slower residential launches (as relayed in mgr comment). No Q2FY27 broker report. What has to be true: 35 MW added by 31-Mar-2027, DC revenue steps up, and the residential business funds the capex without a raise.
2. **Catalysts.** Group housing licence expected in Q3 (to 31-Dec-2026, deck p.9); The Estate One launch ("to be launched soon", RERA received, deck p.9, p.21); Q3 FY27 results by 14-Feb-2027 (regulatory deadline); Phase V approvals Q4 FY27 (deck p.9); Q4 and year-end results by 30-May-2027 (regulatory deadline); demerger NOCs from NSE / BSE (no date given, deck p.10); Aashray II completion June 2027.
3. **Risks, ranked.**
   (a) DC build is behind its own target: 35 MW to add by 31-Mar-2027 (d) from 28 MW; the number that shows it is operational MW at Q3 results. The news says the DC revenue target for FY27 is Rs 650 cr (news 25-Sep-2026, source speaker not identified); H1 DC revenue is 205.41, so H2 would need 650 - 205.41 = 444.59 (d), or about 222 a quarter (d) against Rs 115.41 cr in Q2. The Rs 650 cr figure is not in the deck.
   (b) Funding: AP 50 MW alone is Rs 4,500 cr (deck p.29); the news says the 357 MW plan is about Rs 25,000 cr funded by internal accruals (25-Sep-2026, speaker not identified); FY26 operating cash flow was negative (-435 cr, pack s.1). Motilal flagged FY28E FCF of -Rs 280 cr (as relayed in mgr comment). The number that shows it: cash vs Rs 2,150.39 cr at 30-Sep-2026 and any equity raise.
   (c) Residential slippage: the non-DC revenue fell about 8% YoY (d, above; indicative, mixed sources: py DC figure from news with speaker not identified, group revenue rounded), and launches (The Estate One, group housing 2) have not printed yet.
   (d) Demerger: record date not stated, NOCs awaited (deck p.10, p.12); Motilal flags post-demerger promoter dilution (as relayed in mgr comment). Promoter holding is 57.42% (pack s.1).
   (e) Earnings quality: other income inside EBITDA (about 8%, d) and depreciation up.
4. **QS vs our marks.** QS 9.0 (previous 6.8, as of 01-Dec-2026), but only two of six dimensions score (NPS 8, previous 6; NNS 10, previous 6); MGS, RSS, BOS, BRS are NA (no concall or broker in the quarter). So QS is news-only and reads very positive. Our marks agree on profit, margin and DC revenue; they disagree on the capacity KPI (A: 28 MW unchanged vs a 63 MW target) and on the revenue ex DC, which the news does not show. News NNS 10 says no negative news was found; it does not test the 63 MW timing.
5. **Bear case not in the marks / not in sources.** (i) The marks are green on profit while headline revenue growth is 5% and the non-DC part appears to have shrunk (indicative, mixed sources, see Guidance and earnings quality); (ii) the stock's price moved -27.4 pp stock-specific with no cause in the pack; (iii) the manager comment says the delay history is consistent; (iv) the Q2 FY27 concall is absent, so the 63 MW timing, contracted MW and customers have no management statement at all; (v) DC contracted MW and DC EBITDA are not disclosed, so the profit share of the DC arm cannot be tested from the deck (mgr comment, relaying company statements, gives 35% of EBITDA and 14% of revenue for an earlier quarter; not verified in the pack). **Profile may be stale (demerger):** the scheme is already in the profile (p.10, p.12); it does not change the thesis for this portfolio now, but after it completes the DC exposure sits in Ashok Cloud (1:1 shares), so the theme-fit test and thesis will need to be redone on that entity; record date not stated.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: NAV and pre-sales vs guide; cross-check: P/B and implied DC value. Not used: group P/E and group EV/EBITDA (a developer plus a DC business). NAV, pre-sales vs guide and implied DC value are not computed in the pack (needs share price / share count / DC EBITDA).
- Market cap Rs 16,091.9 cr (02-Dec-2026); net cash Rs 1,545.7 cr at 31-Mar-2026 (the later Rs 2,150.39 cr cash at 30-Sep-2026 has no matching debt, so not used); EV Rs 14,546.2 cr (d, mcap + net debt in pack s.C).
- P/B 2.78 (mcap over FY26 equity, 31-Mar-2026); P/E 26.8 (LTM EPS Rs 16.79, 04-Dec-2026); forward P/E 22.2 (1y), 17.3 (2y); EV/EBITDA TTM 20.26 on EBITDA Rs 718 cr (Dec 2025 to Sep 2026), shown for completeness only (profile says not used); dividend yield 0.22% (screener, 09-Dec-2026). P/E on five-year average EPS 52.26 (profile: not used).
- The question the numbers raise: Motilal's SoTP puts the DC and cloud arm alone at Rs 12,300 cr (Sep-2026, as relayed in mgr comment); the market cap is 16,091.9, so the market leaves 16,091.9 - 12,300 = 3,791.9 cr (d) for the residential business, the 320-acre land bank and Rs 1,546 cr net cash, if that DC value is taken as given. Caution: the DC value is a broker figure from Sep-2026 (price then Rs 606-616) set against the 02-Dec-2026 market cap, and the pack does not compute an implied DC value, so this is only a way to frame the question. Does the price need the 63 MW and a DC revenue of about Rs 650 cr this year to hold?
- Street: 2 recommendations, buy ratio 1 (workbook, 02-Dec-2026). Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 57.42% (0.00 pp), MF 3.08% (+0.05 pp), FII 10.96% (+0.22 pp), pledge n/a.

### Data gaps
- Concall Q2FY27: not posted (pack gap list); management commentary on 63 MW timing, contracted MW and DC margin is missing.
- Broker Q2FY27: none (Motilal Q1 FY27 reports only; their dates are not in the pack).
- `dc_contracted_mw`: not_disclosed. DC EBITDA and rent per MW: not printed. DC py / pq: not printed in the deck (py from news only; pq derived).
- `pbt_q2` deck py / pq not disclosed (code_pbt used for the trend). `revenue_h1`: deck p.8 text is garbled (see marks).
- FY26 and Sep-2026 net debt in the deck: not given; Sep-2026 debt not in pack. Receivables and H1 FY27 cash flow: not in pack.
- Pledge: n/a (none reported).
- Leasable area conflict: deck p.34 (1.92 msf fully leased) vs p.23-24 (0.72 msf, d), not resolved.
- QS: four dimensions NA.

## Lens: ai_dc
**Role:** held (start weight 6.41%). **Sub-sector:** dc_platforms (review group build_dc).
**Theme fit:** tier **medium**: DC revenue 17.4% of Q2 revenue (d, 115.41 / 661.53; deck p.8), in the 5-20% band; passes the "medium or better" test. Grades: concall **D** (not posted for Q2FY27); PPT **A**: quote "Operationalized data centre campuses (combined capacity) | 28 MW | two data Centre campuses operationalized" (deck, Q2FY27, p.10) and "Revenue from Data Center, Infrastructure and Allied services stood at ₹ 115.41 Cr." (deck p.8); broker **D** (none for Q2FY27; Q1FY27 Motilal Buy TP 710 not graded for this quarter); news **A**: "DC revenue ramp from Rs 35.47 crore (Q2FY26) to Rs 90 crore (Q1FY27), ~14% of quarterly operating revenue" (news 25-Sep-2026, pack s.5). The tier rests on A-grade evidence, not C/D only. These are data-centre MW (IT load), not direct current.
**Rule result:** HOLD because no core KPI is R (one n/d, two A, one G), no hard check fails, no governance event, and the tier is medium with A-grade evidence (action_rules ai_dc: "HOLD: none of the above"). **Call: HOLD**
**Why:** DC is a medium-tier share of revenue and growing (Rs 90.00 cr to Rs 115.41 cr QoQ, d), profit marks are green, the 63 MW guidance is kept.
**Main worry:** 28 MW still live with 35 MW to add by 31-Mar-2027 and no concall, contracted MW or funding split to support it.
**Next-quarter triggers (1-3, from break_signals):**
1. Operational DC capacity (`dc_capacity_mw`, shared: yes): if Q3 FY27 results show operational IT load still at 28 MW or no dated delivery plan for the 35 MW, REVIEW. Date: 14-Feb-2027 (regulatory deadline, Q3 FY27) -> REVIEW. Rests on break signal "ramp to 63 MW by end FY27 needs 35 MW more in the same year" (profile break_signals).
2. FY27 DC target (`dc_capacity_target_fy27` / `dc_capacity_mw`, shared: yes): if Q4 FY27 results show operational IT load below 63 MW, or the 63 MW target is cut or deferred, REVIEW; EXIT if the core DC KPI is R for the second quarter running and the target is cut (action rule). Date: 30-May-2027 (regulatory deadline, Q4 / year-end FY27) -> REVIEW (EXIT as stated).
3. Capex funding (`dc_capex_funding`, shared: yes): any of (a) an equity raise (QIP) announced; (b) cash and short-term investments at 31-Dec-2026 below Rs 2,074 cr, i.e. a Q3 fall larger than the H1 fall of Rs 76 cr from Rs 2,226 cr at 31-Mar-2026 to Rs 2,150.39 cr at 30-Sep-2026 (d, 2,226 - 2,150.39 = 75.61; 2,150.39 - 76 = 2,074.39; the cut-off is a proposal for the manager to confirm); (c) the group housing licence not received by 31-Dec-2026 (deck p.9, "expected to be received in Q3 of the current year"). Tested at Q3 FY27 results. Date: 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** proposed. Drivers: (1) DC capacity ramp to 63 MW (`dc_capacity_mw`); (2) DC revenue growth (`dc_revenue_ebitda`: Rs 115.41 cr Q2, Rs 90.00 cr Q1 (d)); (3) funding of capex from the residential cash flow and cash on hand (`dc_capex_funding`; cash Rs 2,150.39 cr); (4) the demerger into Ashok Cloud 1:1 giving a listed DC pure play (deck p.12). Kill criteria: 63 MW target cut or missed together with a second R on the capacity KPI; DC share of revenue falling below 5% (tier low) or no dated DC capacity or order in two quarters; a QIP that dilutes to plug the capex gap (mgr comment); demerger changing the holder's exposure so that the listed entity no longer passes the tier test (to be re-run on Ashok Cloud, record date not stated).

### TECHNOE (`cycles/2026Q4/cards/TECHNOE.md`, `TECHNOE.json`)

Checker verdict: **pass** (0 issues; `checks/TECHNOE.json`).

# Techno Electric & Engineering Company Ltd (TECHNOE): infra HOLD | ai_dc HOLD-REVIEW (rule: EXIT, tier low by order-book share and no dated DC order value in the last 2 quarters)

**Thesis (one line):** A transmission EPC contractor (65% of the Rs 101,000 Mn order book is transmission EPC, PPT p.10) with a net-cash balance sheet, building an own-and-operate data-centre platform (Techno Digital, 24 MW live of 250 MW planned by FY32, PPT p.17) from EPC cash flows (proposed thesis, setup quarter).
**Quarter in one line:** The numbers improved (revenue +31.4% YoY, consolidated core EBITDA margin 16.38% vs 13.2%) but the margin gain sits in SPV-level smart metering, the standalone EPC margin was 13.45% vs 13.77% a year ago, contract assets grew Rs 3,380 Mn (d) in H1, and no concall or broker note was available; the infra lens price return was +0.8% (since 16-Sep-2026).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity % of days Rs 10 lakh < 25% of day's value 100 vs >= 90, Rs 10 lakh as % of average daily value 0.548 vs < 20, as % of least-traded day 2.1759 vs < 50 (lookback 31-Aug to 30-Nov-2026); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` not_found); MF holding 19.7996% vs >= 2.5; default probability (SDP) 0.0666 vs < 0.2. All pass, no dedicated review, no banner (held; no OVERRIDE / BLOCKED / HOLD-REVIEW line in the pack). Soft checks failing, context only (workbook fail comment): rs1yr_score 0.6206 vs cut-off 0.7344, momentum_score 0.6144 vs cut-off 0.70165 (bottom-quintile quant scores).

### KPI marks (infra: epc; ai_dc: construction_mep; against the company's own guidance and trend)
Marks rest on the Q2 FY27 investor deck (screener.in copy, 2026-11) and the screener quarterly table; the concall was not available (SSL error) and there is no broker note. The deck gives no revenue, order-inflow or group margin guidance (`guidance_revenue_order_inflow_margin_group` not_disclosed), so marks use py / pq / pye in section B and the pack's P&L table. Units: Rs Mn from the deck; 1 Rs cr = 10 Rs Mn (d) where converted. EPC and DC are marked separately (sub-sector nudge).

**A. EPC / consolidated (infra core KPIs first)**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (`order_inflow`) | yes | n/d | Rs 15,284 Mn won in Q2 FY27; Rs 3,110 Mn more won after Q2; L1 on ~Rs 11,910 Mn | py not disclosed; pq not disclosed; no guidance. No basis. Context only: H1 inflow 21,950 less Q2 15,284 = 6,666 for Q1 FY27 (d), not a B row | B Q2 FY27, PPT p.6, p.10 |
| Order inflow H1 (`order_inflow_h1`) | no | n/d | Rs 21,950 Mn | py not disclosed (YoY note printed, no H1 FY26 value); pq n/a (half year) | B H1 FY27, PPT p.5 |
| Order book (`order_book`) | yes | n/d | ~Rs 101,000 Mn (~Rs 10,100 cr (d)); order book / TTM revenue = 10,100 / 3,620 = 2.79x (d; TTM sales 872 + 1,010 + 630 + 1,108 = 3,620 cr, pack s.2) | py, pq, pye not disclosed (printed only as at 30-Sep-26); no guidance. No basis. Mix: Power Grid 37%, DVC 8%, Rajasthan Rajya Vidyut Prasaran Nigam 7% (state or central utilities 52% (d)) | B as at 30-Sep-26, PPT p.10 |
| Revenue growth (`revenue_growth`) | yes | G | +31.4% YoY (Rs 11,079 Mn) | py Rs 8,434 Mn (Q2 FY26, p.7); YoY growth in the pack's quarterly table: Q4 FY26 +24%, Q1 FY27 +20%, Q2 FY27 +31% (accelerating); sales Rs 1,108 cr vs pq Rs 630 cr (Q1 FY27) = +75.9% QoQ (d); no revenue guidance | B `revenue_growth`, `revenue` Q2 FY27, PPT p.7; pack s.2 (screener.in, 2026-12-09) |
| Core EBITDA margin, consolidated (`ebitda_margin`, `core_ebitda_margin`) | yes (`ebitda_margin`) / no | G | 16.38% (core EBITDA Rs 1,814 Mn) | py 13.2% (Q2 FY26, p.7) = +3.18 pp (d); pq not printed in deck; screener OPM 16% vs 16% (Q1 FY27, rounded). Management: the gain is "consolidation of margins at SPV level especially smart metering business" (PPT p.7). No consolidated guidance | B Q2 FY27, PPT p.7 |
| Core EBITDA margin, standalone (`core_ebitda_margin_standalone`) | no | A | 13.45% | Guidance: "within the 13–14% guided band" (PPT p.9), met. py 13.77% (Q2 FY26) = -0.32 pp (d); H1 FY27 13.61% vs 14.38% = -0.77 pp (d) (PPT p.9). In the band but lower YoY: mixed | B Q2 FY27, `guidance_core_ebitda_margin_standalone`, PPT p.9 |
| Working capital (`nwc_pct_revenue`) | yes | n/d | not disclosed | status not_disclosed; no NWC % or receivable days printed (searched deck, balance sheet p.8). See Balance sheet rows below | B row empty, PPT p.8 |
| Net debt (`net_debt`) | yes | G | "debt free" (company statement; no net debt figure printed). Cash 2,657 + current investments 20,580 = 23,237 Mn at 30-Sep-26 (d) | py, pq, pye not disclosed in B. Trend from deck: 1,303 + 22,007 = 23,310 Mn at 31-Mar-26 (d), so -73 Mn (d), flat; non-current financial liabilities 9 vs 11 Mn; DB total debt Rs 72.493 cr at 31-Mar-26 | B Q2 FY27, PPT p.8, p.12; `code_total_debt`, DB freeze 04-Dec-2026 |

**B. Smart metering (EPC-linked annuity) and customer**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye | Source |
|---|---|---|---|---|---|
| AMI installation (`ami_install_pct`) | no | A | 85% portfolio-wide at 30-Oct-26 | Guidance kept: "with schedule 100% completion by end of FY27" (p.6); pye 70% (FY26 close, p.15). 15 pp done since year-end, 15 pp left (d): guidance kept but back-ended (J&K AMI 2 due Q3 FY27, Jharkhand and Tripura due Q4 FY27) | B as at 30-Oct-26, `guidance_ami_portfolio_completion`, PPT p.6, p.15 |
| Customer concentration (`customer_concentration`) | no | n/d | Power Grid 37% of order book | py, pq, pye not disclosed; no guidance. Adani Energy Solutions 12%, Resonia 8%, DVC 8%, Rajasthan Rajya Vidyut Prasaran Nigam 7%, others 28% | B as at 30-Sep-26, PPT p.10 |

**C. Data centres (ai_dc lens KPIs; marked apart from EPC)**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py | Source |
|---|---|---|---|---|---|
| DC order inflow and book (`dc_order_inflow_book`) | yes | n/d | not disclosed. Data Centre slice of the order book printed as 3% (settled in the profile, PPT p.10); no value, no inflow | status not_disclosed; no py / pq / guidance | B row empty, PPT p.10 |
| Own DC assets, MW (`own_dc_assets_mw`; same figure as `dc_operational_mw`) | yes / no | A | 24 MW IT load live (Chennai Phase 1); also Gurgaon 0.4 MW and Mumbai 0.8 MW edge sites live; Noida Phase 0 500 kW live | py, pq, pye not disclosed. Guidance, none yet due: Noida Phase 1 (5 MW) "by end of FY27", Andhra Pradesh "H1 FY28", Kolkata "FY29", 250 MW planned by FY32. Live 24 / 250 = 9.6% of plan (d). Dated milestones not yet due, so no miss | B as at 30-Sep-26, PPT p.16, p.17 |
| Cumulative DC capex (`dc_capex_cum`) | no | n/d | ~Rs 658 Cr cumulative (Chennai ~Rs 565 Cr) | py, pq not disclosed; no capex plan or funding guidance (`guidance_capex_plan_and_funding_for_dc_and_tbcb` not_disclosed). Rs 93 Cr outside Chennai (d, 658 - 565) | B cumulative to 30-Sep-26, PPT p.18 |
| DC revenue (`dc_revenue`) | no | n/d | not disclosed | status not_disclosed (deck searched; concall not read) | B row empty |
| Execution and margin (`execution_margin`) | yes | G | 16.38% (consolidated core EBITDA; no separate EPC margin printed) | same row and comparators as `ebitda_margin`: py 13.2% (Q2 FY26); read with the standalone 13.45% (A) above | B Q2 FY27, PPT p.7 |

**D. Balance sheet, cash flow, profit (low weight)**

| Line | shared? | Mark | This quarter | Comparison | Source |
|---|---|---|---|---|---|
| Contract assets (other current assets) | no | A | Rs 20,428 Mn at 30-Sep-26 | pye Rs 17,048 Mn (31-Mar-26): +3,380 Mn (d) = +19.8% (d), equal to 19.4% (d) of H1 revenue 17,382 Mn. Management: "work executed, including margins, that will be realised as billing milestones are reached" (PPT p.8). Trade receivables 11,476 vs 12,171 Mn (-695 Mn (d)); trade payables 11,946 vs 11,894 Mn | PPT p.8 (profile break signal 1) |
| Cash flow | no | n/d | H1 FY27 operating cash flow not in pack | FY26 CFO -590 cr, FY25 +453 cr (workbook, pack s.1); no H1 FY27 figure | pack s.1 |
| Profit, PAT continued ops (`pat`) | no | G (low weight) | Rs 1,585 Mn (consolidated) | py Rs 1,040 Mn (Q2 FY26, p.7) = +52.4%; screener pq Rs 93 cr (Q1 FY27) vs Q2 Rs 158 cr (+69.9% (d)); but H1 Rs 2,518 Mn is only +17.2% (p.7), so Q1 FY27 = 2,518 - 1,585 = Rs 933 Mn (d) vs Rs 1,109 Mn (d, 2,149 - 1,040) a year ago (-15.9% (d)) | B Q2 FY27, PPT p.7; `code_net_profit` |

### Guidance and earnings quality
- **Guidance:** kept, with no group-level guide. Standalone margin: "within the 13–14% guided band" (PPT p.9). AMI: "with schedule 100% completion by end of FY27" (PPT p.6). Milestones: Noida Phase 1 by end FY27, Andhra Pradesh live by H1 FY28, Kolkata by FY29, Dhule (DPTL) closure expected Mar-27 (PPT p.14, p.17). No revenue, order-inflow, margin or capex-and-funding guidance printed (B guidance rows not_disclosed). Misses or cuts in the last 4 quarters: cannot be counted (no concall, no previous card, no guidance history in pack).
- **One-offs, other income, depreciation, tax:** other income Rs 285 Mn vs Rs 375 Mn a year ago (PPT p.7), 14.4% of PBT 1,979 Mn (d) vs 26.9% (d, 375 / 1,396); company says "Lower as capital being deployed in TBCB assets". Depreciation Rs 63 Mn vs Rs 24 Mn (PPT p.7). PBT 1,979 = 1,814 + 285 - 63 - 57 (d, ties to PPT p.7). Consolidated tax 395 on PBT 1,979 = 20.0% (d) vs 356 on 1,396 = 25.5% (d), a lower rate helped the PAT growth; company: "no deferred tax adjustments during the period" (PPT p.7). Standalone effective tax 23.2% vs 14.4% a year ago (PPT p.9), so standalone PAT was only +10.3% against PBT +22.7%. The conflict between deck and screener on other income is small and dropped (deck figure used).
- **Margin quality:** the 2.93 pp gap (d, 16.38 - 13.45) between consolidated and standalone is attributed by management to SPV smart-metering margins on higher execution (PPT p.7). It is real profit, but it is not EPC margin.
- **Profit vs cash flow:** H1 FY27 operating cash flow is not in the pack. FY26 CFO was -590 cr against net income 449 cr (workbook, pack s.1), and contract assets rose Rs 3,380 Mn in H1 FY27 (d): profit is running ahead of billing.
- **Net debt direction:** "currently debt free" (PPT p.12); cash plus current investments flat at 23,237 Mn vs 23,310 Mn (d) after QIP funds were deployed ("Decline in investments is primarily due to deployment of QIP funds", PPT p.8).
- **Working capital:** NWC % not printed. Receivables fell and contract assets rose (above).

### Return since the last rebalance
- **infra lens:** +0.8% (16-Sep-2026 to 03-Dec-2026); vs benchmark -5.9 pp; split: sub-sector -9.4 pp, stock-specific +3.6 pp (pack s.3, returns_SCTR_0005.csv).
- **ai_dc lens:** -0.7% (17-Sep-2026 to 03-Dec-2026); vs benchmark -6.8 pp; split: sub-sector -10.6 pp, stock-specific +3.8 pp (pack s.3, returns_SCNM_0027.csv).
- **Dated cause of the stock-specific part:** the Q2 FY27 results were announced on 12-Nov-2026 (news, pack s.8: net profit INR 1,584.1 million, revenue INR 11,078.7 million; workbook last results 2026-11-12) and fall inside the window; the 1-month price change to 02-Dec-2026 is +7.9%. The pack has no price move for the results day, so this is a candidate cause, not a confirmed one.

### The story
1. **Investment hypothesis.** Management (PPT p.1): "Building India's transmission and digital infrastructure, backed by proven engineering capabilities, disciplined execution and a debt-free balance sheet". Street: no broker report this quarter (pack s.6); workbook shows 2 recommendations, buy ratio 1 (3 months ago 1). What has to be true: the Rs 101,000 Mn order book converts at roughly the standalone 13-14% band; contract assets turn into billing; AMI reaches 100% on schedule; the DC build (Rs 658 Cr spent) turns into contracted rent, which the deck does not yet show.
2. **Catalysts (dated or sequenced).** Q3 FY27 results by 14-Feb-2027 (regulatory deadline): J&K AMI 2 installation due within Q3 FY27, Ishanagar (IPTL) 90% order value received in Q3 (PPT p.14). Dhule (DPTL) closure expected Mar-27. End FY27 (31-Mar-2027): AMI 100%, Noida Phase 1 (5 MW). Q4 FY27 results by 30-May-2027 (regulatory deadline): next balance sheet. H1 FY28: Andhra Pradesh DC live. Order wins: Rs 3,110 Mn won after Q2 and L1 on ~Rs 11,910 Mn awaiting award (PPT p.6, p.10). Company-quoted demand context: it cites a CEA plan of Rs 7.93 lakh crore of transmission capex over FY27-36 (PPT p.21, company-sourced).
3. **Risks, ranked, with the number that shows each.**
   (a) Contract assets: other current assets Rs 20,428 Mn, +3,380 Mn (d) in H1 FY27; next print 31-Mar-2027.
   (b) Margin quality: consolidated 16.38% vs standalone 13.45%; standalone below the 13% floor of the band would show EPC pressure.
   (c) AMI delivery: 85% vs 100% by end FY27; the J&K AMI 2 lot is due in Q3 FY27.
   (d) DC build without disclosed revenue: Rs 658 Cr capex, `dc_revenue` not disclosed, `dc_order_inflow_book` not disclosed.
   (e) Concentration: Power Grid 37% of the order book (PPT p.10).
   (f) Back-loaded industry build: the deck itself says "But the build is back-loaded" (PPT p.22).
4. **QS vs our marks.** QS 7.5 (previous 5.9 at 07-Sep-2026), computed on 2 of 6 dimensions only: NPS 5 (previous 3) and NNS 10 (previous 10); MGS, RSS, BOS, BRS are NA (no concall or broker score). The NPS rationales say the items are routine disclosures with no orders, partnerships or guidance. QS rose on news alone, so it neither confirms nor contradicts the marks (G on growth and margin; A on standalone margin, AMI and contract assets; n/d on orders). Where they differ: QS is more positive than the marks, which are held back by missing order-inflow and working-capital data.
5. **Bear case and gaps.** (i) The consolidated margin gain is SPV-level and the standalone margin slipped, so EPC margin is not improving. (ii) Contract assets absorb profit; FY26 CFO was negative. (iii) Rs 658 Cr is committed to data centres with no revenue, MW under contract or rent disclosed. (iv) No concall: nothing is known about management's tone on inflow, NWC or DC contracts. (v) Profile may be stale (edge network of 102 locations in 23 states, PPT p.17): the profile already carries this segment (edge network and cloud services, no revenue); it does not change the thesis. Not in any source: DC contracted MW and rent; TBCB monetisation proceeds; share count.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: order_book_cover and pe_on_5y_avg_eps; cross-check: ev_ebitda_ttm; not used: P/B and P/E LTM alone. A sum of the parts is required (EPC core, DC platform, TBCB assets); the DC and TBCB parts need inputs the pack does not have (contracted MW and rent; monetisation proceeds).
- Market cap Rs 10,409.4 cr (02-Dec-2026). Net debt -Rs 2,288.7 cr, i.e. net cash, at 31-Mar-2026 (FY-end, DB); the deck's later figure is cash 2,657 + current investments 20,580 = 23,237 Mn = Rs 2,323.7 cr (d) at 30-Sep-2026 with no borrowings shown, close to the FY-end figure; the computed EV below uses the FY-end figure. Net cash is 22.0% (d) of market cap.
- EV Rs 8,120.7 cr; EBITDA TTM Rs 539.0 cr (Dec-2025 to Sep-2026, screener.in); EV/EBITDA TTM 15.07x (cross-check).
- Order book cover: 2.79x TTM revenue (d, above; not computed by code, my derivation).
- P/E LTM 21.4404x; P/E on 5-year average EPS 34.97x (mean EPS FY22-26 Rs 25.5977); LTM EPS is 1.743x the 5-year average; forward P/E 1y 16.9x, 2y 15.2x; P/B 2.5041x; dividend yield 0.74% (screener, 09-Dec-2026). Price Rs 895.05; 1m +7.9%, 3m -8.3%, 6m -14.5%, 1y -25.7%; 35.3% below the 52-week high (workbook, 02-Dec-2026).
- Questions the numbers raise: the 5-year-average P/E of 34.97x against 21.4x on LTM means the price carries only part of today's earnings in its multiple, so does the market expect the FY22-26 average to hold? Rs 658 Cr of DC capex is 6.3% (d) of market cap and equals the DC investment case in the deck: how much of the 22% net cash is already earmarked for the 250 MW plan? Estimates (workbook): FY1 revenue growth 25.897% and FY1 EPS growth 18.558% (FY2 31.557%): is it consistent with the standalone margin slipping within the band?
- Shareholding (20-Nov-2026 vs 31-Aug-2026): promoter 56.92% (0.00 pp), MF 19.80% (-0.18 pp), FII 8.09% (+0.01 pp), pledge not reported. Street: 2 recommendations, buy ratio 1.

### Data gaps
- No Q2 FY27 concall (techno.co.in failed the SSL check, not downloaded); no broker report this quarter; PPT came from the screener.in PDF text.
- `order_inflow`, `order_book`, `customer_concentration`, `dc_capex_cum`: py / pq / pye not disclosed, so no basis (n/d). `order_inflow_h1`: no H1 FY26 value.
- `nwc_pct_revenue`, `dc_revenue`, `dc_order_inflow_book`: not_disclosed. `code_pledged_pct`: not_found (pledge blank = none reported).
- `net_debt`: only the statement "debt free"; no borrowings figure in the deck; share count not in deck.
- Cash dating in the pack: `code_cash_st_investments` is dated 30-Sep-2026 in section B, while pack s.1 describes net cash as cash and debt at 31-Mar-2026; the deck's own cash plus investments at 31-Mar-2026 is Rs 2,331 cr (d, 23,310 Mn). Not resolved here.
- `code_eps_ltm` 44.6194 (DB, 04-Dec-2026) differs from the sum of the last four quarterly EPS 10.25 + 9.85 + 8.02 + 13.62 = 41.74 (d, pack s.2); the workbook P/E 21.4404 matches the latter (895.05 / 41.74, d). Both shown, not resolved.
- Pack s.2 notes screener Jun-2025 profit 136 vs workbook 110.95 (not used in a mark).
- DC slice of the order book (3% or 14%): the fetch note says it cannot be paired reliably from the text; the profile settled 3%, used here.
- H1 FY27 operating cash flow, DC contracted MW and rent, TBCB proceeds: not in the pack.

## Lens: ai_dc
**Role:** held (start weight 8.07%). **Sub-sector:** construction_mep (layer: DC construction, MEP and structures; Techno is both EPC contractor and DC developer).
**Theme fit:** tier **low** by the written measure (DC share of order book ~3%, PPT p.10; DC revenue not disclosed), with a flag for the manager (below). Grades: concall D (no Q2 FY27 transcript read), PPT A, broker D (none this quarter), news D (news items 13-Nov, 12-Nov and 15-Oct-2026 do not mention data centres, pack s.8).
PPT quote (quarter Q2 FY27, PPT p.18): "~₹658 Cr Cumulative data centre capex across projects till date" and (p.17) "Phase 0 500 KW operational and customer onboarded". Quantified: 24 MW IT load live at Chennai Phase 1 (p.17), 250 MW planned by FY32 (p.16), DC at 3% of the order book (p.10).
**Rule result:** EXIT because the AI & DC rule says tier below medium with no dated DC order in the last 2 quarters. Tier is low by order-book share and the deck gives no dated DC order with a value (a customer onboarded at Noida Phase 0 and an Andhra Pradesh "End User MoU" are named in Q2 FY27, PPT p.6, but neither has a date or a value). **Call: HOLD-REVIEW**
**Why the call differs from the rule (one line):** MW is a named theme-fit measure in config/sectors/ai_dc.yaml but has no written tier threshold (tier definitions are in % only); 24 MW live with a customer onboarded at Noida Phase 0 and Rs 658 Cr capex are disclosed (PPT grade A); design point left to the manager. **Design point for the manager (not decided here):** (a) tier by order-book share, low, so the rule gives EXIT unless a dated DC order appears; (b) tier by owned MW and capex, which has no written threshold; (c) keep HOLD-REVIEW until Q3 FY27 shows contracted MW or DC revenue.
**Why:** a real, quantified DC platform exists (24 MW live, capex Rs 658 Cr, ~150 MW IT load under discussion with 30+ open opportunities, PPT p.18) inside a business with a net-cash balance sheet. **Main worry:** no DC revenue, contracted MW or rent is disclosed, so the theme-fit tier rests on capacity and capex rather than on revenue or orders.
**Next-quarter triggers (from break_signals):**
1. No dated DC order or contract with a value (MW or Rs) in the Q3 FY27 deck, with the tier still low, which is the EXIT condition of the rule; KPI `dc_order_inflow_book`, shared yes (an EXIT trigger on a shared KPI: portfolio stage may raise a D-item); Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> EXIT (REVIEW if the manager re-tiers).
2. Noida Phase 1 (5 MW) not live by end FY27 (guidance PPT p.17); KPI `own_dc_assets_mw`, shared yes; reported with Q4 FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
3. Cumulative DC capex above Rs 658 Cr with still no DC revenue disclosed (profile break signal 6); KPIs `dc_capex_cum` and `dc_revenue`, shared no; Q3 FY27 deck by 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (setup quarter). Drivers: (1) own DC capacity going live (`own_dc_assets_mw` 24 MW; Noida Phase 1 by end FY27, Andhra Pradesh by H1 FY28); (2) DC contracts and revenue becoming visible (`dc_order_inflow_book`, `dc_revenue`, both not disclosed today); (3) capital deployment funded from EPC cash (`dc_capex_cum` Rs 658 Cr, `execution_margin` 16.38% consolidated). Kill criteria: tier stays low and no dated DC order with a value for 2 consecutive quarters (the rule's EXIT line); capex keeps rising with no DC revenue or contracted MW disclosed by the Q4 FY27 results (30-May-2027, regulatory deadline); a milestone slip (Noida Phase 1, Andhra Pradesh). Proposed new thesis: none needed; the manager is asked to decide the tiering measure first.

