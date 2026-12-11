# SCHNEIDER: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Schneider Electric Infrastructure Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SCHNEIDER/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.18%; sub-sector **electrical_infra** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/SCHNEIDER.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: SCHNEIDER
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/SCHNEIDER.txt", kind: input_pack, period: "Q2 FY27 / H1 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-06}
  - {path: "cycles/2026Q4/stocks/SCHNEIDER/concall/Q2FY27/OverallSummary_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/SCHNEIDER/concall/Q2FY27/Pos_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57.json", kind: concall_summary_pos, period: "Q2 FY27", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/SCHNEIDER/concall/Q2FY27/Neg_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57.json", kind: concall_summary_neg, period: "Q2 FY27", doc_date: 2026-11-12}
  - {path: "cycles/2026Q4/stocks/SCHNEIDER/concall/Q2FY27/Plan_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57.json", kind: concall_summary_plan, period: "Q2 FY27 (outlook, multi-year targets)", doc_date: 2026-11-12}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Core is equipment (breakers, switchgear, transformers, automation panels), which fits. Part of the order book is tender-based, firm-priced project and ETO work (E-house, skid and AIS solutions), with weak price variation; the revenue share of that part is not in the documents."
template_fit_source: "deck p.7, p.8, p.9; concall Neg (firm-price contracting)"
segments:
  - {name: "Medium-voltage switchgear, circuit breakers and vacuum interrupters", what_it_does: "MV panels, EvoPacT HVX 36kV breaker, vacuum-interrupter breakers; KMVC Kolkata plant", share: "not_in_document", base: "n/a", source: "deck p.12, p.13, p.16"}
  - {name: "Transformers and integrated MV skid solutions", what_it_does: "Advanced transformers, integrated MV skid for data centres and semiconductors", share: "not_in_document", base: "n/a", source: "deck p.7, p.8"}
  - {name: "Automation panels, E-house and compact substation solutions", what_it_does: "Automation panels for metro and thermal plants; largest E-house order; AIS panels for an aluminium refinery", share: "not_in_document", base: "n/a", source: "deck p.8, p.9"}
  - {name: "Plant operations and lifecycle services", what_it_does: "Multi-year lifecycle service contracts (named as a wins category)", share: "not_in_document", base: "n/a", source: "deck p.8"}
  - {name: "Exports (across products)", what_it_does: "Export business from the Kolkata MV components base and export-oriented capex", share: "12-13% of revenue", base: "revenue, period not stated in summary", source: "concall: Pos_SCHNEIDER_Q2FY27 (export share); Plan_SCHNEIDER_Q2FY27 (export mix 12%-13%)"}
company_leads_with:
  - {fact: "Q2 FY27 orders Rs 1,265 cr, +50.9% YoY; highest-ever quarterly order booking", period: "Q2 FY27", base: "not stated in deck", source: "deck p.16"}
  - {fact: "Order backlog Rs 2,701 cr at quarter end, +49.6% YoY", period: "Sep-26 (end Q2 FY27)", base: "not stated in deck", source: "deck p.16"}
  - {fact: "Q2 FY27 sales Rs 779 cr, +19.8% YoY; H1 sales Rs 1,430 cr, +12.5% YoY", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.16, p.17, p.18"}
  - {fact: "Q2 FY27 PAT Rs 30 cr vs Rs 52 cr (-43.3% YoY); EBIT margin 7.2% vs 12.5% a year earlier; H1 EBIT margin 6.2% vs 11.6%", period: "Q2 FY27 and H1 FY27", base: "not stated in deck", source: "deck p.17, p.18"}
  - {fact: "Commodity inflation (copper, transformer oil, steel, aluminium) with only about 20-25% of project business protectable by price-variation clauses", period: "Q2 FY27 (management commentary)", base: "n/a", source: "concall: Neg_SCHNEIDER_Q2FY27 (Commodity Inflation and Limited Cost Pass-Through; Exposure to Firm-Price Contracting)"}
  - {fact: "Data centres: about 1.6 GW operating; about 2.5-3 GW at or past financial closure and under execution", period: "Q2 FY27 call (current)", base: "India market, not company revenue", source: "concall: Pos_SCHNEIDER_Q2FY27 (Large Data Center Opportunity); Plan_SCHNEIDER_Q2FY27 (data-center items)"}
  - {fact: "KMVC capacity expansion: capex Rs 211 cr to raise vacuum-interrupter and breaker capacity", period: "Q2 FY27 (approved)", base: "not stated in deck", source: "deck p.16"}
kpis:
  - {id: orders_quarter, name_in_document: "Orders", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 1265, period: "Q2 FY27", base: "not stated in deck", source: "deck p.16"}}
  - {id: orders_h1, name_in_document: "Orders", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 2180, period: "H1 FY27", base: "not stated in deck", source: "deck p.16"}}
  - {id: order_backlog, name_in_document: "Order Backlog", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 2701, period: "Sep-26", base: "not stated in deck", source: "deck p.16"}}
  - {id: sales_quarter, name_in_document: "Sales", unit: "Rs cr", disclosed: yes, where: "deck p.16, p.17", kind: own, latest: {value: 779, period: "Q2 FY27", base: "not stated in deck", source: "deck p.17"}}
  - {id: sales_h1, name_in_document: "Sales", unit: "Rs cr", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 1430, period: "H1 FY27", base: "not stated in deck", source: "deck p.18"}}
  - {id: ebit_margin, name_in_document: "EBIT % to sales", unit: "%", disclosed: yes, where: "deck p.16, p.17, p.18", kind: own, latest: {value: 7.2, period: "Q2 FY27", base: "not stated in deck", source: "deck p.17"}}
  - {id: ebit_margin_h1, name_in_document: "EBIT % to sales", unit: "%", disclosed: yes, where: "deck p.16, p.18", kind: own, latest: {value: 6.2, period: "H1 FY27", base: "not stated in deck", source: "deck p.18"}}
  - {id: material_cost_pct, name_in_document: "Material Costs % to sales", unit: "%", disclosed: yes, where: "deck p.17, p.18", kind: own, latest: {value: 65.3, period: "Q2 FY27", base: "not stated in deck", source: "deck p.17"}}
  - {id: pat_quarter, name_in_document: "Profit After Tax", unit: "Rs cr", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 30, period: "Q2 FY27", base: "not stated in deck", source: "deck p.17"}}
  - {id: pat_h1, name_in_document: "Profit After Tax", unit: "Rs cr", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 42, period: "H1 FY27", base: "not stated in deck", source: "deck p.18"}}
  - {id: export_share, name_in_document: "Export share of revenue", unit: "%", disclosed: yes, where: "concall Pos, Plan", kind: own, latest: {value: "12-13", period: "not stated in summary", base: "revenue", source: "concall: Pos_SCHNEIDER_Q2FY27 (Export Capability)"}}
  - {id: pass_through_protectable, name_in_document: "Share of project business protectable by price variation", unit: "%", disclosed: yes, where: "concall Neg", kind: own, latest: {value: "20-25", period: "Q2 FY27 call", base: "project business", source: "concall: Neg_SCHNEIDER_Q2FY27 (Exposure to Firm-Price Contracting)"}}
  - {id: kmvc_capacity, name_in_document: "Kolkata MV components capacity", unit: "units per year", disclosed: yes, where: "concall Pos", kind: own, latest: {value: 375000, period: "planned (up to)", base: "n/a", source: "concall: Pos_SCHNEIDER_Q2FY27 (Export Capability and Capacity Expansion)"}}
  - {id: data_centre_operating_gw, name_in_document: "Installed data-centre capacity (India market)", unit: "GW", disclosed: yes, where: "deck p.5; concall Pos, Plan", kind: market, latest: {value: 1.6, period: "current", base: "India market", source: "deck p.5 (~1.6)"}}
