# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `epc`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: epc, water. Holdings in this group: LT, NCC, TECHNOE. Universe names: 17.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| epc | 1 | CEMPRO | eligible | 65.4 | True |  |
| epc | 2 | ENGINERSIN | eligible | 65.0 | True |  |
| epc | 3 | TRANSRAILL | override | 64.3 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.08 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| epc | 4 | POWERMECH | eligible | 62.1 | False |  |
| epc | 5 | KPIL | eligible | 61.6 | False |  |
| epc | 6 | WELENT | eligible | 52.6 | False |  |
| epc | 7 | AHLUCONT | eligible | 46.5 | False |  |
| epc | 8 | KEC | eligible | 36.0 | False |  |
| epc |  | AFCONS | blocked | 35.4 | False | BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 50.17 vs cut-off 17.1442) |
| epc |  | SKIPPER | blocked | 56.2 | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 2.06 vs cut-off 2.5; liq_perc_days 88.14 vs cut-off 90) |
| epc |  | WAAREERTL | blocked | 58.7 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2) |
| epc |  | DBL | blocked | 38.8 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.09 vs cut-off 2.5; sdp_gt100 0.27 vs cut-off 0.2) |
| epc |  | LCCPROJECT | blocked | 69.5 | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.15 vs cut-off 2.5; liq_perc_days 74.58 vs cut-off 90) |
| water | 1 | WABAG | eligible | 60.3 | True |  |

## 2. Sub-sector `epc`: EPC and construction (diversified, power T&D EPC, buildings)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_inflow` (shared): Order inflow: YoY; vs the FY inflow guide
- `order_book` (shared): Order book and book-to-bill: order book / TTM revenue; share from government and from slow-moving projects
- `revenue_growth` (shared): Revenue growth vs guidance: execution vs the FY guide
- `ebitda_margin` (shared): EBITDA margin vs guidance: core EPC margin
- `nwc_pct_revenue` (shared): Working capital: NWC % of revenue; government receivables; arbitration claims
- `net_debt` (shared): Net debt: standalone net debt trend

Nudge questions: Order book quality over size: what share is slow-moving or stuck, and how much is from one client or one state? | Election years and state budgets shift ordering: compare inflow with the sub-sector, not only with the company's past. | L&T: separate infra, energy, hi-tech manufacturing and IT subsidiaries.

Macro indicators listed: Union capex YTD vs budget (CGA monthly); state capex; order inflow of the sub-sector (bottom-up)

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

### Workbook 1: members (16) and peer table of the shared KPIs (`epc/peer_table.csv`, 66 rows)

Members: LT (held); NCC (held); TECHNOE (held); AFCONS (blocked); AHLUCONT (eligible); CEMPRO (eligible); DBL (blocked); ENGINERSIN (eligible); KEC (eligible); KPIL (eligible); LCCPROJECT (blocked); POWERMECH (eligible); SKIPPER (blocked); TRANSRAILL (override); WAAREERTL (blocked); WELENT (eligible)

**Banners (print each, unchanged, on every line that mentions the name):**

- TRANSRAILL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.08 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- WAAREERTL: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)
- AFCONS: BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 50.17 vs cut-off 17.1442)
- DBL: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.09 vs cut-off 2.5; sdp_gt100 0.27 vs cut-off 0.2)
- LCCPROJECT: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.15 vs cut-off 2.5; liq_perc_days 74.58 vs cut-off 90)
- SKIPPER: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 2.06 vs cut-off 2.5; liq_perc_days 88.14 vs cut-off 90)

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | Q2 FY27 | 8.7% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | ok | same figure as K04 |
| NCC | held | Q2 FY27 | 8.79% | % | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | ok | same figure as ebitda_margin_consol; FY27 guide on guidance_fy27_ebitda_margin |
| TECHNOE | held | Q2 FY27 | 16.38% | % | consolidated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | ok | copied from K05 (same item); standalone 13.45% is within the 13-14% guided band (p.9) |
| AHLUCONT | eligible | Q2 FY27 | 7.6% | % | standalone |  | AHLUCONT/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | Same figure as ebitda_margin_q2 |
| CEMPRO | eligible | Q2 FY27 | 10.2% | % | not stated |  | CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | ok | Q2 FY27 EBITDA margin chart label; Q2 FY26 11.1% |
| ENGINERSIN | eligible | H1 FY27 | 23% | % | not stated |  | ENGINERSIN/concall/Q2FY27/Pos_ENGINERSIN_Q2FY27_6aecc67 | 2026-11-04 | definition_changed | Printed for H1 FY27 only, not Q2; deck has no EBITDA margin row; EBITDA margin 23% from 14% a year e |
| KEC | eligible | Q2 FY27 | 5.0% | % | consolidated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-02 | ok | Consolidated EBITDA margin Q2 FY27; no margin guidance figure printed on deck |
| KPIL | eligible | Q2 FY27 | 8.3% | % | consolidated |  | KPIL/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-05 | ok | Copied from core_ebitda_margin (same item) |
| POWERMECH | eligible | Q2 FY27 | 11.55% | % | consolidated |  | POWERMECH/screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | ok |  |
| TRANSRAILL | override (banner) | H1 FY27 | 11.6% | % | consolidated |  | TRANSRAILL/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | definition_changed | H1 FY27 achieved 11.6% vs FY27E guidance 11% (p7); Q2 margin also 11.6% on p13 |
| WELENT | eligible | FY26 | 22.8% | % | consolidated |  | WELENT/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-23 | ok | FY26 EBITDA margin, last point of FY22-FY26 chart. Q2 FY27 concall margin 39.5% includes INR194 cror |

