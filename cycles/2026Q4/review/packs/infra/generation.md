# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `generation`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: power_generation, renewable_ipp. Holdings in this group: NTPC. Universe names: 18.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| power_generation | 1 | ADANIPOWER | eligible | 57.1 | True |  |
| power_generation | 2 | NHPC | eligible | 47.9 | True |  |
| power_generation | 3 | TORNTPOWER | eligible | 46.3 | False |  |
| power_generation | 4 | CESC | eligible | 43.0 | False |  |
| power_generation | 5 | TATAPOWER | eligible | 36.5 | False |  |
| power_generation |  | JPPOWER | blocked | 44.9 | False | BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.50 vs cut-off 2.5; promoter_pledged 79.20 vs cut-off 39.4469; pledged_shareho |
| power_generation |  | JSWENERGY | blocked | 47.1 | False | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.27 vs cut-off 0.2) |
| power_generation |  | RPOWER | blocked | 31.3 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.54 vs cut-off 2.5; sdp_gt100 0.26 vs cut-off 0.2) |
| power_generation |  | SJVN | blocked | 46.8 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.92 vs cut-off 2.5; sdp_gt100 0.29 vs cut-off 0.2) |
| power_generation |  | VEDPOWER | blocked | 51.5 | False | BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 56.47 vs cut-off 17.1442) |
| renewable_ipp | 1 | ACMESOLAR | eligible | 62.9 | True |  |
| renewable_ipp | 2 | ADANIGREEN | eligible | 42.9 | True |  |
| renewable_ipp |  | CLEANMAX | blocked | 50.2 | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90) |
| renewable_ipp |  | KPIGREEN | blocked | 49.9 | False | BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.14 vs cut-off 2.5; sdp_gt100 0.56 vs cut-off 0.2; promoter_pledged 44.74 vs c |
| renewable_ipp |  | NTPCGREEN | blocked | 42.2 | False | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.22 vs cut-off 0.2) |
| renewable_ipp |  | SEITINVIT | blocked |  | False | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 23.73 vs cut-o |
| renewable_ipp |  | JNPR | blocked | 32.8 | False | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.42 vs cut-off 0.2) |

## 2. Sub-sector `power_generation`: Power generation (thermal, hydro, nuclear, integrated utilities)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `capacity_gw` (shared): Capacity commissioned and pipeline: GW operational; additions in the quarter vs the FY target; under construction
- `plant_availability_plf` (shared): Plant availability / PLF: PAF and PLF for thermal; above or below normative availability
- `regulated_equity` (shared): Regulated equity / RoE base: growth in regulated equity (for regulated utilities)
- `fuel_cost_passthrough` (shared): Fuel and cost pass-through: under-recoveries, fuel cost trend, merchant realisation
- `receivable_days` (shared): Receivables: discom dues and days; LPS scheme status
- `pat` (shared): Profit (low weight): adjusted PAT YoY

Nudge questions: Is growth from new capacity (durable) or from merchant prices and one-offs (not durable)? | For renewable pivots inside a utility: how much of the capex is committed with PPAs signed?

Macro indicators listed: Grid-India/CEA peak and energy demand YoY; thermal PLF all-India; coal stock days at plants; IEX day-ahead prices

### Sub-sector note (`config/subsector_notes/infra/power_generation.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Power generation (thermal, hydro, nuclear, integrated utilities)

Portfolio: Infra (SCTR_0005). Sub-sector id: `power_generation`. Cycle: 2026Q4 (setup quarter). Business type: regulated_return (cost-plus PSUs, e.g. NTPC); PPA-led private producers sit closer to contracted_cash_flow. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (11): ADANIPOWER, CESC, JPPOWER, JSWENERGY, NHPC, NTPC, RPOWER, SJVN, TATAPOWER, TORNTPOWER, VEDPOWER. Held in Infra: NTPC. Approved profiles: NTPC.

## 1. What it is and how it makes money
Generators sell electricity. Cost-plus PSU plants (NTPC, NHPC, SJVN) recover fuel and fixed cost and earn an allowed RoE on regulated equity, so profit grows when regulated equity grows (more capacity commissioned). Private producers (Adani Power, JSW Energy) sell mostly under long PPAs plus some merchant (spot) power. Tata Power and Torrent Power are hybrids (generation, distribution, renewables). Source: LEARN_infra_analysis.md section 3.2; sector config `power_generation`.