guidance:
  - {item: "H2 FY27 operating leverage from higher revenue", status: given, value: null, source: "concall: Plan_SCHNEIDER_Q2FY27 (H2 improve through operational leverage); no number stated"}
  - {item: "EBIT margin level", status: none_stated_by_company, value: null, source: "deck p.16 and concall Pos/Plan give direction only (sequential improvement from Q1); no margin number stated"}
  - {item: "KMVC and Kolkata capacity", status: given, value: "Rs 211 cr capex (KMVC); up to 3.75 lakh units per year (Kolkata)", source: "deck p.16; concall: Pos_SCHNEIDER_Q2FY27"}
  - {item: "Export business", status: given, value: "export mix broadly stable around 12-13%; no target number", source: "concall: Plan_SCHNEIDER_Q2FY27 (export mix); deck (whole) has no export target"}
  - {item: "Order inflow or revenue for FY27 (full year)", status: not_in_this_document, value: null, source: "deck (whole), concall summaries read; full transcript not in pack"}
  - {item: "Total capex plan beyond KMVC", status: not_in_this_document, value: null, source: "deck (whole), concall summaries read"}
  - {item: "Commodity cost recovery timing", status: none_stated_by_company, value: null, source: "concall: Neg_SCHNEIDER_Q2FY27 and Plan (escalation clauses sought; no timing stated)"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak; earnings are thin against the price)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Switchgear, breaker and transformer maker on a growing order book, so P/E on the 5-year average EPS read with order cover; thin current profit makes EV/EBITDA a needed cross-check."
  follows: "infra/heavy_electrical note section 4"
  needs_input: ["order_book_cover: backlog in valuation_inputs (deck p.16), metric not computed by code", "share of firm-priced tender and ETO work in the order book not in the documents (deck, concall)", "KMVC capex of Rs 211 cr: finance cost and depreciation are rising (deck p.17); check EBITDA trend before reading EV/EBITDA"]
valuation_inputs:
  - {fact: "Order backlog Rs 2,701 cr at Sep-26, +49.6% YoY", source: "deck p.16"}
  - {fact: "H1 FY27 PAT Rs 42 cr; Q2 FY27 PAT Rs 30 cr; Q2 FY26 PAT Rs 52 cr", source: "deck p.17, p.18"}
  - {fact: "Q2 FY27 finance cost Rs 15 cr (+36.7% YoY) and depreciation Rs 9 cr (+30.7% YoY), with KMVC partial capitalisation", base: "not stated in deck", source: "deck p.17; concall: Neg_SCHNEIDER_Q2FY27 (Profitability Decline)"}
  - {fact: "KMVC capacity capex Rs 211 cr (vacuum interrupters and breakers)", source: "deck p.16"}
  - {fact: "RDSS: about Rs 18,000 cr of the annual outlay expected to be consumed this year (sector figure, not company revenue)", source: "concall: Pos_SCHNEIDER_Q2FY27 (RDSS and Policy-Driven); Plan_SCHNEIDER_Q2FY27"}
  - {fact: "Share count and market cap: NOT IN PACK", source: "gap: deck has no share count; coordinator to fetch"}
  - {fact: "Net debt and balance sheet date: NOT IN PACK", source: "gap: deck p.17-18 show finance cost only; coordinator to fetch balance sheet"}
break_signals:
  - {signal: "Q2 FY27 PAT down 43.3% YoY (Rs 52 cr to Rs 30 cr) while sales rose 19.8%", source: "deck p.17"}
  - {signal: "Q2 FY27 EBIT margin 7.2% vs 12.5% a year earlier; material costs 65.3% of sales vs 61.0%", source: "deck p.17"}
  - {signal: "Management: only about 20-25% of project business can be protected from input costs; firm-price PSU contracts", source: "concall: Neg_SCHNEIDER_Q2FY27 (Exposure to Firm-Price Contracting)"}
  - {signal: "Q2 FY27 orders Rs 1,265 cr against sales Rs 779 cr: (d) 1,265 / 779 = 1.62x book-to-bill for the quarter", source: "deck p.16, p.17"}
  - {signal: "One recordable accident in Sep-26 (management called it minor)", source: "deck p.14; concall: Neg_SCHNEIDER_Q2FY27 (Residual Operational)"}
  - {signal: "Finance cost up 36.7% YoY with no incremental borrowing (higher rate)", source: "deck p.17; concall: Neg_SCHNEIDER_Q2FY27"}
