# TECHNOE: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (error SSLError: HTTPSConnectionPool(host='www.techno.co.in', port=443): Max retries exceeded wit); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Techno Electric & Engineering Company Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/TECHNOE/`.

- **infra** (SCTR_0005): held, start weight 5.93%; sub-sector **epc** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 8.07%; sub-sector **construction_mep** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/TECHNOE.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: TECHNOE
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (quarter ended 30-Sep-26)", doc_date: unknown}
  - {path: "cycles/2026Q4/profiles/packs/TECHNOE.txt", kind: input_pack, period: "Q2FY27", doc_date: 2026-12-10}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "Transmission EPC (65% of order book) fits an EPC contractor. TBCB assets and smart-metering O&M are contracted annuities (contracted_cash_flow). Data-centre colocation and cloud services have no matching template label. Concall not read; no revenue split by segment in the deck."
template_fit_source: "deck p.10 (order book mix), p.12, p.14, p.15, p.17, p.19"
segments:
  - {name: "Transmission EPC", what_it_does: "EHV substations and transmission lines built for PGCIL, state transcos and others; 400/220/132 kV substation work (NERES XVI in progress)", share: "~65% of order book (EPC order book Rs 66,023 Mn)", base: "order book 30-Sep-26", source: "deck p.10, p.14"}
  - {name: "Transmission TBCB assets (Engine I)", what_it_does: "Ownership of transmission assets won through TBCB bids; 4 won, 3 monetised to IndiGrid and platform partners; annuity cash flows", share: "~4% of order book (TBCB order book Rs 4,235 Mn)", base: "order book 30-Sep-26", source: "deck p.10, p.13, p.14, p.12"}
  - {name: "Smart metering (AMI) with O&M annuity", what_it_does: "Installs and runs smart meters in MP, J&K, Jharkhand, Tripura; 27-month installation plus 93-month O&M phase; 2.24 Mn meters awarded", share: "~14% of order book", base: "order book 30-Sep-26", source: "deck p.10, p.13, p.15"}
  - {name: "Distribution", what_it_does: "not described in deck (order-book label only)", share: "~7% of order book", base: "order book 30-Sep-26", source: "deck p.10"}
  - {name: "FGD", what_it_does: "not described in deck (order-book label only)", share: "~7% of order book", base: "order book 30-Sep-26", source: "deck p.10"}
  - {name: "Data centres (Techno Digital, Engine II)", what_it_does: "Own-and-operate data-centre campuses: Chennai Phase 1 live (24 MW), Noida Phase 0 live (500 kW IT, Phase 1 of 5 MW due FY27 end), Kolkata 12 MW under construction, Andhra Pradesh under construction; Gurgaon 0.4 MW and Mumbai 0.8 MW edge DCs live; plan 250 MW by FY32", share: "~3% of order book; revenue not in this document", base: "order book 30-Sep-26", source: "deck p.10, p.16, p.17"}
  - {name: "Edge network and cloud services (Engine II)", what_it_does: "102 edge locations in 23 states with RailTel fibre access; private, hybrid and sovereign cloud and managed services run from Gurgaon under a DoT licence", share: "not_in_this_document", base: "n/a", source: "deck p.17, p.19"}
  - {name: "IPTL and DPTL SPVs (IndiGrid partnership)", what_it_does: "Ishanagar (IPTL) commissioning done, 90% of order value received in Q3; Dhule (DPTL) under execution, expected closure Mar-27; partnership with IndiGrid; stake size not stated", share: "not_in_this_document", base: "n/a", source: "deck p.14"}
