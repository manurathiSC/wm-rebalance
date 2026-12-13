# ELECON: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Elecon Engineering Company Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ELECON/`.

- **infra** (SCTR_0005): universe; sub-sector **capital_goods** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ELECON.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ELECON
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ELECON/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-14}
  - {path: "cycles/2026Q4/stocks/ELECON/concall/Q2FY27/OverallSummary_ELECON_Q2FY27_6adad7127338a8ce7d439b81.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-22}
  - {path: "cycles/2026Q4/stocks/ELECON/concall/Q2FY27/Pos_ELECON_Q2FY27_6adad7127338a8ce7d439b81.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-22}
  - {path: "cycles/2026Q4/stocks/ELECON/concall/Q2FY27/Neg_ELECON_Q2FY27_6adad7127338a8ce7d439b81.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-22}
  - {path: "cycles/2026Q4/stocks/ELECON/concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-22}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Gear division (78% of H1 FY27 revenue) is an equipment maker. MHE (22%) is project-based bulk equipment with order-mix pricing, closer to order_book_contractor. The company does not describe an upcycle."
template_fit_source: "deck p.15, p.30; concall: Neg_ELECON_Q2FY27 (pass-through bullet)"
segments:
  - {name: "Gear division", what_it_does: "industrial gearboxes: helical and bevel helical, worm, planetary, marine, high-speed, central drive mill gearboxes", share: "78% of H1 FY27 revenue (Rs 903 of Rs 1,159 cr (d))", base: "H1 FY27 consolidated revenue", source: "deck p.15, p.28"}
  - {name: "CP business (within a division not stated; abbreviation not defined in pack)", what_it_does: "monthly price resets, shorter manufacturing cycles, per management", share: "roughly half of revenue", base: "not stated", source: "concall: Neg_ELECON_Q2FY27 'Margin Pressure from Input Cost Pass-Through Limits'"}
  - {name: "MHE division (material handling equipment)", what_it_does: "bulk MHE: stockyard machines, wagon tipplers, stackers and reclaimers, feeders, weighing, port equipment, conveyors; project-based", share: "22% of H1 FY27 revenue (Rs 256 of Rs 1,159 cr (d))", base: "H1 FY27 consolidated revenue", source: "deck p.15, p.30"}
  - {name: "Overseas subsidiaries: Benzlers (Sweden, Netherlands) and Radicon (UK, USA)", what_it_does: "screw jacks, shaft-mounted gearboxes, industrial reducers; plants at Helsingborg, Venlo, Elland, Elgin; assembly and repair centres in UK, Sweden, USA, Netherlands", share: "not_in_document", base: "n/a", source: "deck p.22, p.23, p.25"}
  - {name: "EIMCO Elecon (India) Ltd stake", what_it_does: "reclassified from associate to financial asset w.e.f. 23 Apr 2025; the pack does not say what it does", share: "not_in_document", base: "n/a", source: "deck p.18 footnote ***"}
  - {name: "Overseas acquisitions (under evaluation, none announced)", what_it_does: "small and medium companies in America and Europe, supplied and supported from India; no target size stated", share: "n/a", base: "n/a", source: "concall: Plan_ELECON_Q2FY27 (inorganic bullets)"}
company_leads_with:
  - {fact: "Overseas export order inflow H1 Rs 420 cr vs Rs 291 cr a year earlier (d: 420 / 291 = +44%); Q2 Rs 230 cr vs Rs 172 cr (d: +34%)", period: "H1 FY27 / Q2 FY27", base: "exports (management figure, not in deck)", source: "concall: Pos_ELECON_Q2FY27 (Overseas Expansion bullet)"}
  - {fact: "MHE order intake Rs 438 cr in H1 (+34.8% YoY) and Rs 253 cr in Q2 (+32.5%)", period: "H1 FY27 / Q2 FY27", base: "MHE division", source: "deck p.14, p.16"}
  - {fact: "Open order book Rs 1,635 cr at 30-Sep-26, +33.4% YoY vs Rs 1,226 cr. Gear Rs 1,056 cr (+37.0%), MHE Rs 579 cr (+27.3%)", period: "30-Sep-26", base: consolidated, source: "deck p.16; Gear p.13; MHE p.14"}
  - {fact: "Overseas revenue (exports and overseas subsidiaries) Rs 159 cr in Q2, +30.6% YoY; 27% of H1 FY27 revenue (Rs 309 cr)", period: "Q2 FY27; H1 FY27", base: consolidated, source: "deck p.11 (Q2); deck p.15 (H1 split)"}
  - {fact: "Gear EBIT Rs 108 cr in Q2, +27.2%; EBIT margin 22.1%, +290 bps. Gear order intake Rs 493 cr in Q2, -0.8% YoY (flat)", period: "Q2 FY27", base: "Gear division", source: "deck p.13"}
  - {fact: "Consolidated Q2 revenue Rs 639 cr, +10.5% YoY; EBITDA Rs 148 cr, +17.7%; EBITDA margin 23.1%, +140 bps", period: "Q2 FY27", base: consolidated, source: "deck p.10, p.18"}
  - {fact: "H1 FY27 revenue Rs 1,160 cr, +11.1% vs ADJUSTED H1 FY26 Rs 1,043 cr (excl. Rs 25 cr arbitration income); +8.5% vs reported Rs 1,069 cr", period: "H1 FY27", base: consolidated, source: "deck p.10, p.12, p.18"}
  - {fact: "P-17 Bravo defence order: budgetary offers submitted, final ordering deferred; award expected around the start of FY29 after the next RFP step; Elecon expected as single bidder, 2-3 years execution", period: "next financial year", base: "defence (Indian Navy follow-on to P-17 Alpha)", source: "concall: Plan_ELECON_Q2FY27 (P-17 Bravo bullets)"}
kpis:
  - {id: order_intake, name_in_document: "Order intake (consolidated), Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.16", kind: own, latest: {value: 746, period: "Q2 FY27", base: consolidated, source: "deck p.10"}}
  - {id: open_order_book, name_in_document: "Open order as on 30 Sep 2026, Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.16", kind: own, latest: {value: 1635, period: "30-Sep-26", base: consolidated, source: "deck p.10"}}
  - {id: gear_ebit_margin, name_in_document: "EBIT margin, Gear division", unit: "%", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 22.1, period: "Q2 FY27", base: "Gear division", source: "deck p.13"}}
  - {id: mhe_ebit_margin, name_in_document: "EBIT margin, MHE division", unit: "%", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 20.2, period: "Q2 FY27", base: "MHE division", source: "deck p.14"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.10, p.18", kind: own, latest: {value: 23.1, period: "Q2 FY27", base: consolidated, source: "deck p.10"}}
  - {id: overseas_revenue_share, name_in_document: "Consolidated revenue split, overseas", unit: "%", disclosed: yes, where: "deck p.15", kind: own, latest: {value: 27, period: "H1 FY27", base: consolidated, source: "deck p.15"}}
  - {id: export_order_inflow, name_in_document: "Export order inflow (management figure)", unit: "Rs cr", disclosed: yes, where: "concall: Pos_ELECON_Q2FY27 (Overseas Expansion bullet)", kind: own, latest: {value: 230, period: "Q2 FY27", base: "exports", source: "concall: Pos_ELECON_Q2FY27 (Overseas Expansion bullet)"}}
  - {id: working_capital_days, name_in_document: "Working capital cycle (days)", unit: "days", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 89, period: "H1 FY27", base: consolidated, source: "deck p.17 (FY26: 98)"}}
  - {id: borrowings_ex_leases, name_in_document: "Borrowings (current and non-current), Rs cr", unit: "Rs cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 0, period: "30-Sep-26", base: consolidated, source: "deck p.19 (dash in both rows)"}}
  - {id: capacity_utilisation, name_in_document: "Capacity utilisation (about 60%, per management)", unit: "%", disclosed: yes, where: "concall: Plan_ELECON_Q2FY27 (capacity bullets)", kind: own, latest: {value: 60, period: "Q2 FY27 call (Oct 2026)", base: "not stated", source: "concall: Plan_ELECON_Q2FY27 (capacity bullets)"}}
  - {id: industry_heavy_gearbox_cagr, name_in_document: "Heavy-duty industrial gearbox market CAGR through FY30 (industry estimate cited by management)", unit: "%", disclosed: yes, where: "concall: Plan_ELECON_Q2FY27 (market bullet 1); Pos_ELECON_Q2FY27", kind: industry, latest: {value: 8, period: "through FY30", base: "market, not company", source: "concall: Plan_ELECON_Q2FY27 (market bullet 1)"}}
guidance:
  - {item: "Revenue growth, FY27 full year. Perimeter: consolidated (per Plan file). Status conflicts across files: see flags", status: given, value: "around 15% (mid-double-digit)", source: "concall: Plan_ELECON_Q2FY27 'Full-year revenue growth guidance'; OverallSummary 'roughly 15% full-year growth'"}
  - {item: "Revenue growth, rest of FY27 (H2). Perimeter: consolidated (per Plan file)", status: given, value: "medium double-digit (OverallSummary); double-digit (Plan)", source: "concall: OverallSummary; Plan_ELECON_Q2FY27 'double-digit consolidated revenue growth for the remaining part of the year'"}
  - {item: "EBITDA margin, rest of FY27. Perimeter not stated", status: given, value: "at least last year's level (FY26 22.1%, deck p.42); H1 FY27 22.2%", source: "concall: OverallSummary; Plan_ELECON_Q2FY27 (margin bullets); deck p.42 for FY26"}
  - {item: "MHE EBIT margin. Perimeter: MHE division", status: given, value: "22% to 24%; Plan says full-year, Pos says 'over time'; expected to improve in Q3 and Q4", source: "concall: Plan_ELECON_Q2FY27 (MHE margin bullets); Pos_ELECON_Q2FY27 (Material Handling bullet)"}
  - {item: "Gear EBIT margin target. Perimeter: Gear division", status: given, value: "20% to 22% (reaffirmed); Q2 actual 22.1% (deck p.13)", source: "concall: Plan_ELECON_Q2FY27 (gear margin bullet)"}
  - {item: "Overseas share of turnover by FY30. Perimeter not stated; current 27% H1 FY27 (deck p.15)", status: given, value: "50%", source: "concall: Plan_ELECON_Q2FY27 'confident of reaching 50% of turnover from overseas markets by FY30'"}
  - {item: "Revenue by FY30. Perimeter not stated; management confidence, not a formal guidance", status: given, value: "Rs 5,000 cr", source: "concall: Plan_ELECON_Q2FY27 ('confidence in reaching INR 5,000 crore of revenue by FY30')"}
  - {item: "Three-year capex programme. Amount not in this document", status: not_in_this_document, value: null, source: "deck (whole): no capex amount; concall: Plan_ELECON_Q2FY27 'three-year capital expenditure program remains on track' (no figure)"}
  - {item: "Overseas acquisitions. Target size not given", status: none_stated_by_company, value: null, source: "concall: Plan_ELECON_Q2FY27 (inorganic bullets: 'no further detail on target size')"}
  - {item: "P-17 Bravo award timing. Perimeter: defence order to Elecon", status: given, value: "award expected around the start of FY29", source: "concall: Plan_ELECON_Q2FY27 (P-17 Bravo bullets)"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [pe_on_5y_avg_eps, open_order_book_growth]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak; Elecon's own EPS history swings with one-offs such as the arbitration income and the EIMCO revaluation gain)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Gear (the larger division) is an industrial equipment maker, so P/E on the 5-year average EPS read with order growth fits; the order book is disclosed, so order growth is used and the end-market-sales fallback in the note is not needed."
  follows: "infra/capital_goods note section 4 (default kept; order book is disclosed, so order growth is used)"
  sotp_parts:
    - {part: "Gear division (industrial gearboxes; equipment maker)", method: "earnings multiple on Gear EBIT, read with the Gear order book", input: "not_in_profile (divisional EBIT and order book are on deck p.13, not yet in valuation_inputs)"}
    - {part: "MHE division (project-based bulk handling; closer to order_book_contractor per template_fit_reason)", method: "order-book cover with an earnings multiple on MHE EBIT", input: "not_in_profile (divisional EBIT and order book are on deck p.14, not yet in valuation_inputs)"}
  needs_input: ["open_order_book_growth: order book and intake are in kpis (deck p.10, p.16); growth rate not computed by code", "sotp_parts: divisional EBIT for Gear and MHE and a peer multiple for each; manager to decide whether a two-part view is wanted or the group P/E is enough", "ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net cash; deck has a 30-Sep-26 balance sheet with lease liabilities counted in debt (deck p.17 note 3) and large current investments, so the net cash definition is not set", "40% power/infra end-market gate (note section 5): not stated as a share of revenue in the pack; deck p.29-p.30 list end-user industries only", "share count: implied only (profile valuation_inputs); not stated in the pack"]
valuation_inputs:
  - {fact: "Implied share count: Q2 FY27 PAT Rs 96 cr / EPS Rs 4.29 = 22.4 cr shares (d)", share_count: "not stated in pack; no fundraise seen in pack, so count is current", source: "deck p.18"}
  - {fact: "Cash Rs 125 cr; bank balances other than cash Rs 172 cr; current investments Rs 687 cr; non-current investments Rs 229 cr", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.19"}
  - {fact: "Lease liabilities Rs 361 cr (non-current 274 + current 87) (d); borrowings excluding leases nil", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.19; debt definition incl. leases in deck p.17 footnote 3"}
  - {fact: "Management says net cash about Rs 700 cr; not reconciled to the deck balance sheet (see flags)", balance_sheet_date: "not stated", base: "not stated", source: "concall: Pos_ELECON_Q2FY27 (Strengthened Balance Sheet bullet); OverallSummary"}
  - {fact: "Shareholders' funds Rs 2,509 cr; FY26 PAT Rs 341 cr, FY26 EPS Rs 15.20", balance_sheet_date: "30-Sep-26 (funds); FY26 (PAT, EPS)", base: consolidated, source: "deck p.19 (funds); deck p.42 (FY26 PAT, EPS)"}
  - {fact: "H1 FY27 consolidated: revenue Rs 1,160 cr, EBITDA Rs 257 cr, EBIT Rs 236 cr, PAT Rs 167 cr", period: "H1 FY27", base: consolidated, source: "deck p.18"}
  - {fact: "Interim dividend declared Rs 0.50 per share", period: "Q2 FY27 call", base: "per share", source: "concall: Pos_ELECON_Q2FY27 (Capital Allocation bullet)"}
  - {fact: "EIMCO Elecon stake: carrying value not in pack; non-current investments of Rs 229 cr at 30-Sep-26 (composition not stated)", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.18 footnote ***, deck p.19"}
  - {fact: "Overseas subsidiaries (Benzlers, Radicon): revenue and profit not disclosed in pack", period: "n/a", base: "n/a", source: "deck p.22-p.25 (footprint only)"}
  - {fact: "Broker target price: none in pack", period: "n/a", base: "n/a", source: "no broker report in pack"}
break_signals:
  - {signal: "MHE Q2 EBIT Rs 31 cr vs Rs 35 cr a year ago; EBIT margin 20.2% vs 25.7% (d: 5.5-point drop)", source: "deck p.14"}
  - {signal: "Gear order intake flat in Q2 (Rs 493 cr vs Rs 497 cr, -0.8%); H1 +8.8%", source: "deck p.13"}
  - {signal: "H1 FY27 EBIT Rs 236 cr, -5.8% YoY; H1 gross margin 45.8% vs 47.5%, -160 bps", source: "deck p.18"}
  - {signal: "FY26 operating cash flow Rs 312 cr vs Rs 425 cr in FY25; FY26 working-capital change Rs -117 cr", source: "deck p.44"}
  - {signal: "Input-cost pass-through limits: CP business (roughly half of revenue) and MHE; margin pressure already visible", source: "concall: Neg_ELECON_Q2FY27 'Margin Pressure from Input Cost Pass-Through Limits'"}
  - {signal: "Execution slowed by monsoon-related project lethargy; capacity utilisation about 60% with bottlenecks", source: "concall: Neg_ELECON_Q2FY27 'Execution Delays'; Plan_ELECON_Q2FY27 (capacity bullets)"}
  - {signal: "Macro, geopolitical and rupee/steel input-cost risks named by management", source: "concall: Neg_ELECON_Q2FY27 'External and Macro Input Cost Risk'"}
web_facts: []
flags:
  - {type: guidance_conflict, detail: "FY27 revenue growth about 15% full year (Plan, OverallSummary) vs 15% for H2 only (Plan), about +12% full year."}
```

## B. KPI values for ELECON (`cycles/2026Q4/data/kpi/kpi_values.csv`, 38 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 639 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 148 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 23 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 20 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 10 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 33 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 125 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 96 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 4.29 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 10.9071 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 272.65 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1034 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 244.69 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 59.2746 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_intake |  | Q2 FY27 | 746 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-14 | extract | ok | +8.4% YoY printed |
| open_order_book |  | 30-Sep-26 | 1,635 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-14 | extract | ok | 33% YoY increase printed |
| gear_ebit_margin |  | Q2 FY27 | 22.1% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-14 | extract | ok | Q2 FY26 19.2% |
| mhe_ebit_margin |  | Q2 FY27 | 20.2% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-14 | extract | ok | Q2 FY26 25.7% |
| ebitda_margin | yes | Q2 FY27 | 23.1% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10-14 | extract | ok | Q2 FY26 21.7% |
| overseas_revenue_share |  | H1 FY27 | 27% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10-14 | extract | ok | domestic 73% on same page |
| export_order_inflow |  | Q2 FY27 | 230 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_ELECON_Q2FY27_6adad7127338a8ce7d439b81.js | 2026-10-22 | extract | ok | management figure from concall; H1 FY27 INR 420 crore |
| working_capital_days |  | H1 FY27 | 89 |  |  |  | days | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10-14 | extract | ok | FY26 98 days on same page |
| borrowings_ex_leases |  | 30-Sep-26 | - |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.19 | 2026-10-14 | extract | ok | printed as dash (nil) for current and non-current borrowings; lease liabilities excluded |
| capacity_utilisation |  | Q2 FY27 call (Oct 2026) | 60% |  |  |  | % | not stated | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | extract | ok | printed as about 60%; management statement |
| industry_heavy_gearbox_cagr |  | through FY30 | 8% |  |  |  | % | not stated | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | extract | ok | industry estimate cited by management, not a company figure; printed as approximately 8% |
| order_inflow_book | yes | Q2 FY27 | 746 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-14 | extract | ok | order intake; open order book 1,635 on same page |
| power_infra_share | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck; no end-market share printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27_full_year_perimeter_ | roughly 15% full-year growth | FY27 full year | concall/Q2FY27/OverallSummary_ELECON_Q2FY27_6adad7127338a8ce | 2026-10-22 | ok | Plan file says the 15% guidance is for H2 FY27; sources conflict |
| guidance_revenue_growth_rest_of_fy27_h2_perimeter | double-digit consolidated revenue growth for the remaining part of the year | rest of FY27 | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok |  |
| guidance_ebitda_margin_rest_of_fy27_perimeter_not | a minimum EBITDA margin at last year's level | rest of FY27 | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok | perimeter not stated |
| guidance_mhe_ebit_margin_perimeter_mhe_division | guided to maintain full-year margins in the 22% to 24% range | full year | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok | MHE EBIT margin |
| guidance_gear_ebit_margin_target_perimeter_gear_d | reaffirmed its 20% to 22% EBIT margin target for the gear business | not stated | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok |  |
| guidance_overseas_share_of_turnover_by_fy30_perim | confident of reaching 50% of turnover from overseas markets by FY30 | by FY30 | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok | current overseas share 27% in H1 FY27 (deck p.15) |
| guidance_revenue_by_fy30_perimeter_not_stated_man | confidence in reaching INR 5,000 crore of revenue by FY30 | by FY30 | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok | management confidence, not formal guidance; perimeter not stated |
| guidance_three_year_capex_programme_amount_not_in | three-year capital expenditure program remains on track | three-year programme | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok | no amount given in deck or concall |
| guidance_overseas_acquisitions_target_size_not_gi | not given |  |  |  | not_disclosed | concall: company gave no target size, scale or manufacturing detail for overseas acquisitions |
| guidance_p_17_bravo_award_timing_perimeter_defenc | expect order award to begin in FY29 | FY29 | concall/Q2FY27/Plan_ELECON_Q2FY27_6adad7127338a8ce7d439b81.j | 2026-10-22 | ok | another Plan bullet says award possible in Q2 or Q3 of next FY; sources conflict |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps', 'open_order_book_growth']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ["pe_ltm alone (flatters at a cycle peak; Elecon's own EPS history swings with one-offs such as the arbitration income and the EIMCO revaluation gain)", 'pb (equipment maker; book value is not the earning base)']
- reason: Gear (the larger division) is an industrial equipment maker, so P/E on the 5-year average EPS read with order growth fits; the order book is disclosed, so order growth is used and the end-market-sales fallback in the note is not needed.; follows: infra/capital_goods note section 4 (default kept; order book is disclosed, so order growth is used); needs input: ['open_order_book_growth: order book and intake are in kpis (deck p.10, p.16); growth rate not computed by code', 'sotp_parts: divisional EBIT for Gear and MHE and a peer multiple for each; manager to decide whether a two-part view is wanted or the group P/E is enough', 'ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net cash; deck has a 30-Sep-26 balance sheet with lease liabilities counted in debt (deck p.17 note 3) and large current investments, so the net cash definition is not set', '40% power/infra end-market gate (note section 5): not stated as a share of revenue in the pack; deck p.29-p.30 list end-user industries only', 'share count: implied only (profile valuation_inputs); not stated in the pack']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 10179.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -580.7 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1034.0 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 327.8 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 9599.2 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 29.28 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 41.6033 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 32.6 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 13.9159 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 0.784 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 13.9159 (DB freeze 2026-12-04) |
| pb | 4.4148 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 10,180 cr; rank (trading universe) 593; GICS Heavy Electrical Equipment; last results 2026-10-14.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,212 cr | 209 cr | 17.3 | 140 cr | 6.37 | 14.3 | 0.13 | 223 cr | 201 cr |
| 2023 | 1,530 cr | 295 cr | 19.3 | 237 cr | 10.64 | 20.4 | 0.04 | 310 cr | 263 cr |
| 2024 | 1,937 cr | 437 cr | 22.5 | 356 cr | 15.63 | 24.7 | 0.04 | 365 cr | 333 cr |
| 2025 | 2,227 cr | 492 cr | 22.1 | 415 cr | 18.47 | 23.0 | 0.09 | 432 cr | 366 cr |
| 2026 | 2,366 cr | 328 cr | 13.9 | 341 cr | 18.47 | 15.9 | 0.12 | 314 cr | 195 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 245 cr; 1y / 3y TTM NI CAGR -52.688 / -5.745; quality comment: valid data
- Net cash Rs 581 cr at 31-Mar-26 (total debt 273 - cash 853, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,034 cr at 30-Sep-26; gross debt FY21 308, FY22 135, FY23 47, FY24 70, FY25 181, FY26 273. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.41; P/E 41.6; fwd P/E 1y / 2y 26.5 / 21.0
- Estimates: FY1 revenue growth 11.052; FY1 / FY2 EPS growth 56.779 / 98.036
- Price: close 453.65; change 1m / 3m / 6m / 1y 8.1% / 10.0% / -10.2% / -10.1%; distance from 52-week high -21.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 59.27% (0.00 pp), MF 6.73% (0.94 pp), FII 6.93% (-0.06 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 69.0162, STG 12.1406, LTG 58.9896, value 66.7155, RS 1y 34.2188, momentum 46.1424; bottom-quintile: stg [cutoff: 1.1653, got: 0.7028], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 91.5254 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1236 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 1.5663 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 6.7274 | >= 2.5 |
| default probability (SDP) | 0.0586 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     net_income_1y_cagr [cutoff: -28.9608, got: -52.6877],   stg_score [cutoff: 1.1653, got: 0.7028], .
Liquidity: avg Rs 80.8952 cr/day; % days 91.5254; one-mil % 0.1236; max 1.5663.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ELECON/quarterly.csv` <- https://www.screener.in/company/ELECON/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 508.0 | 5.0 | 112.0 | 22.0 | 14.0 | 111.0 | 88.0 | 3.91 |
| Dec 2024 | 529.0 | 12.0 | 143.0 | 27.0 | 17.0 | 140.0 | 108.0 | 4.79 |
| Mar 2025 | 798.0 | 41.0 | 195.0 | 24.0 | 21.0 | 192.0 | 146.0 | 6.53 |
| Jun 2025 | 491.0 | 25.0 | 130.0 | 27.0 | 108.0 | 207.0 | 175.0 | 7.82 |
| Sep 2025 | 578.0 | 14.0 | 126.0 | 22.0 | 18.0 | 113.0 | 88.0 | 3.91 |
| Dec 2025 | 552.0 | 4.0 | 109.0 | 20.0 | 19.0 | 94.0 | 72.0 | 3.21 |
| Mar 2026 | 746.0 | -7.0 | 158.0 | 21.0 | -84.0 | 40.0 | 6.0 | 0.27 |
| Jun 2026 | 521.0 | 6.0 | 109.0 | 21.0 | 22.0 | 93.0 | 70.0 | 3.14 |
| Sep 2026 | 639.0 | 11.0 | 148.0 | 23.0 | 20.0 | 125.0 | 96.0 | 4.29 |

## 3. Return since the last rebalance

- infra: 10.4% (2026-09-16 -> 2026-12-03); vs benchmark 3.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ELECON/Q2FY27/`)

Call: 2026-10-22; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/86870.pdf

**Summary**

Management said the quarter showed solid acceleration, with revenue from operations rising 10.5% year on year to INR 639 crores and EBITDA up 17.7% to INR 148 crores, lifting the margin to 23.1%. Against a challenging macro backdrop, they said Q2 and H1 FY27 were broadly in line with expectations, supported by the resilience of the diversified Gear and MHE businesses and a stronger overseas mix. Gear revenue grew 10.6% to INR 488 crores, helped by exports, while MHE revenue rose 10.4% to INR 151 crores as project clearances improved and execution recovered through the quarter. Management highlighted that Gear margins are moving back toward the 20% to 22% range and reiterated full-year MHE EBIT margin guidance of 22% to 24%. They also pointed to a stronger balance sheet, with no conventional borrowings and net cash of about INR 700 crores, alongside a normalized working capital cycle and an on-track capex program. For the rest of the year, they expect medium double-digit revenue growth, roughly 15% full-year growth, and EBITDA margins at least at last year’s level despite near-term market softness and macro uncertainty.

**Positives**

- **Strong India Industrial Demand and Large Addressable Market**: India’s industrial outlook remains supportive, underpinned by public capital expenditure, infrastructure development and domestic manufacturing. Management highlighted demand from cement, power and the expected expansion in steel capacity as major growth drivers, while industry estimates point to the heavy-duty industrial gearbox market growing at about 8% CAGR through FY30. This backdrop creates a sizable multi-year opportunity for the company’s gear and material handling businesses, with structural demand expected to translate into sustained revenue growth.
- **Overseas Expansion and Export-Led Growth Momentum**: The company is seeing strong traction in overseas markets, with export orders increasing materially and international sales becoming a larger share of revenue. Q2 export order inflow rose to INR 230 crore from INR 194 crore in Q1 and INR 172 crore in the prior-year quarter, while H1 export order inflow reached INR 420 crore, up from INR 291 crore a year earlier. Overseas revenue also grew strongly, and management sees significant future upside in the United States, the Middle East, Africa, Europe and the U.K., supported by improving references across industries and a stated ambition to reach 50% of turnover from overseas markets by FY30.
- **Gear Division Strengthening Through Growth, Margins and Order Visibility**: The Gear division continues to be a core strength, delivering solid revenue growth, improving profitability and a stronger backlog. Q2 revenue rose 10.6% year on year to INR 488 crore, H1 revenue increased 13.1% to INR 903 crore, and H1 EBIT expanded 21.8% to INR 182 crore with margin at 20.2%. Management also said the business is moving back toward its long-standing 20% to 22% EBIT margin target, helped by pricing actions, a better product mix and higher-margin export orders, while the open order book increased 37% year on year to INR 1,056 crore, providing strong second-half visibility.
- **Material Handling Recovery and Improving Execution Pipeline**: The Material Handling Equipment division showed a clear improvement in execution and order conversion, indicating that earlier project-clearance delays are easing. Q2 revenue grew 10.4% year on year to INR 151 crore, H1 revenue rose 4.5% on an adjusted basis, and order intake accelerated sharply to INR 253 crore in Q2 and INR 438 crore in H1, with the order book reaching INR 579 crore. Management expects the division to accelerate further in H2 FY27, while maintaining its 22% to 24% EBIT margin guidance over time as scale builds and execution normalizes.
- **Healthy Profitability and Operating Leverage**: The company delivered solid operating performance, with revenue growth translating into even stronger EBITDA expansion and stable underlying margins. Q2 revenue increased 10.5% year on year to INR 639 crore, EBITDA rose 17.7% to INR 148 crore, and EBITDA margin expanded to 23.1%, showing that profitability improved faster than sales. For H1 FY27, revenue grew 11.1% on an adjusted basis, EBITDA rose 11.4%, and margins remained broadly stable, reinforcing the company’s ability to scale while preserving earnings quality.
- **Strengthened Balance Sheet and Financial Flexibility**: The company’s financial position improved further, supporting future growth and operational flexibility. It ended the period with shareholders’ funds of INR 2,509 crore, no conventional borrowings and a net cash position of about INR 700 crore, while working capital normalized to 89 days from 98 days in FY26. The long-term credit rating was upgraded to AA Positive and the short-term rating remained at A1+, and collateral security was released by the lead banker on working capital limits, all of which point to a stronger credit profile and improved financing flexibility.
- **Order Book Visibility and Near-Term Execution Support**: Visibility for the second half improved meaningfully as the company converted pipeline into executable backlog. Management described orders as firm and fixed, noted that manufactured goods are already produced and awaiting delivery, and highlighted a healthy order book that should support sizable deliveries before March. Improved customer clearances, stronger execution in both the Gear and MHE divisions, and a recovering demand environment collectively support better second-half revenue recognition and a more constructive near-term operating outlook.
- **Competitive Advantages in Specialized Engineering and Manufacturing**: The company’s differentiated product portfolio and manufacturing capabilities continue to strengthen its competitive position. Management highlighted strengths in marine defense, high-speed and coal mill gearboxes, along with the ability to deliver customized, high-precision solutions and faster delivery than many peers. An advanced manufacturing plant, strong infrastructure and deep application expertise support durable customer relationships in India and abroad, helping the company win complex applications that are harder for competitors to address.
- **Positive Capital Allocation and Shareholder Returns**: Management signaled disciplined capital allocation and an emphasis on shareholder value creation. The board declared an interim dividend of INR 0.50 per share, and the company reiterated that its three-year capex program remains on track. With strong net cash, improving working capital and a clear commitment to profitable growth, the company appears well positioned to invest selectively while still returning capital to shareholders.

**Negatives**

- **External and Macro Input Cost Risk**: The company faces ongoing downside risk from macroeconomic and geopolitical uncertainty, which management explicitly described as a reason for continued vigilance despite a favorable domestic demand backdrop. This is compounded by raw material volatility, steel price swings, rupee depreciation and persistent inflationary pressure, all of which can squeeze margins and create less predictable operating conditions. The risk is not limited to a single business line, but affects the broader operating environment and could weaken profitability if cost inflation or demand disruption persists.
- **Execution Delays and Near-Term Project Lethargy**: Near-term business execution has been slowed by weaker-than-expected monsoon conditions, which management said created lethargy in project activity and delayed delivery timelines. In addition, project clearances and execution timing have pushed some activity into later periods, contributing to temporary softness in operational momentum. Although the company expects improvement in the second half, these delays have already affected near-term performance and remain a risk to timing of revenue recognition and execution efficiency.
- **Margin Pressure from Input Cost Pass-Through Limits**: A recurring negative theme is pressure on margins from limited ability to pass through raw material costs quickly, especially in the CP and MHE businesses. The CP business, which represents roughly half of revenue, uses monthly price resets and shorter manufacturing cycles, reducing immediate protection against input-cost increases. MHE is also more vulnerable because it is project-based and depends on order mix, making pricing less flexible than the gear business. These structural limitations have already contributed to margin pressure and could continue to restrain profitability if commodity inflation persists or order mix remains unfavorable.
- **Profitability Drag from Adverse Order Mix**: Management attributed recent margin decline in MHE to a less favorable order mix and the lower quality of orders received, with some of the quarterly weakness also tied to the timing of project clearances. This shows that profitability is not only exposed to cost inflation but also to the composition and timing of incoming work. While margins are expected to recover as scale builds later in the year, the current order mix has already weighed on results and remains a risk to consistent margin delivery.

**Plans / guidance**

- The Indian heavy-duty industrial gearbox market is expected to grow at approximately 8% CAGR through FY30, driven by capacity creation, brownfield modernization and demand for efficient, reliable solutions.
- Management reiterated a strategic focus on expanding overseas markets, deepening the domestic footprint and executing with discipline to convert opportunities into profitable revenue growth.
- Management reiterated a focus on protecting margins, strengthening earnings quality and allocating resources to areas where the company has a durable competitive advantage.
- The MHE division is positioned as a growing engine, supported by engineering capabilities and leadership in bulk material handling, with plans to expand in core industrial sectors and improve execution.
- Management outlined second-half priorities around expanding the order pipeline, broadening market reach, maintaining execution discipline, and sustaining profitable growth through a volatile market environment.
- The company reiterated its long-term strategy to extend reach across markets and applications, expand engineering capabilities, and execute consistently.
- R&D, technology and production development spending is being directed toward practical customer benefits, with the stated goal of improving efficiency, reliability and life-cycle value while broadening the company’s addressable market and supporting a scalable growth platform.
- Management said the company’s three-year capital expenditure program remains on track, indicating continued commitment to planned investment spending.
- Management set second-half priorities around accelerating MHE execution, converting the order pipeline, sustaining margins, and advancing the international strategy, while noting macro uncertainty and inflationary pressures; the company expects medium double-digit consolidated revenue growth for the rest of the year and minimum EBITDA margin at last year’s level.
- Management guided to double-digit consolidated revenue growth for the remaining part of the year, alongside a minimum EBITDA margin at last year’s level.
- The company said it has the financial capacity and operating capabilities to deliver profitable growth and build a stronger, more diversified Elecon.
- Management expects demand momentum to improve after Diwali and continue through March, supporting stronger H2 performance.
- The company has a healthy order book, with orders described as firm, fixed, and largely executable, and expects to deliver a sizable amount before March as project momentum improves after Diwali.
- Management said the business has done well so far and expects to perform even better in the second half of the year.
- Full-year revenue growth guidance was set at mid-double-digit levels, around 15%, while management cited improved execution in recent months but also warned on macroeconomic, geopolitical, and inflationary headwinds.
- The company maintained an EBITDA margin of 22.2% in H1 and expects to preserve margin levels, supported by back-to-back price locking on current orders.
- Revenue guidance was set at mid-double-digit growth, with management indicating the target could be around 15% for the year, underpinned by better execution recently seen.
- EBITDA margin for H1 was maintained at 22.2%, and management believes the company should be able to sustain roughly the same level going forward.
- For P-17 Bravo, the company has submitted budgetary offers to shipyards, but final ordering remains deferred, with management expecting a possible award in Q2 or Q3 of the next financial year.
- The MHE division is guided to maintain full-year margins in the 22% to 24% range, indicating management expects recent margin softness to remain within its target band.

**Delivered this quarter (executed actions)**

- Elecon Engineering filed its Q2 and H1 FY27 earnings press release, investor presentation, and conference call transcript with the stock exchanges under Regulation 30 and made them available on its company website and investor website.
- In Q2 FY27, consolidated revenue from operations increased 10.5% year on year to INR 639 crores from INR 578 crores in Q2 FY26 and rose 22.7% sequentially from INR 521 crores in Q1 FY27.
- EBITDA grew 17.7% year on year to INR 148 crores in Q2 FY27, with EBITDA margin expanding 140 basis points to 23.1%, while PAT increased 9.8% to INR 96 crores with PAT margin at 15.1%.
- On an H1 FY27 basis, revenue grew 11.1% on a like-for-like basis after adjusting for prior-year one-time arbitration income, EBITDA rose 11.4% to INR 257 crores, and EBITDA margin was sustained at 22.2% versus 22.1% in the adjusted prior period.
- The Gear division reported Q2 revenue of INR 488 crores, up 10.6% year on year, with 30.3% growth in overseas markets, and accounted for about 76% of consolidated revenue in the quarter.
- For H1 FY27, the Gear division delivered revenue of INR 903 crores, up 13.1% year on year, and EBIT of INR 182 crores, up 21.8%, with margin improving to 20.2%.
- Q2 Gear EBIT margin expanded 290 basis points to 22.1%, supported by a price hike, a better product mix, and a higher share of export orders, including some export execution shifted from Q1 into Q2.
- Gear order intake was INR 493 crores in Q2 FY27 and INR 1,063 crores in H1 FY27, up 8.8% year on year, while the open order book reached INR 1,056 crores, up 37% year on year.
- The Material Handling Equipment division generated Q2 revenue of INR 151 crores, up 10.4% year on year from INR 137 crores, and H1 revenue of INR 256 crores, up 4.5% over the adjusted prior period.
- MHE order intake rose 32.5% year on year in Q2 to INR 253 crores, including INR 68 crores of overseas orders, while H1 order intake increased 34.8% to INR 438 crores and the open order book reached INR 579 crores, up 27.3% year on year.
- The two MHE orders referenced previously moved into execution, with significant invoicing recognized in Q2 and additional billing during the quarter.
- Export order inflow was INR 230 crores in Q2 versus INR 194 crores in Q1 and INR 172 crores in Q2 last year, while H1 export order inflow increased to INR 420 crores from INR 291 crores in the prior-year period.
- Overseas revenue reached INR 159 crores in Q2 FY27, up 30.6% year on year, and INR 309 crores in H1 FY27, up 26.2%, lifting international sales to 27% of consolidated revenue.
- The international order book stood at INR 326 crores, and the company said its overseas business remains integrated across subsidiaries and direct shipments from India.
- Management said the company secured approximately USD 9 million of MHE orders in the first half, supporting its international expansion in that division.
- Working capital normalized to 89 days from 98 days in FY26, and the company maintained a net cash position of about INR 700 crores with no conventional borrowings.
- Shareholders' funds stood at INR 2,509 crores, and the company’s lead banker released collateral security on both fund-based and non-fund-based working capital limits, removing hypothecation on movable and immovable properties including plant and machinery.
- The long-term credit rating was upgraded from AA Stable to AA Positive, while the short-term rating was reaffirmed at A1+.
- The board declared an interim dividend of INR 0.50 per equity share.
- Management said orders remain firm and fixed, with manufactured goods already produced and awaiting customer delivery.
- ... more in `stocks/ELECON/concall/Q2FY27/` (Plan_*, Exec_*)

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.0** (previous 6.0 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / industrial machinery (gears and material handling)

**MGS (management narrative): 8** (previous NA)
- Gear division open order book at INR 1,056 crore, up 37% YoY, providing strong H2 execution visibility
- Q2FY27 delivered results: revenue INR 639 crore (+10.5% YoY), EBITDA INR 148 crore (+17.7% YoY), margin expanded to 23.1%
- Gear EBIT margin back to 22.1% in Q2; H1 Gear EBIT INR 182 crore (+21.8% YoY) with 20.2% margin, reinforcing margin recovery trend toward 20–22% target
- Export momentum evidenced: Q2 export order inflow INR 230 crore (vs INR 172 crore YoY); Q2 overseas revenue INR 159 crore (+30.6% YoY); international order book INR 326 crore
- MHE order intake acceleration: INR 253 crore in Q2 and INR 438 crore in H1; MHE order book at INR 579 crore (+27.3% YoY), supporting near-term deliveries
- Management guidance: medium double-digit H2 growth and ~15% FY27 growth with margins at least at last year’s level; many orders described as firm/fixed with goods already produced and awaiting delivery
- Strengthened balance sheet and financing flexibility: net cash ~INR 700 crore, long-term rating upgraded to AA Positive, working capital cycle improved to 89 days

**RSS (risks from the call): 7** (previous NA)
- Macro and input-cost risks flagged: steel price swings, rupee depreciation, and inflation could squeeze margins and demand amid geopolitical uncertainty
- Execution risk acknowledged: monsoon-led lethargy and project clearance timing slowed near-term execution and pushed some activity later, affecting revenue timing
- Structural margin exposure: limited pass-through in CP (~half of revenue) and MHE businesses increases vulnerability to commodity inflation and order mix
- Order-mix risk: MHE margins recently weighed by less favorable mix; recovery expected with scale, but mix remains a profitability swing factor
- Mitigations outlined: back-to-back price locking on current orders; pricing strategy paired with supply-chain cost locking; Q2 raw material volatility stabilized
- Improving execution visibility: orders are firm/fixed with manufactured goods ready for delivery; customer clearances improved, aiding H2 performance
- Financial resilience reduces risk severity: net cash ~INR 700 crore, normalized working capital (89 days), and rating upgrade to AA Positive; no legal/regulatory issues disclosed
- Defense order P-17 Bravo explicitly deferred with award now expected around FY29, highlighting timing risk but bounded to a future pipeline item rather than core current operations

**BOS (brokers' opinion): 7** (previous 7)
- Axis Direct reiterates Buy with TP Rs 610 vs CMP Rs 493 (+24%), signalling upside conviction
- Specific drivers cited: consolidated order book Rs 1,635 Cr (up 34% YoY) and healthy Gear/MHE inflows (Gear Rs 493 Cr; MHE Rs 253 Cr) underpin near-term revenue
- Execution catalysts identified: MHE execution expected to normalise in H2 and international deliveries already contributing (Q2FY27 international revenue Rs 159 Cr)
- Margin expansion thesis tied to Gear division’s favourable mix and pricing discipline; supports earnings bridge
- Longer-term growth ambition noted (Rs 5,000 Cr revenue by FY30 with ~50% overseas mix), adding a structural element to the upside case
- Model rolled to Sep’28E with 22x multiple; TP raised despite estimate tweaks, indicating continued thesis confidence

**BRS (brokers' risks): 8** (previous 7)
- Key downside flagged: execution risk on order conversion and overseas traction — if these slip, earnings/valuation need revision
- Macro/sector exposure: delays or moderation in industrial capex and export-market weakness could impact inflows and growth
- Operational risks: working-capital discipline critical; receivables elongation or capex timing slippage could strain liquidity/coverage
- Input-cost/macro volatility cited as a headwind (raw-material swings, supply-chain disruptions)
- No governance, regulatory, or enforcement actions flagged; risk_factors list is null and no severe issues raised in page_themes
- Broker sentiment aligned on Buy with consistent recommendation history, indicating risks viewed as manageable rather than thesis-breaking

**NPS (news positives): 8** (previous 5)
- Q2 FY27 results named and quantified: consolidated net profit Rs 963.5 mn (+10% YoY) and revenue Rs 6.39 bn (+10.5% YoY), a clear company-specific beat item (14 Oct 2026)
- Order book/visibility strengthened: open order book Rs 10.56 bn (+37% YoY) with H1 order intake Rs 10.63 bn (+8.8% YoY) and Q2 intake Rs 4.93 bn (14 Oct 2026)
- Market reaction and capital return: stock up >14% intraday (biggest in >2 years) alongside an interim dividend of Rs 0.5/share (14 Oct 2026)
- Record backlog cited: consolidated order book Rs 1,518 crore and Q1 FY27 inflows Rs 755 crore (+23% YoY), indicating multi-quarter revenue visibility (28 Sep 2026)
- Operating drivers: Gear division revenue Rs 416 crore (+16% YoY), order book Rs 1,043 crore (+47% YoY); exports Rs 151 crore (+21.9% YoY) plus a Rs 21-crore overseas port equipment order (28 Sep 2026)
- External validation: BUY call and pick-of-the-week from Axis Securities (TP Rs 505) and positive stance from SBI Securities (28 Sep 2026)

**NNS (news negatives): 10** (previous 5)
- No article in the window met the NNS margin filter (margin ≤ −0.2); negative candidate pool is empty
- No news reported any enforcement action (CBI/SEBI/ED/IT), fraud/accounting issues, or default/bankruptcy — no auto-cap triggers observed
- The only item with some negative tone (MHE division revenue −2.9% YoY on execution delays) carried mixed sentiment and was paired with stronger order intake and an improving execution outlook, not a severe company-specific setback (28 Sep 2026)
- Administrative disclosures (board meeting schedule, trading window closure) are routine and not adverse (01 Oct 2026)

## 6. Broker reports (S3 `aiBrokerReport_output/ELECON/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Axis Direct, 2026-10-16** (Q2FY27): Buy; TP 610 (previous 600); CMP 493  [`Main_ELECON_Q2FY27_8855044863e938c613bdef7f.json`]

Thesis: Elecon's revenue visibility is supported by a materially larger consolidated order book (strengthened 34% YoY to Rs 1,635 Cr as of Sep'26) and healthy order inflows across its Gear and MHE divisions, which underpins near-term top-line momentum. The Gear division is driving margin expansion as higher-margin catalogue and engineered solutions, improved pricing discipline and favourable product mix lifted Gear EBIT and margins, while MHE execution recovery and international deliveries are beginning to contribute meaningfully to revenue. The stock-level thesis is a play on conversion of the strong order backlog, continued margin recovery in MHE and acceleration in overseas revenue growth (including the stated ambition to target Rs 5,000 Cr revenue by FY30 and ~50% overseas mix) — if execution on these fronts slips, the earnings and valuation bridge envisaged by the call would need to be revised down.

Catalysts: 

Risks: 

Q1FY27 reports (for TP changes): Axis Direct: Buy TP 600

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ELECON/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-14 [Strong Q2 Financial Results and Positive Business Outlook; +0.9/-0.0]: Elecon Engineering reported robust financial performance for the September quarter (Q2), with consolidated net profit rising 10% year-on-year to 963.5 million rupees and revenue from operations jumping 10.5% year-on-year to 6.39 billion rupees. This positive news led to a significant increase in the company's share price, which rose over 14%, marking its biggest intraday percentage gain in more th
- 2026-10-01 [Upcoming Board Meeting for Financial Results and Dividend Consideration; +0.1/-0.1]: Elecon Engineering Company Ltd. has scheduled a Board Meeting for October 14, 2026. The key agenda items include the consideration and approval of the unaudited financial results (standalone and consolidated) for the quarter and half-year ended September 30, 2026. Additionally, the board will consider the declaration of an interim dividend on equity shares, if any. In compliance with SEBI regulati
- 2026-09-28 [Stock Performance & Analyst Confidence; +0.9/-0.0]: Elecon Engineering shares surged over 16% in five trading sessions, including a significant jump on a day of broader market decline. This strong performance is reinforced by 'BUY' recommendations from Axis Securities, which set a target price of Rs.505 (implying a 10% upside) and named it their 'pick of the week.' SBI Securities also maintains a positive outlook, attributing the company's potentia
- 2026-09-28 [Robust Order Book & Revenue Visibility; +0.95/-0.0]: The company reported a record consolidated order book of Rs.1,518 crore and strong Q1 FY27 order inflows of Rs.755 crore, marking a 23% year-on-year increase. These healthy backlogs across both Gear and Material Handling Equipment (MHE) divisions provide multi-quarter revenue visibility. Export orders secured in Q1 FY27 are expected to contribute to stronger revenue recognition from Q2 FY27, with 
- 2026-09-28 [Growth Drivers: Gear Division & International Expansion; +1.0/-0.0]: The Gear division is identified as the primary growth engine, with Q1 FY27 revenue rising 16% YoY to Rs.416 crore and its order book expanding 47% YoY to Rs.1,043 crore, driven by strong demand for high-value, customized products. Exports are also a significant growth driver, with overseas revenue increasing 21.9% YoY to Rs.151 crore, now contributing 29% to consolidated revenue. This internationa
- 2026-09-28 [MHE Division Performance & Outlook; +0.4/-0.3]: The Material Handling Equipment (MHE) division experienced a 2.9% YoY revenue decline in Q1 FY27 to Rs.105 crore, primarily attributed to project execution delays. However, underlying demand remains strong, as evidenced by a 38.1% YoY increase in order intake to Rs.185 crore and an expanded order book of Rs.475 crore. Project execution is anticipated to improve significantly from Q2 FY27.
- 2026-09-28 [Ambitious Long-Term Revenue Targets & Strategic Vision; +0.9/-0.0]: Elecon Engineering's management has set an ambitious long-term target of achieving Rs.5,000 crore in revenue by FY30, implying a compound annual growth rate (CAGR) of over 20%. The Gear business is projected to contribute 70-75% of total sales towards this goal, with overall growth expected to accelerate in the second half of FY27.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow and book** (`order_inflow_book`, shared; infra / capital_goods): as for heavy_electrical. row in B: 746 Rs cr (Q2 FY27, ok)
- **Power-gen / infra share of revenue** (`power_infra_share`, shared; infra / capital_goods): end-market share. row in B:   (Q2 FY27, not_disclosed)
- **EBITDA margin** (`ebitda_margin`, shared; infra / capital_goods): vs guidance. row in B: 23.1% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

