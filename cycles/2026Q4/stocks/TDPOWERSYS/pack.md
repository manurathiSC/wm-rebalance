# TDPOWERSYS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**TD Power Systems Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/TDPOWERSYS/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 6.01%; sub-sector **electrical_infra** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/TDPOWERSYS.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: TDPOWERSYS
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (quarter ended 30 Sep 2026)", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/TDPOWERSYS/screener/Q2FY27/transcript_Nov_2026.txt", kind: concall_transcript, period: "Q2 FY27 / H1 FY27 (call held 2026-11-13)", doc_date: 2026-11-13}
business_type: equipment_upcycle
template_fit: fits
template_fit_reason: "Manufacturer of rotating electrical machines (turbine, engine, hydro and gas-turbine generators, motors, traction motors) sold on order book with in-house manufacturing. Revenue split by segment is not in the pack, only the order book split, so fit is judged from the business description."
template_fit_source: "deck p.7, p.26-27, p.29; transcript p.3-4"
segments:
  - {name: "Generators for steam and gas turbines (STG)", what_it_does: "generators up to 250 MVA for steam and gas turbines; steel-industry units of 45-60 MW at 11 kV; exports to European OEMs and energy majors (ORC, process)", share: "not_in_this_document (order book split only)", base: "n/a", source: "deck p.7, p.26"}
  - {name: "Gas engine generators", what_it_does: "generators up to 25 MVA for gas and diesel engines; serial-production orders for data-centre and distributed power, 13.8 kV", share: "not_in_this_document", base: "n/a", source: "deck p.7, p.27"}
  - {name: "Gas turbine generator segment (major US gas-turbine OEM and a second global OEM)", what_it_does: "volume orders for gas-turbine programmes in the Americas and Central Asia; management says it is tied to one of three large gas-turbine makers", share: "not_in_this_document", base: "n/a", source: "deck p.27; transcript p.16"}
  - {name: "Hydro generators", what_it_does: "vertical and horizontal hydro generators (up to 45 MVA per deck p.7); largest vertical hydro order from Nepal; main markets Nepal and Vietnam", share: "not_in_this_document", base: "n/a", source: "deck p.7, p.27; transcript p.17"}
  - {name: "Motors (induction, synchronous, traction)", what_it_does: "induction and synchronous motors (new vertical started 2022); traction motor stators and rotors for Alstom", share: "not_in_this_document", base: "n/a", source: "deck p.5, p.7"}
  - {name: "Railways (export and domestic e-locomotive)", what_it_does: "traction-related products for railways", share: "7.3% of order book (d) 1.4% exports + 5.9% domestic railways, Rs 318 mn + Rs 1,378 mn", base: "order book 30 Sep 2026", source: "deck p.29; transcript p.3"}
  - {name: "Spares and aftermarket", what_it_does: "spares and aftermarket", share: "0.7% of order book (Rs 161 mn)", base: "order book 30 Sep 2026", source: "deck p.29"}
  - {name: "Turkey business (Istanbul factory)", what_it_does: "local production in Turkey, serving European orders", share: "1.9% of order book (Rs 449 mn)", base: "order book 30 Sep 2026", source: "deck p.24, p.29"}
  - {name: "Siemens Energy 2-pole generator build-to-print project (4th plant)", what_it_does: "manufacture and supply of large 2-pole generators (125-325 MW range per analyst question) under Siemens Energy orders; new plant, groundbreaking (Bhoomi Puja) 19 Nov 2026, location not stated in pack; ready target CY Q1 2028 (outer limit), ramp FY28-29, 70-80% utilisation by FY30 (management)", share: "not_in_this_document (orders booked, not quantified)", base: "n/a", source: "transcript p.5, p.8-9; deck p.5 (2012 Siemens licence up to 250 MVA)"}
  - {name: "Own-design 100 MW 2-pole generators", what_it_does: "investment in own design and capacity for 2-pole generators of about 100 MW; management sees big growth here", share: "not_in_this_document", base: "n/a", source: "transcript p.9"}
