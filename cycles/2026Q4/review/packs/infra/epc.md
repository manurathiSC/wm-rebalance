# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `epc`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: epc, water. Holdings in this group: LT, NCC, TECHNOE. Universe names: 17.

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
| LT | held | Q2 FY27 | 8.7% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | ok | same figure as K04; Q1 FY27 margin not printed in deck |
| NCC | held | Q2 FY27 | 8.79% | % | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | ok | same figure as ebitda_margin_consol; FY27 guide on guidance_fy27_ebitda_margin |
| TECHNOE | held | Q2 FY27 | 16.38% | % | consolidated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | ok | copied from K05 (same item); standalone 13.45% is within the 13-14% guided band (p.9); Same consolid |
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
| NCC | held | 30-Sep-26 | 2,293 | Rs cr | standalone |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | ok | same figure as net_debt_standalone; standalone trend Q2 FY26 1,958 and Q1 FY27 2,008 on p.22; Standa |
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
| LT | held | 30-Sep-26 | 1.7% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | ok | same figure as K07; Jun-26 NWC not printed in deck; searched deck and concall |
| NCC | held | Q2 FY27 | 28% | % | standalone |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11 | ok | same figure as wc_pct_turnover; Year-ago NWC % not printed |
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
| LT | held | Q2 FY27 | 8535 | Rs bn | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | ok | same figure as K02; book-to-bill not printed, not derived; 30-Jun-26 order book not printed in deck; |
| NCC | held | 30-Sep-26 | 80,167 | Rs cr | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | ok | Year-ago and 30-Jun-26 order book not printed (only growth 11%); searched deck and concall |
| TECHNOE | held | as at 30-Sep-26 | ~101,000 | Rs Mn | not stated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | ok | total order book, unexecuted value, printed as approximate; Order book printed only as at 30 Sep 202 |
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
| LT | held | Q2 FY27 | 1477 | Rs bn | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | ok | same figure as K01; Q1 FY27 order inflow not printed in deck |
| NCC | held | Q2 FY27 | 4,838 | Rs cr | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11 | ok | same figure as order_inflow_q2; Consolidated quarterly chart |
| TECHNOE | held | Q2 FY27 | 15,284 | Rs Mn | not stated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | ok | new orders won in Q2; Rs 3,110 Mn more won after Q2 (p.6); Q2 FY27 inflow printed; no Q2 FY26 or Q1  |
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
| LT | held | Q2 FY27 | 16% | % | not stated |  | LT/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | ok | Q2 YoY revenue growth; FY27 guide is on G01; Year-ago YoY growth not printed; Q1 FY27 growth not pri |
| NCC | held | Q2 FY27 | 32% | % | consolidated |  | NCC/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | ok | Q2 YoY; standalone 31% (p.11); FY27 guide on guidance_fy27_revenue_growth; Growth rate only; prior-y |
| TECHNOE | held | Q2 FY27 | +31.4% | % | consolidated |  | TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | ok | consolidated revenue growth YoY; no revenue guidance printed for Q2 on the deck; YoY +31.4 percent p |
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

### Workbook 3: valuation (`epc/valuation.csv`, 242 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LT | held | 577884.8 OUTLIER | 16.82 | 32.3461 OUTLIER | 46.4 | 1.429 | 5.2876 | 0.9 | 37410.8 OUTLIER | 615295.5 OUTLIER | 36572.0 OUTLIER | 26.0121 |
| NCC | held | 8064.7 | 4.19 | 11.0603 | 12.8 | 1.158 | 1.0249 | 1.78 | 557.5 | 8622.2 | 2059.0 | 26.0121 |
| TECHNOE | held | 10409.4 | 15.07 | 21.4404 | 34.97 | 1.743 | 2.5041 | 0.74 | -2288.7 | 8120.7 | 539.0 | 26.0121 |
| AFCONS | blocked | 7943.0 | 14.63 | 98.6224 OUTLIER | 19.14 | 0.373 | 1.4575 | n/m out | 2796.8 | 10739.8 | 734.3 | 26.0121 |
| AHLUCONT | eligible | 3620.3 | 8.48 | 17.8726 | 17.32 | 0.969 | 1.7584 | n/m out | -764.2 | 2856.1 | 336.9 | 26.0121 |
| CEMPRO | eligible | 24367.8 OUTLIER | 28.29 OUTLIER | 39.021 OUTLIER | 75.54 | 2.068 | 10.155 OUTLIER | n/m out | -83.0 | 24284.8 OUTLIER | 858.3 | 26.0121 |
| DBL | blocked | 6363.0 | 5.29 | 5.765 OUTLIER | 694.64 OUTLIER | 117.444 OUTLIER | 0.9317 | n/m out | 6065.8 OUTLIER | 12428.7 | 2348.8 | 26.0121 |
| ENGINERSIN | eligible | 16869.7 | 21.08 | 18.8002 | 38.29 | 2.036 | 5.3627 | n/m out | -2581.2 | 14288.5 | 677.8 | 26.0121 |
| KEC | eligible | 7868.9 | 9.11 | 18.6201 | 18.31 | 1.12 | 1.2775 | n/m out | 4588.9 | 12457.8 | 1367.2 | 26.0121 |
| KPIL | eligible | 22733.2 OUTLIER | 13.27 | 19.1775 | 37.94 | 2.138 | 2.9233 | n/m out | 1073.0 | 23806.3 OUTLIER | 1793.8 | 26.0121 |
| LCCPROJECT | blocked | 3566.4 | n/m out | n/m out | 22.52 | n/m out | 4.0144 | n/m out | n/m out | n/m out | 3437.8 | 26.0121 |
| POWERMECH | eligible | 7729.2 | 10.62 | 19.3149 | 29.31 | 1.517 | 3.0691 | n/m out | -943.5 | 6785.7 | 638.8 | 26.0121 |
| SKIPPER | blocked | 6099.7 | 14.78 | 24.8255 | 52.85 | 2.277 | 4.0904 | n/m out | 732.9 | 6832.6 | 462.3 | 26.0121 |
| TRANSRAILL | override | 5712.2 | 7.54 | 13.6452 | 23.63 | 1.728 | 2.5039 | n/m out | -160.3 | 5551.9 | 736.0 | 26.0121 |
| WAAREERTL | blocked | 8291.4 | 11.51 | 17.8023 | 44.91 | 2.523 | 8.8739 OUTLIER | 0.0 | -242.7 | 8048.7 | 699.0 | 26.0121 |
| WELENT | eligible | 9699.1 | 14.15 | 17.735 | 37.31 | 1.892 | 3.1862 | n/m out | 231.2 | 9930.3 | 701.7 | 26.0121 |
| **median (all in range)** | | 8003.85 | 13.27 | 18.8 | 36.14 | 1.74 | 3.0 | 0.82 | 231.2 | 9930.3 | 735.15 | 26.01 |
| **trimmed min** | | 3566.4 | 4.19 | 11.06 | 12.8 | 0.37 | 0.93 | too few peers (n=4) | -2581.2 | 2856.1 | 336.9 | 26.01 |
| **trimmed max** | | 16869.7 | 21.08 | 24.83 | 75.54 | 2.52 | 5.36 | too few peers (n=4) | 4588.9 | 14288.5 | 3437.8 | 26.01 |
| **full min** | | 3566.4 | 4.19 | 5.76 | 12.8 | 0.37 | 0.93 | 0.0 | -2581.2 | 2856.1 | 336.9 | 26.01 |
| **full max** | | 577884.8 | 28.29 | 98.62 | 694.64 | 117.44 | 10.15 | 1.78 | 37410.8 | 615295.5 | 36572.0 | 26.01 |
| **outlier tickers** | | CEMPRO KPIL LT | CEMPRO | AFCONS CEMPRO DBL LT | DBL | DBL | CEMPRO WAAREERTL | too few peers (n=0) | DBL LT | CEMPRO KPIL LT | LT | none |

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

### Workbook 3: valuation (`water/valuation.csv`, 77 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WABAG | eligible | 11216.0 | 22.0 | 27.0461 | 46.06 | 1.704 | 4.3668 | n/m out | -878.8 | 10337.2 | 469.8 | 18.3366 |
| **median (all in range)** | | 11216.0 | 22.0 | 27.05 | 46.06 | 1.7 | 4.37 |  | -878.8 | 10337.2 | 469.8 | 18.34 |
| **trimmed min** | | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |  | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |
| **trimmed max** | | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |  | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |
| **full min** | | 11216.0 | 22.0 | 27.05 | 46.06 | 1.7 | 4.37 |  | -878.8 | 10337.2 | 469.8 | 18.34 |
| **full max** | | 11216.0 | 22.0 | 27.05 | 46.06 | 1.7 | 4.37 |  | -878.8 | 10337.2 | 469.8 | 18.34 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |  | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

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

### LT (`cycles/2026Q4/cards/LT.md`, `LT.json`)

Checker verdict: **pass** (0 issues; `checks/LT.json`).

# Larsen and Toubro Ltd (LT): infra HOLD-REVIEW

