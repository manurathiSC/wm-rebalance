# KRN: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); qs (target_period Q1FY27 (not Q2FY27)); qs_as_of (as_of 2026-09-07 before results_cutoff); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**KRN Heat Exchanger and Refrigeration Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/KRN/`.

- **ai_dc** (SCNM_0027): held, start weight 6.09%; sub-sector **cooling** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/KRN.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: KRN
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/KRN/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/KRN/screener/Q2FY27/transcript_Oct_2026.txt", kind: concall_transcript, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-30}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Fin & tube, bar & plate, refrigerator components, complete HVAC systems, bus AC and tubing are equipment and components for HVAC, refrigeration, data-centre and railway use. Raw material is about 70 per cent of revenue (d) 224.87 / 319.14, passed through with a quarterly lag, so part of the margin behaves like a commodity converter."
template_fit_source: "deck p.28 (Q2 FY27 raw material 224.87, revenue 319.14); concall: transcript_Oct_2026.txt p.4, p.12-13 (quarterly price pass-through)"
segments:
  - {name: "Fin & Tube", what_it_does: "condenser, chilled-water, fluid/steam and heating coils for HVAC, refrigeration and data-centre cooling; the only product exported so far (mgmt)", share: "not_in_this_document", base: "n/a", source: "deck p.16; concall: transcript_Oct_2026.txt p.10"}
  - {name: "Bar & Plate", what_it_does: "charge air coolers, radiators, oil coolers and transformer oil coolers for railway, off-road, mining and agri uses; mgmt says margin slightly above fin & tube", share: "not_in_this_document", base: "n/a", source: "deck p.17; concall: transcript_Oct_2026.txt p.10-11"}
  - {name: "Refrigerator components", what_it_does: "air cooling units, ammonia and frost-free evaporators, wire-on-tube condensers for cold storage and household fridges; mgmt says margin slightly below fin & tube", share: "not_in_this_document", base: "n/a", source: "deck p.19; concall: transcript_Oct_2026.txt p.11"}
  - {name: "Complete HVAC systems", what_it_does: "adiabatic coolers, V-type dry coolers, evaporative condensers, LT-HT remote radiators, rooftop systems; mgmt says margin above fin & tube as parts are made in-house; cold-storage units named as next line", share: "not_in_this_document", base: "n/a", source: "deck p.18; concall: transcript_Oct_2026.txt p.8, p.11"}
  - {name: "Sheet metal, tubings and technical tubes", what_it_does: "sheet metal parts, SS components, tubing, headers and inner-grooved tubes used in KRN's own heat exchangers and HVAC lines", share: "not_in_this_document", base: "n/a", source: "deck p.21; concall: transcript_Oct_2026.txt p.11"}
  - {name: "Bus air conditioning", what_it_does: "electric and ice bus AC for city, school, staff and electric buses; Bus AC division acquired from Sphere Refrigeration Systems (2025-26); supplies started to one OEM and several body builders added; mgmt puts the India market at about Rs 1,000 cr, growing 25-30 per cent", share: "not_in_this_document", base: "n/a", source: "deck p.9, p.20; concall: transcript_Oct_2026.txt p.3, p.8, p.10"}
  - {name: "Railway HVAC", what_it_does: "cab air conditioning prototype built; plant approval awaited before tenders; mgmt expects about Rs 20 cr of Indian Railway revenue by next year", share: "not_in_this_document", base: "n/a", source: "deck p.7, p.17 (list only); concall: transcript_Oct_2026.txt p.8"}
  - {name: "Data-centre cooling (not a reported segment)", what_it_does: "heat exchangers, dry air coolers and open-top condensers for data-centre chillers and CDO, domestic and export; liquid-cooling brazed plate exchanger in development", share: "about 36 per cent of Q2 FY27 revenue (d) 116 / 319.14; about 31.5 per cent of H1 FY27 revenue (d) 180 / 571.45", base: "company revenue figures; concall does not state the base", source: "concall: transcript_Oct_2026.txt p.15 (Q2 116 cr), p.4 (H1 about 180 cr)"}
  - {name: "KRN HVAC Products Pvt Ltd (wholly owned subsidiary)", what_it_does: "set up in the 2025-26 integration; second plant at Neemrana (land 840,127.97 sq ft); holds the new capacity mgmt expects to run at about 80 per cent in FY28", share: "not_in_this_document (no subsidiary P&L in pack)", base: "n/a", source: "deck p.9, p.13; concall: transcript_Oct_2026.txt p.7"}
  - {name: "In-house test laboratory", what_it_does: "tests own products (pressure drop, capacity); NABL accreditation expected in 4-5 weeks, then AHRI; outside testing business planned after both (named Thermotech by analyst)", share: "n/a (no revenue in pack)", base: "n/a", source: "concall: transcript_Oct_2026.txt p.14"}
  - {name: "Bangalore facility (planned)", what_it_does: "new South India facility; some capacity to move there after next year", share: "n/a (no revenue or capex in pack)", base: "n/a", source: "concall: transcript_Oct_2026.txt p.11"}
