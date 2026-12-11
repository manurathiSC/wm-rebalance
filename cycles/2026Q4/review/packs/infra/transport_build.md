# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `transport_build`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: roads, rail_govt. Holdings in this group: none. Universe names: 20.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| rail_govt | 1 | NBCC | eligible | 56.3 | True |  |
| rail_govt | 2 | RITES | override | 54.7 | True | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.34 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| rail_govt | 3 | TEXRAIL | eligible | 53.8 | False |  |
| rail_govt | 4 | BEML | eligible | 49.5 | False |  |
| rail_govt | 5 | TITAGARH | eligible | 42.0 | False |  |
| rail_govt | 6 | RVNL | override | 30.7 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.35 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| rail_govt |  | IRCON | blocked | 41.6 | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5; liq_perc_days 89.83 vs cut-off 90) |
| rail_govt |  | JWL | blocked | 29.6 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.77 vs cut-off 2.5; sdp_gt100 0.24 vs cut-off 0.2) |
| roads | 1 | CAPINVIT | eligible | 90.0 | True |  |
| roads | 2 | CUBEINVIT | eligible | 85.0 | True |  |
| roads | 3 | IRBINVIT | eligible | 85.0 | False |  |
| roads | 4 | CEIGALL | override | 73.6 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.86 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| roads | 5 | GRINFRA | eligible | 49.1 | False |  |
| roads | 6 | IRB | eligible | 41.4 | False |  |
| roads |  | RIIT | blocked |  | False | BLOCKED: fails liquidity_check_pass (sdp_gt100 nan vs cut-off 0.2; liq_perc_days 88.14 vs cut-off 90; liq_max 61.13 vs cut-off 50) |
| roads |  | CITIUSINVT | blocked |  | False | BLOCKED: fails liquidity_check_pass (sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90; liq_max 244.02 vs cut-off 50) |
| roads |  | NHIT | blocked |  | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 1.15 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-o |
| roads |  | IRBIT | blocked |  | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days nan vs cut-off |
| roads |  | VERTIS | blocked |  | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 1.63 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 74.58 vs cut-o |
| roads |  | INDUSINVIT | eligible |  | False |  |

## 2. Sub-sector `roads`: Roads and highways (developers, EPC/HAM, toll)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_inflow_book` (shared): Order inflow and book: as for EPC; HAM vs EPC mix
- `toll_revenue_traffic` (shared): Toll revenue / traffic: toll collection growth (developers)
- `execution` (shared): Execution: revenue vs guide; appointed dates received
- `equity_commitment_debt` (shared): Equity commitment and debt: equity still to invest in HAM/BOT; net debt

Nudge questions: NHAI awarding has been lumpy; a weak inflow quarter may be the sector, not the company. Check the macro first.

Macro indicators listed: NHAI/MoRTH awarding (km) and construction (km/day); FASTag toll collection

### Sub-sector note (`config/subsector_notes/infra/roads.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Roads and highways (developers, HAM/EPC, toll)

Portfolio: Infra (SCTR_0005). Sub-sector id: `roads`. Cycle: 2026Q4 (setup quarter). Business type: contracted_cash_flow for toll and HAM owners; order_book_contractor for road builders. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (12): CAPINVIT, CEIGALL, CITIUSINVT, CUBEINVIT, GRINFRA, INDUSINVIT, IRB, IRBINVIT, IRBIT, NHIT, RIIT, VERTIS. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Toll concessions (BOT, TOT), hybrid annuity projects (HAM: government pays 40% during construction, annuities later) and road EPC. Developers earn toll or annuity; builders earn contract margin. Source: LEARN_infra_analysis.md 3.9.

## 2. The KPIs that matter, and why
- Order inflow and book, HAM vs EPC mix (config).
- Toll revenue and traffic growth (config).
- Execution: revenue vs guide, appointed dates (config).
- Equity commitment still to invest and net debt (config).

