# ENRIN: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Siemens Energy India Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ENRIN/`.

- **infra** (SCTR_0005): held, start weight 3.00%; sub-sector **heavy_electrical** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ENRIN.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ENRIN
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ENRIN/screener/Q2FY27/ppt_Dec_2026.txt", kind: deck, period: "Q4 FY26 / FY26 (content; pack label says Q2FY27)", doc_date: 2026-11-27}
  - {path: "cycles/2026Q4/stocks/ENRIN/screener/Q2FY27/transcript_Dec_2026.txt", kind: concall_transcript, period: "Q4 FY26 / FY26 call (call held 2026-11-27)", doc_date: 2026-12-02}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Transformers, switchgear, STATCOM, HVDC and turbines are equipment, but Solutions (project execution) is 41.7% of revenue and Services 22.4%; the project and service parts are not pure equipment sales."
template_fit_source: "deck p.21 (business mix FY26); transcript p.6"
segments:
  - {name: "Power Transmission (PT)", what_it_does: "transformers, switchgear, AIS/GIS substations, STATCOM, HVDC VSC, grid stabilisation", share: "58.7% of FY26 revenue", base: "FY26 revenue Rs 60.1 bn (not stated whether consolidated)", source: "deck p.21, p.22"}
  - {name: "Power Generation (PG)", what_it_does: "steam turbines, generation service and upgrades, compressor electrification for oil and gas", share: "41.3% of FY26 revenue", base: "FY26 revenue Rs 42.3 bn", source: "deck p.21, p.22; transcript p.4"}
  - {name: "Products", what_it_does: "equipment sales (business mix line)", share: "35.9% of FY26 revenue (31.7% FY25)", base: "FY26 revenue", source: "deck p.21; transcript p.6"}
  - {name: "Solutions", what_it_does: "project-based solutions; deck says disciplined project execution drives margin", share: "41.7% of FY26 revenue (42.4% FY25)", base: "FY26 revenue", source: "deck p.21; transcript p.6, p.9"}
  - {name: "Services", what_it_does: "service on installed fleet in India (Generation and Transmission); management says service is mainly domestic", share: "22.4% of FY26 revenue (25.9% FY25)", base: "FY26 revenue", source: "deck p.21; transcript p.6, p.9"}
  - {name: "ER&D (engineering, R&D, back-office for Siemens Energy global)", what_it_does: "local-for-global engineering and R&D footprint in India; described as trending well, parent dependent", share: "not_in_this_document", base: "n/a", source: "transcript p.9"}
  - {name: "Digital Grid (Noedra)", what_it_does: "digital offerings for the grid, named as a development area", share: "not_in_this_document", base: "n/a", source: "deck p.24"}
  - {name: "HVDC VSC 800 kV", what_it_does: "VSC HVDC technology; management says the first 800 kV VSC project is planned for next year and it does not bid LCC HVDC", share: "not_in_this_document", base: "n/a", source: "transcript p.7, p.9"}
  - {name: "Exports (geography, not a separate business)", what_it_does: "transformers and reactors, AIS, services and engineering exported, mainly US data centres, Europe and UK renewables, Africa; sales territory South Asia plus export decisions made by Siemens Energy global", share: "30.0% of FY26 revenue (23.0% FY25)", base: "FY26 revenue", source: "deck p.21; transcript p.6, p.8"}
company_leads_with:
  - {fact: "FY26 revenue Rs 102.4 bn, +30.9% YoY; profit from operations Rs 22.2 bn, reported margin 21.7%", period: "FY26", base: "not stated in document", source: "deck p.20, p.31"}
  - {fact: "Order backlog Rs 203.6 bn, +25.6% YoY (date of the figure disputed); FY26 order inflow Rs 145.8 bn, +11.2%", period: "FY26", base: "not stated in document", source: "deck p.20, p.31; transcript p.5"}
  - {fact: "Power Transmission now 58.7% of revenue (53.5% FY25); PT revenue +43.4% to Rs 60.1 bn; PT backlog +37.3% to Rs 146.1 bn", period: "FY26", base: "not stated in document", source: "deck p.21, p.22; transcript p.6"}
  - {fact: "Exports 30.0% of revenue (23.0% FY25), management puts it at around Rs 32 bn", period: "FY26", base: "not stated in document", source: "deck p.21; transcript p.6"}
  - {fact: "STATCOM: company says the FY26 STATCOM market fell about 56% in volume; it kept 50% share and won 3 of 6 projects; first state-implemented STATCOM win", period: "FY26", base: "market, not company", source: "transcript p.4; transcript p.8"}
  - {fact: "Two large 765 kV AIS substation projects won in Q4 FY26", period: "Q4 FY26", base: "not stated in document", source: "deck p.12; transcript p.4"}
  - {fact: "Capacity: Kalwa (transformers) and Chhatrapati Sambhajinagar (switchgear) expansions to double capacity, operations start next year; new Ujjain transformer factory land bought, ready around 2031", period: "FY27 onward", base: "n/a", source: "deck p.14; transcript p.4, p.11"}
  - {fact: "Q4 FY26 revenue Rs 34.5 bn, +30.4% YoY; Q4 order inflow Rs 45.1 bn, +92.1% YoY", period: "Q4 FY26", base: "not stated in document", source: "deck p.31"}
