# MARINE: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); qs (target_period Q1FY27 (not Q2FY27)); qs_as_of (as_of 2026-09-07 before results_cutoff); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Marine Electricals (India) Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/MARINE/`.

- **ai_dc** (SCNM_0027): universe; sub-sector **electrical_infra** (from universe.csv)
- **ai_dc candidate status: override.** ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/MARINE.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: MARINE
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/MARINE/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (quarter and half year ended 30-Sep-2026)", doc_date: 2026-11-23}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Industrial solutions (LV/MV switchgear, busways, EV chargers, EMS/IBMS) are equipment in a capex upcycle (data centres, industry). Defence & Marine (about 35% of Q2 FY27 revenue) is naval and shipbuilding packages won by tender, a systems-integration business, not a volume equipment maker. VTMS/TITAN software is a separate product type."
template_fit_source: "deck p.19, p.25, p.27, p.28, p.35"
segments:
  - {name: "Industrial solutions", what_it_does: "LV and MV switchgear, busway systems, BLOKSET LV switchboards (Schneider Electric licence), EMS and IBMS; customers in data centres, pharma, auto, oil and gas, metals, high-rise buildings", share: "64.9% of Q2 FY27 revenue (d) 263 / 405; 63.1% of H1 FY27 (d) 419 / 664", base: "Q2 FY27 and H1 FY27 revenue, consolidated", source: "deck p.9, p.19, p.33"}
  - {name: "Data-centre solutions (within Industrial)", what_it_does: "Power and bus-duct systems for data centres; PTUs for data centres made at the new Goa plant; repeat orders from named developers (Princeton Digital, Digital Edge, STT, DXDC)", share: "not_in_document (87% of order backlog is Industry; data centres are its lead driver)", base: "order backlog", source: "deck p.5, p.7, p.10, p.33"}
  - {name: "Shore Conversion Systems (within Industrial)", what_it_does: "Products made at the new Goa plant (sixth manufacturing facility)", share: "not_in_document", base: "n/a", source: "deck p.5, p.7"}
  - {name: "EV charging (Bijlify)", what_it_does: "In-house AC and DC chargers (3.3 kW to 240 kW), Bijlify app and CPMS, OCPP compliant, turnkey installation; pan-India service network", share: "not_in_document", base: "n/a", source: "deck p.19, p.40"}
  - {name: "Semiconductor and green-field electronics projects (within Industrial)", what_it_does: "LV and MV panels and automation for electronics and semiconductor plants; named as a growth segment with its own leader", share: "not_in_document", base: "n/a", source: "deck p.5, p.17, p.33"}
  - {name: "Defence & Marine solutions", what_it_does: "Electrical and automation packages for the Indian Navy, Indian Coast Guard, shipyards (GSL, CSL, GRSE, HSL) and commercial ships (bulk, tankers, passenger, offshore); about 50% share of the naval segment (company claim)", share: "35.1% of Q2 FY27 revenue (d) 142 / 405; 36.9% of H1 FY27 (d) 245 / 664", base: "Q2 FY27 and H1 FY27 revenue, consolidated", source: "deck p.9, p.19, p.25, p.26"}
  - {name: "Defence & Marine: commercial marine (nested under Defence & Marine)", what_it_does: "Turnkey electrical packages for bulk carriers, tankers, passenger vessels, battery-electric ferries and tugs (Green Port programme); Marine revenue +16% YoY in Q2 FY27", share: "not_in_document (inside the Defence & Marine figure)", base: "n/a", source: "deck p.7, p.24"}
  - {name: "Vessel traffic management (TITAN Sentinel, TITAN AVIPS) and TITAN MDA software", what_it_does: "VTS and VTMIS for ports, plus maritime domain awareness software; mandated for all Indian ports (company claim); VTMIS delivered in the Philippines", share: "not_in_document", base: "n/a", source: "deck p.19, p.36, p.37; segment placement not stated "}