company_leads_with:
  - {fact: "Q2 FY27 total income Rs 8,414 mn (Rs 841 cr), +85% YoY; EBITDA Rs 1,737 mn, margin 20.6%, +102% YoY; PAT Rs 1,237 mn, +106%", period: "Q2 FY27", base: "consolidated", source: "deck p.28, p.30"}
  - {fact: "H1 FY27 total income Rs 14,815 mn, +79% YoY; EBITDA margin 19.9%; H1 consolidated order inflow Rs 15,585 mn, +70% YoY, 90% from exports", period: "H1 FY27", base: consolidated, source: "deck p.26, p.28, p.30"}
  - {fact: "FY27 final revenue guidance upgraded to Rs 2,900-3,000 cr (Rs 29,000-30,000 mn); H1 total income is 51% of the low end (d 14,815 / 29,000)", period: "FY27", base: "not stated in document", source: "deck p.38; transcript p.4"}
  - {fact: "Order inflow Q2 FY27 Rs 8,244 mn, +57% YoY (deck p.26 text reads 8,224); order book Rs 23,187 mn at 30 Sep 2026, of which exports 74.2%", period: "Q2 FY27 / 30 Sep 2026", base: "not stated in document", source: "deck p.26, p.28, p.29"}
  - {fact: "Management gives initial FY28 revenue guidance Rs 3,400-3,500 cr, with 'a very high likelihood of upward revision'", period: "FY28", base: "not stated in document", source: "transcript p.4-5"}
  - {fact: "Management gives near-term EBITDA margin range of about 19% to 20%; a small dip is expected when the Siemens plant starts costs, then upside above 20% after 50-60% utilisation", period: "next few quarters", base: "consolidated", source: "transcript p.13"}
  - {fact: "Siemens Energy 2-pole build-to-print plant: Bhoomi Puja 19 Nov 2026; most major equipment ordered; target CY Q1 2028, outer limit June 2028", period: "CY 2026-28", base: "n/a", source: "transcript p.5, p.9"}
  - {fact: "Installed base 8,772 units across 114 countries (new country: Mongolia), as on 30 Sep 2026", period: "30 Sep 2026", base: "n/a", source: "deck p.24"}
kpis:
  - {id: total_income, name_in_document: "Total Revenue / Total Income", unit: "Rs mn", disclosed: yes, where: "deck p.28, p.30, p.34; transcript p.3", kind: own, latest: {value: 14815.21, period: "H1 FY27 (Q2 FY27: 8,414.18)", base: consolidated, source: "deck p.30"}}
  - {id: revenue_from_operations, name_in_document: "Revenue from Operations", unit: "Rs mn", disclosed: yes, where: "deck p.30", kind: own, latest: {value: 8413.19, period: "Q2 FY27", base: consolidated, source: "deck p.30"}}
  - {id: gross_profit_margin, name_in_document: "Gross Profit Margin (%)", unit: "%", disclosed: yes, where: "deck p.30, p.34", kind: own, latest: {value: 33.5, period: "Q2 FY27 (H1: 34.0)", base: consolidated, source: "deck p.30"}}
  - {id: ebitda, name_in_document: "EBITDA", unit: "Rs mn", disclosed: yes, where: "deck p.28, p.30, p.34", kind: own, latest: {value: 1736.85, period: "Q2 FY27 (H1: 2,953.68)", base: consolidated, source: "deck p.30"}}
  - {id: ebitda_margin, name_in_document: "EBITDA Margin (%)", unit: "%", disclosed: yes, where: "deck p.30, p.33, p.34", kind: own, latest: {value: 20.64, period: "Q2 FY27 (H1: 19.94)", base: consolidated, source: "deck p.30"}}
  - {id: pat, name_in_document: "Profit After Tax (P&L)", unit: "Rs mn", disclosed: yes, where: "deck p.30, p.34; transcript p.3 (standalone and consolidated)", kind: own, latest: {value: 1237.47, period: "Q2 FY27 (H1: 2,100.40)", base: consolidated, source: "deck p.30"}}
  - {id: pat_margin, name_in_document: "PAT Margin (%)", unit: "%", disclosed: yes, where: "deck p.30, p.34", kind: own, latest: {value: 14.7, period: "Q2 FY27 (H1: 14.2)", base: consolidated, source: "deck p.30"}}
  - {id: order_inflow, name_in_document: "Order Inflow", unit: "Rs mn", disclosed: yes, where: "deck p.26, p.28; transcript p.3", kind: own, latest: {value: 8244, period: "Q2 FY27 (H1: 15,585)", base: "not stated in document", source: "deck p.28 (deck p.26 text reads 8,224)"}}
  - {id: export_share_order_inflow, name_in_document: "Order inflow from exports (incl. deemed exports)", unit: "%", disclosed: yes, where: "deck p.26; transcript p.3", kind: own, latest: {value: 90, period: "H1 FY27 (Q2: 88)", base: "not stated in document", source: "deck p.26"}}
  - {id: order_book, name_in_document: "Order Book on 30th September 2026", unit: "Rs mn", disclosed: yes, where: "deck p.26, p.29; transcript p.5", kind: own, latest: {value: 23187, period: "30 Sep 2026", base: "not stated in document", source: "deck p.29"}}
  - {id: pending_order_book, name_in_document: "Pending order (management: about INR 2,300 cr)", unit: "Rs cr", disclosed: yes, where: "transcript p.5", kind: own, latest: {value: 2300, period: "Nov 2026 (call)", base: "n/a", source: "transcript p.5"}}
  - {id: trade_receivables, name_in_document: "Trade receivables", unit: "Rs mn", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 9529.25, period: "30 Sep 2026 (31 Mar 2026: 7,420.88)", base: consolidated, source: "deck p.31"}}
  - {id: inventories, name_in_document: "Inventories", unit: "Rs mn", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 5993.31, period: "30 Sep 2026 (31 Mar 2026: 5,030.59)", base: consolidated, source: "deck p.31"}}
  - {id: cash_and_bank, name_in_document: "Cash and cash equivalents + bank balances other than cash (d)", unit: "Rs mn", disclosed: yes, where: "deck p.31; transcript p.3", kind: own, latest: {value: 4185.21, period: "30 Sep 2026", base: consolidated, source: "deck p.31 (d) 2,888.85 + 1,296.36"}}
  - {id: borrowings, name_in_document: "Borrowings (current)", unit: "Rs mn", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 0, period: "30 Sep 2026 (31 Mar 2026: 180.96)", base: consolidated, source: "deck p.31"}}
  - {id: total_equity, name_in_document: "Total Equity", unit: "Rs mn", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 13396.04, period: "30 Sep 2026", base: consolidated, source: "deck p.31"}}
  - {id: average_generator_size, name_in_document: "Average megawatt per unit (management answer)", unit: "MW", disclosed: yes, where: "transcript p.14", kind: own, latest: {value: 92, period: "Q2 FY27 (as stated on call)", base: "not stated in document", source: "transcript p.14"}}
  - {id: installed_units, name_in_document: "Summary of Installations", unit: "units", disclosed: yes, where: "deck p.24", kind: own, latest: {value: 8772, period: "30 Sep 2026", base: "installed base", source: "deck p.24"}}
  - {id: fy26_total_income, name_in_document: "Total Income (FY26)", unit: "Rs mn", disclosed: yes, where: "deck p.33, p.34", kind: own, latest: {value: 18694.59, period: "FY26", base: consolidated, source: "deck p.34"}}
  - {id: fy26_ebitda_margin, name_in_document: "EBITDA Margin (%) (FY26)", unit: "%", disclosed: yes, where: "deck p.33, p.34", kind: own, latest: {value: 18.3, period: "FY26", base: consolidated, source: "deck p.34"}}
  - {id: fy26_pat, name_in_document: "Profit After Tax (FY26)", unit: "Rs mn", disclosed: yes, where: "deck p.34", kind: own, latest: {value: 2387.76, period: "FY26", base: consolidated, source: "deck p.34"}}