company_leads_with:
  - {fact: "Q2 FY27 revenue Rs 319.14 cr, +109.86% YoY (Q2 FY26 Rs 152.07 cr); H1 FY27 revenue Rs 571.45 cr, +113.75% YoY", period: "Q2 FY27 / H1 FY27", base: consolidated, source: "deck p.27, p.28"}
  - {fact: "Data-centre revenue Rs 116 cr in Q2 FY27 vs Rs 18 cr in Q2 FY26; H1 FY27 about Rs 180 cr vs about Rs 38 cr in H1 FY26", period: "Q2 FY27 / H1 FY27", base: "not stated by company", source: "concall: transcript_Oct_2026.txt p.15 (Q2), p.4 and p.15 (H1)"}
  - {fact: "Export revenue H1 FY27 Rs 125.8 cr, +192% YoY, 22.01 per cent of revenue (16 per cent in H1 FY26); US is 43.75 per cent of export revenue", period: "H1 FY27", base: consolidated, source: "deck p.29; concall: transcript_Oct_2026.txt p.3"}
  - {fact: "Q2 FY27 EBITDA margin 15.27% vs 19.90% in Q2 FY26; mgmt attributes about 3-4 points to freight (about 1.8-2 points), material cost (about 1.8-2 points) and Daikin pass-through", period: "Q2 FY27", base: consolidated, source: "deck p.28; concall: transcript_Oct_2026.txt p.4"}
  - {fact: "Capacity utilisation at Neemrana about 50 per cent expected in FY27, about 80 per cent in FY28; mgmt sees about 30 per cent capacity growth after that at current utilisation", period: "FY27 / FY28", base: "plant, not stated", source: "concall: transcript_Oct_2026.txt p.7, p.11"}
  - {fact: "Export share target: 50 per cent for fin & tube only by FY28 (from about 22 per cent); mgmt expects export growth of 60-80 per cent next year", period: "FY28", base: "fin & tube exports (mgmt)", source: "concall: transcript_Oct_2026.txt p.4, p.7"}
  - {fact: "Liquid-cooling brazed plate heat exchanger: no production in FY27; revenue expected from FY29 (mgmt)", period: "FY29", base: "n/a", source: "concall: transcript_Oct_2026.txt p.13"}