## 2. The KPIs that matter, and why
- Capacity commissioned and pipeline: GW added vs the FY target; shows growth in the earning base (sector config; NTPC profile ids `capacity_added_h1`, `capacity_under_construction`).
- Plant availability / PLF: PAF vs normative availability sets incentives and disincentives (config; NTPC `coal_plf`, `disincentive`).
- Regulated equity / RoE base: the engine of cost-plus earnings (config).
- Fuel and cost pass-through, merchant share: separates durable from one-off earnings (config; LEARN 3.2: merchant share of Adani Power's EBITDA).
- Receivables: discom dues and days; LPS scheme status (config).

## 3. The cycle
- Drivers and phase reading: Power demand growth, capacity addition (new regulated equity), plant availability, fuel supply and discom payment. Phase read (proposed): expansion when commissioning meets the FY target and availability sits above normative; stress when commissioning slips, disincentives rise or receivable days climb. Check whether growth is from new capacity (durable) or merchant price and one-offs (not durable) (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: P/B against the regulated RoE for cost-plus PSUs (business-type default `regulated_return`). For PPA-led private producers use EV/EBITDA (proposed; LEARN 3.4 and 5: debt funds the asset, so EV is the base).
- Cross-check: P/E on 5-year average EPS; EV/EBITDA; dividend yield (default). Holding companies such as NTPC (`holding_company: true` in its profile) are valued as parts: regulated equity, CWIP, and listed or unlisted stakes with a holdco discount (overlay `holding_company`; LEARN 3.7).
- What not to use, and why: EV/EBITDA as the main measure for regulated PSUs (default); P/E LTM alone when the quarter has regulatory deferrals (NTPC Q2 PAT has three versions: name the one used, LEARN 3.2); one group multiple on a holding company (overlay).
- Adjustment from the default: The default is kept for PSUs. Private PPA producers move to EV/EBITDA because they are not allowed-RoE businesses (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet. Left out of the ranges: NTPC (holding company, valued in parts; design 7a).
  - P/B: 0.44x to 6.84x, median 2.27x, n=10 (ADANIPOWER, CESC, JPPOWER, JSWENERGY, NHPC, RPOWER, SJVN, TATAPOWER, TORNTPOWER, VEDPOWER)
  - EV/EBITDA (TTM): 9.78x to 32.55x, median 17.86x, n=9 (ADANIPOWER, CESC, JPPOWER, JSWENERGY, NHPC, RPOWER, SJVN, TATAPOWER, TORNTPOWER)
  - P/E on 5-year average EPS: 11.98x to 44.04x, median 24.78x, n=8 (ADANIPOWER, CESC, JPPOWER, JSWENERGY, NHPC, SJVN, TATAPOWER, TORNTPOWER)
  - dividend yield: no ok values in the file (n=0)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Capacity commissioned vs the FY target; (2) Plant availability (PAF/PLF) vs normative; (3) Regulated equity growth (PSUs) or contracted-capacity share (private); (4) Receivable days.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility in `candidate_status.csv`; renewable pivots inside a utility only count where PPAs are signed (config nudge).

## 6. Red flags and traps
- Growth from merchant prices rather than capacity.
- Renewable pivot with unsigned PPAs (config nudge).
- Reported vs adjusted vs regulatory-deferral PAT: always name the version (LEARN 3.2).
- Many names here are blocked or override in `candidate_status.csv`; a cheap multiple on a blocked name is not an option.

## 7. Hypothesis template
> [Company] grows regulated equity by commissioning [X GW] a year at availability of [PAF]. The thesis holds if commissioning reaches [FY target] and receivable days stay near [d]. It breaks if commissioning slips for two quarters, disincentives rise, or a subsidiary that carries [x]% of the value falls in market price. (proposed frame, from LEARN 3.2)

## 8. Macro to watch
- Grid-India and CEA peak demand and energy demand YoY (CEA monthly generation report; Grid-India daily and monthly reports)
- All-India thermal PLF (CEA)
- Coal stock days at plants (CEA daily coal stock report)
- IEX day-ahead prices (IEX monthly market snapshot)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26): no prior note to compare with.
- NTPC FY27 group capacity-addition guide about 8 GW, cut from 9.5 GW; no thermal in FY27 (NTPC profile, guidance, concall Plan Q2FY27, Nov-26).
- Sub-sector median P/E and P/B are in LEARN_infra_analysis.md section 2 (workbook price date 2-Dec-26).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (11) and peer table of the shared KPIs (`power_generation/peer_table.csv`, 36 rows)

Members: NTPC (held); ADANIPOWER (eligible); CESC (eligible); JPPOWER (blocked); JSWENERGY (blocked); NHPC (eligible); RPOWER (blocked); SJVN (blocked); TATAPOWER (eligible); TORNTPOWER (eligible); VEDPOWER (blocked)

**Banners (print each, unchanged, on every line that mentions the name):**

- JPPOWER: BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.50 vs cut-off 2.5; promoter_pledged 79.20 vs cut-off 39.4469; pledged_shareholding 19.01 vs cut-off 17.1442)
- JSWENERGY: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.27 vs cut-off 0.2)
- RPOWER: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.54 vs cut-off 2.5; sdp_gt100 0.26 vs cut-off 0.2)
- SJVN: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.92 vs cut-off 2.5; sdp_gt100 0.29 vs cut-off 0.2)
- VEDPOWER: BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 56.47 vs cut-off 17.1442)