## 3. The cycle
- Drivers and phase reading: NHAI and MoRTH awarding (lumpy), toll rates indexed to WPI, traffic growth, InvIT recycling. Phase read (proposed): a weak inflow quarter may be the sector, not the company, so check the macro first (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA for owners with traffic risk (volume_asset_owner) and for toll/annuity owners (contracted_cash_flow); sum of the parts where value sits in an InvIT stake or claims (LEARN 3.9, IRB). Builders: order-book cover with P/E.
- Cross-check: EV per unit of volume or capacity; P/E on 5-year average EPS; NAV of contracts (defaults).
- What not to use, and why: P/B as the main measure (book is historic cost, default). Book-to-bill for developers whose book is mostly O&M on their own roads (LEARN 3.9, IRB).
- Adjustment from the default: Two defaults apply depending on whether the company owns or builds (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 6.52x to 22.56x, median 7.08x, n=3 (CEIGALL, GRINFRA, IRB)
  - P/B: 0.75x to 3.05x, median 0.99x, n=3 (CEIGALL, GRINFRA, IRB)
  - P/E (LTM): 6.29x to 19.27x, median 18.45x, n=3 (CEIGALL, GRINFRA, IRB)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Toll or annuity growth vs WPI-linked increases; (2) Order book and execution vs guide; (3) Equity still to invest; (4) Net debt.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (InvITs are mostly `blocked`); the rank-1000 cap leaves few names (config `cap_note`: PNC, Ashoka, KNR, HG Infra over the cap at Dec-26).

## 6. Red flags and traps
- Value held in claims or arbitration awards.
- Awarding lumps mistaken for company weakness.
- InvIT stake value depends on the InvIT price.

## 7. Hypothesis template
> [Developer] value sits in [InvIT stake / toll portfolio / claims]; toll growth is [x]% and claims collected [y]. It breaks if toll growth slows below WPI-linked increases or claims are not paid. (LEARN 3.9 frame)

## 8. Macro to watch
- NHAI/MoRTH awarding (km) and construction (km/day) (MoRTH annual report; NHAI updates)
- FASTag toll collection (NPCI monthly FASTag statistics)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Config cap note: only IRB and GR Infra sit inside the rank-1000 cap in the Dec-26 workbook (config `roads.cap_note`). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (12) and peer table of the shared KPIs (`roads/peer_table.csv`, 20 rows)

Members: CAPINVIT (eligible); CEIGALL (override); CITIUSINVT (blocked); CUBEINVIT (eligible); GRINFRA (eligible); INDUSINVIT (eligible); IRB (eligible); IRBINVIT (eligible); IRBIT (blocked); NHIT (blocked); RIIT (blocked); VERTIS (blocked)

**Banners (print each, unchanged, on every line that mentions the name):**

- CEIGALL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.86 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- CITIUSINVT: BLOCKED: fails liquidity_check_pass (sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90; liq_max 244.02 vs cut-off 50)
- IRBIT: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days nan vs cut-off 90; liq_one_mil nan vs cut-off 20; liq_max nan vs cut-off 50)
- NHIT: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 1.15 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90)
- RIIT: BLOCKED: fails liquidity_check_pass (sdp_gt100 nan vs cut-off 0.2; liq_perc_days 88.14 vs cut-off 90; liq_max 61.13 vs cut-off 50)
- VERTIS: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 1.63 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 74.58 vs cut-off 90)

**equity_commitment_debt**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | Q2 FY27 | 24,295.8 | Rs Mn | consolidated |  | CAPINVIT/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-16 | ok | Net debt only; equity still to invest not disclosed |
| CEIGALL | override (banner) | Q2 FY27 | 13,518 | INR mn | consolidated |  | CEIGALL/screener/Q2FY27/ppt_Nov_2026.txt: p.36 | 2026-11-05 | ok | Consolidated net debt (A-B-C) as on 30.09.2026; concall plan gives INR 1,801 cr equity still to be f |
| CUBEINVIT | eligible | 30 Sep 2026 | 160,821 | INR mn | not stated |  | CUBEINVIT/screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-29 | ok | net debt as printed (EV basis); equity still to invest in HAM/BOT not printed |
| GRINFRA | eligible | Q2 FY27 | 3,163 | Rs cr | not stated |  | GRINFRA/concall/Q2FY27/Plan_GRINFRA_Q2FY27_6af6869d5135 | 2026-11-10 | ok | balance promoter equity for HAM/BOT projects (concall summary, not in deck); deck p.10 total debt is |
| IRB | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched deck and concall; deck missing from pack |