kpis:
  - {id: revenue, name_in_document: "Revenue From Operations", unit: "Rs cr", disclosed: yes, where: "deck p.26, p.27, p.28, p.31", kind: own, latest: {value: 319.14, period: "Q2 FY27", base: consolidated, source: "deck p.28"}}
  - {id: ebitda_margin, name_in_document: "EBITDA (%)", unit: "%", disclosed: yes, where: "deck p.26, p.27, p.28", kind: own, latest: {value: 15.27, period: "Q2 FY27", base: consolidated, source: "deck p.28"}}
  - {id: pat, name_in_document: "Net Profit", unit: "Rs cr", disclosed: yes, where: "deck p.26, p.27, p.28, p.31", kind: own, latest: {value: 36.11, period: "Q2 FY27", base: consolidated, source: "deck p.28"}}
  - {id: export_share, name_in_document: "Export Sales share", unit: "%", disclosed: yes, where: "deck p.15, p.29; concall p.3", kind: own, latest: {value: 22.01, period: "H1 FY27", base: consolidated, source: "deck p.29"}}
  - {id: data_centre_revenue, name_in_document: "data center revenue (verbal)", unit: "Rs cr", disclosed: "concall only", where: "concall p.4, p.15", kind: own, latest: {value: 116, period: "Q2 FY27", base: "not stated", source: "concall: transcript_Oct_2026.txt p.15"}}
  - {id: capacity_utilisation, name_in_document: "capacity utilisation (verbal)", unit: "%", disclosed: "concall only", where: "concall p.7, p.11", kind: own, latest: {value: "about 50 expected for FY27 (not an actual)", period: "FY27", base: "plant", source: "concall: transcript_Oct_2026.txt p.7"}}
  - {id: operating_cash_flow, name_in_document: "Cash Flow from Operating Activities", unit: "Rs cr", disclosed: yes, where: "deck p.31", kind: own, latest: {value: -113.80, period: "FY26", base: consolidated, source: "deck p.31"}}
  - {id: top_customer_share, name_in_document: "Daikin share (verbal)", unit: "%", disclosed: "concall only", where: "concall p.7", kind: own, latest: {value: "about 20 (this year, per mgmt)", period: "FY27", base: "company revenue, not stated", source: "concall: transcript_Oct_2026.txt p.7"}}
guidance:
  - {item: "Revenue FY27", status: given, value: "about Rs 1,250 cr or more if no force majeure or US trade disruption; mgmt said 'we can achieve what you said' to the analyst's figure, earlier guide about Rs 1,200 cr", source: "concall: transcript_Oct_2026.txt p.5, p.8"}
  - {item: "Export revenue FY27", status: given, value: "about Rs 250 cr, up from an earlier Rs 200 cr guide", source: "concall: transcript_Oct_2026.txt p.4, p.5"}
  - {item: "EBITDA margin FY27", status: given, value: "analyst read 17-18 per cent; mgmt: Q3 about flat vs Q2 (15.27 per cent), Q4 slightly up, plus or minus 1-2 points; freight stays high in Q3", source: "concall: transcript_Oct_2026.txt p.4, p.6"}
  - {item: "Export mix", status: given, value: "50 per cent export for fin & tube by FY28 (mgmt: 'for fin-and-tube heat exchanger only, not total revenue')", source: "concall: transcript_Oct_2026.txt p.7"}
  - {item: "Capacity utilisation", status: given, value: "about 50 per cent FY27; about 80 per cent FY28", source: "concall: transcript_Oct_2026.txt p.7, p.11"}
  - {item: "Revenue potential at 100% utilisation", status: none_stated_by_company, value: "mgmt declined to confirm the analyst's Rs 1,800 cr figure; said metal prices move it", source: "concall: transcript_Oct_2026.txt p.7"}
  - {item: "Data-centre order book", status: none_stated_by_company, value: "no order-book value disclosed; rolling orders open 1-2 months, firm projects 3-4 months", source: "concall: transcript_Oct_2026.txt p.4, p.5"}
  - {item: "Indian Railway HVAC revenue", status: given, value: "about Rs 20 cr by next year", source: "concall: transcript_Oct_2026.txt p.8"}
  - {item: "Bus AC market share", status: given, value: "target about 15 per cent; mgmt says slightly below that now, Q3 may be better", source: "concall: transcript_Oct_2026.txt p.10"}
  - {item: "Liquid-cooling product revenue", status: given, value: "no production in FY27; revenue after FY28, maybe FY29", source: "concall: transcript_Oct_2026.txt p.13"}
  - {item: "Working capital and cash flow", status: given, value: "positive working-capital and cash-flow effect expected by end FY27, conditional on inventory control, factoring and buyer credit (mgmt)", source: "concall: transcript_Oct_2026.txt p.6, p.12"}
  - {item: "Government incentives (PLI, RIPS)", status: given, value: "eligible; booked only after firm government certificate, not in other income yet (mgmt)", source: "concall: transcript_Oct_2026.txt p.6"}
  - {item: "Capex plan", status: not_in_this_document, value: null, source: "deck (whole), concall read; no capex amount stated"}
  - {item: "Bangalore facility size and cost", status: not_in_this_document, value: null, source: "concall: transcript_Oct_2026.txt p.11 names the plan only"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, dc_order_growth]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (default)"]
  reason: "Equipment maker in a data-centre and HVAC capacity upcycle: earnings against the 5-year average read with data-centre order growth; part of margin is raw-material pass-through with a lag, so check margin beside the multiple."
  follows: "ai_dc/cooling note section 4 (equipment_upcycle default kept); no sotp, data-centre cooling is a product use inside one business, not a reported segment"
  needs_input:
    - "dc_order_growth: only data-centre revenue (Q2 FY27 Rs 116 cr, H1 about Rs 180 cr, concall) is in valuation_inputs; no order book or history, metric not computed by code"
    - "net debt at 30-Sep-26 not in pack (deck has FY24-FY26 only); code uses FY-end, before the QIP"
    - "revenue split by product and new-customer revenue: not disclosed, management to mail"
