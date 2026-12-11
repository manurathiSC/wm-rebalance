# ULTRACEMCO: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**UltraTech Cement Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ULTRACEMCO/`.

- **infra** (SCTR_0005): held, start weight 8.92%; sub-sector **cement** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ULTRACEMCO.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ULTRACEMCO
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
review: "sonnet spot check 2026-12-10, fixes applied"
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2FY27 (quarter ended 30-Sep-26); H1FY27 and FY26 columns on some pages", doc_date: 2026-10-19}
  - {path: "cycles/2026Q4/stocks/ULTRACEMCO/concall/Q2FY27/OverallSummary_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba39529.txt", kind: concall_summary, period: "Q2FY27", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/ULTRACEMCO/concall/Q2FY27/Pos_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba39529.json", kind: concall_summary, period: "Q2FY27", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/ULTRACEMCO/concall/Q2FY27/Neg_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba39529.json", kind: concall_summary, period: "Q2FY27", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/ULTRACEMCO/concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba39529.json", kind: concall_summary, period: "Q2FY27 with forward items to FY28 and March 2029", doc_date: 2026-10-27}
business_type: commodity_converter
template_fit: partly_fits
template_fit_reason: "Core grey cement and the wires and cables venture (Ultravolt) fit commodity_converter. Ready-mix concrete, construction chemicals and overseas cement are downstream or separate businesses; Ultravolt is at an early build-out stage with its capex still being spent."
template_fit_source: "deck p.20 (segment revenue), deck p.16 (Ultravolt capex), concall Plan (Ultravolt maturity FY28)"
segments:
  - {name: "Grey cement, domestic (includes India Cements Ltd from restatement)", what_it_does: "Grey cement sold by bag (78.8% of Q2FY27 sales) and bulk (21.2%); trade 65.1%, non-trade 34.9%", share: "~81% of consolidated revenue, (d) 18,603 / 23,024 = 80.8%", base: "Q2FY27 consolidated, after inter-company elimination", source: "deck p.20; deck p.11"}
  - {name: "White cement, domestic", what_it_does: "White cement; new product 'Birla White' launched (deck p.18 lists its features: salt-migration protection, silicone polymer water resistance, premium packaging)", share: "~3.0%, (d) 693 / 23,024", base: "Q2FY27 consolidated", source: "deck p.20, p.10 (0.52 MnT), p.18"}
  - {name: "Ready-mix concrete (RMC)", what_it_does: "485 plants in 179 cities; 4.65 Mn m3 sold; consumes 1.33 MnT cement (3.5% of cement volume)", share: "~10.2%, (d) 2,338 / 23,024", base: "Q2FY27 consolidated", source: "deck p.20, p.12"}
  - {name: "Construction chemicals", what_it_does: "Not described in the documents read", share: "~1.8%, (d) 421 / 23,024", base: "Q2FY27 consolidated", source: "deck p.20"}
  - {name: "Overseas (grey and white cement)", what_it_does: "Overseas cement operations; volume 1.75 MnT, down 1.4% YoY; the plants are not named in the pack", share: "~5.7%, (d) 1,302 / 23,024", base: "Q2FY27 consolidated", source: "deck p.20, p.10"}
  - {name: "Export and others", what_it_does: "Export and other sales; volume 0.13 MnT; no growth figure shown", share: "~1.4%, (d) 318 / 23,024", base: "Q2FY27 consolidated", source: "deck p.20, p.10"}
  - {name: "Ultravolt (wires and cables, launched 3-Sep-26)", what_it_does: "PVC insulated cables, insulated e-beam crosslinked cables, flexible cord and multi-core cables, submersible, solar DC, coaxial, CCTV and LAN cables; planned consumption 78,000 mt copper and 24,000 mt aluminium; 15,000+ serviceable pin codes and 80,000+ retailers and electricians onboarded", share: "not_in_this_document (no revenue figure in the documents read)", base: "n/a", source: "deck p.16, p.17; concall: Pos_ULTRACEMCO bullet 'Ultravolt launch'"}
  - {name: "India Cements Ltd (ICL)", what_it_does: "Cement plants; included in domestic operations, and prior-year figures are restated to include it; refurbishment, WHRS cooler and preheater work planned", share: "not_in_this_document (no separate figure)", base: "n/a", source: "deck p.20 footnote, p.14 (ICL capacity); concall: Plan_ULTRACEMCO 'India Cements' bullet"}
  - {name: "Wonder Wall Care", what_it_does: "Named only as an investment line; the nature of the business is not described in the documents read", share: "not_in_this_document; H1FY26 investment Rs 234 cr, nil in H1FY27", base: "Consolidated cash flow", source: "deck p.34"}
  - {name: "JVs and associates", what_it_does: "Share of profit or loss from JVs and associates; names not in the documents read", share: "not_in_this_document; Q2FY27 consolidated share of loss Rs (2) cr", base: "Q2FY27 consolidated", source: "deck p.32"}
company_leads_with:
  - {fact: "Consolidated operating EBITDA Rs 3,721 cr, +20.3% YoY from Rs 3,094 cr; PAT Rs 1,501 cr, printed as +21.3% YoY (d) 1,501 / 1,238 = +21.2%", period: "Q2FY27", base: consolidated, source: "deck p.3, p.31, p.22"}
  - {fact: "Ultravolt launched 3-Sep-26; about Rs 1,100 cr of the Rs 1,800 cr plan spent or committed; mature performance expected in FY28", period: "Sep-26 to FY28", base: "n/a", source: "deck p.16; concall: Plan_ULTRACEMCO bullet 'Ultravolt' and 'wires and cables business' bullets"}
  - {fact: "Consolidated sales volume 38.22 MnT in Q2FY27, +12.9% YoY; grey domestic volume 35.94 MnT, +13.8% YoY. Concall puts industry growth at about 10%", period: "Q2FY27", base: consolidated, source: "deck p.10; concall: OverallSummary_ULTRACEMCO (industry growth ~10%)"}
  - {fact: "Capacity utilisation 71%, up from 66% a year earlier; East region at about 60%", period: "Q2FY27", base: "not stated on page", source: "deck p.3; concall: Pos_ULTRACEMCO bullet 'Strong operating leverage'; concall: Neg_ULTRACEMCO bullet 'Fuel and input cost inflation' (East ~60%)"}
  - {fact: "Grey fuel cost Rs 1,030 per tonne, +14% YoY (from Rs 901) and +12% QoQ (from Rs 918). Management cites pet coke at about $180; cost per bag rose from Rs 45 to Rs 51.5, which matches Rs 1,030 per tonne at 20 bags (d) 1,030 / 20 = 51.5", period: "Q2FY27", base: "domestic operations incl. ICL", source: "deck p.25; concall: OverallSummary_ULTRACEMCO (pet coke, per-bag fuel cost)"}
  - {fact: "Capacity: 4.6 mtpa commissioned in September; grey capacity 210.1 mtpa at 30-Sep-26; company says it is on track for 240 mtpa", period: "Sep-26 and FY27 to FY28", base: "consolidated grey cement", source: "deck p.9; concall: Plan_ULTRACEMCO bullet '240 million tons'; concall: Pos_ULTRACEMCO bullet 'Capacity expansion'"}
  - {fact: "Pricing: trade prices up 7% to 10% per bag month on month in some periods in late September; exit pricing about 3% above the Q1 average; spot about 5% above the Q2 average. Q2FY27 grey realisation itself was Rs 5,176/t, down 0.8% QoQ", period: "Q2FY27 and Q3FY27 run-rate", base: "grey domestic", source: "concall: Pos_ULTRACEMCO bullet 'Pricing improvement'; concall: Plan_ULTRACEMCO bullet 'spot realizations'; deck p.21"}
memory_draft_check: []
kpis:
  - {id: consolidated_volume, name_in_document: "Consolidated sales volume (MnT)", unit: "MnT", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 38.22, period: "Q2FY27", base: consolidated, source: "deck p.10"}}
  - {id: grey_domestic_volume, name_in_document: "Grey Cement (Domestic) volume (MnT)", unit: "MnT", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 35.94, period: "Q2FY27", base: "domestic incl. ICL", source: "deck p.10"}}
  - {id: capacity_utilisation, name_in_document: "Capacity utilisation", unit: "%", disclosed: yes, where: "deck p.3; concall Pos", kind: own, latest: {value: 71, period: "Q2FY27", base: "not stated on page", source: "deck p.3"}}
  - {id: grey_realisation, name_in_document: "Sales realisation, Grey Cement (Domestic) (Rs/t)", unit: "Rs/t", disclosed: yes, where: "deck p.21", kind: own, latest: {value: 5176, period: "Q2FY27", base: "domestic incl. ICL (restated)", source: "deck p.21 (Q2FY26 5,076; Q1FY27 5,218)"}}
  - {id: op_ebitda_ebitda_per_t, name_in_document: "Op. EBITDA per tonne (Rs)", unit: "Rs/t", disclosed: yes, where: "deck p.3", kind: own, latest: {value: 974, period: "Q2FY27", base: "not stated on page (deck p.3 header)", source: "deck p.3 (+Rs 60 YoY)"}}
  - {id: consolidated_operating_ebitda, name_in_document: "Operating EBITDA (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 3721, period: "Q2FY27", base: consolidated, source: "deck p.31 (standalone 3,304)"}}
  - {id: consolidated_pat, name_in_document: "PAT (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.22, p.31, p.32", kind: own, latest: {value: 1501, period: "Q2FY27", base: consolidated, source: "deck p.32 (standalone 1,332)"}}
  - {id: grey_fuel_cost_per_t, name_in_document: "Fuel cost (Rs/t), grey domestic", unit: "Rs/t", disclosed: yes, where: "deck p.25", kind: own, latest: {value: 1030, period: "Q2FY27", base: "domestic incl. ICL", source: "deck p.25 (Q2FY26 901; Q1FY27 918)"}}
  - {id: grey_power_cost_per_t, name_in_document: "Power cost (Rs/t), grey domestic", unit: "Rs/t", disclosed: yes, where: "deck p.26", kind: own, latest: {value: 337, period: "Q2FY27", base: "domestic incl. ICL", source: "deck p.26 (Q2FY26 382)"}}
  - {id: grey_logistics_cost_per_t, name_in_document: "Logistics cost (Rs/t), grey domestic", unit: "Rs/t", disclosed: yes, where: "deck p.23, p.24", kind: own, latest: {value: 1136, period: "Q2FY27", base: "domestic incl. ICL", source: "deck p.24 (Q2FY26 1,134; Q1FY27 1,151; Q2FY27 1,136); deck p.23 (1,136 cost indicator tile)"}}
  - {id: readymix_volume, name_in_document: "RMC volume (Mn m3)", unit: "Mn m3", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 4.65, period: "Q2FY27", base: "RMC segment", source: "deck p.12"}}
  - {id: consolidated_net_debt, name_in_document: "Net debt (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.33", kind: own, latest: {value: 23536, period: "30-Sep-26", base: consolidated, source: "deck p.33 (Mar-26 16,620; standalone Sep-26 21,305)"}}
  - {id: h1_operating_cash_flow, name_in_document: "Operating cash flow (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.34", kind: own, latest: {value: 6181, period: "H1FY27", base: consolidated, source: "deck p.34 (H1FY26 4,875)"}}
  - {id: green_power_mix, name_in_document: "Green power mix (% of total power)", unit: "%", disclosed: yes, where: "deck p.36; concall Pos", kind: own, latest: {value: 46.4, period: "H1FY27", base: "consolidated, H1FY27, unaudited (the ^Excluding ICL marker on p.36 sits on other rows, not on this line; base not confirmed)", source: "deck p.36 (concall Pos gives about 47%)"}}
  - {id: ubs_outlets, name_in_document: "UBS outlets", unit: "count", disclosed: yes, where: "deck p.9; concall Plan", kind: own, latest: {value: 6289, period: "Q2FY27", base: "n/a", source: "deck p.9 (concall Plan: about 6,500)"}}
