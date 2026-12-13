# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `electrical_equipment`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: heavy_electrical, capital_goods. Holdings in this group: CGPOWER, ENRIN, SIEMENS. Universe names: 21.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| capital_goods | 1 | POWERICA | eligible | 55.3 | True |  |
| capital_goods | 2 | ELECON | eligible | 54.8 | True |  |
| capital_goods | 3 | KIRLOSENG | eligible | 44.4 | False |  |
| capital_goods | 4 | CUMMINSIND | eligible | 39.2 | False |  |
| capital_goods | 5 | THERMAX | eligible | 32.9 | False |  |
| heavy_electrical | 1 | TDPOWERSYS | eligible | 66.4 | True |  |
| heavy_electrical | 2 | GVT&D | eligible | 65.3 | True |  |
| heavy_electrical | 3 | QPOWER | eligible | 62.9 | False |  |
| heavy_electrical | 4 | POWERINDIA | eligible | 60.3 | False |  |
| heavy_electrical | 5 | BHEL | eligible | 57.7 | False |  |
| heavy_electrical | 6 | TARIL | override | 50.7 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| heavy_electrical | 7 | ABB | eligible | 49.8 | False |  |
| heavy_electrical | 8 | ATLANTAELE | eligible | 48.9 | False |  |
| heavy_electrical | 9 | VOLTAMP | eligible | 48.5 | False |  |
| heavy_electrical | 10 | SHILCTECH | override | 44.6 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| heavy_electrical | 11 | SCHNEIDER | eligible | 40.5 | False |  |
| heavy_electrical | 12 | TRITURBINE | eligible | 34.2 | False |  |
| heavy_electrical |  | KANOHAR | blocked | 44.7 | False | BLOCKED: fails liquidity_check_pass (liq_perc_days 76.27 vs cut-off 90) |

## 2. Sub-sector `heavy_electrical`: Heavy electrical and T&D equipment (transformers, switchgear, HVDC, motors, turbines)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_inflow` (shared): Order inflow: YoY growth; large orders; export share
- `order_book` (shared): Order book and book-to-bill: order book / TTM revenue; growth
- `revenue_growth` (shared): Revenue execution: revenue growth vs the order book and guidance
- `ebitda_margin` (shared): EBITDA margin: vs guided band and the previous year; mix and commodity effects
- `capacity_expansion` (shared): Capacity expansion: new capacity on schedule (transformers, HVDC, etc.)
- `working_capital_days` (shared): Working capital: net working capital days; advances

Nudge questions: Separate the domestic T&D cycle from exports and from the data-centre demand (the same names sit in AI & DC). | Siemens / Siemens Energy: check demerger effects before comparing YoY. | Are margins peaking? Look for pricing commentary and the lead time of new orders.

Macro indicators listed: aggregate order inflow of the sub-sector (bottom-up); CEA transmission capex plan; transformer lead times (broker/industry); copper and CRGO steel prices

### Sub-sector note (`config/subsector_notes/infra/heavy_electrical.md`; lasting; items marked proposed are not yet approved)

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

### Workbook 1: members (16) and peer table of the shared KPIs (`heavy_electrical/peer_table.csv`, 90 rows)

Members: CGPOWER (held); ENRIN (held); SIEMENS (held); ABB (eligible); ATLANTAELE (eligible); BHEL (eligible); GVT&D (eligible); KANOHAR (blocked); POWERINDIA (eligible); QPOWER (eligible); SCHNEIDER (eligible); SHILCTECH (override); TARIL (override); TDPOWERSYS (eligible); TRITURBINE (eligible); VOLTAMP (eligible)

**Banners (print each, unchanged, on every line that mentions the name):**

- SHILCTECH: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- TARIL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- KANOHAR: BLOCKED: fails liquidity_check_pass (liq_perc_days 76.27 vs cut-off 90)