web_facts: []
flags: []
```

## B. KPI values for SCHNEIDER (`cycles/2026Q4/data/kpi/kpi_values.csv`, 46 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 779 | 650 (Q2 FY26) | 651 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 60 | 84 (Q2 FY26) | 34 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 8 | 13 (Q2 FY26) | 5 (Q1 FY27) |  | % | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 5 | 4 (Q2 FY26) | 7 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 15 | 11 (Q2 FY26) | 15 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 9 | 7 (Q2 FY26) | 9 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 41 | 70 (Q2 FY26) | 17 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 30 | 52 (Q2 FY26) | 12 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 1.24 | 2.19 (Q2 FY26) | 0.52 (Q1 FY27) |  | Rs | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 8.2 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 548.25 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 261.63 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 161.09 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 75 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| orders_quarter |  | Q2 FY27 | 1265 | not disclosed | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | +50.9% YoY; Only YoY growth (50.9%) printed; no year-ago value |
| orders_h1 |  | H1 FY27 | 2180 | not disclosed | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | +24.7% YoY; Only YoY growth (24.7%) printed; no year-ago value |
| order_backlog |  | Sep-26 | 2701 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | order backlog, +49.6% YoY; Only YoY growth (49.6%) printed; no year-ago or 30-Jun-26 value; searched deck and concall |
| sales_quarter |  | Q2 FY27 | 779 | 650 (Q2 FY26; p.17) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | extract | ok | P&L sales, +19.8% YoY; Q1 FY27 sales not printed in pack |
| sales_h1 |  | H1 FY27 | 1,430 | 1,272 (H1 FY26; p.18) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-06 | extract | ok | +12.5% YoY; H1 row: no previous-quarter comparator filled |
| ebit_margin |  | Q2 FY27 | 7.2% | 12.5% (Q2 FY26; p.17) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | extract | ok | EBIT % to sales; Concall says about 4% in Q1 FY27 (approximate, not used) |
| ebit_margin_h1 |  | H1 FY27 | 6.2% | 11.6% (H1 FY26; p.18) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-06 | extract | ok | EBIT % to sales; H1 row: no previous-quarter comparator filled |
| material_cost_pct |  | Q2 FY27 | 65.3% | 61.0% (Q2 FY26; p.17) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | extract | ok | material costs % to sales; Q1 FY27 material cost % not printed in pack |
| pat_quarter |  | Q2 FY27 | 30 | 52 (Q2 FY26; p.17) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | extract | ok | PAT; Q2 FY26 was 52; Q1 FY27 PAT not printed in pack |
| pat_h1 |  | H1 FY27 | 42 | 94 (H1 FY26; p.18) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-06 | extract | ok | PAT; H1 FY26 was 94; H1 row: no previous-quarter comparator filled |
| export_share |  | not stated in summary | 12% to 13% | not disclosed | not disclosed | not disclosed | % | not stated | concall/Q2FY27/Pos_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57 | 2026-11-12 | extract | ok | export share of revenue, current per concall summary; period not stated; Concall gives 12% to 13% now and expects it to stay broadly stable; |
| pass_through_protectable |  | Q2 FY27 call | 20% to 25% | not disclosed | not disclosed | not disclosed | % | project business | concall/Q2FY27/Neg_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57 | 2026-11-12 | extract | ok | share of project business protectable by price variation; No year-ago or prior-quarter figure printed; searched deck and concall |
| kmvc_capacity |  | planned (up to) | 3.75 lakh | not disclosed | not disclosed | not disclosed | units per year | not stated | concall/Q2FY27/Pos_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57 | 2026-11-12 | extract | ok | Kolkata MV components capacity; Planned capacity only; no year-ago or prior-quarter figure; searched deck and concall |
| data_centre_operating_gw |  | current | ~1.6 | not disclosed | not disclosed | not disclosed | GW | market | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-06 | extract | ok | installed data-centre capacity, India; concall says 1.5-1.6 GW (Plan) and 1.6-1.7 GW (Pos); deck used; Market figure; 1.6 GW to 8 GW is a fo |
| order_inflow | yes | Q2 FY27 | 50.9% | not disclosed | not disclosed |  | % YoY | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | Q2 orders Rs 1265 cr (K01); H1 orders +24.7% YoY; Only YoY growth (50.9%) printed; no year-ago value |
| order_book | yes | Q2 FY27 | 2701 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | copied from K03 (same item); backlog at Sep-26, +49.6% YoY; Only YoY growth (49.6%) printed; no year-ago or 30-Jun-26 value; searched deck a |
| revenue_growth | yes | Q2 FY27 | 19.8% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | extract | ok | sales growth YoY; Growth rate only; prior-year growth and Q1 FY27 growth not printed |
| ebitda_margin | yes | Q2 FY27 | 8.4% | 13.6% (Q2 FY26; p.17) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-06 | extract | ok | EBITDA margin; EBIT margin 7.2% (K06); Q1 FY27 EBITDA margin not printed in pack |
| capacity_expansion | yes | Q2 FY27 | 211 | not disclosed | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | KMVC capex to raise vacuum interrupter and breaker capacity; Capex amount for the quarter only; no comparator printed |
| working_capital_days | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-06 | extract | not_disclosed | searched deck and concall |
| dc_orders | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-06 | extract | not_disclosed | searched deck and concall; data-centre wins named without value |
| order_inflow_book | yes | Q2 FY27 | 1265 | not disclosed | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | extract | ok | Q2 order inflow +50.9% YoY; backlog Rs 2701 cr (+49.6%); Only YoY growth (50.9%) printed; no year-ago value |
| capacity_additions | yes | Q2 FY27 | 3.75 lakh | not disclosed | not disclosed |  | units per year | not stated | concall/Q2FY27/Pos_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd57 | 2026-11-12 | extract | ok | Kolkata MV components, up to 3.75 lakh units per year (planned); not in deck; Planned capacity only; no year-ago or prior-quarter figure |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_h2_fy27_operating_leverage_from_higher_r | Management expects H2 to improve through operational leverage and stronger revenue | H2 (FY27) | concall/Q2FY27/Plan_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd5 | 2026-11-12 | ok | no margin number |
| guidance_ebit_margin_level | not given |  |  | 2026-11-06 | not_disclosed | searched deck and concall; direction only: Margins are improving sequentially from Q1 FY27 (deck p.16) |
| guidance_kmvc_and_kolkata_capacity | Capex Investment of INR 211 Crores to increase capacity of Vacuum Interrupter and Breakers | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-06 | ok | Kolkata: up to 3.75 lakh units per year (concall summary) |
| guidance_export_business | management expects it to remain broadly stable as both export and domestic markets expand | not stated | concall/Q2FY27/Plan_SCHNEIDER_Q2FY27_6af6869b513529a3b5f7fd5 | 2026-11-12 | ok | export mix about 12%-13% of revenue; no export target in deck |
| guidance_order_inflow_or_revenue_for_fy27_full_ye | not given |  |  | 2026-11-06 | not_disclosed | searched deck and concall; summaries only, no FY27 order or revenue number |
| guidance_total_capex_plan_beyond_kmvc | not given |  |  | 2026-11-06 | not_disclosed | searched deck and concall |
| guidance_commodity_cost_recovery_timing | not given |  |  | 2026-11-12 | not_disclosed | searched concall; escalation clauses sought, no timing stated |

**Profile may be stale** (fetch agent, 2026-11-06): Largest E-House order secured through differentiated solution (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak; earnings are thin against the price)', 'pb (equipment maker; book value is not the earning base)']
- reason: Switchgear, breaker and transformer maker on a growing order book, so P/E on the 5-year average EPS read with order cover; thin current profit makes EV/EBITDA a needed cross-check.; follows: infra/heavy_electrical note section 4; needs input: ['order_book_cover: backlog in valuation_inputs (deck p.16), metric not computed by code', 'share of firm-priced tender and ETO work in the order book not in the documents (deck, concall)', 'KMVC capex of Rs 211 cr: finance cost and depreciation are rising (deck p.17); check EBITDA trend before reading EV/EBITDA']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 26024.1 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 177.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 261.63 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 312.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/SCHNEIDER/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 26201.6 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 83.98 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 161.55 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 164.84 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 6.6027 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.242 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 6.6027 (DB freeze 2026-12-04) |
| pb | 33.6046 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.0 | % | ok | screener | stocks/SCHNEIDER/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 26,024 cr; rank (trading universe) 315; GICS Electrical Components & Equipment; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,530 cr | 77 cr | 5.0 | 28 cr | 1.16 | 139.3 | 14.01 | 120 cr | 95 cr |
| 2023 | 1,777 cr | 174 cr | 9.8 | 124 cr | 4.54 | 132.1 | 3.15 | 88 cr | 50 cr |
| 2024 | 2,207 cr | 275 cr | 12.5 | 172 cr | 7.33 | 76.9 | 1.85 | 192 cr | 134 cr |
| 2025 | 2,637 cr | 389 cr | 14.7 | 268 cr | 10.66 | 62.4 | 0.93 | 308 cr | 245 cr |
| 2026 | 2,891 cr | 325 cr | 11.2 | 213 cr | 9.33 | 31.8 | 0.71 | 224 cr | 120 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 161 cr; 1y / 3y TTM NI CAGR -37.731 / -1.024; quality comment: valid data
- Net debt Rs 178 cr at 31-Mar-26 (total debt 548 - cash 371, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 262 cr at 30-Sep-26; gross debt FY21 544, FY22 506, FY23 476, FY24 547, FY25 522, FY26 548. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 33.60; P/E 161.6; fwd P/E 1y / 2y 117.6 / 65.8
- Estimates: FY1 revenue growth 23.015; FY1 / FY2 EPS growth 12.839 / 101.871
- Price: close 1,088.40; change 1m / 3m / 6m / 1y -0.2% / -8.4% / -3.0% / 51.9%; distance from 52-week high -29.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 3.83% (0.02 pp), FII 3.42% (-0.00 pp), pledged n/a%
- Street: 3 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 67.254, STG 9.4249, LTG 64.4874, value 6.0117, RS 1y 86.875, momentum 51.7804; bottom-quintile: stg [cutoff: 1.1653, got: 0.6119], value [cutoff: 0.49325, got: 0.3051], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.3687 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 1.4354 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.8266 | >= 2.5 |
| default probability (SDP) | 0.0831 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     net_income_1y_cagr [cutoff: -28.9608, got: -37.731],  fwd_pe_1y [cutoff: 74.0258, got: 88.2725], fwd_pe_1y_smart_est [cutoff: 73.0106, got: 117.629], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 65.7506], pe [cutoff: 92.6869, got: 161.55], pe_dist_median [cutoff: 2.80839, got: 5.21057],  stg_score [cutoff: 1.1653, got: 0.6119], value_score [cutoff: 0.49325, got: 0.3051], .
Liquidity: avg Rs 27.1236 cr/day; % days 96.6102; one-mil % 0.3687; max 1.4354.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SCHNEIDER/quarterly.csv` <- https://www.screener.in/company/SCHNEIDER/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 600.0 | 21.0 | 74.0 | 12.0 | 9.0 | 65.0 | 54.0 | 2.27 |
| Dec 2024 | 857.0 | 15.0 | 140.0 | 16.0 | 25.0 | 147.0 | 111.0 | 4.62 |
| Mar 2025 | 587.0 | 24.0 | 87.0 | 15.0 | 6.0 | 73.0 | 55.0 | 2.28 |
| Jun 2025 | 622.0 | 5.0 | 69.0 | 11.0 | 4.0 | 56.0 | 41.0 | 1.72 |
| Sep 2025 | 650.0 | 8.0 | 84.0 | 13.0 | 4.0 | 70.0 | 52.0 | 2.19 |
| Dec 2025 | 1029.0 | 20.0 | 173.0 | 17.0 | -20.0 | 130.0 | 97.0 | 4.06 |
| Mar 2026 | 590.0 | 0.0 | 45.0 | 8.0 | 15.0 | 35.0 | 22.0 | 0.92 |
| Jun 2026 | 651.0 | 5.0 | 34.0 | 5.0 | 7.0 | 17.0 | 12.0 | 0.52 |
| Sep 2026 | 779.0 | 20.0 | 60.0 | 8.0 | 5.0 | 41.0 | 30.0 | 1.24 |