**Thesis (one line):** India's largest diversified EPC order book (Rs 8,535 bn, 2.84x trailing revenue, d) converts into 10-12% revenue growth while the projects margin recovers toward the 7.8% target and working capital stays near zero; finance, IT and new-technology arms are extra (proposed, setup quarter).
**Quarter in one line:** Orders and revenue beat the company's guide (Q2 inflow +28%, revenue +16%, deck p.6), but group EBITDA margin fell to 8.7% from 10.0%, so EBITDA was flat (+1%); PAT +33% came from other income and lower finance cost, not from operations; FY27 guidance kept.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % days Rs 10 lakh < 25% of the day's value 100 (>= 90); Rs 10 lakh as % of average daily traded value 0.0136 (< 20); as % of least-traded day 0.0271 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 19.3861% (>= 2.5); default probability (SDP) 0.0332 (< 0.2). PSU check 1 (not PSU; shown, not a trigger). Fail comment: blank; soft flags: none; bottom-quintile quant scores: none. All hard checks pass; no dedicated review. No override or HOLD-REVIEW banner in `stage1/infra/candidate_status.csv` (LT status "held"). Promoter holding is 0.00% (workbook, 2026-11-20): L&T has no promoter, so a pledge cannot arise.

### KPI marks (epc, review group epc; against the company's own guidance and trend)
Marks use the company's own guidance and trend (value vs py, pq, pye from section B). (d) = derived from cited numbers; arithmetic shown. "deck" = `screener/Q2FY27/ppt_Oct_2026.txt` (results deck, 27-Oct-2026); pq figures the deck does not print come from the Q1 FY27 concall summary (pack s.4) and are labelled. Core KPIs for the infra lens are the six epc KPIs listed in `config/sectors/infra.yaml`.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py (section B) | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (order_inflow; same row as order_inflow_rs_bn) | yes | G | Q2 FY27 Rs 1,477 bn; H1 Rs 2,557 bn | py 1,158 (Q2 FY26), +28% as printed; H1 py 2,102, +22% as printed. Guide FY27 inflow growth 10-12%: H1 is ahead of it. pq: row says not disclosed in the deck; Q1 FY27 Rs 1,080 bn (Q1 summary, pack s.4), so Q2 is +36.8% on Q1 (d 1,477 / 1,080) and Q1 + Q2 = 2,557 (d) ties to H1. Quality: Energy - Conventional Rs 78,413 cr is 53.1% of group Rs 147,665 cr (d); the rest fell to Rs 69,252 cr from Rs 77,435 cr, -10.6% (d: 147,665 - 78,413; 115,784 - 38,349) | B rows order_inflow / order_inflow_rs_bn, deck p.6, p.8, p.34 |
| Order book and cover (order_book; same row as order_book_rs_bn) | yes | G | Rs 8,535 bn at 30-Sep-26; Rs 853,514 cr (p.34) = 2.84x trailing-12-month sales (d 853,514 / 300,904) | py 6,670 (30-Sep-25), +28%; py cover 2.46x (d 667,047 / 270,723). pq: Q1 FY27 Rs 7.79 trn (Q1 summary, pack s.4), so +9.6% QoQ (d 8,535 / 7,790). Trailing sales (d) = 71,450 + 82,762 + 67,942 + 78,750 (Dec-25 to Sep-26) and 64,668 + 74,392 + 63,679 + 67,984 (Dec-24 to Sep-25), screener rows code_sales. Slow-moving orders about 1% of the book, deletions below Rs 10 cr (concall executed actions, pack s.4); private share of the domestic PPM book 39% vs 30% in Sep-25 (same). Share from government: not printed | B rows order_book / order_book_rs_bn, deck p.6, p.34; quarterly.csv |
| Revenue growth vs guidance (revenue_growth; same row as revenue_rs_bn) | yes | G | Q2 FY27 +16%, Rs 787.5 bn; H1 +11% (Rs 1,466.9 bn) | Guide FY27 revenue growth 10-12% (kept). py 679.8 (Q2 FY26); H1 py 1,316.6. pq: Q1 FY27 growth 7% (Q1 summary, pack s.4; screener YoY 7.0). H1 is inside the band and Q2 is above it | B rows revenue_growth, revenue_rs_bn, deck p.6, p.9; guidance_fy27_revenue_growth |
| EBITDA margin vs guidance (ebitda_margin; same row as ebitda_margin_pct) | yes | **R** | Q2 FY27 8.7% (before other income); EBITDA Rs 68.4 bn | py 10.0% (Q2 FY26), -1.3 pp (d). pq: Q1 FY27 9.0% (Q1 summary); (d) 61.2 / 679.4 from deck H1 less Q2 (129.6 - 68.4; 1,466.9 - 787.5) = 9.0%, ties. Q1 FY26 (d) 63.1 / 636.8 = 9.9% (131.2 - 68.1; 1,316.6 - 679.8). So **worse YoY two quarters running** (9.0% vs 9.9%, then 8.7% vs 10.0%); H1 8.8% vs 10.0% (deck p.9). EBITDA Rs 68.1 bn to Rs 68.4 bn, +1% on revenue +16%. No group margin guidance (row guidance_group_ebitda_margin: not disclosed) | B rows ebitda_margin, ebitda_margin_pct, deck p.9 |
| Working capital (nwc_pct_revenue; same row as nwc_pct) | yes | G | 1.7% of revenue at 30-Sep-26 | py 10.2% (Sep-25, deck p.6). pye 4.1% at 31-Mar-26 (concall executed actions, pack s.4). Guide: full-year NWC below the earlier 10% guide: met. Q2 working-capital inflow Rs 82.9 bn excl. FS vs Rs -1.6 bn a year ago (deck p.30) is large and, per the CFO, the ratio may moderate (see Guidance) | B rows nwc_pct_revenue, nwc_pct, deck p.6, p.30 |
| Net debt (net_debt) | yes | n/d | Net debt amount not printed (row not_disclosed) | No py, pq, pye and no guidance in the row. Company ratio, context only: net debt / equity 0.33 at Sep-26 vs 0.35 at Mar-26; gross debt / equity 1.02 vs 0.95 (deck p.27; definitions not in pack). Standalone net debt: not in pack | B row net_debt (not_disclosed), deck p.27 |
| PPM EBITDA margin (ppm_ebitda_margin_pct) | no | R | Q2 FY27 7.0% (Rs 4,104 cr on Rs 58,391 cr); Q1 FY27 6.95% (d 3,211 / 46,191); H1 FY27 7.0% (7,315 / 104,582) | Worse YoY two quarters running: Q2 py 7.3% (Q2 FY26; 3,536 / 48,562), -0.3 pp (d); Q1 py 7.21% (d 3,268 / 45,325), -0.26 pp (d); H1 py 7.2% (6,804 / 93,887). Q1 (d) = H1 less Q2: EBITDA 7,315 - 4,104 = 3,211, sales 104,582 - 58,391 = 46,191; Q1 FY26 6,804 - 3,536 = 3,268, 93,887 - 48,562 = 45,325. Target FY27 7.8% (reaffirmed, mark A would rest on this): Q2 is 0.8 pp below it, back-ended into H2; the trend rule gives R | B row ppm_ebitda_margin_pct, deck p.31 (Q2), p.32 (H1); guidance_ppm_ebitda_margin_target |
| Reported PAT (reported_pat_rs_bn) | no | A | Rs 52.0 bn, +33% as printed | py 39.3 (Q2 FY26); H1 Rs 93.2 bn vs 75.4, +24%. A because the rise is not operating: (d) PAT +12.7; other income +9.3 (23.1 vs 13.8) and finance cost -2.9 (4.7 vs 7.6) together +12.2 = 96% of it; EBITDA +0.3 | B row reported_pat_rs_bn, deck p.10 |
| Cash from operations excl. Financial Services (ops_cf_excl_fs_rs_bn) | no | A | H1 FY27 Rs 179.9 bn; Q2 Rs 128.4 bn | py H1 105.7 (+70%); Q2 py 47.6, Q1 FY27 51.5 (deck p.30). A: it includes a working-capital release of Rs 87.2 bn in H1 (Rs 82.9 bn in Q2). Before the release (d) H1 is 92.7 (179.9 - 87.2) vs 96.2 (105.7 - 9.5) a year ago, -3.6% | B row ops_cf_excl_fs_rs_bn, deck p.30 |
| International share of order book (intl_order_book_share_pct) | no | n/d | 54% at Sep-26 | py, pq, pye all not disclosed (group share not printed for Sep-25 or Jun-26); no guidance | B row, deck p.8 |
| Financial Services book (fs_book_rs_bn) | no | G | Rs 1,366.4 bn at 30-Sep-26 | py 1,071.0 (Q2 FY26), +27.6% (d); funded by borrowings Rs 1,233 bn, up Rs 134 bn since Mar-26 (deck p.27) | B row fs_book_rs_bn, deck p.21, p.27 |
| Data-centre revenue (dc_revenue) | no | n/d | not disclosed | row not_disclosed; no basis | B row dc_revenue |
| Execution margin, Infrastructure & Utilities segment (execution_margin; on the ai_dc / construction_mep list, shown here because it is the weak segment) | yes | R | Q2 FY27 5.7% on Rs 25,133 cr | py 6.2% (Q2 FY26), -0.5 pp (d). H1 5.4% vs 5.9% (deck p.16), so the first quarter was also below year-ago. Not an epc core KPI, so it does not count for the infra rule | B row execution_margin, deck p.16, p.31 |
| DC order inflow and book (dc_order_inflow_book) | yes | n/d | not disclosed | row not_disclosed; ai_dc list only | B row |
| Own DC assets, MW (own_dc_assets_mw) | yes | n/d | 30 MW (Chennai) per concall plan summary | row note: build status unclear; no py, pq or pye. Guide: AI capacity over 100 MW in 1.5 to 2 years, commissioning January 2027 (guidance_data_centre_build_out). ai_dc list only | B row, concall Plan file, 2026-11-02 |