**capacity_gw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | Q2 FY27 | 91,506 | MW | group |  | NTPC/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11 | ok | group installed as on 30.09.26; Q2 add 602 MW (p.4); under construction 36,899 MW (p.20) |
| ADANIPOWER | eligible | Q2 FY27 | 18,330 | MW | not stated |  | ADANIPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-17 | ok | Operating MW; locked-in 23,720 MW and under construction 11,720 MW on p.8; target 42,050 MW on p.12; |
| CESC | eligible | Q2 FY27 | 1.8 | GWp | not stated |  | CESC/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-05 | ok | operational incl. 1,411 MWp acquisition expected to close before 21 Nov 26; 3.1 GWp under implementa |
| NHPC | eligible | Q2 FY27 | 7.2 | GW | not stated |  | NHPC/broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139: p.4 | 2026-11-10 | ok | portfolio of 7.2GW across 28 sites; Subansiri 1,250 MW commissioned (Pos); 3.7GW additions guided th |
| TATAPOWER | eligible | Q2 FY27 | 17.4 | GW | not stated |  | TATAPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-11 | ok | Total installed capacity; 9.5 GW under construction plus 0.2 GW BESS (p6); 539 MW added in Q2 (p15) |
| TORNTPOWER | eligible | Q2 FY27 | ~6.8 | GWp | not stated |  | TORNTPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-04 | ok | Operational capacity as printed (6,804 MWp incl. gas and coal); under installation ~4.5 GW on p.15;  |