guidance:
  - {item: "Capacity target 240 mtpa", status: given, value: "240 mtpa; organic growth beyond it in the next phase", source: "concall: Plan_ULTRACEMCO bullet 'on track to reach 240 million tons'; concall: Pos_ULTRACEMCO bullet 'Capacity expansion'"}
  - {item: "Capacity additions FY27 and FY28", status: given, value: "FY27 +16.3 mtpa; FY28 +29.8 mtpa (grey capacity path 213.1 then 242.9 mtpa)", source: "deck p.13, p.14"}
  - {item: "EBITDA per tonne exit-March 2028", status: given, value: "Rs 1,400/t, reaffirmed as achievable under business-as-usual conditions", source: "concall: Pos_ULTRACEMCO bullet 'Disciplined capital deployment'; concall: Plan_ULTRACEMCO bullet 'Rs 1,400'"}
  - {item: "EBITDA per tonne higher YoY in next two quarters", status: given, value: "expected higher YoY", source: "concall: Plan_ULTRACEMCO bullet 'EBITDA per ton remains higher year over year'"}
  - {item: "Fuel cost", status: given, value: "about INR 2.2 per kCal through Q3 and Q4 if conditions unchanged", source: "concall: Plan_ULTRACEMCO bullet 'Fuel cost is expected'"}
  - {item: "Net debt to EBITDA", status: given, value: "to fall below 1x by the end of March (year not stated in the text)", source: "concall: Plan_ULTRACEMCO bullet 'net debt to EBITDA'"}
  - {item: "Ultravolt capex", status: given, value: "Rs 1,800 cr plan; about Rs 1,100 cr spent; remainder over next two quarters; no board approval beyond Rs 1,800 cr", source: "concall: Plan_ULTRACEMCO bullets 'On Ultravolt' and 'wires and cables'; deck p.16"}
  - {item: "Ultravolt maturity and revenue", status: given, value: "mature performance in FY28; original Rs 10,000 cr revenue target set on Feb-2025 copper prices, may rise if copper stays high", source: "concall: Plan_ULTRACEMCO bullet 'The cables and wires business is expected to reach matured performance'"}
  - {item: "UBS retail network", status: given, value: "from about 6,500 to 10,000 stores in three years", source: "concall: Plan_ULTRACEMCO bullet 'UBS retail network'; concall: Pos_ULTRACEMCO bullet 'Cement channel expansion'"}
  - {item: "Trade mix", status: given, value: "trade ratio 65% to 67%", source: "concall: Plan_ULTRACEMCO bullet 'trade ratios'"}
  - {item: "Q3 run rate", status: given, value: "materially better entering Q3; further price improvement expected over next couple of months", source: "concall: Plan_ULTRACEMCO bullet 'run rate entering Q3'"}
  - {item: "North capacity expansion", status: given, value: "detailed plans to be announced before end of FY27", source: "concall: Plan_ULTRACEMCO bullet 'detailed capacity expansion plans in the North'"}
  - {item: "Industry demand", status: given, value: "industry growth about 8% in H1FY27 (Q1 6.5%, Q2 about 9%); management expects better from November", source: "concall: Plan_ULTRACEMCO bullet 'The cement industry is expected to deliver'"}
  - {item: "Green power and emissions", status: given, value: "85% green power by FY30 (target); Scope 1 CO2 462 kg/t FY32 target (H1FY27 534)", source: "deck p.36"}
  - {item: "Dividend, buyback, share count", status: not_in_this_document, value: null, source: "deck (whole); concall Pos, Neg, Plan read for it"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm, pe_on_5y_avg_eps]
  cross_check: [ev_per_tonne]
  not_used: ["pe_ltm alone (flatters at a margin peak)", "group multiple on Ultravolt (new wires and cables business, no earnings yet)"]
  reason: "Cement is a capacity-heavy commodity converter, so EV/EBITDA and P/E on average EPS smooth the margin cycle; capacity per tonne is a cross-check."
  follows: "infra/cement note section 4"
  sotp_parts:
    - {part: "Ultravolt (wires and cables, launched 3-Sep-26)", method: "capital spent at cost until earning", input: "capex about Rs 1,100 cr spent or committed against a Rs 1,800 cr plan (deck p.16)"}
  needs_input: ["ev_per_tonne: capacity not in valuation_inputs, metric not computed by code", "sotp_parts: Ultravolt revenue and EBITDA once reported"]
