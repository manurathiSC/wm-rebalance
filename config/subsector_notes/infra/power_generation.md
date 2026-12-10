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