**fuel_cost_passthrough**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | Q2 FY27 | 26 | Rs per kWh | not stated |  | NTPC/concall/Q2FY27/Neg_NTPC_Q2FY27_6aef69865fc8280d73c | 2026-11-06 | ok | Ratnagiri imported LNG estimated fuel cost; LNG purchase cost $16 to $32 range |
| ADANIPOWER | eligible | Q2 FY27 | 10,229 | Rs crore | not stated |  | ADANIPOWER/concall/Q2FY27/Neg_ADANIPOWER_Q2FY27_6ae5631 | 2026-10-30 | ok | Concall: Q2 fuel cost +41.8% YoY; H1 FY27 Rs 19,769 crore; pass-through lag of more than six months |
| CESC | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck; no under-recovery or pass-through figure printed; no concall in pack |
| NHPC | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched broker and concall; hydro fleet with no fuel cost or under-recovery figure |
| TATAPOWER | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-11 | not_disclosed | No pass-through figure; searched deck and concall |
| TORNTPOWER | eligible | Q2 FY27 | 24 | INR per unit | not stated |  | TORNTPOWER/concall/Q2FY27/Pos_TORNTPOWER_Q2FY27_6af5351 | 2026-11-09 | ok | Merchant realisation: about 530 MU sold at roughly INR 24 per unit, spread INR 4.7 to 5 per unit (co |

**pat**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | Q2 FY27 | 4,519 | Rs cr | standalone |  | NTPC/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | ok | standalone adjusted PAT Q2 FY27; Q2 FY26 5,341 |
| ADANIPOWER | eligible | Q2 FY27 | 7,019 | Rs crore | not stated |  | ADANIPOWER/concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631 | 2026-10-30 | definition_changed | Reported PAT +141.5% YoY per concall, not adjusted PAT; deck P&L is H1 FY27 in USD only |
| CESC | eligible | Q2 FY27 | (2%) | % | consolidated |  | CESC/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | ok | YoY change in PAT, reported not adjusted; PAT 438 vs 448 |
| NHPC | eligible | Q2 FY27 | 65% | % | standalone |  | NHPC/broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139: p.2 | 2026-11-10 | ok | YoY growth of adjusted PAT; adjusted PAT Rs 15,255 mn |
| TATAPOWER | eligible | Q2 FY27 | 22% | % | consolidated |  | TATAPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.39 | 2026-11-11 | ok | YoY printed for net profit before exceptional items (1,521 vs 1,245) |
| TORNTPOWER | eligible | Q2 FY27 | 838 | Rs cr | consolidated |  | TORNTPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-04 | ok | Reported PAT; Q2 FY26 742 printed on same page |

**plant_availability_plf**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | Q2 FY27 | 73.53% | % | standalone |  | NTPC/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11 | ok | coal PLF; coal PAF not mapped reliably on p.8 |
| ADANIPOWER | eligible | H1 FY27 | 93% | % | not stated |  | ADANIPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | definition_changed | Form asks Q2 FY27; only H1 FY27 printed; plant availability 93% shown, PLF 74% same column |
| CESC | eligible | Q2 FY27 | 90.4 | % | not stated |  | CESC/screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-05 | ok | Budge Budge 750 MW PLF; other plants on same page |
| NHPC | eligible | Q2 FY27 | 92.24% | % | consolidated |  | NHPC/broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139: p.1 | 2026-11-10 | ok | same item as K06 paf; figure and page copied |
| TATAPOWER | eligible | Q2 FY27 | 95% | % | not stated |  | TATAPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.45 | 2026-11-11 | ok | Maithon Power plant availability; PLF 78% on same page; Mundra availability 89% on p15 |
| TORNTPOWER | eligible | Q2 FY27 |  |  |  |  | TORNTPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-04 | not_found | Searched deck p.19 and p.20; PLF chart labels do not map cleanly to values in the extracted text, so |

**receivable_days**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | Q2 FY27 |  |  |  |  |  | 2026-11-06 | not_disclosed | searched deck and concall; 28% fall in LPS income is not receivable days |
| ADANIPOWER | eligible |  |  |  | not stated |  |  | 2026-11-17 | not_disclosed | searched deck and concall; no receivable days printed; GUVNL/DISCOM receipts of about Rs 6,000 crore |
| CESC | eligible | Q2 FY27 | 3,178 | Rs cr | consolidated |  | CESC/screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11-05 | ok | trade receivables level at Sep-26 (2,416 at Mar-26); no days printed |
| NHPC | eligible | Q2 FY27 | 51 | days | not stated |  | NHPC/concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b58 | 2026-11-13 | ok | average debtor turnover days (Pos); Neg gives Rs 290 cr beyond 45 days at 30 Sep, a different basis |
| TATAPOWER | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-11 | not_disclosed | DISCOM overdue chart p14 has no readable figure; searched deck and concall |
| TORNTPOWER | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-09 | not_disclosed | Searched deck and concall; no receivable days or discom dues in days printed |

**regulated_equity**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | Q2 FY27 | 92,926 | Rs cr | standalone |  | NTPC/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | ok | H1 FY27 column read as 30.09.26; column order inferred from asterisk on mines transfer; consolidated |
| ADANIPOWER | eligible |  |  |  | not stated |  |  | 2026-11-17 | not_disclosed | searched deck and concall; IPP with no regulated equity base printed |
| CESC | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck; no regulated equity figure printed; no concall in pack |
| NHPC | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched broker and concall; no company-level regulated equity figure; broker p.4 INR 65bn is an ana |
| TATAPOWER | eligible | 30-Sep-26 | 15,465 | Rs cr | not stated |  | TATAPOWER/screener/Q2FY27/ppt_Nov_2026.txt: p.53 | 2026-11-11 | ok | Total regulated equity Q2 FY27 |
| TORNTPOWER | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-04 | not_disclosed | Regulated equity not printed; searched deck and concall (p.23 shows net worth 20,704 Cr for FY26, a  |

### Workbook 2: peer quarterly P&L (`power_generation/peer_pnl.csv`, 48 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| NTPC | held | 44784.0 | 45846.0 | 49686.0 | 50741.0 | 54270.0 | +21.2% |
| ADANIPOWER | eligible | 13457.0 | 12451.0 | 14223.0 | 18902.0 | 19439.0 | +44.5% |
| CESC | eligible | 5267.0 | 4005.0 | 4096.0 | 5485.0 | 5607.0 | +6.5% |
| NHPC | eligible | 3365.0 | 2221.0 | 2816.0 | 3808.0 | 4483.0 | +33.2% |
| TATAPOWER | eligible | 15545.0 | 13948.0 | 14900.0 | 19051.0 | 19636.0 | +26.3% |
| TORNTPOWER | eligible | 7876.0 | 6778.0 | 6406.0 | 8124.0 | 9802.0 | +24.5% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| NTPC | held | 28.6 | 31.8 | 17.1 | 32.0 | 28.8 | +0.2 |
| ADANIPOWER | eligible | 38.3 | 34.0 | 33.3 | 42.1 | 42.3 | +4.0 |
| CESC | eligible | 20.1 | 19.5 | 18.1 | 16.3 | 18.5 | -1.6 |
| NHPC | eligible | 60.2 | 9.5 | 22.6 | 61.8 | 64.2 | +4.0 |
| TATAPOWER | eligible | 21.2 | 21.9 | 17.4 | 20.3 | 18.7 | -2.5 |
| TORNTPOWER | eligible | 19.1 | 20.7 | 17.9 | 18.9 | 17.7 | -1.4 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| NTPC | held | 5225.0 | 5597.0 | 10615.0 | 6896.0 | 7351.0 | +40.7% |
| ADANIPOWER | eligible | 2906.0 | 2488.0 | 4271.0 | 4867.0 | 7019.0 | +141.5% |
| CESC | eligible | 448.0 | 304.0 | 459.0 | 419.0 | 438.0 | -2.2% |
| NHPC | eligible | 1219.0 | 321.0 | 1549.0 | 1178.0 | 1658.0 | +36.0% |
| TATAPOWER | eligible | 1245.0 | 1194.0 | 1416.0 | 1401.0 | 1652.0 | +32.7% |
| TORNTPOWER | eligible | 742.0 | 655.0 | 331.0 | 662.0 | 838.0 | +12.9% |

### Workbook 3: valuation (`power_generation/valuation.csv`, 154 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NTPC | held | 325177.7 out | 10.35 out | 10.9393 out | 15.43 out | 1.41 out | 1.6005 out | 2.77 out | 243120.1 out | 568297.8 out | 54933.0 out | 18.3366 out |
| ADANIPOWER | eligible | 388008.1 | 28.35 | 21.2936 | 31.07 | 1.459 | 5.9752 | n/m out | 44090.7 | 432098.7 | 15241.6 | 18.3366 |
| CESC | eligible | 16791.0 | 9.78 | 10.84 | 11.98 | 1.106 | 1.34 | n/m out | 15462.5 | 32253.6 | 3297.7 | 18.3366 |
| JPPOWER | blocked | 8971.2 | 11.45 | 18.2126 | 15.78 | -0.656 | 0.7046 | n/m out | 1349.9 | 10321.1 | 901.5 | 18.3366 |
| JSWENERGY | blocked | 87654.6 | 22.63 | 37.8009 | 44.04 | 1.193 | 2.8504 | n/m out | 67513.2 | 155167.8 | 6857.8 | 18.3366 |
| NHPC | eligible | 79827.9 | 32.55 | 18.4606 | 23.25 | 1.257 | 1.9265 | n/m out | 42598.1 | 122426.0 | 3761.7 | 18.3366 |
| RPOWER | blocked | 7055.6 | 17.86 | n/m out | n/m out | n/m out | 0.4399 | n/m out | 13795.0 | 20850.6 | 1167.4 | 18.3366 |
| SJVN | blocked | 21366.3 | 21.71 | 21.6101 | 21.13 | 0.975 | 1.5006 | n/m out | 28835.1 | 50201.4 | 2312.2 | 18.3366 |
| TATAPOWER | eligible | 103225.4 | 16.93 | 24.0147 | 29.98 | 1.242 | 2.6155 | n/m out | 63472.4 | 166697.9 | 9844.6 | 18.3366 |
| TORNTPOWER | eligible | 59062.5 | 16.47 | 24.4028 | 26.31 | 1.078 | 3.0963 | n/m out | 8115.3 | 67177.9 | 4079.2 | 18.3366 |
| VEDPOWER | blocked | 13254.6 | n/m out | n/m out | n/m out | n/m out | 6.8423 | n/m out | n/m out | n/m out | n/m out | 18.3366 |
| **min** | | 7055.6 | 9.78 | 10.84 | 11.98 | -0.66 | 0.44 |  | 1349.9 | 10321.1 | 901.5 | 18.34 |
| **median** | | 40214.4 | 17.86 | 21.45 | 24.78 | 1.15 | 2.27 |  | 28835.1 | 67177.9 | 3761.7 | 18.34 |
| **max** | | 388008.1 | 32.55 | 37.8 | 44.04 | 1.46 | 6.84 |  | 67513.2 | 432098.7 | 15241.6 | 18.34 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`power_generation/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| Grid-India/CEA peak and energy demand YoY |  |  |  |  |  |  | to fetch |
| thermal PLF all-India |  |  |  |  |  |  | to fetch |
| coal stock days at plants |  |  |  |  |  |  | to fetch |
| IEX day-ahead prices |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`power_generation/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/power_generation.md s |  | Power demand growth, capacity addition (new regulated equity), plant availability, fuel supply and discom payment. Phase read (proposed): expansion when commissioning meets the FY target and availability sits above normative; stress when commissioning slips, disincentives rise or receivable days climb. Check whether growth is from new capacity (durable) or merchant price and one-offs (not durable) |
| Current reading |  | config/subsector_notes/infra/power_generation.md s |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 23.8 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 24.9 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 25.4 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 34.4 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`power_generation/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/power_generation/power_generation_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `renewable_ipp`: Renewable power producers (IPPs)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `capacity_gw` (shared): Operational capacity and additions: GW operational; additions vs the FY guide
- `contracted_pipeline_gw` (shared): Contracted pipeline: GW with PPA/PSA signed vs awarded but unsigned
- `cuf` (shared): CUF: solar and wind CUF vs the previous year (weather-adjusted where disclosed)
- `net_debt_to_ebitda` (shared): Leverage: net debt / EBITDA; refinancing
- `ebitda` (shared): Profit (low weight): EBITDA growth

Nudge questions: Unsigned PSAs and curtailment are the main risks; check both every quarter.

Macro indicators listed: MNRE monthly RE capacity additions; SECI/NTPC tenders awarded vs PPAs signed; solar module prices

### Sub-sector note (`config/subsector_notes/infra/renewable_ipp.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Renewable power producers (IPPs)

Portfolio: Infra (SCTR_0005). Sub-sector id: `renewable_ipp`. Cycle: 2026Q4 (setup quarter). Business type: contracted_cash_flow. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (7): ACMESOLAR, ADANIGREEN, CLEANMAX, JNPR, KPIGREEN, NTPCGREEN, SEITINVIT. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Build solar, wind and hybrid plants and sell the power under about 25-year PPAs, mostly won in SECI or NTPC auctions, or to commercial and industrial buyers. Revenue is capacity x CUF x tariff. Source: LEARN_infra_analysis.md section 3.3.

## 2. The KPIs that matter, and why
- Operational capacity and additions: GW operating vs the FY guide (config).
- Contracted pipeline: GW with PPA/PSA signed vs awarded but unsigned (config; LEARN 3.3: an auction win is not a contract until signed).
- CUF vs prior year, weather-adjusted where disclosed (config).
- Leverage: net debt / EBITDA and refinancing (config); the price depends on funding the pipeline.
- Grid connection timing: before connection, sales may not cover depreciation (LEARN 3.3, NTPC Green).

## 3. The cycle
- Drivers and phase reading: Tender volumes, PPA signing, module and equipment prices, grid connection and transmission readiness, curtailment, interest rates. Phase read (proposed): build phase while capacity under construction is large and earnings are below the cost of capital; mature phase when operating GW earn RoE above the cost of equity. Unsigned PSAs and curtailment are the main risks; check both every quarter (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (business-type default `contracted_cash_flow`: distribution yield, EV/EBITDA; yield does not apply here, as these are growth companies that do not distribute much cash).
- Cross-check: NAV or DCF of the contracts; remaining PPA life (default). P/B against RoE as a sanity check: RoE below cost of equity means the price is a bet on pipeline RoE (LEARN 3.3).
- What not to use, and why: P/E, because depreciation and early-stage interest distort earnings (default); LEARN 3.3 shows P/E of about 112-114x for the two largest names, which needs about 33% EPS growth for ten years (d).
- Adjustment from the default: Default kept; distribution yield dropped from the primary since these names do not distribute (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 12.60x to 72.92x, median 33.47x, n=5 (ACMESOLAR, ADANIGREEN, CLEANMAX, KPIGREEN, NTPCGREEN)
  - P/B: 1.99x to 10.52x, median 3.81x, n=6 (ACMESOLAR, ADANIGREEN, CLEANMAX, JNPR, KPIGREEN, NTPCGREEN)
  - P/E (LTM): 14.02x to 113.95x, median 86.00x, n=5 (ACMESOLAR, ADANIGREEN, CLEANMAX, KPIGREEN, NTPCGREEN)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Signed-PPA share of the pipeline (not awarded); (2) Operational GW added vs the FY guide; (3) CUF vs prior year; (4) Net debt / EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (most names here are `blocked` in `candidate_status.csv`); a deck or call must exist for the pipeline facts.

## 6. Red flags and traps
- Awarded capacity counted as contracted.
- Curtailment and unsigned PSAs.
- No NTPC Green deck, call or broker report in our sources at the time of LEARN (3.3), so operating GW, CUF and signed pipeline were missing.
- Low P/E can come from one-time gains; check EBITDA.

## 7. Hypothesis template
> [IPP] adds [X GW] a year with [Y]% of the pipeline under signed PPAs; the price needs about [z]% EPS growth for ten years. It breaks if signed capacity lags awards, curtailment rises, or grid connection slips. (LEARN 3.3 frame)

## 8. Macro to watch
- MNRE monthly renewable capacity additions (MNRE physical progress report)
- SECI and NTPC tenders awarded vs PPAs signed (SECI/NTPC tender portals)
- Solar module prices (industry price trackers; name the publisher when used)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Gap: no NTPC Green deck, call or broker report in the sources used for LEARN (section 3.3, 9-Dec-26). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (7) and peer table of the shared KPIs (`renewable_ipp/peer_table.csv`, 10 rows)

Members: ACMESOLAR (eligible); ADANIGREEN (eligible); CLEANMAX (blocked); JNPR (blocked); KPIGREEN (blocked); NTPCGREEN (blocked); SEITINVIT (blocked)

**Banners (print each, unchanged, on every line that mentions the name):**

- CLEANMAX: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90)
- JNPR: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.42 vs cut-off 0.2)
- KPIGREEN: BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.14 vs cut-off 2.5; sdp_gt100 0.56 vs cut-off 0.2; promoter_pledged 44.74 vs cut-off 39.4469; pledged_shareholding 22.11 vs cut-off 17.1442)
- NTPCGREEN: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.22 vs cut-off 0.2)
- SEITINVIT: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 23.73 vs cut-off 90)