valuation_inputs:
  - {fact: "Share price Rs 1,207.50; market capitalisation Rs 7,904.11 cr; 52-week high-low Rs 1,687.00 / 589.80", share_count: "6,54,58,486 (deck p.33); date of count not stated on p.33", source: "deck p.33"}
  - {fact: "Market cap check (d) 65,458,486 x 1,207.50 = Rs 7,904.11 cr", share_count: "6,54,58,486", source: "deck p.33"}
  - {fact: "Borrowings: current 187.10 + non-current 0.21 = 187.31 cr (d); lease liabilities nil", balance_sheet_date: "31-Mar-26 (FY26, before the QIP referred to in concall)", base: consolidated, source: "deck p.32"}
  - {fact: "Cash and bank balance Rs 46.44 cr", balance_sheet_date: "31-Mar-26 (FY26, before the QIP referred to in concall)", base: consolidated, source: "deck p.32"}
  - {fact: "Net debt at 30-Sep-26 not in pack (H1 FY27 balance sheet not in deck)", source: "gap; deck p.32 has FY24-FY26 only"}
  - {fact: "Equity book FY26: share capital Rs 62.16 cr + reserves Rs 511.84 cr = Rs 574.00 cr (d)", balance_sheet_date: "31-Mar-26", base: consolidated, source: "deck p.32"}
  - {fact: "FY26 revenue Rs 600.06 cr, EBITDA Rs 112.48 cr, PAT Rs 76.47 cr", period: "FY26", base: consolidated, source: "deck p.31"}
  - {fact: "H1 FY27 EBITDA Rs 97.81 cr, PAT Rs 69.01 cr (EPS Rs 10.72)", period: "H1 FY27", base: consolidated, source: "deck p.28"}
  - {fact: "Data-centre revenue Q2 FY27 Rs 116 cr; H1 FY27 about Rs 180 cr (company figure; perimeter not stated)", period: "Q2 FY27 / H1 FY27", base: "not stated", source: "concall: transcript_Oct_2026.txt p.15, p.4"}
  - {fact: "Daikin about 20 per cent of revenue this year (mgmt); Daikin price up about 30 per cent with KRN bottom line fixed", source: "concall: transcript_Oct_2026.txt p.4, p.7"}
  - {fact: "Revenue split by product and new-customer revenue not disclosed in pack; mgmt will send by mail", source: "concall: transcript_Oct_2026.txt p.10, p.15 (gap)"}
  - {fact: "Q2 FY27 borrowings and cash at 30-Sep-26 not in pack", source: "gap"}
