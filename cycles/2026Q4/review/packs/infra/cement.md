# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `cement`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: cement. Holdings in this group: ULTRACEMCO. Universe names: 14.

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
| ULTRACEMCO | held | Q2FY27 | 4.6 | mtpa | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-19 | ok | Grey capacity commissioned in Q2; total 210.1 mtpa (p.3); FY27 plan 16.3 mtpa (p.14); Year-ago and p |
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
| ULTRACEMCO | held | Q2FY27 | 71% | % | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | ok | Capacity utilisation; 66% a year earlier per call summary; py from concall summary: utilization impr |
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
| ULTRACEMCO | held | Q2FY27 | 974 | Rs/t | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | ok | Copied from K05; +Rs 60 YoY; call reaffirms Rs 1,400 exit-March 2028 target (no page); Year-ago and  |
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
| ULTRACEMCO | held | Q2FY27 | 23,536 | Rs cr | consolidated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.33 | 2026-10-19 | ok | Net debt consolidated at 30 Sep 2026; Mar-26 consolidated 16,620; FY-end DB figure not in pack; Sep  |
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
| ULTRACEMCO | held | Q2FY27 | 5,176 | Rs/t | not stated |  | ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-19 | ok | Realisation, grey domestic; fuel 1,030 (p.25) and power 337 (p.26) Rs/t are the cost lines; Same gre |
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

### Workbook 3: valuation (`cement/valuation.csv`, 220 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: GRASIM.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | held | 376902.6 OUTLIER | 21.62 | 42.824 | 55.47 | 1.297 | 4.9189 OUTLIER | 1.96 | 17442.3 OUTLIER | 394344.9 OUTLIER | 18244.0 OUTLIER | 19.6698 |
| ACC | eligible | 23524.1 | 12.36 | 26.6574 | n/m out | n/m out | 1.1447 | n/m out | -109.0 | 23415.1 | 1894.8 | 19.6698 |
| AMBUJACEM | eligible | 97653.3 OUTLIER | 34.37 | 33.7052 | n/m out | n/m out | 1.6455 | n/m out | -1887.1 | 95766.2 | 2786.2 | 19.6698 |
| BIRLACORPN | eligible | 6311.4 | 8.78 | 12.6041 | 17.76 | 1.427 | 0.857 | 1.52 | 1739.1 | 8050.4 | 916.5 | 19.6698 |
| DALBHARAT | eligible | 28082.4 | 17.64 | 57.4282 | 26.72 | 1.003 | 1.562 | n/m out | 2051.0 | 30133.4 | 1708.0 | 19.6698 |
| GRASIM | eligible | 219709.6 out | 10.39 out | 44.7824 out | 35.6 out | 0.794 out | 2.1234 out | 0.32 out | 202134.8 out | 421844.4 out | 40618.0 out | 19.6698 out |
| INDIACEM | eligible | 9750.9 | n/m out | 73.0729 | n/m out | n/m out | 0.9631 | n/m out | 1186.4 | 10937.3 | n/m out | 19.6698 |
| JKCEMENT | eligible | 42570.9 | 28.23 | 45.0229 | 56.76 | 1.325 | 6.0494 OUTLIER | n/m out | 4792.3 | 47363.2 | 1677.9 | 19.6698 |
| JKLAKSHMI | eligible | 6585.9 | 11.63 | 21.2756 | 15.49 | 0.773 | 1.6949 | n/m out | 1184.6 | 7770.5 | 667.9 | 19.6698 |
| JSWCEMENT | eligible | 17744.3 | n/m out | 23.3659 | 142.7 OUTLIER | 6.416 OUTLIER | 2.7089 | n/m out | 3869.3 | 21613.6 | n/m out | 19.6698 |
| NUVOCO | eligible | 13130.8 | 18.81 | 31.6559 | 75.09 | 2.645 OUTLIER | 1.4055 | n/m out | 4312.6 | 17443.5 | 927.5 | 19.6698 |
| RAMCOCEM | eligible | 19394.9 | 33.16 | 31.9026 | 46.34 | 0.338 | 2.3963 | n/m out | 3461.2 | 22856.0 | 689.3 | 19.6698 |
| SHREECEM | eligible | 94477.4 OUTLIER | 47.47 | 59.6675 | 53.48 | 0.896 | 4.0605 | n/m out | -7156.9 OUTLIER | 87320.6 | 1839.3 | 19.6698 |
| STARCEMENT | override | 7047.3 | 12.97 | 20.8404 | 25.95 | 1.245 | 2.2083 | n/m out | 290.4 | 7337.7 | 565.7 | 19.6698 |
| **median (all in range)** | | 19394.9 | 18.81 | 31.9 | 49.91 | 1.27 | 1.69 | 1.74 | 1739.1 | 22856.0 | 1677.9 | 19.67 |
| **trimmed min** | | 6311.4 | 8.78 | 12.6 | 15.49 | 0.34 | 0.86 | too few peers (n=2) | -1887.1 | 7337.7 | 565.7 | 19.67 |
| **trimmed max** | | 42570.9 | 47.47 | 73.07 | 75.09 | 1.43 | 4.06 | too few peers (n=2) | 4792.3 | 95766.2 | 2786.2 | 19.67 |
| **full min** | | 6311.4 | 8.78 | 12.6 | 15.49 | 0.34 | 0.86 | 1.52 | -7156.9 | 7337.7 | 565.7 | 19.67 |
| **full max** | | 376902.6 | 47.47 | 73.07 | 142.7 | 6.42 | 6.05 | 1.96 | 17442.3 | 394344.9 | 18244.0 | 19.67 |
| **outlier tickers** | | AMBUJACEM SHREECEM ULTRACEMCO | none | none | JSWCEMENT | JSWCEMENT NUVOCO | JKCEMENT ULTRACEMCO | too few peers (n=0) | SHREECEM ULTRACEMCO | ULTRACEMCO | ULTRACEMCO | none |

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