**Balance sheet (not core):**
| KPI | Mark | Value | Trend | Source |
|---|---|---|---|---|
| Total debt (code_total_debt) | A | Rs 125,497 cr at 31-Mar-26 | FY25 132,409 to FY26 125,497, -5.2% (d, workbook gross debt, pack s.1). But gross debt / equity 0.95 to 1.02 and FS borrowings +Rs 134 bn to Sep-26 (deck p.27): mixed | B row code_total_debt (DB freeze 2026-12-04; FY-end, not the results quarter) |
| Cash and short-term investments (code_cash_st_investments) | G | Rs 105,351 cr at 30-Sep-26 | Rs 88,086 cr at 31-Mar-26 (pack s.1), +19.6% (d). Deck: cash and current investments Rs 974 bn vs Rs 804 bn (p.28) | B row (DB 2026-12-04); deck p.28 |

**Cash flow:** consolidated net cash from operations (A) H1 FY27 Rs 57.5 bn vs Rs 38.2 bn, after Rs (158.6) bn of loans towards financing activities vs Rs (94.6) bn (deck p.29); excl. FS see the table.

**Profit (low weight):**
| KPI | Mark | This quarter | py / pq | Source |
|---|---|---|---|---|
| EPS in the quarter (code_eps_quarter) | A | Rs 37.81 | py 28.54 (+32.5%, d); pq 29.97 (+26.2%, d). Same one-off and other-income caveat as PAT | B row, quarterly.csv (screener, consolidated) |

Screener cross-check, not marked (quarterly.csv, 2026-12-09): sales Rs 78,750 cr = deck Rs 787.5 bn; other income Rs 2,306 cr = deck Rs 23.1 bn (py 1,384; pq 2,377); depreciation Rs 1,037 cr = deck Rs 10.4 bn. Operating profit Rs 8,814 cr and interest Rs 2,442 cr differ from the deck (EBITDA Rs 68.4 bn, finance cost Rs 4.7 bn) because the screener line sits before the Financial Services finance charge (deck Rs 19.7 bn in operating costs, p.9; d 6,840 + 1,970 = 8,810 vs 8,814). Net profit Rs 5,949 cr includes minorities; the deck's Rs 52.0 bn (after non-controlling interest Rs 7.5 bn, p.10) is used. Deck over screener: deck figures used throughout.

### Guidance and earnings quality
- **Guidance kept.** Management (call transcript p.9, prepared remarks, speaker not identified): "we are confident of achieving our FY27 revenue growth guidance of the 10% to 12% band" and "we are reasonably confident of meeting our EBITDA margin target of 7.8% for FY27" (the PPM portfolio, per the same passage). Order inflow guide 10-12% for FY27 (call p.8: "we are confident of achieving our order inflow guidance of 10% to 12% for FY27", speaker not identified). Concall summary (S3, not a transcript): FY27 guidance reaffirmed. Raised: none. Cut: none. Withdrawn: none. Group EBITDA margin: no guidance.
- **Working capital guide to be beaten but softening.** CFO P. Ramakrishnan, call p.12: "at a group level, I did talk about that we are going to be below the guidance of 10%", and he says the revenue target for the next six months is "quite a tall ask or steep ask", which may moderate the ratio (words partly paraphrased; the quoted fragments are verbatim).
- **Misses and slips in the last four quarters.** Only FY27 guidance is in the pack; earlier-year guidance rows are not, so a four-quarter count is not possible. Seen: Q1 FY27 revenue growth 7% was below the 10-12% band (Q1 summary); Hyderabad Metro divestment completion moved from 30-Sep-2026 to 31-Dec-2026 (call p.3; guidance_hyderabad_metro_divestment); PPM margin Q2 7.0% is below the 7.8% target, and below the year ago in Q1 (6.95% vs 7.21%, d) and Q2 (7.0% vs 7.3%).
- **Margin story as management tells it.** Transcript p.5, prepared remarks (speaker not identified): "The decline in PPM margin is primarily due to cost pressures in the WET projects that is Water & Effluent Treatment, increased supply chain costs and a higher proportion of projects yet to reach the margin recognition threshold." CFO P. Ramakrishnan, p.17: "if I were to just take out the Water and Effluent Treatment from this portfolio, the margins would have been better by almost 40 to 50 basis points" and "until then, this segment will have some amount of execution pressure and margin pressure" (until claims are converted). Hydrocarbon margin rose from 6.7% to 7.5% (call p.7, prepared remarks). About 60% of the hydrocarbon order book is newly won large orders expected to reach the recognition threshold in Q4 and beyond (concall Plan summary, paraphrase).
- **Earnings quality.** Other income Rs 23.1 bn (+67%) includes a one-time gain on the SWC sale in LTTS; its size is not in the pack (deck p.10). Q1 FY27 other income was Rs 2,377 cr, no lower than Q2's Rs 2,306 cr (screener), so most of the lift is treasury income on Rs 974 bn of cash and investments, not only the one-off. Finance cost fell on non-consolidation of Hyderabad Metro and lower standalone debt (deck p.10); both are one-time shifts that will not recur. Depreciation -5% for the same reason. Operating profit is flat: group EBITDA Rs 68.1 bn to Rs 68.4 bn.
- **Profit vs cash.** H1 reported PAT Rs 93.2 bn vs cash from operations excl. FS Rs 179.9 bn (1.93x, d), but before the working-capital release of Rs 87.2 bn it is Rs 92.7 bn (d), about equal to PAT. Consolidated (A) H1 Rs 57.5 bn is after Rs 158.6 bn of new financing loans (deck p.29).
- **Net debt.** Pack figure Rs 37,411 cr at 31-Mar-26 (debt Rs 125,497 cr less cash Rs 88,086 cr, DB, group incl. Financial Services). A later amount cannot be built: Sep-26 total debt is not in the pack. The company's later dated ratio is net debt / equity 0.33 at 30-Sep-26 vs 0.35 at 31-Mar-26 (deck p.27): direction down; cash up to Rs 105,351 cr (DB) at 30-Sep-26. Gross debt / equity rose to 1.02 from 0.95 on FS borrowings.
- **Receivables.** Not printed as a number. Collections excl. FS Rs 740 bn vs Rs 600 bn a year ago (concall executed actions); gross working capital 48% vs 51.7% in Mar-26 (same). Management says collections are on track in the Middle East despite logistics (transcript p.9).

### Return since the last rebalance
infra: +8.2% (2026-09-16 to 2026-12-03); vs benchmark +1.5 pp; split: benchmark +6.7 pp (d 8.2 - 1.5), sub-sector -10.0 pp, stock-specific +11.4 pp (pack s.3; sum 8.1, rounding). Contribution 0.62 pp. Start close Rs 3,818.0, end Rs 4,129.9 (returns_SCTR_0005.csv). **Stock-specific cause:** the Q2 results of 27-Oct-2026 (record inflow): a news item of 2026-10-28 reports "a 6% jump in L&T's share price" after them, and ICICI Securities upgraded to Buy on 28-Oct-2026 (TP 4,450 from 4,040). Broker CMPs were Rs 3,665 and 3,670 on 28-Oct-2026 (below the 16-Sep close) and Rs 4,111 on 30-Nov-2026 (Motilal Oswal), so most of the rise came after the results; order-win news followed (BESS 25-Nov-2026, AI cluster 23-Nov-2026, corvettes 1-Dec-2026, pack s.8). How much of the 11.4 pp each caused was not tested, so no split is claimed.