**net_debt**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | Q2 FY27 |  |  |  |  |  | 2026-10 | not_disclosed | searched deck and concall; Net Debt/Equity 0.33 printed on p.27 but net debt amount not printed |
| NCC | held | 30-Sep-26 | 2,293 | Rs cr | standalone |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | ok | same figure as net_debt_standalone; standalone trend Q2 FY26 1,958 and Q1 FY27 2,008 on p.22 |
| TECHNOE | held | Q2 FY27 | debt free |  | not stated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | ok | company states it is currently debt free (p.12); no net debt figure printed; cash 2,657 Mn at 30 Sep |
| AHLUCONT | eligible |  |  |  | not stated |  |  | 2026-11-14 | not_disclosed | searched deck and concall; no net debt figure printed |
| CEMPRO | eligible | Q2 FY27 | 773 | Rs Cr | not stated |  | CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-05 | ok | Same item as profile net_debt_ttm; net debt as on 30 Sep 2026 |
| ENGINERSIN | eligible |  |  |  | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall; no net debt figure printed (p.22 shows capital investments only) |
| KEC | eligible | 30 Sep 2026 | 5,614 | Rs cr | consolidated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-02 | definition_changed | Consolidated, excluding acceptances; standalone net debt not printed; 4,601 at 31 Mar 2026 on same p |
| KPIL | eligible | 30 Sep 2026 | 72 | Rs cr | consolidated |  | KPIL/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-05 | ok | Consolidated net debt; standalone net debt is 398 (p16) |
| POWERMECH | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; net debt not printed; borrowings and cash on p.20 not netted |
| TRANSRAILL | override (banner) | H1 FY27 (30-Sep-26) | 143 | Rs cr | consolidated |  | TRANSRAILL/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-03 | ok |  |
| WELENT | eligible | Q2 FY27 | 450 | Rs cr | consolidated |  | WELENT/concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a | 2026-11-13 | ok | Concall net debt INR450 crores; date not stated; deck has no net debt figure |