Checker verdict: **fail** (1 issues; `checks/ULTRACEMCO.json`).

# UltraTech Cement (ULTRACEMCO): infra HOLD-REVIEW

**Thesis (one line):** India's largest grey-cement maker, outgrowing the industry on volume while adding capacity to 240 mtpa, with a management target of Rs 1,400 EBITDA per tonne by exit-March 2028 and net debt / EBITDA below 1x by March (status: proposed, first cycle).
**Quarter in one line:** Volume and utilisation beat the year ago, but EBITDA per tonne (Rs 974) came in well under what management guided on the Q1 call, net debt rose 41.6% in six months, and the price has since moved up about 20% to Rs 12,817.

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 pass | 1 pass | 1 pass | 1 pass | 1 pass | 1 pass | 1 pass | 1 pass |

Values vs cut-off (pack s.1, workbook 02-Dec-2026): liquidity % of days 98.3051 vs >= 90; Rs 10 lakh as % of average daily traded value 0.0316 vs < 20; as % of least-traded day 0.0645 vs < 50; liquidity overall 1 vs 1; promoter pledge n/a vs < 39.4469 (blank = none reported); total pledged n/a vs < 17.1442; MF holding 16.4352% vs >= 2.5; default probability (SDP) 0.0323 vs < 0.2; PSU flag 1 (not PSU). Fail comment: none. No dedicated review needed.