**execution**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-16 | not_disclosed | searched deck and concall; no revenue vs guide figure printed |
| CEIGALL | override (banner) | Q2 FY27 | 40,500 | INR mn | not stated |  | CEIGALL/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | ok | Appointed dates received for three HAM projects, aggregating approximately INR 40,500 million; no re |
| CUBEINVIT | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and call; only H1 FY27 revenue from operations +10.3% printed (deck p.7), not used for |
| GRINFRA | eligible | Q2 FY27 | Sep 7, 2026 | date | not stated |  | GRINFRA/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | ok | appointed date of Agra - Gwalior DBFOT project; two projects awaiting appointed date (p.15); revenue |
| IRB | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched deck and concall; deck missing from pack |

**order_inflow_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-16 | not_disclosed | searched deck and concall |
| CEIGALL | override (banner) | Q2 FY27 | 2,26,811 | INR mn | not stated |  | CEIGALL/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-05 | ok | Value is order book as on 30.09.2026; Q2 FY27 order inflow 52,047 INR mn (deck p.34) |
| CUBEINVIT | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and call; InvIT reports no order inflow or book |
| GRINFRA | eligible | Q2 FY27 | 2,45,766 | Rs mn | not stated |  | GRINFRA/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-04 | ok | order book only; Q2 order inflow not printed in deck or concall summaries |
| IRB | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched deck and concall; deck missing from pack |

