# Sub-sector pack: AI & Data Center Value Chain Theme (SCNM_0027) / review group `electrical_dc`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: electrical_infra, cables. Holdings in this group: CGPOWER, GVT&D, KEI, SCHNEIDER, SIEMENS, TDPOWERSYS. Universe names: 13.

Benchmark Nifty 500. Returns file for context: `ai_dc_theme/rebalance_2026Q4/data/returns_SCNM_0027.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| cables | 1 | APARINDS | eligible | 65.4 | True |  |
| cables | 2 | POLYCAB | eligible | 62.1 | True |  |
| cables | 3 | DIACABS | eligible | 56.6 | False |  |
| electrical_infra | 1 | MARINE | override | 61.1 | True | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| electrical_infra | 2 | POWERINDIA | eligible | 60.3 | True |  |
| electrical_infra | 3 | ABB | eligible | 49.8 | False |  |
| electrical_infra | 4 | SHILCTECH | override | 44.6 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |

## 2. Sub-sector `electrical_infra`: Electrical infrastructure (transformers, switchgear, UPS, busways, T&D)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_orders` (shared): DC orders: DC share of order inflow or named DC orders
- `order_inflow_book` (shared): Order inflow and book: total; YoY
- `ebitda_margin` (shared): EBITDA margin: vs guidance
- `capacity_additions` (shared): Capacity: transformer / switchgear capacity additions on schedule

Nudge questions: The same names are judged in Infra on the T&D cycle. Here the question is only DC exposure and its trend. | CG Power is held here without being on the May-26 list. Its tier needs evidence (semiconductor OSAT is a separate story).

Macro indicators listed: DC MW additions; transformer lead times; global DC electrical capex (Schneider, Eaton, Vertiv results as read-across)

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

### Sub-sector note (`config/subsector_notes/ai_dc/electrical_infra.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: electrical_infra (DC lens)

Base note: config/subsector_notes/infra/heavy_electrical.md

Status: draft for S1 approval. Everything not in the DC lens (what it is, KPIs, cycle, valuation, ranking, macro) is in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.electrical_infra.

Members here: SIEMENS, SCHNEIDER, GVT&D, CGPOWER, TDPOWERSYS (all held); ABB, POWERINDIA, MARINE, SHILCTECH. TD Power and Marine are marginal fits to heavy_electrical; Marine has no Infra match in the Infra universe.
- MARINE: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SHILCTECH: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- TDPOWERSYS: held (no Dec-26 fail in candidate_status.csv). The May-26 launch override (ASM I) is still listed in ai_dc.yaml overrides_to_resolve for the manager to re-check and log.

## DC lens
**The question here is only DC exposure and its trend.** The T&D cycle is judged in Infra; do not credit the DC theme for a multiple the DC business does not explain (LEARN_ai_dc_analysis.md section 4).

**Theme fit and DC share as a KPI**
- KPI: DC share of order inflow, or named DC orders with value and date (ai_dc.yaml electrical_infra.kpis). Tier per theme_fit; a dated DC order or a share of 5% or more each half keeps the tier (proposed, LEARN section 5.3).
- What companies disclose now: Siemens says DC is about 8-10% of Smart Infrastructure order income (concall Nov-26 p.8, profile SIEMENS). GE Vernova T&D: DC below 2% of backlog (LEARN section 1). Schneider gives India DC market size (about 1.6 GW operating), not its own DC revenue (profile SCHNEIDER, deck p.5). TD Power: no DC number; management says DC is not the only demand (profile TDPOWERSYS, transcript p.4, p.8). CG Power: no DC share in the profile; the Rs 9 bn US DC order dates from Jan-26 (LEARN section 5.3) and its tier needs evidence (ai_dc.yaml nudge).

**DC-specific red flags**
- US DC export orders that are large and related-party (GE Vernova T&D USD 151 m order is pending; LEARN section 5.3).
- A DC tier built on a market figure (GW installed in India) rather than the company's own orders.
- Two quarters with neither a dated DC order nor a share figure: the tier falls and fit goes to HOLD-REVIEW even if the T&D business is fine (theme_fit rule).

**Valuation adjustment (proposed):** none to the method; use the Infra method. Show the DC-implied share of the price beside it only if a DC revenue or order figure exists (LEARN section 4). Current DC-subset peer range (d), market cap 2-Dec-26: P/E LTM 29.69x-161.55x, n=9 (ABB, CGPOWER, GVT&D, MARINE, POWERINDIA, SCHNEIDER, SHILCTECH, SIEMENS, TDPOWERSYS); EV/EBITDA TTM 18.48x-125.57x, n=8. Source `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company] is held here for [DC share x% / named DC orders]. Theme fit holds if a dated DC order or a DC share of at least 5% appears each half. If neither appears in two quarters, the tier falls." (LEARN section 5.3)

**Macro to add:** DC MW additions (JLL/CBRE/Colliers); transformer lead times; Schneider, Eaton, Vertiv results as global read-across (ai_dc.yaml).

**What changed this quarter:** Dec-26 setup quarter. Siemens DC 8-10% of SI orders (concall Nov-26 p.8). The T&D names moved with the sector, not with DC (LEARN section 6).

### Workbook 1: members (9) and peer table of the shared KPIs (`electrical_infra/peer_table.csv`, 36 rows)

Members: CGPOWER (held); GVT&D (held); SCHNEIDER (held); SIEMENS (held); TDPOWERSYS (held); ABB (eligible); MARINE (override); POWERINDIA (eligible); SHILCTECH (override)

**Banners (print each, unchanged, on every line that mentions the name):**

- MARINE: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SHILCTECH: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

**capacity_additions**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 3,600 | units | not stated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.2 | 2026-10-25 | ok | EHV circuit breakers +3,600 to 10,800 units in 6-9 months; EHV circuit breaker addition of 3,600 uni |
| GVT&D | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall; no capacity units printed; programme size is on S05 |
| SCHNEIDER | held | Q2 FY27 | 3.75 lakh | units per year | not stated |  | SCHNEIDER/concall/Q2FY27/Pos_SCHNEIDER_Q2FY27_6af6869b5 | 2026-11-12 | ok | Kolkata MV components, up to 3.75 lakh units per year (planned); not in deck; Planned capacity only; |
| SIEMENS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-25 | not_disclosed | searched deck and concall: qualitative only; deck p.7 says localization and capacity expansions are  |
| TDPOWERSYS | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; deck prints no capacity figure |
| ABB | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; one factory added in 2026 at Nelamangala (concall p.4), no capacity figur |
| MARINE | override (banner) | Q2 FY27 | 3x | x | not stated |  | MARINE/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-23 | ok | Expected manufacturing capacity; sixth facility in Goa inaugurated (p.5); no schedule printed |
| POWERINDIA | eligible | Q2 FY27 | Building capacity ahead  |  | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-12 | ok | Qualitative: factory expansions listed (Karjan, Savli, Mysuru, Halol, Maneja, Peenya, Chennai); no c |
| SHILCTECH | override (banner) | Q2 FY27 | 6,500 | MVA | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-28 | ok | Transformer capacity additions by April 2027; on track |

**dc_orders**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-25 | not_disclosed | searched broker and concall; no data-centre order value |
| GVT&D | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-30 | not_disclosed | searched deck and concall; no data centre order value printed |
| SCHNEIDER | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-06 | not_disclosed | searched deck and concall; data-centre wins named without value |
| SIEMENS | held | Q2 FY27 | 8 to 10% | % | not stated |  | SIEMENS/screener/Q2FY27/transcript_Nov_2026.txt: p.8 | 2026-11-25 | ok | DC share of SI order income, verbal range; no quarter stated (same statement as K13); Only general r |
| TDPOWERSYS | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; only qualitative data-centre order mentions, no DC share or value printed |
| ABB | eligible | Q2 FY27 | 500 | Rs cr | not stated |  | ABB/screener/Q2FY27/transcript_Nov_2026.txt: p.11 | 2026-11-20 | ok | approximate: 'roughly around about INR500 crores on a net-net basis' large data-centre orders; trans |
| MARINE | override (banner) | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-23 | not_disclosed | searched deck and concall (concall missing from pack); p.10 order wins by client have no DC share |
| POWERINDIA | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; p.11 order-mix chart has a 7% data-centre label, mapping unclear, not use |
| SHILCTECH | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | No DC orders named or quantified; data centres cited only as a demand driver (concall Pos) |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 14.2 | % | consolidated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.4 | 2026-10-25 | ok | copied from K03 (same item); Same as consolidated_ebitda_margin |
| GVT&D | held | Q2 FY27 | 27.1 | % | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | ok | SHARED; same as K06; Same printed line as ebitda_margin_quarter |
| SCHNEIDER | held | Q2 FY27 | 8.4% | % | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | ok | EBITDA margin; EBIT margin 7.2% (K06); Q1 FY27 EBITDA margin not printed in pack |
| SIEMENS | held | Q2 FY27 | 11.0% | % | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | EBITDA margin 3M Sep 2026 (12.8% prior year); pq from CFO sentence: margin from 9.2% in Q1 to 11% in |
| TDPOWERSYS | held | Q2 FY27 | 20.64% | % | consolidated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | ok | H1 FY27 19.94% also on p.30; Q1 FY27 not printed |
| ABB | eligible | Q3 CY26 (Q2 FY27) | 14.8 | % | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | EBITDA %, Q3 CY2026 column |
| MARINE | override (banner) | Q2 FY27 | 13.0% | % | consolidated |  | MARINE/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | ok | On total income; P&L table layout garbled, value aligned to Q2 FY27 column |
| POWERINDIA | eligible | Q2 FY27 | 16.5% | % | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | Same figure as op_ebitda_margin; Q2 FY26 was 15.9% |
| SHILCTECH | override (banner) | Q2 FY27 | 20.8% | % | not stated |  | SHILCTECH/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-28 | ok | EBITDA percent excluding OI and EI |

**order_inflow_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | Q2 FY27 | 85 | Rs bn | consolidated |  | CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b7: p.1 | 2026-10-25 | ok | order inflow; closing book Rs 236 bn, +58% YoY; Exhibit 3 values printed in INR m (same as consolida |
| GVT&D | held | Q2 FY27 | 24,381 | Rs mn | not stated |  | GVT&D/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | ok | Q2 total order intake; backlog 214,432 at Sep-26 on same page; Same printed line as order_intake_qua |
| SCHNEIDER | held | Q2 FY27 | 1265 | Rs cr | not stated |  | SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | Q2 order inflow +50.9% YoY; backlog Rs 2701 cr (+49.6%); Only YoY growth (50.9%) printed; no year-ag |
| SIEMENS | held | Q2 FY27 | 62.3 | INR bn | consolidated |  | SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | ok | Total new orders 3M Sep 2026, +37.8% YoY; backlog 470.3 on same page; Q1 FY27 group new orders not p |
| TDPOWERSYS | held | Q2 FY27 | 8,244 | Rs mn | not stated |  | TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-12 | ok | Q2 order inflow, 57% YoY (p.28); order book 23,187 Mn at 30 Sep 2026 (p.26); Q1 FY27 not printed |
| ABB | eligible | Q2 FY27 | 4,733 | Rs cr | not stated |  | ABB/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-14 | ok | total orders Q3 CY2026; YoY +56%; order backlog 12,927 (order_backlog) |
| MARINE | override (banner) | Q2 FY27 | 2,059 | Rs cr | consolidated |  | MARINE/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | ok | Order inflow for the quarter; order book 3,514 on 30 Sep 2026 (p.10), up 386% YoY (p.6) |
| POWERINDIA | eligible | Q2 FY27 | 4,120.8 | Rs Crs | not stated |  | POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | ok | Total orders with HVDC; backlog 33,335.4 (p.7) |
| SHILCTECH | override (banner) | Q2 FY27 | 550 | INR crore | not stated |  | SHILCTECH/concall/Q2FY27/Plan_SHILCTECH_Q2FY27_6aeaa91e | 2026-11-03 | ok | Order book above INR550 crore (concall summary); inflow not printed |

### Workbook 2: peer quarterly P&L (`electrical_infra/peer_pnl.csv`, 72 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CGPOWER | held | 2923.0 | 3175.0 | 3442.0 | 3281.0 | 3802.0 | +30.1% |
| GVT&D | held | 1538.0 | 1701.0 | 1637.0 | 1836.0 | 2027.0 | +31.8% |
| SCHNEIDER | held | 650.0 | 1029.0 | 590.0 | 651.0 | 779.0 | +19.8% |
| SIEMENS | held | 4900.0 | 3831.0 | 4618.0 | 4714.0 | 5734.0 | +17.0% |
| TDPOWERSYS | held | 452.0 | 443.0 | 589.0 | 640.0 | 841.0 | +86.1% |
| ABB | eligible | 3130.0 | 3423.0 | 3184.0 | 3559.0 | 3738.0 | +19.4% |
| MARINE | override | 222.0 | 210.0 | 277.0 | 259.0 | 405.0 | +82.4% |
| POWERINDIA | eligible | 1833.0 | 2082.0 | 2754.0 | 2494.0 | 2997.0 | +63.5% |
| SHILCTECH | override | 171.0 | 170.0 | 152.0 | 135.0 | 193.0 | +12.9% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| CGPOWER | held | 12.9 | 12.5 | 13.5 | 12.1 | 14.2 | +1.3 |
| GVT&D | held | 25.7 | 26.7 | 27.2 | 25.1 | 27.1 | +1.4 |
| SCHNEIDER | held | 12.9 | 16.8 | 7.6 | 5.2 | 7.7 | -5.2 |
| SIEMENS | held | 12.4 | 11.0 | 9.6 | 9.1 | 10.9 | -1.5 |
| TDPOWERSYS | held | 18.4 | 18.1 | 16.6 | 19.1 | 20.7 | +2.3 |
| ABB | eligible | 15.5 | 15.4 | 12.8 | 12.6 | 14.8 | -0.7 |
| MARINE | override | 11.7 | 9.5 | 11.6 | 10.8 | 12.3 | +0.6 |
| POWERINDIA | eligible | 16.3 | 16.6 | 15.1 | 14.6 | 13.5 | -2.8 |
| SHILCTECH | override | 31.6 | 30.6 | 21.1 | 16.3 | 20.7 | -10.9 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| CGPOWER | held | 284.0 | 284.0 | 363.0 | 308.0 | 409.0 | +44.0% |
| GVT&D | held | 299.0 | 291.0 | 352.0 | 363.0 | 431.0 | +44.1% |
| SCHNEIDER | held | 52.0 | 97.0 | 22.0 | 12.0 | 30.0 | -42.3% |
| SIEMENS | held | 485.0 | 278.0 | 370.0 | 2143.0 | 504.0 | +3.9% |
| TDPOWERSYS | held | 60.0 | 56.0 | 72.0 | 86.0 | 124.0 | +106.7% |
| ABB | eligible | 409.0 | 433.0 | 1784.0 | 362.0 | 443.0 | +8.3% |
| MARINE | override | 17.0 | 12.0 | 19.0 | 18.0 | 32.0 | +88.2% |
| POWERINDIA | eligible | 264.0 | 261.0 | 330.0 | 294.0 | 318.0 | +20.5% |
| SHILCTECH | override | 46.0 | 42.0 | 28.0 | 21.0 | 33.0 | -28.3% |

### Workbook 3: valuation (`electrical_infra/valuation.csv`, 165 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CGPOWER | held | 128402.5 | 69.61 | 93.4911 | 147.2 | 1.577 | 16.1098 | 0.16 | -3101.0 | 125301.5 | 1800.0 | 26.0121 |
| GVT&D | held | 113454.2 | 58.57 | 78.9549 | 288.74 | 3.819 | 42.1717 | 0.23 | -1526.4 | 111927.8 | 1911.0 | 26.0121 |
| SCHNEIDER | held | 26024.1 | 83.98 | 161.55 OUTLIER | 164.84 | 1.242 | 33.6046 | 0.0 OUTLIER | 177.5 | 26201.6 | 312.0 | 26.0121 |
| SIEMENS | held | 132832.9 | 66.09 | 90.3564 | n/m out | n/m out | 9.5976 | 0.49 OUTLIER | -5750.2 | 127082.7 | 1923.0 | 26.0121 |
| TDPOWERSYS | held | 20950.4 | 43.93 | 61.8832 | 146.88 | 2.44 | 19.5476 | 0.15 | -125.7 | 20824.7 | 474.0 | 26.0121 |
| ABB | eligible | 154968.6 | n/m out | 97.7029 | n/m out | n/m out | 19.7765 | n/m out | n/m out | n/m out | n/m out | 26.0121 |
| MARINE | override | 5853.9 | 72.71 | 73.7994 | 164.14 | 2.228 | 11.8763 | n/m out | 43.5 | 5897.3 | 81.1 | 26.0121 |
| POWERINDIA | eligible | 142787.6 | 125.57 OUTLIER | 118.5431 | 377.46 OUTLIER | 3.328 | 27.5867 | n/m out | -4789.9 | 137997.7 | 1099.0 | 26.0121 |
| SHILCTECH | override | 3698.8 | 18.48 OUTLIER | 29.6927 OUTLIER | 40.69 | 1.37 | 7.5357 | n/m out | -240.8 | 3458.0 | 187.1 | 44.0397 OUTLIER |
| **median (all in range)** | | 113454.2 | 67.85 | 90.36 | 164.14 | 2.23 | 19.55 | 0.16 | -883.6 | 69064.7 | 786.5 | 26.01 |
| **trimmed min** | | 3698.8 | 43.93 | 61.88 | 40.69 | 1.24 | 7.54 | 0.15 | -5750.2 | 3458.0 | 81.1 | 26.01 |
| **trimmed max** | | 154968.6 | 83.98 | 118.54 | 288.74 | 3.82 | 42.17 | 0.23 | 177.5 | 137997.7 | 1923.0 | 26.01 |
| **full min** | | 3698.8 | 18.48 | 29.69 | 40.69 | 1.24 | 7.54 | 0.0 | -5750.2 | 3458.0 | 81.1 | 26.01 |
| **full max** | | 154968.6 | 125.57 | 161.55 | 377.46 | 3.82 | 42.17 | 0.49 | 177.5 | 137997.7 | 1923.0 | 44.04 |
| **outlier tickers** | | none | POWERINDIA SHILCTECH | SCHNEIDER SHILCTECH | POWERINDIA | none | none | SCHNEIDER SIEMENS | none | none | none | SHILCTECH |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm:  / derived / ; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; ltm_vs_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr:  / stock_master.csv net_debt_flag / ; ev_cr:  / derived / ; ebitda_ttm_cr:  /  / ; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`electrical_infra/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| DC MW additions |  |  |  |  |  |  | to fetch |
| transformer lead times |  |  |  |  |  |  | to fetch |
| global DC electrical capex (Schneider, Eaton, Vertiv results |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`electrical_infra/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Peer median EBITDA margin, latest quarter | 14.2 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 15.5 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 30.1 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 20.5 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`electrical_infra/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/electrical_infra/electrical_infra_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `cables`: Cables and wires

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Same as the other portfolios. DC-specific KPIs (orders, MW, share) are marked on trend because guidance is rarely given."}

KPIs (shared = compared across peers in the peer table):

- `dc_ehv_cable_demand` (shared): DC orders / EHV and specialty cable demand: named DC orders; EHV share
- `sales_volume` (shared): C&W volume growth: as in Infra

Nudge questions: Cables go into DCs but are rarely disclosed as DC revenue. Default tier: medium only with named DC orders.

Macro indicators listed: DC MW additions; LME copper

### Sub-sector note (`config/subsector_notes/infra/cables_wires.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Cables, wires and conductors

Portfolio: Infra (SCTR_0005). Sub-sector id: `cables_wires`. Cycle: 2026Q4 (setup quarter). Business type: commodity_converter. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (8): APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND. Held in Infra: APARINDS, KEI, POLYCAB. Approved profiles: APARINDS, KEI, POLYCAB.

## 1. What it is and how it makes money
Convert copper and aluminium into power cables, building wires, conductors and specialty products, and sell to utilities, industry and retail. Money is the margin over the metal, so volume and mix matter more than revenue. Source: LEARN_infra_analysis.md 3.7.

## 2. The KPIs that matter, and why
- C&W volume growth, not value (config; copper inflates value) (profile ids vary: Polycab `wc_revenue_growth`, APAR `conductor_volume`).
- Mix: institutional vs retail, export share (config; `exports_share`, `export_mix`).
- EBITDA margin vs the company's own band (config; `ebitda_margin`).
- Capacity and capex on schedule, utilisation (config).
- Working-capital days vs normal (config; Polycab `working_capital_days_closing`).

## 3. The cycle
- Drivers and phase reading: Power and real-estate capex, utility orders, copper and aluminium prices, channel inventory, new entrants. Phase read (proposed): strong while volume grows in double digits excluding metal and margin sits in or above the band; a late sign is working capital far below normal (it reverts) or margin returning to the band without volume making up. Strip the copper effect from revenue growth before marking (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `commodity_converter`).
- Cross-check: EV per tonne or per unit of capacity; P/E on 5-year average EPS (default). EV per tonne is rarely disclosed for cables, so P/E on 5-year average EPS is the usual cross-check (proposed).
- What not to use, and why: P/E LTM alone (flatters at a margin peak) (default).
- Adjustment from the default: Default kept; EV per tonne replaced by ex-metal volume growth read next to the multiple (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 22.02x to 122.71x, median 24.30x, n=8 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND)
  - P/E on 5-year average EPS: 29.14x to 573.85x, median 66.62x, n=8 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND)
  - LTM EPS vs 5-year average EPS: 1.44x to 8.18x, median 1.94x, n=7 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES)
  - P/E (LTM): 17.93x to 76.88x, median 34.15x, n=7 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Volume growth ex-metal; (2) EBITDA margin vs own band; (3) Working-capital days vs normal; (4) Capacity added on schedule.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; the config excludes consumer electricals (Havells, V-Guard), EMS and electrodes.