### KPI marks (cement; against the company's own guidance and trend)
Mark rule: G = met or beat own guidance, or improving YoY and QoQ; A = in line or mixed; R = missed or cut guidance, or worse YoY two quarters running. n/d = not printed. (d) = derived from cited numbers.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Volume growth (sales_volume) | yes | G | +12.9% consolidated YoY | Industry growth about 10% in Q2 (concall summary, management). py / pq not printed. | Q2FY27, deck p.10, 19-Oct-2026 |
| Capacity utilisation (capacity_utilisation) | yes | A | 71% | py 66% (Q2 FY26, concall summary). pq not disclosed in B; the Q1 call summary (pack s.4) says 81% in Q1, so down QoQ, up YoY. Basis of the two may differ; not resolved. | Q2FY27, deck p.3; pack s.4 |
| EBITDA per tonne (ebitda_per_tonne) | yes | R | Rs 974/t | **Guided on the Q1 call:** Q1 operating EBITDA per ton "stayed above INR1,200" and Q2 FY27 could show "sequential pressure of INR130 to INR140 per ton" (Q1 call summary, speaker not identified, pack s.4). That implies about Rs 1,060 to 1,070 or more (d 1,200 - 140, 1,200 - 130); actual 974 is at least Rs 86 below (d 1,060 - 974) and the fall from Rs 1,200 is at least Rs 226 (d 1,200 - 974) against 130-140 guided. py: +Rs 60 YoY per deck, so about Rs 914 (d 974 - 60). Target Rs 1,400 exit-March 2028: the Pos file says "reaffirming the INR 1,400 EBITDA per ton exit-March 2028 target"; Plan file guides EBITDA per ton to stay "higher year over year" in the next two quarters. | Q2FY27, deck p.3; Q1 call summary pack s.4; Plan / Pos concall files, 27-Oct-2026 |
| Realisation and cost per tonne (realisation_cost_per_tonne) | yes | A | Grey realisation Rs 5,176/t | py 5,076, +2% YoY (d 5,176 / 5,076 = +1.97%); pq 5,218, -0.8% QoQ. Fuel Rs 1,030/t vs pq 918 (+112, d) and py 901. QoQ squeeze: realisation -42, fuel +112, logistics -15 (1,151 to 1,136), net 139 (d 42 + 112 - 15), inside the 130-140 guided. Power QoQ not disclosed. | Q2FY27, deck p.21, p.25, p.24 |
| Capacity additions (capacity_additions) | yes | G | 4.6 mtpa commissioned in Sep-26; grey capacity 210.1 mtpa at 30-Sep-26 | FY27 plan +16.3 mtpa, FY28 +29.8 mtpa; "on track" for 240 mtpa (concall Plan). py / pq not printed. | Q2FY27, deck p.9, p.14, p.3 |
| Net debt (net_debt) | yes | A | Rs 23,536 cr consolidated at 30-Sep-26 | Mar-26 Rs 16,620 cr (deck), so +Rs 6,916 cr, +41.6% (d). TTM EBITDA 18,244 (pack C), so about 1.29x (d 23,536 / 18,244). Guided: below 1x by end of March (year not printed). Standalone Rs 21,305 cr. py / pq not printed. | 30-Sep-26, deck p.33 |
| Consolidated volume (consolidated_volume) | no | G | 38.22 MnT | py 33.9 (Q2 FY26), +12.9% | Q2FY27, deck p.10, p.3 |
| Grey domestic volume (grey_domestic_volume) | no | G | 35.94 MnT, +13.8% YoY | Industry about 10%. py / pq volume not printed (growth % only). | Q2FY27, deck p.10 |
| Grey realisation (grey_realisation) | no | A | Rs 5,176/t | py 5,076; pq 5,218 (down QoQ; same row as realisation above) | Q2FY27, deck p.21 |
| Op. EBITDA per tonne (op_ebitda_ebitda_per_t) | no | R | Rs 974/t | Same figure and guidance as the EBITDA per tonne row above (duplicate row, one finding) | Q2FY27, deck p.3 |
| Operating EBITDA (consolidated_operating_ebitda) | no | A | Rs 3,721 cr | py 3,094, +20.3% (deck; d 3,721 / 3,094). pq not in B; screener Q1 operating profit 5,015 (quarterly.csv) gives -25.8% QoQ (d 3,719 / 5,015). Up YoY, down QoQ. | Q2FY27, deck p.31; pack s.2 |
| Grey fuel cost (grey_fuel_cost_per_t) | no | A | Rs 1,030/t | py 901 (+14.3% d); pq 918 (+12.2% d). Mark A on trend: cost up YoY and QoQ. The guided fuel rate of about Rs 2.2 per kCal through Q3 and Q4 is a forward watch item only; the deck's Q2 rate (Rs/'000 kcal) is a different measure and is not compared with it. Cost per bag Rs 45 to Rs 51.5 (concall summary). | Q2FY27, deck p.25 |
| Grey power cost (grey_power_cost_per_t) | no | G | Rs 337/t | py 382, -11.8% (d 337 / 382). pq not printed. | Q2FY27, deck p.26 |
| Grey logistics cost (grey_logistics_cost_per_t) | no | A | Rs 1,136/t | py 1,134 (+0.1%); pq 1,151. Flat YoY, slightly lower QoQ. | Q2FY27, deck p.24 |
| RMC volume (readymix_volume) | no | n/d | 4.65 Mn m3 | py / pq not printed (growth % only; the % is not in row B). No trend mark possible. | Q2FY27, deck p.12 |
| Consolidated net debt (consolidated_net_debt) | no | A | Rs 23,536 cr | Same as the net debt row above (duplicate) | 30-Sep-26, deck p.33 |
| UBS outlets (ubs_outlets) | no | G | 6,289 | +24% YoY (row note); concall: about 6,500, target 10,000 in three years | Q2FY27, deck p.9; concall Plan |
| Green power mix (green_power_mix) | no | A | 46.4% of power, H1FY27 (unaudited) | py not printed; target 85% by FY30 (deck p.36); concall says about 47%. No trend, so held at A. Base not confirmed. | H1FY27, deck p.36 |
| **Balance sheet / cash flow** | | | | | |
| Operating cash flow (h1_operating_cash_flow) | no | G | Rs 6,181 cr H1FY27 | py 4,875 (H1 FY26), +26.8% (d 6,181 / 4,875) | H1FY27, deck p.34 |
| **Profit (low weight)** | | | | | |
| PAT (consolidated_pat) | no | A | Rs 1,501 cr | py 1,238, +21.2% (d); pq 2,604, -42.4% (d 1,501 / 2,604). Up YoY, down QoQ. | Q2FY27, deck p.32, p.22 |
| Sales, OPM, interest, other income (code rows) | no | A | Sales Rs 23,295 cr; OPM 16%; interest Rs 552 cr; other income Rs 105 cr | Sales py 19,607 (+18.8% d), pq 24,648. OPM py 16, pq 20. Interest py 459 (+20.3% d), pq 453. Other income py 174, pq 118. PBT 2,059 vs py 1,656 (+24.3% d). | Q2 FY27, quarterly.csv (screener.in, 09-Dec-2026) |

