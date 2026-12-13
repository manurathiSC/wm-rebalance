# POWERINDIA: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Hitachi Energy India Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POWERINDIA/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **electrical_infra** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/POWERINDIA.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: POWERINDIA
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (analyst presentation, cover letter dated 12-Nov-2026)", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/POWERINDIA/concall/Q2FY27/OverallSummary_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-18}
  - {path: "cycles/2026Q4/stocks/POWERINDIA/concall/Q2FY27/Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-18}
  - {path: "cycles/2026Q4/stocks/POWERINDIA/concall/Q2FY27/Neg_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-18}
  - {path: "cycles/2026Q4/stocks/POWERINDIA/concall/Q2FY27/Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-18}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Transformers, switchgear, GIS, HVDC and STATCOM equipment, automation and services fit equipment_upcycle, with order intake well ahead of revenue. Project-type orders (EPC-style HVDC and substation packages, e.g. Khavda South-Olpad HVDC with cooling system and GIS bays) are a second type. The deck p.11 order-mix charts have values in the text layer (domestic orders only, HVDC excluded; each set sums to 100; Q2 FY26 first, then Q2 FY27): a 4-way set (labels DEU, EPC, OEM, Dis) 87/5/6/2 then 62/19/16/3; two 3-way sets, 74/19/7 then 60/34/7 and 96/2/2 then 38/34/28, which belong to the labels Product / Project / Service and Utilities / Industries / Transport & Infra in an order the text layer does not settle (mapping uncertain). The Transmission / Industries / Data centre / Railway / Renewables growth chart has no values."
template_fit_source: "deck p.7, p.11, p.12 (order-mix values: deck p.11, sum test); concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"
segments:
  - {name: "Transmission (grid systems, substations, grid automation, HVDC, STATCOM)", what_it_does: "High-voltage equipment and systems for grid transmission; the deck excludes HVDC order components from its Transmission split", share: "not_in_this_document (order-mix chart not readable in the text layer)", base: "n/a", source: "deck p.11; deck p.7"}
  - {name: "HVDC (within Transmission)", what_it_does: "HVDC projects; 800 kV VSC technology approved; 1150 kV transformer designed, built and tested (concall); Khavda South-Olpad HVDC order (cooling system, 22 x 420 kV GIS bays)", share: "not_in_this_document (Q2 HVDC order value not given)", base: "n/a", source: "deck p.7; concall: Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {name: "Grid automation (within Transmission)", what_it_does: "Substation control and protection systems, e.g. digital substation control for an HVDC project and a generation plant", share: "not_in_this_document", base: "n/a", source: "deck p.7"}
  - {name: "Industries", what_it_does: "Products and services for industrial customers (sector split: Utilities, Industries, Transport and Infra)", share: "not_in_this_document for the segment chart (no values); sector-split percentages are in template_fit_reason (deck p.11, mapping uncertain)", base: "domestic orders only", source: "deck p.11"}
  - {name: "Data centre", what_it_does: "Grid-to-rack data-centre solutions: transformers, GIS, automation, substations, network studies; orders from hyperscalers in Q2 FY27", share: "not_in_this_document; no US data-centre orders in backlog (concall)", base: "n/a", source: "deck p.7; deck p.11; concall: Neg_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {name: "Railway and metro (mobility)", what_it_does: "Power and automation for rail and metro; 'Mobility' is a stated FY27 priority", share: "not_in_this_document (order-mix chart not readable in the text layer)", base: "n/a", source: "deck p.11; concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {name: "Renewables (wind and solar grid connection)", what_it_does: "Grid connection and equipment for wind and solar plants; Indian RE capacity at 299.25 GW in H1 FY27", share: "not_in_this_document (order-mix chart not readable in the text layer)", base: "n/a", source: "deck p.11; deck p.6"}
  - {name: "Services (digital services, SLA, augmentation, preventive maintenance; within installed-base business)", what_it_does: "Service on the installed base; digitally enabled SLA; augmentation and extension; service orders +77.1% YoY", share: "not_in_this_document (service share of orders not readable)", base: "n/a", source: "deck p.12; concall: Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {name: "Exports", what_it_does: "Export orders from Asia, Africa, Middle East, Europe and USA, including a TenneT order; export orders +41% YoY", share: "not_in_this_document", base: "n/a", source: "deck p.12; concall: Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
company_leads_with:
  - {fact: "Q2 FY27 orders Rs 4,120.8 cr, +85.9% YoY, -19.1% QoQ; H1 FY27 orders Rs 9,217.3 cr, -32.0% YoY with HVDC (H1 ex-HVDC +53.1% YoY, per concall)", period: "Q2 FY27; H1 FY27", base: "company order intake", source: "deck p.13; concall: Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {fact: "Service orders +77.1% YoY and export orders +41% YoY in Q2 FY27 (management figures, concall only; the deck chart values are not readable in the text layer)", period: "Q2 FY27", base: "company", source: "concall: Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {fact: "Operational EBITDA Rs 494.4 cr, +69.5% YoY and +23.6% QoQ; margin 16.5% vs 15.9% a year ago (company's own measure, see footnote)", period: "Q2 FY27", base: "basis not stated in deck", source: "deck p.13"}
  - {fact: "Revenue from operations Rs 2,996.5 cr, +63.5% YoY and +20.2% QoQ; H1 FY27 Rs 5,490.2 cr, +65.8% YoY", period: "Q2 FY27; H1 FY27", base: "basis not stated in deck", source: "deck p.13"}
  - {fact: "Reported PBT Rs 430.4 cr, +22.0% YoY, includes a notional forex loss of Rs 88.1 cr (about 20% of PBT) that the company excludes from Operational EBITDA; PAT margin 10.6% vs 14.4% a year ago", period: "Q2 FY27", base: "basis not stated in deck", source: "deck p.13 (footnote and table); deck p.14"}
  - {fact: "Order backlog (OBL) Rs 33,335.4 cr at 30-Sep-26, +13.3% YoY; +3.5% QoQ (d) implied Q1 backlog 33,335.4 - 4,120.8 + 2,996.5 = 32,211.1", period: "30-Sep-26", base: "company", source: "deck p.7"}
  - {fact: "HVDC pipeline: four to five HVDC projects over the next 12-24 months, one already approved, more approvals expected in the next 3-6 months", period: "next 12-24 months", base: "company outlook", source: "concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {fact: "H1 FY27 cash flow softer because HVDC contract assets are not yet invoiced; management expects a reversal as billing progresses (no figure in the pack)", period: "H1 FY27", base: "company", source: "concall: OverallSummary_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.txt"}
kpis:
  - {id: orders_q, name_in_document: "Orders (with HVDC), Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.7; deck p.13", kind: own, latest: {value: 4120.8, period: "Q2 FY27", base: "basis not stated", source: "deck p.13"}}
  - {id: orders_h1, name_in_document: "Orders (with HVDC), H1, Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.7; deck p.13", kind: own, latest: {value: 9217.3, period: "H1 FY27", base: "basis not stated", source: "deck p.13"}}
  - {id: obl, name_in_document: "OBL (order backlog), Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 33335.4, period: "30-Sep-26", base: "basis not stated", source: "deck p.7"}}
  - {id: revenue_q, name_in_document: "Revenue from operations, Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.7; deck p.13; deck p.14", kind: own, latest: {value: 2996.5, period: "Q2 FY27", base: "basis not stated", source: "deck p.13"}}
  - {id: op_ebitda_q, name_in_document: "Op EBITDA, Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.7; deck p.13", kind: own, latest: {value: 494.4, period: "Q2 FY27", base: "basis not stated", source: "deck p.13"}}
  - {id: op_ebitda_margin, name_in_document: "Op EBITDA margin (%)", unit: "%", disclosed: yes, where: "deck p.7; deck p.13", kind: own, latest: {value: 16.5, period: "Q2 FY27", base: "% of revenue from operations (deck p.13 footnote)", source: "deck p.13"}}
  - {id: pat_q, name_in_document: "PAT, Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.13; deck p.14", kind: own, latest: {value: 318.5, period: "Q2 FY27", base: "basis not stated; PAT margin 10.6% (d) 318.5 / 2,996.5", source: "deck p.14"}}
  - {id: material_cost_pct, name_in_document: "Material costs, % of revenue", unit: "%", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 61.7, period: "Q2 FY27", base: "basis not stated", source: "deck p.14"}}
  - {id: notional_forex_loss, name_in_document: "Notional forex loss (unrealised), Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.13 footnote", kind: own, latest: {value: 88.1, period: "30-Sep-26 quarter", base: "basis not stated", source: "deck p.13"}}
  - {id: exchange_commodity_loss, name_in_document: "Exchange and commodity loss, Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 56.1, period: "Q2 FY27", base: "basis not stated", source: "deck p.14"}}
  - {id: trifr_ytd, name_in_document: "TRIFR, YTD (target 0.09)", unit: "rate", disclosed: yes, where: "deck p.4", kind: own, latest: {value: 0.10, period: "FY27 YTD", base: "company safety", source: "deck p.4"}}
guidance:
  - {item: "Revenue growth FY27 (perimeter: not stated)", status: not_in_this_document, value: null, source: "deck; concall summaries give qualitative direction only (volume leverage from revenue growth, concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json)"}
  - {item: "HVDC projects (perimeter: company)", status: given, value: "four to five HVDC projects in 12-24 months; one approved; more approvals in 3-6 months", source: "concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {item: "Capex completion (perimeter: company, India plants)", status: given, value: "majority of capex complete by 2028 (deck); concall says most projects by 'the end of next year' (year basis not stated); new large power transformer facility 2028", source: "deck p.9; concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {item: "2030 sustainability targets (perimeter: company)", status: given, value: "most to be achieved by the end of FY27", source: "concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {item: "TRIFR (perimeter: company, safety)", status: given, value: "target 0.09; YTD 0.10", source: "deck p.4"}
  - {item: "Order intake target (perimeter: company)", status: not_in_this_document, value: null, source: "deck (whole); concall summaries give no numeric order target"}
  - {item: "Visibility horizon (perimeter: company, grid investment)", status: given, value: "visibility to 2035 on CEA guidelines (qualitative)", source: "concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps, book_to_bill]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (book value is historic cost, not the earning base)"]
  reason: "Transformer, switchgear, HVDC and automation maker with orders running ahead of revenue: earnings are read against the 5-year average EPS together with order growth and backlog conversion."
  follows: "infra/heavy_electrical note section 4; differs: HVDC is valued as its own part (manager, 2026-12-13), because HVDC is project-type work inside an equipment business"
  sotp_parts:
    - {part: "HVDC projects (project-type orders, inside Transmission)", method: "order_book_cover on the HVDC order book, with ev_ebitda_ttm on HVDC project earnings once a split exists", input: "not_in_profile: no HVDC revenue, profit or backlog split (concall: no backlog by segment); pipeline of four to five projects in 12-24 months (concall: Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json)"}
    - {part: "Rest of the business: transformers, switchgear, GIS, grid automation, services", method: "pe_on_5y_avg_eps with book_to_bill", input: "company total less the HVDC part; company H1 FY27 revenue Rs 5,490.2 cr and Op EBITDA Rs 894.3 cr (deck p.13); HVDC share not disclosed"}
  needs_input:
    - "book_to_bill: orders and revenue are in the profile (deck p.13) but the metric is not computed by code"
    - "ev_ebitda_ttm: CSV EBITDA is the FY26 fallback (no four consecutive quarters) and net cash is dated 31-Mar-26; the company's Operational EBITDA excludes forex and commodity timing items (deck p.13 footnote), so decide which EBITDA the multiple uses"
    - "HVDC part (manager, 2026-12-13: HVDC valued as its own part): HVDC order book, revenue and profit are not disclosed (concall: no backlog by segment), so the part cannot be run yet; until a split exists the rest-of-business part is the company total less HVDC"
    - "AI & DC lens (ai_dc/electrical_infra): DC share of orders is not disclosed, only named hyperscaler orders (deck p.7); no DC-implied view possible"
valuation_inputs:
  - {fact: "Q2 FY27 P&L: revenue Rs 2,996.5 cr; PBT Rs 430.4 cr; tax Rs 111.9 cr (26.0% (d)); PAT Rs 318.5 cr", period: "Q2 FY27", base: "basis not stated in deck", source: "deck p.14"}
  - {fact: "H1 FY27 P&L: revenue Rs 5,490.2 cr; Op EBITDA Rs 894.3 cr (16.3%); PBT Rs 819.9 cr; PAT Rs 612.6 cr", period: "H1 FY27", base: "basis not stated in deck", source: "deck p.13; deck p.14"}
  - {fact: "FY26 P&L: revenue Rs 8,147.7 cr; PBT before exceptional Rs 1,375.2 cr; exceptional item (labour codes) Rs 54.2 cr; PAT Rs 987.8 cr", period: "FY26 (year ended 31-Mar-26)", base: "basis not stated in deck", source: "deck p.14"}
  - {fact: "Operational EBITDA is the company's own profit measure; it excludes unrealised forex and commodity timing items (notional loss Rs 88.1 cr in Q2), amortisation, restructuring and pension items", period: "Q2 FY27", base: "company definition", source: "deck p.13 footnote"}
  - {fact: "Order backlog Rs 33,335.4 cr at 30-Sep-26", balance_sheet_date: "30-Sep-26", base: "basis not stated", source: "deck p.7"}
  - {fact: "Capex programme across transformers, HV products and automation; new greenfield large power transformer plant at Karjan targeted 2028; amount not in pack", period: "to 2028", base: "company", source: "deck p.9; concall: Pos_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
break_signals:
  - {signal: "Orders with HVDC fell 19.1% QoQ, from Rs 5,096.5 cr in Q1 to Rs 4,120.8 cr in Q2; H1 orders down 32.0% YoY with HVDC (base effect of large HVDC orders in H1 FY26)", source: "deck p.13"}
  - {signal: "Material costs 61.7% of revenue in Q2 FY27 vs 59.4% in Q1 and 57.5% a year ago (d) +4.2 pp YoY", source: "deck p.14"}
  - {signal: "PAT margin 10.6% vs 14.4% a year ago (d) -3.8 pp; PAT grew 20.5% against revenue +63.5%", source: "deck p.13"}
  - {signal: "Unrealised forex loss Rs 88.1 cr is about 20% of Q2 PBT (d) 88.1 / 430.4; excluded from Operational EBITDA", source: "deck p.13 footnote"}
  - {signal: "No US data-centre orders in backlog; the company does not report backlog by segment", source: "concall: Neg_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json"}
  - {signal: "Cash flow softer in H1 because HVDC contract assets are not yet invoiced (no figure in pack)", source: "concall: OverallSummary_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.txt"}
web_facts: []
flags: []
```

## B. KPI values for POWERINDIA (`cycles/2026Q4/data/kpi/kpi_values.csv`, 43 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2997 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 406 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 14 |  |  |  | % | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 57 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 3 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 30 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 430 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 318 |  |  |  | Rs cr | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 71.45 |  |  |  | Rs | standalone | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 282.41 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 86.1 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 4626.11 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 1204.52 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 71.3138 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| orders_q |  | Q2 FY27 | 4,120.8 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Orders with HVDC; p.7 headline shows same |
| orders_h1 |  | H1 FY27 | 9,217.3 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Orders with HVDC, H1 |
| obl |  | 30-Sep-26 | 33,335.4 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-12 | extract | ok | Order backlog (OBL) |
| revenue_q |  | Q2 FY27 | 2,996.5 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Revenue from operations; growth 63.5% YoY |
| op_ebitda_q |  | Q2 FY27 | 494.4 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Operational EBITDA |
| op_ebitda_margin |  | Q2 FY27 | 16.5% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok |  |
| pat_q |  | Q2 FY27 | 318.5 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | PAT margin 10.6% |
| material_cost_pct |  | Q2 FY27 | 61.7% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-12 | extract | ok | Material costs as % of revenue |
| notional_forex_loss |  | 30-Sep-26 quarter | 88.1 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Unrealised FX loss, footnote; non-operational per company |
| exchange_commodity_loss |  | Q2 FY27 | 56.1 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-12 | extract | ok |  |
| trifr_ytd |  | FY27 YTD | 0.10 |  |  |  | rate | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-12 | extract | ok | Target 0.09 |
| order_inflow | yes | Q2 FY27 | 4,120.8 |  |  |  | Rs Crs | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | YoY +85.9%; concall: order intake ex-HVDC +85.9% in Q2 |
| order_book | yes | Q2 FY27 | 33,335.4 |  |  |  | Rs Crs | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-12 | extract | ok | Copied from obl |
| revenue_growth | yes | Q2 FY27 | 63.5% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | YoY growth in revenue from operations (Q2 revenue 2,996.5 Rs Crs) |
| ebitda_margin | yes | Q2 FY27 | 16.5% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Same figure as op_ebitda_margin; Q2 FY26 was 15.9% |
| capacity_expansion | yes | Q2 FY27 | Majority of capex will complet |  |  |  |  | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-12 | extract | ok | Qualitative: majority of capex will complete by 2028 (p.9); no MW or GVA printed |
| working_capital_days | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; no working capital days or advances printed |
| dc_orders | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; p.11 order-mix chart has a 7% data-centre label, mapping unclear, not used |
| order_inflow_book | yes | Q2 FY27 | 4,120.8 |  |  |  | Rs Crs | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-12 | extract | ok | Total orders with HVDC; backlog 33,335.4 (p.7) |
| capacity_additions | yes | Q2 FY27 | Building capacity ahead of dem |  |  |  |  | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-12 | extract | ok | Qualitative: factory expansions listed (Karjan, Savli, Mysuru, Halol, Maneja, Peenya, Chennai); no capacity numbers |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27_perimeter_not_stated | not given |  |  |  | not_disclosed | searched deck and concall; Plan says revenue growth drives volume leverage, no FY27 growth figure or statement |
| guidance_hvdc_projects_perimeter_company | four to five HVDC projects over the next 12 to 24 months, with one already approved | next 12 to 24 months | concall/Q2FY27/Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b50637 | 2026-11-18 | ok | Additional approvals expected in next 3-6 months |
| guidance_capex_completion_perimeter_company_india | Majority of capex will complete by 2028 | by 2028 | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-12 | ok | Concall Plan: most projects by end of next year; large power transformer facility targeted 2028 |
| guidance_2030_sustainability_targets_perimeter_co | expects to achieve most of its 2030 sustainability targets by the end of this financial year | FY27 | concall/Q2FY27/Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b50637 | 2026-11-18 | ok | Deck p.5: CO2 down 74% vs 50% target |
| guidance_trifr_perimeter_company_safety | TRIFR target 0.09 | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-12 | ok | Actual YTD 0.10 |
| guidance_order_intake_target_perimeter_company | expects the broader portfolio to support robust base-order growth going forward | going forward | concall/Q2FY27/Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b50637 | 2026-11-18 | ok | Qualitative; no numeric order intake target |
| guidance_visibility_horizon_perimeter_company_gri | visibility to 2035 based on CEA guidelines | 2035 | concall/Q2FY27/Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b50637 | 2026-11-18 | ok | Grid investment visibility |

**Profile may be stale** (fetch agent, 2026-11-18): Grid-to-rack data center solution already launched; to be made in India once orders are secured (source concall/Q2FY27/Plan_POWERINDIA_Q2FY27_6afe6f94513529a3b5063745.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps', 'book_to_bill']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (book value is historic cost, not the earning base)']
- reason: Transformer, switchgear, HVDC and automation maker with orders running ahead of revenue: earnings are read against the 5-year average EPS together with order growth and backlog conversion.; follows: infra/heavy_electrical note section 4; differs: HVDC is valued as its own part (manager, 2026-12-13), because HVDC is project-type work inside an equipment business; needs input: ['book_to_bill: orders and revenue are in the profile (deck p.13) but the metric is not computed by code', "ev_ebitda_ttm: CSV EBITDA is the FY26 fallback (no four consecutive quarters) and net cash is dated 31-Mar-26; the company's Operational EBITDA excludes forex and commodity timing items (deck p.13 footnote), so decide which EBITDA the multiple uses", 'HVDC part (manager, 2026-12-13: HVDC valued as its own part): HVDC order book, revenue and profit are not disclosed (concall: no backlog by segment), so the part cannot be run yet; until a split exists the rest-of-business part is the company total less HVDC', 'AI & DC lens (ai_dc/electrical_infra): DC share of orders is not disclosed, only named hyperscaler orders (deck p.7); no DC-implied view possible']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 142787.6 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -4789.9 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 4626.11 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1099.0 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 137997.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 125.57 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 118.5431 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 377.46 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 84.8701 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 3.328 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 84.8701 (DB freeze 2026-12-04) |
| pb | 27.5867 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 142,788 cr; rank (trading universe) 72; GICS Heavy Electrical Equipment; last results 2026-11-12.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,884 cr | 252 cr | 5.2 | 203 cr | 42.02 |  | 0.17 | -127 cr |  |
| 2023 | 4,469 cr | 156 cr | 3.5 | 94 cr | 22.24 | 8.0 | 0.28 | 5 cr | -7 cr |
| 2024 | 5,237 cr | 259 cr | 5.0 | 164 cr | 38.71 | 12.7 | 0.16 | 252 cr | 163 cr |
| 2025 | 6,385 cr | 505 cr | 7.9 | 384 cr | 90.47 | 13.8 | 0.02 | 1,494 cr | 1,365 cr |
| 2026 | 8,148 cr | 1,099 cr | 13.5 | 988 cr | 230.92 | 21.0 | 0.02 | 1,245 cr | 735 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,205 cr; 1y / 3y TTM NI CAGR 67.941 / 144.371; quality comment: valid data
- Net cash Rs 4,790 cr at 31-Mar-26 (total debt 86 - cash 4,876, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 4,626 cr at 30-Sep-26; gross debt FY22 190, FY23 334, FY24 214, FY25 88, FY26 86. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 27.59; P/E 118.5; fwd P/E 1y / 2y 92.6 / 62.8
- Estimates: FY1 revenue growth 50.389; FY1 / FY2 EPS growth 22.470 / 80.690
- Price: close 32,035.00; change 1m / 3m / 6m / 1y 17.7% / -1.8% / -9.0% / 45.2%; distance from 52-week high -17.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 71.31% (0.00 pp), MF 3.70% (0.18 pp), FII 11.96% (-0.48 pp), pledged n/a%
- Street: 20 recommendations, buy ratio 0.85 (3m ago 0.578947368421053)
- Quant percentiles: quality 66.8135, STG 100, LTG 90.3418, value 3.2258, RS 1y 83.5938, momentum 53.7092; bottom-quintile: value [cutoff: 0.49325, got: 0.2809], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 98.3051 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0241 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0706 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.6951 | >= 2.5 |
| default probability (SDP) | 0.0171 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):      fwd_pe_1y [cutoff: 74.0258, got: 91.7226], fwd_pe_1y_smart_est [cutoff: 73.0106, got: 92.622], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 62.7783], pe [cutoff: 92.6869, got: 118.543], pe_dist_median [cutoff: 2.80839, got: 3.55723],  value_score [cutoff: 0.49325, got: 0.2809], .
Liquidity: avg Rs 414.6579 cr/day; % days 98.3051; one-mil % 0.0241; max 0.0706.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POWERINDIA/quarterly.csv` <- https://www.screener.in/company/POWERINDIA/ (standalone, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1554.0 | 27.0 | 110.0 | 7.0 | 0.0 | 71.0 | 52.0 | 12.34 |
| Dec 2024 | 1620.0 | 27.0 | 167.0 | 10.0 | 52.0 | 184.0 | 137.0 | 32.41 |
| Mar 2025 | 1884.0 | 11.0 | 238.0 | 13.0 | 38.0 | 247.0 | 184.0 | 41.26 |
| Jun 2025 | 1479.0 | 11.0 | 155.0 | 10.0 | 51.0 | 177.0 | 132.0 | 29.52 |
| Sep 2025 | 1833.0 | 18.0 | 299.0 | 16.0 | 83.0 | 353.0 | 264.0 | 59.31 |
| Dec 2025 | 2082.0 | 29.0 | 345.0 | 17.0 | 32.0 | 348.0 | 261.0 | 58.65 |
| Mar 2026 | 2754.0 | 46.0 | 416.0 | 15.0 | 57.0 | 443.0 | 330.0 | 74.14 |
| Jun 2026 | 2494.0 | 69.0 | 364.0 | 15.0 | 58.0 | 390.0 | 294.0 | 65.99 |
| Sep 2026 | 2997.0 | 64.0 | 406.0 | 14.0 | 57.0 | 430.0 | 318.0 | 71.45 |

## 3. Return since the last rebalance

- infra: 7.8% (2026-09-16 -> 2026-12-03); vs benchmark 1.1 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: 4.4% (2026-09-17 -> 2026-12-03); vs benchmark -1.7 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POWERINDIA/Q2FY27/`)

Call: 2026-11-18; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/90175.pdf

**Summary**

Management struck an upbeat but disciplined tone, saying the quarter combined record order momentum with strong operating performance while also flagging some temporary cash and accounting pressure. Order intake reached Rs 4,120.8 crores and the backlog rose to Rs 33,335.4 crores, giving the company healthy visibility, while operating revenue increased to Rs 2,996.5 crores and operational EBITDA margin held at 16.5%. Management said growth was broad-based across the business, supported by backlog conversion, service wins and early execution on HVDC projects, but quarterly PBT and PAT were diluted by a Rs 88.1 crore notional forex loss that it described as non-operational. Cash flow was also softer in H1 because HVDC contract assets had not yet been invoiced, which management said should reverse as billing progresses. Looking ahead, it highlighted a strengthening grid-modernization cycle, ongoing capex across transformers and grid automation, and expects four to five HVDC projects over the next 12 to 24 months, with additional approvals likely over the next three to six months.

**Positives**

- **Strong India Energy Transition and Grid Investment Tailwind**: India’s ongoing electrification across industry, mobility, infrastructure, and households is creating a powerful multi-year demand backdrop for grid investment. Management framed the power system as shifting toward a more distributed, dynamic, and electricity-intensive model, with renewables, rooftop solar, data centers, AI, and storage all increasing the need for transmission, substations, automation, protection, and digital grid capabilities. The company sees this structural change as supporting sustained ahead-of-demand spending and a long runway for market growth in its core addressable areas.
- **Exceptional Order Momentum and Backlog Visibility**: The company delivered very strong order performance in Q2 FY27 and H1 FY27, with Q2 order booking of Rs 4,120.8 crores and H1 order intake of Rs 9,217.3 crores. Excluding HVDC, comparable order intake rose 85.9% year over year in Q2 and 53.1% in H1, reflecting broad underlying demand strength rather than a one-off effect. The quarter ended with a backlog of Rs 33,335.4 crores, up double digits year on year, giving the business strong visibility for revenue conversion in the coming years.
- **Robust Revenue Growth with Resilient Profitability**: Execution of the order book translated into strong financial growth, with Q2 FY27 revenue rising 63.5% year over year to Rs 2,996.5 crores and H1 revenue increasing 65.8% to Rs 5,490.2 crores. Profitability also improved meaningfully, as EBITDA rose 69.5% year over year in the quarter to Rs 494.4 crores and the operational EBITDA margin held at a healthy 16.5% despite supply-chain pressures and raw-material inflation. PBT and PAT also grew strongly on a year-over-year basis, showing solid operating leverage and resilient conversion of demand into earnings.
- **Broad-Based Customer and Geography Expansion**: Order wins were diversified across multiple segments and markets, reducing reliance on any single end market. The company saw strong traction in grid automation, TBCB, utilities, data centers, semiconductor-related services, and export markets spanning Asia, Africa, the Middle East, Europe, and the USA. Service orders increased 77.1% year over year and export orders grew 41%, highlighting the increasing contribution of higher-value and more diversified revenue streams.
- **Execution Strength in Landmark Grid Projects**: The company successfully delivered several notable grid infrastructure projects during the quarter, including India’s first grid-forming STATCOM projects and a major grid automation project for the country’s largest power utility. These completions demonstrate strong execution capability across complex, large-scale assignments and reinforce the company’s relevance in grid modernization. The project wins also support its positioning as a trusted provider of advanced transmission and automation solutions.
- **Proactive Capacity Expansion and Technology Readiness**: Management is investing ahead of demand through capex in transformers, high-voltage products, and grid automation to strengthen manufacturing readiness for the next growth cycle. Most capex projects are targeted for completion by the end of next year, while a new large power transformer facility has already started and is targeted for 2028. This proactive buildout, combined with long-dated visibility to 2035, positions the company to capture future large-order opportunities as the market expands.
- **Leadership in Advanced High-Voltage and HVDC Opportunities**: The company is well positioned for emerging high-voltage opportunities, with 800 kV VSC technology approved and ready for execution and four to five HVDC projects expected over the next 12 to 24 months, including one already approved. It has also completed the design, manufacture, and testing of India’s first 1150 kV transformer, with related switchgear and automation fully localized in India. This early technology investment strengthens its competitive position in large transmission opportunities and supports future market share gains.
- **Accelerating Data Center and Digital Services Opportunity**: Data center demand in India and APAC remains constructive, and the company has already launched grid-to-rack solutions designed to materially shorten time to power. It is actively engaging with multiple data center customers and broadening its offering from grid connection to rack-level integration, supported by transformers, GIS, automation, substations, and network studies. In parallel, the company is enhancing digital services and preventive maintenance capabilities, extending its relevance in high-reliability industrial and digital infrastructure markets.
- **Service Business Growth and Recurring Opportunity Buildout**: Service demand is gaining traction, with service orders rising nearly 70% in the quarter and a 77.1% year-over-year increase in service order intake. The company is investing in productized service offerings, digital service tools, and additional field resources to better monetize its large installed base, particularly in India. This supports a more recurring, potentially higher-margin revenue stream and creates further upside as the service footprint expands into additional geographies over time.
- **Sustainability, Safety, and ESG Progress**: Operational discipline and sustainability initiatives continue to strengthen the company’s profile. More than 1,100 life-saving rule inspections and over 2,000 safety observation tours helped close all high-risk hazards identified in the first half, underscoring a strong safety culture. On sustainability, the company expects to complete most of its 2030 targets by the end of the current financial year, won an external waste-management award at its Peenya plant, and improved its CRISIL ESG score from 61 to 69, showing measurable progress on its decarbonization agenda.

**Negatives**

- **Foreign Exchange and Commodity Losses Pressuring Profitability**: The company’s reported profit was negatively affected by significant non-operational and market-driven losses, including a Rs 88.1 crore notional forex exchange loss that reduced PBT and PAT and a further Rs 56.1 crore exchange and commodity loss during the quarter. Although EBITDA was presented as a cleaner measure of operating performance, these items still weighed on reported earnings and highlight ongoing vulnerability to currency and commodity volatility.
- **Limited Visibility in U.S. Data Center Order Pipeline**: The company disclosed that it does not report backlog by segment and currently has no orders in its backlog for U.S. data centers, which creates limited transparency into near-term demand and signals a weak or undeveloped order position in that market. While the broader data center solution has been launched, the absence of backlog orders suggests execution risk and uncertainty around monetizing this opportunity in the U.S. in the near term.

**Plans / guidance**

- Management plans to continue investing ahead of demand in transmission, substations, grid expansion, digitalization, automation, protection, control, and energy storage as India’s power system becomes more distributed, dynamic, and electricity-intensive.
- The company will maintain disciplined execution while continuing to invest in capacity, technology, and talent for the grid of tomorrow, alongside ongoing health and safety programs and training, with a TRIFR target of 0.09.
- Management expects to achieve most of its 2030 sustainability targets by the end of this financial year, supporting its decarbonization and ESG roadmap.
- India’s energy transition is expected to keep driving grid investment, with the policy focus shifting from renewable generation build-out to the transmission and storage network needed to integrate new power sources with demand.
- The company plans to pursue a broad capex program across transformers, high voltage products, and grid automation, with most projects targeted for completion by the end of next year and a new large power transformer facility targeted for 2028.
- For FY27, management’s priorities are to strengthen Utilities and HVDC, build momentum in Mobility, enhance Services, and pursue opportunities in battery energy storage, data centers, exports, and digital businesses.
- Management intends to convert the strong backlog into profitable growth through capacity expansion, operational excellence, productivity, quality, and customer satisfaction, while continuing to upskill and cross-skill the workforce.
- Grid-to-rack data center solutions have already been launched, and the company expects to manufacture them in India once orders are secured, with an integrated offering spanning transformers, GIS, automation, substations, and network studies.
- Service strategy remains centered on India for now, but management is increasing field resources, broadening service productization, and preparing for expansion into other geographies over time.
- The company expects to begin booking orders for its new factory soon and to gain a decent market share in the base business over time.
- Management expects revenue growth to drive volume leverage, with rising export and service orders supporting margin mix over time and fixed costs being spread more effectively as scale builds.
- The company is prioritizing long-term capacity expansion across multiple facilities and product lines, supported by strong capex spending in India and visibility to 2035 based on CEA guidelines and stakeholder interactions.
- Management expects the broader portfolio to support robust base-order growth going forward and sees continued opportunity in data centers and energy storage.
- Data center demand in India and APAC is expected to remain intact, with management saying the opportunity is only just starting and that no slowdown is expected in the targeted geographies.
- Management expects the cost mix to normalize over time as exports, services, and other business lines become a larger part of revenue.
- The company sees four to five HVDC projects over the next 12 to 24 months, with one already approved and additional approvals anticipated in the next three to six months.
- Management aims to stay ahead of customer demand by bringing in and absorbing technology in advance so that products are ready when project approvals arrive.
- Currency volatility will continue to be managed through a hedging policy rather than speculation, with the foreign exchange impact expected to normalize as contracts are fully executed.
- The company is continuing to build out its data center capability and expand its offering across the full power chain, including a pre-engineered grid-to-rack solution designed to shorten power-up timelines.
- Management said the three large projects referenced in the discussion will be part of the prospective pipeline, and it expects the high-voltage transmission opportunities to feed into future bidding activity.

**Delivered this quarter (executed actions)**

- The company completed more than 1,100 life-saving rule inspections and over 2,000 safety observation tours in the first half, which helped close all high-risk hazards identified during the period.
- The Peenya plant in Bengaluru received an “Excellence in Waste Management” award from FKCCI in association with the UN Global Compact Network India, and the company’s CRISIL ESG score improved from 61 in 2025 to 69 in 2026.
- In Q2 FY27, order intake was Rs 4,120.8 crores and H1 FY27 order intake was Rs 9,217.3 crores; excluding HVDC, comparable order intake grew 85.9% year over year and 21.8% sequentially in the quarter, while H1 FY27 order intake grew 53.1% versus H1 FY26.
- Q2 FY27 revenue from operations reached Rs 2,996.5 crores, up 63.5% year over year and 20.2% quarter over quarter, taking H1 FY27 revenue to Rs 5,490.2 crores, up 65.8% versus H1 FY26.
- The company maintained a healthy operational EBITDA margin of 16.5% in Q2 FY27 despite continued supply-chain pressures and raw-material price escalation, demonstrating resilient execution.
- Q2 FY27 profitability improved materially, with PBT rising 22% year over year to Rs 430.4 crores and PAT increasing 20.5% year over year to Rs 318.5 crores; H1 FY27 PBT rose 54.8% to Rs 819.9 crores and H1 FY27 PAT rose 54.7% to Rs 612 crores.
- EBITDA increased 69.5% year over year and 23.6% sequentially to Rs 494.4 crores in Q2 FY27, while H1 FY27 EBITDA reached Rs 894.3 crores.
- Interest income from bank deposits contributed Rs 56.8 crores to other income, while material cost stood at 61.7% and exchange and commodity loss totaled Rs 56.1 crores; despite this, the company delivered PBT of Rs 430.4 crores and PAT of Rs 318.5 crores.
- Order intake was driven by four TBCB orders from two EPC players, a STATCOM order, several grid automation orders from two leading utilities, and continued traction in data centers from multiple global hyperscalers plus a service order from a semiconductor customer.
- The quarter closed with an order backlog of Rs 33,335.4 crores, reflecting robust double-digit year-on-year growth and supporting revenue visibility over the coming years.
- During the quarter, the company delivered India’s first grid-forming STATCOM projects at Fatehgarh and a 400 kV, 2x550 MVAR STATCOM installation, and it inaugurated a major grid automation project for the country’s largest power utility covering more than 180,000 circuit kilometers of transmission line.
- The newly announced large power transformer facility has started and is targeted for 2028, strengthening long-term manufacturing capabilities.
- The company participated in the India–Japan Annual Summit, industry discussions, government engagement, and student hosting at its Vadodara Energy Technology Experience Center to support talent development and innovation.
- Domestic order growth excluding HVDC was supported by strong momentum in transmission, industries, and data center during Q2FY27; the domestic order mix shifted toward projects, with products at 60%, projects at 34% versus 19% a year earlier, and services at about 7%, while utilities were 52%, industries 24%, and transport and infrastructure 23% of the domestic sector mix.
- EPC and distributors accounted for a higher share of domestic orders than in the previous year.
- Service order intake grew 77.1% year over year in Q2 FY27, supported by digitally enabled services, service-level agreements, GIS augmentation, and substation extensions, with wins across utilities, industries, and EPC customers.
- Export orders increased 41% year over year in Q2 FY27, with wins across Asia, Africa, the Middle East, Europe, and the USA, including the TenneT order.
- The company reported that Q2 FY27 order booking was Rs 4,120.8 crore; excluding HVDC, order intake rose 85.9% year over year and 21.8% sequentially, while H1 orders reached Rs 9,217.3 crore and half-year growth excluding HVDC was 53.1%.
- Revenue from operations rose to Rs 2,996.5 crores in Q2 FY27 and Rs 5,490.2 crores in H1 FY27, driven by execution of the order backlog.
- Net cash from operating activities declined to Rs 91 crores in H1 FY27 from Rs 874 crores in the prior period, mainly because large HVDC projects are sitting in contract assets; management said cash will be recouped as invoicing happens.
- ... more in `stocks/POWERINDIA/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a strong start to FY27, with order and revenue momentum supported by broad-based demand and a record backlog. Comparable Q1 order intake rose 26.1% year over year to INR 5,096.5 crore, while revenue from operations increased 68.6% to INR 2,493.7 crore as the company converted backlog efficiently. The order book ended the quarter at INR 32,222.1 crore, giving management confidence in revenue visibility, alongside a healthy bidding pipeline. Orders were spread across domestic industry, data centers and renewables, with product orders the largest segment contribution, and the quarter also included the company’s first battery energy storage order, a major Europe transmission win and a data center-related award tied to a 100 GW solar park. Profitability improved on operating leverage, with operational EBITDA up 135.0% to INR 399.9 crore, though management noted some margin movement from product mix and an unrealized foreign exchange loss. They also highlighted the start of construction on a new digital plant in Karjan. Near term, management said HVDC projects are still ramping and back-end loaded, with stronger contribution expected later.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.8** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / electrical equipment — power T&D and grid automation

**MGS (management narrative): 8** (previous 8)
- Record Q2FY27 order intake of Rs 4,120.8 crores; H1FY27 orders Rs 9,217.3 crores, with ex-HVDC order growth of 85.9% YoY in Q2 and 53.1% in H1
- Order backlog at Rs 33,335.4 crores, providing multi‑quarter revenue visibility
- Revenue up 63.5% YoY to Rs 2,996.5 crores with operational EBITDA margin sustained at 16.5%, evidencing strong backlog conversion
- Concrete wins cited: four TBCB orders, STATCOM order, multiple grid automation orders from leading utilities; service orders up 77.1% YoY; export orders up 41% YoY
- HVDC pipeline strengthened: management expects 4–5 HVDC projects over 12–24 months, one already approved; 800 kV VSC tech approved and execution‑ready
- Capacity build-out underway across transformers, high‑voltage products, and grid automation; new large power transformer facility started, targeted for 2028
- Execution credentials reinforced by delivery of India’s first grid‑forming STATCOM projects and a major grid automation program for the largest power utility

**RSS (risks from the call): 7** (previous 8)
- Reported PBT/PAT diluted by Rs 88.1 crore notional forex loss and Rs 56.1 crore exchange/commodity loss in Q2, indicating exposure to currency/commodity volatility
- Net cash from operating activities fell to Rs 91 crores in H1FY27 vs Rs 874 crores prior period due to HVDC contract assets not yet invoiced; management expects reversal as billing progresses
- Management cites immediate hedging upon contract signing and expects FX impacts to normalize as contracts execute, suggesting an articulated mitigation plan
- Operational EBITDA margin held at 16.5% despite supply‑chain and raw‑material pressures, implying underlying operating resilience
- No legal, regulatory, governance, or covenant issues acknowledged on the call
- Limited visibility flagged in U.S. data center backlog (no current orders), indicating some near‑term execution/monetization uncertainty in that sub‑segment

**BOS (brokers' opinion): 9** (previous 7)
- Cross-broker Buy stance with explicit upside: ICICI Securities TP INR 40,000 (+40%), Motilal Oswal TP INR 35,800 (+25%), Nuvama TP INR 35,750; two brokers upgraded to Buy post-results
- Named, time-bound catalyst corroborated across brokers: 4–5 HVDC project awards expected over the next 12–24 months, with revenue recognition already started on Bhadla–Fatehpur (~10%) and Khavda–Nagpur (~4–5%)
- Backlog-driven visibility: order inflows surged to INR 41–41.2bn (+86% YoY) and backlog stands at ~INR 333–333.4bn (~3.3–4.0x FY26 sales), anchoring multi‑year execution
- Capacity-led share gains: INR 40bn capex into HVDC/large power transformers with a new facility targeted by 2028 and localisation (type‑tested 1,150 kV transformer) to capture upcoming projects
- Mix improvements as upside levers: exports and services scaling (exports +41% YoY; services +77% YoY in Q2FY27) with 300–400bp export margin premium; Nuvama cites ~45% EPS CAGR FY26–29E and margin recovery into FY28–29

**BRS (brokers' risks): 7** (previous 8)
- Most material risk flagged: execution and working‑capital strain on large HVDC projects; brokers warn delays/cost overruns could weaken earnings/cash flows and compress margins (MO notes gross margin contracted 420bp YoY to 38.3%)
- Cash‑flow pressure quantified: operating cash flow fell to INR 0.9bn in H1FY27 from INR 8.7bn in H1FY26 as billing lagged execution, indicating elevated contract assets and WC absorption (Nuvama)
- Forex/commodity exposure: notional forex/commodity losses in Q2FY27 and hedging/MTM risks on open contracts could impact reported profitability (ICICI, Nuvama)
- Macro/approval dependency: reliance on sustained transmission capex and NCT approvals; deferment or slowdown would curb TAM/order flow and delay backlog monetisation (Nuvama)
- Despite these risks, broker sentiment is aligned on Buy with high‑multiple valuations and explicit upside targets, indicating risks seen as real but manageable rather than thesis‑breaking

**NPS (news positives): 8** (previous 8)
- Q2 FY27 print (2026-11-13): revenue Rs 2,996.5 crore (+63.5% YoY), net profit Rs 318.5 crore (+21% YoY), order inflow Rs 4,120.8 crore (+85.9% YoY) and a record order backlog of Rs 33,335.4 crore, with shares up 8–9% on the day
- Brokerage endorsements: Jefferies and Nomura reiterated Buy with target prices of Rs 45,790 and Rs 40,030; Jefferies projects a 54% EPS CAGR over FY26–FY29
- Macquarie ‘Outperform’ with Rs 38,500 TP; notes first battery energy storage order and ‘Grid-to-Rack’ offerings expanding addressable data center capex share
- Strategic partnership with Ansaldo Energia to provide integrated power solutions, signaling expansion of market offerings
- IDC MarketScape 2026 recognition as a Leader in ADMS for the Network Manager platform, reinforcing technology leadership in grid management

**NNS (news negatives): 8** (previous 6)
- Only negative item in the window is a 2026-09-08 report of a 2.3% share price decline, a minor, non-recurring market move with no cited operational or regulatory issue
- No reports across the window of enforcement actions (CBI/SEBI/ED/IT), fraud/accounting irregularities, or defaults/bankruptcy — auto-cap triggers not present
- No press coverage of company-specific disputes, executive exits, or missed milestones; negative tone is limited to routine price action rather than fundamentals

## 6. Broker reports (S3 `aiBrokerReport_output/POWERINDIA/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal, 2026-11-12** (Q2FY27): Buy; TP 35800 (previous 36000); CMP 28545  [`Main_POWERINDIA_Q2FY27_2b2841b42c1e87ca7a8ff227.json`]

Thesis: Hitachi Energy's near-term investment case rests on robust order momentum and a ramp in HVDC project execution, which has materially expanded the orderbook and sustained revenue growth; the company is also deriving incremental margin benefit from an increasing export share and monetisation of its installed base through a growing services business. The research note explicitly references very strong order inflows and a materially larger orderbook as the source of revenue visibility, while acknowledging near-term margin pressure from HVDC project execution and elevated material costs. The upgrade to Buy and the revised target price are therefore a bet that execution on the HVDC pipeline, expanding exports and services penetration will sustain revenue scale and drive margin recovery over the forecast horizon. If execution on HVDC projects or the expected improvement in revenue mix (exports + services) does not materialise, the revenue growth will not translate into the anticipated margin and cashflow improvements, forcing downward revisions to the valuation underpinning the call.

Catalysts: Acceleration of HVDC project execution and milestone-based recognition; Sustained strong order inflows and expansion of the order book from base, export and project wins; Faster monetisation of services via higher service order inflows and aftermarket growth; Successful commissioning and ramp-up of new manufacturing/capacity projects (transformer and HVDC facilities); Increase in export share and data-center related orders improving revenue mix and margins

Risks: Higher commodity and raw material prices keeping material costs under pressure; Execution risk in HVDC projects that can depress gross margins; Working-capital absorption in large projects causing cashflow weakness and OCF deterioration; Unrealised forex losses and currency exposure from open sales/purchase contracts; Large near-term capex and capacity expansion that could strain cashflows if demand timing slips; Dependence on continued growth in export orders to support margin recovery

**Nuvama Institutional Equities, 2026-11-12** (Q2FY27): Buy; TP 35750 (previous 35400); CMP 28550  [`Main_POWERINDIA_Q2FY27_70ca1fcd68b266b4100b908f.json`]

Thesis: We upgrade HEIL to BUY after a sharp price correction and on the back of strong execution: order inflows surged 86% YoY to INR41bn and backlog rose to INR333bn (~4x FY26 sales), supported by four–five HVDC projects in the pipeline over the next 12–24 months. The company offers a multi-year earnings runway (the report cites a 45% EPS CAGR over FY26–29E) driven by margin recovery expected over FY28–29 and optionality from incremental HVDC awards and exports. Management execution on the large HVDC projects and localisation (including type-tested 1,150kV transformers) is central to converting the backlog into revenue and cash. The valuation to a TP of INR35,750 is predicated on these margin and execution assumptions and underpins the Buy stance.

Catalysts: Award and booking of four–five HVDC projects over the next 12–24 months; Approvals and order flow for the 1,150kV AC opportunity and the new large transformer factory; Stronger data-centre and BESS traction with higher-margin exports and services mix; Sustained margin recovery and operating leverage driving adjusted EBITDA expansion over FY28–29; Conversion of the INR333bn backlog into revenue and improved invoicing that reduces contract assets and improves operating cash flow; Further large equipment orders from EPC players and wins in export markets

Risks: High reliance on power-transmission utilities (reported ~50% exposure) making growth dependent on transmission capex; Risk of deferment or slowdown in transmission capex which would shrink TAM and order flow; Concentration risk from large HVDC projects causing working-capital strain and contract-asset build-up; Execution risk on large HVDC projects, including long-lead item supply chain (semiconductors) and engineering; Forex/hedging exposures from unrealised MTM forex losses tied to open sales and hedges; Margin pressure from royalty, IT fees and technology charges that can impede OPM expansion; Competitive intensity and pricing pressure in key segments; Exposure to industrial capex (quoted 20–25%) meaning non-utility slowdowns would hit orders; If NCT approvals or project awards (eg. 800kV/1,150kV projects) are delayed, backlog monetisation will slow

**ICICI Securities, 2026-11-13** (Q2FY27): Buy; TP 40000 (previous None); CMP 28545  [`Main_POWERINDIA_Q2FY27_a4cfdcb28e548a6b44848938.json`]

Thesis: Hitachi Energy's near-term results are being driven by strong order inflows and a rising backlog, which, combined with operating leverage, has supported sequential margin improvement and higher adjusted PAT. The firm's backlog concentration in large HVDC projects and expanding transmission awarding provides a multi-year revenue visibility and positions it to benefit from rising transmission capex. The company is also investing in capacity expansion via an explicit capex programme to capture larger share of high-voltage opportunities. The BUY rating and the unchanged target price are predicated on timely execution of the backlog and sustained transmission capex tailwinds.

Catalysts: Peak execution of HVDC projects driving outsized revenue recognition over the next years.; Sustained pickup in India transmission capex and approvals of new schemes.; Conversion of strong order inflows and backlog into revenues as projects execute.; Capacity expansion (ongoing capex) improving market share in ultra-high voltage segment.

Risks: Execution risk on large HVDC projects (delays or cost overruns could derail earnings accretion).; Product-mix driven margin volatility (gross margin compression due to mix was noted).; Forex/commodity exposure on fixed-price contracts (Q2FY27 adjustment for notional forex/commodity loss cited).; Capex execution risk (the INR 40bn expansion must be managed without eroding returns).

Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Hold TP 34026; Motilal Oswal: Neutral TP 36000

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POWERINDIA/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-13 [Robust Q2 FY27 Financial Performance and Operational Strength; +0.9/-0.05]: Hitachi Energy India reported a strong September 2026 quarter (Q2 FY27) with a 21% year-on-year (YoY) increase in net profit to Rs. 318.5 crore and a 63.5% YoY surge in revenue to Rs. 2,996.5 crore. Order inflows jumped 85.9% YoY to Rs. 4,120.8 crore, leading to a record order backlog of Rs. 33,335.4 crore, providing significant revenue visibility. EBITDA grew 36.4%, though margins saw a slight co
- 2026-11-13 [Positive Market Outlook and Brokerage Endorsements; +0.95/-0.0]: Financial analysts and brokerages maintain a highly positive outlook for Hitachi Energy India, citing the company's strong positioning to capitalize on India's power transmission investment supercycle (estimated at Rs. 10 lakh crore over FY26-FY36), renewable energy integration, grid modernization, and the booming data center sector. Jefferies and Nomura both issued 'Buy' ratings with target price
- 2026-11-12 [September Quarter Financial Results; +0.0/-0.0]: Hitachi Energy India Ltd reported its financial performance for the September quarter. The company's profit for the quarter stood at 3.18 billion rupees, and its total revenue from operations reached 29.97 billion rupees.
- 2026-11-11 [Recognition as a Leader in Advanced Distribution Management Systems (ADMS); +1.0/-0.0]: Hitachi Energy has been recognized as a Leader in the IDC MarketScape: Worldwide Advanced Distribution Management Systems 2026 Vendor Assessment. This acknowledgment highlights the company's comprehensive Network Manager ADMS platform, which offers robust outage and restoration capabilities, deep grid-engineering expertise, and advanced tools for managing complex electricity grids. The system aids
- 2026-11-05 [Bullish Technical Outlook and Buy Recommendation; +0.95/-0.0]: An analyst from Teji Mandi Investment Technologies Pvt Ltd has identified bullish technical signs for Hitachi Energy India Ltd. The stock formed an engulfing bull candlestick pattern at the 61.8% Fibonacci retracement level, indicating a potential trend reversal and resumption of an upward movement. A positive crossover on the daily momentum indicator further supports a buy signal. The analyst rec
- 2026-10-16 [Strategic Partnership for Integrated Power Solutions; +0.85/-0.05]: Hitachi Energy has entered into a strategic partnership with Ansaldo Energia. This collaboration is focused on providing integrated power solutions to meet the surging demand for electricity, indicating a move towards expanding market offerings and addressing critical energy needs.
- 2026-10-12 [Hitachi Energy India's Strong Growth Prospects and Positive Analyst Outlook; +0.95/-0.0]: Hitachi Energy India Ltd. saw its shares rise by 3.1% following a highly positive assessment from Macquarie, which stated the company is well-positioned for growth due to increasing power transmission demand in India and overseas. Key growth drivers include new 'Grid-to-Rack' offerings, projected to expand its addressable data center project capex market share from 5-10% to 20-25%. The company rec

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 4,120.8 Rs Crs (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 33,335.4 Rs Crs (Q2 FY27, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: 63.5% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 16.5% % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: Majority of capex will complete by 2028  (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:   (Q2 FY27, not_disclosed)
- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B:   (Q2 FY27, not_disclosed)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 4,120.8 Rs Crs (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 16.5% % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B: Building capacity ahead of demand  (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

