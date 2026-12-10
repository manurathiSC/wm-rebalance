# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `cement`, Q2FY27 (cycle 2026Q4)

Built 2026-12-10 by `rebal.py subsector-pack` from frozen files. Sub-sectors: cement. Holdings in this group: ULTRACEMCO. Universe names: 14.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| cement | 1 | NUVOCO | eligible | 60.5 | True |  |
| cement | 2 | GRASIM | eligible | 59.6 | True |  |
| cement | 3 | SHREECEM | eligible | 59.3 | False |  |
| cement | 4 | JSWCEMENT | eligible | 53.1 | False |  |
| cement | 5 | STARCEMENT | override | 49.5 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| cement | 6 | JKCEMENT | eligible | 48.5 | False |  |
| cement | 7 | JKLAKSHMI | eligible | 47.3 | False |  |
| cement | 8 | AMBUJACEM | eligible | 46.7 | False |  |
| cement | 9 | BIRLACORPN | eligible | 46.2 | False |  |
| cement | 10 | DALBHARAT | eligible | 44.0 | False |  |
| cement | 11 | INDIACEM | eligible | 43.8 | False |  |
| cement | 12 | ACC | eligible | 43.1 | False |  |
| cement | 13 | RAMCOCEM | eligible | 38.3 | False |  |

## 2. Sub-sector `cement`: Cement

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `sales_volume` (shared): Volume growth: MT sold YoY; vs industry growth
- `capacity_utilisation` (shared): Capacity utilisation: %
- `ebitda_per_tonne` (shared): EBITDA per tonne: Rs/t vs the previous year and the company's target
- `realisation_cost_per_tonne` (shared): Realisation and cost per tonne: price per tonne; power and fuel cost per tonne
- `capacity_additions` (shared): Capacity additions: MTPA added vs plan; acquisitions integrated
- `net_debt` (shared): Net debt: net debt trend through the capex cycle

Nudge questions: Is volume share gained by price cuts (EBITDA/t falls) or by new capacity (EBITDA/t holds)? | Consolidation: acquisitions inflate volume growth; use like-for-like where disclosed.

Macro indicators listed: core-sector cement production index (monthly); cement price channel checks (broker); pet coke and coal prices

### Sub-sector note (`config/subsector_notes/infra/cement.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Cement

Portfolio: Infra (SCTR_0005). Sub-sector id: `cement`. Cycle: 2026Q4 (setup quarter). Business type: commodity_converter. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (14): ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, GRASIM, INDIACEM, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO. Held in Infra: ULTRACEMCO. Approved profiles: ULTRACEMCO.

## 1. What it is and how it makes money
Convert limestone, coal or pet coke and power into cement and sell by the tonne. Profit is EBITDA per tonne x volume, so realisation and cost per tonne matter more than revenue. Source: LEARN_infra_analysis.md 3.13; profile ULTRACEMCO.

## 2. The KPIs that matter, and why
- Volume growth vs industry (config; UltraTech `consolidated_volume`).
- Capacity utilisation (config; `capacity_utilisation`).
- EBITDA per tonne vs the same quarter last year (config; `op_ebitda_ebitda_per_t`).
- Realisation and cost per tonne: power, fuel, freight (config; `grey_realisation`, `grey_fuel_cost_per_t`).
- Capacity additions and net debt through the capex cycle (config; `consolidated_net_debt`).

## 3. The cycle
- Drivers and phase reading: Housing and infra demand, regional price discipline, fuel costs, new capacity. Phase read (proposed): compare EBITDA per tonne to the same quarter last year (Q2 is seasonally weakest) and to the company's nine-quarter range, not quarter on quarter. Is volume share gained by price cuts (EBITDA/t falls) or by new capacity (EBITDA/t holds)? (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `commodity_converter`).
- Cross-check: EV per tonne of capacity; P/E on 5-year average EPS (default). The sector config proposes the opt-in metrics `pe_on_5y_avg_eps` and `ltm_vs_5y_avg_eps` for cement (2026-12-09; manager to confirm).
- What not to use, and why: P/E LTM alone (flatters at a margin peak) (default).
- Adjustment from the default: Default kept; EV per tonne is useful here because capacity is disclosed.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet. Left out of the ranges: GRASIM (holding company, valued in parts; design 7a).
  - EV/EBITDA (TTM): 8.78x to 47.47x, median 18.81x, n=11 (ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, JKCEMENT, JKLAKSHMI, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)
  - P/E on 5-year average EPS: 15.49x to 142.70x, median 49.91x, n=10 (BIRLACORPN, DALBHARAT, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)
  - P/B: 0.86x to 6.05x, median 1.69x, n=13 (ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, INDIACEM, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)
  - P/E (LTM): 12.60x to 73.07x, median 31.90x, n=13 (ACC, AMBUJACEM, BIRLACORPN, DALBHARAT, INDIACEM, JKCEMENT, JKLAKSHMI, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, STARCEMENT, ULTRACEMCO)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Volume growth vs industry; (2) EBITDA per tonne vs same quarter last year; (3) Cost per tonne trend; (4) Net debt / EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; Grasim is `agent_review` and is a holding-company case (SOTP, no single group P/E, overlay).

## 6. Red flags and traps
- Quarter-on-quarter comparisons.
- Acquisitions inside YoY growth (use like-for-like).
- New businesses blurring cement EBITDA per tonne (LEARN 3.13).
- Grasim-type holding companies.

## 7. Hypothesis template
> [Cement maker] grows volume [x]% against the industry's [y]% while holding EBITDA per tonne at Rs [z] (same quarter last year); value assumes [EBITDA/t target] and EV/EBITDA of [m]x. It breaks if volume share is bought with lower EBITDA per tonne, or fuel costs rise without price increases. (LEARN 3.13 frame)

## 8. Macro to watch
- Core-sector cement production index (Office of the Economic Adviser, DPIIT, monthly)
- Cement price channel checks (broker notes; name the source)
- Pet coke and coal prices (Argus/Platts or equivalent; name the publisher)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- UltraTech EBITDA per tonne Rs 974 in Q2 FY27 vs Rs 909 a year ago; target Rs 1,400 by Mar-28 (LEARN 3.13; evidence file).
- Sub-sector median RoE 8.1%, P/B 1.91x (LEARN section 2).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (14) and peer table of the shared KPIs (`cement/peer_table.csv`, 78 rows)

Members: ULTRACEMCO (held); ACC (eligible); AMBUJACEM (eligible); BIRLACORPN (eligible); DALBHARAT (eligible); GRASIM (eligible); INDIACEM (eligible); JKCEMENT (eligible); JKLAKSHMI (eligible); JSWCEMENT (eligible); NUVOCO (eligible); RAMCOCEM (eligible); SHREECEM (eligible); STARCEMENT (override)

**Banners (print each, unchanged, on every line that mentions the name):**

- STARCEMENT: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