break_signals:
  - {signal: "Operating cash flow FY26 Rs -113.80 cr vs Rs +21.44 cr FY25", source: "deck p.31"}
  - {signal: "Inventory Rs 272.91 cr FY26 vs Rs 95.85 cr FY25 (d) +185 per cent; trade receivables Rs 174.71 cr vs Rs 92.96 cr (d) +88 per cent", source: "deck p.32"}
  - {signal: "Current borrowings Rs 187.10 cr FY26 vs Rs 32.04 cr FY25 (d) about 5.8x", source: "deck p.32"}
  - {signal: "Q2 FY27 EBITDA margin 15.27% vs 19.90% a year earlier; mgmt puts 3-4 points on freight, material and Daikin pricing, with Q3 expected flat", source: "deck p.28; concall: transcript_Oct_2026.txt p.4"}
  - {signal: "Daikin about 20 per cent of revenue; its price rose about 30 per cent while KRN's bottom line stayed fixed (mgmt)", source: "concall: transcript_Oct_2026.txt p.4, p.7"}
  - {signal: "Copper tube supply under BIS rules: imports of the IGT tube capped at 50 per cent of last year for domestic use (mgmt); export advance licence used", source: "concall: transcript_Oct_2026.txt p.9, p.13"}
  - {signal: "Export share 22.01 per cent of H1 FY27 revenue vs about 16 per cent in H1 FY26 (shift toward export)", source: "deck p.29; concall: transcript_Oct_2026.txt p.3"}
