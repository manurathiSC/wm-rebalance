# CEMPRO: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Cemindia Projects Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/CEMPRO/`.

- **infra** (SCTR_0005): universe; sub-sector **epc** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/CEMPRO.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: CEMPRO
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/CEMPRO/concall/Q2FY27/OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-11}
  - {path: "cycles/2026Q4/stocks/CEMPRO/concall/Q2FY27/Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-11}
  - {path: "cycles/2026Q4/stocks/CEMPRO/concall/Q2FY27/Neg_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-11}
  - {path: "cycles/2026Q4/stocks/CEMPRO/concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-11}
business_type: order_book_contractor
template_fit: fits
template_fit_reason: "All eight business areas are construction EPC on a contract order book (marine, metro and airport, buildings, data centre shell and MEP, water, highways, foundations, hydro and tunnels). No other revenue type is named in the pack."
template_fit_source: "deck p.12, p.13 (order book by sector); deck p.8, p.9"
segments:
  - {name: "Maritime structures", what_it_does: "Ports, jetties, berths, breakwaters, dredging and reclamation. Projects: Vadhavan Port reclamation (restarted after a long pause), Mundra container terminal, Vizhinjam Ph II, Dahej third berth, Abu Dhabi LNG jetty, Bangladesh marine. Customers include Vadhavan Port Project, NMDC Group Abu Dhabi, Adani Ports, JSW, Petronet", share: "23% of order book (d) 7,529 / 32,715", base: "order book 30 Sep 2026", source: "deck p.14, p.8"}
  - {name: "Urban infrastructure, MRTS and airports", what_it_does: "Underground and elevated metro (Chennai, Bengaluru, Pune, Delhi, Kolkata), Jaipur and Trivandrum airport infrastructure, stations", share: "20% of order book (d) 6,432 / 32,715", base: "order book 30 Sep 2026", source: "deck p.15, p.8"}
  - {name: "Industrial structures and buildings", what_it_does: "Steel plant civil (SAIL), commercial and residential buildings, HVDC substation and power plant civil works (Korba Power), Adani Energy Solutions and INGKA customers", share: "19% of order book (d) 6,160 / 32,715", base: "order book 30 Sep 2026", source: "deck p.16"}
  - {name: "Data centres (shell and core, MEP, testing and commissioning)", what_it_does: "Data-centre construction. Named sites: 220 MW in Maharashtra (Adani Infra customer) and 100 MW in Andhra Pradesh under construction. Concall: six data-centre projects in execution, work in hand Rs 5,000-6,000 Cr, MEP revenue expected from Q4 and meaningful around January next year ", share: "15% of order book (d) 4,905 / 32,715", base: "order book 30 Sep 2026; concall work-in-hand figure has a different base", source: "deck p.8, p.13, p.17; concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Data Center Platform bullet); concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (data center bullets)"}
  - {name: "Water and wastewater", what_it_does: "Reservoirs and feeders (Morsagar, Rajasthan), raw water intake (Ganga, UP), micro-tunnelling (Ahmedabad), sewage and water treatment plants; customers Adani Water, Mirzapur Thermal, Ahmedabad Municipal Corporation", share: "10% of order book (d) 3,375 / 32,715", base: "order book 30 Sep 2026", source: "deck p.9, p.17"}
  - {name: "Highways, bridges and flyovers", what_it_does: "Four-laning in Bihar, six-laning in Uttar Pradesh; pre-stressed box girders; customer Adani Road Transport", share: "8% of order book (d) 2,577 / 32,715", base: "order book 30 Sep 2026", source: "deck p.9, p.18"}
  - {name: "Foundation and specialist engineering", what_it_does: "Piling, diaphragm walls, ground improvement; Dahej piling, Dhamra yard civil (Odisha); customers Reliance, APSEZ", share: "4% of order book (d) 1,257 / 32,715", base: "order book 30 Sep 2026", source: "deck p.9, p.18"}
  - {name: "Hydro, dams, tunnels and irrigation", what_it_does: "Railway tunnels (West Bengal and Sikkim), 500 MW pumped-storage hydro civil and hydro-mechanical works (Andhra Pradesh), canal tunnels (Telangana)", share: "1% of order book (d) 480 / 32,715", base: "order book 30 Sep 2026", source: "deck p.9, p.19"}
  - {name: "Geography and group ownership", what_it_does: "India 99% and overseas 1% of order book; overseas presence in UAE, Bangladesh, Sri Lanka. Owned by Renew Exim DMCC, an Adani Group entity (ITD Cementation acquired 2005). Group entities about 53-54% of total orders and over 70% of recent inflows; group revenue about 35-36% of H1", share: "group revenue 35-36% of H1 FY27 (concall); group order share 53-54% (concall)", base: "H1 FY27 (revenue); order book (orders)", source: "deck p.6, p.7; concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (group revenue mix bullet)"}
  - {name: "Navi Mumbai Phase 2 (prospective bid, no award)", what_it_does: "Company is one of the prospective bidders; management expects work to start by Q3 or at the latest Q4 if awarded", share: "not_in_this_document", base: "n/a", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Navi Mumbai bullet)"}
company_leads_with:
  - {fact: "QIP Rs 1,400 Cr (about 2.3x subscribed), the largest raise in company history: 1.26 crore shares at Rs 1,108 (d) 1.26 x 1,108 = 1,396 Cr; equal to about 53% of the 30 Sep 2026 net worth of Rs 2,619 Cr (d) 1,400 / 2,619", period: "date of issue not stated (reported in the deck dated 05-Nov-26 and the concall of 11-Nov-26)", base: "not stated", source: "deck p.4, p.7; concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Successful Capital Raise bullet)"}
  - {fact: "Net debt Rs 773 Cr at 30 Sep 2026 (0.61x TTM EBITDA) vs Rs 527 Cr at FY26 end (0.44x): +Rs 246 Cr, +47% (d) 246 / 527; still about 0.3x equity. The TTM basis applies to the EBITDA used in the ratio (deck p.22 footnote)", period: "30 Sep 2026", base: "consolidated", source: "deck p.7, p.22; concall: OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.txt"}
  - {fact: "Order book at a record Rs 32,715 Cr at 30 Sep 2026, up from Rs 24,545 Cr at FY26 end: +Rs 8,170 Cr, +33% (d)", period: "H1 FY27", base: "not stated", source: "deck p.12, p.4"}
  - {fact: "H1 FY27 order inflow Rs 12,005 Cr, 81% of the FY26 full-year inflow of Rs 14,821 Cr (d); Q2 Rs 3,487 Cr and Rs 2,481 Cr in October, Rs 5,968 Cr since start of quarter (d)", period: "H1 FY27 / Oct 2026", base: "not stated", source: "deck p.4, p.12; concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Exceptional Order Inflow bullet)"}
  - {fact: "H1 FY27 revenue Rs 5,470 Cr, +14.6% YoY from Rs 4,772 Cr (d); Q2 Rs 2,749 Cr, +25% YoY from Rs 2,195 Cr", period: "H1 FY27 / Q2 FY27", base: "consolidated", source: "deck p.4, p.21"}
  - {fact: "Q2 FY27 EBITDA Rs 280 Cr, +15% YoY, but margin 10.2% vs 11.1% (-0.9 pt); H1 margin 10.3% vs 10.6%", period: "Q2 FY27 / H1 FY27", base: "consolidated", source: "deck p.4; concall: Neg_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Margin Compression bullet)"}
  - {fact: "Ratings upgraded in Oct 2026: ICRA AA (Stable) from A+; CARE AA- (Stable) from A+; Crisil AA (Stable), first rating", period: "Oct 2026", base: "company", source: "deck p.4, p.22"}
kpis:
  - {id: order_book, name_in_document: "Orderbook", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.7, p.12, p.13", kind: own, latest: {value: 32715, period: "30 Sep 2026", base: "not stated", source: "deck p.12"}}
  - {id: order_inflow_h1, name_in_document: "Secured orders in H1 FY27", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.12", kind: own, latest: {value: 12005, period: "H1 FY27", base: "not stated", source: "deck p.12"}}
  - {id: revenue_h1, name_in_document: "Revenue", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.7, p.21", kind: own, latest: {value: 5470, period: "H1 FY27", base: "consolidated", source: "deck p.21"}}
  - {id: ebitda_h1, name_in_document: "EBITDA", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.21, p.22", kind: own, latest: {value: 565, period: "H1 FY27", base: "consolidated", source: "deck p.4"}}
  - {id: pat_h1, name_in_document: "PAT", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.21", kind: own, latest: {value: 271, period: "H1 FY27", base: "consolidated", source: "deck p.4"}}
  - {id: ebitda_margin_h1, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.4", kind: own, latest: {value: 10.3, period: "H1 FY27", base: "consolidated", source: "deck p.4"}}
  - {id: net_debt_ttm, name_in_document: "Net debt (H1 TTM)", unit: "Rs Cr", disclosed: yes, where: "deck p.7, p.22", kind: own, latest: {value: 773, period: "30 Sep 2026", base: "consolidated", source: "deck p.22"}}
  - {id: net_debt_ebitda, name_in_document: "Net debt to EBITDA (TTM)", unit: "x", disclosed: yes, where: "deck p.22", kind: own, latest: {value: 0.61, period: "H1 FY27 TTM", base: "consolidated", source: "deck p.22"}}
  - {id: data_centre_orderbook, name_in_document: "Data centres order book", unit: "Rs Cr", disclosed: yes, where: "deck p.13, p.17", kind: own, latest: {value: 4905, period: "30 Sep 2026", base: "not stated", source: "deck p.17"}}
  - {id: permanent_staff, name_in_document: "Permanent employees", unit: "number", disclosed: yes, where: "deck p.26", kind: own, latest: {value: 3576, period: "30 Sep 2026", base: "company", source: "deck p.26"}}
guidance:
  - {item: "Revenue growth FY27", status: given, value: "20-25% (reaffirmed; 'remains unchanged'). Perimeter not stated. Conflict with H2 wording in flags", source: "concall: OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.txt; concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (revenue growth guidance bullet)"}
  - {item: "Top-line CAGR, next three years", status: given, value: "'around 25%' (Pos) and 'at least 25%' (Plan). Wording differs. Perimeter not stated", source: "concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Large Project Pipeline bullet); concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (revenue growth guidance bullet)"}
  - {item: "Order inflow FY27", status: given, value: "around Rs 25,000 Cr for the full year, with potential to exceed (management)", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (order inflow bullet)"}
  - {item: "EBITDA margin FY27", status: given, value: "around 10% plus for the full year (Plan); 'around 10% average margin' (Overall). Perimeter not stated", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (EBITDA margin bullet); concall: OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.txt"}
  - {item: "H2 growth shape", status: given, value: "'H2 growth should remain in line with H1' (Overall). H1 was about +14.6% (d). See flags", source: "concall: OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.txt"}
  - {item: "Capex", status: given, value: "base case Rs 150-200 Cr for H2 and FY28; Rs 1,000-1,500 Cr extra if a large-diameter TBM project is won, deployed mainly in the next year (14-16 month cycle)", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (base-case capex bullet)"}
  - {item: "Data-centre revenue", status: given, value: "traction in Q4 FY27; meaningful around mid-January 2027; first project into erection Jan or Feb 2027", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (data center bullets)"}
  - {item: "Vadhavan Port and new-win margin contribution", status: given, value: "margin contribution over the next one to two quarters; revenue and margin impact mostly next year, little extra in H2 vs H1", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (EBITDA margin and Vadhavan bullets)"}
  - {item: "ROE", status: given, value: "under pressure for about 24 months while machine-led capex builds; management expects contribution after about 24 months", source: "concall: Neg_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Return on Equity bullet); concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (mechanized work bullet)"}
  - {item: "Equity raise", status: given, value: "Rs 5,000 Cr enabling approval is not an immediate dilution plan; depends on project progress and funding needs (management)", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (enabling approval bullet)"}
  - {item: "Group and external opportunity (pipeline, not guidance)", status: given, value: "about Rs 50,000 Cr from the Adani group's capex plan; about Rs 1.3 lakh Cr outside the group. Perimeter: group and external pipeline, not orders", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (opportunity bullets); concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Strong Long-Term Opportunity bullet)"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck (whole), concall summaries (whole) read"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [order_book_cover, pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, working_capital_days]
  not_used: ["pb (asset-light contractor; book value is not the earning base)", "pe_ltm without checking cash conversion (a contractor's profit and cash can diverge)"]
  reason: "All eight business areas are EPC on a contract order book, so order-book cover with P/E on the 5-year average EPS fits; cash conversion is read beside the multiple."
  follows: "infra/epc note section 4 (default kept)"
  needs_input: ["order_book_cover: order book is in kpis (deck p.12) but not in valuation_inputs; ratio not computed by code", "working_capital_days: no working-capital data in the profile; not computed by code", "share count: the QIP of 1.26 crore shares has no issue date in the pack and the share count before and after it is not in the pack; code market cap (2-Dec-26) and the EPS history used in pe_ltm and pe_on_5y_avg_eps may sit on different share counts", "net debt: code uses the 31-Mar-26 DB figure and shows net cash, while deck p.22 shows net debt for the same date; the definitions differ and neither is the 30-Sep-26 figure in the deck", "ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters), not the TTM EBITDA in deck p.22", "net debt: use the deck figure, Rs 527 cr net debt for FY26 (deck p.22), over the DB 31-Mar-26 net cash (deck-number rule, 2026-12-13)"]
valuation_inputs:
  - {fact: "Consolidated net worth Rs 2,619 Cr (FY26 Rs 2,400 Cr)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.7"}
  - {fact: "Net debt Rs 773 Cr at 30 Sep 2026; FY26 Rs 527 Cr (deck p.22 footnote: TTM applies to EBITDA, not to net debt)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.7, p.22"}
  - {fact: "QIP Rs 1,400 Cr: 1.26 crore shares at Rs 1,108 per share; use: capex, debt repayment, working capital, general purposes. Share count before and after the QIP and whether it falls before 30 Sep 2026 are not stated", source: "deck p.4; concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Successful Capital Raise bullet); concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (QIP proceeds bullet)"}
  - {fact: "Total share count and face value not in pack", source: "deck (whole), concall summaries (whole) read"}
  - {fact: "FY26 consolidated: revenue Rs 10,061 Cr, EBITDA Rs 1,199 Cr (11.9%), PAT Rs 598 Cr; H1 FY27 TTM EBITDA Rs 1,260 Cr", period: "FY26 / H1 FY27 TTM", base: consolidated, source: "deck p.21, p.22"}
  - {fact: "H1 FY27 PAT Rs 271 Cr; Q2 Rs 131 Cr", period: "H1 FY27", base: consolidated, source: "deck p.4"}
  - {fact: "Fleet: 8 TBM units (4 more TBMs ordered recently), 46 hydraulic piling rigs, 279 cranes, 5 RCD rigs, 4 jackup barges", period: "Sep 2026", base: "company", source: "deck p.20"}
  - {fact: "Parent: Renew Exim DMCC (Adani Group); group entities about 53-54% of orders and over 70% of recent inflows", base: "order flow", source: "deck p.6; concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (group revenue mix bullet)"}
  - {fact: "Credit ratings: ICRA AA (Stable), CARE AA- (Stable), Crisil AA (Stable); net debt to equity about 0.3x (management)", period: "Oct 2026", source: "deck p.4, p.22; concall: OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.txt"}
break_signals:
  - {signal: "EBITDA margin down: Q2 10.2% vs 11.1%; causes named: commodity inflation, labour issues, certification delays; newly won jobs below margin-recognition threshold", source: "deck p.4; concall: Neg_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Margin Compression bullet)"}
  - {signal: "Net debt up Rs 246 Cr since FY26; net debt to TTM EBITDA 0.44x to 0.61x (d)", source: "deck p.22"}
  - {signal: "Revenue flat QoQ: Q2 Rs 2,749 Cr vs Q1 Rs 2,721 Cr (d) +1.0%", source: "deck p.4; concall: Pos_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Healthy Execution Momentum bullet)"}
  - {signal: "Group concentration: group entities about 53-54% of total orders and over 70% of recent inflows", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (group revenue mix bullet)"}
  - {signal: "Data-centre ramp slips: traction in Q4 and meaningful from around January; civil phase typically about 24 months (concall, project start dates not in pack)", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (data center bullets)"}
  - {signal: "Margin recovery depends on delayed projects: Vadhavan revenue and margin mostly next year", source: "concall: Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json (Vadhavan bullet)"}
  - {signal: "Positive: order book Rs 32,715 Cr, about 2.1x the FY22 level (deck p.12); three rating upgrades; ROE dilution flagged as temporary", source: "deck p.4, p.12, p.22; concall: Neg_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.json"}
web_facts: []
flags:
  - {type: growth_guidance_conflict, detail: "FY27 revenue growth guided at 20-25% (concall Overall, Plan) vs 'H2 growth in line with H1' (concall Overall); H1 was +14.6% (d), so 20% needs about +25% in H2."}
```

## B. KPI values for CEMPRO (`cycles/2026Q4/data/kpi/kpi_values.csv`, 42 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2749 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 267 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 10 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 12 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 58 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 42 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 180 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 131 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 7.6 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 36.18 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 904.91 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 607.42 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 624.48 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 62.8408 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_book | yes | 30 Sep 2026 | 32,715 |  |  |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | Record order book; same figure on p7, p12, p13 |
| order_inflow_h1 |  | H1 FY27 | 12,005 |  |  |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | Secured orders worth Rs 12,005 Cr in H1 FY27; p7 same |
| revenue_h1 |  | H1 FY27 | 5,470 |  |  |  | Rs Cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | Revenue H1 FY27, up 15% YoY; consolidated P&L per p21 header |
| ebitda_h1 |  | H1 FY27 | 565 |  |  |  | Rs Cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | EBITDA H1 FY27 (H1 FY26 504) |
| pat_h1 |  | H1 FY27 | 271 |  |  |  | Rs Cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | PAT H1 FY27 (H1 FY26 245) |
| ebitda_margin_h1 |  | H1 FY27 | 10.3% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | EBITDA margin H1 FY27 chart label; Q2 FY27 10.2% |
| net_debt_ttm |  | 30 Sep 2026 | 773 |  |  |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-05 | extract | ok | Net debt as on 30 Sep 2026; same figure on p22 chart |
| net_debt_ebitda |  | H1 FY27 TTM | 0.61 |  |  |  | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11-05 | extract | ok | Net debt to EBITDA, H1 FY27 TTM chart label |
| data_centre_orderbook |  | 30 Sep 2026 | 4,905 |  |  |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | extract | ok | Data Centers order book, 15% of total; also listed p13 |
| permanent_staff |  | 30 Sep 2026 | 3,576 |  |  |  | number | company | screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11-05 | extract | ok | Permanent employees, as on 30 September 2026 |
| order_inflow | yes | H1 FY27 | 12,005 |  |  |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | definition_changed | Same item as profile order_inflow_h1; deck prints H1 FY27 figure, not Q2. Concall gives Q2 FY27 secured orders of INR3,487 crores (Pos, no p |
| revenue_growth | yes | Q2 FY27 | 25% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | Q2 FY27 revenue up 25% YoY; H1 15%; FY guidance 20% to 25% in G01 |
| ebitda_margin | yes | Q2 FY27 | 10.2% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-05 | extract | ok | Q2 FY27 EBITDA margin chart label; Q2 FY26 11.1% |
| nwc_pct_revenue | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-11-05 | extract | not_disclosed | No working capital figure in deck or concall summaries; searched deck and concall |
| net_debt | yes | Q2 FY27 | 773 |  |  |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-05 | extract | ok | Same item as profile net_debt_ttm; net debt as on 30 Sep 2026 |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27 | 20%–25% | FY27 | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Revenue growth guidance unchanged; year not printed in the summary, full-year context |
| guidance_top_line_cagr_next_three_years | at least 25% top-line CAGR over the next three years | next three years | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Pos summary says around 25% |
| guidance_order_inflow_fy27 | around INR25,000 crores of order inflow for the full year, with potential to exceed that target | FY27 | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Full-year order inflow target, concall summary |
| guidance_ebitda_margin_fy27 | a full-year EBITDA margin of around 10% plus | FY27 | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Overall summary says around 10% average margin for the year |
| guidance_h2_growth_shape | H2 growth should remain in line with H1 | H2 FY27 | concall/Q2FY27/OverallSummary_CEMPRO_Q2FY27_6af686a5513529a3 | 2026-11-11 | ok | Concall summary, verbatim |
| guidance_capex | another INR150 crore–INR200 crore | H2 and FY28 | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Base-case capex; could rise by INR1,000 crore–INR1,500 crore if a large-diameter TBM project is secured |
| guidance_data_centre_revenue | expects data center revenue traction to improve in Q4 and become more meaningful by mid-January next year | Q4 and mid-January next year | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | No revenue figure; work in hand about INR5,000 to 6,000 crore per Pos summary |
| guidance_vadhavan_port_and_new_win_margin_contrib | margin contribution from recently won projects such as Vadhavan Port, Morsagar, Munger, K-RIDE, DMRC, and Pune expected over the next one to two quarters | next one to two quarters | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Qualitative; no margin number |
| guidance_roe | ROE may remain under pressure during this period | near term; contribution after  | concall/Q2FY27/Neg_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.js | 2026-11-11 | ok | Capex from machine-led work may pressure ROE near term; plan summary says it contributes after about 24 months |
| guidance_equity_raise | INR5,000 crore enabling approval is not an immediate dilution plan |  | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Equity raise depends on project progress and funding needs |
| guidance_group_and_external_opportunity_pipeline_ | about INR50,000 crores of potential opportunity from the Adani Group's planned INR2 lakh crores annual capex over the next five years | next five years | concall/Q2FY27/Plan_CEMPRO_Q2FY27_6af686a5513529a3b5f8e1ac.j | 2026-11-11 | ok | Pipeline, not guidance; about INR1.3 lakh crores external potential per same summary |
| guidance_dividend | not given |  |  | 2026-11-11 | not_disclosed | No dividend guidance in deck or concall summaries; searched deck and concall |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['order_book_cover', 'pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'working_capital_days']; not used: ['pb (asset-light contractor; book value is not the earning base)', "pe_ltm without checking cash conversion (a contractor's profit and cash can diverge)"]
- reason: All eight business areas are EPC on a contract order book, so order-book cover with P/E on the 5-year average EPS fits; cash conversion is read beside the multiple.; follows: infra/epc note section 4 (default kept); needs input: ['order_book_cover: order book is in kpis (deck p.12) but not in valuation_inputs; ratio not computed by code', 'working_capital_days: no working-capital data in the profile; not computed by code', 'share count: the QIP of 1.26 crore shares has no issue date in the pack and the share count before and after it is not in the pack; code market cap (2-Dec-26) and the EPS history used in pe_ltm and pe_on_5y_avg_eps may sit on different share counts', 'net debt: code uses the 31-Mar-26 DB figure and shows net cash, while deck p.22 shows net debt for the same date; the definitions differ and neither is the 30-Sep-26 figure in the deck', 'ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters), not the TTM EBITDA in deck p.22', 'net debt: use the deck figure, Rs 527 cr net debt for FY26 (deck p.22), over the DB 31-Mar-26 net cash (deck-number rule, 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 24367.8 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -83.0 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 607.42 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 858.3 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 24284.8 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 28.29 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 39.021 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 75.54 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 17.4921 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.068 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 17.4921 (DB freeze 2026-12-04) |
| pb | 10.155 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 24,368 cr; rank (trading universe) 335; GICS Construction & Engineering; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 3,809 cr | 195 cr | 5.1 | 69 cr | 4.27 | 6.3 | 0.50 | 339 cr | 228 cr |
| 2023 | 5,091 cr | 287 cr | 5.6 | 124 cr | 8.29 | 10.5 | 0.62 | 471 cr | 53 cr |
| 2024 | 7,718 cr | 538 cr | 7.0 | 274 cr | 18.00 | 20.0 | 0.60 | 704 cr | 348 cr |
| 2025 | 9,097 cr | 681 cr | 7.5 | 373 cr | 22.35 | 22.4 | 0.49 | 203 cr | -25 cr |
| 2026 | 10,061 cr | 858 cr | 8.5 | 598 cr | 34.54 | 28.2 | 0.38 | 500 cr | 236 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 624 cr; 1y / 3y TTM NI CAGR 40.184 / 51.345; quality comment: valid data
- Net cash Rs 83 cr at 31-Mar-26 (total debt 905 - cash 988, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 607 cr at 30-Sep-26; gross debt FY21 458, FY22 560, FY23 766, FY24 889, FY25 904, FY26 905. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 10.15; P/E 39.0; fwd P/E 1y / 2y 34.9 / 24.5
- Estimates: FY1 revenue growth 24.066; FY1 / FY2 EPS growth 4.786 / 48.899
- Price: close 1,321.30; change 1m / 3m / 6m / 1y 4.5% / 6.2% / 28.9% / 57.3%; distance from 52-week high -19.9%
- Shareholding 2026-11-20 vs 2026-11-30: promoter 62.84% (-4.62 pp), MF 9.75% (5.82 pp), FII 6.23% (-0.42 pp), pledged n/a%
- Street: 5 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 75.6241, STG 49.8403, LTG 86.0327, value 49.8534, RS 1y 88.5938, momentum 76.7062; bottom-quintile: none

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.2016 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.8278 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 9.7451 | >= 2.5 |
| default probability (SDP) | 0.0739 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 49.5976 cr/day; % days 98.3051; one-mil % 0.2016; max 0.8278.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/CEMPRO/quarterly.csv` <- https://www.screener.in/company/CEMPRO/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1991.0 | 24.0 | 182.0 | 9.0 | 23.0 | 100.0 | 72.0 | 4.19 |
| Dec 2024 | 2270.0 | 13.0 | 207.0 | 9.0 | 10.0 | 113.0 | 87.0 | 5.07 |
| Mar 2025 | 2532.0 | 12.0 | 255.0 | 10.0 | 16.0 | 157.0 | 113.0 | 6.6 |
| Jun 2025 | 2576.0 | 8.0 | 240.0 | 9.0 | 20.0 | 169.0 | 137.0 | 7.99 |
| Sep 2025 | 2195.0 | 10.0 | 202.0 | 9.0 | 41.0 | 146.0 | 108.0 | 6.27 |
| Dec 2025 | 2315.0 | 2.0 | 222.0 | 10.0 | 23.0 | 152.0 | 111.0 | 6.46 |
| Mar 2026 | 2973.0 | 17.0 | 358.0 | 12.0 | 92.0 | 350.0 | 242.0 | 14.1 |
| Jun 2026 | 2721.0 | 6.0 | 275.0 | 10.0 | 10.0 | 192.0 | 141.0 | 8.2 |
| Sep 2026 | 2749.0 | 25.0 | 267.0 | 10.0 | 12.0 | 180.0 | 131.0 | 7.6 |

## 3. Return since the last rebalance

- infra: 4.4% (2026-09-16 -> 2026-12-03); vs benchmark -2.3 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/CEMPRO/Q2FY27/`)

Call: 2026-11-11; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89336.pdf

**Summary**

Management described a quarter of strong expansion alongside some near-term margin moderation, with revenue at about INR2,700 crores and operating income, EBITDA and PAT all up year on year even as EBITDA margin came in slightly below last year. The company also reported record order intake of INR5,968 crores since the start of the quarter and an all-time high order book of INR32,715 crores, giving it visibility across eight business areas and supporting management’s view that it remains on track for its INR25,000 crores annual inflow guidance. Tone on the call was confident but measured: management emphasized a stronger balance sheet, helped by INR1,400 crores raised through an oversubscribed QIP and credit rating upgrades, with net debt-to-equity around 0.3x, while also acknowledging delays, commodity inflation and labour issues that are pressuring margins near term. Strategic priorities centered on larger, more mechanized projects, including data centers, where execution is ramping up and revenue contribution is expected from the MEP phase around Q4. Management reaffirmed 20% to 25% revenue growth guidance, around 10% average margin for the year, and said H2 growth should remain in line with H1.

**Positives**

- **Strong Revenue, EBITDA, and Profit Growth**: The company delivered robust year-on-year operating performance, with Q2 FY27 total operating income rising 25% to INR2,749 crores, EBITDA increasing 15% to INR280 crores, and PAT advancing 21% to INR131 crores. Momentum also carried into the first half, where operating income reached INR5,470 crores, up 15%, while EBITDA rose 12% to INR565 crores and PAT grew 10.8% to INR271 crores. This indicates sustained scale-up across both quarterly and half-year periods, even as margins moderated slightly versus the prior year.
- **Exceptional Order Inflow and Record Backlog Visibility**: Order intake remained very strong, with the company securing INR5,968 crores of new orders since the start of the quarter, including INR3,487 crores in Q2 FY27 and another INR2,481 crores in October 2026. This pushed the order book to an all-time high of INR32,715 crores, well above the historical INR20,000-21,000 crores range, providing materially better revenue visibility. The backlog is diversified across eight business areas, with meaningful exposure to maritime structures, urban infrastructure, metro and airport work, industrial buildings, and data centers, supporting a broad and resilient growth base.
- **Successful Capital Raise and Stronger Financial Flexibility**: The company completed a well-subscribed QIP that raised INR1,400 crores through the issue of 1.26 crore equity shares at INR1,108 per share, with demand at about 2.3x the base deal size. Management intends to use the proceeds for capex, debt repayment, working capital, and general corporate purposes, which should strengthen balance-sheet flexibility and support future growth execution. The raise also broadens financial capacity for larger project opportunities and provides additional funding headroom.
- **Improving Credit Profile and Balance-Sheet Credibility**: All three rating agencies took positive action on the company, with ICRA and CRISIL assigning AA (Stable) ratings and CARE upgrading the company to AA- (Stable). These actions strengthen the company’s credit profile and reinforce lender and investor confidence. Combined with the conservative leverage position of around 0.3x debt-to-equity and healthy liquidity, the upgraded ratings enhance financing flexibility for future capex and project expansion.
- **Healthy Execution Momentum and Project Completion Tailwinds**: Operational execution remained solid, with quarterly revenue around INR2,700 crores and roughly flat sequentially despite the usual second-quarter seasonal softness, indicating resilience in delivery. Several important projects are nearing completion, including metro, port, and infrastructure jobs, while previously stalled work at Vadhavan Port has restarted after a long pause. At the same time, new projects have begun and ongoing international and domestic work is progressing well, which supports continuity in execution and near-term cash conversion.
- **Data Center Platform Scaling and Future Revenue Ramp**: The company is building a meaningful data center business, with work in hand of about INR5,000 crore to INR6,000 crore and execution underway across six data center projects, including sites in Vizag and Gujarat. Civil work is advancing, electromechanical packages have been finalized, and revenue contribution is expected to ramp as MEP supplies arrive and installation begins, with traction anticipated in the fourth quarter and meaningful contribution around January next year. Rising inquiries and additional opportunities in Mumbai, Vizag, and Gujarat suggest that this segment could become an important future growth driver.
- **Large Project Pipeline and Upgraded Growth Ambition**: Management continues to move up the project-size curve, shifting from smaller contracts toward opportunities in the INR3,000 crore to INR6,000 crore range as capabilities and qualification strength improve. The company has reiterated 20% to 25% revenue growth guidance and expects around 25% top-line CAGR over the next three years, supported by stronger order visibility and an expanding pipeline. Recent wins in marine, metro, rail, data center, port, and defense-related work show that the strategy is already translating into larger-ticket opportunities.
- **Strong Long-Term Opportunity From Group and External Capex**: The company sees a substantial addressable opportunity set from both group and external sources, with management estimating around INR50,000 crores of potential business from the group’s planned capex and about INR1.3 lakh crores from external opportunities. This combined pipeline suggests a very large multi-year demand runway across marine, metro, tunnel, nuclear, data center, and infrastructure segments. The scale of this opportunity pool supports confidence in sustained order inflow and long-term growth visibility.

**Negatives**

- **Margin Compression and Delayed Profitability Ramp-Up**: The company is facing pressure on margins despite continued revenue growth, with EBITDA margin in Q2 FY27 declining to 10.2% from 11.1% a year earlier. Management also indicated that near-term profitability has been held back by commodity inflation, labor issues, certification delays, and execution timing, while several newly secured jobs have not yet contributed meaningfully because they remain below the threshold for margin recognition. Although management expects these issues to ease as newer orders ramp up, the current and near-term effect is weaker margin conversion and delayed earnings benefit from recent order wins.
- **Return on Equity Pressure from Capital-Intensive Expansion**: The company’s expansion strategy carries clear near-term return pressure because large capital expenditures are expected to take about 24 months before contributing materially to revenue and profit. Management acknowledged that ROE may remain under pressure during this period, as the business is committing significant capital upfront in exchange for longer-term scale benefits. This creates a negative near-term financial profile, with returns likely to lag investment until projects and new equipment begin generating sufficient operating contribution.

**Plans / guidance**

- QIP proceeds are intended to fund capex, repayment of certain borrowings, working capital requirements, and general corporate purposes, and management said the capital can also be redeployed toward other projects if a specific expected order does not materialize.
- The company expects to secure around INR25,000 crores of order inflow for the full year, with potential to exceed that target, and it is pursuing a broad external pipeline of approximately INR1.3 lakh crores across marine, underground metro, tunnel, PSP, elevated metro, and nuclear opportunities, alongside a larger internal pipeline.
- Management expects to deliver a full-year EBITDA margin of around 10% plus, with margin contribution from recently won projects such as Vadhavan Port, Morsagar, Munger, K-RIDE, DMRC, and Pune expected over the next one to two quarters as certification delays, execution timing issues, commodity inflation, and labor constraints ease.
- Revenue growth guidance remains unchanged at 20%–25%, and management reiterated an expectation of at least 25% top-line CAGR over the next three years as the business scales.
- Base-case capex for H2 and FY28 is expected to be another INR150 crore–INR200 crore, but spending could rise by INR1,000 crore–INR1,500 crore if a large-diameter TBM project is secured; management said the larger deployment would likely flow into the next financial year because of a 14–16 month deployment cycle.
- Navi Mumbai Phase 2 discussions are in an advanced stage, the company is one of the prospective bidders, and management expects work to begin by Q3 or, at the latest, Q4.
- The company expects data center revenue traction to improve in Q4 and become more meaningful by mid-January next year as MEP work ramps up, with the first project likely entering the erection phase in January or February next year after a civil phase that typically takes about 24 months.
- Management expects the group revenue mix, which was about 35%–36% in H1, to gradually move toward the group’s larger share of the order book, where group entities now represent roughly 53%–54% of total orders and more than 70% of recent inflows.
- The company is actively pursuing additional data-center opportunities beyond Mumbai, including Vizag and Gujarat, while expecting substantial volume growth in the segment from ongoing inquiries and its capabilities in shell and core, MEPF, and testing and commissioning.
- Management said the company is targeting larger-ticket projects, moving from smaller INR20 crore–INR40 crore jobs and earlier INR500–INR2,000 crore projects toward INR3,000 crore–INR4,000 crore-plus and even INR3,000 crore–INR6,000 crore opportunities, supported by stronger qualification capability and leadership depth.
- The company is deliberately prioritizing more mechanized, less labor-intensive work over heavy manual building-type jobs, and management said machine-led capex may pressure ROE in the near term but should begin contributing to revenue and earnings after about 24 months.
- Management said the INR5,000 crore enabling approval is not an immediate dilution plan; any equity raise or leverage decision will depend on project progress, pipeline conversions, and future funding needs, with the balance sheet described as strong and levered capacity available.
- Vadhavan Port has started, but management expects the revenue and margin impact from current and expected work to be reflected mostly next year rather than this year, with limited incremental benefit expected in H2 versus H1 guidance.
- The company estimates about INR50,000 crores of potential opportunity from the Adani Group’s planned INR2 lakh crores annual capex over the next five years, in addition to about INR1.3 lakh crores of potential business outside the group.

**Delivered this quarter (executed actions)**

- Q2 FY27 total operating income increased 25% year on year to INR 2,749 crore, EBITDA rose 15% to INR 280 crore, and PAT advanced 21% to INR 131 crore; EBITDA margin was 10.2% versus 11.1% in Q2 FY26.
- H1 FY27 total operating income reached INR 5,470 crore, up 15% year on year, with EBITDA increasing 12% to INR 565 crore and PAT rising 10.8% to INR 271 crore; EBITDA margin eased to 10.3% from 10.6%.
- The company raised INR 1,400 crore through a QIP by issuing 1.26 crore equity shares at INR 1,108 per share, with bids at about 2.3x the base deal size.
- All three rating agencies took positive actions, with ICRA upgrading both long-term and short-term ratings to AA (Stable), CARE upgrading to AA- (Stable), and CRISIL assigning a fresh AA (Stable) rating.
- New order wins totaled INR 5,968 crore since the start of the quarter, including INR 3,487 crore in Q2 FY27 and INR 2,481 crore in October 2026.
- The order book reached an all-time high of INR 32,715 crore and was diversified across eight business areas, with maritime structures, urban infra, MRTS and airports, industrial structures and buildings making up 62% and data centers around 15%.
- Quarterly revenue was around INR 2,700 crore, roughly 1% above the prior quarter and better than the typical 10% to 15% seasonal decline seen in the second quarter, indicating stable execution.
- Several major projects are nearing completion, including CMRL, Bengaluru Metro, Udangudi, and Jatadhari Port, while the Bangladesh job has been substantially completed and payment has been received.
- Vadhavan Port work has restarted after being stalled for about a year and a half, and work has begun on the project.
- Execution remains active across new and ongoing work, with Pune Metro and Delhi Metro started, the Abu Dhabi job progressing well, and a new job secured in Kolkata.
- Capex stood at INR 150 crore so far, while working capital days were 96 and inventory days were 28, with management stating that monitored parameters are within control or improving.
- Bangladesh receivables are largely resolved, with work completed and paid for, no contract backlog, and the remaining balance expected soon.
- Data center work in hand is close to INR 5,000 crore to INR 6,000 crore, with additional opportunities being pursued in Mumbai, Vizag and Gujarat through the group.
- The company is executing six data center projects, with two in Vizag, four at other locations, and additional projects newly started in Gujarat; the civil structure for the first two projects has progressed to about eight floors of precast work in a 10-story building.
- For the first two data centers, the electromechanical scope has moved into the procurement phase, with vendors finalized and orders placed, and revenue recognition is expected to accelerate as supplies arrive and installation starts.
- The company is not currently L1 on any tender, but multiple tenders are in the pipeline and October brought about INR 2,500 crore of new orders.
- The company secured approximately INR 3,400 crore of orders in the prior quarter, led by a data center project from its group company, INR 800 crore from Dhamra Port, INR 700 crore for Project Varsha for the Indian Navy outer harbor, and an INR 235 crore JSW contract.
- In October, the company won about INR 2,400 crore of additional work, including Jaipur Metro at INR 781 crore, K-RIDE in Bangalore at INR 660 crore, and more than INR 1,000 crore from Assam through group company Dhubri.
- Vadhavan Port accounts for INR 1,500 crore of the company’s INR 7,500 crore port business order book, indicating a meaningful but minority share of the segment backlog.

**Previous quarter (Q1FY27) summary, for comparison**

Management characterized the quarter as stable, with steady profitability and a strong pipeline supporting a better second half. Operating income rose 6% year on year to Rs. 2,721 crores, EBITDA increased 9% to Rs. 285 crores and margin improved to 10.5%, while PAT moved up to Rs. 141 crores, reflecting disciplined execution across the portfolio. New orders of Rs. 8,519 crores in the quarter, plus additional inflows in July and L1 projects, lifted total visibility to about Rs. 10,756 crores, against work-in-hand of roughly Rs. 31,000 crores. Management said it had already secured about Rs. 8,000 crores toward its FY27 order target of around Rs. 25,000 crores and believed the rest was achievable from a pipeline of about Rs. 90,000 crores, though the hit ratio has eased to about 15%. They also noted that revenue was held back by projects still in design or mobilization, and expected Q2 to be softer before execution improves materially in Q3 and Q4.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 7.5 at 2026-09-07); NA: nps, nns; caps: Excluded from composite (NA — source absent): NPS, NNS — qs_weighted averaged over 4 of 6 dimensions; sector label: Capital goods / EPC / infrastructure (civil, marine, metro, data centers)

**MGS (management narrative): 8** (previous 8)
- Record order intake of INR 5,968 crore since the start of the quarter (INR 3,487 crore in Q2 FY27 and INR 2,481 crore in Oct 2026), evidencing fresh business wins already secured
- All-time high order book of INR 32,715 crore versus historical INR 20,000–21,000 crore range, materially improving multi-year revenue visibility
- Revenue growth delivered: Q2 FY27 operating income up 25% YoY to INR 2,749 crore; H1 FY27 operating income up 15% YoY to INR 5,470 crore, indicating execution momentum
- Scaling data center platform with INR 5,000–6,000 crore work-in-hand and six projects under execution; MEP procurement finalized and revenue ramp expected from Q4 — a new, sizable growth vector
- Balance sheet strengthened via INR 1,400 crore QIP (2.3x subscribed) and rating upgrades to AA/AA- (Stable), supporting capacity to pursue larger INR 3,000–6,000 crore projects
- Specific recent wins cited (e.g., Jaipur Metro INR 781 crore, K-RIDE INR 660 crore, >INR 1,000 crore in Assam via group, Dhamra Port INR 800 crore, Project Varsha INR 700 crore), reinforcing breadth across segments
- Management reaffirmed 20%–25% revenue growth for FY and pointed to a ~25% top-line CAGR over the next three years backed by the enlarged backlog and pipeline

**RSS (risks from the call): 7** (previous 7)
- EBITDA margin declined to 10.2% in Q2 FY27 from 11.1% a year earlier; H1 margin eased to 10.3% from 10.6%, indicating near-term profitability pressure
- Management attributed margin moderation to commodity inflation, labor issues, certification delays, and execution timing — and to new jobs still below margin-recognition thresholds
- Mitigation articulated: margins expected to improve as newer projects (e.g., Vadhavan Port, Morsagar, Munger, K-RIDE, DMRC, Pune) ramp over the next 1–2 quarters; full-year margin guided at around 10%+
- Acknowledged ROE pressure from mechanization/capex with ~24-month payback before meaningful P&L contribution — a near-term financial headwind
- Working capital at 96 days and inventory at 28 days, with parameters described as controlled/improving; Bangladesh receivables largely resolved with payment received, bounding cash-flow risk
- No legal, regulatory, or governance issues disclosed; leverage low (net D/E ~0.3x) and ratings upgraded to AA/AA- (Stable), reducing balance-sheet risk despite operational headwinds

**BOS (brokers' opinion): 7** (previous NA)
- Broker maintains Buy with TP INR 1,550 (+16% upside) anchored to execution of a visible order book and deployment of QIP proceeds
- Specific structural catalyst: acquisition by Adani group, giving access to group capex and driving order inflows (INR 200bn over last 4 quarters, 60% from group companies)
- Funding catalyst already executed: INR 14bn QIP to purchase TBMs and enable larger tunnelling projects
- Execution momentum evidenced: YTD order intake INR 145bn vs FY27 guidance INR 250bn; order book at 3.1x; Q2 revenue INR 27.5bn with 9.7% EBITDA margin indicating order-to-revenue conversion underway
- Thesis framed around sustained OI outlook and margin expansion from scale (expected earnings CAGR 27%) rather than generic sector growth

**BRS (brokers' risks): 8** (previous NA)
- Explicit broker risk factors: 'Lower than anticipated order inflows' and 'Execution risk'
- Thesis dependency called out: revenue/margin trajectory hinges on order-to-revenue conversion and effective deployment of QIP-funded capex
- Working-capital volatility and free-cash-flow pressure flagged; failure to normalise WC or execute capex could worsen leverage and force estimate cuts
- Valuation sensitivity to group pipeline and margin improvement noted; a miss here would weaken the case
- No governance, regulatory, or enforcement-action risks flagged; broker sentiment remains Buy, indicating risks seen as manageable

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/CEMPRO/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-11-09** (Q2FY27): Buy; TP 1550 (previous None); CMP 1335  [`Main_CEMPRO_Q2FY27_c94001791b6e1a3211d42683.json`]

Thesis: Cemindia is being driven by strong order inflows which the broker states position the company to meet its FY27 guidance and translate into near-term revenue growth as recent wins move into execution. The company’s improved profitability metrics are attributed to higher scale and larger project mix, while a successful QIP raise is being used to fund TBM purchases to enable tunnelling opportunities. The analyst view is underpinned by a large and visible order pipeline from external bids and group entities which supports a higher multiple. The Buy stance and unchanged target price explicitly rely on execution of the order-to-revenue conversion and deployment of QIP proceeds into capacity enabling further growth.

Catalysts: Acquisition by the Adani group boosting growth outlook; Strong external bid pipeline and group opportunities; Raised INR 14bn via QIP to fund TBM purchases and capex; High order book / healthy book-to-bill ratio

Risks: Lower than anticipated order inflows; Execution risk

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/CEMPRO/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / epc): YoY; vs the FY inflow guide. row in B: 12,005 Rs Cr (H1 FY27, definition_changed)
- **Order book and book-to-bill** (`order_book`, shared; infra / epc): order book / TTM revenue; share from government and from slow-moving projects. row in B: 32,715 Rs Cr (30 Sep 2026, ok)
- **Revenue growth vs guidance** (`revenue_growth`, shared; infra / epc): execution vs the FY guide. row in B: 25% % (Q2 FY27, ok)
- **EBITDA margin vs guidance** (`ebitda_margin`, shared; infra / epc): core EPC margin. row in B: 10.2% % (Q2 FY27, ok)
- **Working capital** (`nwc_pct_revenue`, shared; infra / epc): NWC % of revenue; government receivables; arbitration claims. row in B:   (Q2 FY27, not_disclosed)
- **Net debt** (`net_debt`, shared; infra / epc): standalone net debt trend. row in B: 773 Rs Cr (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