guidance:
  - {item: "FY27 revenue", status: given, value: "Rs 2,900-3,000 cr final (Rs 29,000-30,000 mn); H2 about Rs 725-750 cr per quarter (Rs 7,250-7,500 mn)", source: "deck p.38; transcript p.4; transcript p.17 (H2 about Rs 1,500 cr)"}
  - {item: "FY28 revenue", status: given, value: "initial guidance Rs 3,400-3,500 cr (about Rs 3,435 cr quoted later); upward revision very likely", source: "transcript p.4, p.5"}
  - {item: "EBITDA margin", status: given, value: "about 19% to 20% near term; small dip when new plant starts, upside above 20% after 50-60% utilisation", source: "transcript p.13"}
  - {item: "Long-term growth", status: given, value: "conservatively 20% to 25% a year (management; no timeline for USD 1 bn top line)", source: "transcript p.6, p.10"}
  - {item: "Siemens plant timing", status: given, value: "CY Q1 2028 target; June 2028 outer limit; 70-80% utilisation by FY30", source: "transcript p.9"}
  - {item: "Pricing", status: none_stated_by_company, value: "stable; raw-material price variation clauses pass through costs; no price-hike figure", source: "transcript p.6, p.7, p.13, p.15"}
  - {item: "Multi-year long-term guidance", status: none_stated_by_company, value: "management declined yearly or medium-term guidance beyond stated numbers", source: "transcript p.13"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Maker of rotating electrical machines sold on an order book, so P/E on the 5-year average EPS read with order cover; EV/EBITDA and the LTM vs average EPS gap show how far earnings sit above the cycle."
  follows: "infra/heavy_electrical note section 4"
  needs_input: ["order_book_cover: order book in valuation_inputs (deck p.29), metric not computed by code", "pe_on_5y_avg_eps: confirm FY22-FY26 EPS in the DB freeze are adjusted for the 1:2 split (note section 6)", "revenue split by segment not in the pack (order book split only)", "share count after the preferential issue not in the pack"]
valuation_inputs:
  - {fact: "H1 FY27 PAT Rs 2,100.40 mn (P&L); FY26 PAT Rs 2,387.76 mn; FY26 total income Rs 18,694.59 mn", base: consolidated, source: "deck p.30, p.34"}
  - {fact: "Cash and bank Rs 4,185.21 mn (d) at 30 Sep 2026; includes customer advances and preferential share issue money (amount not given in pack)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.31; transcript p.3"}
  - {fact: "Borrowings nil at 30 Sep 2026 (Rs 180.96 mn at 31 Mar 2026); total equity Rs 13,396.04 mn", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.31"}
  - {fact: "Share capital Rs 313.71 mn (30 Sep 2026); face value and share count not in pack; preferential issue size not in pack", share_count: "not in this pack", source: "deck p.31"}
  - {fact: "Siemens 2-pole plant (4th plant): capex amount not in pack; management says most major equipment ordered and construction has started; expansion sized for FY28-FY29 ramp", base: "n/a", source: "transcript p.5, p.9"}
  - {fact: "Order book Rs 23,187 mn at 30 Sep 2026 (Rs 2,319 cr); guidance FY27 Rs 29,000-30,000 mn", base: "not stated in document", source: "deck p.29; transcript p.4-5"}
  - {fact: "Working capital at 30 Sep 2026: trade receivables Rs 9,529.25 mn (Mar-26: 7,420.88), inventories Rs 5,993.31 mn (Mar-26: 5,030.59), other current liabilities Rs 4,302.68 mn (Mar-26: 1,902.74)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.31"}
  - {fact: "Market cap, share count (diluted), broker target price and net-cash definition: NOT in this pack", source: "pack has no broker report or share data"}
break_signals:
  - {signal: "Trade receivables up 28% since 31 Mar 2026 (Rs 9,529 mn vs Rs 7,421 mn); inventories up 19% (Rs 5,993 mn vs Rs 5,031 mn)", source: "deck p.31"}
  - {signal: "Q2 total income Rs 8,414 mn vs management H2 guidance of Rs 7,250-7,500 mn per quarter; management says Q2 had more scheduled deliveries", source: "deck p.28; transcript p.4, p.17"}
  - {signal: "Customer concentration: management says it is tied to one of three large gas-turbine OEMs (GE, Siemens, Mitsubishi) and its relationship excludes the others; primarily legacy models of OEMs", source: "transcript p.12, p.16"}
  - {signal: "Analyst raised SoftBank cancelling gas-turbine reservations with GE Vernova; management says it does not change the underlying market and that the OEM relationship is unchanged", source: "transcript p.15-16"}
  - {signal: "Data-centre exposure: management says data centres are not the only demand source and sees visibility to around 2030; waiting period for generators has not come down", source: "transcript p.4, p.8"}
  - {signal: "Capacity: management says existing lines (below 50-60 MW) are being pushed harder but new capacity will be needed around 2029 if customer forecasts hold; average unit size 92 MW", source: "transcript p.9, p.14"}
  - {signal: "Pricing stable; margin protection depends on raw-material price-variation clauses with almost all OEM customers", source: "transcript p.6-7, p.13"}
web_facts: []
flags: []
```

## B. KPI values for TDPOWERSYS (`cycles/2026Q4/data/kpi/kpi_values.csv`, 49 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 841 | 452 (Q2 FY26) | 640 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 174 | 83 (Q2 FY26) | 122 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 21 | 18 (Q2 FY26) | 19 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 2 | 5 (Q2 FY26) | 3 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 0 | 1 (Q2 FY26) | 0 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 8 | 5 (Q2 FY26) | 7 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 168 | 82 (Q2 FY26) | 117 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 124 | 60 (Q2 FY26) | 86 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 3.94 | 1.93 (Q2 FY26) | 2.76 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 10.8275 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 18.1074 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 498.185 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 338.548 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 26.5073 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| total_income |  | H1 FY27 | 14,815.21 | 8,294.88 (H1 FY26; p.30) |  |  | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | Q2 FY27 Total Income 8,414.18 also on p.30; H1 line: pq left empty |
| revenue_from_operations |  | Q2 FY27 | 8,413.19 | 4,524.65 (Q2 FY26; p.30) | not disclosed |  | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | Q1 FY27 level not printed; Q-o-Q column is a % only |
| gross_profit_margin |  | Q2 FY27 | 33.5% | 33.4% (Q2 FY26; p.30) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | H1 FY27 34.0% also on p.30; Q1 FY27 margin not printed; H1 34.0% is not Q1 |
| ebitda |  | Q2 FY27 | 1,736.85 | 857.79 (Q2 FY26; p.30) | not disclosed |  | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | H1 FY27 2,953.68 also on p.30; Q1 FY27 not printed |
| ebitda_margin | yes | Q2 FY27 | 20.64% | 18.83% (Q2 FY26; p.30) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | H1 FY27 19.94% also on p.30; Q1 FY27 not printed |
| pat |  | Q2 FY27 | 1,237.47 | 601.93 (Q2 FY26; p.30) | not disclosed |  | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | PAT line of consolidated P&L; H1 FY27 2,100.40 also on p.30; Q1 FY27 not printed |
| pat_margin |  | Q2 FY27 | 14.7% | 13.2% (Q2 FY26; p.30) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | H1 FY27 14.2% also on p.30; Q1 FY27 not printed |
| order_inflow | yes | Q2 FY27 | 8,244 | 5,241 (Q2 FY26; p.26) | not disclosed |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-12 | extract | ok | p.26 text prints 8,224 for Q2; p.28 chart and transcript p.3 (8.24 bn) give 8,244; searched deck and concall; deck p26 prints Q2 FY27 as 8,2 |
| export_share_order_inflow |  | H1 FY27 | 90% | not disclosed |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-12 | extract | ok | Q2 FY27 88% also on p.26; transcript p.3 says 92% for H1 (deck used); H1 line: H1 FY26 export share not printed; pq left empty |
| order_book | yes | 30 Sep 2026 | 23,187 | not disclosed | not disclosed | not disclosed | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-12 | extract | ok | also on p.29 total; 30 Sep 2025 and 30 Jun 2026 order book not printed; searched deck and concall |
| pending_order_book |  | Nov 2026 (call) | 2,300 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.5 | 2026-11-13 | extract | ok | printed as INR2,300 crores; management answer on call; searched deck and concall; only Nov 2026 pending order printed |
| trade_receivables |  | 30 Sep 2026 | 9,529.25 | not disclosed | not disclosed | 7,420.88 (Mar-26; p.31) | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-12 | extract | ok | 31 Mar 2026 7,420.88 also on p.31; Balance sheet prints Sep-26 and Mar-26 only; Mar-26 is not a year-ago or prior-quarter column; consolidat |
| inventories |  | 30 Sep 2026 | 5,993.31 | not disclosed | not disclosed | 5,030.59 (Mar-26; p.31) | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-12 | extract | ok | 31 Mar 2026 5,030.59 also on p.31; Balance sheet prints Sep-26 and Mar-26 only; Mar-26 is not a comparator; consolidated balance sheet |
| cash_and_bank |  | 30 Sep 2026 | 4.19 | not disclosed | not disclosed | not disclosed | Rs bn | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.3 | 2026-11-13 | extract | definition_changed | printed in Rs bn; management cash position incl. customer advances and preferential issue money; deck p.31 prints cash 2,888.85 and bank bal |
| borrowings |  | 30 Sep 2026 | - | not disclosed | not disclosed | 180.96 (Mar-26; p.31) | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-12 | extract | ok | printed as dash (nil) at 30 Sep 2026; 31 Mar 2026 180.96 on p.31; Sep-26 printed as dash; Mar-26 180.96 is not a comparator; consolidated ba |
| total_equity |  | 30 Sep 2026 | 13,396.04 | not disclosed | not disclosed | 10,717.64 (Mar-26; p.31) | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-12 | extract | ok | Balance sheet prints Sep-26 and Mar-26 only; Mar-26 is not a comparator; consolidated balance sheet |
| average_generator_size |  | Q2 FY27 (as stated on call) | 92 | not disclosed | not disclosed | not disclosed | MW | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.14 | 2026-11-13 | extract | ok | management answer on call; management says it does not track this internally; searched deck and concall |
| installed_units |  | 30 Sep 2026 | 8772 | not disclosed | not disclosed | not disclosed | units | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.24 | 2026-11-12 | extract | ok | p.23 header reads As on 30.09.2026; total row on p.24; searched deck and concall |
| fy26_total_income |  | FY26 | 18,694.59 | 12,910.80 (FY25; p.34) |  |  | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.34 | 2026-11-12 | extract | ok | historical consolidated P&L; FY line: pq left empty |
| fy26_ebitda_margin |  | FY26 | 18.3% | 18.8% (FY25; p.34) |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.34 | 2026-11-12 | extract | ok | historical consolidated P&L; FY line: pq left empty |
| fy26_pat |  | FY26 | 2,387.76 | 1,745.75 (FY25; p.34) |  |  | Rs mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.34 | 2026-11-12 | extract | ok | historical consolidated P&L; FY line: pq left empty |
| revenue_growth | yes | Q2 FY27 | 85% | not disclosed | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-12 | extract | ok | Total Income YoY in Q2 column; revenue from operations YoY not printed; Prior-year and prior-quarter growth rates not printed |
| capacity_expansion | yes | Q2 FY27 | calendar Q1 of 2028 | not disclosed | not disclosed |  | as printed | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-13 | extract | ok | target date for fourth (Siemens Energy) plant per management; no capacity figure printed; Text item; no comparator printed |
| working_capital_days | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall |
| dc_orders | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall; only qualitative data-centre order mentions, no DC share or value printed |
| order_inflow_book | yes | Q2 FY27 | 8,244 | 5,241 (Q2 FY26; p.26) | not disclosed |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-12 | extract | ok | Q2 order inflow, 57% YoY (p.28); order book 23,187 Mn at 30 Sep 2026 (p.26); Q1 FY27 not printed |
| capacity_additions | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall; deck prints no capacity figure |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue | Rs. 2,900 ~ 3,000 crores | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.38 | 2026-11-12 | ok | transcript p.4 says INR2,900 crores-INR3,000 crores; H2 about INR1,500 crores (transcript p.17) |
| guidance_fy28_revenue | INR3,400 crores, INR3,500 crores | FY28 | screener/Q2FY27/transcript_Nov_2026.txt: p.4 | 2026-11-13 | ok | initial conservative guidance, upward revision expected; transcript p.5 says INR3,435 crores |
| guidance_ebitda_margin | around 19% sustainable | next few quarters | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-13 | ok | upside past 20% once new plant reaches 50%-60% utilisation |
| guidance_long_term_growth | 20%-25%. Conservatively. | yearly | screener/Q2FY27/transcript_Nov_2026.txt: p.10 | 2026-11-13 | ok | answer to analyst question on 25%-30%; USD 1 bn top line called possible with no timeline (transcript p.6) |
| guidance_siemens_plant_timing | We are gunning to be ready in calendar Q1 of 2028. | calendar Q1 2028 | screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-13 | ok | ramp-up in calendar 2028; 70%-80% utilisation by FY30 per same page |
| guidance_pricing | The pricing is stable at the moment, right? Pricing is not going to go up drastically. | current | screener/Q2FY27/transcript_Nov_2026.txt: p.7 | 2026-11-13 | ok | profile says none stated; company comments on price variation formulas linked to raw materials (p.6-7) |
| guidance_multi_year_long_term_guidance | Asked for long-term yearly or medium-term guidance: No. |  | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-13 | ok | company declines multi-year guidance; policy is to give numbers it can achieve (p.14) |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (equipment maker; book value is not the earning base)']
- reason: Maker of rotating electrical machines sold on an order book, so P/E on the 5-year average EPS read with order cover; EV/EBITDA and the LTM vs average EPS gap show how far earnings sit above the cycle.; follows: infra/heavy_electrical note section 4; needs input: ['order_book_cover: order book in valuation_inputs (deck p.29), metric not computed by code', 'pe_on_5y_avg_eps: confirm FY22-FY26 EPS in the DB freeze are adjusted for the 1:2 split (note section 6)', 'revenue split by segment not in the pack (order book split only)', 'share count after the preferential issue not in the pack']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 20950.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -125.7 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 498.19 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 474.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/TDPOWERSYS/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 20824.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 43.93 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 61.8832 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 146.88 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 4.4372 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.44 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 4.4372 (DB freeze 2026-12-04) |
| pb | 19.5476 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.15 | % | ok | screener | stocks/TDPOWERSYS/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 20,950 cr; rank (trading universe) 364; GICS Heavy Electrical Equipment; last results 2026-11-12.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 797 cr | 77 cr | 9.7 | 70 cr | 2.09 | 14.1 | 0.13 | 11 cr | -4 cr |
| 2023 | 872 cr | 110 cr | 12.6 | 97 cr | 3.08 | 17.1 | 0.00 | 89 cr | 68 cr |
| 2024 | 1,001 cr | 146 cr | 14.6 | 118 cr | 3.79 | 18.1 | 0.00 | 84 cr | 39 cr |
| 2025 | 1,279 cr | 211 cr | 16.5 | 175 cr | 5.59 | 22.3 | 0.01 | 40 cr | -16 cr |
| 2026 | 1,856 cr | 307 cr | 16.5 | 239 cr | 7.64 | 24.7 | 0.02 | 129 cr | 18 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 339 cr; 1y / 3y TTM NI CAGR 62.592 / 43.383; quality comment: valid data
- Net cash Rs 126 cr at 31-Mar-26 (total debt 18 - cash 144, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 498 cr at 30-Sep-26; gross debt FY21 52, FY22 71, FY25 12, FY26 18. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 19.55; P/E 61.9; fwd P/E 1y / 2y 48.6 / 41.4
- Estimates: FY1 revenue growth 59.056; FY1 / FY2 EPS growth 23.770 / 45.483
- Price: close 651.75; change 1m / 3m / 6m / 1y -8.7% / -14.0% / 1.3% / 67.8%; distance from 52-week high -23.9%
- Shareholding 2026-11-20 vs 2026-11-30: promoter 26.51% (-0.65 pp), MF 27.00% (1.34 pp), FII 22.66% (-0.19 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 72.9809, STG 100, LTG 77.1174, value 7.9179, RS 1y 91.0938, momentum 61.276; bottom-quintile: value [cutoff: 0.49325, got: 0.3266], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 94.9153 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0304 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.1462 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 27.0026 | >= 2.5 |
| default probability (SDP) | 0.0501 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.0871], value_score [cutoff: 0.49325, got: 0.3266], .
Liquidity: avg Rs 329.3745 cr/day; % days 94.9153; one-mil % 0.0304; max 0.1462.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/TDPOWERSYS/quarterly.csv` <- https://www.screener.in/company/TDPOWERSYS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 306.0 | 12.0 | 56.0 | 18.0 | 6.0 | 56.0 | 41.0 | 1.32 |
| Dec 2024 | 350.0 | 44.0 | 61.0 | 17.0 | 4.0 | 60.0 | 45.0 | 1.44 |
| Mar 2025 | 348.0 | 32.0 | 65.0 | 19.0 | 11.0 | 70.0 | 53.0 | 1.7 |
| Jun 2025 | 372.0 | 36.0 | 69.0 | 19.0 | 4.0 | 67.0 | 50.0 | 1.6 |
| Sep 2025 | 452.0 | 48.0 | 83.0 | 18.0 | 5.0 | 82.0 | 60.0 | 1.93 |
| Dec 2025 | 443.0 | 26.0 | 80.0 | 18.0 | 4.0 | 78.0 | 56.0 | 1.8 |
| Mar 2026 | 589.0 | 69.0 | 98.0 | 17.0 | 8.0 | 99.0 | 72.0 | 2.31 |
| Jun 2026 | 640.0 | 72.0 | 122.0 | 19.0 | 3.0 | 117.0 | 86.0 | 2.76 |
| Sep 2026 | 841.0 | 86.0 | 174.0 | 21.0 | 2.0 | 168.0 | 124.0 | 3.94 |

## 3. Return since the last rebalance

- infra: -2.7% (2026-09-16 -> 2026-12-03); vs benchmark -9.4 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -6.1% (2026-09-17 -> 2026-12-03); vs benchmark -12.2 pp; contribution -0.37 pp; sub-sector -6.6 pp; stock-specific -5.6 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/TDPOWERSYS/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/TDPOWERSYS/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: H1 FY27 x2, SEPTEMBER 30, 2026 x1). 

**Previous quarter (Q1FY27) summary, for comparison**

Management struck an upbeat tone, saying the quarter delivered strong performance across both standalone and consolidated results as profit and revenue rose sharply, supported by powerful order momentum and a buoyant end-market backdrop. Standalone total income increased 74% year over year and PAT rose 81%, while quarterly order inflow jumped 87% sequentially to INR7.34 billion and the manufacturing order book reached INR22.08 billion. Demand remained heavily export-led, with direct and deemed exports contributing 93% of inflows, and management said AI data centres, grid stabilization and the broader renewable power push were reinforcing exceptionally strong equipment demand. Against that strength, the company also noted disciplined execution priorities: maintaining margins through pricing actions, cost reductions, product mix and exchange-rate gains, while investing in debottlenecking and capacity expansion. Management raised FY27 revenue guidance to INR2,600 crores, said there is a small chance of exceeding it, and kept EBITDA margin guidance at 18% to 19%. It also said working capital should stay broadly in line, though receivables and funding needs may rise as the business scales.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 8.0 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous 8)
- no concall score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous 6)
- no concall score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 8)
- no broker score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- US order win and new segment entry: TDPS USA secured ~INR 1.92 billion (~$20m) two‑pole generator order for gas turbine applications in the US, which the company calls its entry into the global two‑pole generator market; deliveries slated Aug 2027–Jan 2028; shares rose ~2.4% on the news (2026-10-01).
- Upgraded guidance on strong quarter: Q2 FY27 revenue ₹841.31 cr (+85.94% YoY), EBITDA ₹174 cr (+110.11% YoY) with 20.63% margin, and net profit ₹123.74 cr (+105.58% YoY); management upgraded FY27 revenue guidance to ₹2,900–3,000 cr and indicated order inflows > ₹750–800 cr per quarter; interim dividend ₹0.65/share; stock up >9% (2026-11-13).
- Sustained demand commentary: Citi and management highlighted robust demand across data centers, grid stabilization, basic power generation and renewables with no slowdown in data‑centre‑linked orders, supporting earnings outlook (2026-12-01).
- Capital raise to support growth: Company launched a ₹6 bn QIP (floor price ₹775.35; ~5.6% discount) with subsequent approval for allocation of ~7.74 million shares around ₹775, strengthening the balance sheet for expansion (2026-10-08 and 2026-10-12).