## 6. Red flags and traps
- Revenue growth mostly from copper.
- Working capital far below normal.
- Acceptances counted as net cash (LEARN 3.7: KEI).
- New large-group entrants cutting prices.
- The EV/EBITDA maximum in the range is likely a distorted EBITDA base; read the median.

## 7. Hypothesis template
> [Company] grows cable volume at [x]% (ex-metal) with margin at [y]% against a normal band of [a-b]%. The price assumes margin near today's level. It breaks if volume growth falls below [x] once copper stabilises, or margin returns to the band without volume making up. (LEARN 3.7 frame)

## 8. Macro to watch
- LME copper and aluminium prices
- Power and real-estate capex (CGA monthly capex; RERA launches)
- Competitive entry news (company announcements)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Peer group fell about 14-15% between 16-Sep and 3-Dec-26; KEI fell 10-11.5% on results day on a wires and cables margin of 11.3% vs 12.0% expected (LEARN 3.7; returns_SCTR_0005.csv).
- UltraTech launched an Ultravolt wires business on 3-Sep-26 (LEARN 3.7).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Sub-sector note (`config/subsector_notes/ai_dc/cables.md`; lasting; items marked proposed are not yet approved)

# AI & DC sub-sector note: cables (DC lens)

Base note: config/subsector_notes/infra/cables_wires.md

Status: draft for S1 approval. All other sections are in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.cables.

Members here: KEI (held), POLYCAB, APARINDS, DIACABS.

## DC lens
**Theme fit and DC share as a KPI**
- KPI: named DC orders (value, customer, date) and the EHV/specialty cable share (ai_dc.yaml cables.kpis). Default tier is medium only with named DC orders; otherwise low (ai_dc.yaml nudge).
- Cables go into DCs but are rarely disclosed as DC revenue. KEI names DCs as a demand area with no value; Polycab says DC growth in India is "yet to pick up meaningfully" (MOSL, 19-Nov-26); APAR quantifies about Rs 1,000 cr of DC orders (LEARN_ai_dc_analysis.md section 5.6). KEI's profile template fit is "fits" as a cables company (profile KEI), with no DC figure.

**DC-specific red flags**
- A DC tier given on narrative alone, with no dated order.
- A DC order quoted at copper-inclusive value: strip copper before reading margin or growth (proposed).
- Treating a cables-cycle fall as a DC fall: KEI fell 17.8% vs peers -8.1% here and -14.1% in Infra (LEARN section 6).

**Valuation adjustment (proposed):** none. Use the Infra method (commodity_converter default: EV/EBITDA, see base note). Do not add a DC premium without a DC order figure. DC-subset peer range (d), market cap 2-Dec-26: EV/EBITDA TTM 23.58x-122.71x, n=4 (APARINDS, KEI, POLYCAB, DIACABS); P/E LTM 34.15x-76.88x, n=4. Source `valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company]'s DC exposure is [named orders / share]. Without a DC number it is a cables-cycle holding, and its theme fit depends on a dated DC order each half." (LEARN section 5.6)

**Macro to add:** DC MW additions (JLL/CBRE/Colliers); LME copper (London Metal Exchange).

**What changed this quarter:** Dec-26 setup quarter. KEI -17.8% (cables sub-sector plus a margin miss, LEARN section 6, 17-Sep to 3-Dec).

### Workbook 1: members (4) and peer table of the shared KPIs (`cables/peer_table.csv`, 8 rows)

Members: KEI (held); APARINDS (eligible); DIACABS (eligible); POLYCAB (eligible)

**dc_ehv_cable_demand**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| KEI | held | Q2 FY27 | 217 | Rs Cr | not stated |  | KEI/screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | ok | EHV cable sale Q2 FY27, +26.20% YoY; no named DC order value; py from p4 text: EHV cable sale increa |
| APARINDS | eligible | Q2 FY27 | 1,000 | Rs cr | not stated |  | APARINDS/concall/Q2FY27/Pos_APARINDS_Q2FY27_6aecc67cbf0 | 2026-11-04 | ok | printed as nearly INR 1,000 crores of Google and Amazon-related orders; Concall summary gives Q2 FY2 |
| DIACABS | eligible | Q2 FY27 | 485 | Rs cr | not stated |  | DIACABS/screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-03 | ok | DC orders basic Rs cr (about 620 with 28% PV clause); EHV share has no number, see G06 |
| POLYCAB | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-19 | not_disclosed | concall: data centre products in development; no named DC orders or value printed |

**sales_volume**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| KEI | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-21 | not_disclosed | searched deck and concall: only value growth printed (domestic W&C +45.76%, p.4); Q2 volume growth n |
| APARINDS | eligible | Q2 FY27 | -9.2% | % | not stated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.3 | 2026-10-29 | ok | conductor (C&W) volume YoY; cable volume not printed; Year-ago and Q1 FY27 YoY volume change not pri |
| DIACABS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; volume growth not printed as a number (concall says growth is partly real |
| POLYCAB | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-19 | not_disclosed | concall (Pos json) says volumes grew mid- to high-single digits; no number printed |

### Workbook 2: peer quarterly P&L (`cables/peer_pnl.csv`, 32 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| KEI | held | 2726.0 | 2955.0 | 3476.0 | 3185.0 | 3776.0 | +38.5% |
| APARINDS | eligible | 5715.0 | 5480.0 | 6603.0 | 6591.0 | 6931.0 | +21.3% |
| DIACABS | eligible | 438.0 | 474.0 | 696.0 | 690.0 | 1032.0 | +135.6% |
| POLYCAB | eligible | 6477.0 | 7636.0 | 8864.0 | 8210.0 | 9899.0 | +52.8% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| KEI | held | 9.9 | 10.8 | 11.0 | 12.4 | 10.0 | +0.1 |
| APARINDS | eligible | 8.1 | 8.2 | 7.5 | 11.5 | 10.4 | +2.3 |
| DIACABS | eligible | 10.5 | 14.6 | 11.2 | 11.2 | 11.1 | +0.6 |
| POLYCAB | eligible | 15.8 | 12.7 | 13.1 | 13.8 | 14.4 | -1.4 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| KEI | held | 204.0 | 235.0 | 284.0 | 274.0 | 262.0 | +28.4% |
| APARINDS | eligible | 252.0 | 209.0 | 253.0 | 467.0 | 447.0 | +77.4% |
| DIACABS | eligible | 24.0 | 50.0 | 57.0 | 58.0 | 108.0 | +350.0% |
| POLYCAB | eligible | 693.0 | 630.0 | 786.0 | 797.0 | 990.0 | +42.9% |

### Workbook 3: valuation (`cables/valuation.csv`, 110 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KEI | held | 36058.4 | 23.58 | 34.1539 | 57.22 | 1.675 | 5.4102 | 0.12 | -1279.1 | 34779.3 | 1475.0 | 26.0121 |
| APARINDS | eligible | 58629.3 | 24.19 | 42.5744 | 77.69 | 1.935 | 10.8706 | 0.38 | 87.4 | 58716.7 | 2427.0 | 26.0121 |
| DIACABS | eligible | 21270.4 | 122.71 | 76.8819 | 573.85 | 8.184 | n/m out | n/m out | 2417.4 | 23687.8 | 193.0 | 26.0121 |
| POLYCAB | eligible | 114404.0 | 24.41 | 36.2478 | 66.59 | 1.841 | 9.5269 | 0.61 | -49.4 | 114354.6 | 4685.0 | 26.0121 |
| **median (all in range)** | | 47343.85 | 24.3 | 39.41 | 72.14 | 1.89 | 9.53 | 0.38 | 19.0 | 46748.0 | 1951.0 | 26.01 |
| **trimmed min** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=3) | too few peers (n=3) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **trimmed max** | | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=3) | too few peers (n=3) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) | too few peers (n=4) |
| **full min** | | 21270.4 | 23.58 | 34.15 | 57.22 | 1.68 | 5.41 | 0.12 | -1279.1 | 23687.8 | 193.0 | 26.01 |
| **full max** | | 114404.0 | 122.71 | 76.88 | 573.85 | 8.18 | 10.87 | 0.61 | 2417.4 | 114354.6 | 4685.0 | 26.01 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/APARINDS/screener/page.html top ratios / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/APARINDS/quarterly.csv Operating Profi / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`cables/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| DC MW additions |  |  |  |  |  |  | to fetch |
| LME copper |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`cables/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Peer median EBITDA margin, latest quarter | 10.8 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 10.2 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 45.7 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 60.1 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`cables/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/ai_dc/cables/cables_workbook.xlsx` (do not read it; it is the same data).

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

## Lens: ai_dc
**Role:** held (start weight 7.44%). **Sub-sector:** electrical_infra (review group electrical_dc).
**Theme fit:** tier **low** (narrative only: management names AI and data centres in the order mix, with no order value, MW or share). Grades: concall **B**, PPT **D** (Q2 FY27 deck not posted), broker **B**, news **D**.
- Concall (Q2 FY27, call transcript header 23-Oct-2026; `Main_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.json`, transcript page 5, PDF footer "Page 6 of 15"): analyst Ankur (HDFC Life) asked about the order run-rate; Amar Kaul (Managing Director and CEO per the transcript intro) answered: "it's right from utility companies to your AI to your data centers." He also said "It's not recurring" and, on a large single order, "No, it's not material. If it was material, then we would have informed the stock exchange." B: DC named by management, no value, MW or share. The Pos summary (29-Oct-2026) paraphrases the same point, so it adds no new evidence.
- Broker (Motilal Oswal, Q2 FY27, 25-Oct-2026, p.1 per profile pointer): "The strong order intake was broad-based across utility customers, AI and data centers, domestic markets, and exports, rather than being driven by any single large order or end market." B. Broker Q1 FY27 (Nuvama, 24-Jul-2026, `Main_CGPOWER_Q1FY27_79801a88351610dba4b6546b.json`, p.1) has "rising exports/data centre orders enabled by transformer capacities ramp-up" as a key variable: narrative, C/B at most, not a quantified order.
- News since 17-Sep-2026: no DC item (Kavach is railway, not DC). PPT: not posted.
**Rule result:** EXIT because the theme-fit line fired: "AI & DC tier below medium with no dated DC order in the last 2 quarters" (`config/action_rules.yaml`). `dc_orders` is not_disclosed; no named or dated DC order in the pack. **Call: HOLD-REVIEW**
Deviation: manager decision S2 (11-Dec-2026): when the mechanical rule gives EXIT on the DC order window, the call is HOLD-REVIEW with "rule: EXIT" and the manager decides at G2. The business itself is not broken: orders +78%, margin 14.2%, capacity on schedule.
**Why:** CG Power fits the theme only through the order mix, as the nudge says its tier needs evidence; the evidence is B grade without any number. **Main worry:** DC exposure may be real (the broker names "AI and data centers" among the drivers of the intake) but cannot be sized, and the same T&D orders are already judged in infra.
**Next-quarter triggers (1-3, from break_signals and the rule):**
1. DC orders (`dc_orders`, shared: yes): a named or quantified DC order (value, MW or share of inflow) in the Q3 FY27 results or concall by 14-Feb-2027 (regulatory deadline); if none, the EXIT rule stays and the call returns to the manager -> REVIEW.
2. Operating cash flow (`ocf_h1`, shared: no, break signal "1HFY27 operating cash flow down 30% YoY"): FY27 consolidated operating cash flow below the FY26 workbook CFO of Rs 702 cr (pack s.1), at FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
3. Semiconductor EBIT (`semiconductor_ebit`, shared: no): loss wider than Rs -500 m (the Q1 FY27 level) in Q3 FY27 results, 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) a DC order or share is quantified (`dc_orders`); (2) electrical order inflow and book keep growing (`order_inflow_book`); (3) capacity additions land (`capacity_additions`); (4) margin holds (`ebitda_margin`). Kill criteria: tier stays low with no dated DC order for a further quarter; EBITDA margin falls below the year-ago 12.9% with inflow down YoY. Proposed new thesis for the manager if the DC window stays unmet: keep the stock in Infra only and treat the AI & DC seat as a theme-fit question for G2.

### GVT&D (`cycles/2026Q4/cards/GVT&D.md`, `GVT&D.json`)

Checker verdict: **pass** (0 issues; `checks/GVT&D.json`).

# GE Vernova T&D India (GVT&D): ai_dc HOLD-REVIEW (rule: EXIT, theme-fit tier low: data centres under 2% of backlog and no valued, booked DC order in the last 2 quarters)

**Thesis (one line):** A grid-equipment maker (transformers, GIS/AIS, reactors, HVDC and STATCOM pipeline) converting a Rs 214,432 mn backlog (2.8 years of annualised H1 revenue (d), deck p.8) at a mid-20s EBITDA margin, whose data-centre exposure today is small (under 2% of backlog) and rests on one pending US related-party transformer order (proposed thesis, setup quarter).
**Quarter in one line:** The numbers improved against the company's own trend and guidance (Q2 FY27 order intake +52% YoY, revenue +32%, EBITDA margin 27.1% against a "mid-20s" full-year guide); nothing changed in the data-centre story (still under 2% of backlog, the US DC order still unbooked) and the price was about flat for the AI & DC portfolio (+0.4%).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity: % of days Rs 10 lakh < 25% of the day's traded value 96.6102 vs >= 90; Rs 10 lakh as % of average daily traded value 0.0299 vs < 20; as % of the least-traded day 0.1102 vs < 50 (lookback 31-Aug-2026 to 30-Nov-2026; average Rs 334.8498 cr/day); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` status not_found); MF holding 16.2633% vs >= 2.5; default probability (SDP) 0.016 vs < 0.2. PSU check 1 (not PSU; context only).
No hard check fails, so no dedicated review. Soft flags in the workbook fail comment (context, not hard checks): `fwd_pe_2y_smart_est` got 54.6427 vs cut-off 52.8981; `value_score` got 0.3165 vs cut-off 0.49325 (bottom-quintile value).