company_leads_with:
  - {fact: "Q2 FY27 order inflow Rs 2,059 cr (chairman) takes the order book to Rs 3,514 cr at 30-Sep-2026, up 386% YoY; Industry is Rs 3,065 cr (87%), led by data centres. Revenue visibility stated as 6-30 months. (Roll-forward does not match)", period: "Q2 FY27 / 30-Sep-2026", base: "consolidated", source: "deck p.5, p.6, p.7; backlog split deck p.35"}
  - {fact: "Industrial revenue Q2 FY27 Rs 263 cr vs Rs 100 cr, up 164% YoY (company says +164%, chart gives +163%); Industry now 65% of Q2 revenue (d) 263 / 405", period: "Q2 FY27", base: "consolidated", source: "deck p.7, p.9"}
  - {fact: "Q2 FY27 revenue Rs 405 cr, up 82% YoY; H1 FY27 Rs 664 cr, up 71% YoY. EBITDA (incl. other income) Rs 53 cr, up 78%; PBT Rs 43 cr, up 93%; PAT Rs 32 cr, up 93%", period: "Q2 FY27 / H1 FY27", base: "consolidated", source: "deck p.5, p.6, p.11"}
  - {fact: "Defence & Marine backlog fell to Rs 449 cr at 30-Sep-2026 from Rs 699.4 cr at 30-Jun-2026, down 36% in the quarter (d) 449.0 / 699.4 - 1; Q2 revenue Rs 142 cr", period: "Q2 FY27", base: "consolidated, Defence & Marine segment", source: "deck p.28, p.9"}
  - {fact: "Trade receivables rose to Rs 544.9 cr at 30-Sep-2026 from Rs 427.7 cr at 31-Mar-2026, up 27% in six months (d) 544.9 / 427.7 - 1; H1 operating cash flow Rs 30.8 cr after a Rs 45.1 cr working-capital outflow", period: "H1 FY27 (balance sheet 30-Sep-2026)", base: "consolidated", source: "deck p.12, p.13"}
  - {fact: "Sixth manufacturing facility inaugurated at Goa (PTUs for data centres and Shore Conversion Systems); management expects it to triple overall manufacturing capacity (no date given); (d) 3x = +200%", period: "Q2 FY27 (inaugurated)", base: "company", source: "deck p.5, p.7"}
