# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `electrical_equipment`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: heavy_electrical, capital_goods. Holdings in this group: CGPOWER, ENRIN, SIEMENS. Universe names: 21.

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
| CGPOWER | held | Q2 FY27 | 10,000 | MVA | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.2 | 2026-10-25 | ok | T3 Bhopal +10,000 MVA to 75,000 MVA in 12-15 months |
| ENRIN | held | Q2 FY27 | 20.6 | Rs bn | not stated |  | ENRIN/screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-11-27 | ok | Ujjain new transformer factory investment; Kalwa and CSN ongoing expansions Rs 7.4 bn |
| SIEMENS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-25 | not_disclosed | No capacity figure; deck p.7 and p.21 say capacity expansion and localization are on track (qualitat |
| ABB | eligible | Q2 FY27 | $60 million | USD | not stated |  | ABB/screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-20 | ok | listed-entity part of USD 75 million plan; construction 8 to 10 quarters, completion from end-2026 t |
| ATLANTAELE | eligible | Q2 FY27 | 5,000 | MVA | not stated |  | ATLANTAELE/concall/Q2FY27/Plan_ATLANTAELE_Q2FY27_6aef69 | 2026-11-06 | ok | Planned IDT facility adds around 5,000 MVA; commissioning targeted before end Q3 FY27 (plan, not yet |
| BHEL | eligible | H1 FY27 | 2,260 | MW | not stated |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-14 | definition_changed | deck prints only the H1 FY27 total; no Q2-only capacity figure |
| GVT&D | eligible | Q2 FY27 | 10 | Rs bn | not stated |  | GVT&D/concall/Q2FY27/Pos_GVT&D_Q2FY27_6aecc67cbf0d3c9c4 | 2026-11-05 | ok | roughly INR10 billion programme, about 20% incurred; over 90% to existing plants |
| POWERINDIA | eligible | Q2 FY27 | Majority of capex will c |  | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-12 | ok | Qualitative: majority of capex will complete by 2028 (p.9); no MW or GVA printed |
| QPOWER | eligible | Q2 FY27 | 4 | GW | not stated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-01 | ok | Endoks Turkey PCS facility, approximately 4 GW; manufacturing started in October per p.6; on-schedul |
| SCHNEIDER | eligible | Q2 FY27 | 211 | Rs cr | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | KMVC capex to raise vacuum interrupter and breaker capacity |
| SHILCTECH | override (banner) | Q2 FY27 | 6,500 | MVA | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-28 | ok | Additional capacity expected online by April 2027; on track (p16) |
| TARIL | override (banner) | Q2 FY27 | 35,000 | MVA | not stated |  | TARIL/concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce | 2026-10-21 | ok | Changodar expansion adds about 35,000 MVA, near completion; commercial production around Diwali (dec |
| TDPOWERSYS | eligible | Q2 FY27 | calendar Q1 of 2028 | as printed | not stated |  | TDPOWERSYS/screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-13 | ok | target date for fourth (Siemens Energy) plant per management; no capacity figure printed |
| TRITURBINE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no capacity figure or schedule |
| VOLTAMP | eligible | Q2 FY27 | 6,000 | MVA | not stated |  | VOLTAMP/broker/Q2FY27/Main_VOLTAMP_Q2FY27_d37ec367f6834: p.1 | 2026-11-20 | ok | Jarod plant from Q3FY27 adds 6,000 MVA on annual basis; broker expectation, not company guidance |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 14.2 | % | consolidated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.4 | 2026-10-25 | ok | copied from K03 (same item) |
| ENRIN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-27 | not_disclosed | searched deck and concall; both report FY26 only |
| SIEMENS | held | Q2 FY27 | 11.0% | % | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | EBITDA margin 3M Sep 2026 (12.8% prior year) |
| ABB | eligible | Q3 CY26 (Q2 FY27) | 14.8 | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | EBITDA %, Q3 CY2026 column |
| ATLANTAELE | eligible | Q2 FY27 | 15.3% | % | consolidated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-31 | ok | Q2 FY26 17.3% on same page |
| BHEL | eligible | Q2 FY27 | 13.4% | % | standalone |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-14 | ok |  |
| GVT&D | eligible | Q2 FY27 | 27.1 | % | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | ok | SHARED; same as K06 |
| POWERINDIA | eligible | Q2 FY27 | 16.5% | % | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | Same figure as op_ebitda_margin; Q2 FY26 was 15.9% |
| QPOWER | eligible | Q2 FY27 | 28.6% | % | consolidated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-01 | ok | EBITDA margin on total income; SHARED line |
| SCHNEIDER | eligible | Q2 FY27 | 8.4% | % | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | ok | EBITDA margin; EBIT margin 7.2% (K06) |
| SHILCTECH | override (banner) | Q2 FY27 | 20.8% | % | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-28 | ok | EBITDA percent excluding OI and EI |
| TARIL | override (banner) | Q2 FY27 | 16.1% | % | standalone |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | ok | standalone EBITDA margin |
| TDPOWERSYS | eligible | Q2 FY27 | 20.64% | % | consolidated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | ok | H1 FY27 19.94% also on p.30 |
| TRITURBINE | eligible | Q2 FY27 | 17.5% | % | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-11 | ok | Q2 FY26 printed as 26.3%; H1 FY27 17.7% not used |
| VOLTAMP | eligible | Q2 FY27 | 15.5% | % | consolidated |  | VOLTAMP/broker/Q2FY27/Main_VOLTAMP_Q2FY27_d37ec367f6834: p.2 | 2026-11-20 | ok | same figure as K04; EBIDTA margin line |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 236 | Rs bn | consolidated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.1 | 2026-10-25 | ok | closing order book, +58% YoY |
| ENRIN | held | Q2 FY27 | 203.6 | Rs bn | not stated |  | ENRIN/screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | ok | SHARED; copied from K01 (same item); p.9 footnote dates it 30 Sep 2026 |
| SIEMENS | held | Q2 FY27 | 470.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Same item as K04 order backlog at 30 Sep 2026; copied |
| ABB | eligible | Q2 FY27 | 12,927 | Rs cr | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | copied from order_backlog (same figure); book-to-bill not printed |
| ATLANTAELE | eligible | 30 Sep 2026 | 3,196.97 | Rs cr | not stated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-10-31 | ok | Chairman letter; p.9 prints 3,197 and 3,117 at 30 Jun 2026 |
| BHEL | eligible | 30-Sep-26 | 2,57,571 | Rs cr | not stated |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-14 | ok |  |
| GVT&D | eligible | Q2 FY27 | 214,432 | Rs mn | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | ok | SHARED; copied from K05 (same item) |
| POWERINDIA | eligible | Q2 FY27 | 33,335.4 | Rs Crs | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-12 | ok | Copied from obl |
| QPOWER | eligible | as on date (Nov 26) | 2,010 | Rs cr | consolidated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-01 | ok | printed as approx. Rs 2,010 cr; concall says excludes WinWin Speciality |
| SCHNEIDER | eligible | Q2 FY27 | 2701 | Rs cr | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | copied from K03 (same item); backlog at Sep-26, +49.6% YoY |
| SHILCTECH | override (banner) | Q2 FY27 | 550 | INR crore | not stated |  | SHILCTECH/concall/Q2FY27/Plan_SHILCTECH_Q2FY27_6aeaa91e | 2026-11-03 | ok | Order book above INR550 crore (concall summary); book-to-bill not printed |
| TARIL | override (banner) | 30.09.2026 | 7,237 | INR cr | not stated |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-13 | ok | deck p.6 also prints as on Sept 30, 2026 |
| TDPOWERSYS | eligible | 30 Sep 2026 | 23,187 | Rs mn | not stated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-12 | ok | also on p.29 total |
| TRITURBINE | eligible | 30-Sep-26 | 24,529 | Rs mn | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11-11 | ok | closing order book, same figure as K02; book-to-bill not printed |
| VOLTAMP | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched broker report; no deck or concall in pack |

**order_inflow**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 78% | % YoY | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.1 | 2026-10-25 | ok | consolidated order inflow growth; inflow Rs 85 bn (K09); power systems +137% |
| ENRIN | held | FY26 | 145.8 | Rs bn | not stated |  | ENRIN/screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | ok | SHARED; FY25 131.1 |
| SIEMENS | held | Q2 FY27 | 62.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Order inflow = new orders 3M Sep 2026, +37.8% YoY |
| ABB | eligible | Q2 FY27 | +56% | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | total orders YoY, Q3 CY2026; base orders +43% (concall p.4) |
| ATLANTAELE | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; order inflow not printed; order book 3,197 at Sep-26 vs 2,069 at Sep-25 ( |
| BHEL | eligible | Q2 FY27 | ~4,000 | Rs crore | not stated |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-14 | ok | orders in Q2 FY27, approximate; H1 FY27 ~Rs. 30,000 crore (same page) |
| GVT&D | eligible | Q2 FY27 | 24,381 | Rs mn | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | ok | SHARED; YoY +52% per concall overview file |
| POWERINDIA | eligible | Q2 FY27 | 4,120.8 | Rs Crs | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | YoY +85.9%; concall: order intake ex-HVDC +85.9% in Q2 |
| QPOWER | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no quarterly order inflow printed; order book Rs 2,010 cr (order_book); c |
| SCHNEIDER | eligible | Q2 FY27 | 50.9% | % YoY | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | Q2 orders Rs 1265 cr (K01); H1 orders +24.7% YoY |
| SHILCTECH | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | No order inflow figure in deck or concall summaries (only book and pipeline) |
| TARIL | override (banner) | Q2 FY27 | 97% | % | not stated |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok | Q2 order inflow growth YoY; H1 growth 161% on same page |
| TDPOWERSYS | eligible | Q2 FY27 | 8,244 | Rs mn | not stated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-12 | ok | p.26 text prints 8,224 for Q2; p.28 chart and transcript p.3 (8.24 bn) give 8,244 |
| TRITURBINE | eligible | Q2 FY27 | 17.2% | % | not stated |  | TRITURBINE/screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11-11 | ok | order booking YoY growth as printed; Q2 booking 7,644 Rs mn; export booking +49.8% YoY |
| VOLTAMP | eligible | Q2 FY27 |  | as printed |  |  |  |  | not_disclosed | searched broker report; no deck or concall in pack |

**revenue_growth**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 30.1 | % | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.4 | 2026-10-25 | ok | net sales YoY change, quarterly model |
| ENRIN | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-27 | not_disclosed | searched deck and concall; both report FY26 only |
| SIEMENS | held | Q2 FY27 | 57.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Revenue 3M Sep 2026, +17.0% YoY |
| ABB | eligible | Q2 FY27 | +19% | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | revenue YoY, Q3 CY2026 column |
| ATLANTAELE | eligible | Q2 FY27 | 23.1% | % | consolidated |  | ATLANTAELE/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-31 | ok | YoY revenue growth, Q2 FY27 vs Q2 FY26; no guidance figure on this line |
| BHEL | eligible | Q2 FY27 | + 24% | % | standalone |  | BHEL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-14 | ok | YoY, Q2 FY27 vs Q2 FY26 (Q2 FY26 revenue 7512) |
| GVT&D | eligible | Q2 FY27 | +32% | % | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-10-30 | ok | SHARED; Q2 revenue growth printed on p.4 |
| POWERINDIA | eligible | Q2 FY27 | 63.5% | % | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | YoY growth in revenue from operations (Q2 revenue 2,996.5 Rs Crs) |
| QPOWER | eligible | Q2 FY27 | 38.7% | % | consolidated |  | QPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-01 | ok | consolidated revenue growth YoY, chairman letter; total income up 34.1% on p.18 |
| SCHNEIDER | eligible | Q2 FY27 | 19.8% | % | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | ok | sales growth YoY |
| SHILCTECH | override (banner) | Q2 FY27 | 12% | % | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-28 | ok | Revenue from operations YoY change; QoQ change 43% |
| TARIL | override (banner) | Q2 FY27 | 66% | % | standalone |  | TARIL/screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | ok | standalone revenue growth YoY; consolidated 61% on p.29 |
| TDPOWERSYS | eligible | Q2 FY27 | 85% | % | consolidated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | ok | Total Income YoY in Q2 column; revenue from operations YoY not printed |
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

### Workbook 3: valuation (`heavy_electrical/valuation.csv`, 209 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | 128402.5 | 69.61 | 93.4911 | 147.2 | 1.577 | 16.1098 | 0.16 | -3101.0 | 125301.5 | 1800.0 | 26.0121 |
| ENRIN | held | 118662.9 | 48.25 | 66.6309 | n/m out | n/m out | 19.8672 | 0.12 | -4458.9 | 114204.0 | 2367.0 | 26.0121 |
| SIEMENS | held | 132832.9 | 66.09 | 90.3564 | n/m out | n/m out | 9.5976 | 0.49 | -5750.2 | 127082.7 | 1923.0 | 26.0121 |
| ABB | eligible | 154968.6 | n/m out | 97.7029 | n/m out | n/m out | 19.7765 | n/m out | n/m out | n/m out | n/m out | 26.0121 |
| ATLANTAELE | eligible | 11170.0 | 37.97 | 49.7553 | 116.28 | 3.858 | 12.0213 | n/m out | -49.2 | 11120.8 | 292.8 | 26.0121 |
| BHEL | eligible | 151295.7 | 92.3 | 52.5602 | 217.21 | 4.13 | 5.7864 | n/m out | -4011.8 | 147283.9 | 1595.8 | 26.0121 |
| GVT&D | eligible | 113454.2 | 58.57 | 78.9549 | 288.74 | 3.819 | 42.1717 | 0.23 | -1526.4 | 111927.8 | 1911.0 | 26.0121 |
| KANOHAR | blocked | 8024.0 | 44.66 | n/m out | 161.8 | n/m out | 21.5212 | n/m out | -56.5 | 7967.5 | 178.4 | 26.0121 |
| POWERINDIA | eligible | 142787.6 | 125.57 | 118.5431 | 377.46 | 3.328 | 27.5867 | n/m out | -4789.9 | 137997.7 | 1099.0 | 26.0121 |
| QPOWER | eligible | 12866.6 | 77.38 | 84.9755 | 224.45 | 2.775 | 23.7375 | n/m out | -212.9 | 12653.7 | 163.5 | 26.0121 |
| SCHNEIDER | eligible | 26024.1 | 83.98 | 161.55 | 164.84 | 1.242 | 33.6046 | 0.0 | 177.5 | 26201.6 | 312.0 | 26.0121 |
| SHILCTECH | override | 3698.8 | 18.48 | 29.6927 | 40.69 | 1.37 | 7.5357 | n/m out | -240.8 | 3458.0 | 187.1 | 44.0397 |
| TARIL | override | 8973.5 | 24.49 | 29.4743 | 76.13 | 2.585 | 5.9237 | n/m out | 284.6 | 9258.1 | 378.1 | 26.0121 |
| TDPOWERSYS | eligible | 20950.4 | 43.93 | 61.8832 | 146.88 | 2.44 | 19.5476 | 0.15 | -125.7 | 20824.7 | 474.0 | 26.0121 |
| TRITURBINE | eligible | 14580.8 | 33.54 | 48.863 | 56.14 | 1.208 | 10.0834 | n/m out | -833.6 | 13747.2 | 409.9 | 26.0121 |
| VOLTAMP | eligible | 9867.2 | 28.52 | 30.5212 | 38.87 | 1.273 | 5.5069 | n/m out | -114.2 | 9753.0 | 342.0 | 26.0121 |
| **min** | | 3698.8 | 18.48 | 29.47 | 38.87 | 1.21 | 5.51 | 0.0 | -5750.2 | 3458.0 | 163.5 | 26.01 |
| **median** | | 23487.25 | 48.25 | 66.63 | 147.2 | 2.51 | 17.83 | 0.15 | -240.8 | 20824.7 | 409.9 | 26.01 |
| **max** | | 154968.6 | 125.57 | 161.55 | 377.46 | 4.13 | 42.17 | 0.49 | 284.6 | 147283.9 | 2367.0 | 44.04 |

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
| CUMMINSIND | eligible | Q2 FY27 | 15.3 | % | not stated |  | CUMMINSIND/broker/Q2FY27/Main_CUMMINSIND_Q2FY27_2e88e18: p.2 | 2026-11-17 | ok | Printed as OPM (%) in broker table; no separate EBITDA line in pack |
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

### Workbook 3: valuation (`capital_goods/valuation.csv`, 88 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUMMINSIND | eligible | 118746.9 | 47.88 | 52.7298 | 72.37 | 1.43 | 14.0112 | 1.53 | -3937.3 | 114809.6 | 2398.0 | 26.0121 |
| ELECON | eligible | 10179.9 | 29.28 | 41.6033 | 32.6 | 0.784 | 4.4148 | n/m out | -580.7 | 9599.2 | 327.8 | 26.0121 |
| KIRLOSENG | eligible | 25112.3 | 24.38 | 48.7466 | 62.48 | 1.28 | 6.9367 | n/m out | 4284.8 | 29397.1 | 1205.8 | 26.0121 |
| POWERICA | eligible | 6044.8 | 19.78 | 20.2159 | 40.31 | 2.178 | 3.0359 | n/m out | -862.5 | 5182.3 | 262.0 | 26.0121 |
| THERMAX | eligible | 30888.7 | 34.36 | 52.5104 | 54.51 | 1.137 | 5.5656 | n/m out | -234.1 | 30654.7 | 892.2 | 26.0121 |
| **min** | | 6044.8 | 19.78 | 20.22 | 32.6 | 0.78 | 3.04 | 1.53 | -3937.3 | 5182.3 | 262.0 | 26.01 |
| **median** | | 25112.3 | 29.28 | 48.75 | 54.51 | 1.28 | 5.57 | 1.53 | -580.7 | 29397.1 | 892.2 | 26.01 |
| **max** | | 118746.9 | 47.88 | 52.73 | 72.37 | 2.18 | 14.01 | 1.53 | 4284.8 | 114809.6 | 2398.0 | 26.01 |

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

Checker verdict: **fail** (4 issues; `checks/CGPOWER.json`).

# CG Power and Industrial Solutions (CGPOWER): infra HOLD | ai_dc HOLD-REVIEW

**Thesis (one line):** A T&D equipment maker turning a record order book (Rs 236 bn, 1.73x trailing-12-month sales (d)) into revenue through new transformer and switchgear capacity at about 25% power-systems margins, carrying a pre-profit semiconductor venture as a cost (proposed thesis, setup quarter).
**Quarter in one line:** The numbers moved up on every core KPI (orders +78% YoY, sales +30%, EBITDA margin 14.2%); the price fell (-3.5% since the last rebalance) and the only new negative is a post-quarter regulatory closure order at one plant (MPCB, 2026-11-05).

### Eligibility (model workbook, 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All hard checks pass (1 = pass, workbook s.1; pack does not print the cut-offs for hard checks). No dedicated review needed. Liquidity: avg Rs 250.5 cr/day, 94.9% of days (workbook). Pledge value is blank in the workbook (`code_pledged_pct` not_found); the pledge check shows 1. Soft checks that fail (workbook, context only): pe 93.49 vs cut-off 92.69; fwd_pe_1y 77.41 vs 74.03; fwd_pe_2y_smart_est 58.88 vs 52.90; value_score 0.2784 vs 0.49325. No banner (held; no override or HOLD-REVIEW banner in the pack).

### KPI marks (heavy_electrical for infra; electrical_infra for ai_dc; against the company's own guidance and trend)
Company gives no numeric revenue/EBITDA guidance (guidance row: not given), so marks rest on trend plus the qualitative guidance. Trend comparators: screener.in quarterly table (pack s.2, pulled 2026-12-09), Q1FY27 concall summary (pack s.4).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (`order_inflow`) | yes | G | +78% YoY, Rs 85 bn (consolidated); power systems +137% | Standalone inflow Rs 8,016 cr, +90% YoY. Broker p.1 has a stray "INR78b" line; concall Rs 8,485 cr = 85 bn agrees with 85 (conflict shown, not resolved). No Q1 inflow figure in pack | B: Q2 FY27, broker p.1 (2026-10-25); concall Pos (2026-10-29) |
| Order book (`order_book`) | yes | G | Rs 236 bn, +58% YoY; book-to-bill 23,646 / 13,700 = 1.73x (d; TTM sales = 3,175+3,442+3,281+3,802 = 13,700 cr, pack s.2) | Standalone book Rs 21,820 cr vs Q1FY27 Rs 17,333 cr = +25.9% QoQ (d) | B: Sep-26, broker p.1; concall Pos; pack s.2, s.4 |
| Revenue execution (`revenue_growth`) | yes | G | +30.1% YoY | Jun-26 +14%, Sep-25 +21% (screener); management: sustain high double-digit power-systems growth | B: Q2 FY27, broker p.4; pack s.2 |
| EBITDA margin (`ebitda_margin`) | yes | G | 14.2% (EBITDA Rs 5,396 m) | Jun-26 12.1% (d 397/3,281), Sep-25 12.9% (d 377/2,923); improving QoQ and YoY | B: Q2 FY27, broker p.4; pack s.2 |
| Capacity expansion (`capacity_expansion`) | yes | G | T3 Bhopal +10,000 MVA to 75,000 MVA for Rs 680 m (Rs 68 cr) | Guided 12-15 months; Sehore plant commissioned Sep-26 in 13 months (concall), originally slated FY28 (YES Securities p.1) | B: Q2 FY27, broker p.2; concall Plan, Exec |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed | Row status not_disclosed; no H1 working-capital days found | B: Q2 FY27 (not_disclosed) |
| DC orders (`dc_orders`) | yes | n/d | not disclosed as a number | Row status not_disclosed (qualitative naming only, see ai_dc lens) | B: Q2 FY27 (not_disclosed) |
| Order inflow and book (`order_inflow_book`) | yes | G | inflow Rs 85 bn; book Rs 236 bn, +58% YoY | as above | B: Q2 FY27, broker p.1 |
| Capacity (`capacity_additions`) | yes | G | EHV circuit breakers +3,600 units to 10,800 (S3, Rs 153 m) | Guided 6-9 months from approval (2026-10-23); not yet complete | B: Q2 FY27, broker p.2 |

Own-KPI rows from the profile:

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source |
|---|---|---|---|---|---|
| Consolidated revenue (`consolidated_revenue`) | no | G | Rs 38,015 m | Sep-25 Rs 2,923 cr = 29,230 m; +30.1% | B: broker p.4; pack s.2 |
| Consolidated EBITDA (`consolidated_ebitda`) | no | G | Rs 5,396 m | Sep-25 operating profit 377 cr = 3,770 m; +43.1% (d) | B: broker p.4; pack s.2 |
| EBITDA margin, broker basis (`consolidated_ebitda_margin`) | no | G | 14.2% | as `ebitda_margin` | B: broker p.4 |
| Power systems order book (`power_systems_order_book`) | no | G | Rs 190 bn, +81% YoY | Q2 power systems inflow Rs 63 bn, +137% | B: broker p.1 |
| Power systems EBIT margin (`power_systems_ebit_margin`) | no | G | 25.1% | Guided "sustain or improve"; year ago 20.7% (concall Pos). Broker says +440bp, concall +430bp (small gap, dropped) | B: broker p.4; concall Pos |
| Industrial EBIT margin (`industrial_ebit_margin`) | no | A | 8.6% (broker p.4) | Broker: +100bp QoQ; concall shows 9.4% PBIT margin, +60bp QoQ (both shown, differing basis). Year-ago not in pack; Q1FY27 base carried a railway provision (Q1 summary). Pricing: no further hikes expected | B: broker p.4; concall Exec |
| Standalone sales (`standalone_sales`) | no | G | Rs 3,505 cr, +32% YoY | Q1FY27 Rs 3,061 cr; +14.5% QoQ (d) | B: concall OverallSummary |
| Standalone PBT (`standalone_pbt`) | no | G | Rs 602 cr, +47% YoY; margin 17.2% vs 15.4% | | B: concall OverallSummary, Pos |
| PBT margin, consolidated (`consolidated_pbt_margin_concall`) | no | G | 14.7% (559/3,802) | 13.3% a year ago (concall Exec) | B: concall Pos |
| Semiconductor revenue (`semiconductor_revenue`) | no | A | Rs 1,616 m | No company guidance; no prior quarter in pack | B: broker p.4 |
| Semiconductor EBIT (`semiconductor_ebit`) | no | A | Rs -342 m (-21.2% margin) | Company gave no breakeven guidance; FY28 breakeven is the broker's view (broker p.2); losses expected to persist during OSAT ramp (Q1FY27 summary) | B: broker p.4 |
| Company RoCE (`roce_company`) | no | A | 25% to 27% (concall; basis not stated) | Basis conflict: broker p.12 FY26 20.9%, FY27E 18.9% (profile flag; both shown) | B: concall Pos |

**Balance sheet:** net cash Rs 3,101 cr at 2026-03-31 (debt 118.51 cr, cash 3,220 cr; DB 2026-12-04); cash and short-term investments Rs 3,245.12 cr at 2026-09-30; no Sep-26 debt figure (`code_total_debt` is FY-end). Net debt used: FY-end (the company's half-year figure is not in the pack). Direction: net cash, flat to slightly up in cash since March; no equity raise found.
**Cash flow:** `ocf_h1` Rs 3.1 bn in H1 FY27, down 30% YoY on higher working capital (broker p.1) vs FY26 CFO Rs 702 cr against FY25 Rs 944 cr (workbook s.1): worse YoY in both periods, mark **R** (not a core KPI; it does not trigger a sector-KPI rule).
**Profit (low weight):** G. Reported PAT Rs 4,120 m (broker p.4; screener net profit Rs 409 cr, small gap, dropped), +44% YoY (d 409/284 = 1.44 on Sep-25 Rs 284 cr); EPS Rs 2.62 vs Rs 1.82 a year ago (screener).

### Guidance and earnings quality
- **Guidance:** no formal forward revenue or EBITDA guidance ("it did not provide formal forward-looking revenue guidance", concall Plan). Qualitative guidance kept or raised: high double-digit power-systems growth, power-systems margin "sustain or improve" (broker p.5); capacity "could broadly support about 2x revenue over one to two years" (concall Pos); capex about Rs 10 bn FY27 and Rs 7-8 bn FY28 (broker p.2). Railway "flat or even decline slightly for about a year" (concall Neg), a cut in expectations for that segment.
- **Misses in the last 4 quarters:** no numeric miss found (none given). One qualitative slip: the Q1FY27 call expected railway-solution approvals in about 4 to 6 weeks (Q1 summary); the Q2 call says Kavach final approval is still pending and now expected this quarter, with some orders possibly lapsing at the next quarter-end (concall Plan, Neg). A Kavach order of Rs 4.33 bn from Chittaranjan Locomotive Works was reported 2026-10-26 (news).
- **Earnings quality:** other income Rs 82 cr is 14.7% of PBT Rs 559 cr (d 82/559); a year ago Rs 66 cr of Rs 388 cr = 17.0% (d). Depreciation Rs 58 cr and interest Rs 4 cr (screener). Tax: PBT 559 to net profit 409 implies about 26.8% (d). No one-off named in the quarter; Q1FY27 had a railway provision.
- **Profit vs cash:** H1 profit about Rs 717 cr (d 308+409) vs OCF Rs 310 cr (3.1 bn): OCF is 43% of profit (d). FY26: CFO 702 vs net income 1,204 cr = 58% (d); FCF Rs -75 cr (workbook). Broker FY27E FCF Rs -1,836 m on capex Rs 21.9 bn (broker p.12).
- **Receivables / working capital:** days not disclosed; the cash gap is blamed on higher working capital (broker p.1).

### Return since the last rebalance
- infra: -3.5% (2026-09-16 to 2026-12-03), -10.2 pp vs benchmark; sub-sector -3.6 pp, stock-specific -6.6 pp (pack s.3).
- ai_dc: -6.3% (2026-09-17 to 2026-12-03), -12.5 pp vs benchmark; sub-sector -6.6 pp, stock-specific -5.9 pp (pack s.3).
- Dated cause (partial): MPCB directive to close all manufacturing at the Chhatrapati Sambhajinagar plant, 2026-11-05; shares fell about 4-4.3% that day (news_themes). This explains part only. The rest of the stock-specific gap: no cause found. Workbook 3m price change -8.0%, 52-week-high distance -16.9% (2026-12-02).

### The story
1. **Hypothesis.** Management: "These investments are designed to support the business plan over the next one to two years" and "sustain high double-digit growth" (concall Plan, 2026-10-29). Street: Motilal Oswal Buy, TP Rs 1,140 (previous Rs 1,020), 2026-10-25, CMP Rs 815, SoTP two-year forward; YES Securities Buy, TP Rs 985, initiation 2026-10-24; Nuvama Buy TP Rs 1,000 (Q1FY27). Workbook: 18 recommendations, buy ratio 0.78 (0.67 three months ago). What has to be true: order conversion on schedule, new capacity commissioned without cost overrun, margins held near 25% in power systems, exports converting.
2. **Catalysts.** Sehore ramp (commissioned Sep-26); S3 breaker capacity in 6-9 months from 2026-10-23; T3 in 12-15 months; Kavach approval expected in Q3 FY27; US utility qualification (lengthy, customer by customer); G2 semiconductor qualification toward mid-next year, commercial production late FY28 or 2029 (concall Plan; broker p.2).
3. **Risks, ranked.** (a) Plant closure order, impact "cannot be determined" (news 2026-11-05); number that shows it: Q3 revenue and Industrial margin vs 8.6%. (b) Cash conversion: H1 OCF Rs 3.1 bn, FY27E FCF Rs -1,836 m. (c) Semiconductor loss Rs -342 m a quarter; cumulative spend about Rs 20 bn including about Rs 10 bn government support (broker p.6). (d) Railway flat to down; Kavach slippage. (e) Pricing: motor prices up above 30% in 12 months, no more hikes expected; competition in LT motors (YES Securities risks, 2026-10-24).
4. **QS vs marks.** QS 7.3 (previous 8.0, 2026-12-01). By dimension (previous): MGS 8 (9), RSS 8 (7), BOS 8 (8), BRS 8 (7), NPS 8 (9), NNS 4 (8). QS agrees with the marks on operations; the whole fall comes from news negatives (MPCB), which happened after quarter-end and which the marks do not carry. Not a disagreement on the quarter.
5. **Bear case not in the marks.** The valuation already prices a large step-up (see below); street FY27E free cash flow is negative; the MPCB order's scope is unknown (no source names the segment); FII holding -0.88 pp and MF -0.49 pp since 2026-08-31. Profile may-be-stale item: Axiro bought 100% of TOSIL for Rs 164 m (Aug-26); that is 0.8% of the about Rs 20 bn cumulative semiconductor spend (d 0.164/20) and adds design capability, not revenue; it does not change the thesis.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval)**. Primary: P/E on 5-year average EPS read with order-book cover; cross-check: EV/EBITDA TTM and LTM EPS vs 5-year average (profile; segment-level SoTP and the semiconductor DCF are broker figures, not computed).
- P/E on 5-year average EPS 147.2x (mean EPS FY22-26 Rs 5.5366, DB 2026-12-04); LTM EPS 1.577x the 5-year average (workbook 2026-12-02). P/E LTM 93.49x vs GICS Capital Goods median 26.01x (an industry-group median, not own history); fwd P/E 1y / 2y 77.6x / 58.9x; P/B 16.11x.
- EV/EBITDA TTM 69.61x (market cap Rs 128,402.5 cr on 2026-12-02, net cash Rs 3,101 cr at 2026-03-31, EBITDA Rs 1,800 cr Dec-25 to Sep-26).
- Order-book cover: market cap / consolidated order book = 128,402.5 / 23,646 = 5.4x (d; dates differ: 2026-12-02 and Sep-26).
- Broker TP Rs 1,140 vs Rs 815 reference (2026-10-25); street EPS growth FY1 / FY2 20.3% / 58.5% (workbook).
- Questions the numbers raise: can earnings grow about 59% in the second year (workbook FY2 EPS growth) while capex turns free cash flow negative? Does the order book at 1.73x sales convert at 25% power-systems margins? How much of the price is the semiconductor venture, which is loss-making today?
- Shareholding 2026-11-20 vs 2026-08-31: promoter 56.34% (-0.02 pp), MF 9.44% (-0.49 pp), FII 11.08% (-0.88 pp), pledge not found.

### Data gaps
- No Q2FY27 investor presentation (pack gap: ppt not posted); marks lean on broker and concall summaries, not the deck.
- `working_capital_days` and `dc_orders` not disclosed (rows not_disclosed); no receivables data.
- Sep-26 net debt not in the pack (FY-end net cash used); `code_pledged_pct` not_found.
- No formal company guidance for revenue, EBITDA or semiconductor breakeven; no Q1FY27 inflow figure, so inflow is marked on YoY only.
- Industrial margin differs by source (8.6% broker EBIT vs 9.4% concall PBIT); RoCE differs (concall 25-27% vs broker 20.9% FY26); G2 qualification start differs (mid-FY27, mid-FY28, mid-next-year across sources).
- MPCB order: affected segment and financial impact not in any source.

## Lens: infra
**Role:** held (start weight 5.65%). **Sub-sector:** heavy_electrical (review group electrical_equipment).
**Theme fit:** passes. CGPOWER is on the heavy_electrical include list (core ring); power systems is 46.5% of segment revenue and industrial 49.1% (d, broker p.4); the end-market split of motors is not disclosed, so the share from infra end-markets is not computed.
**Rule result:** HOLD because no core KPI is R, no hard check fails, theme fit holds and no governance event on accounts. **Call: HOLD**
**Why:** every core KPI is G on the company's own trend, with the order book 1.73x TTM sales and new capacity arriving. **Main worry:** the open MPCB closure order and weak cash conversion (OCF 43% of profit in H1 (d)).
**Next-quarter triggers (from break_signals):**
1. Power systems EBIT margin, `power_systems_ebit_margin`, shared no: below 23% (the Q1FY27 level) at Q3 FY27 results -> REVIEW.
2. FY27 operating cash flow, `ocf_h1`, shared no: FY27 CFO below FY26 Rs 702 cr at FY27 results (Q4 FY27), after H1 Rs 3.1 bn -> REVIEW.
3. Kavach approval / industrial margin, `industrial_ebit_margin`, shared no: approval not received by 2026-12-31 or Industrial EBIT margin below 8.6% at Q3 FY27 -> REVIEW.
**Thesis:** proposed (first cycle). Drivers: order conversion (`order_book`, `revenue_growth`); power-systems margin held near 25% (`power_systems_ebit_margin`); capacity on time (`capacity_expansion`); cash conversion (`ocf_h1`). Kill criteria: two core KPIs R; power-systems margin below 20.7% (year-ago level) with inflow falling YoY; MPCB closure lasting and large enough to cut Industrial revenue (impact undisclosed).

### ENRIN

Card not written yet (`cycles/2026Q4/cards/ENRIN.md`). Do not mark or rank ENRIN from anywhere else; say the card is missing.

### SIEMENS

Card not written yet (`cycles/2026Q4/cards/SIEMENS.md`). Do not mark or rank SIEMENS from anywhere else; say the card is missing.