kpis:
  - {id: order_backlog, name_in_document: "Order backlog", unit: "Rs bn", disclosed: yes, where: "deck p.9, p.20, p.31; transcript p.5", kind: own, latest: {value: 203.6, period: "FY26 (deck p.20); deck p.9 footnote says as on 30 Sep 2026", base: "not stated in document", source: "deck p.20, p.31"}}
  - {id: order_inflow, name_in_document: "Order entry / Order inflow", unit: "Rs bn", disclosed: yes, where: "deck p.9, p.20, p.31; transcript p.5", kind: own, latest: {value: 145.8, period: "FY26", base: "not stated in document", source: "deck p.31"}}
  - {id: revenue, name_in_document: "Revenue", unit: "Rs bn", disclosed: yes, where: "deck p.20, p.31", kind: own, latest: {value: 102.4, period: "FY26", base: "not stated in document", source: "deck p.31"}}
  - {id: profit_from_operations_margin, name_in_document: "Profit from Operations (% of revenue), reported", unit: "%", disclosed: yes, where: "deck p.20, p.31; transcript p.5", kind: own, latest: {value: 21.7, period: "FY26", base: "not stated in document", source: "deck p.20"}}
  - {id: profit_from_operations_margin_underlying, name_in_document: "Profit from Operations margin excl. FX/commodity gains and one-time items", unit: "%", disclosed: yes, where: "deck p.20; transcript p.5", kind: own, latest: {value: 20.2, period: "FY26", base: "not stated in document", source: "deck p.20"}}
  - {id: profit_from_operations, name_in_document: "Profit from Operations", unit: "Rs bn", disclosed: yes, where: "deck p.20, p.31", kind: own, latest: {value: 22.2, period: "FY26", base: "not stated in document", source: "deck p.31"}}
  - {id: pat, name_in_document: "Profit After Tax", unit: "Rs bn", disclosed: yes, where: "deck p.19, p.31; transcript p.6", kind: own, latest: {value: 17.8, period: "FY26", base: "not stated in document", source: "deck p.31"}}
  - {id: export_share, name_in_document: "Export share of revenue (Geographic Mix)", unit: "%", disclosed: yes, where: "deck p.21; transcript p.6", kind: own, latest: {value: 30.0, period: "FY26", base: "not stated in document", source: "deck p.21"}}
  - {id: pt_revenue_share, name_in_document: "Segment mix: Power Transmission share of revenue", unit: "%", disclosed: yes, where: "deck p.21; transcript p.6", kind: own, latest: {value: 58.7, period: "FY26", base: "not stated in document", source: "deck p.21"}}
  - {id: pt_reported_margin, name_in_document: "PT Profit from Operations (%), reported", unit: "%", disclosed: yes, where: "deck p.22; transcript p.6", kind: own, latest: {value: 21.4, period: "FY26", base: "not stated in document", source: "deck p.22"}}
  - {id: pg_reported_margin, name_in_document: "PG Profit from Operations (%), reported", unit: "%", disclosed: yes, where: "deck p.22; transcript p.6", kind: own, latest: {value: 22.0, period: "FY26", base: "not stated in document", source: "deck p.22"}}
  - {id: order_inflow_pg, name_in_document: "PG order inflow", unit: "Rs bn", disclosed: yes, where: "deck p.22; transcript p.6", kind: own, latest: {value: 45.5, period: "FY26", base: "not stated in document", source: "deck p.22"}}
  - {id: employees, name_in_document: "Employees", unit: "count", disclosed: yes, where: "deck p.9 (footnote 2: as on 30 Sep 2026); transcript p.4 says more than 5,000", kind: own, latest: {value: 5091, period: "as on 30 Sep 2026", base: "n/a", source: "deck p.9"}}
  - {id: capex_committed, name_in_document: "Capex (investment committed for expansions)", unit: "Rs bn", disclosed: yes, where: "deck p.9, p.14; transcript p.4", kind: own, latest: {value: 28.0, period: "committed, not dated", base: "n/a", source: "deck p.14 (d) 7.4 + 20.6 = 28.0; deck p.9 shows ~30"}}