**capacity_gw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | Q2 FY27 | 2,990 | MW | portfolio |  | ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-10-28 | ok | Operational MW; partially commissioned 1,920 MW and under construction 3,460 MW on same page; total  |
| ADANIGREEN | eligible | Q2 FY27 | 20.8 | GW | not stated |  | ADANIGREEN/concall/Q2FY27/Plan_ADANIGREEN_Q2FY27_6ae01d | 2026-10-26 | ok | Operational capacity; additions: fiscal-year commissioning target 4.5 to 5 GW reiterated, timing dep |

**contracted_pipeline_gw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | Q2 FY27 | 7.3 | GW | portfolio |  | ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-10-28 | ok | PPAs signed, 87% of total portfolio; p.7 chart prints PPAs signed 4.9 GW (Oct'26) and p.7 says 4,310 |
| ADANIGREEN | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-26 | not_disclosed | searched concall summaries; no GW split of signed versus awarded; battery tie-ups are in GWh only (s |

**cuf**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | Q2 FY27 | 27.8% | % | portfolio |  | ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-28 | ok | Copied from cuf_q (same item: portfolio CUF, solar and wind combined); Q2 FY26 24.1%; Rajasthan sola |
| ADANIGREEN | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-26 | not_disclosed | searched concall summaries; CUF dip mentioned qualitatively, no figure |

**ebitda**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | Q2 FY27 | 874 | Rs cr | consolidated |  | ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt: p.33 | 2026-10-28 | ok | Consolidated P&L table; Q2 FY26 534 printed on same page |
| ADANIGREEN | eligible | H1 FY27 | 41% | % YoY | not stated |  | ADANIGREEN/concall/Q2FY27/OverallSummary_ADANIGREEN_Q2F | 2026-10-26 | definition_changed | Printed for H1 FY27, not Q2 FY27; EBITDA growth 41% to INR 7,957 crores per summary (Neg summary giv |

**net_debt_to_ebitda**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | Q2 FY27 | 3.6x | x | operational projects |  | ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-10-28 | ok | Operational portfolio basis, TTM EBITDA; not the total-company ratio |
| ADANIGREEN | eligible | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-26 | not_disclosed | Current net debt to EBITDA not printed; the summaries give about 4.5x only as a future level (FY29-F |

### Workbook 2: peer quarterly P&L (`renewable_ipp/peer_pnl.csv`, 16 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | 468.0 | 497.0 | 548.0 | 858.0 | 887.0 | +89.5% |
| ADANIGREEN | eligible | 3008.0 | 2618.0 | 3502.0 | 4431.0 | 4258.0 | +41.6% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | 85.5 | 89.3 | 87.4 | 85.5 | 84.9 | -0.6 |
| ADANIGREEN | eligible | 86.5 | 85.6 | 82.3 | 89.9 | 89.2 | +2.7 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | 115.0 | 114.0 | 138.0 | 235.0 | 269.0 | +133.9% |
| ADANIGREEN | eligible | 644.0 | 5.0 | 514.0 | 983.0 | 747.0 | +16.0% |

### Workbook 3: valuation (`renewable_ipp/valuation.csv`, 110 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACMESOLAR | eligible | 30625.6 | 33.47 | 40.4704 | 169.41 | 4.515 | 6.0507 | n/m out | 13738.2 | 44363.8 | 1325.6 | 18.3366 |
| ADANIGREEN | eligible | 209982.0 | 42.35 | 112.0502 | 163.47 | 1.476 | 10.5175 | n/m out | 94706.0 | 304688.0 | 7194.0 | 18.3366 |
| CLEANMAX | blocked | 15362.4 | 33.19 | 86.0002 | 648.42 | 7.816 | 3.3121 | n/m out | 12116.9 | 27479.2 | 827.8 | 18.3366 |
| JNPR | blocked | 13602.5 | n/m out | n/m out | 432.96 | n/m out | 3.9728 | n/m out | n/m out | n/m out | 371.7 | 18.3366 |
| KPIGREEN | blocked | 6044.8 | 12.6 | 14.0222 | 25.47 | 1.813 | 1.9924 | n/m out | 4381.8 | 10426.6 | 827.6 | 18.3366 |
| NTPCGREEN | blocked | 69163.3 | 72.92 | 113.9504 | n/m out | n/m out | 3.6469 | n/m out | 30958.8 | 100122.1 | 1373.1 | 18.3366 |
| SEITINVIT | blocked | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| **min** | | 6044.8 | 12.6 | 14.02 | 25.47 | 1.48 | 1.99 |  | 4381.8 | 10426.6 | 371.7 | 18.34 |
| **median** | | 22994.0 | 33.47 | 86.0 | 169.41 | 3.16 | 3.81 |  | 13738.2 | 44363.8 | 1076.7 | 18.34 |
| **max** | | 209982.0 | 72.92 | 113.95 | 648.42 | 7.82 | 10.52 |  | 94706.0 | 304688.0 | 7194.0 | 18.34 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`renewable_ipp/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| MNRE monthly RE capacity additions |  |  |  |  |  |  | to fetch |
| SECI/NTPC tenders awarded vs PPAs signed |  |  |  |  |  |  | to fetch |
| solar module prices |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`renewable_ipp/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/renewable_ipp.md sect |  | Tender volumes, PPA signing, module and equipment prices, grid connection and transmission readiness, curtailment, interest rates. Phase read (proposed): build phase while capacity under construction is large and earnings are below the cost of capital; mature phase when operating GW earn RoE above the cost of equity. Unsigned PSAs and curtailment are the main risks; check both every quarter (confi |
| Current reading |  | config/subsector_notes/infra/renewable_ipp.md sect |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 87.1 % (n=2, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 86.0 % (n=2, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 65.5 % (n=2, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 75.0 % (n=2, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`renewable_ipp/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/renewable_ipp/renewable_ipp_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### NTPC

Card not written yet (`cycles/2026Q4/cards/NTPC.md`). Do not mark or rank NTPC from anywhere else; say the card is missing.

