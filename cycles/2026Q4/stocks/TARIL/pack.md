# TARIL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Transformers and Rectifiers (India) Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/TARIL/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **infra candidate status: override.** ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/TARIL.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: TARIL
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/TARIL/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-13}
  - {path: "cycles/2026Q4/stocks/TARIL/concall/Q2FY27/OverallSummary_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-21}
  - {path: "cycles/2026Q4/stocks/TARIL/concall/Q2FY27/Pos_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-21}
  - {path: "cycles/2026Q4/stocks/TARIL/concall/Q2FY27/Neg_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-21}
  - {path: "cycles/2026Q4/stocks/TARIL/concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-21}
business_type: equipment_upcycle
template_fit: fits
template_fit_reason: "Single manufacturing business: transformers and reactors sold against an order book of 18 to 24 months. Furnace, rectifier, specialty and distribution lines are 2 to 4% of the order book each."
template_fit_source: "deck p.21; deck p.18"
segments:
  - {name: "Transformers and reactors (power, EHV, generator, furnace, rectifier, distribution, specialty)", what_it_does: "Power transformers up to 1,000 MVA and 1,200 kV class; shunt and series reactors up to 125 MVAr and 765 kV; distribution 500 kVA to 5 MVA at 33 kV; furnace, rectifier, specialty and inverter-duty units; generator transformers for NPCIL Kaiga 5 and 6 (first nuclear order)", share: "Order book 30.09.2026 by product, H1 FY27: power 83%, reactors 9%, distribution 2%, furnace 2%, rectifier 1%, specialty 4% (printed sum 101%). Revenue split by product, deck p.18 column '% Revenue*' (H1 FY27): labels are scrambled in the text; the first six values in page order are 56%, 10%, 3%, 1%, 6%, 11% (sum test (d) = 87%, not 100%), followed by 20%, 44%, 10%, -4%, 51%, '-' (read as the 5Y CAGR column). Mapping to products UNCERTAIN; the 56% is probably power transformers (product order on the page: power, reactors, distribution, furnace, rectifier, specialty)", base: "un-executed order book INR 7,237 cr", source: "deck p.21; deck p.18; deck p.10"}
  - {name: "Backward-integration components (in-house and subsidiaries)", what_it_does: "Radiators up to 765 kV (6,000 MTPA) and tank fabrication (6,000 MTPA) in-house today; OIP bushings and CTs; CRGO (20,000 MTPA Phase I); pressboard (5,000 MTPA Phase I, Q4 FY27); fabrication (25,000 MTPA Phase I, Q1 FY28); CTC conductor plant (8,000 MTPA Phase I, Q3 FY27). Today these make 10-15% of raw-material need; 80-85% after the new plants", share: "10-15% of raw-material requirement today; 80-85% after", base: "raw-material requirement", source: "deck p.26; deck p.18; concall: Plan_TARIL_Q2FY27 items 10, 17, 19"}
  - {name: "Subsidiaries (six)", what_it_does: "Subsidiary companies make bushings, transformer tanks, radiators and CRGO (deck p.18); deck says consolidation includes six subsidiaries. Names, stakes and results of each are not in the documents read", share: "not_in_this_document", base: "n/a", source: "deck p.18; deck p.9"}
  - {name: "UK subsidiary (new)", what_it_does: "Set up for customer support in the UK and Europe; may become a regional manufacturing base later", share: "not_in_this_document", base: "n/a", source: "concall: Pos_TARIL_Q2FY27 item 8"}
  - {name: "Converter and HVDC transformers (in development)", what_it_does: "Approvals in progress; company expects full HVDC and converter execution capability within about 18 months", share: "not_in_this_document", base: "n/a", source: "concall: Pos_TARIL_Q2FY27 item 8; concall: Plan_TARIL_Q2FY27 item 21"}
  - {name: "BESS transformers (inquiry stage)", what_it_does: "Battery storage transformers: at inquiry stage, no execution; company expects order inflow this quarter", share: "not_in_this_document", base: "n/a", source: "concall: Plan_TARIL_Q2FY27 item 20"}
  - {name: "Data-centre transformers (emerging)", what_it_does: "Emerging opportunity with export-linked inquiries; registered-manufacturer status helps bids", share: "not_in_this_document", base: "n/a", source: "concall: Pos_TARIL_Q2FY27 item 7"}
company_leads_with:
  - {fact: "First-ever nuclear order: generator transformers for NPCIL Kaiga Units 5 and 6; company says the NPCIL order is repeatable across several nuclear projects. Value not stated in the documents read (new business, no base for a % change)", period: "Q2 FY27", base: "company", source: "deck p.10; concall: Plan_TARIL_Q2FY27 item 5"}
  - {fact: "Standalone Q2 FY27 PAT INR 75 cr, up 338% YoY; EBITDA INR 114 cr, up 205%, margin 16.1%; revenue INR 709 cr, up 66%", period: "Q2 FY27", base: standalone, source: "deck p.27; deck p.8"}
  - {fact: "Order inflow in H1 FY27 INR 3,283 cr, up 161% YoY (deck p.6 and p.13). Deck p.10 labels INR 3,283 cr as Q2 and the concall gives Q2 as INR 1,169 cr (+97%)", period: "H1 FY27 (per deck p.6)", base: "company", source: "deck p.6; deck p.13; deck p.10; concall: Pos_TARIL_Q2FY27 item 1"}
  - {fact: "Un-executed order book INR 7,237 cr at 30.09.2026, up 32% YoY from INR 5,472 cr (d) 7,237 - 5,472 = INR 1,765 cr added in the year", period: "30.09.2026", base: "company", source: "deck p.10; deck p.21"}
  - {fact: "Backward integration (CTC, pressboard, CRGO, bushings, fabrication) lifts in-house share of raw material from 10-15% today to 80-85% ((d) 80/15 to 85/10 = 5.3x to 8.5x, i.e. +433% to +750%) and is expected to add 200-300 bps of margin, flowing through FY28 and FY29", period: "FY28 to FY29", base: "company", source: "deck p.26; concall: Plan_TARIL_Q2FY27 item 10; concall: Pos_TARIL_Q2FY27 item 5"}
  - {fact: "Changodar expansion adds about 35,000 MVA for about INR 150 cr capex, taking capacity to 75,000 MVA ((d) 35,000 / (75,000 - 35,000) = +87.5% on the concall baseline); commercial production expected around Diwali. Baseline conflicts", period: "FY27", base: "company", source: "deck p.13; concall: Plan_TARIL_Q2FY27 items 1, 9; concall: Pos_TARIL_Q2FY27 item 4"}
memory_draft_check: []
kpis:
  - {id: order_book, name_in_document: "Un-executed order book", unit: "INR cr", disclosed: yes, where: "deck p.10, p.21, p.6", kind: own, latest: {value: 7237, period: "as on 30.09.2026", base: company, source: "deck p.10"}}
  - {id: order_inflow_h1, name_in_document: "New order inflow", unit: "INR cr", disclosed: yes, where: "deck p.6, p.10, p.13", kind: own, latest: {value: 3283, period: "H1 FY27 per deck p.6 (deck p.10 labels it the quarter)", base: company, source: "deck p.6"}}
  - {id: order_inflow_q2, name_in_document: "Quarterly order inflow", unit: "INR cr", disclosed: concall_only, where: "concall Pos item 1; Overall", kind: own, latest: {value: 1169, period: "Q2 FY27", base: company, source: "concall: Pos_TARIL_Q2FY27 item 1"}}
  - {id: revenue_standalone, name_in_document: "Revenue from Operations", unit: "INR cr", disclosed: yes, where: "deck p.8, p.27, p.28", kind: own, latest: {value: 709.04, period: "Q2 FY27 (H1 FY27: 1,268.32, deck p.28)", base: standalone, source: "deck p.27"}}
  - {id: ebitda_margin_standalone, name_in_document: "EBITDA Margin", unit: "%", disclosed: yes, where: "deck p.8, p.27", kind: own, latest: {value: 16.1, period: "Q2 FY27", base: standalone, source: "deck p.27"}}
  - {id: pat_standalone, name_in_document: "PAT", unit: "INR cr", disclosed: yes, where: "deck p.8, p.27", kind: own, latest: {value: 75.06, period: "Q2 FY27", base: standalone, source: "deck p.27"}}
  - {id: pat_consolidated, name_in_document: "PAT after Comprehensive Income", unit: "INR cr", disclosed: yes, where: "deck p.9, p.29", kind: own, latest: {value: 81.28, period: "Q2 FY27 (H1 FY27: 145.62, deck p.29)", base: consolidated, source: "deck p.29"}}
  - {id: net_working_capital_days, name_in_document: "Net working capital days", unit: "days", disclosed: concall_only, where: "concall Neg item 1; concall Overall", kind: own, latest: {value: 154, period: "as at 30.09.2026 (company)", base: "not stated", source: "concall: Neg_TARIL_Q2FY27 item 1"}}
  - {id: debt_to_equity, name_in_document: "Debt to equity", unit: "x", disclosed: concall_only, where: "concall Pos item 6; concall Overall", kind: own, latest: {value: 0.35, period: "as at 30.09.2026 (company); (d) standalone 544.68 / 1,561.67 = 0.35", base: standalone, source: "concall: Pos_TARIL_Q2FY27 item 6; deck p.30"}}
guidance:
  - {item: "Revenue growth FY27", status: given, value: "25% (deck); concall says revenue around INR 3,200 cr", perimeter: "perimeter not stated", source: "deck p.13; concall: OverallSummary; concall: Plan_TARIL_Q2FY27 item 11"}
  - {item: "EBITDA margin FY27", status: given, value: "16%", perimeter: "perimeter not stated", source: "deck p.13"}
  - {item: "PAT margin FY27", status: given, value: "9% to 10%", perimeter: "perimeter not stated", source: "deck p.13; concall: Plan_TARIL_Q2FY27 item 11"}
  - {item: "Order inflow run-rate", status: given, value: "about INR 1,100 cr per quarter sustainable for the next two quarters", perimeter: "company", source: "concall: Plan_TARIL_Q2FY27 item 8; concall: OverallSummary"}
  - {item: "Changodar commercial production", status: given, value: "around Diwali (deck, Oct 2026); 35,000 MVA added", perimeter: "Changodar plant", source: "deck p.13; concall: Plan_TARIL_Q2FY27 item 1"}
  - {item: "Backward integration and commissioning", status: given, value: "commercial commissioning of all facilities by Q1 FY28, after a delay of up to one quarter; 80-85% integration; 200-300 bps margin", perimeter: "all plants", source: "deck p.13; deck p.26; concall: Plan_TARIL_Q2FY27 item 10"}
  - {item: "Working capital", status: given, value: "days to start declining by end FY27; target 120-130 days, below 120 this year", perimeter: "company", source: "concall: Plan_TARIL_Q2FY27 item 6"}
  - {item: "Capacity utilisation", status: given, value: "target about 90%", perimeter: "company", source: "concall: Plan_TARIL_Q2FY27 item 15"}
  - {item: "Revenue scale", status: given, value: "USD 1 billion revenue in late FY29 or early FY30", perimeter: "perimeter not stated", source: "concall: Plan_TARIL_Q2FY27 item 16"}
  - {item: "PGCIL order execution", status: given, value: "about INR 1,000 cr over 24 to 28 months; manufacturing to begin December next year", perimeter: "one order", source: "concall: Plan_TARIL_Q2FY27 item 14"}
  - {item: "Capex and funding", status: given, value: "no additional capex or external funding required for the current plan (concall); deck says capex by QIP, leasing, accruals and debt if required", perimeter: "current expansion and backward integration", source: "concall: Plan_TARIL_Q2FY27 item 18; deck p.13"}
  - {item: "Moraiya EHV project", status: given, value: "22,000 MVA EHV plant; work starts after Changodar is finished; production from FY28 onward; capex not stated", perimeter: "Moraiya plant", source: "concall: Plan_TARIL_Q2FY27 item 13"}
  - {item: "Capacity added by Changodar (capex)", status: given, value: "about INR 150 cr capex for 35,000 MVA", perimeter: "Changodar expansion", source: "concall: Plan_TARIL_Q2FY27 item 9"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck (whole); concall summaries"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3 (runbook R7), 2026-12-13"
  primary: [pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps, order_book_cover]
  not_used: ["pe_ltm alone (flatters at a cycle peak; earnings sit well above the 5-year average)", "pb (asset-light assembly, book value is not the earning base; note and business-type default)"]
  reason: "A single manufacturing business selling transformers and reactors against an 18 to 24 month order book in a grid upcycle: P/E against the 5-year average EPS shows how far earnings sit above the cycle, read with order growth."
  follows: "infra/heavy_electrical note section 4"
  needs_input: ["order_book_cover: not computed by code; inputs are in the profile (order book kpi order_book, deck p.10; revenue_standalone, deck p.27, p.28), compute at the next step", "pe_on_5y_avg_eps: the DB 5-year EPS series (DB freeze) should be checked against the deck's standalone EPS series FY22 to FY26 (deck p.11): bases differ (consolidated vs standalone) and the 2024 QIP changed the share count", "ev_ebitda_ttm: code value uses FY26 EBITDA (fallback) and 31-Mar-26 net debt, while H1 FY27 EBITDA and 30-Sep-26 borrowings are in valuation_inputs (deck p.28, p.30)"]
valuation_inputs:
  - {fact: "FY26 standalone revenue INR 2,395 cr, EBITDA INR 370 cr, PAT INR 225 cr, EPS INR 7.51", period: "FY26", base: standalone, source: "deck p.11; deck p.6"}
  - {fact: "H1 FY27 standalone revenue INR 1,268.32 cr, EBITDA INR 185.14 cr, PAT INR 124.98 cr", period: "H1 FY27", base: standalone, source: "deck p.28"}
  - {fact: "H1 FY27 consolidated revenue INR 1,311.78 cr, EBITDA INR 220.28 cr, PAT after comprehensive income INR 145.62 cr", period: "H1 FY27", base: consolidated, source: "deck p.29"}
  - {fact: "Share count: equity share capital INR 30.02 cr in both FY26 and H1 FY27 (deck p.30, p.31). Face value not printed; (d) FY26 PAT 225 / EPS 7.51 = 29.96 cr shares, which implies INR 1 face value. No fundraise shown in FY27 documents. Market capitalisation and price not in pack", base: "period end", source: "deck p.30; deck p.11"}
  - {fact: "Standalone borrowings INR 544.68 cr at 30.09.2026 (LT 125.48 + ST 419.20, (d)); cash and bank INR 76.65 cr; (d) net debt INR 468 cr", balance_sheet_date: "30.09.2026", base: standalone, source: "deck p.30"}
  - {fact: "Consolidated borrowings INR 580.54 cr at 30.09.2026 (LT 141.12 + ST 439.42, (d)); cash and bank INR 80.51 cr; (d) net debt INR 500 cr", balance_sheet_date: "30.09.2026", base: consolidated, source: "deck p.31"}
  - {fact: "Standalone borrowings INR 424.12 cr at FY26 (LT 53.15 + ST 370.97, (d)); cash and bank INR 138.70 cr", balance_sheet_date: "31.03.2026", base: standalone, source: "deck p.30"}
  - {fact: "Changodar expansion capex about INR 150 cr for about 35,000 MVA; Moraiya 22,000 MVA EHV plant capex not stated", base: "project", source: "concall: Plan_TARIL_Q2FY27 items 9, 13"}
  - {fact: "PGCIL order about INR 1,000 cr, 24 to 28 months (d) about 13.8% of the INR 7,237 cr order book", base: "one order", source: "concall: Plan_TARIL_Q2FY27 item 14; deck p.10"}
  - {fact: "About INR 7,000 cr of the order book expected to be billed over the next 18 to 24 months (company)", base: "order book", source: "concall: Plan_TARIL_Q2FY27 item 8"}
  - {fact: "Working capital at 154 days: inventory about 93, receivables about 117, payables about 56 days; inventory about INR 651 cr and receivables about INR 825 cr (standalone, deck p.30)", base: "not stated", source: "concall: Neg_TARIL_Q2FY27 item 1 (days); deck p.30 (receivables, inventory)"}
  - {fact: "Target price, broker estimates: not in pack", source: "none in documents read"}
break_signals:
  - {signal: "Working capital 154 days with receivables about 117 days; company expects a decline only from late FY27", source: "concall: Neg_TARIL_Q2FY27 item 1; concall: Plan_TARIL_Q2FY27 item 6"}
  - {signal: "Standalone borrowings up from INR 424 cr (FY26) to INR 545 cr (H1 FY27), (d) +28%, with cash at INR 77 cr", source: "deck p.30"}
  - {signal: "Standalone inventory up from INR 561 cr (FY26) to INR 651 cr (H1 FY27), (d) +16%, while revenue run-rate rises", source: "deck p.30"}
  - {signal: "Backward integration and Changodar dates slip: Changodar was to be done 'next month' (Oct 2026 call); CTC plant commissioning before Diwali; full commissioning by Q1 FY28 after a possible one-quarter delay", source: "concall: Plan_TARIL_Q2FY27 items 9, 17, 19; deck p.13"}
  - {signal: "Key monitorable named by company: timely raw materials and geo-political disruption. Company says earlier higher-cost copper inventory will not hit FY28-29 margins", source: "deck p.10; concall: Plan_TARIL_Q2FY27 item 7"}
  - {signal: "Win ratio historically 10-15%; company bids 80% domestic and 20% export; INR 21,000 cr of inquiries under negotiation", source: "deck p.10; deck p.6"}
web_facts: []
flags:
  - {type: total_mismatch, detail: "Deck p.18 '% Revenue* (H1 FY27)': the six values printed in page order sum to 87% (d) 56+10+3+1+6+11, not 100%; no 'others' row is printed and the labels are scrambled in the text, so the mapping to products is uncertain. The order-book mix on deck p.21 sums to 101% (rounding). Tried (a) no bracketed items, (b) rounding of 1 unit per row cannot close 13 points, (c) rows are not labelled incl./excl., (d) no other page gives a revenue split by product"}
```

## B. KPI values for TARIL (`cycles/2026Q4/data/kpi/kpi_values.csv`, 44 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 739 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 129 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 17 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 3 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 14 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 7 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 110 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 81 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 2.66 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 10.1502 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 456.65 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 179.18 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 304.45 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 64.3639 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing | 14.0589 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv pledged_shareholding_pct_t |
| order_book | yes | 30.09.2026 | 7,237 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-13 | extract | ok | deck p.6 also prints as on Sept 30, 2026 |
| order_inflow_h1 |  | H1 FY27 | 3,283 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-13 | extract | ok | deck p.10 labels the same 3,283 as during the quarter; Q2 figure in order_inflow_q2 |
| order_inflow_q2 |  | Q2 FY27 | 1,169 |  |  |  | INR cr | not stated | concall/Q2FY27/Pos_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.jso | 2026-10-21 | extract | ok | concall figure; conflicts with deck p.10 label (3,283 as the quarter); deck p.6 labels 3,283 as H1 - flagged for manager |
| revenue_standalone |  | Q2 FY27 | 709.04 |  |  |  | INR cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | extract | ok | H1 FY27 1,268.32 on same page |
| ebitda_margin_standalone |  | Q2 FY27 | 16.1% |  |  |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | extract | ok | Q2 FY26 8.7% |
| pat_standalone |  | Q2 FY27 | 75.06 |  |  |  | INR cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | extract | ok | Q2 FY26 17.13 |
| pat_consolidated |  | Q2 FY27 | 81.28 |  |  |  | INR cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-13 | extract | ok | PAT after comprehensive income; H1 FY27 145.62 on same page |
| net_working_capital_days |  | 30.09.2026 | 154 |  |  |  | days | not stated | concall/Q2FY27/Neg_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.jso | 2026-10-21 | extract | ok | concall: net working capital about 154 days; deck prints no working capital days |
| debt_to_equity |  | 30.09.2026 | 0.35 |  |  |  | x | not stated | concall/Q2FY27/Pos_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.jso | 2026-10-21 | extract | ok | concall: debt-to-equity about 0.35x; basis not stated |
| order_inflow | yes | Q2 FY27 | 97% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | extract | ok | Q2 order inflow growth YoY; H1 growth 161% on same page |
| revenue_growth | yes | Q2 FY27 | 66% |  |  |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | extract | ok | standalone revenue growth YoY; consolidated 61% on p.29 |
| ebitda_margin | yes | Q2 FY27 | 16.1% |  |  |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-13 | extract | ok | standalone EBITDA margin |
| capacity_expansion | yes | Q2 FY27 | 35,000 |  |  |  | MVA | not stated | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | extract | ok | Changodar expansion adds about 35,000 MVA, near completion; commercial production around Diwali (deck p.13) |
| working_capital_days | yes | Q2 FY27 | 154 |  |  |  | days | not stated | concall/Q2FY27/Neg_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.jso | 2026-10-21 | extract | ok | concall only; deck prints no working capital days |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27 | 25% revenue growth | FY27 | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok | concall Overall file: revenue of around Rs 3,200 crore |
| guidance_ebitda_margin_fy27 | an EBITDA margin of 16% | FY27 | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok |  |
| guidance_pat_margin_fy27 | a PAT margin of 9% to 10% | FY27 | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok |  |
| guidance_order_inflow_run_rate | INR1,100 crore quarterly order inflow to continue in the next two quarters | next two quarters | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok | concall Overall file gives the same run-rate |
| guidance_changodar_commercial_production | commercial production expected to commence around Diwali | around Diwali | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok |  |
| guidance_backward_integration_and_commissioning | Commercial commissioning of all facilities put together targeted by Q1 FY28 | Q1 FY28 | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok | after considering delay of up to one quarter |
| guidance_working_capital | roughly 120 to 130 days, with a desire to move below 120 days and toward 110 to 120 days this year | this year | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok | working capital cycle days; company expects decline by end of current FY |
| guidance_capacity_utilisation | targeting around 90% capacity utilization | this year or next year | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok |  |
| guidance_revenue_scale | expects to achieve USD 1 billion in revenue | late FY29 or early FY30 | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok |  |
| guidance_pgcil_order_execution | large PGCIL order, worth about Rs 1,000 crore, is expected to be executed over roughly 24 to 28 months | 24 to 28 months | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok | manufacturing slated to begin in December next year |
| guidance_capex_and_funding | Capex to be funded through a balanced mix of QIP proceeds, leasing arrangements, internal accruals, and debt if required | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-13 | ok | concall: no additional capex or external funding required for the expansion; Changodar about INR150 crore |
| guidance_moraiya_ehv_project | 22,000 MVA extra-high-voltage transformer project planned for the Moraiya facility | from FY28 onward | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok | work starts only after Changodar is finished; EHV plant may be ready for production from FY28 onward |
| guidance_capacity_added_by_changodar_capex | adding about 35,000 MVA of capacity for roughly INR150 crore of capex | next month | concall/Q2FY27/Plan_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.js | 2026-10-21 | ok | lifts total capacity to 75,000 MVA |
| guidance_dividend | not given |  |  |  | not_disclosed | searched deck and concall; no dividend guidance |

**Profile may be stale** (fetch agent, 2026-10-21): International footprint expanding through a UK subsidiary aimed at customer support in UK and European markets (source concall/Q2FY27/Pos_TARIL_Q2FY27_6ad985957338a8ce7d7d7ca0.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps', 'order_book_cover']; not used: ['pe_ltm alone (flatters at a cycle peak; earnings sit well above the 5-year average)', 'pb (asset-light assembly, book value is not the earning base; note and business-type default)']
- reason: A single manufacturing business selling transformers and reactors against an 18 to 24 month order book in a grid upcycle: P/E against the 5-year average EPS shows how far earnings sit above the cycle, read with order growth.; follows: infra/heavy_electrical note section 4; needs input: ['order_book_cover: not computed by code; inputs are in the profile (order book kpi order_book, deck p.10; revenue_standalone, deck p.27, p.28), compute at the next step', "pe_on_5y_avg_eps: the DB 5-year EPS series (DB freeze) should be checked against the deck's standalone EPS series FY22 to FY26 (deck p.11): bases differ (consolidated vs standalone) and the 2024 QIP changed the share count", 'ev_ebitda_ttm: code value uses FY26 EBITDA (fallback) and 31-Mar-26 net debt, while H1 FY27 EBITDA and 30-Sep-26 borrowings are in valuation_inputs (deck p.28, p.30)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 8973.5 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 284.6 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 179.18 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 378.1 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 9258.1 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 24.49 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 29.4743 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 76.13 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 3.9268 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.585 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 3.9268 (DB freeze 2026-12-04) |
| pb | 5.9237 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 8,973 cr; rank (trading universe) 631; GICS Electrical Components & Equipment; last results 2026-10-13.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,158 cr | 54 cr | 4.6 | 14 cr | 0.54 | 4.0 | 0.91 | 2 cr | -7 cr |
| 2023 | 1,381 cr | 97 cr | 7.0 | 41 cr | 1.54 | 10.9 | 0.84 | 28 cr | 18 cr |
| 2024 | 1,295 cr | 109 cr | 8.4 | 44 cr | 1.61 | 9.4 | 0.46 | 29 cr | 13 cr |
| 2025 | 2,019 cr | 304 cr | 15.0 | 214 cr | 7.13 | 23.7 | 0.23 | 160 cr | -75 cr |
| 2026 | 2,509 cr | 378 cr | 15.1 | 264 cr | 8.81 | 19.1 | 0.30 | -105 cr | -215 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 304 cr; 1y / 3y TTM NI CAGR 21.686 / 195.340; quality comment: valid data
- Net debt Rs 285 cr at 31-Mar-26 (total debt 457 - cash 172, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 179 cr at 30-Sep-26; gross debt FY21 264, FY22 325, FY23 330, FY24 256, FY25 283, FY26 457. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.92; P/E 29.5; fwd P/E 1y / 2y 28.5 / 22.8
- Estimates: FY1 revenue growth 21.524; FY1 / FY2 EPS growth 3.446 / 29.061
- Price: close 298.95; change 1m / 3m / 6m / 1y 0.2% / -3.2% / -4.1% / 10.3%; distance from 52-week high -19.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 64.36% (0.00 pp), MF 1.12% (-0.16 pp), FII 6.99% (-0.81 pp), pledged 14.06%
- Street: 4 recommendations, buy ratio 0.5 (3m ago 0.5)
- Quant percentiles: quality 16.2996, STG 48.2428, LTG 95.2452, value 57.7713, RS 1y 59.8437, momentum 49.4065; bottom-quintile: quality [cutoff: 0.98185, got: 0.8539], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 98.3051 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0723 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.6192 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | 21.8428 | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | 14.0589 | < 17.1442 (same) |
| MF holding, % | 1.1191 | >= 2.5 |
| default probability (SDP) | 0.0893 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 1.1191],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 1.1191],       quality_score [cutoff: 0.98185, got: 0.8539], .
Liquidity: avg Rs 138.2514 cr/day; % days 98.3051; one-mil % 0.0723; max 0.6192.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/TARIL/quarterly.csv` <- https://www.screener.in/company/TARIL/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 3 of 8** Sep 2025: screener 37 vs workbook 33.91; Dec 2025: screener 76 vs workbook 73.85; Jun 2026: screener 64 vs workbook 61.52

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 462.0 | 80.0 | 69.0 | 15.0 | 12.0 | 64.0 | 46.0 | 1.51 |
| Dec 2024 | 559.0 | 51.0 | 85.0 | 15.0 | 9.0 | 74.0 | 55.0 | 1.82 |
| Mar 2025 | 676.0 | 32.0 | 131.0 | 19.0 | 10.0 | 119.0 | 94.0 | 3.14 |
| Jun 2025 | 529.0 | 64.0 | 88.0 | 17.0 | 20.0 | 90.0 | 67.0 | 2.24 |
| Sep 2025 | 460.0 | -0.0 | 52.0 | 11.0 | 14.0 | 45.0 | 37.0 | 1.13 |
| Dec 2025 | 737.0 | 32.0 | 125.0 | 17.0 | 4.0 | 108.0 | 76.0 | 2.46 |
| Mar 2026 | 783.0 | 16.0 | 118.0 | 15.0 | 22.0 | 119.0 | 91.0 | 2.97 |
| Jun 2026 | 572.0 | 8.0 | 93.0 | 16.0 | 16.0 | 88.0 | 64.0 | 2.05 |
| Sep 2026 | 739.0 | 61.0 | 129.0 | 17.0 | 3.0 | 110.0 | 81.0 | 2.66 |

## 3. Return since the last rebalance

- infra: 8.6% (2026-09-16 -> 2026-12-03); vs benchmark 1.9 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/TARIL/Q2FY27/`)

Call: 2026-10-21; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/86819.pdf

**Summary**

Management said the quarter reflected stronger execution, better plant utilization, and operating leverage, with EBITDA margin around 16% and recent PAT margins above 11% even as full-year PAT margin guidance stayed at 9% to 10%. Order momentum was a central focus: the unexecuted order book rose 32% year on year to Rs 7,237 crore, quarterly inflows reached Rs 1,169 crore, and management said inflow levels of about Rs 1,100 crore per quarter should remain sustainable. The company highlighted repeatable wins in nuclear and high-voltage equipment, including its first NPCIL order, alongside additional domestic utility and infrastructure contracts that broaden its mix across transformers and reactors. Management also pointed to capacity expansion at Changodar, which is nearing completion and will add about 35,000 MVA, and to backward integration efforts that are expected to lift margins by 200 to 300 basis points over time. Working capital remained elevated at 154 days, but the company expects normalization later in the year and said it does not expect additional funding for the current expansion. Management reaffirmed FY27 guidance, including revenue of around Rs 3,200 crore and PAT margin guidance of 9% to 10%.

**Positives**

- **Strong Order Momentum and Revenue Visibility**: The company delivered a sharp improvement in order intake and backlog, with quarterly inflows of Rs 1,169 crore, up 97% year on year, and an unexecuted order book of Rs 7,237 crore, up 32% year on year and covering roughly 18 to 24 months of execution. The order pipeline remains robust at about Rs 21,000 crore of inquiries under negotiation, spanning domestic and export opportunities across government and private customers. This combination of large recent wins and a sizable funnel provides strong medium-term revenue visibility and supports execution through the next phase of growth.
- **Breakthrough Wins in High-Value and Strategic Segments**: The quarter featured several meaningful order wins that broaden the company’s strategic positioning, including its first-ever nuclear power sector order from NPCIL for generator transformers at Kaiga Units 5 and 6. Additional wins from major utilities and infrastructure customers across transformers, reactors, and auto-transformers reinforce capability in higher-specification products and extend execution timelines over the next 13 to 35 months. The success in winning competitive, technically demanding orders validates the company’s product credibility and opens the door to repeat opportunities in nuclear and other critical infrastructure segments.
- **Operational Execution and Margin Expansion**: Performance improved materially due to better execution, higher capacity utilization, and operating leverage across the manufacturing base. Standalone Q2FY27 revenue rose 66% year on year to Rs 709 crore, EBITDA increased 203% to Rs 114 crore, and EBITDA margin expanded to 16.1% from 8.8% a year earlier. First-half FY27 revenue and EBITDA also grew strongly, while margins improved, showing that higher throughput is translating into better profitability and signaling a healthier operating model as volumes scale.
- **Capacity Expansion and Product Capability Buildout**: The company is rapidly expanding manufacturing capacity, with the Changodar facility nearing completion and expected to add about 35,000 MVA, lifting total capacity to roughly 75,000 MVA. The expanded site will support a wider product mix across distribution, IDT, renewable-energy, small power, and large power transformers up to 220 KV, while the next phase at Moraiya will add EHV capability. This expansion should strengthen throughput, support the existing order book, and create a platform for the next leg of revenue growth.
- **Backward Integration to Enhance Cost Efficiency and Future Margins**: Management is advancing backward integration projects that are expected to improve self-sufficiency, reduce reliance on external inputs, and add a structural margin advantage over time. The company expects the program to be largely complete by the first quarter, enabling around 80% to 85% backward integration on expanded capacity, with an estimated 200 to 300 basis points of margin expansion flowing through gradually into FY28 and FY29. It also expects earlier higher-cost inventory to stop weighing on margins once the integrated plants are fully functional, supporting both profitability and free cash flow.
- **Healthy Balance Sheet and Funding Flexibility**: The company continues to operate with a manageable leverage profile, with debt-to-equity at about 0.35x and cash plus other available balances providing room for expansion. Unutilized QIP proceeds and bank balances are available to fund capex and backward integration without requiring additional external financing, and management explicitly said no further funding is expected for the current growth phase. This financial flexibility supports the capacity buildout while preserving strategic optionality.
- **Constructive Demand Environment and Multi-Year Growth Opportunities**: Industry demand remains favorable, supported by investment in power generation, transmission, renewable integration, and grid modernization, with additional demand from data centers, railway electrification, EV infrastructure, and energy transition projects. The company believes its broad product portfolio, presence in more than 40 countries, and established customer relationships position it well to capture this multi-year opportunity in both domestic and international markets. The data center segment is emerging as a meaningful incremental opportunity, with export-linked inquiries and existing registered-manufacturer status enhancing its bid prospects.
- **Long-Term International and Product Diversification Upside**: The company is expanding its international footprint through a UK subsidiary aimed at strengthening customer support, broadening presence in the UK and European markets, and potentially evolving into a regional manufacturing base. It is also building capability in technically important adjacent areas such as converter transformers and HVDC, with approval processes underway and full execution capability expected within about 18 months. Together with diversified revenue streams from bushings, pressboard, CRGO, CTC, and tank manufacturing, these initiatives broaden the company’s future growth avenues beyond core transformer sales.

**Negatives**

- **Elevated Working Capital and Slow Cash Conversion**: The company continues to face a structurally high working capital burden, with net working capital at about 154 days, driven by inventory days of roughly 93 and receivable days of around 117 versus payable days of about 56. Inventory stood near INR654 crore and receivables around INR1,053 crore, indicating that a large amount of cash remains tied up in operations. This reflects the long manufacturing cycle, milestone-based billing, testing requirements, and project-linked customer approvals in the transformer business, creating ongoing pressure on capital efficiency and collection discipline as the business scales.

**Plans / guidance**

- The Changodar transformer manufacturing expansion is near completion, with commercial production expected around Diwali; it is designed to add about 35,000 MVA of capacity, take total capacity to 75,000 MVA, and support the existing order book and the next phase of revenue growth.
- Management reaffirmed confidence in achieving FY27 guidance and said the company remains on track with its growth plans, with priorities to accelerate execution of the existing order book, ramp up expanded manufacturing capacities, advance backward integration initiatives, and maintain disciplined profitable growth.
- The company expects unutilized QIP proceeds and other bank balances, including cash and cash equivalents of about INR77 crore as of 30 September 2026, to provide funding flexibility for the planned capex program and backward integration initiatives.
- Management reiterated a focus on collection efficiency, inventory planning, and milestone execution to improve capital efficiency as the business scales, alongside disciplined capital allocation, tighter working capital management, and timely funding of capacity expansion and backward integration initiatives.
- For greenfield nuclear projects, management estimated that transformer supplies could represent about 15% to 18% of the transformer cost, and said the NPCIL Kaiga order is repetitive in nature because NPCIL is developing several nuclear power projects in India, with transformers rated at 400 kV plus.
- The company expects working capital days to begin declining by the end of the current financial year as capacity expansion and backward integration advance, supporting positive free cash flow; management also targeted working capital cycle days of roughly 120 to 130 days, with a desire to move below 120 days and toward 110 to 120 days this year.
- Management does not expect the earlier higher-cost copper and related inventory purchases to pressure margins in FY28-FY29, citing a fully functional backward integration plant that should instead provide a slight margin advantage.
- The company has about INR21,000 crore of bids and inquiries pending finalization, expects the INR1,100 crore quarterly order inflow to continue in the next two quarters, and is intentionally keeping the unexecuted order book within a 24- to 28-month execution horizon, with roughly INR7,000 crore expected to be billed over the next 18 to 24 months.
- The Changodar expansion is expected next month, adding about 35,000 MVA of capacity for roughly INR150 crore of capex and lifting total capacity to 75,000 MVA.
- The backward integration plan is expected to be completed by the first quarter, enabling 80% to 85% backward integration on the expanded capacity, with management expecting 200 to 300 basis points of margin expansion and the full effect building gradually through FY28 and FY29.
- Management reaffirmed its target of 25% growth and a full-year PAT margin of 9% to 10%, while also maintaining its target of 25% growth and beyond for the year.
- The expanded Changodar facility will produce distribution transformers, IDT transformers, renewable energy transformers, small power transformers up to 132 KV, and large power transformers up to 220 KV, and the company said it will begin work on the Moraiya EHV transformer project only after the Changodar project is finished.
- The 22,000 MVA extra-high-voltage transformer project is planned for the Moraiya facility, but work there will start only after the Changodar project is finished; the insulation and pressboard plant will add more than 30% manufacturing capacity at Moraiya once it becomes functional, and the EHV transformer plant may be ready for production from FY28 onward.
- The large PGCIL order, worth about Rs 1,000 crore, is expected to be executed over roughly 24 to 28 months, with manufacturing slated to begin in December next year.
- Management is targeting around 90% capacity utilization and said the company may reach that level this year or next year as backward integration plants come onstream, which should further improve utilization and help assess operational performance.
- The company expects to achieve USD 1 billion in revenue in late FY29 or early FY30, driven not only by transformer sales but also by bushing, pressboard, CRGO, CTC, and tank manufacturing revenues.
- The CTC backward integration plant is expected to become operational next quarter, with stabilization taking time and margin expansion expected from next financial year.
- The company said its capacity expansion and backward-integration program is already fully planned, so no additional capex or external funding is required.
- The CTC backward integration plant is being installed now, with commissioning expected before Diwali, trial runs in November and December, and commercial manufacturing targeted in the current quarter; initial output will be used entirely for TARIL transformers, about 60% of the 3,000 MTPA capacity will be captive, and market sales are expected to begin from Q1 next year.
- BESS transformer activity is still at an inquiry stage, with no current execution underway, though management expects order inflows this quarter.

**Delivered this quarter (executed actions)**

- Management completed Q2 FY27 and H1 FY27 standalone and consolidated results disclosure for the quarter and half year ended 30 September 2026, and made the transcript publicly available on the company website.
- Q2 FY27 performance improved on stronger execution, higher capacity utilization, and operating leverage, with standalone revenue rising to INR709 crore, up 66% year on year and 27% sequentially, EBITDA reaching INR114 crore, up 203% year on year and 53% quarter on quarter, and EBITDA margin expanding to 16.1% from 8.8% in Q2 FY26 and 13.3% in Q1 FY27.
- For H1 FY27, revenue was INR1,268 crore, up 35% year on year, EBITDA was INR185 crore, up 47% year on year, and EBITDA margin improved to 14.6% from 13.4% in H1 FY26.
- The company executed strong order growth in Q2 FY27, with order inflows of INR1,169 crore, up 97% year on year on a low base, and the unexecuted order book increased 32% year on year to INR7,237 crore, providing about 18 to 24 months of execution visibility.
- During the quarter and early October, the company won multiple large orders, including its first-ever nuclear power sector order from NPCIL for generator transformers at Kaiga Units 5 and 6, a large transformer order from Megha Engineering and Infrastructures Limited, an LOI from APTRANSCO, a large order from Damodar Valley Corporation for 500 MVA and 200 MVA transformers, and a GETCO order for 80 MVAr reactors, 125 MVAr reactors, and 500 MVA auto-transformers.
- The NPCIL Kaiga order was secured against competition from major transformer manufacturers, covers generator transformers for a nuclear power project, and management said similar projects should recur as NPCIL adds more nuclear capacity; for greenfield nuclear projects, the transformer equipment value is estimated at roughly 15% to 18% of transformer cost.
- The company said about 55% to 60% of the outstanding order book is in the high-voltage 400 kV-and-above class, while roughly 56% of power transformer volume was executed in the quarter.
- Management reported successful completion of dynamic short-circuit testing on three transformers, including 400 kV and 220 kV auto-transformers and power transformers, validating product performance under extreme electrical and mechanical fault conditions and supporting customer-specific qualifications.
- The Changodar manufacturing expansion is progressing to completion and will raise capacity from 12,000 MVA to 35,000 MVA, adding 25,000 MVA, with about INR150 crore of capex expected to take total company capacity to roughly 75,000 MVA and the site set to produce distribution transformers, IDT transformers, renewable-energy transformers, small power transformers up to 132 KV, and large power transformers up to 220 KV.
- Management said quarterly transformer production was approximately 9,500 MVA, and that Q2 FY27 revenue and margin expansion were supported by higher utilization at the Moraiya plant without any discrete price hike, although 7% to 8% of revenue growth was attributed to recurring price increases passed through through quarterly billing adjustments.
- Exports contributed about 8% of Q2 FY27 revenue and roughly 15% of the order book.
- The company established a UK subsidiary in September 2026 to strengthen customer support and expand its presence in the UK and European markets, while continuing backward integration projects in line with the planned timeline.
- Standalone debt was about INR575 crore, including roughly INR125 crore of long-term borrowing and around INR449 crore of short-term borrowing, with a debt-to-equity ratio of approximately 0.35x and inventory levels described as sufficient to support operations through quarter three.
- ... more in `stocks/TARIL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as one of strong growth with some near-term operating drag from expansion work. Standalone revenue rose 10% year on year to INR559 crores, while standalone EBITDA was INR87 crores, giving a 15.6% margin, and management said lower utilization at Changodar temporarily weighed on performance even as demand remained intact. Order momentum was a central emphasis: Q1 inflow reached INR2,114 crores, up 218% year on year, and the unexecuted order book stood at INR6,630 crores, up 26%, with management saying it can be executed over the next 18 to 24 months. The company described its priorities as disciplined execution, supply-chain strengthening and capacity expansion, including backward integration that should lift reliability and later support margins. Management also said leverage remains comfortable, with debt around 0.3x debt-to-equity, though working capital stayed elevated at about 170 days. FY27 guidance was reiterated at 25% revenue growth, a 16% EBITDA margin and 9% to 10% PAT margin, and management said it would only give ranges it believes it can achieve.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.2** (previous 8.2 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / electrical equipment (power transformers)

**MGS (management narrative): 8** (previous 8)
- Unexecuted order book at Rs 7,237 crore, up 32% YoY, providing 18–24 months of execution visibility
- Quarterly order inflows of Rs 1,169 crore, up 97% YoY; management guides for ~Rs 1,100 crore per quarter as sustainable
- Breakthrough first nuclear order from NPCIL (Kaiga Units 5 & 6) and a large PGCIL order of ~Rs 1,000 crore, reinforcing medium-term growth
- Capacity expansion at Changodar near completion, adding ~35,000 MVA to lift total capacity to ~75,000 MVA
- Strong operational delivery: Q2FY27 revenue Rs 709 crore (+66% YoY), EBITDA Rs 114 crore (+203% YoY), EBITDA margin expanded to 16.1% from 8.8%
- Backward integration expected to add 200–300 bps to margins over time, with 80%–85% self-sufficiency targeted on expanded capacity
- FY27 guidance reaffirmed (revenue ~Rs 3,200 crore; PAT margin 9%–10%), indicating confidence backed by recent execution

**RSS (risks from the call): 6** (previous 6)
- Working capital elevated at ~154 days, driven by ~93 inventory days and ~117 receivable days versus ~56 payable days
- Large cash tied up: inventory ~INR 654 crore and receivables ~INR 1,053 crore, reflecting long manufacturing/billing cycles
- Management mitigation: expects WC days to decline by year-end; targets ~120–130 days near term with focus on collections and milestone execution
- Funding risk limited: debt-to-equity ~0.35x; unutilized QIP proceeds and bank balances available; no additional funding expected for current expansion
- Input-cost overhang expected to ease as backward integration becomes fully functional, with no margin pressure anticipated in FY28–FY29 from earlier high-cost inventory
- No legal, regulatory, or governance issues acknowledged on the call

**BOS (brokers' opinion): 8** (previous NA)
- ICICI Direct upgraded the stock from Reduce to Buy with a target price of ₹430 vs CMP ₹356 (+21%) based on execution-led re-rating (30x FY28E EPS)
- Named catalysts with timing: Changodar capacity expansion to 35,000 MVA with commercial production around Diwali 2026
- Backward-integration via a 3,000 MTPA CTC plant to improve raw-material availability and margins (cited as central to medium-term EBITDA lift)
- All-time high unexecuted order book of ₹7,237 crore and a ₹21,000 crore enquiry pipeline underpin 18–24 month revenue visibility
- Strong order inflows of ₹1,169 crore in Q2FY27, up 97% YoY, plus recent wins (NPCIL Kaiga, Megha Engineering, DVC, GETCO) de-risk near term
- Differentiators noted: in-house design, JV-enabled 765 kV capability, and a healthy utility/industrial mix; management reiterates FY27 growth and PAT margin guidance

**BRS (brokers' risks): 8** (previous NA)
- Execution risk on capacity expansion (Changodar) and commissioning/ramp-up of the CTC backward-integration project flagged as key to margin assumptions
- Elevated standalone working capital (~154 days; target ~130) could strain cash flows if not reduced
- Order conversion risk: failure to translate the ₹21,000 crore enquiry pipeline or timing of large orders (NPCIL, DVC, GETCO) may impact revenue visibility
- Input cost/raw-material inflation risk acknowledged (partially mitigated by price-variation clauses) and utilisation shortfall vs ~90% target could pressure earnings
- Broker sentiment remains aligned and constructive (rating upgraded to Buy), with no governance/regulatory actions or fraud flags mentioned

**NPS (news positives): 9** (previous 9)
- Announced Rs 12.50 billion investment in three greenfield manufacturing plants in Gujarat, with construction already begun (Dec 2025) and commercial operations targeted for Q1 FY27-28 — a quantified, credible capacity build-out
- Management/press quantified a step-change impact: ~Rs 20 billion annual revenue potential from these new plants once fully operational
- Strong Q2 FY27 operational performance reinforces execution: revenue up 60.7% YoY to Rs 739.4 crore; EBITDA Rs 128.8 crore with 17.4% margin; order inflow Rs 1,169 crore; unexecuted order book Rs 7,237 crore (18–24 months visibility); inquiry pipeline ~Rs 21,000 crore
- Company-specific growth catalysts: entry into the nuclear power segment via NPCIL Kaiga Units 5 & 6 (order via Megha Engineering), plus a large Damodar Valley Corporation order (Rs 1–5 billion) and an order from GETCO
- Positive market validation: shares jumped 9.5–14% post-results and up to 7.4% after the capex announcement, indicating investor confidence in these developments

**NNS (news negatives): 10** (previous 10)
- No articles met the negative margin filter (margin ≤ −0.2); the coverage in the window was positive or neutral
- No enforcement actions (CBI/SEBI/ED/IT), fraud/accounting allegations, defaults, or operational incidents were reported in theme_details
- The Q2 item noted an exceptional gain component in profit, but the same piece emphasized robust underlying revenue/EBITDA growth — not a company-specific adverse event
- Price/technical commentary (e.g., prior drawdown, consolidation) reflects market movement rather than a fundamental negative development at the company

## 6. Broker reports (S3 `aiBrokerReport_output/TARIL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Direct, 2026-10-14** (Q2FY27): Buy; TP 430 (previous None); CMP 356  [`Main_TARIL_Q2FY27_b49dc0b20f875a645b4e5d7f.json`]

Thesis: The upgrade to Buy is predicated on a strong order inflow and an elevated unexecuted order book that together provide medium-term revenue visibility, supported by a large enquiry pipeline and wins from strategic customers. Management is expanding capacity (Changodar to 35,000 MVA) and pushing backward-integration projects (CTC plant) to improve raw-material availability and margins, and the firm reiterates FY27 revenue growth guidance and PAT margin targets. ICICI Direct highlights the company’s healthy mix of utility and industrial orders, in‑house design and JV relationships (765 kV capability) as structural advantages that should drive scale and profitability. The target price also embeds outer-year margin improvement and earnings multiple expansion (target cited as ₹430 using a multiple on FY28E EPS).

Catalysts: Strong order inflows and record unexecuted order book providing revenue visibility; Large enquiry pipeline of ₹21,000 crore that can convert into future orders; Changodar capacity expansion to 35,000 MVA and commencement of commercial production (timing cited around Diwali 2026); Backward-integration via CTC plant (planned 3,000 MTPA) to improve raw-material availability and margins; Management guidance for FY27 revenue growth and a PAT margin target (explicit management guidance); Major recent wins/orders (generator transformers for NPCIL’s Kaiga Units and large orders from Megha Engineering, Damodar Valley Corporation and GETCO) that de-risk near-term revenue

Risks: Lesser than expected order inflows (explicit key risk); Rise in production costs/raw-material inflation that could hamper margins (explicit key risk); Execution risks on capacity expansion (Changodar) and project ramp-up (explicitly noted); Elevated standalone working capital (noted at 154 days) that could strain cash flows if not reduced; Delay in commissioning or ramp-up of backward integration (CTC) which underpins margin assumptions; Lower-than-target capacity utilisation (management target ~90%) which would weaken revenue conversion; Failure to convert the enquiry pipeline into firm orders; Customer concentration or timing of large orders (e.g., project timing from NPCIL, DVC, GETCO) affecting revenue visibility

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/TARIL/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-27 [Greenfield Manufacturing Plant Investment and Expansion; +0.9/-0.05]: Transformers and Rectifiers (India) Ltd has announced a substantial investment of 12.50 billion rupees in three new greenfield manufacturing plants in Gujarat. Construction for these facilities began in December 2025, with commercial operations expected to commence in Q1 FY27-28. These new plants are projected to generate an annual revenue potential of approximately 20 billion rupees once fully op
- 2026-10-27 [Positive Stock Market Reaction to Investment Plans; +0.95/-0.0]: Following the announcement of its ambitious investment plans, Transformers and Rectifiers (India) Ltd's shares experienced a strong positive reaction in the market. The stock surged by as much as 7.4% (specifically noted as 5.72% and up to 7.4% at 321.85 rupees), breaking a streak of seven consecutive sessions of losses. This positive movement contributed to an approximate 10% year-to-date increas
- 2026-10-14 [Strong Q2 FY27 Financial Performance, Order Book Growth, and Strategic Expansion; +0.85/-0.05]: Transformers and Rectifiers (India) Ltd reported robust Q2 FY27 results, with consolidated net profit surging 135% YoY to Rs. 79.8 crore. This figure, however, included a significant exceptional gain of Rs. 131.5 crore. Despite this, operational performance showed strong improvement: revenue grew 60.7% YoY to Rs. 739.4 crore, and EBITDA more than doubled to Rs. 128.8 crore, with margins expanding 
- 2026-10-13 [September Quarter Financial Results; +0.05/-0.05]: Transformers and Rectifiers (India) Ltd announced its consolidated financial performance for the September quarter. The company reported a consolidated net profit of 798 million rupees and consolidated revenue from operations totaling 7.39 billion rupees for the period.
- 2026-10-02 [Large Order from Damodar Valley Corporation; +0.95/-0.0]: Transformers and Rectifiers (India) Ltd has secured a significant order from Damodar Valley Corporation. The order is valued in the range of 1 billion to 5 billion Indian Rupees, indicating a substantial addition to the company's order book and potential revenue.
- 2026-10-02 [Order from Gujarat Energy Transmission Corporation; +0.7/-0.0]: Transformers and Rectifiers (India) Ltd has received an order from Gujarat Energy Transmission Corporation. While the specific value or size of this order is not disclosed, it signifies continued business activity and order intake for the company.
- 2026-10-02 [New Order Wins; +0.95/-0.0]: Transformers and Rectifiers (India) Ltd has secured multiple new orders. These include an order valued between 1 billion and 5 billion rupees, a large order from Damodar Valley Corporation, and another order from Gujarat Energy Transmission Corporation.
- 2026-10-01 [Impact of PM-DHARA Scheme on Demand; +0.9/-0.0]: The Union Cabinet's approval of the Rs.1.86 lakh crore PM-DHARA Scheme, aimed at strengthening power transmission infrastructure and deploying renewable energy, is expected to significantly boost demand for transformer manufacturers like TARIL. This scheme, with Rs.1.36 lakh crore earmarked for intra-state transmission, aligns with India's target of 500 GW renewable energy by 2030, creating substa
- 2026-10-01 [Manufacturing Expansion and Backward Integration; +0.8/-0.0]: TARIL has significantly expanded its installed manufacturing capacity from 40,000 MVA to over 75,000 MVA, with production reaching a record 33,763 MVA in FY26 (up from 29,118 MVA in FY25). The company is also strengthening capabilities through backward integration into CTC, pressboard, RIP bushings, and fabrication, aiming to fulfill 80-85% of raw material requirements internally, which is expecte
- 2026-10-01 [Robust Order Book and Entry into Nuclear Sector; +0.95/-0.0]: TARIL ended FY26 with an unexecuted order book of Rs.5,005 crore and inquiries exceeding Rs.23,000 crore. Order inflow jumped 218% year-on-year in the June quarter to Rs.2,114 crore, boosting the order book to Rs.6,630 crore as of June 30. Notably, the company secured a large order from Megha Engineering and Infrastructures for NPCIL's Kaiga Units 5 and 6, marking its strategic entry into the nucl
- 2026-10-01 [Share Price Movement and Technical Outlook; +0.4/-0.2]: TARIL's share price jumped 10% following the PM-DHARA announcement, though it remains below its 52-week high. While the stock has seen short-term declines (6% in 1 month, 10% in 3 months, 40% in 1 year), it has delivered multibagger returns of over 2,000% in five years. Technical analysis suggests sideways consolidation between Rs.280-285 (support) and Rs.325 (resistance) until a decisive breakout

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 97% % (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 7,237 INR cr (30.09.2026, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: 66% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 16.1% % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: 35,000 MVA (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B: 154 days (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