guidance:
  - {item: "Revenue, margin or profit", status: none_stated_by_company, value: null, source: "transcript p.9 (we do not give any forward-looking statements)"}
  - {item: "Export growth", status: none_stated_by_company, value: null, source: "transcript p.8 (we do not disclose forward any growth in the exports)"}
  - {item: "Capacity", status: given, value: "Kalwa and Chhatrapati Sambhajinagar capacity doubled, operations start next year; Ujjain transformer factory ready around 2031", source: "transcript p.4, p.11; deck p.14"}
  - {item: "Service hiring", status: none_stated_by_company, value: null, source: "transcript p.9 (no details of hiring numbers)"}
  - {item: "Order flow / STATCOM and SynCon tenders", status: not_in_this_document, value: null, source: "transcript p.8: management expects STATCOM market to rise again; no figure given; deck silent"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm, order_book_cover]
  cross_check: [pe_ltm]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Transmission and generation equipment maker on a large order backlog; only three years of EPS exist after listing, so EV/EBITDA read with order cover leads and P/E LTM is the interim cross-check."
  follows: "differs from infra/heavy_electrical note section 4: pe_on_5y_avg_eps and ltm_vs_5y_avg_eps are not_found for ENRIN (only FY24-FY26 EPS in DB freeze); P/E on average EPS to take over once five years exist or are rebuilt"
  needs_input: ["pe_on_5y_avg_eps: not_found (only 3 FY EPS in DB freeze; year ends September)", "ltm_vs_5y_avg_eps: not_found for the same reason", "order_book_cover: backlog in valuation_inputs (deck p.22), metric not computed by code", "ev_ebitda_ttm: TTM window is Dec-25 to Sep-26 and net debt is at 30-Sep-26; confirm against the September fiscal year", "Solutions (41.7% of revenue) is project work: margin split not in the pack (deck p.21)"]
valuation_inputs:
  - {fact: "FY26 revenue Rs 102.4 bn; PT Rs 60.1 bn; PG Rs 42.3 bn (d) 60.1 + 42.3 = 102.4", base: "not stated in document", source: "deck p.22, p.31"}
  - {fact: "FY26 profit after tax Rs 17.8 bn (FY25 Rs 11.0 bn)", base: "not stated in document", source: "deck p.31"}
  - {fact: "FY26 segment profit from operations: PT 21.4% x 60.1 = 12.9 (d); PG 22.0% x 42.3 = 9.3 (d); sum 22.2 matches deck total", base: "not stated in document", source: "deck p.22, p.31"}
  - {fact: "Order backlog Rs 203.6 bn: PT Rs 146.1 bn, PG Rs 57.5 bn (d) 146.1 + 57.5 = 203.6", base: "not stated in document", source: "deck p.22"}
  - {fact: "Capex committed: Rs 7.4 bn ongoing expansions and Rs 20.6 bn new investment (Ujjain); deck p.9 says ~Rs 30 bn", share_count: "n/a", source: "deck p.9, p.14; transcript p.4"}
  - {fact: "Share count, market cap and net debt or cash: NOT in this pack", source: "pack has no balance sheet or share data"}
break_signals:
  - {signal: "Order inflow growth slowed to +11.2% in FY26 while revenue grew +30.9%; backlog cover about 2 years of revenue (management says)", source: "deck p.31; transcript p.3-4"}
  - {signal: "PG order inflow flat to down: Rs 46.8 bn FY25 to Rs 45.5 bn FY26", source: "deck p.22"}
  - {signal: "STATCOM market volume down about 56% in FY26; company expects it to recover, no figure given", source: "transcript p.4, p.8"}
  - {signal: "Reported margin 21.7% includes FX and commodity gains and one-time items; underlying 20.2% (gap 1.5 pts)", source: "deck p.20; transcript p.5"}
  - {signal: "Exports share up 7 pts to 30%; company says US data-centre exposure is not relevant in the overall numbers, no figure given", source: "deck p.21; transcript p.11"}
  - {signal: "Analyst question on transformer pricing plateau and a possible overcapacity by FY31-32; management answered with demand visibility to 2036, no pricing figure", source: "transcript p.10-11"}