**toll_revenue_traffic**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | Q2 FY27 | 28 lakh | lakh vehicles | not stated |  | CAPINVIT/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-16 | ok | Average monthly traffic for the quarter; HAM assets, no toll revenue printed |
| CEIGALL | override (banner) | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |
| CUBEINVIT | eligible | Q2 FY27 | 13.6% | % | not stated |  | CUBEINVIT/screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-29 | ok | toll revenue YoY, same item as K02; PCU traffic +11.6% weighted on page 11 |
| GRINFRA | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no toll revenue or traffic figure (operational HAM/BOT assets listed on p |
| IRB | eligible | Q2 FY27 | 24% | % | not stated |  | IRB/concall/Q2FY27/OverallSummary_IRB_Q2FY27_6af7527951 | 2026-11-13 | ok | toll revenue growth across InvITs (same figure as K01); Mumbai-Pune collections +14%, Ahmedabad-Vado |

### Workbook 2: peer quarterly P&L (`roads/peer_pnl.csv`, 55 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | 179.0 | 178.0 | 283.0 | 259.0 | 255.0 | +42.5% |
| CEIGALL | override | 807.0 | 991.0 | 1387.0 | 970.0 | 1022.0 | +26.6% |
| CUBEINVIT | eligible | 1051.62 | 1080.83 | 1162.16 | 1126.63 | 1074.17 | +2.1% |
| GRINFRA | eligible | 1602.0 | 2308.0 | 2500.0 | 2784.0 | 2325.0 | +45.1% |
| INDUSINVIT | eligible | 123.0 | 179.0 | 188.0 | 285.0 | 434.0 | +252.8% |
| IRB | eligible | 1751.0 | 1871.0 | 1927.0 | 2137.0 | 1897.0 | +8.3% |
| IRBINVIT | eligible | 277.0 | 450.0 | 528.0 | 492.0 | 514.0 | +85.6% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | 70.9 | 24.7 | 77.7 | 56.0 | 53.3 | -17.6 |
| CEIGALL | override | 14.1 | 14.0 | 16.1 | 14.7 | 17.0 | +2.9 |
| CUBEINVIT | eligible | 73.3 | 71.3 | 77.5 | 70.0 | 68.8 | -4.5 |
| GRINFRA | eligible | 24.2 | 20.3 | 14.7 | 16.8 | 18.6 | -5.6 |
| INDUSINVIT | eligible | 65.9 | 65.4 | 68.6 | 75.1 | 78.6 | +12.7 |
| IRB | eligible | 52.8 | 54.6 | 56.2 | 54.0 | 55.6 | +2.8 |
| IRBINVIT | eligible | 83.8 | 82.7 | 73.5 | 80.5 | 69.8 | -14.0 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | 78.0 | 11.0 | 195.0 | 126.0 | 150.0 | +92.3% |
| CEIGALL | override | 56.0 | 72.0 | 129.0 | 64.0 | 92.0 | +64.3% |
| CUBEINVIT | eligible | 40.22 | 41.04 | 134.99 | 61.11 | 8.01 | -80.1% |
| GRINFRA | eligible | 190.0 | 259.0 | 210.0 | 358.0 | 290.0 | +52.6% |
| INDUSINVIT | eligible | 59.0 | 96.0 | 106.0 | 129.0 | 210.0 | +255.9% |
| IRB | eligible | 141.0 | 211.0 | 296.0 | 306.0 | 260.0 | +84.4% |
| IRBINVIT | eligible | 83.0 | 60.0 | 97.0 | 79.0 | 26.0 | -68.7% |

### Workbook 3: valuation (`roads/valuation.csv`, 165 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPINVIT | eligible | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| CEIGALL | override | 6512.6 | 7.08 | 18.4481 | 13.57 | 0.765 | 3.0459 | 0.13 | 913.9 | 7426.5 | 1049.6 | 26.0121 |
| CITIUSINVT | blocked | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| CUBEINVIT | eligible | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| GRINFRA | eligible | 7024.3 | 6.52 | 6.2932 | 6.74 | 1.071 | 0.7489 | n/m out | 2731.3 | 9755.7 | 1496.5 | 26.0121 |
| INDUSINVIT | eligible | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| IRB | eligible | 20689.6 out | 22.56 out | 19.2706 out | 27.93 out | 1.441 out | 0.9876 out | n/m out | 17281.3 out | 37970.9 out | 1683.1 out | 26.0121 out |
| IRBINVIT | eligible | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| IRBIT | blocked | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| NHIT | blocked | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| RIIT | blocked | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| VERTIS | blocked | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| **min** | | 6512.6 | 6.52 | 6.29 | 6.74 | 0.77 | 0.75 | 0.13 | 913.9 | 7426.5 | 1049.6 | 26.01 |
| **median** | | 6768.45 | 6.8 | 12.37 | 10.16 | 0.92 | 1.9 | 0.13 | 1822.6 | 8591.1 | 1273.05 | 26.01 |
| **max** | | 7024.3 | 7.08 | 18.45 | 13.57 | 1.07 | 3.05 | 0.13 | 2731.3 | 9755.7 | 1496.5 | 26.01 |

Basis / source / date per metric (first member row): mcap_cr:  /  / ; ev_ebitda_ttm:  / derived / ; pe_ltm:  /  / ; pe_on_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; ltm_vs_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; pb:  /  / ; dividend_yield:  /  / ; net_debt_cr:  / stock_master.csv net_debt_flag / ; ev_cr:  / derived / ; ebitda_ttm_cr:  /  / ; pe_median:  / stock_master.csv pe_median / 

### Workbook 4: macro indicators (`roads/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| NHAI/MoRTH awarding (km) and construction (km/day) |  |  |  |  |  |  | to fetch |
| FASTag toll collection |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`roads/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/roads.md section 3 |  | NHAI and MoRTH awarding (lumpy), toll rates indexed to WPI, traffic growth, InvIT recycling. Phase read (proposed): a weak inflow quarter may be the sector, not the company, so check the macro first (config nudge). |
| Current reading |  | config/subsector_notes/infra/roads.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 55.6 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 65.9 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 42.5 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 64.3 % (n=7, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`roads/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/roads/roads_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `rail_govt`: Railways and government construction PSUs

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_book` (shared): Order book: order book / TTM revenue; nomination vs competitive
- `execution` (shared): Execution: revenue vs guide; wagon/coach deliveries
- `ebitda_margin` (shared): Margin: EBITDA margin vs history

Nudge questions: PSU names trade on budget headlines; check whether order wins are competitive bids (margin pressure) or nominations.

Macro indicators listed: Railway capex (Union budget; monthly actuals); wagon tenders

### Sub-sector note (`config/subsector_notes/infra/rail_govt.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Railways and government construction PSUs

Portfolio: Infra (SCTR_0005). Sub-sector id: `rail_govt`. Cycle: 2026Q4 (setup quarter). Business type: order_book_contractor (project PSUs); equipment_upcycle-like for rolling-stock makers (proposed). Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (8): BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Rail and government construction, much of it awarded by nomination, plus wagon and coach makers. Orders come from Railways and ministries and are priced either competitively or on a management fee. Source: LEARN_infra_analysis.md 3.10.

## 2. The KPIs that matter, and why
- Order book / TTM revenue; nomination vs competitive share (config).
- Execution: revenue vs guide, wagon and coach deliveries (config).
- EBITDA margin vs history (config).

## 3. The cycle
- Drivers and phase reading: Railway and government capex, budget allocations, tender flow, mix of nomination and competitive wins. Phase read (proposed): a price move on budget headlines with no EPS growth is sentiment, not cycle; check order book in progress, not only total. Competitive bids carry lower margin (LEARN 3.10).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: Order-book cover with P/E (default `order_book_contractor`), read against EPS growth. Rolling-stock makers: P/E on 5-year average EPS with order growth (proposed).
- Cross-check: EV/EBITDA; P/E on 5-year average EPS; working-capital days (default).
- What not to use, and why: P/B (asset-light, default). A multiple read alone: the sub-sector's P/E 34.6x came with -1% three-year EPS growth (LEARN section 2).
- Adjustment from the default: Default kept; EPS growth beside the multiple is the key addition (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E (LTM): 18.93x to 120.42x, median 34.59x, n=8 (BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH)
  - EV/EBITDA (TTM): 10.32x to 92.87x, median 26.35x, n=8 (BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH)
  - P/E on 5-year average EPS: 14.19x to 98.79x, median 39.80x, n=8 (BEML, IRCON, JWL, NBCC, RITES, RVNL, TEXRAIL, TITAGARH)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book in progress / revenue; (2) Competitive vs nomination share (margin); (3) Execution vs guide; (4) EBITDA margin trend.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (IRCON and JWL are `blocked`; RVNL and RITES are overrides at Dec-26); exclude forgings (config).

## 6. Red flags and traps
- Multiple resting on budget headlines.
- Total order book vs book actually in progress (LEARN 3.10, RVNL).
- Rising competitive-bid share compressing margin.

## 7. Hypothesis template
> [PSU]'s multiple rests on [budget allocation / order wins], not delivered EPS. It holds only if the competitive-bid share does not rise faster than margin can absorb and the book turns into revenue at [x]% a year. (LEARN 3.10 frame)

## 8. Macro to watch
- Railway capex (Union Budget; CGA monthly accounts)
- Wagon and coach tenders (Indian Railways e-procurement)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- RVNL: about Rs 40,000 cr of a Rs 93,000 cr book in progress (Q1 call), 1-year return -41% (LEARN 3.10). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (8) and peer table of the shared KPIs (`rail_govt/peer_table.csv`, 18 rows)

Members: BEML (eligible); IRCON (blocked); JWL (blocked); NBCC (eligible); RITES (override); RVNL (override); TEXRAIL (eligible); TITAGARH (eligible)

**Banners (print each, unchanged, on every line that mentions the name):**

- RITES: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.34 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- RVNL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.35 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- IRCON: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5; liq_perc_days 89.83 vs cut-off 90)
- JWL: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.77 vs cut-off 2.5; sdp_gt100 0.24 vs cut-off 0.2)

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BEML | eligible | H1 FY27 | 4.41 | % | not stated |  | BEML/screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-04 | ok | Gross margin (EBITDA) as % of revenue from operations, H1 26-27; H1 25-26 2.68 |
| NBCC | eligible | Q2 FY27 | 7.58% | % | standalone |  | NBCC/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-05 | ok | Same figure as ebitda_standalone margin |
| RITES | override (banner) | Q2 FY27 | 22.1% | % | consolidated |  | RITES/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-04 | ok | consolidated margin label on the p.10 chart, read by position; concall summary says 22% |
| RVNL | override (banner) | Q2 FY27 | 6.26% | % | consolidated |  | RVNL/screener/Q2FY27/transcript_Nov_2026.txt: p.4 | 2026-11-17 | ok | Call: consolidated EBITDA margin Q2 FY27; deck P&L p.23 has no EBITDA margin row |
| TEXRAIL | eligible | Q2 FY27 | 10.2% | % | standalone |  | TEXRAIL/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-11 | ok | Q2 FY26 10.9% |
| TITAGARH | eligible | Q2 FY27 | 13.41% | % | consolidated |  | TITAGARH/screener/Q2FY27/ppt_Nov_2026.txt: p.27 | 2026-11-13 | ok | Consolidated EBITDA margin before exceptional items; standalone 10.65% on p24 |