Marks (table rows): G 7, A 11 (incl. the code-rows line), R 2 rows (one KPI, EBITDA per tonne), n/d 1. Of the six core KPIs: G 2, A 3, R 1.

### Guidance and earnings quality
- **Guidance:** mostly kept. EBITDA/t Rs 1,400 exit-March 2028: "reaffirming the INR 1,400 EBITDA per ton exit-March 2028 target" (concall Pos, 27-Oct-2026; the profile notes it as achievable under business-as-usual conditions, a paraphrase); EBITDA per ton "remains higher year over year" over the next two quarters (concall Plan, 27-Oct-2026); fuel about Rs 2.2 per kCal through Q3 and Q4; net debt / EBITDA below 1x by end of March; capacity 240 mtpa on track; Ultravolt capex Rs 1,800 cr with about Rs 1,100 cr spent or committed. Nothing cut or withdrawn on the call.
- **Misses in the last 4 quarters:** one found in the pack: Q2 FY27 EBITDA/t against the Q1-call guide (above). Net profit Rs 14.94 bn missed analyst estimates of Rs 17.05 bn (news, 19-Oct-2026; pack s.5 and s.8), which is an estimate miss, not a guidance miss. Earlier quarters' guidance is not in the pack.
- **Gap explained only in part:** the lines in section B (realisation, fuel, logistics) account for a Rs 139/t QoQ squeeze (d), in line with the Q1-call guide of 130-140, yet EBITDA/t fell by at least Rs 226 (d). The remaining cost lines are not in B (see Data gaps). The Tamil Nadu levy has "already been recognized in the accounts" (concall Exec summary, speaker not identified); the same bullet says no reversal and no further incremental cost from the effective date.
- **One-offs / below the line:** interest Rs 552 cr vs Rs 459 cr a year ago (+20.3% d), linked by management to Rs 5,000 cr of NCDs raised at 7.25% for two months (concall Exec). Other income Rs 105 cr vs Rs 174 cr (down). Profit effects are low weight.
- **Profit vs cash flow:** H1FY27 operating cash flow Rs 6,181 cr (deck p.34) against H1 PAT Rs 4,105 cr (d 2,604 + 1,501), 1.51x (d). Free cash flow to equity H1FY27 Rs 388 cr vs Rs 599 cr in H1 FY26, with capex and investments Rs 5,882 cr (profile break signal, deck p.34).
- **Net debt direction:** up, Rs 16,620 cr (Mar-26) to Rs 23,536 cr (30-Sep-26), deck p.33. This card uses the deck's 30-Sep-26 figure, not the FY-end Rs 17,442 cr in pack C. Brokers put net debt / EBITDA at about 1.24-1.26x (QS BRS, pack s.5); (d) 1.29x on TTM EBITDA.
- **Receivables / working capital:** not in section B or the pack tables (see Data gaps).

