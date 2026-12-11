# SIEMENS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); ppt_s3 (filled from screener.in PDF (raw text))

**Siemens Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SIEMENS/`.

- **infra** (SCTR_0005): held, start weight 3.00%; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.00%; sub-sector **electrical_infra** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/SIEMENS.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: SIEMENS
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / 6M FY27 (deck p.2: Q2 = 01.07.2026 to 30.09.2026)", doc_date: 2026-11-25}
  - {path: "cycles/2026Q4/stocks/SIEMENS/screener/Q2FY27/transcript_Nov_2026.txt", kind: concall_transcript, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-25}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Smart Infrastructure (~56% of 6M revenue) and Digital Industries (~21%) are equipment and automation makers; Mobility (~21%) is a long-cycle rail project business with lumpy orders and does not fit the equipment template."
template_fit_source: "deck p.19 (segment mix); deck p.17; concall p.6"
segments:
  - {name: "Smart Infrastructure (SI)", what_it_does: "Medium voltage, low voltage and buildings; electrification, electrical products and automation for data centres, power utilities and commercial buildings", share: "56.2% of 6M Sep 2026 revenue", base: "consolidated 6M FY27 revenue", source: "deck p.19; (d) 58.7 / 104.5 = 56.2; deck p.16; concall: transcript_Nov_2026.txt p.16"}
  - {name: "Digital Industries (DI)", what_it_does: "Automation and industrial spending; sold through OEMs, partners and end users; Eigen Engineering software launched for SMEs", share: "21.4% of 6M Sep 2026 revenue", base: "consolidated 6M FY27 revenue", source: "deck p.19; (d) 22.4 / 104.5 = 21.4; deck p.15 (labels swapped); concall: transcript_Nov_2026.txt p.5 and p.9"}
  - {name: "Mobility (MO)", what_it_does: "Rail: locomotives (9K HP locomotive project), bogies (Aurangabad, also exported to parent), propulsion (Nashik), signalling, rail electrification, metro and Vande Bharat rolling stock, Kavach", share: "21.2% of 6M Sep 2026 revenue", base: "consolidated 6M FY27 revenue", source: "deck p.17 (6M revenue 22.1); deck p.19; concall: transcript_Nov_2026.txt p.6, p.8, p.11, p.13"}
  - {name: "Goa localisation programme (GIS, vacuum interrupter plant)", what_it_does: "Capacity expansion and localisation of gas-insulated switchgear and vacuum interrupters; the documents do not assign it to a segment", share: "not_in_document", base: "n/a", source: "deck p.8; concall: transcript_Nov_2026.txt p.3"}
  - {name: "Metro rolling-stock factory (proposal)", what_it_does: "Possible factory for metro rolling stock; make, buy or partner models under review; no decision and no capex stated", share: "not_in_document", base: "n/a", source: "concall: transcript_Nov_2026.txt p.8"}
company_leads_with:
  - {fact: "Q2 new orders INR 62.3 bn, +37.8% YoY (Q2 FY26: 45.2); Mobility drove most of the increase and is a lumpy business", period: "Q2 FY27", base: consolidated, source: "deck p.14; concall: transcript_Nov_2026.txt p.5"}
  - {fact: "Q2 revenue INR 57.3 bn, +17.0% YoY (49.0); SI delivered a record revenue quarter", period: "Q2 FY27", base: consolidated, source: "deck p.14; concall: transcript_Nov_2026.txt p.5"}
  - {fact: "Order backlog INR 470.3 bn at 30 Sep 2026, +12.0% YoY (419.8); company calls it a record", period: "Q2 FY27", base: consolidated, source: "deck p.14; concall: transcript_Nov_2026.txt p.5"}
  - {fact: "Q2 EBITDA margin 11.0% vs 12.8% a year ago (-180 bp); material cost 73% of revenue vs 70%, driven by commodity prices and FX", period: "Q2 FY27", base: consolidated, source: "deck p.14; concall: transcript_Nov_2026.txt p.5 and p.15"}
  - {fact: "6M revenue INR 104.5 bn, +16.0%; 6M EBITDA margin 10.2% vs 12.8%; 6M PBT INR 11.4 bn vs 12.3", period: "H1 FY27", base: consolidated, source: "deck p.18"}
  - {fact: "Data-centre business is about 8 to 10% of SI order income; management sees no slowdown in the data-centre pipeline", period: "H1 FY27 (stated on call)", base: "SI order income", source: "concall: transcript_Nov_2026.txt p.8"}
  - {fact: "Locomotives: 40 delivered in the first year; management says it is on target to deliver 80 this year", period: "FY27 target", base: "Mobility locomotive count", source: "concall: transcript_Nov_2026.txt p.13"}
  - {fact: "Net cash from operating activities INR 13.1 bn in H1 FY27", period: "H1 FY27", base: consolidated, source: "concall: transcript_Nov_2026.txt p.5"}
kpis:
  - {id: new_orders, name_in_document: "New Orders", unit: "INR bn", disclosed: yes, where: "deck p.14, p.18; concall p.5", kind: own, latest: {value: 62.3, period: "Q2 FY27", base: consolidated, source: "deck p.14"}}
  - {id: revenue, name_in_document: "Revenue", unit: "INR bn", disclosed: yes, where: "deck p.14, p.18", kind: own, latest: {value: 57.3, period: "Q2 FY27", base: consolidated, source: "deck p.14"}}
  - {id: ebitda_margin, name_in_document: "EBITDA Margin %", unit: "%", disclosed: yes, where: "deck p.14, p.18", kind: own, latest: {value: 11.0, period: "Q2 FY27", base: consolidated, source: "deck p.14"}}
  - {id: order_backlog, name_in_document: "Order Backlog", unit: "INR bn", disclosed: yes, where: "deck p.14, p.18", kind: own, latest: {value: 470.3, period: "30 Sep 2026", base: consolidated, source: "deck p.14"}}
  - {id: profit_before_tax, name_in_document: "Profit Before Tax", unit: "INR bn", disclosed: yes, where: "deck p.14, p.18", kind: own, latest: {value: 6.8, period: "Q2 FY27", base: consolidated, source: "deck p.14"}}
  - {id: operating_cash_flow, name_in_document: "Net cash from operating activities", unit: "INR bn", disclosed: yes, where: "concall p.5, p.6", kind: own, latest: {value: 13.1, period: "H1 FY27", base: consolidated, source: "concall: transcript_Nov_2026.txt p.5"}}
  - {id: material_cost_pct, name_in_document: "Material cost as % of revenue", unit: "%", disclosed: yes, where: "concall p.5, p.15", kind: own, latest: {value: 73, period: "Q2 FY27 (prior year 70)", base: consolidated, source: "concall: transcript_Nov_2026.txt p.5"}}
  - {id: di_book_to_bill, name_in_document: "Book-to-Bill", unit: "x", disclosed: yes, where: "deck p.15; concall p.5", kind: segment_DI, latest: {value: 1.02, period: "Q2 FY27", base: "DI segment", source: "concall: transcript_Nov_2026.txt p.5 (deck p.15 agrees)"}}
  - {id: di_ebitda_margin, name_in_document: "EBITDA margin (DI)", unit: "%", disclosed: yes, where: "concall p.5", kind: segment_DI, latest: {value: 6.2, period: "Q2 FY27 (prior year 7.5)", base: "DI segment", source: "concall: transcript_Nov_2026.txt p.5"}}
  - {id: si_revenue_share, name_in_document: "Segment mix (SI), unlabelled row", unit: "%", disclosed: yes, where: "deck p.19", kind: segment_SI, latest: {value: 56.2, period: "6M Sep 2026", base: consolidated, source: "deck p.19; (d) 58.7 / 104.5 = 56.2"}}
  - {id: mo_book_to_bill, name_in_document: "Book-to-bill at", unit: "x", disclosed: yes, where: "deck p.17; concall p.6 (H1 1.52)", kind: segment_MO, latest: {value: 1.65, period: "Q2 FY27", base: "MO segment", source: "deck p.17"}}
  - {id: mo_ebitda_margin, name_in_document: "EBITDA margin (MO), H1 and Q2 on call", unit: "%", disclosed: yes, where: "deck p.17; concall p.6", kind: segment_MO, latest: {value: 9.4, period: "H1 FY27 (Q2 8.1, prior-year Q2 11.1)", base: "MO segment", source: "concall: transcript_Nov_2026.txt p.6 (deck p.17 shows 9.4)"}}
  - {id: dc_share_of_si_orders, name_in_document: "data center business ... of our Smart Infrastructure order income", unit: "%", disclosed: yes, where: "concall p.8 (verbal, range)", kind: own, latest: {value: "8 to 10", period: "H1 FY27 (stated on call)", base: "SI order income", source: "concall: transcript_Nov_2026.txt p.8"}}
  - {id: export_share, name_in_document: "Export / domestic revenue split", unit: "%", disclosed: yes, where: "concall p.7, p.14; deck p.19", kind: own, latest: {value: 13, period: "6M FY27", base: consolidated, source: "concall: transcript_Nov_2026.txt p.7 (deck p.19 shows 12.9 / 87.1)"}}
  - {id: locomotive_deliveries, name_in_document: "locomotive delivery", unit: "count", disclosed: yes, where: "concall p.13", kind: own, latest: {value: 40, period: "first year (FY26), delivered", base: "Mobility", source: "concall: transcript_Nov_2026.txt p.13"}}
guidance:
  - {item: "DI EBITDA margin corridor (asked about DI; answer: 'my margin corridor I see going forward')", status: given, value: "5% to 7% (previously 6% to 8%); CFO adds the range is volatile with FX; horizon not clearly stated", source: "concall: transcript_Nov_2026.txt p.12"}
  - {item: "Locomotive deliveries FY27", status: given, value: "80, 'bang on target'", source: "concall: transcript_Nov_2026.txt p.13"}
  - {item: "Full-year revenue or EBITDA guidance", status: not_in_this_document, value: null, source: "deck (whole) and concall (whole) read; no full-year figure in either"}
  - {item: "Margin recovery to the 13-14% level", status: none_stated_by_company, value: null, source: "concall: transcript_Nov_2026.txt p.13 (CEO: cannot predict next year or two)"}
  - {item: "Metro rolling-stock factory (Mobility capex)", status: given, value: "decision still under review; no capex amount; will disclose major capex after Board approval", source: "concall: transcript_Nov_2026.txt p.8 and p.7"}
  - {item: "Capacity (data centre, SI)", status: given, value: "adequate capacity for current demand; no restriction on expansion; no figure", source: "concall: transcript_Nov_2026.txt p.11"}
  - {item: "Pricing", status: given, value: "further list-price increases possible; no figure", source: "concall: transcript_Nov_2026.txt p.16"}
  - {item: "Export share target (20%+ within 2 to 2.5 years was asked)", status: none_stated_by_company, value: null, source: "concall: transcript_Nov_2026.txt p.14 (13% today; no target given)"}
  - {item: "Kavach orders", status: given, value: "one developmental order; bidding for more once it is executed; no figure", source: "concall: transcript_Nov_2026.txt p.11"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm, order_book_cover]
  cross_check: [pe_ltm]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Smart Infrastructure and Digital Industries are equipment and automation makers on a short-cycle order book; the 5-year average EPS is not available (18-month FY26 after demerger), so EV/EBITDA read with the order book leads; Mobility is a long-cycle rail project part."
  follows: "differs from infra/heavy_electrical note section 4: pe_on_5y_avg_eps is not_found for SIEMENS (FY26 is 18 months, one FY EPS missing), so EV/EBITDA leads until it can be rebuilt on a like-for-like basis"
  sotp_parts:
    - {part: "Smart Infrastructure and Digital Industries (equipment)", method: "EV/EBITDA and P/E on 5-year average EPS read with order book, once EPS is rebuilt", input: "SI and DI share of 6M revenue (deck p.16, p.19)"}
    - {part: "Mobility (rail locomotives, bogies, signalling)", method: "order_book_contractor: P/E and EV/EBITDA read with Mobility order book", input: "Mobility 6M revenue share (deck p.17, p.19); Mobility order book and profit not_in_profile"}
  needs_input: ["pe_on_5y_avg_eps: not_found (18-month FY26, one FY EPS missing in DB freeze); needs like-for-like annualised EPS", "ev_ebitda_ttm: check the TTM window and net debt date against the demerger and 18-month year before use", "order_book_cover: backlog in valuation_inputs (deck p.14), metric not computed by code", "sotp Mobility: segment profit and order book not_in_profile", "share count and balance-sheet date not in the pack (deck, concall)"]
valuation_inputs:
  - {fact: "Order backlog INR 470.3 bn at 30 Sep 2026 (+12.0% YoY); company says it is short-cycle (3 to 6 months, up to a year)", base: consolidated, source: "deck p.14; concall: transcript_Nov_2026.txt p.12"}
  - {fact: "6M PBT INR 11.4 bn vs 12.3 a year ago; 6M EBITDA INR 10.7 bn vs 11.5", base: consolidated, source: "deck p.18"}
  - {fact: "SI 6M revenue INR 58.7 bn (56.2% of 104.5); separate line needed (above 5% of revenue)", base: "consolidated, continuing operations", source: "deck p.16, p.19; (d) 58.7 / 104.5 = 56.2"}
  - {fact: "DI 6M revenue INR 22.4 bn (21.4%); separate line needed (above 5% of revenue)", base: "consolidated, continuing operations", source: "deck p.19 and p.15 (labels swapped); concall: transcript_Nov_2026.txt p.5"}
  - {fact: "MO 6M revenue INR 22.1 bn (21.2%); separate line needed (above 5% of revenue)", base: "consolidated, continuing operations", source: "deck p.17, p.19"}
  - {fact: "Mobility 9K HP locomotive order value increased in Q2; amount not stated in the pack", base: "MO", source: "concall: transcript_Nov_2026.txt p.6"}
  - {fact: "Metro rolling-stock factory: under review, no capex or revenue figure given", base: "MO (proposal)", source: "concall: transcript_Nov_2026.txt p.8"}
  - {fact: "Analyst (not management) cited an INR 1,800 crore allocation from the parent for bogies, gearboxes and motors; the company did not confirm it in the pack", base: "unconfirmed", source: "concall: transcript_Nov_2026.txt p.8 (question by Equirus)"}
  - {fact: "Share count, share price, market cap, net debt and balance-sheet date: not in the pack", base: "n/a", source: "deck (whole) and concall (whole) read; not_in_this_document"}
break_signals:
  - {signal: "Q2 EBITDA margin 11.0% vs 12.8% a year ago; 6M 10.2% vs 12.8%", source: "deck p.14, p.18"}
  - {signal: "Material cost rose to 73% of revenue from 70%; management ties it to commodity prices and FX (copper, silver, aluminium in switchgear)", source: "concall: transcript_Nov_2026.txt p.5, p.15, p.17"}
  - {signal: "DI Q2 EBITDA margin 6.2% vs 7.5%; DI products are largely bought in Germany, hit by EUR and INR weakness; price pass-through lags", source: "concall: transcript_Nov_2026.txt p.5, p.6"}
  - {signal: "Mobility Q2 EBITDA margin 8.1% vs 11.1%; management says read it half-yearly, not quarterly", source: "concall: transcript_Nov_2026.txt p.6, p.15"}
  - {signal: "Q2 revenue +17.0% but backlog +12.0% YoY; backlog growth below revenue growth", source: "deck p.14 (d)"}
  - {signal: "Order intake is lumpy: Mobility Q2 orders INR 21.3 bn vs 6.9 bn; management asks to read it as an index, not a run rate", source: "deck p.17; concall: transcript_Nov_2026.txt p.6"}
  - {signal: "Price increases only partly stuck; management says more may follow", source: "concall: transcript_Nov_2026.txt p.9, p.16"}
web_facts: []
flags: []
```

