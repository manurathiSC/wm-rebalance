# BHARTIARTL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**Bharti Airtel Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BHARTIARTL/`.

- **ai_dc** (SCNM_0027): held, start weight 10.00%; sub-sector **connectivity** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/BHARTIARTL.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: BHARTIARTL
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/BHARTIARTL.txt", kind: pack_header_and_sources, period: "Q2 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/BHARTIARTL/broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a389.json", kind: broker_report_ICICI_Direct, period: "Q2 FY27 (results), FY26-FY28E estimates", doc_date: 2026-11-09}
  - {path: "cycles/2026Q4/stocks/BHARTIARTL/concall/Q2FY27/OverallSummary_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/BHARTIARTL/concall/Q2FY27/Pos_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json", kind: concall_summary_positives, period: "Q2 FY27", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/BHARTIARTL/concall/Q2FY27/Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json", kind: concall_summary_negatives, period: "Q2 FY27", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/BHARTIARTL/concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json", kind: concall_summary_plans, period: "Q2 FY27", doc_date: 2026-11-12}
business_type: volume_asset_owner
template_fit: partly_fits
template_fit_reason: "Wireless is volume x tariff (ARPU x subscribers), about 51% of Q2 revenue. Africa (about 31%) is a separate listed subsidiary, enterprise (about 10%) is B2B connectivity and digital services, and Nxtra data centres, Airtel Finance, Payments Bank and home broadband are growth or new businesses with their own economics. None of these is a tower, port or contract business."
template_fit_source: "broker p.1-3; concall: OverallSummary and Pos_ files"
holding_company: true
holding_company_reason: "Africa (about 31% of revenue) and Indus Towers are listed or stake-based; Bharti Hexacom and Airtel Payments Bank are subsidiaries. Stake percentages are not in the pack."
segments:
  - {name: "India wireless (mobile)", what_it_does: "Mobile voice and data for India consumers and businesses; ARPU Rs 271", share: "50.8% (d) 30,943 / 60,878 of Q2 consolidated revenue", base: "Q2 FY27, India wireless revenue Rs 30,943 cr", source: "broker p.2 (revenue, ARPU); broker p.1 (consolidated Rs 60,878 cr)"}
  - {name: "Africa (Airtel Africa, 14 countries)", what_it_does: "Mobile, data, money services in 14 African countries; listed subsidiary (buyback mentioned in concall)", share: "30.9% (d) 18,817 / 60,878", base: "Q2 FY27, Africa revenue Rs 18,817 cr (+7.1% QoQ, +6.7% constant currency)", source: "broker p.3; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json (buyback in Airtel Africa)"}
  - {name: "Airtel Business (enterprise)", what_it_does: "Connectivity, cloud, cybersecurity, IoT, CPaaS for enterprises", share: "9.7% (d) 5,878 / 60,878", base: "Q2 FY27 revenue Rs 5,878 cr (+3.8% QoQ, +11.4% YoY), EBITDA margin 43%", source: "broker p.2"}
  - {name: "Homes: home broadband (fibre and FWA)", what_it_does: "Broadband to homes; fibre-led, FWA only as interim where fibre is not available", share: "3.8% (d) 2,336 / 60,878", base: "Q2 FY27 revenue Rs 2,336 cr (+2.1% QoQ, +25.3% YoY); 1.54 crore subscribers", source: "broker p.2; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {name: "DTH (digital TV)", what_it_does: "Satellite pay-TV; subscriber base shrinking, IPTV growing", share: "1.3% (d) 771 / 60,878", base: "Q2 FY27 revenue Rs 771 cr (-0.3% QoQ, +2.4% YoY); 1.56 crore subscribers, down 2.8% QoQ", source: "broker p.2; concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json (loss over 400,000)"}
  - {name: "Nxtra (data centres)", what_it_does: "Data-centre capacity and colocation; 200-250 MW today (about 12% market share), ambition 1 GW over the next few years", share: "not_in_this_document", base: "revenue not given in pack", source: "broker p.2 (capacity, share, land); concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json (1 GW, capex plan)"}
  - {name: "Airtel Cloud, AgentBridge and GPU capacity", what_it_does: "Cloud services, AI platform, GPU capacity added in data centres; GPU leasing being evaluated (concall caution on bare-metal GPU leasing)", share: "not_in_this_document", base: "revenue not given in pack", source: "broker p.2; concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {name: "Airtel Finance (digital lending)", what_it_does: "Lending services launched in Q2; monthly loan disbursement about Rs 770 cr", share: "not_in_this_document", base: "monthly disbursement Rs 770 cr (run rate, not revenue)", source: "concall: Pos_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {name: "Airtel Payments Bank", what_it_does: "Payments and deposits; more than 125 million monthly transacting users", share: "about 1.4% (d) 3,500 / (60,878 x 4) on an annualised run-rate basis", base: "annualised revenue run rate above Rs 3,500 cr; deposits above Rs 4,400 cr", source: "concall: Pos_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {name: "Bharti Hexacom (north-east India subsidiary)", what_it_does: "Mobile, homes and IPTV in north-east India; weather and tariff-related churn in Q2", share: "about 4.2% (d) 2,580 / 60,878, assuming Hexacom sits in consolidated revenue", base: "Q2 FY27 revenue above Rs 2,580 cr, EBITDAaL above Rs 1,250 cr, margin 48.6%, operating FCF about Rs 920 cr", source: "concall: Pos_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json; concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {name: "Airtel Money Africa", what_it_does: "Money services business in Africa; listed on London Stock Exchange in October 2026", share: "not_in_this_document", base: "valuation at listing about US$ 7 bn; Airtel stake not in pack", source: "broker p.3"}
  - {name: "Indus Towers (India tower company)", what_it_does: "Tower infrastructure; concall says it is moving to telco-grade digital operations and solar sites; buyback mentioned", share: "not_in_this_document", base: "stake and financials not in pack", source: "concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
company_leads_with:
  - {fact: "Consolidated revenue Rs 60,878 cr, +4.0% QoQ, +16.7% YoY; EBITDA Rs 34,946 cr, margin 57.4%", period: "Q2 FY27", base: consolidated, source: "broker p.4 Exhibit 1; broker p.1"}
  - {fact: "India wireless ARPU Rs 271, +2.7% QoQ, +5.9% YoY; India wireless EBITDA margin 61% (+23 bps QoQ); Q2 price change, prepaid base plan Rs 299 to Rs 349, aided ARPU", period: "Q2 FY27", base: "India wireless", source: "broker p.2"}
  - {fact: "Postpaid net adds 1.2 mn, highest ever in a quarter, base 31.2 mn; 4G/5G net adds 2.9 mn, 5G base above 200 mn", period: "Q2 FY27", base: "India", source: "broker p.1 and p.2; concall: OverallSummary_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.txt"}
  - {fact: "Management says the Q2 prepaid pricing intervention has largely played out; future ARPU from upgrades, postpaid, international roaming, top-ups; long-term ARPU needs a more rational pricing structure for heavy data users", period: "Q2 FY27", base: "India wireless", source: "concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json (ARPU and pricing-architecture items)"}
  - {fact: "Leverage: consolidated net debt to EBITDAaL 0.70x; India excluding passive infrastructure 0.96x", period: "Q2 FY27", base: "consolidated; India ex passive infrastructure", source: "concall: OverallSummary_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.txt"}
  - {fact: "Net debt excluding leases Rs 88,277 cr, up Rs 6,425 cr QoQ, due to dividend payouts in the quarter; Q2 capex Rs 12,467 cr (Q1 Rs 13,396 cr), India capex Rs 9,908 cr", period: "Q2 FY27", base: "base of net debt not stated in broker", source: "broker p.3"}
  - {fact: "Data centres: Nxtra land purchase Rs 2,900 cr in Q2; potential 400-500 MW; capex lumpy over next 12-18 months; equity proceeds about US$ 800 mn already in bank, debt for future data-centre funding", period: "Q2 FY27 and next 12-18 months", base: "Nxtra", source: "broker p.2; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {fact: "Airtel Africa revenue Rs 18,817 cr, +7.1% QoQ (+6.7% constant currency); Airtel Money Africa listed on LSE in October at about US$ 7 bn", period: "Q2 FY27", base: "Africa", source: "broker p.3"}
memory_draft_check: omitted (no draft for this run)
kpis:
  - {id: arpu_india, name_in_document: "ARPU", unit: "Rs per user per month", disclosed: yes, where: "broker p.1, p.2, p.4 Exhibit 1; concall: OverallSummary", kind: own, latest: {value: 271, period: "Q2 FY27", base: "India wireless", source: "broker p.2"}}
  - {id: wireless_subscribers, name_in_document: "Subscribers (Mn)", unit: "mn", disclosed: yes, where: "broker p.2, p.4 Exhibit 1", kind: own, latest: {value: 377.2, period: "Q2 FY27", base: "India wireless", source: "broker p.4 Exhibit 1"}}
  - {id: wireless_ebitda_margin, name_in_document: "India mobile EBITDA margin", unit: "%", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 61, period: "Q2 FY27", base: "India wireless", source: "broker p.2"}}
  - {id: postpaid_net_adds, name_in_document: "Postpaid net adds", unit: "mn", disclosed: yes, where: "broker p.1, p.2; concall: Pos_ file", kind: own, latest: {value: 1.2, period: "Q2 FY27", base: "India", source: "broker p.1"}}
  - {id: g4_5g_net_adds, name_in_document: "4G/5G net adds", unit: "mn", disclosed: yes, where: "broker p.1, p.2", kind: own, latest: {value: 2.9, period: "Q2 FY27", base: "India", source: "broker p.1"}}
  - {id: data_usage_per_customer, name_in_document: "Data usage per customer", unit: "GB per month", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 36.5, period: "Q2 FY27", base: "India", source: "broker p.2"}}
  - {id: blended_churn, name_in_document: "Blended churn", unit: "%", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 2.9, period: "Q2 FY27", base: "India", source: "broker p.2 (up from 2.6% in Q1)"}}
  - {id: consolidated_revenue, name_in_document: "Revenue", unit: "Rs cr", disclosed: yes, where: "broker p.1, p.4 Exhibit 1", kind: own, latest: {value: 60878, period: "Q2 FY27", base: consolidated, source: "broker p.4 Exhibit 1"}}
  - {id: africa_revenue_inr, name_in_document: "Africa Revenues", unit: "Rs cr", disclosed: yes, where: "broker p.1, p.3", kind: own, latest: {value: 18817, period: "Q2 FY27", base: "Africa", source: "broker p.3"}}
  - {id: africa_ebitdaal_margin, name_in_document: "EBITDAaL margin (Africa)", unit: "%", disclosed: yes, where: "broker p.3", kind: own, latest: {value: 39.8, period: "Q2 FY27", base: "Africa, EBITDAaL", source: "broker p.3"}}
  - {id: enterprise_revenue, name_in_document: "Airtel Business revenue", unit: "Rs cr", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 5878, period: "Q2 FY27", base: "Airtel Business", source: "broker p.2"}}
  - {id: dth_subscribers, name_in_document: "DTH subscriber base", unit: "crore", disclosed: yes, where: "broker p.2; concall: Neg_ file", kind: own, latest: {value: 1.56, period: "Q2 FY27", base: "DTH", source: "broker p.2"}}
  - {id: broadband_subscribers, name_in_document: "Broadband subscribers", unit: "crore", disclosed: yes, where: "broker p.2", kind: own, latest: {value: 1.54, period: "Q2 FY27", base: "Homes broadband", source: "broker p.2"}}
  - {id: net_debt_ex_leases, name_in_document: "Net debt (excl. lease liabilities)", unit: "Rs cr", disclosed: yes, where: "broker p.3", kind: own, latest: {value: 88277, period: "30-Sep-26 (Q2 FY27)", base: "base not stated in broker", source: "broker p.3"}}
  - {id: leverage_net_debt_ebitdaal, name_in_document: "Net debt to EBITDAaL", unit: "x", disclosed: yes, where: "concall: OverallSummary", kind: own, latest: {value: 0.70, period: "Q2 FY27", base: consolidated, source: "concall: OverallSummary_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.txt"}}
  - {id: capex_q2, name_in_document: "Capex for the quarter", unit: "Rs cr", disclosed: yes, where: "broker p.3", kind: own, latest: {value: 12467, period: "Q2 FY27", base: "consolidated", source: "broker p.3 (Q1 13,396; India Q2 9,908)"}}
guidance:
  - {item: "Core business capex", status: given, value: "aligned with existing guidance; the number is not in the pack", source: "concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {item: "Data-centre and cloud capex", status: given, value: "lumpy over next 12-18 months (land buys, Vishakhapatnam build-out), more graded after; amount not in pack", source: "concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {item: "Nxtra capacity", status: given, value: "to 1 GW over the next few years; no year in pack", source: "broker p.2; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {item: "ARPU direction", status: given, value: "qualitative only: upgrades, postpaid, roaming, top-ups; no number from company in pack", source: "concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {item: "Tariff hike timing and size", status: not_in_this_document, value: null, source: "broker p.1-2 assumes about 10% tariff hike in H1 FY28 (broker assumption, not company); concall Plan: postpaid tariff increase about Rs 50 flows through to ARPU"}
  - {item: "Dividends", status: given, value: "payouts expected to rise over time; amount not in pack", source: "concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {item: "Next quarter (Q3)", status: given, value: "management expects Hexacom churn to normalise and Q3 to improve; no number", source: "concall: OverallSummary_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.txt; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {item: "Full-year numbers", status: not_in_this_document, value: null, source: "broker p.1, p.5 gives broker FY27E-FY28E estimates only (broker, not company guidance); transcript not in pack"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [sum_of_parts, ev_ebitda_ttm]
  cross_check: []
  not_used: ["single group P/E or P/E on 5-year average EPS (holding company, manager 2026-12-09)", "pb (book is historic cost)"]
  reason: "Holding company with a listed Africa arm, listed stakes, enterprise and a separate Nxtra data-centre part: value as separate businesses; group EV/EBITDA is a reference for the India core only."
  follows: "differs from ai_dc/connectivity note: drops the P/E on 5-year average EPS cross-check because holding_company is true and the binding rule is no group P/E; adds sotp with Nxtra on EV per MW as the note proposes"
  sotp_parts:
    - {part: "India wireless", method: "ev_ebitda_ttm", input: "Q2 FY27 revenue Rs 30,943 cr, EBITDA Rs 18,874 cr (broker p.2)"}
    - {part: "Airtel Business (enterprise)", method: "ev_ebitda_ttm", input: "Q2 FY27 revenue Rs 5,878 cr, EBITDA margin 43% (broker p.2)"}
    - {part: "Airtel Africa (listed subsidiary)", method: "market value of stake", input: "not_in_profile (stake not in pack; Africa Q2 revenue Rs 18,817 cr, broker p.3)"}
    - {part: "Airtel Money Africa (listed on LSE Oct-26)", method: "market value of stake", input: "not_in_profile (stake not in pack; broker p.3)"}
    - {part: "Nxtra (data centres)", method: "ev_per_mw", input: "200-250 MW today, ambition 1 GW (broker p.2); revenue not in pack"}
    - {part: "Indus Towers stake", method: "market value of stake", input: "not_in_profile"}
    - {part: "Bharti Hexacom (listed)", method: "market value of stake", input: "not_in_profile (Q2 revenue above Rs 2,580 cr, about 4.2%)"}
  needs_input:
    - "ev_per_mw: Nxtra capacity in valuation_inputs, metric not yet computed by code; no Nxtra EV or revenue"
    - "sum_of_parts: not computed by code"
    - "stakes in Airtel Africa, Airtel Money Africa, Indus Towers and Bharti Hexacom: not_in_profile"
    - "net debt split between holding company and subsidiaries (Africa, Hexacom, Indus): not in profile; code gives group net debt only"
    - "Airtel Finance, Payments Bank, Homes, DTH, cloud: each under 5% or no figures; confirm they sit in India wireless or are dropped from the sum"
valuation_inputs:
  - {fact: "Broker market cap Rs 12,82,402 cr at CMP Rs 2,055 (report date 9 Nov 2026); EV Rs 14,47,092 cr", share_count: "about 624 cr shares (d) 1,282,402 / 2,055 = 624.0; cross-check (d) equity capital 3,120 / face value 5 = 624", balance_sheet_date: "FY26 (31-Mar-26) for debt and cash in broker EV", base: consolidated, source: "broker p.1"}
  - {fact: "Total debt Rs 1,95,412 cr and cash and investments Rs 30,722 cr (FY26)", balance_sheet_date: "31-Mar-26", base: consolidated, source: "broker p.1 (cash and investments label); broker p.5 Exhibit 5 Total Debt 1,95,412"}
  - {fact: "Net debt excluding lease liabilities Rs 88,277 cr at Q2 FY27 (30-Sep-26), up Rs 6,425 cr QoQ", balance_sheet_date: "30-Sep-26", base: "not stated in broker; concall gives consolidated 0.70x which matches (d) 88,277 / (31,500 x 4 = 126,000) = 0.70", source: "broker p.3; concall: OverallSummary_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.txt"}
  - {fact: "Broker target price Rs 2,400 (SOTP), 12-month target period, rating Buy, report of 9 Nov 2026", source: "broker p.1 (target and date); broker p.3 (SOTP method named)"}
  - {fact: "Broker FY26 consolidated revenue Rs 2,10,973 cr; EBITDA Rs 1,19,675 cr; Adj PAT Rs 26,904 cr; FY28E revenue Rs 2,71,547 cr", base: consolidated, source: "broker p.1 summary; broker p.5 Exhibit 3"}
  - {fact: "Airtel Africa Q2 revenue Rs 18,817 cr (about 31% of consolidated); Africa is a listed subsidiary; Airtel stake not in pack", base: "Africa", source: "broker p.3; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json (buyback)"}
  - {fact: "India wireless Q2 revenue Rs 30,943 cr (about 51% of consolidated), EBITDA Rs 18,874 cr, margin 61%", base: "India wireless", source: "broker p.2"}
  - {fact: "Airtel Business Q2 revenue Rs 5,878 cr (about 10% of consolidated)", base: "Airtel Business", source: "broker p.2"}
  - {fact: "Nxtra: land purchase Rs 2,900 cr in Q2, potential 400-500 MW; revenue not in pack; capex plan lumpy over 12-18 months", base: "Nxtra", source: "broker p.2; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {fact: "Airtel Money Africa listed on London Stock Exchange in October 2026, valuation about US$ 7 bn; Airtel stake not in pack", base: "Airtel Money Africa", source: "broker p.3"}
  - {fact: "Indus Towers stake and financials not in pack", source: "gap: concall Plan mentions Indus; no stake figure in pack"}
break_signals:
  - {signal: "Blended churn up to 2.9% from 2.6% in Q1; quarter hit by tariff intervention and Northeast weather", source: "broker p.2; concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {signal: "DTH subscribers down 2.8% QoQ to 1.56 crore; over 4 lakh digital TV customers lost in Q2", source: "broker p.2; concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {signal: "Handset affordability slowing upgrades (entry-level smartphone prices up sharply, shipments slower)", source: "concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {signal: "Home broadband in investment phase; fibre and CPE spend softening EBIT; ARPU Rs 509, down 2.6% QoQ", source: "broker p.2; concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {signal: "Enterprise EBITDA margin 43%, down 102 bps QoQ", source: "broker p.2"}
  - {signal: "Net debt excluding leases up Rs 6,425 cr QoQ to Rs 88,277 cr; Q2 capex Rs 12,467 cr; data-centre capex lumpy for 12-18 months", source: "broker p.3; concall: Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {signal: "Management caution on bare-metal GPU leasing: froth in the market and counterparty risk with smaller customers", source: "concall: Neg_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json"}
  - {signal: "Africa EBITDAaL margin 39.8%, down 50 bps QoQ (up 160 bps YoY)", source: "broker p.3"}
  - {signal: "Broker assumes India wireless margin rises to 61.5% (p.1) or 62% (p.2) in FY28 on about 10% tariff hike; the tariff is not yet a company commitment", source: "broker p.1, p.2 (broker assumption)"}
web_facts: []
flags: []
```

## B. KPI values for BHARTIARTL (`cycles/2026Q4/data/kpi/kpi_values.csv`, 43 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 60878 | 52145 (Q2 FY26) | 58539 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 34946 | 29561 (Q2 FY26) | 33303 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 57 | 57 (Q2 FY26) | 57 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 806 | 809 (Q2 FY26) | 661 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 5707 | 4866 (Q2 FY26) | 5956 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 14617 | 13182 (Q2 FY26) | 14235 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 15428 | 12322 (Q2 FY26) | 13773 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 10710 | 8651 (Q2 FY26) | 10012 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 14.24 | 11.91 (Q2 FY26) | 13.09 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 57.08 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 195412 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 74296.6 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 31010.5 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 50.086 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| arpu_india |  | Q2 FY27 | 270.8 | 255.7 (Q2 FY26; p.4) | 264 (Q1 FY27; p.4) |  | Rs per user per  | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.4 | 2026-11-09 | extract | ok | ARPU, Exhibit 1 (p.1 and p.2 round to 271); Exhibit 1 quarter performance, ARPU row |
| wireless_subscribers |  | Q2 FY27 | 377.2 | 364.2 (Q2 FY26; p.4) | 376.5 (Q1 FY27; p.4) | not disclosed | mn | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.4 | 2026-11-09 | extract | ok | India mobile subscribers; Exhibit 1, Subscribers (Mn) row; only FY26E projection printed (broker); no actual year-end value; searched broker |
| wireless_ebitda_margin |  | Q2 FY27 | 61% | not disclosed | not disclosed |  | % | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.1 | 2026-11-09 | extract | ok | India mobile EBITDA margin; searched deck and concall; year-ago and quarter-ago India wireless margin levels not printed (only bps change) |
| postpaid_net_adds |  | Q2 FY27 | 1.2 | not disclosed | not disclosed |  | mn | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | postpaid base 3.12 crore (p.2); searched deck and concall; only Q2 FY27 printed |
| g4_5g_net_adds |  | Q2 FY27 | 2.9 | not disclosed | not disclosed |  | mn | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.1 | 2026-11-09 | extract | ok | 4G+5G net adds; searched deck and concall; only Q2 FY27 printed |
| data_usage_per_customer |  | Q2 FY27 | 36.5 | not disclosed | not disclosed |  | GB per month | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | data usage per customer; searched deck and concall; page gives only % change QoQ |
| blended_churn |  | Q2 FY27 | 2.9% | not disclosed | 2.6% (Q1 FY27; p.2) | not disclosed | % | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | up from 2.6% in Q1; Year-ago churn not printed; pq as printed in text ('from 2.6% in Q1'); year-end churn not printed; searched broker and c |
| consolidated_revenue |  | Q2 FY27 | 60,878 | 52,145 (Q2 FY26; p.4) | 58,539 (Q1 FY27; p.4) |  | Rs cr | consolidated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.4 | 2026-11-09 | extract | ok | Exhibit 1 revenue; Exhibit 1, Revenue row |
| africa_revenue_inr |  | Q2 FY27 | 18817 | not disclosed | not disclosed |  | Rs cr | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.3 | 2026-11-09 | extract | ok | Africa revenue; US$1.97bn; searched deck and concall; page gives only % change QoQ and YoY |
| africa_ebitdaal_margin |  | Q2 FY27 | 39.8% | not disclosed | not disclosed |  | % | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.3 | 2026-11-09 | extract | ok | Africa EBITDAaL margin; searched deck and concall; page gives only bps change |
| enterprise_revenue |  | Q2 FY27 | 5,878 | not disclosed | not disclosed |  | Rs cr | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | Airtel Business revenue, +11.4% YoY; searched deck and concall; page gives only % change |
| dth_subscribers |  | Q2 FY27 | 1.56 | not disclosed | not disclosed | not disclosed | crore | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | DTH subscriber base, -2.8% QoQ; searched deck and concall; page gives only % change QoQ; year-end DTH subscribers not printed; searched brok |
| broadband_subscribers |  | Q2 FY27 | 1.54 | not disclosed | not disclosed | not disclosed | crore | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | broadband subscribers; searched deck and concall; page gives only % change; year-end broadband subscribers not printed; searched broker and  |
| net_debt_ex_leases |  | 30-Sep-26 (Q2 FY27) | 88,277 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.3 | 2026-11-09 | extract | ok | net debt excl. lease liabilities; base not stated; searched deck and concall; page gives only the QoQ increase; 31-Mar-2026 net debt ex leas |
| leverage_net_debt_ebitdaal |  | Q2 FY27 | 0.70x | not disclosed | not disclosed | not disclosed | x | consolidated | concall/Q2FY27/OverallSummary_BHARTIARTL_Q2FY27_6af6869f5135 | 2026-11-12 | extract | ok | net debt to EBITDAaL (concall summary); searched deck and concall; no year-ago or quarter-ago leverage printed; 31-Mar-2026 leverage not pri |
| capex_q2 |  | Q2 FY27 | 12467 | not disclosed | 13396 (Q1 FY27; p.3) |  | Rs cr | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.3 | 2026-11-09 | extract | ok | capex for the quarter; India capex 9,908; Q1 capex as printed in text ('vs. Rs 13396 crore in Q1'); year-ago not printed |
| dc_enterprise_revenue | yes | Q2 FY27 | 200-250 | not disclosed | not disclosed |  | MW | not stated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.2 | 2026-11-09 | extract | ok | Nxtra current capacity, 12% market share; ambition 1 GW; Nxtra revenue not printed; searched deck and concall; only Q2 FY27 capacity printed |
| order_book | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-09 | extract | not_disclosed | searched broker and concall; operator, no order book |
| ebitda_margin | yes | Q2 FY27 | 57.4 | 56.7 (Q2 FY26; p.4) | 56.9 (Q1 FY27; p.4) |  | % | consolidated | broker/Q2FY27/Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a38: p.4 | 2026-11-09 | extract | ok | consolidated EBITDA margin, up 71 bps YoY; India wireless 61% (K03); Exhibit 1, EBITDA Margin row |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_core_business_capex | Core business capex is expected to remain aligned with existing guidance | not stated | concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82e | 2026-11-12 | ok | no number in pack |
| guidance_data_centre_and_cloud_capex | Incremental capital spending is being directed toward data centers and cloud capabilities rather than wireless or home broadband | not stated | concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82e | 2026-11-12 | ok | no amount in pack |
| guidance_nxtra_capacity | Nxtra is moving toward one gigawatt of capacity over the next few years | over the next few years | concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82e | 2026-11-12 | ok | current 200-250 MW (broker p.2) |
| guidance_arpu_direction | Future ARPU improvement is expected to come from plan upgrades, postpaid, international roaming, and top-ups | not stated | concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82e | 2026-11-12 | ok | no number |
| guidance_tariff_hike_timing_and_size | The postpaid tariff increase of roughly Rs.50 is expected to broadly flow through to ARPU | not stated | concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82e | 2026-11-12 | ok | broker ~10% hike in H1 FY28 is broker assumption, not company |
| guidance_dividends | with dividend payouts expected to rise over time | over time | concall/Q2FY27/Plan_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82e | 2026-11-12 | ok | no amount |
| guidance_next_quarter_q3 | management expects tariff-related churn at Hexacom to normalize, Q3 to improve | Q3 | concall/Q2FY27/OverallSummary_BHARTIARTL_Q2FY27_6af6869f5135 | 2026-11-12 | ok | Hexacom; concall summary |
| guidance_full_year_numbers | not given |  |  | 2026-11-12 | not_disclosed | searched broker and concall; broker FY27E-FY28E estimates are not company guidance |

**Profile may be stale** (fetch agent, 2026-11-12): Airtel Finance lending launched in Q2; monthly loan disbursements running at about Rs.770 crores (source concall/Q2FY27/Pos_BHARTIARTL_Q2FY27_6af6869f513529a3b5f82ed4.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['sum_of_parts', 'ev_ebitda_ttm']; cross-check: []; not used: ['single group P/E or P/E on 5-year average EPS (holding company, manager 2026-12-09)', 'pb (book is historic cost)']
- reason: Holding company with a listed Africa arm, listed stakes, enterprise and a separate Nxtra data-centre part: value as separate businesses; group EV/EBITDA is a reference for the India core only.; follows: differs from ai_dc/connectivity note: drops the P/E on 5-year average EPS cross-check because holding_company is true and the binding rule is no group P/E; adds sotp with Nxtra on EV per MW as the note proposes; needs input: ['ev_per_mw: Nxtra capacity in valuation_inputs, metric not yet computed by code; no Nxtra EV or revenue', 'sum_of_parts: not computed by code', 'stakes in Airtel Africa, Airtel Money Africa, Indus Towers and Bharti Hexacom: not_in_profile', 'net debt split between holding company and subsidiaries (Africa, Hexacom, Indus): not in profile; code gives group net debt only', 'Airtel Finance, Payments Bank, Homes, DTH, cloud: each under 5% or no figures; confirm they sit in India wireless or are dropped from the sum']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 1339136.2 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 126907.9 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 74296.6 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 130524.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/BHARTIARTL/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 1466044.1 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 11.23 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 43.1833 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 84.19 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 25.4923 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.239 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 25.4923 (DB freeze 2026-12-04) |
| pb | 8.9841 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 1.17 | % | ok | screener | stocks/BHARTIARTL/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 0 cr cr; rank (trading universe) 4; GICS Wireless Telecommunication Services; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 116,547 cr | 25,312 cr | 21.7 | 4,255 cr | 5.50 | 6.8 | 2.55 | 55,017 cr | 10,168 cr |
| 2023 | 139,145 cr | 34,172 cr | 24.6 | 8,346 cr | 15.34 | 11.6 | 2.91 | 65,325 cr | 26,418 cr |
| 2024 | 149,982 cr | 36,966 cr | 24.6 | 7,467 cr | 14.79 | 9.4 | 2.63 | 78,898 cr | 26,692 cr |
| 2025 | 172,985 cr | 54,956 cr | 31.8 | 33,556 cr | 43.83 | 34.3 | 1.88 | 98,332 cr | 37,304 cr |
| 2026 | 210,973 cr | 63,675 cr | 30.2 | 26,695 cr | 47.99 | 20.3 | 1.31 | 122,230 cr | 74,661 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 31,010 cr; 1y / 3y TTM NI CAGR -19.542 / 60.169; quality comment: valid data
- Net debt Rs 126,908 cr at 31-Mar-26 (total debt 195,412 - cash 68,504, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 74,297 cr at 30-Sep-26; gross debt FY21 162,785, FY22 169,678, FY23 226,020, FY24 215,592, FY25 213,642, FY26 195,412. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 8.98; P/E 43.2; fwd P/E 1y / 2y 34.1 / 24.8
- Estimates: FY1 revenue growth 15.987; FY1 / FY2 EPS growth 10.167 / 51.354
- Price: close 2,146.30; change 1m / 3m / 6m / 1y 8.8% / 14.3% / 17.7% / 2.1%; distance from 52-week high -1.2%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 50.09% (-0.01 pp), MF 12.29% (0.44 pp), FII 25.45% (-1.04 pp), pledged n/a%
- Street: 32 recommendations, buy ratio 0.90625 (3m ago 0.903225806451613)
- Quant percentiles: quality 31.1307, STG 62.1406, LTG 84.2496, value 82.4047, RS 1y 50.1562, momentum 81.6024; bottom-quintile: none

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 93.2203 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0067 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0187 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 12.294 | >= 2.5 |
| default probability (SDP) | 0.0291 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 1482.8983 cr/day; % days 93.2203; one-mil % 0.0067; max 0.0187.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BHARTIARTL/quarterly.csv` <- https://www.screener.in/company/BHARTIARTL/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 16135 vs workbook 14781.2; Mar 2025: screener 12476 vs workbook 11021.8; Jun 2025: screener 7422 vs workbook 5947.9; Sep 2025: screener 8651 vs workbook 6791.7 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 41473.0 | 12.0 | 21846.0 | 53.0 | 475.0 | 5897.0 | 4153.0 | 6.31 |
| Dec 2024 | 45129.0 | 19.0 | 24597.0 | 54.0 | 9675.0 | 16892.0 | 16135.0 | 25.95 |
| Mar 2025 | 47876.0 | 27.0 | 27009.0 | 56.0 | 403.0 | 9584.0 | 12476.0 | 19.33 |
| Jun 2025 | 49463.0 | 28.0 | 27839.0 | 56.0 | 592.0 | 10504.0 | 7422.0 | 10.43 |
| Sep 2025 | 52145.0 | 26.0 | 29561.0 | 57.0 | 809.0 | 12322.0 | 8651.0 | 11.91 |
| Dec 2025 | 53982.0 | 20.0 | 30783.0 | 57.0 | 562.0 | 12301.0 | 8503.0 | 11.63 |
| Mar 2026 | 55383.0 | 16.0 | 31492.0 | 57.0 | -2198.0 | 10045.0 | 9247.0 | 12.02 |
| Jun 2026 | 58539.0 | 18.0 | 33303.0 | 57.0 | 661.0 | 13773.0 | 10012.0 | 13.09 |
| Sep 2026 | 60878.0 | 17.0 | 34946.0 | 57.0 | 806.0 | 15428.0 | 10710.0 | 14.24 |

## 3. Return since the last rebalance

- ai_dc: 11.6% (2026-09-17 -> 2026-12-03); vs benchmark 5.4 pp; contribution 1.16 pp; sub-sector -18.5 pp; stock-specific 24.0 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BHARTIARTL/Q2FY27/`)

Call: 2026-11-12; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89453.pdf

**Summary**

Management described a quarter of broad-based sequential improvement, with revenue, EBITDAaL and operating cash flow all rising as execution discipline, cost efficiencies and healthy margin performance outweighed meaningful capex. India EBITDAaL increased 4% to over Rs.20,400 crores with margin up 40 bps to 52.7%, while consolidated leverage improved to 0.70x net debt to EBITDAaL and India excluding passive infrastructure fell below 1x at 0.96x, supported by strong cash generation. The company emphasized premiumization in mobile, with the 5G user base crossing 200 million and ARPU momentum still benefiting from upgrades, postpaid growth, international roaming and top-ups after the Q2 prepaid pricing intervention largely played out. Management also pointed to expansion in enterprise digital services, early scale-up in payments and lending, and continued investment in fiber, data centers and cloud, while acknowledging near-term pressure from fiber home-pass spending, lumpy data-center capex and slower Hexacom additions tied to weather and pricing. Near term, management expects tariff-related churn at Hexacom to normalize, Q3 to improve, and further ARPU upside to come from commercial execution and a broader pricing reset for heavier data users.

**Positives**

- **Broad-Based Revenue, Margin, and Cash Flow Strength**: Bharti Airtel delivered a broadly strong quarter across India and Africa, with consolidated revenue rising to about Rs.60,900 crores, EBITDAaL increasing to about Rs.31,500 crores, and operating free cash flow remaining robust at over Rs.19,000 crores despite elevated capex. India excluding passive infrastructure also grew solidly, with EBITDAaL above Rs.20,400 crores and margin expanding to 52.7%, while Africa posted 6.7% constant-currency revenue growth. The combination of sequential growth, healthy profitability, and strong cash generation shows resilient operating momentum and effective execution across the portfolio.
- **India Core Business Premiumization and Subscriber Momentum**: India’s mobile and fixed-line businesses continued to show healthy underlying momentum, supported by premiumization, convergence, and stronger customer mix. Mobile added 0.7 million revenue-earning customers and 2.9 million smartphone data customers, postpaid delivered record net additions of 1.2 million, and ARPU rose to Rs.271. Homes contributed 670,000 net additions, Airtel Business grew to about Rs.5,800 crores, and the digital portfolio kept expanding at a double-digit pace, indicating that the core India franchise is still gaining quality and breadth.
- **Strong Balance Sheet and Improving Capital Efficiency**: Leverage continued to improve, with consolidated net debt to EBITDAaL falling to about 0.70x and India excluding passive infrastructure dropping below 1x to 0.96x. This improvement was supported by disciplined capital allocation, cost efficiencies, and robust cash generation even after meaningful quarterly investment. The balance sheet strength provides flexibility to keep funding growth initiatives while preserving financial resilience.
- **Financial Services Platform Gaining Early Scale**: Airtel’s financial services business is emerging as a meaningful growth avenue, with lending services launched in Q2 already gaining traction and monthly loan disbursements running at about Rs.770 crores. Airtel Payments Bank also continued to scale well, with more than 125 million monthly transacting users, annualized revenue run rate above Rs.3,500 crores, and deposits above Rs.4,400 crores, all growing year on year. These trends suggest the platform is building usage, monetization, and reach in a large addressable market.
- **Data Center and Cloud Expansion Opportunity**: The company is positioning itself for a major long-term expansion in data centers and cloud, supported by strategic land acquisition and rising customer demand. Nxtra delivered strong revenue growth from capacity additions and new contract wins, while Airtel Cloud is nearing full service availability, has added customer logos, and broadened its service portfolio. Management also signaled willingness to invest toward a much larger capacity target over time, reinforcing a sizable multi-year growth opportunity.
- **Digital, AI, and Network Innovation Driving Future Growth**: Airtel is increasingly using digital platforms and AI to enhance customer experience, improve operating efficiency, and create new monetization opportunities. AI is already being used at scale for customer decisioning, spam protection, energy optimization, and internal automation, while the unified customer data platform and Converge Data Engine are enabling more personalized engagement. The company also sees meaningful upside from future ARPU growth, 5G monetization, and differentiated offerings such as Fast Lane and premium postpaid products.
- **Home, Fiber, and Convergence Strategy Creating Stickier Growth**: The company is leaning into fiber-led home expansion and convergence as a long-term value-creation strategy. Management believes fiber offers the best customer experience and stickiest relationships, and is prioritizing aggressive fiberization while using FWA only selectively at the fringes. The One Airtel convergence plan is already improving portfolio quality, customer durability, and lifetime value, while rising smart TV adoption and in-home data usage are supporting higher broadband demand.
- **Enterprise and B2B Growth Trajectory Improving**: The enterprise business is showing a healthier growth trajectory, with B2B growth improving to 11.5% from about 7% a couple of quarters earlier. Performance is being supported by stronger digital momentum in cloud, cybersecurity, IoT, and CPaaS, as well as better account management and large deal wins across core connectivity and the digital portfolio. Management expects this improving mix to continue supporting growth over the coming years.
- **Sustainability and Operational Excellence Supporting Long-Term Efficiency**: Airtel is making visible progress on sustainability and operational efficiency, with about 50,000 sites now running on solar power and diesel consumption declining across the network. Group-wide initiatives are improving execution rigor and creating savings across capex and opex, while AI-led energy optimization is reducing fuel and power wastage. These actions support both cost reduction and a more future-ready operating model.
- **Bharti Hexacom Delivering Strong Growth and Profitability**: Bharti Hexacom reported a strong quarter with revenue above Rs.2,580 crores, EBITDAaL above Rs.1,250 crores, and a 48.6% margin, while operating free cash flow remained healthy at about Rs.920 crores. The mobile base reached 29 million customers, smartphone additions remained strong, and homes, offices, and other businesses added 71,000 customers with about 3.7% sequential revenue growth. Low net debt excluding leases and continued investment in 5G and network modernization indicate a well-balanced growth and financial profile.
- **Improving Postpaid and ARPU Monetization Outlook**: Management remains confident in future monetization from plan upgrades, postpaid growth, international roaming, and top-ups, with the recent prepaid pricing intervention largely having played out. Postpaid is being positioned as a premium, differentiated offering, and recent enhancements such as Fast Lane and added value for overseas travelers are helping deepen the value proposition. The company also sees substantial room to convert more customers into postpaid, which should support further ARPU expansion over time.

**Negatives**

- **Digital TV Subscriber Losses**: The digital TV business experienced a material customer decline, losing over 400,000 subscribers in the quarter. The weakness was driven primarily by the DTH segment, indicating continued pressure in the legacy pay-TV base even as IPTV adoption remained supportive of the broader convergence strategy. This suggests that the company is still facing structural erosion in parts of its video business, with growth in newer products not fully offsetting losses in the legacy platform.
- **Handset Affordability Is Slowing Upgrade Momentum**: Customer handset upgrades have softened as entry-level smartphone prices rose sharply and shipment volumes slowed. The pressure is most visible in lower-end devices, where affordability is constraining replacement demand and making the upgrade cycle less robust in the near term. Although refurbished phones are helping offset some of the weakness, the broader theme remains that device pricing and weaker shipment trends are creating a headwind for customer upgrades.
- **Data Center GPU Leasing Carries Execution and Counterparty Risk**: Management signaled caution around bare-metal GPU leasing because of froth in the market and elevated counterparty risk, especially with smaller customers. This indicates that the company sees the segment as vulnerable to commoditization and potentially unattractive on a pure capex-to-opex basis. While the company remains interested in higher-value AI-related offerings, the near-term risk is that aggressive expansion into GPU infrastructure could expose it to weak returns, customer quality issues, and lumpy capex before the business model is proven.
- **Home Broadband Investment Is Pressuring Profitability**: The home broadband business is still in an investment-heavy growth phase, and heavy spending on fiber and customer premises equipment is softening EBIT in the near term. Profitability has also been pressured by prior acquisition-quality issues at low ARPUs, which management is now trying to correct. In addition, fiber availability remains constrained in some Northeast locations, which could limit rollout speed and delay the segment’s ability to scale efficiently.
- **Mobile Continuity Was Hurt by Tariff Changes and Severe Weather**: Mobile customer continuity weakened after tariff intervention, and the quarter was further disrupted by severe weather in the Northeast, which materially hurt recharge behavior and retention. Management described the pricing impact as typically temporary, but the weather-related disruption was significant enough to make performance worse than peers and weigh on subscriber continuity more sharply than usual. The issue appears partly transitory, but it still reflects a meaningful near-term operating headwind for mobile additions and recharge activity.
- **Northeast Disruption Weakened Hexacom’s Relative Performance**: Bharti Hexacom underperformed Airtel on ARPU, revenue growth, net additions, and recharge continuity, largely because adverse weather in the Northeast disrupted customer behavior. Management said some users could not recharge during the period, hurting both existing customer performance and new additions. The gap appears region-specific rather than structural, but it still shows that geography and weather-related disruption can materially impair growth and monetization in the short term.

**Plans / guidance**

- Management plans to build a future-ready Airtel by deepening digital network capabilities, strengthening the core portfolio, and scaling digital growth engines.
- Airtel Finance is being built around customer-first journeys, global best practices, and a seamless digital lending experience, supported by digital platforms, advanced analytics, and a disciplined operating model; monthly loan disbursement is running at about Rs.770 crores as the business expands into newer geographies.
- Nxtra is moving toward one gigawatt of capacity over the next few years, with growth supported by capacity expansion, new contract wins, and broader cloud/data center momentum.
- Indus Towers in India is pursuing digital operations transformation through Airtel’s telco-grade platforms and energy optimization aimed at eliminating diesel from sites via solarization and battery-bank deployment, with further room to scale these efforts.
- A key ESG priority is increasing the share of energy from alternate and renewable sources, supported by solar-powered deployment and lower diesel consumption across network infrastructure.
- Demand is concentrated in the top 1,000 cities, and the company will sharpen acquisition efforts in these towns while targeting customer cohorts with stronger engagement and retention to build a higher-quality customer base.
- Fiber home-pass expansion will be accelerated, while FWA-led expansion will be reduced and used only as an interim solution until areas can be fiberized; the One Airtel convergence strategy is intended to deliver a unified customer experience and deepen customer relationships as adoption grows.
- Mobile strategy remains centered on ARPU growth through premiumization, with healthy customer acquisition supported by more precise personalization and customer insights, and management believes long-term ARPU improvement depends on a more rational industry pricing structure that better monetizes data usage growth.
- Long-term mobile ARPU growth is expected to rely on industry pricing becoming more rational so data consumption can be monetized more effectively.
- Execution on B2B is focused on strengthening the infrastructure backbone for enterprise customers through sustained investment in network quality, reliability, and resilience, while sharpening offerings around cloud, cybersecurity, and IoT and strengthening account management to deepen relationships and increase share of wallet.
- Delivery and service assurance will be strengthened through digital platforms and AI, with automated root-cause analysis and proactive fault resolution used to improve customer experience.
- AI is being scaled across customer, network, and internal operations, with management shifting from experimentation to use cases already generating measurable value and embedding AI into workflows to redesign operating models.
- The company is extending its efficiency efforts beyond operational savings into structural cost innovation, including initiatives in energy and virtualizing set-top boxes for IPTV.
- Capital and operational investments will continue to be directed toward future-proofing Airtel, indicating a sustained focus on strengthening the long-term business model.
- Future ARPU improvement is expected to come from plan upgrades, postpaid, international roaming, and top-ups, with management saying there is still significant room to expand ARPU on the base and that the Q2 prepaid pricing intervention has largely run its course.
- AI-related network traffic is currently very small but expected to increase, with Airtel building the capabilities and investment needed to support higher uplink demand; the near-term investment required is not expected to be substantial at present, though spending will be made as required if demand grows.
- The Rs 299 pack is characterized as an internal experiment on the company’s base to move ARPU higher, rather than a complete fix to pricing architecture, and management says a meaningful pricing-architecture correction requires the industry to move more decisively toward charging for data.
- Core business capex is expected to remain aligned with existing guidance, while the company plans to increase investment in cloud capabilities and data centers as it scales from a 200-250 megawatt setup toward a gigawatt.
- Incremental capital spending is being directed toward data centers and cloud capabilities rather than wireless or home broadband, and management links these investments to a broader build-out strategy.
- The company sees substantial headroom to upgrade customers into postpaid, citing a current base of 30–31 million postpaid customers and a market of postpaid look-alike users, and it intends to further accelerate conversion rates.

**Delivered this quarter (executed actions)**

- Bharti Airtel submitted its earnings call transcript for the quarter and six months ended September 30, 2026 under Regulation 30 to the NSE and BSE, and the audited Q2 and first-half FY2026 transcript was also uploaded to the company website.
- Bharti Airtel delivered another strong quarter, with consolidated revenue rising 4% sequentially to about Rs.60,900 crores, Africa constant-currency revenue up 6.7%, India excluding passive infrastructure up 3.2%, consolidated EBITDAaL up 5.5% to about Rs.31,500 crores, EBITDAaL margin at 51.7%, and operating free cash flow above Rs.19,000 crores after capex of about Rs.12,500 crores.
- India excluding passive infrastructure generated EBITDAaL of over Rs.20,400 crores, up 4%, with margin expanding to 52.7% and operating free cash flow close to Rs.13,000 crores despite quarterly capex of Rs.7,430 crores.
- Bharti Airtel invested about Rs.2,900 crores in a strategic land parcel to support its one-gigawatt data center capacity ambition and improved consolidated net debt to EBITDAaL to about 0.70, while India excluding passive infrastructure fell below 1x to 0.96x.
- The India business showed broad-based momentum, led by mobile portfolio premiumization, steady homes growth through convergence, strong Airtel Business performance, and double-digit digital portfolio growth.
- Airtel Money lending services launched in Q2 and gained momentum as the company expanded into newer geographies, while Airtel Finance’s monthly loan disbursement run rate reached about Rs.770 crores.
- Airtel Payments Bank ended Q2 with more than 125 million monthly transacting users, an annualized revenue run rate above Rs.3,500 crores, and deposits above Rs.4,400 crores, with both revenue and deposits growing year on year.
- Airtel Cloud gained momentum as more critical services went live, new customer logos were added, and the services portfolio expanded, while the company also expanded its data center and cloud growth pipeline through a strategic land investment.
- Group synergies across technology, network, operations, supply chain, and talent produced realized benefits in growth and cost savings, including homes and B2B growth in Africa and lower capex and opex.
- Indus Towers India advanced a digital operations transformation that improved workflow rigor, field productivity, and execution visibility, while also pursuing energy optimization through solarization and battery-bank deployment to reduce diesel use.
- Airtel Money Africa was listed on the London Stock Exchange in October at an implied valuation of about $7 billion, marking one of London’s largest IPOs and bringing the number of London-listed subsidiaries to two.
- Solarization expanded across the network over the last two years, with about 50,000 sites now operating on solar power to reduce diesel consumption and increase the share of alternate and renewable energy.
- In mobile, Bharti Airtel added 0.7 million revenue-earning customers and 2.9 million smartphone data customers in the quarter, while post-paid delivered record net additions of 1.2 million, rose to 8.3% of the base, and contributed nearly 30% of customer net adds over the last four quarters.
- ARPU increased to Rs.271 from Rs.264, helped by one extra day in the quarter, while management said the Q2 prepaid pricing intervention had largely worked through the base.
- Homes delivered net additions of 670,000, with momentum building from the prior quarter, and Digital TV lost over 4 lakh customers, largely due to the DTH business, although IPTV adoption remained strong.
- Airtel Business revenue increased to about Rs.5,800 crores, up 3.8% sequentially and 11.4% year over year, supported by large deal wins across core connectivity and the digital portfolio and a strong funnel and order book.
- The digital portfolio posted about 4% sequential revenue growth, supported by traction in cloud, cybersecurity, IoT, digital platforms, and CPaaS, along with notable deal wins.
- The company said its network and acquisition actions are already improving portfolio quality and customer durability, while the shift toward fiber is strengthening quality and retention and the One Airtel convergence plan is deepening engagement and customer lifetime value.
- Airtel strengthened customer experience through upgrades to the transport layer beneath the 5G network, construction of edge data centers, AI-led workmanship tools for homes installation and service quality, and a unified customer data platform with the Converge Data Engine for more personalized engagement.
- Over the past two quarters, Bharti Airtel built a homegrown Agent Bridge platform and added GPU capacity across data centers to accelerate AI deployment across customer-facing and internal journeys.
- ... more in `stocks/BHARTIARTL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a quarter of broad-based growth, disciplined cash generation and a steadily strengthening strategic position, while acknowledging that heavy investment would continue to weigh on near-term spending. Consolidated revenue, EBITDA and operating cash flow all rose, and leverage improved further, even as elevated capex kept operating free cash flow under scrutiny; management also pointed to recent rating upgrades as validation of capital discipline. Africa was framed as the group’s central growth engine, with the region continuing to outperform, annualized EBITDA above Rs.35,000 crores, and the Airtel Money business scaling quickly with quarterly revenue above $400 million and 26% constant-currency growth. In India, mobile momentum remained strong, supported by record postpaid additions and better smartphone data mix, while management said there was still substantial room for ARPU expansion without an immediate tariff increase. At the same time, home growth was being redirected toward fiber after early FWA economics proved weaker, and B2B was shifting toward a higher digital mix. Management guided to continued heavy investment in data centers, AI and cloud, with annual capex around the $4 billion level, while near-term growth remained tied to execution across these priorities.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Telecom services

**MGS (management narrative): 8** (previous 8)
- Consolidated revenue rose ~4% QoQ to ~Rs.60,900 crores and EBITDAaL rose ~5.5% QoQ to ~Rs.31,500 crores, with operating free cash flow >Rs.19,000 crores despite ~Rs.12,500 crores capex
- India EBITDAaL >Rs.20,400 crores (+4% QoQ) with margin expanding 40 bps to 52.7%; consolidated net debt/EBITDAaL improved to ~0.70x and India ex-passive to 0.96x
- ARPU increased to Rs.271 (from Rs.264), postpaid delivered record net adds of 1.2 million, and the 5G user base crossed 200 million
- Homes added 670,000 net subs; Airtel Business revenue reached ~Rs.5,800 crores with 11.4% YoY growth and cited large deal wins and a strong funnel/order book
- Financial services scaling: lending disbursements at ~Rs.770 crores/month; Airtel Payments Bank >125 million MTUs, ARR >Rs.3,500 crores, deposits >Rs.4,400 crores
- Data center and cloud momentum: Rs.2,900 crores land acquisition toward a 1 GW capacity ambition; Nxtra revenue growth from capacity additions and new contracts; Airtel Cloud added logos

**RSS (risks from the call): 8** (previous 5)
- Digital TV lost >400,000 subscribers in the quarter, indicating continued pressure in legacy DTH
- Handset affordability headwinds are slowing low-end smartphone upgrades, softening the near-term upgrade cycle
- Mobile continuity was hurt by tariff changes and severe Northeast weather, weighing on recharges and net adds; Hexacom underperformed due to this region-specific disruption
- Home broadband profitability under pressure given heavy fiber/CPE investment and prior low-ARPU acquisition quality issues; some fiber availability constraints in parts of the Northeast
- Management expects normalization: tariff-related churn to ease and Q3 to improve, with a tailwind as Northeast recharge patterns normalize
- Risk approach articulated: selective use of FWA in favor of fiber-led strategy, focus on higher-quality customer cohorts and convergence to improve durability/ARPU
- Caution on bare-metal GPU leasing due to counterparty/return risk suggests disciplined avoidance of higher-risk DC exposure; leverage improved to ~0.70x, providing financial resilience

**BOS (brokers' opinion): 8** (previous 8)
- ICICI Direct rates the stock Buy with a ₹2,400 SOTP-based TP vs CMP ₹2,055 (+17%), anchored on India wireless ARPU uplift and subscriber momentum (ARPU ₹271 in Q2FY27 after pricing action)
- Named catalysts: tariff hikes/ARPU improvement, upgrades and postpaid adoption, continued 4G/5G net adds, Airtel Money Africa listing/monetisation, and Nxtra/data-centre expansion with GPU/AgentBridge monetisation
- Q2FY27 operating momentum cited as underpinning upside: consolidated revenue ₹60,878 crore, India wireless revenue ₹30,943 crore, adjusted PAT ₹9,015 crore, 4G/5G data sub-base 304.6 mn, supporting sustained FCF and premium valuation
- Thesis includes differentiated adjacencies beyond core wireless (Africa monetisation; AI-enabled DC/AgentBridge) and disciplined capex reallocation to fibre/transport/data centres

**BRS (brokers' risks): 7** (previous 8)
- Worst broker-flagged risk: delay in tariff hikes could derail ARPU progression, with the recommendation explicitly contingent on sustained ARPU/subscriber momentum and warning of valuation pressure if levers don’t sustain
- Operational competitive risk flagged: potential market-share losses in the wireless business
- Execution/financial sensitivity: if FCF weakens or capex ramps above guidance, leverage/return ratios could deteriorate; broker highlights net debt (ex-lease) of ₹88,277 crore as context
- No governance, regulatory enforcement, or fraud issues flagged; sentiment remains aligned on Buy, suggesting risks are viewed as manageable rather than thesis-breaking

**NPS (news positives): 8** (previous 8)
- Anchor positive: Strong Q2 FY27 delivery — consolidated revenue Rs 60,878 crore (+16.7% YoY) with ARPU at Rs 271 and YoY net profit growth reported at ~24–31%; shares rose >3% on the print (items dated Nov 5–6, 2026)
- Company-specific expansion: MoU with Assam govt to build three data centers (Jorhat 10MW Rs 2bn; Silchar 15MW Rs 2.55bn; Guwahati 15MW Rs 2.5bn) — total 40MW, first-phase spend Rs 7.05bn; alongside an additional Rs 15bn plan for 4G/5G in the state (Nov 25–26, 2026)
- Brokerage-backed outlook naming Airtel as top pick and issuing Buy ratings with TP ~₹2,380–₹2,395, citing Q2FY27 outperformance (10% YoY revenue vs sector 8.5%), ARPU +7%, subscriber growth, RMS ~41%, and FY26–29 revenue/EBITDA CAGR of ~14–15% with >₹2.3T cumulative FCF (Nov 19 & Nov 27, 2026)
- Subsidiary capital action: Airtel Africa launched a buyback (up to 1% of issued share capital; Barclays to purchase $60–$70m by Mar 30, 2027), a shareholder-return supportive step (Nov 27, 2026)
- Listed-sub exposure momentum: Airtel Money flagged as likely FTSE 100 inclusion; shares up ~1.7% to 215.5p on the update (Nov 26, 2026)

**NNS (news negatives): 6** (previous 6)
- Anchor negative: Airtel was forced to reintroduce the ₹299 entry-level prepaid plan after withdrawal triggered churn, highlighting limits to ARPU-led pricing without subscriber losses (Nov 6 & Nov 11, 2026)
- Operational softness: Net mobile subscriber additions dropped to 0.7m in Q2FY27 from 3.3m in Q1FY27, with press noting churn risks around tariff actions while Jio’s adds rose (Nov 4 & Nov 9, 2026)
- Regulatory headwind: TRAI’s directive to prioritize low-priced packs on digital storefronts raises downtrading concerns; operators flagged revenue risk though analysts gauge <1% mobile revenue/ARPU impact for Airtel (Nov 27, 2026)
- Product/service issue: 5G ‘Fast Lane’ slicing compatibility gaps on several handset brands (Pixel/Motorola/Nothing) causing user frustration with no clear fix timeline (Oct 22, 2026)
- Capital-markets sentiment at subsidiary: Airtel Money traded below its 196p IPO issue price post-stabilization, with the stabilization manager deploying most of the greenshoe — indicating softer-than-expected demand (Nov 2 & Nov 6, 2026)

## 6. Broker reports (S3 `aiBrokerReport_output/BHARTIARTL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Direct, 2026-11-09** (Q2FY27): Buy; TP 2400 (previous None); CMP 2055  [`Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a389.json`]

Thesis: Airtel's India wireless momentum is the core investment thesis: rising ARPU supported by pricing actions and sustained subscriber additions underpin revenue growth and margin expansion. The company is also scaling enterprise and international franchises while converting strong operating cash flows (driven by healthy wireless margins) into balance-sheet strength, which supports the SOTP-based target of ₹2,400/share. The call is conditional on continued ARPU improvement, subscriber growth, and the company converting tariff and product initiatives into sustained FCF generation.

Catalysts: Tariff hikes / ARPU improvement; Further upgrades and postpaid adoption driving ARPU; Continued 4G/5G net additions and subscriber base growth; Airtel Money Africa listing and monetisation; Nxtra/data-centre expansion and GPU/AgentBridge monetisation

Risks: Market share losses in wireless business; Delay in tariff hike

Q1FY27 reports (for TP changes): PL Capital: Buy TP 2275; Axis Direct: Buy TP 2530

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-09 [Tender Invitation for Airtel-related Infrastructure Supplies; +0.1/-0.0]: A tender has been invited for the supply of various infrastructure items including pipes, clothing stands, L bends, clamps, matkas, water tanks, dustbins, filters, and Airtel dishes, with a total quantity of 76 units. The contract appears to be related to Bharti Airtel Ltd's operational or infrastructure needs, with Kritika Trading Co and Krishna Trading Co mentioned as associated vendors.
- 2026-12-07 [Macquarie's Inclusion of Bharti Airtel in Asia Strategy; +0.75/-0.05]: Macquarie has selected Bharti Airtel as part of its Asia Diviner strategy, highlighting the company's role in India's expected resumption of mid-teens earnings growth and returns trajectory after a recent lull. The brokerage notes that while India's traditional appeal faced challenges from surging earnings in South Korea and Taiwan, this trend is reversing, positioning Bharti Airtel favorably with
- 2026-12-05 [Airtel Money's Emerging Market Appeal in London; +0.7/-0.0]: The article highlights Airtel Money's presence and appeal in London, emphasizing that the platform continues to attract interest from emerging markets. This suggests Bharti Airtel Ltd's financial services arm is maintaining or expanding its influence beyond domestic markets, potentially enhancing its international footprint and revenue streams.
- 2026-12-03 [Bharti Airtel's Subscriber Base Decline and Market Competition; +0.1/-0.75]: Bharti Airtel experienced a decline of 2.4 million active subscribers in October, marking its sharpest fall in 11 months, reducing its base to 489.09 million. The elevated churn was attributed to a mid-August tariff intervention, which Airtel rolled back in early November to aid recovery. In contrast, Vodafone Idea added 0.4 million subscribers, its first gain in 10 months, while Reliance Jio main
- 2026-12-03 [Bharti Airtel's Postpaid International Roaming Plan Commitment and Penalty; +0.2/-0.6]: Bharti Airtel launched new postpaid plans bundling free international roaming packs for primary and family members. However, the plans include a 90-day 'Commitment Period' during which customers must remain on Airtel's postpaid plan with international roaming benefits. If customers disconnect, port out, or migrate to prepaid within this period, they face an exit penalty of Rs. 2,000 + GST per numb
- 2026-11-27 [Anticipated Telecom Tariff Hike & Analyst Recommendation; +0.9/-0.0]: Jefferies anticipates a telecom tariff hike in April of next year, identifying Airtel as their top pick within the sector. This outlook suggests potential for increased average revenue per user (ARPU) and improved profitability for Bharti Airtel Ltd.
- 2026-11-26 [Airtel Uganda Dividend Declaration; +0.8/-0.0]: Airtel Uganda Limited announced the closure of its books and declared an interim dividend. While the specific details of the dividend (amount, record date, payment date) are not available in the provided text, the declaration itself signifies financial health and a return to shareholders.
- 2026-11-26 [Bharti Airtel's Data Centre and Network Expansion in Assam; +0.95/-0.0]: Bharti Airtel has signed an MoU with the Assam state government to establish two new data centers in Jorhat (10MW, Rs2bn investment) and Silchar (15MW, Rs2.55bn investment). These are in addition to a 15MW data center already under construction in Guwahati (Rs2.5bn investment, scheduled for completion by March 2028). Upon completion of all three facilities, Bharti Airtel's total data center capaci
- 2026-11-26 [Airtel Money's Potential FTSE 100 Inclusion; +0.9/-0.0]: Airtel Money is likely to be included in the FTSE 100 index during the next quarterly review, according to indicative data from FTSE Russell. Following this news, Airtel Money's shares were up 1.7% to 215.5p, compared to its IPO pricing of 196p in early November.
- 2026-11-25 [Bharti Airtel's Data Center Expansion in Assam; +0.9/-0.05]: Bharti Airtel Ltd is set to invest approximately 12 billion rupees (around $130 million or ~1,200 crore) in establishing three new data centers in the Indian state of Assam. These facilities will have a combined capacity of 40 MW. The investment includes a 15 MW data center in Guwahati (approx. 7 billion rupees), a 10 MW facility in Jorhat (approx. 2 billion rupees), and a 15 MW facility in Silcha
- 2026-11-23 [Bharti Airtel Foundation's Educational Scholarships & CSR Initiatives; +0.75/-0.0]: Bharti Airtel Foundation, the philanthropic arm of Bharti Enterprises, has granted 55 scholarships to engineering students at Chandigarh University. These scholarships, part of a program launched in 2024, are valued at over Rs 7 crore (cumulative Rs 7.7 crore over four years) and cover 100% of tuition, hostel, and mess fees. The initiative targets deserving students from diverse socio-economic bac
- 2026-11-19 [Positive Analyst Coverage for Airtel's Mobile Commerce and Africa Operations; +0.8/-0.0]: Several financial institutions have initiated or resumed coverage on key subsidiaries of the Airtel group. Airtel Mobile Commerce NV received multiple positive ratings, including 'buy' from Citigroup and Jefferies, and 'overweight' from Barclays and JP Morgan, alongside a 'neutral' initiation from Goldman Sachs. Concurrently, BofA Global Research resumed coverage on Airtel Africa with a 'buy' rati
- 2026-11-19 [Airtel Achieves Top Brand Value in India; +0.9/-0.0]: Bharti Airtel has been recognized as India's most valuable brand in Kantar's 2026 BrandZ report, becoming the only brand to exceed a $40 billion valuation. This marks a significant improvement from its 2025 position within the top three. The report attributes this success to strong tailwinds in the telecom sector, driven by high data consumption, and highlights Airtel's strategic evolution into a 
- 2026-11-15 [Stock Recommendation and Technical Outlook; +0.95/-0.0]: A market expert from Motilal Oswal Financial Services has recommended buying Bharti Airtel shares, setting a target price of Rs.2,230 and a stop loss of Rs.2,040. Technical analysis indicates strong bullish momentum, with the stock forming a bullish candle and nearing a pole-and-flag breakout. A decisive move above Rs.2,120 is expected to trigger a sharp upmove towards its all-time high of Rs.2,15
- 2026-11-14 [Road Infrastructure Restoration; +0.1/-0.0]: Bharti Airtel is undertaking road restoration work in various locations including Bharathi Salai, Quaid-e-milleth Rd, Kutchery Rd, R.a. Puram 2nd Main Rd, Thiru Vi. Ka. High Rd, Royapettah High Rd, Uthamar Gandhi Salai, Haddows Rd, and Sterling Rd (D-114, 116, 119, 121). This activity indicates ongoing infrastructure development and subsequent civic responsibility in restoring public property afte
- 2026-11-13 [Airtel Payments Bank IPO Consideration; +0.6/-0.1]: Bharti Airtel's payments business, Airtel Payments Bank, is reportedly exploring an Initial Public Offering (IPO) and is considering a debut on the stock market. This indicates a potential strategic move to unlock value and raise capital for the subsidiary.
- 2026-11-11 [Bharti Airtel's ARPU Strategy and Subscriber Retention Challenges; +0.2/-0.5]: Bharti Airtel faced a 'revenue conundrum' as it was forced to reintroduce an entry-level prepaid plan (₹299/month) after its withdrawal led to subscriber churn and a sharp dip in customer additions. This highlights the challenge in increasing Average Revenue Per User (ARPU) while retaining subscribers in a competitive market. Despite this setback, Airtel's monthly ARPU stood at ₹271 in Q2 2026-27,
- 2026-11-09 [Mobile Subscriber Performance & ARPU Strategy; +0.4/-0.5]: Bharti Airtel experienced a significant decline in net mobile subscriber additions, falling from 3.3 million in Q1FY27 to 0.7 million in Q2FY27, while rival Jio saw an increase. This divergence is partly attributed to Airtel's tariff adjustments, including the reintroduction of its Rs.299 prepaid plan. Despite the subscriber slowdown, Airtel's mobile Average Revenue Per User (ARPU) grew by 2.7% Qo
- 2026-11-09 [Prepaid Recharge Promotional Offers; +0.7/-0.1]: Bharti Airtel has launched a 'Buy 1 Get 1 Free' promotional offer on its Rs.349 and Rs.399 prepaid recharge plans. This limited-period scheme, available to select subscribers via the Airtel Thanks app, effectively doubles the validity of these plans to 56 days and significantly reduces the effective monthly cost. The plans include benefits such as daily data (2GB/day for Rs.349, unlimited 4G/5G fo
- 2026-11-09 [Airtel Money IPO Performance; +0.3/-0.3]: Airtel Money concluded its London IPO by exercising the remaining portion of its greenshoe option, adding a modest £237,360 and bringing the total deal size to £529.4 million. During the stabilization period, the stock largely traded below its 196p issue price, though it showed some recovery towards the end. Despite the initial trading performance, bankers involved in the IPO expressed satisfactio
- 2026-11-09 [Valuation and Market Perception; +0.1/-0.3]: Bharti Airtel's stock has remained flat in 2026. Its valuation, based on market capitalization to EBIT (excluding Africa telecom and Indus Towers), stands at approximately 24x, which is about a 10% discount compared to Jio. The market perceives Jio Platforms as a 'clean play' on Indian telecom services, whereas Bharti's diversified business interests, including passive infrastructure (Indus Towers
- 2026-11-09 [Home Broadband Business Outlook; +0.3/-0.4]: Airtel's home broadband segment showed growth, with customer additions increasing by 4.7% QoQ to 15.36 million by the end of September. However, the management indicated a strategic shift, scaling back fixed wireless access (FWA)-led expansion. The deployment of fibre-to-the-home (FTTH) connections is expected to take longer, which could potentially impact the near-term growth trajectory of home b
- 2026-11-06 [ARPU Growth Outlook; +0.8/-0.1]: An executive from Bharti Airtel Ltd. indicates that the company continues to see significant potential and 'headroom' for Average Revenue Per User (ARPU) growth.
- 2026-11-06 [Airtel Money Performance Trend; +0.1/-0.7]: Airtel Money's performance is noted to be 'just below' as a period of stabilization has ended. This suggests a potential decline or a shift from a stable state, possibly indicating a challenging phase for the service.
- 2026-11-06 [Tariff Strategy & Churn Management; +0.2/-0.6]: Bharti Airtel has reintroduced its Rs.299 entry-level plan, which was previously withdrawn in August. This decision was made due to concerns over customer churn. Executives also stated that more tariff levers will be utilized in the future, indicating ongoing strategic adjustments to pricing.
- ... 49 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC / enterprise revenue** (`dc_enterprise_revenue`, shared; ai_dc / connectivity): Nxtra MW and revenue (Bharti); data / enterprise segment (Tata Comm). row in B: 200-250 MW (Q2 FY27, ok)
- **Order book (equipment makers)** (`order_book`, shared; ai_dc / connectivity): order book; DC/optical share. row in B:  as printed (Q2 FY27, not_disclosed)
- **Margin** (`ebitda_margin`, shared; ai_dc / connectivity): EBITDA margin trend. row in B: 57.4 % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