### The story
1. **Investment hypothesis.** Management: record inflow, "confident" on 10-12% revenue and 10-12% inflow growth, "reasonably confident" on 7.8% PPM margin (call p.8, p.9, above). Street: ICICI Securities Buy, TP 4,450 (previous 4,040), 2026-10-28; Emkay Buy, TP 4,450, 2026-10-28; Motilal Oswal Buy, TP 4,700, 2026-11-30. Q1 notes: LKP Buy 4,570, JM Financial Buy 4,640, PL Capital Buy 4,425, Motilal 4,400. Workbook: 28 recommendations, buy ratio 0.857 (3 months ago 0.828). Brokers model core EPC margin about 8.0% / 8.4% / 8.6% for FY27-29E (QS BOS, pack s.5) against management's 7.8% PPM target for FY27 and Q2's 7.0%: the definitions may differ (not shown), but if they are alike the street is ahead of management, which is a risk. What has to be true: (a) PPM margin climbs from 7.0% to the 7.8% target as large hydrocarbon and CarbonLite orders cross the recognition threshold from Q4; (b) revenue stays inside 10-12% with Middle East logistics held; (c) NWC stays far below 10% after the Rs 82.9 bn one-off release; (d) WET claims are realised.
2. **Catalysts.** Hyderabad Metro sale closing by 31-Dec-2026 (company guide; slipped once). Q3 FY27 results by 14-Feb-2027 (regulatory deadline): margin, solar inflow, NWC. Defence order conversion "to begin in the third quarter and most likely by year-end" and the AMCA bid (concall Plan summary). EV traction-motor production in Q3 FY27, semiconductor revenue "within the next one to two quarters", AI factory commissioning January 2027 (concall Plan summary; day not given). News since the quarter adds to Q3 inflow: corvettes (Rs 15,000 cr per one item, Rs 100-150 bn per another, 2026-12-01 / 02), BESS Rs 10-25 bn (2026-11-25), AI cluster Rs 25-50 bn (2026-11-23), Bengaluru airport Terminal 2 (value not given, 2026-12-02).
3. **Risks, ranked.** (a) Margin: group 8.7%, PPM 7.0% vs 7.8% target, I&U 5.7%; the number to watch is Q3 PPM margin. (b) Cash reversal: NWC 1.7% vs 4.1% in Mar-26; Q2 release Rs 82.9 bn; H1 operating cash before release Rs 92.7 bn (d). (c) Middle East and solar: Middle East is 40% of the order book (deck p.14); Energy - Green inflow Rs 6,558 cr, -45% (d, vs 11,932; deck p.34) on solar deferrals; revenue deferral expected (concall Negatives). (d) Mega-order concentration: Motilal flags delay or cancellation of large NTPC / Adani / Torrent thermal and HVDC orders (Rs 250 / 230 / 180 bn, QS BOS) as the main inflow risk; Energy - Conventional is 53% of Q2 inflow (d). (e) Earnings quality: PAT growth is other income and finance cost (96%, d). (f) Municipal action: BMC show-cause notice on the Mumbai Coastal Road JV, 2026-10-13 (news).
4. **QS vs marks.** QS 7.3 (previous 7.3, 2026-09-07): MGS 9 (8), RSS 6 (6), BOS 8 (8), BRS 7 (7), NPS 8 (9), NNS 6 (6). Agree: QS flags the same margin, WET and Energy - Green risks (RSS 6, NNS 6). Disagree: MGS rose to 9 on record orders while our marks put the margin KPI at R; QS does not weigh the two straight quarters of year-on-year margin fall. Marks stay rule-based.
5. **Bear case outside the marks.** Profit grows slower than sales: trailing operating profit Rs 36,572 cr vs Rs 34,311 cr a year earlier, +6.6% (d, screener), against trailing sales +11.1% (d 300,904 / 270,723); the screener operating margin has gone 13% to 11% (Sep-25 to Sep-26). The record inflow is one segment (ex Energy - Conventional inflow -10.6%, d). Not in any source: group margin guidance, a quantified recovery path for WET claims, the size of the SWC gain, government share of the order book, and a Q3 margin view from management. A news item of 2026-10-27 says analysts expect margins to improve from Q3 as higher-priced orders replace older contracts; no broker or management source in the pack gives a number for it.

**Profile may be stale (data-centre reorganisation):** the fetch agent flagged the move of the data-centre business under Vyoma.AI Limited and AI compute under LTN Compute Private Limited (concall Plan file, 2026-11-02). The profile's segment list already carries both names and the planned build (about USD 750 mn for 10,000 GPUs, planned not spent), so the profile is current. It does not change the infra thesis: no data-centre revenue is disclosed (dc_revenue not_disclosed) and the spend is a plan. It matters for the ai_dc lens and for capital allocation.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: order-book cover and P/E on 5-year average EPS; cross-check: EV/EBITDA TTM and working-capital days. Not used: P/B and one group multiple (finance and IT arms and a data-centre platform sit inside). Order cover and working-capital days are not computed by code; the cover below is derived.
- Market cap Rs 577,885 cr; price Rs 4,200.00 on 2026-12-02 (workbook); -5.4% from the 52-week high; 1m / 3m / 6m / 1y +8.5% / +5.5% / +6.2% / +3.2%.
- Order cover 2.84x trailing sales (d, above); a year earlier 2.46x (d). The book grew faster (+28%) than sales (+11.1%, d).
- P/E LTM 32.3x; P/E on 5-year average EPS 46.4x (mean EPS FY22-26 Rs 90.51); LTM EPS is 1.43x that average; forward P/E 1y / 2y 27.5x / 23.1x (workbook). P/B 5.29 (not used by the method). Dividend yield 0.9% (screener, 2026-12-09).
- EV/EBITDA TTM 16.82x (EV Rs 615,296 cr = market cap + net debt Rs 37,411 cr at 31-Mar-26; EBITDA Rs 36,572 cr, screener operating profit Dec-25 to Sep-26). This group figure includes L&T Finance, and the screener profit is before the FS finance charge, so it is a cross-check only.
- Questions the numbers raise: what margin does 27.5x forward earnings need? Workbook estimates are FY1 EPS +18.1% and FY2 +40.7% over LTM (consistent with 32.35 / 23.1 = 1.40, d), on FY1 revenue +11.7%; with revenue growing near 11% that needs the group margin to stop falling and recover, while the last two quarters fell 0.9 and 1.3 pp year on year (d). Brokers' TPs are Rs 4,450 and Rs 4,700, +6.0% and +11.9% from Rs 4,200 (d), and rest on sum-of-the-parts (Motilal 25x Dec-28E core EPS; ICICI 30x FY28E, QS BOS).
- Shareholding 2026-11-20 vs 2026-08-31: promoter 0.00% (0.00 pp), MF 19.39% (-0.71 pp), FII 19.21% (+0.08 pp). Street counts above.
- Share count and the stakes in L&T Finance, LTM and LTTS for a sum-of-the-parts: not in pack.

### Data gaps
- Net debt amount (row net_debt not_disclosed); standalone net debt; Sep-26 total debt: not in pack. Group EBITDA margin guidance (row not_disclosed). Group capacity guidance (not disclosed).
- py / pq / pye not disclosed or not printed in the deck: pq for order inflow, order book, revenue, margin, NWC (Q1 FY27 filled from the Q1 summary where marked); international share of the order book (all three); I&U Q1 margin. For net_debt, intl_order_book_share_pct, dc_revenue, dc_order_inflow_book, own_dc_assets_mw there was no basis, so n/d.
- Government share of the order book: not printed. Order book to bill: not printed, not derived.
- Pledge: not_found (blank = none reported; no promoter).
- SWC gain size; WET claim amounts; margin-recovery timing: not in the documents read.
- Guidance history for a four-quarter miss count: not in pack.
- Conflicts shown, not resolved: (1) a news item (2026-10-27, id 108059) says margin "improved to 10% from 8.7%", the reverse of the deck; deck used. (2) Workbook FY26 EPS Rs 126.04 vs FY26 net income Rs 16,084 cr over about 137.6 cr shares (d 577,884.8 / 4,200) = Rs 116.9, and screener FY26 quarterly EPS sums to Rs 116.92 (d: 26.30 + 28.54 + 23.37 + 38.71); the 5-year-average-EPS P/E (46.4x) rests on the workbook series, so that multiple may be overstated or the workbook uses another share base. Not resolved here; flag for the checker. (3) Call date: pack s.4 says 2026-11-02 (summary date); the transcript cover says 27-Oct-2026.
- Screener net profit differs from the workbook on 8 of 8 quarters (minorities, pack s.2); the deck is used.
- DB total debt is FY-end only (31-Mar-26); no half-year debt in the pack.

## Lens: infra
**Role:** held (start weight 7.60%). **Sub-sector:** epc (review group epc).
**Theme fit:** passes the epc inclusion test (the sub-sector `inclusion_test` text is not yet written in the sector file, so the test applied is the revenue share relied on): EPC-led Projects, Products & Manufacturing is 74.1% of Q2 FY27 segment revenue (d 58,391 / 78,750); the three EPC segments (Infrastructure & Utilities, Energy - Conventional, Energy - Green) are 68.5% (d 53,911 / 78,750) (deck p.31). Profile template fit: partly fits (finance, IT, data centre sit inside).
**Rule result:** HOLD-REVIEW because one core KPI is R (ebitda_margin: worse year on year two quarters running, 9.0% vs 9.9% then 8.7% vs 10.0%, d); no second core KPI is R, no hard check fails, no guidance is cut or withdrawn (PPM target kept), no governance event in the pack. **Call: HOLD-REVIEW**
**Why:** orders, order cover, revenue growth and working capital all meet or beat the company's own guide, but the margin has fallen two quarters running and Q2 profit growth came from other income and lower finance cost. **Main worry:** PPM margin of 7.0% against a 7.8% target that needs a step-up in H2, with the Q2 working-capital release unlikely to repeat.
**Next-quarter triggers (from break_signals):**
1. Group EBITDA margin (ebitda_margin, shared yes) below 8.7% in Q3 FY27, or PPM margin (ppm_ebitda_margin_pct, shared no) below the 7.0% of Q2: REVIEW, 14-Feb-2027 (regulatory deadline, Q3 FY27).
2. PPM 7.8% FY27 margin target cut or withdrawn while ebitda_margin is still worse year on year (ebitda_margin, shared yes; rests on a shared KPI, so a portfolio D-item applies): EXIT, 14-Feb-2027 (regulatory deadline).
3. NWC above 4.1% of revenue (the 31-Mar-26 level) at 31-Dec-2026, or H2 cash from operations excl. FS turning negative on a working-capital reversal (nwc_pct_revenue, shared yes; break signal on the Q2 inflow "may not repeat"): REVIEW, 14-Feb-2027 (regulatory deadline).
**Thesis:** proposed (setup quarter). Drivers: (1) order book converting at 10-12% revenue growth (order_book, revenue_growth); (2) PPM margin recovering from 7.0% to the 7.8% target as mega orders pass the recognition threshold (ppm_ebitda_margin_pct, ebitda_margin); (3) NWC staying far below the 10% guide (nwc_pct_revenue); (4) WET claims realised so the I&U margin stops falling (execution_margin). Kill criteria: PPM target cut or withdrawn with ebitda_margin still R; a second core KPI at R; NWC back above 10%; order inflow growth below the 10-12% guide with the book shrinking against trailing sales; a governance event or loss of theme fit.