web_facts: []
flags: []
```

## B. KPI values for ENRIN (`cycles/2026Q4/data/kpi/kpi_values.csv`, 39 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 3453 | 2646 (Q2 FY26) | 2486 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 822 | 479 (Q2 FY26) | 586 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 24 | 18 (Q2 FY26) | 24 (Q1 FY27) |  | % | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 101 | 37 (Q2 FY26) | 57 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 8 | 6 (Q2 FY26) | 9 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 41 | 31 (Q2 FY26) | 40 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 874 | 478 (Q2 FY26) | 593 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 652 | 360 (Q2 FY26) | 441 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 18.32 | 10.1 (Q2 FY26) | 12.38 (Q1 FY27) |  | Rs | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 51.48 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-09-30 | 276 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 4734.9 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 1780.9 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 74.9999 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_backlog |  | FY26 | 203.6 | 162.1 (FY25; p.20) |  | 162.1 (30-Sep-2025; p.20) | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | extract | ok | p.9 footnote dates the same figure as on 30 Sep 2026; pq empty: full-year line, no prior-quarter column printed; FY25 column printed in Rs b |
| order_inflow | yes | FY26 | 145.8 | 131.1 (FY25; p.20) |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | extract | ok | SHARED; FY25 131.1; pq empty: full-year line, no prior-quarter column printed |
| revenue |  | FY26 | 102.4 | 78.3 (FY25; p.20) |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | extract | ok | pq empty: full-year line, no prior-quarter column printed |
| profit_from_operations_margin |  | FY26 | 21.7% | 18.0% (FY25; p.31) |  |  | % | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.31 | 2026-11-27 | extract | ok | reported; FY25 18.0%; pq empty: full-year line, no prior-quarter column printed |
| profit_from_operations_margin_underlying |  | FY26 | 20.2% | 16.7% (FY25; p.20) |  |  | % | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | extract | ok | excl. FX, commodity gains and one-time items; pq empty: full-year line; py is the Excl. FX/Commodity and one-time items column |
| profit_from_operations |  | FY26 | 22.2 | 14.1 (FY25; p.20) |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | extract | ok | pq empty: full-year line, no prior-quarter column printed |
| pat |  | FY26 | 17.8 | 11.0 (FY25; p.31) |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.31 | 2026-11-27 | extract | ok | form hint says p.19 (section divider); figure on p.31; pq empty: full-year line, no prior-quarter column printed |
| export_share |  | FY26 | 30.0% | 23.0% (FY25; p.21) |  | 23.0% (30-Sep-2025; p.21) | % | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.21 | 2026-11-27 | extract | ok | geographic mix, export share; pq empty: full-year line; FY25 export share read from the chart pair order (77.0 and 70.0 domestic, 23.0 and 3 |
| pt_revenue_share |  | FY26 | 58.7% | 53.5% (FY25; p.21) |  |  | % | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.21 | 2026-11-27 | extract | ok | segment mix, PT share; pq empty: full-year line; FY25 PT share read from Segment Mix pair (53.5 FY25, 58.7 FY26) |
| pt_reported_margin |  | FY26 | 21.4% | 19.2% (FY25; p.22) |  |  | % | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.22 | 2026-11-27 | extract | ok | pq empty: full-year line; py is the Reported series |
| pg_reported_margin |  | FY26 | 22.0% | 16.7% (FY25; p.22) |  |  | % | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.22 | 2026-11-27 | extract | ok | pq empty: full-year line; py is the Reported series |
| order_inflow_pg |  | FY26 | 45.5 | 46.8 (FY25; p.22) |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.22 | 2026-11-27 | extract | ok | PG order inflow FY25 46.8; pq empty: full-year line, no prior-quarter column printed |
| employees |  | as on 30 Sep 2026 | 5091 | not disclosed |  | not disclosed | count | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-11-27 | extract | ok | figure on p.10 (form hint says p.9); concall says more than 5,000; pq empty: year-end count; deck gives only +12 percent YoY on page 10, no  |
| capex_committed |  | committed, not dated | ~30 | not disclosed |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-11-27 | extract | ok | footnote 3: investment committed for expansions and factory modernisation; pq empty: committed capex not dated; no year-ago figure printed |
| order_book | yes | Q2 FY27 | 203.6 | 162.1 (FY25; p.20) | not disclosed | 162.1 (30-Sep-2025; p.20) | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-11-27 | extract | ok | SHARED; copied from K01 (same item); p.9 footnote dates it 30 Sep 2026; py is the FY25 year-end backlog; no Apr-Jun 2026 backlog printed in  |
| revenue_growth | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-27 | extract | not_disclosed | searched deck and concall; both report FY26 only |
| ebitda_margin | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-27 | extract | not_disclosed | searched deck and concall; both report FY26 only |
| capacity_expansion | yes | Q2 FY27 | 20.6 | not disclosed | not disclosed |  | Rs bn | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-11-27 | extract | ok | Ujjain new transformer factory investment; Kalwa and CSN ongoing expansions Rs 7.4 bn; new investment of Rs 20.6 bn announced; no year-ago o |
| working_capital_days | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-27 | extract | not_disclosed | searched deck and concall |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_margin_or_profit | not given |  |  | 2026-11-27 | not_disclosed | company says it does not give forward-looking statements (transcript p.9) |
| guidance_export_growth | not given |  |  | 2026-11-27 | not_disclosed | company does not disclose forward export growth (transcript p.8) |
| guidance_capacity | Capacity 2x | next year; Ujjain around 2031 | screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-11-27 | ok | Kalwa and CSN double capacity, start next year (transcript p.4); Ujjain ready around 2031 (transcript p.10) |
| guidance_service_hiring | not given |  |  | 2026-11-27 | not_disclosed | no hiring numbers given (transcript p.9) |
| guidance_order_flow_statcom_and_syncon_tenders | we expect more STATCOMs to be regularly coming up |  | screener/Q2FY27/transcript_Dec_2026.txt: p.8 | 2026-11-27 | ok | no figure given; deck silent |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['ev_ebitda_ttm', 'order_book_cover']; cross-check: ['pe_ltm']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (equipment maker; book value is not the earning base)']
- reason: Transmission and generation equipment maker on a large order backlog; only three years of EPS exist after listing, so EV/EBITDA read with order cover leads and P/E LTM is the interim cross-check.; follows: differs from infra/heavy_electrical note section 4: pe_on_5y_avg_eps and ltm_vs_5y_avg_eps are not_found for ENRIN (only FY24-FY26 EPS in DB freeze); P/E on average EPS to take over once five years exist or are rebuilt; needs input: ['pe_on_5y_avg_eps: not_found (only 3 FY EPS in DB freeze; year ends September)', 'ltm_vs_5y_avg_eps: not_found for the same reason', 'order_book_cover: backlog in valuation_inputs (deck p.22), metric not computed by code', 'ev_ebitda_ttm: TTM window is Dec-25 to Sep-26 and net debt is at 30-Sep-26; confirm against the September fiscal year', 'Solutions (41.7% of revenue) is project work: margin split not in the pack (deck p.21)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 118662.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -4458.9 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-09-30 | debt and cash both at 2026-09-30; negative = net cash; latest cash 4734.9 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 2367.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/ENRIN/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 114204.0 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-09-30; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 48.25 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-09-30; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 66.6309 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps |  | x | not_found |  | stock_master.csv eps_fy22_26 |  | fewer than 5 FY EPS in the DB freeze: [null, null, 16.86, 31.05, 51.1] |
| ltm_vs_5y_avg_eps |  | x | not_found |  | stock_master.csv eps_fy22_26 |  | fewer than 5 FY EPS in the DB freeze: [null, null, 16.86, 31.05, 51.1] |
| pb | 19.8672 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.12 | % | ok | screener | stocks/ENRIN/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 118,663 cr; rank (trading universe) 95; GICS Heavy Electrical Equipment; last results 2026-11-25.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 |  |  |  |  |  |  |  |  |  |
| 2023 |  |  |  |  |  |  |  |  |  |
| 2024 | 4,760 cr | 829 cr | 17.4 | 600 cr | 16.86 |  | 0.04 | 147 cr | 19 cr |
| 2025 | 7,827 cr | 1,434 cr | 18.3 | 1,100 cr | 31.05 | 29.0 | 0.03 | 3,670 cr | 3,454 cr |
| 2026 | 10,243 cr | 2,166 cr | 21.2 | 1,781 cr | 51.10 | 34.4 | 0.05 | 1,420 cr | 1,150 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,781 cr; 1y / 3y TTM NI CAGR 61.885 / ; quality comment: valid data
- Net cash Rs 4,459 cr at 30-Sep-26 (total debt 276 - cash 4,735, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 4,735 cr at 30-Sep-26; gross debt FY24 124, FY25 148, FY26 276. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 19.87; P/E 66.6; fwd P/E 1y / 2y 55.0 / 45.1
- Estimates: FY1 revenue growth 22.637; FY1 / FY2 EPS growth 17.695 / 43.549
- Price: close 3,332.10; change 1m / 3m / 6m / 1y 18.9% / 5.0% / -9.6% / 5.5%; distance from 52-week high -16.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 3.56% (-0.21 pp), FII 7.60% (-0.12 pp), pledged n/a%
- Street: 16 recommendations, buy ratio 0.8125 (3m ago 0.5625)
- Quant percentiles: quality 98.3847, STG 91.0543, LTG 95.0966, value 9.6774, RS 1y 54.8438, momentum 45.9941; bottom-quintile: value [cutoff: 0.49325, got: 0.3466], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0602 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.1855 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.5616 | >= 2.5 |
| default probability (SDP) | 0.0293 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan],   value_score [cutoff: 0.49325, got: 0.3466], .
Liquidity: avg Rs 166.2012 cr/day; % days 100; one-mil % 0.0602; max 0.1855.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ENRIN/quarterly.csv` <- https://www.screener.in/company/ENRIN/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Dec 2024 | 1517.0 |  | 335.0 | 22.0 | 2.0 | 312.0 | 232.0 |  |
| Mar 2025 | 1880.0 |  | 358.0 | 19.0 | 14.0 | 345.0 | 246.0 |  |
| Jun 2025 | 1785.0 | 20.0 | 340.0 | 19.0 | 52.0 | 352.0 | 263.0 | 7.38 |
| Sep 2025 | 2646.0 |  | 479.0 | 18.0 | 37.0 | 478.0 | 360.0 | 10.1 |
| Dec 2025 | 1911.0 | 26.0 | 461.0 | 24.0 | -3.0 | 418.0 | 313.0 | 8.79 |
| Mar 2026 | 2394.0 | 27.0 | 498.0 | 21.0 | 46.0 | 502.0 | 375.0 | 10.52 |
| Jun 2026 | 2486.0 | 39.0 | 586.0 | 24.0 | 57.0 | 593.0 | 441.0 | 12.38 |
| Sep 2026 | 3453.0 | 30.0 | 822.0 | 24.0 | 101.0 | 874.0 | 652.0 | 18.32 |