## 3. Return since the last rebalance

- infra: -6.0% (2026-09-16 -> 2026-12-03); vs benchmark -12.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -6.2% (2026-09-17 -> 2026-12-03); vs benchmark -12.4 pp; contribution -0.45 pp; sub-sector -6.6 pp; stock-specific -5.8 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SCHNEIDER/Q2FY27/`)

Call: 2026-11-12; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89475.pdf

**Summary**

Management’s message was one of clear demand recovery, tempered by ongoing cost pressure and a cautious view on margins. Order inflows accelerated sharply, with H1 inflows up 25% and Q2 intake rising more than 50% year on year on a like-to-like basis, while quarterly bookings of INR 1,265 crore reflected broad-based momentum rather than a single large order. Sales also improved, rising close to 20% in the quarter to about INR 780 crore, and EBIT margin rebounded to 7.2% from roughly 4% in Q1. At the same time, management said gross margins remain under strain from commodity inflation, especially copper, transformer oil and steel, and PAT fell to INR 30 crore from INR 52 crore because of input costs. They stressed limited protection from pass-through clauses, though they continue to seek escalation mechanisms where possible. Against a constructive India capex backdrop, management approved capacity expansion at KMVC and continued scaling Kolkata. For the near term, they expect higher revenue to provide some operating leverage in H2, even as inflationary pressure and timing-related lumpiness persist.

**Positives**

- **External Recognition in Governance, Sustainability, and ESG**: The company received multiple forms of external validation during the period, including recognition for excellence in corporate governance, sustainability manufacturing, and ESG performance. It was awarded the Golden Peacock Award for governance, recognized by the Indian Chamber of Commerce for sustainable manufacturing, and reassessed by CRISIL as a strong ESG player. Additional awards at major industry forums further reinforced the company’s credibility and visible standing with external stakeholders.
- **Strong India Demand Backdrop and Structural Capex Tailwinds**: Management described the India environment as constructive, with sustained demand despite headwinds and support from recent GDP growth of 7.8% and expected growth of 6.5% to 7%. Private capex of about INR1 trillion was highlighted as especially favorable because roughly three-fourths is concentrated in manufacturing and electricity, which are core exposure areas for the company. Rising electricity consumption and broader infrastructure investment were presented as structural tailwinds that should support future orders and execution.
- **Multiple Long-Term Growth Themes Supporting Future Demand**: The company sees several secular India growth drivers aligning in its favor, including energy transition, AI and digitalization, urbanization, and Make in India. Management pointed to expanding non-fossil capacity, government-backed storage and grid programs, and strong digital infrastructure buildout, including data centers expected to grow from about 1.5-1.6 GW to 7-8 GW over the next few years. It also cited urbanization, rail expansion, EV adoption, and manufacturing expansion as multi-year catalysts that should broaden demand across its portfolio.
- **Participation in High-Opportunity End Markets and Project Wins**: The company is already converting strategic growth themes into execution through project wins in semiconductors, data centers, renewables, and industrial infrastructure. It supplied a full powertrain for a semiconductor application, delivered a skid-mounted station for a data center in West India, and contributed equipment for a renewables project, while also serving multiple industrial and infrastructure customers through India-made solutions. These wins indicate traction in emerging, higher-value segments and support the company’s positioning as a preferred technology and solutions partner.
- **Technology Leadership and Product Innovation**: The company strengthened its product leadership with the launch and production start of one of its most advanced breakers at the Kolkata plant. Management described the product as fully digitalized and sensorized, with twice the life of comparable industry offerings, twice the number of operations, and 40% lower maintenance costs. This innovation should enhance competitiveness, support premium positioning, and potentially create a new market benchmark over time.
- **Renewable Operations and Social Progress**: The company’s sustainability profile remains strong, with all sites already powered by 100% renewable energy. It also showed progress on inclusion, with gender diversity rising to nearly 20%, and continued investment in community and skill-development initiatives. These developments reinforce its responsible-business positioning and strengthen its ESG narrative with customers, investors, and other stakeholders.
- **Improving Order Momentum and Revenue Recovery**: Quarterly operating momentum improved meaningfully, with H1 order inflows up 25% and Q2 orders rebounding strongly, including more than 50% year-on-year growth on a like-for-like basis. Revenue also recovered after a Q1 execution lag, rising nearly 20% year on year in the quarter and 12.5% in the first half. This indicates better conversion of demand into sales and supports a healthier growth trajectory heading into the second half.
- **Margin Recovery and H2 Operating Leverage Potential**: Operating performance improved sequentially, with EBIT margin rising to 7.2% in Q2 from about 4% in Q1, signaling better execution and operating leverage. Management expects H2 to benefit from stronger revenue and leverage across the cost base, which should help absorb earlier commodity and inflationary pressure. While cost headwinds remain, the improved run-rate suggests a more favorable earnings setup ahead.
- **Large Data Center Opportunity with Visible Pipeline**: Management remains highly constructive on India’s data center market, viewing it as a structurally strong long-term opportunity supported by rising data usage, limited current AI penetration, and policy support under the DPDP framework and MeitY guidelines. It cited a potential expansion from about 1.6-1.7 GW today to roughly 6.5-8 GW by 2030, with about 2.5-3 GW already at or beyond financial closure and under execution. This provides both near-term visibility and a substantial multi-year growth runway.
- **Export Capability and Capacity Expansion to Meet Demand**: The company said its export-oriented infrastructure and capex programs are on track and that export business should come through as planned, with exports already contributing around 12% to 13% of revenue. It also kept expanding its Kolkata medium-voltage components facility in response to stronger-than-expected demand, increasing capacity multiple times up to 3.75 lakh units per year. This shows both a scalable manufacturing base and management’s willingness to invest ahead of demand, which should support future growth and operating leverage.
- **RDSS and Policy-Driven Power Infrastructure Opportunity**: Management sees continued opportunity in the RDSS scheme and broader policy-backed power infrastructure spending, estimating that only about INR 18,000 crore of the annual RDSS outlay will be consumed this year. Combined with grid modernization and energy-storage initiatives, this suggests a sizeable addressable market remains ahead. The company appears well positioned to benefit as these programs move from policy support into actual execution and order conversion.

**Negatives**

- **Commodity Inflation and Limited Cost Pass-Through**: A central negative theme is sustained margin pressure from rising input costs, especially copper, transformer oil, aluminum, and steel, with some commentary also citing silver as only a partial offset. Management repeatedly noted that commodity inflation has persisted quarter to quarter and even exceeded the assumptions built into backlog and tender pricing, creating a lag between booking and execution that can last several months. Although the company is trying to protect margins through customer price increases, contingency buffers, and escalation clauses, many project and PSU-linked contracts are firm-priced and do not allow full variation protection, leaving pass-through only partly effective and exposing profitability to further cost spikes.
- **Profitability Decline from Higher Operating and Financing Costs**: Another negative theme is the deterioration in earnings despite revenue growth, driven by a combination of input-cost inflation, higher other expenses, rising depreciation, and increased finance costs. Profit after tax fell to INR 30 crore from INR 52 crore, a decline of about 43%, mainly because material and operating costs outpaced the company’s ability to recover them through pricing. Other expenses increased due to inflation, foreign exchange impacts, and temporary accounting provisions, while depreciation rose as the KMVC capacity expansion began partial capitalization and finance costs increased with a higher RBI-linked borrowing rate, even though there was no incremental borrowing.
- **Exposure to Firm-Price Contracting and Weak Pricing Flexibility**: The company remains structurally exposed to pricing risk because a large share of its projects and ETO business is tender-based and often awarded on fixed-price terms, particularly in PSU and other large contracts. Management said only about 20% to 25% of the project business can be protected, which limits the ability to offset commodity volatility across the broader order book. The need to bid on rigid terms forces a trade-off between winning work and securing price variation protection, and management acknowledged that success in obtaining such clauses has been limited, leaving margins vulnerable whenever input costs rise after contract award.
- **Residual Operational and Cost Headwinds Despite Improvement in Business Momentum**: Although orders and sales improved, the business still faces meaningful headwinds that could continue to weigh on performance. Management cited a weaker rupee, higher commodity prices, and a less favorable rate environment as ongoing pressures, while also noting that margin recovery is constrained by delayed cost pass-through and volatility in raw materials. A minor operational accident was also mentioned, suggesting an isolated safety incident, and the company continues to face inflation-related pressure in employee costs and other expenses. Overall, the outlook remains challenged by external cost and macro factors even as demand stays supportive.

**Plans / guidance**

- ['Management expects rising electricity consumption, from about 950 kilowatt hour in 2014 to roughly 1,460 now and approaching 2 megawatt hour per capita by 2030, to expand the market for power generation, transmission, and distribution investment.']
- ['India’s energy transition is expected to continue being supported by rising non-fossil fuel capacity and a push toward 90 GWh of energy storage, alongside policy measures including Pradhan Mantri Surya Sarovar Yojana, RDSS, Energy Stack, Green Energy Corridors, viability gap funding, and interstate transmission waivers, which should drive broader infrastructure and equipment demand.', 'AI and digitalization are expected to become a major demand driver, with existing data-center capacity of about 1.5-1.6 GW and a planned expansion to 7-8 GW over the next three to four years, supported by DPDP-related regulation and tax incentives.']
- ['India’s push toward roughly 90 GWh of energy storage systems is expected to accelerate sector growth, supported by schemes including Pradhan Mantri Surya Sarovar Yojana, RDSS, the Energy Stack, Green Energy Corridors, viability gap funding, and interstate transmission waivers.']
- ['Existing data-center capacity of about 1.5-1.6 GW is already operating in India, and management expects the market to expand to roughly 7-8 GW over the next three to four years, supporting demand tied to AI and digitalization.', 'The data-center opportunity is expected to be reinforced by regulatory and fiscal measures, including DPDP-related actions, a draft national data-center policy, and tax incentives or holidays for developers.']
- ['Urbanization and smart-city development are expected to increase demand for electricity-intensive products and infrastructure, including air conditioners, hotels, residences, offices, and other urban assets.', 'Rail infrastructure investment is expected to drive growth, with Vande Bharat trains rising from 82 to 400 and creating additional infrastructure needs.', 'EV penetration is expected to reach 30%, supported by FAME I, FAME II, and PM E-DRIVE schemes.']
- ['India’s manufacturing sector is expected to expand from roughly 15% of GDP to about 25% over the next four years, supported by government programs aimed at self-reliance and export growth.', 'Cost competitiveness is expected to improve through greater localization, more activities done inside India, and a more efficient supply chain.', 'Data centers, semiconductors, and renewables are being positioned as the next waves of growth and priority emerging segments for the business.']
- ['The company plans to leverage the Make in India initiative by supplying products manufactured in India to manufacturing plants and industrial setups across the country.']
- ['Management is seeking pilots with DISCOMs for SF6-free equipment, positioning it as a lower-emissions alternative with a smaller greenhouse-gas footprint.']
- ['Management expects H2 to improve through operational leverage and stronger revenue, which should help absorb the cost pressure seen in the first half.', 'Management expects to leverage trading costs in H2 through higher revenue and operating benefits, implying some margin relief if execution improves.']
- ['Management sees sustained demand ahead, but also notes headwinds and uncertainties in the market.']
- ['Data-center demand in India is expected to trend upward, with management citing strong underlying data growth and limited current AI penetration as supportive factors, and believes the country needs additional data center capacity.', 'Policy support is expected to reinforce the data-center opportunity, with the DPDP Act and MeitY guidelines requiring data to be stored in Indian sovereign land, which management believes could translate into meaningful additional demand over time.', 'Management expects the India data-center market to grow from around 1.7 today to between 6.5 and 8 by 2030, describing the segment as offering a very solid upside despite uncertainty around the exact endpoint.']
- ['Management sees strong structural upside in India’s data-center market, driven by rising data consumption, limited current AI adoption, and regulatory support for keeping data on Indian soil under the DPDP framework and MeitY guidelines, with the market expected to expand materially by 2030 though the exact size remains uncertain.']
- ['Management remains hopeful of continuing the current growth trajectory in India, though it would not quantify the extent of improvement and described the outlook as dependent on time and market momentum.', 'The data-center opportunity remains supportive, with about 1.6 GW already operational, estimated capacity potential of roughly 8 GW, and 2.5 GW to 3 GW of projects at or past financial closure with work underway.']
- ['Management said it has export plans and is building infrastructure and capex programs with exports in mind, expecting the export contribution to materialize as planned.', 'The company said its export-related infrastructure and capex programs are on track, with planned export business expected to come through as intended.', 'The company has plans for exports and is building infrastructure with exports in mind, while management said the associated capex programs remain on track and the export piece will materialize as planned.']
- ['The export mix is currently around 12%-13% of revenue, and management expects it to remain broadly stable as both export and domestic markets expand.', 'The extended RDSS scheme still provides meaningful addressable opportunity, with management indicating that about INR 18,000 crore of the current-year outlay is expected to be consumed from the larger scheme pool, leaving room to bid for and win additional orders.', 'Management said infrastructure and capex being built for exports are on track and the export piece will come in as planned.', 'The RDSS scheme still offers significant near-term opportunity, with management estimating about INR 18,000 crore of the annual outlay will be consumed this year.']
- ['The company expects to shift the VI operation from the Salt Lake facility to the new site in coming quarters, but wants to time the move carefully to avoid disrupting customer commitments.', 'The company wants to be future-ready, expecting global demand for the Kolkata-made elements to materialize by the time the facilities are operational.', 'The VI capacity is expected to be shifted from the Salt Lake facility to the new Kolkata site in the coming quarters, with timing managed to avoid disruption to customer commitments.', 'Management said the relocation will be executed at the right moment to preserve service continuity and avoid disrupting deliveries to customers.', 'Kolkata still has available space for additional expansion, and management said further capacity additions can also be pursued elsewhere in the city if needed.', 'The company indicated that Kolkata still has available 
- ['Current tender pricing uses the latest price index plus a contingency buffer, but execution costs can still rise further between booking and implementation, creating residual margin risk.']

**Delivered this quarter (executed actions)**

- Schneider Electric Infrastructure disclosed and filed the transcript of its Q2 and H1 FY27 earnings conference call for the quarter and half year ended September 30, 2026, and noted that the investor call was held on November 6, 2026.
- The company received the Golden Peacock Award for excellence in corporate governance, recognition from the Indian Chamber of Commerce for excellence in sustainability manufacturing, a strong ESG reassessment from CRISIL, and two awards at the Bharat Electricity Summit / POWERGEN India & Indian Utility Week, including Digital Transformation Partner in distribution and Energy Technology Partner of the Year.
- Management said it won awards tied to digital transformation in distribution and energy technology work in Gujarat and cited a large project being executed in Gujarat for a semiconductor customer.
- The company adopted three strategic pillars: technology leadership, customer differentiation, and cost competitiveness, while emphasizing customer-centric execution and greater localization.
- Schneider Electric Infrastructure supplied a full powertrain for a semiconductor project, delivered a skid-mounted plug-and-play station for a data center in West India that reduces commissioning time, and supplied inverter-duty transformers and related distribution solutions to a government-run renewable energy plant.
- The company expanded its reach across multiple end markets, including metals, glass, automotive, defense, and batteries, and deployed India-manufactured solutions such as AIS panels for a northern plant, an e-house for a glass facility in the south, a compact station near Bombay, and solutions for an EV battery manufacturer.
- The company supplied India-manufactured electrical solutions to glass manufacturing in South India, a compact station near Mumbai, defense equipment supply chains, and an EV battery manufacturer, while also supporting a thermal power plant, a metro project in Bombay, and water infrastructure upgrades in Madhya Pradesh.
- The installed and supplied product mix for these projects included panels, relays, SCADA, automation controls for mass rapid transport, and highly technical breakers for metals and water applications.
- The company launched one of its most advanced breakers globally and started production at the Kolkata plant; management described it as fully digitalized and sensorized, with twice the life of available industry breakers, 2x more operations, and 40% lower maintenance cost.
- All sites are already powered by 100% renewable energy, and management noted one minor accident in the previous month.
- Gender diversity improved to nearly 20%, the company trained close to 1,900 youth in Gujarat over the last two years through 16 skill centers, and approximately 320,000 people benefited from programs supporting community centers, PHCs, and Anganwadis over the past two and three years.
- Order inflows strengthened materially in the quarter, with Q2 order booking up more than 50% year on year on a like-to-like basis, quarterly orders at INR 1,265 crore, and H1 orders growing 25% to INR 2,180 crore, supported by contributions from emerging segments and backlog.
- Sales recovered after the Q1 execution lag, with quarterly revenue rising close to 20% year on year to around INR 780 crore and H1 revenue increasing 12.5% to about INR 1,400 crore.
- EBIT improved sequentially as operating leverage recovered, with Q2 EBIT margin at 7.2% versus about 4% in Q1 and H1 EBIT margin at 6.2%; the company also started partial capitalization for the KMVC capacity expansion approved by the Board.
- The KMVC capacity expansion was approved by the board, capitalization has started partially, depreciation is rising, and finance costs increased because the applicable borrowing rate moved from 6.1% to 6.7% despite no incremental borrowing.
- First-half sales increased 12.5%, indicating continued top-line growth despite a challenging cost environment.
- Price increases have been implemented on standard products and customer pricing is being updated over time as the market absorbs the higher prices and works through existing inventory.
- A large share of project and ETO business is executed through tender-based contracts, and many orders are awarded on an L1 basis with firm pricing and no variation clause, particularly in PSU-linked contracts.
- The company manufactures three-pole medium-voltage VCB breakers in Kolkata and has significant supply into locomotive applications.
- The Kolkata capacity buildout is being executed in phases, with phase I approved earlier and phase II recently approved, supporting progressive expansion of the business base.
- ... more in `stocks/SCHNEIDER/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Record quarterly orders of INR 915 crore and a backlog swollen to just over INR 2,100 crore framed the call as one of strong demand and near‑term revenue visibility, even as margin pressure tempered results. Reported sales rose about 5% year‑on‑year for Q1 but EBIT fell to INR 32 crore, with management attributing the squeeze to rising commodity costs (copper, transformer wire, aluminum, steel), roughly ~8% rupee depreciation year‑to‑date and legacy fixed‑price contracts concentrated in Power & Grid that limit passthrough. Tone was constructive and strategic: the company positioned itself as an energy‑technology partner focused on electrification, automation and digitalization, three technology‑led growth pillars, selective pursuit of large government programs like RDSS, and expansion into data‑center and semiconductor end markets (over one‑fifth of incoming orders). Management outlined mitigation measures—item‑specific price increases, monthly tender re‑costing and contractual pricing actions—while noting passthrough limits, described capex of ~INR 500 crore across three plants and a new export facility, and said board‑approved capacity ramps through 2027–28 are on track, underpinning their near‑term outlook.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.8** (previous 8.5 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Capital goods / electrical equipment (power T&D)

**MGS (management narrative): 8** (previous NA)
- Q2 order intake up >50% YoY on like-to-like basis with quarterly bookings of INR 1,265 crore; H1 inflows up 25%, indicating a materially stronger order book build
- Quarterly sales recovered ~20% YoY to ~INR 780 crore, supporting conversion of demand into revenue
- EBIT margin rebounded to 7.2% in Q2 from ~4% in Q1, signaling improving execution and operating leverage
- Board-approved capacity expansion at KMVC and continued scale-up at Kolkata; MV components capacity lifted to 3.75 lakh units/year, evidencing investment ahead of demand
- Commercial traction in higher-value segments (semiconductors, data centers, renewables) with executed project wins, plus export contribution already at ~12–13%
- Launch and start of production of an advanced, fully digitalized breaker at Kolkata, enhancing product competitiveness and supporting premium positioning

**RSS (risks from the call): 5** (previous NA)
- Sustained commodity inflation (copper, transformer oil, aluminum, steel) exceeding assumptions built into backlog/tenders; gross margins under strain
- Structural exposure to firm-price/tender-based PSU contracts with limited variation clauses; only ~20–25% of project business protected, constraining pass-through
- PAT declined to INR 30 crore from INR 52 crore (~43%) despite revenue growth, as material and operating costs outpaced price recovery
- Other expenses elevated by inflation and FX; depreciation rising with partial capitalization of KMVC capex; finance costs higher as borrowing rate moved from 6.1% to 6.7%
- Management mitigation (price increases on standard products, escalation clauses, contingency buffers) is only partially effective and still developing
- Management guides to H2 operating leverage, but also flags timing-related lumpiness and residual macro/cost headwinds, keeping margin recovery uncertain

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for SCHNEIDER in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for SCHNEIDER in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 7)
- Manufacturing expansion approved at the Kolkata facility (2026-10-29): vacuum interrupter capacity to rise from 250,000 to 375,000 units per annum and a new breaker capacity of 18,000 units per annum, indicating a material scale-up in core products
- Rs 2.11 billion investment committed for the above capacity addition, a concrete, company-specific capex plan (two reports on the same underlying event cleared the +0.2 margin filter)
- Contract award for POH replacement kits for Single Bottle VCB Type-22cb (2026-11-16): 7 items referencing SEIL part no. 55 10760, 30-month warranty, standard terms (5% quantity tolerance, PO value variation up to 8 lakhs), evidencing ongoing order flow