### Return since the last rebalance
13.4% (16-Sep-2026 to 03-Dec-2026), 6.7 pp above the benchmark (pack s.3, infra_tracker returns_SCTR_0005.csv). Split (pack s.3 and (d)): benchmark 6.7 pp (d 13.4 - 6.7), sub-sector -6.3 pp, stock-specific +13.0 pp. Contribution to the portfolio 1.19 pp.
**Cause of the stock-specific part: no cause found for its size.** Dated items in the window: on 19-Oct-2026 (results) the shares fell 2.1% to 2.4% on a profit miss (news, pack s.5 and s.8); Fitch affirmed BBB- Stable 17-Nov-2026; Systematix expected an H2FY27 earnings recovery on price hikes, 12-Nov-2026. None of these shows a rise of this size, so no link is claimed. Price moves in the workbook: 1m +16.0%, 3m +12.4%, 6m +15.5%, 1y +10.5%; close Rs 12,817 on 02-Dec-2026, 2.2% below the 52-week high. The brokers' reference price after results was Rs 10,650 (CMP in PL Capital and Axis notes, 19-21 Oct); the close is 20.3% above it (d 12,817 / 10,650).

### The story
1. **Investment hypothesis.**
   - Management (concall summary, 27-Oct-2026; speaker not identified): volume 13.8% against estimated industry growth of about 10%; run rate entering Q3 "to be materially better" (concall Plan); EBITDA/t Rs 1,400 exit-March 2028 target "achievable under business-as-usual conditions".
   - Street: PL Capital 19-Oct-2026 Buy, TP Rs 14,623 (previous 14,691); Axis Direct 21-Oct-2026 Buy, TP Rs 13,250 (previous 14,000); InCred 22-Oct-2026 Add, TP Rs 13,600 (news). Against the Rs 12,817 close the upside is 14.1%, 3.4% and 6.1% (d). Both TPs in the pack were cut after results. Buy ratio 0.861 across 36 recommendations (3 months ago 0.865).
   - What has to be true: price hikes of Sep-Oct hold and lift EBITDA/t above the year ago in Q3 and Q4; fuel stays near Rs 2.2 per kCal; the 240 mtpa build lands on time; leverage falls below 1x.