### NCC (`cycles/2026Q4/cards/NCC.md`, `NCC.json`)

Checker verdict: **pass** (0 issues; `checks/NCC.json`).

# NCC Ltd (NCC): infra HOLD

**Thesis (one line):** Diversified order-book EPC contractor: a Rs 80,167 cr book (3.5x TTM revenue, d 80,167 / 22,928) turns into revenue far ahead of the 8-10% guide (Q2 +32%, H1 +21%) at an 8.5-9% EBITDA margin, but the profit is not yet turning into cash, so collections, retention money and net debt decide whether it holds (status: proposed, setup quarter).
**Quarter in one line:** The numbers were strong (revenue +32% YoY, EBITDA +34%, margin 8.79% inside the guided band) and FY27 guidance was kept; the weak side is the balance sheet: order book down two quarters running, net debt up, cash down, retention money up, while the price fell 7.0% since the last rebalance.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 pass | 1 pass | 1 pass | 1 pass | 1 pass | 1 pass | 1 pass | 1 pass |

Values vs cut-off (pack s.1, workbook 02-Dec-2026): liquidity % of days 96.6102 vs >= 90; Rs 10 lakh as % of average daily traded value 0.2728 vs < 20; as % of least-traded day 1.0128 vs < 50; liquidity overall 1 vs 1 (lookback 31-Aug-2026 to 30-Nov-2026); promoter pledge 3.7779% of promoter holding vs < 39.4469; total pledged 0.876% vs < 17.1442; MF holding 14.3771% vs >= 2.5; default probability (SDP) 0.0599 vs < 0.2; PSU flag 1 (not PSU). Hard checks: none fail, no dedicated review needed. Soft items in the workbook fail comment (context only, not hard checks): 1-year relative-strength score 0.6276 vs cut-off 0.7344 and momentum score 0.5877 vs 0.70165 (bottom-quintile flags); forward EPS-growth and forward P/E fields are blank (nan).

### KPI marks (epc; against the company's own guidance and trend)
Mark rule (config/sectors/infra.yaml): G = met or beat own guidance, or improving YoY and QoQ; A = in line or mixed, helped by one-offs, guidance kept but back-ended into H2; R = missed or cut guidance, or worse YoY two quarters running. n/d = no basis. (d) = derived from cited numbers. Balance-sheet lines are marked against pq and the last year-end (pye) where py is not printed. Where a dated company target is still open (net debt, FY27 year-end), the mark is A, not R; R is used only where the line has worsened on every comparator with no open dated target (retention money).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| **Core epc KPIs (pack s.10)** | | | | | |
| Order inflow (order_inflow) | yes | A | Rs 4,838 cr (Q2 FY27) | py 6,223 (Q2 FY26), -22.3% (d); pq 3,889 (Q1 FY27), +24.4% (d). H1 FY27 8,727 vs H1 FY26 9,881 (d 3,658 + 6,223 from deck p.15), -11.7% (d). FY27 guide Rs 22,000-25,000 cr retained; H1 is 39.7% of the low end (d 8,727 / 22,000); YTD incl. October Rs 11,108 cr is 50.5% (d 11,108 / 22,000; concall Pos). Deck: "order inflow is typically weighted to the second half of the year". FY26 inflow was Rs 31,884 cr (deck p.6), so the FY27 guide is below it. Q1 FY27 was +6.3% YoY (d 3,889 / 3,658), so not two quarters down. | Q2 FY27, deck p.15, p.32, p.6; concall Pos |
| Order book (order_book) | yes | A | Rs 80,167 cr at 30-Sep-26 | +11% YoY (deck p.9, p.10; py not printed in B). pq: B says not disclosed; Rs 81,214 cr at 30-Jun-26 is in the Q1 call summary (pack s.4), so -1.3% QoQ (d). Year-end: B says not disclosed; deck p.17 chart prints Rs 83,004 cr for FY26, so -3.4% vs 31-Mar-26 (d 80,167 / 83,004). Book / TTM revenue 3.50x (d 80,167 / 22,928, pack s.2 sales Dec-25 to Sep-26); concall says about 3.5x. Book-to-bill in Q2 0.82 (d 4,838 / 5,885 execution, deck p.26); H1 0.75 (d 8,727 / 11,564, where 11,564 = 83,004 + 8,727 - 80,167). Up YoY, down two quarters running as execution outruns inflow. Government share and slow-moving share: not in pack. | 30-Sep-26, deck p.10, p.9, p.17, p.26; pack s.4 |
| Revenue growth vs guidance (revenue_growth) | yes | G | +32% YoY consolidated (Q2) | FY27 guide 8-10%, retained; H1 +21% (deck p.12), already above. Revenue Rs 6,042 cr vs py 4,585 (+31.8% d) and pq 5,842 (+3.4% d). Revenue from operations Rs 6,015 cr vs pq 5,812 (+3.5% d) and Q2 FY26 4,543 (screener, +32.4% d; deck does not print it). | Q2 FY27, deck p.12, p.13, p.32 |
| EBITDA margin vs guidance (ebitda_margin) | yes | A | 8.79% consolidated | FY27 guide 8.5-9% retained: Q2 is inside the band. py 8.66% (+13 bps), pq 9.38% (-59 bps, d 9.38 - 8.79). H1 9.08% (deck p.12) is above the band top. Up YoY, down QoQ: mixed. | Q2 FY27, deck p.12 |
| Working capital (nwc_pct_revenue) | yes | A | 28% of turnover, standalone (Rs 5,532 cr) | pq 27%, pye 28% (FY26). Rs 4,887 cr at FY26 to Rs 5,532 cr (+Rs 645 cr, +13.2% d) as turnover grew. Guide: working capital and debt "to improve further and potentially return to the March FY26 level by the end of FY27" (concall summary, speaker not identified): dated target still open, back-ended. Mixed: receivables and unbilled fell, retention grew. | Q2 FY27, deck p.22; pack s.4 |
| Net debt, standalone (net_debt) | yes | A | Rs 2,293 cr at 30-Sep-26 | py 1,958 (Q2 FY26), +17.1% (d); pq 2,008 (Q1 FY27), +14.2% (d); pye not printed. D/E standalone 0.32x vs 0.28x py, 0.31x pq. Guide: back to the Mar-26 level by end FY27 (open). Rising on both comparators; the pack has only one YoY point (no Q1 FY26 figure), so "worse YoY two quarters running" is not shown. Closest core KPI to R. | 30-Sep-26, deck p.22, p.9, p.19 |
| **Other profile KPIs** | | | | | |
| Revenue, total income (revenue_total) | no | G | Rs 6,042 cr | py 4,585 (+31.8% d), pq 5,842 (+3.4% d) | Q2 FY27, deck p.12 |
| Revenue from operations (revenue_from_ops) | no | G | Rs 6,015 cr | pq 5,812 (+3.5% d); py not printed in the deck (screener 4,543 used, +32.4% d) | Q2 FY27, deck p.13; pack s.2 |
| EBITDA (ebitda_consol) | no | A | Rs 528 cr | py 393 (+34.4% d), pq 545 (-3.1% d). Up YoY, down QoQ. | Q2 FY27, deck p.12 |
| EBITDA margin, consolidated (ebitda_margin_consol) | no | A | 8.79% | Same figure and mark as the shared margin row above (duplicate row) | Q2 FY27, deck p.12 |
| PAT, attributable (pat_consol) (profit, low weight) | no | A | Rs 184 cr | py 155 (+18.7% d), pq 216 (-14.8% d). Screener "net profit" Rs 199 cr is total profit incl. minorities (pack s.2); deck figure used. | Q2 FY27, deck p.12 |
| PAT, standalone (pat_standalone) (profit, low weight) | no | A | Rs 163 cr | py 102 (+59.8% d), pq 187 (-12.8% d) | Q2 FY27, deck p.11 |
| EPS (eps) (profit, low weight) | no | A | Rs 2.60 standalone | py 1.62 (+60.5% d; concall summary). pq not printed in the deck. Consolidated Rs 2.93 (deck p.10); screener consolidated Rs 2.94 vs pq 3.45 (-14.8% d) so down QoQ. | Q2 FY27, deck p.9, p.10; pack s.2 |
| Order inflow Q2 (order_inflow_q2) | no | A | Rs 4,838 cr | Same figure and mark as the shared order inflow row (duplicate row) | Q2 FY27, deck p.15 |
| Working capital, turnover basis (wc_pct_turnover) | no | A | 28% | Same figure and mark as the shared working-capital row (duplicate row) | Q2 FY27, deck p.22 |
| Order inflow H1 (order_inflow_h1) | no | A | Rs 8,727 cr | Guide Rs 22,000-25,000 cr: 39.7% of low end at half-year (d); see the order inflow row for the H1 FY26 comparison | H1 FY27, deck p.32 |
| Net debt, consolidated (net_debt_consol) | no | A | Rs 3,887 cr | py 2,711 (+43.4% d), pq 3,513 (+10.6% d), pye 2,815 at 31-Mar-26 (+38.1% d). Worse on every comparator; guide to return to the Mar-26 level by end FY27 is open (same reasoning as standalone). | 30-Sep-26, deck p.20, p.22 |
| Net debt, standalone (net_debt_standalone) | no | A | Rs 2,293 cr | Same figure and mark as the shared net debt row (duplicate row) | 30-Sep-26, deck p.9, p.22 |
| Gross debt, consolidated (gross_debt_consol) | no | A | Rs 4,110 cr | py 2,923 (+40.6% d), pq 4,020 (+2.2% d), pye 3,457 (+18.9% d). Gross less net debt is Rs 223 cr (d 4,110 - 3,887): the cash and similar balances the deck nets off. | 30-Sep-26, deck p.20, p.22 |
| Debt-equity, standalone (de_standalone) | no | A | 0.32x | py 0.28x, pq 0.31x, pye 0.30x (31-Mar-26). Drifting up. | 30-Sep-26, deck p.19, p.22 |
| Trade receivables (trade_receivables) | no | G | Rs 2,697 cr | pq 3,055 (-11.7% d), pye 3,336 (-19.2% d). py not printed. Deck: "Collections improved in Q2, with unbilled revenue and receivables lower than at 30 June." | 30-Sep-26, deck p.23, p.21 |
| Receivable days (receivable_days) | no | G | 53 days | pq 68, pye 73 (FY26). py not printed. | Q2 FY27, deck p.22 |
| Unbilled revenue (unbilled_revenue) | no | A | Rs 7,175 cr | pq 7,414 (-3.2% d), pye 6,675 (+7.5% d). Concall summary gives a year-ago Rs 6,663 cr (concall Exec; +7.7% d); it also prints 7,174, a rounding gap, dropped. Down QoQ, up vs year-end and year-ago. | 30-Sep-26, deck p.23 |
| Retention money (retention_money) | no | R | Rs 2,547 cr | pq 2,396 (+Rs 151 cr, +6.3% d), pye 2,253 (+Rs 294 cr, +13.0% d): up in each period. Concall summary: "Retention money has increased materially and is now about 13.3% of revenue, compared with roughly 8.5% about 1.5 years ago." Guide (no amount, no date): decline over time. Deck: "Retention money continued to build with execution." Not a core KPI, so it does not fire the rule. | 30-Sep-26, deck p.23; pack s.4 (Neg) |
| Mobilisation advances (mobilisation_advances) | no | A | Rs 2,925 cr | pq 3,163 (-7.5% d), pye 3,386 (-13.6% d). Falling advances mean less customer-funded cash; they also unwind as work is done. No guide. Interest-bearing share: see Data gaps. | 30-Sep-26, deck p.23 |
| Operating cash flow H1, standalone (cfo_h1) | no | A | Rs 138 cr | py (379) (H1 FY26). CFO / PAT 0.39 (d 138 / 350, standalone H1 PAT, deck p.24). Better YoY, still well under PAT. Deck: "Cash generation is weighted to the second half of the year." | H1 FY27, deck p.21, p.24 |
| Operating cash flow H1, consolidated (cfo_h1_consol) | no | A | Rs (100) cr | py (1,343) (H1 FY26); FY26 (458) (deck p.21). Still negative against H1 PAT attributable Rs 401 cr (deck p.12). Better YoY, negative in cash. | H1 FY27, deck p.21 |
| Cash and equivalents, standalone (cash_equivalents) | no | A | Rs 178 cr | pq 402 (-55.7% d), pye 585 (-69.6% d). Falling two periods running. Concall Exec: margin money deposits and other balances rose to Rs 740 cr; deck p.23 shows margin money Rs 598 cr (30-Sep-26) vs 607 (30-Jun-26), 613 (31-Mar-26): the two sources disagree, deck figure used. Held at A as the cash line is a level without guidance. | 30-Sep-26, deck p.23 |
| Smart-meter revenue (smart_meter_revenue) | no | A | Rs 253 cr | pq 264 (-4.2% d); py not printed. | Q2 FY27, deck p.13 |
| Pachhwara revenue (pachhwara_revenue) | no | G | Rs 843 cr | pq 715 (+17.9% d); H1 FY27 Rs 1,558 cr vs H1 FY26 1,311 (deck p.27; +18.8% d); H1 PBT Rs 62 cr vs Rs 52 cr | Q2 FY27, deck p.27 |
| Order book mix (order_book_mix) | no | A | Buildings 28%, Transportation 20% | pq 28% Buildings, 20% Transportation (deck p.26 text): flat. No guide; not a performance line. | 30-Sep-26, deck p.26 |
| Meters installed (meters_installed_share) | no | G | about 54% | pq about 45% (30-Jun-26), pye about 38% (31-Mar-26) (deck p.30). Deck p.29 and p.33 say about 50% (about 4 mn of about 8 mn); both shown, see Data gaps. | 30-Sep-26, deck p.30, p.29, p.33 |
| Profit lines from screener (code rows: code_sales, code_other_income, code_interest, code_depreciation, code_pbt, code_net_profit) | no | A | Interest Rs 211 cr, depreciation Rs 75 cr, PBT Rs 270 cr | Interest py 172 (+22.7% d), pq 198 (+6.6% d); depreciation py 57 (+31.6% d), pq 69 (+8.7% d); PBT py 209 (+29.2% d), pq 312 (-13.5% d). Other income: deck gives Rs 27 cr (d 6,042 - 6,015); screener Rs 28 cr, gap small, deck used; 10% of PBT (d 27 / 270). Interest takes 40% of EBITDA (d 211 / 528) vs 44% a year ago (d 172 / 393). | Q2 FY27, quarterly.csv (screener.in, 09-Dec-2026); deck p.12, p.13 |