**nwc_pct_revenue**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | 30-Sep-26 | 1.7% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | ok | same figure as K07 |
| NCC | held | Q2 FY27 | 28% | % | standalone |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11 | ok | same figure as wc_pct_turnover |
| TECHNOE | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and balance sheet (p.8); no working capital % of revenue or receivable days printed |
| AHLUCONT | eligible |  |  |  | not stated |  |  | 2026-11-14 | not_disclosed | searched deck and concall; no working capital or NWC figure printed |
| CEMPRO | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-05 | not_disclosed | No working capital figure in deck or concall summaries; searched deck and concall |
| ENGINERSIN | eligible |  |  |  | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall; no working capital or NWC figure printed |
| KEC | eligible | 30 Sep 2026 | 155 | days | consolidated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-02 | definition_changed | Printed as NWC days, not percent of revenue |
| KPIL | eligible | 30 Sep 2026 |  |  |  |  |  |  | not_disclosed | Working capital printed in days only (68 consolidated, p16); no NWC as percent of revenue |
| POWERMECH | eligible | Q2 FY27 | 120 | days | not stated |  | POWERMECH/screener/Q2FY27/transcript_Dec_2026.txt: p.13 | 2026-11-13 | definition_changed | Not a % of revenue: management says average net current assets at 120 days; collection period 90-120 |
| TRANSRAILL | override (banner) |  |  |  |  |  |  |  | not_disclosed | only working capital days (82, p14) printed; no NWC percent of revenue |
| WELENT | eligible | Mar-26 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; deck gives cash conversion cycle only |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | Q2 FY27 | 8535 | Rs bn | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | ok | same figure as K02; book-to-bill not printed, not derived |
| NCC | held | 30-Sep-26 | 80,167 | Rs cr | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | ok |  |
| TECHNOE | held | as at 30-Sep-26 | ~101,000 | Rs Mn | not stated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | ok | total order book, unexecuted value, printed as approximate |
| AHLUCONT | eligible | Q2 FY27 | 196,279 | Rs mn | not stated |  | AHLUCONT/screener/Q2FY27/ppt_Nov_2026.txt: p.3 | 2026-11-14 | ok | Unexecuted order book as on 30 Sep 2026 (gross 298,724 on same page); book-to-bill not derived |
| CEMPRO | eligible | 30 Sep 2026 | 32,715 | Rs Cr | not stated |  | CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | ok | Record order book; same figure on p7, p12, p13 |
| ENGINERSIN | eligible | 30-Sep-26 | 204205 | Rs mn | standalone |  | ENGINERSIN/screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-30 | ok | Total order book as on Sep 26; concall says INR 20,421 crore |
| KEC | eligible | 30 Sep 2026 | 39,946 | Rs cr | consolidated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11-02 | ok | YTD FY27 slide; p.12 prints highest ever order book of about Rs. 40,000 Cr |
| KPIL | eligible | 30 Sep 2026 | 71,846 | Rs cr | consolidated |  | KPIL/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-05 | ok |  |
| POWERMECH | eligible | Q2 FY27 | 56,729 | Rs cr | not stated |  | POWERMECH/screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-08 | ok | Copied from order_backlog_incl_mdo (same item); book-to-bill not printed |
| TRANSRAILL | override (banner) | 30-Sep-26 | 14,218 | Rs cr | not stated |  | TRANSRAILL/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-03 | ok |  |
| WELENT | eligible | 30-Sep-26 | 18,708 | Rs cr | not stated |  | WELENT/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | ok | Order book as on 30-Sep-26 per Investor Day deck; FY26 total 19,739 |

**order_inflow**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | Q2 FY27 | 1477 | Rs bn | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | ok | same figure as K01 |
| NCC | held | Q2 FY27 | 4,838 | Rs cr | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11 | ok | same figure as order_inflow_q2 |
| TECHNOE | held | Q2 FY27 | 15,284 | Rs Mn | not stated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | ok | new orders won in Q2; Rs 3,110 Mn more won after Q2 (p.6) |
| AHLUCONT | eligible | YTD to 30 Sep 2026 | 5,581 | Rs mn | not stated |  | AHLUCONT/screener/Q2FY27/ppt_Nov_2026.txt: p.3 | 2026-11-14 | definition_changed | Same item as order_inflow_ytd_mn; printed as YTD, not Q2 FY27 quarter |
| CEMPRO | eligible | H1 FY27 | 12,005 | Rs Cr | not stated |  | CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | definition_changed | Same item as profile order_inflow_h1; deck prints H1 FY27 figure, not Q2. Concall gives Q2 FY27 secu |
| ENGINERSIN | eligible | Q2 FY27 | 69,147 | Rs mn | standalone |  | ENGINERSIN/screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-30 | ok | Q2 26-27 total business secured; Q2 25-26 printed as 23,349 on same page; H1 inflow INR 7,428 crore  |
| KEC | eligible | YTD FY27 | 13,528 | Rs cr | not stated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11-02 | definition_changed | Printed as YTD FY27 to 30 Sep 2026, not Q2; no YoY inflow or FY inflow guide printed |
| KPIL | eligible | Q2 FY27 | 60% | % | consolidated |  | KPIL/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | ok | Order inflow YTD FY27 up 60% YoY (K01 has the value); FY27 inflow guidance raised to Rs 35,000-36,00 |
| POWERMECH | eligible | Q2 FY27 | 1,890 | Rs cr | not stated |  | POWERMECH/screener/Q2FY27/transcript_Dec_2026.txt: p.4 | 2026-11-13 | ok | Approximately INR1,890 crores fresh orders in Q2 (call); not the YTD figure |
| TRANSRAILL | override (banner) | H1 FY27 | 1,638 | Rs cr | not stated |  | TRANSRAILL/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-03 | definition_changed | H1 FY27 intake (same figure as K06); no Q2-only or YoY figure printed |
| WELENT | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; Q2 inflow not stated; FY27 guide in G03 |