2. **Catalysts.** Q3 FY27 results (regulatory deadline 14-Feb-2027); Q4 FY27 results (regulatory deadline 30-May-2027); North capacity expansion plans "before the end of the financial year" (31-Mar-2027, concall Plan guidance row); Ultravolt remaining Rs 700 cr spend over the next two quarters (d 1,800 - 1,100); demand "better from November" (concall); MD transition 01-Jan-2027.
3. **Risks, ranked.**
   - (a) Cost pass-through: fuel Rs 1,030/t (+12.2% QoQ d); brokers say that if price hikes do not hold margins stay pressured.
   - (b) Leverage: net debt Rs 23,536 cr, about 1.29x (d) against the below-1x goal; H1 free cash flow to equity only Rs 388 cr.
   - (c) Weather and East region: East utilisation about 60%; weak monsoon may soften rural demand (concall Neg and Plan).
   - (d) Ultravolt execution: stock-outs because production lags distribution; management declined to say whether it has low-cost fuel or polymer contracts (concall Neg).
   - (e) Regulatory: CCI cartelisation probe, UltraTech moved the Supreme Court on 17-Nov-2026 (news, pack s.8); no penalty or action yet.
4. **QS vs our marks.** QS 7.3 (previous 7.5, as of 01-Dec-2026): MGS 8 (8), RSS 7 (6), BOS 8 (8), BRS 7 (8), NPS 8 (8), NNS 6 (7). QS is high while our marks carry one R. They partly disagree: QS MGS credits the price turn and the Rs 1,400 target, but does not count the EBITDA/t shortfall against the Q1-call guide; QS BRS does cite Rs 974 EBITDA/t as a compressed number. Marks stay rule-based.
5. **Bear case not in the marks, and gaps in the sources.** The marks do not capture (i) a larger-than-guided margin drop whose cause is not isolated in the pack; (ii) a promoter holding fall of 0.83 pp from 31-Aug-2026 to 20-Nov-2026 (58.60%), for which no cause is in the pack; (iii) Ultravolt's return on Rs 1,800 cr, unquantified by brokers (Axis, PL); original Rs 10,000 cr revenue target was set on Feb-2025 copper prices with no revised figure (concall Plan); (iv) CCI probe. **Profile may be stale (Ultravolt):** it launched 03-Sep-2026 (deck p.16). It does not change the core thesis (grey cement is 80.8% of Q2 revenue, d 18,603 / 23,024, deck p.20), but it adds an execution and capital-use item; brokers see a 3-7% FY30 revenue/EBITDA contribution (news, 03-Sep-2026, Morgan Stanley / Jefferies / Motilal Oswal per QS NPS). Note the capex (Rs 1,800 cr) is 0.48% of market cap Rs 376,903 cr (d).

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA (TTM) and P/E on 5-year average EPS; cross-check: EV per tonne (not computed, capacity not in valuation inputs). Not used: P/E LTM alone, group multiple on Ultravolt.
- Workbook 02-Dec-2026 (pack C): EV/EBITDA TTM 21.62x (mcap Rs 376,903 cr plus FY-end net debt Rs 17,442 cr at 31-Mar-2026, over TTM EBITDA Rs 18,244 cr, Dec 2025 to Sep 2026). With the deck net debt Rs 23,536 cr (30-Sep-26) the same sum is 21.95x (d (376,903 + 23,536) / 18,244). P/E on 5-year average EPS 55.47x (mean EPS FY22-26 Rs 231.06); P/E LTM 42.82x; forward P/E 1y / 2y 40.4x / 32.6x; P/B 4.92x; dividend yield 1.96% (screener, 09-Dec-2026). LTM EPS Rs 299.66 is 1.30x the 5-year average.
- Questions the numbers raise: P/E on the 5-year average is 55.5x, so the price needs EPS well above the FY22-26 average to look ordinary; does Rs 1,400/t by March 2028 (against Rs 974 now) give that, and does consensus FY1 / FY2 EPS growth of 5.9% / 31.1% (workbook) rest on it? The TTM EBITDA includes the high-margin Mar-26 and Jun-26 quarters (OPM 22% and 20%) while Q2 OPM is 16%, so does the multiple fall or rise on the next two quarters?
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 58.60% (-0.83 pp), MF 16.44% (+0.43 pp), FII 12.22% (-0.16 pp); pledge none reported. Street: 36 recommendations, buy ratio 0.861.