### KPI marks (electrical_infra for the ai_dc lens; against the company's own guidance and trend)
Marks are G / A / R on the company's own guidance and trend (`mark_rule_default`). Comparators are the py, pq and pye cells of section B. Deck figures are used for P&L lines (deck over screener); the deck figures and the screener standalone figures agree (e.g. revenue Rs 20,270 mn = Rs 2,027 cr), so no conflict is shown.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow and book (`order_inflow_book`; ai_dc core) | yes | G | Rs 24,381 mn (Q2 FY27) | py 16,060 (Q2 FY26): +51.8% (d, 24,381 / 16,060); pq 11,370 (Q1 FY27): +114.4% (d). Company: "+52%". Q1 FY27 was down about 29.8% YoY (d: Q1 FY26 = 32,259 - 16,060 = 16,199; 11,370 / 16,199), so not two weak quarters running | B Q2 FY27, deck p.8, p.6, 30-Oct-2026 |
| Order inflow (`order_inflow`; infra KPI, same line) | yes | G | Rs 24,381 mn | same comparators as above. Guidance: base annual order target Rs 70-80 bn kept (analyst put the figure; management replied "We would like to keep it.", concall p.19) | B Q2 FY27, deck p.8; guidance_base_annual_order_target, concall Plan 05-Nov-2026 |
| Order intake, quarter (`order_intake_quarter`) | no | G | Rs 24,381 mn | same row as `order_inflow` (same printed line) | B, deck p.8 |
| Order intake, H1 (`order_intake_h1`) | no | A | Rs 35,751 mn (H1 FY27) | py 32,259 (H1 FY26): +10.8% (d); pq not printed. Against the base target Rs 70-80 bn a half-year pro rata is 35,000-40,000 (d): H1 sits at the bottom of that range, carried by Q2 after a weak Q1 | B H1 FY27, deck p.8, p.6 |
| Order book (`order_book`) | yes | A | Rs 214,432 mn (Sep-26) | pq 209.3 bn (Jun'26): +2.5% (d, 214,432 / 209,300); pye 214.6 bn (31-Mar-2026): -0.1% (d); py not disclosed. Book-to-bill: Q2 24,381 / 20,270 = 1.20x (d); Q1 11,370 / 18,361 = 0.62x (d); H1 35,751 / 38,631 = 0.93x (d). Backlog excludes the Barmer HVDC order (PL Capital: "excl. Barmer HVDC order", p.1). Mix: private 78%, central and PSU 20%, state 2% (deck p.8) | B Sep-26, deck p.8, p.4 |
| Order backlog (`order_backlog`) | no | A | Rs 214,432 mn | same row as `order_book` | B, deck p.8 |
| Revenue execution (`revenue_growth`) | yes | G | +32% YoY (deck p.4) | Revenue 20,270 vs py 15,385: +31.8% (d); vs pq 18,361: +10.4% (d). Guidance: "more than 30% average revenue growth over next three years" (guidance_revenue_growth_medium_term). Quarterly YoY growth is decelerating on the screener standalone series: 39 (Sep-25), 58 (Dec-25), 42 (Mar-26), 38 (Jun-26), 32 (Sep-26) per cent, still above the 30% guide | B, deck p.4, p.7; pack s.2 |
| Revenue, quarter (`revenue_quarter`) | no | G | Rs 20,270 mn | as above | B, deck p.7 |
| Revenue, H1 (`revenue_h1`) | no | G | Rs 38,631 mn | py 28,686 (H1 FY26): +34.7% (d), above the more-than-30% guide; pq not printed | B, deck p.7 |
| EBITDA margin (`ebitda_margin`; ai_dc core) | yes | G | 27.1% (EBITDA Rs 5,497 mn) | py 25.8 (Q2 FY26): +1.3 pp (d); pq 25.1 (Q1 FY27): +2.0 pp (d). Guidance full-year "mid-20s" kept; the quarter is above the band | B Q2 FY27, deck p.7; guidance_full_year_ebitda_margin |
| EBITDA margin, quarter (`ebitda_margin_quarter`) | no | G | 27.1% | same row as `ebitda_margin` | B, deck p.7 |
| EBITDA margin, H1 (`ebitda_margin_h1`) | no | A | 26.2% | py 27.3 (H1 FY26): -1.1 pp (d). Above the mid-20s guide, but lower than a year ago. Mixed, so A | B, deck p.7 |
| Gross margin (`gross_margin_quarter`) | no | G | 44.5% | py 43.6 (+0.9 pp (d)); pq 41.3 (+3.2 pp (d)). No gross-margin guidance: Sushil Kumar, "We don't give gross margin guidance." (concall p.13) | B, deck p.7 |
| Capacity expansion (`capacity_expansion`) | yes | A | Programme about Rs 10 bn, about 20% incurred | py / pq not disclosed. Guidance: "progressing" (guidance_capacity_expansion_capex). No completion dates or capacity units in the pack, so "on schedule" cannot be shown. Figure differs by source: about Rs 10 bn (concall Pos, Plan) vs about Rs 1,100 cr = Rs 11 bn (concall OverallSummary, Plan); no deck figure (profile flag, shown not resolved) | B, concall Pos 05-Nov-2026 |
| Capacity (`capacity_additions`) | yes | n/d | not disclosed | status not_disclosed: no capacity units printed (searched deck and concall); no basis | B row empty, 30-Oct-2026 |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed | status not_disclosed; no basis | B row empty |
| DC orders (`dc_orders`; ai_dc core) | yes | n/d | not disclosed as an order value or inflow share; backlog share under 2% (management, concall p.13) | status not_disclosed in B, so n/d by rule, not R. Trend sources: Q1 FY27 call, "the data center ordering is not significant" (p.7); Q2 FY27 call, "there was not a very significant ordering which got decided during the quarter" (p.9). The US data-centre order (see lens) was expected in Q2 or Q3 on the Q1 call and is now expected in H2 FY27 | B row empty, 30-Oct-2026; concall Main Q2 p.13, p.9; Q1 p.7 |
| Export share of revenue (`export_share_revenue`) | no | n/d | 32% (6,438 / 20,270 = 31.8% (d)) | py and pq not disclosed (quarterly split not printed); no guidance; no basis. H1: exports 11,867 of 38,631 = 30.7% (d), deck p.8 | B, deck p.8 |
| Export share of intake (`export_share_intake`) | no | n/d | 21% (5,109 / 24,381 = 21.0% (d)) | py and pq not disclosed; no basis. H1: 10,314 of 35,751 = 28.9% (d) | B, deck p.8 |
| Cash generation H1 (`cash_generation_h1`) | no | n/d | Rs 10.1 bn (before Rs 2,560 mn dividend) | py not disclosed; pq empty (half-year line); no guidance; no basis | B, deck p.4 |
| Cash and equivalents (`cash_and_equivalents`) | no | n/d | Rs 32.5 bn (Sep-26), includes lending to LM Wind Power Blades (India) under a cash pool | py, pq, pye all not disclosed. See the DB cash row below for a trend | B, deck p.4 |
| Finance cost (`finance_cost_quarter`) | no | A | Rs 78 mn | py 22 (+56 (d)); pq 34 (+44 (d)). Worse YoY and QoQ but immaterial: 78 / 5,497 = 1.4% of EBITDA (d); company: net zero debt | B, deck p.7 |
| Profit after tax (`pat_quarter`; low weight) | no | G | Rs 4,314 mn | py 2,995: +44.0% (d); pq 3,630: +18.8% (d) | B, deck p.7 |
| PAT margin (`pat_margin_quarter`; low weight) | no | G | 21.3% | py 19.5%; pq 19.8% | B, deck p.7 |
| Profit, EPS (`code_eps_quarter`; low weight) | no | G | Rs 16.85 | py 11.7 (Q2 FY26); pq 14.18 (Q1 FY27); screener.in 09-Dec-2026 | B code row |
| Balance sheet: debt (`code_total_debt`) | no | G (context) | Rs 24 cr gross debt at 31-Mar-2026 | pack s.1: FY24 42, FY25 35, FY26 24 (Rs cr, falling). Net cash Rs 1,526.4 cr at 31-Mar-2026 (pack s.C). Company: "net zero debt" (concall summary) | B, DB freeze 04-Dec-2026; pack s.1 |
| Balance sheet: cash and ST investments (`code_cash_st_investments`) | no | G (context) | Rs 2,463.4 cr at 30-Sep-2026 | 31-Mar-2026 cash Rs 1,550 cr (pack s.1): +913.4 cr, +58.9% (d). Deck's Rs 32.5 bn is higher by Rs 7.9 bn (d, 32.5 - 24.63); the deck includes the cash-pool lending (amount not in pack). Both shown, not resolved | B, DB freeze 04-Dec-2026; deck p.4 |
| Cash flow: CFO (workbook FY26) | no | G (context) | FY26 CFO Rs 1,710 cr, FCF Rs 1,521 cr | FY25 CFO 904, FCF 816. CFO / net income = 1,710 / 1,233 = 1.39x (d); FY25 904 / 608 = 1.49x (d). No H1 FY27 CFO in the pack | pack s.1 (workbook) |

Red marks: none. Amber: H1 order intake, order book, H1 EBITDA margin, capacity expansion, finance cost. n/d: capacity additions, working capital, DC orders, export shares, cash generation H1, cash and equivalents (no basis or not disclosed).

### Guidance and earnings quality
- **Guidance kept, not raised.** EBITDA margin: Sushil Kumar (management speaker), "So, for the entire year, Aditya, we will maintain our guidance of mid -20s EBITDA." (concall Q2 FY27, 05-Nov-2026 transcript, p.11). Base order target Rs 70-80 bn kept (analyst's figure; "We would like to keep it.", p.19). Revenue: "going forward in next 3 years, we can continue to similarly grow on average at more than 30%" (speaker not identified, p.19). No long-range guidance is given (p.13). HVDC: no significant contribution in FY27 or FY28; significant part from FY28 (Sushil Kumar, p.13).
- **Misses and slips in the last 4 quarters.** Only the Q1 and Q2 FY27 calls are in the pack. No cut or withdrawal; margin guide met in both quarters (25.1% Q1, 27.1% Q2). Timing slips: the Rs 1,300 cr US data-centre order was expected in Q2 or Q3 on the Q1 call (concall Q1 Plan) and is now "H2" (Q2 Plan); the Rs 3,000 cr (Jan-2026 approval) related-party project was put on hold by the customer (Q1 Neg), and Rs 31,000 mn of related-party export approvals lapsed at the 2026 AGM with customer orders on hold (deck p.9; concall Neg).
- **Other income.** Deck p.7: Q2 other income Rs 503 mn = 8.7% of PBT Rs 5,800 mn (d); py 186 on PBT 4,013 = 4.6% (d). Excluding other income, PBT is 5,800 - 503 = 5,297 vs 4,013 - 186 = 3,827 a year ago: +38.4% (d), in line with EBITDA +38.6% (d: 5,497 / 3,965). H1 other income Rs 922 mn vs Rs 349 mn (H1 FY26). Screener's Rs 50 cr agrees with the deck's Rs 503 mn, so no flag.
- **Tax and depreciation.** Deck p.7 tax Rs 1,486 mn = 25.6% of PBT (d; py 1,018 / 4,013 = 25.4% (d)); the "7.3%" in the deck is tax as a share of revenue. Depreciation Rs 122 mn (py 116, pq 121). No tax or depreciation one-off.
- **Profit vs cash.** H1 cash generation Rs 10.1 bn before a Rs 2,560 mn dividend against H1 PAT Rs 7,944 mn: 1.27x (d); this is the deck's "cash generation", not operating cash flow. FY26 CFO / net income 1.39x (d). The company's cash includes cash-pool lending to a related party (amount not in pack).
- **Net debt direction.** Net cash. FY-end net cash Rs 1,526.4 cr (31-Mar-2026) is the pack's figure; the later Sep-26 DB cash is Rs 2,463.4 cr but Sep-26 debt is not in the pack. The company says net zero debt at Sep-26. Gross debt fell from Rs 35 cr (FY25) to Rs 24 cr (FY26).
- **Receivables and working capital.** Not disclosed (`working_capital_days` not_disclosed). Both brokers list receivables normalisation as a risk (PL Capital, Motilal Oswal, Q2 FY27 notes). Supply chain: 765 kV bushing lead times 15-18 months (concall Neg).

### Return since the last rebalance
- **ai_dc lens:** +0.4% (17-Sep-2026 to 03-Dec-2026); vs benchmark -5.7 pp; contribution 0.03 pp. Split (pack s.3): sub-sector -7.4 pp, stock-specific +1.7 pp (-7.4 + 1.7 = -5.7 (d)).
- **infra lens (for reference, another portfolio's lens):** +1.7% (16-Sep-2026 to 03-Dec-2026); vs benchmark -5.0 pp.
- **Stock-specific cause (dated):** partial only. Q2 results on 30-Oct-2026; the shares gained as much as 5% on 02-Nov-2026 (news theme "Strong Q2 Earnings and Stock Rally"). The rally on the Barmer HVDC L1 announcement (8-9%, QS news positives) has no date in the pack. The +1.7 pp itself: no cause found beyond these.

### The story
1. **Investment hypothesis.** Management: "This EBITDA is at the higher end of our mid -20 guidance band that we had been communicating to the stakeholders in the past." (concall p.4, speaker not identified). Street: PL Capital, 31-Oct-2026, Buy, TP Rs 5,928 (unchanged), CMP Rs 4,020; Motilal Oswal, 31-Oct-2026, Buy, TP Rs 5,100 (average of DCF and 58x P/E on Dec-28E EPS), CMP Rs 4,022. What has to be true for the AI & DC case: data centres become a real share of orders (the US data-centre transformer order books, and larger India data centres at 400 kV and 765 kV arrive from Q4 FY27 or FY28), while the core grid backlog keeps converting at mid-20s margin.
2. **Catalysts.** US related-party data-centre order (approval USD 151 mn, valid 16-May-2026 to 15-May-2027, deck p.9; management expects H2 FY27). Q3 FY27 results by 14-Feb-2027 (regulatory deadline). Barmer HVDC order booking (L1; management expects booking "this quarter", concall p.6) and STATCOM orders from Q4 FY27 (guidance_statcom_orders); neither is data-centre. Larger India data centres: "we expect a much stronger traction on data centers to happen starting from Q4 or most probably next year." (Sandeep Zanzaria, concall p.12).
3. **Risks, ranked.** (a) Theme fit: data centres under 2% of backlog; the number that would show it improving is a booked DC order with a value. (b) Related-party order timing: Rs 31,000 mn approvals lapsed and the US data-centre order is not booked (H1 book-to-bill 0.93x (d)). (c) Execution and lead times: 765 kV bushings 15-18 months; TBCB timelines 24-30 months (concall Neg). (d) Pricing: "slight pressure" with copper up (Sandeep Zanzaria, concall p.19). (e) HVDC revenue only from FY28.
4. **QS vs marks.** QS 7.8 (previous 6.5, as_of 01-Dec-2026): MGS 8 (7), RSS 6 (6), BOS 8 (7), BRS 7 (6), NPS 8 (8), NNS 10 (5). Agree: operations are strong (no red marks; MGS and BOS 8). Differ: QS has no data-centre dimension, so it is silent on the theme-fit weakness that decides this lens; NNS 10 ("no articles met the negative-margin filter") sits next to concall negatives (lapsed export approvals, longer TBCB cycles) that RSS 6 does capture.
5. **Bear case the marks miss.** The AI & DC case rests on an unbooked order; deck p.9 labels the other two related-party approvals as on hold; broker risk (Motilal Oswal): "approvals or finalisations being delayed or lapsed" for related-party transactions. Management also named a US data-centre opportunity as deferred after a location and voltage change (Q1 FY27 Neg). Not in any source: the value of the grid-automation orders for data-centre projects, and the amount lent under the cash pool. **Profile may be stale (Trench):** bushings, coils and controls synergies for HVDC and STATCOM (concall Pos). It does not change the data-centre thesis (it is not a data-centre item), and the acquirer looks like the global parent ("this Trench order by the Global parent", analyst Amit Anwani, concall p.9), so GVT&D's own outlay is not shown.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/E on the 5-year average EPS read with order-book cover; cross-check: EV/EBITDA TTM and LTM vs 5-year average EPS. Not used: P/E LTM alone, P/B (profile, proposed).
- P/E on 5-year average EPS 288.74x (mean EPS FY22-26 = 15.3458); LTM EPS 58.607 is 3.819x that mean; P/E LTM 78.95x; forward P/E 1y 69.8x and 2y 54.6x; P/B 42.17x (all workbook, 02-Dec-2026). Dividend yield 0.23% (screener, 09-Dec-2026).
- EV/EBITDA TTM 58.57x: EV Rs 111,927.8 cr = market cap Rs 113,454.2 cr + FY-end net debt Rs -1,526.4 cr (31-Mar-2026); TTM EBITDA Rs 1,911.0 cr (Dec 2025 to Sep 2026, screener). Net debt is the FY-end figure; the company's later figure is "net zero debt" with no number, and Sep-26 debt is not in the pack.
- Order-book cover: Rs 214,432 mn / (2 x H1 revenue 38,631 = 77,262) = 2.8 years of annualised H1 revenue (d; profile valuation input, deck p.7, p.8).
- Questions the numbers raise: at 288.7x the 5-year average earnings and 58.6x TTM EBITDA, how long must revenue grow above 30% a year (the guide is for three years) and EBITDA stay near the mid-20s for the price to be earned, and how much of that depends on data centres when data centres are under 2% of backlog today?
- Price Rs 4,431.00 (02-Dec-2026); change 1m +10.2%, 3m +2.5%, 6m -10.8%, 1y +53.8%; 21.6% below the 52-week high. Broker TPs against that price: PL Capital 5,928 is +33.8% (d); Motilal Oswal 5,100 is +15.1% (d).
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 51.00% (0.00 pp), MF 16.26% (+1.56 pp), FII 19.16% (-3.73 pp); pledge n/a. Street: 18 recommendations, buy ratio 0.944 (3 months ago 0.765).

### Data gaps
- B rows `working_capital_days`, `dc_orders`, `capacity_additions`: not_disclosed (searched deck and concall). `dc_orders` has no value or inflow share; the only quantity is the backlog share under 2% (concall p.13, broker p.2 and p.3), an upper bound on backlog, not on inflow.
- No py / pq / pye (not disclosed) for `export_share_revenue`, `export_share_intake`, `cash_generation_h1`, `cash_and_equivalents`; py not disclosed for `order_backlog` / `order_book` (year-ago backlog not printed); `capacity_expansion` has no prior figure. These were marked n/d or graded on the other trend cited.
- `code_pledged_pct` not_found (blank = none reported).
- Not in pack: amount lent to LM Wind Power Blades under the cash pool; Trench consideration and perimeter; Sep-26 gross debt; share count (market cap from the workbook is used); a data-centre order value, MW or inflow share.
- Conflicts shown, not resolved: cash Rs 32.5 bn (deck p.4, includes cash-pool lending) vs Rs 2,463.4 cr = Rs 24.6 bn (DB, 30-Sep-2026) vs "robust net cash position of ~Rs 29.3 billion" (QS news positives); capex about Rs 10 bn vs about Rs 1,100 cr (concall); size of the US data-centre order: Rs 1,300 cr (Q1 FY27 Plan and Neg), "INR1,400 crores, INR1,500 crores" (analyst's question, Q2 call p.9), US$151 mn (~INR13bn) (PL Capital p.1).
- Profile label: "tax rate 7.3%" in the profile is tax as a share of revenue (deck p.7); the effective rate is 25.6% (d). Not a conflict between sources; noted for the profile owner.
- Guidance-miss count for the last 4 quarters: only 2 quarters of concalls in the pack.

## Lens: ai_dc
**Role:** held (start weight 6.00%). **Sub-sector:** electrical_infra (review group electrical_dc).
**Theme fit:** tier **low** (backlog share under 2%; narrative plus one pending US order). Grades: concall **A**, PPT **B**, broker **A** (restates the concall number, not independent), news **D**.
- Concall (Q2 FY27, call 05-Nov-2026; `Main_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.json`, transcript page 13): analyst Vijay Bhasin asked "how much would be, let's say, the data center mix in your backlog right now?" Sandeep Zanzaria (management; role not shown in the extract): "It's a very small percentage". Sushil Kumar (management; role not shown): "Less than 2% in fact." A: DC share of backlog quantified (upper bound). Also page 9: on the Rs 1,400-1,500 cr US order (analyst's figure) management said "it's related to transformers for data centers in the U.S." and, on India, "there was not a very significant ordering which got decided during the quarter".
- PPT (Q2 FY27 deck, 30-Oct-2026, p.6, "Key orders booked during Q2 FY27"): "Multiple orders for supply of Grid Automation packages from state utilities, EPCs for transmission and data center projects." B: data-centre projects named as an end-use, no value, MW or customer.
- Broker (Motilal Oswal, 31-Oct-2026, p.2): "Data center exposure remains below 2% of the backlog, mainly 220kV products and grid automation." Same note: "The pending ~USD151m US RPT for data center transformers remains the key near-term trigger." Broker (PL Capital, 31-Oct-2026, p.3): "Data centre orders account for less than 2% of the order backlog." A (quantified), but both restate management.
- News since 17-Sep-2026 (pack s.8, two items, 30-Oct and 02-Nov-2026): results and the share rally only; no data-centre item. D.
**Rule result:** EXIT because the rule line "AI & DC tier below medium with no dated DC order in the last 2 quarters" fired: tier is low (under 2% of backlog) and the only DC items in the last two quarters are an unbooked US order (Q1 FY27 call: expected in Q2 or Q3; Q2 FY27 call: expected in H2) and unvalued grid-automation orders for data-centre projects (Q2 FY27 deck p.6; Q1 FY27 call p.4). No core KPI is R, all hard checks pass, no governance event. **Call: HOLD-REVIEW**
**Why the call differs from the rule:** the rule is still a DRAFT awaiting the manager's confirmation (`config/action_rules.yaml`), and a reading of "dated DC order" that counts the quarter-dated grid-automation orders for data-centre projects (deck p.6) would not fire it, so the call goes to the manager instead of an EXIT (same approach as the CGPOWER card). Decision for the manager: does an unvalued DC-project order line count as a dated DC order?
**Why:** the business is strong on every core mark and the US data-centre order (approval valid to 15-May-2027) is a dated path to a first valued DC order. **Main worry:** data centres are under 2% of backlog, so the AI & DC reason for holding rests on one order that has already slipped from its Q1 FY27 timing (Q2 or Q3 then, H2 now).
**Next-quarter triggers (1-3, from break_signals; thresholds proposed):**
1. No data-centre order with a stated value booked and DC share of backlog still under 2% in the Q3 FY27 results (`dc_orders`, shared yes), results by 14-Feb-2027 (regulatory deadline) -> REVIEW. Rests on a shared KPI.
2. The US data-centre related-party approval (USD 151 mn, valid to 15-May-2027, deck p.9) lapses without a booked order (`dc_orders`, shared yes), 15-May-2027 -> EXIT. Rests on a shared KPI, so the portfolio stage can raise a D-item.
3. Backlog (`order_book`, shared yes) below Rs 214,432 mn at Dec-26 (flat to falling with H1 book-to-bill 0.93x), Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) data-centre orders and share of backlog (`dc_orders`); (2) total order inflow and book convert to revenue (`order_inflow_book`, `revenue_growth`); (3) EBITDA margin holds near the mid-20s guide (`ebitda_margin`); (4) capacity additions on schedule (`capacity_additions`, not disclosed, so not a live driver yet). Kill criteria: the US data-centre approval lapses on 15-May-2027 with DC still under 2% of backlog; two core KPIs R; theme tier still low at the Q4 FY27 results (by 30-May-2027, regulatory deadline). Proposed new thesis if broken: none needed for the business, which remains a grid-equipment name; the question for the manager is whether it belongs in AI & DC or only in Infra.

### KEI (`cycles/2026Q4/cards/KEI.md`, `KEI.json`)

Checker verdict: **pass** (0 issues; `checks/KEI.json`).

# KEI Industries Ltd (KEI): infra HOLD | ai_dc HOLD-REVIEW (rule: EXIT, DC tier low and no dated DC order found)

**Thesis (one line):** A wire and cable converter (96.35% of Q2 FY27 revenue, deck p.4) growing faster than its own guidance on dealer-led domestic demand and EHV cables, funding the Sanand ramp from internal cash; the case rests on margin returning to the 11% to 12% band as Sanand fills (proposed, setup quarter).
**Quarter in one line:** Numbers up, guidance kept, margin soft: revenue Rs 3,777 Cr, +38.5% YoY (py 2,727, Q2 FY26; deck p.9), but EBITDA margin 10.62% vs 11.43% a year ago and 13.04% last quarter (deck p.9); no guidance was cut or raised.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % of days Rs 10 lakh < 25% of the day's traded value 96.6102 (>= 90); Rs 10 lakh as % of average daily traded value 0.0413 (< 20); as % of the least-traded day 0.1522 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 22.9952% (>= 2.5); default probability (SDP) 0.0322 (< 0.2); PSU check 1 (not PSU). All hard checks pass; no dedicated review. Fail comment is blank. Soft flags only (not hard checks, context): change_3m got -0.2951 vs cut-off -0.17797; change_6m got -0.2781 vs -0.21094; 52wk_dist got -0.3609 vs -0.3603; momentum_score got 0.5017 vs 0.70165 (pack s.1). Average traded value Rs 241.9 cr/day (pack s.1).

### KPI marks (cables_wires / cables; against the company's own guidance and trend)
Marks use the company's own guidance and trend (py, pq, pye from section B). Differences and percent changes marked (d) are plain ratios or differences of the cited numbers. No peer comparison. Core KPIs (pack s.10) first, then the profile KPIs, balance sheet, profit (low weight). Zero R marks.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| C&W volume growth (sales_volume) | yes | n/d | not disclosed | No number printed; only value growth (domestic W&C +45.76%, deck p.4). Forward guide: volume growth 18% to 20% "if copper stable" is a forward statement, not a quarter figure; no py / pq. No basis | B row sales_volume, Q2 FY27, not_disclosed; deck p.4 |
| Mix (mix_institutional_b2c_export) | yes | n/d | not disclosed | No institutional vs B2C or export share row. Context only (d): export W&C 455 / revenue 3,777 = 12.0% vs py 425 / 2,727 = 15.6%; dealer share is a different split (see dealer_share). No basis for a graded mark on the row | B row mix_institutional_b2c_export, not_disclosed; deck p.4, p.9 |
| EBITDA margin (ebitda_margin) | yes | A | 10.62% (EBITDA Rs 401 Cr) | Guided about 11% for FY27, band 11% to 12% intact over FY27 and FY28 (guidance_ebitda_margin). py 11.43% (Q2 FY26), -0.81 pp (d); pq 13.04% (Q1 FY27), -2.42 pp (d). H1 FY27 11.73% vs 11.46% (H1 FY26). Below the guided level in the quarter, above it for the half, guidance kept: mixed | B row ebitda_margin, Q2 FY27, ppt_Oct_2026.txt p.9, 2026-10-21 |
| Capacity and capex (capacity_capex) | yes | A | Sanand capex Rs 402 Cr in H1 FY27 (not a Q2 figure: definition_changed) | Guidance: Phase 2 EHV and HT commercial production by end-Mar-27, about Rs 200 Cr more in H2, about Rs 600 Cr a year. No py / pq. H1 FY27 utilisation 77% cable, 64% house wire, 91% SS wire, 43% communication cable; management: Sanand "is taking time to ramp up" (paraphrase; call p.3). Spend on plan, ramp back-ended | B row capacity_capex, H1 FY27, OverallSummary_KEI_Q2FY27 (no page), 2026-10-29; Main_KEI_Q2FY27 p.3 |
| Working capital (working_capital_days) | yes | n/d | not disclosed | No days printed in the deck or call. Guide: inventory to return to about 90 days of COGS by Mar-27 (Plan_KEI bullet 8), against Neg_KEI: holding days stay elevated through Mar-27 (both shown, not resolved). No py / pq / pye; no basis | B row working_capital_days, not_disclosed; Plan_KEI, Neg_KEI 2026-10-29 |
| DC orders / EHV cable demand (dc_ehv_cable_demand; ai_dc) | yes | A | EHV sale Rs 217 Cr (5.7% of revenue (d) 217 / 3,777) | py 172 (Q2 FY26), +26.2% (deck p.4); H1 403 vs 298 (d +35.2%; deck p.5, concall summary). pq not disclosed. No named DC order value anywhere | B row dc_ehv_cable_demand, Q2 FY27, deck p.4, 2026-10-21 |
| Revenue (revenue) | no | G | Rs 3,777 Cr | py 2,727, +38.5%; pq 3,185 (Q1 FY27), +18.6% (d 3,777 / 3,185). Guide: more than 25% for FY27; H1 FY27 6,962 vs 5,317 (+30.9%, B revenue_h1) | B rows revenue, revenue_h1, deck p.9 |
| W&C sale incl. export (wc_sale) | no | G | Rs 3,639 Cr | py 2,609 (Q2 FY26), +39.5% (d 3,639 / 2,609); pq 3,092 (Q1 FY27), +17.7% (d) | B row wc_sale, deck p.4 |
| W&C share of revenue (wc_share_revenue) | no | G | 96.35% | py 95.68% (Q2 FY26), +0.67 pp (d); pq not disclosed. Descriptive line, low weight | B row, deck p.4 |
| Dealer and distributor share (dealer_share) | no | G | 58.79% of W&C sale | Guide: 55% to 60%, no plan to cut retail mix (inside the range); py 54.12%, +4.67 pp (d) | B row, deck p.4; Plan_KEI bullet 10 |
| Active dealers (active_dealers) | no | G | 2,146 at 30-Sep-26 | No py / pq. Plan summary (pack s.4) describes the dealer network as around 2,100 (paraphrase, not a verbatim quote); 2,146 is just above it | B row, deck p.4 |
| Export W&C (export_wc_q2) | no | A | Rs 455 Cr | py 425, +7.3% (d 455 / 425 -1); pq 308, +47.7% (d). Guide: exports to grow "substantially" (no number). H1 export W&C Rs 763 Cr vs Rs 757 Cr (H1 FY26), +0.9% (d 763 / 757 -1; deck p.5) | B row, deck p.4, p.5 |
| Pending orders (pending_orders) | no | G | Rs 5,185 Cr (Oct-26) | No py / pq in B. Trend from the Q1 pending-order figure Rs 4,292 Cr (manager comment 2026-09-16, pack s.9), +20.8% (d 5,185 / 4,292); definitions may differ | B row, deck p.8; pack s.9 |
| Export order book (export_order_book) | no | G | Rs 991 Cr (about half US) | No py / pq in B. Q1 pending exports Rs 822 Cr (manager comment 2026-09-16), +20.6% (d 991 / 822) | B row, Plan_KEI 2026-10-29; pack s.9 |
| Sanand capex H1 (sanand_capex_h1) | no | G | Rs 402 Cr | Guide about Rs 200 Cr in H2: 402 + 200 = 602 (d), in line with about Rs 600 Cr a year. No py | B row, OverallSummary_KEI 2026-10-29 |
| Sanand monthly billing (sanand_billing) | no | G | about Rs 200 Cr per month (Oct-26) | Guide Rs 150 to 200 Cr per month this quarter (top of range); Rs 250 to 300 Cr per month in Q3 FY27 still to be shown | B row, Plan_KEI bullet 14 |
| Metal capacity (metal_capacity) | no | n/d | 183,000 MTPA | No guidance, py, pq or pye; no basis | B row, Plan_KEI bullet 4 |
| EBITDA (ebitda_q2) | no | A | Rs 401 Cr | py 312, +28.5% (d); pq 415, -3.4% (d): up YoY, down QoQ | B row, deck p.9 |
| EBITDA margin H1 (ebitda_margin_h1) | no | G | 11.73% | py 11.46%, +0.27 pp (d); guide about 11% for FY27 | B row, deck p.3, p.9 |
| Net debt / (cash) (net_debt_cash) | no | A | net cash Rs 413 Cr, 30-Sep-26 | pye net cash Rs 1,327 Cr (31-Mar-2026, deck p.8): net cash down Rs 914 Cr (d); still net cash, "debt-free" (paraphrase, call) | B row, deck p.8 |
| Gross debt (gross_debt) | no | A | Rs 285 Cr (TL+WC 85, channel finance 200) | pye 186 (31-Mar-2026), +99 (d) | B row, deck p.8 |
| Cash and bank (cash_bank) | no | A | Rs 698 Cr (incl. unutilised QIP Rs 168.91 Cr) | pye 1,513 (31-Mar-2026), -815 (d) | B row, deck p.8 |
| Total debt / (cash) incl. acceptances (total_debt_cash) | no | A | Rs 314 Cr (acceptances 727) | pye (592) (31-Mar-2026): from net cash to net debt on this broader measure, +906 (d) | B row, deck p.8 |
| Promoter holding (promoter_holding) | no | G | 35.00% (30-Sep-26) | No py in B; workbook shareholding 2026-11-20 vs 2026-08-31: promoter 35.00% (0.00 pp), pledge n/a (pack s.1) | B row, deck p.12; pack s.1 |
| PAT (pat_q2), low weight | no | A | Rs 262 Cr | py 204, +28.4% (d); pq 274, -4.4% (d) | B row, deck p.9 |
| PAT margin (pat_margin_q2), low weight | no | A | 6.95% | py 7.46%, -0.51 pp (d); pq 8.61%, -1.66 pp (d); one quarter lower, so not R | B row, deck p.9 |
| Finance cost H1 (finance_cost_h1), low weight | no | A | Rs 34.92 Cr | py 28.66 (H1 FY26), +21.8% (d); management expects lower interest cost (Plan_KEI bullet 12): moving the other way | B row, deck p.8 |

### Guidance and earnings quality
- **Guidance kept.** Management: "we are hopeful to grow in the current year by more than 25% and in next 3 to 4 years by 20% CAGR" (Main_KEI_Q2FY27, p.3, call 2026-10-29; speaker not identified). EBITDA margin guided about 11% for FY27 within an 11% to 12% band (Plan_KEI bullet 6). H1 growth 30.9% (deck p.3) is ahead of the more-than-25% guide. Misses or cuts in the last four quarters: none found in the pack (only the Q1 FY27 summary, pack s.4, and the manager comment of 2026-09-16, which says the forward band was raised to 11% to 12% from sub-11% at Q1).
- **One-offs and other income.** Consolidated other income Rs 25 Cr vs py Rs 42 Cr and pq Rs 20 Cr (code_other_income, screener.in, pack s.2). The deck EBITDA (Rs 401 Cr, p.9) is used, not screener Operating Profit (Rs 377 Cr); the 24 Cr gap (d) is about the other income line, so the deck figure is kept without further work. Depreciation Rs 31 Cr vs py Rs 20 Cr, +55% (d) as Sanand is capitalised (code_depreciation). Interest Rs 17 Cr vs py Rs 14 Cr. EPC loss: Nuvama reports -Rs 89 mn in the quarter vs a Rs 41 mn estimate (broker, 2026-10-21); management expects EBIT losses of Rs 5 to 7 Cr for one to two more quarters.
- **Profit vs cash.** FY26 net income Rs 918 cr vs operating cash flow Rs 840 cr and free cash flow -Rs 414 cr; FY25 operating cash flow -Rs 32 cr, free cash flow -Rs 730 cr (workbook, pack s.1). H1 FY27 cash flow is not in the pack.
- **Net debt direction.** Company dated figure used: net cash Rs 413 Cr at 30-Sep-26 vs Rs 1,327 Cr at 31-Mar-26 (deck p.8). The pack valuation block uses the older DB FY-end net cash Rs 1,279.1 cr (2026-03-31); the gap to the deck figure at the same date is small, flag dropped, deck used.
- **Working capital.** Inventory rose with the Sanand stock-up and copper valuation effects (call summary, pack s.4); Nuvama puts working capital at 108 days, +16 days (broker, 2026-10-21, via QS BRS). Two management statements on inventory differ (Plan: about 90 days of COGS by Mar-27; Neg: elevated through Mar-27); both shown.

### Return since the last rebalance
- infra lens: -16.7% (2026-09-16 to 2026-12-03); vs benchmark -23.4 pp; contribution -1.0 pp; split: sub-sector -20.8 pp, stock-specific -2.6 pp (pack s.3).
- ai_dc lens: -17.8% (2026-09-17 to 2026-12-03); vs benchmark -24.0 pp; contribution -1.45 pp; split: sub-sector -14.3 pp, stock-specific -9.7 pp (pack s.3).
- Dated cause of the stock-specific part: results reaction on 2026-10-22, when the stock fell 10% to 11.5% to a nine-month low on margins below expectations (news 2026-10-22, pack s.5 NNS, s.8); Motilal Oswal cut its target to Rs 5,180 on 2026-10-22 (pack s.6). The two lenses have different windows and splits; the weak link between the two is not stretched.

### The story
1. **Investment hypothesis.** Management: more than 25% growth this year, 20% CAGR over 3 to 4 years, margin toward 11% to 12% as Sanand fills (Main_KEI p.3; Plan_KEI bullets 5, 6). Street, all Buy after Q2: Nuvama TP 5,580 (2026-10-21), PL Capital TP 5,961 (2026-10-22), Motilal Oswal TP 5,180 (2026-10-22); the Q2 report lists previous TP 5,670 while the Q1 list shows 6,630 (both shown, not resolved). Workbook street count: 23 recommendations, buy ratio 0.826 (3 months ago 0.458). What has to be true: Sanand Phase 2 starts by end-Mar-27; billing reaches Rs 250 to 300 Cr a month in Q3 FY27; EBITDA margin reaches 11% or more; inventory comes down to about 90 days of COGS.
2. **Catalysts.** Q3 FY27 results (by 14-Feb-2027, regulatory deadline; billing against the Rs 250 to 300 Cr a month guide); Sanand Phase 2 commercial production by 31-Mar-2027 (company guide); Q4 FY27 results (by 30-May-2027, regulatory deadline; inventory days); export order book of Rs 991 Cr converting within 3 to 4 months (call).
3. **Risks, ranked.** (1) Margin: 10.62% in Q2 vs guided about 11%, with brokers flagging C&W margin of 11.3% against a 12.0% estimate (Nuvama). Number to watch: Q3 EBITDA margin. (2) Sanand ramp: utilisation 77% cable and 43% communication cable in H1 (call p.3). Number: monthly billing. (3) Working capital and cash: net cash down Rs 914 Cr in six months (d); inventory. Number: inventory days, net cash. (4) New competition: UltraTech began commercial production at a Gujarat wires and cables plant on 2026-09-01 (manager comment 2026-09-16) and news of 2026-10-22 names UltraTech's brand as a retail competitor; Jefferies cut its target on 2026-09-11 on competition concerns (QS NNS). Number: dealer share, margin. (5) Exports: H1 export W&C Rs 763 Cr vs Rs 757 Cr, +0.9% (d; deck p.5); for reference the concall summary (pack s.4) gives total exports incl. EPC and SS wire as Rs 834 Cr vs Rs 846 Cr, a different basis; about half of the Rs 991 Cr order book is from the US.
4. **QS vs our marks.** QS 7.2 (previous 7.5, 2026-09-07): MGS 8 (8), RSS 8 (8), BOS 8 (9), BRS 7 (7), NPS 7 (8), NNS 5 (5). Agree: QS and the marks both read a strong top line with a soft margin; no R mark and a lower QS. Slight disagreement: QS broker-opinion fell by one point on the TP cut while our margin mark is A, not R, because guidance is kept.
5. **Bear case not in the marks.** (a) Full-year operating margin sat at 9.3% to 9.7% every year FY22 to FY26 (workbook, pack s.1) while guidance is 11% to 12%; one quarter at 12.43% (Q1 FY27, call summary) is the exception. (b) Free cash flow was negative in FY25 and FY26 (workbook). (c) The manager's comment of 2026-09-16 set the add condition as a full quarter of operating margin above 11% and free cash flow turning positive; Q2 EBITDA margin is 10.62% (deck p.9) and H1 cash flow is not in the pack. (d) Material and in no source: why Q2 margin fell 2.4 pp in one quarter beyond the stated competition and EPC points; the concall summary (pack s.4) describes the half-year margin as a better reflection of the business (paraphrase of the summary, not a transcript quote).

### What the price assumes (context, not marks)
**Valuation method: proposed (awaiting manager approval).** Primary EV/EBITDA (TTM); cross-checks P/E on 5-year average EPS and ex-metal volume growth (the volume-growth input is not computed; see Data gaps). Not used: P/E LTM alone, EV per tonne.
- Pack section C (price date 2026-12-02): market cap Rs 36,058.4 cr; EBITDA TTM Rs 1,475.0 cr (screener Operating Profit, Dec 2025 to Sep 2026); EV Rs 34,779.3 cr on FY-end net cash; **EV/EBITDA 23.58x**. With the company's later net cash of Rs 413 Cr (deck p.8, 30-Sep-26): EV (d) 36,058.4 - 413 = 35,645.4; EV/EBITDA (d) 35,645.4 / 1,475.0 = 24.17x.
- P/E LTM 34.15x; P/E on the 5-year average EPS 57.22x (mean EPS FY22-26 65.8873); LTM EPS is 1.675x the 5-year average (ltm_vs_5y_avg_eps); P/B 5.41x; dividend yield 0.12%; forward P/E 1-year / 2-year 31.3x / 27.4x (workbook). Estimates: FY1 revenue growth 24.45%, FY1 / FY2 EPS growth 9.18% / 24.78%.
- Questions the numbers raise: at about 24x EBITDA, does the price need the margin to move to the 11% to 12% band and revenue to grow about 20% a year for several years? The estimates show FY1 EPS growth of only 9.18% against revenue growth of 24.45%; how much of the margin recovery is in that? Close Rs 3,770, -29.5% over 3 months, -36.1% from the 52-week high (workbook).
- Shareholding (2026-11-20 vs 2026-08-31): promoter 35.00% (0.00 pp), MF 23.00% (+0.48 pp), FII 26.14% (-1.18 pp), pledge n/a. Street: 23 recommendations, buy ratio 0.826 (3 months ago 0.458).

### Data gaps
- sales_volume, mix_institutional_b2c_export and working_capital_days: status not_disclosed; no volume growth, no mix split, no days printed; marked n/d. Deck p.10 balance-sheet labels are scrambled in extraction (profile note), so inventory and receivable days could not be derived.
- code_pledged_pct: not_found (no pledge reported); pledge rows in the workbook read n/a.
- No py / pq in B for gross debt, cash, net debt (pye only), pending orders, export order book, active dealers, promoter holding, Sanand billing, metal capacity; two order-book marks lean on the Q1 figures in the manager comment (definitions may differ).
- No consolidated P&L or balance sheet in the deck (deck p.11 is headed Consolidated but carries standalone figures). Screener rows are consolidated; deck rows are standalone; deck used where both exist.
- ex_metal_volume_growth (valuation cross-check) is not computed; Sanand EHV revenue and EBITDA contribution not in the pack (capex only); FY27 H1 cash flow not in the pack.
- No named DC order or DC revenue in any source; no DC passage in the deck (ppt_Oct_2026.txt searched).
- Motilal Oswal previous target: Rs 5,670 (Q2 report) vs Rs 6,630 (Q1 list); not resolved.
- B rows are unchanged; none overwritten. `capacity_capex` row is `definition_changed` (H1 not Q2 figure), marked with that stated.

## Lens: ai_dc
**Role:** held (start weight 8.12%). **Sub-sector:** cables (layer electrical_dc; review group electrical_dc).
**Theme fit:** AI & DC: tier **low** (narrative only; management names data centre as one end market, no DC orders, MW or revenue share). Grades: concall B, PPT D, broker B, news D.
- Concall B: "There is a good demand and demand growth of our wires and cables in data center, power, T&D, renewable energy like solar and wind and also even the thermal power projects now coming up in a big" (Main_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json, Q2 FY27 call 2026-10-29, p.3; speaker not identified). Data centre named, no number.
- Broker B: "Demand for C&W remains strong across data centers, power T&D, renewable energy, thermal power projects, EV infrastructure, railway electrification, metro rail and urban infrastructure." (Motilal Oswal, 2026-10-22, p.3, Main_KEI_Q2FY27_26b1a319c2f3bc0aea5a56d0.json). The broker restates management; it adds no order.
- PPT D: no data-centre passage in ppt_Oct_2026.txt (searched). News D: no data-centre item in the news since 2026-09-17 or in the QS dimensions. The EHV line (Rs 217 Cr, 5.7% of revenue (d)) is not a DC figure; the sub-sector note gives medium only with named DC orders, and none was found.
**Rule result:** EXIT because the tier is below medium and no dated DC order was found in the last 2 quarters (config/action_rules.yaml: "AI & DC tier below medium with no dated DC order in the last 2 quarters"). **Call: HOLD-REVIEW**
Rule differs: the ai_dc action rule is a DRAFT awaiting manager confirmation, the pack has only the Q2 FY27 call and a Q1 FY27 broker note (which says the company targets data centres in the US exports, no order or value), so the two-quarter order search is not complete; the manager decides theme fit.
**Why:** Business and marks are sound (no R), EHV cables are growing, but the DC link is a named end-market with no order, MW or share. **Main worry:** theme fit; the holding sits at low tier with no dated DC order.
**Next-quarter triggers:**
1. Named DC order or DC share (dc_ehv_cable_demand, shared yes): no named DC order, value or share in the Q3 FY27 deck or call -> EXIT under the rule (two quarters without a dated DC order); date 14-Feb-2027 (regulatory deadline, Q3 FY27 results).
2. EHV cable sale (dc_ehv_cable_demand, shared yes): Q3 FY27 EHV sale not above the Q2 figure of Rs 217 Cr -> REVIEW; date 14-Feb-2027.
3. EBITDA margin (ebitda_margin, shared yes): below about 11% in Q3 FY27 -> REVIEW; date 14-Feb-2027. Because the EXIT trigger rests on a shared KPI, the portfolio stage can raise a D-item if it fires.
**Thesis:** proposed (first cycle). Drivers: (1) EHV and HT cable demand growing (dc_ehv_cable_demand: EHV +26.2% YoY); (2) Sanand Phase 2 EHV and HT capacity on time by end-Mar-27 (capacity_capex); (3) a named DC order or DC share appearing in disclosures (dc_ehv_cable_demand). Kill criteria: tier stays low with no dated DC order after the Q3 FY27 results; Sanand Phase 2 slips past end-Mar-27. Proposed for the manager: if no DC order appears, treat KEI as an infra cable name rather than a DC name and decide whether it belongs in this portfolio.

### SCHNEIDER (`cycles/2026Q4/cards/SCHNEIDER.md`, `SCHNEIDER.json`)

Checker verdict: **fail** (1 issues; `checks/SCHNEIDER.json`).

# Schneider Electric Infrastructure Ltd (SCHNEIDER): ai_dc HOLD-REVIEW

**Thesis (one line):** A medium-voltage switchgear, breaker and transformer maker whose order book is growing far faster than sales (backlog Rs 2,701 cr, +49.6% YoY) with named data-centre and semiconductor wins, but no disclosed data-centre share, and with margins squeezed by commodity costs it can pass through on only about 20-25% of projects (proposed thesis, setup quarter).
**Quarter in one line:** Orders (Rs 1,265 cr, +50.9% YoY, a record) and sales (Rs 779 cr, +19.8%) grew, but EBITDA margin fell to 8.4% from 13.6% and PAT fell 43.3% to Rs 30 cr; the price also fell (ai_dc lens -6.2%, with a 9.1% drop reported on the results day).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity % of days Rs 10 lakh < 25% of day's value 96.6102 vs >= 90, Rs 10 lakh as % of average daily value 0.3687 vs < 20, as % of least-traded day 1.4354 vs < 50 (lookback 31-Aug to 30-Nov-2026; average Rs 27.1236 cr a day); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` not_found, flag shows 1); MF holding 3.8266% vs >= 2.5; default probability (SDP) 0.0831 vs < 0.2. All pass, no dedicated review. No banner (held; `candidate_status.csv` row is "held", no OVERRIDE / BLOCKED / HOLD-REVIEW text).
Soft checks failing in the workbook fail comment (context, not hard checks): net_income_1y_cagr -37.731 vs cut-off -28.9608; pe 161.55 vs 92.6869; fwd_pe_1y 88.2725 vs 74.0258; fwd_pe_1y_smart_est 117.629 vs 73.0106; fwd_pe_2y_smart_est 65.7506 vs 52.8981; stg_score 0.6119 vs 1.1653; value_score 0.3051 vs 0.49325.

### KPI marks (electrical_infra; against the company's own guidance and trend)
The company gives no numeric order, revenue or margin guidance (guidance rows `guidance_ebit_margin_level` and `guidance_order_inflow_or_revenue_for_fy27_full_ye`: not_disclosed). Marks therefore rest on trend: the printed YoY growth, py, and the Q1 FY27 figures derived from deck H1 less Q2 (d). Deck over screener: margins use the deck's EBITDA, which includes other income (deck EBITDA 65 = screener operating profit 60 + other income 5 (d), p.17); screener OPM is used only for quarters the deck does not print (pack s.2). Q1 FY27 derived (d): orders 2,180 - 1,265 = 915; sales 1,430 - 779 = 651; EBIT 88 - 56 = 32; PAT 42 - 30 = 12. Q1 FY26 derived (d): sales 1,272 - 650 = 622; EBIT 148 - 81 = 67; PAT 94 - 52 = 42.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| **Core for ai_dc / electrical_infra** | | | | | |
| DC orders (`dc_orders`) | yes | n/d | not disclosed | no value, share or order size in any source; DC wins are named only (see Lens). No basis | B row `dc_orders`, status not_disclosed, 06-Nov-2026 |
| Order inflow and book (`order_inflow_book`) | yes | G | Rs 1,265 cr, +50.9% YoY (record quarter); backlog Rs 2,701 cr, +49.6% YoY | py: not disclosed, only the growth is printed. pq 915 (Q1 FY27, derived (d): 2,180 - 1,265; pack s.4 Q1 summary also says "record quarterly orders of INR 915 crore"). Book-to-bill 1,265 / 779 = 1.62x (d) vs Q1 915 / 651 = 1.41x (d) | B `order_inflow_book` Q2 FY27, deck p.16; pack s.4 |
| EBITDA margin (`ebitda_margin`) | yes | R | 8.4% (EBITDA Rs 65 cr, deck basis incl. other income) | py 13.6% (Q2 FY26, deck p.17). Worse YoY two quarters running: screener OPM Jun-26 5% vs Jun-25 11%; Sep-26 8% vs Sep-25 13% (also Mar-26 8% vs Mar-25 15%). No margin guidance; direction only: "Margins are improving sequentially from Q1 FY27" (deck p.16) | B `ebitda_margin` Q2 FY27, deck p.17; pack s.2 |
| Capacity (`capacity_additions`) | yes | A | up to 3.75 lakh units a year (Kolkata MV components, planned) | Guided as planned capacity, no completion date. Vacuum-interrupter capacity 250,000 to 375,000 units a year plus new breaker capacity 18,000 units a year, approved 29-Oct-2026 (news, pack s.5 / s.8). Capitalisation has started in part; depreciation 9 vs 7 py (+30.7%, deck p.17). Cannot test "on schedule" with no date | B `capacity_additions`, concall Pos 12-Nov-2026 (summary, no page); deck p.16 |
| **Other section-10 KPIs (infra / heavy_electrical ids, same data)** | | | | | |
| Order inflow (`order_inflow`) | yes | G | +50.9% YoY, Q2 orders Rs 1,265 cr | same basis as `order_inflow_book`; H1 +24.7% YoY (deck p.16); pq 915 (d) | B `order_inflow`, deck p.16 |
| Order book (`order_book`) | yes | G | Rs 2,701 cr at Sep-26, +49.6% YoY | py and pq values not disclosed (growth only). TTM sales 1,029 + 590 + 651 + 779 = 3,049 (d, pack s.2); cover 2,701 / 3,049 = 0.89x (d) | B `order_book`, deck p.16 |
| Revenue execution (`revenue_growth`) | yes | G | +19.8% YoY (Rs 779 cr) | py +8% (Sep-25) and pq +5% (Jun-26), screener YoY growth (pack s.2); improving. Sales growth trails backlog growth (+49.6%) | B `revenue_growth`, deck p.17; pack s.2 |
| Capacity expansion (`capacity_expansion`) | yes | A | KMVC capex Rs 211 cr approved (to raise vacuum-interrupter and breaker capacity) | no py or pq; guidance row gives the amount, no schedule. Same reasoning as `capacity_additions` | B `capacity_expansion`, deck p.16 |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed | no row value; searched deck and concall. No basis | B `working_capital_days`, status not_disclosed |
| **Profile KPIs (company-specific)** | | | | | |
| Orders, quarter (`orders_quarter`) | no | G | Rs 1,265 cr, +50.9% YoY | pq 915 (d); py not disclosed | B, deck p.16 |
| Orders, H1 (`orders_h1`) | no | G | Rs 2,180 cr, +24.7% YoY | py not disclosed (growth only) | B, deck p.16 |
| Order backlog (`order_backlog`) | no | G | Rs 2,701 cr, +49.6% YoY | py, pq, pye: not disclosed (growth only) | B, deck p.16 |
| Sales, quarter (`sales_quarter`) | no | G | Rs 779 cr, +19.8% YoY | py 650 (Q2 FY26, p.17); pq 651 (Q1 FY27, `code_sales`) | B, deck p.17 |
| Sales, H1 (`sales_h1`) | no | G | Rs 1,430 cr, +12.5% YoY | py 1,272 (H1 FY26, p.18) | B, deck p.18 |
| EBIT margin, quarter (`ebit_margin`) | no | R | 7.2% (EBIT Rs 56 cr) | py 12.5% (Q2 FY26, p.17); Q1 FY27 EBIT 32 cr on sales 651 = 4.9% (d; call says "close to 4%", p.7) vs Q1 FY26 67 / 622 = 10.8% (d). Worse YoY two quarters running; better than Q1 | B, deck p.17; call p.7 |
| EBIT margin, H1 (`ebit_margin_h1`) | no | R | 6.2% | py 11.6% (H1 FY26, p.18). Same signal as the quarter | B, deck p.18 |
| Material cost % sales (`material_cost_pct`) | no | R | 65.3% | py 61.0% (Q2 FY26, p.17); Q1 FY27 930 - 509 = 421 / 651 = 64.7% (d) vs Q1 FY26 781 - 397 = 384 / 622 = 61.7% (d); worse YoY two quarters running | B, deck p.17, p.18 |
| Export share (`export_share`) | no | A | 12% to 13% of revenue | guidance row: "management expects it to remain broadly stable"; in line, but no earlier value to test the trend | B, concall Pos 12-Nov-2026 (summary) |
| Share of project business protectable by price variation (`pass_through_protectable`) | no | n/d | 20% to 25% | no guidance and no py / pq / pye (all not disclosed). No basis | B, concall Neg 12-Nov-2026; call p.9 |
| Kolkata MV components capacity (`kmvc_capacity`) | no | A | up to 3.75 lakh units a year (planned) | as `capacity_additions`; planned figure only | B, concall Pos |
| India installed DC capacity (`data_centre_operating_gw`) | no | n/d | about 1.6 GW (India market, not company revenue) | market figure, not a company KPI; no company basis | B, deck p.5 |
| **Balance sheet** | | | | | |
| Total debt (`code_total_debt`) | no | A | Rs 548.25 cr at 31-Mar-2026 (FY-end, not the results quarter) | gross debt FY25 522 (pack s.1), so +26 cr or +5.0% (d); the Sep-26 figure is not in the pack | B, DB freeze 04-Dec-2026 |
| Cash and short-term investments (`code_cash_st_investments`) | no | A | Rs 261.63 cr at 30-Sep-2026 | 31-Mar-2026: 548.25 - 177.5 = 370.75 (d), so down about 109 cr in six months (d) with capex under way; debt at Sep-26 not in pack, so net debt direction cannot be closed | B, DB freeze 04-Dec-2026; pack s.1 |
| **Cash flow** | | | | | |
| Operating cash flow (no `kpi_id` in B) | no | n/d | no H1 FY27 value | FY26 CFO 224 cr vs net income 213 cr; FY25 308 vs 268 (workbook, pack s.1); no half-year figure | pack s.1 |
| **Profit (low weight)** | | | | | |
| PAT, quarter (`pat_quarter`) | no | R | Rs 30 cr, -43.3% YoY | py 52 (Q2 FY26, p.17); Q1 FY27 12 vs Q1 FY26 42 (d); Mar-26 22 vs Mar-25 55 (pack s.2): lower YoY three quarters running | B, deck p.17 |
| PAT, H1 (`pat_h1`) | no | R | Rs 42 cr | py 94 (H1 FY26, p.18), -55.0% | B, deck p.18 |

The six R marks come from two facts: the margin squeeze (EBITDA, EBIT x2, material cost) and the profit fall (PAT x2). Only `ebitda_margin` is a core KPI for this sub-sector.

### Guidance and earnings quality
- **Guidance:** no numeric guidance for orders, revenue or margin (guidance rows not_disclosed). Qualitative, held at "given": the H2 operating-leverage statement. Quote, Omkar Prasad (financial update), Q2 call p.8: "we expect that in H2 we will be able to leverage it through the operations and revenue for sure." Same page: "We expect that we will be able to leverage trading cost in the H2 for sure". Misses or cuts in the last 4 quarters: none countable, since no number was ever guided. Commodity-cost recovery: no timing stated (guidance row not_disclosed).
- **Pass-through limit:** Omkar Prasad, Q2 call p.9: "projects come to close to 65%. Out of that, we are close to, I will say, 20%-25% we are able to protect." So about 13-16% of the whole business is protected (d: 65% x 20% and 25%).
- **One-offs and quality:** deck other income Rs 5 cr vs 4 py (p.17), about 12% of PBT (d: 5 / 41). Other expenses +22.4% YoY (deck p.17); CFO on the call (p.8): "We expect that these are the timing temporary difference which are based on the accounting policy we do every quarter." Depreciation +30.7% YoY and finance cost +36.7% YoY (deck p.17); CFO, p.8: "Finance cost, again, this is just to confirm you, no incremental borrowing." (the call attributes it to a higher rate; the Q2 call summary says 6.1% to 6.7%). Tax: Rs 11 cr on PBT 41 = 26.8% (d) vs 18 / 70 = 25.7% (d) py; CFO, p.8: "No exceptional item, tax expense, nothing to call out." No exceptional item (deck p.17).
- **Profit vs cash:** only FY26 is in the pack: CFO 224 cr vs net income 213 cr, FCF 120 cr vs 245 cr in FY25 (workbook, pack s.1). No H1 FY27 cash flow (gap).
- **Net debt:** FY-end figure used: Rs 177.5 cr at 31-Mar-2026 (debt 548.25 less cash 370.75, DB freeze 04-Dec-2026). Latest cash Rs 261.63 cr at 30-Sep-2026; no Sep-26 debt, so the later net debt is not computed. Direction: cash down about 109 cr over six months (d) while KMVC capex is under way.
- **Receivables and working capital:** not disclosed (`working_capital_days` not_disclosed).

### Return since the last rebalance
ai_dc: -6.2% (17-Sep-2026 to 03-Dec-2026), vs benchmark -12.4 pp, so the benchmark rose 6.2% (d: -6.2 + 12.4). Split of the -12.4 pp: sub-sector -6.6 pp and stock-specific -5.8 pp; contribution to the portfolio -0.45 pp (pack s.3). **Dated cause of the stock-specific part (partial):** results on 05/06-Nov-2026; QS news item 06-Nov-2026: "shares fell 9.1% as net profit declined 43% YoY" (pack s.5, NNS rationale). Tax demands (Rs 13.6 million plus Rs 1.4 million penalty on 20-Nov-2026) are too small to explain it. The rest of the split: no cause found. (The infra lens, not part of this card's task, shows -6.0% over 16-Sep to 03-Dec-2026, pack s.3.)

### The story
1. **Investment hypothesis.** Management, Udai Singh, Q2 call p.12: "Overall, the data center does offer a very solid, I would say, an upside." The deck names data-centre and semiconductor wins (deck p.7: "Landmark Front-End Fab win"; "Technology-led differentiation driving strategic wins with leading Data Center customers") and says "Significant contribution from emerging sectors" (deck p.16); on the Q1 call (p.9) emerging means data centres and semiconductors. Order intake is broad rather than one big order (call summary, pack s.4). Street: no Q2FY27 broker report in S3 (no rating or target price available); the workbook shows 3 recommendations, buy ratio 1 (3 months ago 1), price date 02-Dec-2026. What has to be true: (a) the Rs 2,701 cr backlog converts to sales without further margin loss, (b) input costs stop rising faster than tender price assumptions, (c) data-centre work becomes a visible share of orders.
2. **Catalysts.** Q3 FY27 results by 14-Feb-2027 (regulatory deadline; no date in pack): first test of the H2 operating-leverage statement. KMVC: vacuum-interrupter operation to move from Salt Lake to the new Kolkata site "in coming quarters" (call summary, no date). Q4 / FY27 results by 30-May-2027 (regulatory deadline).
3. **Risks, ranked.** (i) Commodity pass-through: material cost 65.3% of sales vs 61.0% py (deck p.17); only 20-25% of projects protected. (ii) Margin: EBITDA 8.4% vs 13.6% py. (iii) Capex cost: finance cost Rs 15 cr vs 11 (+36.7%) and depreciation Rs 9 cr vs 7 (+30.7%, deck p.17) with KMVC partly capitalised. (iv) Data-centre share unquantified: `dc_orders` not disclosed. (v) Sales lag orders: sales +19.8% vs backlog +49.6% (deck p.16, p.17). (vi) Tax demands: Rs 38.7 million (09-Sep-2026) and Rs 13.6 million plus Rs 1.4 million penalty (20-Nov-2026) (QS NNS, pack s.5): small. One recordable accident in Sep-26 (deck p.14), called minor on the call.
4. **QS vs our marks.** QS 6.8 at 01-Dec-2026 (previous 8.5 at 07-Sep-2026; BOS and BRS NA, so 4 of 6 dimensions): MGS 8 (previous NA), RSS 5 (previous NA), NPS 8 (previous 7), NNS 6 (previous 10). Agree: RSS 5 names the same cost and pass-through risks as our R marks, and the composite fell 1.7 points (d: 8.5 - 6.8). Disagree: MGS 8 reads the EBIT margin "rebound" to 7.2% from about 4% as a strength, while our rule marks margin against py (12.5%) and R. Our G marks on orders and sales agree with MGS.
5. **Bear case not in the marks.** The order book is partly firm-price tender work with weak price variation (the share is not in the documents), so a larger backlog can carry thin or falling margins; "Power & Grid around 40%" of the backlog was an analyst's figure on the Q1 call (p.8), not management's. Nothing in any source gives the data-centre share of orders or revenue. Material in none of the sources: no FY27 order or revenue guidance, no Sep-26 debt, no receivable days.
   **Profile may be stale:** the fetch note "Largest E-House order secured through differentiated solution" (deck p.8) is already in the profile segments and the deck gives no value; the E-house work is for metals and materials (deck p.8), not data centres. It does not change the thesis.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/E on the 5-year average EPS, read with order-book cover. Cross-check: EV/EBITDA (TTM) and LTM EPS vs the 5-year average. Not used: P/E LTM alone and P/B (profile reasons).
- P/E on 5-year average EPS 164.84x (mean EPS FY22-26 Rs 6.6027), P/E LTM 161.55x, forward P/E 1y / 2y 117.6x / 65.8x, P/B 33.60x, dividend yield 0.0% (workbook, price date 02-Dec-2026; close Rs 1,088.40).
- Mcap Rs 26,024.1 cr (02-Dec-2026); net debt Rs 177.5 cr (FY-end 31-Mar-2026; the later cash figure is not usable alone); EV Rs 26,201.6 cr; TTM EBITDA Rs 312 cr (screener operating profit Dec-25 to Sep-26: 173 + 45 + 34 + 60 (d)); EV/EBITDA TTM 83.98x (profile caution: finance cost and depreciation rising, so check the EBITDA trend before reading this).
- Order-book cover 0.89x of TTM sales (d: 2,701 / 3,049).
- Price: 1m / 3m / 6m / 1y -0.2% / -8.4% / -3.0% / +51.9%; -29.7% from the 52-week high (workbook). Estimates: FY1 revenue growth 23.015, FY1 / FY2 EPS growth 12.839 / 101.871 (workbook, units as printed).
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 75.00% (0.00 pp), MF 3.83% (+0.02 pp), FII 3.42% (-0.00 pp); pledge n/a.
- Questions the numbers raise: at about 165 times the five-year average earnings, does the price need the EBITDA margin to return toward the 14.7% of FY25 (workbook, pack s.1) from 8.4% now, and how much of that depends on data-centre work whose share nobody discloses? The backlog covers under one year of sales (0.89x), so growth beyond the current book has to come from new orders; is the 1.62x book-to-bill (d) the new run-rate or one quarter? Street: no Q2FY27 broker report, so no view on whether the street is ahead of management.
- Conflict, not resolved: `code_eps_ltm` Rs 8.2 (DB freeze 04-Dec-2026) vs the sum of the last four quarterly EPS 4.06 + 0.92 + 0.52 + 1.24 = Rs 6.74 (d, pack s.2; net income LTM 161.09 cr, `code_net_income_ltm`, is consistent with 6.74). `ltm_vs_5y_avg_eps` 1.242x uses 8.2; on 6.74 it would be 1.02x (d: 6.74 / 6.6027). Not overwritten.

### Data gaps
- Broker: no Q2FY27 report in S3 (pack header and s.6); BOS and BRS NA in QS. Deck: S3 has none; screener.in PDF text used (pack header).
- Not disclosed (rows in B): `dc_orders`, `working_capital_days`; guidance for EBIT margin level, FY27 order inflow or revenue, total capex beyond KMVC, commodity cost recovery timing.
- py / pq / pye not disclosed for `orders_quarter`, `orders_h1`, `order_backlog`, `order_book`, `export_share`, `pass_through_protectable`, `kmvc_capacity`: trend taken from printed YoY growth and Q1 FY27 figures derived from the deck (d); pq for `sales_quarter` taken from `code_sales`.
- Data-centre share of orders or revenue: no source. The Q1 call (17-Aug-2026, p.8) has an analyst, Sameer Thakur, saying "I think last time we highlighted that 10% to 12% comes from data centers"; management (Udai Singh) answered with a different figure ("more than 1/5 ... on this new emerging segment", data centres plus semiconductors). The 10-12% is not management's statement in the pack.
- Q1 backlog: Q1 call summary says "just over INR 2,100 crore" (pack s.4); Q2 numbers imply 2,701 - 1,265 + 779 = 2,215 (d, before any adjustment). Not resolved; the Q1 deck is not in the pack.
- Share of firm-priced tender and ETO work in the order book: not in the documents. Segment revenue shares: not in the documents.
- Net debt at 30-Sep-2026 (no debt figure); half-year cash flow and receivables.
- `code_pledged_pct` not_found (blank = none reported). Call date: transcript header says 06-Nov-2026 (call p.3); the pack's "2026-11-12" is the filing date.

## Lens: ai_dc
**Role:** held (start weight 7.18%). **Sub-sector:** electrical_infra (review group electrical_dc).
**Theme fit:** tier medium (borderline, proposed): there is no disclosed DC share or order value, so the tier rests on recurring named DC orders in two consecutive calls. Grades: concall B, PPT B, broker D, news D.
- Concall B. Q2 call (06-Nov-2026), p.5, management: "The second one is data center is a unique thing which we have done, which is a skid-mounted station." Q1 call (17-Aug-2026), p.4: "This has come in from a data center customer, where he preferred us being we as a partner who are able to technologically differentiate what we are going to provide to them." DC named, no number: not A. Q1 p.8, Udai Singh: "more than 1/5 of what is coming is on this new emerging segment is what we hold in our order bank", with emerging = data centres and semiconductors (p.9), so it is not a DC-only figure.
- PPT B. Deck p.7 (Q2 FY27, 06-Nov-2026): "Technology-led differentiation driving strategic wins with leading Data Center customers". No value.
- Broker D. No Q2FY27 broker report in S3.
- News D. No data-centre item in the news themes since 17-Sep-2026 (pack s.8); the news items are capacity, tax and results.
Context only: India DC capacity about 1.6 GW now to about 8 GW (deck p.5); management says 2.5-3 GW is at or past financial closure (call p.13, Udai Singh: "about 2.5 GW -3 GW something"). This is the market, not company revenue.
**Rule result:** HOLD-REVIEW because one core KPI is R (`ebitda_margin`: 8.4% vs 13.6% py, worse YoY two quarters running, no guidance cut or withdrawal, so the EXIT line "R for the second quarter running AND guidance cut or withdrawn" does not fire). Core KPIs: `dc_orders` n/d, `order_inflow_book` G, `ebitda_margin` R, `capacity_additions` A. Hard checks all pass, no governance event, tier not below medium, tier does not rest on C / D evidence only. **Call: HOLD-REVIEW**
**Why:** Order inflow and backlog are growing about 50% YoY with named DC and semiconductor wins, but the margin has fallen for a third quarter against py and the DC share is still not quantified.
**Main worry:** Commodity costs that only 20-25% of projects can pass through keep the margin below last year's 13.6% even as sales grow.
**Next-quarter triggers (from break_signals):**
1. EBITDA margin (`ebitda_margin`, shared yes): Q3 FY27 below Q2's 8.4% **and** the H2 operating-leverage statement withdrawn at the Q3 call. Date: 14-Feb-2027 (regulatory deadline). -> EXIT (R second quarter running with guidance withdrawn). Margin below 8.4% with the statement kept: REVIEW. Rests on a shared KPI, so the portfolio stage may raise a D-item.
2. Material cost % of sales (`material_cost_pct`, shared no): Q3 FY27 above 65.3% (Q2 FY27, deck p.17). Date: 14-Feb-2027 (regulatory deadline). -> REVIEW.
3. Book-to-bill (`order_inflow_book`, shared yes): Q3 FY27 orders below Q3 sales (below 1.0x; Q2 was 1.62x (d)). Date: 14-Feb-2027 (regulatory deadline). -> REVIEW.
**Thesis:** proposed (first cycle). Line: electrical-equipment maker with a fast-growing order book and named DC wins that must turn into margin as commodity costs are priced in. Drivers: (1) order growth and backlog (`order_inflow_book`: orders +50.9%, backlog +49.6%); (2) named DC wins continue (`dc_orders`: named in Q1 and Q2 calls, no value); (3) margin recovers with H2 operating leverage (`ebitda_margin`: 8.4% vs 13.6% py); (4) KMVC capacity comes on stream (`capacity_additions`: up to 3.75 lakh units a year). Kill criteria: tier falls below medium with no dated DC order in two quarters; `ebitda_margin` R again with the H2 leverage statement withdrawn; governance event.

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

## Lens: ai_dc
**Role:** held (start weight 7.00%). **Sub-sector:** electrical_infra (review group electrical_dc).
**Theme fit:** tier **medium** (proposed, first cycle). Basis: data centres are 8 to 10% of SI order income (call p.8, Emkay p.3), and SI is 56.1% of H1 group orders (d, 70.4 / 125.6, deck p.16, p.18), so DC is about 4.5% to 5.6% of group orders (d, 0.08 x 56.1 and 0.10 x 56.1): on a group basis it sits on the 5% line between low and medium. The tier rests on the SI range plus named DC wins in two quarters (Q2: deck p.7 hyperscaler win; Q1: Motilal Oswal 11-Aug-2026 p.1: "orders from grid modernization, data center, commercial real estate and rolling stock"), not on a point figure. Evidence grades: concall **A**, PPT **B**, broker **A**, news **B**.
Quotes. Concall A: CEO Sunil Mathur: "the data center business is roughly in the range of 8 to 10% of our Smart Infrastructure order income" (`transcript_Nov_2026.txt` p.8, Q2 FY27, 25-Nov-2026). PPT B: "Data Centre Hyperscalers", with "Building & chiller plant management" and "LV / MV power distribution equipment" on the same slide (`ppt_Nov_2026.txt` p.7, Q2 FY27; named, no number). Broker A: Emkay 25-Nov-2026: "Data centers currently account for ~8-10% of SI order intake" (`Main_SIEMENS_Q2FY27_77e23aba84254dd90b4b1e9d.json` page 3). News B: id 116697, 27-Nov-2026: "pursuing opportunities in high-growth sectors such as data centers (building/chiller plant management, power distribution)". The call statement is a verbal range the CEO attributes to an earlier call, so a different quarter's figure may sit behind it.
**Rule result:** HOLD-REVIEW because one core KPI is R (`ebitda_margin`, as above); `dc_orders` and `capacity_additions` are n/d, `order_inflow_book` is A; hard checks pass; tier medium with A-grade evidence and named DC orders, so the theme-fit EXIT and tier-fall triggers do not fire. **Call: HOLD-REVIEW**
**Why:** DC exposure is quantified (8 to 10% of SI orders), hyperscaler orders are named, and the CEO says "we do not see a slowing down of the data center market" (call p.8) and adequate capacity ("We still have room for expansion", call p.11). **Main worry:** the DC share is a verbal range with no trend, and the margin red; at group level DC is about 5% of orders (d), so the holding leans on a small part of the business.
**Next-quarter triggers (1-3, from break_signals):**
1. DC share (`dc_orders`, shared yes): Q3 call gives a DC share of SI order income below 8%, or gives no DC share and no named DC order -> REVIEW; **14-Feb-2027** (regulatory deadline).
2. EBITDA margin (`ebitda_margin`, shared yes): Q3 FY27 margin below 11.0% -> REVIEW; **14-Feb-2027** (regulatory deadline).
3. SI order intake (`order_inflow_book`, shared yes): Q3 SI book-to-bill below 1.0 again (Q2 0.91, call p.6; Q1 1.56 (d, (70.4 - 29.6) / (58.7 - 32.6))) -> REVIEW; **14-Feb-2027** (regulatory deadline).
**Thesis:** status proposed (first cycle). The seat is held for DC electrical supply (MV, LV and building management for Indian and global hyperscalers, all in India per the CEO, call p.9), not for the group. Drivers: (1) DC share of SI orders stays at 8 to 10% or rises (`dc_orders`, n/d, verbal); (2) SI orders recover from the muted Q2 (+5.4%) (`order_inflow_book`, A); (3) capacity stays ahead of demand (`capacity_additions`, n/d, call p.11); (4) SI margin recovery (`ebitda_margin`, R; SI margin 13.7% in Q2 vs 10% in Q1, call p.6). Kill criteria: tier below medium with no dated DC order in two quarters (rule: EXIT); DC share stated below 5% of SI orders; management reporting capacity as a constraint.

### TDPOWERSYS (`cycles/2026Q4/cards/TDPOWERSYS.md`, `TDPOWERSYS.json`)

Checker verdict: **pass** (0 issues; `checks/TDPOWERSYS.json`).

# TD Power Systems (TDPOWERSYS): ai_dc HOLD

**Thesis (one line):** Proposed: TD Power makes the generators that gas-turbine and gas-engine makers fit to power plants, and data-centre captive power is one of the demand sources behind its record order book, so it is held in AI & DC as electrical infrastructure with indirect, unquantified DC exposure.
**Quarter in one line:** Numbers and guidance both moved up: Q2 FY27 revenue from operations Rs 8,413.19 mn vs py 4,524.65 (Q2 FY26), EBITDA margin 20.64% vs guided ~19%, FY27 revenue guidance raised to Rs 2,900-3,000 cr (deck p.30, p.38; transcript p.13); the price, by contrast, is -6.1% since the last rebalance.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All hard checks pass (value vs cut-off, pack s.1): liquidity % of days 94.9153 vs >= 90; Rs 10 lakh as % of average daily traded value 0.0304 vs < 20; Rs 10 lakh as % of least-traded day 0.1462 vs < 50; MF holding 27.0026% vs >= 2.5; default probability 0.0501 vs < 0.2; promoter pledge and total pledge n/a (blank = none reported) vs cut-offs 39.4469 / 17.1442; trading, PTT, ASM, GSM all 1 vs 1. No dedicated review needed. Soft flags only (do not fail the check): change_1m [cutoff -0.03469, got -0.0871]; value_score [cutoff 0.49325, got 0.3266] (workbook fail comment, 02-Dec-2026). PSU check: 1 (not PSU). No override or HOLD-REVIEW banner in the pack.

### KPI marks (electrical_infra; against the company's own guidance and trend)
| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| DC orders (dc_orders) | yes | n/d | not disclosed | no basis: no guidance, no py / pq; searched deck and concall, only qualitative DC mentions, no DC share or value | row Q2 FY27, status not_disclosed |
| Order inflow and book (order_inflow_book) | yes | G | Rs 8,244 mn (Q2 FY27) | py 5,241 (Q2 FY26), +57% (d: 8,244 / 5,241); pq not in deck row, Q1 FY27 inflow Rs 7.34 bn from the Q1 call summary (pack s.4), +12% (d: 8,244 / 7,340); management indicated inflow above Rs 750-800 cr a quarter (news, pack s.5), Q2 is Rs 824 cr (d) | row Q2 FY27, ppt_Nov_2026 p.28 (and p.26) |
| EBITDA margin (ebitda_margin) | yes | G | 20.64% (Q2 FY27); H1 19.94% | guidance "around 19% sustainable" and 19-20% for the next few quarters (guidance_ebitda_margin); py 18.83% (Q2 FY26); pq not disclosed in deck (screener OPM 19% in Q1 FY27, different definition) | row Q2 FY27, ppt p.30; guidance transcript p.13 |
| Capacity (capacity_additions) | yes | n/d | not disclosed | no capacity figure printed; no basis | row Q2 FY27, status not_disclosed |
| Capacity expansion (capacity_expansion) | yes | A | Siemens Energy 2-pole plant targeted calendar Q1 2028 | guidance_siemens_plant_timing: "We are gunning to be ready in calendar Q1 of 2028"; outer limit June 2028; target is not yet due, so neither met nor missed; no py / pq | row Q2 FY27, transcript p.9 |
| Order inflow (order_inflow) | yes | G | Rs 8,244 mn (Q2 FY27); H1 15,585 | py 5,241 (Q2 FY26), +57% (d); same row as order_inflow_book | row Q2 FY27, ppt p.28 |
| Order book (order_book) | yes | A | Rs 23,187 mn (30 Sep 2026) | py and pye not disclosed; Q1 FY27 "manufacturing order book" Rs 22.08 bn (pack s.4 summary), +5% (d: 23,187 / 22,080); only a QoQ comparator on a possibly different basis, so not graded G; Q2 inflow 8,244 vs Q2 revenue from operations 8,413.19 = 0.98x (d) | row 30 Sep 2026, ppt p.26, p.29 |
| Revenue execution (revenue_growth) | yes | G | 85% total income YoY (Q2 FY27) | guidance FY27 Rs 2,900-3,000 cr, raised from Rs 2,600 cr at Q1 (pack s.4); H1 total income 14,815.21 = 51% of Rs 29,000 mn (d); Q2 sales Rs 841 cr vs py 452, pq 640 (+86% YoY (d), +31% QoQ (d: 841 / 640)) | row Q2 FY27, ppt p.30, p.38; quarterly.csv |
| Working capital days (working_capital_days) | yes | n/d | not disclosed | no basis | row Q2 FY27, status not_disclosed |
| Total income (total_income) | no | G | H1 Rs 14,815.21 mn | py 8,294.88 (H1 FY26), +79% (d) | ppt p.30 |
| Revenue from operations (revenue_from_operations) | no | G | Rs 8,413.19 mn (Q2 FY27) | py 4,524.65 (Q2 FY26), +86% (d); pq not disclosed | ppt p.30 |
| Gross profit margin (gross_profit_margin) | no | A | 33.5% (Q2 FY27); H1 34.0% | py 33.4% (Q2 FY26), flat (+0.1 pp (d)); pq not disclosed | ppt p.30 |
| EBITDA (ebitda) | no | G | Rs 1,736.85 mn (Q2 FY27) | py 857.79 (Q2 FY26), +102% (d); pq not disclosed | ppt p.30 |
| Export share of order inflow (export_share_order_inflow) | no | n/d | 90% (H1 FY27); Q2 88% | py not disclosed, no guidance: no basis | ppt p.26 |
| Pending order book (pending_order_book) | no | n/d | Rs 2,300 cr (call, Nov 2026) | no comparator, no guidance: no basis | transcript p.5 |
| Average generator size (average_generator_size) | no | n/d | 92 MW (answer on call) | no comparator; management says it does not track this internally | transcript p.14 |
| Installed units (installed_units) | no | n/d | 8,772 (30 Sep 2026) | no comparator printed | ppt p.24 |
| FY26 total income (fy26_total_income) | no | G | Rs 18,694.59 mn (FY26) | FY25 12,910.80, +45% (d) | ppt p.34 |
| FY26 EBITDA margin (fy26_ebitda_margin) | no | A | 18.3% (FY26) | FY25 18.8%, down 0.5 pp (d) | ppt p.34 |
| FY26 PAT (fy26_pat) | no | G | Rs 2,387.76 mn (FY26) | FY25 1,745.75, +37% (d) | ppt p.34 |

**Balance sheet** (pye = 31-Mar-2026; the deck prints Sep-26 and Mar-26 only)
| KPI (kpi_id) | shared? | Mark | This quarter | Comparator | Source |
|---|---|---|---|---|---|
| Trade receivables (trade_receivables) | no | A | Rs 9,529.25 mn (30 Sep 2026) | pye 7,420.88 (31-Mar-2026), +28% (d); H1 total income grew +79% YoY (d), so receivables grew slower than sales | ppt p.31 |
| Inventories (inventories) | no | A | Rs 5,993.31 mn | pye 5,030.59, +19% (d) | ppt p.31 |
| Borrowings (borrowings) | no | G | nil (printed as dash) | pye 180.96 | ppt p.31 |
| Total equity (total_equity) | no | G | Rs 13,396.04 mn | pye 10,717.64, +25% (d) | ppt p.31 |
| Cash and bank (cash_and_bank) | no | n/d | Rs 4,185.21 mn (d: 2,888.85 + 1,296.36); management says Rs 4.19 bn | status definition_changed: management's figure includes customer advances and preferential share issue money; no py, pq or pye, no guidance | ppt p.31; transcript p.3 |

**Cash flow:** no KPI row (see Data gaps). **Profit (low weight):** PAT in the rows above (G); PAT margin 14.7% (Q2 FY27) vs py 13.2%: G (ppt p.30); Q2 PAT Rs 1,237.47 mn vs py 601.93, +106% (d) (ppt p.30); EPS Rs 3.94 vs py 1.93, pq 2.76 (code_eps_quarter, quarterly.csv 09-Dec-2026): G.

Red marks: 0. Amber: capacity_expansion, order_book, gross_profit_margin, fy26_ebitda_margin, trade_receivables, inventories.

### Guidance and earnings quality
- **Guidance raised, not cut.** FY27 revenue: Q1 FY27 call raised it to Rs 2,600 cr (pack s.4, summary); now "We revised our final guidance for FY27, our final guidance to INR2,900 crores- INR3,000 crores" (transcript p.4; deck p.38). FY28: "we give an initial conservative guidance of INR3,400 crores, INR3,500 crores, with a very, very high likelihood of upward revision" (transcript p.4). EBITDA margin guidance moved from 18-19% (Q1 call summary) to "the margin range to look at would be around 19% sustainable" (transcript p.13). Misses or cuts in the last 4 quarters: none found, but the pack holds only the Q1 and Q2 FY27 guidance.
- **H2 is guided below Q2.** H2 is "between INR725 crores-INR750 crores per quarter" (transcript p.4) against Q2 sales of Rs 841 cr, so the guide implies a quarterly step down of 11-14% (d: 750 / 841, 725 / 841). Management: "We had more customer delivery scheduled in Q2" (transcript p.17). H1 sales Rs 1,481 cr (d: 640 + 841) leaves Rs 1,419-1,519 cr for H2 on the FY27 range (d).
- **Quality of the profit.** Other income Rs 2 cr of PBT Rs 168 cr (1.2% (d)), vs Rs 5 cr py (code rows, quarterly.csv); depreciation Rs 8 cr vs 5 py; tax rate 26.2% (d: 1 - 124 / 168) vs 26.8% py (d: 1 - 60 / 82). No one-off is visible in the lines the pack carries. The mix of the margin gain (price vs mix vs cost) is not given: gross margin 33.5% vs 33.4% py is flat, so the EBITDA margin gain came below gross profit (ppt p.30).
- **Profit vs cash.** No H1 FY27 operating cash flow in the pack. FY26: CFO Rs 129 cr vs net income Rs 239 cr, 0.54x (d); FY25: CFO 40 vs net income 175 (workbook, pack s.1).
- **Net debt direction.** Debt cleared: borrowings nil at 30-Sep-2026 vs 180.96 mn at 31-Mar-2026 (ppt p.31). The company's later figure is used: cash and bank Rs 4,185.21 mn at 30-Sep-2026 (ppt p.31), net cash Rs 418.5 cr (d, borrowings nil; other liabilities not netted). The DB freeze shows cash Rs 498.19 cr at the same date (code_cash_st_investments); the deck number is used. FY-end figure in pack s.C: net cash Rs 125.7 cr at 31-Mar-2026. The QIP (below) closed after the balance-sheet date.
- **Receivables and working capital.** Receivables +28% and inventories +19% since March (marks above); other current liabilities Rs 4,302.68 mn vs 1,902.74 at March (deck p.31 via profile; +126% (d)), which the pack does not split into customer advances. Receivables + inventories - other current liabilities = Rs 11,219.88 mn vs 10,548.73 at March (d), +6% (d).
- **Equity raise.** QIP of Rs 6 bn launched 08-Oct-2026, floor Rs 775.35 (5.6% discount to the previous close); allocation approved 12-Oct-2026 of about 7.74 million shares at Rs 775 (news, pack s.5 and s.8). Separately, the Rs 4.19 bn cash figure includes "preferential share issue money" (transcript p.3, amount not in pack).

### Return since the last rebalance
ai_dc: -6.1% (17-Sep-2026 to 03-Dec-2026), vs benchmark -12.2 pp; contribution -0.37 pp (pack s.3, returns_SCNM_0027.csv). Split: benchmark +6.1 pp (d: -6.1 - (-12.2)), sub-sector -6.6 pp, stock-specific -5.6 pp. Infra lens (not this card's lens): -2.7%, vs benchmark -9.4 pp. Dated events inside the window: QIP priced at a 5.6% discount (08-Oct-2026); Q2 results with the shares up above 9% (13-Nov-2026) (news, pack s.5). **Stock-specific cause: no cause found.** The pack shows no dated event that explains the -5.6 pp; the shares were at an intraday high of Rs 604 on 11-Nov-2026 (news) against a QIP floor of Rs 775.35 on 08-Oct-2026, so most of the fall came between those dates, with no cause stated. Management referred on the call to "a lot of negative news in the media recently about the sustainability of data center demand" (transcript p.4), undated and not tied to the price. Price at 02-Dec-2026: Rs 651.75, 1m -8.7%, 3m -14.0%, 23.9% below the 52-week high (workbook).

### The story
1. **Investment hypothesis.** Management (Nikhil Kumar, Managing Director, transcript p.4): "The first one is data centers is not the only game in town for TDPS." and "We see clear visibility on real projects and real demand up to around 2030". On supply: "Yes, waiting period has not come down." (transcript p.8). Street: SBI Securities Buy, target Rs 732, 14.8% above the price per the news item of 14-Nov-2026 (pack s.8); the workbook shows 2 recommendations, buy ratio 1; Q1 FY27 broker file: Anand Rathi Buy, TP 1751 (pack s.6), on a price scale the pack does not reconcile with Rs 651.75 (possibly pre-split; not checked). No Q2 FY27 broker report in S3. What has to be true: OEM gas-turbine and engine makers keep booking generators into 2028-30; delivery of the Rs 23,187 mn order book on schedule; the Siemens Energy plant ready by calendar Q1 2028 (outer limit June 2028).
2. **Catalysts.** Q3 FY27 results (regulatory deadline 14-Feb-2027; sales guided Rs 725-750 cr); FY27 year-end results (regulatory deadline 30-May-2027); Siemens Energy plant ground-breaking 19-Nov-2026 and progress to calendar Q1 2028 (transcript p.5, p.9); US two-pole generator order of about Rs 1.92 bn with deliveries Aug-2027 to Jan-2028 (news 01-Oct-2026).
3. **Risks, ranked.** (a) Concentration on one gas-turbine maker: "when we have tied up with one of them, the others are not going to come to us" (transcript p.16); the number that would show it: order inflow below the Rs 750 cr a quarter indication. (b) DC demand sustainability: an analyst raised SoftBank cancelling gas-turbine reservations with GE Vernova; management said the market is unchanged (profile break signal, transcript p.15-16); the number: inflow and the OEM waiting period. (c) Execution and margin: new plant costs start before revenue, margin "a small drop" after 19-20% (transcript p.13); the number: EBITDA margin below 19%. (d) Working capital: receivables +28% since March (d).
4. **QS vs our marks.** QS 9.0 (previous 8.0, as of 01-Dec-2026), but only 2 of 6 dimensions scored: news positives 8 (previous 8), news negatives 10 (previous 10); management narrative, call risks, broker opinion and broker risks are NA this quarter (pack s.5). Agree: both point positive. QS rests on news only, so it adds no independent check of the call or broker view.
5. **Bear case the marks do not capture.** The marks are all measured on a quarter with an unusually high revenue (above the H2 guide); orders are booked by OEMs, not by data-centre developers, so DC exposure is one step removed and unquantified; one-OEM dependence; large unquantified capex; and the valuation below. Nothing found in the sources on governance events, auditor changes or regulatory orders (none in QS negatives, pack s.5).

### What the price assumes (context, not marks)
**Valuation method: proposed (awaiting manager approval).** Primary: P/E on the 5-year average EPS and order-book cover; cross-check: EV/EBITDA (TTM) and LTM vs 5-year average EPS; not used: P/E LTM alone, P/B (profile, pack s.C).
- Market cap Rs 20,950.4 cr (02-Dec-2026, workbook). P/E LTM 61.88x; P/E on 5-year average EPS 146.88x (mean FY22-26 EPS 4.4372); LTM EPS Rs 10.83 (04-Dec-2026 DB freeze) is 2.44x the 5-year average; forward P/E 1y / 2y 48.6 / 41.4 (workbook); P/B 19.55; dividend yield 0.15% (screener, 09-Dec-2026).
- EV Rs 20,824.7 cr, EV/EBITDA (TTM Dec-2025 to Sep-2026, Rs 474 cr) 43.93x, using FY-end net cash Rs 125.7 cr (31-Mar-2026). With the company's later net cash of Rs 418.5 cr (deck, 30-Sep-2026) it is 43.3x (d: (20,950.4 - 418.5) / 474). Share count appears to include the QIP shares (d: 20,950.4 cr / Rs 651.75 = 321.5 mn vs share capital 313.71 mn at face value Re 1 plus 7.74 mn QIP shares), while the QIP cash of about Rs 6 bn (news) is in neither net-cash figure; pack does not state this, so treat the EV as indicative.
- Order-book cover: order book Rs 23,187 mn (Rs 2,318.7 cr) is 0.92x of TTM sales Rs 2,513 cr (d: 443 + 589 + 640 + 841), and market cap is 9.0x the order book (d: 20,950.4 / 2,318.7). Needs input per the profile: split-adjusted FY22-FY26 EPS not confirmed; revenue split by segment not in the pack.
- What the numbers ask: at 147x the 5-year average EPS and 62x LTM, does the price assume that the current margin (about 20%) and growth of 20-25% a year (management, transcript p.10, a conservative figure) hold for several years, and that the Siemens plant adds revenue from FY28-29? Is LTM EPS at 2.44x the 5-year average a new base or a peak?
- Shareholding (workbook, 20-Nov-2026 vs 30-Nov-2026): promoter 26.51% (-0.65 pp), MF 27.00% (+1.34 pp), FII 22.66% (-0.19 pp), pledge n/a. The promoter fall is of the size that the QIP dilution would give (d), but the pack does not state the cause.
- Street counts: 2 recommendations, buy ratio 1 (3 months ago 1) (workbook). Workbook FY1 revenue growth estimate 59.1%; the guidance mid-point of Rs 2,950 cr against FY26 revenue Rs 1,856 cr is +59% (d). The street is in line with, not ahead of, guidance (workbook estimate period not stated in pack).

### Data gaps
- No Q2 FY27 S3 concall summary or investor deck: both taken from screener.in raw text (pack gaps); no Q2 FY27 broker report in S3.
- dc_orders, capacity_additions and working_capital_days: not disclosed, marked n/d. The DC share of orders or revenue is not given ("a certain proportion", transcript p.4).
- Q1 FY27 deck values (pq) are not printed in the Q2 deck for revenue, EBITDA, PAT, order inflow and order book; pq comparisons use the Q1 call summary or screener quarterly rows where stated. py for order book, export share and balance-sheet lines: not disclosed.
- pledge: stock_master blank (none reported). No H1 FY27 operating cash flow. Capex of the Siemens plant, preferential issue size and the post-QIP share count: not in the pack.
- Segment revenue split not in the pack (order book split only). QS dimensions MGS, RSS, BOS, BRS are NA this quarter.

## Lens: ai_dc
**Role:** held (start weight 6.01%). **Sub-sector:** electrical_infra (review group electrical_dc).
**Theme fit:** AI & DC: tier medium (proposed; see caveat), grades concall B / PPT B / broker D / news B.
- Concall B: "Of course, a certain proportion is going to data centers" (transcript Nov 2026 call, Q2 FY27, p.4; speaker Nikhil Kumar, MD): DC named, no share given.
- PPT B: "Secured large-volume serial-production orders from leading global OEMs for data-centre applications & distributed power applications, 13.8 kV." (ppt_Nov_2026, Q2 FY27, p.27): DC named as an order application, no number or customer.
- Broker D: no Q2 FY27 broker report; nothing to quote.
- News B: "The company's management confirms no slowdown in data-centre-linked orders" (news theme dated 01-Dec-2026, pack s.8): named, no number.
- Caveat for the manager: DC exposure is indirect (generators sold to turbine and engine makers) and its share is not disclosed. No grade reaches A. The medium tier rests on named DC orders in the Q2 deck, which is not evidence of recurring named orders each quarter; read strictly this could be low. Either way the holding stands: the rule allows a low-tier name with a dated DC order in the last 2 quarters, and the deck of 12-Nov-2026 is one. Tier is for the manager to confirm.
**Rule result:** HOLD because no core KPI is R (the two measurable core KPIs, order_inflow_book and ebitda_margin, are G; dc_orders and capacity_additions are n/d), no hard check fails, and the tier rests on B-grade evidence, not C/D only (first cycle, so no fall in tier to test). **Call: HOLD**
**Why:** orders, revenue and margin all beat the company's own trend and guidance, and DC demand is named in the deck and on the call. **Main worry:** DC exposure is unquantified and one step removed, and the price is 147x the 5-year average EPS (context only).
**Next-quarter triggers (from break_signals):**
1. Q3 FY27 sales below Rs 725 cr (the low end of the H2 per-quarter guide), or the FY27 revenue guidance of Rs 2,900-3,000 cr cut; KPI revenue_growth; shared: yes; Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. EBITDA margin below 19% (the guided "sustainable" level); KPI ebitda_margin; shared: yes; Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> REVIEW.
3. Trade receivables at 31-Mar-2027 growing faster than FY27 revenue over FY26 (31-Mar-2026 base Rs 7,420.88 mn); KPI trade_receivables; shared: no; FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
**Thesis:** proposed (first cycle). Drivers: (1) order inflow and book, Rs 8,244 mn in Q2 FY27 and Rs 23,187 mn book (order_inflow_book); (2) EBITDA margin at or above 19% (ebitda_margin); (3) delivery against FY27 revenue guidance of Rs 2,900-3,000 cr (revenue_growth); (4) Siemens Energy plant ready by calendar Q1 2028 (capacity_expansion). Kill criteria: two core KPIs R; FY27 guidance cut or withdrawn together with a second weak quarter on a core KPI; DC evidence falling to grade C/D in both the deck and the call with no dated DC order in two quarters; a gas-turbine OEM cutting reservations that management confirms reach TD Power; governance event.