**NNS (news negatives): 6** (previous 10)
- September-quarter earnings pressure (2026-11-06): shares fell 9.1% as net profit declined 43% YoY; management faced commodity cost volatility and inability to pass through input costs on legacy orders, despite 19.8% revenue growth (articles cleared the −0.2 margin filter)
- Tax demand and penalty received (2026-11-20): Rs 13.6 million tax demand plus Rs 1.4 million penalty, creating a cash outflow obligation (strongly negative tone)
- Earlier tax demand (2026-09-09): Rs 38.7 million from the Chennai Tax Authority, adding to regulatory financial liabilities during the period
- No reports of CBI/IT/SEBI/ED enforcement actions, fraud, or bankruptcy in this window; negatives are operational/financial and tax-related rather than enforcement-triggering

## 6. Broker reports (S3 `aiBrokerReport_output/SCHNEIDER/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-03 [Contract Award for POH Replacement Kit for Single Interrupter VCB Type 22CB; +0.7/-0.0]: Schneider Electric Infrastructure Ltd has been awarded a contract for the supply of a POH (Periodic Overhaul) replacement kit for the single interrupter VCB (Vacuum Circuit Breaker) type 22CB. The kit includes 32 items as specified in the annexure, with an item code MFR38248. The contract includes a warranty period of 30 months from the date of delivery, indicating ongoing service and maintenance 
- 2026-11-20 [Tax Demand and Penalty; +0.0/-0.9]: Schneider Electric Infrastructure Ltd. has received a tax demand amounting to 13.6 million Rupees, along with an additional penalty of 1.4 million Rupees. This represents a financial liability for the company.
- 2026-11-19 [Tax Penalty Revision; +0.0/-0.05]: Schneider Electric Infrastructure Ltd reported a minor revision in its tax penalty. The penalty amount has been updated from 3.52 million Rupees to 3.54 million Rupees, representing a slight increase of 0.02 million Rupees.
- 2026-11-19 [Tax Penalty Revision; +0.0/-0.0]: Schneider Electric Infrastructure Ltd announced a minor revision in its tax penalty. The penalty amount was updated from 3.52 million Rupees to 3.54 million Rupees.
- 2026-11-16 [Contract Award for VCB Replacement Kits; +0.7/-0.0]: Schneider Electric Infrastructure Ltd. has secured a contract award for supplying POH (Periodic Overhaul) Replacement Kits for Single Bottle VCB (Vacuum Circuit Breaker) Type-22cb. The contract specifies 7 items, referencing SEIL's part number 55 10760, and includes a 30-month warranty. Standard contractual terms such as a 5% quantity tolerance and a maximum PO value variation of 8 lacs are also m
- 2026-11-06 [Q2 Profit Decline Due to Higher Costs; +0.0/-0.9]: Schneider Electric Infrastructure Ltd experienced a decline in its Q2 profit, which led to a slide in its stock price. This underperformance was primarily attributed to higher operational costs weighing on the company's financial results for the quarter.
- 2026-11-05 [September Quarter Financial Results; +0.0/-0.0]: Schneider Electric Infrastructure Ltd reported its financial performance for the September quarter. The company recorded a net profit of 296.5 million rupees and its revenue from operations reached 7.79 billion rupees for the period.
- 2026-10-29 [Manufacturing Capacity Expansion and Investment; +0.95/-0.0]: Schneider Electric Infrastructure Ltd has approved plans to significantly enhance its manufacturing capabilities at the Kolkata facility. The company will increase its vacuum interrupter capacity from 250,000 to 375,000 units per annum and introduce a new breaker capacity of 18,000 units per annum. This expansion project involves a planned investment of 2.11 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 50.9% % YoY (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 2701 Rs cr (Q2 FY27, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: 19.8% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 8.4% % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: 211 Rs cr (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:  as printed (Q2 FY27, not_disclosed)
- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B:  as printed (Q2 FY27, not_disclosed)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 1265 Rs cr (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 8.4% % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B: 3.75 lakh units per year (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