### Data gaps
- Q1 FY27 EBITDA/t is not in B (pq "not disclosed"); the Q1 figure used is the call summary's "stayed above INR1,200", a floor, so the size of the miss is approximate.
- Row notes show py / pq not printed for grey volume, capacity additions, RMC volume, net debt (Sep-25, Jun-26), UBS outlets, green power mix. Both py and pq are empty for RMC volume and the net debt row: no trend mark possible (RMC n/d).
- Cost lines beyond fuel, power and logistics (raw material, employee, other expenses, ICL effect) are not in B, so the Rs 226+/t fall cannot be split.
- Receivables and working-capital days: not in the pack.
- Conflicts shown, deck used: concall summary says consolidated volumes +13.8% (deck: consolidated +12.9%, grey domestic +13.8%); concall domestic capacity 204.7 mtpa vs deck grey capacity 210.1 mtpa at 30-Sep-26; Q1 utilisation 81% (Q1 summary) vs Q2 71% basis unconfirmed. Deck EBITDA 3,721 vs screener 3,719: gap small, dropped. Industry growth in Q2: about 10% (concall summary) vs around 9% (Plan file, guidance row); both from the same call, not resolved.
- Pledge: `code_pledged_pct` not_found (none reported). Ultravolt revenue and EBITDA: not reported. Broker TP set is two reports, from 19 and 21 Oct (before the 20% price rise).
- Net debt in pack C is FY-end (31-Mar-2026); the deck's later figure is used on this card.
- Share count, buyback: not in the documents read.

## Lens: infra
**Role:** held (start weight 8.92%). **Sub-sector:** cement (review group cement).
**Theme fit:** passes the cement inclusion test: grey cement domestic is about 81% of Q2 FY27 consolidated revenue (d 18,603 / 23,024 = 80.8%, deck p.20).
**Rule result:** HOLD-REVIEW because one core KPI is R (EBITDA per tonne, missed the Q1-call guide). No hard check fails, no governance event, no second R. **Call: HOLD-REVIEW**
**Why:** volume, utilisation and capacity are ahead of the year ago and guidance is kept, but the margin per tonne missed what management guided one quarter earlier and net debt is up 41.6% since March.
**Main worry:** price hikes may not cover fuel inflation, so EBITDA/t stays near Rs 974 instead of rising above the year ago as guided, with leverage above 1x.
**Next-quarter triggers (from break_signals):**
1. EBITDA per tonne, `ebitda_per_tonne`, shared yes: Q3 FY27 Rs/t not above the year-ago Q3 FY26 figure (guided "higher year over year"; year-ago figure to be read from the Q3 deck) or below Rs 974 -> EXIT (second R plus guidance cut). Date: 14-Feb-2027 (regulatory deadline). Rests on a shared KPI, so the portfolio stage can raise a D-item.
2. Fuel and realisation spread, `realisation_cost_per_tonne` (grey fuel cost `grey_fuel_cost_per_t` as the detail), shared yes: grey fuel cost above Rs 1,030/t, or fuel rate above the guided Rs 2.2 per kCal, with grey realisation below Rs 5,176/t -> REVIEW. Date: 14-Feb-2027 (regulatory deadline).
3. Net debt, `net_debt`, shared yes: consolidated net debt at 31-Mar-2027 not falling from Rs 23,536 cr, or net debt / EBITDA not below 1x -> REVIEW (guidance missed). Date: 30-May-2027 (regulatory deadline for Q4 / year-end FY27).
**Thesis:** status proposed. Drivers: (1) volume outgrowing the industry on added capacity (`sales_volume`, `capacity_additions`); (2) EBITDA/t recovering from Rs 974 toward Rs 1,400 by exit-March 2028 (`ebitda_per_tonne`); (3) leverage falling below 1x (`net_debt`); (4) fuel held near Rs 2.2 per kCal (`realisation_cost_per_tonne`). Kill criteria: EBITDA/t below the year ago for two quarters running, or guidance cut; net debt / EBITDA still above 1x after the Q4 FY27 results with more capex added; volume growth falling to or below industry growth; Ultravolt capex beyond Rs 1,800 cr without revenue. Ultravolt is an add-on and does not by itself change the thesis.