web_facts: []
flags: []
```

## B. KPI values for KRN (`cycles/2026Q4/data/kpi/kpi_values.csv`, 40 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 319 | 152 (Q2 FY26) | 252 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 49 | 30 (Q2 FY26) | 49 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 15 | 20 (Q2 FY26) | 19 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 7 | 2 (Q2 FY26) | 3 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 3 | 1 (Q2 FY26) | 3 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 7 | 5 (Q2 FY26) | 6 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 46 | 27 (Q2 FY26) | 42 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 36 | 18 (Q2 FY26) | 33 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 5.52 | 2.9 (Q2 FY26) | 5.03 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 18.1336 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 187.313 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 176.916 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 115.032 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 65.6905 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue |  | Q2 FY27 | 319.14 | 152.07 (Q2 FY26; p.28) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-30 | extract | ok | Q1 FY27 revenue not printed in pack |
| ebitda_margin |  | Q2 FY27 | 15.27% | 19.90% (Q2 FY26; p.28) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-30 | extract | ok | Q1 FY27 EBITDA margin not printed in pack |
| pat |  | Q2 FY27 | 36.11 | 18.02 (Q2 FY26; p.28) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-30 | extract | ok | Net Profit line; Q1 FY27 PAT not printed in pack |
| export_share |  | H1 FY27 | 22.01% | 16% (H1 FY26; p.3; screener/Q2FY27/transcript_Oct_2026.txt) | not disclosed | 16.57 (31-Mar-2026; p.15) | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-30 | extract | ok | Export Sales share of H1 revenue; domestic 77.99%; Previous-quarter share not printed in pack; FY26 export share in Revenue Mix and Export M |
| data_centre_revenue |  | Q2 FY27 | 116 | 18 (Q2 FY26; p.15) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/transcript_Oct_2026.txt: p.15 | 2026-10-30 | extract | ok | verbal on call; data centre revenue Q2; Q1 FY27 data centre revenue not printed in pack |
| capacity_utilisation |  | FY27 | 50% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/transcript_Oct_2026.txt: p.7 | 2026-10-30 | extract | ok | said around 50% (verbal); FY26 utilisation not printed; 80% is a FY28 target |
| operating_cash_flow |  | FY26 | -113.80 | 21.44 (FY25; p.31) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.31 | 2026-10-30 | extract | ok | FY26 column; Annual row: no previous-quarter column |
| top_customer_share |  | FY27 | 20% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/transcript_Oct_2026.txt: p.7 | 2026-10-30 | extract | ok | said around 20% from Daikin (verbal); Prior-year share not printed in pack; searched deck and concall |
| dc_cooling_orders | yes | H1 FY27 | 180 | 38 (H1 FY26; p.4) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/transcript_Oct_2026.txt: p.4 | 2026-10-30 | extract | definition_changed | H1 data centre achieved (verbal), not Q2 orders; order book not disclosed; H1 FY26 about 38; Previous-quarter split not printed in pack |
| segment_growth_margin | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-30 | extract | not_disclosed | searched deck and concall |
| capacity_additions | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-30 | extract | not_disclosed | searched deck and concall |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_fy27 | if there is nothing like force majeure side or some traffic side from U.S.A., I think we can achieve what you said | FY27 | screener/Q2FY27/transcript_Oct_2026.txt: p.5 | 2026-10-30 | ok | Rs 1,200 cr figure was analyst's; mgmt agreed |
| guidance_export_revenue_fy27 | now we are expecting more than INR200 crores, it can be reached around INR250 crores | FY27 | screener/Q2FY27/transcript_Oct_2026.txt: p.4 | 2026-10-30 | ok | export revenue; earlier guide INR200 cr |
| guidance_ebitda_margin_fy27 | So maybe you can consider on same what you said. | FY27 | screener/Q2FY27/transcript_Oct_2026.txt: p.4 | 2026-10-30 | ok | 17-18% EBITDA range was analyst's figure; Q3 flat, Q4 slightly up |
| guidance_export_mix | For fin-and-tube heat exchanger only, not total revenue. | FY28 | screener/Q2FY27/transcript_Oct_2026.txt: p.7 | 2026-10-30 | ok | 50% export target; analyst reads it as FY28 |
| guidance_capacity_utilisation | this year, we are going to achieve around 50% | FY27 | screener/Q2FY27/transcript_Oct_2026.txt: p.7 | 2026-10-30 | ok | FY28 80% also said (p.7, p.11) |
| guidance_revenue_potential_at_100_utilisation | not given |  |  | 2026-10-30 | not_disclosed | searched deck and concall; mgmt declined to size (p.7) |
| guidance_data_centre_order_book | we have almost more than like you can say this year, INR50 crores plus order as on today | current | screener/Q2FY27/transcript_Oct_2026.txt: p.4 | 2026-10-30 | ok | export-side order; data-centre split not stated; no DC order book disclosed |
| guidance_indian_railway_hvac_revenue | we are expecting around INR20 crores of revenue from Indian Railway, particular to HVAC system by next year | next year | screener/Q2FY27/transcript_Oct_2026.txt: p.8 | 2026-10-30 | ok | period as printed; railway plant approval pending |
| guidance_bus_ac_market_share | what we said 15% so slightly, we are maybe lower side compared to this H1 | not stated | screener/Q2FY27/transcript_Oct_2026.txt: p.10 | 2026-10-30 | ok | bus AC market share aim; Q3 expected better |
| guidance_liquid_cooling_product_revenue | But after next '28, maybe '29, we will have some revenue in particular from this product. | after next '28, maybe '29 | screener/Q2FY27/transcript_Oct_2026.txt: p.13 | 2026-10-30 | ok | liquid-cooling brazed heat exchanger; no production next FY |
| guidance_working_capital_and_cash_flow | you can be able to see by end of this year, you will see some positive things about working capital for sure | end of this year (FY27) | screener/Q2FY27/transcript_Oct_2026.txt: p.6 | 2026-10-30 | ok | cash flow linked to working capital |
| guidance_government_incentives_pli_rips | our auditor will report in next year only once we have a certificate | this year | screener/Q2FY27/transcript_Oct_2026.txt: p.6 | 2026-10-30 | ok | PLI and RIPS incentives; not in other income until certified |
| guidance_capex_plan | not given |  |  | 2026-10-30 | not_disclosed | searched deck and concall |
| guidance_bangalore_facility_size_and_cost | not given |  |  | 2026-10-30 | not_disclosed | searched deck and concall; plan named (p.11), no size or cost |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'dc_order_growth']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (default)']
- reason: Equipment maker in a data-centre and HVAC capacity upcycle: earnings against the 5-year average read with data-centre order growth; part of margin is raw-material pass-through with a lag, so check margin beside the multiple.; follows: ai_dc/cooling note section 4 (equipment_upcycle default kept); no sotp, data-centre cooling is a product use inside one business, not a reported segment; needs input: ['dc_order_growth: only data-centre revenue (Q2 FY27 Rs 116 cr, H1 about Rs 180 cr, concall) is in valuation_inputs; no order book or history, metric not computed by code', 'net debt at 30-Sep-26 not in pack (deck has FY24-FY26 only); code uses FY-end, before the QIP', 'revenue split by product and new-customer revenue: not disclosed, management to mail']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 6356.0 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 176.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 176.92 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 163.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/KRN/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 6532.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 40.08 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 55.2543 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 142.79 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 6.8 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.667 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 6.8 (DB freeze 2026-12-04) |
| pb | 11.0733 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.0 | % | ok | screener | stocks/KRN/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 6,356 cr; rank (trading universe) 740; GICS Building Products; last results 2026-10-29.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 156 cr | 14 cr | 9.2 | 11 cr | 1.70 |  | 0.87 | 4 cr | 2 cr |
| 2023 | 247 cr | 46 cr | 18.7 | 32 cr | 5.20 | 75.9 | 0.62 | 5 cr | -9 cr |
| 2024 | 308 cr | 55 cr | 17.7 | 39 cr | 6.36 | 41.5 | 0.67 | 17 cr | -53 cr |
| 2025 | 430 cr | 66 cr | 15.3 | 53 cr | 8.51 | 16.8 | 0.07 | 21 cr | -130 cr |
| 2026 | 600 cr | 95 cr | 15.9 | 76 cr | 12.23 | 14.3 | 0.33 | -114 cr | -361 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 115 cr; 1y / 3y TTM NI CAGR 94.846 / ; quality comment: valid data
- Net debt Rs 177 cr at 31-Mar-26 (total debt 187 - cash 11, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 177 cr at 30-Sep-26; gross debt FY22 22, FY23 37, FY24 87, FY25 33, FY26 187. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 11.07; P/E 55.3; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth 90.023; FY1 / FY2 EPS growth  / 
- Price: close 971.00; change 1m / 3m / 6m / 1y -15.4% / -36.4% / -16.3% / 19.3%; distance from 52-week high -42.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 65.69% (0.00 pp), MF 3.35% (0.22 pp), FII 8.98% (0.12 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 0.5 (3m ago 0.5)
- Quant percentiles: quality 10.86, STG 100, LTG 79.8386, value 26.1818, RS 1y 69.0604, momentum 21.8602; bottom-quintile: quality [cutoff: 0.98185, got: 0.7325], momentum [cutoff: 0.70165, got: 0.67], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 96.6102 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.204 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 3.714 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.3459 | >= 2.5 |
| default probability (SDP) | 0.1033 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  change_1m [cutoff: -0.03469, got: -0.1536], change_3m [cutoff: -0.17797, got: -0.3643], 52wk_dist [cutoff: -0.3603, got: -0.4244], quality_score [cutoff: 0.98185, got: 0.7325], momentum_score [cutoff: 0.70165, got: 0.67], .
Liquidity: avg Rs 49.0103 cr/day; % days 96.6102; one-mil % 0.204; max 3.714.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/KRN/quarterly.csv` <- https://www.screener.in/company/KRN/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 91.0 | 28.0 | 18.0 | 20.0 | 1.0 | 17.0 | 12.0 | 1.98 |
| Dec 2024 | 111.0 | 70.0 | 16.0 | 14.0 | 5.0 | 19.0 | 14.0 | 2.21 |
| Mar 2025 | 132.0 | 60.0 | 19.0 | 14.0 | 4.0 | 21.0 | 15.0 | 2.39 |
| Jun 2025 | 115.0 | 20.0 | 18.0 | 15.0 | 4.0 | 18.0 | 12.0 | 2.0 |
| Sep 2025 | 152.0 | 67.0 | 30.0 | 20.0 | 2.0 | 27.0 | 18.0 | 2.9 |
| Dec 2025 | 153.0 | 37.0 | 31.0 | 20.0 | 2.0 | 26.0 | 23.0 | 3.65 |
| Mar 2026 | 179.0 | 36.0 | 34.0 | 19.0 | 2.0 | 27.0 | 23.0 | 3.76 |
| Jun 2026 | 252.0 | 119.0 | 49.0 | 19.0 | 3.0 | 42.0 | 33.0 | 5.03 |
| Sep 2026 | 319.0 | 110.0 | 49.0 | 15.0 | 7.0 | 46.0 | 36.0 | 5.52 |

