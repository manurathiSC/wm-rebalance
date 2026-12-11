# GVT&D: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**GE Vernova T&D India Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/GVT&D/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 6.00%; sub-sector **electrical_infra** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/GVT&D.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: GVT&D
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/GVT&D.txt", kind: input_pack, period: "Q2 FY27 / H1 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/GVT&D/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (deck pages also show Q1 FY27 and FY26 comparatives)", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/GVT&D/concall/Q2FY27/OverallSummary_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/GVT&D/concall/Q2FY27/Pos_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.json", kind: concall_summary_pos, period: "Q2 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/GVT&D/concall/Q2FY27/Neg_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.json", kind: concall_summary_neg, period: "Q2 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/GVT&D/concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.json", kind: concall_summary_plan, period: "Q2 FY27 (outlook)", doc_date: 2026-11-05}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Core is grid equipment supply (power and generator transformers, GIS/AIS switchgear, shunt reactors, breakers), which fits the equipment label. Large transmission packages and HVDC/STATCOM projects are long, milestone-based and tender-driven (TBCB), with lead-time and award-timing risk that the label does not capture. Revenue split by product is not in the documents."
template_fit_source: "deck p.5, p.6, p.8; concall Neg (TBCB timelines, long-lead components)"
segments:
  - {name: "Power and generator transformers", what_it_does: "400 kV and 765 kV transformers, 400 kV generator transformers for pumped-storage projects", share: "not_in_document", base: "n/a", source: "deck p.5, p.6"}
  - {name: "Switchgear: GIS and AIS", what_it_does: "400 kV and 220 kV GIS bays, 420 kV and 800 kV GIS packages, 66 kV GIS bays", share: "not_in_document", base: "n/a", source: "deck p.5, p.6"}
  - {name: "Reactors (shunt) and circuit breakers", what_it_does: "765 kV shunt reactors (80 and 110 MVAr), 400 kV reactors, 765 kV circuit breakers", share: "not_in_document", base: "n/a", source: "deck p.5, p.6"}
  - {name: "Grid automation, services and software", what_it_does: "Grid automation packages for utilities, EPCs, transmission and data-centre projects; predictive maintenance and asset-performance software (growing)", share: "not_in_document", base: "n/a", source: "deck p.6; concall: Plan_GVT&D_Q2FY27 (services and software franchise)"}
  - {name: "HVDC and STATCOM (pipeline, no meaningful revenue before FY28)", what_it_does: "HVDC projects (Barmer, Navadiya, HVDC L1 positioning) and STATCOM orders; valve localisation in progress", share: "not_in_document", base: "n/a", source: "concall: Pos_GVT&D_Q2FY27 (HVDC pipeline); Plan_GVT&D_Q2FY27 (revenue from FY28; Barmer 2-4 years)"}
  - {name: "Exports (cross-segment)", what_it_does: "AIS/GIS equipment to North America, Europe, Middle East, Africa; export share of revenue", share: "Q2 FY27: 32% of revenue (d: 6,438 / 20,270 = 31.8%); 21% of order intake", base: "consolidated revenue (basis per deck; Domestic/Exports split mapped by sums)", source: "deck p.8 (Q2 revenue split 13,832 domestic / 6,438 exports; Q2 intake 19,272 / 5,109)"}
  - {name: "Trench Group (acquisition, synergies)", what_it_does: "Acquisition viewed as a source of bushings and coils and HVDC/STATCOM supply security; ownership, price and perimeter not stated in pack", share: "not_in_document", base: "n/a", source: "concall: Pos_GVT&D_Q2FY27 (Strategic benefits from Trench-related synergies); Plan_GVT&D_Q2FY27 (Trench Group synergies)"}
