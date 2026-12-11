# NTPC: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**NTPC Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NTPC/`.

- **infra** (SCTR_0005): held, start weight 7.00%; sub-sector **power_generation** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/NTPC.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: NTPC
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/NTPC.txt", kind: pack_header_and_sources, period: "Q2 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/NTPC/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck_operational_financial_snapshot, period: "Q2 FY27 and H1 FY27 (standalone and group)", doc_date: unknown}
  - {path: "cycles/2026Q4/stocks/NTPC/concall/Q2FY27/OverallSummary_NTPC_Q2FY27_6aef69865fc8280d73ce642f.txt", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-06}
  - {path: "cycles/2026Q4/stocks/NTPC/concall/Q2FY27/Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json", kind: concall_summary_positives, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-06}
  - {path: "cycles/2026Q4/stocks/NTPC/concall/Q2FY27/Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json", kind: concall_summary_negatives, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-06}
  - {path: "cycles/2026Q4/stocks/NTPC/concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json", kind: concall_summary_plans, period: "Q2 FY27 / FY28-FY29 targets", doc_date: 2026-11-06}
business_type: regulated_return
template_fit: partly_fits
template_fit_reason: "Standalone thermal and hydro earn regulated returns on regulated equity (CERC tariff), the core fit. NTPC Green Energy (renewables) is largely PPA-based, with 89% EBITDA margin. Coal mining (captive mines, NTPC Mining), trading (NVVN), nuclear, battery storage, data centres and synthetic gas / methanol are new or adjacent businesses with their own economics. Regulated equity is the key base; the pack does not give the share of revenue from each business."
template_fit_source: "deck p.15-p.21; concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"
holding_company: true
holding_company_reason: "Subsidiaries (NGEL, THDC, NEEPCO, NTPC Mining, PVUNL and others) and JVs contribute profit on top of standalone: H1 FY27 subsidiaries Rs 1,805 cr and JVs Rs 1,059 cr, against standalone PAT Rs 9,428 cr (deck p.14-p.16)."
segments:
  - {name: "Standalone thermal generation (coal, gas)", what_it_does: "Coal-based and gas-based power stations sold under long-term PPAs and CERC regulated tariff", share: "not_in_this_document", base: "H1 FY27 standalone revenue Rs 81,736 cr in total (deck p.11); split not given", source: "deck p.7-p.8 (coal PLF 75.11% H1 FY27); deck p.11"}
  - {name: "Standalone hydro and renewables (small)", what_it_does: "Hydro (Tehri PSP capacity, Dadri II and others) and small standalone solar", share: "not_in_this_document", base: "H1 FY27 capacity addition includes 250 MW Tehri PSP (hydro PSP)", source: "deck p.5, p.20"}
  - {name: "NTPC Green Energy (NGEL, renewables subsidiary)", what_it_does: "Solar and wind generation; group under construction 15,632 MW; also BESS projects (1,620 MWh executing, 40 GWh more in tender or planning)", share: "not_in_this_document", base: "H1 FY27 revenue growth 58%, operating EBITDA growth 60%, EBITDA margin 89%; profit contribution Rs 273 cr (H1 FY27) vs Rs 372 cr (H1 FY26)", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; deck p.15; deck p.20; deck p.21"}
  - {name: "THDC India (hydro subsidiary)", what_it_does: "Hydro generation incl. Tehri PSP (1 GW under commercial operation), Khurja, Tehri units under construction", share: "not_in_this_document", base: "profit contribution Rs 598 cr H1 FY27 vs Rs 969 cr H1 FY26", source: "deck p.15; deck p.21"}
  - {name: "NEEPCO (north-east hydro and solar subsidiary)", what_it_does: "Hydro and solar in north-east India", share: "not_in_this_document", base: "profit contribution Rs 485 cr H1 FY27 vs Rs 488 cr H1 FY26", source: "deck p.15; deck p.20"}
  - {name: "NTPC Mining (captive coal mines, subsidiary)", what_it_does: "Coal mines transferred from NTPC to NTPC Mining; captive dispatch up 21% YoY", share: "not_in_this_document", base: "profit contribution Rs 1 cr H1 FY27 vs Rs 285 cr H1 FY26 (mine transfer noted)", source: "deck p.9; deck p.12 footnote p.17; deck p.15; concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "NTPC Vidyut Vyapar Nigam (power trading)", what_it_does: "Power trading; trading volumes up meaningfully in the quarter", share: "not_in_this_document", base: "profit contribution Rs 116 cr H1 FY27 vs Rs 121 cr H1 FY26", source: "deck p.15; concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "Bhartiya Rail Bijlee (BRBCL, subsidiary)", what_it_does: "Thermal station; refinancing lowered finance cost; Stage 2 planned", share: "not_in_this_document", base: "profit contribution Rs 212 cr H1 FY27 vs Rs 331 cr H1 FY26", source: "deck p.15; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "Ratnagiri Gas and Power (gas, LNG-fired)", what_it_does: "Gas-based plant on imported LNG; fuel cost volatility flagged", share: "not_in_this_document", base: "profit contribution Rs 120 cr H1 FY27 vs Rs 390 cr H1 FY26", source: "deck p.15; concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "Patratu Vidyut Urja Nigam (PVUNL, 74% subsidiary)", what_it_does: "Thermal, 800 MW capacity under construction; 800 MW added in H1 FY27 per deck", share: "not_in_this_document", base: "H1 FY27 capacity addition 800 MW (thermal)", source: "deck p.5; deck p.15; deck p.20"}
  - {name: "Joint ventures (Hindustan Urvarak, Meja Urja, NTPC-SAIL, Aravali, Jhabua, EESL, Sinnar and others)", what_it_does: "Equity-accounted JVs; Sinnar Thermal acquired under CIRP in Feb 2026, units under revival", share: "not_in_this_document", base: "NTPC share in JV profit Rs 1,059 cr H1 FY27 vs Rs 1,253 cr H1 FY26", source: "deck p.16; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json (Sinnar turnaround)"}
  - {name: "Nuclear (NTPC Parmanu Urja Nigam, MBRAPP JV with NPCIL)", what_it_does: "Mahi Banswara 2,800 MW (4 x 700 MW) under ASHVINI JV; NIT issued July 2026; site identification in progress", share: "not_in_this_document", base: "project capacity 2,800 MW; no revenue or capex figure in deck", source: "deck p.21; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "Pumped storage and battery storage (BESS)", what_it_does: "Tehri PSP operating (1 GW); 16 GW PSP portfolio; 5 GWh BESS under VGF; about 47 GWh total battery target", share: "not_in_this_document", base: "5 GWh VGF allocation (deck p.21); 47 GWh total (concall Plan)", source: "deck p.21; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "Data centres and C&I captive supply (new)", what_it_does: "Initial 100 MW data centre decided; EOI to offer 26% equity to C&I consumers under group captive route (EOI closed end-November per Plan)", share: "not_in_this_document", base: "100 MW initial data centre; no revenue", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {name: "Coal gasification, synthetic gas, methanol, DME, urea (new)", what_it_does: "Entered coal gasification incentive scheme with proposal for 5 lakh tonnes per year SNG at Talaipalli", share: "not_in_this_document", base: "proposal stage", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
company_leads_with:
  - {fact: "Group capacity addition for FY27 cut from 9.5 GW to about 8 GW; revised plan entirely renewable, with no thermal addition", period: "FY27", base: "group", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "Renewable connectivity only 44% of planned FY27 capacity; full Khavda connectivity moved from October 2026 to November 2027; about 6.35 GW erected vs initial 8,061 MW target", period: "FY27", base: "renewables", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "H1 FY27 capacity added 2,398 MW: thermal 820 MW (PVUNL 800, Dadri II 20), Tehri PSP 250 MW (hydro PSP), renewables about 1,328 MW (d) 602 + 726 cumulative per deck layout", period: "H1 FY27", base: "standalone and group, deck layout", source: "deck p.5"}
  - {fact: "Standalone PAT H1 FY27 Rs 9,428 cr vs Rs 10,662 cr H1 FY26 (-11.6%, d); standalone EBITDA Rs 22,586 cr vs Rs 25,290 cr (-10.7%, d)", period: "H1 FY27", base: "standalone", source: "deck p.11"}
  - {fact: "Consolidated adjusted PAT Rs 7,152 cr in Q2 and Rs 13,917 cr in H1 FY27; management says profit growth will keep exceeding regulated equity growth", period: "Q2 FY27 and H1 FY27", base: "consolidated, adjusted", source: "concall: OverallSummary_NTPC_Q2FY27_6aef69865fc8280d73ce642f.txt; concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "Thermal pipeline: 17.32 GW under construction; about 4.8 GW thermal to be tendered in Q1 and Q2 of next year, estimated capex Rs 67,000 cr; FY28 target 9,639 MW (1,460 thermal, 444 hydro, 7,735 RE); FY29 target 10,877 MW", period: "FY28-FY29", base: "group", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "NGEL H1 FY27 revenue +58%, operating EBITDA +60%, EBITDA margin 89%; NGEL generation +60%", period: "H1 FY27", base: "NGEL", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "Power demand H1 FY27 up about 15% YoY, generation up about 11%; group generation 236 BU vs 214 BU; coal PLF 75.11% vs 68.35% for rest of India", period: "H1 FY27", base: "India / group", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; deck p.7-p.8"}
memory_draft_check: omitted (no draft for this run)
kpis:
  - {id: standalone_revenue, name_in_document: "Revenue-Operations", unit: "Rs cr", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 81736, period: "H1 FY27", base: standalone, source: "deck p.11"}}
  - {id: standalone_ebitda, name_in_document: "EBITDA", unit: "Rs cr", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 22586, period: "H1 FY27", base: standalone, source: "deck p.11"}}
  - {id: standalone_pat, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.11, p.14", kind: own, latest: {value: 9428, period: "H1 FY27", base: standalone, source: "deck p.11"}}
  - {id: standalone_adj_pat, name_in_document: "Adjusted PAT", unit: "Rs cr", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 8932, period: "H1 FY27", base: standalone, source: "deck p.11"}}
  - {id: consolidated_adj_pat, name_in_document: "Consolidated adjusted PAT", unit: "Rs cr", disclosed: yes, where: "concall: OverallSummary; Pos_ file", kind: own, latest: {value: 13917, period: "H1 FY27", base: consolidated, source: "concall: OverallSummary_NTPC_Q2FY27_6aef69865fc8280d73ce642f.txt"}}
  - {id: group_generation_bu, name_in_document: "Group generation", unit: "BU", disclosed: yes, where: "concall: Pos_ file", kind: own, latest: {value: 236, period: "H1 FY27", base: group, source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json (vs 214 BU H1 FY26)"}}
  - {id: coal_plf, name_in_document: "PLF Coal", unit: "%", disclosed: yes, where: "deck p.8; concall: Pos_ file", kind: own, latest: {value: 75.11, period: "H1 FY27", base: standalone, source: "deck p.8 (Q2 FY27 73.53%, Q2 FY26 66.01%)"}}
  - {id: captive_dispatch_growth, name_in_document: "Dispatch from captive mines", unit: "% YoY", disclosed: yes, where: "deck p.9; concall: Pos_ file", kind: own, latest: {value: 21, period: "H1 FY27", base: "captive mines", source: "deck p.9"}}
  - {id: coal_stock, name_in_document: "NTPC coal stock", unit: "MMT", disclosed: yes, where: "concall: Neg_ file", kind: own, latest: {value: 5.2, period: "Q2 FY27 (about 7 days of requirement)", base: standalone, source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}}
  - {id: capacity_added_h1, name_in_document: "Capacity added (MW)", unit: "MW", disclosed: yes, where: "deck p.4, p.5", kind: own, latest: {value: 2398, period: "H1 FY27", base: "group, as on 30.09.26", source: "deck p.5"}}
  - {id: capacity_under_construction, name_in_document: "Capacity under construction", unit: "MW", disclosed: yes, where: "deck p.20", kind: own, latest: {value: 36899, period: "as on 30 Sep 2026", base: group, source: "deck p.20 (coal 17,320; hydro 3,581; RE 15,998)"}}
  - {id: group_capex_h1, name_in_document: "Group capex (cash basis)", unit: "Rs cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 23932, period: "H1 FY27", base: group, source: "deck p.19 (H1 FY26 Rs 23,115 cr)"}}
  - {id: gross_fixed_assets_group, name_in_document: "Gross Group Fixed Assets", unit: "Rs cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 485444, period: "30.09.2026", base: group, source: "deck p.19 (30.09.2025 Rs 4,37,142 cr)"}}
  - {id: weighted_avg_interest_rate, name_in_document: "Weighted average interest rate", unit: "%", disclosed: yes, where: "concall: Pos_ file", kind: own, latest: {value: 5.72, period: "H1 FY27", base: "not stated", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json (FY26 5.98%)"}}
  - {id: renewable_connectivity_pct, name_in_document: "Connectivity as share of planned FY27 capacity", unit: "%", disclosed: yes, where: "concall: Neg_ and Plan_ files", kind: own, latest: {value: 44, period: "FY27", base: renewables, source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}}
  - {id: interim_dividend_per_share, name_in_document: "First interim dividend", unit: "Rs per share", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 3.00, period: "FY 2026-27", base: "per share", source: "deck p.19"}}
  - {id: disincentive, name_in_document: "Disincentive (fixed-cost under-recovery)", unit: "Rs cr", disclosed: yes, where: "concall: Pos_ file; deck p.12", kind: own, latest: {value: 333, period: "Q2 FY27 (a year earlier Rs 625 cr)", base: standalone, source: "deck p.12"}}
guidance:
  - {item: "FY27 group capacity addition", status: given, value: "about 8 GW, cut from 9.5 GW; entirely renewable, no thermal", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "FY28 group capacity addition", status: given, value: "9,639 MW: 1,460 thermal, 444 hydro, 7,735 RE; 726 MW standalone, 8,913 MW JVs and subsidiaries", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "FY29 group capacity addition", status: given, value: "10,877 MW: 3,070 thermal, 7,807 RE; 8,617 MW JVs and subsidiaries, 2,260 MW standalone thermal", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "Renewable additions FY27-FY29", status: given, value: "about 8 GW a year, weighted to H2; FY27 about 6.5 GW constructed, about 1.5 GW may slip to next year", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "Khavda transmission and connectivity", status: given, value: "full connectivity now November 2027 (was October 2026); NGEL constraints largely resolved by mid-July next year (per Plan)", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "Battery storage", status: given, value: "all battery units commissioned by April; about 47 GWh target; 40 GWh tender planned", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; deck p.21 (commissioning from June 2027)"}
  - {item: "Thermal tenders", status: given, value: "about 4.8 GW to be tendered in Q1 and Q2 of next year, capex about Rs 67,000 cr; further 3-4 GW under feasibility", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "Coal supply", status: given, value: "tender for 13 MMT of domestic coal for H2 FY27; about 4 MMT more being awarded", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {item: "Earnings vs regulated equity", status: given, value: "profit growth to keep significantly exceeding regulated equity growth (qualitative); no number", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json; concall: Pos_ file"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck p.19 shows first interim Rs 3.00 for FY27 only; no policy in pack"}
  - {item: "Capex for FY27 (standalone and group)", status: not_in_this_document, value: null, source: "deck and concall do not give a full-year capex figure; deck p.19 gives H1 only"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pb_vs_regulated_roe]
  cross_check: [pe_on_5y_avg_eps, dividend_yield, ev_ebitda_ttm]
  not_used: ["ev_ebitda_ttm as the main measure (regulated PSU; debt funds regulated assets)", "one group P/E or group multiple (holding company, valued in parts, design 7a)", "pe_ltm alone (Q2 PAT has three versions from regulatory deferrals)"]
  reason: "Standalone thermal and hydro earn a regulated return on regulated equity, so P/B against that return is the main measure; subsidiaries, JVs and new businesses are valued as separate parts."
  follows: "infra/power_generation note section 4 (holding company valued in parts)"
  sotp_parts:
    - {part: "Standalone thermal and hydro (regulated equity)", method: "P/B against regulated RoE", input: "not_in_profile (regulated equity not usable from deck p.17)"}
    - {part: "NTPC Green Energy (NGEL)", method: "market value of stake with a holdco discount", input: "NGEL profit contribution H1 FY27 (deck p.15); ownership % and NGEL market price not_in_profile"}
    - {part: "THDC, NEEPCO and other hydro or thermal subsidiaries", method: "P/B against regulated RoE on NTPC share of equity", input: "not_in_profile (subsidiary equity and ownership %)"}
    - {part: "Joint ventures and associates", method: "book value of investment, or market value where listed", input: "JV share of profit H1 FY27 (deck p.16); investment book value not_in_profile"}
    - {part: "NTPC Mining, NVVN trading, BRBCL and other non-regulated units", method: "earnings multiple or book value by unit", input: "not_in_profile (unit-level earnings)"}
    - {part: "CWIP, nuclear, BESS, data centres, gasification (new businesses)", method: "capital spent at cost until earning", input: "group capex H1 FY27 and gross fixed assets (deck p.19); CWIP split not_in_profile"}
  needs_input: ["pb_vs_regulated_roe: regulated equity and allowed RoE not in valuation_inputs; code computes P/B only", "sotp_parts: regulated equity, subsidiary ownership %, NGEL market price, JV book value, CWIP split, share count", "net debt for valuation not usable from deck p.17 (workbook net debt is FY-end)"]
valuation_inputs:
  - {fact: "Standalone PAT H1 FY27 Rs 9,428 cr; subsidiaries profit contribution Rs 1,805 cr; JV share Rs 1,059 cr; consolidated profit (deck bridge) Rs 11,334 cr H1 FY27", base: "standalone and group (deck bridge)", source: "deck p.14, p.15, p.16"}
  - {fact: "NGEL profit contribution Rs 273 cr H1 FY27 (Rs 372 cr H1 FY26); NGEL group under construction 15,632 MW", base: "NGEL, NTPC share (ownership % not in pack)", source: "deck p.15; deck p.20"}
  - {fact: "Thermal tender about 4.8 GW with estimated capex Rs 67,000 cr", base: "group thermal pipeline", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "Green Energy Corridor Phase 3: total outlay Rs 1,86,405 cr, central support Rs 54,082 cr, completion FY32-33", base: "government scheme, NTPC role in pack not detailed", source: "concall: Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {fact: "Group capex H1 FY27 Rs 23,932 cr; gross group fixed assets Rs 4,85,444 cr at 30.09.2026", base: "group, cash basis for capex", source: "deck p.19"}
  - {fact: "Regulated equity and share count: not usable from deck p.17 (columns not mapped reliably); share count and market price not in pack", base: "not_in_this_document", source: "deck p.17; gap"}
  - {fact: "Net debt for valuation not in pack in a usable form (debt rows on deck p.17 unmapped); weighted average interest rate 5.72% H1 FY27", balance_sheet_date: "30.09.2026 (deck p.17 label, unmapped)", base: "not stated", source: "deck p.17; concall: Pos_ file"}
break_signals:
  - {signal: "Standalone PAT H1 FY27 down 11.6% YoY (Rs 9,428 cr vs Rs 10,662 cr); standalone EBITDA down 10.7% (Rs 22,586 cr vs Rs 25,290 cr) (d)", source: "deck p.11"}
  - {signal: "Disincentives on fixed-cost under-recovery Rs 332 cr in Q2 vs Rs 625 cr a year earlier (concall); reason not stated in the pack", source: "concall: Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {signal: "Late payment surcharge income down 28% (other income lower)", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {signal: "NGEL profit contribution down 27% (Rs 273 cr vs Rs 372 cr) despite EBITDA up 60%; NTPC Mining contribution down to Rs 1 cr from Rs 285 cr after mine transfer", source: "deck p.15; concall: Pos_ file"}
  - {signal: "Renewable CODs slipping: about 6.35 GW erected vs 8,061 MW target; some thermal projects may miss FY32 COD", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {signal: "Coal stock 5.2 MMT, about 7 days of requirement; 13 MMT alternate coal tender", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {signal: "Ratnagiri LNG cost volatile: concall gives purchase range 16 to 32 (unit not stated in the pack) and average below 28-29; estimated fuel cost about Rs 26 per kWh", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
  - {signal: "Group capacity target cut from 9.5 GW to about 8 GW in FY27", source: "concall: Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json"}
web_facts: []
flags: []
```

## B. KPI values for NTPC (`cycles/2026Q4/data/kpi/kpi_values.csv`, 50 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 54270 | 44784 (Q2 FY26) | 50741 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 15627 | 12814 (Q2 FY26) | 16231 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 29 | 29 (Q2 FY26) | 32 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 3007 | 2735 (Q2 FY26) | 1549 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 4086 | 3432 (Q2 FY26) | 3386 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 5330 | 4816 (Q2 FY26) | 5234 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 9218 | 7301 (Q2 FY26) | 9160 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 7351 | 5225 (Q2 FY26) | 6896 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 7.25 | 5.23 (Q2 FY26) | 6.93 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 30.65 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 271005 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 29833.1 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 29725.8 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 51.1036 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| standalone_revenue |  | H1 FY27 | 81,736 | 89,584 (H1 FY26; p.11) | not disclosed |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | H1 row: no previous-quarter comparator filled |
| standalone_ebitda |  | H1 FY27 | 22,586 | 25,290 (H1 FY26; p.11) | not disclosed |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | H1 row: no previous-quarter comparator filled |
| standalone_pat |  | H1 FY27 | 9,428 | 10,662 (H1 FY26; p.11) | not disclosed |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | same figure on p.14; H1 row: no previous-quarter comparator filled |
| standalone_adj_pat |  | H1 FY27 | 8,932 | 10,469 (H1 FY26; p.11) | not disclosed |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | H1 row: no previous-quarter comparator filled |
| consolidated_adj_pat |  | H1 FY27 | 13,917 | not disclosed | not disclosed |  | Rs cr | consolidated | concall/Q2FY27/OverallSummary_NTPC_Q2FY27_6aef69865fc8280d73 | 2026-11-06 | extract | ok | concall summary: Q2 FY27 consolidated adjusted PAT 7,152; Concall summary gives only the H1 FY27 figure; year-ago consolidated adjusted PAT  |
| group_generation_bu |  | H1 FY27 | 236 | 214 (H1 FY26) | not disclosed |  | BU | not stated | concall/Q2FY27/Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json | 2026-11-06 | extract | ok | concall summary: H1 FY26 214 BU; Concall summary text (no page markers): 214 billion units a year earlier; H1 row |
| coal_plf |  | H1 FY27 | 75.11% | 70.52 (H1 FY26; p.8) | not disclosed |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11 | extract | ok | Q2 FY27 coal PLF 73.53%; H1 row: no previous-quarter comparator filled |
| captive_dispatch_growth |  | H1 FY27 | 21% | not disclosed | not disclosed |  | % YoY | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | extract | ok | Growth rate only; prior-year growth and prior quarter not printed |
| coal_stock |  | Q2 FY27 | 5.2 | not disclosed | not disclosed | not disclosed | MMT | not stated | concall/Q2FY27/Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json | 2026-11-06 | extract | ok | concall: about seven days of requirement; Year-ago and prior-quarter coal stock not printed in pack; searched deck and concall |
| capacity_added_h1 |  | H1 FY27 | 2,398 | 3,963 (H1 FY26; p.4) | not disclosed |  | MW | group | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11 | extract | ok | as on 30.09.26; standalone H1 add 196 MW (p.4); H1 row: no previous-quarter comparator filled; group H1 FY26 cap add |
| capacity_under_construction |  | as on 30 Sep 2026 | 36,899 | not disclosed | not disclosed | not disclosed | MW | group | screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11 | extract | ok | grand total incl. coal 17,320, hydro 3,581, renewables 15,998; Year-ago and 30-Jun-26 under-construction MW not printed; searched deck and c |
| group_capex_h1 |  | H1 FY27 | 23,932 | 23,115 (H1 FY26; p.19) | not disclosed |  | Rs cr | group | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11 | extract | ok | cash basis; H1 row: no previous-quarter comparator filled |
| gross_fixed_assets_group |  | 30.09.2026 | 4,85,444 | 4,37,142 (30.09.2025; p.19) | not disclosed | not disclosed | Rs cr | group | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11 | extract | ok | 30.06.2026 gross fixed assets not printed; searched deck and concall; deck prints 30.09.2025 only |
| weighted_avg_interest_rate |  | H1 FY27 | 5.72% | not disclosed | not disclosed | 5.98% (FY26) | % | not stated | concall/Q2FY27/Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json | 2026-11-06 | extract | ok | concall: FY26 5.98%; Concall gives 5.98% for FY26 (full year), not H1 FY26; not used; concall text: rate in FY26 |
| renewable_connectivity_pct |  | FY27 | 44% | not disclosed | not disclosed | not disclosed | % | not stated | concall/Q2FY27/Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json | 2026-11-06 | extract | ok | connectivity as share of planned FY27 capacity; same in Plan json; Year-ago and prior-quarter connectivity % not printed; searched deck and  |
| interim_dividend_per_share |  | FY 2026-27 | 3.00 | not disclosed | not disclosed |  | Rs per share | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11 | extract | ok | first interim dividend declared; Prior-year interim dividend not printed in pack |
| disincentive |  | Q2 FY27 | 333 | 625 (Q2 FY26; concall/Q2FY27/Pos_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json) | not disclosed |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11-06 | extract | ok | deck p.12 (deck number, manager's rule; matches approved profile); concall Pos says 332, a year earlier 625; Concall summary text (no page m |
| capacity_gw | yes | Q2 FY27 | 91,506 | 83,893 (30.09.2025; p.4) | 90,904 (30.06.2026; p.4) | 89,108 (31.03.26; p.4) | MW | group | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11 | extract | ok | group installed as on 30.09.26; Q2 add 602 MW (p.4); under construction 36,899 MW (p.20); Group installed capacity MW; group capacity chart; |
| plant_availability_plf | yes | Q2 FY27 | 73.53% | 66.01 (Q2 FY26; p.8) | 76.71 (Q1 FY27; p.8) |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11 | extract | ok | coal PLF; coal PAF not mapped reliably on p.8; Current value 73.53 is the coal PLF line on p8 (label says plant availability); comparators f |
| regulated_equity | yes | Q2 FY27 | 92,926 | 94,454 (30.09.2025; p.17) | not disclosed | not disclosed | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | extract | ok | H1 FY27 column read as 30.09.26; column order inferred from asterisk on mines transfer; consolidated 1,16,022; Standalone column order read  |
| fuel_cost_passthrough | yes | Q2 FY27 | 26 | not disclosed | not disclosed |  | Rs per kWh | not stated | concall/Q2FY27/Neg_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json | 2026-11-06 | extract | ok | Ratnagiri imported LNG estimated fuel cost; LNG purchase cost $16 to $32 range; Ratnagiri fuel cost Rs 26 per kWh; no year-ago or prior-quar |
| receivable_days | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-11-06 | extract | not_disclosed | searched deck and concall; 28% fall in LPS income is not receivable days |
| pat | yes | Q2 FY27 | 4,519 | 5,341 (Q2 FY26; p.11) | 4,413 (Q1 FY27; p.11) |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | standalone adjusted PAT Q2 FY27; Q2 FY26 5,341; Current 4,519 is the Adjusted PAT line on p11, so comparators are Adjusted PAT. Reported PAT |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_group_capacity_addition | revised down from 9.5 GW to about 8 GW because of changes in renewable dispensation | FY27 | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok | entirely renewable, no thermal addition |
| guidance_fy28_group_capacity_addition | NTPC Group is targeting 9,639 MW of additions, comprising 1,460 MW thermal, 444 MW hydro, and 7,735 MW renewable | FY28 | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok |  |
| guidance_fy29_group_capacity_addition | management expects 10,877 MW of additions, including 3,070 MW thermal and 7,807 MW renewable capacity | FY29 | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok |  |
| guidance_renewable_additions_fy27_fy29 | expects renewable capacity additions to run at about 8 GW annually in FY27-FY29 | FY27-FY29 | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok |  |
| guidance_khavda_transmission_and_connectivity | NTPC Green's connectivity and curtailment constraints are expected to be largely resolved by mid-July next year | mid-July next year | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok | Khavda full connectivity moved from Oct 2026 to Nov 2027 |
| guidance_battery_storage | all battery units are expected to be commissioned by April | by April | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok | deck p.21 says commissioning expected to commence from June 2027; timing conflict |
| guidance_thermal_tenders | plans to tender about 4.8 GW of additional thermal capacity in Q1 and Q2 of the next year | Q1 and Q2 of the next year | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok |  |
| guidance_coal_supply | issued tenders to procure 13 MMT of coal for H2 FY27 from alternative domestic sources | H2 FY27 | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok |  |
| guidance_earnings_vs_regulated_equity | Management expects profit growth to continue significantly exceeding regulated equity growth in coming quarters | coming quarters | concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.jso | 2026-11-06 | ok |  |
| guidance_dividend | not given |  |  | 2026-11 | not_disclosed | searched deck and concall; only the declared first interim Rs 3.00 (p.19), no forward dividend guidance |
| guidance_capex_for_fy27_standalone_and_group | not given |  |  | 2026-11 | not_disclosed | searched deck and concall; H1 group capex 23,932 (p.19) only, no full-year figure |

**Profile may be stale** (fetch agent, 2026-11-06): New business: EOI to offer 26% equity to C&I consumers under group captive route (source concall/Q2FY27/Plan_NTPC_Q2FY27_6aef69865fc8280d73ce642f.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pb_vs_regulated_roe']; cross-check: ['pe_on_5y_avg_eps', 'dividend_yield', 'ev_ebitda_ttm']; not used: ['ev_ebitda_ttm as the main measure (regulated PSU; debt funds regulated assets)', 'one group P/E or group multiple (holding company, valued in parts, design 7a)', 'pe_ltm alone (Q2 PAT has three versions from regulatory deferrals)']
- reason: Standalone thermal and hydro earn a regulated return on regulated equity, so P/B against that return is the main measure; subsidiaries, JVs and new businesses are valued as separate parts.; follows: infra/power_generation note section 4 (holding company valued in parts); needs input: ['pb_vs_regulated_roe: regulated equity and allowed RoE not in valuation_inputs; code computes P/B only', 'sotp_parts: regulated equity, subsidiary ownership %, NGEL market price, JV book value, CWIP split, share count', 'net debt for valuation not usable from deck p.17 (workbook net debt is FY-end)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 325177.7 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 243120.1 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 29833.09 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 54933.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/NTPC/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 568297.8 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 10.35 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 10.9393 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 15.43 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 21.7384 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.41 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 21.7384 (DB freeze 2026-12-04) |
| pb | 1.6005 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 2.77 | % | ok | screener | stocks/NTPC/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 325,178 cr; rank (trading universe) 29; GICS Independent Power Producers & Energy Traders; last results 2026-10-31.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 132,669 cr | 25,978 cr | 19.6 | 16,676 cr | 17.28 | 12.8 | 1.62 | 41,788 cr | 17,344 cr |
| 2023 | 176,207 cr | 33,854 cr | 19.2 | 16,913 cr | 17.54 | 12.0 | 1.52 | 47,152 cr | 22,333 cr |
| 2024 | 178,501 cr | 34,155 cr | 19.1 | 20,812 cr | 21.57 | 13.5 | 1.48 | 40,099 cr | 9,283 cr |
| 2025 | 188,138 cr | 37,919 cr | 20.2 | 23,422 cr | 24.26 | 13.6 | 1.36 | 50,488 cr | 9,153 cr |
| 2026 | 187,385 cr | 39,295 cr | 21.0 | 27,053 cr | 28.04 | 14.0 | 1.33 | 50,902 cr | 6,852 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 29,726 cr; 1y / 3y TTM NI CAGR 25.155 / 15.836; quality comment: valid data
- Net debt Rs 243,120 cr at 31-Mar-26 (total debt 271,005 - cash 27,885, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 29,833 cr at 30-Sep-26; gross debt FY21 210,208, FY22 219,056, FY23 222,913, FY24 237,131, FY25 250,096, FY26 271,005. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 1.60; P/E 10.9; fwd P/E 1y / 2y 12.2 / 11.6
- Estimates: FY1 revenue growth 10.381; FY1 / FY2 EPS growth -10.656 / -5.785
- Price: close 335.35; change 1m / 3m / 6m / 1y 6.0% / 2.4% / -8.6% / 2.7%; distance from 52-week high -19.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.10% (0.00 pp), MF 16.95% (-0.44 pp), FII 15.79% (-0.51 pp), pledged n/a%
- Street: 29 recommendations, buy ratio 0.96551724137931 (3m ago 0.923076923076923)
- Quant percentiles: quality 16.4464, STG 45.0479, LTG 26.1516, value 91.2023, RS 1y 51.0938, momentum 41.2463; bottom-quintile: quality [cutoff: 0.98185, got: 0.8541], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 98.3051 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0352 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0643 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 16.952 | >= 2.5 |
| default probability (SDP) | 0.0592 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     fy2_eps_growth_smart_est [cutoff: 2.37227, got: -5.78502],   in_psu, quality_score [cutoff: 0.98185, got: 0.8541], .
Liquidity: avg Rs 284.212 cr/day; % days 98.3051; one-mil % 0.0352; max 0.0643.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NTPC/quarterly.csv` <- https://www.screener.in/company/NTPC/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 5 of 8** Dec 2024: screener 5170 vs workbook 5062.51; Mar 2025: screener 7897 vs workbook 7611.22; Sep 2025: screener 5225 vs workbook 5066.78; Jun 2026: screener 6896 vs workbook 6721.05 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 44706.0 | -1.0 | 11665.0 | 26.0 | 3218.0 | 7046.0 | 5380.0 | 5.44 |
| Dec 2024 | 45069.0 | 5.0 | 13341.0 | 30.0 | 986.0 | 7245.0 | 5170.0 | 5.22 |
| Mar 2025 | 49834.0 | 5.0 | 14754.0 | 30.0 | 4180.0 | 10623.0 | 7897.0 | 7.85 |
| Jun 2025 | 47064.0 | -3.0 | 12579.0 | 27.0 | 3241.0 | 7765.0 | 6108.0 | 6.2 |
| Sep 2025 | 44784.0 | 0.0 | 12814.0 | 29.0 | 2735.0 | 7301.0 | 5225.0 | 5.23 |
| Dec 2025 | 45846.0 | 2.0 | 14570.0 | 32.0 | 1738.0 | 8050.0 | 5597.0 | 5.66 |
| Mar 2026 | 49686.0 | -0.0 | 8505.0 | 17.0 | 1918.0 | 1553.0 | 10615.0 | 10.81 |
| Jun 2026 | 50741.0 | 8.0 | 16231.0 | 32.0 | 1549.0 | 9160.0 | 6896.0 | 6.93 |
| Sep 2026 | 54270.0 | 21.0 | 15627.0 | 29.0 | 3007.0 | 9218.0 | 7351.0 | 7.25 |

## 3. Return since the last rebalance

- infra: -0.8% (2026-09-16 -> 2026-12-03); vs benchmark -7.5 pp; contribution -0.06 pp; sub-sector -13.5 pp; stock-specific 6.0 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NTPC/Q2FY27/`)

Call: 2026-11-06; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88988.pdf

**Summary**

Management described a period of strong demand growth and expanding earnings, while also acknowledging supply and execution constraints that are pushing some growth into later periods. In India, FY27 first-half generation and electricity demand rose sharply, with October trends even stronger, reinforcing the need for reliable baseload capacity. On the financial side, consolidated adjusted PAT reached INR 7,152 crore in Q2 and INR 13,917 crore in H1, while the renewable business delivered particularly strong momentum with operating EBITDA margins of 89%. At the same time, coal supply remained tight, with national plant load factors at 70.37% and NTPC holding 5.2 MMT of inventory, prompting tenders for 13 MMT of additional domestic coal. Management also lifted its thermal buildout, with 17.32 GW under construction, even as FY27 group capacity additions were cut to around 8 GW from 9.5 GW because renewable CODs have been delayed by transmission bottlenecks. Looking ahead, management expects thermal projects to contribute more in the next year, battery execution to gather pace over 17 to 18 months, and the business mix to broaden through nuclear and commercial-and-industrial opportunities.

**Positives**

- **Robust Power Demand Growth Underpins a Strong Operating Backdrop**: India’s electricity market is showing broad-based and accelerating strength, creating a favorable demand environment for NTPC. Generation and power demand both rose sharply in FY27 H1, with demand up about 15% year on year and generation up about 11%, while October demand increased 21% versus the prior year. Peak and non-peak consumption both strengthened materially, reflecting support from digital services, urban transport, industry, weather effects, and data centers. This demand momentum reinforces the need for reliable baseload power and supports NTPC’s conventional and renewable platforms over the medium term.
- **Strong Operational Momentum Across Core and Adjacent Businesses**: NTPC delivered solid operating growth across its portfolio, indicating healthy execution in both legacy and newer businesses. Group generation rose to 236 billion units in H1 FY27 from 214 billion units a year earlier, while NTPC reached the 200-billion-unit milestone in just 156 days, its fastest ever. Coal stations ran above the national average PLF at 75.11% versus 68.35%, captive mine dispatches increased 21% year on year, and trading volumes also rose meaningfully. The renewable and adjacent businesses are scaling as well, with NGEL generation up 60%, traded volumes up 25%, and biomass co-firing rising 65%, showing that operational growth is becoming broader and more diversified.
- **Renewables, Storage, and Grid Infrastructure Create a Large Future Growth Runway**: NTPC is positioning itself to benefit from India’s energy transition through renewables, storage, and supporting grid infrastructure. The company highlighted a large battery energy storage opportunity of roughly 47 GWh overall, including thermal co-location and other deployment routes, and is already moving ahead with commissioning and procurement actions. It has secured permission for direct battery procurement and is proceeding with a 40 GWh tender through international competitive bidding, which should improve sourcing flexibility and execution speed. Separately, government approval for Green Energy Corridor Phase 3 is a major positive for evacuation infrastructure, with the scheme designed to enable up to 135 GW of renewable evacuation and add 50 GWh of battery storage by FY32-33.
- **Thermal Expansion Pipeline Remains Large and Visible**: NTPC has a substantial thermal growth pipeline that supports medium-term capacity expansion and earnings visibility. Thermal capacity under construction stands at 17.32 GW, and the company plans to tender nearly 4.8 GW more, including projects such as Jhabua Stage 2, Talcher Stage 4, Talcher Kaniha Stage 3, Bhilai, and BRBCL Stage 2. Management also outlined strong forward addition targets, with FY28 capacity additions of about 9.6 GW and FY29 additions of about 10.9 GW, supported by a mix of thermal, hydro, and renewables. This pipeline underscores the scale of future growth while maintaining a balanced portfolio approach.
- **Renewable and Storage Execution Should Improve as Transmission Bottlenecks Ease**: Although transmission constraints have delayed some renewable commissioning, the underlying project pipeline remains intact and management expects a better conversion of capacity into generation once grid readiness improves. The company remains confident that transmission issues will be largely resolved next year and reiterated the ability to deliver roughly 8 GW annually across FY27-FY29, with more additions weighted toward the second half of the year. Delayed renewable projects are still moving forward, battery storage execution is on track with contractor issues being addressed, and all battery units are expected to be commissioned by April. This creates a constructive setup for a step-up in renewable execution once connectivity improves.
- **New Growth Platforms in Nuclear, C&I Supply, and Data Centers**: NTPC is actively broadening its long-term growth base beyond traditional generation. In nuclear, land acquisition has begun and the project team has been expanded to more than 100 members, signaling tangible momentum. The company has also issued an expression of interest to offer 26% equity to commercial and industrial consumers under the group captive route, creating a potential new growth pillar, and it has decided to establish an initial 100 MW data center while exploring further opportunities. These initiatives suggest NTPC is building optionality in higher-growth adjacencies that can complement its core power business.
- **Renewable Subsidiary Growth Remains Exceptionally Strong**: The renewable platform continues to scale rapidly and remains a major contributor to future value creation. NTPC Green Energy delivered H1 FY27 revenue growth of 58% and operating EBITDA growth of 60%, while maintaining an exceptionally high 89% EBITDA margin. Quarterly performance also improved sharply year on year, confirming that the business is expanding efficiently rather than just growing in size. This combination of rapid top-line growth, high profitability, and margin resilience makes the renewable subsidiary a key positive driver for the broader group.
- **Earnings Growth Is Outpacing Equity Growth on Better Efficiency**: NTPC is demonstrating improving profitability that is being driven by operating efficiency rather than only by balance-sheet expansion. Consolidated adjusted PAT rose to INR 7,152 crore in Q2 and INR 13,917 crore in H1, well above the prior-year base, while management attributed the stronger trend to O&M gains and broader operational improvements. Fixed-cost under-recovery improved materially, with disincentives falling to INR 332 crore from INR 625 crore a year earlier, and management expects profit growth to continue exceeding regulated equity growth in coming quarters. This points to a durable margin and earnings improvement trend.
- **Lower Borrowing Costs and Stronger Financing Support Returns**: The company has improved its funding profile through proactive refinancing and loan restructuring, which should support profitability and capital deployment. The weighted average interest rate declined to 5.72% in H1 FY27 from 5.98% in FY26, reflecting lower borrowing costs and better debt management. NTPC also executed a USD 750 million loan at GIFT City and used a concessional swap facility for part of the amount, showing access to efficient financing channels. These actions strengthen financial flexibility and help preserve returns as the company continues to invest heavily in growth.
- **Strategic Diversification and ESG Positioning Are Advancing**: NTPC is making visible progress in adjacent businesses and sustainability-linked initiatives that can expand the earnings base over time. The company is pursuing opportunities in synthetic natural gas, methanol, dimethyl ether, and urea, while also advancing biomass co-firing and coal gasification-related efforts. It received a CRISIL ESG score of 62, categorized as Strong, which supports its environmental and governance profile. Together, these steps suggest the group is building a more diversified and transition-aligned platform for future growth.

**Negatives**

- **Transmission Bottlenecks Delaying Renewable Monetization**: The company’s renewable expansion is being hampered by persistent grid evacuation and transmission constraints, which are delaying commercial operation dates and reducing near-term capacity additions. Management indicated that connectivity availability was only 44% of planned FY27 capacity, that the full renewable connectivity timeline has slipped from October 2026 to November 2027, and that transmission delays in the Khavda region have exceeded a year, causing repeated slippage between erected capacity and actual COD. These bottlenecks have also forced the company at times to slow project spending to avoid carrying construction interest, and they have directly contributed to missed renewable addition targets and a downward revision in expected near-term capacity buildout.
- **Weak Execution Pace in Renewable Additions**: Renewable capacity growth has fallen short of expectations, with management repeatedly lowering near-term guidance because projects are not converting into COD on schedule. The FY27 group capacity addition target was cut from 9.5 GW to about 8 GW, and management said the revised plan is entirely renewable, underscoring that the shortfall is concentrated in this segment. Although projects remain under construction, a meaningful portion of capacity expected to be erected during the year is now likely to slip into later periods, with management pointing to about 6.35 GW erected on the ground versus an initial target of 8,061 MW. This indicates a slower-than-planned ramp-up in the renewable portfolio and delayed realization of growth benefits.
- **Tight Coal Inventory and Sector Supply Stress**: Coal operations are facing supply pressure as higher plant utilization across the sector has lifted consumption above available supply, tightening inventories and requiring closer stock management. NTPC’s own coal stock stood at 5.2 MMT, equal to roughly seven days of requirement, which reflects a thin buffer amid elevated demand. The company has had to increase captive mine dispatches and tender for 13 MMT of alternative domestic coal in H2 FY27 to bridge the gap, highlighting ongoing dependence on external sourcing and the risk of operational disruption if supply conditions worsen.
- **Coal and Regulated Earnings Headwinds**: Certain parts of the reported financial base have weakened, with regulated equity falling after the transfer of mines and other income declining due to lower dividend income from joint ventures and subsidiaries. Management also noted a 28% decline in late payment surcharge income, which improved collections but reduced reported other income. These developments do not indicate a broad operating collapse, but they do reflect pressure on the earnings base and on the regulatory equity platform that supports future returns.
- **Delayed Capacity Buildout and Lower FY27 Expansion Visibility**: The company’s broader capacity expansion outlook has weakened in the near term, with FY27 group additions revised down from 9.5 GW to about 8 GW. Management also said some thermal projects under construction are expected to miss the FY32 commercial operation horizon, creating a mismatch between the large pipeline and the capacity expected to be online within the stated timeframe. This points to slower visible capacity conversion, more timing risk in the project pipeline, and reduced short-term contribution from both thermal and renewable additions.
- **Imported LNG Cost Volatility at Ratnagiri**: Ratnagiri is currently reliant on imported LNG, exposing the plant to significant fuel-cost volatility and potentially weaker economics. Management indicated that LNG procurement costs fluctuate between $16 and $32 depending on spot and long-term sourcing, with an average purchase cost below $28–$29 and an estimated fuel cost of about INR 26 per kWh. This wide cost range suggests uncertain margin performance and continued sensitivity to global gas market conditions.

**Plans / guidance**

- NTPC and NGEL are being positioned as complementary platforms to capture India’s rising power demand, with management combining conventional generation and renewables and pursuing disciplined, value-accretive investment to support long-term shareholder value.
- To address renewable curtailment and grid-balancing needs, NGEL plans to implement 40 gigawatt-hours of battery storage, while the broader group is also pursuing additional long-duration storage opportunities and battery energy storage at thermal stations.
- The government-approved Green Energy Corridor Phase 3 will strengthen intrastate transmission, enable evacuation of up to 135 GW of renewable power, and add 50 GWh of battery storage, with total project outlay of INR 1,86,405 crores, central support of INR 54,082 crores, and completion targeted by FY32-33.
- NTPC has issued tenders to procure 13 MMT of coal for H2 FY27 from alternative domestic sources and is in the process of awarding an additional 4 million metric tons through domestic procurement while coordinating with ministries, railways, and captive mine operations.
- The company has published draft rules under the SHANTI Act to enable wider participation in nuclear power projects and is advancing its nuclear strategy through the Mahi Banswara project, additional site identification, and technical and quality capability building.
- NTPC has issued an expression of interest to offer 26% equity to commercial and industrial consumers under the group captive route, creating a potential additional growth pillar, and is also seeking partners for C&I opportunities in both power generation and heat, with the EOI closing at the end of November before next steps are decided.
- The company decided to establish an initial 100-megawatt data center at a couple of locations and is exploring additional opportunities in that business.
- NTPC entered the Ministry of Coal’s coal gasification incentive scheme with a proposal to produce 5 lakh tonnes per annum of synthetic natural gas at Talaipalli and plans to participate in round 2 for methanol, dimethyl ether, and urea-related projects.
- Management said more than 37 GW of capacity is under construction, including 17 GW of coal-based projects, about 3.6 GW of hydro, and around 16 GW of renewables, and it is focused on timely execution and maximizing plant availability.
- Fuel security will continue to be strengthened through higher captive mine output, diversified coal sourcing, and closer coordination with suppliers and transport agencies.
- Energy storage will be scaled up as renewable capacity grows, with NTPC outlining an overall battery energy storage target of about 47 GWh, including 5 GWh from thermal co-location and roughly 41-42 GWh through standalone, co-located, night-time connectivity, non-solar connectivity, and grid-scale arrangements; NGEL is initially targeting 2,024 MWh on a standalone and co-located basis plus 39,240 MWh through other configurations, and management said these projects typically take 12 to 18 months, so visible progress should emerge over the next 17 to 18 months.
- After the relaxation of procurement restrictions, the company plans to launch a 40 GWh international competitive bidding tender for direct battery sourcing, including from Chinese and other eligible suppliers, to accelerate battery availability and bridge supply shortages more quickly.
- NTPC plans to tender about 4.8 GW of additional thermal capacity in Q1 and Q2 of the next year, including Jhabua Stage 2, Talcher Stage 4, Talcher Kaniha Stage 3, Bhilai, and BRBCL Stage 2, with the pipeline split evenly between standalone projects and JV subsidiaries, 2.4 GW from pithead and 2.4 GW from non-pithead stations, and estimated capex of INR 67,000 crore.
- Beyond the near-term thermal pipeline, management continues to explore another 3–4 GW of projects on a broad feasibility basis.
- The NTPC Group’s FY27 capacity-addition target has been revised down from 9.5 GW to about 8 GW because of changes in renewable dispensation, and management said the revised estimate is entirely renewable with no thermal addition.
- For FY28, NTPC Group is targeting 9,639 MW of additions, comprising 1,460 MW thermal, 444 MW hydro, and 7,735 MW renewable, with 726 MW from standalone operations and 8,913 MW from JV/subsidiary entities.
- For FY29, management expects 10,877 MW of additions, including 3,070 MW thermal and 7,807 MW renewable capacity, with 8,617 MW from JVs and subsidiaries and 2,260 MW from standalone thermal units.
- Management remains confident that transmission issues will be largely resolved next year and expects renewable capacity additions to run at about 8 GW annually in FY27-FY29, with FY27 connectivity only 44% of planned capacity and much of the buildout back-ended into the third and fourth quarters.
- The main reason for the renewable COD slippage is delayed transmission in the Khavda region, where full connectivity was moved from October 2026 to November 2027, and management expects the delayed projects to convert into operating capacity once transmission constraints ease.
- NTPC Green’s connectivity and curtailment constraints are expected to be largely resolved by mid-July next year, with temporary GNA used in the interim to optimize operations.

**Delivered this quarter (executed actions)**

- {'executed_actions': ['']}
- ... more in `stocks/NTPC/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident but disciplined tone, saying demand and operating momentum remained strong even as the company prepared for a heavy new investment cycle. All-India energy demand rose 9.28% year to date and NTPC’s own generation increased about 8%, while utilization stayed near 77%, helped by a thermal fleet that continued to perform well despite curtailments. Profitability also stayed strong, with FY26 standalone profit reaching a record INR23,162 crores and receivable days improving to 15 from 31, alongside a lower weighted average borrowing cost of 5.98% from 6.61%. At the same time, management emphasized that protecting market share and adding capacity will require substantial capex, pointing to a 37 GW pipeline under construction, a revised 149 GW addition target by 2032, and a broader shift toward renewables, storage, nuclear and green molecules. It also highlighted stronger fuel security through expanded captive mining and said there were no coal imports in FY26. Near term, management expects continued growth in renewables and ongoing capital deployment, while maintaining a dividend payout ratio of 36% to 40% and preserving returns.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.7** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Utilities — power generation (thermal, hydro, renewables)

**MGS (management narrative): 7** (previous NA)
- Thermal capacity under construction at 17.32 GW, with an additional ~4.8 GW of tenders planned — a visible, committed expansion pipeline
- Forward addition targets articulated: ~9.6 GW in FY28 and ~10.9 GW in FY29 across thermal, hydro, and renewables
- H1 FY27 operating delivery: group generation up to 236 BU (from 214 BU), coal PLF at 75.11% vs national 68.35%, indicating strong volume momentum
- NTPC Green Energy H1 FY27 revenue up 58% and operating EBITDA up 60% with 89% margin — delivered, high-quality growth in the renewables subsidiary
- Financing momentum executed: weighted average interest rate reduced to 5.72% in H1 FY27 (from 5.98% in FY26) and USD 750m loan raised at GIFT City using a concessional swap
- Large storage opportunity being actioned: permission for direct battery procurement and a 40 GWh international competitive bidding tender underway, supporting execution speed
- Management guidance to sustain ~8 GW annual additions over FY27–FY29 and expectation that profit growth will continue to exceed regulated equity growth, reinforcing forward momentum

**RSS (risks from the call): 6** (previous NA)
- Renewable execution risk is material: FY27 group capacity-addition target cut from 9.5 GW to ~8 GW due to transmission bottlenecks; only 44% of planned FY27 connectivity available
- Grid evacuation timelines slipped: full renewable connectivity moved from Oct-2026 to Nov-2027; Khavda delays >1 year causing COD slippages and pushing erected capacity into later periods
- Evidence of impact: ~6.35 GW erected on ground vs an initial target of 8,061 MW with monetization slipping, indicating delayed realization of growth benefits
- Fuel security tight: coal inventory at 5.2 MMT (~7 days), necessitating tenders for 13 MMT in H2 FY27 and heavier reliance on captive mine dispatches; risk if sector supply stress worsens
- Earnings base mixed: regulated equity declined post mine transfers and other income softer (late payment surcharge income down 28%), introducing some pressure to reported earnings drivers
- Mitigations articulated but still developing: reliance on GEC Phase 3 to ease evacuation (enabling up to 135 GW renewables, 50 GWh storage), use of temporary GNA, contractor replacement, and expectations that transmission issues largely resolve next year; not yet proven in results
- Additional pocket of volatility: Ratnagiri exposed to imported LNG with wide cost range ($16–$32), implying uncertain margins

**BOS (brokers' opinion): 8** (previous 8)
- Cross-broker Buy stance with specific upside: TPs of INR 370 (Axis Direct), INR 400 (Mirae Asset Sharekhan, Nuvama) and INR 421 (PL Capital) vs CMP ~INR 316–323, implying mid‑teens to 30% upside
- Execution-linked catalysts with real timelines: resolution of transmission/Khavda connectivity expected mid‑CY27 (Axis Direct) and full connectivity pushed to Nov’27 from Oct’26 (PL Capital), directly enabling RE CODs and revenue recognition
- Large, visible execution pipeline corroborated across brokers: ~36.9–37 GW under construction and FY27E/FY28E/FY29E additions of ~8.0/9.6/10.9 GW (PL Capital, Nuvama, Axis Direct) supporting multi‑year earnings growth
- Additional dated triggers: planned thermal tendering of ~4.8 GW in H1FY28 with estimated capex of ~INR 67,000 Cr (Axis Direct) and progress on the Mahi‑Banswara nuclear project (Mirae Asset Sharekhan)
- Storage and NGEL growth as differentiated levers: BESS targets of ~47 GWh (PL Capital), NGEL pipeline ~40 GWh and 5 GWh thermal‑linked BESS plus PSP optionality ~16 GW (Axis Direct), cited as catalysts to mitigate curtailment and lift value
- SOTP‑anchored thesis tied to regulated equity multiples (1.8x P/BV Axis; 2.3x on FY29E regulated equity Nuvama) and recognition of NGEL/JV value, providing a structured rerating pathway beyond generic sector growth

**BRS (brokers' risks): 7** (previous 7)
- Most material broker‑flagged risk: transmission/connectivity delays causing RE curtailment and deferred CODs (Axis Direct, Nuvama, PL Capital) — Khavda connectivity specifically cited with resolution expected mid‑CY27 (Axis) and full connectivity pushed to Nov’27 from Oct’26 (PL), leaving interest/depreciation costs uncovered during delays (PL)
- Execution slippage risk on commissioning across thermal/RE explicitly called out by multiple brokers; Axis revised FY27E/FY28E estimates lower and cut TP to INR 370 from INR 420 due to slower RE commissioning and transmission delays
- Receivables/SEB collection risk flagged (Axis Direct; Nuvama cites SEB delays and surcharge/collection risks), which can pressure cash flows in a capex‑heavy phase
- Leverage/capex intensity elevates financial sensitivity: total debt projected to rise to ~INR 2,69,738 Cr in FY27E (Axis Direct) with higher CWIP, increasing exposure if timelines slip
- Operational variability risks remain (lower PLF/PAF, fuel supply disruptions) that could reverse recent efficiency‑driven gains (Axis Direct, Nuvama, PL Capital)
- Despite these risks, broker sentiment remains aligned on Buy with SOTP frameworks, indicating risks are material but viewed as manageable rather than structural/governance in nature

**NPS (news positives): 8** (previous 8)
- NVVN/NTPC’s 250 MW / 500 MWh BESS declared commercial (2026-10-29) — a credible, operational milestone in grid-scale storage with direct revenue contribution
- 50:50 JV signed with EDF Power Solutions India to develop pumped storage, hydro and other renewables across India and neighbors (2026-10-01) — strategic partnership with a top-tier low‑carbon player
- Commercial operation of 95.6 MW Kalasar Solar project, lifting group installed capacity to 91,668 MW and commercial capacity to 90,588 MW (2026-10-30)
- Strong Q2 FY27 print and shareholder return: consolidated PAT up 38.7% YoY to Rs 7,029.56 crore; revenue up 21.2% to Rs 54,269.95 crore; interim dividend Rs 3/share; stock up post results (2026-10-31)
- Multiple hybrid/RE offtake agreements: 25‑year PPA for 150 MW hybrid with ACME at Rs 3.21/kWh (2026-11-18) and separate 150 MW hybrid PPA with Juniper Green (2026-11-26)
- Waste‑to‑hydrogen 1 tpd pilot with Pyro Green‑Gas/NETRA announced (2026-11-18) — first-of-its-kind in India, signaling technology diversification
- State-level growth pipeline: MoU with Keralam including 2000 MWh BESS at Kayamkulam and additional power supply arrangements (2026-10-08)

**NNS (news negatives): 4** (previous 6)
- Fatal workplace accident at North Karanpura (Tandwa, Jharkhand) with collapse of an under-construction conveyor belt structure — 3 deaths and 2 injuries; inquiry initiated (2026-11-18 to 2026-11-20)
- Reports cite suspected design flaw and protests/compensation demands from families and local residents (2026-11-18)
- Immediate market impact noted: NTPC shares fell ~1.1% following the incident (2026-11-18)
- Broader operational headwind also reported in the window: critically low coal stocks (most plants ~7 days vs 25 in April), some pithead plants in maintenance, risk of shortages flagged to ministries (2026-10-06) — sectoral stress but company‑specific exposure described
- No enforcement action (CBI/SEBI/ED/IT), fraud, default or bankruptcy reported in the news set — hence no auto-cap applies

## 6. Broker reports (S3 `aiBrokerReport_output/NTPC/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Mirae Asset Sharekhan, 2026-11-03** (Q2FY27): Buy; TP 400 (previous None); CMP 323  [`Main_NTPC_Q2FY27_578dc96b08855395d952f51c.json`]

Thesis: NTPC's investment case rests on a large execution pipeline and diversification into renewables, pumped storage and nuclear which should drive long-term earnings and RoE improvement. The company has substantial capacity under construction and has recently added incremental renewable capacity, supporting revenue growth while its regulated business provides earnings visibility. Management plans material renewable and storage capex over the medium term and is executing a nuclear programme, which together underpin the SOTP-based target. The Buy call is therefore a bet on continued on-time capacity additions and successful execution of the non-thermal projects to sustain dividends and valuation.

Catalysts: Execution of under-construction capacity and incremental renewable additions.; Progress on the Mahi-Banswara nuclear project and wider nuclear programme.; Advancement of pumped storage projects and awarded BESS capacity.; Continued strong regulated cashflow supporting SOTP valuation and dividend.

Risks: Lower-than-expected commercial capacity additions.; Any write-off related to dues from discoms could affect valuations.

**PL Capital, 2026-11-01** (Q2FY27): Buy; TP 421 (previous 421); CMP 316  [`Main_NTPC_Q2FY27_5eca818c46afd534f3f416bc.json`]

Thesis: NTPC's near-term earnings strength is underpinned by higher generation and improved plant availability (PAF), which has reduced disincentives and lifted adjusted PAT performance. Growth is driven by an aggressive, renewable-led capacity addition program—NTPC commissioned incremental capacity in H1 and is targeting multi-year GW additions—while NTPC Green is expected to be the primary growth engine. The firm's SOTP-based valuation (1HFY29E TP of INR 421/share) and dividend support underpin the Buy call, but the investment case is conditional on timely commissioning and resolution of transmission curtailment issues.

Catalysts: Commissioning of planned capacity additions and achievement of management's FY27E capacity targets.; Sustained improvement in PAF and higher generation lifting EBITDA and adjusted PAT.; Progress on resolving transmission bottlenecks and reduced renewable curtailment, enabling fuller utilisation of green capacity.; Delivery of battery energy storage capacity and successful integration of BESS to mitigate curtailment.; Realisation of NTPC Green value and consolidation of subsidiary/JV contributions that drive SOTP upside.; Operational improvements at thermal stations and better coal dispatch that support margins.

Risks: Transmission constraints and renewable evacuation bottlenecks causing renewable curtailment and lost near-term generation.; Commissioning delays and potential COD slippage for some projects (management flagged parts of the pipeline may face delays).; Interest and depreciation costs remaining uncovered during connectivity delays, pressuring near-term cash generation.; Curtailment risk impacting NTPC Green economics and NGEL EBITDA exposure as highlighted by management.; Execution risk on large-scale battery energy storage deployment and other new-technology projects.; Large capex pipeline may strain cash flows and working capital if project timelines slip.; Dependence on easing of transmission connectivity (eg. Khavda region) to realise renewable output and revenue recognition.; Coal supply and plant-operational variability that could swing generation and profitability.

**Axis Direct, 2026-11-02** (Q2FY27): Buy; TP 370 (previous 420); CMP 316  [`Main_NTPC_Q2FY27_936ccfecefa0506703763431.json`]

Thesis: NTPC's thesis rests on a large under-construction pipeline and regulated cash flows that should underpin medium-term earnings visibility; the firm cites a 36.9 GW pipeline and ongoing capacity additions that support multi-year growth. Strong thermal PLF/PAF trends and the expansion of regulated equity, NGEL and storage initiatives (including BESS and PSP optionality) are presented as the operational drivers behind margin and cash-flow improvement. The valuation uses a SoTP with the thermal business at 1.8x P/BV and a TP of Rs 370, implying the call is a bet on timely commissioning and resolution of transmission/curtailment issues; if execution or connectivity does not materialise, the earnings and valuation upside would be at risk.

Catalysts: Commissioning of under-construction capacity (36.9 GW pipeline); Tendering and execution of planned thermal tendering (~4.8 GW thermal tenders); Resolution of transmission constraints / Khavda connectivity (expected mid-CY27); NGEL growth and storage initiatives (5 GWh thermal-linked BESS, ~40 GWh NGEL pipeline) and PSP optionality (16 GW); Government approval and roll-out of Green Energy Corridor Phase III

Risks: Delays in commissioning of Thermal and RE capacity; Financial position of state Discoms leading to trade receivable risk; Lower Thermal Power Plant PLF and PAF; Transmission constraints and RE curtailment (connectivity issues); NGEL connectivity and curtailment risks that defer revenue; Cost/tax normalisation affecting near-term profitability

**Nuvama Institutional Equities, 2026-10-31** (Q2FY27): Buy; TP 400 (previous None); CMP 316  [`Main_NTPC_Q2FY27_b57c4c50612d6da9e4363d9a.json`]

Thesis: Reiterate BUY based on a steady core RoE band and an expected mid-single-digit adjusted consolidated EPS CAGR over the FY27–29E period, driven by operational efficiency gains and a large regulated equity base. The stock’s valuation is anchored to an SOTP where regulated equity is being valued at a P/B multiple (the report uses a 2.3x multiple on FY29E regulated equity), and the introduced INR400 12-month TP reflects that SOTP. The thesis relies on execution of capacity additions (thermal + RE) and monetisation/value recognition from NGEL/JV assets; thermal capex being back-ended and delays to some RE CODs are flagged as execution risks. If efficiency gains, subsidiary/JV contributions or transmission/connectivity improvements do not materialise as expected, the earnings and valuation upside embedded in the TP would be at risk.

Catalysts: Sustained operational efficiency gains and O&M savings; Strong power demand supporting higher PLFs; Resolution of transmission constraints enabling NGEL and RE CODs; Delivery of capacity additions (thermal, RE and hydro) under construction; Battery storage (BESS) allocations, PSP and nuclear project progress

Risks: Delay in project execution; SEB delays and related surcharge/collection risks; Fuel supplies / coal availability disruptions; Transmission/connectivity delays affecting renewable CODs; Underperformance of subsidiaries/JVs or lower subsidiary contributions

Q1FY27 reports (for TP changes): Axis Securities: Buy TP 420; Geojit Investments Ltd.: Buy TP 419; PL Capital (Prabhudas Lilladher): Buy TP 450

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/NTPC/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-05 [Wildlife Sighting Near NTPC Dadri Township; +0.0/-0.0]: A leopard was spotted near the NTPC Dadri township, prompting a search operation. The news is a factual report about a wildlife sighting in the vicinity of NTPC's residential area, with no direct implications on the company's operations or financial performance.
- 2026-12-03 [NTPC-Eskom Technical Services Partnership; +0.85/-0.05]: NTPC Limited and Eskom Holdings SOC Ltd have signed a three-year technical services contract aimed at enhancing Eskom's power generation reliability, efficiency, flexibility, environmental compliance, renewable energy integration, skills development, and long-term energy security. The partnership leverages NTPC's extensive engineering expertise and operational experience to support Eskom's operati
- 2026-12-02 [International Collaboration with Eskom for Energy Transition and Technical Services; +0.75/-0.05]: NTPC Ltd has signed a technical services agreement with South Africa's Eskom Holdings SOC Ltd to provide advisory and support services aimed at improving the efficiency, reliability, and performance of Eskom's ageing coal-based power plants. The collaboration focuses on energy transition, plant development, maintenance, and flexibilization of coal-based stations to integrate renewable energy. This
- 2026-11-29 [NTPC Awards Contracts for Expert Supervision and Deputation Services; +0.1/-0.1]: NTPC has awarded two contracts for specialized services. The first contract is for supervision work by ex-BHEL or ex-NTPC experts during boiler overhauling, awarded to PERFECT BOILER SERVICES and Hitek Ndt Services. The second contract is for the deputation of personnel with experience from BHEL, NTPC, or other reputable organizations, awarded to Singh Enterprises and PERFECT BOILER SERVICES. Thes
- 2026-11-26 [NTPC Secures 150 MW Hybrid Power Purchase Agreement; +0.7/-0.0]: NTPC Ltd has entered into a 25-year Power Purchase Agreement (PPA) with Juniper Green Energy Ltd (through its subsidiary Juniper Green Gem Private Ltd) for a 150-MW wind-solar hybrid project in India. The agreement signifies NTPC's continued expansion in renewable energy procurement. The project is slated to commence electricity supply and the PPA term on June 30, 2028. While the location details 
- 2026-11-23 [NTPC Barh Stage-II FGD Project Procurement; +0.0/-0.0]: NTPC has awarded a contract for the supply of 52 temporary transmitter junction boxes for its Barh Stage-II 2x660MW Flue Gas Desulfurization (FGD) project. This procurement is essential for the ongoing development and environmental compliance of the power plant.
- 2026-11-23 [NTPC Cooling Tower Maintenance Contract; +0.0/-0.0]: NTPC has awarded a contract for the replacement of header pipes in a Stage-3 cooling tower. This maintenance activity is crucial for ensuring the continued efficient and safe operation of the power plant's cooling infrastructure.
- 2026-11-23 [NTPC-Supported Karthikapally Road Renovation; +0.0/-0.0]: A contract has been awarded for the renovation of roads in Ward 11 and 12 of Karthikapally GP, as part of the 2026-27 annual plan. This project involves NTPC, likely as part of its community development or local infrastructure support initiatives.
- 2026-11-20 [Jharkhand Site Accident; +0.0/-0.9]: NTPC Ltd. reported an accident at one of its sites in Jharkhand on November 18, which resulted in three fatalities and two injuries.
- 2026-11-19 [NTPC's Procurement for Battery Energy Storage System (BESS) Project; +0.7/-0.0]: NTPC Ltd has placed an order valued at over 1 billion Indian rupees (approximately $10.70 million) with Waaree Transpower, a subsidiary of Waaree Energies. This order is for the supply of inverter duty transformers, which are essential components for NTPC's battery energy storage system (BESS) project. This procurement highlights NTPC's continued investment in renewable energy infrastructure and i
- 2026-11-18 [NTPC Share Price Decline Post-Accident; +0.0/-1.0]: Following the fatal accident at its Jharkhand project site, NTPC's shares experienced a decline of 1.1%, indicating an immediate negative market reaction to the operational incident.
- 2026-11-18 [Fatal Accident at NTPC's Jharkhand Project; +0.0/-0.95]: An accident occurred at NTPC's North Karanpura project in Tandwa, Chatra district, Jharkhand, where a conveyor belt structure collapsed. The incident resulted in the deaths of three workers, employed by contractors Simplex Infrastructures and Thyssenkrupp, and injuries to two others. The Chief Minister of Jharkhand expressed condolences, and NTPC has initiated a detailed investigation into the cau
- 2026-11-18 [NTPC Initiates Waste-to-Hydrogen Project; +0.95/-0.0]: NTPC, through its research and development arm NETRA, has launched a pilot waste-to-hydrogen project. PyroGenesis' subsidiary, Pyro Green-Gas, has been awarded a contract to supply syngas cleaning and hydrogen separation technology for this plant. The facility, expected to be a first of its kind in India, aims to convert municipal solid waste into high-purity hydrogen (99.99% purity, 90% recovery)
- 2026-11-17 [Power Plant Maintenance & Overhauls; +0.3/-0.0]: NTPC Ltd has awarded multiple contracts for essential maintenance, overhauling, and replacement of critical components across several of its power generation units. These include the replacement of exciter rotors and exciter overhauling at Talcher STPS (Unit-4, 500MW) and Rihand Project (Unit 5, 500MW). Capital overhauls of generators and auxiliaries are planned for Ramagundam STPS (Units 5 & 7, 5
- 2026-11-16 [NTPC Operational Tenders and Contract Awards; +0.05/-0.05]: NTPC Ltd. has initiated and awarded contracts for several key operational activities. These include tenders for facility management services and fly ash brick manufacturing work, indicating ongoing maintenance and a focus on sustainable waste utilization. Additionally, contracts have been awarded for the procurement of limestone and associated freight charges, which are essential for the company's
- 2026-11-15 [Operational Efficiency & Energy Audit; +0.7/-0.1]: NTPC Singrauli has initiated an energy audit for its ash handling system. Tenders were invited and contracts awarded to multiple firms, including Quality Vista (Opc) Private Limited, Eco Energy Solution, and CARBONEDGE ENERGY SOLUTIONS, to conduct this audit. This indicates a focus on assessing and improving operational efficiency and potentially optimizing energy consumption within the plant's as
- 2026-11-14 [CCTV System Maintenance Tender; +0.0/-0.0]: NTPC-SI (likely a subsidiary or plant of NTPC Ltd) has invited a tender for a bi-ennial maintenance contract for its CHP CCTV system. This indicates routine operational maintenance activities for the company's infrastructure.
- 2026-11-11 [NTPC's Participation in Coal/Lignite Gasification Scheme; +0.4/-0.0]: NTPC Limited has submitted two applications under Round 2 of the Ministry of Coal's ₹37,500 Crore scheme, which aims to promote surface coal/lignite gasification projects. This indicates NTPC's proactive engagement in strategic energy initiatives and potential future investments in this sector. Round 2 of the scheme has concluded, and Round 3 is now open for further applications.
- 2026-11-09 [NTPC Stock Recommendation and Technical Outlook; +0.85/-0.05]: NTPC is recommended by market experts as a 'buy' for long-term investors, particularly those seeking a safer option with additional income through dividends, due to its strong fundamentals. It is often compared favorably with Power Grid Corporation for secondary investors. Technically, NTPC shares have support at Rs.310 and Rs.300, face resistance at Rs.330, and could potentially reach Rs.350 in t
- 2026-11-02 [Q2 Financial Performance and Analyst Outlook; +0.85/-0.05]: NTPC Ltd reported a robust Q2 performance, with standalone profit increasing by 14.3% to 53.2 billion rupees and revenue rising by 16.8%. This positive financial update led to a 3.7% surge in its stock price. Citi Research attributed the strong results to leverage to demand, higher utilization, better fixed-cost recovery, and selective merchant generation, consequently raising its earnings estimat
- 2026-10-31 [NTPC Q2 FY27 Financial Performance and Interim Dividend; +0.85/-0.05]: NTPC Ltd reported robust financial results for Q2 FY27, with a significant 38.7% year-on-year increase in consolidated net profit, reaching Rs. 7,029.56 crore. The company's consolidated revenue from operations also saw a substantial rise of 21.2% to Rs. 54,269.95 crore, and EBITDA grew to Rs. 15,627 crore. In conjunction with these strong results, NTPC announced its first interim dividend for FY2
- 2026-10-30 [Capacity Expansion and Renewable Energy Development; +0.8/-0.0]: NTPC's unit has declared the commercial operation of a 95.6 MW solar project at Kalasar, marking an expansion in its renewable energy portfolio. This new addition contributes to the NTPC Group's updated total installed capacity of 91,668 MW, with its commercial capacity now standing at 90,588 MW. This signifies continued operational growth and a focus on increasing renewable energy generation.
- 2026-10-30 [NTPC Group Capacity Expansion and Solar Project Commissioning; +0.8/-0.0]: NTPC Ltd. has announced the commercial operation of a 95.6 MW unit at its Kalasar Solar Project, signifying an expansion in its renewable energy portfolio. This development contributes to the NTPC Group's overall operational scale, with its total installed capacity now standing at 91,668 MW and commercial capacity at 90,588 MW. This indicates continued growth and the successful commissioning of ne
- 2026-10-29 [BESS Project Commercial Operation; +0.8/-0.1]: NTPC Vidyut Vypar Nigam's Battery Energy Storage System (BESS) project, with a capacity of 250 MW / 500 MWh, has been officially declared commercial. This signifies the project is now operational and contributing to the company's business portfolio.
- 2026-10-22 [NTPC Stock Hits 52-Week Low; +0.0/-0.9]: NTPC Ltd's stock, along with 73 other companies from the BSE 500 index, reached a 52-week low on Thursday, indicating a significant decline in its market valuation.
- ... 23 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Capacity commissioned and pipeline** (`capacity_gw`, shared; infra / power_generation): GW operational; additions in the quarter vs the FY target; under construction. row in B: 91,506 MW (Q2 FY27, ok)
- **Plant availability / PLF** (`plant_availability_plf`, shared; infra / power_generation): PAF and PLF for thermal; above or below normative availability. row in B: 73.53% % (Q2 FY27, ok)
- **Regulated equity / RoE base** (`regulated_equity`, shared; infra / power_generation): growth in regulated equity (for regulated utilities). row in B: 92,926 Rs cr (Q2 FY27, ok)
- **Fuel and cost pass-through** (`fuel_cost_passthrough`, shared; infra / power_generation): under-recoveries, fuel cost trend, merchant realisation. row in B: 26 Rs per kWh (Q2 FY27, ok)
- **Receivables** (`receivable_days`, shared; infra / power_generation): discom dues and days; LPS scheme status. row in B:   (Q2 FY27, not_disclosed)
- **Profit (low weight)** (`pat`, shared; infra / power_generation): adjusted PAT YoY. row in B: 4,519 Rs cr (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

