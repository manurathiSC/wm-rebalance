# KEI: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**KEI Industries Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/KEI/`.

- **infra** (SCTR_0005): held, start weight 5.99%; sub-sector **cables_wires** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 8.12%; sub-sector **cables** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/KEI.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: KEI
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/KEI/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (standalone P&L; consolidated highlights on p.11)", doc_date: 2026-10-21}
  - {path: "cycles/2026Q4/stocks/KEI/concall/Q2FY27/OverallSummary_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.txt", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/KEI/concall/Q2FY27/Pos_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/KEI/concall/Q2FY27/Neg_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/KEI/concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json", kind: concall_summary, period: "Q2 FY27 / FY27 to FY29 guidance", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/profiles/packs/KEI.txt", kind: input_pack, period: "Q2FY27", doc_date: 2026-12-10}
business_type: commodity_converter
template_fit: fits
template_fit_reason: "Wires and cables are about 96% of Q2 FY27 revenue (deck p.4). Copper and aluminium are the converted input, so it fits a cable converter. EPC (other than cable) is being phased out and is about 1% of revenue; SS wires and others are about 2%."
template_fit_source: "deck p.4, p.6, p.7; concall Neg (EPC wind-down), Plan (EPC phase-out)"
segments:
  - {name: "Domestic wires and cables", what_it_does: "Wires and cables sold in India, sold through dealers and distributors (58.79% of W&C sale in Q2 FY27); includes EHV cables", share: "84% of Q2 FY27 revenue (d) 3,184 / 3,777", base: "Q2 FY27; revenue total is standalone (p.9)", source: "deck p.4, p.9"}
  - {name: "Export wires and cables", what_it_does: "Wires and cables exported; export order book of Rs 991 Cr, about half from the US (concall)", share: "12% of Q2 FY27 revenue (d) 455 / 3,777", base: "Q2 FY27", source: "deck p.4; concall: Pos_KEI bullet 'Export Recovery'"}
  - {name: "EHV cables (within wires and cables)", what_it_does: "Extra high-voltage cables; part of the W&C lines above, shown separately; grew 26% YoY in Q2", share: "5.7% of Q2 FY27 revenue (d) 217 / 3,777; H1 5.8% (d) 403 / 6,962", base: "Q2 and H1 FY27", source: "deck p.4, p.5"}
  - {name: "SS wires", what_it_does: "SS wire sales; product not described in the deck; Q2 export of SS wire Rs 30 Cr", share: "1.6% of Q2 FY27 revenue (d) 61 / 3,777", base: "Q2 FY27", source: "deck p.6, p.7"}
  - {name: "EPC (other than cable)", what_it_does: "Being phased out; small EBIT losses of Rs 5 to 7 Cr expected for the next one to two quarters (concall)", share: "1.2% of Q2 FY27 revenue (d) 46 / 3,777", base: "Q2 FY27", source: "deck p.6, p.7; concall: Neg_KEI bullet 'EPC Wind-Down'; Plan_KEI bullet 9"}
  - {name: "Others", what_it_does: "not described in deck", share: "0.8% of Q2 FY27 revenue (d) 31 / 3,777; H1 figure conflicts", base: "Q2 FY27", source: "deck p.7"}
  - {name: "Sanand plant (EHV and HT cable capacity, Phase 2)", what_it_does: "New manufacturing plant at Sanand; Phase 2 EHV and HT cable commercial production by end-Mar-27; billing about Rs 200 Cr per month last month; peak revenue FY28 to FY29", share: "not_in_this_document (no revenue split; billing run-rate only)", base: "n/a", source: "concall: Plan_KEI bullets 3, 14; Pos_KEI bullet 'Sanand Expansion'"}
company_leads_with:
  - {fact: "Q2 FY27 revenue Rs 3,777 Cr, +38.5% YoY (Rs 2,727 Cr), +18.6% QoQ; total wires and cables Rs 3,639 Cr, +39.5% YoY", period: "Q2 FY27", base: "standalone", source: "deck p.2, p.4, p.9"}
  - {fact: "Domestic wires and cables Rs 3,184 Cr, +45.8% YoY; dealer and distributor channel 58.79% of W&C sale vs 54.12% a year earlier", period: "Q2 FY27", base: "standalone", source: "deck p.4"}
  - {fact: "H1 FY27 revenue Rs 6,962 Cr, +30.9% YoY; PAT Rs 536 Cr, +34.4%; PAT margin 7.71% vs 7.51%", period: "H1 FY27", base: "standalone", source: "deck p.3, p.9"}
  - {fact: "Q2 FY27 EBITDA Rs 401 Cr, +28.7% YoY, but margin 10.62% vs 13.04% in Q1 FY27 and 11.43% in Q2 FY26", period: "Q2 FY27", base: "standalone", source: "deck p.2, p.9"}
  - {fact: "Sanand plant: Rs 402 Cr capex in H1 FY27 with about Rs 200 Cr expected in H2; monthly billing about Rs 200 Cr; Phase 2 EHV and HT commercial production by end-Mar-27; peak revenue FY28 to FY29", period: "H1 FY27 / FY28 to FY29", base: "project", source: "concall: OverallSummary_KEI; Plan_KEI bullets 3, 14; Pos_KEI bullet 'Sanand Expansion'"}
  - {fact: "Q2 FY27 export sales Rs 493 Cr (d) 455 (W&C) + 8 (EPC) + 30 (SS wire); pending order book approx Rs 5,185 Cr; export order book Rs 991 Cr (concall)", period: "Q2 FY27 / 30-Sep-26", base: "standalone", source: "deck p.6, p.8; concall: Pos_KEI bullet 'Export Recovery'"}
  - {fact: "Net cash Rs 413 Cr at 30-Sep-26 (gross debt Rs 285 Cr, cash Rs 698 Cr incl. unutilised QIP Rs 168.91 Cr); acceptances Rs 727 Cr", period: "30-Sep-26", base: "standalone", source: "deck p.8"}