company_leads_with:
  - {fact: "Q2 FY27 order intake Rs 24,381 mn, +52% YoY (Q2 FY26 Rs 16,060 mn); H1 intake Rs 35,751 mn, +11% YoY", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.6, p.8; concall: Pos_GVT&D_Q2FY27 (Strong order intake)"}
  - {fact: "Q2 FY27 revenue Rs 20,270 mn, +32% YoY; H1 FY27 Rs 38,631 mn, +35% YoY", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.7"}
  - {fact: "Order backlog Rs 214,432 mn at Sep-26 (flat on Mar-26 Rs 214.6 bn); 78% private, 20% central utilities and PSU, 2% state utilities", period: "Sep-26", base: "not stated in deck", source: "deck p.4, p.8"}
  - {fact: "Q2 FY27 EBITDA Rs 5,497 mn, 27.1% margin; H1 26.2%; full-year mid-20s margin guidance reiterated", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.7; concall: Plan_GVT&D_Q2FY27 (margin guidance reaffirmed)"}
  - {fact: "Q2 FY27 PAT Rs 4,314 mn (d: +44% vs Rs 2,995 mn), 21.3% margin; H1 PAT Rs 7,944 mn", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.7 (rounding: H1 PAT shown 7,944; line items give 7,943)"}
  - {fact: "Related-party export approvals of Rs 31,000 mn (Rs 9,000 mn Grid Solutions Middle East FZE and Rs 22,000 mn Grid Solutions SAS) have lapsed; orders on hold at customer end", period: "as at deck date (Oct-26)", base: "related-party sales", source: "deck p.9; concall: Neg_GVT&D_Q2FY27 (Delayed or Lost Large Export and Related-Party Orders)"}
  - {fact: "H1 FY27 cash generation Rs 10.1 bn before Rs 2,560 mn dividend; cash and equivalents Rs 32.5 bn incl. cash-pool lending to LM Wind Power Blades (India) Pvt Ltd", period: "H1 FY27 and Sep-26", base: "not stated in deck", source: "deck p.4 (footnotes * and **)"}
kpis:
  - {id: order_intake_quarter, name_in_document: "Order Intake", unit: "Rs mn", disclosed: yes, where: "deck p.6, p.8", kind: own, latest: {value: 24381, period: "Q2 FY27", base: "not stated in deck", source: "deck p.8"}}
  - {id: order_intake_h1, name_in_document: "Order Intake", unit: "Rs mn", disclosed: yes, where: "deck p.6, p.8", kind: own, latest: {value: 35751, period: "H1 FY27", base: "not stated in deck", source: "deck p.8"}}
  - {id: revenue_quarter, name_in_document: "Revenue", unit: "Rs mn", disclosed: yes, where: "deck p.7, p.8", kind: own, latest: {value: 20270, period: "Q2 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: revenue_h1, name_in_document: "Revenue", unit: "Rs mn", disclosed: yes, where: "deck p.7, p.8", kind: own, latest: {value: 38631, period: "H1 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: order_backlog, name_in_document: "Order Backlog", unit: "Rs mn", disclosed: yes, where: "deck p.4, p.8", kind: own, latest: {value: 214432, period: "Sep-26", base: "not stated in deck", source: "deck p.8"}}
  - {id: ebitda_margin_quarter, name_in_document: "EBITDA %", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 27.1, period: "Q2 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: ebitda_margin_h1, name_in_document: "EBITDA %", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 26.2, period: "H1 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: gross_margin_quarter, name_in_document: "Gross Profit %", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 44.5, period: "Q2 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: pat_quarter, name_in_document: "Profit after Tax", unit: "Rs mn", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 4314, period: "Q2 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: pat_margin_quarter, name_in_document: "Profit after Tax %", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 21.3, period: "Q2 FY27", base: "not stated in deck", source: "deck p.7"}}
  - {id: export_share_revenue, name_in_document: "Exports (revenue split)", unit: "%", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 32, period: "Q2 FY27", base: "not stated in deck", source: "deck p.8 (6,438 of 20,270 (d) = 31.8%)"}}
  - {id: export_share_intake, name_in_document: "Exports (order split)", unit: "%", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 21, period: "Q2 FY27", base: "not stated in deck", source: "deck p.8 (5,109 of 24,381 (d) = 21.0%)"}}
  - {id: cash_generation_h1, name_in_document: "Cash generation (before dividend)", unit: "Rs bn", disclosed: yes, where: "deck p.4", kind: own, latest: {value: 10.1, period: "H1 FY27", base: "not stated in deck", source: "deck p.4"}}
  - {id: cash_and_equivalents, name_in_document: "Available cash equivalents (incl. cash-pool lending)", unit: "Rs bn", disclosed: yes, where: "deck p.4; concall Overall, Pos", kind: own, latest: {value: 32.5, period: "Sep-26", base: "not stated in deck", source: "deck p.4 (includes lending to LM Wind Power Blades under cash pool)"}}
  - {id: finance_cost_quarter, name_in_document: "Finance Cost", unit: "Rs mn", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 78, period: "Q2 FY27", base: "not stated in deck", source: "deck p.7"}}
guidance:
  - {item: "Full-year EBITDA margin", status: given, value: "mid-20s, reiterated; H1 at 26.2%", source: "concall: Plan_GVT&D_Q2FY27; OverallSummary_GVT&D_Q2FY27"}
  - {item: "Base annual order target", status: given, value: "Rs 70-80 bn per year; unchanged", source: "concall: Plan_GVT&D_Q2FY27 (annual base order target)"}
  - {item: "Revenue growth, medium term", status: given, value: "more than 30% average revenue growth over next three years (backed by Rs 214 bn backlog plus HVDC L1 positioning)", source: "concall: Plan_GVT&D_Q2FY27 (revenue growth)"}
  - {item: "HVDC revenue timing", status: given, value: "no meaningful HVDC revenue in FY27 or FY28; significant contribution from FY28 onward", source: "concall: Plan_GVT&D_Q2FY27 (HVDC); OverallSummary_GVT&D_Q2FY27"}
  - {item: "Barmer HVDC execution", status: given, value: "over next 2-4 financial years; no significant impact in current FY; company declared lowest bidder", source: "concall: Plan_GVT&D_Q2FY27 (Barmer)"}
  - {item: "US related-party export order", status: given, value: "approval about USD 151 mn valid to 15 May 2027; order expected in H2 FY27", source: "deck p.9 (approval); concall: Plan_GVT&D_Q2FY27 (order expected H2)"}
  - {item: "GE Vernova USD 900 mn program orders", status: given, value: "related-party approval of Rs 1,300 crore secured; finalisation in process", source: "concall: Plan_GVT&D_Q2FY27 (GE program)"}
  - {item: "STATCOM orders", status: given, value: "sizeable portion expected to start in Q4 FY27", source: "concall: Plan_GVT&D_Q2FY27 (STATCOM)"}
  - {item: "Capacity expansion capex", status: given, value: "about Rs 10 bn (concall Pos and Plan) or about Rs 1,100 cr (concall Overall and Plan); about 20% incurred; see flags", source: "concall: Pos_GVT&D_Q2FY27; OverallSummary_GVT&D_Q2FY27; Plan_GVT&D_Q2FY27"}
  - {item: "Long-range guidance", status: none_stated_by_company, value: null, source: "concall: Plan_GVT&D_Q2FY27 (does not provide long-range guidance)"}
  - {item: "Pricing and margin pass-through", status: none_stated_by_company, value: null, source: "concall: Neg_GVT&D_Q2FY27 (pricing under slight pressure; no number)"}
  - {item: "Use of excess cash / shareholder returns", status: none_stated_by_company, value: null, source: "concall: Plan_GVT&D_Q2FY27 (evaluating uses of excess cash; no decision stated)"}
  - {item: "Data-centre demand", status: given, value: "no current AI/DC demand pressure; stronger traction expected from Q4 or next year", source: "concall: Plan_GVT&D_Q2FY27 (data center)"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Grid equipment maker on a long order book, so P/E on the 5-year average EPS read with order cover; EV/EBITDA and the LTM vs average EPS gap show how far earnings sit above the cycle."
  follows: "infra/heavy_electrical note section 4"
  needs_input: ["order_book_cover: backlog in valuation_inputs (deck p.8), metric not computed by code", "cash-pool lending to LM Wind Power Blades (India) amount not in pack; affects net cash (deck p.4)", "Trench acquisition perimeter and consideration not in pack", "related-party export approvals on hold (deck p.9): confirm order backlog is free of them"]
valuation_inputs:
  - {fact: "Order backlog Rs 214,432 mn at Sep-26; (d) 214,432 / (2 x H1 FY27 revenue 38,631 = 77,262) = 2.8 years of annualised H1 revenue", balance_sheet_date: "Sep-26", base: "not stated in deck", source: "deck p.8; (d) on deck p.7 figures"}
  - {fact: "Cash and equivalents about Rs 32.5 bn at Sep-26, including cash-pool lending to LM Wind Power Blades (India) Pvt Ltd (amount lent NOT IN PACK)", balance_sheet_date: "Sep-26", base: "not stated in deck", source: "deck p.4 (footnote **); concall: OverallSummary_GVT&D_Q2FY27 (net zero debt)"}
  - {fact: "Q2 FY27 other income Rs 503 mn = (d) 8.7% of Q2 PBT Rs 5,800 mn; H1 other income Rs 922 mn", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.7"}
  - {fact: "Q2 FY27 PBT Rs 5,800 mn (28.6% of revenue); tax rate 7.3%; H1 PBT Rs 10,671 mn", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.7"}
  - {fact: "Related-party export approvals: Grid Solutions Middle East FZE Rs 9,000 mn (on hold); Grid Solutions SAS Rs 22,000 mn (on hold); GE Grid Solutions LLC USD 151 mn (active, order under negotiation, valid 16 May 2026 to 15 May 2027)", source: "deck p.9"}
  - {fact: "Transmission pipeline about Rs 1 lakh crore (TBCB); TBCB timelines 24-30 months; equipment award 3-5 months after developer win", source: "concall: Neg_GVT&D_Q2FY27 (Longer Project Cycles)"}
  - {fact: "Trench acquisition: consideration, ownership and perimeter NOT IN PACK", source: "gap: coordinator to fetch"}
  - {fact: "Share count and market cap: NOT IN PACK", source: "gap: deck has no share count; coordinator to fetch"}
  - {fact: "Dividend paid in H1 FY27: Rs 2,560 mn", period: "H1 FY27", base: "not stated in deck", source: "deck p.4 (footnote *)"}
break_signals:
  - {signal: "H1 FY27 revenue Rs 38,631 mn above H1 intake Rs 35,751 mn: (d) book-to-bill 0.93x; backlog Rs 214.6 bn (Mar-26) to Rs 214.4 bn (Sep-26)", source: "deck p.4, p.7, p.8"}
  - {signal: "Q1 FY27 intake Rs 11,370 mn vs revenue Rs 18,361 mn: (d) 0.62x; Q2 (d) 24,381 / 20,270 = 1.20x", source: "deck p.6, p.7"}
  - {signal: "Rs 31,000 mn related-party export approvals lapsed or on hold at customer end", source: "deck p.9; concall: Neg_GVT&D_Q2FY27"}
  - {signal: "765 kV bushing lead times 15-18 months; transformer delivery stretched by raw-material delays and factory loading", source: "concall: Neg_GVT&D_Q2FY27 (Execution Delays)"}
  - {signal: "TBCB project timelines stretched from 18-21 months to 24-30 months", source: "concall: Neg_GVT&D_Q2FY27 (Longer Project Cycles)"}
  - {signal: "Pricing under slight pressure; does not fully offset inflation; copper up sharply", source: "concall: Neg_GVT&D_Q2FY27 (Pressure on Pricing and Margin Protection)"}
  - {signal: "No significant HVDC execution in current year; related-party HVDC project not booked after customer approval withdrawn", source: "concall: Neg_GVT&D_Q2FY27 (Near-Term HVDC Execution Slippage)"}
  - {signal: "Cash balance includes cash-pool lending to a related party (LM Wind Power Blades)", source: "deck p.4 (footnote **)"}
web_facts: []
flags:
  - {type: capex_figure_differs, detail: "Capacity expansion capex: about Rs 10 bn (concall Pos and Plan) vs about Rs 1,100 cr = Rs 11 bn (concall OverallSummary and Plan); no deck figure"}
```

## B. KPI values for GVT&D (`cycles/2026Q4/data/kpi/kpi_values.csv`, 53 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2027 | 1538 (Q2 FY26) | 1836 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 550 | 396 (Q2 FY26) | 461 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 27 | 26 (Q2 FY26) | 25 (Q1 FY27) |  | % | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 50 | 19 (Q2 FY26) | 42 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 8 | 2 (Q2 FY26) | 3 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 12 | 12 (Q2 FY26) | 12 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 580 | 401 (Q2 FY26) | 487 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 431 | 299 (Q2 FY26) | 363 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 16.85 | 11.7 (Q2 FY26) | 14.18 (Q1 FY27) |  | Rs | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 58.607 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 24 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 2463.4 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 1436.95 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 51 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_intake_quarter |  | Q2 FY27 | 24,381 | 16,060 (Q2 FY26; p.6) | 11,370 (Q1 FY27; p.6) |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | Q1 FY27 11,370; Order intake chart labels; page 4 shows Q2'26 16.1 bn |
| order_intake_h1 |  | H1 FY27 | 35,751 | 32,259 (H1 FY26; p.6) |  |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | H1 FY26 32,259 (p.6); H1 line: pq left empty (previous half not printed) |
| revenue_quarter |  | Q2 FY27 | 20,270 | 15,385 (Q2 FY26; p.7) | 18,361 (Q1 FY27; p.7) |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | Q2 FY26 15,385; Financial performance table |
| revenue_h1 |  | H1 FY27 | 38,631 | 28,686 (H1 FY26; p.7) |  |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | H1 FY26 28,686; H1 line: pq left empty (previous half not printed) |
| order_backlog |  | Sep-26 | 214,432 | not disclosed | 209.3 (Jun'26; p.4) | 214.6 (31-Mar-2026; p.4) | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | SHARED; also 214.4 bn on p.4; pq printed in Rs bn on page 4 (not converted); year-ago backlog not printed; Mar-26 printed in Rs bn; form uni |
| ebitda_margin_quarter |  | Q2 FY27 | 27.1 | 25.8 (Q2 FY26; p.7) | 25.1 (Q1 FY27; p.7) |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | Q2 FY26 25.8; EBITDA row of financial performance table (% column) |
| ebitda_margin_h1 |  | H1 FY27 | 26.2 | 27.3 (H1 FY26; p.7) |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | H1 line: pq left empty (previous half not printed) |
| gross_margin_quarter |  | Q2 FY27 | 44.5 | 43.6 (Q2 FY26; p.7) | 41.3 (Q1 FY27; p.7) |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | gross profit share of revenue; Gross Profit row (% column) |
| pat_quarter |  | Q2 FY27 | 4,314 | 2,995 (Q2 FY26; p.7) | 3,630 (Q1 FY27; p.7) |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | Q2 FY26 2,995; Profit after Tax row |
| pat_margin_quarter |  | Q2 FY27 | 21.3% | 19.5% (Q2 FY26; p.7) | 19.8% (Q1 FY27; p.7) |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | Profit after Tax row (% column) |
| export_share_revenue |  | Q2 FY27 | 32% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | Q2 revenue split: domestic 68%; Quarterly export share for Q2 FY26 and Q1 FY27 not printed (H1 only) |
| export_share_intake |  | Q2 FY27 | 21% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | Q2 order split: domestic 79%; Quarterly export share of intake for Q2 FY26 and Q1 FY27 not printed |
| cash_generation_h1 |  | H1 FY27 | 10.1 | not disclosed |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-10-30 | extract | ok | before dividend payment of 2,560 mn; H1 line: H1 FY26 cash generation not printed; pq left empty |
| cash_and_equivalents |  | Sep-26 | 32.5 | not disclosed | not disclosed | not disclosed | Rs bn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-10-30 | extract | ok | includes cash-pool lending to LM Wind Power Blades; Sep-25 and Jun-26 cash not printed; searched deck and concall |
| finance_cost_quarter |  | Q2 FY27 | 78 | 22 (Q2 FY26; p.7) | 34 (Q1 FY27; p.7) |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | Q1 FY27 34; Less: Finance Cost row |
| order_inflow | yes | Q2 FY27 | 24,381 | 16,060 (Q2 FY26; p.6) | 11,370 (Q1 FY27; p.6) |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | SHARED; YoY +52% per concall overview file; Same printed line as order_intake_quarter |
| order_book | yes | Q2 FY27 | 214,432 | not disclosed | 209.3 (Jun'26; p.4) | 214.6 (31-Mar-2026; p.4) | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | SHARED; copied from K05 (same item); pq printed in Rs bn on page 4 (not converted); year-ago backlog not printed; Mar-26 printed in Rs bn; f |
| revenue_growth | yes | Q2 FY27 | +32% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-10-30 | extract | ok | SHARED; Q2 revenue growth printed on p.4; Year-ago and Q1 FY27 YoY growth not printed |
| ebitda_margin | yes | Q2 FY27 | 27.1 | 25.8 (Q2 FY26; p.7) | 25.1 (Q1 FY27; p.7) |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-30 | extract | ok | SHARED; same as K06; Same printed line as ebitda_margin_quarter |
| capacity_expansion | yes | Q2 FY27 | 10 | not disclosed | not disclosed |  | Rs bn | not stated | concall/Q2FY27/Pos_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.jso | 2026-11-05 | extract | ok | roughly INR10 billion programme, about 20% incurred; over 90% to existing plants; Rs 10 bn expansion programme has no prior-period figure in |
| working_capital_days | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-30 | extract | not_disclosed | searched deck and concall |
| dc_orders | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-30 | extract | not_disclosed | searched deck and concall; no data centre order value printed |
| order_inflow_book | yes | Q2 FY27 | 24,381 | 16,060 (Q2 FY26; p.6) | 11,370 (Q1 FY27; p.6) |  | Rs mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-30 | extract | ok | Q2 total order intake; backlog 214,432 at Sep-26 on same page; Same printed line as order_intake_quarter |
| capacity_additions | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-30 | extract | not_disclosed | searched deck and concall; no capacity units printed; programme size is on S05 |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_full_year_ebitda_margin | full-year EBITDA margin guidance in the mid-20s | full-year | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok | reaffirmed; H1 margin 26.2% |
| guidance_base_annual_order_target | kept its annual base order target at INR70 billion to INR80 billion | annual | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok |  |
| guidance_revenue_growth_medium_term | expects to sustain more than 30% average revenue growth over the next three years | next three years | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok |  |
| guidance_hvdc_revenue_timing | meaningful HVDC revenue contribution is not expected in the current financial year or the next one, with significant contribution expected only from FY28 onward | from FY28 | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok |  |
| guidance_barmer_hvdc_execution | the Barmer Power Grid HVDC order to be executed over the next 2 to 4 financial years | next 2 to 4 financial years | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok | no significant execution impact in the current year |
| guidance_us_related_party_export_order | management expects to conclude the order in H2 of the fiscal year | H2 of the fiscal year | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok | approval about $151 million valid to 15 May 2027 (deck p.9) |
| guidance_ge_vernova_usd_900_mn_program_orders | Orders linked to GE Vernova’s broader $900 million program are expected to flow to the company |  | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok | related-party approval INR 1,300 crores secured; finalisation in process |
| guidance_statcom_orders | a sizable portion of STATCOM orders in India to begin in Q4 | Q4 | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok |  |
| guidance_capacity_expansion_capex | approximately INR10 billion capacity expansion program is progressing, with around 20% already incurred |  | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok | Plan file also cites about INR1,100 crores capex announced |
| guidance_long_range_guidance | not given |  |  | 2026-11-05 | not_disclosed | company does not provide long-range guidance (Plan file) |
| guidance_pricing_and_margin_pass_through | not given |  |  | 2026-11-05 | not_disclosed | pricing under slight pressure, no number (Neg file) |
| guidance_use_of_excess_cash_shareholder_returns | not given |  |  | 2026-11-05 | not_disclosed | evaluating uses of excess cash; no decision stated (Plan file) |
| guidance_data_centre_demand | expects stronger traction from Q4 or next year as projects move from planning to execution | Q4 or next year | concall/Q2FY27/Plan_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.js | 2026-11-05 | ok |  |

**Profile may be stale** (fetch agent, 2026-11-05): Trench acquisition: bushings, coils and controls synergies for HVDC and STATCOM; not in profile lines (source concall/Q2FY27/Pos_GVT&D_Q2FY27_6aecc67cbf0d3c9c424541d4.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (equipment maker; book value is not the earning base)']
- reason: Grid equipment maker on a long order book, so P/E on the 5-year average EPS read with order cover; EV/EBITDA and the LTM vs average EPS gap show how far earnings sit above the cycle.; follows: infra/heavy_electrical note section 4; needs input: ['order_book_cover: backlog in valuation_inputs (deck p.8), metric not computed by code', 'cash-pool lending to LM Wind Power Blades (India) amount not in pack; affects net cash (deck p.4)', 'Trench acquisition perimeter and consideration not in pack', 'related-party export approvals on hold (deck p.9): confirm order backlog is free of them']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 113454.2 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -1526.4 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 2463.4 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1911.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/GVT&D/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 111927.8 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 58.57 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 78.9549 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 288.74 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 15.3458 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 3.819 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 15.3458 (DB freeze 2026-12-04) |
| pb | 42.1717 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.23 | % | ok | screener | stocks/GVT&D/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 113,454 cr; rank (trading universe) 106; GICS Heavy Electrical Equipment; last results 2026-10-30.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 3,066 cr | -60 cr | -1.9 | -50 cr | -4.38 | -4.5 | 0.21 | 8 cr | -17 cr |
| 2023 | 2,773 cr | 89 cr | 3.2 | -1 cr | 0.23 | -0.1 | 0.25 | -37 cr | -54 cr |
| 2024 | 3,168 cr | 287 cr | 9.1 | 181 cr | 7.03 | 15.6 | 0.03 | 518 cr | 489 cr |
| 2025 | 4,292 cr | 780 cr | 18.2 | 608 cr | 23.76 | 40.3 | 0.02 | 904 cr | 816 cr |
| 2026 | 6,206 cr | 1,662 cr | 26.8 | 1,233 cr | 50.08 | 55.3 | 0.01 | 1,710 cr | 1,521 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,437 cr; 1y / 3y TTM NI CAGR 56.216 / 197.089; quality comment: valid data
- Net cash Rs 1,526 cr at 31-Mar-26 (total debt 24 - cash 1,550, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,463 cr at 30-Sep-26; gross debt FY21 316, FY22 226, FY23 273, FY24 42, FY25 35, FY26 24. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 42.17; P/E 79.0; fwd P/E 1y / 2y 69.8 / 54.6
- Estimates: FY1 revenue growth 32.449; FY1 / FY2 EPS growth 8.363 / 38.363
- Price: close 4,431.00; change 1m / 3m / 6m / 1y 10.2% / 2.5% / -10.8% / 53.8%; distance from 52-week high -21.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.00% (0.00 pp), MF 16.26% (1.56 pp), FII 19.16% (-3.73 pp), pledged n/a%
- Street: 18 recommendations, buy ratio 0.944444444444444 (3m ago 0.764705882352941)
- Quant percentiles: quality 91.0426, STG 85.623, LTG 94.5022, value 7.3314, RS 1y 87.9688, momentum 64.3917; bottom-quintile: value [cutoff: 0.49325, got: 0.3165], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0299 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.1102 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 16.2633 | >= 2.5 |
| default probability (SDP) | 0.016 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):      fwd_pe_2y_smart_est [cutoff: 52.8981, got: 54.6427],  value_score [cutoff: 0.49325, got: 0.3165], .
Liquidity: avg Rs 334.8498 cr/day; % days 96.6102; one-mil % 0.0299; max 0.1102.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/GVT&D/quarterly.csv` <- https://www.screener.in/company/GVT%26D/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1108.0 | 59.0 | 205.0 | 18.0 | 4.0 | 194.0 | 145.0 | 5.65 |
| Dec 2024 | 1074.0 | 28.0 | 180.0 | 17.0 | 26.0 | 190.0 | 143.0 | 5.57 |
| Mar 2025 | 1153.0 | 26.0 | 252.0 | 22.0 | 21.0 | 256.0 | 186.0 | 7.28 |
| Jun 2025 | 1330.0 | 39.0 | 388.0 | 29.0 | 16.0 | 390.0 | 291.0 | 11.37 |
| Sep 2025 | 1538.0 | 39.0 | 396.0 | 26.0 | 19.0 | 401.0 | 299.0 | 11.7 |
| Dec 2025 | 1701.0 | 58.0 | 455.0 | 27.0 | -51.0 | 390.0 | 291.0 | 11.36 |
| Mar 2026 | 1637.0 | 42.0 | 445.0 | 27.0 | 43.0 | 469.0 | 352.0 | 13.74 |
| Jun 2026 | 1836.0 | 38.0 | 461.0 | 25.0 | 42.0 | 487.0 | 363.0 | 14.18 |
| Sep 2026 | 2027.0 | 32.0 | 550.0 | 27.0 | 50.0 | 580.0 | 431.0 | 16.85 |

## 3. Return since the last rebalance

- infra: 1.7% (2026-09-16 -> 2026-12-03); vs benchmark -5.0 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: 0.4% (2026-09-17 -> 2026-12-03); vs benchmark -5.7 pp; contribution 0.03 pp; sub-sector -7.4 pp; stock-specific 1.7 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/GVT&D/Q2FY27/`)

Call: 2026-11-05; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88464.pdf

**Summary**

Management struck a confident but measured tone, saying the business delivered strong growth while keeping profitability near the top of its target range. Second-quarter order intake rose 52% year on year to INR24.4 billion and revenue increased 32% to INR20.3 billion, while the backlog stood at INR214.4 billion, or more than three years of revenue, giving the company visibility into future conversion. EBITDA reached INR5.5 billion, equal to 27.1% of revenue, and management reiterated full-year margin guidance in the mid-20s even though the recent run rate was higher, noting that mix can create quarter-to-quarter variability. Cash generation remained strong, with INR10.1 billion produced in the first half and cash and equivalents at about INR32.5 billion, supporting a net zero debt position. Management emphasized disciplined execution, broad-based demand in domestic transmission and exports, localization, and continued capacity investment, including roughly INR1,100 crores of capex. Near term, it expects domestic ordering to stay strong, hopes to close a U.S. export order in the second half, and does not expect meaningful HVDC revenue contribution this year or next, with ramp-up only from FY28 onward.

**Positives**

- **Strong order intake and backlog momentum**: The company is seeing robust demand conversion across its core transmission and grid businesses, with second-quarter order book at INR24.4 billion, up 52% year on year, and first-half intake at roughly INR35.8 billion, up 11% year on year. Backlog remains very strong at about INR214.4 billion, providing substantial multi-year revenue visibility and supporting management’s confidence in converting the book profitably over the coming years.
- **Execution strength and revenue growth**: Operational execution remains strong, with quarterly revenue rising 32% year on year to INR20.3 billion and first-half revenue increasing 35% to INR38.6 billion. The company also commissioned multiple network augmentation projects in India and overseas, including substations, GIS stations, reactors, and transformer packages, demonstrating effective project delivery and reinforcing its ability to translate orders into revenue.
- **Profitability and cash generation resilience**: Profitability improved meaningfully, with profit before tax rising to INR5.8 billion from about INR4 billion a year earlier and profit after tax reaching INR4.3 billion. EBITDA came in at INR5.5 billion, or 27.1% of revenue, at the upper end of the mid-20s guidance range, while H1 EBITDA margin was about 26.2%. The business also generated INR10.1 billion of cash in the first half, lifting cash and cash equivalents to about INR32.5 billion and leaving the company in a net zero debt position with negligible finance costs.
- **High-quality backlog and balanced customer mix**: The order book remains well diversified and de-risked, with private customers and central utilities/PSUs forming the overwhelming majority of backlog. Management also highlighted a healthy balance between domestic and export business, which helps reduce concentration risk and supports a more secure earnings profile.
- **Strength in exports and broader geographic demand**: Export momentum remains an important positive driver, with equipment and automation orders coming from North America, Europe, the Middle East, Africa, and other regions. Export orders accounted for a meaningful share of both quarterly and half-year revenue, and underlying normal export inflow was described as materially stronger than last year, supported by broader investment activity, tighter supply chains, and certification work completed over the past year.
- **HVDC and next-generation grid opportunity pipeline**: The company sees HVDC, STATCOM, energy storage, and other advanced grid solutions as key future growth areas, supported by a strong pipeline and structural grid modernization trends. Management expects at least two to three HVDC projects next year, while also pointing to meaningful future STATCOM ordering in India and a larger addressable market as transmission systems become more digitalized and renewable-integrated.
- **Localization and supply-chain improvement**: Localization has advanced materially, especially in HVDC, where transformers, valves, controls, and engineering support are largely already developed or manufactured in India. This reduces supply-chain risk, improves sourcing security, and strengthens competitiveness for future bids, while the company continues to deepen localization through capex and vendor development.
- **Strategic benefits from Trench-related synergies**: The Trench acquisition is viewed as a positive strategic catalyst because it should improve access to critical components such as bushings and coils, enhance control over the supply chain, and strengthen the company’s position in HVDC and STATCOM opportunities. Management sees these synergies as improving competitiveness and supply security in India, which could support future order wins and execution.
- **Capacity expansion and operating leverage**: The company is progressing a roughly INR10 billion capacity expansion program, with about 20% already incurred, and more than 90% of investment is being directed to existing plants. This approach supports integrated expansion, reduces capex intensity versus peers, and should help unlock operating leverage, higher absolute earnings, and strong return on equity as the backlog is executed.
- **Favorable medium-term demand outlook**: Management remains constructive on the demand environment, citing strong domestic TBCB opportunities, a growing intrastate pipeline, and increasing state preference for future 400 kV and 765 kV transmission expansion through TBCB. The company also expects data center-related demand to expand meaningfully as larger facilities require higher-voltage solutions, creating additional medium-term upside.

**Negatives**

- **Delayed or Lost Large Export and Related-Party Orders**: A set of material export opportunities has been delayed, suspended, or allowed to lapse, reducing near-term backlog conversion and weakening visibility on future revenue from large projects. An approximately INR31 billion related-party export approval for high-voltage switchgear components to the Middle East and France expired after its one-year validity ran out, with the customer order put on hold due to operational planning delays. In addition, a separate large related-party project was not booked after customer approval was withdrawn, and management also indicated that some larger opportunities, including a U.S. data center order, have been delayed or suspended. These issues show that sizable export wins remain vulnerable to customer-side timing, approval, and planning constraints.
- **Longer Project Cycles and Weaker Near-Term Order Visibility**: The domestic transmission tender cycle has lengthened materially, making it harder to forecast when the large pipeline will convert into equipment revenue. Management said TBCB project timelines have stretched from roughly 18 to 21 months to about 24 to 30 months, and equipment award decisions now typically arrive 3 to 5 months after a developer wins a project. This longer gap increases uncertainty around the conversion of the approximately INR1 lakh crores pipeline and reduces visibility on how much of it will fructify in any given year, especially for non-transformer products where timing is less predictable.
- **Execution Delays from Supply Chain and Component Bottlenecks**: Operational execution remains constrained by supply chain issues and long-lead components, which can delay deliveries even when underlying demand is strong. Management identified supply chain as the principal operating risk, citing high global demand and geopolitical disturbances that could have a severe impact on operations. For 765 kV bushings, lead times remain very long at 15 to 18 months, while transformer delivery timing is also stretched by raw-material delays and factory loading. These constraints increase the risk of shipment slippage, working-capital pressure, and missed timing on project execution.
- **Pressure on Pricing and Margin Protection**: Despite higher input costs, pricing remains only slightly firm and does not fully offset inflation, pointing to ongoing margin sensitivity. Management said overall pricing is still under slight pressure when all factors are considered, even though copper prices have risen sharply. This suggests that the company may face difficulty passing through cost increases quickly enough, particularly in competitive or delayed-order environments, which could limit margin expansion and create earnings volatility.
- **Near-Term HVDC Execution Slippage**: The HVDC opportunity set remains promising structurally, but near-term execution has been pushed out, reducing the contribution expected in the current financial year. Management said there will be no significant execution from HVDC orders in the current year, and the previously discussed related-party project was never booked because customer approval was withdrawn and the project was put on hold. This means an important growth area is not yet translating into revenue, and realization of the pipeline remains dependent on future approvals and customer action.

**Plans / guidance**

- Management plans to capitalize on India’s transmission market inflection by expanding long-distance HVDC and HVAC corridors, strengthening automation, smart substations, and predictive maintenance offerings, and supporting flexible AC transmission and storage integration for grid resilience.
- The company will continue prioritizing execution excellence on mega projects, especially HVDC, while deepening localization through manufacturing expansion in India and growing its services and software businesses, including grid automation and asset performance management.
- Management expects to keep building the services and software franchise by using predictive maintenance and software optimization to help utilities extract more value from existing assets.
- The approximately INR10 billion capacity expansion program is progressing, with around 20% already incurred, and management is evaluating uses of excess cash to optimize shareholder returns.
- A related-party export approval for approximately $151 million to a U.S. entity remains valid until May 15, 2027, and management expects to conclude the order in H2 of the fiscal year.
- Orders linked to GE Vernova’s broader $900 million program are expected to flow to the company, with related-party approval already secured for INR 1,300 crores and finalization in process.
- Management expects a strong HVDC pipeline, with 2 to 3 projects likely to come next year, and said HVDC will remain a key focus area.
- The company expects the year to be materially stronger than last year on the order side and said the Barmer project, where it has already been declared the lowest bidder, should support order booking in the current quarter.
- Some HVDC components are still sourced from external subcontractors and sub-vendors, and management plans to localize these items in the next phase.
- Trench Group synergies are expected to support GE Vernova T&D India’s HVDC and STATCOM focus by improving access to bushings, coils, and other complementary products, strengthening competitiveness, and enhancing supply-chain security.
- Management expects a sizable portion of STATCOM orders in India to begin in Q4, indicating a pickup in customer ordering activity.
- Management reaffirmed full-year EBITDA margin guidance in the mid-20s and said the company remains on track despite H1 EBITDA margin of about 26.2%.
- Localization will continue through a mix of company investment and the development of new vendors and products in India, with management having already announced about INR1,100 crores of capex and remaining open to additional investment if needed.
- Most 765 kV bushings are still imported because domestic manufacturing capacity is limited, although management expects the product to localize over time as capacity expands in India.
- The current Indian data center market is still dominated by 200 to 300 MW facilities operating largely at 220 kV, but management expects larger data centers at 400 kV and 765 kV to significantly expand the addressable market.
- Once the valve factory is commissioned, thyristor valve localization will proceed component by component with Indian manufacturers, following the gradual localization path used for GIS.
- Management expects the Barmer Power Grid HVDC order to be executed over the next 2 to 4 financial years, with no significant execution impact anticipated in the current financial year.
- Management does not see current demand pressure from AI/data center customers, but expects stronger traction from Q4 or next year as projects move from planning to execution.
- Management clarified that gross margin is around 45%, not 55% to 57%, and said meaningful HVDC revenue contribution is not expected in the current financial year or the next one, with significant contribution expected only from FY28 onward.
- Management said next-year expectations will be communicated in due course and reiterated that the company does not provide long-range guidance.

**Delivered this quarter (executed actions)**

- Second-quarter order book reached INR24.4 billion, up 52% year on year from INR16.1 billion, while Q2 revenue rose to INR20.3 billion from INR15.4 billion, representing 32% year-on-year growth.
- First-half order intake reached approximately INR35.8 billion, up 11% year on year, and first-half revenue increased 35% to INR38.6 billion, demonstrating strong execution and throughput.
- Profit before tax rose to INR5.8 billion from about INR4 billion a year earlier, while profit after tax increased to INR4.3 billion, equal to 21.3% of revenue.
- EBITDA reached INR5.5 billion, or 27.1% of revenue, and gross margin was 44.5%, with profitability landing at the high end of the company’s previously communicated mid-20s margin band.
- Cash generation reached INR10.1 billion in H1, lifting cash and cash equivalents to about INR32.5 billion at the end of September, reflecting a strengthened liquidity position.
- The company maintained a net zero debt position, keeping finance costs negligible and supporting profitability.
- Multiple network augmentation and grid infrastructure projects were commissioned during the quarter, including a 400 kV substation for NEA in Nepal, a 400 kV GIS station for GETCO at Babarzar, 765 kV reactors for PGCIL at Bidar and Resonia at Beawar, a 765 kV generator transformer for NUPPL at Ghatampur, GIS commissioning at Narela in Delhi, and export jobs in Spain and Senegal.
- The company commissioned several transmission and substation projects across India and overseas, reinforcing operational execution on high-voltage infrastructure deliveries.
- Order wins during the quarter included a major package for a 400 kV generator transformer and 420 kV GIS for a 1,500 MW pumped storage hydro project in Maharashtra, plus 800 kV and 420 kV GIS packages in Andhra Pradesh, 400 kV reactors and a 420/220 kV GIS package in Himachal Pradesh, and a 765 kV shunt reactor in Andhra Pradesh.
- Export and grid automation order momentum continued, with new equipment orders spanning GIS/AIS and automation across North America, Europe, the Middle East, and Africa.
- Backlog ended at INR214.4 billion, providing strong visibility and supporting the company’s execution profile.
- The ongoing counterparty derisking strategy kept private customers and central utilities/PSUs as the overwhelming majority of the order backlog, supporting a secure risk profile.
- Management said order intake remained steady, with revenue growth, execution pace, cash generation, and backlog quality all strong and consistent with full-year expectations.
- Recent booking strength in equipment orders, including the HVDC order, reduced the software and services share of revenue, while those businesses still grew year over year.
- Some orders tied to GE Vernova’s global procurement programs are beginning to flow, and related-party approval for INR1,300 crores was already taken, with finalization underway.
- The January 2026 approval was mainly for buy-side procurement related to the HVDC project, and that portion has already been executed; two other approved orders were linked to sell-side export opportunities, with one on hold and one active.
- Most of the HVDC value chain has already been localized in India, including transformers, thyristor valves, controls, and engineering support, with further localization progressing component by component.
- Localization in HVDC has advanced significantly, with transformers, valves, and controls now manufactured in India, though some subcontracted components still need to be localized in the next phase.
- Factory utilization is high across most plants, with utilization above 75%, indicating a busy operating environment and strong loading levels.
- More than 90% of investment is being directed to existing plants with available land, enabling integrated expansion and reducing the capex needed versus peers to achieve similar or higher volumes.
- ... more in `stocks/GVT&D/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as a strong start to FY26, with revenue rising 38% year on year to INR18.4 billion and profit before exceptional items increasing to INR4.9 billion, helped by execution on a large backlog. That backlog remained about INR209.3 billion, still more than three years of FY25-26 revenue, and management said the quality of the book remained high, with 77% from private customers, reinforcing counterparty de-risking and multiyear visibility. At the same time, order intake moderated to INR11.4 billion, including INR5.2 billion from exports, as lower TBCB realizations weighed on the quarter, though management pointed to diversification across geographies and end markets. Gross margin fell to 41.3% from a higher export mix, commodity costs and ramp-up of lower-margin HV work, but EBITDA margin stayed in the mid-20s, which management reaffirmed for FY26 and FY27. The company remained zero debt, generated INR4.3 billion in cash, and said its INR10 billion capacity plan and dividend proposal would use excess cash, with capex progressing on schedule and near-term bookings for some large opportunities shifting later in the year.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.8** (previous 6.5 at 2026-09-07); NA: none; caps: none; sector label: Capital goods — power transmission & grid equipment/EPC

**MGS (management narrative): 8** (previous 7)
- Q2 order intake up 52% YoY to INR 24.4 billion; H1 intake ~INR 35.8 billion up 11% YoY, indicating real, delivered demand conversion
- Backlog at ~INR 214.4 billion (>3 years of revenue) provides multi‑year execution visibility
- Q2 revenue grew 32% YoY to INR 20.3 billion; H1 revenue up 35% to INR 38.6 billion, evidencing execution strength
- EBITDA of INR 5.5 billion (27.1% margin) at the high end of the mid‑20s band; H1 EBITDA margin ~26.2% with guidance reiterated
- H1 cash generation of INR 10.1 billion and cash & equivalents ~INR 32.5 billion support net zero debt and capacity to invest
- Capacity expansion program of ~INR 10 billion with ~20% incurred and factory utilization >75% positions for further growth

**RSS (risks from the call): 6** (previous 6)
- Material export opportunities slipped: ~INR 31 billion related‑party export approval expired; a separate large related‑party project not booked after customer withdrew approval; U.S. data center order delayed/suspended
- Domestic TBCB project cycles lengthened to ~24–30 months with 3–5 month lag to equipment awards, reducing near‑term order visibility
- Supply chain/component bottlenecks persist: 765 kV bushing lead times 15–18 months; management cites supply chain as principal operating risk with potential severe impact from geopolitical disturbances
- Pricing remains slightly pressured despite higher input costs (e.g., copper), creating margin sensitivity
- HVDC near‑term execution pushed out: no meaningful HVDC revenue contribution this year or next; meaningful ramp only from FY28
- Mitigations are present but still developing: diversified backlog skewed to private/PSU, advanced localization of transformers/valves/controls and Trench synergies for bushings/coils, strong cash and net‑zero debt

**BOS (brokers' opinion): 8** (previous 7)
- Both brokers reiterate BUY with specific targets: PL Capital TP INR5,928 (vs CMP ~INR4,020) and Motilal Oswal TP INR5,100 (+27% potential), signalling upside conviction
- Named, corroborated catalysts: finalisation/booking of Powergrid’s Barmer–Kalamb HVDC and TBCB packages referenced by both brokers
- Explicit trigger/timing: HVDC project revenue expected to commence mainly from FY28/FY29, anchoring the medium‑term thesis
- Export/data‑centre upside with a concrete item: pending ~USD151m US related‑party data‑centre transformer order to be finalised
- Multi‑year visibility cited off a large INR214b order book and 2QFY27 inflows of INR24.4b; both notes tie upside to conversion of this backlog
- Company‑specific margin/capacity levers: INR10–11b capex and HVDC component localisation to sustain margins and lift throughput (not just sector tailwinds)

**BRS (brokers' risks): 7** (previous 6)
- Execution/clearance timing on large HVDC projects flagged as critical (e.g., Barmer–Kalamb; Mumbai and Nathadwara awaiting NCT clearances) — delays would push out revenue recognition
- Supply‑chain constraints (long lead times for high‑voltage bushings) and import dependencies could affect delivery timelines
- Margin sensitivity to mix and competition: higher competition/new entrants in HVDC and potential margin dilution from HVDC execution/product‑mix shifts
- Backlog conversion/working‑capital risks highlighted — receivables normalization could weaken cash conversion and pressure valuation
- RPT dependency risk: ~USD151m US data‑centre transformer RPT finalisation/approvals lapsed or pending, which could temper export upside if delayed
- Broker stance remains aligned at BUY with no governance or enforcement actions flagged, indicating risks are operational/manageable rather than severe

**NPS (news positives): 8** (previous 8)
- Declared L1 (preferred) bidder for a 6,000 MW, ±800 kV HVDC LCC terminal (Barmer II–South Kalamb) for Power Grid; if finalized, analysts estimate backlog could rise to ~₹280 billion (~4.2x TTM revenue) — a large, company-specific catalyst though not yet formally awarded
- Shares rallied 8–9% on the L1 announcement, indicating the market views the development as credible and material
- Strong September-quarter print: net profit ₹4.31 billion (+44% YoY) and revenue ₹20.27 billion (~+32% YoY); stock rose up to ~5% on results day
- Supportive external context: Emkay retained Buy with ₹5,300 TP; broader consensus cites 18 Buy ratings with ~₹5,244 median TP; company highlighted a robust net cash position of ~₹29.3 billion

**NNS (news negatives): 10** (previous 5)
- No articles met the negative-margin filter (margin ≤ −0.2); the coverage lacks any company-specific adverse development
- The only mildly negative datapoint (Q1 FY27 order bookings −30% YoY) appears within an otherwise positive article and is not framed as a severe or persistent issue
- No reports in the window of enforcement actions (CBI/IT/SEBI/ED), fraud/accounting allegations, defaults, or operational disruptions
- Overall news flow is dominated by positive catalysts (L1 HVDC status, strong quarterly results) and neutral result summaries, with no offsetting negative event

## 6. Broker reports (S3 `aiBrokerReport_output/GVT&D/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-31** (Q2FY27): Buy; TP 5928 (previous 5928); CMP 4020  [`Main_GVT&D_Q2FY27_847910ffc6c922ba671444c4.json`]

Thesis: GE Vernova T&D India delivered a strong quarterly performance driven by robust execution that expanded gross and EBITDA margins and produced significant order inflows, supporting multi-year revenue visibility. The company’s order intake and a large order backlog underpin near-term revenue recognition and provide visibility for several years of execution, while export traction and localisation efforts support higher-margin opportunities. Management’s capex programme and focus on localising HVDC components aim to raise capacity and reduce supply-chain sensitivity, enabling margin sustainability as volumes scale. The maintained TP and Buy rating reflect the view that continued conversion of the backlog and timely execution of large HVDC and STATCOM projects are the primary drivers of upside.

Catalysts: Pickup in STATCOM and data-centre orders in the near term; Booking and execution of the Barmer-Kalamb HVDC order; Emergence of 2–3 additional HVDC projects coming to bid/order next year; Sustained export momentum and conversion of US data‑centre related orders; Successful execution of the announced INR 10–11bn capex programme and localisation gains

Risks: Supply-chain constraints, particularly long lead times for high-voltage bushings; Potential competitive intensity in HVDC bidding that could pressure margins or wins; Delays in booking or executing large HVDC orders (e.g., Barmer-Kalamb) which would push out revenue recognition; Pending regulatory/clearance risks for specific HVDC projects (e.g., Mumbai and Nathadwara awaiting NCT clearance); Higher HVDC execution could dilute gross margins if product mix shifts unfavourably; Execution risk on large projects which would affect revenue conversion and cash flows; Dependency on timely ramp-up of localisation and supply‑chain integration following acquisitions

**Motilal Oswal, 2026-10-31** (Q2FY27): Buy; TP 5100 (previous None); CMP 4022  [`Main_GVT&D_Q2FY27_bf1d6700aaf9571392098cdd.json`]

Thesis: GE Vernova T&D India reported 2QFY27 results ahead of estimates driven by strong domestic ordering and improving margins; order inflows ramped up materially and the company reported an order book of INR214b after 2Q inflows of INR24.4b. The thesis rests on continued domestic ordering (including TBCB and Barmer HVDC wins) and export orders from parent and related entities materialising, with HVDC project revenue expected to commence mainly from FY28/FY29 and margins aided by operating leverage and pass-through clauses. Valuation support comes from a maintained BUY and an unchanged target price of INR5,100 based on an average of DCF and 58x P/E Dec'28E EPS, making the call contingent on execution of the HVDC pipeline and conversion of the current backlog.

Catalysts: Finalisation and booking of Barmer HVDC (Powergrid) and TBCB orders; USD151m US RPT for data-centre transformers being finalised; Sustained strong domestic ordering and export inflows from parent/non-parent entities; Execution ramp-up of HVDC projects leading to revenue contribution from FY28/FY29; Phased capex and localisation enabling higher execution and margin retention; L1 wins converting to orders and being booked over upcoming quarters; Operating-leverage benefits as scale increases supporting margin stabilisation at mid-20s

Risks: Lower-than-expected growth in base orders; Margin pressure from adverse mix or pricing; Higher competition and new entrants putting pricing pressure; Delays in execution ramp-up across HVDC projects; Related-party transaction (RPT) approvals or finalisations being delayed or lapsed; Supply-chain and component import dependencies affecting delivery timelines; Backlog conversion timing risk; Working-capital or receivables normalisation that weakens cash conversion

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Hold TP 4635; Motilal Oswal Financial Services: Buy TP 5100

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/GVT&D/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-02 [Strong Q2 Earnings and Stock Rally; +0.95/-0.0]: GE Vernova T&D India reported a significant financial performance in its September quarter, with net profit surging by 44% to 4.31 billion rupees and revenue increasing by nearly 32% year-over-year. This positive financial news led to a notable rise in the company's stock, which gained as much as 5% and was up 3.4% at the time of reporting. The stock is also rated 'buy' by 18 analysts, with a medi
- 2026-10-30 [September Quarter Financial Results; +0.0/-0.0]: GE Vernova T&D India Ltd reported its financial results for the September quarter. The company's revenue from operations stood at 20.27 billion rupees, and its net profit for the quarter was 4.31 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 24,381 Rs mn (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 214,432 Rs mn (Q2 FY27, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: +32% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 27.1 % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: 10 Rs bn (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:  as printed (Q2 FY27, not_disclosed)
- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B:  as printed (Q2 FY27, not_disclosed)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 24,381 Rs mn (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 27.1 % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B:  as printed (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