valuation_inputs:
  - {fact: "Grey domestic revenue Rs 18,603 cr in Q2FY27, +16.0% YoY (about 81% of consolidated; (d) 80.8%)", perimeter: "domestic incl. ICL, restated", period: "Q2FY27", source: "deck p.20"}
  - {fact: "Ready-mix revenue Rs 2,338 cr, +29.1% YoY (about 10.2%, (d) 10.2%)", perimeter: "RMC segment", period: "Q2FY27", source: "deck p.20"}
  - {fact: "Overseas (grey and white) revenue Rs 1,302 cr, +27.2% YoY (about 5.7%, (d) 5.7%)", perimeter: "overseas", period: "Q2FY27", source: "deck p.20"}
  - {fact: "Ultravolt capex: about Rs 1,100 cr spent or committed (deck) / spent (concall) against a Rs 1,800 cr plan; no revenue figure in the documents read", perimeter: "Ultravolt", period: "till Sep-26", source: "deck p.16; concall: Plan_ULTRACEMCO bullet 'On Ultravolt'"}
  - {fact: "Consolidated net debt Rs 23,536 cr at 30-Sep-26 (gross debt 28,411 less treasury surplus 4,875); Mar-26 consolidated 16,620", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.33"}
  - {fact: "Standalone net debt Rs 21,305 cr at 30-Sep-26 (gross 24,756 less treasury 3,452)", balance_sheet_date: "30-Sep-26", base: standalone, source: "deck p.33"}
  - {fact: "Shareholders' funds (incl. minority) Rs 77,702 cr consolidated, Rs 71,186 cr standalone; non-current investments Rs 1,779 cr consolidated, Rs 12,567 cr standalone", balance_sheet_date: "30-Sep-26", source: "deck p.33"}
  - {fact: "Share count and market cap: not in the documents read", share_count: "not_in_this_document", source: "deck (whole); concall read"}
  - {fact: "Consolidated PAT Rs 1,501 cr in Q2FY27; H1FY27 operating cash flow Rs 6,181 cr; H1FY27 free cash flow to equity Rs 388 cr", base: consolidated, source: "deck p.31, p.34"}
  - {fact: "Broker target price: no broker report in the pack", source: "not in pack"}
break_signals:
  - {signal: "Grey realisation down QoQ: Rs 5,176/t in Q2FY27 vs Rs 5,218/t in Q1FY27 (d) -0.8%; YoY +2% (Rs 5,076)", source: "deck p.21"}
  - {signal: "Grey fuel cost Rs 1,030/t, +14% YoY (d) 1,030/901 and +12% QoQ (d) 1,030/918", source: "deck p.25"}
  - {signal: "Consolidated net debt up from Rs 16,620 cr (Mar-26) to Rs 23,536 cr (Sep-26), (d) +41.6%", source: "deck p.33"}
  - {signal: "Free cash flow to equity H1FY27 Rs 388 cr vs Rs 599 cr in H1FY26, with capex and investments Rs 5,882 cr", source: "deck p.34"}
  - {signal: "Ultravolt execution: production not ramping as fast as distribution; stock-outs already happened; company declined to say whether it has low-cost fuel or polymer contracts", source: "concall: Neg_ULTRACEMCO bullet 'Operational bottlenecks'"}
  - {signal: "East region capacity utilisation around 60% after floods and rain; rural demand may soften after a weak monsoon and drought pockets", source: "concall: Neg_ULTRACEMCO bullet 'Fuel and input cost inflation'; concall: Plan_ULTRACEMCO bullet 'Rural demand is expected to soften'"}
web_facts: []
flags: []
```

## B. KPI values for ULTRACEMCO (`cycles/2026Q4/data/kpi/kpi_values.csv`, 51 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 23295 | 19607 (Q2 FY26) | 24648 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 3719 | 3089 (Q2 FY26) | 5015 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 16 | 16 (Q2 FY26) | 20 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 105 | 174 (Q2 FY26) | 118 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 552 | 459 (Q2 FY26) | 453 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 1213 | 1148 (Q2 FY26) | 1201 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 2059 | 1656 (Q2 FY26) | 3480 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 1501 | 1238 (Q2 FY26) | 2604 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 50.69 | 41.79 (Q2 FY26) | 88.21 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 299.66 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 23755.1 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 5389.49 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 8801.21 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 58.6028 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| consolidated_volume |  | Q2FY27 | 38.22 | 33.9 (Q2 FY26; p.3) | not disclosed |  | MnT | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-19 | extract | ok | Consolidated sales volume; +12.9% YoY; py from p3 Volume MnT 33.9 to 38.2 (Q2 FY26 to Q2 FY27); Q1 FY27 consolidated volume not printed; sea |
| grey_domestic_volume |  | Q2FY27 | 35.94 | not disclosed | not disclosed |  | MnT | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-19 | extract | ok | Grey cement domestic volume; +13.8% YoY; Q2 FY26 and Q1 FY27 grey domestic volume not printed (p10 gives 13.8 percent growth only); searched |
| capacity_utilisation | yes | Q2FY27 | 71% | 66% (Q2 FY26; concall/Q2FY27/OverallSummary_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba39529.txt) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | extract | ok | Capacity utilisation; 66% a year earlier per call summary; py from concall summary: utilization improved to 71 percent from 66 percent a yea |
| grey_realisation |  | Q2FY27 | 5,176 | 5,076 (Q2 FY26; p.21) | 5,218 (Q1 FY27; p.21) |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-19 | extract | ok | Grey domestic realisation; prior year restated to include ICL; +2% YoY; Chart labels Q2FY26 Q1FY27 Q2FY27 with values 5,076 5,218 5,176; las |
| op_ebitda_ebitda_per_t |  | Q2FY27 | 974 | not disclosed | not disclosed |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | extract | ok | Op. EBITDA per tonne; +Rs 60 YoY (deck p.3); Year-ago and prior-quarter Op EBITDA per tonne not printed (p3 gives Rs 974 and plus Rs 60 chan |
| consolidated_operating_ebitda |  | Q2FY27 | 3,721 | 3,094 (Q2 FY26; p.31) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.31 | 2026-10-19 | extract | ok | Operating EBITDA, consolidated Q2FY27 (standalone 3,304); py from p31 consolidated Operating EBITDA column Q2FY26; Q1 FY27 operating EBITDA  |
| consolidated_pat |  | Q2FY27 | 1,501 | 1,238 (Q2 FY26; p.32) | 2,604 (Q1 FY27; p.22) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.32 | 2026-10-19 | extract | ok | PAT, consolidated Q2FY27; +21.3% YoY; py from p32 PAT row consolidated Q2FY26; pq from p22 PAT chart labelled Q1FY27 (values 1,238 2,604 1,5 |
| grey_fuel_cost_per_t |  | Q2FY27 | 1,030 | 901 (Q2 FY26; p.25) | 918 (Q1 FY27; p.25) |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-19 | extract | ok | Grey domestic fuel cost; slide footnote says domestic operations incl. ICL; +14% YoY; Chart labels Q2FY26 Q1FY27 Q2FY27 with values 901 918  |
| grey_power_cost_per_t |  | Q2FY27 | 337 | 382 (Q2 FY26; p.26) | not disclosed |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.26 | 2026-10-19 | extract | ok | Grey domestic power cost; slide footnote says domestic incl. ICL; prior year 382; py from p26 Power cost Rs per t Q2FY26 382; power cost tab |
| grey_logistics_cost_per_t |  | Q2FY27 | 1,136 | 1,134 (Q2 FY26; p.24) | 1,151 (Q1 FY27; p.24) |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.24 | 2026-10-19 | extract | ok | Grey domestic logistics cost; slide footnote says domestic incl. ICL; +0.1% YoY; Chart labels Q2FY26 Q1FY27 Q2FY27 with values 1,134 1,151 1 |
| readymix_volume |  | Q2FY27 | 4.65 | not disclosed | not disclosed |  | Mn m3 | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-19 | extract | ok | RMC volume, RMC segment; 485 plants; Year-ago and prior-quarter RMC volume not printed (p12 gives percentage growth only); searched deck and |
| consolidated_net_debt |  | 30-Sep-26 | 23,536 | not disclosed | not disclosed | 16,620 (March 2026; p.33) | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.33 | 2026-10-19 | extract | ok | Net debt, consolidated, Sep-26 (standalone 21,305); Sep 2025 and Jun 2026 net debt not printed; p33 gives 31-Mar-26 consolidated net debt 16 |
| h1_operating_cash_flow |  | H1FY27 | 6,181 | 4,875 (H1 FY26; p.34) |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.34 | 2026-10-19 | extract | ok | Operating cash flow H1 FY27 (H1 FY26 4,875); unaudited per deck; py from p34 consolidated cash flow Operating cash flow H1FY26; pq not defin |
| green_power_mix |  | H1FY27 | 46.4% | not disclosed |  | not disclosed | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.36 | 2026-10-19 | extract | ok | Green power mix, unaudited; the ^ excluding-ICL footnote sits on the Climate and Energy heading; base not confirmed; H1 FY26 green power mix |
| ubs_outlets |  | Q2FY27 | 6,289 | not disclosed | not disclosed | not disclosed | count | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-19 | extract | ok | UBS outlets; +24% YoY; call Plan file says about 6,500 stores (no page); Year-ago and prior-quarter UBS outlet count not printed (p9 gives 2 |
| sales_volume | yes | Q2FY27 | 12.9% | not disclosed | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-19 | extract | ok | Consolidated volume growth YoY; grey domestic +13.8%; call summary gives industry growth about 10% (no page); Current value 12.9 percent is  |
| ebitda_per_tonne | yes | Q2FY27 | 974 | not disclosed | not disclosed |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.3 | 2026-10-19 | extract | ok | Copied from K05; +Rs 60 YoY; call reaffirms Rs 1,400 exit-March 2028 target (no page); Year-ago and prior-quarter EBITDA per tonne not print |
| realisation_cost_per_tonne | yes | Q2FY27 | 5,176 | 5,076 (Q2 FY26; p.21) | 5,218 (Q1 FY27; p.21) |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-19 | extract | ok | Realisation, grey domestic; fuel 1,030 (p.25) and power 337 (p.26) Rs/t are the cost lines; Same grey realisation line on p21 (Q2FY26 5,076  |
| capacity_additions | yes | Q2FY27 | 4.6 | not disclosed | not disclosed |  | mtpa | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-19 | extract | ok | Grey capacity commissioned in Q2; total 210.1 mtpa (p.3); FY27 plan 16.3 mtpa (p.14); Year-ago and prior-quarter capacity additions not prin |
| net_debt | yes | Q2FY27 | 23,536 | not disclosed | not disclosed | 16,620 (March 2026; p.33) | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.33 | 2026-10-19 | extract | ok | Net debt consolidated at 30 Sep 2026; Mar-26 consolidated 16,620; FY-end DB figure not in pack; Sep 2025 and Jun 2026 net debt not printed;  |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_capacity_target_240_mtpa | on track to reach 240 million tons of capacity as planned |  | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Capacity target; company also signals growth beyond 240 mtpa |
| guidance_capacity_additions_fy27_and_fy28 | Capacity addition FY27 16.3 mtpa; plan for FY28 29.8 mtpa | FY27 and FY28 | screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-19 | ok | Capacity roadmap slide; deck p.13 shows FY28E grey capacity 242.9 mtpa |
| guidance_ebitda_per_tonne_exit_march_2028 | INR 1,400 EBITDA per ton exit-March 2028 target | exit-March 2028 | concall/Q2FY27/Pos_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba3952 | 2026-10-27 | ok | Reaffirmed on call; plan file says achievable under business-as-usual conditions |
| guidance_ebitda_per_tonne_higher_yoy_in_next_two_ | EBITDA per ton remains higher year over year | next two quarters | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Attributed to recent September and October price increases; no number |
| guidance_fuel_cost | Fuel cost is expected to remain around INR 2.2 per kCal | through 3Q and 4Q | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Deck p.25 shows Q2 fuel rate 2.09 Rs per '000 kcal (different measure, not used) |
| guidance_net_debt_to_ebitda | net debt to EBITDA expected to fall below 1x by the end of March | end of March | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Leverage path; year not printed |
| guidance_ultravolt_capex | about INR 1,100 crore of the planned INR 1,800 crore investment already spent; remaining spend over the next two quarters | next two quarters | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Ultravolt capex; deck p.16 prints Rs 1,100 cr committed or spent |
| guidance_ultravolt_maturity_and_revenue | The cables and wires business is expected to reach matured performance in fiscal 2028 | fiscal 2028 | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Original INR 10,000 cr revenue target based on Feb 2025 copper prices; no revised number |
| guidance_ubs_retail_network | expand it to 10,000 stores over the next three years | next three years | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | UBS retail network about 6,500 outlets today |
| guidance_trade_mix | trade ratios to remain in the 65% to 67% range |  | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Trade mix view as volumes rise |
| guidance_q3_run_rate | run rate entering Q3 to be materially better | Q3 | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Run-rate statement, no number |
| guidance_north_capacity_expansion | detailed capacity expansion plans in the North will be announced before the end of the financial year | before the end of the financia | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | No number yet |
| guidance_industry_demand | The cement industry is expected to deliver around 8% first-half growth | first half | concall/Q2FY27/Plan_ULTRACEMCO_Q2FY27_6ae16e9961c4c8ff4ba395 | 2026-10-27 | ok | Industry growth view; call gives Q1 6.5% and Q2 around 9% |
| guidance_green_power_and_emissions | Green Power 85% FY30 target | FY30 | screener/Q2FY27/ppt_Oct_2026.txt: p.36 | 2026-10-19 | ok | ESG target as printed; deck p.36 also prints 462 next to a FY32 target label; green power mix 46.4% in H1 FY27 |
| guidance_dividend_buyback_share_count | not given |  |  | 2026-10-19 | not_disclosed | searched deck and concall: no dividend, buyback or share-count guidance |

**Profile may be stale** (fetch agent, 2026-10-19): Ultravolt wires and cables business launched 3 Sep 2026 with a Rs 1,800 cr capex plan; no form K line covers it (source screener/Q2FY27/ppt_Oct_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['ev_ebitda_ttm', 'pe_on_5y_avg_eps']; cross-check: ['ev_per_tonne']; not used: ['pe_ltm alone (flatters at a margin peak)', 'group multiple on Ultravolt (new wires and cables business, no earnings yet)']
- reason: Cement is a capacity-heavy commodity converter, so EV/EBITDA and P/E on average EPS smooth the margin cycle; capacity per tonne is a cross-check.; follows: infra/cement note section 4; needs input: ['ev_per_tonne: capacity not in valuation_inputs, metric not computed by code', 'sotp_parts: Ultravolt revenue and EBITDA once reported']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 376902.6 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 17442.3 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 5389.49 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 18244.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/ULTRACEMCO/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 394344.9 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 21.62 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 42.824 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 55.47 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 231.0622 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.297 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 231.0622 (DB freeze 2026-12-04) |
| pb | 4.9189 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 1.96 | % | ok | screener | stocks/ULTRACEMCO/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 376,903 cr; rank (trading universe) 24; GICS Construction Materials; last results 2026-10-19.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 52,599 cr | 8,867 cr | 16.9 | 7,184 cr | 248.89 | 15.2 | 0.24 | 9,283 cr | 3,670 cr |
| 2023 | 63,239 cr | 7,732 cr | 12.2 | 5,064 cr | 175.53 | 9.7 | 0.20 | 9,069 cr | 2,868 cr |
| 2024 | 70,908 cr | 9,750 cr | 13.8 | 7,005 cr | 244.71 | 12.2 | 0.19 | 10,898 cr | 1,892 cr |
| 2025 | 75,955 cr | 8,458 cr | 11.1 | 6,039 cr | 206.25 | 9.2 | 0.34 | 11,339 cr | 2,209 cr |
| 2026 | 88,512 cr | 12,226 cr | 13.8 | 8,166 cr | 279.93 | 11.1 | 0.31 | 15,316 cr | 5,638 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 8,801 cr; 1y / 3y TTM NI CAGR 28.113 / 15.622; quality comment: valid data
- Net debt Rs 17,442 cr at 31-Mar-26 (total debt 23,755 - cash 6,313, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 5,389 cr at 30-Sep-26; gross debt FY21 21,719, FY22 11,927, FY23 11,058, FY24 11,403, FY25 24,102, FY26 23,755. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.92; P/E 42.8; fwd P/E 1y / 2y 40.4 / 32.6
- P/E on 5y avg EPS 55.5x vs trailing P/E 42.8x; LTM EPS / 5y avg 1.30 (EPS FY22-26 [248.89, 175.53, 244.71, 206.25, 279.93]; LTM 299.7; rebal_data_bank 04-Dec-26). Sub-sector opt-in metric; context, not a mark.
- Estimates: FY1 revenue growth 15.784; FY1 / FY2 EPS growth 5.935 / 31.067
- Price: close 12,817.00; change 1m / 3m / 6m / 1y 16.0% / 12.4% / 15.5% / 10.5%; distance from 52-week high -2.2%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 58.60% (-0.83 pp), MF 16.44% (0.43 pp), FII 12.22% (-0.16 pp), pledged n/a%
- Street: 36 recommendations, buy ratio 0.861111111111111 (3m ago 0.864864864864865)
- Quant percentiles: quality 56.5345, STG 58.147, LTG 30.4606, value 57.478, RS 1y 60.4688, momentum 78.3383; bottom-quintile: none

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0316 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0645 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 16.4352 | >= 2.5 |
| default probability (SDP) | 0.0323 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 316.7582 cr/day; % days 98.3051; one-mil % 0.0316; max 0.0645.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ULTRACEMCO/quarterly.csv` <- https://www.screener.in/company/ULTRACEMCO/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 1 of 8** Mar 2025: screener 2475 vs workbook 2052.97

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 16294.0 | 2.0 | 2026.0 | 12.0 | 226.0 | 879.0 | 708.0 | 24.34 |
| Dec 2024 | 17779.0 | 6.0 | 2893.0 | 16.0 | 247.0 | 1691.0 | 1363.0 | 47.09 |
| Mar 2025 | 23063.0 | 13.0 | 4608.0 | 20.0 | 93.0 | 3101.0 | 2475.0 | 84.23 |
| Jun 2025 | 21275.0 | 13.0 | 4406.0 | 21.0 | 142.0 | 3008.0 | 2221.0 | 75.54 |
| Sep 2025 | 19607.0 | 20.0 | 3089.0 | 16.0 | 174.0 | 1656.0 | 1238.0 | 41.79 |
| Dec 2025 | 21830.0 | 23.0 | 3911.0 | 18.0 | 46.0 | 2283.0 | 1729.0 | 58.55 |
| Mar 2026 | 25799.0 | 12.0 | 5599.0 | 22.0 | 77.0 | 3981.0 | 3000.0 | 101.22 |
| Jun 2026 | 24648.0 | 16.0 | 5015.0 | 20.0 | 118.0 | 3480.0 | 2604.0 | 88.21 |
| Sep 2026 | 23295.0 | 19.0 | 3719.0 | 16.0 | 105.0 | 2059.0 | 1501.0 | 50.69 |

## 3. Return since the last rebalance

- infra: 13.4% (2026-09-16 -> 2026-12-03); vs benchmark 6.7 pp; contribution 1.19 pp; sub-sector -6.3 pp; stock-specific 13.0 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ULTRACEMCO/Q2FY27/`)

Call: 2026-10-27; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87124.pdf

**Summary**

Management framed the quarter as one of strong volume-led momentum tempered by cost pressure, with the company outgrowing the market while absorbing higher fuel expenses. Consolidated volumes rose 13.8%, ahead of estimated industry growth of around 10%, and capacity utilization improved to 71% from 66% a year earlier, with the South leading on pricing, volumes, and utilization. Net profit increased 21% despite elevated input costs, helped by lower fixed costs per ton and better operating leverage. At the same time, management pointed to a meaningful margin headwind from fuel inflation, citing pet coke at about $180 and fuel cost rising from INR 45 to INR 51.5 per bag, though they said energy costs near INR 2.2 per kcal should hold if conditions stay unchanged. Pricing strengthened late in the quarter, with October increases continuing and most benefits expected to flow into Q3. Management also highlighted ongoing capacity additions, green power availability, and an accelerating Ultravolt launch, while saying demand should strengthen from mid-November and remain supported by housing, infrastructure, and private capex.

**Positives**

- **Pricing improvement and margin recovery**: UltraTech saw cement prices stabilize through the quarter and then improve sharply in the second half of September, with trade prices up 7% to 10% per bag month on month in some periods and exit pricing about 3% above the Q1 average. Spot realizations were later described as roughly 5% above the Q2 average, suggesting a firmer pricing backdrop going into Q3 and beyond. Management indicated that the benefit from these price increases should flow more fully into Q3 and help protect or improve EBITDA per ton over the next two quarters, supporting margin expansion even as input costs remain elevated.
- **Strong operating leverage and volume outperformance**: The company delivered improved operating performance despite higher fuel and raw material costs, supported by higher capacity utilization on a larger base, stable or better realizations, and efficiency gains. Demand growth of 13.8% exceeded estimated industry growth of around 10%, indicating share gains and stronger market presence, while fixed costs per ton fell 6% year on year as absolute fixed costs rose only 4% versus volume growth of 13.8%. Capacity utilization improved to 71% from 66% last year, and management noted that volumes could have been even higher if additional capacity had been available, underscoring operating leverage and room for further earnings improvement as scale builds.
- **Regional strength led by the South and improving broad-based demand**: The South emerged as the strongest market, with management describing the region as transforming and highlighting strong momentum in prices, volumes, and capacity utilization. South India capacity was described as fully sold out, with volume growth of 15% to 20% on a large capacity base, improving pricing, and declining costs supporting profitability. More broadly, demand held up across regions despite monsoon disruption, with the North growing more than 20%, the West improving meaningfully, and retail housing demand remaining resilient, reinforcing a constructive demand mix across the business.
- **Industry demand resilience and favorable medium-term outlook**: Management remained constructive on cement demand despite a weak monsoon and localized disruptions, pointing to industry growth of about 8% in the first half and expectations for stronger performance from November onward. The company believes demand should remain robust through March 2029, supported by urban housing, infrastructure spending, private-sector capex, semiconductor investment, and data center buildouts. A large national project pipeline of around 100 announcements worth roughly INR 13.4 lakh crores by early September, including highways, metros, industrial parks, power projects, and data centers, provides a strong medium-term demand backdrop.
- **Capacity expansion and sustainability-led strengthening of the core business**: UltraTech continued to expand its cement platform, commissioning 4.6 million tons of capacity in September and lifting domestic capacity to 204.7 million tons, including greenfield and debottlenecking additions. The company also added 116 MW of renewable power and 10 MW of waste heat recovery capacity, with 47% of power needs met from non-fossil sources and thermal substitution rising to about 7.2%. Management reiterated confidence in reaching 240 million tons of capacity as planned, while also signaling an organic growth phase beyond that milestone, supported by disciplined execution and ongoing modernization of the core business.
- **Cement channel expansion and retail franchise strength**: The UBS retail network continues to be a meaningful competitive advantage, contributing more than 25% of trade sales and expanding from about 6,500 stores toward a target of 10,000 stores over the next three years. Management highlighted that the network is already a major sales channel and still has room to grow, which should support distribution reach and future volume growth. The broader trade mix has remained stable, indicating that housing-linked retail demand is still holding its share even as industrial volumes grow faster.
- **Ultravolt launch and accelerated scale-up in wires and cables**: UltraTech’s new Ultravolt business has moved quickly from launch to commercial operations, with production and sales already underway for house wire, panel wire, and multicore cable. Customer response has been described as phenomenal, prompting management to accelerate the rollout faster than initially planned. Channel traction has been strong, with more than 1,500 dealers signed up and retail reach exceeding 80,000 points, while distribution coverage has expanded to around 15,000 pin codes, positioning the business for faster growth from its early-stage base.
- **Differentiated product positioning in wires and cables**: The wires business is being positioned around product differentiation rather than discounting, with Class 5 insulation and e-beam technology cited as unique offerings that are not widely available in the market. Management said pricing is broadly at market parity, which suggests the business is building scale without sacrificing pricing discipline. This premium positioning should help support brand strength, customer adoption, and future margin potential as the category matures.
- **Disciplined capital deployment and future profitability catalysts**: Management emphasized a structured approach to growth, with the wires and cables business already ranking number two in installed capacity without requiring further investment beyond the current INR 1,800 crore plan. About INR 1,100 crore has already been spent or committed, and the company expects operating leverage to improve as fixed costs reverse and the business scales. In cement, management also pointed to major kiln shutdowns, WHRS cooler additions, preheater upgrades, and India Cements refurbishment as catalysts that should lift cost efficiency and support a stronger January-March 2028 quarter, while reaffirming the INR 1,400 EBITDA per ton exit-March 2028 target.

**Negatives**

- **Fuel and input cost inflation from geopolitical and supply-side pressures**: The quarter was negatively affected by abnormal weather patterns, including a weak monsoon in some regions and torrential rains or flooding in the East, which disrupted construction activity and reduced volumes and prices there. East-region capacity utilization was left around 60%, showing that local weather disruption materially impaired operations. Management also noted that an unusually weak monsoon created drought pockets in parts of the country, which could weaken rural demand with a lag, especially through farm-income pressure and softer rural housing activity. Although broader demand remained resilient, weather-related volatility remains a recurring downside risk to regional volume growth and price realization.
- **Persistent demand disruption from monsoon variability and regional weather shocks**: The quarter was negatively affected by abnormal weather patterns, including a weak monsoon in some regions and torrential rains or flooding in the East, which disrupted construction activity and reduced volumes and prices there. East-region capacity utilization was left around 60%, showing that local weather disruption materially impaired operations. Management also noted that an unusually weak monsoon created drought pockets in parts of the country, which could weaken rural demand with a lag, especially through farm-income pressure and softer rural housing activity. Although broader demand remained resilient, weather-related volatility remains a clear downside risk to regional volume growth and price realization.
- **Operational bottlenecks and visibility limits in growth initiatives**: A separate negative theme is that execution is not fully keeping pace with growth ambitions. Management said production is not ramping up quickly enough to match the expanded distribution footprint in the new business, and this has already caused stock-out situations. In addition, the company declined to disclose whether it has low-cost fuel or polymer contracts, which limits visibility into near-term cost positioning versus peers. While the business is scaling rapidly and broader capacity additions continue, these comments point to execution constraints, limited transparency on cost advantage, and a risk that near-term demand cannot be fully monetized.

**Plans / guidance**

- {'planned_action': 'Management expects the run rate entering Q3 to be materially better and sees further cement price improvement over the next couple of months as the industry passes through cost increases; October price increases are expected to flow through more fully in Q3 because festive weeks may slow near-term absorption.'}
- {'planned_action': 'Management expects September volumes and continuing price increases to support improving near-term performance into the next quarter, while strong central government capex and improving project awards should support demand in coming quarters.'}
- {'planned_action': 'Additional capacity is expected to come on stream soon, and management sees room to capture further demand once that capacity becomes available.'}
- {'planned_action': 'The company views the current project pipeline as a future demand driver, with around 100 announcements totaling roughly INR 13.4 lakh crores by early September, and expects multiple projects to lift capacity utilization in the Eastern corridor, including in Bihar and West Bengal.'}
- {'planned_action': 'Management expects industry demand to remain strong and believes UltraTech can outgrow the market, supported by capacity additions and a wider market reach.'}
- {'planned_action': 'Rural demand is expected to soften in some areas, while urban housing, infrastructure and private-sector capex should continue growing strongly, supported by non-crop rural activity and prior years of good monsoons as a cushion.'}
- {'planned_action': 'The company said it is on track to reach 240 million tons of capacity as planned and also reiterated confidence in moving beyond that level in the next phase of growth.'}
- {'planned_action': 'On Ultravolt, about INR 1,100 crore of the planned INR 1,800 crore investment has already been spent, with the remaining spend expected over the next two quarters, and management plans to stabilize the network through better fill rates, replenishment, credit discipline and tracking of secondary sales as the dealer base expands.'}
- {'planned_action': 'Management plans to scale Ultravolt faster than originally planned in response to phenomenal market traction, while keeping the business focused on wire-related products and immediate adjacent development of PVC conduit rather than entering fans, tube lights, bulbs or other appliances.'}
- {'planned_action': 'The wires and cables business remains in a build-out phase, with management targeting eventual ramp-up to double output, no board approval beyond INR 1,800 crores of capex, and mature performance expected in fiscal 2028.'}
- {'planned_action': 'Management expects the second half to benefit from a better price run rate, additional capacity and an improving cost structure as scale increases, and believes UltraTech can manage cost pressures better than peers.'}
- {'planned_action': 'The company expects recent September and October price increases to help absorb costs so that EBITDA per ton remains higher year over year in the next two quarters.'}
- {'planned_action': 'Fuel cost is expected to remain around INR 2.2 per kCal through 3Q and 4Q, while management also expects spot realizations to stay about 5% above the Q2 average.'}
- {'planned_action': 'The company plans to keep leverage on a downward path, with net debt to EBITDA expected to fall below 1x by the end of March.'}
- {'planned_action': 'Management expects operating leverage to improve next quarter as fixed-cost absorption reverses.'}
- {'planned_action': 'The company expects trade ratios to remain in the 65% to 67% range even as volumes rise, reflecting sustained retail and housing demand.'}
- {'planned_action': 'Management expects cement demand to remain very strong through March 2029, supported by data center buildouts, private sector capex, industry capacity expansion, semiconductor investments and continued urban housing growth.'}
- {'planned_action': 'Urban real estate and infrastructure demand are expected to remain strong, with land buying by developers in 2025 about 1.5x 2024 levels, around eight announced metro extensions, and particularly robust cement consumption in Mumbai.'}
- {'planned_action': 'Rural demand faces pressure from a weaker monsoon and inflation, but management said about 40% of rural markets are no longer dependent on agriculture and that potential MGNREGA programs could improve rural cash flows.'}
- {'planned_action': 'The cement industry is expected to deliver around 8% first-half growth, with first-quarter growth at 6.5% and second-quarter growth around 9%, and management expects the industry to perform even better from November onward.'}

**Delivered this quarter (executed actions)**

- UltraTech reported improved operating performance despite higher costs, supported by higher capacity utilization on a stronger base, stable or better realizations, efficiency gains, and a 21% increase in net profit.
- Prices turned firmly higher in the second half of September, with trade prices up 7 to 10 per bag month-on-month, non-trade prices increasing even more, and September exiting about 3% above the Q1 average; trade prices rose sharply in the second half of September while the quarter average was held back by a weak August.
- Fuel and raw material costs increased quarter-on-quarter, with fuel expense rising from INR 45 to INR 51.5 per bag and fuel rates reaching about INR 2.09 per kcal, reflecting West Asia-related cost pressure.
- Other fixed costs per ton were 6% lower year on year despite new capacity, as absolute fixed costs rose only 4% versus volume growth of 13.8%, demonstrating operating leverage.
- Demand growth remained strong at 13.8%, above the estimated industry growth of about 10%, with regional growth led by the North and solid contributions from the South, West, Central, and East; industry cement demand is estimated to grow close to 10% year on year, while company volume growth of 13.8% outpaced the market, with North growing more than 20%, South 15% to 20%, East around 5%, West close to 10%, and Central about 10%.
- Capacity utilization reached 71% versus 66% last year, with North and South above 70%, West near 70%, and Central and East around 60% due to prolonged monsoons; management said additional capacity would have enabled more sales.
- A new greenfield cement capacity was commissioned in the Southern markets, where demand and prices are improving.
- UltraTech has reduced its dependence on pet coke to about 25% of its overall fuel mix as part of its response to the elevated fuel-cost environment.
- The company commissioned 4.6 million tons of capacity in September, increasing domestic cement capacity to 204.7 million tons, including 3.6 million tons of greenfield capacity at Petnikota and 1 million ton from debottlenecking at three units.
- The quarter included 116 MW of renewable power and 10 MW of waste heat recovery additions, with the green power index rising further as 47% of power needs were met from non-fossil fuel sources, and AFR systems were commissioned at two plants, taking the thermal substitution rate to about 7.2%.
- UltraTech said it has achieved 2 gigawatts of green power for captive consumption and commissioned AFR systems at two plants, increasing its thermal substitution rate to about 7.2%.
- Ultravolt, the company's wires and cables business, was launched on 3 September and is already in commercial operations, with production and sales underway for house wire, panel wire and multicore cable.
- Ultravolt has rapidly built channel traction, with more than 1,500 UltraTech UBS partners signed up as dealers and retail reach exceeding 80,000 points.
- The company has put in place the core supply chain for the new business, including a mother plant at Jhagadia, one main warehouse, five regional distribution centres and about 16 branch warehouses.
- The wires business is being positioned around differentiated products rather than price cuts, with Class 5 insulation material and e-beam technology seen as premium offerings that are not widely available in the market, while pricing remains at market parity overall.
- The Tamil Nadu levy has already been recognized in the accounts, with management stating there will be no reversal and no further incremental cost from the effective date onward.
- Higher interest costs were linked to INR 5,000 crore of NCDs raised at 7.25% for two months, with management saying the borrowing decision was advantageous in hindsight.
- The company has spent and committed INR 1,100 crores so far in the wires and cables division, within the planned INR 1,800 crore capex, and the business remains in build mode with capacity already sufficient to make it number two in the market on installed capacity.
- Cables and wires will be reported in standalone financials from the next quarter, with management clarifying that the business is a division and remains part of the company’s financials.
- Capex in the wires and cables division has reached INR 1,100 crores to date, including commitments, and machinery is still being delivered to support ramp-up.
- ... more in `stocks/ULTRACEMCO/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident but pragmatic tone, saying Q1 FY27 was its strongest first quarter ever across volumes, revenue, EBITDA and profit, even after a sharp imported fuel shock. Domestic grey cement volumes rose 13.1% year over year, capacity utilisation improved to 81%, and operating EBITDA per ton stayed above INR1,200, helped by structural buffers such as renewable power, efficiency gains and better logistics. Brand conversion from Kesoram and India Cements was highlighted as supporting premium realisation, higher-priced trade mix and market share gains, while demand was described as healthy across infrastructure, housing and urban real estate. Pricing also remained constructive, with all-India exit prices improving through June and management seeking further improvement, though without firm guidance. At the same time, it flagged that Q2 FY27 could look softer because of monsoon slowdown, maintenance and war-related fuel costs, with sequential pressure of INR130 to INR140 per ton expected. Management said it remains focused on aggressive capacity expansion, India Cements turnaround efforts and the scheduled wires-and-cables launch in Q3 FY27.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: Cement and building materials

**MGS (management narrative): 8** (previous 8)
- Volumes grew 13.8% YoY vs estimated industry ~10%, indicating share gains and outperformance
- Capacity utilization improved to 71% (from 66% YoY) with South fully sold out, highlighting operating leverage and demand depth
- Commissioned 4.6 MT in September (3.6 MT greenfield + 1 MT debottlenecking), taking domestic capacity to 204.7 MT — a delivered step in the expansion plan
- Pricing turned up sharply late-September: trade prices up 7–10 per bag MoM; exit pricing ~3% above Q1 average and spot realizations ~5% above Q2 average, with October hikes expected to flow through in Q3
- Strengthened cost/energy platform: added 116 MW renewable + 10 MW WHRS; 47% of power from non‑fossil and TSR ~7.2%, supporting margins as volumes scale
- New Ultravolt wires & cables business launched and already commercial with >1,500 dealers, >80,000 retail points and ~15,000 pin codes covered; rollout being accelerated
- Medium-term growth reiterated: on track to 240 MT capacity and INR 1,400 EBITDA/ton exit-March 2028 target; leverage expected to fall below 1x by March

**RSS (risks from the call): 7** (previous 6)
- Input/fuel inflation acknowledged: fuel cost rose from INR 45 to INR 51.5 per bag; pet coke around $180/ton; energy cost ~INR 2.09 per kcal, creating margin headwinds
- Weather-driven disruption: weak monsoon and flooding in the East left regional utilization ~60%, and management cautioned drought pockets could pressure rural demand
- Execution bottlenecks in new business: production ramp not matching distribution footprint, causing stock-outs; limited disclosure on low-cost fuel/polymer contracts reduces near-term cost visibility
- Mitigations articulated: pet coke dependence reduced to ~25%; 116 MW renewable + 10 MW WHRS added; 47% power from non‑fossil and AFR TSR ~7.2%; management expects ~INR 2.2 per kcal energy cost to hold in H2
- Pricing actions underway (late-September and October) expected to offset costs and keep EBITDA/ton higher YoY over the next two quarters
- No legal/regulatory enforcement or governance issues acknowledged; Tamil Nadu levy already recognized with no further incremental cost; leverage targeted <1x by March

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers reiterate Buy with specific upside: Axis TP Rs 13,250 (+24% vs CMP Rs 10,650) and PL TP Rs 14,623 (vs CMP Rs 10,650), anchoring conviction to outer-year EBITDA and expansion plans
- Named, time-bound capacity catalysts corroborated across brokers: 4.6mt commissioned in September; domestic capacity at ~204.7mt en route to 240mt with further additions through FY27–FY28
- Explicit margin/cost levers: premiumisation (premium cement ~37% of sales), higher blending, green energy/AFR and targeted per‑tonne cost‑reduction; Axis cites an EBITDA/tonne target by Mar’28
- ICEM (India Cements) turnaround cited as company-specific driver with unit metrics (ICEM EBITDA/t ~INR511; volume +16% YoY), supporting consolidated earnings recovery
- Balance-sheet catalyst articulated: guidance to delever to sub‑1x net debt/EBITDA over the coming year if cash generation tracks, reinforcing thesis beyond generic sector optimism

**BRS (brokers' risks): 7** (previous 8)
- Worst risk flagged is pricing pass-through under elevated costs: brokers warn that if cement price recovery/hikes do not sustain, margins and cash flow will remain pressured despite volume growth
- Input cost inflation is quantified and persistent: fuel cost per bag up from INR45 to INR51.5; petcoke at USD170–180/t; P&F and freight inflation compressing EBITDA/t to ~INR974
- Execution risk on capacity commissioning/debottlenecking could delay capacity-led earnings benefits (explicitly flagged by Axis and PL)
- Leverage/interest cost pressure near term: ~INR5,000cr NCD issuance and net debt/EBITDA ~1.24–1.26x, with brokers noting higher finance costs until deleveraging
- Supply/fuel availability and macro-cost risks flagged (coal linkage constraints; West Asia-linked fuel/logistics escalation), which could exacerbate margin pressure
- New business execution risk: UltravoLt wires & cables profitability and returns remain unquantified, adding uncertainty to the consolidated return profile

**NPS (news positives): 8** (previous 8)
- 2026-10-07: UltraTech became the first Indian cement company to surpass 2 GW of captive green energy (2,024 MW), now meeting ~48% of its power needs — a consummated, company-specific milestone that strengthens cost stability and ESG positioning
- 2026-09-03 to 2026-09-04: Launched 'Ultravolt' wires & cables business with Rs 18 billion investment; brokers (Morgan Stanley, Jefferies, Motilal Oswal) see potential 3%–7% FY30 revenue/EBITDA contribution; stock reaction positive
- 2026-11-17: Fitch affirmed IDRs at 'BBB-' Stable, citing ~10% FY27–FY29 volume CAGR, ~18% EBITDA margin, and capacity expansion to ~243 MTPA by FYE28 with manageable leverage (~1.5x–1.7x)
- 2026-10-21 to 2026-10-22: Q2 FY27 reported strong operational prints — revenue up 18.8% YoY to Rs 232.95 bn, profit up ~21% YoY to ~Rs 14.9–15.0 bn, domestic grey cement volumes +13.8%; multiple brokerages maintained Buy/raised targets
- 2026-11-13: Paid Rs 39.68 bn dividend to parent Grasim, evidencing robust cash generation and balance sheet strength

**NNS (news negatives): 6** (previous 7)
- 2026-10-19: Q2 net profit (Rs 14.94 bn) missed analyst estimates (Rs 17.05 bn) despite a revenue beat; shares fell ~2.1%–2.4% on the day, reflecting a real, company-specific negative surprise
- 2026-10-19: Management commentary highlighted persistent raw material, power & fuel, and freight cost pressures (CFO cited West Asia crisis/fuel volatility), implying margin headwinds and need for further price hikes
- 2026-11-17: UltraTech moved the Supreme Court amid ongoing CCI cartelisation probe proceedings (Delhi HC allowed BAI participation) — continued antitrust scrutiny raises regulatory overhang (no penalty/action yet)
- 2026-10-27: Sector reports reiterated UltraTech’s profit shortfall versus estimates due to higher input costs, reinforcing the operational headwind theme
- 2026-10-19: Approval of a corporate guarantee up to USD 55 million for UHG Holdings introduces modest contingent exposure, noted in coverage

## 6. Broker reports (S3 `aiBrokerReport_output/ULTRACEMCO/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-19** (Q2FY27): Buy; TP 14623 (previous 14691); CMP 10650  [`Main_ULTRACEMCO_Q2FY27_3875dc8b37a3138a7f760589.json`]

Thesis: The stock thesis rests on resilient volume growth and improving realizations which together support revenue momentum, while management's disciplined capacity additions and cost-efficiency measures underpin the expectation of margin recovery. The ICEM business has turned around operationally and is materially improving unit economics after acquisition, supporting consolidated earnings recovery conditional on further pricing. Near-term profitability is being squeezed by higher fuel, petcoke and freight costs, but management is pushing through price hikes and expects full benefit of recent increases to flow into subsequent quarters. The Buy call and target price are anchored to outer-year EBITDA and capacity expansion assumptions rather than to the current quarter's earnings, making the call dependent on sustained pricing and execution on the expansion plan.

Catalysts: Further price hikes and spot realization improvements that would restore unit margins; Successful ramp-up of recent capacity additions and the next organic expansion toward 240mt that improves utilisation and spreads fixed costs; Continued ICEM operational improvement translating into sustained positive EBITDA/t; Renewable capacity additions and AFR/efficiency gains that lower fuel intensity and reduce unit cost; Management guidance and execution that demonstrates net-debt/EBITDA reduction as projected

Risks: Elevated fuel costs and volatile petcoke prices that directly compress EBITDA/t; Rising freight costs driven by higher diesel and longer lead distances that reduce margin per tonne; West Asia-led cost inflation or an escalation of the conflict that could raise fuel and logistics costs further; Weak monsoon or regional demand shocks that could dent rural and construction demand; Execution risk on organic expansion plans (delays or cost overruns) that would postpone capacity-led earnings benefits; Coal/coal-linkage or domestic coal availability constraints that force higher-cost fuel mixes; Temporary leverage pressure from capex, dividends or NCD issuances increasing interest costs until deleveraging occurs; If pricing momentum stalls, the ability to pass through elevated input costs is limited and margins would remain depressed

**Axis Direct, 2026-10-21** (Q2FY27): Buy; TP 13250 (previous 14000); CMP 10650  [`Main_ULTRACEMCO_Q2FY27_3ebc4762dda7cab4677c0641.json`]

Thesis: UltraTech's recommended upside is driven by ongoing capacity additions and volume-led growth, anchored by recent commissioning that expands consolidated grey cement capacity and planned MT﻿PA additions in the next two years. Margin expansion is expected from operating leverage, higher blending ratio, premiumisation and targeted cost reduction (including a cumulative cost-reduction target cited by management and an EBITDA/tonne target by Mar'28). The valuation call rests on price recovery and efficient ramp-up of new capacity; sustained realisation improvements and successful commissioning are required for the earnings trajectory to validate the target price.

Catalysts: Commissioning of new capacity and debottlenecking that increases consolidated grey cement capacity (recent commissioning and planned MT﻿PA additions); Sustained cement price increases and favourable realisations across regions; Higher share of premium products and rising blending ratio supporting margin expansion; Cost-reduction initiatives including green energy adoption and targeted cost savings per tonne; Ramp-up of the UltravoLt wires & cables business and its distribution network expansion; Continued strong volume demand from housing, infrastructure and private-sector capex

Risks: Lower realisation and demand in its key market, and a delay in capacity expansion; Higher input costs (pet coke, constrained coal availability and higher industrial diesel) may impact margins; Rising finance costs following debenture issuance and higher net debt levels; Execution risk on capacity commissioning and debottlenecking; Wires and cables business profitability and returns remain unquantified; If cement price recovery does not materialise, margins and cash flow will be pressured; Front‑loaded collections or monetisation timing changes could alter cash flow assumptions; Regional demand weakness could negate fixed-cost absorption benefits

Q1FY27 reports (for TP changes): Motilal Oswal: Buy TP 13800; Axis Direct: Buy TP 14000; Motilal Oswal Financial Services: Buy TP 13800

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-09 [Tax Demand Resolution; +0.2/-0.3]: UltraTech Cement Ltd received an order from the Deputy Commissioner of Commercial Taxes confirming a reduced tax liability. The original tax demand of approximately 230.1 million rupees was dropped, with the company now required to pay a confirmed tax amount of 77.1 million rupees, interest of 64.7 million rupees, and a penalty of 7.7 million rupees. This resolution reduces the company's overall t
- 2026-11-17 [Legal Challenge in Cartel Probe; +0.0/-0.8]: UltraTech Cement has moved the Supreme Court to challenge a Delhi High Court judgment. The judgment upheld the Competition Commission of India's (CCI) decision to allow the Builders Association of India (BAI) to participate in an investigation into alleged cartelisation and price manipulation by cement manufacturers. This indicates ongoing legal scrutiny regarding competition practices within the 
- 2026-11-17 [Credit Rating Affirmation and Stable Financial Outlook; +0.8/-0.1]: Fitch Ratings has affirmed UltraTech Cement's Long-Term Foreign- and Local-Currency Issuer Default Ratings (IDRs) at 'BBB-' with a Stable Outlook. This reflects the company's leading market position in India, cost-efficient operations, robust long-term demand growth potential, and a modest leverage profile. Key drivers include projected 10% CAGR in sales volume (FY27-FY29), healthy EBITDA margins 
- 2026-11-13 [Dividend Contribution to Grasim's Profit; +0.95/-0.0]: Grasim Industries reported a significant surge in its profits, primarily attributed to the dividend income received from UltraTech Cement Ltd. This indicates UltraTech Cement Ltd's strong financial performance and profitability, enabling it to distribute dividends to its shareholders, including Grasim Industries.
- 2026-11-12 [Analyst Outlook & Earnings Recovery for Cement Sector; +0.85/-0.05]: Systematix brokerage projects a significant earnings recovery for Indian cement manufacturers, including UltraTech Cement, in H2FY27. This recovery is anticipated due to higher cement prices, recent price hikes in September-October, and a projected decline in energy costs (coal and petcoke) driven by falling oil prices. The brokerage also forecasts robust cement demand growth of 8-9%, supported by
- 2026-10-27 [UltraTech Cement's Q2 Performance and Cost Pressures; +0.3/-0.5]: UltraTech Cement Ltd reported a 21.3% rise in its quarterly profit. However, this result fell short of analysts' estimates, primarily due to the impact of higher input costs. This information is highlighted in the context of other cement companies (ACC and JSW Cement) also facing significant cost pressures and reporting lower profits or plunges in profitability during the same period.
- 2026-10-22 [Mixed Share Performance and Identified Downside Risks; +0.25/-0.4]: UltraTech Cement's shares have shown mixed performance, declining 11.72% over the past year, 8.44% YTD, and 0.95% over the past month, though with a marginal uptick of 0.31% in the past week. Longer-term returns are positive (28.78% over 3 years, 52.40% over 5 years). InCred Equities identified key downside risks as weak demand and pricing, and a rise in input costs.
- 2026-10-22 [UltraTech Cement: InCred Equities' 'Add' Rating and Bullish Outlook; +0.85/-0.0]: InCred Equities maintains an 'Add' rating on UltraTech Cement, setting a target price of Rs. 13,600, implying a 27.7% upside potential. The brokerage remains bullish due to visible volume growth and anticipated profitability improvement, despite the stock's recent underperformance (down 11% in a year). They expect a recovery ahead, driven by strong demand fundamentals.
- 2026-10-22 [Strong Volume Growth and Positive Demand Outlook; +0.9/-0.0]: UltraTech Cement reported robust sales volume growth of 12.9% YoY (38.2 mt) and domestic grey cement volume growth of 13.8%, outperforming the industry. Management projects India's cement demand to grow around 10% YoY in Q2FY27 and 7.5-8% for H1FY27, with further improvement expected post-monsoon and festive season from mid-November 2026. Key growth drivers include infrastructure development, hous
- 2026-10-22 [Improving Cement Pricing and Focus on Profitability; +0.8/-0.0]: Cement prices remained largely stable quarter-on-quarter, with weakness in August 2026 offset by improvements in September. Trade prices saw a month-on-month increase of Rs. 7-10 per bag in September, and October 2026 prices were approximately 5% higher than the Q2 average. Management anticipates further price improvements in the coming months, with the full impact of recent hikes expected in Q3FY
- 2026-10-21 [Leadership Transition; +0.3/-0.0]: Kailash Chandra Jhanwar, the current Managing Director of UltraTech Cement, will transition to the role of non-executive Vice Chairman from January 1, 2027, after completing his term as MD. KK Maheshwari will step down from the non-executive Vice Chairman role. Jhanwar brings extensive experience in finance, operations, M&A, capacity expansion, digital innovation, and green energy initiatives, hav
- 2026-10-21 [Cost Management & Pricing Strategy; +0.8/-0.1]: UltraTech Cement is implementing price hikes to offset rising raw material and fuel costs (petcoke, coal). Analysts from Nomura, Systematix, Emkay, and Jefferies view these price increases as sufficient to protect margins and maintain profitability, with some considering UltraTech a top pick. Management's focus has shifted to pricing recovery and margin protection amidst elevated costs, with expec
- 2026-10-21 [Strong Q2 FY27 Financial Performance; +0.9/-0.0]: UltraTech Cement reported a robust Q2 FY27, with consolidated profit increasing by 21.27% to Rs. 1,501.38 crore and revenue up 18.81% to Rs. 23,295.07 crore. This strong performance was driven by a 13.8% rise in domestic grey cement sales volumes, 2.6% increase in white cement sales, cost optimization, a wider market footprint, and a focus on premium products. The company also saw an increase in c
- 2026-10-19 [Corporate Guarantee & Group Diversification; +0.2/-0.1]: UltraTech Cement approved a corporate guarantee of up to USD 55 million for UHG Holdings. Separately, the broader Aditya Birla Group, to which UltraTech belongs, launched a new venture, UltraVolt, in the wires and cables segment with an Rs.1,800-crore investment, aiming to become a top two player in India within five years.
- 2026-10-19 [Q2 Financial Performance & Cost Headwinds; +0.4/-0.5]: UltraTech Cement reported a 21.3% year-on-year increase in Q2FY27 consolidated net profit to 14.94 billion rupees, but this fell short of analysts' estimates of 17.05 billion rupees. Consolidated revenue from operations grew 18.8% year-on-year to 232.95 billion rupees, surpassing street expectations. Domestic cement sales volumes climbed 13.8%. Operating EBITDA margin expanded by 19 bps year-on-ye
- 2026-10-19 [Market Reaction to Q2 Results; +0.0/-1.0]: Following the Q2 results, UltraTech Cement's shares experienced a negative reaction, falling between 2.11% and 2.36% and tumbling 5.3% from the day's high. This decline was primarily driven by the profit miss against analyst expectations and concerns over persistent cost pressures.
- 2026-10-19 [Strategic Growth & Sustainability Initiatives; +0.9/-0.0]: UltraTech Cement is progressing with its organic growth capex program, aiming to expand capacity to over 240 MTPA by March 2028. The company also achieved a significant milestone by commissioning 2 GW of captive green power capacity and a 10 MW Waste Heat Recovery System, which collectively meet approximately 48% of its current power requirements, demonstrating a commitment to sustainability and o
- 2026-10-19 [Leadership Transition; +0.0/-0.0]: The Board of UltraTech Cement approved the re-designation of Kailash Chandra Jhanwar as Non-Executive Vice Chairman, effective January 1, 2027, upon the completion of his term as Managing Director on December 31, 2026. Concurrently, K. K. Maheshwari will relinquish his role as Non-Executive Vice Chairman.
- 2026-10-07 [Expansion of Green Energy Capacity and Decarbonization Efforts; +0.95/-0.0]: UltraTech Cement has become the first Indian cement company to surpass 2 GW of captive green energy capacity, reaching 2,024 MW. This milestone was achieved by commissioning an additional 116.55 MW of wind capacity and 10 MW of waste heat recovery. The company's green energy portfolio, comprising 1,580 MW of renewable energy and 444 MW of Waste Heat Recovery Systems (WHRS), now meets approximately

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Volume growth** (`sales_volume`, shared; infra / cement): MT sold YoY; vs industry growth. row in B: 12.9% % (Q2FY27, ok)
- **Capacity utilisation** (`capacity_utilisation`, shared; infra / cement): %. row in B: 71% % (Q2FY27, ok)
- **EBITDA per tonne** (`ebitda_per_tonne`, shared; infra / cement): Rs/t vs the previous year and the company's target. row in B: 974 Rs/t (Q2FY27, ok)
- **Realisation and cost per tonne** (`realisation_cost_per_tonne`, shared; infra / cement): price per tonne; power and fuel cost per tonne. row in B: 5,176 Rs/t (Q2FY27, ok)
- **Capacity additions** (`capacity_additions`, shared; infra / cement): MTPA added vs plan; acquisitions integrated. row in B: 4.6 mtpa (Q2FY27, ok)
- **Net debt** (`net_debt`, shared; infra / cement): net debt trend through the capex cycle. row in B: 23,536 Rs cr (Q2FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