kpis:
  - {id: revenue, name_in_document: "Revenue from Operations", unit: "Rs Cr", disclosed: yes, where: "deck p.2, p.9", kind: own, latest: {value: 3777, period: "Q2 FY27", base: standalone, source: "deck p.9"}}
  - {id: revenue_h1, name_in_document: "Revenue from Operations (H1)", unit: "Rs Cr", disclosed: yes, where: "deck p.3, p.9", kind: own, latest: {value: 6962, period: "H1 FY27", base: standalone, source: "deck p.9"}}
  - {id: wc_sale, name_in_document: "Total Wires and Cables Sale including export", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.5", kind: own, latest: {value: 3639, period: "Q2 FY27", base: "not stated (standalone)", source: "deck p.4"}}
  - {id: wc_share_revenue, name_in_document: "W&C share of sale", unit: "%", disclosed: yes, where: "deck p.4, p.5", kind: own, latest: {value: 96.35, period: "Q2 FY27", base: "not stated", source: "deck p.4"}}
  - {id: dealer_share, name_in_document: "W&C sale through dealers and distributors (share)", unit: "%", disclosed: yes, where: "deck p.4, p.5", kind: own, latest: {value: 58.79, period: "Q2 FY27", base: "W&C sale", source: "deck p.4"}}
  - {id: active_dealers, name_in_document: "Total active working dealers", unit: "count", disclosed: yes, where: "deck p.4", kind: own, latest: {value: 2146, period: "30-Sep-26", base: "company", source: "deck p.4"}}
  - {id: export_wc_q2, name_in_document: "Export Wires & Cables Sale", unit: "Rs Cr", disclosed: yes, where: "deck p.4, p.5", kind: own, latest: {value: 455, period: "Q2 FY27", base: "not stated", source: "deck p.4"}}
  - {id: ebitda_q2, name_in_document: "EBITDA", unit: "Rs Cr", disclosed: yes, where: "deck p.2, p.9", kind: own, latest: {value: 401, period: "Q2 FY27", base: standalone, source: "deck p.9"}}
  - {id: ebitda_margin_q2, name_in_document: "EBITDA %", unit: "%", disclosed: yes, where: "deck p.2, p.9", kind: own, latest: {value: 10.62, period: "Q2 FY27", base: standalone, source: "deck p.9"}}
  - {id: ebitda_margin_h1, name_in_document: "EBITDA margin (H1)", unit: "%", disclosed: yes, where: "deck p.3, p.9", kind: own, latest: {value: 11.73, period: "H1 FY27", base: standalone, source: "deck p.3"}}
  - {id: pat_q2, name_in_document: "PAT", unit: "Rs Cr", disclosed: yes, where: "deck p.2, p.9", kind: own, latest: {value: 262, period: "Q2 FY27", base: standalone, source: "deck p.9"}}
  - {id: pat_margin_q2, name_in_document: "PAT / Net sales", unit: "%", disclosed: yes, where: "deck p.9, p.11", kind: own, latest: {value: 6.95, period: "Q2 FY27", base: standalone, source: "deck p.9"}}
  - {id: finance_cost_h1, name_in_document: "Finance Cost", unit: "Rs Cr", disclosed: yes, where: "deck p.8, p.9", kind: own, latest: {value: 35, period: "H1 FY27", base: standalone, source: "deck p.9 (text p.8: 34.92)"}}
  - {id: pending_orders, name_in_document: "Pending order", unit: "Rs Cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 5185, period: "as at deck date (Oct-26)", base: "not stated", source: "deck p.8"}}
  - {id: export_order_book, name_in_document: "Export order book (concall only)", unit: "Rs Cr", disclosed: yes, where: "concall: Pos_KEI, Plan_KEI", kind: own, latest: {value: 991, period: "Oct-26", base: "export", source: "concall: Pos_KEI bullet 'Export Recovery'"}}
  - {id: gross_debt, name_in_document: "Gross Debt (TL+WC 85; channel finance 200)", unit: "Rs Cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 285, period: "30-Sep-26", base: standalone, source: "deck p.8"}}
  - {id: cash_bank, name_in_document: "Cash & Bank Balances", unit: "Rs Cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 698, period: "30-Sep-26", base: standalone, source: "deck p.8 (note: incl. unutilised QIP Rs 168.91 Cr)"}}
  - {id: net_debt_cash, name_in_document: "Net Debt (negative = net cash)", unit: "Rs Cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: -413, period: "30-Sep-26", base: standalone, source: "deck p.8"}}
  - {id: total_debt_cash, name_in_document: "Total Debt / (Cash) incl. acceptances", unit: "Rs Cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 314, period: "30-Sep-26", base: standalone, source: "deck p.8"}}
  - {id: promoter_holding, name_in_document: "Promoters", unit: "%", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 35.00, period: "30-Sep-26", base: "company", source: "deck p.12"}}
  - {id: sanand_capex_h1, name_in_document: "Sanand capex (concall)", unit: "Rs Cr", disclosed: yes, where: "concall: OverallSummary_KEI", kind: own, latest: {value: 402, period: "H1 FY27", base: "project", source: "concall: OverallSummary_KEI"}}
  - {id: sanand_billing, name_in_document: "Sanand monthly billing", unit: "Rs Cr per month", disclosed: yes, where: "concall: Pos_KEI, Plan_KEI", kind: own, latest: {value: 200, period: "last month (Oct-26)", base: "project", source: "concall: Plan_KEI bullet 14"}}
  - {id: metal_capacity, name_in_document: "Metal-consuming capacity (copper and aluminium)", unit: "MTPA", disclosed: yes, where: "concall: Plan_KEI bullet 4", kind: own, latest: {value: 183000, period: "not stated", base: "company", source: "concall: Plan_KEI bullet 4"}}
guidance:
  - {item: "Revenue growth FY27", status: given, value: "more than 25%", source: "concall: Plan_KEI bullet 5; Pos_KEI bullet 'Positive Long-Term'"}
  - {item: "Revenue CAGR 3 to 4 years / longer term", status: given, value: "about 20%; volume growth 18% to 20% if copper stable", source: "concall: Plan_KEI bullets 4, 5; Pos_KEI bullet 'Positive Long-Term'"}
  - {item: "EBITDA margin", status: given, value: "about 11% in FY27; gradual move to 11% to 12% over FY27 and FY28", source: "concall: Plan_KEI bullet 6; OverallSummary_KEI (margin guidance 11% to 12%)"}
  - {item: "Capex", status: given, value: "about Rs 600 Cr a year for 3 to 4 years (maintenance Rs 100 to 150 Cr; infill and growth Rs 450 to 500 Cr over 4 to 5 years); about Rs 200 Cr in rest of FY27", source: "concall: Plan_KEI bullet 2"}
  - {item: "Sanand Phase 2 commercial production", status: given, value: "by end-Mar-27; sales ramp from the Sep-27 quarter; peak FY28 to FY29; asset turns above 3x, below 4x", source: "concall: Plan_KEI bullets 3, 11; Pos_KEI bullet 'Sanand Expansion'"}
  - {item: "Sanand incremental EHV capacity value", status: given, value: "Rs 1,500 to 1,700 Cr over the existing Rs 700 Cr base", source: "concall: Plan_KEI bullet 3; Pos_KEI bullet 'Sanand Expansion'"}
  - {item: "Sanand monthly billing", status: given, value: "Rs 150 to 200 Cr per month this quarter; Rs 250 to 300 Cr per month in Q3 FY27", source: "concall: Plan_KEI bullet 14"}
  - {item: "Inventory (balance sheet, days of COGS)", status: given, value: "about 90 days of COGS by Mar-27 (conflicts with Neg; see flags)", source: "concall: Plan_KEI bullet 8; Neg_KEI bullet 'Inventory Build-Up'"}
  - {item: "Dealer and distributor share of sales", status: given, value: "55% to 60%; no plan to reduce retail mix", source: "concall: Plan_KEI bullet 10"}
  - {item: "EPC EBIT losses", status: given, value: "Rs 5 to 7 Cr for one to two quarters, then closure", source: "concall: Plan_KEI bullet 9"}
  - {item: "Return ratios", status: given, value: "ROE about 19% to 20%; ROCE about 23% to 24% once Sanand is contributing", source: "concall: Plan_KEI bullet 13; Pos_KEI bullet 'Positive Long-Term'"}
  - {item: "Profit growth vs revenue", status: given, value: "operating profit 3% to 4% faster than revenue; PAT 24% to 25% if revenue grows 20%", source: "concall: Plan_KEI bullet 12"}
  - {item: "Export growth", status: given, value: "to grow substantially in coming quarters; order book converts in about 3 to 4 months (no number)", source: "concall: Plan_KEI bullet 1"}
  - {item: "Group (consolidated) figures", status: not_in_this_document, value: null, source: "deck p.11 has consolidated highlights only; no consolidated P&L or balance sheet in pack"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm]
  cross_check: [pe_on_5y_avg_eps, ex_metal_volume_growth]
  not_used: ["pe_ltm alone (flatters at a margin peak)", "ev_per_tonne (rarely disclosed for cables)"]
  reason: "Wires and cables are about 96% of revenue and are a copper and aluminium converter spread; EV/EBITDA is the main measure with growth read beside it."
  follows: "infra/cables_wires note section 4 (EV per tonne replaced by ex-metal volume growth read next to the multiple); ai_dc/cables note adds no DC premium without a DC order figure; no sotp, no segment other than W&C above 5% of revenue"
  needs_input:
    - "ex_metal_volume_growth: not in valuation_inputs, metric not computed by code"
    - "Sanand EHV capacity ramp: revenue and EBITDA contribution not in profile (capex only)"
valuation_inputs:
  - {fact: "Q2 FY27 PAT Rs 262 Cr, H1 FY27 PAT Rs 536 Cr (standalone); FY26 PAT not in pack", period: "Q2 and H1 FY27", base: standalone, source: "deck p.9, p.11"}
  - {fact: "Net cash Rs 413 Cr (gross debt Rs 285 Cr; cash Rs 698 Cr incl. unutilised QIP Rs 168.91 Cr); acceptances Rs 727 Cr; total debt / (cash) Rs 314 Cr", balance_sheet_date: "30-Sep-26", base: standalone, source: "deck p.8"}
  - {fact: "Total equity Rs 3,164.89 Cr (H1 FY27, unaudited) vs Rs 2,799.15 Cr (FY26); total assets Rs 9,619.29 Cr vs Rs 8,955.98 Cr; line labels on deck p.10 are scrambled in extraction, so only totals are used", balance_sheet_date: "H1 FY27 (unaudited) / FY26", base: standalone, source: "deck p.10"}
  - {fact: "Book value per share Rs 753 (from Rs 697); period and share count not stated; implied count (d) 3,164.89 / 753 = 4.20 Cr shares, unverified", balance_sheet_date: "not stated", base: "not stated", source: "concall: Pos_KEI bullet 'Strong Balance Sheet'"}
  - {fact: "Market cap and share count: not in deck or pack", share_count: "not_in_this_document", source: "deck (whole)"}
  - {fact: "Domestic W&C about 84% of Q2 revenue; export W&C about 12%; both above 5% of revenue", base: standalone, source: "deck p.4"}
  - {fact: "Sanand: capex Rs 402 Cr in H1 FY27 and about Rs 200 Cr in H2; about Rs 600 Cr a year for 3 to 4 years; incremental EHV capacity value Rs 1,500 to 1,700 Cr over Rs 700 Cr base", source: "concall: Plan_KEI bullets 2, 3; OverallSummary_KEI"}
  - {fact: "Pending order book approx Rs 5,185 Cr (deck, Oct-26); export order book Rs 991 Cr (concall)", source: "deck p.8; concall: Pos_KEI bullet 'Export Recovery'"}
  - {fact: "Finance cost H1 FY27 Rs 35 Cr vs Rs 29 Cr (H1 FY26) (d) +21%; Q2 FY27 Rs 17 Cr (text on p.8 blank for Q2 figure)", base: standalone, source: "deck p.8, p.9"}
break_signals:
  - {signal: "Q2 FY27 EBITDA margin 10.62% vs 13.04% in Q1 FY27 (d) -2.4 pts QoQ and 11.43% in Q2 FY26 (d) -0.8 pts YoY", source: "deck p.9"}
  - {signal: "Q2 FY27 PAT margin 6.95% vs 7.46% in Q2 FY26 (d) -0.5 pts", source: "deck p.9, p.11"}
  - {signal: "Finance cost up: H1 FY27 Rs 35 Cr vs Rs 29 Cr (d) +21%, against management talk of lower interest costs", source: "deck p.9; concall: Plan_KEI bullet 12"}
  - {signal: "Inventory build-up for Sanand and copper valuation; holding days expected to stay elevated (concall Neg) vs return to about 90 days by Mar-27 (concall Plan)", source: "concall: Neg_KEI bullet 'Inventory Build-Up'; Plan_KEI bullet 8"}
  - {signal: "Exports: Q2 export W&C Rs 455 Cr, +7.3% YoY, H1 +0.9%; concall calls export weaker on war-related disruption", source: "deck p.4, p.5; concall: Neg_KEI bullet 'Export Disruption'"}
  - {signal: "Dealer and distributor share up to 58.79% from 54.12% YoY (d) +4.7 pts; retail mix is rising", source: "deck p.4"}
  - {signal: "Sanand ramp risk: billing run-rate about Rs 200 Cr per month must reach Rs 250 to 300 Cr in Q3 FY27 (management plan) for the FY27 growth target", source: "concall: Plan_KEI bullet 14"}
web_facts: []
flags:
  - {type: guidance_conflict, detail: "Inventory days guidance: roughly 90 days of COGS by Mar-27 (concall Plan_KEI) vs elevated around current levels through Mar-27 (concall Neg_KEI)"}
```

## B. KPI values for KEI (`cycles/2026Q4/data/kpi/kpi_values.csv`, 58 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 3776 | 2726 (Q2 FY26) | 3185 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 377 | 269 (Q2 FY26) | 396 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 10 | 10 (Q2 FY26) | 12 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 25 | 42 (Q2 FY26) | 20 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 17 | 14 (Q2 FY26) | 18 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 31 | 20 (Q2 FY26) | 29 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 353 | 277 (Q2 FY26) | 369 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 262 | 204 (Q2 FY26) | 274 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 27.45 | 21.29 (Q2 FY26) | 28.68 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 110.37 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 253.024 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 717.885 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 1055.76 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 35.0008 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue |  | Q2 FY27 | 3,777 | 2,727 (Q2 FY26; p.9) | 3,185 (Q1 FY27; p.9) |  | Rs Cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | Revenue from operations Q2 FY27, +38.52% YoY; deck p.11 heading says Consolidated but its figures match the standalone P&L; Standalone P and |
| revenue_h1 |  | H1 FY27 | 6,962 | 5,317 (H1 FY26; p.9) |  |  | Rs Cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | Revenue from operations H1 FY27, +30.94% YoY (deck p.3); Standalone P and L table p9 H1FY26; pq not defined for H1 line |
| wc_sale |  | Q2 FY27 | 3,639 | 2,609 (Q2 FY26; p.4) | 3,092 (Q1 FY27; p.4) |  | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | extract | ok | Total wires and cables sale including export; Total Wires and Cables Sale including export row on p4 (labels Q-2 FY 27, Q-1 FY 27, Q-2 FY 26 |
| wc_share_revenue |  | Q2 FY27 | 96.35% | 95.68% (Q2 FY26; p.4) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | extract | ok | W&C share of sale, Q2 FY27 (95.68% prior year); py from p4 text: 96.35 percent in Q2 FY27 as against 95.68 percent in Q2 FY26; Q1 FY27 share |
| dealer_share |  | Q2 FY27 | 58.79% | 54.12% (Q2 FY26; p.4) | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | extract | ok | W&C sale through dealers and distributors; 54.12% prior year; py from p4 text: 58.79 percent of overall sale in Q2 FY27 as against 54.12 per |
| active_dealers |  | 30-Sep-26 | 2146 | not disclosed | not disclosed | not disclosed | count | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | extract | ok | Total active working dealers as on 30.09.2026; Year-ago and prior-quarter active dealer count not printed (p4 gives 2146 at 30.09.2026 only) |
| export_wc_q2 |  | Q2 FY27 | 455 | 425 (Q2 FY26; p.4) | 308 (Q1 FY27; p.4) |  | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | extract | ok | Export wires and cables sale; +7.27% YoY; Export Wires and Cables chart p4 labels Q2 FY26 Q1 FY27 Q2 FY27 with values 425 308 455 |
| ebitda_q2 |  | Q2 FY27 | 401 | 312 (Q2 FY26; p.9) | 415 (Q1 FY27; p.9) |  | Rs Cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | EBITDA Q2 FY27, standalone P&L; Standalone P and L table p9 EBITDA row columns Q2FY26 and Q1FY27 |
| ebitda_margin_q2 |  | Q2 FY27 | 10.62% | 11.43% (Q2 FY26; p.9) | 13.04% (Q1 FY27; p.9) |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | EBITDA margin Q2 FY27 (11.43% prior year); Standalone P and L table p9 EBITDA percent row |
| ebitda_margin_h1 |  | H1 FY27 | 11.73% | 11.46% (H1 FY26; p.9) |  |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | EBITDA margin H1 FY27 (deck p.3 also); Standalone P and L table p9 H1FY26 EBITDA percent; pq not defined for H1 line |
| pat_q2 |  | Q2 FY27 | 262 | 204 (Q2 FY26; p.9) | 274 (Q1 FY27; p.9) |  | Rs Cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | PAT Q2 FY27; +28.96% YoY; 262.45 on deck p.11; Standalone P and L table p9 PAT row columns Q2FY26 and Q1FY27 |
| pat_margin_q2 |  | Q2 FY27 | 6.95% | 7.46% (Q2 FY26; p.9) | 8.61% (Q1 FY27; p.9) |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | PAT margin Q2 FY27 (7.46% prior year); Standalone P and L table p9 PAT percent row |
| finance_cost_h1 |  | H1 FY27 | 34.92 | 28.66 (H1 FY26; p.8) |  |  | Rs Cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-21 | extract | ok | Financial charges H1 FY27 on standalone basis (28.66 prior year); P&L p.9 finance cost row shows 35; py from p8 text: H1 FY27 34.92 Crore as |
| pending_orders |  | Oct-26 | 5,185 | not disclosed | not disclosed | not disclosed | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-21 | extract | ok | Pending order, approx. 5,185 Crore; Year-ago and prior-quarter pending order figure not printed (p8 gives approx 5,185 Crore only); searched |
| export_order_book |  | Oct-26 | 991 | not disclosed | not disclosed | not disclosed | Rs Cr | not stated | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | extract | ok | Pending export order book; about half from the US (call, no page); Year-ago and prior-quarter export order book not printed (991 Crore as of |
| gross_debt |  | 30-Sep-26 | 285 | not disclosed | not disclosed | 186 (31-Mar-2026; p.8) | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-21 | extract | ok | Gross debt; TL+WC 85, channel finance 200; Gross debt at 30.09.2025 and 30.06.2026 not printed; p8 debt table gives 30.09.26 31.03.26 and 31 |
| cash_bank |  | 30-Sep-26 | 698 | not disclosed | not disclosed | 1513 (31-Mar-2026; p.8) | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-21 | extract | ok | Cash and bank balances; footnote says includes unutilised QIP proceeds; Cash and bank at 30.09.2025 and 30.06.2026 not printed; p8 gives 31. |
| net_debt_cash |  | 30-Sep-26 | (413) | not disclosed | not disclosed | (1327) (31-Mar-2026; p.8) | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-21 | extract | ok | Net debt as printed in brackets, meaning net cash; Net debt at 30.09.2025 and 30.06.2026 not printed; p8 gives 31.03.26 only as older column |
| total_debt_cash |  | 30-Sep-26 | 314 | not disclosed | not disclosed | (592) (31-Mar-2026; p.8) | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10-21 | extract | ok | Total debt / (cash) including acceptances (acceptances 727); Total debt or cash at 30.09.2025 and 30.06.2026 not printed; p8 gives 31.03.26  |
| promoter_holding |  | 30-Sep-26 | 35.00% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-21 | extract | ok | Promoter shareholding as on 30.09.2026; Promoter holding at 30.09.2025 and 30.06.2026 not printed (p12 gives 35.00 percent at 30.09.2026 onl |
| sanand_capex_h1 |  | H1 FY27 | 402 | not disclosed |  |  | Rs Cr | not stated | concall/Q2FY27/OverallSummary_KEI_Q2FY27_6ae411a461c4c8ff4b3 | 2026-10-29 | extract | ok | Sanand capex spent in H1 (call); another 200 crore expected in H2; H1 FY26 Sanand capex not printed (concall summary gives 402 Crore spent i |
| sanand_billing |  | Oct-26 | 200 | not disclosed | not disclosed |  | Rs Cr per month | not stated | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | extract | ok | Sanand monthly billing about INR 200 crore 'last month' as printed on call dated 2026-10-29; Year-ago and prior-quarter Sanand billing not p |
| metal_capacity |  | not stated | 1,83,000 | not disclosed | not disclosed | not disclosed | MTPA | not stated | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | extract | ok | Metal-consuming capacity across copper and aluminium, metric tons per annum; Year-ago and prior-quarter metal consuming capacity not printed |
| sales_volume | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-21 | extract | not_disclosed | searched deck and concall: only value growth printed (domestic W&C +45.76%, p.4); Q2 volume growth not stated; forward 18-20% if copper stab |
| mix_institutional_b2c_export | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-21 | extract | not_disclosed | no institutional vs B2C or export share printed; dealer share 58.79% (p.4) is a different split; export sale 455 Rs Cr (p.4) |
| ebitda_margin | yes | Q2 FY27 | 10.62% | 11.43% (Q2 FY26; p.9) | 13.04% (Q1 FY27; p.9) |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | extract | ok | Copied from K09 (EBITDA margin Q2 FY27); call guides around 11% for the year; Same standalone EBITDA percent row as ebitda_margin_q2 on p9 |
| capacity_capex | yes | H1 FY27 | 402 | not disclosed |  |  | Rs Cr | not stated | concall/Q2FY27/OverallSummary_KEI_Q2FY27_6ae411a461c4c8ff4b3 | 2026-10-29 | extract | definition_changed | Sanand capex, printed for H1 FY27 not Q2 FY27; Phase 2 commercial production by end-March 2027 (Plan file, no page); H1 FY26 capex not print |
| working_capital_days | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-21 | extract | not_disclosed | searched deck and concall: no days printed; balance sheet p.10 gives inventories 285.07 and trade receivables 1,333.04 (H1 FY27); days not d |
| dc_ehv_cable_demand | yes | Q2 FY27 | 217 | 172 (Q2 FY26; p.4) | not disclosed |  | Rs Cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.4 | 2026-10-21 | extract | ok | EHV cable sale Q2 FY27, +26.20% YoY; no named DC order value; py from p4 text: EHV cable sale increased to 217 crore in Q2 FY27 from 172 Cro |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27 | more than 25% growth in the current year | current year | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Reaffirmed on call summary too |
| guidance_revenue_cagr_3_to_4_years_longer_term | about 20% CAGR over the next 3 to 4 years | next 3 to 4 years | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | 20% longer-term revenue CAGR also reaffirmed |
| guidance_ebitda_margin | EBITDA margin guidance remains around 11% for the current financial year | current financial year | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Band of 11% to 12% intact over FY27 and FY28 on annualised basis |
| guidance_capex | annual capex of about INR 600 crores | next 3 to 4 years | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Maintenance 100-150 cr; growth 450-500 cr; about 200 cr in rest of FY27 |
| guidance_sanand_phase_2_commercial_production | Phase 2 commercial production for EHV and HT cable at Sanand is scheduled to commence by end-March 2027 | end-March 2027 | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Sales ramp from the September quarter of next year after stabilisation |
| guidance_sanand_incremental_ehv_capacity_value | more than INR 1,500 crores to INR 1,700 crores of incremental EHV capacity value over the existing INR 700 crores base |  | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Sanand incremental EHV capacity value |
| guidance_sanand_monthly_billing | INR 150 crores to INR 200 crores per month (current quarter); INR 250 crores to INR 300 crores per month (third quarter) | current quarter and third quar | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Monthly billing targets; billing about INR 200 crore last month |
| guidance_inventory_balance_sheet_days_of_cogs | balance-sheet inventory is expected to return to roughly 90 days of COGS by March 2027 | by March 2027 | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Neg file: holding days expected to stay elevated through March 2027 |
| guidance_dealer_and_distributor_share_of_sales | Dealer/distributor contribution is expected to remain in the 55% to 60% range |  | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | No plan to reduce retail mix; dealer network around 2,100 |
| guidance_epc_ebit_losses | EBIT losses of roughly INR 5 crore to INR 7 crore | next one to two quarters | concall/Q2FY27/Neg_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | EPC exit; losses end after closure work |
| guidance_return_ratios | ROE and ROCE are expected to return toward historical levels of about 19% to 20% and 23% to 24% | once Sanand is completed | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Return-ratio path as printed |
| guidance_profit_growth_vs_revenue | operating profit is expected to grow at least 3% to 4% faster than revenue | next 4 to 5 years | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | For a 20% topline path; PAT projected to rise 24% to 25% if revenue grows 20% |
| guidance_export_growth | Export sales are expected to grow substantially in coming quarters | coming quarters | concall/Q2FY27/Plan_KEI_Q2FY27_6ae411a461c4c8ff4b325daa.json | 2026-10-29 | ok | Export order book Rs 991 cr, about half from the US |
| guidance_group_consolidated_figures | not given |  |  | 2026-10-21 | not_disclosed | searched deck and concall: no consolidated P&L or balance sheet; deck p.11 is headed Consolidated but carries standalone figures |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['ev_ebitda_ttm']; cross-check: ['pe_on_5y_avg_eps', 'ex_metal_volume_growth']; not used: ['pe_ltm alone (flatters at a margin peak)', 'ev_per_tonne (rarely disclosed for cables)']
- reason: Wires and cables are about 96% of revenue and are a copper and aluminium converter spread; EV/EBITDA is the main measure with growth read beside it.; follows: infra/cables_wires note section 4 (EV per tonne replaced by ex-metal volume growth read next to the multiple); ai_dc/cables note adds no DC premium without a DC order figure; no sotp, no segment other than W&C above 5% of revenue; needs input: ['ex_metal_volume_growth: not in valuation_inputs, metric not computed by code', 'Sanand EHV capacity ramp: revenue and EBITDA contribution not in profile (capex only)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 36058.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -1279.1 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 717.88 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1475.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/KEI/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 34779.3 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 23.58 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 34.1539 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 57.22 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 65.8873 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.675 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 65.8873 (DB freeze 2026-12-04) |
| pb | 5.4102 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.12 | % | ok | screener | stocks/KEI/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 36,058 cr; rank (trading universe) 253; GICS Electrical Components & Equipment; last results 2026-10-21.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 5,727 cr | 533 cr | 9.3 | 376 cr | 41.24 | 19.2 | 0.17 | 229 cr | 169 cr |
| 2023 | 6,912 cr | 650 cr | 9.4 | 477 cr | 52.40 | 20.2 | 0.06 | 514 cr | 416 cr |
| 2024 | 8,104 cr | 776 cr | 9.6 | 581 cr | 64.31 | 20.2 | 0.05 | 611 cr | 210 cr |
| 2025 | 9,736 cr | 921 cr | 9.5 | 696 cr | 75.50 | 15.6 | 0.04 | -32 cr | -730 cr |
| 2026 | 11,748 cr | 1,138 cr | 9.7 | 918 cr | 95.98 | 14.8 | 0.04 | 840 cr | -414 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,056 cr; 1y / 3y TTM NI CAGR 33.537 / 25.960; quality comment: valid data
- Net cash Rs 1,279 cr at 31-Mar-26 (total debt 253 - cash 1,532, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 718 cr at 30-Sep-26; gross debt FY21 333, FY22 355, FY23 162, FY24 166, FY25 217, FY26 253. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.41; P/E 34.2; fwd P/E 1y / 2y 31.3 / 27.4
- Estimates: FY1 revenue growth 24.450; FY1 / FY2 EPS growth 9.180 / 24.779
- Price: close 3,770.00; change 1m / 3m / 6m / 1y 0.0% / -29.5% / -27.8% / -9.1%; distance from 52-week high -36.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 35.00% (0.00 pp), MF 23.00% (0.48 pp), FII 26.14% (-1.18 pp), pledged n/a%
- Street: 23 recommendations, buy ratio 0.826086956521739 (3m ago 0.458333333333333)
- Quant percentiles: quality 43.1718, STG 81.6294, LTG 56.7608, value 59.2375, RS 1y 35.625, momentum 5.0445; bottom-quintile: momentum [cutoff: 0.70165, got: 0.5017], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0413 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.1522 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 22.9952 | >= 2.5 |
| default probability (SDP) | 0.0322 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       change_3m [cutoff: -0.17797, got: -0.2951], change_6m [cutoff: -0.21094, got: -0.2781], 52wk_dist [cutoff: -0.3603, got: -0.3609], momentum_score [cutoff: 0.70165, got: 0.5017], .
Liquidity: avg Rs 241.9233 cr/day; % days 96.6102; one-mil % 0.0413; max 0.1522.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/KEI/quarterly.csv` <- https://www.screener.in/company/KEI/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2284.0 | 17.0 | 225.0 | 10.0 | 13.0 | 208.0 | 155.0 | 17.15 |
| Dec 2024 | 2472.0 | 20.0 | 246.0 | 10.0 | 9.0 | 221.0 | 165.0 | 17.25 |
| Mar 2025 | 2915.0 | 25.0 | 301.0 | 10.0 | 37.0 | 305.0 | 227.0 | 23.71 |
| Jun 2025 | 2590.0 | 25.0 | 258.0 | 10.0 | 40.0 | 263.0 | 196.0 | 20.49 |
| Sep 2025 | 2726.0 | 19.0 | 269.0 | 10.0 | 42.0 | 277.0 | 204.0 | 21.29 |
| Dec 2025 | 2955.0 | 20.0 | 320.0 | 11.0 | 34.0 | 315.0 | 235.0 | 24.57 |
| Mar 2026 | 3476.0 | 19.0 | 382.0 | 11.0 | 43.0 | 377.0 | 284.0 | 29.74 |
| Jun 2026 | 3185.0 | 23.0 | 396.0 | 12.0 | 20.0 | 369.0 | 274.0 | 28.68 |
| Sep 2026 | 3776.0 | 39.0 | 377.0 | 10.0 | 25.0 | 353.0 | 262.0 | 27.45 |

## 3. Return since the last rebalance

- infra: -16.7% (2026-09-16 -> 2026-12-03); vs benchmark -23.4 pp; contribution -1.0 pp; sub-sector -20.8 pp; stock-specific -2.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -17.8% (2026-09-17 -> 2026-12-03); vs benchmark -24.0 pp; contribution -1.45 pp; sub-sector -14.3 pp; stock-specific -9.7 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/KEI/Q2FY27/`)

Call: 2026-10-29; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87337.pdf

**Summary**

Management struck a broadly upbeat but disciplined tone, saying the business is growing strongly while it continues to invest heavily for the next leg of expansion. Net sales rose 38.5% year on year to INR 3,776 crores in Q2 FY27, with wire and cable sales up 39.5%, and operating margin stayed broadly stable at 9.97% even as PAT margin eased slightly. For the first half, growth remained around 31% to 32%, and EBITDA margin reached about 11%, in line with prior guidance. Management emphasized that Sanand is the main capex focus, with INR 402 crores spent in H1 and another INR 200 crores expected in the second half, while utilization is still ramping across key segments. They also highlighted a strong INR 991 crores export order book, about half from the U.S., and said export growth should accelerate as short-cycle orders convert. Near term, management reaffirmed more than 25% revenue growth for the year and EBITDA margin guidance of 11% to 12%, with margins expected to improve as Sanand ramps and operating leverage builds.

**Positives**

- **Strong Revenue and Profit Growth Momentum**: The company delivered robust year-on-year growth in both the top line and earnings, supported primarily by its core wire and cable business. Q2 FY27 net sales rose to INR 3,776 crores, up 38.5% year on year, while EBITDA increased to INR 401 crores and profit after tax also grew meaningfully. First-half performance remained similarly strong, with net sales reaching INR 6,961 crores and wire and cable sales up about 31% to 32% year on year, showing that growth was sustained beyond a single quarter and reflecting continued demand and operating resilience.
- **Healthy Domestic Demand and Expanding Core Business Mix**: Domestic demand remained the main growth engine, with domestic wire and cable sales rising 46% in Q2 to INR 3,184 crores and 38% in the first half. The company also benefited from strength in adjacent segments such as extra high-voltage cables, which grew sharply year on year, while its retail dealer-distributor channel has become more important over time, rising from 40% to 59% of sales contribution over five years. This points to both stronger underlying demand and a more productive distribution network supporting the core business.
- **Export Recovery and Strong Overseas Order Visibility**: Exports showed steady improvement and, more importantly, a very strong forward pipeline. Export sales rose in the quarter to INR 493 crores, and management highlighted a robust overseas order book, especially in the United States, with expectations for substantially stronger export growth in coming quarters. The export order book was described as very healthy at around INR 991 crores, with the U.S. contributing nearly half, indicating clear demand visibility and a favorable near-term opportunity for the international business.
- **Margin Resilience and Gradual Profitability Expansion**: Operating profitability remained resilient despite growth and mix changes, with operating margin broadly stable around 10% to 11% and EBITDA margin improving to 11.09% in the first half. Management emphasized that margins have improved gradually over time and expects further uplift as scale benefits, a better retail and export mix, and higher utilization flow through. The company has also guided toward a stepwise margin improvement path over the next two financial years, reinforcing the view that profitability should trend higher as operations scale.
- **Sanand Expansion as a Major Future Growth Driver**: The Sanand project is a significant capacity-building initiative that should support the next phase of growth. Management expects Phase 2 commercial production for extra high-voltage and HT cables to begin by end-March 2027, with the new facility adding an estimated INR 1,500 crores to INR 1,700 crores of incremental EHV capacity value over the existing base. Monthly billing has already reached about INR 200 crores and is targeted to rise further, while peak revenue contribution is still expected in FY28 to FY29, suggesting a meaningful multi-year growth runway.
- **Strong Balance Sheet and Internal Funding Capacity**: The company’s financial position remains supportive of expansion, with book value per share increasing to INR 753 from INR 697 and cash and bank balances at INR 698 crores, including proceeds from the QIP. Management also reiterated that the business remains debt-free and that growth is being funded through operating cash generation and available working capital. This strengthens flexibility for ongoing capex, including the large Sanand program and other growth investments.
- **Positive Long-Term Growth and Return Outlook**: Management is constructive on the medium- to long-term outlook, targeting 25%+ revenue growth in the near term and roughly 20% CAGR over the longer term, supported by strong demand across multiple end markets. The company believes profit growth can outpace revenue growth, with operating profit and PAT expected to grow several percentage points faster than sales due to operating leverage, lower interest costs, and scale economies. Return ratios are also expected to recover toward historical levels of around 19% to 20% ROE and 23% to 24% ROCE as the Sanand project is completed and begins contributing fully.
- **Broad-Based Demand Across End Markets**: Demand visibility remains strong across a wide range of end markets, including data centers, power transmission and distribution, renewable energy, thermal power, EV infrastructure, railways, metros, urban infrastructure, and large industrial projects. Management also pointed to resilient housing and commercial demand, as well as active project execution across both private and government sectors. This diversified demand backdrop supports confidence that growth can continue even if one segment temporarily softens.

**Negatives**

- **Near-Term Margin Pressure and Profitability Compression**: The company is facing short-term pressure on profitability, with management indicating that competition is likely to keep EBITDA margins around 11% in the current year despite expectations for gradual improvement later. The context also points to a quarter-on-quarter margin decline even though prior operating levers such as efficiencies, higher EHV mix, and retail contribution were still present, suggesting that pricing pressure or operating cost dynamics are offsetting some of the expected benefits. While margin expansion is expected over time as new capacity ramps up, the immediate outlook remains subdued.
- **Export Disruption and Sluggish Near-Term Overseas Revenue**: Export performance has been weaker in the near term, with revenue broadly flat and slightly lower year over year in the reported period. Management attributed the softness to war-related disruption, indicating that geopolitical conditions are adversely affecting overseas sales momentum. Although the export order book remains strong, the current period shows that external conflict and trade disruption are delaying revenue conversion and creating a temporary drag on growth.
- **Inventory Build-Up and Working Capital Strain from Expansion**: Inventory rose materially as the company stocked the new Sanand plant and absorbed higher copper-price-related valuation changes at the existing facility, highlighting pressure on working capital during the capacity expansion phase. Management expects inventory to normalize only gradually, while holding days are projected to remain elevated around current levels through March 2027. This suggests that growth is still constrained by capital intensity and that the expansion is tying up cash before the new capacity fully contributes to sales.
- **EPC Wind-Down and Residual Losses**: The EPC business is being phased out, and it is contributing only a minimal revenue share while still generating small operating losses. Management expects EBIT losses of roughly INR 5 crore to INR 7 crore for the next one to two quarters as remaining closure work is completed, indicating that the segment will continue to weigh on results in the near term before fully shutting down. The issue is not a new growth opportunity but the final cost of exiting a business line that is no longer strategic.

**Plans / guidance**

- Export sales are expected to grow substantially in coming quarters, supported by a strong overseas order book, particularly in the United States; the company also expects exports to continue improving as the pending export order book of INR 991 crores, with about half from the U.S., turns over within roughly 3 to 4 months.
- Management expects to spend around INR 200 crores in the remaining six months of FY26-27 and reiterated annual capex of about INR 600 crores for the next 3 to 4 years, including maintenance capex of INR 100 crores to INR 150 crores and infill/growth capex of INR 450 crores to INR 500 crores over the next 4 to 5 years.
- Phase 2 commercial production for EHV and HT cable at Sanand is scheduled to commence by end-March 2027, after which the facility is expected to ramp gradually; the plant is expected to add more than INR 1,500 crores to INR 1,700 crores of incremental EHV capacity value over the existing INR 700 crores base, with sales beginning to ramp from the September quarter of next year after about three months of stabilization and approvals.
- Management expects utilization to rise progressively in the coming months and believes existing house wire capacity is sufficient for the next 2 to 3 years, while total metal-consuming capacity across copper and aluminum is approximately 1,83,000 metric tons per annum.
- The company is targeting more than 25% growth in the current year and about 20% CAGR over the next 3 to 4 years, with management also reaffirming a 20% future revenue CAGR over the longer term; if copper prices stay stable, volume growth is expected to be roughly 18% to 20%, and could be higher if copper prices decline.
- EBITDA margin guidance remains around 11% for the current financial year, with management expecting a gradual move toward 11% to 12% as Sanand ramps up, export mix improves, and operating leverage increases; the earlier 11% to 12% band remains intact on an annualized basis over FY27 and FY28.
- Management said the outlook remains resilient despite competition, copper price volatility, and broader geopolitical, environmental, and political conditions, and it continues to expect export momentum to strengthen further in coming quarters.
- Inventory days are expected to come down from here, inventory should normalize by year-end, and balance-sheet inventory is expected to return to roughly 90 days of COGS by March 2027, with the holding level staying broadly stable as sales rise.
- The EPC business is being phased out, with small EBIT losses of roughly INR 5 crores to INR 7 crores likely to continue for the next one to two quarters before disappearing.
- Dealer/distributor contribution is expected to remain in the 55% to 60% range, and management does not plan to reduce the retail mix; the dealer network is still being actively managed around the 2,100 level.
- Management continues to see a very large Indian market opportunity, saying penetration could potentially double over the next 5 to 10 years, and reaffirmed Sanand peak revenue guidance for FY28-29 with asset turns expected to be above 3x but below 4x.
- For a 20% topline growth trajectory over the next 4 to 5 years, operating profit is expected to grow at least 3% to 4% faster than revenue, while PAT is projected to rise 24% to 25% if revenue grows 20%, supported by lower interest costs, taxes, operating leverage, and economies of scale.
- ROE and ROCE are expected to return toward historical levels of about 19% to 20% and 23% to 24%, respectively, once Sanand is completed and contributing to revenue.
- Sanand monthly billing was about INR 200 crores last month, with management targeting INR 150 crores to INR 200 crores per month in the current quarter and INR 250 crores to INR 300 crores per month in the third quarter.

**Delivered this quarter (executed actions)**

- KEI Industries filed and disseminated the transcript of its analyst/investor call for Q2 FY27, covering unaudited standalone and consolidated results for the quarter ended September 30, 2026, and made the transcript available on its website.
- In Q2 FY27, net sales increased 38.52% year on year to INR 3,776 crores, with wire and cable sales up 39.5% and operating margin at 9.97% versus 9.88% in the prior-year quarter.
- EBITDA rose to INR 401 crores from INR 311 crores, up 28.69%, with EBITDA margin at 10.62% of net sales.
- Profit after tax increased 28.96% to INR 262.45 crores, although PAT margin declined to 6.95% from 7.46% a year earlier.
- Domestic wire and cable sales reached INR 3,184 crores, up 46% year on year, while EHV sales increased to INR 217 crores from INR 172 crores, EPC sales were broadly flat at INR 46 crores versus INR 47 crores, and stainless steel wire sales rose to INR 61 crores from INR 53 crores.
- For H1 FY27, net sales reached INR 6,961 crores, up almost 31%, while wire and cable sales rose 32% year on year.
- H1 profitability improved meaningfully, with operating margin at 11.09%, EBITDA margin at 11.73% versus 11.46% last year, EBITDA growth of 34%, and PAT of INR 536.59 crores, up 34.4%.
- H1 domestic wire and cable sales grew 38%, export sales were INR 834 crores versus INR 846 crores last year, and extra high-voltage cable sales increased to INR 403 crores from INR 298 crores.
- The company had 2,146 active working dealers as of September 30, and retail dealer/distributor sales contribution increased from 40% five years ago to 59% currently, while the dealer/distributor base was maintained around 2,100 through closures of weaker outlets and addition of new partners.
- The order book stood at INR 4,927 crores in Wire and Cable and INR 258 crores in EPC, including about INR 991 crores of export orders, with exports described as replenished monthly and expected to clear within 3 to 4 months.
- The export order book of INR 991 crores was split across the Middle East, Australia, and the U.S., with America contributing almost 50% of the total and management describing U.S. demand as very strong.
- Book value per equity share increased to INR 753 from INR 697 as of March 31, 2026, while cash and bank balances stood at INR 698 crores, including INR 169 crores from the QIP.
- The company incurred INR 402 crores of capex in H1 FY26-27, including INR 333 crores in the quarter and INR 402 crores at Sanand in H1, bringing cumulative Sanand capex to INR 1,876 crores as of September 30, 2026.
- Inventory increased during the period mainly because the new Sanand plant was being stocked as capacity ramped up, with an additional impact from copper-price-driven valuation changes at the existing factory.
- Working capital rose because inventory increased during the ramp-up of new capacity, while debtor levels had already improved and creditor levels were not expanded since the company had cash on hand.
- The company used available cash instead of increasing creditors, which helped save interest cost, and reiterated that it operates as a debt-free business.
- Pricing was passed through through a natural hedge structure, with old orders fulfilled from old inventory, new contracts priced at prevailing market rates, and retail prices revised twice a month based on metal movements.
- Management said the company has already exceeded its earlier 20% growth guidance, with first-half growth of 30%, and EBITDA margin improved from about 10.5% to 11% due to economies of scale, a better retail and export mix, and available capacity.
- Management noted that half-year operating margin and EBITDA margin at about 11% were a better reflection of the business than quarterly swings, with the 11% level compared against a historical 5-year range of roughly 10.27% to 11%.
- The EPC segment is being wound down, with only residual closure work remaining, revenue contribution at about 1% to 1.5%, and expected EBIT losses of INR 5 crores to INR 7 crores for the next one or two quarters.
- ... more in `stocks/KEI/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a strong quarter marked by broad-based growth, with net sales up 23% year over year to INR3,185 crores as EBITDA rose 39.5% to INR415 crores and PAT increased 40% to INR274 crores. The improvement was attributed to a better product mix, higher retail and export contribution, and operating leverage, which lifted operating margin to 12.43% and moved the company beyond its earlier sub-11% level, with 11% to 12% now expected as the operating range. At the same time, management acknowledged that exports were temporarily affected by delayed Middle East orders and U.S. customs duty issues, though shipments have resumed and recovery is expected to continue in line with prior guidance. The call also focused on growth investments, including the Sanand ramp-up, where Phase 1 is about 50% utilised and inventory has risen as capacity comes online, alongside the INR700 crore Salarpur project. Management emphasised disciplined pricing, a stronger retail mix, and a debt-free, conservative capital approach, while still expecting full-year revenue growth above 25% and long-term growth of more than 20% CAGR.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: capital goods / electrical equipment (wires & cables)

**MGS (management narrative): 8** (previous 8)
- Delivered Q2 FY27 net sales of INR 3,776 crores, up 38.5% YoY; H1 growth ~31% with EBITDA margin ~11%, evidencing momentum already delivered
- Order book disclosed at INR 4,927 crores (Wire & Cable) plus INR 258 crores (EPC), including INR 991 crores of export orders with ~50% from the U.S. and 3–4 month conversion visibility
- Sanand ramp underway with cumulative capex at INR 1,876 crores and monthly billing around INR 200 crores, targeting INR 250–300 crores/month next quarter
- Management reaffirmed >25% revenue growth for the year and 11–12% EBITDA margin guidance, with operating leverage improvement as Sanand utilization rises
- Strengthened go-to-market: retail dealer/distributor mix increased to 59% of sales and active dealers at 2,146, supporting sustained volume growth
- Balance sheet supports growth — debt-free with INR 698 crores cash, enabling internally funded capex of ~INR 600 crores annually over next 3–4 years

**RSS (risks from the call): 8** (previous 8)
- Near-term margin pressure acknowledged: EBITDA margin guided around 11% for the year due to competition, despite mix/scale levers
- Exports softer near term (H1 export sales INR 834 crores vs INR 846 crores YoY) attributed to war-related disruption
- Inventory and working capital elevated due to Sanand stocking and copper valuation effects; normalization targeted only by March 2027
- EPC wind-down to continue incurring small EBIT losses (INR 5–7 crores) for the next 1–2 quarters
- Mitigations articulated: strong export order book of INR 991 crores with 3–4 month turnover, pricing pass-through via natural hedge and bi-monthly retail price resets
- Financial risk contained by debt-free status and INR 698 crores cash, reducing balance-sheet stress during the ramp

**BOS (brokers' opinion): 8** (previous 9)
- Central, company-specific catalyst: Sanand Phase II (EHV/HT) slated to commence commercial production by Mar'27, with MOFS estimating incremental peak revenue potential of INR 15–17b
- Execution milestones with dates/conditions: management guides >25% FY27 revenue growth and ~11% EBITDA margin; brokers cite Sanand utilization ramp and Q3FY27 monthly run-rate as triggers for margin recovery to ~11–12%
- Order-book backed visibility: pending order book of ~INR 51.8–51.9b, including INR 9.9b exports, with PL noting export orders expected to be executed over the next 3–4 months
- Cross-broker corroboration on the same thesis: PL, MOFS and Nuvama all anchor upside to Sanand ramp-up, EHV contribution and C&W margin improvement alongside export traction
- Buy ratings with material upside: PL Buy TP INR 5,961 (35x Sep'28E), MOFS Buy TP INR 5,180 (40x FY28E), Nuvama Buy TP INR 5,580 vs CMP ~INR 3,880–4,240, signaling conviction despite near-term execution caveats

**BRS (brokers' risks): 7** (previous 7)
- Most material broker-flagged risk: Sanand ramp-up execution — PL warns utilization may remain below target, impeding margin recovery; MOFS flags timely commissioning/stabilization as key
- Working-capital/inventory strain tied to the new plant: PL highlights inventory build and potential cash-flow pressure; Nuvama reports working capital at 108 days (+16 days) on higher inventories
- EPC drag persists: MOFS expects residual EPC losses (INR 50–70m/quarter) and Nuvama reports a -INR 89m EPC loss in the quarter, weighing on consolidated profitability
- Export concentration: PL/MOFS note large US share in export orders, raising demand/execution sensitivity
- Valuation/execution sensitivity acknowledged by brokers: MOFS cut TP to INR 5,180 and cautions that any slippage in C&W margins or Sanand ramp would pressure the implied multiple and returns

**NPS (news positives): 7** (previous 8)
- 2026-10-22: Positive analyst coverage — Jefferies India maintained Buy with a ₹6,150 PT (45–58% implied upside); median PT from 23 brokers at ₹5,821; analysts project 19%+ medium-term EPS CAGR; management updated FY27E guidance to ~25% revenue growth and ~11% margin
- 2026-10-22: Strategic expansion detail — KEI is one of only two domestic players in EHV cables; capacity expansion at Sanand to commence in phases from Dec-2025; positioned to benefit from a projected 2.6x rise in power transmission capex (FY26E–30E); order book ₹5,185 crore
- 2026-10-22: Broad-based growth drivers — domestic W&C revenue up 46% YoY, exports up 7% YoY; retail mix rose to 59% with 2,146 dealers, supporting sustained growth
- 2026-10-08: Favourable tax outcome — tax demand reduced to ₹22.3 million, a company-specific positive resolution

**NNS (news negatives): 5** (previous 5)
- 2026-10-22: Stock fell 10–11.5% to a nine‑month/near 52‑week low on heavy volumes after Q2 FY27, driven by margins below expectations in cables & wires despite strong YoY growth; EBITDA margin reported ~10–10.62%
- 2026-09-11: Jefferies cut price target citing increasing competition concerns — a company‑specific headwind to future profitability
- 2026-10-22: Additional Q2 commentary highlighted margin contraction/being below estimates as the key worry even as revenue/PAT grew and order book stood at ₹5,185 crore, reinforcing that the miss (not sector noise) drove the negative move

## 6. Broker reports (S3 `aiBrokerReport_output/KEI/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Nuvama Institutional Equities, 2026-10-21** (Q2FY27): Buy; TP 5580 (previous None); CMP 4240  [`Main_KEI_Q2FY27_032788f039ccd95ec3c26ceb.json`]

Thesis: KEI delivered a strong quarter with headline revenue, EBITDA and PAT growth (39%/40%/29% YoY) driven by robust domestic Cables & Wires demand and improving dealer/distributor traction. However, margins missed consensus largely due to an EPC segment loss (reported as -89mn versus a 41mn estimate) and lower-than-expected C&W margin (11.3% versus 12.0% estimate), while working capital days rose on higher inventories. The stock carries a BUY rating with a 12-month price target of INR5,580 versus a CMP of INR4,240, so the thesis is predicated on margin recovery in C&W and elimination of EPC project losses. If C&W margin expansion or EPC profitability does not materialise, the upside embedded in the target price will be at risk and estimates will need downward revision.

Catalysts: Conversion of the pending order book into revenue; Recovery or expansion of C&W margins toward management/estimate levels; Resolution of EPC project losses and return to positive project-level EBIT; Sustained domestic dealer/distributor-led volume growth; Clarifications from the upcoming concall that could lead to a TP revision

Risks: Continued EPC project losses reducing consolidated profitability; Compression in Cables & Wires margins due to adverse product mix; Rising inventories and higher working-capital days weakening operating cash flow; Raw-material cost inflation that can erode gross margins; Execution risk in converting the pending order book into profitable revenue

**PL Capital (Prabhudas Lilladher), 2026-10-22** (Q2FY27): Buy; TP 5961 (previous 5961); CMP 3873  [`Main_KEI_Q2FY27_0e031e6ccf39e45c949c4804.json`]

Thesis: The call is predicated on margin recovery driven by ramp-up at the Sanand facility (management expects margins to reach c.11–12% as utilization improves) and an acceleration in exports supported by a large overseas order book. Management has reiterated aggressive growth guidance for FY27 and a medium-term revenue CAGR target, while Phase II EHV/HT capacity at Sanand is scheduled to commence commercial production by Mar'27 to lift volumes. The analyst view relies on timely execution of Sanand ramp-up and order-book conversion; the maintained TP of INR 5,961 (valuing the stock at 35x Sep'28E earnings) assumes these operational levers deliver the expected margin and revenue uplift.

Catalysts: Sanand utilization ramping up toward targeted levels, enabling margin expansion to c.11–12%; Phase II of EHV and HT cable manufacturing at Sanand commencing commercial production by Mar'27; Acceleration in exports driven by a sizeable overseas order book; Management execution of FY27 revenue growth guidance (>25%) and medium-term CAGR target

Risks: Sanand ramp-up execution risk — Sanand utilization may remain below targeted levels, preventing margin recovery; Inventory build tied to Sanand ramp-up (company states inventory increased due to ramp-up); Order-book execution risk — export order-book concentration and timing may delay revenue conversion; Capex execution and timing risk for Phase II EHV/HT facility starting by Mar'27; Working-capital pressure from higher inventories could strain cash flows if collections weaken; Geographic concentration in export markets (large share from US) could expose revenue to demand shifts

**Motilal Oswal Financial Services, 2026-10-22** (Q2FY27): Buy; TP 5180 (previous 5670); CMP 3880  [`Main_KEI_Q2FY27_26b1a319c2f3bc0aea5a56d0.json`]

Thesis: KEI delivered strong top-line and EBITDA growth in the quarter, driven primarily by the cables & wires (C&W) segment and an expanding export mix, while PAT expanded led by higher operating profit. Sanand capacity addition (including Phase II) is the central growth lever, providing incremental revenue potential from extra-high-voltage (EHV) / high-tension (HT) cables and supporting management guidance for higher annualized margins. The company is also supported by a healthy pending order book, including export orders, which underpins near-term revenue visibility. The analyst view values the stock on forward earnings multiple expansion; the call is dependent on timely commissioning and ramp-up of Sanand and conversion of the pending order book into revenue.

Catalysts: Commercial ramp-up and commissioning of Sanand Phase II (EHV/HT) and subsequent stabilization of EHV cable sales.; Sustained strong demand and order conversion in the C&W segment including export growth.; Improvement in capacity utilisation at the Sanand facility and consequent margin expansion toward management guidance.; Reduction in inventory levels as the new facility stabilises, improving working capital and cash flow.; Successful wind-down of EPC legacy projects with elimination of residual losses.

Risks: Sustainability of margin improvement amid competitive intensity and timely execution and ramp-up of capacity (Sanand) remains a key monitorable.; Inventory build-up attributable to commissioning and initial stocking at Sanand could pressure near-term margins and working capital.; Concentration risk in export orders, with the US accounting for a large share of export demand.; EPC business residual losses as legacy projects wind down could continue to weigh on profitability for a few quarters.; Short revenue visibility from a pending order book implies earnings rely on steady new order inflows and execution.

Q1FY27 reports (for TP changes): Motilal Oswal: Buy TP 6630; PL Capital (Prabhudas Lilladher): Accumulate TP 6001; JM Financial Institutional Securities Limited: Buy TP 5800

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/KEI/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-22 [Q2 FY27 Financial Performance and Market Reaction; +0.0/-0.8]: KEI Industries' stock plunged 10-11.5% to a nine-month/near 52-week low following its Q2 FY27 results. This significant drop was primarily attributed to lower-than-expected operating profit margins, particularly in the cables and wires business, despite strong year-on-year revenue growth of 38.5% (to ₹3,776 crore), EBITDA growth of 39.8% (to ₹377 crore), and PAT growth of 29% (to ₹262 crore). The 
- 2026-10-22 [Positive Analyst Outlook and Growth Projections; +0.9/-0.0]: Despite the recent stock decline, multiple brokerage firms, including Motilal Oswal and Jefferies India, maintain a 'Buy' rating on KEI Industries. Jefferies India is particularly bullish, setting a price target of ₹6,150, implying a 45-58% upside, based on their Q2 EBITDA and sales beating their estimates. The median price target from 23 brokerage firms is ₹5,821. Analysts are confident in a 19%+
- 2026-10-22 [Strategic Growth Drivers and Business Expansion; +0.9/-0.0]: KEI Industries is pursuing several growth avenues. Revenue growth is broad-based, with domestic W&C revenue up 46% and exports up 7% YoY. The retail segment's contribution to sales increased to 59%, supported by an expanding dealership network (2,146 dealers). The company is well-positioned to benefit from a projected 2.6x increase in power transmission capex between FY26E-30E, particularly in the
- 2026-10-22 [Operational Risks and Risk Mitigation Strategies; +0.3/-0.3]: KEI Industries faces potential competition in the retail segment from new entrants like UltraTech Cement's cables & wires brand, and a general downside risk from sharp pricing competition. However, the company has strategies to mitigate these. It can offset potential retail market share loss through increased domestic power transmission cable sales and exports. Despite being raw material intensive
- 2026-10-21 [Q2 FY24 Financial Results; +0.0/-0.0]: KEI Industries Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 37.76 billion rupees and a consolidated profit of 2.62 billion rupees for the quarter.
- 2026-10-08 [Tax Demand Reduction; +0.8/-0.1]: KEI Industries Ltd announced that the tax authority has reduced its tax demand to 22.3 million rupees. This indicates a favorable resolution regarding a tax liability for the company.
- 2026-10-05 [Analyst Stock Recommendation; +0.9/-0.0]: Vaishali Parekh, Vice President - Technical Research at Prabhudas Lilladher, has recommended KEI Industries as a stock to buy. The recommendation specifies a buy price of Rs. 4612, a target price of Rs. 4800, and a stop-loss at Rs. 4500.

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

KEI is running a funded, on-guidance capacity ramp into a market that just acquired a deep-pocketed new entrant, and the street is stepping back rather than leaning in. Q1 FY27 net sales rose 23% YoY to Rs 3,185 cr, EBITDA 39.5% to Rs 415 cr and PAT 40% to Rs 274 cr; operating margin at 12.43% let management raise the forward band to 11%-12% from sub-11%. Pending orders are Rs 4,292 cr (Rs 793 cr EHV, Rs 2,400 cr domestic cable, Rs 822 cr exports), Sanand Phase 1 is at 72% utilisation guided to Rs 1,500-2,000 cr this year and ~Rs 4,000 cr next against ~Rs 6,000 cr potential, full-year growth is guided above 25%, and the board cleared a Rs 700 cr Salarpur unit on 3 August alongside Rs 600-700 cr annual capex. The print itself was well received - up 7.8% to Rs 5,414 on 4 August on 4.3x average volume, the best day in six months. Against that: exports fell to Rs 341 cr from Rs 375 cr with volumes down 7%-8% on Iran war non-execution and US customs duty, EPC halved to Rs 43 cr from Rs 61 cr, and on 1 September UltraTech started commercial production at a Gujarat wires and cables plant, taking 6.1% off the stock that day. Management's risk framing - no legal or regulatory issues, debt-free with Rs 1,054 cr cash, recent reaction appears to reflect a reassessment of how quickly and aggressively it will compete. AA+/A1+ maintained - does not engage the competitive entry at all, and the 11%-12% guidance sits against a full-year operating margin stuck in a 9.3%-9.7% band every year since 2022. Motilal (Buy, TP Rs 6,630 at 45x FY28E), JM (Buy, TP Rs 5,800) and PL (Accumulate, TP Rs 6,001) hang the case on one dependency, Sanand and EHV commissioning by March 2027, and all three flag negative free cash flow until capex normalises. The coverage line circulating with the results - 24 analysts at buy, median target Rs 5,319 - is wrong both ways: consensus is 11 of 24 at buy against 12 holds and one sell, down from 54.5% buy three months ago, and Rs 5,319 was a Q4 FY26 Hold target. At 43.9x trailing against a 30.2x median and 37.8x forward, with the stock down 10.0% over a year and 9.7% YTD despite being up 10.9% in three months, the premium is being paid for a ramp not yet visible in margin or cash. Hold - add when a full quarter prints operating margin above 11% and free cash flow turns after two negative years.

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **C&W volume growth** (`sales_volume`, shared; infra / cables_wires): volume growth (not just value; copper inflates value). row in B:  as printed (Q2 FY27, not_disclosed)
- **Mix** (`mix_institutional_b2c_export`, shared; infra / cables_wires): institutional vs B2C; export share. row in B:  as printed (Q2 FY27, not_disclosed)
- **EBITDA margin** (`ebitda_margin`, shared; infra / cables_wires): vs guided band. row in B: 10.62% % (Q2 FY27, ok)
- **Capacity and capex** (`capacity_capex`, shared; infra / cables_wires): capacity added on schedule; utilisation. row in B: 402 Rs Cr (H1 FY27, definition_changed)
- **Working capital** (`working_capital_days`, shared; infra / cables_wires): debtor and inventory days. row in B:  as printed (Q2 FY27, not_disclosed)
- **DC orders / EHV and specialty cable demand** (`dc_ehv_cable_demand`, shared; ai_dc / cables): named DC orders; EHV share. row in B: 217 Rs Cr (Q2 FY27, ok)
- **C&W volume growth** (`sales_volume`, shared; ai_dc / cables): as in Infra. row in B:  as printed (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