Marks: of 28 distinct KPI rows (5 more rows repeat a shared KPI): G 7, A 20, R 1, n/d 0; plus one A for the screener profit-line group. Of the six core KPIs: G 1, A 5, R 0.

### Guidance and earnings quality
- **Guidance: kept.** FY27 order inflow Rs 22,000-25,000 cr, revenue growth 8-10%, EBITDA margin 8.5-9%, as given on the Q1 call and repeated on deck p.32. Concall summary (speaker not identified, file dated 10-Nov-2026; deck p.1 says the call was on 06-Nov-2026): "Despite a strong first half, the company left FY27 guidance unchanged, retaining 8% to 10% revenue growth, 8.5% to 9% EBITDA margin, and INR22,000 crore to INR25,000 crore of order inflow." Nothing was raised, cut or withdrawn.
- **The revenue guide looks low against H1.** FY26 revenue from operations Rs 20,823 cr (deck p.6); H1 FY27 Rs 11,827 cr (deck p.17); H1 FY26 Rs 9,722 cr (deck p.32), so H2 FY26 was Rs 11,101 cr (d). A full-year 8-10% growth means FY27 Rs 22,489-22,905 cr (d), i.e. H2 FY27 of Rs 10,662-11,078 cr (d), which is 4.0% to 0.2% below H2 FY26 (d). So the guide implies a flat to lower H2, while the concall says management hopes to exceed it (profile, concall Pos). Margin: H1 9.08% (deck p.12) is above the 8.5-9% guide; Q2 is inside it.
- **Misses in the last 4 quarters:** none found in the pack. Earlier guidance is not in the pack (setup quarter). One guide with a base problem: finance cost guided at around 9.21% of sales, with a similar run-rate of roughly Rs 166 cr a quarter expected into H2 (paraphrase of Plan_NCC_Q2FY27 json): screener consolidated interest is Rs 211 cr in Q2 and Rs 198 cr in Q1, and 166 is 2.8% of consolidated sales (d 166 / 6,015), not 9.21%. The base of the guide (standalone or consolidated, which cost line) is not stated; not resolved.
- **Capex guide, two figures:** FY27 cash capex Rs 500 cr "reaffirmed" with H2 about Rs 250 cr after Rs 253 cr in H1 (concall Plan). Deck p.33 prints H1 FY27 capital expenditure Rs 388 cr (Q1 Rs 170 cr, so Q2 Rs 218 cr, d). Using the deck number as the rule requires, 388 + 250 = Rs 638 cr (d) for the year against Rs 500 cr, or 77.6% of the guide used by September (d 388 / 500). Basis (cash vs accrual, consolidated vs standalone) is not stated. This is a possible guide overshoot, not yet a miss.
- **One-offs, other income, depreciation, tax:** other income Rs 27 cr is 10% of PBT (d), small. PBT of Rs 270 cr is stated "before exceptional items" (concall Exec). Depreciation is guided to rise in Q3 and Q4 as the TBM and mining flow through, at a ratio of "1.48%" (concall Plan); depreciation was already +31.6% YoY (d). Profit is low weight.
- **Profit vs operating cash flow:** standalone H1 CFO Rs 138 cr vs PAT Rs 350 cr, 0.39x (d); consolidated H1 CFO Rs (100) cr vs PAT attributable Rs 401 cr; consolidated FY26 CFO Rs (458) cr (deck p.21; workbook prints (459), gap small, deck used) vs FY26 PAT Rs 675 cr (workbook). The deck's own earnings-quality slide shows standalone CFO above PAT in each of FY22-FY26 (deck p.24); the consolidated figures do not show that. The cause of the gap between standalone and consolidated CFO is not in the pack.
- **Net debt direction: up.** Consolidated Rs 2,815 cr (31-Mar-26) to Rs 3,513 cr (30-Jun-26) to Rs 3,887 cr (30-Sep-26) (deck p.20, p.22); standalone Rs 2,008 cr to Rs 2,293 cr in the quarter. Gross debt consolidated +18.9% since March (d). This card uses the deck's 30-Sep-26 figures, not the FY-end Rs 558 cr in pack C (see What the price assumes).
- **Receivables / working capital:** receivables Rs 2,697 cr (from 3,055), days 53 (from 68), unbilled Rs 7,175 cr (from 7,414): better. Retention Rs 2,547 cr, 13.3% of revenue (up from 8.5% about 1.5 years ago), and cash Rs 178 cr (from 402): worse. Government exposure: JJM receipts about Rs 1,720 cr in H1, JJM backlog excluding O&M Rs 5,412 cr, legacy JJM portfolio about Rs 3,200 cr to be substantially complete by Mar-27, Vizag land receivable Rs 270 cr due by end of Q4 FY27 (concall Pos / Plan). Hyderabad investment property Rs 107 cr before the NCLT, timing uncertain (concall Neg).