company_leads_with:
  - {fact: "H1 FY27 consolidated revenue Rs 17,382 Mn, +27% YoY vs Rs 13,694 Mn; core EBITDA Rs 2,810 Mn, +38%", period: "H1 FY27", base: consolidated, source: "deck p.5, p.7"}
  - {fact: "Q2 FY27 consolidated revenue Rs 11,079 Mn, +31% YoY; core EBITDA Rs 1,814 Mn, +63%; core EBITDA margin 16.38% vs 13.2%", period: "Q2 FY27", base: consolidated, source: "deck p.6, p.7"}
  - {fact: "Order inflow Q2 FY27 Rs 15,284 Mn; H1 Rs 21,950 Mn; total order book ~Rs 101,000 Mn; L1 ~Rs 11,910 Mn awaiting award; Rs 3,110 Mn won after Q2", period: "Q2 FY27 / H1 FY27", base: "order book 30-Sep-26", source: "deck p.5, p.6, p.10"}
  - {fact: "Data centres: Chennai Phase 1 live (24 MW); cumulative DC capex ~Rs 658 Cr; ~150 MW IT load under discussion, 30+ open opportunities", period: "as at 30-Sep-26", base: "portfolio", source: "deck p.17, p.18"}
  - {fact: "Smart-metering installation 85% at 30-Oct-26, up from 70% at FY26 close; company targets 100% by end FY27", period: "as at 30-Oct-26", base: "AMI portfolio", source: "deck p.15, p.6"}
  - {fact: "Consolidated PAT Rs 1,585 Mn in Q2 FY27, +52.4%; standalone PAT Rs 1,361 Mn, +10.3%, with effective tax rate 23.2% vs 14.4%", period: "Q2 FY27", base: "consolidated and standalone", source: "deck p.7, p.9"}
  - {fact: "Other current assets (contract assets, per management) rose to Rs 20,428 Mn from Rs 17,048 Mn; investments fell to Rs 20,580 Mn from Rs 22,007 Mn as QIP funds were deployed", period: "30-Sep-26 vs 31-Mar-26", base: consolidated, source: "deck p.8"}
kpis:
  - {id: order_book, name_in_document: "Total order book (unexecuted value)", unit: "Rs Mn", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 101000, period: "as at 30-Sep-26", base: "not stated (approx.)", source: "deck p.10"}}
  - {id: order_inflow, name_in_document: "New orders won", unit: "Rs Mn", disclosed: yes, where: "deck p.5, p.6, p.10", kind: own, latest: {value: 15284, period: "Q2 FY27", base: "not stated", source: "deck p.6, p.10"}}
  - {id: order_inflow_h1, name_in_document: "Order inflow", unit: "Rs Mn", disclosed: yes, where: "deck p.5", kind: own, latest: {value: 21950, period: "H1 FY27", base: "not stated", source: "deck p.5"}}
  - {id: revenue, name_in_document: "Revenue from Operations", unit: "Rs Mn", disclosed: yes, where: "deck p.5, p.7, p.9", kind: own, latest: {value: 11079, period: "Q2 FY27", base: consolidated, source: "deck p.7"}}
  - {id: core_ebitda_margin, name_in_document: "Core EBITDA %", unit: "%", disclosed: yes, where: "deck p.6, p.7, p.9", kind: own, latest: {value: 16.38, period: "Q2 FY27", base: consolidated, source: "deck p.7"}}
  - {id: core_ebitda_margin_standalone, name_in_document: "Core EBITDA % (standalone)", unit: "%", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 13.45, period: "Q2 FY27", base: standalone, source: "deck p.9"}}
  - {id: pat, name_in_document: "PAT - Continued Operations", unit: "Rs Mn", disclosed: yes, where: "deck p.7, p.9", kind: own, latest: {value: 1585, period: "Q2 FY27", base: consolidated, source: "deck p.7"}}
  - {id: ami_install_pct, name_in_document: "Portfolio-wide installation", unit: "%", disclosed: yes, where: "deck p.6, p.15", kind: own, latest: {value: 85, period: "as at 30-Oct-26", base: "AMI portfolio", source: "deck p.15"}}
  - {id: dc_operational_mw, name_in_document: "Campus capacity (Chennai Phase 1 live)", unit: "MW (IT load unless marked)", disclosed: yes, where: "deck p.5, p.17", kind: own, latest: {value: 24, period: "as at 30-Sep-26", base: "IT load", source: "deck p.17"}}
  - {id: dc_capex_cum, name_in_document: "Cumulative data centre capex", unit: "Rs Cr", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 658, period: "cumulative to 30-Sep-26", base: "portfolio", source: "deck p.18"}}
  - {id: dc_revenue, name_in_document: "Data centre revenue", unit: "Rs Mn", disclosed: no, where: "not_in_this_document", kind: own, latest: {value: null, period: "n/a", base: "n/a", source: "deck (whole); concall not read"}}
  - {id: customer_concentration, name_in_document: "Key customers (Vertical Share)", unit: "%", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 37, period: "as at 30-Sep-26", base: "basis not stated (PGCIL)", source: "deck p.10"}}