**NNS (news negatives): 10** (previous 10)
- No articles in the window met the negative-margin filter (margin ≤ −0.2); coverage was positive or neutral across items dated 2026-10-01 to 2026-12-01.
- No enforcement actions, fraud/accounting allegations, or default/bankruptcy reports appeared in theme_details, so no auto-caps were triggered.
- Operational/financial notes framed as context (e.g., higher expenses within a strong Q2 FY27 print; QIP priced at a market discount) were not presented as company‑specific adverse developments.
- Neutral items (e.g., Sept‑quarter result summaries, duplicated reports) were informational and did not indicate negative events.

## 6. Broker reports (S3 `aiBrokerReport_output/TDPOWERSYS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): Anand Rathi: Buy TP 1751

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-01 [Strong Generator Demand & Diversified Growth; +0.98/-0.0]: Citi has noted robust demand for TD Power Systems' AC generators and electric motors across both export and domestic markets. The company's management confirms no slowdown in data-centre-linked orders, which is expected to significantly boost earnings. TDPS is highlighted as being more diversified than in previous years, with consistent demand observed in key segments such as data centers, grid st
- 2026-11-14 [Strong Financial Performance and Growth Outlook; +0.9/-0.0]: TD Power Systems reported strong Q2FY27 results, characterized by margin expansion, a robust order book, and upgraded guidance. The company's share price has seen significant growth, rallying 369% in three years and 89.42% in 2026. Management confirmed that the order inflow is demand-driven, with the majority scheduled for execution within the next 12 months. Key growth drivers include increasing 
- 2026-11-14 [Analyst Buy Recommendation and Price Target; +0.8/-0.0]: SBI Securities has issued a 'Buy' recommendation for TD Power Systems stock, setting a target price of Rs. 732 per share. This suggests a potential upside of 14.8% from the current market price, reinforcing a positive outlook for the company's stock performance.
- 2026-11-14 [Dividend Declaration; +0.7/-0.0]: TD Power Systems' board of directors has approved a dividend of Rs. 0.65 per equity share (face value Re 1 each). The company has set Wednesday, November 18, as the record date to determine shareholder eligibility for this dividend.
- 2026-11-13 [Strong Quarterly Financial Performance & Dividend Declaration; +0.9/-0.0]: TD Power Systems Ltd reported a significant improvement in its quarterly financial results, with profit more than doubling. This positive performance led to a surge in the company's share price, which soared over 9%, and the declaration of a dividend.
- 2026-11-12 [Sept-Quarter Financial Results; +0.0/-0.0]: TD Power Systems Ltd reported its consolidated financial results for the Sept-Quarter. The company achieved a consolidated revenue from operations of 8.41 billion rupees and a consolidated profit of 1.24 billion rupees.
- 2026-11-11 [TD Power Stock Performance & Upcoming Results; +0.8/-0.0]: TD Power Systems Ltd. shares have demonstrated strong performance, with a 350% increase over the past three years. The stock recently jumped over 5.90% in a single trading session, reaching an intraday high of Rs.604. This rally occurred in anticipation of the company's second-quarter results announcement for financial year 2026-27, scheduled for November 13. The broader market's positive trend al
- 2026-10-12 [Share Allocation Approval; +0.2/-0.0]: TD Power Systems Ltd has approved the allocation of 7.74 million shares. The shares were issued at a price of 775 rupees per share, which represents a minor discount of 0.05% to the floor price.
- 2026-10-08 [Qualified Institutional Placement (QIP) Launch; +0.7/-0.1]: TD Power Systems has initiated a Qualified Institutional Placement (QIP) to raise Rs6bn (US$62m) by offering up to 7.7 million new shares. The floor price for the offering is set at Rs775.35, representing a 5.6% discount to the previous day's closing price. The company will observe a 30-day lockup period. Motilal Oswal is serving as the lead manager for this placement. This move comes as the compa
- 2026-10-01 [US Unit Secures Major Generator Order & Global Market Entry; +0.9/-0.05]: TD Power Systems' US unit, TDPS USA, has secured a significant order worth approximately 1.92 billion Indian rupees ($20 million) for the supply and installation of two-pole generators for gas turbine applications in the United States. This order, scheduled for delivery between August 2027 and January 2028, is strategically important as the company considers it its entry into the global two-pole g

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 8,244 Rs mn (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 23,187 Rs mn (30 Sep 2026, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: 85% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 20.64% % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: calendar Q1 of 2028 as printed (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:   (Q2 FY27, not_disclosed)
- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B:   (Q2 FY27, not_disclosed)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 8,244 Rs mn (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 20.64% % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B:   (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