**execution**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BEML | eligible | H1 FY27 | 2,011 | Rs. Crs | not stated |  | BEML/screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-04 | definition_changed | Deck prints H1 FY27 revenue only, not Q2; no guidance and no delivery count printed, so no compariso |
| NBCC | eligible | H1 FY27 | 4712.66 | INR cr | standalone |  | NBCC/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-05 | definition_changed | H1 standalone revenue, not a delivery metric; no wagon or coach deliveries reported; FY27 guide INR  |
| RITES | override (banner) | Q2 FY27 | +1.5% | % | consolidated |  | RITES/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-04 | ok | consolidated operating revenue growth YoY; no wagon or coach delivery count printed |
| RVNL | override (banner) | Q2 FY27 |  |  | not stated |  |  | 2026-11-18 | not_disclosed | searched deck and concall; no executed-vs-guided revenue figure printed; deck p.17 shows planned Van |
| TEXRAIL | eligible | Q2 FY27 | 1106 | units | not stated |  | TEXRAIL/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-11 | ok | wagon sales in Q2 FY27 |
| TITAGARH | eligible | Q2 FY27 | 1,155 | wagons | not stated |  | TITAGARH/screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11-13 | ok | Wagons dispatched; same conflict as wagons_dispatched (p20 prints 1280 for Q2). Metro cars 51 on p13 |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| BEML | eligible | 30-Sep-26 | 21,388 | Rs cr | not stated |  | BEML/screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-12-04 | ok | Highest ever order book; same figure on p26 half-yearly chart |
| NBCC | eligible | 30 Sep 2026 | 1,26,181 | INR cr | consolidated |  | NBCC/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-05 | ok | Excl GST; NBCC standalone 1,12,181 (HSCC 6,684; HSCL 6,979; NSL 333) |
| RITES | override (banner) | 30-Sep-26 | 9,388 | Rs Cr | not stated |  | RITES/screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11-04 | ok | total order book as on 30.09.2026; REMCL book Rs 120 Cr is annualised per p.21 footnote |
| RVNL | override (banner) | 30 Sep 2026 | 90,099 | Rs Cr | not stated |  | RVNL/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-18 | ok | Total order book 30 Sep 2026; same figure on p.19 |
| TEXRAIL | eligible | Q2 FY27 | 10,940 | Rs Cr | consolidated |  | TEXRAIL/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-11 | ok | same item as order_book_consolidated; figure and page copied |
| TITAGARH | eligible | Q2 FY27 | 28,695 | Crores | not stated |  | TITAGARH/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-13 | ok | Same item as profile order_book_incl_jv; copied figure and page |