memory_draft_check: []
kpis:
  - {id: revenue, name_in_document: "Revenue from operations", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.6, p.9, p.35 (chart)", kind: own, latest: {value: 405, period: "Q2 FY27", base: consolidated, source: "deck p.6"}}
  - {id: revenue_h1, name_in_document: "Revenue from operations (half year)", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.9", kind: own, latest: {value: 664, period: "H1 FY27", base: consolidated, source: "deck p.6"}}
  - {id: total_income, name_in_document: "Total income", unit: "Rs cr", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 408.2, period: "Q2 FY27", base: "consolidated, incl. other income", source: "deck p.11"}}
  - {id: ebitda, name_in_document: "EBITDA (includes other income)", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.11", kind: own, latest: {value: 53.1, period: "Q2 FY27", base: consolidated, source: "deck p.11"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 13.0, period: "Q2 FY27", base: "on total income", source: "deck p.11"}}
  - {id: pat, name_in_document: "Profit after tax", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.11", kind: own, latest: {value: 32.1, period: "Q2 FY27", base: consolidated, source: "deck p.11"}}
  - {id: gp_margin, name_in_document: "Gross profit margin", unit: "%", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 24.2, period: "Q2 FY27", base: "on total income", source: "deck p.11"}}
  - {id: order_book, name_in_document: "Order backlog", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.10, p.28, p.35", kind: own, latest: {value: 3514, period: "30-Sep-2026", base: consolidated, source: "deck p.6 (d) 3,064.9 + 449.0 = 3,514"}}
  - {id: order_book_industry, name_in_document: "Order backlog, Industrial solutions", unit: "Rs cr", disclosed: yes, where: "deck p.35", kind: own, latest: {value: 3064.9, period: "30-Sep-2026", base: "Industrial segment", source: "deck p.35"}}
  - {id: order_book_defence, name_in_document: "Order backlog, Defence & Marine", unit: "Rs cr", disclosed: yes, where: "deck p.28", kind: own, latest: {value: 449.0, period: "30-Sep-2026", base: "Defence & Marine segment", source: "deck p.28"}}
  - {id: order_inflow, name_in_document: "Order inflow", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.7", kind: own, latest: {value: 2059, period: "Q2 FY27", base: consolidated, source: "deck p.5 (chairman); roll-forward gives about 1,846"}}
  - {id: industrial_revenue, name_in_document: "Industrial solutions revenue", unit: "Rs cr", disclosed: yes, where: "deck p.7, p.9", kind: own, latest: {value: 263, period: "Q2 FY27", base: "Industrial segment", source: "deck p.9"}}
  - {id: defence_marine_revenue, name_in_document: "Defence & Marine revenue", unit: "Rs cr", disclosed: yes, where: "deck p.7, p.9", kind: own, latest: {value: 142, period: "Q2 FY27", base: "Defence & Marine segment", source: "deck p.9"}}
  - {id: eps, name_in_document: "EPS (not annualised)", unit: "Rs", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 3.51, period: "Q2 FY27", base: consolidated, source: "deck p.11"}}
  - {id: receivables, name_in_document: "Trade receivables", unit: "Rs cr", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 544.9, period: "30-Sep-2026", base: consolidated, source: "deck p.12"}}
  - {id: employees, name_in_document: "Employees", unit: "count", disclosed: yes, where: "deck p.15", kind: own, latest: {value: "1,200+", period: "not dated", base: n/a, source: "deck p.15"}}
guidance:
  - {item: "Revenue growth FY27", status: none_stated_by_company, value: null, perimeter: "consolidated", source: "deck p.5 (chairman: 'expect to deliver continued growth'; no number)"}
  - {item: "Manufacturing capacity", status: given, value: "about 3x overall manufacturing capacity (chairman, no date)", perimeter: "company, incl. Goa plant", source: "deck p.5, p.7"}
  - {item: "Order visibility", status: given, value: "6-30 months revenue visibility from backlog Rs 3,514 cr (company view, not a forecast)", perimeter: "consolidated backlog", source: "deck p.5, p.6"}
  - {item: "EBITDA or margin FY27", status: none_stated_by_company, value: null, perimeter: "consolidated", source: "deck (whole deck read)"}
  - {item: "Capex FY27", status: not_in_this_document, value: null, perimeter: "not stated", source: "deck (whole deck read)"}
  - {item: "Call guidance (any item)", status: not_in_this_document, value: null, perimeter: "not stated", source: "concall MISSING for Q2 FY27 (pack: deck only); not read"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps, order_book_cover]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (book value is historic cost, not the earning base)"]
  reason: "Industrial solutions (the larger part of revenue and of backlog) is equipment in an order-led upcycle, so earnings are read against the 5-year average EPS with order growth; Defence & Marine is tender-won naval packages, a different type, so it gets its own line."
  follows: "ai_dc/electrical_infra note section 4, which uses infra/heavy_electrical section 4; adds sotp_parts because the profile's template_fit_reason calls Defence & Marine a systems-integration business above 5% of revenue"
  sotp_parts:
    - {part: "Industrial solutions (switchgear, busways, data-centre power systems)", method: "pe_on_5y_avg_eps read with order growth (equipment_upcycle)", input: "Industrial revenue and backlog (deck p.9, p.35)"}
    - {part: "Defence & Marine solutions (naval and commercial marine packages)", method: "order_book_cover with P/E (order_book_contractor)", input: "Defence & Marine revenue and backlog (deck p.9, p.28)"}
  needs_input:
    - "order_book_cover: order backlog and revenue are in the profile (deck p.6, p.9, p.35) but the metric is not computed by code; needed per part"
    - "sotp_parts: profit by segment is not in the deck (segment revenue and EBIT chart on deck p.9 only); VTMS/TITAN software and EV charging have no stated revenue and sit inside the two parts"
    - "ev_ebitda_ttm: CSV net debt (DB, 31-Mar-26) has the opposite sign to the deck, which shows net cash (deck p.12, p.46); EBITDA is the FY26 fallback, not four quarters; recompute from the deck balance sheet"
    - "no concall and no broker report for Q2 FY27 (deck only): no guidance on margin, capex or order conversion; fetch the concall before the manager relies on this method"
    - "net debt: use the deck, which shows net cash at Mar-26 (deck p.12, p.46), over the DB net debt; recompute EV from the deck balances (deck-number rule, 2026-12-13)"
valuation_inputs:
  - {fact: "Net cash excluding leases at 30-Sep-2026: borrowings Rs 16.0 cr long-term + Rs 51.2 cr short-term = Rs 67.2 cr, less cash Rs 9.2 cr and other bank balances Rs 129.4 cr = Rs 138.6 cr; net cash Rs 71.4 cr (d)", balance_sheet_date: "30-Sep-2026", base: consolidated, source: "deck p.12, p.13"}
  - {fact: "Lease liabilities at 30-Sep-2026: long-term Rs 20.8 cr + short-term Rs 15.4 cr = Rs 36.2 cr (d); including leases, net cash Rs 35.2 cr (d) 71.4 - 36.2. Right-of-use assets rose to Rs 28.6 cr from Rs 6.1 cr (deck does not explain the jump)", balance_sheet_date: "30-Sep-2026", base: consolidated, source: "deck p.12"}
  - {fact: "Net cash at 31-Mar-2026 (d) borrowings Rs 84.2 cr less cash and bank balances Rs 148.1 cr = net cash Rs 63.9 cr; deck chart shows net debt of Rs -64 cr", balance_sheet_date: "31-Mar-2026", base: consolidated, source: "deck p.12, p.46"}
  - {fact: "Total equity Rs 548.1 cr (equity share capital Rs 28.0 cr, other equity Rs 510.8 cr, non-controlling interest Rs 9.4 cr)", balance_sheet_date: "30-Sep-2026", base: consolidated, source: "deck p.12"}
  - {fact: "Share count not stated in the deck; EPS rows imply different counts. No price in the pack, so no market value", share_count: "not stated", source: "deck p.11"}
  - {fact: "Operating cash flow: FY26 Rs -16.1 cr; FY25 Rs +55.4 cr; H1 FY27 Rs +30.8 cr (H1 FY26 Rs +28.3 cr)", base: consolidated, source: "deck p.50, p.13"}
  - {fact: "Order backlog split: Industrial Rs 3,064.9 cr (87%), Defence & Marine Rs 449.0 cr (13%) at 30-Sep-2026; total 9.9x the Rs 356 cr backlog of 31-Mar-2022", balance_sheet_date: "30-Sep-2026", base: consolidated, source: "deck p.6, p.10, p.28, p.35"}
  - {fact: "Defence & Marine is about 35% of Q2 FY27 revenue; the Indian Navy naval procurement pipeline is quoted by the company as Rs 2.35 lakh cr through 2035 (company claim, no source date)", source: "deck p.9, p.26"}
break_signals:
  - {signal: "Defence & Marine backlog down 36% in Q2 (Rs 699.4 cr to Rs 449.0 cr) while Q2 revenue was Rs 142 cr; implied net Defence & Marine order inflow about minus Rs 108 cr (d) 449.0 - 699.4 + 142", source: "deck p.28, p.9"}
  - {signal: "Operating cash flow negative in FY26 (Rs -16.1 cr) despite PAT Rs 58.6 cr; working-capital outflow of Rs 45.1 cr in H1 FY27", source: "deck p.50, p.48, p.13"}
  - {signal: "Trade receivables up 27% in six months to Rs 544.9 cr (Mar-26: Rs 427.7 cr)", source: "deck p.12"}
  - {signal: "Lease liabilities up from Rs 2.4 cr to Rs 20.8 cr (long-term) and right-of-use assets up from Rs 6.1 cr to Rs 28.6 cr in six months; no explanation in the deck", source: "deck p.12"}
  - {signal: "Industrial order inflow implied by backlog roll-forward: 3,064.9 - 1,373.5 (Jun-26) + 263 = about Rs 1,954 cr in Q2 (d); company total inflow Rs 2,059 cr", source: "deck p.35, p.9, p.5"}
web_facts: []
flags: []
```

## B. KPI values for MARINE (`cycles/2026Q4/data/kpi/kpi_values.csv`, 40 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 405 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 50 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 12 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 4 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 5 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 5 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 43 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 32 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 2.27 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 5.6776 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 88.5976 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 29.5678 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 79.3214 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 65.195 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue |  | Q2 FY27 | 405 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-23 | extract | ok | Revenue from operations, 82% YoY (p.5 chairman message) |
| revenue_h1 |  | H1 FY27 | 664 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-23 | extract | ok |  |
| total_income |  | Q2 FY27 | 408.2 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | extract | ok | Includes other income; P&L table layout garbled, value aligned to Q2 FY27 column |
| ebitda |  | Q2 FY27 | 53.1 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | extract | ok | EBITDA includes other income; p.6 prints Rs. 53 crores |
| ebitda_margin | yes | Q2 FY27 | 13.0% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | extract | ok | On total income; P&L table layout garbled, value aligned to Q2 FY27 column |
| pat |  | Q2 FY27 | 32.1 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | extract | ok | p.6 prints Rs. 32 crores |
| gp_margin |  | Q2 FY27 | 24.2% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | extract | ok | On total income; P&L table layout garbled, value aligned to Q2 FY27 column |
| order_book |  | 30-Sep-2026 | 3,514 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-23 | extract | ok | p.6 and p.15 also print Rs. 3,514 crores |
| order_book_industry |  | 30-Sep-2026 | 3,064.9 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.35 | 2026-11-23 | extract | ok | Industrial solutions order backlog; p.6 prints Rs. 3,065 crores |
| order_book_defence |  | 30-Sep-2026 | 449.0 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-23 | extract | ok | Defence and Marine order backlog; p.6 prints Rs. 449 crores |
| order_inflow |  | Q2 FY27 | 2,059 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | extract | ok | Addition of new orders in the quarter; also p.7 |
| industrial_revenue |  | Q2 FY27 | 263 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-23 | extract | ok | Industrial solutions bar in revenue chart (series read by position; p.7 cites Industry +164% YoY) |
| defence_marine_revenue |  | Q2 FY27 | 142 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-23 | extract | ok | Defence and Marine bar in revenue chart (series read by position); 263 + 142 = Q2 total printed as 405 on p.8 |
| eps |  | Q2 FY27 |  |  |  |  | Rs | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-23 | extract | not_found | Searched p.11 EPS row: layout garbled and the printed values do not reconcile to PAT per share for Q2 FY27 (3.51 implies about 9.1m shares,  |
| receivables |  | 30-Sep-2026 | 544.9 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11-23 | extract | ok | Balance sheet layout garbled; mapped to Sept-26 column (current assets sum to printed total 925.6) |
| employees |  | not dated | 1,200+ |  |  |  | count | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-23 | extract | ok |  |
| dc_orders | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-23 | extract | not_disclosed | searched deck and concall (concall missing from pack); p.10 order wins by client have no DC share |
| order_inflow_book | yes | Q2 FY27 | 2,059 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | extract | ok | Order inflow for the quarter; order book 3,514 on 30 Sep 2026 (p.10), up 386% YoY (p.6) |
| capacity_additions | yes | Q2 FY27 | 3x |  |  |  | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-23 | extract | ok | Expected manufacturing capacity; sixth facility in Goa inaugurated (p.5); no schedule printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27 | we expect to deliver continued growth and stronger performance in the coming quarters | coming quarters | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | ok | Qualitative only, no FY27 number |
| guidance_manufacturing_capacity | expected to triple our overall manufacturing capacity | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | ok | p.7 prints 3x expected manufacturing capacity |
| guidance_order_visibility | This provides strong revenue visibility over the next 6 to 30 months | next 6 to 30 months | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | ok | p.7 prints visibility of approximately 6-30 months |
| guidance_ebitda_or_margin_fy27 | not given |  |  | 2026-11-23 | not_disclosed | searched deck; no EBITDA or margin guidance |
| guidance_capex_fy27 | not given |  |  | 2026-11-23 | not_disclosed | searched deck; no capex guidance |
| guidance_call_guidance_any_item | not given |  |  | 2026-11-23 | not_disclosed | Concall for Q2 FY27 is missing from the pack; not read |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps', 'order_book_cover']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (book value is historic cost, not the earning base)']
- reason: Industrial solutions (the larger part of revenue and of backlog) is equipment in an order-led upcycle, so earnings are read against the 5-year average EPS with order growth; Defence & Marine is tender-won naval packages, a different type, so it gets its own line.; follows: ai_dc/electrical_infra note section 4, which uses infra/heavy_electrical section 4; adds sotp_parts because the profile's template_fit_reason calls Defence & Marine a systems-integration business above 5% of revenue; needs input: ['order_book_cover: order backlog and revenue are in the profile (deck p.6, p.9, p.35) but the metric is not computed by code; needed per part', 'sotp_parts: profit by segment is not in the deck (segment revenue and EBIT chart on deck p.9 only); VTMS/TITAN software and EV charging have no stated revenue and sit inside the two parts', 'ev_ebitda_ttm: CSV net debt (DB, 31-Mar-26) has the opposite sign to the deck, which shows net cash (deck p.12, p.46); EBITDA is the FY26 fallback, not four quarters; recompute from the deck balance sheet', 'no concall and no broker report for Q2 FY27 (deck only): no guidance on margin, capex or order conversion; fetch the concall before the manager relies on this method', 'net debt: use the deck, which shows net cash at Mar-26 (deck p.12, p.46), over the DB net debt; recompute EV from the deck balances (deck-number rule, 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 5853.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 43.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 29.57 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 81.1 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 5897.3 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 72.71 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 73.7994 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 164.14 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 2.5484 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.228 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 2.5484 (DB freeze 2026-12-04) |
| pb | 11.8763 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 5,854 cr; rank (trading universe) 764; GICS Electrical Components & Equipment; last results 2026-11-04.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 376 cr | 24 cr | 6.4 | 13 cr | 1.11 | 7.7 | 0.21 | 47 cr | 35 cr |
| 2023 | 443 cr | 31 cr | 7.1 | 17 cr | 1.33 | 8.9 | 0.32 | -2 cr | -25 cr |
| 2024 | 622 cr | 43 cr | 7.0 | 26 cr | 2.02 | 11.3 | 0.39 | -7 cr | -32 cr |
| 2025 | 767 cr | 56 cr | 7.3 | 38 cr | 3.33 | 11.7 | 0.14 | 55 cr | 34 cr |
| 2026 | 877 cr | 81 cr | 9.2 | 58 cr | 4.96 | 13.0 | 0.18 | -16 cr | -44 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 79 cr; 1y / 3y TTM NI CAGR 69.916 / 59.102; quality comment: valid data
- Net debt Rs 43 cr at 31-Mar-26 (total debt 89 - cash 45, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 30 cr at 30-Sep-26; gross debt FY21 58, FY22 37, FY23 66, FY24 97, FY25 55, FY26 89. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 11.88; P/E 73.8; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close 418.30; change 1m / 3m / 6m / 1y 4.7% / -3.3% / 65.7% / 80.0%; distance from 52-week high -14.8%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 65.19% (-3.00 pp), MF 0.17% (0.17 pp), FII 2.08% (0.96 pp), pledged n/a%
- Street: 1 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 33.7504, STG 87.7185, LTG 80.6022, value 15.3169, RS 1y 92.7101, momentum 83.4859; bottom-quintile: value [cutoff: 0.49325, got: 0.4049], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 91.5254 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1409 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.6684 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 0.1693 | >= 2.5 |
| default probability (SDP) | 0.0805 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 0.1693],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 0.1693],  mf_shareholding_smlcap [cutoff: 0.5, got: 0.1693],    fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: 102.024], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  value_score [cutoff: 0.49325, got: 0.4049], .
Liquidity: avg Rs 70.9972 cr/day; % days 91.5254; one-mil % 0.1409; max 0.6684.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/MARINE/quarterly.csv` <- https://www.screener.in/company/MARINE/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 184.0 | 34.0 | 21.0 | 12.0 | 2.0 | 16.0 | 13.0 | 0.92 |
| Dec 2024 | 194.0 | 32.0 | 11.0 | 6.0 | 4.0 | 8.0 | 5.0 | 0.38 |
| Mar 2025 | 251.0 | 6.0 | 22.0 | 9.0 | 4.0 | 18.0 | 14.0 | 0.97 |
| Jun 2025 | 167.0 | 21.0 | 17.0 | 10.0 | 5.0 | 15.0 | 12.0 | 0.84 |
| Sep 2025 | 222.0 | 21.0 | 26.0 | 12.0 | 4.0 | 22.0 | 17.0 | 1.2 |
| Dec 2025 | 210.0 | 8.0 | 20.0 | 10.0 | 4.0 | 16.0 | 12.0 | 0.85 |
| Mar 2026 | 277.0 | 11.0 | 32.0 | 11.0 | 2.0 | 22.0 | 19.0 | 1.32 |
| Jun 2026 | 259.0 | 55.0 | 28.0 | 11.0 | 4.0 | 24.0 | 18.0 | 1.23 |
| Sep 2026 | 405.0 | 82.0 | 50.0 | 12.0 | 4.0 | 43.0 | 32.0 | 2.27 |

## 3. Return since the last rebalance

- ai_dc: 21.3% (2026-09-17 -> 2026-12-03); vs benchmark 15.1 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/MARINE/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-09-07 (target Q1FY27); **QS 8.5**; no previous file; NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA**
- no concall score found for MARINE

**RSS (risks from the call): NA**
- no concall score found for MARINE

**BOS (brokers' opinion): NA**
- no broker score for MARINE in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**BRS (brokers' risks): NA**
- no broker score for MARINE in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**NPS (news positives): 9**
- 2026-09-01: Marine Electricals disclosed multiple named orders totaling INR 6.29 billion for power distribution systems, including INR 3.99 billion from Princeton Digital Group & Classic Electric and INR 2.30 billion from Digital Edge DC; ICICI Direct cited stronger pipeline/revenue visibility and the stock rose 6.4% on the day
- Scale context: June-quarter revenue was INR 2.59 billion (2026-08-14), so the INR 6.29 billion intake is well over 2x a quarter’s revenue, indicating step-change materiality rather than routine flow
- Repeat customer element (Princeton Digital Group) in data center power infrastructure adds credibility and visibility to execution and future demand

**NNS (news negatives): 8**
- 2026-07-07: Company reported a potential cybersecurity incident; assessment indicated risk of data loss is remote and no material impact on operations, suggesting a minor, contained issue
- No news within the window reports enforcement action (CBI/IT/SEBI/ED), fraud/accounting issues, or default/bankruptcy — no auto-cap triggers present
- Other coverage in the period is dominated by order wins and neutral results; no company-specific adverse developments with operational or financial hit were reported
- 2026-06-12: Stake sale of 70% in MEL Shipyard was framed as a strategic move; no negative operational consequence was cited in the report

## 6. Broker reports (S3 `aiBrokerReport_output/MARINE/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/MARINE/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-02 [Order Wins; +0.85/-0.05]: Marine Electricals (India) Ltd secured new orders worth 839.7 million rupees, indicating a significant inflow of business and potential revenue growth for the company.
- 2026-11-16 [New Order Awards; +0.9/-0.05]: Marine Electricals (India) Ltd has successfully secured new orders amounting to a total of 2.33 billion rupees. This indicates new business generation and potential revenue growth for the company.
- 2026-11-06 [Order Wins; +0.9/-0.05]: Marine Electricals (India) Ltd has been awarded new orders totaling 261 million Rupees. This indicates new business acquisition and potential future revenue for the company.
- 2026-11-06 [New Order Award; +0.9/-0.05]: Marine Electricals (India) Ltd. has successfully secured new orders with a total value of 261 million Rupees. This indicates new business acquisition and potential revenue generation for the company.
- 2026-11-04 [Q2 Financial Results; +0.0/-0.0]: Marine Electricals (India) Ltd announced its Q2 consolidated financial performance. The company reported a consolidated revenue from operations of INR 4,046.5 million and a consolidated net profit of INR 317.9 million for the quarter.
- 2026-10-27 [Significant Order Win for Power Distribution Systems; +0.95/-0.0]: Marine Electricals (India) Ltd has secured new orders valued at 3.62 billion rupees (approximately $38.03 million). These orders are for the supply of power distribution systems to Princeton Digital Group (India) Management and DXDC Chennai. The company anticipates fulfilling the order for Princeton over a period of 12 to 15 months, and for DXDC Chennai within 4 to 5 months. This announcement led 
- 2026-10-05 [Significant Order Wins and Stock Surge; +0.95/-0.0]: Marine Electricals (India) Ltd has secured new orders valued at 3.94 billion rupees ($40.92 million) from clients such as Web Werks (India), CtrlS Datacenters, Garden Reach Shipbuilders & Engineers, and Navayuga Engineering. These orders encompass power distribution systems, data center infrastructure, ship electrical work, and a vessel traffic management system (VTMS) for a port project. Followin
- 2026-09-28 [Significant Order Wins and Stock Performance; +1.0/-0.0]: Marine Electricals (India) Ltd has secured multiple new orders worth 2.51 billion rupees ($26.16 million) for the supply of power distribution systems. These orders were placed by Digital Edge DC, Socomec India, and STT Global Data Centres India, with delivery expected within 4 to 12 months depending on the client. Following this announcement, the company's shares rose significantly, contributing 
- 2026-09-22 [Collaboration for Indigenous AIS Base Station Development; +0.7/-0.0]: Marine Electricals (India) Ltd has signed an agreement with Maritime 3 Group to develop an indigenous Automatic Identification System (AIS) Base Station. This partnership signifies a strategic move towards enhancing local technological capabilities in maritime communication and surveillance.
- 2026-09-21 [Manufacturing Capacity Expansion & New Plant Launch; +0.9/-0.0]: Marine Electricals (India) Ltd has expanded its manufacturing and operational capacity by launching a new plant in Goa. This new facility is strategically focused on producing Power Transfer Units (PTUs) for data centers and shore conversion systems for ports. The company anticipates that this plant will achieve an annual production capacity of 800 PTUs by March 2027.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B:  as printed (Q2 FY27, not_disclosed)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 2,059 Rs cr (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 13.0% % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B: 3x x (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