### Return since the last rebalance
-7.0% (16-Sep-2026 to 03-Dec-2026), 13.7 pp below the benchmark (pack s.3, infra_tracker returns_SCTR_0005.csv). Split (pack s.3 and (d)): benchmark +6.7 pp (d -7.0 + 13.7), sub-sector -8.9 pp, stock-specific -4.8 pp. Contribution to the portfolio -0.46 pp.
**Cause of the stock-specific part: no cause found.** Dated items in the window all point the other way: order wins of Rs 10.76 bn (28-29-Sep-2026, shares +2.7-3.0%) and Rs 12.86 bn (08-09-Oct-2026, +3.6%); October orders Rs 31.48 bn (02-Nov-2026, +3.41%); results on 05-Nov-2026 (shares +2% on 06-Nov-2026) (news, pack s.8). ICICI Direct kept Hold with TP Rs 150 on 11-Nov-2026 (CMP Rs 137). The news themes list no negative company event (QS NNS 10). Price moves in the workbook: 1m +12.2%, 3m -12.3%, 6m -12.8%, 1y -25.1%; close Rs 128.45 on 02-Dec-2026, 25.7% below the 52-week high. FII holding fell 0.84 pp from 31-Aug-2026 to 20-Nov-2026; no cause is in the pack and no link is claimed.

### The story
1. **Investment hypothesis.**
   - Management (concall summary, file dated 10-Nov-2026; speaker not identified): strong execution, cautious near-term stance; the summary lists execution frictions "funding, approvals, land availability, utility shifting, and billing milestones" as the pressure points. Guidance kept despite a strong first half; the concall summary says management "expressed hopes of exceeding" the growth outlook (concall Pos). Prospective bid pipeline of roughly Rs 2.5 lakh crore (concall Pos).
   - Street: ICICI Direct 11-Nov-2026, Hold, TP Rs 150, valued at 11x FY28E EPS, CMP Rs 137 (pack s.6); PL Capital Buy, TP Rs 195 (Q1 FY27 report, date not in pack). Against the Rs 128.45 close the upside is 16.8% and 51.8% (d 150 / 128.45; 195 / 128.45). News of 02-Nov-2026 quotes a median target of Rs 195 and a Buy rating. Buy ratio 0.8 across 10 recommendations (3 months ago 0.636).
   - What has to be true: H2 inflow must reach Rs 13,273-16,273 cr to meet the guide (d 22,000 - 8,727; 25,000 - 8,727), of which Rs 2,381 cr is already in October (d 11,108 - 8,727), given the book is shrinking; collections and retention release must turn operating cash flow positive after the Rs (100) cr consolidated H1; net debt must fall back toward the Mar-26 level by end FY27; the margin must stay inside 8.5-9% while depreciation and finance cost rise.
2. **Catalysts.** Q3 FY27 results (regulatory deadline 14-Feb-2027); Q4 / FY27 results with the half-yearly cash-flow statement (regulatory deadline 30-May-2027); Vizag Rs 270 cr receivable "fully recovered by the end of Q4" (31-Mar-2027, concall Plan); JJM legacy portfolio substantially complete by Mar-2027 (concall Plan); H2-weighted order inflow (deck p.32); smart-meter installation progress (about 54% by deck p.30) and TBM operations at the GMLR tunnel, which started in Q2 (deck p.33).
3. **Risks, ranked, each with its number.**
   - (a) Cash conversion: consolidated H1 CFO Rs (100) cr vs PAT Rs 401 cr; standalone 0.39x (d).
   - (b) Retention money: Rs 2,547 cr, 13.3% of revenue vs 8.5% about 1.5 years ago, with clauses "as high as 20%" in some electrical and road contracts (concall Neg / Exec summary wording).
   - (c) Leverage and liquidity: consolidated net debt +38.1% since March (d); standalone cash Rs 178 cr; finance cost about Rs 166 cr a quarter guided.
   - (d) Order book shrinking: -3.4% since March (d); Q2 inflow -22.3% YoY (d).
   - (e) Hyderabad Rs 107 cr property before the NCLT; Amrapali and Jharkhand mining may need extra FY28 capex (concall Plan).
   - (f) BharatNet is a fixed-price contract exposed to input-cost pressure (Q1 call summary, pack s.4).
4. **QS vs our marks.** QS 7.3 (previous 7.2, as of 01-Dec-2026): MGS 7 (7), RSS 6 (5), BOS 6 (7), BRS 7 (7), NPS 8 (7), NNS 10 (10). They mostly agree: QS and our marks both see strong execution with a working-capital weakness; QS RSS lists the retention money, cash fall and debt rise that we mark. They differ on tone: QS NNS is the top score (no negative news) and NPS is 8 while our card carries an R on retention money and rising net debt; QS BOS fell to 6 on the Hold rating. Marks stay rule-based.
5. **Bear case the marks do not capture; gaps in the sources.** (i) The two marks that show strength (revenue, margin) are earnings; the cash lines are not, and our core mark for net debt is A only because the dated target is still open; if the Mar-26 level is not reached by end FY27 the rule gives a second R. (ii) The deck headlines unbilled revenue and receivables as better, but unbilled revenue is 7.5% above the year-end (d) and retention is building, so part of the receivable fall may only be a shift in bucket; the pack does not say. (iii) Order inflow of Rs 8,727 cr in H1 is 11.7% below H1 FY26 (d). (iv) **Profile may be stale (MoA change):** the Board approved wider MoA objects (technology services, digital infrastructure such as smart cities, toll management, CCTV, drones; news 05-Nov-2026) and the concall lists smart meters and TBM-based tunnelling as new businesses. It does not change the thesis today: construction is 82% of Q2 revenue from operations (d 4,917 / 6,015, deck p.13) and no revenue from the new objects is reported. It does widen what the company may bid for, so the theme-fit test should be re-run if a non-construction revenue line appears. (v) Promoter holding is 23.19% (+0.10 pp) and pledge only 0.88%; no governance event in the pack.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: order-book cover and P/E on 5-year average EPS; cross-check: EV/EBITDA (TTM) and working-capital days. Not used: P/B (asset-light contractor), P/E LTM alone without a cash-conversion check. Mining stake shown as a part (SOTP), peer multiple not applied here.
- Workbook 02-Dec-2026 (pack C): market cap Rs 8,064.7 cr; P/E LTM 11.06x; **P/E on 5-year average EPS 12.8x** (mean EPS FY22-26 Rs 10.0334); LTM EPS Rs 11.6177 is 1.158x the 5-year average; P/B 1.02x; dividend yield 1.78% (screener, 09-Dec-2026); forward P/E not available (nan). **Order-book cover 3.50x** TTM revenue (d 80,167 / 22,928); the code does not compute it.
- **EV/EBITDA, two net-debt figures.** Pack C: net debt Rs 557.5 cr at 31-Mar-2026 (DB debt 3,457 less cash and short-term investments 2,899), EV Rs 8,622.2 cr, EV/EBITDA TTM 4.19x on TTM EBITDA Rs 2,059 cr (Dec 2025 to Sep 2026). The company's later dated figure is the deck's consolidated net debt Rs 3,887 cr at 30-Sep-2026: EV Rs 11,951.7 cr (d 8,064.7 + 3,887) and 5.80x (d 11,951.7 / 2,059). The two net-debt figures differ by Rs 3,329 cr (d 3,887 - 557.5) because the DB counts cash and short-term investments of Rs 2,956.81 cr at 30-Sep-2026 (pack B, code_cash_st_investments) while the deck's net debt leaves only Rs 223 cr (d 4,110 - 3,887) of cash against gross debt. The cause (definition of cash, deposits, investments) is not in the pack, so both are shown. This card reads the multiple on the deck figure, 5.80x, as the later company number.
- What the numbers raise as questions: at 12.8x the 5-year average EPS the price assumes earnings stay near LTM (11.62) rather than keep rising; ICICI Direct's 11x on FY28E EPS implies about Rs 13.6 EPS (d 150 / 11), 17.4% above LTM (d 13.64 / 11.6177). Does that growth need the order book to stop shrinking? And a P/E below 12x on profit that is not yet matched by operating cash flow (H1 consolidated CFO Rs (100) cr, FY26 Rs (458) cr): is the market discounting the cash gap, so that the multiple rises only if CFO catches up? On guidance, the 8-10% revenue guide implies a flat-to-lower H2 (above), which the street (workbook FY1 revenue growth estimate 12.584) is already ahead of: a street above management guidance is a risk if H2 execution slips.
- Mining stake (SOTP part): NCC share of Pachhwara FY26 PBT is about Rs 55 cr (d 51% x 107), against TTM net income Rs 729.16 cr (workbook; pre-tax vs after-tax, so indicative only). Mining profit after tax and a multiple are needed and are not in the pack.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 23.19% (+0.10 pp), MF 14.38% (+0.24 pp), FII 10.45% (-0.84 pp), pledged 0.88%. Street: 10 recommendations, buy ratio 0.8.