### Workbook 2: peer quarterly P&L (`rail_govt/peer_pnl.csv`, 48 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BEML | eligible | 839.0 | 1083.0 | 1794.0 | 820.0 | 1192.0 | +42.1% |
| NBCC | eligible | 2914.0 | 3022.0 | 4560.0 | 2260.0 | 3396.0 | +16.5% |
| RITES | override | 549.0 | 609.0 | 768.0 | 532.0 | 557.0 | +1.5% |
| RVNL | override | 5123.0 | 4684.0 | 6696.0 | 4321.0 | 4701.0 | -8.2% |
| TEXRAIL | eligible | 1258.0 | 1042.0 | 1167.0 | 757.0 | 868.0 | -31.0% |
| TITAGARH | eligible | 799.0 | 832.0 | 875.0 | 765.0 | 793.0 | -0.8% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| BEML | eligible | 8.7 | 0.4 | 15.2 | 0.2 | 6.6 | -2.1 |
| NBCC | eligible | 3.6 | 3.8 | 6.3 | 6.9 | 6.6 | +3.0 |
| RITES | override | 23.7 | 23.3 | 21.9 | 21.6 | 21.9 | -1.8 |
| RVNL | override | 4.2 | 4.7 | 4.0 | 4.3 | 5.6 | +1.4 |
| TEXRAIL | eligible | 9.9 | 8.5 | 9.1 | 7.5 | 8.6 | -1.3 |
| TITAGARH | eligible | 9.3 | 10.9 | 10.5 | 12.3 | 13.4 | +4.1 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| BEML | eligible | 48.0 | -22.0 | 180.0 | -27.0 | 33.0 | -31.2% |
| NBCC | eligible | 157.0 | 197.0 | 254.0 | 158.0 | 210.0 | +33.8% |
| RITES | override | 109.0 | 115.0 | 139.0 | 98.0 | 97.0 | -11.0% |
| RVNL | override | 231.0 | 324.0 | 182.0 | 160.0 | 254.0 | +10.0% |
| TEXRAIL | eligible | 64.0 | 42.0 | 58.0 | 50.0 | 111.0 | +73.4% |
| TITAGARH | eligible | 37.0 | 45.0 | 54.0 | 53.0 | 63.0 | +70.3% |