## B. KPI values for SIEMENS (`cycles/2026Q4/data/kpi/kpi_values.csv`, 48 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 5734 | 4900 (Q2 FY26) | 4714 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 626 | 609 (Q2 FY26) | 431 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 11 | 12 (Q2 FY26) | 9 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 152 | 126 (Q2 FY26) | 1917 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 13 | 4 (Q2 FY26) | 7 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 89 | 69 (Q2 FY26) | 78 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 676 | 662 (Q2 FY26) | 2262 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 504 | 485 (Q2 FY26) | 2143 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 14.14 | 13.62 (Q2 FY26) | 60.18 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 44.31 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 306.6 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 8891.7 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 1470.1 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 74.9999 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| new_orders |  | Q2 FY27 | 62.3 | 45.2 (Q2 FY26; p.14) | not disclosed |  | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | New Orders 3M Sep 2026, +37.8% YoY; Q1 FY27 group new orders not printed (deck p14 and transcript show Q2 and H1 only); searched deck and co |
| revenue |  | Q2 FY27 | 57.3 | 49.0 (Q2 FY26; p.14) | not disclosed |  | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | Revenue 3M Sep 2026, +17.0% YoY; Q1 FY27 group revenue not printed; searched deck and concall |
| ebitda_margin | yes | Q2 FY27 | 11.0% | 12.8% (Q2 FY26; p.14) | 9.2% (Q1 FY27; p.4; screener/Q2FY27/transcript_Nov_2026.txt) |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | EBITDA margin 3M Sep 2026 (12.8% prior year); pq from CFO sentence: margin from 9.2% in Q1 to 11% in Q2 |
| order_backlog |  | 30 Sep 2026 | 470.3 | 419.8 (30-Sep-25; p.14) | not disclosed | not disclosed | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | Order backlog; same figure on 6M table p.18; Q1 FY27 (30 Jun 2026) backlog not printed; searched deck and concall |
| profit_before_tax |  | Q2 FY27 | 6.8 | 6.6 (Q2 FY26; p.14) | not disclosed |  | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | PBT 3M Sep 2026 (6.6 prior year); Q1 FY27 PBT not printed; searched deck and concall |
| operating_cash_flow |  | H1 FY27 | 13.1 | not disclosed |  |  | INR bn | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.5 | 2026-11-25 | extract | ok | Net cash from operating activity, stated on call; H1 FY26 operating cash flow not printed; pq not defined for H1 line; searched deck and con |
| material_cost_pct |  | Q2 FY27 | 73% | 70% (Q2 FY26; p.5) | not disclosed |  | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.5 | 2026-11-25 | extract | ok | Material cost as % of revenue; call says it rose from 70% to 73%; py from CFO sentence material cost increase from 70% to 73% of revenue (sa |
| di_book_to_bill |  | Q2 FY27 | 1.02 | not disclosed | not disclosed | not disclosed | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-25 | extract | ok | DI segment book to bill; same figure on call p.5; DI book-to-bill printed only for Q2 FY27 (deck p15, transcript p5); searched deck and conc |
| di_ebitda_margin |  | Q2 FY27 | 6.2% | 7.5% (Q2 FY26; p.5) |  |  | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.5 | 2026-11-25 | extract | ok | DI EBITDA margin; call gives prior year 7.5%; pq period not labelled on page: 5.6% is the value before now 6.2% in the sentence from 1.3% to |
| si_revenue_share |  | 6M Sep 2026 |  |  |  |  | % | not stated |  | 2026-11-25 | extract | not_found | Segment mix (SI) not identifiable: deck p.19 prints three unlabelled pairs (21.8%/21.2%, 21.4%/21.4%, 55.7%/56.2%) with SI DI MO labels not  |
| mo_book_to_bill |  | Q2 FY27 | 1.65 | not disclosed | not disclosed | not disclosed | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-25 | extract | ok | MO book to bill, 3M Sep 2026 slide (H1 1.52 on call p.6); MO book-to-bill printed only for Q2 FY27 (deck p17); searched deck and concall |
| mo_ebitda_margin |  | H1 FY27 | 9.4% | not disclosed |  |  | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.6 | 2026-11-25 | extract | ok | MO EBITDA margin H1; call gives Q2 8.1% and prior-year Q2 11.1%; H1 FY26 MO EBITDA margin not printed (only the change of 50 bps to 9.4%); p |
| dc_share_of_si_orders |  | H1 FY27 | 8 to 10% | not disclosed |  |  | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.8 | 2026-11-25 | extract | ok | DC share of SI order income, verbal range on call, not a point figure; Only general range 8 to 10 percent of SI order income given (transcri |
| export_share |  | 6M FY27 | 13% | 13.0% (H1 FY26; p.19; screener/Q2FY27/ppt_Nov_2026.txt) |  | not disclosed | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.7 | 2026-11-25 | extract | ok | Export share; call says domestic 87% and exports about 13%; deck p.19 export pair unlabelled; Export 6M Sep 2025 read from deck p19 Geograph |
| locomotive_deliveries |  | FY26 | 40 | not disclosed |  |  | count | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-25 | extract | ok | Locomotives delivered in first year (FY26), per CEO; FY25 locomotive deliveries not printed; FY26 delivery of 40 only; pq not defined for FY |
| order_inflow | yes | Q2 FY27 | 62.3 | 45.2 (Q2 FY26; p.14) | not disclosed |  | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | Order inflow = new orders 3M Sep 2026, +37.8% YoY; Q1 FY27 group new orders not printed; searched deck and concall |
| order_book | yes | Q2 FY27 | 470.3 | 419.8 (30-Sep-25; p.14) | not disclosed | not disclosed | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | Same item as K04 order backlog at 30 Sep 2026; copied; Q1 FY27 (30 Jun 2026) order book not printed; searched deck and concall |
| revenue_growth | yes | Q2 FY27 | 57.3 | 49.0 (Q2 FY26; p.14) | not disclosed |  | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | Revenue 3M Sep 2026, +17.0% YoY; Current value copied as printed is revenue INR bn; py is year-ago revenue; Q1 FY27 revenue not printed |
| capacity_expansion | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-25 | extract | not_disclosed | No capacity figure; deck p.7 and p.21 say capacity expansion and localization are on track (qualitative only); searched deck and concall |
| working_capital_days | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-25 | extract | not_disclosed | searched deck and concall: no working-capital days or balance sheet in pack |
| dc_orders | yes | Q2 FY27 | 8 to 10% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.8 | 2026-11-25 | extract | ok | DC share of SI order income, verbal range; no quarter stated (same statement as K13); Only general range 8 to 10 percent (transcript p8); no |
| order_inflow_book | yes | Q2 FY27 | 62.3 | 45.2 (Q2 FY26; p.14) | not disclosed |  | INR bn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-25 | extract | ok | Total new orders 3M Sep 2026, +37.8% YoY; backlog 470.3 on same page; Q1 FY27 group new orders not printed; searched deck and concall |
| capacity_additions | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-25 | extract | not_disclosed | searched deck and concall: qualitative only; deck p.7 says localization and capacity expansions are on track, no transformer or switchgear n |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_di_ebitda_margin_corridor_asked_about_di | between 5% and 7% | going forward | screener/Q2FY27/transcript_Nov_2026.txt: p.12 | 2026-11-25 | ok | DI margin corridor; CFO said it was revised from 6-8% (as stated on call) |
| guidance_locomotive_deliveries_fy27 | 80 locomotives: 'this year we will deliver 80 as well, bang on target' | FY27 | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-25 | ok | CEO on call |
| guidance_full_year_revenue_or_ebitda_guidance | not given |  |  | 2026-11-25 | not_disclosed | searched deck and concall: no full-year revenue or EBITDA guidance |
| guidance_margin_recovery_to_the_13_14_level | 'how that will play out in the next year or two, I cannot predict' | next year or two | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-25 | ok | No margin recovery guidance; CEO declined to predict |
| guidance_metro_rolling_stock_factory_mobility_cap | 'That decision is still under review.' (metro rolling-stock factory) |  | screener/Q2FY27/transcript_Nov_2026.txt: p.8 | 2026-11-25 | ok | Factory decision under review; Aurangabad bogie and Nashik propulsion expansions continue |
| guidance_capacity_data_centre_si | 'So currently we have adequate capacities to meet this requirement for data centers' |  | screener/Q2FY27/transcript_Nov_2026.txt: p.11 | 2026-11-25 | ok | No DC capacity number; 'We still have room for expansion' |
| guidance_pricing | 'we will continue to do pricing increases as and when we believe it makes sense to do so' |  | screener/Q2FY27/transcript_Nov_2026.txt: p.16 | 2026-11-25 | ok | Pricing actions taken, part sticking with a lag; no number |
| guidance_export_share_target_20_within_2_to_2_5_y | 'this is definitely an area that we are looking at very clearly' |  | screener/Q2FY27/transcript_Nov_2026.txt: p.14 | 2026-11-25 | ok | No export target given; export share about 13% today |
| guidance_kavach_orders | 'We already have one order. It's called a developmental order from the Indian Railways for Kavach.' |  | screener/Q2FY27/transcript_Nov_2026.txt: p.11 | 2026-11-25 | ok | One developmental Kavach order; bidding for more after execution |

**Profile may be stale** (fetch agent, 2026-11-25): Large rail electrification order from RVNL (advanced catenary, 102.5 track km, Rishikesh-Karnaprayag) named as a win; no form line covers contract wins (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['ev_ebitda_ttm', 'order_book_cover']; cross-check: ['pe_ltm']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (equipment maker; book value is not the earning base)']
- reason: Smart Infrastructure and Digital Industries are equipment and automation makers on a short-cycle order book; the 5-year average EPS is not available (18-month FY26 after demerger), so EV/EBITDA read with the order book leads; Mobility is a long-cycle rail project part.; follows: differs from infra/heavy_electrical note section 4: pe_on_5y_avg_eps is not_found for SIEMENS (FY26 is 18 months, one FY EPS missing), so EV/EBITDA leads until it can be rebuilt on a like-for-like basis; needs input: ['pe_on_5y_avg_eps: not_found (18-month FY26, one FY EPS missing in DB freeze); needs like-for-like annualised EPS', 'ev_ebitda_ttm: check the TTM window and net debt date against the demerger and 18-month year before use', 'order_book_cover: backlog in valuation_inputs (deck p.14), metric not computed by code', 'sotp Mobility: segment profit and order book not_in_profile', 'share count and balance-sheet date not in the pack (deck, concall)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 132832.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -5750.2 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 8891.7 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1923.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/SIEMENS/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 127082.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 66.09 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 90.3564 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps |  | x | not_found |  | stock_master.csv eps_fy22_26 |  | fewer than 5 FY EPS in the DB freeze: [35.43, 55.06, 55.05, null, 65.55] |
| ltm_vs_5y_avg_eps |  | x | not_found |  | stock_master.csv eps_fy22_26 |  | fewer than 5 FY EPS in the DB freeze: [35.43, 55.06, 55.05, null, 65.55] |
| pb | 9.5976 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.49 | % | ok | screener | stocks/SIEMENS/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 132,833 cr; rank (trading universe) 78; GICS Industrial Conglomerates; last results 2026-11-06.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 16,138 cr | 1,594 cr | 9.9 | 1,262 cr | 35.43 | 11.5 | 0.02 | 978 cr | 822 cr |
| 2023 | 19,554 cr | 2,145 cr | 11.0 | 1,961 cr | 55.06 | 15.9 | 0.01 | 1,400 cr | 1,198 cr |
| 2024 | 15,146 cr | 1,790 cr | 11.8 | 1,960 cr | 55.05 | 13.8 | 0.02 | 1,670 cr | 1,327 cr |
| 2025 |  |  |  |  |  |  |  |  |  |
| 2026 | 24,846 cr | 2,231 cr | 9.0 | 2,281 cr | 65.55 |  | 0.02 | -535 cr |  |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,470 cr; 1y / 3y TTM NI CAGR  / ; quality comment: valid data
- Net cash Rs 5,750 cr at 31-Mar-26 (total debt 307 - cash 6,057, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 8,892 cr at 30-Sep-26; gross debt FY21 222, FY22 182, FY23 175, FY24 279, FY26 307. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 9.60; P/E 90.4; fwd P/E 1y / 2y 75.4 / 57.0
- Estimates: FY1 revenue growth -17.332; FY1 / FY2 EPS growth 11.664 / 47.593
- Price: close 3,730.00; change 1m / 3m / 6m / 1y 12.9% / -7.4% / 0.5% / 13.1%; distance from 52-week high -10.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 3.58% (-0.33 pp), FII 6.76% (0.29 pp), pledged n/a%
- Street: 26 recommendations, buy ratio 0.461538461538462 (3m ago 0.36)
- Quant percentiles: quality 90.3084, STG , LTG 45.3195, value 12.4633, RS 1y 63.5938, momentum 44.2136; bottom-quintile: stg [cutoff: 1.1653, got: nan], value [cutoff: 0.49325, got: 0.3824], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1071 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.3228 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.5832 | >= 2.5 |
| default probability (SDP) | 0.0207 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):    roe [cutoff: 5.52644, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: 75.3865], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 57.035],  stg_score [cutoff: 1.1653, got: nan], value_score [cutoff: 0.49325, got: 0.3824], .
Liquidity: avg Rs 93.3502 cr/day; % days 100; one-mil % 0.1071; max 0.3228.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SIEMENS/quarterly.csv` <- https://www.screener.in/company/SIEMENS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 3 of 8** Dec 2025: screener 278 vs workbook 268.3; Mar 2026: screener 370 vs workbook 354.9; Jun 2026: screener 2143 vs workbook 343.3

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 4457.0 | -23.0 | 545.0 | 12.0 | 544.0 | 1009.0 | 831.0 | 23.33 |
| Dec 2024 | 3360.0 | -9.0 | 387.0 | 12.0 | 423.0 | 740.0 | 615.0 | 17.25 |
| Mar 2025 | 4029.0 | -3.0 | 445.0 | 11.0 | 341.0 | 718.0 | 582.0 | 16.34 |
| Jun 2025 | 4108.0 | 9.0 | 517.0 | 13.0 | 125.0 | 569.0 | 423.0 | 11.88 |
| Sep 2025 | 4900.0 | 10.0 | 609.0 | 12.0 | 126.0 | 662.0 | 485.0 | 13.62 |
| Dec 2025 | 3831.0 | 14.0 | 422.0 | 11.0 | 19.0 | 364.0 | 278.0 | 7.79 |
| Mar 2026 | 4618.0 | 15.0 | 444.0 | 10.0 | 116.0 | 472.0 | 370.0 | 10.39 |
| Jun 2026 | 4714.0 | 15.0 | 431.0 | 9.0 | 1917.0 | 2262.0 | 2143.0 | 60.18 |
| Sep 2026 | 5734.0 | 17.0 | 626.0 | 11.0 | 152.0 | 676.0 | 504.0 | 14.14 |

## 3. Return since the last rebalance

- infra: -0.4% (2026-09-16 -> 2026-12-03); vs benchmark -7.1 pp; contribution -0.01 pp; sub-sector -3.8 pp; stock-specific -3.2 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -0.6% (2026-09-17 -> 2026-12-03); vs benchmark -6.7 pp; contribution -0.04 pp; sub-sector -7.3 pp; stock-specific 0.6 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SIEMENS/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/SIEMENS/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: 30th September 2026 x1, Q2 FY 2027 x1). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.5** (previous 7.0 at 2026-09-07); NA: mgs, rss; caps: Excluded from composite (NA — source absent): MGS, RSS — qs_weighted averaged over 4 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for SIEMENS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for SIEMENS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): 7** (previous 4)
- Emkay retains BUY with TP Rs4,300 (valued at 60x 1HFY29E EPS) vs CMP ~Rs3,578, indicating ~20% upside contingent on backlog conversion and localization execution
- PL Capital rates Accumulate with TP INR3,821 (50x Sep’28E), hinging on Smart Infrastructure momentum, pricing/localisation and Mobility execution (80 locomotive deliveries targeted)
- Cross-broker corroboration of specific catalysts: localization/capacity additions at Goa GIS and Aurangabad bogie facilities, and data‑centre demand contributing ~8–10% of SI order inflows
- Named execution catalyst: 9K HP locomotive program with targeted 80 deliveries in FY27 underpinning near-term revenue and backlog conversion
- Order-book visibility supports the thesis: order backlog cited at ~Rs470.3bn (Q2FY27) and Mobility book‑to‑bill at 1.65x providing execution runway

**BRS (brokers' risks): 6** (previous 6)
- Broker divergence present: YES Securities re-initiates with REDUCE (TP INR3,400) citing limited valuation comfort and execution/margin risks versus Emkay BUY and PL Accumulate
- Execution risk on the mega 1,200 x 9,000 HP locomotive order; slippage would delay revenue recognition and weigh on margins and cash flows (explicitly flagged by multiple brokers)
- Digital Industries import dependence and FX sensitivity with DI margins guided at 5–7% and pricing pass‑through lag creating risk of margin slippage
- Commodity inflation (copper/silver/aluminium) and higher freight costs pressuring margins; Q2FY27 gross margin contracted ~200bps YoY and material costs ~73% of revenue cited
- Localization/capacity ramp‑up risks (Goa GIS, Aurangabad bogie) and sub‑80% capacity utilization constrain conversion; lumpy, concentrated orders add timing volatility
- Working‑capital and capex build can pressure cash conversion; brokers flag FCF sensitivity to WC normalization and capex timing, making valuation dependent on execution

**NPS (news positives): 8** (previous 8)
- H1FY27 new orders up 26% YoY to Rs 12,560 crore; order backlog up 12% to Rs 47,030 crore — concrete, company-specific growth indicators
- Q2 FY2027 performance: revenue +17% YoY to Rs 5,734 crore; PAT Rs 504 crore; new orders +37.8% to Rs 6,228 crore — evidences strong demand and execution
- Strategic expansion/localization in India (Goa facilities; gas-insulated switchgear and vacuum interrupters) and focus on high-growth verticals (data centers, railways including electrification/signaling/Kavach) — credible growth initiatives
- Smart Infrastructure momentum: orders +30.4% with the division contributing 56% of overall revenue — reinforces breadth of demand
- Management commentary/news signal continued ordering momentum supported by rising private capex and steady government infrastructure spend

**NNS (news negatives): 5** (previous 10)
- Material profitability compression: H1FY27 EBITDA margin contracted to 10.2% from 12.8% YoY; Smart Infrastructure margin fell to 12.1% from 15.5%
- Quarterly pressure quantified: Q2FY27 gross margin down 260 bps; EBITDA margin down 150 bps; H1FY27 EBITDA and net profit declined 6% despite revenue growth
- Identified drivers: elevated commodity prices, rupee depreciation/FX volatility, higher material costs, and ongoing R&D/localization investments
- Forward-looking tone remains cautious: multiple items flag continued near-term margin pressure and macro/supply-chain headwinds
- Valuation/margin concerns in coverage: broker/press summaries cite rich valuation (e.g., P/E ~53x), a 'Reduce' rating/trimmed target, and margin profile vs peers, adding to downside risk context

## 6. Broker reports (S3 `aiBrokerReport_output/SIEMENS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Emkay Global Financial Services Ltd., 2026-11-25** (Q2FY27): Buy; TP 4300 (previous 4300); CMP 3578  [`Main_SIEMENS_Q2FY27_77e23aba84254dd90b4b1e9d.json`]

Thesis: Siemens is positioned to benefit from an ongoing domestic capex upcycle and a healthy order backlog, and Emkay retains a BUY with an unchanged target price of Rs4,300. The target is underpinned by a valuation multiple of 60x 1HFY29E EPS and the company’s wide product portfolio and digitalization solutions across data centers, railways, industrial, and power T&D. Execution of announced capacity additions and localization (GIS factory in Goa, bogie factory in Aurangabad and MV GIS panel additions) is central to converting backlog into revenue and sustaining margin recovery.

Catalysts: Sustained public and private capex driving order inflows; Conversion of a record order backlog into revenue; Price increases and corrective pricing measures taking effect; Localization and capacity additions (Goa GIS, Aurangabad bogie/transformer capacity); Data‑centre/hyperscaler expansion increasing demand for SI products; Large electrification and Kavach-related orders turning into execution momentum

Risks: Commodity-cost inflation pressuring margins (raw-material cost increases); Adverse FX movements that reduce reported margins and profits; Delay or poor execution of large/long-cycle projects (e.g., locomotive contract); Pass-through lag in pricing leading to temporary margin compression; Concentration risk from large single orders that may not be repeatable; Localized manufacturing ramp-up delays that impede capacity availability

**PL Capital (Prabhudas Lilladher), 2026-11-26** (Q2FY27): Accumulate; TP 3821 (previous 3850); CMP 3581  [`Main_SIEMENS_Q2FY27_a97085ea97902f70b7d97138.json`]

Thesis: Siemens India’s near-term thesis rests on Smart Infrastructure remaining the primary growth engine supported by strong demand from data centres, power utilities and commercial buildings, with data centres contributing around 8–10% of SI order inflows. Digital Industries is expected to operate with lower margins than historically as management guides DI margins in the 5–7% range, making margin recovery dependent on pricing and localisation. Mobility growth is driven by execution of the large 9K HP locomotive order with management targeting delivery of 80 locomotives, which underpins near-term revenue and backlog conversion. The firm’s valuation-based upside is tied to execution: the stock is being valued against a target of INR 3,821 and a stated PE multiple (50x Sep'28E) that assumes these segmental drivers and margin recovery materialise.

Catalysts: Pricing actions and localisation to drive margin revival across DI and Electrification segments.; Sustained strong order inflows from data centres and hyperscalers boosting Smart Infrastructure.; Recovery in private capex supporting Digital Industries ordering momentum.; Execution and timely delivery of the 9K HP locomotive order and targeted delivery of 80 locomotives.; Capacity expansion and localisation (Nashik, Aurangabad and Goa works) to improve gross margins and reduce import exposure.; Value unlocking via demerger initiatives for Energy and Low Voltage Motors businesses (management-led strategic actions).

Risks: High import dependence in Digital Industries leaves margins susceptible to adverse FX movements.; Commodity price volatility, particularly in copper, silver and aluminium, can compress margins and delay profit recovery.; Customer acceptance of price increases may lag, causing delayed pass-through and margin slippage.; Near-term mark-to-market (MTM) gains/losses and currency swings could dent quarterly profitability.; Lumpy nature and longer execution cycles of large orders (eg, mobility projects) can cause margin and working-capital volatility.; Significant capex and inventory build for capacity expansion could pressure cash conversion until order visibility converts to revenue.

**YES Securities (India) Ltd., 2026-11-22** (Q2FY27): Reduce; TP 3400 (previous None); CMP 3583  [`Main_SIEMENS_Q2FY27_ab9db710f39ff9d11223342e.json`]

Thesis: YES Securities re-initiates coverage with a REDUCE rating and a target price of INR3,400, arguing that Siemens is exposed to both government and private sector capex cycles but currently lacks valuation comfort. The firm highlights Siemens' structural exposure to electrification, railways and energy-efficiency themes and notes a PAT CAGR expectation of 29% over FY27E-29E, but assigns a conservative multiple (they state a 48x multiple on Sep'28E EPS in the write-up) which underpins the reduced rating. The call is therefore a cautious view: growth is present in the order book and segments, but the stock is judged richly valued versus near-term margin and execution risks. The recommendation is contingent on execution and margin recovery; if those do not materialise, the valuation basis will need downward revision.

Catalysts: Smooth execution of the 1,200 x 9,000 HP locomotive order and related deliveries; Localization and manufacturing ramp-ups (Goa expansion and Chhatrapati Sambhajinagar facility); Sustained government capex in T&D, renewables and rail projects; Conversion of a large order book into revenue (order book growth and inflows); Recovery in Digital Industries margins through software-hardware integration

Risks: Margin pressure from commodity inflation; Currency (INR) depreciation impacting costs; Higher freight costs compressing gross margins; Execution risk on large mobility (locomotive) contracts; Supply-chain disruptions and dependency on imported components; Project-mix shift toward lower-margin work in the near term; Concentrated order inflows (lumpy bookings) creating timing risk; Selective private-sector investments limiting broad-based demand recovery

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Neutral TP 3600; PL Capital (Prabhudas Lilladher): Hold TP 3831

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-27 [Order Book & Revenue Growth; +0.9/-0.0]: Siemens Ltd reported healthy financial performance in H1FY27, with new orders increasing 26% year-on-year to Rs.12,560 crore, pushing the backlog up 12% to Rs.47,030 crore. Consolidated revenue from continuing operations grew 16% year-on-year to Rs.10,450 crore, driven by strong performance in smart infrastructure, mobility, and digital industries. The smart infrastructure business was a major con
- 2026-11-27 [Profitability & Margin Contraction; +0.0/-0.9]: Despite robust order and revenue growth, Siemens' overall Ebitda margin contracted to 10.2% in H1FY27 from 12.8% a year ago. The smart infrastructure segment also saw its Ebitda margin decline to 12.1% from 15.5%. This profitability pressure is primarily attributed to elevated commodity prices, inflation, foreign exchange movements (rupee depreciation), higher material costs, and ongoing investmen
- 2026-11-27 [Strategic Investments & Future Market Opportunities; +0.8/-0.0]: Siemens is undertaking strategic initiatives to bolster future growth, including expanding capacity and localizing manufacturing at its Goa facilities and for specific products like gas-insulated switchgear and vacuum interrupters. The company is actively pursuing opportunities in high-growth sectors such as data centers (building/chiller plant management, power distribution) and railways (electri
- 2026-11-27 [Analyst Ratings & Valuation Assessment; +0.1/-0.4]: Analyst sentiment regarding Siemens Ltd is mixed. Nomura Research maintained a 'Neutral' rating with a target price of Rs.3,944, noting the stock's valuation (P/E multiple of 53) is largely consistent with its five-year average. Conversely, Yes Securities issued a 'Reduce' rating and a lower target price of Rs.3,400, arguing the stock is 'richly valued' and highlighting concerns about Siemens' mar
- 2026-11-27 [Order Book Growth and Profitability Challenges; +0.3/-0.5]: Siemens Ltd. is experiencing an expansion in its order book, indicating strong demand and potential for future revenue. However, this growth is tempered by significant concerns regarding potential pressure on profit margins and challenges related to its current market valuation, suggesting that converting the order book into profitable revenue might face headwinds.
- 2026-11-26 [Development of New Smart, Sustainable Factory in Sibiu; +0.9/-0.0]: Siemens is investing approximately 14 million euros in a new 15,000 m² smart factory in WDP Park Sibiu, Romania, under a 15-year lease agreement. This facility will be a data-driven production environment, utilizing Siemens Digital Twin technology for virtual design, simulation, and optimization of layouts and workflows before construction, aiming for enhanced efficiency and faster operational rea
- 2026-11-20 [Near-Term Margin Pressure; +0.0/-0.9]: Siemens Ltd is expected to face continued pressure on its profit margins in the near future, indicating potential challenges to profitability.
- 2026-11-11 [Siemens Expands Manufacturing with New Romanian Factory; +0.9/-0.05]: Siemens has commenced construction of a new 15,000 sq m factory in Sibiu, Romania, in collaboration with logistics developer WDP. This 14 million euro investment is part of Siemens' strategy to strengthen its global manufacturing network, focusing on sustainability, digitalization, and flexibility. The facility, leased for 15 years, will enable data-driven production using Siemens' own technologie
- 2026-11-06 [Q2 FY2027 Financial Results; +0.8/-0.0]: Siemens Ltd. reported its financial results for the September quarter (Q2 FY2027). The company's consolidated revenue from operations reached 57.34 billion rupees, representing a 17.0% increase. The consolidated net profit (or Profit After Tax - PAT) for the quarter stood at 5.04 billion rupees (INR 504 crore).
- 2026-10-05 [Siemens Energy's Potential Deal with Ukraine's Naftogaz; +0.6/-0.0]: Ukraine's state oil and gas company Naftogaz is considering purchasing five gas-turbine compressor units from Siemens Energy. This potential deal is part of a broader cooperation agreement signed during a visit by German Chancellor Friedrich Merz, focusing on energy security, infrastructure protection, modernization of underground gas storage facilities, and power generation. The discussions also 

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

Siemens grew orders and revenue at mid-teens in Q1 FY27 while margin and multiple moved the
other way, and with no Q1 concall scored there is no management framing of that gap on record.
Revenue rose 14.8% to Rs 4,714 cr, new orders 16.5% to Rs 6,328 cr and backlog 9.6% to
Rs 46,670 cr, but EBITDA margin fell 430 bps to 8.4% and adjusted EBITDA fell 24.2% YoY;
reported net profit of Rs 2,143 cr is almost entirely a one-time Rs 2,099 cr gain on the LVM
sale. Forward support is thin - the Mobility catalyst is a "progressive ramp-up of locomotive
deliveries" with no dates, and Digital Industries recovery depends on better localisation and
easing input costs. Company developments are the best part of the file: the Supreme Court
dismissed the Tax Department's SLP on 20 August, closing that liability, and the quarter
carried a named win for propulsion and TCMS on 12 Pune Metro trainsets via Titagarh (15 June).
The tape is clean - no enforcement, fraud or default in the 90-day window - which is the
contradiction, since the damage sits entirely in the P&L and not the headlines. Both covering
brokers are below the market: PL Hold at Rs 3,831 and Motilal Oswal Neutral at Rs 3,600 against
CMP Rs 4,011, MOFS cutting FY27/FY28 estimates 8%/2% for commodity and currency while still
valuing at 45x Sep'28E, and flagging related-party dealings with the parent at below-market
valuations as a governance overhang; PL adds working-capital and cash-flow volatility. The
stock trades at 97x trailing against a 30x median and 77x forward after falling 39% over twelve
months and 39% YTD. Avoid until EBITDA margin recovers toward the 10.4% three-year median in a
quarter carrying no one-off gains.

**2026-09-16 (SCNM_0027, Manu)**

Kirloskar Oil Engines has bought a genuine structural growth option with its 192 MW hyperscale data centre order, and the market paid for it in a quarter where earnings went backwards. Standalone revenue rose 16% YoY to Rs 1,461 cr and consolidated 13% to about Rs 2,000 cr - power generation up 18%, industrial 19%, distribution and aftermarket 20% - but standalone EBITDA margin fell to 11.2% from 13.5% and consolidated PAT dropped 17% to Rs 111 cr, with B2B PBIT -18%, B2C -7% and Financial Services PBT -31%. The forward book carries the case: the HyperNext order brings 5-6 years of O&M income, alongside a landmark oil and gas order for gas gensets up to 500 kVA, marine up 125%, railways up 62% and share gains in sub-750 kVA, all funded off borrowings of Rs 77 cr, net cash of Rs 485 cr and an upgrade to AA; capex of Rs 700 cr in FY25 and Rs 1,400 cr in FY26 backs the capacity, and a co-operation agreement with DEUTZ on a 1.6-litre engine platform followed on 2 September. Against that, exports fell 11% on Middle East logistics bottlenecks management expects to clear only in 3-6 months, with price pass-through lagging cost inflation. The sole broker report in the quarter holds a buy with a Rs 2,800 target against a Rs 2,162 price, valuing the core at 35x two-year forward EPS, while flagging HyperNext execution risk and cutting FY27/FY28/FY29 estimates 7%/4%/2%; Axis Capital downgraded to add from buy on 30 June purely on valuation - forward PE near 62 against an industry 34 - and the shares fell 3.6%. Shares hit the 20% upper circuit on the June win, yet the stock is down 34% over twelve months, 13.9% YTD and flat over three months, and still trades at 57.8x against a 30.2 median and 45.4x forward. Hold - the data centre entry is real but unrecognised while the multiple already assumes it; move to add when standalone EBITDA margin recovers toward 13.5% and HyperNext revenue actually lands.

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 62.3 INR bn (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 470.3 INR bn (Q2 FY27, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: 57.3 INR bn (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 11.0% % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B:  as printed (Q2 FY27, not_disclosed)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:  as printed (Q2 FY27, not_disclosed)
- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B: 8 to 10% % (Q2 FY27, ok)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 62.3 INR bn (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 11.0% % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B:  as printed (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