### Data gaps
- Order book: pq (30-Jun-26) and pye are "not disclosed" in row B; the card uses Rs 81,214 cr from the Q1 call summary (pack s.4) and Rs 83,004 cr from deck p.17. Row B py is also "not disclosed" (only +11% is printed). Government share and slow-moving share of the book: not in the pack.
- Rows with py not printed: revenue_from_ops (screener used), trade_receivables, receivable_days, unbilled_revenue, retention_money, mobilisation_advances, cash_equivalents, smart_meter_revenue, pachhwara_revenue (Q2 FY26), order_book_mix, meters_installed_share, order_inflow_h1, wc_pct_turnover. These are marked on pq and pye, which are filled. net_debt_standalone has no pye. Q1 FY26 net debt (needed for a second YoY point) is not in the pack.
- Conflicts shown, deck used: H1 capex Rs 388 cr (deck p.33) vs Rs 253 cr (concall Plan); meters installed about 54% (deck p.30) vs 50% (deck p.29, p.33); H1 consolidated PAT Rs 401 cr (deck p.12 table) vs Rs 428 cr (deck p.12 text), the profile's 401 is the settled figure; H1 margin 9.08% (deck p.12) vs "8.7%" and "Q1 FY27: 9.08%" on deck p.32 (Q1 was 9.38% per p.12); interest-bearing share of mobilisation advances at 30-Sep-26 is 0% on deck p.23 vs 53% in the concall summary (deck figure taken, 0% looks like a print issue; no mark rests on it); margin money Rs 598 cr (deck p.23) vs Rs 740 cr "margin money deposits and other balances" (concall Exec; different scope possible). Small gaps dropped: cash June 402 (deck) vs 404 (concall); unbilled 7,175 vs 7,174; screener other income 28 vs deck 27; Q2 FY26 standalone order inflow 6,233 (deck p.14) vs consolidated 6,223 (deck p.15, used).
- Finance-cost guide (Rs 166 cr, 9.21% of sales) does not tie to any cost line in the pack; its base is not stated.
- Net debt in pack C is FY-end (31-Mar-2026, DB basis); the deck's 30-Sep-2026 figure is used and both multiples are shown.
- Share count: not stated in the pack (implied about 62.8 crore, d 184 / 2.93, profile). No dividend guidance, no smart-meter installation target (not_disclosed rows). First thesis of the system: no register, previous card or decision log exists.

## Lens: infra
**Role:** held (start weight 6.54%). **Sub-sector:** epc (review group epc).
**Theme fit:** passes the epc sub-sector test as written in the sub-sector definition (EPC and construction, GICS Construction & Engineering); config/sectors/infra.yaml has no written inclusion_test for epc yet. Construction is about 82% of Q2 FY27 consolidated revenue from operations (d 4,917 / 6,015, deck p.13); mining (MDO) 14%, smart metering 4.2%, tunnels JV 4.2%, real estate 0.7% (d, deck p.13).
**Rule result:** HOLD because none of the HOLD-REVIEW or EXIT lines fire: no core KPI is R (core marks: G 1, A 5, R 0), no hard check fails, no governance event, theme fit holds, first cycle so no earlier watch items. **Call: HOLD**
**Why:** revenue and margin are at or above guidance, guidance is kept, and collections improved in Q2.
**Main worry:** profit is not turning into cash (consolidated H1 CFO Rs (100) cr) while consolidated net debt is up 38.1% since March (d), cash is Rs 178 cr, retention money is at 13.3% of revenue and the order book has shrunk two quarters running; net debt is the core KPI closest to R.
**Next-quarter triggers (from break_signals):**
1. Net debt and cash, `net_debt` (with `gross_debt_consol` and `cash_equivalents` as detail), shared yes: Q3 FY27 standalone net debt above Rs 2,293 cr (Q2), or standalone cash below Rs 178 cr, or consolidated gross debt above Rs 4,110 cr -> REVIEW. Date: 14-Feb-2027 (regulatory deadline). Rests on a shared KPI, so the portfolio stage can raise a D-item.
2. Year-end debt and working-capital guide, `net_debt` and `nwc_pct_revenue`, shared yes: consolidated net debt at 31-Mar-2027 above the Mar-26 level of Rs 2,815 cr (the "return to the March FY26 level by the end of FY27" guide missed) while NWC is above 28% of turnover -> EXIT (two core KPIs R under the rule). Date: 30-May-2027 (regulatory deadline for Q4 / year-end FY27). Rests on shared KPIs.
3. Cash conversion and retention, `cfo_h1_consol` (FY27 full-year row to follow) and `retention_money`, shared no: FY27 consolidated operating cash flow still negative, or standalone CFO below standalone PAT, or retention money above Rs 2,547 cr / 13.3% of revenue at Q3 -> REVIEW. Dates: retention at Q3 FY27, 14-Feb-2027 (regulatory deadline); cash flow with Q4 / year-end FY27 results, 30-May-2027 (regulatory deadline).
**Thesis:** status proposed. Drivers: (1) order inflow and book keep the book near 3.5x revenue: FY27 inflow Rs 22,000-25,000 cr, H2 weighted (`order_inflow`, `order_book`); (2) revenue and margin stay at or above the 8-10% growth and 8.5-9% margin guides (`revenue_growth`, `ebitda_margin`); (3) working capital and debt return to the Mar-26 level by end FY27, with CFO above PAT (`nwc_pct_revenue`, `net_debt`, `cfo_h1_consol`); (4) the non-core parts (Pachhwara, smart meters) add earnings without absorbing cash (`pachhwara_revenue`, `smart_meter_revenue`). Kill criteria: FY27 order-inflow guide cut or FY27 inflow below Rs 22,000 cr; EBITDA margin below 8.5% for two quarters; net debt above the Mar-26 level of Rs 2,815 cr at 31-Mar-2027 with NWC above 28%; CFO below PAT again in FY27; any non-construction objects of the new MoA becoming a material revenue line without passing the theme test.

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

## Lens: infra
**Role:** held (start weight 5.93%). **Sub-sector:** epc (review group epc).
**Theme fit:** passes the sub-sector inclusion test (EPC and construction: power T&D EPC). Transmission EPC is ~65% of the order book, with distribution 7% and FGD 7% (EPC-type work) and TBCB assets 4%, smart metering 14%, data centres 3% (PPT p.10). Revenue share by segment is not in the deck, so the order-book share is relied on. The config has no written inclusion test for epc; the sub-sector definition was used.
**Rule result:** HOLD because no core KPI is R (revenue growth G, EBITDA margin G, net debt G; order inflow, order book and working capital n/d), all hard checks pass, theme fit holds and there is no governance event. **Call: HOLD**
**Why:** revenue +31.4% YoY and consolidated margin up 3.18 pp (d) with a debt-free balance sheet and an order book at 2.79x TTM revenue (d). **Main worry:** three of the six core KPIs cannot be graded (no concall, no prior-period inflow or order book), and contract assets grew Rs 3,380 Mn (d) in H1 while the standalone margin slipped to 13.45%.
**Next-quarter triggers (from break_signals):**
1. Standalone core EBITDA margin below 13% in Q3 FY27 (guided band 13-14%; Q2 13.45%); KPI `core_ebitda_margin_standalone`, shared no; reported by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. J&K AMI 2 installation not complete within Q3 FY27 (guidance PPT p.15), or portfolio installation still below 100% at FY27 end; KPI `ami_install_pct`, shared no; Q3 FY27 results by 14-Feb-2027 and year-end by 30-May-2027 (regulatory deadlines) -> REVIEW.
3. Other current assets (contract assets) above 23,808 Mn (d, a repeat of the H1 build: 20,428 + 3,380) at 31-Mar-2027; no kpi_id row (nearest `nwc_pct_revenue`, shared yes); next balance sheet with Q4 FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (setup quarter). Drivers: (1) order book conversion (`order_book`, `order_inflow`; Rs 101,000 Mn, Rs 15,284 Mn Q2 inflow); (2) execution at the guided margin (`core_ebitda_margin_standalone` 13.45%, `revenue_growth` +31.4%); (3) contract assets turning into billing (balance sheet, Rs 20,428 Mn); (4) AMI to 100% by end FY27 (`ami_install_pct` 85%). Kill criteria: two core KPIs R; standalone margin below 13% for two quarters running with the band cut or withdrawn; contract assets rising again with receivables rising and no billing; a governance event. Proposed new thesis: none needed.