guidance:
  - {item: "Core EBITDA margin (standalone)", status: given, value: "within 13-14% guided band", source: "deck p.9"}
  - {item: "AMI portfolio completion", status: given, value: "100% by end FY27; J&K Q3 FY27; Jharkhand and Tripura Q4 FY27", source: "deck p.6, p.15"}
  - {item: "Noida Phase 1 (5 MW)", status: given, value: "completion by end FY27", source: "deck p.17"}
  - {item: "Andhra Pradesh data centre", status: given, value: "live by H1 FY28", source: "deck p.6, p.17"}
  - {item: "Kolkata campus", status: given, value: "live by FY29", source: "deck p.17"}
  - {item: "Dhule (DPTL) closure", status: given, value: "expected Mar-27", source: "deck p.14"}
  - {item: "Data-centre portfolio", status: given, value: "250 MW planned by FY32", source: "deck p.16"}
  - {item: "Revenue, order inflow, margin (group)", status: not_in_this_document, value: null, source: "deck (whole); concall missing, not read"}
  - {item: "Capex plan and funding for DC and TBCB", status: not_in_this_document, value: null, source: "deck (whole); concall missing, not read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [order_book_cover, pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm]
  not_used: ["pb (asset-light contractor; default)", "pe_ltm alone (cash and investments earn treasury income, and the data-centre build-out is not yet earning)"]
  reason: "Techno is a transmission EPC order-book contractor with a large treasury and a separate data-centre platform, so the EPC core is valued on order cover and P/E and the platform and TBCB assets as parts."
  follows: "differs from infra/epc note: sum of the parts is required (note names Techno), and DC is valued apart per ai_dc/construction_mep note"
  sotp_parts:
    - {part: "Transmission EPC and smart metering (core)", method: "order_book_cover with P/E and EV/EBITDA", input: "EPC order book Rs 66,023 Mn, about 65% of order book (deck)"}
    - {part: "Data centres (Techno Digital, Engine II)", method: "EV per MW or DCF of contracted rent (dc_platforms method)", input: "cumulative capex Rs 658 Cr, 250 MW plan by FY32 (deck p.16, p.18); contracted MW and rent not_in_profile"}
    - {part: "TBCB transmission assets (Engine I)", method: "monetisation value or book value of equity", input: "TBCB order book Rs 4,235 Mn (deck); sale proceeds not stated (deck p.12, p.13)"}
  needs_input: ["order_book_cover: metric not computed by code", "sotp_parts: DC contracted MW and rent, TBCB equity invested and monetisation proceeds", "borrowings figure and share count: not in deck"]
valuation_inputs:
  - {fact: "Balance sheet 30-Sep-26 (consolidated): cash and equivalents Rs 2,657 Mn; current investments Rs 20,580 Mn; non-current financial liabilities Rs 9 Mn; current borrowings not shown in deck", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.8"}
  - {fact: "Debt-free balance sheet claimed; no borrowings figure given in deck", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.12"}
  - {fact: "Total equity (shareholders funds) Rs 43,344 Mn", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.8"}
  - {fact: "Share count and market cap not in deck", share_count: "not_in_this_document", source: "deck (whole)"}
  - {fact: "Data-centre cumulative capex Rs 658 Cr (Chennai Rs 565 Cr) with 250 MW plan by FY32", source: "deck p.16, p.18"}
  - {fact: "Smart-metering project value ~Rs 26,120 Mn; 120-month term (27 install + 93 O&M)", source: "deck p.15"}
  - {fact: "Monetisation of completed TBCB SPVs to IndiGrid and platform partners (3 of 4 monetised); proceeds not stated", source: "deck p.12, p.13"}
  - {fact: "Other current assets (contract assets) Rs 20,428 Mn at 30-Sep-26 vs Rs 17,048 Mn at 31-Mar-26", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.8"}
break_signals:
  - {signal: "Other current assets (mainly contract assets) up Rs 3,380 Mn in H1 FY27 (d) 20,428 - 17,048; realisation depends on billing milestones", source: "deck p.8"}
  - {signal: "Consolidated core EBITDA margin 16.38% vs standalone 13.45% in Q2 FY27 (d) gap 2.93 pts; management attributes the gap to SPV-level margins, especially smart metering", source: "deck p.7, p.9"}
  - {signal: "Other income down to Rs 285 Mn from Rs 375 Mn in Q2 as capital goes into TBCB assets", source: "deck p.6, p.7"}
  - {signal: "Smart-metering installation 85% vs schedule of 100% by end FY27; three AMI lots due Q3 and Q4 FY27", source: "deck p.6, p.15"}
  - {signal: "Build-out is back-loaded per CEA data quoted by company; company's own execution slide cites September share of H1 output", source: "deck p.22"}
  - {signal: "Data centres: capex Rs 658 Cr cumulative with no DC revenue disclosed in this document", source: "deck p.18; concall not read"}
web_facts: []
flags: []
```

## B. KPI values for TECHNOE (`cycles/2026Q4/data/kpi/kpi_values.csv`, 44 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1108 | 843 (Q2 FY26) | 630 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 181 | 111 (Q2 FY26) | 100 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 16 | 13 (Q2 FY26) | 16 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 29 | 38 (Q2 FY26) | 29 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 6 | 7 (Q2 FY26) | 4 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 6 | 2 (Q2 FY26) | 6 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 198 | 140 (Q2 FY26) | 118 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 158 | 104 (Q2 FY26) | 93 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 13.62 | 8.94 (Q2 FY26) | 8.02 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 44.6194 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 72.493 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 2360.8 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 485.503 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 56.9231 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_book | yes | as at 30-Sep-26 | ~101,000 | not disclosed | not disclosed | not disclosed | Rs Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | extract | ok | total order book, unexecuted value, printed as approximate; Order book printed only as at 30 Sep 2026; no Sep 2025 or Jun 2026 value printed |
| order_inflow | yes | Q2 FY27 | 15,284 | not disclosed | not disclosed |  | Rs Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | extract | ok | new orders won in Q2; Rs 3,110 Mn more won after Q2 (p.6); Q2 FY27 inflow printed; no Q2 FY26 or Q1 FY27 inflow printed; deck only, no conca |
| order_inflow_h1 |  | H1 FY27 | 21,950 | not disclosed |  |  | Rs Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11 | extract | ok | fresh orders won in H1, headline on p.5; H1 FY27 inflow printed with YoY note but no H1 FY26 value; half-year line so pq empty |
| revenue |  | Q2 FY27 | 11,079 | 8,434 (Q2 FY26; p.7) | not disclosed |  | Rs Mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | extract | ok | consolidated P&L revenue from operations; +31.4% YoY as printed; Q1 FY27 revenue not printed (only H1 and Q2) |
| core_ebitda_margin |  | Q2 FY27 | 16.38% | 13.2% (Q2 FY26; p.7) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | extract | ok | core EBITDA % consolidated; also on p.6; Consolidated Core EBITDA percent row; Q1 FY27 not printed |
| core_ebitda_margin_standalone |  | Q2 FY27 | 13.45% | 13.77% (Q2 FY26; p.9) | not disclosed |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | extract | ok | standalone core EBITDA %; Q2 FY26 13.77% on same page; Standalone Core EBITDA percent row; Q1 FY27 not printed |
| pat |  | Q2 FY27 | 1,585 | 1,040 (Q2 FY26; p.7) | not disclosed |  | Rs Mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | extract | ok | PAT from continued operations; also on p.6; PAT Continued Operations row; Q1 FY27 not printed |
| ami_install_pct |  | as at 30-Oct-26 | 85% | not disclosed | not disclosed | 70% (FY26 close; p.15) | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11 | extract | ok | AMI portfolio-wide installation as at 30 Oct 2026; 70% at FY26 close (p.15); Installation 85 percent as at 30 Oct 2026 and 70 percent at FY2 |
| dc_operational_mw |  | as at 30-Sep-26 | 24 | not disclosed | not disclosed | not disclosed | MW | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | extract | ok | Chennai campus, status Phase 1 Live; capacity column is IT load unless marked (p.17 footnote); 24 MW Chennai Phase 1 live printed for Sep 20 |
| dc_capex_cum |  | cumulative to 30-Sep-26 | 658 | not disclosed | not disclosed |  | Rs Cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11 | extract | ok | cumulative data centre capex across projects till date (no as-at date printed on the figure); Chennai alone about Rs 565 Cr at 30 Sep 2026;  |
| dc_revenue |  | not stated |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck (concall not in pack); no data centre revenue printed |
| customer_concentration |  | as at 30-Sep-26 | 37% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | extract | ok | top customer Power Grid Corporation of India; Adani Energy Solutions 12%, Resonia 8%, DVC 8%, RRVPNL 7%, others 28% (p.10); Power Grid 37 pe |
| revenue_growth | yes | Q2 FY27 | +31.4% | not disclosed | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | extract | ok | consolidated revenue growth YoY; no revenue guidance printed for Q2 on the deck; YoY +31.4 percent printed for Q2 FY27 only; no Q2 FY26 or Q |
| ebitda_margin | yes | Q2 FY27 | 16.38% | 13.2% (Q2 FY26; p.7) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | extract | ok | copied from K05 (same item); standalone 13.45% is within the 13-14% guided band (p.9); Same consolidated Core EBITDA percent row as core_ebi |
| nwc_pct_revenue | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and balance sheet (p.8); no working capital % of revenue or receivable days printed |
| net_debt | yes | Q2 FY27 | debt free | not disclosed | not disclosed | not disclosed |  | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok | company states it is currently debt free (p.12); no net debt figure printed; cash 2,657 Mn at 30 Sep 2026 on p.8; Debt free stated for Q2 FY |
| dc_order_inflow_book | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck (concall not in pack); order book mix on p.10 has a Data Centre slice but its value (3% or 14%) cannot be paired reliably from |
| own_dc_assets_mw | yes | Q2 FY27 | 24 | not disclosed | not disclosed | not disclosed | MW | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | extract | ok | Chennai Phase 1 live; also Gurgaon EDC 0.4 MW and Mumbai EDC 0.8 MW live; Noida Phase 0 500 kW operational; 250 MW planned by FY32 (p.16); 2 |
| execution_margin | yes | Q2 FY27 | 16.38% | 13.2% (Q2 FY26; p.7) | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11 | extract | ok | consolidated core EBITDA % as for S04; no separate EPC margin printed; Same consolidated Core EBITDA percent row as core_ebitda_margin; Q1 F |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_core_ebitda_margin_standalone | within the 13–14% guided band | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | ok | standalone core EBITDA margin; the period of the band is not printed |
| guidance_ami_portfolio_completion | with schedule 100% completion by end of FY27 | end of FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | ok | AMI portfolio; p.15: J&K AMI 2 due Q3 FY27, Jharkhand and Tripura due Q4 FY27 |
| guidance_noida_phase_1_5_mw | Phase 1 (5 MW) completion targeted by end of FY27 | end of FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | ok | Noida campus |
| guidance_andhra_pradesh_data_centre | targeted live by H1 FY28 | H1 FY28 | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | ok | Andhra Pradesh, 1.35 MW IT load; p.6 says 2 MW facility load to be operational by H1 FY28 |
| guidance_kolkata_campus | targeted live by FY29 | FY29 | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11 | ok | Kolkata campus, 12 MW; foundation works in progress |
| guidance_dhule_dptl_closure | Expected closure: Mar'27 | Mar 2027 | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11 | ok | Dhule (DPTL), IndiGrid partnership, under execution |
| guidance_data_centre_portfolio | 250 MW planned portfolio by FY32 | FY32 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11 | ok | data-centre portfolio; p.17 repeats 250 MW planned by FY32; p.18 shows about 150 MW under discussion, not guidance |
| guidance_revenue_order_inflow_margin_group | not given |  |  |  | not_disclosed | searched deck (concall not in pack); no group revenue, order inflow or margin guidance printed |
| guidance_capex_plan_and_funding_for_dc_and_tbcb | not given |  |  |  | not_disclosed | searched deck (concall not in pack); no capex plan or funding guidance for DC or TBCB printed |

**Profile may be stale** (fetch agent, 2026-11): Edge network of 102 locations in 23 states in partnership with RailTel, rolling out (p.17) (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['order_book_cover', 'pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm']; not used: ['pb (asset-light contractor; default)', 'pe_ltm alone (cash and investments earn treasury income, and the data-centre build-out is not yet earning)']
- reason: Techno is a transmission EPC order-book contractor with a large treasury and a separate data-centre platform, so the EPC core is valued on order cover and P/E and the platform and TBCB assets as parts.; follows: differs from infra/epc note: sum of the parts is required (note names Techno), and DC is valued apart per ai_dc/construction_mep note; needs input: ['order_book_cover: metric not computed by code', 'sotp_parts: DC contracted MW and rent, TBCB equity invested and monetisation proceeds', 'borrowings figure and share count: not in deck']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 10409.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -2288.7 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 2360.8 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 539.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/TECHNOE/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 8120.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 15.07 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 21.4404 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 34.97 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 25.5977 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.743 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 25.5977 (DB freeze 2026-12-04) |
| pb | 2.5041 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.74 | % | ok | screener | stocks/TECHNOE/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 10,409 cr; rank (trading universe) 557; GICS Construction & Engineering; last results 2026-11-12.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 999 cr | 154 cr | 15.4 | 243 cr | 22.10 | 14.1 | 0.00 | 258 cr | 225 cr |
| 2023 | 829 cr | 79 cr | 9.5 | 97 cr | 8.88 | 5.1 | 0.00 | 93 cr | 28 cr |
| 2024 | 1,502 cr | 202 cr | 13.4 | 271 cr | 25.18 | 13.2 | 0.00 | -198 cr | -379 cr |
| 2025 | 2,269 cr | 333 cr | 14.7 | 378 cr | 33.25 | 12.8 | 0.01 | 453 cr | 285 cr |
| 2026 | 3,252 cr | 445 cr | 13.7 | 449 cr | 38.58 | 11.4 | 0.02 | -590 cr | -657 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 486 cr; 1y / 3y TTM NI CAGR 8.962 / 51.989; quality comment: valid data
- Net cash Rs 2,289 cr at 31-Mar-26 (total debt 72 - cash 2,361, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,361 cr at 30-Sep-26; gross debt FY21 40, FY25 39, FY26 72. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.50; P/E 21.4; fwd P/E 1y / 2y 16.9 / 15.2
- Estimates: FY1 revenue growth 25.897; FY1 / FY2 EPS growth 18.558 / 31.557
- Price: close 895.05; change 1m / 3m / 6m / 1y 7.9% / -8.3% / -14.5% / -25.7%; distance from 52-week high -35.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 56.92% (0.00 pp), MF 19.80% (-0.18 pp), FII 8.09% (0.01 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 30.6902, STG 71.5655, LTG 85.8841, value 74.6334, RS 1y 11.875, momentum 17.2107; bottom-quintile: rs1yr [cutoff: 0.7344, got: 0.6206], momentum [cutoff: 0.70165, got: 0.6144], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.548 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 2.1759 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 19.7996 | >= 2.5 |
| default probability (SDP) | 0.0666 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       rs1yr_score [cutoff: 0.7344, got: 0.6206], momentum_score [cutoff: 0.70165, got: 0.6144], .
Liquidity: avg Rs 18.2497 cr/day; % days 100; one-mil % 0.548; max 2.1759.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/TECHNOE/quarterly.csv` <- https://www.screener.in/company/TECHNOE/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 1 of 8** Jun 2025: screener 136 vs workbook 110.95

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 441.0 | -5.0 | 70.0 | 16.0 | 39.0 | 105.0 | 94.0 | 8.1 |
| Dec 2024 | 636.0 | 95.0 | 90.0 | 14.0 | 44.0 | 129.0 | 96.0 | 8.25 |
| Mar 2025 | 816.0 | 86.0 | 127.0 | 16.0 | 53.0 | 174.0 | 135.0 | 11.58 |
| Jun 2025 | 526.0 | 40.0 | 92.0 | 18.0 | 73.0 | 161.0 | 136.0 | 11.7 |
| Sep 2025 | 843.0 | 91.0 | 111.0 | 13.0 | 38.0 | 140.0 | 104.0 | 8.94 |
| Dec 2025 | 872.0 | 37.0 | 126.0 | 14.0 | 32.0 | 144.0 | 119.0 | 10.25 |
| Mar 2026 | 1010.0 | 24.0 | 132.0 | 13.0 | 32.0 | 155.0 | 115.0 | 9.85 |
| Jun 2026 | 630.0 | 20.0 | 100.0 | 16.0 | 29.0 | 118.0 | 93.0 | 8.02 |
| Sep 2026 | 1108.0 | 31.0 | 181.0 | 16.0 | 29.0 | 198.0 | 158.0 | 13.62 |

## 3. Return since the last rebalance

- infra: 0.8% (2026-09-16 -> 2026-12-03); vs benchmark -5.9 pp; contribution 0.05 pp; sub-sector -9.4 pp; stock-specific 3.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -0.7% (2026-09-17 -> 2026-12-03); vs benchmark -6.8 pp; contribution -0.06 pp; sub-sector -10.6 pp; stock-specific 3.8 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/TECHNOE/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (error SSLError: HTTPSConnectionPool(host='www.techno.co.in', port=443): Max retries exceeded wit). Transcript is hosted on techno.co.in, which failed the SSL check; not downloaded. Open by hand if needed.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 5.9 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 5** (previous 3)
- Q2 consolidated results reported: net profit INR 1,584.1 million and revenue INR 11,078.7 million — company-specific but routine disclosure with no beat/miss context or new guidance
- Investor presentation release (Q2 FY26-27) is an administrative availability notice; no substantive catalysts or figures highlighted in the snippet
- Integrated Governance Report publication is a compliance/administrative update, not a growth driver
- All items carry neutral sentiment (positive=0.0, negative=0.0), and none describe orders, partnerships, commissioning, acquisitions, or policy tailwinds naming the company

**NNS (news negatives): 10** (previous 10)
- No news items report enforcement actions (CBI/SEBI/ED/IT), fraud/accounting issues, defaults, or bankruptcies — no auto-cap triggers
- The negative candidate pool is empty (all items margin = 0.0), indicating no company-specific adverse developments in the window
- Duplicative entries concern routine investor presentation and governance report announcements, which do not imply operational or financial stress
- Q2 results coverage lists figures without mention of misses, disputes, executive exits, or regulatory notices

## 6. Broker reports (S3 `aiBrokerReport_output/TECHNOE/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-13 [Investor Presentation Release; +0.0/-0.0]: Techno Electric & Engineering Company Ltd. has released its investor presentation for the second quarter of the fiscal year 2026-27. This presentation typically provides stakeholders with updates on financial performance, operational highlights, strategic initiatives, and future outlook.
- 2026-11-12 [Q2 Consolidated Financial Results; +0.0/-0.0]: Techno Electric & Engineering Company Ltd announced its Q2 consolidated financial results, reporting a net profit of INR 1,584.1 million and revenue from operations of INR 11,078.7 million.
- 2026-10-15 [Integrated Governance Report Publication; +0.0/-0.0]: Techno Electric & Engineering Co. Ltd. announced the publication of its Integrated Governance Report on October 15, 2026, covering the period up to September 30, 2026. The detailed text content of this report is not available in the provided news snippet.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / epc): YoY; vs the FY inflow guide. row in B: 15,284 Rs Mn (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / epc): order book / TTM revenue; share from government and from slow-moving projects. row in B: ~101,000 Rs Mn (as at 30-Sep-26, ok)
- **Revenue growth vs guidance** (`revenue_growth`, shared; infra / epc): execution vs the FY guide. row in B: +31.4% % (Q2 FY27, ok)
- **EBITDA margin vs guidance** (`ebitda_margin`, shared; infra / epc): core EPC margin. row in B: 16.38% % (Q2 FY27, ok)
- **Working capital** (`nwc_pct_revenue`, shared; infra / epc): NWC % of revenue; government receivables; arbitration claims. row in B:   (Q2 FY27, not_disclosed)
- **Net debt** (`net_debt`, shared; infra / epc): standalone net debt trend. row in B: debt free  (Q2 FY27, ok)
- **DC order inflow and book** (`dc_order_inflow_book`, shared; ai_dc / construction_mep): DC-related orders (MEP, EPC, pre-engineered buildings). row in B:   (Q2 FY27, not_disclosed)
- **Own DC assets (Techno)** (`own_dc_assets_mw`, shared; ai_dc / construction_mep): MW built / operated in the DC platform. row in B: 24 MW (Q2 FY27, ok)
- **Execution and margin** (`execution_margin`, shared; ai_dc / construction_mep): as for Infra EPC. row in B: 16.38% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