**capacity_additions**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | Q2FY27 | 4.6 | mtpa | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-19 | ok | Grey capacity commissioned in Q2; total 210.1 mtpa (p.3); FY27 plan 16.3 mtpa (p.14) |
| AMBUJACEM | eligible | Q2 FY27 | 4.6 | MTPA | not stated |  | AMBUJACEM/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-29 | ok | Commissioned in Q2 FY27 (Dahej, Salai Banwa, Kalamboli per p.18); no acquisition integrated in deck |
| BIRLACORPN | eligible | Q2 FY27 | 6.2 | Mn tons | not stated |  | BIRLACORPN/broker/Q2FY27/Main_BIRLACORPN_Q2FY27_d205ef3: p.2 | 2026-11-03 | ok | incremental capacity scheduled for commissioning by FY29; concall Plan prints 6.5 mn tons for FY28/F |
| DALBHARAT | eligible | Q2 FY27 | 17.2 | MnTPA | not stated |  | DALBHARAT/screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10-26 | ok | Cement capacity in expansion pipeline (total of projects on p17); clinker 10.5 MnTPA |
| GRASIM | eligible | Q2 FY27 | 4.6 | MTPA | not stated |  | GRASIM/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-13 | ok | grey cement capacity added in the quarter, cement business; aim 242.9 mtpa by exit Mar-28 (p.9) |
| INDIACEM | eligible | FY28 (plan) | 3.10 | MTPA | not stated |  | INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-17 | definition_changed | Planned new capacity FY25 to FY28 (not Q2 additions); deck p.6 says expansion of 2.8 Mtpa |
| JKCEMENT | eligible | Q2 FY27 | 6 lakh MT | MT | not stated |  | JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-24 | ok | Wall putty plant at Nathdwara, commissioned 12 Aug 2026; grey capacity 32.3 MTPA at 31 Mar 2026 (p.6 |
| JKLAKSHMI | eligible |  |  |  |  |  |  |  | not_disclosed | searched deck and concall; no Q2 FY27 addition printed; capacity 18.0 MTPA for FY26 and FY27 |
| JSWCEMENT | eligible | Q2 FY27 | 1.0 | MTPA | not stated |  | JSWCEMENT/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-11 | ok | Cement grinding at Nagaur, commissioned 6 Oct 2026; Nagaur total grinding 3.5 MTPA; 2.5 MTPA grindin |
| NUVOCO | eligible | Q2 FY27 | 2 | MMTPA | not stated |  | NUVOCO/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-22 | ok | 2 MMTPA grinding unit at Surat commissioned in Q2 FY27 (6 MMTPA in total per p.5 note 1) |
| RAMCOCEM | eligible | Q2 FY27 | 0.73 | MTPA | not stated |  | RAMCOCEM/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-05 | ok | Jayanthipuram debottlenecking in 2QFY27; company plans about 31 MTPA by Mar-27 |
| SHREECEM | eligible | Q2 FY27 | 3 | mtpa | not stated |  | SHREECEM/broker/Q2FY27/Main_SHREECEM_Q2FY27_1f344925db3: p.1 | 2026-10-26 | ok | 3 mtpa commissioned at Union Cement, UAE, total 7 mtpa; 80 mtpa target in 2-3 years; plan variance n |
| STARCEMENT | override (banner) | Q2 FY27 | 2.0 | MTPA | not stated |  | STARCEMENT/screener/Q2FY27/ppt_Dec_2026.txt: p.5 | 2026-12-07 | ok | Cachar GU cement capacity added Feb'26, printed as MPTA; Nimbol and Jhajjar cement 3.0 each planned  |

**capacity_utilisation**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | Q2FY27 | 71% | % | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | ok | Capacity utilisation; 66% a year earlier per call summary |
| AMBUJACEM | eligible | Q2 FY27 | 61%-62% | % | not stated |  | AMBUJACEM/concall/Q2FY27/Plan_AMBUJACEM_Q2FY27_6aeaa922 | 2026-11-03 | ok | Exit utilisation in Q2 as stated on call (about 75% by FY27 end); deck prints no utilisation figure |
| BIRLACORPN | eligible | Q2 FY27 | 85% | % | not stated |  | BIRLACORPN/broker/Q2FY27/Main_BIRLACORPN_Q2FY27_d205ef3: p.1 | 2026-11-03 | ok | p.2 text also prints 85% |
| DALBHARAT | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | Company-level utilisation not printed; concall gives only Rewa target of 35% to 40% by end FY27 (sin |
| GRASIM | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no cement utilisation printed |
| INDIACEM | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-17 | not_disclosed | Searched deck; no utilisation figure printed. Concall utilisation figures are UltraTech's and not us |
| JKCEMENT | eligible | Q2 FY27 | 67% | % | standalone |  | JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | definition_changed | Nimbahera plant cement utilisation only (clinker 95%); company-wide utilisation not printed |
| JKLAKSHMI | eligible | Q2 FY27 | 62% | % | not stated |  | JKLAKSHMI/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-04 | ok | total annual cement capacity 18.0 MT |
| JSWCEMENT | eligible | Q2 FY27 | 75% | % | not stated |  | JSWCEMENT/screener/Q2FY27/ppt_Nov_2026.txt: p.25 | 2026-11-11 | definition_changed | North region utilisation only (Q1 FY27 55%); company-wide utilisation not printed |
| NUVOCO | eligible | Q2 FY27 |  | % |  |  |  |  | not_disclosed | no company-level utilisation printed; Plan file gives Surat plant only (50% to 60% in Q4) |
| RAMCOCEM | eligible | Q2 FY27 | 72% | % | not stated |  | RAMCOCEM/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | ok | Cement capacity utilisation, 2QFY27 |
| SHREECEM | eligible | Q2 FY27 | 49 | % | not stated |  | SHREECEM/broker/Q2FY27/Main_SHREECEM_Q2FY27_1f344925db3: p.3 | 2026-10-26 | ok | Capacity utilisation (%), Q2FY27 column (Q1FY27 60, Q2FY26 46) |
| STARCEMENT | override (banner) | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no utilisation figure |

**ebitda_per_tonne**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | Q2FY27 | 974 | Rs/t | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | ok | Copied from K05; +Rs 60 YoY; call reaffirms Rs 1,400 exit-March 2028 target (no page) |
| AMBUJACEM | eligible | Q2 FY27 | 770 | Rs/t | consolidated |  | AMBUJACEM/screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-10-29 | ok | Q2 FY26 1,061 printed on same page; no FY27 EBITDA/t target in deck |
| BIRLACORPN | eligible | Q2 FY27 | 502 | Rs per tonne | not stated |  | BIRLACORPN/broker/Q2FY27/Main_BIRLACORPN_Q2FY27_d205ef3: p.4 | 2026-11-03 | ok | down 30% YoY per same table |
| DALBHARAT | eligible | Q2 FY27 | 698 | Rs/t | not stated |  | DALBHARAT/screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-26 | ok | Same item as profile ebitda_per_t (copied) |
| GRASIM | eligible | Q2 FY27 | 974 | Rs/t | not stated |  | GRASIM/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | ok | same as profile kpi cement_ebitda_per_t |
| INDIACEM | eligible | Q2 FY27 | 510 | Rs/t | not stated |  | INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-17 | ok | Same item as profile kpi operating_ebitda_per_t; Rs 177/t YoY on same page |
| JKCEMENT | eligible | Q2 FY27 | 852 | Rs/t | standalone |  | JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt: p.23 | 2026-10-24 | ok | EBITDA per tonne, standalone; also on p.12 |
| JKLAKSHMI | eligible | Q2 FY27 | 517 | Rs/t | not stated |  | JKLAKSHMI/screener/Q2FY27/ppt_Nov_2026.txt: p.24 | 2026-11-04 | ok | Q2 FY26 732 on same page |
| JSWCEMENT | eligible | Q2 FY27 | 708 | Rs/t | not stated |  | JSWCEMENT/screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-11 | ok | Copied from op_ebitda_per_t (same item) |
| NUVOCO | eligible | Q2 FY27 |  | Rs/t |  |  |  |  | not_disclosed | EBITDA per tonne not printed; not computed |
| RAMCOCEM | eligible | Q2 FY27 | 669 | Rs/t | not stated |  | RAMCOCEM/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-05 | ok | EBITDA per ton, 2QFY27 chart |
| SHREECEM | eligible | Q2 FY27 | 912 | Rs/t | not stated |  | SHREECEM/broker/Q2FY27/Main_SHREECEM_Q2FY27_1f344925db3: p.3 | 2026-10-26 | ok | Same item as profile ebitda_per_t; YoY (15.3)% as printed; no company target in pack |
| STARCEMENT | override (banner) | Q2 FY27 | 1,372 | Rs/t | not stated |  | STARCEMENT/screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-07 | ok | same item as profile kpi ebitda_per_t; copied |

**net_debt**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | Q2FY27 | 23,536 | Rs cr | consolidated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.33 | 2026-10-19 | ok | Net debt consolidated at 30 Sep 2026; Mar-26 consolidated 16,620; FY-end DB figure not in pack |
| AMBUJACEM | eligible | Q2 FY27 |  |  |  |  | AMBUJACEM/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-10-29 | not_disclosed | Net debt not printed; p.26 says continue to remain debt free; borrowings 55 Cr and cash 1,070 Cr at  |
| BIRLACORPN | eligible | 30.09.2026 | 2,432 | INR cr | consolidated |  | BIRLACORPN/broker/Q2FY27/Main_BIRLACORPN_Q2FY27_d205ef3: p.3 | 2026-11-03 | ok | Jun-26 was Rs 2,400 Cr |
| DALBHARAT | eligible | 30 Sep 2026 | 5,722 | Rs cr | not stated |  | DALBHARAT/screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-26 | ok | Gross debt 9,582 Rs cr; cash includes IEX value of Rs 1,031 cr (p28 note) |
| GRASIM | eligible | Q2 FY27 | 45,756 | Rs cr | consolidated |  | GRASIM/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11-13 | ok | balance sheet 30 Sep 2026, excluding financial services borrowings; standalone 7,316 (p.41); Mar-26  |
| INDIACEM | eligible | 30-Sep-26 | 1,591 | Rs cr | consolidated |  | INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt: p.19 | 2026-10-17 | ok | Mar-26 1,271 printed on same page |
| JKCEMENT | eligible | 30 Sep 2026 | 4,571 | Rs cr | not stated |  | JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-24 | ok | 31 Mar 2026: 3,370 |
| JKLAKSHMI | eligible | 30 Sep 2026 | 2,027 | Rs cr | not stated |  | JKLAKSHMI/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-04 | ok | 31 Mar 2026: 1,266 |
| JSWCEMENT | eligible | 30 Sep 2026 | 4,287 | Rs cr | consolidated |  | JSWCEMENT/screener/Q2FY27/ppt_Nov_2026.txt: p.33 | 2026-11-11 | ok |  |
| NUVOCO | eligible | Q2 FY27 | 5,000 | INR cr | not stated |  | NUVOCO/concall/Q2FY27/Neg_NUVOCO_Q2FY27_6ae411a261c4c8f | 2026-10-29 | ok | printed as risen above INR5,000 crores (lower bound, not exact); about INR4,500 crores in March |
| RAMCOCEM | eligible | 30 Sep 2026 | 3,921.37 | Rs cr | not stated |  | RAMCOCEM/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-05 | ok | Total borrowings less cash and cash equivalents |
| SHREECEM | eligible | Q2 FY27 | 8,168 | INR cr | consolidated |  | SHREECEM/concall/Q2FY27/Pos_SHREECEM_Q2FY27_6ae411a661c | 2026-10-29 | ok | This is NET CASH (consolidated net cash of INR8,168 crores), not net debt; concall, not PPT; balance |
| STARCEMENT | override (banner) | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no net debt figure |

**realisation_cost_per_tonne**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | Q2FY27 | 5,176 | Rs/t | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-19 | ok | Realisation, grey domestic; fuel 1,030 (p.25) and power 337 (p.26) Rs/t are the cost lines |
| AMBUJACEM | eligible | Q2 FY27 | 1,463 | Rs/t | consolidated |  | AMBUJACEM/screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-10-29 | ok | Power and fuel per tonne; realisation per tonne not printed (NSP Rs 255 per bag, p.17) |
| BIRLACORPN | eligible | Q2 FY27 | 5320 | Rs per tonne | not stated |  | BIRLACORPN/broker/Q2FY27/Main_BIRLACORPN_Q2FY27_d205ef3: p.4 | 2026-11-03 | ok | value is blended realisation; same page: cost/tonne 4819, power and fuel/tonne 1115 |
| DALBHARAT | eligible | Q2 FY27 | 5,042 | Rs/t | not stated |  | DALBHARAT/screener/Q2FY27/ppt_Oct_2026.txt: p.22 | 2026-10-26 | ok | NSR per tonne; power and fuel cost per tonne is 1,224 (p24, profile pf_cost_per_t) |
| GRASIM | eligible | Q2 FY27 | 5,176 | Rs/t | not stated |  | GRASIM/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-13 | ok | cement realisation only; cost per tonne and power and fuel cost per tonne not printed (lower power c |
| INDIACEM | eligible | Q2 FY27 | 3,798 | Rs/t | not stated |  | INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-17 | ok | Net realisation per tonne; power 527 Rs/t (p.13) and fuel 1,143 Rs/t (p.12) also printed |
| JKCEMENT | eligible | Q2 FY27 | 4,963 | Rs/t | standalone |  | JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | ok | Grey net sales realisation; power and fuel cost per tonne is 857 Rs/MT on p.20 (not combined here) |
| JKLAKSHMI | eligible | Q2 FY27 | 4885 | Rs/MT | not stated |  | JKLAKSHMI/screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11-04 | ok | realisation only; cost per tonne not printed |
| JSWCEMENT | eligible | Q2 FY27 | 4,781 | Rs/t | not stated |  | JSWCEMENT/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-11 | definition_changed | Cement realisation only (p.26). Raw material plus power and fuel combined 2,084 Rs/t on p.27; the sp |
| NUVOCO | eligible | Q2 FY27 |  | Rs/t |  |  |  |  | not_disclosed | price and power-and-fuel cost per tonne not printed; only changes are given |
| RAMCOCEM | eligible | Q2 FY27 | 1,397 | Rs/t | not stated |  | RAMCOCEM/screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-05 | ok | Power and fuel cost per tonne only; realisation per tonne not printed as a number |
| SHREECEM | eligible | Q2 FY27 | 5,486 | Rs/tn | not stated |  | SHREECEM/broker/Q2FY27/Main_SHREECEM_Q2FY27_1f344925db3: p.3 | 2026-10-26 | ok | Blended realisation; power and fuel cost 1,747 Rs/tn on the same page |
| STARCEMENT | override (banner) | Q2 FY27 | 1,384 | INR/ton | not stated |  | STARCEMENT/screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-07 | ok | power and fuel cost per ton only; no realisation per ton level printed; chart column order inferred |

**sales_volume**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | Q2FY27 | 12.9% | % | consolidated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-19 | ok | Consolidated volume growth YoY; grey domestic +13.8%; call summary gives industry growth about 10% ( |
| AMBUJACEM | eligible | Q2 FY27 | 16.5 | MnT | consolidated |  | AMBUJACEM/screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-10-29 | ok | H1 FY27 33.6 MnT printed on same page, not used |
| BIRLACORPN | eligible | Q2 FY27 | 7% | % | not stated |  | BIRLACORPN/broker/Q2FY27/Main_BIRLACORPN_Q2FY27_d205ef3: p.2 | 2026-11-03 | ok | YoY volume growth; not the same item as cement_volume (mt); industry growth not printed |
| DALBHARAT | eligible | Q2 FY27 | 3% | % | not stated |  | DALBHARAT/screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-26 | ok | Volume growth YoY as printed; concall summary also says volumes rose 3% |
| GRASIM | eligible | Q2 FY27 | 12.9% | % | not stated |  | GRASIM/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-13 | ok | cement total sales volume growth YoY (level 38.2 MnT, see cement_volume); industry growth not printe |
| INDIACEM | eligible | Q2 FY27 | 16.2% | % | not stated |  | INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-17 | ok | Domestic cement volume growth YoY (growth, not the volume level in domestic_volume) |
| JKCEMENT | eligible | Q2 FY27 | 19% | % | not stated |  | JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-24 | ok | Combined grey and white volume YoY as printed under Combined on p.14; grey standalone +21% on p.12 |
| JKLAKSHMI | eligible | Q2 FY27 | 5% | % | not stated |  | JKLAKSHMI/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-04 | ok | YoY volume growth; QoQ -17% on same page |
| JSWCEMENT | eligible | Q2 FY27 | 26.1% | % | not stated |  | JSWCEMENT/screener/Q2FY27/ppt_Nov_2026.txt: p.24 | 2026-11-11 | ok | Total volume sold growth YoY (cement +39.5%, GGBS +6.5%); industry growth not printed |
| NUVOCO | eligible | Q2 FY27 | 9% | % | not stated |  | NUVOCO/screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-22 | ok | volume growth YoY per p.7 text; MMT level is in volume_mmt |
| RAMCOCEM | eligible | Q2 FY27 | 9% | % | not stated |  | RAMCOCEM/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-05 | ok | Sale volume growth YoY as printed in text; cement sales chart shows +8% (p6) |
| SHREECEM | eligible | Q2 FY27 | 17.8% | % | not stated |  | SHREECEM/broker/Q2FY27/Main_SHREECEM_Q2FY27_1f344925db3: p.1 | 2026-10-26 | ok | Domestic sales volume up 17.8% YoY; industry growth estimated at 7-10% (concall, broker p.2) |
| STARCEMENT | override (banner) | Q2 FY27 | 2% | % | not stated |  | STARCEMENT/screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-07 | ok | cement and clinker sales YoY as printed; cement-only growth 4.7% on page 7 |

### Workbook 2: peer quarterly P&L (`cement/peer_pnl.csv`, 112 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | 19607.0 | 21830.0 | 25799.0 | 24648.0 | 23295.0 | +18.8% |
| ACC | eligible | 6005.0 | 6483.0 | 7146.0 | 5808.0 | 5689.0 | -5.3% |
| AMBUJACEM | eligible | 9175.0 | 10277.0 | 10916.0 | 9500.0 | 9197.0 | +0.2% |
| BIRLACORPN | eligible | 2207.0 | 2159.0 | 2836.0 | 2646.0 | 2415.0 | +9.4% |
| DALBHARAT | eligible | 3417.0 | 3506.0 | 4245.0 | 3890.0 | 3563.0 | +4.3% |
| GRASIM | eligible | 39900.0 | 44312.0 | 51101.0 | 48716.0 | 50105.0 | +25.6% |
| INDIACEM | eligible | 1117.0 | 1114.0 | 1229.0 | 1019.0 | 1142.0 | +2.2% |
| JKCEMENT | eligible | 3019.0 | 3463.0 | 3888.0 | 4032.0 | 3733.0 | +23.7% |
| JKLAKSHMI | eligible | 1532.0 | 1588.0 | 1902.0 | 1905.0 | 1617.0 | +5.5% |
| JSWCEMENT | eligible | 1436.0 | 1621.0 | 1895.0 | 1896.0 | 1912.0 | +33.1% |
| NUVOCO | eligible | 2458.0 | 2701.0 | 3307.0 | 3129.0 | 2790.0 | +13.5% |
| RAMCOCEM | eligible | 2239.0 | 2106.0 | 2610.0 | 2273.0 | 2463.0 | +10.0% |
| SHREECEM | eligible | 4761.0 | 4801.0 | 6101.0 | 6233.0 | 5897.0 | +23.9% |
| STARCEMENT | override | 811.0 | 880.0 | 1174.0 | 943.0 | 831.0 | +2.5% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | 15.8 | 17.9 | 21.7 | 20.3 | 16.0 | +0.2 |
| ACC | eligible | 14.1 | 10.8 | 8.8 | 7.9 | 7.0 | -7.1 |
| AMBUJACEM | eligible | 19.2 | 13.2 | 13.4 | 16.7 | 13.8 | -5.4 |
| BIRLACORPN | eligible | 13.8 | 13.6 | 18.0 | 12.9 | 9.4 | -4.4 |
| DALBHARAT | eligible | 20.4 | 17.2 | 21.2 | 20.7 | 13.8 | -6.6 |
| GRASIM | eligible | 19.2 | 20.0 | 21.3 | 22.9 | 19.4 | +0.2 |
| INDIACEM | eligible | 7.3 | 7.1 | 12.4 | 15.3 | 12.6 | +5.3 |
| JKCEMENT | eligible | 14.8 | 16.1 | 17.5 | 16.1 | 13.6 | -1.2 |
| JKLAKSHMI | eligible | 13.6 | 12.9 | 14.5 | 13.6 | 9.5 | -4.1 |
| JSWCEMENT | eligible | 18.7 | 17.6 | 19.3 | 15.8 | 14.5 | -4.2 |
| NUVOCO | eligible | 14.9 | 14.2 | 17.8 | 18.2 | 14.6 | -0.3 |
| RAMCOCEM | eligible | 17.3 | 13.3 | 14.2 | 13.5 | 13.2 | -4.1 |
| SHREECEM | eligible | 20.5 | 19.7 | 22.7 | 20.4 | 17.2 | -3.3 |
| STARCEMENT | override | 23.4 | 23.0 | 26.8 | 20.6 | 18.4 | -5.0 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | 1238.0 | 1729.0 | 3000.0 | 2604.0 | 1501.0 | +21.2% |
| ACC | eligible | 1119.0 | 404.0 | 238.0 | 147.0 | 93.0 | -91.7% |
| AMBUJACEM | eligible | 2336.0 | 403.0 | 1857.0 | 660.0 | 236.0 | -89.9% |
| BIRLACORPN | eligible | 90.0 | 53.0 | 295.0 | 116.0 | 37.0 | -58.9% |
| DALBHARAT | eligible | 239.0 | 128.0 | 394.0 | 192.0 | -205.0 | -185.8% |
| GRASIM | eligible | 1498.0 | 2233.0 | 3684.0 | 3846.0 | 1029.0 | -31.3% |
| INDIACEM | eligible | 9.0 | -3.0 | 60.0 | 27.0 | 39.0 | +333.3% |
| JKCEMENT | eligible | 159.0 | 174.0 | 331.0 | 275.0 | 169.0 | +6.3% |
| JKLAKSHMI | eligible | 81.0 | 57.0 | 125.0 | 108.0 | 20.0 | -75.3% |
| JSWCEMENT | eligible | 75.0 | 131.0 | 362.0 | 153.0 | 78.0 | +4.0% |
| NUVOCO | eligible | 36.0 | 49.0 | 141.0 | 160.0 | 65.0 | +80.6% |
| RAMCOCEM | eligible | 78.0 | 386.0 | 151.0 | 31.0 | 40.0 | -48.7% |
| SHREECEM | eligible | 310.0 | 268.0 | 528.0 | 531.0 | 263.0 | -15.2% |
| STARCEMENT | override | 71.0 | 74.0 | 147.0 | 74.0 | 40.0 | -43.7% |

### Workbook 3: valuation (`cement/valuation.csv`, 187 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | 376902.6 | 21.62 | 42.824 | 55.47 | 1.297 | 4.9189 | 1.96 | 17442.3 | 394344.9 | 18244.0 | 19.6698 |
| ACC | eligible | 23524.1 | 12.36 | 26.6574 | n/m out | n/m out | 1.1447 | n/m out | -109.0 | 23415.1 | 1894.8 | 19.6698 |
| AMBUJACEM | eligible | 97653.3 | 34.37 | 33.7052 | n/m out | n/m out | 1.6455 | n/m out | -1887.1 | 95766.2 | 2786.2 | 19.6698 |
| BIRLACORPN | eligible | 6311.4 | 8.78 | 12.6041 | 17.76 | 1.427 | 0.857 | 1.52 | 1739.1 | 8050.4 | 916.5 | 19.6698 |
| DALBHARAT | eligible | 28082.4 | 17.64 | 57.4282 | 26.72 | 1.003 | 1.562 | n/m out | 2051.0 | 30133.4 | 1708.0 | 19.6698 |
| GRASIM | eligible | 219709.6 out | 10.39 out | 44.7824 out | 35.6 out | 0.794 out | 2.1234 out | 0.32 out | 202134.8 out | 421844.4 out | 40618.0 out | 19.6698 out |
| INDIACEM | eligible | 9750.9 | n/m out | 73.0729 | n/m out | n/m out | 0.9631 | n/m out | 1186.4 | 10937.3 | n/m out | 19.6698 |
| JKCEMENT | eligible | 42570.9 | 28.23 | 45.0229 | 56.76 | 1.325 | 6.0494 | n/m out | 4792.3 | 47363.2 | 1677.9 | 19.6698 |
| JKLAKSHMI | eligible | 6585.9 | 11.63 | 21.2756 | 15.49 | 0.773 | 1.6949 | n/m out | 1184.6 | 7770.5 | 667.9 | 19.6698 |
| JSWCEMENT | eligible | 17744.3 | n/m out | 23.3659 | 142.7 | 6.416 | 2.7089 | n/m out | 3869.3 | 21613.6 | n/m out | 19.6698 |
| NUVOCO | eligible | 13130.8 | 18.81 | 31.6559 | 75.09 | 2.645 | 1.4055 | n/m out | 4312.6 | 17443.5 | 927.5 | 19.6698 |
| RAMCOCEM | eligible | 19394.9 | 33.16 | 31.9026 | 46.34 | 0.338 | 2.3963 | n/m out | 3461.2 | 22856.0 | 689.3 | 19.6698 |
| SHREECEM | eligible | 94477.4 | 47.47 | 59.6675 | 53.48 | 0.896 | 4.0605 | n/m out | -7156.9 | 87320.6 | 1839.3 | 19.6698 |
| STARCEMENT | override | 7047.3 | 12.97 | 20.8404 | 25.95 | 1.245 | 2.2083 | n/m out | 290.4 | 7337.7 | 565.7 | 19.6698 |
| **min** | | 6311.4 | 8.78 | 12.6 | 15.49 | 0.34 | 0.86 | 1.52 | -7156.9 | 7337.7 | 565.7 | 19.67 |
| **median** | | 19394.9 | 18.81 | 31.9 | 49.91 | 1.27 | 1.69 | 1.74 | 1739.1 | 22856.0 | 1677.9 | 19.67 |
| **max** | | 376902.6 | 47.47 | 73.07 | 142.7 | 6.42 | 6.05 | 1.96 | 17442.3 | 394344.9 | 18244.0 | 19.67 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; ltm_vs_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`cement/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| core-sector cement production index (monthly) |  |  |  |  |  |  | to fetch |
| cement price channel checks (broker) |  |  |  |  |  |  | to fetch |
| pet coke and coal prices |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`cement/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/cement.md section 3 |  | Housing and infra demand, regional price discipline, fuel costs, new capacity. Phase read (proposed): compare EBITDA per tonne to the same quarter last year (Q2 is seasonally weakest) and to the company's nine-quarter range, not quarter on quarter. Is volume share gained by price cuts (EBITDA/t falls) or by new capacity (EBITDA/t holds)? (config nudge). |
| Current reading |  | config/subsector_notes/infra/cement.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 13.8 % (n=14, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 16.6 % (n=14, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 9.7 % (n=14, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -37.5 % (n=14, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`cement/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/cement/cement_workbook.xlsx` (do not read it; it is the same data).

## 3. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### ULTRACEMCO (`cycles/2026Q4/cards/ULTRACEMCO.md`, `ULTRACEMCO.json`)

Checker verdict: **fail** (3 issues; `checks/ULTRACEMCO.json`).

# UltraTech Cement (ULTRACEMCO): infra HOLD
(no banner: candidate_status.csv row is `held`, no override, no HOLD-REVIEW)

**Thesis (one line):** India's largest cement producer is growing volume ahead of the industry while building to 240 mtpa, and the case needs EBITDA per tonne to recover toward the company's Rs 1,400 exit-March-2028 target without leverage rising. First cycle: proposed.
**Quarter in one line:** Volume and utilisation rose YoY and guidance was kept, but Q2FY27 EBITDA per tonne was Rs 974 against a Q1 figure the call summary puts above Rs 1,200, fuel cost per tonne rose 12% QoQ, profit missed street estimates, and consolidated net debt rose 41.6% since March (d). Price hikes from late September are what management leans on for Q3.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment: none (workbook, pack s.1). Liquidity: average Rs 316.7582 cr/day, 98.3051% of days traded (pack s.1; the numeric cut-offs are not printed in the pack, only the pass flag). Pledged %: `code_pledged_pct` is not_found (blank in stock_master.csv); the workbook Pledge check shows 1 (pass). No dedicated review needed.

### KPI marks (cement; against the company's own guidance and trend)
Core KPIs (pack s.10) first. Deck = `screener/Q2FY27/ppt_Oct_2026.txt`, dated 2026-10-19. Call = concall Q2FY27 files, dated 2026-10-27 (no page numbers in the call files).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source |
|---|---|---|---|---|---|
| Volume growth (sales_volume) | yes | G | consolidated +12.9% YoY (38.22 MnT) | grey domestic +13.8% YoY; industry about 10% (call summary) | row sales_volume, Q2FY27, deck p.10 |
| Capacity utilisation (capacity_utilisation) | yes | A | 71% | 66% a year ago (call summary); Q1FY27 81% per Q1 call summary (base not stated on either page); East about 60% | row, Q2FY27, deck p.3; Q1 summary in pack s.4 |
| EBITDA per tonne (ebitda_per_tonne; same value as op_ebitda_ebitda_per_t) | yes | A | Rs 974/t | +Rs 60 YoY, so Rs 914/t a year ago (d: 974 - 60); Q1FY27 "above INR 1,200" (Q1 call summary); Q1 call had guided Rs 130-140/t sequential pressure, i.e. about Rs 1,060 or more (d: 1,200 - 140), so Q2 landed at least Rs 86 below that (d: 1,060 - 974). Company: higher YoY in next two quarters; Rs 1,400 exit-March 2028 reaffirmed | row, Q2FY27, deck p.3; guidance_ebitda_per_tonne_* rows |
| Realisation and cost per tonne (realisation_cost_per_tonne) | yes | A | realisation Rs 5,176/t; fuel Rs 1,030/t; power Rs 337/t | realisation Rs 5,218 Q1FY27 (-0.8%, d) and Rs 5,076 a year ago (+2%); fuel Rs 918 Q1 and Rs 901 a year ago; power Rs 382 a year ago. Mixed: price flat QoQ, fuel up, power down | row, Q2FY27, deck p.21, p.25, p.26 |
| Capacity additions (capacity_additions) | yes | G | 4.6 mtpa commissioned in Sep-26; grey capacity 210.1 mtpa | FY27 plan +16.3 mtpa, FY28 +29.8 mtpa; "on track" to 240 mtpa. Call text gives domestic capacity 204.7 MnT (different perimeter or wording; deck figure used) | row, Q2FY27, deck p.9, p.3, p.13, p.14 |
| Net debt (net_debt; same as consolidated_net_debt) | yes | A | Rs 23,536 cr at 30-Sep-26 consolidated | Rs 16,620 cr at 31-Mar-26 (+41.6%, d: 23,536 / 16,620). Guidance: net debt/EBITDA below 1x by end of March (year not stated). Standalone Rs 21,305 cr | row, 30-Sep-26, deck p.33 |

Other KPIs from the profile with a row in B:

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source |
|---|---|---|---|---|---|
| Consolidated volume (consolidated_volume) | no | G | 38.22 MnT | +12.9% YoY | deck p.10 |
| Grey domestic volume (grey_domestic_volume) | no | G | 35.94 MnT | +13.8% YoY, ahead of industry about 10% | deck p.10 |
| Grey realisation (grey_realisation) | no | A | Rs 5,176/t | Q1 Rs 5,218, year ago Rs 5,076 (restated incl. ICL). Exit pricing about 3% above the Q1 average, spot about 5% above the Q2 average (call) | deck p.21 |
| Operating EBITDA, consolidated (consolidated_operating_ebitda) | no | A | Rs 3,721 cr | +20.3% YoY from Rs 3,094 cr (deck p.3); Q1FY27 Rs 5,015 cr (screener quarterly, pack s.2), so -25.8% QoQ (d: 3,721 / 5,015 - 1) | row, Q2FY27, deck p.31 |
| Fuel cost (grey_fuel_cost_per_t) | no | A | Rs 1,030/t | +14% YoY from Rs 901, +12% QoQ from Rs 918. Guided about Rs 2.2 per kcal in Q3 and Q4 vs Rs 2.09 realised in Q2 (d: +5%), so the guide does not promise relief. Marked A (not R) because only one quarter of YoY is in the pack; it is the lead candidate for R if repeated | deck p.25; guidance_fuel_cost |
| Power cost (grey_power_cost_per_t) | no | G | Rs 337/t | Rs 382 a year ago (d: -11.8%) | deck p.26 |
| Logistics cost (grey_logistics_cost_per_t) | no | A | Rs 1,136/t | Rs 1,151 Q1 (d: -1.3%), Rs 1,134 a year ago (+0.1%): flat YoY | deck p.24 |
| RMC volume (readymix_volume) | no | n/d | 4.65 Mn m3 | no prior-period value in B or the pack; not marked | deck p.12 |
| UBS outlets (ubs_outlets) | no | G | 6,289 | +24% YoY; target 10,000 stores in three years (call) | deck p.9; guidance_ubs_retail_network |
| Green power mix (green_power_mix) | no | A | 46.4% H1FY27 | call Pos says about 47%; no prior number in the pack; 85% by FY30 target. Base not confirmed | deck p.36 |

Balance sheet and cash flow:

| KPI | shared? | Mark | This quarter | Comparison | Source |
|---|---|---|---|---|---|
| Operating cash flow (h1_operating_cash_flow) | no | G | Rs 6,181 cr H1FY27 | Rs 4,875 cr H1FY26 (+26.8%, d). Free cash flow to equity Rs 388 cr vs Rs 599 cr (profile, deck p.34), capex and investments Rs 5,882 cr | deck p.34 |

Profit (low weight):

| KPI | shared? | Mark | This quarter | Comparison | Source |
|---|---|---|---|---|---|
| PAT, consolidated (consolidated_pat) | no | A | Rs 1,501 cr | +21.2% YoY from Rs 1,238 cr (d; deck prints +21.3%); -42.4% QoQ from Rs 2,604 cr (d: 1,501 / 2,604 - 1). Net profit Rs 14.94 bn vs analyst estimate Rs 17.05 bn, a miss of 12.4% (d) (news 2026-10-19) | deck p.32; quarterly.csv |

Core tally: G 2, A 4, R 0. Total red marks: 0.

### Guidance and earnings quality
- **Guidance kept, none cut or withdrawn.** Rs 1,400 EBITDA/t exit-March 2028 "reaffirmed" (Pos bullet); EBITDA/t "remains higher year over year in the next two quarters" (Plan bullet); fuel "around INR 2.2 per kCal through 3Q and 4Q"; net debt/EBITDA "fall below 1x by the end of March"; 240 mtpa "on track". Items that are back-ended: the leverage and Rs 1,400 targets rest on price increases that are still being absorbed.
- **Misses in the last 4 quarters:** the pack holds one dated guide, the Q1 call's Rs 130-140/t sequential pressure for Q2 (above), which Q2 EBITDA/t overshot on the pack's own numbers; profit missed street estimates on 2026-10-19 (shares fell about 2.1% to 2.4% that day, news). Earlier-quarter guidance history: no source in the pack.
- **Earnings quality:** other income Rs 105 cr against PBT Rs 2,059 cr (5.1%, d), versus Rs 174 cr a year ago (quarterly.csv). OPM 16% vs 16% a year ago and 20% in Q1 (quarterly.csv). Interest Rs 552 cr includes the cost of Rs 5,000 cr of NCDs at 7.25% held for two months (Exec bullet). Tamil Nadu levy already recognised, no reversal (Exec bullet).
- **Profit vs cash:** H1FY27 operating cash flow Rs 6,181 cr against H1 PAT of Rs 4,105 cr (d: 2,604 + 1,501), 1.5x. After capex and investments Rs 5,882 cr, free cash flow to equity was Rs 388 cr, lower than Rs 599 cr a year ago (deck p.34 via profile). A dividend of Rs 39.68 bn to Grasim was paid 2026-11-13 (news; after the quarter).
- **Net debt direction:** up. Consolidated Rs 16,620 cr (Mar-26) to Rs 23,536 cr (Sep-26) (deck p.33), gross debt Rs 28,411 cr less treasury Rs 4,875 cr (profile, deck p.33). I use the deck's 30-Sep-26 figure; the workbook FY-end figure is Rs 17,442 cr at 31-Mar-26 (stock_master), against the deck's Rs 16,620 cr for the same date. Shown, not resolved; the deck figure is used. Net debt / TTM EBITDA (d): 23,536 / 18,244 = 1.29x (TTM = 3,911 + 5,599 + 5,015 + 3,719 = 18,244, quarterly.csv); brokers quote about 1.24x to 1.26x (QS BRS). Fitch (2026-11-17) cites leverage of about 1.5x to 1.7x; the sources differ and I do not resolve them.
- **Receivables / working capital:** no figure in the pack.

### Return since the last rebalance
13.4% (2026-09-16 to 2026-12-03), 6.7 pp above the benchmark (pack s.3, `returns_SCTR_0005.csv`). Split: benchmark 6.7 pp, sub-sector -6.3 pp (the 13 peers returned 0.4%), stock-specific 13.0 pp (d: 13.4 - 0.4 = 13.0, the excess over the 13 peers). Cause of the stock-specific part: no single dated cause found. Dated items in the window, none shown to explain the move: Q2 results 2026-10-19 with a negative day (profit miss, news); Fitch affirmation of BBB- Stable 2026-11-17; broker Buy calls 2026-10-19 to 2026-10-22; late-September and October price hikes (call). The pack has no daily price path to match a move to an event.

### The story
1. **Investment hypothesis.** Management: "on track to reach 240 million tons of capacity as planned" and "INR 1,400 EBITDA per ton exit-March 2028" (Plan and Pos bullets, 2026-10-27). Street: PL Capital 2026-10-19 Buy, TP Rs 14,623 (previous Rs 14,691); Axis Direct 2026-10-21 Buy, TP Rs 13,250 (previous Rs 14,000, -5.4%, d); InCred "Add", TP Rs 13,600 (news 2026-10-22). Workbook: 36 recommendations, buy ratio 0.861 (3 months ago 0.865). What has to be true: price hikes hold against fuel cost, EBITDA/t rebuilds toward Rs 1,400, 240 mtpa is commissioned on time, and net debt falls with higher EBITDA.
2. **Catalysts.** Q3FY27 print: higher EBITDA/t YoY and a better price run rate (call, "materially better entering Q3"); demand "even better from November"; North expansion plan "before the end of the financial year"; net debt/EBITDA below 1x by end of March; FY28 additions of 29.8 mtpa (deck p.14); Ultravolt capex done over the next two quarters, mature performance in FY28.
3. **Risks, ranked.** (a) Cost pass-through: fuel Rs 1,030/t, pet coke about $180 (call); the number to watch is Q3 EBITDA/t vs Rs 914 a year ago (d). (b) Leverage: Rs 23,536 cr net debt and 1.29x (d); watch net debt at Dec-26. (c) Weather and East demand: East utilisation about 60%. (d) Ultravolt execution: production lagging distribution, stock-outs, no cost-contract disclosure (Neg bullet). (e) Regulatory: UltraTech moved the Supreme Court in the CCI cartel probe (news 2026-11-17), no penalty so far.
4. **QS vs marks.** QS 7.3 (previous 7.5, 2026-12-01): MGS 8 (8), RSS 7 (6), BOS 8 (8), BRS 7 (8), NPS 8 (8), NNS 6 (7). QS is more positive than the A marks on EBITDA/t and net debt: it weighs the volume beat, pricing turn and capacity delivery, which the G marks also show. The QS risk score fell on BRS (brokers now flag pricing pass-through and leverage); that agrees with the A marks. The marks stay rule-based.
5. **Bear case not in the marks.** The Q2 profit miss (12.4% below estimates, d); Ultravolt return unquantified (brokers, QS BRS); the CCI probe; the managing director steps to non-executive vice chairman on 1-Jan-2027 (news 2026-10-19); a corporate guarantee of up to USD 55 million for UHG Holdings (news 2026-10-19); promoter holding down 0.83 pp (workbook, 2026-08-31 to 2026-11-20) with no cause in the pack; tax demand of Rs 230.1 million cut to Rs 77.1 million plus interest and penalty (news 2026-12-09), small.

**Profile may be stale (Ultravolt).** It does not change the thesis. It adds a new business: Rs 1,800 cr plan, about Rs 1,100 cr spent or committed (deck p.16), no board approval beyond Rs 1,800 cr, no revenue or EBITDA yet, brokers see 3% to 7% of FY30 revenue/EBITDA (news 2026-09-03). It widens the execution risk list and the profile's `template_fit` stays "partly fits".

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA (TTM) and P/E on 5-year average EPS; cross-check EV per tonne (not computed: capacity not in valuation inputs). Not used: LTM P/E alone, group multiple on Ultravolt.

| metric | value | date / basis |
|---|---|---|
| Market cap | Rs 376,903 cr | 2026-12-02 workbook |
| Net debt used by code | Rs 17,442 cr | 31-Mar-26 FY-end |
| TTM EBITDA | Rs 18,244 cr | Dec-25 to Sep-26, screener |
| EV / EBITDA (TTM) | 21.62x | code, FY-end net debt |
| EV / EBITDA with Sep-26 net debt (d) | 21.95x | (376,902.6 + 23,536) / 18,244, the deck figure being later |
| P/E LTM | 42.8x | 2026-12-02 |
| P/E on 5y average EPS | 55.5x | mean EPS FY22-26 Rs 231.06 |
| LTM EPS / 5y average EPS | 1.30x | |
| P/B | 4.92x | 31-Mar-26 equity |
| Dividend yield | 1.96% | screener, 2026-12-09 |
| GICS industry-group median P/E | 19.67x | peer-group median, not the stock's own history |

Questions the numbers raise: LTM EPS is already 1.30x the five-year average and the multiple on the average is 55.5x, so does the price need EBITDA/t to reach the Rs 1,400 target (+43.7% from Rs 974, d: 1,400 / 974) in the margin cycle upswing? With net debt up Rs 6,916 cr in six months (d: 23,536 - 16,620), how much of the 240 mtpa spend is already in the price? Street targets against the workbook close Rs 12,817: PL Rs 14,623 is +14.1% (d), InCred Rs 13,600 +6.1% (d), Axis Rs 13,250 +3.4% (d); these were set when brokers quoted CMP Rs 10,650, so the price has risen 20.3% (d) since. Price: 1m +16.0%, 3m +12.4%, 1y +10.5%, 2.2% below 52-week high (workbook). Shareholding 2026-11-20 vs 2026-08-31: promoter 58.60% (-0.83 pp), MF 16.44% (+0.43 pp), FII 12.22% (-0.16 pp). Quant percentiles: quality 56.5, value 57.5, momentum 78.3; no bottom-quintile.

### Data gaps
- `code_pledged_pct` not_found (blank in stock_master.csv).
- Numeric cut-offs for the hard checks not in the pack, only pass flags.
- EV per tonne cross-check not computed (capacity not in valuation inputs); Ultravolt revenue and EBITDA not reported; share count not in the documents read.
- RMC volume has no prior-period comparator; green power mix base not confirmed.
- Q1FY27 EBITDA/t ("above INR 1,200") and utilisation (81%) are from the Q1 call summary with no page and no stated base; the Q1 fuel cost YoY and earlier-quarter guidance history are not in the pack.
- Net debt: deck Mar-26 Rs 16,620 cr vs workbook FY-end Rs 17,442 cr (shown, deck used). Net debt / EBITDA: 1.29x (d) vs brokers 1.24x-1.26x vs Fitch 1.5x-1.7x (shown, not resolved). Volume growth 13.8% described as consolidated in the call summary vs deck consolidated +12.9% and grey domestic +13.8% (deck used).
- Receivables and working-capital days not in the pack.
- Cause of the promoter holding fall and of the stock-specific return not found.
- Only two broker reports in the pack (PL, Axis); InCred TP is from news only.
- Date of the Q3FY27 results is not in the pack.

## Lens: infra
**Role:** held (start weight 8.92%). **Sub-sector:** cement (review group cement).
**Theme fit:** passes. ULTRACEMCO is a listed seed member of the cement sub-sector (config/sectors/infra.yaml); grey cement domestic is 80.8% of Q2FY27 consolidated revenue (d: 18,603 / 23,024, deck p.20). Ultravolt (wires and cables, no revenue yet) is the only new business and is small against that.
**Rule result:** HOLD because no core KPI is R (core marks G 2, A 4, R 0), no hard check fails, no governance event of the EXIT type is in the pack, and no watch item exists in the setup quarter. **Call: HOLD**
**Why:** volume ahead of the industry, capacity delivered on plan, guidance kept, and no core mark is red. **Main worry:** EBITDA per tonne of Rs 974 is far below the Rs 1,400 target while fuel cost and net debt (Rs 23,536 cr, 1.29x, d) both rose; the call depends on Q3 price pass-through.
**Next-quarter triggers (from break_signals):**
1. Q3FY27 EBITDA per tonne not higher than Rs 914 a year ago (d), or the Rs 1,400 exit-March 2028 target cut: `ebitda_per_tonne`, shared yes, Q3FY27 results (date not in pack) -> REVIEW.
2. Consolidated net debt at 31-Dec-26 above Rs 23,536 cr, or net debt/EBITDA not below 1x at 31-Mar-27 results: `net_debt`, shared yes -> REVIEW.
3. Grey fuel cost above Rs 1,030/t again in Q3FY27 with grey realisation not above Rs 5,176/t: `realisation_cost_per_tonne`, shared yes, Q3FY27 results -> REVIEW.
No EXIT trigger rests on a shared KPI, so no D-item arises from these three.
**Thesis:** proposed. Drivers: (1) volume growth ahead of industry (`sales_volume`: +12.9% vs about 10%); (2) EBITDA per tonne rebuild (`ebitda_per_tonne`: Rs 974 toward Rs 1,400); (3) capacity to 240 mtpa on schedule (`capacity_additions`: 4.6 mtpa done, FY27 plan 16.3); (4) leverage down with EBITDA (`net_debt`: Rs 23,536 cr). Kill criteria: EBITDA/t not above the year-ago level for two quarters running; the 240 mtpa or Rs 1,400 targets withdrawn; net debt/EBITDA guidance of below 1x withdrawn; Ultravolt capex above the Rs 1,800 cr plan. Proposed new thesis: not needed.

