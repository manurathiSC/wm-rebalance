# NHPC: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**NHPC Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NHPC/`.

- **infra** (SCTR_0005): universe; sub-sector **power_generation** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/NHPC.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: NHPC
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/NHPC/broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json", kind: broker, period: "Q2 FY27 results (standalone quarterly table); FY25A to FY28E model", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/NHPC/concall/Q2FY27/OverallSummary_NHPC_Q2FY27_6af7d81a513529a3b5894986.txt", kind: concall_summary, period: "H1 FY27 / Q2 FY27", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/NHPC/concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json", kind: concall_summary, period: "H1 FY27 / Q2 FY27", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/NHPC/concall/Q2FY27/Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json", kind: concall_summary, period: "H1 FY27 / Q2 FY27", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/NHPC/concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json", kind: concall_summary, period: "H1 FY27 / Q2 FY27 (outlook)", doc_date: 2026-11-13}
business_type: regulated_return
template_fit: partly_fits
template_fit_reason: "Hydro assets earn a regulated return on equity under CERC tariffs (17% RoE assumption and tariff orders, concall). The renewable portfolio sells power under PPAs (contracted_cash_flow), and incentive income is a separate line (Rs 103 cr in H1 FY27 vs Rs 265 cr, concall Neg). The label used is the nearest fit."
template_fit_source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Parbati-II, Subansiri); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (RoE, PPA); concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (incentives)"
segments:
  - {name: "Standalone operating hydro (7,501 MW operational, incl. Subansiri 1,250 MW)", what_it_does: "run-of-river and storage hydro sold under CERC tariffs; standalone revenue Q2 FY27 INR mn 44,066 (= Rs 4,407 cr (d))", share: "not_in_document (all standalone revenue; no split by plant)", base: "standalone", source: "broker p.2 (asset summary; quarterly table)"}
  - {name: "Subansiri Lower (within standalone hydro): 8 x 250 MW, 1,250 MW commissioned, 750 MW left", what_it_does: "largest hydro project under construction; 5 of 8 units commissioned; final unit by June 2027; revenue booked at 80% of filed tariff pending the interim tariff order", share: "none in revenue yet beyond part commissioning", base: "project", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Subansiri bullet); broker p.1"}
  - {name: "Parbati-II (within standalone hydro): 800 MW", what_it_does: "4 x 200 MW hydro; Q2 FY27 PBT Rs 215 cr vs loss of Rs 164 cr a year ago; tariff order pending", share: "not_in_document", base: "project", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Parbati-II bullet); broker p.2"}
  - {name: "Parbati-III (within standalone hydro): 520 MW", what_it_does: "hydro station; added Rs 80 cr PBT in Q2 FY27 (company)", share: "not_in_document", base: "project", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Parbati-II bullet); broker p.2"}
  - {name: "Teesta-V (within standalone hydro): 510 MW", what_it_does: "resumed after flood damage last year; H2 FY27 PAT guided at Rs 100-150 cr (company)", share: "not_in_document", base: "project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Teesta-V bullets); broker p.2"}
  - {name: "Standalone renewable energy (operating 400 MW: wind 50, solar 50 and 300)", what_it_does: "wind and solar; 1,190 MW under construction (company); CPSU 1,000 MW solar delayed by connectivity; not to be hived off until commissioning", share: "not_in_document", base: "standalone", source: "broker p.2; concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (RE bullets)"}
  - {name: "Subsidiary operating hydro: Indrasagar 1,000 MW and Omkareshwar 520 MW (storage)", what_it_does: "storage hydro in Madhya Pradesh held through subsidiaries; NHDC generation fell 59% YoY to 1.4 BU in Q2 FY27", share: "not_in_document", base: "subsidiaries", source: "broker p.3; broker p.1"}
  - {name: "Subsidiary operating RE: 161.7 MW (Kalpi-BSUL 65, Omkareshwar floating solar 88, NHDC ground solar 8, Ajmer 0.7)", what_it_does: "solar and floating solar under subsidiaries", share: "not_in_document", base: "subsidiaries", source: "broker p.3"}
  - {name: "Hydro under construction, standalone: Subansiri Lower (balance), Dibang 2,880 MW, Teesta-VI 500 MW, Uri-I Stage-II 240 MW, Dulhasti Stage-II 260 MW", what_it_does: "anticipated cost INR mn 7,68,179 (= Rs 76,818 cr (d)); provisional spend INR mn 3,77,821 (= Rs 37,782 cr (d)) per broker table", share: "none in revenue yet", base: "project", source: "broker p.3; concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (project bullets)"}
  - {name: "Hydro under construction, subsidiaries: Pakal Dul 1,000 MW, Kiru 624 MW, Kwar 540 MW, Rangit-IV 120 MW, Ratle 850 MW", what_it_does: "subsidiary projects; anticipated cost INR mn 2,98,856 (= Rs 29,886 cr (d)); provisional INR mn 1,78,152", share: "none in revenue yet", base: "subsidiaries", source: "broker p.3; concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (project bullets)"}
  - {name: "Pipeline and new approvals: Kamala HEP (JV with Arunachal Pradesh govt), Etalin 3,097 MW, Sawalkot, Subansiri Upper, Indira Sagar-Omkareshwar PSP 640 MW", what_it_does: "Kamala: CCEA approved Rs 26,070 cr; Etalin: all clearances but CCEA; Sawalkot: PIB cleared; Subansiri Upper: nascent; Indira Sagar-Omkareshwar PSP: tendering", share: "none yet", base: "project", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (approvals bullet); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (pipeline bullets)"}
  - {name: "Pumped storage MoUs (within pipeline)", what_it_does: "MoUs: Maharashtra 6 GW, Andhra Pradesh 5 GW, Madhya Pradesh 3 GW, Rajasthan 3.5 GW, Gujarat and Odisha about 1 GW each (d) total about 19.5 GW; company says 18 GW at DPR/PFR stage", share: "none yet", base: "project", source: "broker p.4; concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (pumped storage bullets)"}
company_leads_with:
  - {fact: "Parbati-II and Parbati-III added Rs 460 cr of incremental PBT in Q2 FY27 (d): Parbati-II swung from a Rs 164 cr loss to Rs 215 cr PBT, +Rs 380 cr YoY; Parbati-III +Rs 80 cr", period: "Q2 FY27 vs Q2 FY26", base: "consolidated per concall", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Parbati-II and Parbati-III bullet)"}
  - {fact: "Incentive income fell to Rs 59 cr in Q2 FY27 from Rs 253 cr (-Rs 194 cr, -77% (d) 59 / 253 = 0.23) and to Rs 103 cr in H1 from Rs 265 cr (-61% (d)), offsetting part of the gain", period: "Q2 FY27; H1 FY27", base: "not stated", source: "concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (incentive bullet)"}
  - {fact: "Q2 FY27 PAT Rs 1,549 cr, +52% YoY (about +Rs 530 cr (d)); revenue Rs 4,482 cr, +33%; H1 FY27 PAT Rs 2,645 cr, +27%", period: "Q2 FY27; H1 FY27", base: "consolidated", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (earnings bullet)"}
  - {fact: "Plant availability (PAF) 92.24% in Q2 FY27 vs 78.58% a year ago (+17% (d)); H1 FY27 86.67%; Q2 generation 13,935 MU, +17%", period: "Q2 FY27; H1 FY27", base: "PAF: standalone (broker p.2) and company; generation: consolidated (concall)", source: "broker p.1, p.2; concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (operating bullet)"}
  - {fact: "Kamala HEP (Arunachal Pradesh) approved by CCEA at Rs 26,070 cr, to be built through a JV with the state government", period: "H1 FY27 to date (concall Nov-26)", base: "project (NHPC stake not stated)", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (approvals bullet); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Kamala bullet)"}
  - {fact: "Subansiri Lower: 1,250 MW of 8 x 250 MW commissioned (unit 5 added); Rs 26,936 cr spent of Rs 30,072 cr estimated; final unit by June 2027", period: "Nov-26", base: "project", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Subansiri bullet); broker p.1"}
memory_draft_check: []
kpis:
  - {id: revenue_consolidated, name_in_document: "Revenue from operations", unit: "Rs cr", disclosed: yes, where: "concall Pos file (not in broker)", kind: own, latest: {value: 4482, period: "Q2 FY27", base: consolidated, source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (earnings bullet)"}}
  - {id: pat_consolidated, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "concall Pos file", kind: own, latest: {value: 1549, period: "Q2 FY27", base: consolidated, source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (earnings bullet)"}}
  - {id: revenue_standalone, name_in_document: "Net Sales", unit: "INR mn", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 44066, period: "Q2 FY27", base: standalone, source: "broker p.2 (standalone quarterly table)"}}
  - {id: ebitda_standalone, name_in_document: "EBITDA", unit: "INR mn", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 29056, period: "Q2 FY27", base: standalone, source: "broker p.2 (margin 65.9%)"}}
  - {id: adj_pat_standalone, name_in_document: "Adjusted PAT", unit: "INR mn", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 15255, period: "Q2 FY27", base: standalone, source: "broker p.2"}}
  - {id: paf, name_in_document: "PAF (%)", unit: "%", disclosed: yes, where: "broker p.2; concall Pos file", kind: own, latest: {value: 92.24, period: "Q2 FY27", base: "plant-level (company)", source: "broker p.2; concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (operating bullet)"}}
  - {id: generation, name_in_document: "Generation", unit: "MU", disclosed: yes, where: "concall Pos file", kind: own, latest: {value: 13935, period: "Q2 FY27", base: consolidated, source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (operating bullet); broker p.2 shows 12,318 MU standalone"}}
  - {id: incentive_income, name_in_document: "Total incentives", unit: "Rs cr", disclosed: yes, where: "concall Neg file", kind: own, latest: {value: 59, period: "Q2 FY27", base: "not stated", source: "concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (incentive bullet)"}}
  - {id: other_income_standalone, name_in_document: "Other Income", unit: "INR mn", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 2037, period: "Q2 FY27", base: standalone, source: "broker p.2"}}
  - {id: finance_cost_standalone, name_in_document: "Finance Cost", unit: "INR mn", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 5523, period: "Q2 FY27", base: standalone, source: "broker p.2 (+105% YoY)"}}
  - {id: receivables_reported, name_in_document: "Reported receivables", unit: "Rs cr", disclosed: yes, where: "concall Neg file", kind: own, latest: {value: 4283, period: "30-Sep-26", base: "not stated", source: "concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (receivables bullet)"}}
  - {id: capex_spent_h1, name_in_document: "Capex spent (FY27 target Rs 14,300 cr)", unit: "Rs cr", disclosed: yes, where: "concall Plan file; broker p.1", kind: own, latest: {value: 6500, period: "H1 FY27 (to Nov-26)", base: "not stated", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (FY27 capex bullet); broker p.1 (INR 65bn YTD)"}}
  - {id: borrowings, name_in_document: "Borrowings", unit: "INR mn", disclosed: yes, where: "broker p.5", kind: own, latest: {value: 442175, period: "31-Mar-26 (FY26A)", base: standalone, source: "broker p.5 (balance sheet)"}}
guidance:
  - {item: "FY27 capex", status: given, value: "Rs 14,300 cr (INR 143bn); Rs 6,500 cr spent in H1", perimeter: "not stated (broker p.1 uses INR 143bn; concall gives consolidated capex only from next year)", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (FY27 capex bullet); broker p.1"}
  - {item: "Capex from FY28 onward and 10-year plan", status: given, value: "about Rs 14,000-15,000 cr a year; about Rs 1,11,000 cr over 10 years incl. about Rs 40,000 cr equity", perimeter: "consolidated (concall wording)", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (capex bullets); concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (funding bullet)"}
  - {item: "Capacity additions", status: given, value: "1,744 MW this FY; 250 MW Subansiri and 1,000 MW Pakal Dul in FY28; 1,390 MW FY29; 1,000 MW FY30. Broker: 3.7 GW through FY28, 2.5 GW hydro", perimeter: "not stated (concall); broker: not stated", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (commissioning bullet); broker p.1"}
  - {item: "FY28 PAT", status: given, value: "Rs 6,000-6,400 cr", perimeter: "not stated", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (funding bullet)"}
  - {item: "EBITDA", status: given, value: "current Rs 6,000-7,000 cr, rising to about Rs 10,000 cr on a full-year basis after Subansiri and Pakal Dul", perimeter: "not stated", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (medium-term bullet); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (EBITDA bullets)"}
  - {item: "Subansiri Lower earnings", status: given, value: "PAT about Rs 1,500-1,600 cr at 17% core ROE plus 4-5% incentives; AFC about Rs 5,500 cr a year; full PAT from FY29", perimeter: "Subansiri Lower project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Subansiri bullets)"}
  - {item: "Parbati-II", status: given, value: "revenue about Rs 2,400 cr a year; PAT about Rs 680 cr; EBITDA margin 60-65%", perimeter: "Parbati-II project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Parbati-II bullets); see flags on tariff"}
  - {item: "Teesta-V H2 FY27 profit", status: given, value: "Rs 100-150 cr", perimeter: "Teesta-V project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Teesta-V bullet)"}
  - {item: "Project commissioning dates", status: given, value: "Pakal Dul two units Mar-27, fully by Jun-27; Kiru all units Mar-27; Rangit-IV Dec-26; Kwar May-28; Teesta-VI Sep-29; Dibang Feb-32; CPSU 100 MW AP Jan-27 and 600 MW Gujarat Nov-27", perimeter: "project-level", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (projects bullet); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (projects and CPSU bullets)"}
  - {item: "Funding and dividends", status: given, value: "no fresh equity needed for the capex plan (internal accruals); debt repayment Rs 2,800-3,000 cr and dividends about Rs 1,800 cr in FY28", perimeter: "consolidated (concall wording)", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (funding bullets)"}
  - {item: "Debt", status: not_in_this_document, value: null, perimeter: "Sep-26 balance sheet not in pack", source: "broker p.5 (FY26A only); concall Pos file (no debt figure)"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [pb_vs_regulated_roe]
  cross_check: [pe_on_5y_avg_eps, dividend_yield, ev_ebitda_ttm]
  not_used: ["ev_ebitda_ttm as the main measure (cost-plus hydro; debt funds a regulated equity base)", "pe_ltm alone (incentive income and Subansiri / Parbati-II revenue booked at 80% of filed tariff move reported PAT between periods)"]
  reason: "Operating hydro earns an allowed return on regulated equity under CERC tariffs, so P/B against that return is the main measure; subsidiaries, the renewable portfolio and plants still under construction are separate parts."
  follows: "infra/power_generation note section 4 (cost-plus PSU default); sotp_parts added under rule 3 because subsidiaries, renewables and a large hydro capex plan are different earning bases (NHPC is not flagged holding_company)"
  sotp_parts:
    - {part: "Standalone operating hydro (regulated equity)", method: "P/B against regulated RoE", input: "not_in_profile (regulated equity base and allowed RoE; broker p.4 gives only expected additions, concall Plan only project-level figures)"}
    - {part: "Subsidiary hydro: Indrasagar and Omkareshwar (NHDC)", method: "P/B against regulated RoE on NHPC share of equity", input: "not_in_profile (subsidiary regulated equity and NHPC ownership %; capacity and capital cost in segments, broker p.3)"}
    - {part: "Renewable portfolio (operating standalone and in subsidiaries; more under construction)", method: "EV/EBITDA on contracted PPA cash flows", input: "capacity (broker p.2, p.3; concall Plan RE bullets); RE EBITDA not_in_profile"}
    - {part: "Hydro under construction, standalone and subsidiaries (incl. unbilled Subansiri Lower units)", method: "capital spent at cost until commissioned and a tariff order is issued", input: "provisional expenditure and anticipated cost by project (broker p.3; valuation_inputs); CWIP at Sep-26 not_in_profile"}
  needs_input: ["pb_vs_regulated_roe: not computed by code (code gives pb only); regulated equity and allowed RoE not in valuation_inputs", "no Sep-26 balance sheet (no deck); pb and net debt in the csv are at 31-Mar-26, mcap at 2-Dec-26", "ev_ebitda_ttm: csv EBITDA is the FY26 fallback and its basis differs from the broker's FY26 EBITDA (broker p.5); reconcile before use", "dividend_yield: not_found in csv; dividend per share history in concall Pos (FY26) and broker p.5", "sotp_parts: regulated equity (standalone and subsidiaries), NHPC ownership % of subsidiaries, RE EBITDA, CWIP split, share count"]
valuation_inputs:
  - {fact: "Market data at broker date: CMP Rs 80; market cap INR bn 808 (= INR mn 8,08,000); 52-week range 69-87; free float 37.0%", share_count: "not stated; implied (d) 808,000 / 80 = 10,100 mn shares", source: "broker p.1 (dated 10-Nov-26)"}
  - {fact: "Equity share capital INR mn 1,00,450 (flat across FY25A-FY28E)", share_count: "not stated in pack", base: "standalone", source: "broker p.5 (balance sheet)"}
  - {fact: "Broker target price INR 72, unchanged from the report (10-Nov-26); no view taken here", source: "broker p.1, p.4 (dated 10-Nov-26)"}
  - {fact: "Borrowings INR mn 4,42,175 and cash and equivalents INR mn 11,715 at 31-Mar-26: net debt (d) INR mn 4,30,460 = Rs 43,046 cr. The broker's own FY26A ratios (net debt / equity 0.9, net debt / EBITDA 6.9, p.5) reconcile only if investments INR mn 63,823 are netted too: (d) 4,42,175 - 11,715 - 63,823 = 3,66,637; 3,66,637 / 3,99,723 = 0.92; 3,66,637 / 53,288 = 6.9", balance_sheet_date: "31-Mar-26 (FY26A); no Sep-26 balance sheet in pack", base: "standalone (broker model)", source: "broker p.5"}
  - {fact: "Net worth INR mn 3,99,723 at 31-Mar-26; investments INR mn 63,823", balance_sheet_date: "31-Mar-26 (FY26A)", base: "standalone (broker model)", source: "broker p.5"}
  - {fact: "Subansiri Lower: anticipated cost Rs 30,072 cr; provisional spend Rs 26,936 cr; 1,250 MW commissioned of 2,000 MW", base: "project (own capex)", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Subansiri bullet); broker p.3"}
  - {fact: "Parbati-II: 800 MW; design energy 3,125 MU; capital cost INR mn 1,38,751 (Rs 13,875 cr); broker tariff Rs 6.88/unit; concall tariff about Rs 8.50/unit; annual revenue about Rs 2,400 cr; PAT about Rs 680 cr", base: "project", source: "broker p.2; concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Parbati-II bullets); see flags"}
  - {fact: "Kamala HEP: CCEA investment Rs 26,070 cr; JV with Arunachal Pradesh govt; NHPC stake not stated", base: "project", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (approvals bullet); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Kamala bullets)"}
  - {fact: "Etalin 3,097 MW: consideration Rs 800 cr (concall) remains unpaid until PIB approval", base: "project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Etalin bullets)"}
  - {fact: "Dibang: anticipated cost INR mn 3,18,764 (Rs 31,876 cr); provisional INR mn 55,036; completion Feb-32 (company)", base: "project", source: "broker p.3; concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Dibang bullet)"}
  - {fact: "Teesta-VI 500 MW: anticipated cost Rs 9,167 cr; provisional Rs 5,231 cr (broker); 74% physical progress, Sep-29 (company)", base: "project", source: "broker p.3; concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (projects bullet)"}
  - {fact: "Pakal Dul (subsidiary) 1,000 MW: anticipated Rs 12,780 cr (broker) vs Rs 12,728 cr (concall); provisional spend Rs 9,141 cr (broker)", base: "project", source: "broker p.3; concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Pakal Dul bullet)"}
  - {fact: "Kiru 624 MW: estimate Rs 5,409 cr; provisional spend Rs 3,637 cr (broker). Kwar 540 MW: estimate Rs 4,526 cr; provisional spend Rs 1,708 cr (broker)", base: "project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (Kiru and Kwar bullets); broker p.3"}
  - {fact: "Ratle 850 MW (subsidiary): anticipated Rs 5,282 cr; provisional Rs 1,538 cr (broker); dam concreting started (concall)", base: "project", source: "broker p.3; concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (projects bullet)"}
  - {fact: "Pumped storage: 640 MW Indira Sagar-Omkareshwar in tendering; NHDC PSP PPA with MP govt not finalised; MoUs about 19.5 GW (d)", base: "project", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (PSP bullets); broker p.4"}
  - {fact: "Renewables under construction 1,190 MW (company); CPSU 1,000 MW solar with 300 MW commissioned at Bikaner", base: "standalone", source: "concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (RE bullets)"}
break_signals:
  - {signal: "Receivables: reported Rs 4,283 cr at 30-Sep-26 vs Rs 2,630 cr at 31-Mar-26 (+63% (d)); net of adjustments Rs 1,893 cr with Rs 290 cr over 45 days", source: "concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (receivables bullet)"}
  - {signal: "Pos file gives total receivables Rs 1,159 cr at 3-Nov-26 with Rs 6 cr over 45 days; different date and measure from the Neg file, not reconciled in the pack", source: "concall: Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (receivables bullet)"}
  - {signal: "Cost step-up as Subansiri is capitalised: Q2 finance cost Rs 5,523 mn vs Rs 2,693 mn (+105%); depreciation +40%; employee and other costs up", source: "broker p.2; concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (cost bullet)"}
  - {signal: "Standalone other income Rs 2,037 mn in Q2 FY27 vs Rs 2,623 mn (-22%); incentives down sharply", source: "broker p.2; concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (incentive bullet)"}
  - {signal: "Connectivity and grid bottlenecks: CPSU solar delayed (100 MW AP to Jan-27; 600 MW Gujarat to Nov-27)", source: "concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (delay bullet); concall: Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (CPSU bullets)"}
  - {signal: "RE growth on hold without PPAs: company will not build uncontracted RE; state utilities cautious; interstate transmission charges", source: "concall: Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json (PPA bullet)"}
  - {signal: "Promoter holding fell from 67.4% (Mar-26) to 61.4% (Sep-26); reason not in pack", source: "broker p.4 (shareholding table)"}
  - {signal: "Flood damage and hydrology: PAF 75.6% in Q3 FY26 and 62.5% in Q4 FY26 (standalone), PAF 79% FY25 and 75% FY26 (broker text)", source: "broker p.2 (PAF row); broker p.4 (outlook text)"}
web_facts: []
flags:
  - {type: deck_vs_concall, detail: "Parbati-II tariff Rs 6.88/unit (broker p.2) vs about Rs 8.50/unit (concall Plan); concall revenue about Rs 2,400 cr."}
```

## B. KPI values for NHPC (`cycles/2026Q4/data/kpi/kpi_values.csv`, 46 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 4483 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 2876 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 64 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 484 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 556 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 610 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 2194 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 1658 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 1.54 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 4.2947 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 52326.7 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 10844.9 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 4324.24 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 61.3865 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_consolidated |  | Q2 FY27 | 4,482 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | extract | ok | Pos file; up 33% YoY; basis not printed in the file |
| pat_consolidated |  | Q2 FY27 | 1,549 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | extract | ok | Pos file; up 52% YoY; broker p.1 gives consolidated PAT INR 15.5bn |
| revenue_standalone |  | Q2 FY27 | 44,066 |  |  |  | INR mn | standalone | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.2 | 2026-11-10 | extract | ok | broker standalone quarterly table |
| ebitda_standalone |  | Q2 FY27 | 29,056 |  |  |  | INR mn | standalone | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.2 | 2026-11-10 | extract | ok | broker standalone quarterly table |
| adj_pat_standalone |  | Q2 FY27 | 15,255 |  |  |  | INR mn | standalone | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.2 | 2026-11-10 | extract | ok | reported PAT is the same figure on the same page |
| paf |  | Q2 FY27 | 92.24% |  |  |  | % | consolidated | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.1 | 2026-11-10 | extract | ok | p.1 prints consolidated plant availability; p.2 standalone table prints 92.2% |
| generation |  | Q2 FY27 | 13,935 |  |  |  | MU | not stated | concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | extract | ok | Pos file; up 17% YoY; broker p.2 standalone generation is 12,318 MU |
| incentive_income |  | Q2 FY27 | 59 |  |  |  | Rs cr | not stated | concall/Q2FY27/Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | extract | ok | total incentives; H1 FY27 Rs 103 crore |
| other_income_standalone |  | Q2 FY27 | 2,037 |  |  |  | INR mn | standalone | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.2 | 2026-11-10 | extract | ok | broker standalone quarterly table |
| finance_cost_standalone |  | Q2 FY27 | 5,523 |  |  |  | INR mn | standalone | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.2 | 2026-11-10 | extract | ok | broker standalone quarterly table |
| receivables_reported |  | 30-Sep-26 | 4,283 |  |  |  | Rs cr | not stated | concall/Q2FY27/Neg_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | extract | ok | reported receivables at 30 Sep 2026; Pos file gives Rs 1,159 cr as of 3 Nov (different date) |
| capex_spent_h1 |  | H1 FY27 (to Nov-26) | 6,500 |  |  |  | Rs cr | not stated | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | extract | ok | already spent against FY27 target of Rs 14,300 cr; broker p.1 prints INR 65bn YTD |
| borrowings |  | 31-Mar-26 (FY26A) | 4,42,175 |  |  |  | INR mn | not stated | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.5 | 2026-11-10 | extract | ok | balance sheet FY26A column; basis not printed |
| capacity_gw | yes | Q2 FY27 | 7.2 |  |  |  | GW | not stated | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.4 | 2026-11-10 | extract | ok | portfolio of 7.2GW across 28 sites; Subansiri 1,250 MW commissioned (Pos); 3.7GW additions guided through FY28 (broker p.1) |
| plant_availability_plf | yes | Q2 FY27 | 92.24% |  |  |  | % | consolidated | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.1 | 2026-11-10 | extract | ok | same item as K06 paf; figure and page copied |
| regulated_equity | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched broker and concall; no company-level regulated equity figure; broker p.4 INR 65bn is an analyst expectation |
| fuel_cost_passthrough | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched broker and concall; hydro fleet with no fuel cost or under-recovery figure |
| receivable_days | yes | Q2 FY27 | 51 |  |  |  | days | not stated | concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | extract | ok | average debtor turnover days (Pos); Neg gives Rs 290 cr beyond 45 days at 30 Sep, a different basis |
| pat | yes | Q2 FY27 | 65% |  |  |  | % | standalone | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.2 | 2026-11-10 | extract | ok | YoY growth of adjusted PAT; adjusted PAT Rs 15,255 mn |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_capex | FY27 capex target reiterated at Rs. 14,300 crore; Rs. 6,500 crore already spent | FY27 | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | broker p.1 prints INR 143bn for FY27E |
| guidance_capex_from_fy28_onward_and_10_year_plan | consolidated capex expected to average about Rs. 14,000–15,000 crore annually from next year onward; about Rs. 1,11,000 crore of capex over the next 10 years, including roughly Rs. 40,000 crore equity requirement | from next year onward; next 10 | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | Pos file: annual capex of about Rs. 14,000 to Rs. 15,000 crore from next year onward |
| guidance_capacity_additions | guided for capacity additions of 3.7GW through FY28, comprising 2.5GW of hydro capacity and the balance in RE | through FY28 | broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json: p.1 | 2026-11-10 | ok | Plan file: 1,744 MW in the current year; 1,250 MW in FY28; 1,390 MW in FY29; 1,000 MW in FY30 |
| guidance_fy28_pat | FY28 target of Rs. 6,000–6,400 crore PAT | FY28 | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok |  |
| guidance_ebitda | Current EBITDA of roughly Rs. 6,000 crore to Rs. 7,000 crore is expected to rise toward Rs. 10,000 crore on a full-year basis | full-year basis, after new ass | concall/Q2FY27/Pos_NHPC_Q2FY27_6af7d81a513529a3b5894986.json | 2026-11-13 | ok | Plan file says the same |
| guidance_subansiri_lower_earnings | around Rs. 1,500-1,600 crore of PAT from Subansiri, assuming 17% core ROE and additional contribution from secondary energy and PAF incentives of 4%-5% | FY28 mainly; fully from FY29 o | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | Subansiri 1,250 MW commissioned; final unit by June 2027 (Overall file) |
| guidance_parbati_ii | expected to generate about Rs. 2,400 crore of annual revenue and PAT of about Rs. 680 crore, before considering additional incentives | annual, once tariff is settled | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | tariff flag: final tariff order awaited, next hearing 11 November; still billed at 80% of filed tariff (Overall file) |
| guidance_teesta_v_h2_fy27_profit | H2 Teesta-V profit of about Rs. 100 crore to Rs. 150 crore | H2 FY27 | concall/Q2FY27/OverallSummary_NHPC_Q2FY27_6af7d81a513529a3b5 | 2026-11-13 | ok | Plan file says the same |
| guidance_project_commissioning_dates | Pakal Dul fully commissioned by June 2027; Kiru all units by March 2027; Kwar by May 2028; Teesta-VI by September 2029; Dibang by February 2032 | by project; June 2027 to Febru | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | Rangit-IV commissioning by December 2026 is in the Pos file; Subansiri final unit by June 2027 |
| guidance_funding_and_dividends | Internal cash generation is expected to cover dividend obligations and debt repayment | not stated | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | Plan also says no fresh equity is required to fund the planned capex |
| guidance_debt | Debt repayment is estimated at roughly Rs. 2,800 crore to Rs. 3,000 crore | FY28 | concall/Q2FY27/Plan_NHPC_Q2FY27_6af7d81a513529a3b5894986.jso | 2026-11-13 | ok | no debt level guided; FY26A borrowings in borrowings row |

**Profile may be stale** (fetch agent, 2026-11-10): MoUs to develop pumped hydro storage: 6GW Maharashtra, 5GW Andhra Pradesh, 3GW Madhya Pradesh, 3.5GW Rajasthan, ~1GW Gujarat and Odisha each (source broker/Q2FY27/Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pb_vs_regulated_roe']; cross-check: ['pe_on_5y_avg_eps', 'dividend_yield', 'ev_ebitda_ttm']; not used: ['ev_ebitda_ttm as the main measure (cost-plus hydro; debt funds a regulated equity base)', 'pe_ltm alone (incentive income and Subansiri / Parbati-II revenue booked at 80% of filed tariff move reported PAT between periods)']
- reason: Operating hydro earns an allowed return on regulated equity under CERC tariffs, so P/B against that return is the main measure; subsidiaries, the renewable portfolio and plants still under construction are separate parts.; follows: infra/power_generation note section 4 (cost-plus PSU default); sotp_parts added under rule 3 because subsidiaries, renewables and a large hydro capex plan are different earning bases (NHPC is not flagged holding_company); needs input: ['pb_vs_regulated_roe: not computed by code (code gives pb only); regulated equity and allowed RoE not in valuation_inputs', 'no Sep-26 balance sheet (no deck); pb and net debt in the csv are at 31-Mar-26, mcap at 2-Dec-26', "ev_ebitda_ttm: csv EBITDA is the FY26 fallback and its basis differs from the broker's FY26 EBITDA (broker p.5); reconcile before use", 'dividend_yield: not_found in csv; dividend per share history in concall Pos (FY26) and broker p.5', 'sotp_parts: regulated equity (standalone and subsidiaries), NHPC ownership % of subsidiaries, RE EBITDA, CWIP split, share count']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 79827.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 42598.1 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 10844.87 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 3761.7 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 122426.0 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 32.55 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 18.4606 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 23.25 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 3.4175 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.257 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 3.4175 (DB freeze 2026-12-04) |
| pb | 1.9265 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 79,828 cr; rank (trading universe) 145; GICS Renewable Electricity; last results 2026-11-04.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 9,189 cr | 4,057 cr | 44.2 | 3,524 cr | 3.52 | 10.4 | 0.75 | 6,472 cr | 1,457 cr |
| 2023 | 10,607 cr | 5,257 cr | 49.6 | 3,903 cr | 3.89 | 10.9 | 0.80 | 4,705 cr | -271 cr |
| 2024 | 9,631 cr | 4,738 cr | 49.2 | 3,596 cr | 3.30 | 9.5 | 0.84 | 7,252 cr | 283 cr |
| 2025 | 10,380 cr | 4,613 cr | 44.4 | 3,007 cr | 2.91 | 7.7 | 1.00 | 5,026 cr | -3,825 cr |
| 2026 | 11,615 cr | 3,762 cr | 32.4 | 3,766 cr | 3.47 | 9.3 | 1.26 | 3,294 cr | -8,279 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 4,324 cr; 1y / 3y TTM NI CAGR 36.354 / 3.404; quality comment: valid data
- Net debt Rs 42,598 cr at 31-Mar-26 (total debt 52,327 - cash 9,729, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 10,845 cr at 30-Sep-26; gross debt FY21 23,365, FY22 26,096, FY23 29,540, FY24 32,561, FY25 39,557, FY26 52,327. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 1.93; P/E 18.5; fwd P/E 1y / 2y 17.3 / 14.4
- Estimates: FY1 revenue growth 42.265; FY1 / FY2 EPS growth 7.007 / 28.767
- Price: close 79.47; change 1m / 3m / 6m / 1y 2.2% / 4.2% / 5.8% / 3.6%; distance from 52-week high -8.5%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 61.39% (0.00 pp), MF 7.01% (0.15 pp), FII 13.17% (0.88 pp), pledged n/a%
- Street: 8 recommendations, buy ratio 0.5 (3m ago 0.5)
- Quant percentiles: quality 9.5448, STG 43.6102, LTG 7.1322, value 63.4897, RS 1y 52.5, momentum 63.6499; bottom-quintile: quality [cutoff: 0.98185, got: 0.6993], ltg [cutoff: 0.638753, got: 0.553535], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 100 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1163 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.4125 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 7.0085 | >= 2.5 |
| default probability (SDP) | 0.0951 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       in_psu, quality_score [cutoff: 0.98185, got: 0.6993], ltg_score [cutoff: 0.638753, got: 0.553535], .
Liquidity: avg Rs 86.0211 cr/day; % days 100; one-mil % 0.1163; max 0.4125.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NHPC/quarterly.csv` <- https://www.screener.in/company/NHPC/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 330 vs workbook 231.23; Mar 2025: screener 920 vs workbook 853.64; Jun 2025: screener 1131 vs workbook 1065.02; Sep 2025: screener 1219 vs workbook 1021.44 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 3052.0 | 4.0 | 1805.0 | 59.0 | 454.0 | 1666.0 | 1060.0 | 0.9 |
| Dec 2024 | 2287.0 | 11.0 | 1015.0 | 44.0 | 365.0 | 434.0 | 330.0 | 0.23 |
| Mar 2025 | 2347.0 | 24.0 | 1205.0 | 51.0 | 265.0 | 1167.0 | 920.0 | 0.85 |
| Jun 2025 | 3214.0 | 19.0 | 1802.0 | 56.0 | 413.0 | 1518.0 | 1131.0 | 1.06 |
| Sep 2025 | 3365.0 | 10.0 | 2027.0 | 60.0 | 448.0 | 1755.0 | 1219.0 | 1.02 |
| Dec 2025 | 2221.0 | -3.0 | 212.0 | 10.0 | 1449.0 | 894.0 | 321.0 | 0.22 |
| Mar 2026 | 2816.0 | 20.0 | 637.0 | 23.0 | 306.0 | -274.0 | 1549.0 | 1.45 |
| Jun 2026 | 3808.0 | 18.0 | 2352.0 | 62.0 | 407.0 | 1554.0 | 1178.0 | 1.09 |
| Sep 2026 | 4483.0 | 33.0 | 2876.0 | 64.0 | 484.0 | 2194.0 | 1658.0 | 1.54 |

## 3. Return since the last rebalance

- infra: 4.3% (2026-09-16 -> 2026-12-03); vs benchmark -2.5 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NHPC/Q2FY27/`)

Call: 2026-11-13; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89685.pdf

**Summary**

Management described a strong first half, with higher generation, better plant availability and the partial commissioning of Subansiri Lower driving materially improved revenue and profit after tax year over year. The call centered on execution across the operating fleet and the large project pipeline, with Teesta-V restored and back online, Parbati-II nearing its final tariff hearing, and several other hydro projects and construction milestones advancing on schedule. A key focus was Subansiri Lower, which had 1,250 MW commissioned after unit five was added, with two more units targeted this financial year and the final unit by June 2027; management said most of the expected cost has already been incurred and no further escalation is expected. At the same time, they noted that the full earnings benefit from Subansiri will mainly show up later, with the full top-line and PAT impact from FY29 onward, while Parbati-II is still being billed at 80% of the filed tariff. Near term, management expects H2 Teesta-V profit of about Rs. 100 crore to Rs. 150 crore and guided to continued commissioning-led growth.

**Positives**

- **Stronger Operating Performance from Higher Generation and Availability**: NHPC delivered a materially stronger operating result in FY27, with half-year generation rising 14% year over year to 23,741 MUs and Q2 generation up 17% to 13,935 MUs. Plant availability also improved meaningfully, reaching 86.67% in the half year and 92.24% in the quarter, reflecting better operating reliability across the portfolio. The improvement was driven by the partial commissioning of Subansiri Lower, stronger output from Parbati-II and Parbati-III, Karnisar Solar Power Station, and the resumption of commercial operations at Teesta-V, indicating a broad-based positive operational trend rather than a single-asset effect.
- **Robust Earnings Growth and Cash Realization**: The company translated stronger operations into higher profitability, with revenue from operations increasing 26% year over year to Rs. 8,291 crore in H1 FY27 and 33% to Rs. 4,482 crore in Q2 FY27, while PAT rose 27% to Rs. 2,645 crore in the half year and 52% to Rs. 1,549 crore in the quarter. Collections from beneficiaries also improved to Rs. 5,126 crore in H1 FY27 from Rs. 4,764 crore a year earlier, showing healthier cash realization from energy sales. Even with some offset from lower other income and higher depreciation and finance costs, the underlying earnings momentum remained clearly positive.
- **Subansiri Lower Commissioning Progress and Future Earnings Upside**: Subansiri Lower remains the key growth driver, with five of eight 250 MW units commissioned, including the successful commissioning of unit five, taking commissioned capacity to 1,250 MW. Management expects two additional units in the current financial year and the final unit by June 2027, with the project positioned to become India’s largest hydro project. The project is also near cost completion, with Rs. 26,936 crore spent out of an estimated Rs. 30,072 crore and no further cost escalation expected, while the earnings contribution is expected to ramp materially from FY28 and fully from FY29 onward, creating a major medium-term profit catalyst.
- **Turnaround and Monetization Potential at Parbati-II and Parbati-III**: Parbati-II delivered one of the clearest positive surprises, swinging from a Rs. 164 crore loss in the prior-year quarter to Rs. 215 crore of PBT in the quarter, with management highlighting a year-over-year improvement of about Rs. 380 crore. Parbati-III added another Rs. 80 crore of PBT, and together the two stations contributed Rs. 460 crore of incremental PBT. Management also outlined strong project economics for Parbati-II, including estimated annual revenue of about Rs. 2,400 crore, PAT of roughly Rs. 680 crore at a 17% return on regulated equity, and EBITDA margins in the 60% to 65% range, underscoring the asset’s future earnings potential once tariff matters are fully settled.
- **Advanced Project Execution Across the Hydropower Pipeline**: NHPC showed visible execution progress across multiple large hydro projects. Dibang has all major contracts awarded and critical Nalla diversion completed, Teesta-VI is 74% complete and still targeted for September 2029 commissioning, Uri-I Stage-II and Dulhasti Stage-II are under active execution with November 2029 timelines, Rangit-IV is 98% complete with commissioning expected by December 2026, Pakal Dul is 89% complete with phased commissioning targeted from March 2027 to June 2027, Kiru is 92% complete with reservoir filling beginning, Kwar is 42% complete but on schedule for May 2028, and Ratle has started dam concreting. This broad progress supports a strong multi-year commissioning pipeline and reinforces management’s confidence in meeting scheduled timelines.
- **New Project Approvals and Pipeline Expansion**: The company continued to expand its growth pipeline through approvals and early-stage development. Kamala HEP received Cabinet approval for Rs. 26,070 crore and is moving toward physical work after clearances and subsidiary formation, while Etalin is already at a very advanced stage with all clearances in place, tendering underway, and cabinet approval expected shortly before site work begins. The Indira Sagar-Omkareshwar pumped storage project has entered tendering and is expected to begin physical work during the current financial year. Management also highlighted a wider pumped storage opportunity set and ongoing discussions with states for floating solar, solar-plus-BESS, solar, and wind partnerships, signaling a diversified future growth platform.
- **Improving Receivables Discipline and Healthy Balance-Sheet Flexibility**: Receivables management appears to be improving, with total receivables at Rs. 1,159 crore as of 3 November and only Rs. 6 crore outstanding beyond 45 days, while average debtor turnover days stood at 51. Management said collections are coming in on time and that there is no recoverability issue, supported by the Electricity Late Payment Surcharge Rules, which have improved payment discipline across the sector. At the same time, consolidated leverage was described as manageable, with debt tied to under-construction assets being refinanced and not treated as an operating burden, while internal cash generation is expected to cover dividends, debt repayment, and a meaningful share of capex without fresh equity.
- **Strong Medium-Term Earnings and Capex Funding Outlook**: Management outlined a constructive medium-term financial outlook, with upcoming commissioning from Subansiri, Kiru, Rangit, Pakal Dul and other assets expected to lift EBITDA, top line, and bottom line over the next several years. Current EBITDA of roughly Rs. 6,000 crore to Rs. 7,000 crore is expected to rise toward Rs. 10,000 crore on a full-year basis as new assets come online, while FY28 cash generation could reach around Rs. 10,000 crore on a conservative basis. The company also expects annual capex of about Rs. 14,000 to Rs. 15,000 crore from next year onward, yet believes internal accruals will be sufficient to fund the program, including the roughly Rs. 40,000 crore equity requirement embedded in the 10-year capex plan.
- **Shareholder Returns and Dividend Support**: NHPC continued to return cash to shareholders, paying a final dividend of Rs. 0.21 per share for FY2025-26 in addition to the interim dividend of Rs. 1.40 per share, bringing total dividends for the year to Rs. 1.61 per share. This payout was supported by stronger profitability and suggests that the company is maintaining shareholder returns even while funding a large project pipeline. The combination of earnings growth, internal cash generation, and dividend payments reinforces the company’s ability to balance investment and capital returns.

**Negatives**

- **Project commissioning delays and grid connectivity bottlenecks**: The company is facing meaningful execution delays on solar projects because connectivity and evacuation capacity are constraining commissioning timelines. The 1,000 MW CPSU solar portfolio has been pushed back, with 100 MW in Andhra Pradesh now expected by January 2027 and 600 MW in Gujarat by November 2027, while other projects have also slipped to later dates. Management also acknowledged that plain-vanilla solar is increasingly limited by transmission availability and daytime oversupply, indicating that future renewable additions may continue to face scheduling uncertainty unless grid access improves.
- **Rising operating and financing cost burden from new project capitalization**: Several cost lines have increased sharply as the Subansiri Lower Project has started to flow through the income statement after part commissioning. Employee benefit expenses rose because project-related staffing and wage costs are now being charged to P&L, finance costs increased as interest on project loans began being recognized, and depreciation and amortization also moved up materially due to the same asset coming onstream. Other expenses similarly increased because of higher Subansiri-related costs and a provision for the Teesta-IV Project. These cost pressures partially offset operating gains and may continue as more capacity is commissioned.
- **Weakening incentive income and lost one-off support**: Incentive income fell sharply versus the prior year, removing an important support to earnings. Total incentives declined to Rs. 103 crore in H1 FY27 from Rs. 265 crore, and to Rs. 59 crore in Q2 FY27 from Rs. 253 crore, mainly because secondary energy incentives and PAF-based incentives dropped substantially. The prior-year periods also benefited from insurance claim income, which further depressed the reported year-on-year comparison in other income. This suggests that part of the profit improvement in the current period is being offset by the absence of earlier non-recurring support.
- **Deterioration in receivables and collection mix**: Trade receivables increased materially, indicating a less favorable working-capital position despite stronger cash realization from beneficiaries. Reported receivables rose to Rs. 4,283 crore at 30 September 2026 from Rs. 2,630 crore at 31 March 2026, while net receivables after adjustments still stood at Rs. 1,893 crore, with Rs. 290 crore outstanding for more than 45 days. Although unbilled debtors declined, the overall balance suggests collection risk remains elevated and could continue to affect cash conversion if beneficiary payments do not improve further.
- **Renewable project commercialization uncertainty and PPA risk**: The company is encountering strategic uncertainty in renewable expansion because state utilities are becoming more cautious about long-term contracting and the market is still deciding the optimal mix of solar, wind, and hybrid capacity. Management said it does not want to build projects without secured PPAs, as uncontracted capacity would create an unnecessary financial burden, and noted that interstate transmission charges are making out-of-state projects less attractive. This leaves a meaningful portion of potential renewable capacity untied for now and raises the risk that future growth could be delayed, reconfigured, or postponed until offtake visibility improves.

**Plans / guidance**

- Subansiri Lower has commissioned 5 of 8 units totaling 1,250 MW, with two additional units targeted for the current financial year and the final unit expected by June 2027; management said the project cost is largely spent at Rs. 26,936 crore out of an estimated Rs. 30,072 crore and does not expect further cost escalation.
- Management expects to commission two additional Subansiri units in the current financial year and the remaining unit by June 2027, saying the project should become India’s largest hydro project, with total anticipated cost of Rs. 30,072 crore and no further cost increase expected.
- Teesta-VI has 74% physical progress, with the tunnel identified as the main remaining challenge; management expects the project to meet its planned timeline, with commissioning targeted for September 2029.
- Management expects the Dibang Multipurpose Project to be completed by February 2032 and expressed full confidence in meeting that schedule.
- Pakal Dul HEP has reached 89% physical progress, with Rs. 10,183 crore spent out of an estimated Rs. 12,728 crore; the project is expected to be fully commissioned by June 2027, with two units targeted for March 2027 and reservoir filling planned for the end of December 2026.
- Kiru HEP has reached 92% physical progress, with Rs. 4,105 crore spent out of an estimated Rs. 5,409 crore, and reservoir filling is starting this month; management targets commissioning of all units by March 2027, implying full generation from the next financial year.
- Kwar HEP has achieved 42% physical progress and incurred Rs. 2,079 crore against an estimated cost of Rs. 4,526 crore; the project is scheduled for commissioning by May 2028 and management says it remains on its scheduled path.
- CCEA has approved Rs. 26,070 crore of investment for Kamala HEP in Arunachal Pradesh, to be implemented through a joint venture between NHPC and the Government of Arunachal Pradesh; the subsidiary formation is underway, environmental and forest clearances are in process, and management expects to begin physical work at site during this financial year.
- Formation of the project subsidiary is in process, environmental and forest clearances are still pending, and management expects those clearances this month while targeting physical work to start during the current financial year.
- Kamala HEP is moving ahead through the approval phase, with environment and forest clearances expected this month, subsidiary formation in process, and physical work targeted to start during the current financial year.
- Sawalkot, Subansiri Upper, and Etalin are being pursued as additional hydro projects, with PIB approval completed for Sawalkot, Subansiri Upper still at a nascent stage, and Etalin already cleared and under tendering ahead of expected cabinet approval.
- Etalin hydro project (3,097 MW) is in a very advanced stage, with all clearances in place and tendering already underway; management expects cabinet approval within about two months and aims to begin physical work at site during the current financial year, positioning it as the largest hydro project in India after Dibang.
- Under the 1,000 MW CPSU solar allocation, 300 MW at Bikaner, Rajasthan has already been commissioned; the remaining 100 MW in Andhra Pradesh and 600 MW in Gujarat are expected to be commissioned by January 2027 and November 2027, respectively, though both projects are being delayed by connectivity issues.
- Connectivity constraints are delaying the 1,000 MW CPSU solar portfolio, with 100 MW in Andhra Pradesh and 600 MW in Gujarat now expected by January 2027 and November 2027, respectively, instead of earlier timelines.
- The 40 MW solar project in Ganjam, Odisha and the 50 MW floating solar project in Kerala are expected to be completed by March 2027, while two 200 MW grid-connected solar projects at Khavada, Gujarat are targeted for December 2026 and September 2027 commissioning.
- NHPC is evaluating pumped storage opportunities in Maharashtra, Odisha, Madhya Pradesh, Gujarat and Andhra Pradesh, with 18 GW of PSPs currently at the DPR/PFR stage and ongoing talks with state governments on facilitation and PPAs.
- The Indira Sagar-Omkareshwar PSP (640 MW) has entered tendering, supported by NHPC’s reservoir access through the JV with the Government of Madhya Pradesh; management expects physical work to commence during the current financial year.
- The company expects physical work to commence on the Indira Sagar-Omkareshwar pumped storage project during the current financial year, following initiation of the tendering process.
- Parbati-II’s final tariff order is awaited, with the next hearing set for 11 November and management expecting it may be the final hearing before CERC reserves the order.
- Parbati-II is expected to generate about Rs. 2,400 crore of annual revenue, based on 3,125 MUs of design energy and a tariff of around Rs. 8.50 per unit.

**Delivered this quarter (executed actions)**

- NHPC’s Board approved the half-yearly financial results for the period ended 30 September 2026 and the company communicated the results to the exchanges.
- Power generation for H1 FY27 increased 14% year over year to 23,741 MUs, driven by the partial commissioning of the 2,000 MW Subansiri Lower Project, higher generation at Parbati-II, Parbati-III and Karnisar Solar Power Station, and the resumption of commercial operations at Teesta-V, while plant availability improved to 86.67% from 81.10%.
- Revenue from operations rose 26% year over year to Rs. 8,291 crore in H1 FY27 and PAT increased 27% to Rs. 2,645 crore, reflecting stronger operating performance across the portfolio.
- At Subansiri Lower, five of eight 250 MW units have been commissioned, totaling 1,250 MW, including successful commissioning of unit five on 23 October 2026, and the project has already incurred about Rs. 26,936 crore against an estimated cost of Rs. 30,072 crore, with management saying it does not expect further cost escalation.
- The Dibang Multipurpose Project has all major contracts awarded, the critical Nalla diversion completed, Rs. 5,504 crore spent through September 2026, and an estimated project cost of Rs. 31,876 crore including Rs. 6,716 crore of grant support for flood moderation and enabling infrastructure.
- Teesta-VI has achieved 74% physical progress with Rs. 5,650 crore spent through September 2026 against an estimated cost of Rs. 9,167 crore, and Teesta-V Power Station was restored after the October 2023 flash flood and restarted commercial operations in July 2026.
- Uri-I Stage-II and Dulhasti Stage-II are under active execution after civil contracts were awarded in March 2026; Uri-I Stage-II has incurred Rs. 33 crore against an estimated cost of Rs. 2,709 crore and Dulhasti Stage-II has incurred Rs. 122 crore against an estimated cost of Rs. 2,994 crore.
- Rangit-IV HEP reached 98% physical progress, with boxing up of all three units completed, reservoir filling initiated, Rs. 1,916 crore spent against an estimated cost of Rs. 2,057 crore, and commissioning expected by December 2026.
- Pakal Dul HEP reached 89% physical progress, with daylighting of HRT-I achieved on 10 June 2026, Rs. 10,183 crore spent against an estimated cost of Rs. 12,728 crore, reservoir filling planned for end-December 2026, two units targeted for March 2027, and full commissioning expected by June 2027.
- Kiru HEP reached 92% physical progress and Kwar HEP reached 42% physical progress, with Kwar showing Rs. 2,079 crore incurred against an estimated cost of Rs. 4,526 crore and management saying it remains on schedule for commissioning by May 2028.
- Ratle HEP reached 33% physical progress, with Rs. 1,749 crore spent against an estimated cost of Rs. 5,282 crore, and dam concreting began on 2 November as a key milestone toward the targeted November 2028 completion.
- Cabinet Committee on Economic Affairs approved Rs. 26,070 crore for construction of the 1,720 MW Kamala HEP in Arunachal Pradesh, to be implemented through a JV between NHPC and the Government of Arunachal Pradesh.
- NHPC is exploring pumped storage projects in Maharashtra, Odisha, Madhya Pradesh, Gujarat and Andhra Pradesh, with 18 GW currently at the DPR/PFR stage, and the 640 MW Indira Sagar-Omkareshwar PSP has already entered tendering.
- For the 640 MW Indira Sagar-Omkareshwar pumped storage project, management said physical work is expected to commence during the current financial year.
- Revenue from operations rose to Rs. 4,482 crore in Q2 FY27 from Rs. 3,365 crore, up 33%, while generation increased to 13,935 MUs from 11,870 MUs, up 17%, and plant availability improved to 92.24% from 78.58%.
- Generation expenses declined to Rs. 552 crore in H1 FY27 and Rs. 277 crore in Q2 FY27 due to lower water cess from reduced generation in J&K stations and the absence of water cess at the Uttarakhand station following a favorable High Court verdict.
- Employee benefit expenses increased in H1 FY27 and Q2 FY27 as costs of the part-commissioned Subansiri Lower Project were charged to P&L, alongside promotion, DA and other employee-related factors.
- Finance costs rose sharply in H1 FY27 and Q2 FY27 because interest on loans related to the Subansiri Lower Project started flowing through P&L after part commissioning.
- Depreciation and amortization increased to Rs. 610 crore in Q2 FY27 from Rs. 441 crore, mainly due to the part commissioning of the Subansiri Lower Project.
- Other expenses increased to Rs. 1,717 crore in H1 FY27 and Rs. 938 crore in Q2 FY27, mainly because of higher Subansiri Lower Project costs and a provision related to the Teesta-IV Project, partly offset by lower insurance premium expense at other power stations.
- ... more in `stocks/NHPC/concall/Q2FY27/` (Plan_*, Exec_*)

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 5.9** (previous 5.5 at 2026-09-07); NA: none; caps: Composite ceiling: worst dimension NNS=3 capped QS at 5.9 (uncapped would be 6.0); sector label: Utilities — power generation (hydro/renewables)

**MGS (management narrative): 8** (previous NA)
- Subansiri Lower has 5 of 8 units commissioned (1,250 MW) with two more targeted this FY and the last by June 2027; ~Rs. 26,936 crore spent of Rs. 30,072 crore with no further cost escalation expected
- Operational step-up evidenced: H1 FY27 generation +14% YoY to 23,741 MUs; Q2 +17% to 13,935 MUs; plant availability improved to 92.24% in Q2
- Financial delivery: Q2 revenue +33% YoY to Rs. 4,482 crore; Q2 PAT +52% YoY to Rs. 1,549 crore; H1 PAT +27% to Rs. 2,645 crore
- Parbati-II swung to Rs. 215 crore PBT in Q2 (from a loss), with management indicating ~Rs. 2,400 crore annual revenue potential, ~Rs. 680 crore PAT at 17% regulated ROE and 60–65% EBITDA margin post tariff finalization
- Broad execution momentum across the hydro pipeline: Rangit-IV 98% (commissioning Dec 2026), Kiru 92% (commissioning by Mar 2027), Pakal Dul 89% (phased Mar–Jun 2027), Teesta-VI 74%, Dibang major contracts awarded
- Medium-term outlook quantified: current EBITDA ~Rs. 6,000–7,000 crore expected to rise toward ~Rs. 10,000 crore on a full-year basis as new assets come online; collections improved to Rs. 5,126 crore in H1 with debtor days ~51

**RSS (risks from the call): 7** (previous NA)
- Grid connectivity/evacuation constraints delaying renewable commissioning: under the 1,000 MW CPSU solar, 100 MW (AP) now Jan 2027 and 600 MW (Gujarat) Nov 2027; other projects also slipped
- Renewable commercialization/PPA risk acknowledged — management will not build without secured PPAs; ISTS charges make out-of-state projects less attractive, implying slower or reconfigured RE growth
- Cost burden rising as Subansiri capitalization flows through P&L: higher employee costs, finance costs, and D&A; other expenses include a Teesta-IV provision, partially offsetting operating gains
- Working capital risk signaled by receivables increase to Rs. 4,283 crore (Sep 30, 2026) from Rs. 2,630 crore (Mar 31, 2026); net receivables Rs. 1,893 crore with Rs. 290 crore beyond 45 days
- Tariff/regulatory timing risk: Subansiri revenue recognized at 80% of filed tariff until interim order; Parbati-II final tariff order still awaited (final hearing slated for Nov 11)
- Mitigants articulated: Late Payment Surcharge Rules improving discipline (most payments within 45–75 days); core hydro projects largely on schedule with high completion percentages; no legal/governance enforcement issues acknowledged

**BOS (brokers' opinion): 4** (previous NA)
- Only one broker (ICICI Securities) and the stance is Maintain REDUCE with TP INR 72 vs CMP INR 80 (−10% downside), indicating limited upside conviction
- Catalysts are execution-linked rather than re-rating: commissioning/commercial operation of Subansiri units and resumed Teesta‑V/Parbati II operations
- Guided capacity additions of 3.7GW through FY28 (2.5GW hydro) and ~3.2GW likely in next 18 months are specific but framed as contingent on timely execution
- Tariff outcomes (final tariff order; revenue recognition at 80% of cost for Subansiri/Parbati II) cited as triggers, but broker stresses the re-rating has already occurred
- MoUs for pumped hydro across multiple states are long-dated/permit-dependent, reinforcing a conditional rather than high-conviction near-term upside

**BRS (brokers' risks): 6** (previous NA)
- Worst broker-flagged risk: delays in execution of large hydro/RE projects and environmental clearances could derail commissioning timelines and tariff realization
- Flooding and project damage risk highlighted as impacting generation/availability, with recent PAF softness (FY25/26: 79%/75%) evidencing hydro volatility
- Large capex and funding needs (total anticipated capital ~INR 768,179 mn; borrowings FY27E ~INR 594,123 mn) raise refinancing and execution risk if projects slip
- Broker explicitly states valuation is highly sensitive and that if commissioning/tariff outcomes do not materialize, the SoTP-based target effectively collapses
- No governance, fraud, or regulatory enforcement actions flagged by the broker; risks are operational/execution in nature rather than legal/compliance

**NPS (news positives): 8** (previous 8)
- Subansiri Lower HE Project Unit 5 (250 MW) commenced commercial operations from Oct 23, 2026 — a concrete capacity addition and revenue driver (margin +0.7 to +0.8; company-named, dated 2026-10-21).
- NHPC signed a company-specific 300 MW FDRE PPA with Essar Renewables in Andhra Pradesh (solar/wind/BESS), evidencing portfolio diversification and dispatchable RE capability (margin +0.85; dated 2026-11-04; duplicate articles treated as one event).
- Parbati-III claims settled at Rs 426.2 million vs earlier Rs 2.56 billion claim — materially reducing potential liability by ~Rs 2.13 billion (margin +0.9; dated 2026-11-19; duplicate items deduplicated).
- All positives are company-specific developments that clear the +0.2 margin filter; the commissioning of Subansiri Unit 5 is the most material anchor for the score, with the PPA and settlement reinforcing but not stacked for scoring.

**NNS (news negatives): 3** (previous 3)
- Severe violent protests against the 11,200 MW Siang Upper Multipurpose Project led to arson and the burning of NHPC’s Pasighat office, vandalism of government property, and injuries — a concrete incident with operational and social-license risk (margin −1.0; dated 2026-10-24/25; duplicates deduplicated).
- An arbitral tribunal awarded claims against NHPC of Rs 3.92 billion plus €1.5 million in a BGS–SGS–Soma dispute — a formal adverse ruling creating a significant financial liability (margin −0.95; dated 2026-09-02; duplicate item deduplicated).
- NHPC’s Rs 10.91 crore PR campaign around the Siang project was reported ineffective amid renewed violence, indicating difficulty mitigating community opposition (margin −0.8; dated 2026-10-26).
- Local standoff at Parbati-II after sudden water discharge caused property and land damage; NHPC agreed to compensation after a 12-day blockade — a company-specific operational incident (margin −0.4; dated 2026-10-04).

## 6. Broker reports (S3 `aiBrokerReport_output/NHPC/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-11-10** (Q2FY27): Reduce; TP 72 (previous None); CMP 80  [`Main_NHPC_Q2FY27_1d18f36a293dd6c3139aba59.json`]

Thesis: NHPC's Q2FY27 operational recovery is driven by higher plant availability and the resumption/commissioning of major hydro units (notably Subansiri, Teesta-V and Parbati II), which lifted consolidated generation and improved earnings. The company is guiding for 3.7GW of capacity additions through FY28 (2.5GW hydro and balance through RE) and has planned capex of INR 143bn/INR 150bn for FY27E/FY28E, underpinning medium-term volume growth. Recognition of revenue at Subansiri and Parbati II at 80% of cost and an improving PAF support near-term EBITDA and PAT recovery, but the valuation is set conservatively via an SoTP-based target price of INR 72. The report’s stance (Maintain REDUCE) reflects that the call is predicated on execution of the announced commissioning and tariff outcomes rather than on a structural re-rating that has already occurred.

Catalysts: Full commissioning and commercial operation of Subansiri units; Resumption/operation of Teesta-V and Parbati II improving availability; Guided capacity additions of 3.7GW through FY28 (2.5GW hydro); Final tariff order for Subansiri and Parbati II (revenue recognition at 80% of cost); Signed MoUs to develop pumped hydro storage (6GW Maharashtra, 5GW Andhra Pradesh, 3GW Madhya Pradesh, 3.5GW Rajasthan and ~1GW in Gujarat and Odisha)

Risks: Delay in execution of hydro and RE projects; Better-than-expected incentive income (upside to estimates and valuation mechanics); Long gestation periods and environmental clearances risk; Flooding and project damage risk impacting generation and availability

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-19 [Settlement of Parbati-III Project Claims; +0.95/-0.0]: NHPC Ltd has entered into a settlement agreement with the Patel-L&T Consortium concerning claims related to the Parbati-III Hydroelectric Project. The final settlement amount has been set at 426.2 million rupees, which is a significant reduction from the earlier claim of 2.56 billion rupees. This outcome substantially lowers NHPC's potential financial liability for the project.
- 2026-11-04 [NHPC Secures 300 MW Renewable Energy through PPA with Essar; +0.85/-0.0]: NHPC Ltd, a state-owned Navratna public sector enterprise and the country's largest hydropower developer, has signed a Power Purchase Agreement (PPA) with Essar Renewables Ltd (ERL). This agreement is for a 300 MW firm and dispatchable renewable energy (FDRE) project in Andhra Pradesh, which will utilize a combination of solar, wind, and Battery Energy Storage Systems. This PPA contributes to NHPC
- 2026-11-01 [Analyst Stock Recommendation; +0.95/-0.0]: Sumeet Bagadia, Executive Director at Choice Broking, has recommended NHPC as a 'buy' stock under Rs.100. The recommendation specifies a buy price of Rs.77.74, a target price of Rs.85, and a stop-loss of Rs.73.80, suggesting a positive outlook for its short-term stock performance.
- 2026-10-26 [Escalating Protests and Project Opposition for Siang Dam; +0.0/-0.9]: NHPC's proposed 11,200-MW Siang Upper Multipurpose Project (SUMP) is facing violent protests in Arunachal Pradesh, leading to arson, vandalism, and damage to NHPC's office and property. Local communities, particularly the indigenous Adi community, strongly oppose the project due to fears of displacement, submergence of ancestral lands, loss of livelihoods, and environmental devastation. This unres
- 2026-10-26 [Ineffectiveness of NHPC's PR Campaign Amidst Violence; +0.0/-0.8]: NHPC's substantial Rs 10.91 crore public relations campaign, aimed at building local support and countering negative discourse around the Siang dam project, has proven ineffective. The latest wave of violent protests occurred during the extended outreach period, forcing the withdrawal of PR agency staff and resulting in property damage. This indicates a failure to manage stakeholder perceptions an
- 2026-10-26 [Siang Dam Project's Strategic Importance and Political Divisions; +0.2/-0.3]: The Siang dam project, currently in the pre-feasibility survey stage, is deemed strategically important by the government, partly as a response to China's upstream dam plans, with intentions to proceed with the PFR. However, its implementation is marked by significant political divisions and lack of consensus. While the Chief Minister advocates for dialogue, local politicians offer conflicting nar
- 2026-10-25 [Protests and Violence Against NHPC Project; +0.0/-1.0]: Hundreds of protesters, including those identifying as 'Gen Z' and various local organizations (Adi Bane Kebang United, SUMP Affected Area Youth Association, Siang Indigenous Farmers' Forum Youth Wing, Adi Galo Welfare Society), engaged in violent demonstrations against the proposed 11,200 MW Siang Upper Multipurpose Project (SUMP) in Arunachal Pradesh. The protests led to the burning of NHPC's Pa
- 2026-10-24 [Protests and Vandalism at NHPC Site; +0.0/-1.0]: Protesters in Arunachal Pradesh burned an NHPC office and vandalized MLAs' houses in Pasighat. This incident signifies significant civil unrest and potential operational disruption or damage to NHPC assets due to dam-related issues, posing risks to company property and local relations.
- 2026-10-22 [Kamala Hydel Project: Forest Clearance & Environmental/Social Concerns; +0.25/-0.45]: NHPC Ltd. is seeking forest clearance from the Union Environment Ministry to divert 3,278 hectares of high-conservation-value forest land in Arunachal Pradesh for its nearly Rs 24,000 crore, 1,720 MW Kamala hydroelectric project. This diversion would entail felling over 23.4 lakh trees. While compensatory afforestation is proposed in Madhya Pradesh, the project faces significant environmental conc
- 2026-10-21 [Commercial Operation of Subansiri Lower HE Project Unit 5; +0.8/-0.0]: NHPC Ltd has announced that Unit 5, with a capacity of 250 MW, of its Subansiri Lower Hydroelectric Project will commence commercial operations from October 23, 2026. This signifies an expansion of the company's operational capacity and future revenue generation potential.
- 2026-10-04 [NHPC Resolves Local Standoff and Compensation for Water Discharge Incident; +0.2/-0.6]: NHPC's Parbati-II power station resolved a 12-day standoff with local residents in Sainj Valley, Kullu district, leading to the reopening of the Sainj-Raila road. The conflict arose from a sudden water discharge from an auxiliary tunnel on September 19, which damaged houses, agricultural land, and a section of the road. NHPC agreed to 16 demands from residents, including compensation for the losse

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Capacity commissioned and pipeline** (`capacity_gw`, shared; infra / power_generation): GW operational; additions in the quarter vs the FY target; under construction. row in B: 7.2 GW (Q2 FY27, ok)
- **Plant availability / PLF** (`plant_availability_plf`, shared; infra / power_generation): PAF and PLF for thermal; above or below normative availability. row in B: 92.24% % (Q2 FY27, ok)
- **Regulated equity / RoE base** (`regulated_equity`, shared; infra / power_generation): growth in regulated equity (for regulated utilities). row in B:   (Q2 FY27, not_disclosed)
- **Fuel and cost pass-through** (`fuel_cost_passthrough`, shared; infra / power_generation): under-recoveries, fuel cost trend, merchant realisation. row in B:   (Q2 FY27, not_disclosed)
- **Receivables** (`receivable_days`, shared; infra / power_generation): discom dues and days; LPS scheme status. row in B: 51 days (Q2 FY27, ok)
- **Profit (low weight)** (`pat`, shared; infra / power_generation): adjusted PAT YoY. row in B: 65% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