## 3. Return since the last rebalance

- infra: 13.1% (2026-09-16 -> 2026-12-03); vs benchmark 6.4 pp; contribution 0.39 pp; sub-sector -4.7 pp; stock-specific 11.1 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ENRIN/Q2FY27/`)

Not in S3. Transcript from screener.in (Dec 2026): `stocks/ENRIN/screener/Q2FY27/transcript_Dec_2026.txt` (read it in full; quarter check: CHECK: 1 mention(s) of Q2FY27). Oct-Sep financial year: its Q4 FY26 (Jul-Sep 2026, call Dec 2026) = our Q2FY27. Checked by hand 2026-12-09.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS NA** (previous 7.5 at 2026-09-07); NA: mgs, rss, bos, brs, nps, nns; caps: No data available in any source (concall, broker, news) — all six dimensions NA; composite score cannot be computed.; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for ENRIN

**RSS (risks from the call): NA** (previous NA)
- no concall score found for ENRIN

**BOS (brokers' opinion): NA** (previous 7)
- no broker score for ENRIN in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 8)
- no broker score for ENRIN in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/ENRIN/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Accumulate TP 3434

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ENRIN/screener/Q2FY27/ppt_Dec_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 145.8 Rs bn (FY26, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 203.6 Rs bn (Q2 FY27, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B:  as printed (Q2 FY27, not_disclosed)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B:  as printed (Q2 FY27, not_disclosed)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: 20.6 Rs bn (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:  as printed (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

