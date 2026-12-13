# INDUSTOWER: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**Indus Towers Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/INDUSTOWER/`.

- **infra** (SCTR_0005): universe; sub-sector **telecom_towers** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/INDUSTOWER.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: INDUSTOWER
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/INDUSTOWER/broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b90.json", kind: broker, period: "Q2 FY27 (broker report, no deck for Q2 FY27)", doc_date: 2026-10-28}
  - {path: "cycles/2026Q4/stocks/INDUSTOWER/concall/Q2FY27/OverallSummary_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/INDUSTOWER/concall/Q2FY27/Pos_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/INDUSTOWER/concall/Q2FY27/Neg_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/INDUSTOWER/concall/Q2FY27/Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
business_type: contracted_cash_flow
template_fit: partly_fits
template_fit_reason: "Tower and co-location rentals (service revenue, about 64% of Q2 FY27 revenue) fit contracted_cash_flow; the company says new and renewed contracts run a minimum of 10 years. Energy reimbursements (about 36%) are a pass-through at a negative spread (energy EBITDA margin -3.7%), which does not fit this label."
template_fit_source: "broker p.6, p.8"
segments:
  - {name: "Passive infrastructure: towers and co-locations (rental)", what_it_does: "Rents tower space and co-location slots to telcos; service revenue covers rentals, 5G loading and escalations", share: "about 64% of Q2 FY27 revenue (d) 54,410 / 85,156", base: "consolidated reported revenue, Q2 FY27", source: "broker p.8"}
  - {name: "Leaner towers (within passive infrastructure)", what_it_does: "Smaller sites; overall leaner tower count about 14.04k", share: "not_in_this_document", base: "n/a", source: "broker p.7"}
  - {name: "Energy reimbursement: power and fuel for tower sites", what_it_does: "Passes through power and fuel cost to telcos (diesel and grid); earns a small negative spread", share: "about 36% of Q2 FY27 revenue (d) 30,696 / 85,156", base: "consolidated reported revenue, Q2 FY27", source: "broker p.8"}
  - {name: "IBS and built-to-suit hybrids for public infrastructure (airports, metros, tunnels)", what_it_does: "In-building solutions and built-to-suit sites; market share gains in new IBS deployments for two years", share: "very small share of rental revenue; not quantified", base: "rental revenue", source: "broker p.6"}
  - {name: "Africa tower business (Uganda, Zambia; Nigeria planned)", what_it_does: "Tower deployments for telcos in Africa; Airtel is the primary anchor customer", share: "not_in_this_document", base: "n/a", source: "broker p.2, p.6; concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json"}
company_leads_with:
  - {fact: "Africa: tower deployments began in late Q2 FY27 in Uganda and Zambia (concall: revenue has started there); Nigeria due in Q3 FY27; Airtel is the anchor; no agreement signed with other telcos yet (new business, no base for a % change)", period: "late Q2 FY27 to Q3 FY27", base: "Africa operations, company level", source: "concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json; broker p.2"}
  - {fact: "Bad-debt base effect: reversal of INR 1,952m in Q2 FY26 vs INR 101m in Q2 FY27 (d) swing -INR 1,851m, -94.8%; reported EBITDA +0.4% YoY (flat), recurring EBITDA +4.6% YoY", period: "Q2 FY27 vs Q2 FY26", base: "consolidated", source: "broker p.8; broker p.7"}
  - {fact: "Net macro tenancy additions 7,903 in Q2 FY27 vs 4,236 in Q1 FY27 (d) +86.6%; tenancy ratio 1.63x (1.62x in Q1); net macro tower adds 2,869", period: "Q2 FY27", base: "company operating KPI; perimeter not stated", source: "broker p.7; broker p.9 Exhibit 8"}
  - {fact: "Net cash excluding leases fell about INR 29.7b QoQ to about INR 34.3b, mainly the dividend payment (d) 34.3 + 29.7 = 64.0 implied at Q1, so -46.4% QoQ (29.7 / 64.0); from about INR 49.3b at end-FY26", period: "30-Sep-26", base: "consolidated, excl. leases", source: "broker p.7"}
  - {fact: "Reported capex INR 23,992m, +39.6% QoQ (broker attributes it to a second tenant and battery replacement); cash capex INR 16.3b, down from INR 18b in Q1", period: "Q2 FY27", base: "consolidated", source: "broker p.9 Exhibit 8; broker p.7"}
  - {fact: "Energy: diesel consumption down 11% YoY; energy EBITDA loss INR -1,136m vs -1,416m a year ago (d) -19.8% YoY (the printed -19.6% is the QoQ change vs -1,413m); energy EBITDA margin -3.7%", period: "Q2 FY27", base: "consolidated", source: "broker p.8; broker p.8 Exhibit 5; concall: Pos_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json"}
  - {fact: "Revenue INR 85,156m (+1.0% QoQ, +4.0% YoY); service revenue INR 54,410m (+3.8% YoY); energy reimbursements INR 30,696m (+4.2% YoY); recurring PAT INR 17,852m (+0.9% QoQ, +5.4% YoY)", period: "Q2 FY27", base: "consolidated", source: "broker p.8"}
kpis:
  - {id: total_towers_eop, name_in_document: "Total towers (#) / EoP macro towers", unit: "#", disclosed: yes, where: "broker p.8; broker p.9 Exhibit 8", kind: own, latest: {value: 270480, period: "Q2 FY27 (EoP)", base: "company total; perimeter not stated", source: "broker p.8"}}
  - {id: macro_tower_net_adds, name_in_document: "Net macro tower additions", unit: "#", disclosed: yes, where: "broker p.7; broker p.9 Exhibit 8", kind: own, latest: {value: 2869, period: "Q2 FY27", base: "company", source: "broker p.7"}}
  - {id: tenancy_net_adds, name_in_document: "Net macro tenancy (co-location) additions", unit: "#", disclosed: yes, where: "broker p.7; broker p.9 Exhibit 8", kind: own, latest: {value: 7903, period: "Q2 FY27", base: "company", source: "broker p.7"}}
  - {id: tenancy_ratio, name_in_document: "Tenancy ratio (end-period)", unit: "x", disclosed: yes, where: "broker p.7; broker p.8", kind: own, latest: {value: 1.63, period: "Q2 FY27 (EoP)", base: "company", source: "broker p.8"}}
  - {id: total_tenants, name_in_document: "Total tenants (#)", unit: "#", disclosed: yes, where: "broker p.8", kind: own, latest: {value: 440153, period: "Q2 FY27 (EoP)", base: "company", source: "broker p.8"}}
  - {id: arpt_per_operator, name_in_document: "Sharing revenue per operator (INR/month)", unit: "INR/month", disclosed: yes, where: "broker p.7; broker p.8", kind: own, latest: {value: 41036, period: "Q2 FY27", base: "company; -1.6% YoY per broker p.8", source: "broker p.8"}}
  - {id: service_revenue, name_in_document: "Service revenues (INR m)", unit: "INR m", disclosed: yes, where: "broker p.8", kind: own, latest: {value: 54410, period: "Q2 FY27", base: "consolidated", source: "broker p.8"}}
  - {id: energy_reimbursements, name_in_document: "Energy reimbursements (INR m)", unit: "INR m", disclosed: yes, where: "broker p.8", kind: own, latest: {value: 30696, period: "Q2 FY27", base: "consolidated", source: "broker p.8"}}
  - {id: reported_ebitda, name_in_document: "EBITDA (INR m)", unit: "INR m", disclosed: yes, where: "broker p.8", kind: own, latest: {value: 45903, period: "Q2 FY27", base: "consolidated; margin 53.9% (d)", source: "broker p.8"}}
  - {id: energy_ebitda, name_in_document: "Energy EBITDA (INR m)", unit: "INR m", disclosed: yes, where: "broker p.8; broker p.8 Exhibit 5", kind: own, latest: {value: -1136, period: "Q2 FY27", base: "consolidated", source: "broker p.8"}}
  - {id: recurring_pat, name_in_document: "Recurring PAT (INR m)", unit: "INR m", disclosed: yes, where: "broker p.8", kind: own, latest: {value: 17852, period: "Q2 FY27", base: "consolidated", source: "broker p.8"}}
  - {id: reported_capex, name_in_document: "Capex (INR m, reported)", unit: "INR m", disclosed: yes, where: "broker p.9 Exhibit 8; broker p.7", kind: own, latest: {value: 23992, period: "Q2 FY27", base: "consolidated", source: "broker p.9 Exhibit 8"}}
  - {id: operating_fcf, name_in_document: "Operating FCF (INR m)", unit: "INR m", disclosed: yes, where: "broker p.9 Exhibit 8 (other FCF figures in broker p.1, p.2, p.7)", kind: own, latest: {value: 11067, period: "Q2 FY27", base: "consolidated; different definition from the FCF of INR 13.4-13.8b", source: "broker p.9 Exhibit 8"}}
  - {id: diesel_consumption_yoy, name_in_document: "Diesel consumption change (YoY %)", unit: "%", disclosed: yes, where: "concall: Pos file; broker p.2", kind: own, latest: {value: -11, period: "Q2 FY27 vs Q2 FY26", base: "company", source: "concall: Pos_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json"}}
guidance:
  - {item: "Tower additions per quarter (perimeter: Indus macro towers)", status: none_stated_by_company, value: null, source: "concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json (declined quarter-by-quarter tower guidance; FY24 was the peak rollout year)"}
  - {item: "Revenue growth (perimeter: consolidated)", status: none_stated_by_company, value: null, source: "concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json (declined to commit to a faster or higher revenue growth rate)"}
  - {item: "Order book and growth direction (perimeter: towers and tenancy)", status: given, value: "qualitative only: order book described as very strong and growth as robust; no number", source: "concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json; broker p.2"}
  - {item: "Nigeria deployment start (perimeter: Africa)", status: given, value: "to begin in Q3 FY27 (Oct-Dec 2026)", source: "broker p.2; concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json"}
  - {item: "Africa KPIs and capex per tower (perimeter: Africa)", status: none_stated_by_company, value: null, source: "concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json (too early; capex per tower 'within plan', no figure)"}
  - {item: "Tenancy renewals (perimeter: all telcos)", status: given, value: "management confident of renewals with all telcos; no number", source: "broker p.2"}
  - {item: "Capital allocation and payout policy (perimeter: company, consolidated)", status: not_in_this_document, value: null, source: "concall: Neg_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json (investors ask for policy, buybacks, InvIT); Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json records no company answer"}
  - {item: "Capex FY27 (perimeter: consolidated)", status: not_in_this_document, value: null, source: "broker p.5 gives an MOFSL estimate only (FY27E capex INR 76.1b); no company capex guidance in the broker or the concall summaries"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3 (runbook R7), 2026-12-13"
  primary: [ev_ebitda_pre_ind_as, ev_ebitda_ttm]
  cross_check: [dcf_contracted_rent, remaining_contract_life]
  not_used: ["pe_ltm and pe_on_5y_avg_eps (depreciation and amortisation, including lease depreciation, distort earnings; note and business-type default)", "distribution yield as the primary measure (Indus is a listed company, not an InvIT; note adjustment)"]
  reason: "Towers are rented to telcos on long contracts (minimum tenure on new and renewed contracts is stated in the broker report), so cash earned before depreciation and lease cost is the base; EV/EBITDA fits, with a contract DCF as the check. The energy pass-through earns a small negative spread and is not a separate value."
  follows: "infra/telecom_towers note section 4; the note's pre-Ind AS preference is kept as the first primary item, with the code-computed ev_ebitda_ttm beside it"
  needs_input: ["ev_ebitda_pre_ind_as: not computed by code; the broker report shows pre-Ind AS EBITDA (broker p.4 Exhibit 3, p.9 Exhibit 8, p.10 Exhibit 9) but it is not in valuation_inputs, and there is no company deck (broker and concall only)", "ev_ebitda_ttm: code basis (screener operating profit, DB FY-end net debt) does not obviously match the broker's reported EBITDA or its net cash excluding leases and net debt including leases (broker p.7, p.8); settle the lease treatment before reading it", "dcf_contracted_rent: not computed by code; the only DCF inputs in the pack are the broker's own assumptions (broker p.3, p.5), no company contract schedule", "remaining_contract_life: renewal schedule by customer not in the pack (broker p.6 gives only the minimum tenure for new and renewed contracts)", "Africa: revenue, capex and tower count not disclosed (broker p.2; concall: Plan file); add an sotp_parts line if a capex plan is given"]
valuation_inputs:
  - {fact: "Market cap INR 977.4b at CMP INR 371 (report price, 28-Oct-2026)", share_count: "2,638m shares (broker p.1); no fundraise in this pack", source: "broker p.1"}
  - {fact: "Broker target price INR 410 (Motilal Oswal, report dated 28-Oct-2026)", source: "broker p.1"}
  - {fact: "Net cash excluding leases about INR 34.3b; net debt including leases INR 175.2b", balance_sheet_date: "30-Sep-26 (2QFY27)", base: "consolidated", source: "broker p.7"}
  - {fact: "Lease liabilities INR 202,060m (FY26)", balance_sheet_date: "31-Mar-26", base: "consolidated", source: "broker p.13"}
  - {fact: "Passive rentals: service revenue INR 54,410m; service EBITDA INR 46,888m (label: inc one-offs)", period: "Q2 FY27", base: "consolidated", source: "broker p.8"}
  - {fact: "Energy: energy reimbursement revenue INR 30,696m; energy EBITDA INR -1,136m", period: "Q2 FY27", base: "consolidated", source: "broker p.8"}
  - {fact: "Africa: no revenue, capex or tower count disclosed; towers live in Uganda and Zambia (late Q2 FY27), Nigeria in Q3 FY27; capex per tower 'within plan' (no figure)", period: "Q2 FY27", base: "Africa, company level", source: "broker p.2; concall: Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adcc4.json"}
break_signals:
  - {signal: "Vi (major customer) incremental tenancy adds fell to 2,288 in Q1 FY27 from 3,426 in Q4 FY26 (d) -33%; the Q2 FY27 Vi figure is not in the exhibit", source: "broker p.9 Exhibit 7"}
  - {signal: "Macro co-location exits rose to 472 in Q2 FY27 from 358 in Q1 FY27 (d) +32%; broker models about 5k RJio exits in 2HFY27 (about 10% of its Indus portfolio)", source: "broker p.9 Exhibit 8; broker p.2"}
  - {signal: "Operating FCF INR 11,067m in Q2 FY27 vs INR 17,813m in Q1 FY27 (printed -37.9% QoQ)", source: "broker p.9 Exhibit 8"}
  - {signal: "Energy EBITDA negative in each of the 11 quarters 4QFY24 to 2QFY27; energy EBITDA margin -3.7% in Q2 FY27", source: "broker p.8 Exhibit 5"}
  - {signal: "Net cash excluding leases down to about INR 34.3b from about INR 49.3b at end-FY26 (d) -INR 15.0b; broker attributes the fall mainly to the dividend", source: "broker p.7"}
  - {signal: "Africa anchor is Airtel only; talks with other telcos ongoing, no agreement signed", source: "broker p.2; broker p.6"}
web_facts: []
flags: []
```

## B. KPI values for INDUSTOWER (`cycles/2026Q4/data/kpi/kpi_values.csv`, 39 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 8516 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 4590 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 54 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 106 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 342 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 1944 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 2411 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 1793 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 6.8 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 26.95 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 21126.9 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 9439.8 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 7107.4 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 51.2593 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| total_towers_eop |  | Q2 FY27 (EoP) | 2,70,480 |  |  |  | # | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok | EoP total towers; perimeter not stated in the report |
| macro_tower_net_adds |  | Q2 FY27 | 2,869 |  |  |  | # | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.7 | 2026-10-28 | extract | ok | net macro tower adds |
| tenancy_net_adds |  | Q2 FY27 | 7,903 |  |  |  | # | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.7 | 2026-10-28 | extract | ok | net macro tenancy additions |
| tenancy_ratio |  | Q2 FY27 (EoP) | 1.63 |  |  |  | x | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok | end-period tenancy ratio |
| total_tenants |  | Q2 FY27 (EoP) | 4,40,153 |  |  |  | # | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok | total macro tenants |
| arpt_per_operator |  | Q2 FY27 | 41,036 |  |  |  | INR/month | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok | sharing revenue per operator; YoY (1.6) printed on same page |
| service_revenue |  | Q2 FY27 | 54,410 |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok |  |
| energy_reimbursements |  | Q2 FY27 | 30,696 |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok |  |
| reported_ebitda |  | Q2 FY27 | 45,903 |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok | reported EBITDA |
| energy_ebitda |  | Q2 FY27 | (1,136) |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok | energy EBITDA; Exhibit 5 on same page shows the same quarter |
| recurring_pat |  | Q2 FY27 | 17,852 |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.8 | 2026-10-28 | extract | ok |  |
| reported_capex |  | Q2 FY27 | 23,992 |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.9 | 2026-10-28 | extract | ok | reported capex, Exhibit 8 |
| operating_fcf |  | Q2 FY27 | 11,067 |  |  |  | INR m | consolidated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.9 | 2026-10-28 | extract | ok | Exhibit 8 operating FCF; text FCF of INR13.8b (p.7) is a different definition |
| diesel_consumption_yoy |  | Q2 FY27 vs Q2 FY26 | 11% |  |  |  | % | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.2 | 2026-10-28 | extract | ok | printed as diesel consumption dipped 11% YoY (a decrease) |
| tenancies_towers | yes | Q2 FY27 | 7,903 |  |  |  | count | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.7 | 2026-10-28 | extract | ok | net macro tenancy additions; net macro tower adds 2,869 on same page |
| receivable_days | yes | Q2 FY27 | 47.9 |  |  |  | INR b | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.2 | 2026-10-28 | extract | ok | receivables level, not days; receivable-days chart on p.11 not read as a number |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_tower_additions_per_quarter_perimeter_in | Management declined to provide quarter-by-quarter guidance on tower volumes | not stated | concall/Q2FY27/Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adc | 2026-11-02 | ok | FY24 cited as the peak rollout year |
| guidance_revenue_growth_perimeter_consolidated | declined to commit to a faster or higher revenue growth rate in the near term | near term | concall/Q2FY27/Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adc | 2026-11-02 | ok |  |
| guidance_order_book_and_growth_direction_perimete | the order book remains very strong across both towers and tenancies and expects growth to stay robust | next few quarters | concall/Q2FY27/Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adc | 2026-11-02 | ok | no forward volume guidance given |
| guidance_nigeria_deployment_start_perimeter_afric | deployment in Nigeria is expected to begin in 3QFY27 | 3QFY27 | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.2 | 2026-10-28 | ok | Uganda and Zambia towers commenced in late 2QFY27 |
| guidance_africa_kpis_and_capex_per_tower_perimete | too early to provide meaningful numbers on KPIs or capex per tower | coming quarters | concall/Q2FY27/Plan_INDUSTOWER_Q2FY27_6aea2379bf0d3c9c423adc | 2026-11-02 | ok | capex per tower 'within plan' is stated with no figure |
| guidance_tenancy_renewals_perimeter_all_telcos | Management remains confident of tenancy renewals with all telcos | not stated | broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b9: p.2 | 2026-10-28 | ok |  |
| guidance_capital_allocation_and_payout_policy_per | not given |  |  |  | not_disclosed | searched broker and concall; company gave no policy answer (investor questions only) |
| guidance_capex_fy27_perimeter_consolidated | not given |  |  |  | not_disclosed | searched broker and concall; broker p.5 has an MOFSL estimate only, no company capex guidance |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_pre_ind_as', 'ev_ebitda_ttm']; cross-check: ['dcf_contracted_rent', 'remaining_contract_life']; not used: ['pe_ltm and pe_on_5y_avg_eps (depreciation and amortisation, including lease depreciation, distort earnings; note and business-type default)', 'distribution yield as the primary measure (Indus is a listed company, not an InvIT; note adjustment)']
- reason: Towers are rented to telcos on long contracts (minimum tenure on new and renewed contracts is stated in the broker report), so cash earned before depreciation and lease cost is the base; EV/EBITDA fits, with a contract DCF as the check. The energy pass-through earns a small negative spread and is not a separate value.; follows: infra/telecom_towers note section 4; the note's pre-Ind AS preference is kept as the first primary item, with the code-computed ev_ebitda_ttm beside it; needs input: ['ev_ebitda_pre_ind_as: not computed by code; the broker report shows pre-Ind AS EBITDA (broker p.4 Exhibit 3, p.9 Exhibit 8, p.10 Exhibit 9) but it is not in valuation_inputs, and there is no company deck (broker and concall only)', "ev_ebitda_ttm: code basis (screener operating profit, DB FY-end net debt) does not obviously match the broker's reported EBITDA or its net cash excluding leases and net debt including leases (broker p.7, p.8); settle the lease treatment before reading it", "dcf_contracted_rent: not computed by code; the only DCF inputs in the pack are the broker's own assumptions (broker p.3, p.5), no company contract schedule", 'remaining_contract_life: renewal schedule by customer not in the pack (broker p.6 gives only the minimum tenure for new and renewed contracts)', 'Africa: revenue, capex and tower count not disclosed (broker p.2; concall: Plan file); add an sotp_parts line if a capex plan is given']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 100032.1 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 11188.4 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 9439.8 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 10672.4 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 111220.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 10.42 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 14.0744 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 16.42 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 23.0891 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.167 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 23.0891 (DB freeze 2026-12-04) |
| pb | 2.5232 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 100,032 cr; rank (trading universe) 121; GICS Integrated Telecommunication Services; last results 2026-10-27.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 27,717 cr | 9,576 cr | 34.5 | 6,373 cr | 22.93 | 33.5 | 0.89 | 9,121 cr | 5,836 cr |
| 2023 | 28,382 cr | 3,852 cr | 13.6 | 2,040 cr | 8.21 | 9.4 | 0.91 | 7,905 cr | 4,282 cr |
| 2024 | 28,601 cr | 8,497 cr | 29.7 | 6,036 cr | 21.63 | 25.1 | 0.76 | 11,582 cr | 2,629 cr |
| 2025 | 30,123 cr | 14,248 cr | 47.3 | 9,932 cr | 36.55 | 33.4 | 0.65 | 19,645 cr | 12,861 cr |
| 2026 | 32,493 cr | 10,672 cr | 32.8 | 7,145 cr | 26.12 | 19.8 | 0.53 | 15,684 cr | 7,058 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 7,107 cr; 1y / 3y TTM NI CAGR -24.053 / 28.707; quality comment: valid data
- Net debt Rs 11,188 cr at 31-Mar-26 (total debt 21,127 - cash 9,938, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 9,440 cr at 30-Sep-26; gross debt FY21 21,576, FY22 19,726, FY23 19,185, FY24 20,531, FY25 21,156, FY26 21,127. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.52; P/E 14.1; fwd P/E 1y / 2y 13.6 / 12.5
- Estimates: FY1 revenue growth 5.848; FY1 / FY2 EPS growth 3.749 / 12.325
- Price: close 379.20; change 1m / 3m / 6m / 1y 0.2% / 1.1% / -11.7% / -5.5%; distance from 52-week high -21.2%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.26% (-0.02 pp), MF 18.02% (1.79 pp), FII 21.72% (-1.49 pp), pledged n/a%
- Street: 23 recommendations, buy ratio 0.478260869565217 (3m ago 0.478260869565217)
- Quant percentiles: quality 63.2893, STG 17.2524, LTG 40.1189, value 88.4164, RS 1y 42.0312, momentum 37.3887; bottom-quintile: stg [cutoff: 1.1653, got: 0.89], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 100 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0587 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.168 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 18.0223 | >= 2.5 |
| default probability (SDP) | 0.0428 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       stg_score [cutoff: 1.1653, got: 0.89], .
Liquidity: avg Rs 170.3701 cr/day; % days 100; one-mil % 0.0587; max 0.168.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/INDUSTOWER/quarterly.csv` <- https://www.screener.in/company/INDUSTOWER/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 7465.0 | 5.0 | 4864.0 | 65.0 | 114.0 | 2980.0 | 2224.0 | 8.43 |
| Dec 2024 | 7547.0 | 5.0 | 6958.0 | 92.0 | 84.0 | 5219.0 | 4003.0 | 15.17 |
| Mar 2025 | 7727.0 | 7.0 | 4395.0 | 57.0 | 92.0 | 2363.0 | 1779.0 | 6.74 |
| Jun 2025 | 8058.0 | 9.0 | 4390.0 | 54.0 | 85.0 | 2334.0 | 1737.0 | 6.58 |
| Sep 2025 | 8188.0 | 10.0 | 4572.0 | 56.0 | 83.0 | 2478.0 | 1839.0 | 6.97 |
| Dec 2025 | 8146.0 | 8.0 | 4468.0 | 55.0 | 154.0 | 2420.0 | 1776.0 | 6.73 |
| Mar 2026 | 8101.0 | 5.0 | 4424.0 | 55.0 | 155.0 | 2365.0 | 1793.0 | 6.8 |
| Jun 2026 | 8431.0 | 5.0 | 4478.0 | 53.0 | 121.0 | 2347.0 | 1746.0 | 6.62 |
| Sep 2026 | 8516.0 | 4.0 | 4590.0 | 54.0 | 106.0 | 2411.0 | 1793.0 | 6.8 |

## 3. Return since the last rebalance

- infra: 0.0% (2026-09-16 -> 2026-12-03); vs benchmark -6.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/INDUSTOWER/Q2FY27/`)

Call: 2026-11-02; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87900.pdf

**Summary**

Management struck a largely positive but measured tone, emphasizing that growth in tenancy, cash generation, and operational efficiency continued to support the business. Quarterly co-location additions lifted the tenancy ratio to 1.63 from 1.62, helped by customer network expansion and a pickup in rollouts from a major customer, while the company added 2,900 towers and 7,900 tenancies. Management said India’s 5G buildout is adding tenants on the existing tower base rather than creating a separate category, with data volumes up 30% year on year and traffic growth reinforcing long-term utilization. The quarter also showed resilience and discipline: network uptime improved to 99.97% despite severe floods, diesel consumption fell 11%, and EBITDA margin improved sequentially as lower energy costs and operating leverage took hold. Free cash flow was INR14 billion, with pre-tax ROCE at 25.3%. Management also said Africa rollouts have begun in phases, starting in Zambia and Uganda and moving to Nigeria next. Near term, the company expects execution to continue in line with existing orders over the next few quarters and said growth should remain robust, while declining to give specific quarterly deployment guidance.

**Positives**

- **Strong Core Connectivity Demand and Co-location Growth**: The company delivered solid co-location additions during the quarter, lifting the tenancy ratio from 1.62 to 1.63 and reflecting continued customer network expansion and stronger rollout activity from a major customer. Management described order visibility as healthy and expects momentum to continue, supported by a robust order book and ongoing deployments. The business also reinforced its position as a preferred infrastructure partner through its large footprint, network management capabilities, SLA discipline, and collaborative customer engagement, which should support further tenancy growth and asset monetization.
- **Favorable Industry and Regulatory Tailwinds**: Telecom infrastructure demand is benefiting from a supportive regulatory backdrop and government prioritization of smart meter deployment on towers. The company has already deployed smart meters across roughly 140,000 sites over the past three years, improving visibility into consumption patterns and enabling energy optimization, operational efficiency, and more data-driven decision making. Broader 5G market trends are also favorable, with rising subscriber adoption, expanding BTS deployments, and higher data consumption supporting continued network investment and long-term shared infrastructure demand.
- **Improving Operational Efficiency and Energy Cost Reduction**: Operational execution improved meaningfully, with network uptime increasing to 99.97% despite challenging weather and service reliability remaining high. Energy performance strengthened as diesel consumption fell 11% year on year, helped by digital energy management tools, better fuel planning, smart meters, solar deployment, and the transition toward lithium-ion batteries. Management characterized these initiatives as structural and long term, indicating further room for efficiency gains, lower unit energy costs, and eventual margin support as the programs scale.
- **Resilient Financial Performance and Strong Cash Generation**: The quarter showed healthy profitability and cash generation, with revenue rising sequentially, reported EBITDA increasing 2.5% quarter on quarter to INR46.3 billion, and EBITDA margin improving by 80 basis points to 54.4%. Profit after tax also increased sequentially, while capital productivity remained strong with a trailing 12-month pre-tax ROCE of 25.3% and post-tax ROE of 19.2%. Free cash flow of INR14 billion and sufficient liquidity provide financial flexibility to support value-accretive capital expenditure and ongoing growth initiatives.
- **Technology-Driven Transformation and Automation Gains**: The company is advancing its digital transformation into a more predictive, data-driven operating model, using AI-native tools, image analytics, office digitalization, and other technology-led workflows to reduce manual effort and improve decision making. Management said these initiatives are enhancing field productivity, analytics, governance, vendor accountability, maintenance quality, and customer experience. This operating shift is expected to strengthen competitiveness and improve capital efficiency over time while supporting better service delivery.
- **Africa Expansion Creating a New Long-Term Growth Avenue**: The Africa foray is progressing positively, with initial tower deployments completed in Zambia and Uganda, revenue already starting in those markets, and Nigeria deployment scheduled to begin soon. Management said early capex per tower remains within plan, validating the cost model and reinforcing confidence in the disciplined rollout strategy. The opportunity is being positioned as a long-term strategic expansion supported by cost leadership, engineering expertise, and a scalable shared-infrastructure model that could open additional tenancy-led growth over time.
- **Sustainability, ESG Progress, and Social Impact**: ESG execution improved, with partner maturity scores rising, the external ESG rating increasing, and recognition from industry awards supporting the company’s sustainability profile. The solar footprint also expanded materially, including a higher installed base and continued decarbonization progress. On the social side, flagship CSR programs reached more than 11 million people during the quarter, alongside support for communities affected by natural disasters, reinforcing the company’s broader commitment to responsible and community-oriented growth.

**Negatives**

- **Operational Disruption from Severe Flooding**: The company experienced material operational disruption in several regions, including Northeast, Bihar & Jharkhand, and UP East, where severe floods restricted site access and caused prolonged power outages. Although restoration teams worked to restore service continuity, the event exposed vulnerability to extreme weather and the risk of temporary network degradation and service interruptions in affected markets.
- **Unclear Capital Allocation and Inefficient Balance Sheet Structure**: Investors are concerned that the company is not giving sufficient visibility into capital allocation and long-term financial policy, particularly as it holds excess net cash. The discussion raised the possibility that shareholder returns could be improved through a more optimized capital structure, including leverage, an InvIT structure, or share buybacks, implying that remaining in a net cash position may be a drag on capital efficiency and investor returns if management does not act decisively.

**Plans / guidance**

- ['Management expects growth momentum to continue, supported by healthy order book visibility and accelerating rollout activity, and reiterated that the company remains a preferred infrastructure partner capturing a substantial share of incremental rollouts.', 'Management expects growth momentum to continue, citing healthy order book visibility and accelerating rollout activity.', 'The smart meter initiative is expected to improve consumption visibility and enable energy optimization, operating efficiency, and data-driven decision making.', 'India’s 5G subscriber base grew by 36 million in the first quarter to more than 463 million, while the industry added about 30,000 5G BTS in the second quarter, bringing total installed base to around 593,000. As networks mature, operators are shifting focus toward densification to handle higher traffic and new digital use cases, supporting further in

**Delivered this quarter (executed actions)**

- The company formally submitted the earnings call transcript for Q2 and the half year ended September 30, 2026 to the BSE and NSE after the call was held on October 28, 2026.
- Co-location additions were strong in Q2, lifting the tenancy ratio to 1.63 from 1.62, and the company added approximately 2,900 macro towers and 7,900 co-locations, representing year-on-year growth of 5.6% and 5.9%, respectively, while the total macro tower base reached about 270,500, the co-location base about 440,200, and total co-locations including leaner sites approximately 454,200.
- Teams in Northeast, Bihar & Jharkhand, and UP East responded to severe floods that disrupted operations, restricted site access, and caused prolonged power outages by accelerating restoration efforts and maintaining service continuity across most affected networks.
- Smart meters were deployed across approximately 140,000 telecom tower sites over the past three years, supported by a favorable regulatory backdrop and government backing for telecom infrastructure and smart meter rollout.
- The company delivered strong order bookings tied to customer rollouts and network expansion, including increased activity from a major customer.
- The shared infrastructure model continued to support asset productivity and cost efficiency, with management emphasizing best-in-class service delivery, high uptime, and lower unit energy costs versus other providers.
- The company expanded bespoke public-infrastructure connectivity solutions and completed deployments for India Mobile Congress and Vizag Airport, while remaining active in similar projects across airports, metros, tunnels, and other public venues.
- Indus reported incremental market share gains in new IBS deployments for the second consecutive year, indicating continued traction in that segment.
- Network uptime improved sequentially from 99.955% to 99.97% despite challenging seasonal weather, reflecting stronger service delivery and reliability.
- Continuous technology deployments enhanced real-time network visibility and improved diagnostic and preventive capabilities, supporting smoother customer connectivity and a more data-driven operating model.
- Energy performance improved materially, with diesel consumption down 11% year on year, energy margin improving to negative 3.6% from negative 4.6% in Q1 and negative 4.8% in the same quarter last year, and digital energy management measures beginning to deliver results.
- Solar solutions were deployed across approximately 3,000 sites during Q2, expanding the solar site portfolio to 49,000 sites and supporting lower energy costs.
- AI-native digital solutions, AI-led image analytics, and office digitalization improved field productivity, analytics, governance, vendor accountability, and maintenance quality while reducing manual effort.
- The company accelerated its decarbonization efforts by expanding installed solar capacity to 297 megawatts in Q2 from 259 megawatts in Q1.
- Safety Shield Awards were launched during the quarter to recognize exemplary safety performance across teams and partners.
- Flagship CSR programs Saksham and Pragati positively impacted over 11 million lives during the quarter, while also supporting communities affected by natural disasters and humanitarian challenges in Assam, Arunachal Pradesh, and Uttar Pradesh.
- ESG assessments across 70 partners led to an 8% improvement in average ESG maturity scores, the CRISIL ESG rating rose from 57 to 63, and the company received recognition at Mahatma Awards and Business World Sustainable World Awards.
- Initial tower deployments in Africa commenced as planned, with rollout activity beginning in late Q2 and towers starting to come into service, including deployments in Zambia and Uganda during Q2 and the start of revenue generation in those markets.
- Reported EBITDA increased 2.5% quarter on quarter to INR46.3 billion, and EBITDA margin improved by 80 basis points to 54.4%, while excluding the prior-year write-back of about INR2 billion related to overdue receivables, EBITDA grew 5.2% year on year.
- Profit after tax increased 2.7% sequentially to INR17.9 billion, and adjusted PAT was up 6.4% year on year after normalizing for the earlier write-back.
- ... more in `stocks/INDUSTOWER/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a largely constructive tone, highlighting solid revenue growth, healthy cash generation, and an expanding order pipeline while acknowledging some near-term margin pressure. Gross revenue rose 4.6% year on year to INR 84.3 billion, core rental revenue increased 5.2%, and free cash flow stayed robust at INR 14.4 billion, even as EBITDA and PAT improved versus last year but margins softened sequentially and year on year. Management emphasized strong tenancy gains driven by customer network expansion, migration of expired portfolios, and continued tower and colocation additions, alongside network uptime of 99.95% and field execution that kept services reliable in difficult conditions. A major priority remained digital operations and energy transition, with tools such as automation and AI improving efficiency, while solar access was added to roughly 3,700 sites and diesel consumption fell 13% despite higher loading. At the same time, energy margins were pressured by monsoons and some prior-year settlement items, though management expects the second half to be stronger. The order book remains very strong, supporting visibility for the next three to four quarters, with quarterly deliveries expected to track the pipeline.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.8** (previous 7.8 at 2026-09-07); NA: none; caps: none; sector label: Telecom towers / digital infrastructure

**MGS (management narrative): 7** (previous 8)
- Delivered 7,900 tenancy additions and ~2,900 tower adds in Q2, lifting tenancy ratio to 1.63 from 1.62 — concrete volume growth on core assets
- EBITDA margin improved 80 bps QoQ to 54.4% with EBITDA +2.5% QoQ; free cash flow of INR 14 billion and pre-tax ROCE at 25.3% signal operating momentum
- Africa rollout commenced with towers live in Zambia and Uganda and revenue starting; Nigeria deployment slated to begin next, with early capex/tower within plan
- Strong order visibility reiterated; CWIP up ~INR 250 crore cited as reflecting a healthy order book; new/renewed contracts continue to be signed for 10-year tenures
- Operational efficiency programs are delivering (diesel -11% YoY, solar sites to 49,000, digital energy tools), supporting sustained margin trajectory
- Management declined to provide quarterly deployment guidance and noted Q2 tower adds were the lowest second-quarter in four years, tempering the upside signal

**RSS (risks from the call): 8** (previous 7)
- Severe floods in multiple regions restricted site access and caused prolonged power outages, but network uptime still improved to 99.97% with rapid restoration — a contained operational risk with demonstrated mitigation
- Energy resilience improving: diesel consumption down 11% YoY, solar capacity expanded to 297 MW and 49,000 sites, and digital energy management in place — structural actions reducing exposure
- No legal, regulatory enforcement, fraud, covenant breach, or promoter-pledge issues were acknowledged on the call
- Capital allocation uncertainty (excess net cash, potential InvIT/leverage/buyback) was discussed, but it reflects policy clarity/return optimization rather than an operational or solvency risk at present; liquidity described as sufficient

**BOS (brokers' opinion): 6** (previous NA)
- Specific, near-term catalyst: Africa expansion with deployments in Uganda and Zambia already underway and Nigeria rollout expected in 3QFY27
- Operational upside driver identified: continued reductions in energy costs via solarization and lithium-ion battery transitions to support margin resilience
- Tenancy momentum evidence: net macro tenancy additions of 7,903 in 2QFY27 and ~73% share of Vi’s rollout since 2QFY25 underpin growth
- Medium-term visibility: management confidence in tenancy renewals and a stated strong order book support recurring EBITDA and FCF
- Valuation context: DCF-based TP of INR410 (+11% vs CMP) anchored to Dec’28E pre-IND AS EV/EBITDA ~6.2x, though rating maintained at Neutral indicating moderated upside conviction

**BRS (brokers' risks): 5** (previous NA)
- Customer concentration risk: potential RJio tenancy exits explicitly flagged could reduce tenancies materially
- Funding/rollout dependency: delay in Vodafone Idea fundraise may weigh on tenancy additions; the note calls sustained telco rollouts the single biggest dependency and states the FCF/EPS path would break if they do not materialize
- Execution risk: Africa expansion agreements not fully signed with Nigeria only expected next quarter, adding delivery risk
- Cost/margin risk: energy under-recovery or higher power & fuel costs could compress margins if efficiencies fall short
- Cash/Capex risk: elevated capex (second-tenant works, battery replacement) could pressure net cash if FCF weakens or dividends persist; overall risk backdrop consistent with a Neutral rating

**NPS (news positives): 8** (previous 6)
- Africa entry announced for H2 FY27 with approvals in Zambia, Uganda, and Nigeria and Airtel Africa secured as an anchor tenant — a concrete, company-specific expansion into new geographies (2026-10-01)
- Two BESS-focused MoUs (with Cygni Energy and Replus Engitech) aiming to establish up to 1.5 GWh capacity each to enhance reliability, energy efficiency, and sustainability across sites — strategic partnerships aligned to lower energy costs (2026-10-05)
- Placed a Rs 217.56 crore order (inclusive of GST) with Replus Engitech for Lithium-Ion Battery Banks, with supply scheduled by March 31, 2027 — a quantified, execution-backed upgrade to energy storage (2026-09-21)
- Broker/industry commentary points to improving domestic tenancy growth (UBS: 6,000 additions in Q2 vs 4,200 in Q1 FY27; 1.2% seq. tenancy revenue growth; 2.4% QoQ operating profit growth), reinforcing near-term operating momentum (2026-10-01)

**NNS (news negatives): 7** (previous 10)
- Q2 profit declined to Rs 17.93 billion from Rs 18.39 billion YoY despite revenue rising to Rs 85.16 billion from Rs 81.88 billion — indicating margin pressure (2026-10-28)
- Shares fell as much as 2.3% on the results day, with a reported year-to-date stock decline of 9.1% — a market reaction to softer profitability (2026-10-28)
- The negative coverage is centered on this earnings print; duplicated articles describe the same development and were treated as one underlying issue
- No reports of enforcement action, fraud, or default in the window — hence no automatic caps; other coverage skews strategic/constructive, keeping this a minor, contained negative

## 6. Broker reports (S3 `aiBrokerReport_output/INDUSTOWER/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal Financial Services, 2026-10-28** (Q2FY27): Neutral; TP 410 (previous None); CMP 371  [`Main_INDUSTOWER_Q2FY27_3b9cac38121733f23da65b90.json`]

Thesis: Indus delivered an in-line quarter driven by strong tenancy additions and contained energy costs, supporting recurring EBITDA growth and healthy free cash flow generation; tenancy momentum was largely driven by a major customer's rollout and improved co-location activity. The company’s international expansions (initiatives in Uganda and Zambia, with Nigeria expected next quarter) and management’s confidence in tenancy renewals underpin medium-term revenue visibility. The TP is premised on a DCF-based valuation (~6.2x Dec’28E pre-IND AS EV/EBITDA) and assumes steady tenancy/ARPT trends and modest capex per tower over the forecast window.

Catalysts: Pace and funding of Vi’s network rollout and any successful fundraise that supports tenancy additions.; Resolution of RJio tenancy decisions (renewals vs exits) which directly affects tenancy base.; Progress and commercial wins in Africa deployments, particularly commencement in Nigeria.; Sustained tenancy renewals across major telcos driven by Indus’ energy management and uptime advantages.; Continued reductions in energy costs via solarization and lithium-ion battery transitions that improve margins.

Risks: Delay in Vodafone Idea (Vi) fundraise could weigh on tenancy additions as flagged by management.; Risk of RJio tenancy exits which the report explicitly notes could reduce tenancies.; Execution risk on Africa expansion (deployments in Uganda, Zambia and planned Nigeria rollout) where agreements are not fully signed.; Energy under-recovery or higher power & fuel costs could compress margins if efficiency measures do not offset increases.; Elevated capex (including for second tenants and battery replacement) could pressure net cash if FCF generation weakens or dividends continue at current levels.

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-16 [Angel One's Bullish View and Technical Breakout for Indus Towers; +0.95/-0.0]: Angel One's Technical Analyst, Hitesh Rathi, holds a bullish outlook on Indus Towers. The analysis indicates the stock has established strong support in the ₹362-355 range and is forming a rounding bottom pattern. Key technical indicators, including a bullish crossover of the 20-EMA over the 50-EMA, a turtle breakout on P&F charts, a multi-brick breakout on Renko charts, and a breakout above the D
- 2026-10-28 [Q2 Financial Performance & Stock Decline; +0.15/-0.75]: Indus Towers reported a decline in its Q2 profit, falling to 17.93 billion rupees from 18.39 billion rupees compared to the previous year. This profit drop occurred despite a rise in Q2 revenue from operations, which increased to 85.16 billion rupees from 81.88 billion rupees. Following these results, the company's shares experienced a fall of as much as 2.3% to 376.60 rupees, contributing to a ye
- 2026-10-27 [September Quarter Financial Results; +0.7/-0.0]: Indus Towers Ltd announced its consolidated financial performance for the September quarter. The company reported a consolidated revenue from operations of 85.16 billion rupees and a consolidated profit of 17.93 billion rupees.
- 2026-10-27 [September Quarter Financial Results; +0.7/-0.0]: Indus Towers Ltd announced its consolidated financial performance for the September quarter. The company reported a consolidated revenue from operations of 85.16 billion rupees and a consolidated profit of 17.93 billion rupees.
- 2026-10-05 [Strategic Collaborations for Battery Energy Storage Systems (BESS); +0.9/-0.0]: Indus Towers Ltd. is strategically enhancing its energy infrastructure through collaborations focused on Battery Energy Storage Systems (BESS). The company has signed a Memorandum of Understanding (MoU) with Cygni Energy Pvt Ltd to develop and source BESS solutions, aiming to establish up to 1.5 GWh of manufacturing capacity. This initiative focuses on improving reliability, energy efficiency, and
- 2026-10-01 [Stock Underperformance & Brokerage Upgrades; +0.7/-0.2]: Indus Towers' stock underperformed the BSE 100, falling 14% in six months. However, expectations of improved growth in India, Africa expansion, and higher dividends are anticipated to reverse this trend. Brokerages have upgraded the stock (e.g., Kotak Research: "buy" with target ~480; UBS Research: "neutral" from "sell" with target ~400), citing a pickup in network rollout and higher capex by Voda
- 2026-10-01 [Vodafone Idea (Vi) Stabilization and Capex; +0.9/-0.05]: Vodafone Idea (Vi) shows signs of stabilization, including arrested subscriber losses, improved ARPU, and two consecutive months of net adds. Its anticipated debt raise and equity infusion are expected to lead to accelerated capital expenditure (capex), which is a key growth trigger for Indus Towers. Analysts foresee a favorable market with improving ARPU and moderate capex intensity for top playe
- 2026-10-01 [Domestic Operational Growth and Tenancy Additions; +0.95/-0.0]: Indus Towers anticipates healthy tower and tenancy additions, driven by Bharti Airtel's rural expansion and Vodafone Idea's rollouts. JM Financial Research projects 1.6% sequential operating profit growth in Q2FY27, supported by easing supply-chain disruptions. UBS Research forecasts improving Q-o-Q tenancy growth, with 6,000 additions in Q2 (up from 4,200 in Q1 FY27), leading to 1.2% sequential t
- 2026-10-01 [Africa Market Entry and Expansion; +0.8/-0.05]: Indus Towers is set to enter the African market in H2 FY27, with approvals for network rollout in Zambia, Uganda, and Nigeria. Airtel Africa is secured as an anchor tenant, and the company is pursuing other non-anchor customers. While the initial impact is expected to be minimal due to single tenancy, this expansion represents a significant new growth avenue.
- 2026-10-01 [Dividend Growth and Energy Cost Management; +0.7/-0.15]: Dividends are projected to grow from FY27, linked to India Free Cash Flow (FCF) and Africa capex (funded by debt). Energy margins, which deteriorated to -4.6% in Q1FY27 due to seasonal factors, are expected to improve in H2FY27. This improvement will be driven by increased deployment of lithium-ion batteries (replacing lead-acid) and higher solarisation of sites, aiming to reduce costs and mainten
- 2026-10-01 [Orders from HEG Advanced Materials; +0.1/-0.1]: Indus Towers placed orders worth 1.27 billion rupees with a unit of HEG Advanced Materials Ltd.
- 2026-09-21 [Indus Towers' Strategic Procurement of Lithium-Ion Battery Banks; +0.6/-0.0]: Indus Towers Limited (formerly Bharti Infratel Limited) has placed a significant order worth Rs. 217.56 crore (inclusive of GST) with Replus Engitech Private Limited, a subsidiary of HEG Advanced Materials. This order is for the supply of Lithium-Ion Battery Banks, a key component for modern telecom infrastructure. The supply is scheduled to be completed by March 31, 2027, indicating a long-term i

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Tenancies and towers** (`tenancies_towers`, shared; infra / telecom_towers): additions; tenancy ratio. row in B: 7,903 count (Q2 FY27, ok)
- **Receivables** (`receivable_days`, shared; infra / telecom_towers): collections from weaker telcos. row in B: 47.9 INR b (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