## 3. Return since the last rebalance

- ai_dc: -24.6% (2026-09-17 -> 2026-12-03); vs benchmark -30.7 pp; contribution -1.5 pp; sub-sector 3.7 pp; stock-specific -34.4 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/KRN/Q2FY27/`)

Not in S3. Transcript from screener.in (Oct 2026): `stocks/KRN/screener/Q2FY27/transcript_Oct_2026.txt` (read it in full; quarter check: ok: Q2 FY27 x3, second quarter x2). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-09-07 (target Q1FY27); **QS 9.0**; no previous file; NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA**
- no concall score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**RSS (risks from the call): NA**
- no concall score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**BOS (brokers' opinion): NA**
- no broker score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**BRS (brokers' risks): NA**
- no broker score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**NPS (news positives): 8**
- Company approved a INR 2.35 billion capital infusion into wholly owned subsidiary KRN HVAC Products Pvt Ltd to fund working capital (2026-06-09/10) — a clear, company-specific expansion move
- Subsidiary reported turnover jump from INR 151.5 million in FY25 to INR 2.18 billion in FY26, evidencing a step-change in scale that the funding supports
- Market reaction: stock rose ~2% to a 4-week high on the announcement, with ~60% YTD gains cited alongside the news, indicating perceived positive impact
- June-quarter results reported consolidated revenue of INR 2.52 billion and net profit of INR 329 million (2026-08-12), providing supportive operating context; article cleared the +0.2 margin filter

**NNS (news negatives): 10**
- No articles entered the NNS candidate pool: all items showed negative = 0.0 and margin ≥ +0.2
- No enforcement, fraud, default, or bankruptcy terms (CBI/IT/SEBI/ED, fraud, default) appeared in theme_name or theme_details
- Coverage focused on growth funding and profitable quarterly results; no company-specific setbacks (missed guidance, disputes, executive exits, regulatory orders) were reported within the window
- The duplicated items relate to the same positive capital infusion; after deduplication, no independent negative development remains

## 6. Broker reports (S3 `aiBrokerReport_output/KRN/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/KRN/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-29 [Q3 Financial Results; +0.1/-0.0]: KRN Heat Exchanger and Refrigeration Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 3.19 billion rupees and a consolidated net profit of 361.1 million rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC / commercial cooling orders** (`dc_cooling_orders`, shared; ai_dc / cooling): named DC projects; commercial projects order book. row in B: 180 Rs cr (H1 FY27, definition_changed)
- **Segment growth and margin** (`segment_growth_margin`, shared; ai_dc / cooling): projects / commercial refrigeration segment. row in B:  as printed (Q2 FY27, not_disclosed)
- **Capacity** (`capacity_additions`, shared; ai_dc / cooling): heat exchanger / chiller capacity additions (KRN). row in B:  as printed (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