### Workbook 3: valuation (`rail_govt/valuation.csv`, 121 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BEML | eligible | 19746.2 | 92.87 | 120.4242 | 98.79 | 0.819 | 6.7306 | n/m out | 293.3 | 20039.4 | 215.8 | 26.0121 |
| IRCON | blocked | 10253.5 | 17.89 | 21.0169 | 14.19 | 0.676 | 1.5445 | n/m out | 542.2 | 10795.7 | 603.5 | 26.0121 |
| JWL | blocked | 9108.1 | 33.77 | 54.2292 | 41.25 | 0.732 | 3.058 | n/m out | 322.9 | 9431.0 | 279.3 | 26.0121 |
| NBCC | eligible | 20655.0 | 18.92 | 25.9608 | 42.2 | 1.621 | 6.8456 | n/m out | -7446.3 | 13208.7 | 698.2 | 26.0121 |
| RITES | override | 8945.0 | 10.32 | 22.0673 | 19.19 | 0.869 | 3.3361 | 4.4 | -3301.3 | 5643.7 | 547.0 | 20.5769 |
| RVNL | override | 39698.8 | 54.51 | 43.2114 | 32.23 | 0.746 | 4.0419 | n/m out | 154.7 | 39853.5 | 731.1 | 26.0121 |
| TEXRAIL | eligible | 4957.2 | 15.15 | 18.9283 | 38.34 | 2.033 | 2.088 | n/m out | 446.7 | 5403.9 | 356.7 | 26.0121 |
| TITAGARH | eligible | 10096.5 | 43.9 | 59.6931 | 56.33 | 0.95 | 4.1114 | n/m out | 141.8 | 10238.3 | 233.2 | 26.0121 |
| **min** | | 4957.2 | 10.32 | 18.93 | 14.19 | 0.68 | 1.54 | 4.4 | -7446.3 | 5403.9 | 215.8 | 20.58 |
| **median** | | 10175.0 | 26.35 | 34.59 | 39.8 | 0.84 | 3.69 | 4.4 | 224.0 | 10517.0 | 451.85 | 26.01 |
| **max** | | 39698.8 | 92.87 | 120.42 | 98.79 | 2.03 | 6.85 | 4.4 | 542.2 | 39853.5 | 731.1 | 26.01 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`rail_govt/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| Railway capex (Union budget; monthly actuals) |  |  |  |  |  |  | to fetch |
| wagon tenders |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`rail_govt/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/rail_govt.md section  |  | Railway and government capex, budget allocations, tender flow, mix of nomination and competitive wins. Phase read (proposed): a price move on budget headlines with no EPS growth is sentiment, not cycle; check order book in progress, not only total. Competitive bids carry lower margin (LEARN 3.10). |
| Current reading |  | config/subsector_notes/infra/rail_govt.md section  |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 7.6 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 9.0 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 0.4 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 21.9 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`rail_govt/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/rail_govt/rail_govt_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