**capacity_expansion**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 10,000 | MVA | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.2 | 2026-10-25 | ok | T3 Bhopal +10,000 MVA to 75,000 MVA in 12-15 months; Announced 10,000 MVA T3 addition; no year-ago o |
| ENRIN | held | Q2 FY27 | 20.6 | Rs bn | not stated |  | ENRIN/screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-11-27 | ok | Ujjain new transformer factory investment; Kalwa and CSN ongoing expansions Rs 7.4 bn; new investmen |
| SIEMENS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-25 | not_disclosed | No capacity figure; deck p.7 and p.21 say capacity expansion and localization are on track (qualitat |
| ABB | eligible | Q2 FY27 | $60 million | USD | not stated |  | ABB/screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-20 | ok | listed-entity part of USD 75 million plan; construction 8 to 10 quarters, completion from end-2026 t |
| ATLANTAELE | eligible | Q2 FY27 | 5,000 | MVA | not stated |  | ATLANTAELE/concall/Q2FY27/Plan_ATLANTAELE_Q2FY27_6aef69 | 2026-11-06 | ok | Planned IDT facility adds around 5,000 MVA; commissioning targeted before end Q3 FY27 (plan, not yet |
| BHEL | eligible | H1 FY27 | 2,260 | MW | not stated |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-14 | definition_changed | deck prints only the H1 FY27 total; no Q2-only capacity figure |
| GVT&D | eligible | Q2 FY27 | 10 | Rs bn | not stated |  | GVT&D/concall/Q2FY27/Pos_GVT&D_Q2FY27_6aecc67cbf0d3c9c4 | 2026-11-05 | ok | roughly INR10 billion programme, about 20% incurred; over 90% to existing plants; Rs 10 bn expansion |
| POWERINDIA | eligible | Q2 FY27 | Majority of capex will c |  | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-12 | ok | Qualitative: majority of capex will complete by 2028 (p.9); no MW or GVA printed |
| QPOWER | eligible | Q2 FY27 | 4 | GW | not stated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-01 | ok | Endoks Turkey PCS facility, approximately 4 GW; manufacturing started in October per p.6; on-schedul |
| SCHNEIDER | eligible | Q2 FY27 | 211 | Rs cr | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | KMVC capex to raise vacuum interrupter and breaker capacity; Capex amount for the quarter only; no c |
| SHILCTECH | override (banner) | Q2 FY27 | 6,500 | MVA | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-28 | ok | Additional capacity expected online by April 2027; on track (p16) |
| TARIL | override (banner) | Q2 FY27 | 35,000 | MVA | not stated |  | TARIL/concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce | 2026-10-21 | ok | Changodar expansion adds about 35,000 MVA, near completion; commercial production around Diwali (dec |
| TDPOWERSYS | eligible | Q2 FY27 | calendar Q1 of 2028 | as printed | not stated |  | TDPOWERSYS/screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-13 | ok | target date for fourth (Siemens Energy) plant per management; no capacity figure printed; Text item; |
| TRITURBINE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no capacity figure or schedule |
| VOLTAMP | eligible | Q2 FY27 | 6,000 | MVA | not stated |  | VOLTAMP/broker/Q2FY27/Main_VOLTAMP_Q2FY27_d37ec367f6834: p.1 | 2026-11-20 | ok | Jarod plant from Q3FY27 adds 6,000 MVA on annual basis; broker expectation, not company guidance |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 14.2 | % | consolidated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.4 | 2026-10-25 | ok | copied from K03 (same item); Same as consolidated_ebitda_margin |
| ENRIN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-27 | not_disclosed | searched deck and concall; both report FY26 only |
| SIEMENS | held | Q2 FY27 | 11.0% | % | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | EBITDA margin 3M Sep 2026 (12.8% prior year); pq from CFO sentence: margin from 9.2% in Q1 to 11% in |
| ABB | eligible | Q3 CY26 (Q2 FY27) | 14.8 | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | EBITDA %, Q3 CY2026 column |
| ATLANTAELE | eligible | Q2 FY27 | 15.3% | % | consolidated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-31 | ok | Q2 FY26 17.3% on same page |
| BHEL | eligible | Q2 FY27 | 13.4% | % | standalone |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-14 | ok |  |
| GVT&D | eligible | Q2 FY27 | 27.1 | % | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | ok | SHARED; same as K06; Same printed line as ebitda_margin_quarter |
| POWERINDIA | eligible | Q2 FY27 | 16.5% | % | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | Same figure as op_ebitda_margin; Q2 FY26 was 15.9% |
| QPOWER | eligible | Q2 FY27 | 28.6% | % | consolidated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-01 | ok | EBITDA margin on total income; SHARED line |
| SCHNEIDER | eligible | Q2 FY27 | 8.4% | % | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | ok | EBITDA margin; EBIT margin 7.2% (K06); Q1 FY27 EBITDA margin not printed in pack |
| SHILCTECH | override (banner) | Q2 FY27 | 20.8% | % | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-28 | ok | EBITDA percent excluding OI and EI |
| TARIL | override (banner) | Q2 FY27 | 16.1% | % | standalone |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | ok | standalone EBITDA margin |
| TDPOWERSYS | eligible | Q2 FY27 | 20.64% | % | consolidated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | ok | H1 FY27 19.94% also on p.30; Q1 FY27 not printed |
| TRITURBINE | eligible | Q2 FY27 | 17.5% | % | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-11 | ok | Q2 FY26 printed as 26.3%; H1 FY27 17.7% not used |
| VOLTAMP | eligible | Q2 FY27 | 15.5% | % | consolidated |  | VOLTAMP/broker/Q2FY27/Main_VOLTAMP_Q2FY27_d37ec367f6834: p.2 | 2026-11-20 | ok | same figure as K04; EBIDTA margin line |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 236 | Rs bn | consolidated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.1 | 2026-10-25 | ok | closing order book, +58% YoY; Exhibit 1 values printed in INR m (same as consolidated_order_book); E |
| ENRIN | held | Q2 FY27 | 203.6 | Rs bn | not stated |  | ENRIN/screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | ok | SHARED; copied from K01 (same item); p.9 footnote dates it 30 Sep 2026; py is the FY25 year-end back |
| SIEMENS | held | Q2 FY27 | 470.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Same item as K04 order backlog at 30 Sep 2026; copied; Q1 FY27 (30 Jun 2026) order book not printed; |
| ABB | eligible | Q2 FY27 | 12,927 | Rs cr | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | copied from order_backlog (same figure); book-to-bill not printed |
| ATLANTAELE | eligible | 30 Sep 2026 | 3,196.97 | Rs cr | not stated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-10-31 | ok | Chairman letter; p.9 prints 3,197 and 3,117 at 30 Jun 2026 |
| BHEL | eligible | 30-Sep-26 | 2,57,571 | Rs cr | not stated |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-14 | ok |  |
| GVT&D | eligible | Q2 FY27 | 214,432 | Rs mn | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | ok | SHARED; copied from K05 (same item); pq printed in Rs bn on page 4 (not converted); year-ago backlog |
| POWERINDIA | eligible | Q2 FY27 | 33,335.4 | Rs Crs | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-12 | ok | Copied from obl |
| QPOWER | eligible | as on date (Nov 26) | 2,010 | Rs cr | consolidated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-01 | ok | printed as approx. Rs 2,010 cr; concall says excludes WinWin Speciality |
| SCHNEIDER | eligible | Q2 FY27 | 2701 | Rs cr | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | copied from K03 (same item); backlog at Sep-26, +49.6% YoY; Only YoY growth (49.6%) printed; no year |
| SHILCTECH | override (banner) | Q2 FY27 | 550 | INR crore | not stated |  | SHILCTECH/concall/Q2FY27/Plan_SHILCTECH_Q2FY27_6aeaa91e | 2026-11-03 | ok | Order book above INR550 crore (concall summary); book-to-bill not printed |
| TARIL | override (banner) | 30.09.2026 | 7,237 | INR cr | not stated |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-13 | ok | deck p.6 also prints as on Sept 30, 2026 |
| TDPOWERSYS | eligible | 30 Sep 2026 | 23,187 | Rs mn | not stated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-12 | ok | also on p.29 total; 30 Sep 2025 and 30 Jun 2026 order book not printed; searched deck and concall |
| TRITURBINE | eligible | 30-Sep-26 | 24,529 | Rs mn | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11-11 | ok | closing order book, same figure as K02; book-to-bill not printed |
| VOLTAMP | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched broker report; no deck or concall in pack |

**order_inflow**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 78% | % YoY | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.1 | 2026-10-25 | ok | consolidated order inflow growth; inflow Rs 85 bn (K09); power systems +137%; YoY growth of order in |
| ENRIN | held | FY26 | 145.8 | Rs bn | not stated |  | ENRIN/screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | ok | SHARED; FY25 131.1; pq empty: full-year line, no prior-quarter column printed |
| SIEMENS | held | Q2 FY27 | 62.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Order inflow = new orders 3M Sep 2026, +37.8% YoY; Q1 FY27 group new orders not printed; searched de |
| ABB | eligible | Q2 FY27 | +56% | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | total orders YoY, Q3 CY2026; base orders +43% (concall p.4) |
| ATLANTAELE | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; order inflow not printed; order book 3,197 at Sep-26 vs 2,069 at Sep-25 ( |
| BHEL | eligible | Q2 FY27 | ~4,000 | Rs crore | not stated |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-14 | ok | orders in Q2 FY27, approximate; H1 FY27 ~Rs. 30,000 crore (same page) |
| GVT&D | eligible | Q2 FY27 | 24,381 | Rs mn | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | ok | SHARED; YoY +52% per concall overview file; Same printed line as order_intake_quarter |
| POWERINDIA | eligible | Q2 FY27 | 4,120.8 | Rs Crs | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | YoY +85.9%; concall: order intake ex-HVDC +85.9% in Q2 |
| QPOWER | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no quarterly order inflow printed; order book Rs 2,010 cr (order_book); c |
| SCHNEIDER | eligible | Q2 FY27 | 50.9% | % YoY | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | Q2 orders Rs 1265 cr (K01); H1 orders +24.7% YoY; Only YoY growth (50.9%) printed; no year-ago value |
| SHILCTECH | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | No order inflow figure in deck or concall summaries (only book and pipeline) |
| TARIL | override (banner) | Q2 FY27 | 97% | % | not stated |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok | Q2 order inflow growth YoY; H1 growth 161% on same page |
| TDPOWERSYS | eligible | Q2 FY27 | 8,244 | Rs mn | not stated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-12 | ok | p.26 text prints 8,224 for Q2; p.28 chart and transcript p.3 (8.24 bn) give 8,244; searched deck and |
| TRITURBINE | eligible | Q2 FY27 | 17.2% | % | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11-11 | ok | order booking YoY growth as printed; Q2 booking 7,644 Rs mn; export booking +49.8% YoY |
| VOLTAMP | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched broker report; no deck or concall in pack |

**revenue_growth**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 30.1 | % | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.4 | 2026-10-25 | ok | net sales YoY change, quarterly model; YoY change row of consolidated net sales |
| ENRIN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-27 | not_disclosed | searched deck and concall; both report FY26 only |
| SIEMENS | held | Q2 FY27 | 57.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Revenue 3M Sep 2026, +17.0% YoY; Current value copied as printed is revenue INR bn; py is year-ago r |
| ABB | eligible | Q2 FY27 | +19% | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | revenue YoY, Q3 CY2026 column |
| ATLANTAELE | eligible | Q2 FY27 | 23.1% | % | consolidated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-31 | ok | YoY revenue growth, Q2 FY27 vs Q2 FY26; no guidance figure on this line |
| BHEL | eligible | Q2 FY27 | + 24% | % | standalone |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-14 | ok | YoY, Q2 FY27 vs Q2 FY26 (Q2 FY26 revenue 7512) |
| GVT&D | eligible | Q2 FY27 | +32% | % | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-10-30 | ok | SHARED; Q2 revenue growth printed on p.4; Year-ago and Q1 FY27 YoY growth not printed |
| POWERINDIA | eligible | Q2 FY27 | 63.5% | % | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | YoY growth in revenue from operations (Q2 revenue 2,996.5 Rs Crs) |
| QPOWER | eligible | Q2 FY27 | 38.7% | % | consolidated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-01 | ok | consolidated revenue growth YoY, chairman letter; total income up 34.1% on p.18 |
| SCHNEIDER | eligible | Q2 FY27 | 19.8% | % | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | ok | sales growth YoY; Growth rate only; prior-year growth and Q1 FY27 growth not printed |
| SHILCTECH | override (banner) | Q2 FY27 | 12% | % | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-28 | ok | Revenue from operations YoY change; QoQ change 43% |
| TARIL | override (banner) | Q2 FY27 | 66% | % | standalone |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | ok | standalone revenue growth YoY; consolidated 61% on p.29 |
| TDPOWERSYS | eligible | Q2 FY27 | 85% | % | consolidated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | ok | Total Income YoY in Q2 column; revenue from operations YoY not printed; Prior-year and prior-quarter |
| TRITURBINE | eligible | Q2 FY27 | -3.0% | % | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-11 | ok | Q2 FY27 revenue 4,910 Rs mn vs 5,062; H1 FY27 growth +6.4% not used |
| VOLTAMP | eligible | Q2 FY27 | 41.8% | % | consolidated |  | VOLTAMP/broker/Q2FY27/Main_VOLTAMP_Q2FY27_d37ec367f6834: p.2 | 2026-11-20 | ok | net sales YoY in quarterly snapshot |

**working_capital_days**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-25 | not_disclosed | searched broker and concall; no H1 working-capital days (broker p.13 has FY26 annual days only) |
| ENRIN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-27 | not_disclosed | searched deck and concall |
| SIEMENS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-25 | not_disclosed | searched deck and concall: no working-capital days or balance sheet in pack |
| ABB | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; net working capital as % of revenue called steady (concall p.13), no days |
| ATLANTAELE | eligible | FY26 | 64 | days | not stated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.29 | 2026-10-31 | definition_changed | Period is FY26, not Q2 FY27; H1 FY27 NWC days not printed. Inventory 632.9 at Sep-26 vs 364.1 at FY2 |
| BHEL | eligible |  |  |  |  |  |  |  | not_disclosed | searched deck and concall; no concall in pack; trade receivable days (K08) is not net working capita |
| GVT&D | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall |
| POWERINDIA | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no working capital days or advances printed |
| QPOWER | eligible | H1 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no working capital days printed; turnover ratios only (debtor 4.9x, inven |
| SCHNEIDER | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-06 | not_disclosed | searched deck and concall |
| SHILCTECH | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | No working capital days printed in deck or concall summaries |
| TARIL | override (banner) | Q2 FY27 | 154 | days | not stated |  | TARIL/concall/Q2FY27/Neg_TARIL_Q2FY27_6ad985957338a8ce7 | 2026-10-21 | ok | concall only; deck prints no working capital days |
| TDPOWERSYS | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall |
| TRITURBINE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; working capital printed in Rs mn only (FY26 1,146, page 28), no days figu |
| VOLTAMP | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | only FY26 inventory and receivable days printed (annual table); no Q2 FY27 figure |

### Workbook 2: peer quarterly P&L (`heavy_electrical/peer_pnl.csv`, 120 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CGPOWER | held | 2923.0 | 3175.0 | 3442.0 | 3281.0 | 3802.0 | +30.1% |
| ENRIN | held | 2646.0 | 1911.0 | 2394.0 | 2486.0 | 3453.0 | +30.5% |
| SIEMENS | held | 4900.0 | 3831.0 | 4618.0 | 4714.0 | 5734.0 | +17.0% |
| ABB | eligible | 3130.0 | 3423.0 | 3184.0 | 3559.0 | 3738.0 | +19.4% |
| ATLANTAELE | eligible | 317.0 | 472.0 | 748.0 | 466.0 | 390.0 | +23.0% |
| BHEL | eligible | 7512.0 | 8473.0 | 12310.0 | 7698.0 | 9300.0 | +23.8% |
| GVT&D | eligible | 1538.0 | 1701.0 | 1637.0 | 1836.0 | 2027.0 | +31.8% |
| POWERINDIA | eligible | 1833.0 | 2082.0 | 2754.0 | 2494.0 | 2997.0 | +63.5% |
| QPOWER | eligible | 206.0 | 284.0 | 281.0 | 233.0 | 273.0 | +32.5% |
| SCHNEIDER | eligible | 650.0 | 1029.0 | 590.0 | 651.0 | 779.0 | +19.8% |
| SHILCTECH | override | 171.0 | 170.0 | 152.0 | 135.0 | 193.0 | +12.9% |
| TARIL | override | 460.0 | 737.0 | 783.0 | 572.0 | 739.0 | +60.7% |
| TDPOWERSYS | eligible | 452.0 | 443.0 | 589.0 | 640.0 | 841.0 | +86.1% |
| TRITURBINE | eligible | 506.0 | 624.0 | 680.0 | 443.0 | 491.0 | -3.0% |
| VOLTAMP | eligible | 483.0 | 630.0 | 617.0 | 544.0 | 684.0 | +41.6% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| CGPOWER | held | 12.9 | 12.5 | 13.5 | 12.1 | 14.2 | +1.3 |
| ENRIN | held | 18.1 | 24.1 | 20.8 | 23.6 | 23.8 | +5.7 |
| SIEMENS | held | 12.4 | 11.0 | 9.6 | 9.1 | 10.9 | -1.5 |
| ABB | eligible | 15.5 | 15.4 | 12.8 | 12.6 | 14.8 | -0.7 |
| ATLANTAELE | eligible | 17.4 | 19.3 | 20.1 | 16.5 | 15.4 | -2.0 |
| BHEL | eligible | 7.7 | 6.4 | 14.2 | 6.5 | 11.0 | +3.3 |
| GVT&D | eligible | 25.7 | 26.7 | 27.2 | 25.1 | 27.1 | +1.4 |
| POWERINDIA | eligible | 16.3 | 16.6 | 15.1 | 14.6 | 13.5 | -2.8 |
| QPOWER | eligible | 17.5 | 27.8 | 10.7 | 17.6 | 23.1 | +5.6 |
| SCHNEIDER | eligible | 12.9 | 16.8 | 7.6 | 5.2 | 7.7 | -5.2 |
| SHILCTECH | override | 31.6 | 30.6 | 21.1 | 16.3 | 20.7 | -10.9 |
| TARIL | override | 11.3 | 17.0 | 15.1 | 16.3 | 17.5 | +6.2 |
| TDPOWERSYS | eligible | 18.4 | 18.1 | 16.6 | 19.1 | 20.7 | +2.3 |
| TRITURBINE | eligible | 22.7 | 21.3 | 18.8 | 11.5 | 12.8 | -9.9 |
| VOLTAMP | eligible | 19.5 | 17.1 | 13.1 | 14.7 | 15.5 | -4.0 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CGPOWER | held | 284.0 | 284.0 | 363.0 | 308.0 | 409.0 | +44.0% |
| ENRIN | held | 360.0 | 313.0 | 375.0 | 441.0 | 652.0 | +81.1% |
| SIEMENS | held | 485.0 | 278.0 | 370.0 | 2143.0 | 504.0 | +3.9% |
| ABB | eligible | 409.0 | 433.0 | 1784.0 | 362.0 | 443.0 | +8.3% |
| ATLANTAELE | eligible | 25.0 | 43.0 | 102.0 | 47.0 | 32.0 | +28.0% |
| BHEL | eligible | 375.0 | 390.0 | 1290.0 | 377.0 | 821.0 | +118.9% |
| GVT&D | eligible | 299.0 | 291.0 | 352.0 | 363.0 | 431.0 | +44.1% |
| POWERINDIA | eligible | 264.0 | 261.0 | 330.0 | 294.0 | 318.0 | +20.5% |
| QPOWER | eligible | 35.0 | 63.0 | 51.0 | 47.0 | 63.0 | +80.0% |
| SCHNEIDER | eligible | 52.0 | 97.0 | 22.0 | 12.0 | 30.0 | -42.3% |
| SHILCTECH | override | 46.0 | 42.0 | 28.0 | 21.0 | 33.0 | -28.3% |
| TARIL | override | 37.0 | 76.0 | 91.0 | 64.0 | 81.0 | +118.9% |
| TDPOWERSYS | eligible | 60.0 | 56.0 | 72.0 | 86.0 | 124.0 | +106.7% |
| TRITURBINE | eligible | 91.0 | 92.0 | 102.0 | 51.0 | 53.0 | -41.8% |
| VOLTAMP | eligible | 79.0 | 99.0 | 48.0 | 91.0 | 85.0 | +7.6% |

### Workbook 3: valuation (`heavy_electrical/valuation.csv`, 242 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | 128402.5 | 69.61 | 93.4911 | 147.2 | 1.577 | 16.1098 | 0.16 | -3101.0 | 125301.5 | 1800.0 | 26.0121 |
| ENRIN | held | 118662.9 | 48.25 | 66.6309 | n/m out | n/m out | 19.8672 | 0.12 | -4458.9 | 114204.0 | 2367.0 | 26.0121 |
| SIEMENS | held | 132832.9 | 66.09 | 90.3564 | n/m out | n/m out | 9.5976 | 0.49 OUTLIER | -5750.2 | 127082.7 | 1923.0 | 26.0121 |
| ABB | eligible | 154968.6 | n/m out | 97.7029 | n/m out | n/m out | 19.7765 | n/m out | n/m out | n/m out | n/m out | 26.0121 |
| ATLANTAELE | eligible | 11170.0 | 37.97 | 49.7553 | 116.28 | 3.858 | 12.0213 | n/m out | -49.2 | 11120.8 | 292.8 | 26.0121 |
| BHEL | eligible | 151295.7 | 92.3 | 52.5602 | 217.21 | 4.13 | 5.7864 | n/m out | -4011.8 | 147283.9 | 1595.8 | 26.0121 |
| GVT&D | eligible | 113454.2 | 58.57 | 78.9549 | 288.74 | 3.819 | 42.1717 OUTLIER | 0.23 | -1526.4 | 111927.8 | 1911.0 | 26.0121 |
| KANOHAR | blocked | 8024.0 | 44.66 | n/m out | 161.8 | n/m out | 21.5212 | n/m out | -56.5 | 7967.5 | 178.4 | 26.0121 |
| POWERINDIA | eligible | 142787.6 | 125.57 | 118.5431 | 377.46 | 3.328 | 27.5867 | n/m out | -4789.9 | 137997.7 | 1099.0 | 26.0121 |
| QPOWER | eligible | 12866.6 | 77.38 | 84.9755 | 224.45 | 2.775 | 23.7375 | n/m out | -212.9 | 12653.7 | 163.5 | 26.0121 |
| SCHNEIDER | eligible | 26024.1 | 83.98 | 161.55 OUTLIER | 164.84 | 1.242 | 33.6046 | 0.0 | 177.5 | 26201.6 | 312.0 | 26.0121 |
| SHILCTECH | override | 3698.8 | 18.48 | 29.6927 | 40.69 | 1.37 | 7.5357 | n/m out | -240.8 | 3458.0 | 187.1 | 44.0397 OUTLIER |
| TARIL | override | 8973.5 | 24.49 | 29.4743 | 76.13 | 2.585 | 5.9237 | n/m out | 284.6 | 9258.1 | 378.1 | 26.0121 |
| TDPOWERSYS | eligible | 20950.4 | 43.93 | 61.8832 | 146.88 | 2.44 | 19.5476 | 0.15 | -125.7 | 20824.7 | 474.0 | 26.0121 |
| TRITURBINE | eligible | 14580.8 | 33.54 | 48.863 | 56.14 | 1.208 | 10.0834 | n/m out | -833.6 | 13747.2 | 409.9 | 26.0121 |
| VOLTAMP | eligible | 9867.2 | 28.52 | 30.5212 | 38.87 | 1.273 | 5.5069 | n/m out | -114.2 | 9753.0 | 342.0 | 26.0121 |
| **median (all in range)** | | 23487.25 | 48.25 | 66.63 | 147.2 | 2.51 | 17.83 | 0.15 | -240.8 | 20824.7 | 409.9 | 26.01 |
| **trimmed min** | | 3698.8 | 18.48 | 29.47 | 38.87 | 1.21 | 5.51 | 0.0 | -5750.2 | 3458.0 | 163.5 | 26.01 |
| **trimmed max** | | 154968.6 | 125.57 | 118.54 | 377.46 | 4.13 | 33.6 | 0.23 | 284.6 | 147283.9 | 2367.0 | 26.01 |
| **full min** | | 3698.8 | 18.48 | 29.47 | 38.87 | 1.21 | 5.51 | 0.0 | -5750.2 | 3458.0 | 163.5 | 26.01 |
| **full max** | | 154968.6 | 125.57 | 161.55 | 377.46 | 4.13 | 42.17 | 0.49 | 284.6 | 147283.9 | 2367.0 | 44.04 |
| **outlier tickers** | | none | none | SCHNEIDER | none | none | GVT&D | SIEMENS | none | none | none | SHILCTECH |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm:  / derived / ; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; ltm_vs_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr:  / stock_master.csv net_debt_flag / ; ev_cr:  / derived / ; ebitda_ttm_cr:  /  / ; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`heavy_electrical/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| aggregate order inflow of the sub-sector (bottom-up) |  |  |  |  |  |  | to fetch |
| CEA transmission capex plan |  |  |  |  |  |  | to fetch |
| transformer lead times (broker/industry) |  |  |  |  |  |  | to fetch |
| copper and CRGO steel prices |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`heavy_electrical/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/heavy_electrical.md s |  | Grid and industrial capex, data-centre demand, exports, copper and CRGO steel, transformer lead times and new industry capacity. Phase read (proposed): upcycle while inflow exceeds revenue and gross margin is stable or rising; late cycle when gross margin falls with flat EBITDA margin (price fading), inflow falls below revenue for two quarters, or management talks of pricing pressure. Separate the |
| Current reading |  | config/subsector_notes/infra/heavy_electrical.md s |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 15.4 % (n=15, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 17.4 % (n=15, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 30.1 % (n=15, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 28.0 % (n=15, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`heavy_electrical/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/heavy_electrical/heavy_electrical_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `capital_goods`: Industrial capital goods with infra/power end-markets

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_inflow_book` (shared): Order inflow and book: as for heavy_electrical
- `power_infra_share` (shared): Power-gen / infra share of revenue: end-market share
- `ebitda_margin` (shared): EBITDA margin: vs guidance

Nudge questions: none

Macro indicators listed: data-centre and infra genset demand (bottom-up); CPCB emission norm changes for gensets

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

### Workbook 1: members (5) and peer table of the shared KPIs (`capital_goods/peer_table.csv`, 15 rows)

Members: CUMMINSIND (eligible); ELECON (eligible); KIRLOSENG (eligible); POWERICA (eligible); THERMAX (eligible)

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | Q2 FY27 | 15.3 | % | not stated |  | CUMMINSIND/broker/Q2FY27/Main_CUMMINSIND_Q2FY27_2e88e18: p.2 | 2026-11-17 | ok | Printed as OPM (%) in broker table; no separate EBITDA line in pack; OPM row, same line as current v |
| ELECON | eligible | Q2 FY27 | 23.1% | % | consolidated |  | ELECON/screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10-14 | ok | Q2 FY26 21.7% |
| KIRLOSENG | eligible | Q2 FY27 | 11.0% | % | standalone |  | KIRLOSENG/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | ok | standalone quarterly P&L; same item as K03, copied |
| POWERICA | eligible | Q2 FY27 | 15.2% | % | consolidated |  | POWERICA/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-05 | ok | reported EBITDA margin |
| THERMAX | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-05 | not_disclosed | Deck quarterly P&L (p.11) has no EBITDA line; searched deck and concall |

**order_inflow_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-17 | not_disclosed | searched broker and concall: no order inflow figure |
| ELECON | eligible | Q2 FY27 | 746 | Rs cr | consolidated |  | ELECON/screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-14 | ok | order intake; open order book 1,635 on same page |
| KIRLOSENG | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no order inflow or book figure |
| POWERICA | eligible | as of Oct-26 | 1,950 | INR cr | not stated |  | POWERICA/screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-05 | definition_changed | order book, not inflow; printed +14.7% vs Jul-26 (1,700) |
| THERMAX | eligible | Q2 FY27 | 3,259 | Rs cr | consolidated |  | THERMAX/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-05 | ok | Order booking; order balance 14,250 on same page |

**power_infra_share**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-17 | not_disclosed | no printed power-gen or infra share of revenue; not derived |
| ELECON | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck; no end-market share printed |
| KIRLOSENG | eligible | Q2 FY27 | 48% | % | standalone |  | KIRLOSENG/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | ok | Powergen share of standalone sales as printed in the pie; infra not reported separately |
| POWERICA | eligible | H1 FY27 | 19.4% | % | not stated |  | POWERICA/screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | definition_changed | wind power segment share of H1 revenue; not an end-market split |
| THERMAX | eligible | Q2 FY27 | 3% | % | not stated |  | THERMAX/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-05 | definition_changed | Printed as Power share of order book (3%), not share of revenue |

### Workbook 2: peer quarterly P&L (`capital_goods/peer_pnl.csv`, 40 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | 3170.0 | 3055.0 | 3011.0 | 3426.0 | 3301.0 | +4.1% |
| ELECON | eligible | 578.0 | 552.0 | 746.0 | 521.0 | 639.0 | +10.6% |
| KIRLOSENG | eligible | 1951.0 | 1873.0 | 2116.0 | 2000.0 | 2284.0 | +17.1% |
| POWERICA | eligible | 832.0 | 763.0 | 801.0 | 780.0 | 848.0 | +1.9% |
| THERMAX | eligible | 2474.0 | 2635.0 | 3428.0 | 2303.0 | 2756.0 | +11.4% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | 21.9 | 20.8 | 21.3 | 18.0 | 15.3 | -6.6 |
| ELECON | eligible | 21.8 | 19.7 | 21.2 | 20.9 | 23.2 | +1.4 |
| KIRLOSENG | eligible | 19.6 | 17.7 | 17.8 | 15.0 | 14.8 | -4.8 |
| POWERICA | eligible | 15.5 | 10.2 | 10.5 | 13.6 | 14.9 | -0.6 |
| THERMAX | eligible | 7.0 | 9.7 | 10.9 | 3.0 | 7.0 | +0.0 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | 622.0 | 486.0 | 649.0 | 609.0 | 507.0 | -18.5% |
| ELECON | eligible | 88.0 | 72.0 | 6.0 | 70.0 | 96.0 | +9.1% |
| KIRLOSENG | eligible | 159.0 | 109.0 | 155.0 | 111.0 | 130.0 | -18.2% |
| POWERICA | eligible | 84.0 | 98.0 | 45.0 | 64.0 | 71.0 | -15.5% |
| THERMAX | eligible | 119.0 | 205.0 | 244.0 | 22.0 | 113.0 | -5.0% |

### Workbook 3: valuation (`capital_goods/valuation.csv`, 121 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | 118746.9 OUTLIER | 47.88 | 52.7298 | 72.37 | 1.43 | 14.0112 OUTLIER | 1.53 | -3937.3 OUTLIER | 114809.6 OUTLIER | 2398.0 | 26.0121 |
| ELECON | eligible | 10179.9 | 29.28 | 41.6033 | 32.6 | 0.784 | 4.4148 | n/m out | -580.7 | 9599.2 | 327.8 | 26.0121 |
| KIRLOSENG | eligible | 25112.3 | 24.38 | 48.7466 | 62.48 | 1.28 | 6.9367 | n/m out | 4284.8 OUTLIER | 29397.1 | 1205.8 | 26.0121 |
| POWERICA | eligible | 6044.8 | 19.78 | 20.2159 OUTLIER | 40.31 | 2.178 OUTLIER | 3.0359 | n/m out | -862.5 | 5182.3 | 262.0 | 26.0121 |
| THERMAX | eligible | 30888.7 | 34.36 | 52.5104 | 54.51 | 1.137 | 5.5656 | n/m out | -234.1 | 30654.7 | 892.2 | 26.0121 |
| **median (all in range)** | | 25112.3 | 29.28 | 48.75 | 54.51 | 1.28 | 5.57 | 1.53 | -580.7 | 29397.1 | 892.2 | 26.01 |
| **trimmed min** | | 6044.8 | 19.78 | 41.6 | 32.6 | 0.78 | 3.04 | too few peers (n=1) | -862.5 | 5182.3 | 262.0 | 26.01 |
| **trimmed max** | | 30888.7 | 47.88 | 52.73 | 72.37 | 1.43 | 6.94 | too few peers (n=1) | -234.1 | 30654.7 | 2398.0 | 26.01 |
| **full min** | | 6044.8 | 19.78 | 20.22 | 32.6 | 0.78 | 3.04 | 1.53 | -3937.3 | 5182.3 | 262.0 | 26.01 |
| **full max** | | 118746.9 | 47.88 | 52.73 | 72.37 | 2.18 | 14.01 | 1.53 | 4284.8 | 114809.6 | 2398.0 | 26.01 |
| **outlier tickers** | | CUMMINSIND | none | POWERICA | none | POWERICA | CUMMINSIND | too few peers (n=0) | CUMMINSIND KIRLOSENG | CUMMINSIND | none | none |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/CUMMINSIND/screener/page.html top rati / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/CUMMINSIND/quarterly.csv Operating Pro / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`capital_goods/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| data-centre and infra genset demand (bottom-up) |  |  |  |  |  |  | to fetch |
| CPCB emission norm changes for gensets |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`capital_goods/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/capital_goods.md sect |  | Data-centre and infra genset demand, emission-norm changes (pre-buying inflates demand), input costs. Phase read (proposed): separate pre-buying from underlying demand; margin held below its recent level for two quarters is a late-cycle signal. |
| Current reading |  | config/subsector_notes/infra/capital_goods.md sect |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 14.9 % (n=5, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 19.6 % (n=5, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 10.6 % (n=5, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -15.5 % (n=5, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`capital_goods/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/capital_goods/capital_goods_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### CGPOWER (`cycles/2026Q4/cards/CGPOWER.md`, `CGPOWER.json`)

Checker verdict: **pass** (0 issues; `checks/CGPOWER.json`).

# CG Power and Industrial Solutions (CGPOWER): infra HOLD | ai_dc HOLD-REVIEW (rule: EXIT, no data-centre order window met: tier low, no quantified or dated DC order in the last 2 quarters)

**Thesis (one line):** A T&D equipment maker turning a record order book (Rs 236 bn, 1.73x trailing-12-month sales (d)) into revenue through new transformer and switchgear capacity at about 25% power-systems margin, carrying a pre-profit semiconductor venture as a cost (proposed thesis, setup quarter).
**Quarter in one line:** Every core number improved (orders +78% YoY, sales +30.1%, EBITDA margin 14.2% vs 12.9% a year ago); the new item is a post-results regulatory closure order at one plant (MPCB, 05-Nov-2026) with the impact not yet quantified, and the price fell (infra lens -3.5%).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity % of days Rs 10 lakh < 25% of day's value 94.9153 vs >= 90, Rs 10 lakh as % of average daily value 0.0399 vs < 20, as % of least-traded day 0.1171 vs < 50 (lookback 31-Aug to 30-Nov-2026); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` not_found, flag shows 1); MF holding 9.437% vs >= 2.5; default probability (SDP) 0.0128 vs < 0.2. All pass, no dedicated review. No banner (held; no OVERRIDE / BLOCKED / HOLD-REVIEW line in the pack). Soft checks failing, context only (workbook fail comment): pe 93.4911 vs 92.6869; `fwd_pe_1y` (workbook, non-smart estimate) 77.4053 vs 74.0258; `fwd_pe_1y_smart_est` 77.6258 vs 73.0106; `fwd_pe_2y_smart_est` 58.8843 vs 52.8981; value_score 0.2784 vs 0.49325.

### KPI marks (infra: heavy_electrical; ai_dc: electrical_infra; against the company's own guidance and trend)
The company gives no numeric revenue or EBITDA guidance (guidance row: not_disclosed, 25-Oct-2026), so marks rest on py / pq trend plus the qualitative guidance. Unit note: broker Exhibits 1 and 3 print order values in INR m; Rs 85 bn = 84,850 and Rs 236 bn = 2,36,460 in the same exhibit, so py and pq below are converted to Rs bn (d, divide by 1,000).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (`order_inflow`; infra) | yes | G | +78% YoY (consolidated Rs 85 bn) | py 47,720 INR m = Rs 47.7 bn (Q2 FY26); pq 52,110 INR m = Rs 52.1 bn (Q1 FY27); QoQ 84,850 / 52,110 = +62.8% (d); YoY 84,850 / 47,720 = +77.8% (d) agrees with 78%. Power systems inflow Rs 6,258 cr, +137% YoY | B `order_inflow`, `consolidated_order_inflow` Q2 FY27, broker p.1 and p.7, 25-Oct-2026; concall Pos 29-Oct-2026 |
| Order book (`order_book`; infra) | yes | G | Rs 236 bn, +58% YoY; book-to-bill 23,646 / 13,700 = 1.73x (d; TTM sales 3,175 + 3,442 + 3,281 + 3,802 = 13,700 cr, pack s.2) | py 1,49,530 INR m = Rs 149.5 bn (Q2 FY26); pq 1,89,650 INR m = Rs 189.7 bn (Q1 FY27); QoQ 236,460 / 189,650 = +24.7% (d); YoY +58.1% (d) | B Sep-26, broker p.1, p.7; concall Pos (Rs 23,646 cr) |
| Revenue execution (`revenue_growth`; infra) | yes | G | +30.1% YoY (Rs 38,015 m) | py +21.1% (Q2 FY26); pq +14.0% (Q1 FY27); sales Rs 38,015 m vs pq 32,808 m = +15.9% QoQ (d). Management: sustain high double-digit power-systems growth (qualitative) | B `revenue_growth`, `consolidated_revenue`, broker p.4, 25-Oct-2026; guidance_power_systems_growth, broker p.5 |
| EBITDA margin (`ebitda_margin`; infra and ai_dc) | yes | G | 14.2% (EBITDA Rs 5,396 m) | py 12.9% (Q2 FY26); pq 12.1% (Q1 FY27); EBITDA py 3,767 m, +43.2% (d). No guided band | B `ebitda_margin`, `consolidated_ebitda`, broker p.4 |
| Capacity expansion (`capacity_expansion`; infra) | yes | G | T3 Bhopal +10,000 MVA to 75,000 MVA announced (Rs 680 m, 12-15 months); Sehore plant commissioned Sep-26 (13 months) | py / pq not disclosed (no prior capacity addition printed). Guidance: additions support the plan over 1-2 years; no slip reported | B `capacity_expansion`, broker p.2, 25-Oct-2026; concall Pos / Plan 29-Oct-2026 |
| Working capital (`working_capital_days`; infra) | yes | n/d | not disclosed | status not_disclosed; broker p.13 has FY26 annual days only (not read here) | B row empty, 25-Oct-2026 |
| DC orders (`dc_orders`; ai_dc) | yes | n/d | not disclosed | status not_disclosed: no data-centre order value in broker or concall; DC is named only as part of the order mix (see AI & DC lens) | B row empty, 25-Oct-2026 |
| Order inflow and book (`order_inflow_book`; ai_dc) | yes | G | Rs 85 bn inflow; book Rs 236 bn | same comparators as order inflow / order book above | B Q2 FY27, broker p.1, p.7 |
| Capacity (`capacity_additions`; ai_dc) | yes | G | EHV circuit breakers +3,600 units to 10,800 (6-9 months) | py / pq not disclosed. Same plan on schedule; S1 +4,236 units (30-36 months); GIS 228 to 468 equivalent units | B `capacity_additions`, broker p.2; concall Plan |
| Power systems EBIT margin (`power_systems_ebit_margin`) | no | G | 25.1% | py 20.7% (Q2 FY26); pq 23.2% (Q1 FY27); guidance: sustain or improve | B, broker p.4; guidance_power_systems_margin broker p.5 |
| Power systems order book (`power_systems_order_book`) | no | G | Rs 190 bn | py / pq not disclosed in B; concall: Rs 18,964 cr, +81% YoY | B Sep-26, broker p.1; concall Pos |
| Industrial EBIT margin (`industrial_ebit_margin`) | no | A | 8.6% | py 8.9% (Q2 FY26, lower YoY by 0.3 pp (d)); pq 7.6% (Q1 FY27, up 1.0 pp (d)). Value settled in the profile (broker p.4) | B, broker p.4 |
| Semiconductor revenue (`semiconductor_revenue`) | no | G | Rs 1,616 m | py 1,279 m (Q2 FY26) = +26.3% (d); pq 940 m (Q1 FY27). No company guidance | B, broker p.4 |
| Semiconductor EBIT (`semiconductor_ebit`) | no | A | Rs -342 m | py -217 m (loss wider YoY); pq -500 m (loss narrower QoQ). Pre-profit venture; company gave no EBIT guidance | B, broker p.4 |
| Consolidated PBT margin, concall (`consolidated_pbt_margin_concall`) | no | G | 14.7% | py 13.3% (concall, s.4 delivered bullet; B shows py "not disclosed"); pq not disclosed | B, concall Pos 29-Oct-2026; pack s.4 |
| Standalone sales / PBT (`standalone_sales`, `standalone_pbt`) | no | G | Rs 3,505 cr (+32% YoY); PBT Rs 602 cr (+47%), margin 17.2% | py margin 15.4% (concall s.4); py / pq absolute values not disclosed in B | B, concall OverallSummary 29-Oct-2026 |
| Balance sheet: net cash | no | G (context) | Net cash Rs 3,101 cr at 31-Mar-26 (debt 118.51 cr; cash and ST investments Rs 3,245.12 cr at 30-Sep-26) | FY-end debt and cash; Sep-26 debt not in pack | `code_total_debt`, `code_cash_st_investments`, DB freeze 04-Dec-2026; pack s.1 |
| Cash flow: operating cash flow H1 (`ocf_h1`) | no | A | Rs 3.1 bn, down 30% YoY (broker) | py H1 FY26 value not printed (status: not disclosed); H1 figure so pq empty. H1 PAT 3,130 + 4,120 = 7,250 m (broker p.4); OCF / PAT = 3.1 / 7.25 = 43% (d). Free cash outflow Rs 2.9 bn in H1 (profile) | B, broker p.1; profile break signal |
| ROCE, company (`roce_company`) | no | n/d | 25% to 27% (basis not stated; concall figure, as settled in the profile) | no guidance and py / pq / pye all not disclosed in B: no basis, so no grade | B, concall Pos 29-Oct-2026; profile flag |
| Profit (low weight) (`code_net_profit`) | no | G | Rs 409 cr; reported PAT Rs 4,120 m | py 284 cr (Q2 FY26), +44.0% (d); pq 308 cr (Q1 FY27); EPS 2.62 vs py 1.82, pq 1.99 | B, screener.in 09-Dec-2026; `consolidated_reported_pat` broker p.4 |

Red marks: none. Amber: industrial margin, semiconductor EBIT, OCF. n/d: working capital, DC orders, ROCE (no basis).

### Guidance and earnings quality
- **Guidance:** raised / cut / withdrawn: none. The company gives no numeric revenue or EBITDA guidance (guidance row, 25-Oct-2026). Qualitative guidance kept: "The company expects to sustain high double-digit growth" in power systems (broker p.5); margins sustain or improve (broker p.5); railway "flat or even decline slightly for about a year" (concall Neg, 29-Oct-2026); core capex about INR10b FY27, INR7-8b FY28 (broker p.2). Count of numeric misses or cuts in the last 4 quarters: not countable (no numeric guidance). One timeline slip: at Q1 FY27 the concall summary expected the railway solution approval in roughly 4 to 6 weeks; at Q2 FY27 the Kavach approval is still pending and expected "this quarter" (Q3 FY27), with orders at risk of lapsing at quarter end.
- **Other income:** Rs 82 cr of PBT Rs 559 cr = 14.7% (d); py 66 / 388 = 17.0% (d). PBT before other income 559 - 82 = 477 cr vs py 388 - 66 = 322 cr: +48.1% (d), so growth is operating. Depreciation 58 cr vs py 52 cr; interest 4 cr (screener, pack s.2).
- **One-offs / tax:** none named in the Q2 documents. Q1 FY27 carried a railway provision (Q1 call summary, pack s.4).
- **Profit vs cash:** H1 OCF Rs 3.1 bn against H1 reported PAT Rs 7.25 bn (43%, d), on "higher NWC" (broker p.1); broker FY27E free cash flow Rs -1,836 m (CFO 20,024 m less capex 21,860 m, broker p.12, estimate). FY26 workbook CFO 702 cr and FCF -75 cr (pack s.1).
- **Net debt direction:** net cash Rs 3,101 cr at 31-Mar-26 (FY-end basis); cash and short-term investments Rs 3,245.12 cr at 30-Sep-26 (DB freeze 04-Dec-2026), higher than the FY-end cash 3,220 cr; Sep-26 debt not in pack, so FY-end net cash is the figure used. Semiconductor: cumulative spend about Rs 20 bn including about Rs 10 bn government support netted against assets (broker p.6).
- **Receivables / working capital:** days not disclosed (`working_capital_days`); OCF commentary is the only evidence.

### Return since the last rebalance
- Infra lens: -3.5% (16-Sep-2026 to 03-Dec-2026); vs benchmark -10.2 pp (benchmark implied about +6.7% (d: -3.5 + 10.2)); sub-sector -3.6 pp; stock-specific -6.6 pp (check: -3.6 + -6.6 = -10.2).
- AI & DC lens: -6.3% (17-Sep-2026 to 03-Dec-2026); vs benchmark -12.5 pp; sub-sector -6.6 pp; stock-specific -5.9 pp.
- **Stock-specific cause (dated):** the MPCB directive of 05-Nov-2026 to close the Chhatrapati Sambhajinagar plant, with shares down about 4-4.3% that day (news, pack s.8). That explains part of the stock-specific gap on one day; the rest of -6.6 / -5.9 pp: no cause found (the results on 23-Oct-2026 and broker upgrades are positive, so they do not explain it). Source: pack s.3 return files `returns_SCTR_0005.csv`, `returns_SCNM_0027.csv`.

### The story
1. **Investment hypothesis.** Management: "Management said these investments are designed to support the business plan over the next one to two years and could broadly support about 2x revenue" (concall Pos, 29-Oct-2026, summary text). Street: Motilal Oswal 25-Oct-2026 Buy, TP Rs 1,140 (previous 1,020), SoTP two-year forward; YES Securities 24-Oct-2026 initiates Buy, TP Rs 985; Nuvama (Q1 FY27) Buy, TP Rs 1,000. What has to be true: order book converts at about 25% power-systems margin, new capacity (Sehore, T3, S1, S3, GIS) commissions on time, semiconductor losses stay contained, exports qualify customer by customer.
2. **Catalysts.** Kavach approval expected Q3 FY27 (by 31-Dec-2026); Q3 FY27 results (by 14-Feb-2027, regulatory deadline); S3 breaker capacity in 6-9 months from the 23-Oct-2026 approval, i.e. 23-Apr-2027 to 23-Jul-2027 (d); T3 +10,000 MVA in 12-15 months, i.e. 23-Oct-2027 to 23-Jan-2028 (d); G2 qualification from mid-FY28 (broker p.2) or mid-next-year (concall Plan): sources conflict, both shown.
3. **Risks, ranked.** (a) MPCB closure order at one plant, impact "cannot be determined" (news 05-Nov-2026); number to watch: Q3 revenue and the plant's disclosed share, not in pack. (b) Cash conversion: H1 OCF Rs 3.1 bn, 43% of PAT (d); FY27E FCF Rs -1,836 m (broker). (c) Railway flat to down and Kavach lapse risk; Kavach order win of Rs 4.33 bn (CLW, news 26-Oct-2026) is not yet executable. (d) Industrial margin: 8.6% vs 8.9% a year ago; no further price hikes expected (guidance_industrial_pricing). (e) Semiconductor: EBIT Rs -342 m vs py -217 m.
4. **QS vs marks.** QS 7.3 (previous 8.0, as_of 01-Dec-2026): MGS 8 (9), RSS 8 (7), BOS 8 (8), BRS 8 (7), NPS 8 (9), NNS 4 (8). Marks and QS agree on operations (all core marks G; MGS, RSS, BOS 8). They disagree on events: marks are silent on the MPCB closure, which is what drove NNS from 8 to 4. The marks are rule-based on KPIs and cannot see it.
5. **Bear case the marks miss.** The MPCB closure (plant not tied to a segment in the pack); street FY27E negative FCF; valuation at 147x 5-year average EPS leaves little room for a miss; semiconductor cumulative spend about Rs 20 bn with first G2 output late FY28. Not in any source: the revenue share of the closed plant, and any later update on the closure after 05-Nov-2026. Profile-may-be-stale item: Axiro bought 100% of TOSIL for Rs 164 m (Rs 16.44 cr, 20-Aug-2026, broker p.2; concall Pos). It does not change the thesis: it is small against about Rs 20 bn semiconductor spend and adds design capability only.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/E on 5-year average EPS read with order-book cover; cross-check: EV/EBITDA TTM and LTM vs 5-year average EPS. Not used: P/E LTM alone, P/B (profile).
- P/E on 5-year average EPS 147.2x (mean EPS FY22-26 5.5366); LTM EPS 8.73 is 1.577x that mean; P/E LTM 93.49x; forward P/E 1y 77.6x (`fwd_pe_1y_smart_est` 77.6258, the pack s.1 line; the non-smart `fwd_pe_1y` is 77.4053) and 2y 58.9x (smart estimate); P/B 16.11x (all workbook, 02-Dec-2026).
- EV/EBITDA TTM 69.61x: EV Rs 125,301.5 cr = market cap Rs 128,402.5 cr + FY-end net debt Rs -3,101 cr (31-Mar-26); TTM EBITDA Rs 1,800 cr (Dec 2025 to Sep 2026, screener). Net debt is FY-end because the Sep-26 debt is not in the pack.
- Order-book cover: 236 / 137.0 = 1.73x TTM sales (d; broker p.1, pack s.2).
- Question the numbers raise: at 147x the 5-year average earnings, what earnings growth and margin does the price need, and does the order book (Rs 236 bn, 1.73x sales) plus 2x revenue capacity convert into that without cash strain (FY27E FCF Rs -1,836 m)? Broker SoTP segment PAT: power systems Rs 22,373 m, industrial systems Rs 7,023 m, CG Semi DCF Rs 105,965 m (broker p.9, two-year forward).
- Price Rs 815.00 (02-Dec-2026); change 1m 1.4%, 3m -8.0%, 6m -10.1%, 1y 21.1%; 16.9% below 52-week high. Broker TP Rs 1,140 is +40% vs Rs 815 (pack s.5).
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 56.34% (-0.02 pp), MF 9.44% (-0.49 pp), FII 11.08% (-0.88 pp); pledge n/a. Street: 18 recommendations, buy ratio 0.78 (3 months ago 0.67).

### Data gaps
- Investor presentation Q2 FY27 not posted (pack gap: ppt); deck is the preferred source and is missing, so broker and concall numbers stand in.
- `working_capital_days` and `dc_orders`: not_disclosed. No Sep-26 net debt.
- py / pq not disclosed or not printed for: power systems order book, standalone sales and PBT, consolidated PBT margin (B), `capacity_expansion`, `capacity_additions`, `ocf_h1` (py), `roce_company` (no basis, n/d). `code_pledged_pct` not_found.
- Conflicts shown, not resolved: order-inflow growth 78% consolidated vs 90% standalone (basis, both in concall) and a stray "INR78b" line on broker p.1; G2 qualification start mid-FY28 vs mid-FY27 vs mid-next-year.
- MPCB closure: no later update or revenue share of the plant in the pack.
- Quote page for the DC passage in broker Q2 FY27 is the one the profile cites for the order-intake breadth (broker p.1); not re-opened.

## Lens: infra
**Role:** held (start weight 5.65%). **Sub-sector:** heavy_electrical (review group electrical_equipment).
**Theme fit:** passes the inclusion test (builds transformers, switchgear and EHV circuit breakers for T&D). Revenue relied on: power systems Rs 17,668 m = 46.5% of segment total Rs 38,036 m (d), EBIT margin 25.1% (broker p.4, 25-Oct-2026); industrial systems 49.1% includes motors and railway signalling, not relied on.
**Rule result:** HOLD because no core KPI is R (order inflow G, order book G, revenue growth G, EBITDA margin G, capacity expansion G; working capital n/d), all hard checks pass, no governance event of the listed kinds (the MPCB order is an environmental regulator order, not on accounts), no guidance cut. **Call: HOLD**
**Why:** orders +78%, sales +30.1% and margin up 130 bp YoY are all ahead of the year-ago trend, with capacity coming on stream. **Main worry:** the MPCB closure order of 05-Nov-2026 has an unquantified impact, and cash conversion is weak (H1 OCF 43% of PAT (d)).
**Next-quarter triggers (1-3, from break_signals):**
1. Power systems EBIT margin (`power_systems_ebit_margin`, shared: no) below 23.2% (the Q1 FY27 level; threshold proposed) in Q3 FY27 results, 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. Kavach approval (event, guidance `guidance_kavach_production_and_commissioning`, shared: no): approval not received by quarter end 31-Dec-2026 so orders lapse and are retendered -> REVIEW.
3. MPCB closure of the Chhatrapati Sambhajinagar plant (event, no kpi id, shared: no): order still in force, or financial impact disclosed as material, at Q3 FY27 results, 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) order inflow and book convert to revenue (`order_book`, `revenue_growth`); (2) power systems margin holds near 25% (`power_systems_ebit_margin`); (3) capacity lands on schedule (`capacity_expansion`); (4) semiconductor loss stays contained (`semiconductor_ebit`). Kill criteria: two core KPIs R, power systems margin back below 20.7% (the Q2 FY26 level) with order inflow down YoY, or a material revenue loss from the MPCB closure.

### ENRIN (`cycles/2026Q4/cards/ENRIN.md`, `ENRIN.json`)

Checker verdict: **pass** (0 issues; `checks/ENRIN.json`).

# Siemens Energy India Limited (ENRIN): infra HOLD

**Thesis (one line):** A transmission-led power equipment maker (transformers, switchgear, STATCOM, HVDC, steam turbines, plus service on its installed fleet) turning a Rs 203.6 bn order backlog, about 2.0x its FY26 revenue (d), into revenue at about 20% underlying margin while it doubles transformer and switchgear capacity (proposed thesis, setup quarter).
**Quarter in one line:** Results quarter Q2FY27 is the company's own Q4 FY26 (Jul-Sep 2026; its year ends 30-Sep). Revenue Rs 34.5 bn +30.4% YoY, profit from operations margin 22.6% (16.9% a year ago), order inflow Rs 45.1 bn +92.1%, backlog Rs 203.6 bn +25.6% (PPT p.31, 27-Nov-2026); the company gives no numeric guidance, so nothing was raised or cut; the price is up 13.1% since the rebalance (pack s.3).

Source tags: `PPT p.N` = `screener/Q2FY27/ppt_Dec_2026.txt` (Analyst Presentation FY2026, a results deck, 27-Nov-2026); `CALL p.N` = `screener/Q2FY27/transcript_Dec_2026.txt` (call of 27-Nov-2026, text-file page markers); `pack s.N` = pack section N; `PL` = PL Capital report of 07-Aug-2026 (`broker/Q1FY27`). (d) = derived from cited numbers, arithmetic shown.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity: % of days Rs 10 lakh < 25% of day's value 100 vs >= 90, Rs 10 lakh as % of average daily value 0.0602 vs < 20, as % of least-traded day 0.1855 vs < 50 (lookback 31-Aug-2026 to 30-Nov-2026; average Rs 166.2 cr a day); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` is not_found); MF holding 3.5616% vs >= 2.5; default probability (SDP) 0.0293 vs < 0.2. PSU flag 1 (not PSU). All pass, so no dedicated review. No banner (held; `candidate_status.csv` shows `held`, no OVERRIDE / BLOCKED / HOLD-REVIEW line).
Soft checks, context only (workbook fail comment): `value_score` 0.3466 vs cut-off 0.49325 (bottom quintile); `net_income_3y_cagr` got nan vs -9.78537 (the company listed in June 2025, so three years of history do not exist).

### KPI marks (heavy_electrical; against the company's own guidance and trend)
The company gives no numeric revenue, margin or profit guidance (`guidance_revenue_margin_or_profit` not_disclosed; "as we do not give any forward-looking statements", CALL p.9, Harish Shekar, CFO). Marks therefore rest on trend: the row's py, pq and pye cells in section B, plus the deck's Q4 columns (PPT p.31), the pack's quarterly P&L (s.2) and the PL report where a pq is empty. Every deck-row `pq` is empty because the deck prints full-year lines; where I use another cited source for a quarter trend I say so.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (`order_inflow`) | yes | A | FY26 Rs 145.8 bn, +11.2% (d: 145.8 / 131.1 - 1 = 11.2%); Q4 FY26 Rs 45.1 bn | py 131.1 (FY25); Q4 py 23.5 so +92.1%; pq (Q3 SY26, Apr-Jun 2026) Rs 33.8 bn, "calculated" by PL, so Q4 is +33.4% QoQ (d: 45.1 / 33.8 - 1). No guidance. Mixed: Q4 jumped on two large 765 kV AIS substation wins (CALL p.4), while the full year grew far slower than revenue (+30.9%) and PG inflow fell (below). FY26 book-to-bill 145.8 / 102.4 = 1.42x (d); Q4 45.1 / 34.5 = 1.31x (d) | B `order_inflow` FY26, PPT p.20; Q4 PPT p.31; pq PL p.2 (07-Aug-2026) |
| Order book (`order_book`; same figure as `order_backlog`) | yes | G | Rs 203.6 bn, +25.6% YoY; cover 203.6 / 102.4 = 1.99x FY26 revenue (d) | py 162.1 (FY25, 30-Sep-2025); pq 193.3 at Jun-2026 per PL p.2, so +5.3% QoQ (d: 203.6 / 193.3 - 1); row pq "not disclosed". Management: "to have such a backlog that is more or less two years of revenue" (CALL p.4, Guilherme Mendonca, CEO). Segment split PT 146.1 + PG 57.5 = 203.6 (d) | B `order_book`, `order_backlog` FY26, PPT p.20, p.22 |
| Revenue execution (`revenue_growth`) | yes | G | Q4 FY26 revenue Rs 34.5 bn vs 26.5, +30.4% YoY (PPT p.31, 27-Nov-2026). B row empty (status not_disclosed; the fetch missed p.31) | py 26.5 (Q4 FY25, PPT p.31); screener Sep-2026 sales Rs 3,453 cr vs py 2,646 (+30.5%, d) and pq 2,486 (+38.9% QoQ, d). The Sep quarter is seasonally the largest: Sep-2025 was 2,646 vs 1,785 in Jun-2025 (+48.2%, d), so the QoQ jump is not new. No guided figure | PPT p.31; B `revenue_growth` (empty); `code_sales`, quarterly.csv, 09-Dec-2026 |
| EBITDA margin (`ebitda_margin`) | yes | G | Q4 FY26 profit from operations margin 22.6% vs 16.9% a year ago, +570 bps (PPT p.31); FY26 reported 21.7%, underlying 20.2% (PPT p.20). B row empty (status not_disclosed; the fetch missed p.31) | py 16.9% (Q4 FY25, PPT p.31); FY25 reported 18.0%, underlying 16.7% (PPT p.20). Deck figure used over the screener OPM 24% vs 18% (deck over screener). No guided band | PPT p.20, p.31; B `ebitda_margin` (empty) |
| Capacity expansion (`capacity_expansion`) | yes | G | Rs 20.6 bn new Ujjain transformer factory; Rs 7.4 bn ongoing Kalwa (transformers) and Chhatrapati Sambhajinagar (switchgear) expansions; each "Capacity 2x" | Guidance given, no numeric figure: "These expansions are about to be concluded and start operations next year, and in both of them, we are doubling the capacity of these factories." (CALL p.4, Mendonca). Ujjain: "The factory that you are referring to is the Ujjain factory that should be ready around 2031." (CALL p.11, Mendonca). py / pq not disclosed. On plan, nothing commissioned yet: PL (07-Aug-2026, p.1) had Kalwa operational by Q2 CY2027, which is consistent with "next year" | B `capacity_expansion`, `guidance_capacity`, PPT p.14 |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed | status not_disclosed; neither deck nor call prints days, receivables or advances. See Data gaps | B row empty |
| Order backlog (`order_backlog`) | no | G | Rs 203.6 bn | as `order_book` above | B FY26, PPT p.20 |
| Revenue (`revenue`) | no | G | FY26 Rs 102.4 bn | py 78.3 (FY25), +30.8% (d: 102.4 / 78.3 - 1; deck prints +30.9%); Q4 Rs 34.5 bn, +30.4%; no guidance | B FY26, PPT p.20, p.31 |
| Profit from operations margin, reported (`profit_from_operations_margin`) | no | G | FY26 21.7%; Q4 22.6% | py 18.0% (FY25), +370 bps; Q4 py 16.9% (PPT p.31). Includes FX and commodity gains and one-time items (see earnings quality) | B FY26, PPT p.31 |
| Same, excluding FX / commodity gains and one-time items (`profit_from_operations_margin_underlying`) | no | G | FY26 20.2% | py 16.7% (FY25), +3.5 pts (d); the gain is real on the adjusted line too | B FY26, PPT p.20 |
| Profit from operations (`profit_from_operations`) | no | G | FY26 Rs 22.2 bn | py 14.1, +57.3%; Q4 Rs 7.8 bn vs 4.5 (+74.4%) | B FY26, PPT p.20, p.31 |
| PT reported margin (`pt_reported_margin`) | no | G | FY26 21.4% | py 19.2% (FY25), +220 bps; underlying 19.9% vs 17.4% | B FY26, PPT p.22 |
| PG reported margin (`pg_reported_margin`) | no | G | FY26 22.0% | py 16.7% (FY25), +530 bps; underlying 20.5% vs 16.5% | B FY26, PPT p.22 |
| PG order inflow (`order_inflow_pg`) | no | A | FY26 Rs 45.5 bn | py 46.8 (FY25), -2.8% (d: 45.5 / 46.8 - 1); PG backlog +3.4% to Rs 57.5 bn (PPT p.22). Flat to down inflow against PG revenue +16.4% | B FY26, PPT p.22 |
| PT share of revenue (`pt_revenue_share`) | no | G | 58.7% | py 53.5% (FY25); PT revenue +43.4% to Rs 60.1 bn | B FY26, PPT p.21, p.22 |
| Export share of revenue (`export_share`) | no | G | 30.0% | py 23.0% (FY25). Management puts it at "around Rs. 32 billion" (CALL p.6); 30.0% x 102.4 = Rs 30.7 bn (d), so the call figure is rounded up. No export guidance: "we do not disclose forward any growth in the exports" (CALL p.8, Mendonca) | B FY26, PPT p.21 |
| Employees (`employees`) | no | G (context) | 5,091 at 30-Sep-2026 | row py "not disclosed", but the deck prints +12% (PPT p.10) and the CEO says the workforce grew "by 12% to more than 5,000 colleagues" (CALL p.4); revenue grew faster (+30.9%) | B as on 30-Sep-2026, PPT p.10 |
| Capex committed (`capex_committed`) | no | n/d | about Rs 30 bn, not dated | no guidance, py "not disclosed": no basis. Deck lines: 7.4 + 20.6 = 28.0 (d, PPT p.14); the ~30 footnote also covers "factory modernization" (PPT p.10) | B, PPT p.10, p.14 |
| Balance sheet: net cash (`code_net_debt`) | no | n/d | Net cash Rs 4,458.9 cr at 30-Sep-2026 (d: cash 4,734.9 - debt 276.0), shown as a plain fact | no guidance and no prior-year cash in pack s.1 or section B (py / pq / pye empty), so no trend to grade. Gross debt FY24 124, FY25 148, FY26 276 cr (pack s.1), up 86.5% (d: 276 / 148 - 1) but only 5.8% of cash (d: 276 / 4,734.9). See Data gaps | `code_total_debt`, `code_cash_st_investments`, DB freeze 04-Dec-2026; pack s.1, s.C |
| Cash flow: operating cash flow FY26 | no | A | CFO Rs 1,420 cr, FCF Rs 1,150 cr (FY26) | py CFO 3,670, FCF 3,454 (FY25): CFO -61.3% (d: 1,420 / 3,670 - 1) while net income rose 61.9%; CFO / net income 1,420 / 1,781 = 80% (d), against 3,670 / 1,100 = 334% (d) in FY25. Cause not in pack | workbook, pack s.1, 02-Dec-2026 |
| Profit, low weight (`pat`) | no | G | FY26 Rs 17.8 bn; Q4 Rs 6.5 bn | py 11.0 (+61.9%); Q4 py 3.6 (+81.5%). Screener Sep-2026 net profit Rs 652 cr vs py 360 (+81.1%, d) and pq 441 (+47.8%, d); EPS 18.32 vs py 10.10 and pq 12.38 | B FY26, PPT p.31; `code_net_profit`, `code_eps_quarter` |

Red marks: none. Amber: order inflow, PG order inflow, operating cash flow. n/d: working capital, capex committed (no basis), net cash (no basis for a trend).

### Guidance and earnings quality
- **Guidance: none given, so nothing raised, kept, cut or withdrawn.** "as we do not give any forward-looking statements" (CALL p.9, Harish Shekar, CFO); exports: "we do not disclose forward any growth in the exports" (CALL p.8, Mendonca); service hiring: "We don't have the details of hiring numbers." (CALL p.10, Shekar). The only dated plans are the factory expansions above. STATCOM and SynCon: management says "We see that this market should go up again." (CALL p.8, Mendonca), no figure. Misses or cuts in the last four quarters: not countable (no numeric guidance).
- **Margin drivers (management):** "the scaling effect, the higher volumes, and also the operating leverage that we have" and "the favorable business mix, which is coming from our exports" (CALL p.9, Shekar). Reported FY26 margin 21.7% includes FX and commodity gains and one-time items; underlying 20.2%, a 1.5-pt cushion (d: 21.7 - 20.2; FY25 gap 18.0 - 16.7 = 1.3 pts, d). The Q4 underlying margin is not printed. The CFO's "370 basis points" for the adjusted line (CALL p.5) is 350 bps on the deck's own figures (d: 20.2 - 16.7); the deck figure is used.
- **Other income (screener; the deck does not print it):** Sep-2026 quarter Rs 101 cr vs py 37 and pq 57; 11.6% of PBT 874 cr (d: 101 / 874) vs 7.7% a year ago (d: 37 / 478). PBT before other income 874 - 101 = 773 cr vs 478 - 37 = 441 cr a year ago: +75.3% (d), so growth is operating, not other income.
- **Depreciation and tax:** depreciation 41 cr vs py 31 (+32.3%, d), interest 8 vs 6; tax 874 - 652 = 222 cr, 25.4% of PBT (d), vs 24.7% a year ago (118 / 478, d): no tax distortion.
- **Profit vs cash:** FY26 CFO 80% of net income (d), CFO down 61.3% (d) on profit up 61.9%; cause not in any source in the pack (deck and call silent on cash flow).
- **Net debt direction:** net cash Rs 4,458.9 cr at 30-Sep-2026 (DB freeze 04-Dec-2026, debt and cash on the same date; this date is also the fiscal year end, so FY-end and latest coincide); gross debt rising from a small base (see marks).
- **Receivables / working capital:** nothing disclosed. PL's balance-sheet page (07-Aug-2026, before these results) is its only comment, and it is an LLM page summary, not management's words.

### Return since the last rebalance
Infra lens: +13.1% (16-Sep-2026 to 03-Dec-2026), +6.4 pp vs benchmark (benchmark implied about +6.7%, d: 13.1 - 6.4); sub-sector -4.7 pp; stock-specific +11.1 pp (check: -4.7 + 11.1 = 6.4); contribution to the portfolio 0.39 pp (pack s.3, `returns_SCTR_0005.csv`).
**Stock-specific cause: no dated cause confirmed.** The FY26 results board meeting was Wednesday 25-Nov-2026 (workbook last-results date; "our board meeting was held on Wednesday", CALL p.5) and the call and deck followed on 27-Nov-2026, inside the window, with strong numbers (PPT p.31). The workbook shows the price up 18.9% over the month to 02-Dec-2026 and 5.0% over three months (pack s.1). But the pack holds no daily price series or reaction-day move, so the link from results to the +11.1 pp is plausible, not shown. No news in the pack (s.8).

### The story
1. **Investment hypothesis.** Management: "As a pure play energy technology our portfolio provides critical technologies across the value chain" (PPT p.9); the CEO says India's power investment visibility "already extends until 2036" (CALL p.11, Mendonca: "So our visibility already extends until 2036."). Street: PL Capital, 07-Aug-2026 (pre-results), Accumulate, TP Rs 3,434 (from 3,274), valued at 55x March-2028E P/E (PL p.1). TP vs the 02-Dec-2026 close of Rs 3,332.10 is +3.1% (d); the street's Q4 estimate was revenue Rs 32,170 mn (PL p.2) against Rs 34.5 bn delivered (+7.2%, d; bases may differ: PL is consolidated, the deck does not state). What has to be true: the backlog converts at close to the 20% underlying margin; inflow keeps pace with revenue; Kalwa, Chhatrapati Sambhajinagar and Ujjain arrive on time; exports (decided by Siemens Energy global, CALL p.8) stay strong.
2. **Catalysts.** Q3 FY27 (Oct-Dec 2026) results by 14-Feb-2027 (regulatory deadline; the pack gives no date); Kalwa and Chhatrapati Sambhajinagar capacity "next year" (CALL p.4), Kalwa by Q2 CY2027 per PL (30-Jun-2027); the first 800 kV VSC HVDC project, "planned for next year" (CEO, CALL p.9); a STATCOM market recovery (no date or figure); Ujjain ready around 2031 (CALL p.11).
3. **Risks, ranked, with the number that would show each.** (a) Order inflow lagging revenue: FY26 inflow +11.2% vs revenue +30.9%; watch backlog vs Rs 203.6 bn at the next results. (b) PG inflow Rs 45.5 bn vs 46.8; watch PG backlog vs Rs 57.5 bn. (c) Margin quality: reported 21.7% vs underlying 20.2%; watch the quarterly margin vs 20.2%. (d) Cash conversion: CFO Rs 1,420 cr vs 3,670; no working-capital disclosure. (e) STATCOM: the company says the market volume fell about 56% in FY26 (CALL p.4); it kept 50% share (3 of 6 projects). (f) Capacity and pricing: analyst Amitoj Singh (360 ONE) asked about transformer pricing plateauing and "a possible case of overcapacity could also come by FY31-32" (CALL p.11); management answered with demand visibility to 2036, no price figure. (g) Exports 30.0% of revenue, sold at the parent's direction; on US data centres the CEO says "our exposure today is actually not relevant in the overall scheme of things and the overall numbers that we have" (CALL p.11), no figure.
4. **QS vs marks.** QS is NA at 01-Dec-2026 (all six dimensions NA: no concall score, no Q2FY27 broker score, no usable news); previous 7.5 at 07-Sep-2026 (BOS 7, BRS 8, the other four NA). No agreement or disagreement can be shown. The previous BRS 8 rested on PL's risk list (execution and backlog conversion, working capital, valuation); the marks show the same two soft spots (inflow growth, cash conversion).
5. **Bear case the marks miss.** A cycle-peak reading: margin expansion that management ties to operating leverage and exports, a flat transformer-price debate, and capacity doubling from 2027 and again from about 2031; a 66.6x LTM P/E leaves little room for an inflow slowdown (context only). Parent dependence: exports, ER&D and service abroad are decided by Siemens Energy global (CALL p.8, p.10). Not in any source: working capital and receivables; why CFO fell; the margin split of Solutions (41.7% of revenue, project work); related-party dealings with the parent; any price move cause on the results day.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA TTM read with order-book cover; cross-check: P/E LTM. P/E on 5-year average EPS is not_found (only three years of EPS after the 2025 listing).
- Section C numbers: market cap Rs 118,662.9 cr (02-Dec-2026); net debt -4,458.9 cr (net cash, 30-Sep-2026); TTM EBITDA Rs 2,367.0 cr (Dec-2025 to Sep-2026, screener operating profit); EV Rs 114,204.0 cr; **EV/EBITDA TTM 48.25x**; P/E LTM 66.63x; forward P/E 1y / 2y 55.0x / 45.1x; P/B 19.87x; dividend yield 0.12% (screener, 09-Dec-2026).
- Deck over screener: for the same twelve months the deck prints profit from operations of Rs 22.2 bn = Rs 2,220 cr (PPT p.31), against 2,367 in section C; on the deck figure EV/profit from operations is 114,204 / 2,220 = 51.4x (d). The workbook's FY26 operating profit is 2,166 cr (pack s.1). Order-book cover 1.99x (d, above).
- What it asks: the street's own FY1 revenue growth estimate is 22.6% and FY1 / FY2 EPS growth 17.7% / 43.5% (workbook, 02-Dec-2026), against +30.9% delivered in FY26. Does the Rs 203.6 bn backlog turn into growth of that size at a margin near 20%, and does inflow, which grew 11.2% in FY26, keep the backlog at about two years of revenue? The multiple does not allow for margin falling back toward FY25's 16.7% underlying (PPT p.20).
- Price 3,332.10 (02-Dec-2026): 1m +18.9%, 3m +5.0%, 6m -9.6%, 1y +5.5%; 16.0% below the 52-week high. Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 75.00% (0.00 pp), MF 3.56% (-0.21 pp), FII 7.60% (-0.12 pp), pledge n/a. Street: 16 recommendations, buy ratio 0.8125 (0.5625 three months ago) (workbook).

### Data gaps
- Rows `revenue_growth` and `ebitda_margin` (shared) are empty with status not_disclosed ("searched deck and concall; both report FY26 only"), but the deck prints Q4 FY26 columns on PPT p.31 (revenue +30.4%, profit from operations margin 22.6% vs 16.9%). Both are marked G from PPT p.31; the B rows were not overwritten. A re-fetch is suggested.
- `code_net_debt`: no guidance and no prior-year cash in pack, so n/d; net cash shown as a fact only.
- `working_capital_days`: not disclosed anywhere; `capex_committed`: no py, no guidance, so n/d.
- `code_pledged_pct` not_found (blank = none reported).
- Every deck row has an empty pq (full-year lines); backlog and inflow pq come from PL (Apr-Jun 2026), whose Q3 inflow is "calculated" by PL. Employees py is "not disclosed" in the row though the deck prints +12%.
- Prior-year cash is not in the pack, so net-cash direction is not shown. Cause of the FY26 CFO fall is not in the pack.
- Basis: `quarterly.csv` is standalone; the deck states no basis; PL is consolidated. Three operating-profit figures for FY26: workbook 2,166 cr, deck 2,220 cr, screener TTM 2,367 cr (deck used).
- Workbook P/B note says equity is "FY26 (31-Mar-26)", but the company's year ends 30-Sep; the equity date behind 19.87x is unconfirmed.
- `pe_on_5y_avg_eps` and `ltm_vs_5y_avg_eps` not_found (only three fiscal-year EPS).
- Concall and deck come from screener.in (S3 empty for Q2FY27); no Q2FY27 broker report (the PL report of 07-Aug-2026 pre-dates the results); QS all NA; no news; no manager comments; no previous card or thesis (setup quarter). Segment backlog and inflow were disclosed for the first time this call (CALL p.6), so there is no earlier segment trend beyond the FY25 columns.

## Lens: infra
**Role:** held (start weight 3.00%). **Sub-sector:** heavy_electrical (review group electrical_equipment).
**Theme fit:** Infra: passes the sub-sector inclusion test: Power Transmission 58.7% and Power Generation 41.3% of FY26 revenue (PPT p.21), both power equipment and service for utilities and industry; products and solutions together 35.9% + 41.7% = 77.6% (d) and services on the installed fleet 22.4% (PPT p.21). Profile template fit is "partly_fits" because Solutions is project work.
**Rule result:** HOLD because no core KPI is R (one of six core rows is n/d, none R), every hard check passes, there is no governance event and no guidance cut (none exists), and theme fit holds. **Call: HOLD**
**Why:** Backlog about 2.0x revenue, revenue +30.9%, underlying margin 20.2% vs 16.7%, and capacity doubling on the stated plan. **Main worry:** FY26 order inflow +11.2% against revenue +30.9% with PG inflow down, and operating cash flow down 61.3% (d) with no working-capital disclosure.
**Next-quarter triggers (from break_signals; thresholds proposed for the manager):**
1. Order backlog (`order_book`, shared yes) below Rs 203.6 bn (30-Sep-2026) at the quarter ended 31-Dec-2026 (inflow lower than revenue): **14-Feb-2027 (regulatory deadline)** -> REVIEW. Rests on break signal 1.
2. Profit from operations margin (`profit_from_operations_margin`, shared no; the shared `ebitda_margin` row is empty) below 20.2% (FY26 underlying, PPT p.20) in the quarter: **14-Feb-2027 (regulatory deadline)** -> REVIEW. Rests on break signal 4.
3. PG order backlog (PPT p.22, no kpi_id; the nearest KPI row `order_inflow_pg` is PG inflow, Rs 45.5 bn in FY26, shared no) below Rs 57.5 bn (PPT p.22), or the segment backlog and inflow no longer printed: **14-Feb-2027 (regulatory deadline)** -> REVIEW. Rests on break signal 2.
**Thesis:** status proposed (first cycle). Drivers: (1) backlog converts to revenue (`order_book`, `revenue`); (2) inflow keeps pace with revenue (`order_inflow`, `order_inflow_pg`); (3) underlying margin holds near 20% (`profit_from_operations_margin_underlying`); (4) capacity doubling on schedule (`capacity_expansion`). Kill criteria (proposed): two or more core KPIs R; backlog cover below 1.5x trailing revenue with inflow down YoY; underlying margin back at or below FY25's 16.7%; Kalwa and Chhatrapati Sambhajinagar doubled capacity not operating by 31-Dec-2027 ("next year" per the CEO on 27-Nov-2026).

### SIEMENS (`cycles/2026Q4/cards/SIEMENS.md`, `SIEMENS.json`)

Checker verdict: **pass** (0 issues; `checks/SIEMENS.json`).

# Siemens Ltd (SIEMENS): infra HOLD-REVIEW | ai_dc HOLD-REVIEW

**Thesis (one line):** Siemens Ltd is held as an electrification and rail equipment maker (Smart Infrastructure 56.2% of 6M Sep-2026 revenue, Mobility 21.2%, Digital Industries 21.4%) whose orders, revenue and record backlog are growing fast while EBITDA margin has not recovered to last year's level because commodity and FX costs run ahead of price increases (proposed thesis, setup quarter).
**Quarter in one line:** Orders +37.8% (Rs 62.3 bn, but only +7.0% excluding Mobility (d)), revenue +17.0%, backlog +12.0% to a record Rs 470.3 bn; EBITDA flat at Rs 6.3 bn so margin 11.0% vs 12.8% a year ago (up from 9.2% in Q1); price down 7.0% (d) from the Rs 4,011 quoted at the last rebalance comment while the returns file shows -0.4%, a gap with no cause found.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1, lookback 31-Aug to 30-Nov-2026): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity: % of days Rs 10 lakh < 25% of the day's value 100 vs >= 90, Rs 10 lakh as % of average daily value 0.1071 vs < 20, as % of least-traded day 0.3228 vs < 50 (liquidity overall 1 vs 1); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` not_found, flag shows 1); MF holding 3.5832% vs >= 2.5; default probability (SDP) 0.0207 vs < 0.2. PSU check 1 (not PSU, context). All seven pass, so no dedicated review. No banner on either lens (`stage1/infra/candidate_status.csv` and `stage1/ai_dc/candidate_status.csv`: status "held"). Soft checks failing, context only (workbook fail comment): value_score 0.3824 vs cut-off 0.49325 (bottom quintile); fwd_pe_1y 75.3865 vs 73.0106; fwd_pe_2y 57.035 vs 52.8981; roe, net_income_1y_cagr, net_income_3y_cagr and stg_score are blank (nan), see Data gaps.

### KPI marks (infra: heavy_electrical / review group electrical_equipment; ai_dc: electrical_infra / review group electrical_dc; against the company's own guidance and trend)
Notes on basis. (a) Page numbers are the `--- page N ---` markers of the screener text files (call: `transcript_Nov_2026.txt`, 25-Nov-2026; deck: `ppt_Nov_2026.txt`, 25-Nov-2026), the same as the profile and section B. (b) Where section B shows "not disclosed" for pq or py, I derive a pq or py only from cited deck or call figures and mark it (d). (c) Q1 FY27 figures come from the Q1 FY27 numbers quoted in the 16-Sep-2026 manager comment (pack s.9) and from the Motilal Oswal Q1 FY27 report (`broker/Q1FY27/Main_SIEMENS_Q1FY27_83777d722e2c43be19b3a87b.json`: "Order inflow increased by 16.5% to INR63.3b, taking the overall order book to INR467b" (page 1, 11-Aug-2026)), shown as cited sources, not section B rows.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| **Sub-sector KPIs: infra / heavy_electrical (pack s.10)** | | | | | |
| Order inflow (`order_inflow`; ai_dc twin `order_inflow_book`) | yes | A | Rs 62.3 bn, +37.8% YoY | py 45.2 (Q2 FY26). pq: not in B; Q1 FY27 new orders 63.3 (d, H1 125.6 - Q2 62.3 = 63.3; MOSL Q1 p.1 also prints INR63.3b), so Q2 is -1.6% QoQ (d, 62.3 / 63.3 - 1). Growth rate rose from +16.5% in Q1 (MOSL Q1) to +37.8%. Mobility is the swing: Q2 Mobility orders 21.3 vs py 6.9; excluding Mobility, Q2 orders are 41.0 (d, 62.3 - 21.3) vs py 38.3 (d, 45.2 - 6.9), +7.0% (d); vs Q1 50.9 (d, 63.3 - 12.4, Mobility Q1 12.4 = 33.7 - 21.3), -19.4% (d). Management: "please read it as lumpy order index rather than a run rate" (CFO, call p.6). Improving YoY but not QoQ, so A by the rule. No order guidance | B `order_inflow`, `order_inflow_book`, `new_orders` (Q2 FY27); deck p.14, p.17, p.18; call p.5, p.6 |
| Order book (`order_book`) | yes | G | Rs 470.3 bn at 30-Sep-2026, +12.0% YoY; record | py 419.8 (30-Sep-25). pq: not in B; Q1 backlog Rs 46,670 cr = 466.7 bn (pack s.9, 16-Sep-2026; MOSL Q1 p.1 "INR467b"), so +0.8% QoQ (d, 470.3 / 466.7 - 1). Improving YoY and QoQ. Backlog +12.0% is below revenue +17.0%, so cover is thinning (see What the price assumes). No backlog guidance | B `order_book`, `order_backlog`; deck p.14; pack s.9 |
| Revenue execution (`revenue_growth`) | yes | G | Rs 57.3 bn, +17.0% YoY | py 49.0 (Q2 FY26). pq: not in B; screener Q1 FY27 Rs 4,714 cr vs Q2 Rs 5,734 cr, +21.6% QoQ (d, 5,734 / 4,714 - 1; the deck's 57.3 equals 5,734 cr). Q1 growth +14.8% (pack s.9), so growth accelerated. SI "record revenue quarter" (CFO, call p.5). No full-year revenue guidance (profile: none in deck or call) | B `revenue`, `revenue_growth`, `code_sales`; deck p.14; call p.5 |
| EBITDA margin (`ebitda_margin`) | yes | **R** | 11.0% (EBITDA Rs 6.3 bn, flat YoY) | py 12.8% (Q2 FY26); pq 9.2% (Q1 FY27, CFO sentence). Up 180 bp QoQ (d, 11.0 - 9.2) but down 180 bp YoY, and the 6M margin is 10.2% vs 12.8%. YoY decline is not new: Q1 9.1% (d, screener 431 / 4,714) vs 12.6% (d, 517 / 4,108); Dec-2025 11.0% (d, 422 / 3,831) vs Dec-2024 11.5% (d, 387 / 3,360); worse YoY in each of the last 4 quarters on screener numbers (rounded), so R by "worse YoY two quarters running". No margin guidance: CEO "how that will play out in the next year or two, I cannot predict" (call p.13). Deck over screener: deck EBITDA 6.3 bn and 11.0% used (screener 626 cr / 10.9%, gap small) | B `ebitda_margin`; deck p.14, p.18; call p.4, p.5, p.13; pack s.2 |
| Capacity expansion (`capacity_expansion`; ai_dc twin `capacity_additions`) | yes | n/d | no figure | status not_disclosed; no py, pq or pye. Qualitative only: deck "Localization and Capacity Expansions are on track" (p.8), Goa GIS and vacuum-interrupter plant. No basis, so no grade | B rows empty; deck p.8, p.21; call p.4 |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed | status not_disclosed; no days, no balance sheet in pack. Qualitative: CFO "Net Cash from operating activities was 13.1, supported by strong collections and improved working capital execution." (call p.6). No basis, so no grade | B row empty; call p.6 |
| **Sub-sector KPIs: ai_dc / electrical_infra (pack s.10)** | | | | | |
| DC orders (`dc_orders`; profile `dc_share_of_si_orders`) | yes | n/d | 8 to 10% of SI order income (verbal range, no quarter stated) | py, pq not disclosed. CEO: "As I mentioned earlier on, in an earlier analyst call, the data center business is roughly in the range of 8 to 10% of our Smart Infrastructure order income" (call p.8); the earlier call is not in the pack, so no trend. Named Q2 win: the deck slide of major orders lists "Data Centre Hyperscalers" with "Building & chiller plant management" and "LV / MV power distribution equipment" (deck p.7), no value. No basis, so no grade | B `dc_orders`, `dc_share_of_si_orders`; call p.8; deck p.7 |
| EBITDA margin (`ebitda_margin`) | yes | **R** | 11.0% | as above (same row) | as above |
| **Company KPIs (profile)** | | | | | |
| Material cost % of revenue (`material_cost_pct`) | no | A | 73% | py 70% (Q2 FY26); pq not disclosed. Other costs fell to 16% from 17% (CFO, call p.5). One quarter worse YoY with no earlier quarter shown, so A | B `material_cost_pct`; call p.5, p.14 |
| DI book-to-bill (`di_book_to_bill`) | no | G | 1.02 | py 0.98 (d, 10.2 / 10.4); pq 0.88 (d, (21.4 - 11.4) / (22.4 - 11.1)). B holds no py or pq; both derived from deck p.15 | B `di_book_to_bill`; deck p.15 |
| DI EBITDA margin (`di_ebitda_margin`) | no | **R** | 6.2% | py 7.5% (Q2 FY26); pq 5.6% (call p.5). Guidance corridor cut: CFO "A while ago, we gave you the indication, the range should be somewhere between 6% and 8%. Based on the current environment, I would rather say it's between 5% and 7%." (call p.12). Sequence 1.3%, 2.6%, 5.6%, 6.2% (call p.5) is improving, and 6.2% sits inside the new corridor, but a cut corridor is R by the rule. Not a core sub-sector KPI, so it does not move the rule result alone | B `di_ebitda_margin`, `guidance_di_ebitda_margin_corridor...`; call p.5, p.12 |
| SI revenue share (`si_revenue_share`) | no | n/d | no row value | status not_found (deck p.19 pairs unlabelled in the fetch). A mix line, not a performance line; the profile records the settled figure | B row empty; gap |
| MO book-to-bill (`mo_book_to_bill`) | no | G | 1.65 (H1 1.52) | py, pq not in B. pq 1.35 (d, Q1 orders 12.4 / Q1 revenue 9.2, each = 6M less Q2, deck p.17). Improving; lumpy, read at half-year | B `mo_book_to_bill`; deck p.17; call p.6 |
| MO EBITDA margin (`mo_ebitda_margin`) | no | A | H1 9.4%; Q2 8.1% | H1 +50 bp YoY, so py H1 8.9% (d, 9.4 - 0.5); Q2 8.1% vs 11.1% a year ago. H1 better, Q2 worse: mixed. Management: "it would not be correct to look at the margins of Mobility on a quarter-by-quarter slice" (CEO, call p.15) | B `mo_ebitda_margin`; call p.6, p.15; deck p.17 |
| Export share (`export_share`) | no | A | 13% (deck 12.9%) | py 13.0% (6M Sep 2025, deck p.19). Flat. No target: CEO "this is definitely an area that we are looking at very clearly" (call p.14) | B `export_share`; call p.7, p.14; deck p.19 |
| Locomotive deliveries (`locomotive_deliveries`) | no | A | FY27 target 80; H1 count not given | Guidance kept: CEO "I'm delighted to say we delivered the first year, 40, bang on target. And this year we will deliver 80 as well, bang on target." (call p.13). FY26 40 met. The analyst asked how many were done in H1; the answer gave no count, so progress is untested and the target is back-ended | B `locomotive_deliveries`, `guidance_locomotive_deliveries_fy27`; call p.13 |
| **Balance sheet** | | | | | |
| Cash and net cash (`code_cash_st_investments`, `code_total_debt`) | no | A | cash Rs 8,891.7 cr at 30-Sep-2026 | pye: cash Rs 6,057 cr at 31-Mar-2026 (pack s.1), so +2,834.7 (d); net cash Rs 5,750.2 cr at 31-Mar-2026 (pack s.C). Debt at 30-Sep-2026 is not in the pack (FY-end debt Rs 306.6 cr). One-off sale proceeds are inside the period (see earnings quality), so A | B `code_cash_st_investments` (DB freeze 04-Dec-2026), `code_total_debt`; pack s.1, s.C |
| **Cash flow** | | | | | |
| Operating cash flow (`operating_cash_flow`) | no | n/d | Rs 13.1 bn in H1 FY27 | py not disclosed; no pq for an H1 line. FY26 (an 18-month year) CFO was Rs -535 cr (workbook), not like-for-like. No basis, so no grade; read against PBT below | B `operating_cash_flow`; call p.5; workbook |
| **Profit (low weight)** | | | | | |
| PBT (`profit_before_tax`) | no | A | Rs 6.8 bn | py 6.6 (+3.0% (d)). H1 11.4 vs 12.3, -7.3% (d). Helped by higher other income (CFO, call p.5; screener Rs 152 cr vs 126) while EBITDA is flat | B `profit_before_tax`; deck p.14, p.18 |
| Net profit (`code_net_profit`) | no | A | Rs 504 cr (screener) | py 485, +3.9% (d). pq 2,143 is not comparable: it holds the one-off gain on the LVM sale (pack s.9). Deck prints no net profit line | B `code_net_profit`; pack s.2, s.9 |

Red marks: 2 (`ebitda_margin`, `di_ebitda_margin`); core (sub-sector KPI) reds: 1 (`ebitda_margin`). Green: order book, revenue execution, DI book-to-bill, MO book-to-bill. Amber: order inflow, material cost, MO margin, export share, locomotives, cash, PBT, net profit. n/d: capacity, working capital, DC orders, SI share, operating cash flow.

### Guidance and earnings quality
- **Guidance.** Kept or not given, one cut. Cut: DI EBITDA margin corridor from 6% to 8% to 5% to 7% (CFO, call p.12, quoted above); the CEO adds that the margin can be volatile with FX, positively and negatively, and with mark-to-market on hedges (call p.12). Kept: locomotives 80 in FY27 (call p.13). Not given: full-year revenue or EBITDA guidance (profile; deck and call read), margin recovery to the earlier 13 to 14% (CEO, call p.13, quoted above), export share target, metro rolling-stock factory ("That decision is still under review." call p.8), capex amount (CEO: "we will disclose them to the markets following approval from the Board", call p.7). Pricing: "we will continue to do pricing increases as and when we believe it makes sense to do so" (CEO, call p.16); "List price increases have been done. Part of them have stuck." (CEO, call p.9).
- **Misses and cuts in the last 4 quarters.** Cuts found: the DI corridor above. Margin misses against a stated target: none, because no margin target is given. Earlier quarters' guidance is not in the pack.
- **One-offs and other income.** Q1 FY27 profit holds the gain on the LVM (low voltage motors) sale: manager comment 16-Sep-2026 says "reported net profit of Rs 2,143 cr is almost entirely a one-time Rs 2,099 cr gain on the LVM sale"; screener Q1 other income Rs 1,917 cr, PBT Rs 2,262 cr (pack s.2). Workbook net income for Q1 is Rs 343.3 cr against screener 2,143 (pack s.2 check), shown not resolved; the workbook LTM net income Rs 1,470.1 cr appears to exclude the gain (my reading). Q2 other income Rs 152 cr vs 126 (+20.6% (d), screener; deck prints no other-income line). The CFO says PBT was "Supported by higher Other Income" (call p.5). Q2 EBITDA is flat (6.3 vs 6.3) so the PBT rise of Rs 0.2 bn (6.8 vs 6.6) comes from other income and not from operations. Depreciation Rs 89 cr vs 69, +29.0% (d, screener); interest Rs 13 cr vs 4.
- **Profit vs operating cash flow.** H1 operating cash flow Rs 13.1 bn against H1 PBT Rs 11.4 bn is 1.15x (d, 13.1 / 11.4), "supported by strong collections and improved working capital execution" (CFO, call p.6). FY26 CFO was Rs -535 cr on an 18-month year (workbook), so the H1 figure is a sharp turn. Whether the H1 figure includes tax paid on the LVM gain is not stated.
- **Net debt direction.** Net cash Rs 5,750.2 cr at 31-Mar-2026 (pack s.C, FY-end debt and cash both at that date); cash Rs 8,891.7 cr at 30-Sep-2026 (B, DB freeze 04-Dec-2026). Debt at 30-Sep-2026 is not in the pack; using FY-end debt Rs 306.6 cr, net cash is about Rs 8,585.1 cr (d, 8,891.7 - 306.6, mixed dates). Direction: more net cash, helped by the LVM sale (proceeds not stated in the pack).
- **Receivables / working capital.** Days not in the pack; qualitative only (above). Broker risks name working capital and capex build: PL Capital 26-Nov-2026 lists significant capex and inventory build for capacity expansion as a risk to cash conversion until order visibility converts to revenue (pack s.6, broker view, paraphrase).

### Return since the last rebalance
- infra lens: -0.4% (16-Sep-2026 to 03-Dec-2026); vs benchmark -7.1 pp (benchmark about +6.7% (d, -0.4 + 7.1)); sub-sector -3.8 pp; stock-specific -3.2 pp (rounded, -3.8 - 3.2 = -7.0 vs -7.1); contribution -0.01 pp. Source: pack s.3 (`returns_SCTR_0005.csv`).
- ai_dc lens: -0.6% (17-Sep-2026 to 03-Dec-2026); vs benchmark -6.7 pp; sub-sector -7.3 pp; stock-specific +0.6 pp (check: -7.3 + 0.6 = -6.7); contribution -0.04 pp. Source: pack s.3 (`returns_SCNM_0027.csv`).
- **Stock-specific cause: no cause found.** Dated events in or near the window: results 06-Nov-2026 (pack s.1, s.8); YES Securities re-initiation at Reduce 22-Nov-2026; Emkay Buy and PL Capital Accumulate 25 and 26-Nov-2026 (pack s.6); the call 25-Nov-2026. The pack holds no daily price moves, so none of these can be tied to the stock-specific part, and I do not stretch the link. The one-month price change to 02-Dec-2026 was +12.9% (pack s.1).
- **A gap I cannot close.** The manager comment of 16-Sep-2026 quotes CMP Rs 4,011; the workbook close on 02-Dec-2026 is Rs 3,730.00, which is -7.0% (d, 3,730 / 4,011 - 1), while the returns files show -0.4% and -0.6%. The three-month price change in the workbook is -7.4%. Source of the difference (dates, a corporate action or a payout after the LVM sale) is not in the pack; flagged under Data gaps.

### The story
1. **Investment hypothesis.** Management (Wolfgang Wrumnig, CFO): "my central message is strong growth with margins recovering sequentially, but still below last year." (call p.4). CEO Sunil Mathur: "So the quality of our Order Backlog continues to be robust." (call p.7) and "the underlying margins continue to be robust" (call p.8), with the caveat "How the commodity prices will develop, we cannot predict, but that will continue to have an impact on the margins going ahead." (call p.8). Street: Emkay 25-Nov-2026 Buy, TP Rs 4,300 (unchanged), CMP Rs 3,578; PL Capital 26-Nov-2026 Accumulate, TP Rs 3,821 (previous 3,850), CMP Rs 3,581; YES Securities 22-Nov-2026 Reduce, TP Rs 3,400 (re-initiation), CMP Rs 3,583; Nomura Neutral, TP Rs 3,944 (news, 27-Nov-2026, pack s.8). Q1 FY27 reports: Motilal Oswal Neutral TP 3,600; PL Capital Hold TP 3,831 (pack s.6). What has to be true: margin keeps recovering from 11.0% toward last year's 12.8% as list-price increases stick and commodity and FX stop rising (management cannot predict either); SI orders pick up after a muted Q2 (+5.4%, book-to-bill 0.91); Mobility delivers 80 locomotives in FY27; Goa localisation lifts SI margin over time ("It won't necessarily be a big bang", CEO, call p.15).
2. **Catalysts (dated).** Q3 FY27 results by 14-Feb-2027 (regulatory deadline): margin vs the 11.0% reached in Q2, SI book-to-bill vs 0.91, DI margin vs the 5% floor of the new corridor, any DC share update. India-EU FTA expected in effect by January 2027 (deck p.5; CEO "at the end of the year the expectation that the India EU-FTA will be signed off", call p.3; limited direct effect per CEO). Q4 and FY27 results by 30-May-2027 (regulatory deadline): the 80-locomotive count and Mobility's half-year margin. Metro rolling-stock factory decision: no date given.
3. **Risks, ranked (number that would show it).** (a) Margin: Q3 EBITDA margin back below 11.0% (Q2) or below Q1's 9.2% (B). (b) Order quality: Q2 orders excluding Mobility +7.0% YoY (d) and SI book-to-bill 0.91 (call p.6); watch SI orders in Q3 against Rs 29.6 bn. (c) Backlog thinning: backlog +12.0% vs revenue +17.0% (deck p.14). (d) DI import and FX exposure: DI margin 6.2% in a 5% to 7% corridor (call p.12). (e) Mobility lumpiness and execution: Q2 margin 8.1% vs 11.1% (call p.6); 80-locomotive target with no H1 count. (f) Cash: Q1 FY27 and Q2 other income and sale proceeds flatter profit and cash; FY26 CFO Rs -535 cr (workbook). (g) Valuation (context only, see below).
4. **QS vs our marks.** QS 6.5 (previous 7.0, as_of 01-Dec-2026; previous as_of 07-Sep-2026): MGS NA, RSS NA (no concall score for Q2 FY27 anchored at or before 01-Dec-2026), BOS 7 (previous 4), BRS 6 (6), NPS 8 (8), NNS 5 (previous 10); averaged over 4 of 6 dimensions. Agree: both show strong growth and margin pressure (BRS 6, NNS 5 vs the margin R). Disagree: QS fell only 0.5 while news negatives halved (10 to 5, lower is worse) and the margin has fallen YoY for four straight quarters; BOS rose 4 to 7 even though one of three Q2 brokers rates Reduce. Two QS dimensions are missing, so QS has no read of the call; the marks do.
5. **Bear case the marks miss, and material gaps.** (i) YES Securities (22-Nov-2026) rates Reduce with TP Rs 3,400 (pack s.6); the QS line on it reads "limited valuation comfort and execution/margin risks" (pack s.5, QS wording, not the broker's). (ii) Related-party dealings with the parent at below-market valuations were flagged by Motilal Oswal as a governance overhang (manager comment 16-Sep-2026, pack s.9; broker view, not management); not one of the rule's governance triggers, shown for the manager. (iii) An analyst (Harshit Patel, Equirus) put an "INR 1800 crore allocation for bogie, gearboxes and motors from the parent" in a question (call p.8); the CEO's answer did not confirm or give an amount, so it is not a company statement. (iv) The mark-to-market hedging effect: CEO "There will be mark to market impacts that will happen, but those are basically timing related" (call p.10). (v) The 18-month FY26 year and the LVM sale make year-on-year comparisons on screener data uneven (Q1 FY27). Material but in none of the sources: H1 locomotives delivered; capex amount for Goa, Aurangabad, Nashik or the metro factory; working-capital days; the debt balance at 30-Sep-2026; the reason for the price versus returns-file gap. **Profile may be stale (RVNL catenary order):** the deck names a rail electrification order from RVNL for advanced catenary systems for 102.5 track km (Rishikesh-Karnaprayag, deck p.7; CEO "over 100 kilometers of catenary", call p.4), with no order value. Mobility is 21.2% of 6M revenue and no form line covers contract wins, so it adds one named win and does not change the thesis.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA TTM and order-book cover; cross-check: P/E LTM. Not used: P/E LTM alone (flatters at a cycle peak), P/B (profile). The profile says P/E on 5-year average EPS is not available (18-month FY26), and pack s.C shows `pe_on_5y_avg_eps` not_found (EPS FY22-26: 35.43, 55.06, 55.05, null, 65.55).
- Market cap Rs 132,832.9 cr (02-Dec-2026). EV/EBITDA TTM 66.09x as computed (EV Rs 127,082.7 cr = mcap less FY-end net cash Rs 5,750.2 cr at 31-Mar-2026; TTM EBITDA Rs 1,923.0 cr, Dec 2025 to Sep 2026, screener operating profit). Later company figure: cash Rs 8,891.7 cr at 30-Sep-2026; with FY-end debt Rs 306.6 cr, net cash is Rs 8,585.1 cr (d), EV Rs 124,247.8 cr (d, 132,832.9 - 8,585.1) and EV/EBITDA 64.61x (d, 124,247.8 / 1,923.0). I show both because the 30-Sep debt is not in the pack; the TTM window and 18-month year need a check before this number is used (pack s.C needs_input).
- Order-book cover (d): backlog Rs 47,030 cr (470.3 bn) over TTM revenue Rs 18,897 cr (3,831 + 4,618 + 4,714 + 5,734, pack s.2) is 2.49x; over H1 FY27 revenue annualised (4,714 + 5,734) x 2 = 20,896 it is 2.25x. The backlog mixes short-cycle SI and DI (CEO: "three to six months, maximum a year", call p.12) with long-cycle Mobility, so cover is only a rough read.
- P/E LTM 90.36x (cross-check, workbook 02-Dec-2026; LTM EPS Rs 44.31, DB freeze 04-Dec-2026); forward P/E 1y 75.4x and 2y 57.0x; P/B 9.60x; dividend yield 0.49% (screener, 09-Dec-2026). Workbook estimates: FY1 EPS growth 11.7%, FY2 47.6% (FY1 revenue growth -17.3% is a base effect of the 18-month FY26, my reading).
- What the numbers ask: at 66x trailing EBITDA and 75x one-year forward earnings, does Siemens need EBITDA margin back to the 12.8% of a year ago, plus the backlog converting at today's growth, to earn the FY2 EPS growth of 47.6% the workbook shows? Management gives no margin target (CEO, call p.13), and the trailing EBITDA is the base for a margin that is still 180 bp below last year.
- Price Rs 3,730.00 (02-Dec-2026); change 1m +12.9%, 3m -7.4%, 6m +0.5%, 1y +13.1%; 10.1% below the 52-week high. Broker targets against that price (d): Emkay Rs 4,300 is 15.3% above, PL Capital Rs 3,821 is 2.4% above, Nomura Rs 3,944 is 5.7% above, YES Securities Rs 3,400 is 8.8% below.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 75.00% (0.00 pp), MF 3.58% (-0.33 pp), FII 6.76% (+0.29 pp); pledge n/a. Street: 26 recommendations, buy ratio 0.46 (3 months ago 0.36).
- Manager comment 16-Sep-2026 (SCNM_0027, Manu) set the condition to revisit as "EBITDA margin recovers toward the 10.4% three-year median in a quarter carrying no one-off gains". Q2 margin 11.0% is above that figure, but is below the 12.8% of a year ago; the comment's 10.4% base is not in the pack. Shown as context for the manager, not as a mark.

### Data gaps
- Concall and investor presentation not on S3 (pack gaps `concall_s3`, `ppt_s3`); filled from the screener.in transcript and PDF text (raw, 25-Nov-2026). Concall summary, positives, negatives and plans are therefore not in the pack; I read the transcript in full.
- `capacity_expansion` / `capacity_additions` and `working_capital_days`: not_disclosed. `si_revenue_share`: not_found (unlabelled deck p.19 pairs). `code_pledged_pct`: not_found (blank = none reported).
- Q1 FY27 group orders, revenue, backlog, PBT and the Q1 deck are not printed in the Q2 deck (B pq "not disclosed"); Q1 values above come from the 16-Sep-2026 manager comment and the Motilal Oswal Q1 file, as cited. The Q1 EBITDA margin differs between the CFO (9.2%, used by B) and the manager comment (8.4%); the company figure is used, gap shown.
- Source conflicts, shown not resolved: Mobility H1 revenue "up 30%" in the CFO's words (call p.6) vs +13.1% in the deck (22.1 vs 19.6, deck p.17), deck used; news item of 27-Nov-2026 says Q2 EBITDA margin down 150 bp and gross margin down 260 bp, the deck and CFO say 180 bp (deck used); workbook net income for Jun-2026 Rs 343.3 cr vs screener Rs 2,143 cr (the gain).
- Workbook blanks: roe, net_income_1y_cagr, net_income_3y_cagr, stg_score are nan (FY25 missing after the 18-month year).
- Debt at 30-Sep-2026, share count, capex amounts, H1 locomotive deliveries and any DC capacity figure are not in the pack.
- Price vs returns-file gap (-7.0% vs -0.4%) not explained.

## Lens: infra
**Role:** held (start weight 3.00%). **Sub-sector:** heavy_electrical (review group electrical_equipment).
**Theme fit:** passes the sub-sector inclusion test: Siemens is a seed member of heavy_electrical (config/sectors/infra.yaml `include`, held) and makes medium-voltage and low-voltage switchgear, gas-insulated switchgear (Goa) and rail electrification; revenue relied on: Smart Infrastructure 56.2% (d, 58.7 / 104.5, deck p.16, p.19) plus Mobility 21.2% (deck p.17) = 77.4% (d) of 6M revenue from electrification and rail; Digital Industries 21.4% is industrial automation, not relied on.
**Rule result:** HOLD-REVIEW because one core KPI is R (`ebitda_margin`, worse YoY two quarters running, indeed four) and no second core KPI is R; hard checks all pass. **Call: HOLD-REVIEW**
**Why:** orders, revenue and backlog all grew (orders +37.8%, revenue +17.0%, backlog +12.0%) but the margin, the only core red, is still 180 bp below last year. **Main worry:** commodity and FX costs that management says it cannot predict, with orders ex-Mobility up only 7.0% (d).
**Next-quarter triggers (1-3, from break_signals):**
1. EBITDA margin (`ebitda_margin`, shared yes): Q3 FY27 margin below 11.0% (the Q2 level) -> REVIEW; **14-Feb-2027** (regulatory deadline).
2. Backlog vs revenue (`order_book`, shared yes): Q3 backlog growth YoY below 12.0% while revenue growth stays above it (Q2: backlog +12.0%, revenue +17.0%) -> REVIEW; **14-Feb-2027** (regulatory deadline).
3. DI margin (`di_ebitda_margin`, shared no): Q3 DI EBITDA margin below 5% (floor of the new corridor, call p.12) -> REVIEW; **14-Feb-2027** (regulatory deadline).
**Thesis:** status proposed (first cycle). Drivers: (1) order flow holds up beyond Mobility (`order_inflow`, A); (2) backlog converts to revenue (`order_book` G, `revenue_growth` G); (3) margin recovers from 11.0% toward 12.8% as pricing sticks (`ebitda_margin`, R); (4) 80 locomotives in FY27 (`locomotive_deliveries`, A). Kill criteria: a second core KPI R (rule: EXIT); Q3 margin below Q1's 9.2%; backlog falling YoY; locomotives clearly below 80 at the Q4 results (30-May-2027, regulatory deadline).