**revenue_growth**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | Q2 FY27 | 16% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | ok | Q2 YoY revenue growth; FY27 guide is on G01 |
| NCC | held | Q2 FY27 | 32% | % | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | ok | Q2 YoY; standalone 31% (p.11); FY27 guide on guidance_fy27_revenue_growth |
| TECHNOE | held | Q2 FY27 | +31.4% | % | consolidated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | ok | consolidated revenue growth YoY; no revenue guidance printed for Q2 on the deck |
| AHLUCONT | eligible | Q2 FY27 |  |  | standalone |  |  | 2026-11-14 | not_disclosed | searched deck and concall; no Q2 growth percentage printed on p.15; FY27 growth guide in G01 |
| CEMPRO | eligible | Q2 FY27 | 25% | % | not stated |  | CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | ok | Q2 FY27 revenue up 25% YoY; H1 15%; FY guidance 20% to 25% in G01 |
| ENGINERSIN | eligible | Q2 FY27 |  |  | standalone |  |  | 2026-10-30 | not_disclosed | searched deck and concall; no revenue growth percentage printed; Q2 turnover comparatives on p.5; FY |
| KEC | eligible | Q2 FY27 | -10% | % | consolidated |  | KEC/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-02 | ok | Consolidated Q2 FY27 YoY growth; Q2 vs Q1 +9% on p.12; FY27 guide in G02 |
| KPIL | eligible | H1 FY27 | 11% | % | consolidated |  | KPIL/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-05 | ok | H1 FY27 revenue excluding Road SPVs and Brazil, YoY; FY27 revenue growth target is 15% (transcript p |
| POWERMECH | eligible | Q2 FY27 | 30% | % | consolidated |  | POWERMECH/screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | ok | YoY growth, Q2 FY27 vs Q2 FY26 |
| TRANSRAILL | override (banner) | H1 FY27 | 18% | % | consolidated |  | TRANSRAILL/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | definition_changed | H1 FY27 achieved 18% vs FY27E guidance 20-22% (p7); Q2 YoY revenue growth 32% on p13 |
| WELENT | eligible | Q2 FY27 | 32% | % | consolidated |  | WELENT/concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a | 2026-11-13 | ok | Q2 consolidated revenue growth YoY from concall; FY27 guide is 10% to 20% (G01) |

### Workbook 2: peer quarterly P&L (`epc/peer_pnl.csv`, 96 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| LT | held | 67984.0 | 71450.0 | 82762.0 | 67942.0 | 78750.0 | +15.8% |
| NCC | held | 4543.0 | 4868.0 | 6233.0 | 5812.0 | 6015.0 | +32.4% |
| TECHNOE | held | 843.0 | 872.0 | 1010.0 | 630.0 | 1108.0 | +31.4% |
| AHLUCONT | eligible | 1177.0 | 1061.0 | 1322.0 | 1126.0 | 1464.0 | +24.4% |
| CEMPRO | eligible | 2195.0 | 2315.0 | 2973.0 | 2721.0 | 2749.0 | +25.2% |
| ENGINERSIN | eligible | 921.0 | 1210.0 | 926.0 | 820.0 | 824.0 | -10.5% |
| KEC | eligible | 6092.0 | 6001.0 | 6390.0 | 5024.0 | 5468.0 | -10.2% |
| KPIL | eligible | 6529.0 | 6665.0 | 7778.0 | 6408.0 | 7004.0 | +7.3% |
| POWERMECH | eligible | 1238.0 | 1420.0 | 2111.0 | 1624.0 | 1609.0 | +30.0% |
| TRANSRAILL | override | 1561.0 | 1796.0 | 1863.0 | 1736.0 | 2056.0 | +31.7% |
| WAAREERTL | blocked | 775.0 | 851.0 | 1102.0 | 924.0 | 1058.0 | +36.5% |
| WELENT | eligible | 784.0 | 787.0 | 1199.0 | 774.0 | 1035.0 | +32.0% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| LT | held | 12.5 | 12.9 | 12.6 | 12.0 | 11.2 | -1.3 |
| NCC | held | 8.7 | 9.0 | 8.8 | 9.4 | 8.8 | +0.1 |
| TECHNOE | held | 13.2 | 14.4 | 13.1 | 15.9 | 16.3 | +3.1 |
| AHLUCONT | eligible | 10.9 | 9.0 | 9.4 | 4.2 | 7.6 | -3.3 |
| CEMPRO | eligible | 9.2 | 9.6 | 12.0 | 10.1 | 9.7 | +0.5 |
| ENGINERSIN | eligible | 10.2 | 29.1 | 16.4 | 15.4 | 21.0 | +10.8 |
| KEC | eligible | 7.1 | 7.2 | 7.0 | 5.8 | 5.0 | -2.1 |
| KPIL | eligible | 8.6 | 7.7 | 8.2 | 8.8 | 8.3 | -0.3 |
| POWERMECH | eligible | 11.8 | 11.3 | 10.7 | 10.3 | 10.9 | -0.9 |
| TRANSRAILL | override | 11.8 | 12.6 | 11.1 | 11.6 | 11.5 | -0.3 |
| WAAREERTL | blocked | 20.4 | 18.7 | 18.8 | 18.7 | 15.1 | -5.3 |
| WELENT | eligible | 21.9 | 19.6 | 19.9 | 19.5 | 37.0 | +15.1 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| LT | held | 4678.0 | 3825.0 | 6133.0 | 4988.0 | 5949.0 | +27.2% |
| NCC | held | 167.0 | 135.0 | 217.0 | 229.0 | 199.0 | +19.2% |
| TECHNOE | held | 104.0 | 119.0 | 115.0 | 93.0 | 158.0 | +51.9% |
| AHLUCONT | eligible | 79.0 | 54.0 | 82.0 | 10.0 | 56.0 | -29.1% |
| CEMPRO | eligible | 108.0 | 111.0 | 242.0 | 141.0 | 131.0 | +21.3% |
| ENGINERSIN | eligible | 83.0 | 347.0 | 196.0 | 158.0 | 197.0 | +137.3% |
| KEC | eligible | 161.0 | 127.0 | 193.0 | 73.0 | 30.0 | -81.4% |
| KPIL | eligible | 237.0 | 149.0 | 431.0 | 312.0 | 292.0 | +23.2% |
| POWERMECH | eligible | 78.0 | 100.0 | 153.0 | 89.0 | 88.0 | +12.8% |
| TRANSRAILL | override | 92.0 | 110.0 | 96.0 | 108.0 | 104.0 | +13.0% |
| WAAREERTL | blocked | 116.0 | 120.0 | 156.0 | 119.0 | 81.0 | -30.2% |
| WELENT | eligible | 98.0 | 31.0 | 163.0 | 56.0 | 296.0 | +202.0% |

### Workbook 3: valuation (`epc/valuation.csv`, 209 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | 577884.8 | 16.82 | 32.3461 | 46.4 | 1.429 | 5.2876 | 0.9 | 37410.8 | 615295.5 | 36572.0 | 26.0121 |
| NCC | held | 8064.7 | 4.19 | 11.0603 | 12.8 | 1.158 | 1.0249 | 1.78 | 557.5 | 8622.2 | 2059.0 | 26.0121 |
| TECHNOE | held | 10409.4 | 15.07 | 21.4404 | 34.97 | 1.743 | 2.5041 | 0.74 | -2288.7 | 8120.7 | 539.0 | 26.0121 |
| AFCONS | blocked | 7943.0 | 14.63 | 98.6224 | 19.14 | 0.373 | 1.4575 | n/m out | 2796.8 | 10739.8 | 734.3 | 26.0121 |
| AHLUCONT | eligible | 3620.3 | 8.48 | 17.8726 | 17.32 | 0.969 | 1.7584 | n/m out | -764.2 | 2856.1 | 336.9 | 26.0121 |
| CEMPRO | eligible | 24367.8 | 28.29 | 39.021 | 75.54 | 2.068 | 10.155 | n/m out | -83.0 | 24284.8 | 858.3 | 26.0121 |
| DBL | blocked | 6363.0 | 5.29 | 5.765 | 694.64 | 117.444 | 0.9317 | n/m out | 6065.8 | 12428.7 | 2348.8 | 26.0121 |
| ENGINERSIN | eligible | 16869.7 | 21.08 | 18.8002 | 38.29 | 2.036 | 5.3627 | n/m out | -2581.2 | 14288.5 | 677.8 | 26.0121 |
| KEC | eligible | 7868.9 | 9.11 | 18.6201 | 18.31 | 1.12 | 1.2775 | n/m out | 4588.9 | 12457.8 | 1367.2 | 26.0121 |
| KPIL | eligible | 22733.2 | 13.27 | 19.1775 | 37.94 | 2.138 | 2.9233 | n/m out | 1073.0 | 23806.3 | 1793.8 | 26.0121 |
| LCCPROJECT | blocked | 3566.4 | n/m out | n/m out | 22.52 | n/m out | 4.0144 | n/m out | n/m out | n/m out | 3437.8 | 26.0121 |
| POWERMECH | eligible | 7729.2 | 10.62 | 19.3149 | 29.31 | 1.517 | 3.0691 | n/m out | -943.5 | 6785.7 | 638.8 | 26.0121 |
| SKIPPER | blocked | 6099.7 | 14.78 | 24.8255 | 52.85 | 2.277 | 4.0904 | n/m out | 732.9 | 6832.6 | 462.3 | 26.0121 |
| TRANSRAILL | override | 5712.2 | 7.54 | 13.6452 | 23.63 | 1.728 | 2.5039 | n/m out | -160.3 | 5551.9 | 736.0 | 26.0121 |
| WAAREERTL | blocked | 8291.4 | 11.51 | 17.8023 | 44.91 | 2.523 | 8.8739 | 0.0 | -242.7 | 8048.7 | 699.0 | 26.0121 |
| WELENT | eligible | 9699.1 | 14.15 | 17.735 | 37.31 | 1.892 | 3.1862 | n/m out | 231.2 | 9930.3 | 701.7 | 26.0121 |
| **min** | | 3566.4 | 4.19 | 5.76 | 12.8 | 0.37 | 0.93 | 0.0 | -2581.2 | 2856.1 | 336.9 | 26.01 |
| **median** | | 8003.85 | 13.27 | 18.8 | 36.14 | 1.74 | 3.0 | 0.82 | 231.2 | 9930.3 | 735.15 | 26.01 |
| **max** | | 577884.8 | 28.29 | 98.62 | 694.64 | 117.44 | 10.15 | 1.78 | 37410.8 | 615295.5 | 36572.0 | 26.01 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`epc/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| Union capex YTD vs budget (CGA monthly) |  |  |  |  |  |  | to fetch |
| state capex |  |  |  |  |  |  | to fetch |
| order inflow of the sub-sector (bottom-up) |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`epc/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/epc.md section 3 |  | Union and state capex, awarding pace, election-year effects, funding availability, commodity costs, payment cycle. Phase read (proposed): healthy when inflow meets guide and NWC is flat; stress when NWC rises two quarters running, the revenue guide is cut, or orders are cancelled. Compare inflow with the sub-sector, not only the company's past (config nudge). |
| Current reading |  | config/subsector_notes/infra/epc.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 11.1 % (n=12, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 11.4 % (n=12, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 27.6 % (n=12, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 20.2 % (n=12, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`epc/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/epc/epc_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `water`: Water and wastewater

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_inflow_book` (shared): Order inflow and book: as for EPC
- `ebitda_margin` (shared): Margin: EBITDA margin

Nudge questions: none

Macro indicators listed: Jal Jeevan / AMRUT spending

### Sub-sector note (`config/subsector_notes/infra/water.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Water and wastewater (adjacent ring)

Portfolio: Infra (SCTR_0005). Sub-sector id: `water`. Cycle: 2026Q4 (setup quarter). Business type: order_book_contractor. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (1): WABAG. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Water and wastewater EPC plus operation and maintenance (O&M). EPC is lumpy and receivable-heavy; the O&M part is annuity-like. Source: LEARN_infra_analysis.md 3.14.

## 2. The KPIs that matter, and why
- Order inflow and book, as for EPC (config).
- EBITDA margin (config).
- Receivable days including contract assets (LEARN 3.14: WABAG 101 days company measure vs about 240 or 452 days from brokers).
- O&M share of the book (LEARN 3.14).

## 3. The cycle
- Drivers and phase reading: Government water spending (Jal Jeevan, AMRUT), overseas desalination awards, payment cycles. Phase read (proposed): treat cancellations and receivable days as the main gauge.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: Order-book cover with P/E (default `order_book_contractor`).
- Cross-check: EV/EBITDA; P/E on 5-year average EPS; working-capital days (default).
- What not to use, and why: P/B (asset-light, default).
- Adjustment from the default: Default kept; the O&M share can support a higher multiple on that part (LEARN 3.14).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/E (LTM): one name only, 27.05x (WABAG); not a range
  - EV/EBITDA (TTM): one name only, 22.00x (WABAG); not a range

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book quality and cancellations; (2) EBITDA margin; (3) Receivable days (all definitions); (4) O&M share.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; one-name sub-sector: no within-group ranking is possible.

## 6. Red flags and traps
- Cancelled orders still in the reported book (LEARN 3.14: Yanbu desalination).
- Different receivable-day definitions.

## 7. Hypothesis template
> As for EPC, plus: O&M share [x]% supports a higher multiple; it breaks on cancellations or if receivables keep rising. (LEARN 3.14 frame)

## 8. Macro to watch
- Jal Jeevan Mission and AMRUT spending (Ministry of Jal Shakti / MoHUA dashboards)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- WABAG order book Rs 20,207 cr, with the Rs 23.3 bn Yanbu order still in the book after Motilal Oswal reported its cancellation on 27-Nov-26 (LEARN 3.14). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (1) and peer table of the shared KPIs (`water/peer_table.csv`, 2 rows)

Members: WABAG (eligible)

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| WABAG | eligible | Q2 FY27 | 14.5% | % | consolidated |  | WABAG/screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | ok | Same item as K05 (ebitda_margin_q2); figure and page copied |

**order_inflow_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| WABAG | eligible | H1 FY27 | 51,908 | INR Mn | not stated |  | WABAG/screener/Q2FY27/ppt_Nov_2026.txt: p.29 | 2026-11-05 | definition_changed | Printed for H1 FY27, not Q2 FY27; Q2 intake not printed; excludes framework. Closing backlog 2,02,07 |

### Workbook 2: peer quarterly P&L (`water/peer_pnl.csv`, 8 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| WABAG | eligible | 834.0 | 961.0 | 1414.0 | 887.0 | 1000.0 | +19.9% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| WABAG | eligible | 10.7 | 12.7 | 11.0 | 9.0 | 12.4 | +1.7 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| WABAG | eligible | 85.0 | 91.0 | 128.0 | 90.0 | 104.0 | +22.4% |

### Workbook 3: valuation (`water/valuation.csv`, 44 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WABAG | eligible | 11216.0 | 22.0 | 27.0461 | 46.06 | 1.704 | 4.3668 | n/m out | -878.8 | 10337.2 | 469.8 | 18.3366 |
| **min** | | 11216.0 | 22.0 | 27.05 | 46.06 | 1.7 | 4.37 |  | -878.8 | 10337.2 | 469.8 | 18.34 |
| **median** | | 11216.0 | 22.0 | 27.05 | 46.06 | 1.7 | 4.37 |  | -878.8 | 10337.2 | 469.8 | 18.34 |
| **max** | | 11216.0 | 22.0 | 27.05 | 46.06 | 1.7 | 4.37 |  | -878.8 | 10337.2 | 469.8 | 18.34 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`water/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| Jal Jeevan / AMRUT spending |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`water/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/water.md section 3 |  | Government water spending (Jal Jeevan, AMRUT), overseas desalination awards, payment cycles. Phase read (proposed): treat cancellations and receivable days as the main gauge. |
| Current reading |  | config/subsector_notes/infra/water.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 12.4 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 10.7 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 19.9 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 22.4 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`water/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/water/water_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### LT

Card not written yet (`cycles/2026Q4/cards/LT.md`). Do not mark or rank LT from anywhere else; say the card is missing.

### NCC

Card not written yet (`cycles/2026Q4/cards/NCC.md`). Do not mark or rank NCC from anywhere else; say the card is missing.

### TECHNOE

Card not written yet (`cycles/2026Q4/cards/TECHNOE.md`). Do not mark or rank TECHNOE from anywhere else; say the card is missing.

