# POLYCAB: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Polycab India Limited**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POLYCAB/`.

- **infra** (SCTR_0005): held, start weight 6.46%; sub-sector **cables_wires** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **cables** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/POLYCAB.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: POLYCAB
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/POLYCAB.txt", kind: input_pack, period: "Q2 FY27 / H1 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (deck pages also show Q1 FY27, FY-end and Sep-25 columns)", doc_date: 2026-10-15}
  - {path: "cycles/2026Q4/stocks/POLYCAB/concall/Q2FY27/OverallSummary_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-19}
  - {path: "cycles/2026Q4/stocks/POLYCAB/concall/Q2FY27/Pos_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d.json", kind: concall_summary_pos, period: "Q2 FY27", doc_date: 2026-10-19}
  - {path: "cycles/2026Q4/stocks/POLYCAB/concall/Q2FY27/Neg_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d.json", kind: concall_summary_neg, period: "Q2 FY27", doc_date: 2026-10-19}
  - {path: "cycles/2026Q4/stocks/POLYCAB/concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d.json", kind: concall_summary_plan, period: "Q2 FY27 (outlook, multi-year targets)", doc_date: 2026-10-19}
business_type: commodity_converter
template_fit: partly_fits
template_fit_reason: "Wires and cables (copper and aluminium converter, spread on input cost) fits. FMEG (fans, lighting, consumer electricals, solar products) and EPC (milestone-based project contracts, Bharat Net and RDSS) do not fit this label; their revenue shares are not in the documents."
template_fit_source: "deck p.5, p.7, p.9, p.11; concall Plan (EPC, FMEG)"
segments:
  - {name: "Wires and cables (W&C)", what_it_does: "Cables and wires for government and private sectors, channel and institutional sales; the core growth engine", share: "not_in_document", base: "n/a", source: "deck p.7 (revenue growth 47% YoY Q2; EBIT margin 14.2% per concall Pos)"}
  - {name: "FMEG (fast-moving electrical goods)", what_it_does: "Consumer and electrical goods, six categories, solar products the largest growth driver; first double-digit EBIT margin", share: "(d) 9,931 / 98,989 = 10.0% of Q2 FY27 consolidated revenue (FMEG revenue as stated; intra-group basis not stated)", base: "Q2 FY27 consolidated revenue", source: "deck p.9 (Rs 9,931 Mn); deck p.4 (total)"}
  - {name: "EPC", what_it_does: "Milestone-based project contracts; depends on Bharat Net and RDSS projects; order book about Rs 9,000-10,000 cr", share: "not_in_document", base: "n/a", source: "deck p.11 (revenue +53% YoY Q2, +23% H1); concall Plan (order book, margin high single digit)"}
  - {name: "International business (exports, cross-segment)", what_it_does: "Exports to US, Europe, LATAM, Asia, Middle East; 94 countries", share: "5.0% of Q2 FY27 revenue; 4.2% of H1 FY27", base: "consolidated revenue", source: "deck p.7 (5.0%), deck p.16 (Rs 4,931 Mn Q2; Rs 7,601 Mn H1)"}
  - {name: "Data-centre products (in development)", what_it_does: "Products being developed for the data-centre segment; no revenue figure given", share: "not_in_document", base: "n/a", source: "concall: Pos_POLYCAB_Q2FY27 (Attractive Emerging Opportunities); Plan_POLYCAB_Q2FY27 (data center)"}
  - {name: "EHV plant (under construction)", what_it_does: "New EHV plant, now expected to be commissioned in FY28 (start could slip April-May)", share: "not_in_document", base: "n/a", source: "concall: Plan_POLYCAB_Q2FY27 (EHV plant)"}
company_leads_with:
  - {fact: "Q2 FY27 revenue Rs 98,989 mn, +53% YoY, +21% QoQ; H1 FY27 Rs 1,81,086 mn, +46% YoY", period: "Q2 FY27 and H1 FY27", base: "consolidated", source: "deck p.4, p.19 (note 1 consolidated basis)"}
  - {fact: "Q2 FY27 PAT Rs 9,900 mn, +43% YoY; PAT margin 10.0% (Q2 FY26 10.7%). H1 PAT Rs 17,867 mn, +38%", period: "Q2 FY27 and H1 FY27", base: "consolidated", source: "deck p.4, p.15"}
  - {fact: "FMEG Q2 revenue Rs 9,931 mn (more than doubled YoY) at a record 10.1% EBIT margin, seventh consecutive profitable quarter", period: "Q2 FY27", base: "FMEG segment", source: "deck p.9; concall: OverallSummary_POLYCAB_Q2FY27 (FMEG turnaround)"}
  - {fact: "W&C revenue +47% YoY in Q2; EBIT margin 14.2%, up about 90 bps QoQ", period: "Q2 FY27", base: "W&C segment", source: "deck p.7; concall: Pos_POLYCAB_Q2FY27 (Wires and Cables Growth)"}
  - {fact: "Exports Rs 4,931 mn in Q2, +85% QoQ (Rs 2,671 mn in Q1); share of revenue 5.0%", period: "Q2 FY27", base: "consolidated", source: "deck p.16 (exports table), deck p.7; concall: OverallSummary_POLYCAB_Q2FY27"}
  - {fact: "Q2 FY27 EBITDA Rs 14,225 mn, +39% YoY, margin 14.4%; EPC EBITDA -39% YoY on a one-off gain in Q2 FY26", period: "Q2 FY27", base: "consolidated (EPC segment for the one-off)", source: "deck p.15 (margin), deck p.11 (EPC one-off)"}
  - {fact: "Project Spring on track; FY30 guidance kept (no change stated); management will not guide revenue growth", period: "FY30 horizon", base: "n/a", source: "concall: OverallSummary_POLYCAB_Q2FY27; Plan_POLYCAB_Q2FY27 (revenue growth not guided)"}
kpis:
  - {id: revenue_quarter, name_in_document: "Revenue from Operations", unit: "Rs mn", disclosed: yes, where: "deck p.4, p.15", kind: own, latest: {value: 98989, period: "Q2 FY27", base: consolidated, source: "deck p.15"}}
  - {id: revenue_h1, name_in_document: "Revenue from Operations", unit: "Rs mn", disclosed: yes, where: "deck p.4, p.15", kind: own, latest: {value: 181086, period: "H1 FY27", base: consolidated, source: "deck p.15"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.4, p.15", kind: own, latest: {value: 14.4, period: "Q2 FY27", base: consolidated, source: "deck p.15"}}
  - {id: ebitda_margin_h1, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.4, p.15", kind: own, latest: {value: 14.1, period: "H1 FY27", base: consolidated, source: "deck p.15"}}
  - {id: pat_quarter, name_in_document: "PAT", unit: "Rs mn", disclosed: yes, where: "deck p.4, p.15", kind: own, latest: {value: 9900, period: "Q2 FY27", base: consolidated, source: "deck p.15"}}
  - {id: pat_margin, name_in_document: "PAT margin", unit: "%", disclosed: yes, where: "deck p.5, p.15", kind: own, latest: {value: 10.0, period: "Q2 FY27", base: consolidated, source: "deck p.15"}}
  - {id: wc_revenue_growth, name_in_document: "W&C revenue growth", unit: "% YoY", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 47, period: "Q2 FY27", base: "W&C segment", source: "deck p.7"}}
  - {id: fmeg_revenue, name_in_document: "FMEG revenue", unit: "Rs mn", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 9931, period: "Q2 FY27", base: "FMEG segment", source: "deck p.9"}}
  - {id: fmeg_ebit_margin, name_in_document: "FMEG EBIT margin", unit: "%", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 10.1, period: "Q2 FY27", base: "FMEG segment", source: "deck p.9"}}
  - {id: exports_share, name_in_document: "Exports Contribution (%)", unit: "%", disclosed: yes, where: "deck p.16, p.7", kind: own, latest: {value: 5.0, period: "Q2 FY27", base: consolidated, source: "deck p.16"}}
  - {id: net_cash, name_in_document: "Net Cash Position", unit: "Rs mn", disclosed: yes, where: "deck p.16; definition deck p.19 note 10", kind: own, latest: {value: 45199, period: "Sep-26", base: consolidated, source: "deck p.16"}}
  - {id: working_capital_days_closing, name_in_document: "Net Working Capital (days, closing)", unit: "days", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 11, period: "Q2 FY27 closing", base: consolidated, source: "deck p.18 (d) receivable 33 + inventory 86 - payable 108 = 11"}}
  - {id: working_capital_days_average, name_in_document: "Net Working Capital (days, average)", unit: "days", disclosed: yes, where: "deck p.18", kind: own, latest: {value: -2, period: "Q2 FY27 average", base: consolidated, source: "deck p.18 (d) 36 + 96 - 134 = -2"}}
  - {id: capex_h1, name_in_document: "Capex Spends", unit: "Rs mn", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 6090, period: "H1 FY27", base: consolidated, source: "deck p.16"}}
  - {id: operating_cash_flow_quarter, name_in_document: "Net Cash Flow from Operating Activities", unit: "Rs mn", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 8522, period: "Q2 FY27", base: consolidated, source: "deck p.16"}}
guidance:
  - {item: "Revenue growth", status: none_stated_by_company, value: null, source: "concall: Plan_POLYCAB_Q2FY27 (will not guide on revenue growth, copper-price effects)"}
  - {item: "Wires and cables growth", status: given, value: "1.5x market growth, about 12-13% if market grows about 7.8%; judged over 10-12 months", source: "concall: Plan_POLYCAB_Q2FY27 (long-term benchmark)"}
  - {item: "W&C margin", status: given, value: "normalise over the longer term in 11%-13%; near term above run rate; comfortable at higher end of long-term margin guidance", source: "concall: Plan_POLYCAB_Q2FY27"}
  - {item: "FMEG growth and margin", status: given, value: "growth 1.5x-2x industry; EBITDA margin aspiration 8%-10% by FY30 (EBIT already 10.1%)", source: "concall: Plan_POLYCAB_Q2FY27 (FMEG; Project Spring)"}
  - {item: "EPC margin", status: given, value: "high single digit, medium to long term; milestone-based", source: "deck p.11; concall: Plan_POLYCAB_Q2FY27 (EPC)"}
  - {item: "Project Spring (FY30)", status: given, value: "CAGR-based framework through FY30; margins may move between high single digit and high double digit, within guided range", source: "concall: Plan_POLYCAB_Q2FY27 (Project Spring); OverallSummary (FY30 guidance intact)"}
  - {item: "Working capital cycle", status: given, value: "trends back to long-term operating range of 45-50 days", source: "concall: Plan_POLYCAB_Q2FY27 (working capital)"}
  - {item: "Market size", status: given, value: "broader market about Rs 40,000-50,000 cr over 2-3 years (management view)", source: "concall: Plan_POLYCAB_Q2FY27 (market)"}
  - {item: "EHV plant commissioning", status: given, value: "FY28 (start could slip April-May of FY28)", source: "concall: Plan_POLYCAB_Q2FY27 (EHV plant)"}
  - {item: "Total FY27 capex", status: not_in_this_document, value: null, source: "deck (whole), concall summaries read; full transcript not in pack"}
  - {item: "Asier Metals and IBC matters: timing of final order", status: none_stated_by_company, value: null, source: "concall: Plan_POLYCAB_Q2FY27 (no timing commitment)"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm]
  cross_check: [pe_on_5y_avg_eps, ex_metal_volume_growth]
  not_used: ["pe_ltm alone (flatters at a margin peak)", "ev_per_tonne (rarely disclosed for cables)"]
  reason: "Wires and cables core is a converter spread valued on EV/EBITDA; FMEG (about 10% of revenue) and EPC are different businesses and are carried as separate parts."
  follows: "infra/cables_wires note section 4 (EV per tonne replaced by ex-metal volume growth read next to the multiple); ai_dc/cables note adds no DC premium without a DC order figure; adds sotp parts for FMEG and EPC under rule 3 (note and business-type default give a single group multiple)"
  sotp_parts:
    - {part: "FMEG (fans, lighting, consumer electricals, solar)", method: "ev_ebitda_ttm on segment EBITDA", input: "FMEG revenue about 10% of Q2 FY27 revenue (profile segments); segment EBITDA not_in_profile"}
    - {part: "EPC (Bharat Net, RDSS)", method: "order_book_cover", input: "order book about Rs 9,000-10,000 cr (concall Plan_POLYCAB_Q2FY27, approximate); revenue share not_in_profile"}
  needs_input:
    - "ex_metal_volume_growth: not in valuation_inputs, metric not computed by code"
    - "FMEG segment EBITDA: not_in_profile"
    - "EPC revenue share and margin: not_in_profile; order_book_cover not computed by code"
    - "W&C segment revenue and EBITDA (the base for the converter part): share not in documents"
    - "net cash definition includes investments (deck p.19 note 10); EV in code uses DB net debt, check the two agree"
valuation_inputs:
  - {fact: "Net cash Rs 45,199 mn at Sep-26 (cash 5,733 + investments 40,131 + non-current deposits 452 - borrowings 1,116 = 45,200 (d)); investments are included in this definition", balance_sheet_date: "Sep-26", base: consolidated, source: "deck p.16; definition deck p.19 note 10"}
  - {fact: "Minority interest Rs 1,431 mn; total shareholders funds Rs 130,941 mn", balance_sheet_date: "Sep-26", base: consolidated, source: "deck p.16"}
  - {fact: "Q2 FY27 other income Rs 884 mn, of which Rs 666 mn gain on redemption of investments (non-operating)", period: "Q2 FY27", base: consolidated, source: "deck p.18"}
  - {fact: "Q2 FY27 finance cost Rs 936 mn; interest on LC, VBD and leases Rs 783 mn (Q2 FY26: Rs 302 mn)", period: "Q2 FY27", base: consolidated, source: "deck p.15, p.18"}
  - {fact: "Share count and market cap: NOT IN PACK (deck has no share count; share capital Rs 1,507 mn only)", source: "gap: coordinator to fetch shares outstanding post Sep-26"}
  - {fact: "EPC order book about Rs 9,000-10,000 cr", period: "Sep-26 call (approximate)", source: "concall: Plan_POLYCAB_Q2FY27 (EPC)"}
  - {fact: "EHV plant capex amount: NOT IN PACK", source: "gap: plant has its own capex plan; amount not in documents"}
  - {fact: "Copper import strategy: current sourcing expected to remain beneficial, may change", source: "concall: Plan_POLYCAB_Q2FY27 (copper import)"}
break_signals:
  - {signal: "Acceptances Rs 65,560 mn at Sep-26 vs Rs 51,408 mn at Jun-26 and Rs 29,779 mn at Sep-25 (about 2.2x YoY)", source: "deck p.16"}
  - {signal: "Payable days 108 at Q2 FY27 vs 93 at FY26 and 81 at FY24; inventory days 86 vs 78 at FY26", source: "deck p.18"}
  - {signal: "Q2 PAT margin 10.0% vs 10.7% in Q2 FY26 while revenue grew 53%", source: "deck p.15"}
  - {signal: "Q2 other income Rs 884 mn includes Rs 666 mn investment redemption gains", source: "deck p.18"}
  - {signal: "EPC EBITDA -39% YoY (one-off gain in Q2 FY26 is part of the base)", source: "deck p.11"}
  - {signal: "Export shipping delays of 10-12 days; geopolitical and possible U.S. policy risk to export outlook", source: "concall: OverallSummary_POLYCAB_Q2FY27; Neg_POLYCAB_Q2FY27 (Geopolitical and Trade Policy Uncertainty)"}
  - {signal: "RBI repo rate raised 25 bps to 5.5%; near-term cuts unlikely (concall)", source: "concall: Neg_POLYCAB_Q2FY27 (Tight Monetary Conditions)"}
  - {signal: "Asier Metals and IBC legal matters pending; no timing for final order", source: "concall: Plan_POLYCAB_Q2FY27"}
web_facts: []
flags: []
```

## B. KPI values for POLYCAB (`cycles/2026Q4/data/kpi/kpi_values.csv`, 46 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 9899 | 6477 (Q2 FY26) | 8210 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 1422 | 1021 (Q2 FY26) | 1136 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 14 | 16 (Q2 FY26) | 14 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 88 | 45 (Q2 FY26) | 105 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 94 | 48 (Q2 FY26) | 80 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 111 | 97 (Q2 FY26) | 103 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 1306 | 921 (Q2 FY26) | 1058 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 990 | 693 (Q2 FY26) | 797 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 64.86 | 45.54 (Q2 FY26) | 52.07 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 209.91 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 4501.14 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 4851.73 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 3156.17 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 61.4366 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_quarter |  | Q2 FY27 | 98,989 | 64,772 (Q2 FY26; p.15) | 82,097 (Q1 FY27; p.15) |  | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | extract | ok | Consolidated P&L, Revenue from Operations row |
| revenue_h1 |  | H1 FY27 | 1,81,086 | 1,23,832 (H1 FY26; p.15) |  |  | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | extract | ok | H1 line: pq left empty |
| ebitda_margin | yes | Q2 FY27 | 14.4% | 15.8% (Q2 FY26; p.15) | 13.8% (Q1 FY27; p.15) |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | extract | ok | Consolidated P&L, EBITDA row % |
| ebitda_margin_h1 |  | H1 FY27 | 14.1% | 15.2% (H1 FY26; p.15) |  |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | extract | ok | H1 line: pq left empty |
| pat_quarter |  | Q2 FY27 | 9,900 | 6,930 (Q2 FY26; p.15) | 7,967 (Q1 FY27; p.15) |  | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | extract | ok | Consolidated P&L, PAT row |
| pat_margin |  | Q2 FY27 | 10.0% | 10.7% (Q2 FY26; p.15) | 9.7% (Q1 FY27; p.15) |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | extract | ok | Consolidated P&L, PAT row % |
| wc_revenue_growth |  | Q2 FY27 | 47% | not disclosed | not disclosed |  | % YoY | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10 | extract | ok | W&C segment revenue growth, from page text; searched deck and concall; only the 47% YoY growth is printed |
| fmeg_revenue |  | Q2 FY27 | 9,931 | not disclosed | not disclosed |  | Rs mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | extract | ok | all-time high quarterly FMEG revenue; searched deck and concall; page says revenue more than doubled YoY without the year-ago number |
| fmeg_ebit_margin |  | Q2 FY27 | 10.1% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | extract | ok | record FMEG EBIT margin; searched deck and concall; year-ago and quarter-ago FMEG margin not printed |
| exports_share |  | Q2 FY27 | 5.0% | 6.5% (Q2 FY26; p.17) | 3.3% (Q1 FY27; p.17) | not disclosed | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | extract | ok | Other Key Data Points, Exports Contribution (%) row; searched deck and concall |
| net_cash |  | 30-Sep-26 | 45,199 | 29,416 (Q2 FY26; p.17) | 39,900 (Q1 FY27; p.17) | not disclosed | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | extract | ok | definition on page 19, note 10; Net Cash Position row; period-end values; searched deck and concall |
| working_capital_days_closing |  | Q2 FY27 closing | 11 | not disclosed | 15 (Q1 FY27; p.18) | 25 (FY26; p.18) | days | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10 | extract | ok | block order not labelled; first block read as closing (ties to receivable + inventory - payable days); concall Pos json says average about 1 |
| working_capital_days_average |  | Q2 FY27 average | -2 | not disclosed | 3 (Q1 FY27; p.18) | 12 (FY26; p.18) | days | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10 | extract | ok | second block read as average; see closing row; Net Working Capital, average; Q2 FY26 not in the table; Net Working Capital, average row |
| capex_h1 |  | H1 FY27 | 6,090 | 7,486 (H1 FY26; p.17) |  |  | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | extract | ok | H1 line: pq left empty |
| operating_cash_flow_quarter |  | Q2 FY27 | 8,522 | 7,217 (Q2 FY26; p.17) | 8,186 (Q1 FY27; p.17) |  | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | extract | ok | Net Cash Flow from Operating Activities row |
| sales_volume | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-10-19 | extract | not_disclosed | concall (Pos json) says volumes grew mid- to high-single digits; no number printed |
| mix_institutional_b2c_export | yes | Q2 FY27 | 5.0% | 6.5% (Q2 FY26; p.17) | 3.3% (Q1 FY27; p.17) | not disclosed | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | extract | ok | export share as exports_share; institutional vs B2C split not printed; Current 5.0% is the Exports Contribution row; same row used; searched |
| capacity_capex | yes | Q2 FY27 | 2,924 | 3,347 (Q2 FY26; p.17) | 3,166 (Q1 FY27; p.17) |  | Rs mn | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | extract | ok | Q2 capex spends; H1 FY27 6,090; capacity added not printed; Capex Spends row |
| working_capital_days | yes | Q2 FY27 | 33 | not disclosed | 35 (Q1 FY27; p.18) | 40 (FY26; p.18) | days | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10 | extract | ok | receivable (debtor) days; inventory days 86 in same block; same block question as working_capital_days_closing; Current 33 is the Receivable |
| dc_ehv_cable_demand | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-10-19 | extract | not_disclosed | concall: data centre products in development; no named DC orders or value printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth | not given |  | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | not_disclosed | company says it will not guide specifically on revenue growth (copper-price effects) |
| guidance_wires_and_cables_growth | reiterated a long-term benchmark of growing wires and cables at 1.5x market growth | long-term | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | ok | summary says this implies about 12% to 13% if the market grows about 7.8% |
| guidance_w_c_margin | expects cable and wire margins to normalize over the longer term within an 11% to 13% range | longer term | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | ok |  |
| guidance_fmeg_growth_and_margin | expecting the segment to continue growing at 1.5x to 2x industry growth | not stated | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | ok | FMEG EBITDA margin aspiration of 8% to 10% by FY30 under Project Spring (Plan json) |
| guidance_epc_margin | Annual sustainable operating margin expected to be in high single digit over mid-to-long term | mid-to-long term | screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10 | ok | EPC order book about INR 9,000-10,000 crore (Plan json) |
| guidance_project_spring_fy30 | keeping FY30 guidance intact despite near-term variability | FY30 | concall/Q2FY27/OverallSummary_POLYCAB_Q2FY27_6ad6e2937338a8c | 2026-10-19 | ok | Plan json: margins may move from high single digits to high double digits within the guided range |
| guidance_working_capital_cycle | with the cycle trending back toward the long-term operating range of 45 to 50 days | over time | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | ok |  |
| guidance_market_size | expects the broader market to expand to around INR 40,000 to INR 50,000 crore over the next 2 to 3 years | next 2 to 3 years | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | ok |  |
| guidance_ehv_plant_commissioning | The EHV plant is now expected to be commissioned in FY28 | FY28 | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | ok | start could slip between April and May of that fiscal year |
| guidance_total_fy27_capex | not given |  |  | 2026-10 | not_disclosed | searched deck and concall summaries; H1 FY27 capex 6,090 Rs mn (p.17) only, no full-year figure |
| guidance_asier_metals_and_ibc_matters_timing_of_f | not given |  | concall/Q2FY27/Plan_POLYCAB_Q2FY27_6ad6e2937338a8ce7ddb117d. | 2026-10-19 | not_disclosed | company gives no timing commitment for the final order (Plan json) |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['ev_ebitda_ttm']; cross-check: ['pe_on_5y_avg_eps', 'ex_metal_volume_growth']; not used: ['pe_ltm alone (flatters at a margin peak)', 'ev_per_tonne (rarely disclosed for cables)']
- reason: Wires and cables core is a converter spread valued on EV/EBITDA; FMEG (about 10% of revenue) and EPC are different businesses and are carried as separate parts.; follows: infra/cables_wires note section 4 (EV per tonne replaced by ex-metal volume growth read next to the multiple); ai_dc/cables note adds no DC premium without a DC order figure; adds sotp parts for FMEG and EPC under rule 3 (note and business-type default give a single group multiple); needs input: ['ex_metal_volume_growth: not in valuation_inputs, metric not computed by code', 'FMEG segment EBITDA: not_in_profile', 'EPC revenue share and margin: not_in_profile; order_book_cover not computed by code', 'W&C segment revenue and EBITDA (the base for the converter part): share not in documents', 'net cash definition includes investments (deck p.19 note 10); EV in code uses DB net debt, check the two agree']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 114404.0 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -49.4 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 4851.73 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 4685.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/POLYCAB/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 114354.6 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 24.41 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 36.2478 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 66.59 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 113.9888 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.841 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 113.9888 (DB freeze 2026-12-04) |
| pb | 9.5269 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.61 | % | ok | screener | stocks/POLYCAB/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 114,404 cr; rank (trading universe) 101; GICS Electrical Components & Equipment; last results 2026-10-15.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 12,204 cr | 1,074 cr | 8.8 | 837 cr | 55.83 | 16.2 | 0.02 | 512 cr | -15 cr |
| 2023 | 14,108 cr | 1,643 cr | 11.6 | 1,271 cr | 84.16 | 20.9 | 0.20 | 1,428 cr | 948 cr |
| 2024 | 18,039 cr | 2,261 cr | 12.5 | 1,784 cr | 118.47 | 24.1 | 0.25 | 1,296 cr | 438 cr |
| 2025 | 22,408 cr | 2,668 cr | 11.9 | 2,020 cr | 134.19 | 22.4 | 0.15 | 1,809 cr | 839 cr |
| 2026 | 28,884 cr | 3,722 cr | 12.9 | 2,672 cr | 177.30 | 24.5 | 0.37 | 3,811 cr | 2,330 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 3,156 cr; 1y / 3y TTM NI CAGR 28.206 / 25.195; quality comment: valid data
- Net cash Rs 49 cr at 31-Mar-26 (total debt 4,501 - cash 4,551, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 4,852 cr at 30-Sep-26; gross debt FY21 283, FY22 118, FY23 1,335, FY24 2,023, FY25 1,509, FY26 4,501. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 9.53; P/E 36.2; fwd P/E 1y / 2y 32.4 / 28.5
- Estimates: FY1 revenue growth 31.160; FY1 / FY2 EPS growth 11.657 / 26.887
- Price: close 7,591.00; change 1m / 3m / 6m / 1y -2.5% / -14.7% / -20.7% / 1.6%; distance from 52-week high -25.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 61.44% (-0.03 pp), MF 5.21% (0.44 pp), FII 18.06% (-0.94 pp), pledged n/a%
- Street: 30 recommendations, buy ratio 0.866666666666667 (3m ago 0.71875)
- Quant percentiles: quality 80.3231, STG 90.7348, LTG 71.1738, value 50.1466, RS 1y 50, momentum 17.0623; bottom-quintile: momentum [cutoff: 0.70165, got: 0.6136], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0271 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0895 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 5.2062 | >= 2.5 |
| default probability (SDP) | 0.0165 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       momentum_score [cutoff: 0.70165, got: 0.6136], .
Liquidity: avg Rs 369.3153 cr/day; % days 100; one-mil % 0.0271; max 0.0895.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POLYCAB/quarterly.csv` <- https://www.screener.in/company/POLYCAB/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 5498.0 | 30.0 | 632.0 | 11.0 | 76.0 | 590.0 | 445.0 | 29.24 |
| Dec 2024 | 5226.0 | 20.0 | 720.0 | 14.0 | 25.0 | 617.0 | 464.0 | 30.42 |
| Mar 2025 | 6986.0 | 25.0 | 1025.0 | 15.0 | 48.0 | 961.0 | 734.0 | 48.31 |
| Jun 2025 | 5906.0 | 26.0 | 858.0 | 15.0 | 80.0 | 801.0 | 600.0 | 39.34 |
| Sep 2025 | 6477.0 | 18.0 | 1021.0 | 16.0 | 45.0 | 921.0 | 693.0 | 45.54 |
| Dec 2025 | 7636.0 | 46.0 | 966.0 | 13.0 | 50.0 | 842.0 | 630.0 | 41.3 |
| Mar 2026 | 8864.0 | 27.0 | 1161.0 | 13.0 | 60.0 | 1049.0 | 786.0 | 51.33 |
| Jun 2026 | 8210.0 | 39.0 | 1136.0 | 14.0 | 105.0 | 1058.0 | 797.0 | 52.07 |
| Sep 2026 | 9899.0 | 53.0 | 1422.0 | 14.0 | 88.0 | 1306.0 | 990.0 | 64.86 |

## 3. Return since the last rebalance

- infra: -8.3% (2026-09-16 -> 2026-12-03); vs benchmark -15.0 pp; contribution -0.53 pp; sub-sector -22.0 pp; stock-specific 7.0 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -9.3% (2026-09-17 -> 2026-12-03); vs benchmark -15.5 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POLYCAB/Q2FY27/`)

Call: 2026-10-19; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/86758.pdf

**Summary**

Polycab said it delivered its strongest first half ever, with record quarterly and half-year revenue and profitability, underpinned by a resilient operating model and disciplined execution across the business. Revenue crossed INR 180 billion in H1 FY27, while consolidated revenue rose 53% year on year in the quarter, with all segments contributing meaningfully. The core wires and cables franchise remained the main growth engine, supported by healthy demand, stronger channel sales and broad geographic momentum, while exports also accelerated sharply, rising 85% quarter over quarter as demand broadened across multiple regions despite shipping delays of 10 to 12 days. Management also highlighted a sustained turnaround in FMEG, which delivered a seventh consecutive profitable quarter and crossed a 10.1% EBIT margin for the first time. Margins expanded by about 90 basis points sequentially to 14.4%, helped by mix, operating leverage and export growth, even as management continued to invest through Project Spring, which it said was on track and keeping FY30 guidance intact despite near-term variability.

**Positives**

- **Record Financial Performance and Strong Operating Execution**: Polycab delivered its highest-ever quarterly and half-yearly revenue and profitability in FY27, reflecting the strength and resilience of its operating model and disciplined execution. The company reported record H1 revenue above INR 180 billion, with H1 revenue up 46% year on year, EBITDA up 36% with a 14.1% margin, and PAT up 38% with a 9.9% margin. In Q2 alone, EBITDA rose 39% year on year and PAT reached a record INR 9.9 billion, up 43%, while margins improved sequentially, underscoring consistent operating momentum and efficient capital allocation.
- **Wires and Cables Growth, Margin Expansion, and Market Share Gains**: The Wires and Cables business remained the core growth engine, supported by healthy demand, strong market positioning, and consistent execution. Revenue grew 47% year on year in the quarter, domestic revenue rose 50%, and volumes expanded in the mid- to high-single digits despite a tough base, with wires outperforming cables. Margin performance was also strong, with Wires and Cables EBIT margin at 14.2% and first-half EBITDA margin around 15%, supported by favorable mix, operating leverage, channel strength, and export contribution. Management also highlighted continued market share gains over time, reinforcing that the business is executing well in a large and still-underserved market.
- **FMEG Turnaround and Broad-Based Growth Momentum**: FMEG has emerged as a major positive development, delivering its 11th consecutive quarter of industry-leading growth and a breakthrough quarter with 124% year-on-year expansion. The segment achieved a key profitability milestone as EBIT margin crossed double digits for the first time at 10.1%, showing that scale, operating leverage, premium mix, and regional execution improvements are translating into materially better earnings. Growth was broad-based across all six categories, with solar products acting as a key engine and the broader portfolio supported by real estate, construction, distribution expansion, and product innovation. Management remains confident that FMEG can continue to outgrow the industry while steadily improving profitability.
- **Strategic Initiatives Are Already Delivering Results and Supporting Long-Term Growth**: Project Spring and other strategic initiatives are progressing as planned and beginning to generate meaningful results, reinforcing confidence in management’s execution capabilities. The company said long-term investments in innovation, talent, distribution, product development, and operational excellence are already improving growth and profitability across the portfolio. Management also reiterated an ambition to sustain strong growth momentum, deepen competitive advantages, and expand the FMEG contribution over time, indicating that the benefits of these initiatives should continue to accrue in future periods.
- **Strong Financial Position and Improved Cash Generation**: The company ended the quarter with a materially stronger financial position, supported by a net cash balance of INR 45.2 billion versus INR 29.4 billion a year earlier. Working capital efficiency improved sharply, with the average cycle falling to about 11 days, reflecting tighter cash management and better operational discipline. The business also generated strong profitability alongside continued capex investment of INR 6.1 billion in the first half, suggesting that Polycab is funding growth while maintaining balance sheet strength.
- **India Demand Tailwinds and Structural Market Opportunity**: The domestic operating environment remains constructive, with India benefiting from strong domestic demand, healthy GST collections, robust bank credit growth, elevated government capex, and strong power demand. Government infrastructure spending stayed high, including INR 5.10 lakh crore of capex in April to August 2026, up 18% year on year, while the approval of INR 1.9 lakh crore for Green Corridor Phase 3 further supports medium-term demand. Management also pointed to rising GDP momentum and upward revisions to India’s growth outlook, reinforcing a favorable backdrop for Polycab’s core businesses and long-term growth plans.
- **Exports and International Reach Are Scaling Well**: Exports remain an important and increasingly diversified growth driver, with performance improving sharply despite geopolitical and shipping headwinds. Quarter-over-quarter export growth improved by about 85%, supported by a strong order book across the U.S., Europe, LATAM, Asia, and the Middle East. The company now operates across 94 countries, indicating a wider global footprint and a more resilient export base. Management remains confident that export demand will continue to accelerate as supply-chain disruptions ease and the order pipeline converts.
- **Attractive Emerging Opportunities in Data Centers and Energy Transition**: Management sees meaningful future upside from emerging high-growth areas such as data centers, AI-related infrastructure, and energy transition demand. The company is already developing products for the data center segment and believes its capabilities, distribution network, and product portfolio position it well to capture demand sooner. Broader investments linked to infrastructure, manufacturing, urbanization, and exports also support a favorable long-term opportunity set, creating additional avenues for growth beyond the core wires and FMEG businesses.

**Negatives**

- **Geopolitical and Trade Policy Uncertainty**: Near-term operating visibility is being pressured by external macro and policy uncertainty, even though the domestic economy remains resilient. Geopolitical tensions, higher energy prices, elevated bond yields, and shipping-route disruptions are already creating market uncertainty, and management also flagged potential U.S. policy changes as a specific risk to the export outlook. This combination could disrupt bookings, delay shipments, and weaken export momentum, particularly because the business relies on demand across multiple overseas regions.
- **Tight Monetary Conditions and Higher Financing Costs**: The monetary environment remains restrictive, creating a clear headwind for demand and financial conditions. The central bank increased the repo rate by 25 basis points to 5.5% and shifted to a calibrated tightening stance, which signals that near-term rate cuts are unlikely. This keeps borrowing costs elevated and adds pressure to investment and consumption, while broader global monetary tightening and inflationary pressures continue to weigh on the operating backdrop.

**Plans / guidance**

- Project Spring is expected to continue progressing in line with plan and management intends to maintain disciplined execution of the program through FY30, using a CAGR-based framework rather than a linear year-by-year path, with margins potentially fluctuating from high single digits to high double digits while remaining within the guided range.
- Management plans to sustain growth momentum by further strengthening competitive advantages through continued investment in innovation, talent, capabilities, and the innovation and talent ecosystem, with the aim of creating long-term stakeholder value and supporting the next phase of expansion.
- The company plans to accelerate growth initiatives, strengthen brands, deepen distribution, and build out its innovation and talent ecosystem, while also investing behind long-term opportunities in infrastructure, energy transition, manufacturing, urbanization, and exports.
- Management expects the broader market to expand to around INR 40,000 to INR 50,000 crore over the next 2 to 3 years, and intends to compete through execution rather than pricing action while closely monitoring the competitive landscape.
- Exports are expected to remain a major untapped growth driver, with management forecasting further pickup from the current level on the back of a strong order book and diversified demand across the U.S., Europe, LATAM, Asia, and the Middle East, despite geopolitical uncertainty, global shipping delays of 10 to 12 days, and a risk element linked to Mr. Trump.
- The company is actively developing products for the data center segment and expects its capabilities, distribution network, and product portfolio to help it capture demand sooner, while also supplying conventional requirements in this market.
- Management reiterated a long-term benchmark of growing wires and cables at 1.5x market growth, implying roughly 12% to 13% growth if the market continues around 7.8%, and said volume growth should be evaluated over a 10- to 12-month horizon rather than quarter to quarter.
- Management highlighted additional demand tailwinds from government initiatives in manufacturing, a still-healthy real estate backdrop with launches up 4% year over year and 3.8 lakh units sold/launched, and the eventual impact of the 8th Pay Commission, which could further support affordable housing demand.
- The company expects the second half to remain strong, supported by healthy demand and category-level initiatives, and would be comfortable operating toward the higher end of its long-term margin guidance despite normal seasonal fluctuations.
- Management expects cable and wire margins to normalize over the longer term within an 11% to 13% range, even though current operating leverage, premiumisation, improved business mix, stronger channel performance, and favorable export mix can keep margins above the run rate in the near term.
- The EHV plant is now expected to be commissioned in FY28, with management indicating the start could slip between April and May of that fiscal year.
- FMEG remains a key strategic priority, with management expecting the segment to continue growing at 1.5x to 2x industry growth while steadily improving profitability and increasing its contribution to the portfolio, supported by distribution reach, product innovation, category expansion, and brand equity.
- Under Project Spring, management reaffirmed a longer-term EBITDA margin aspiration of 8% to 10% by FY30 for FMEG, while current EBIT margin has already reached 10.1% and the business is expected to keep improving profitability over time.
- Management expects working capital benefits to normalize over time, with the cycle trending back toward the long-term operating range of 45 to 50 days after improving to about 11 days in the quarter.
- The company expects the EPC business to remain disciplined and milestone-based, with margins staying in the high single-digit range over the medium to long term and execution continuing to depend on the Bharat Net and RDSS projects, with the EPC order book still around INR9,000 crore to INR10,000 crore.
- Management intends to continue monitoring the Asier Metals and IBC matters and follow the legal process to resolve them as quickly as possible, while not providing any timing commitment for the final order.
- Management will not guide specifically on revenue growth because quarterly revenue run rates can be affected by copper-price movements and base effects, and it continues to operate on a cost-plus model without taking a view on copper prices.
- The company expects its current copper import strategy to remain beneficial under prevailing market dynamics, but management acknowledged that sourcing patterns could change over time and that it will adapt if shipping or supply conditions change.

**Delivered this quarter (executed actions)**

- Polycab delivered its highest-ever quarterly and half-yearly revenue and profitability in H1 FY27, with management crediting the results to a resilient operating model and disciplined execution across the organization.
- The company said Q2 FY27 results were approved by the board earlier the same day and referenced the published earnings presentation, financial results, and statements in the call.
- Wires and Cables maintained robust growth on healthy demand, strong market positioning, and consistent execution, while FMEG sustained its growth trajectory and delivered a seventh consecutive profitable quarter.
- Project Spring initiatives were reported as progressing to plan and beginning to generate meaningful results, supporting management’s confidence in the company’s strategy and execution capabilities.
- GST collections grew 15% year on year, bank credit growth remained near 15% to 20%, and power demand stayed robust across industrial, infrastructure, and commercial sectors.
- Government capex reached INR 5.10 lakh crore during April to August 2026, up 18% year on year, and the government approved INR 1.9 lakh crore of capital outlay for Green Corridor Phase 3 to cover evacuation of 135 gigawatts of renewable energy and deployment of battery energy storage systems.
- The company reported another strong quarter with healthy revenue growth and profitability, reflecting continued operating momentum.
- Wires and Cables sustained positive momentum from market leadership and execution strength, while FMEG outperformed the market across categories on the back of a broader product portfolio and wider customer reach.
- Management attributed progress to strong execution on strategic priorities and continued investment in growth platforms, while emphasizing operational excellence, disciplined capital deployment, and value creation for stakeholders and customers.
- NCLAT stayed the NCLT admission order in the Asier Metals matter, including the finding that it was a commercial dispute of INR 2.79 crores and the initiation of CIRP against the company, and an early hearing was held on October 15.
- The company reported exceptional quarterly performance supported by a diversified business portfolio, disciplined execution, and sustained demand across end markets, with consolidated revenue up 53% year on year.
- EBITDA rose 39% year over year and margins expanded by more than 50 basis points sequentially to 14.4%, supported by a favorable business mix and continued operational efficiencies.
- Profit after tax reached a record INR 9,900 million, up 43% year over year, with PAT margin at 10.0%, while net cash improved to INR 45.2 billion as of September 30, 2026, versus INR 29.4 billion a year earlier.
- The average working capital cycle shortened to approximately 11 days in Q2 FY27, reflecting improved working capital efficiency.
- Capital expenditures of INR 6.1 billion were incurred in H1 FY27 toward capacity expansion, supply chain capabilities, and future growth platforms, and H1 FY27 was the strongest first half in company history with revenue growing 46% year on year and crossing INR 180 billion.
- H1 FY27 was the strongest first half in company history, with revenue up 46% year on year to above INR 180 billion, EBITDA up 36% with a 14.1% margin, and PAT up 38% with a 9.9% margin.
- The Wires and Cables segment posted 47% year-on-year revenue growth in the quarter, with domestic revenue rising 50% on healthy demand, strong channel execution, and favorable commodity-linked realizations.
- Volume growth in Wires and Cables was in the mid- to high-single-digit range despite a strong base, with wires growing faster than cables and channel sales outperforming institutional sales.
- The FMEG business delivered 124% year-on-year growth across major product categories, marking the 11th consecutive quarter of industry-leading growth.
- Wires and Cables volumes rose in the mid- to high-single-digit range, with channel sales outpacing institutional sales, and exports strengthened sharply despite the challenging geopolitical environment, with sales up 17% year on year and 85% quarter on quarter.
- ... more in `stocks/POLYCAB/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck an upbeat tone, saying the quarter extended last year’s momentum as demand remained strong across the portfolio. Consolidated revenue rose 39% year on year, EBITDA increased 32% with margin expanding to 13.8%, and profit after tax hit a quarterly record of INR 7,967 million. The balance sheet also strengthened, with the company ending the quarter in a net cash position of INR 39.9 billion and working capital improving to 15 days, though management said that level was helped by temporary payable days from letters of credit and should normalize toward the long-term 45 to 50 day range. In wires and cables, domestic revenue climbed 43%, but volume growth was only low to mid-single digits because of a tough base and June destocking as copper and aluminium prices fell. FMEG was a major growth engine, with revenue up 71% and premium mix rising, while EPC was softer on timing but still delivered an 11% margin. Management said near-term copper price moves would be passed through and expects healthy execution from Bharat Net, RDSS and exports.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: Electrical equipment — Wires & Cables and FMEG (consumer electricals)

**MGS (management narrative): 8** (previous 8)
- Record H1 FY27 performance: revenue > INR 180 billion (+46% YoY), EBITDA +36% with 14.1% margin, PAT +38% with 9.9% margin
- Q2 FY27 delivery: consolidated revenue +53% YoY; EBITDA +39% YoY; PAT at a record INR 9.9 billion; overall margin expanded ~90 bps sequentially to 14.4%
- Core Wires & Cables grew 47% YoY (domestic +50%); volumes mid-to-high single digit with wires outperforming; W&C EBIT margin at 14.2%
- Sustained share gains: management cites c.30–31% organized market share and 3–4% gain last year, reinforcing competitive momentum
- FMEG breakthrough: 124% YoY growth with EBIT margin crossing double digits (10.1%) for the first time, indicating structural profitability improvement
- Exports scaling: ~85% QoQ growth with strong order book across US/Europe/LATAM/Asia; footprint expanded to 94 countries, supporting diversified growth
- Strengthened balance sheet and execution capacity: net cash INR 45.2 billion; WC cycle improved to ~11 days; capex of INR 6.1 billion in H1 to fund growth; Project Spring on track with FY30 ambitions intact

**RSS (risks from the call): 8** (previous 7)
- Geopolitical and shipping-route disruptions causing 10–12 day delays; potential US policy changes flagged as an export risk by management
- Tight monetary conditions: repo rate hike to 5.5% and calibrated tightening stance seen as a demand headwind
- IBC/legal matter (Asier Metals): NCLT admission and CIRP initiation stayed by NCLAT; small disputed amount (INR 2.79 crore); hearing completed and order reserved — indicates bounded, monitored legal risk
- Project timing risk: EHV plant commissioning expected in FY28 with start potentially slipping to Apr–May, a contained execution timing issue
- Mitigations evidenced: exports still grew ~85% QoQ despite headwinds; diversified export base across 94 countries with a strong order book
- Commodity risk management via cost-plus model with regular pass-through (monthly for cables, fortnightly for wires) limits margin exposure to copper price moves
- Financial resilience: net cash position (INR 45.2 billion) and very short WC cycle (~11 days) provide cushion against macro/operational shocks

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers reiterate Buy with high-conviction targets (MO: INR10,000–10,600; Centrum: INR9,990), implying +22–33% upside; valuation anchored at 40x FY28E EPS (MO) and 35x H1FY29E EPS (Centrum)
- Specific capacity catalyst with a real timeline: EHV plant commissioning expected in 1QFY28/early FY28 to add capacity and improve mix
- FMEG scale-up under Project Spring is the core thesis; FMEG EBIT margin crossed double digits in 2QFY27 and management/brokers point to FY30 FMEG EBITDA margin target of 8–10%
- Cross-broker corroboration on FMEG momentum and premiumisation (premium products: 33% fans, 38% lighting) and strong H1FY27 FMEG sales up 93% YoY to Rs17.5bn
- Leadership in organized C&W (~30–31% share) and pan-India distribution cited as structural drivers of sustained volume growth and potential market-share gains
- Export ramp and data-centre opportunity called out as incremental upsides (US export acceleration; monetisation of hyperscaler capex as a demand lever)
- Strong balance sheet and funding for growth (net cash Rs45.2b as of Sep'26; committed capex Rs12–16b till FY30; WC cycle compressed to 11 days) supporting execution

**BRS (brokers' risks): 7** (previous 7)
- Legal overhang flagged: ongoing NCLT insolvency proceedings with an appeal filed and NCLAT stay noted by MO, introducing case-related uncertainty
- High sensitivity to copper/aluminium price moves leading to inventory losses/de-stocking and margin volatility; brokers explicitly factor modest EBITDA estimate cuts on commodity swings
- Rising competitive intensity/new entrants (UTCEM/Ultravolt) and price-war risk in wires could pressure pricing and market share
- Execution risks on FMEG scale-up and export expansion; milestone-based EPC recognition and EHV plant commissioning timelines add delivery risk
- Export logistics/geopolitical risks including longer transit times and geographic concentration across USA/Europe/LATAM/Asia may weigh on growth and margins
- Working-capital normalization and higher use of letters of credit could lengthen cash-conversion days and strain free-cash-flow assumptions
- Despite these, broker sentiment remains aligned on Buy with no enforcement-action/fraud flags, indicating risks are viewed as manageable rather than thesis-breaking

**NPS (news positives): 8** (previous 8)
- Robust Q2FY27 results: consolidated revenue surged ~53% YoY to nearly Rs 10,000 crore, with Wires & Cables +47%, FMEG >120% (now ~10% of revenue), EPC +53%, and international business +17%; sequential EBITDA margin improved despite higher raw material costs (article dated 2026-10-16).
- Sept-quarter print detailed: revenue from operations Rs 98.99 billion and net profit Rs 9.77 billion (2026-10-15), reinforcing the strength of the quarter.
- International expansion signal: Polycab USA showcased specialized cable solutions at RE+ 2026 with UL/ANSI-compliant portfolio targeting renewables, data centers, oil & gas, power T&D, and e-mobility; company highlighted 23% YoY consolidated revenue growth and 12% export growth in FY26 and presence across 94 countries (2026-11-20).
- Showcase of advanced cable solutions at RE+ 2026 underscores product innovation and strategic push to deepen global energy-infrastructure presence (2026-11-20).

**NNS (news negatives): 4** (previous 7)
- Formal exchange action: NSE to exclude Polycab from the F&O segment effective 2026-12-30 after NCLT admitted an insolvency petition over a small operational debt; although NCLAT stayed the NCLT order, the F&O ban remains for at least 12 months and restricts trading to existing contracts, driving >5% share drop (2026-10-13).
- Competitive and margin headwinds: entry of Aditya Birla Group’s ‘Ultravolt’ heightens price competition; sector capacity additions risk pricing discipline; stock down ~20% from 52-week high; copper up ~60% YoY led to ~140 bps EBITDA margin contraction (2026-10-16).
- Operating pressure evidence: C&W operating margin down 139 bps YoY in Q2FY27; inventory losses from sharp corrections in copper (~11–12%) and aluminum (~9%); channel de-stocking amid easing commodity prices (2026-11-20).
- Broker caution: JM Financial downgraded the stock from ‘buy’ to ‘add’ citing muted 12‑month volume/revenue outlook amid elevated copper prices and sector valuations near 5–25% above 5‑year averages (2026-09-02).

## 6. Broker reports (S3 `aiBrokerReport_output/POLYCAB/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal, 2026-11-19** (Q2FY27): Buy; TP 10000 (previous None); CMP 7542  [`Main_POLYCAB_Q2FY27_5692b79862aaaf778497c0c6.json`]

Thesis: Polycab is the undisputed leader in the domestic Cables & Wires industry with ~30-31% share of the organized market and the widest product portfolio (~10k+ SKUs) and pan-India distribution, supporting sustained medium‑term volume growth. The broker values the stock at 40x FY28E EPS to arrive at a TP of INR10,000 and retains a Buy on the back of the strong demand outlook for cables and wires and the scaling FMEG business. Management is scaling FMEG under Project Spring while aiming for margin expansion in that segment, and the firm has strong liquidity and committed capex to support growth. The call assumes commodity prices stabilise and execution on FMEG and export expansion continues; the firm has also factored a modest cut to EBITDA estimates for near-term raw material volatility.

Catalysts: Stabilisation and recovery in copper/aluminium prices; Improved monetisation of AI/data-centre and hyperscaler capex; Successful scale-up and premiumisation under Project Spring in FMEG; Faster-than-expected recovery in domestic demand and market share gains; Acceleration of cable exports (notably to the US market)

Risks: Persistent commodity price volatility for a longer period; Price-war in wires for market share; Domestic demand slowdown; Rising competitive intensity (new entrants such as UTCEM/Ultravolt entering segment); Inventory losses and channel de-stocking due to sharp raw-material corrections; Raw-material price volatility may impact near-term margin and revenue; Uncertainty around AI/data-center capex monetisation affecting specialised cable demand; Execution risk on FMEG scale-up and export expansion

**Motilal Oswal, 2026-10-15** (Q2FY27): Buy; TP 10600 (previous None); CMP 8207  [`Main_POLYCAB_Q2FY27_9ac18716337a4eee4dddfc0c.json`]

Thesis: Polycab reported a significant beat driven by robust domestic C&W demand and strong FMEG growth, with consolidated revenue and EBITDA expansion that was led by higher volumes in wires and outperformance in solar inverters. Margins compressed in the quarter as C&W mix weakened versus expectations even as FMEG delivered double-digit profitability for the first time, and the quarter benefitted from higher-than-estimated other income that aided adjusted PAT. Management’s Project Spring targets and an expanding FMEG business underpin the forecasted earnings upgrades and the broker’s decision to value the company at 40x FY28E EPS to arrive at the stated target. The investment case is therefore a combination of continued domestic infrastructure-led demand, execution of FMEG scaling initiatives, and sustained margin expansion in non-C&W segments.

Catalysts: Continued strong domestic C&W demand supported by infrastructure, real estate and industrial activity.; FMEG revenue acceleration and margin expansion driven by solar inverters and premiumisation (FMEG reported 2.2x YoY growth in the quarter).; Project Spring initiatives aiming to grow FMEG at 1.5x-2x industry growth and a FY30 EBITDA margin target of 8-10%.; Export growth picking up further as order pipeline remains strong and international demand sustains.; EHV plant commissioning and capacity expansion (EHV expected to be commissioned in 1QFY28) improving supply capabilities.; Large EPC order book (stated at INR90-100b) providing revenue visibility if milestones are executed.

Risks: Commodity-price movements remain a key monitorable and can compress gross margins if raw-material trends turn adverse.; Export logistics and geopolitical uncertainties (including transit-time increases) could weaken export growth and affect volumes and margins.; Execution risk in EPC business as revenues are milestone-based and depend on timely project delivery.; Ongoing NCLT insolvency proceedings (appeal filed; NCLAT has stayed the order) pose legal uncertainty.; Working-capital normalisation risk as the WC cycle has been affected by higher use of letters of credit and could increase cash conversion days.; Competition risk from new entrants into the wire business (e.g., UTCEM) which may pressure market share or pricing.; Margin sensitivity to higher ad spend or other operating costs which have the potential to reduce OPM if sustained.

**Centrum Broking, 2026-10-15** (Q2FY27): Buy; TP 9990 (previous None); CMP 8207  [`Main_POLYCAB_Q2FY27_bc9bd7779f04e48e923886d7.json`]

Thesis: Polycab reported robust Q2FY27 operating performance driven by strong Wires & Cables momentum and an accelerated FMEG scale-up, with revenue and profitability beats that the analyst attributes to healthy demand trends, market positioning and superior execution. The firm’s FMEG business has materially scaled in H1FY27 and management targets growth ahead of industry in both Wires & Cables and FMEG, which supports upward estimate revisions. Valuation is explicitly anchored to a 35x multiple on H1FY29E EPS and the revised target price reflects that multiple; the call therefore rests on continued margin expansion from mix and operating leverage as FMEG scales. If margin recovery or FMEG scale-up does not materialise as assumed, the multiple-based valuation will be at risk and estimates would need downward revision.

Catalysts: Strong Wires & Cables demand and market positioning driving revenue momentum.; Rapid FMEG scale-up (reported strong YoY FMEG sales growth and rising EBIT margin) supporting earnings re-rating.; EHV plant commissioning (likely in early FY28) expected to add capacity and mix benefits.; Data centre capacity expansion in India creating a structural opportunity for high-margin LV/MV/HV cable sales.; Export market scale-up and large export order book across USA, Europe, LATAM & Asia.

Risks: Polycab's 100% copper requirement is imported.; Competition risk from new entrants — report notes UltraTech entry will be felt more by wires-heavy players.; Execution risk on capacity expansion and new plant commissioning (e.g. EHV plant timeline).; Geographic/export concentration risk in existing order book across specific regions (USA, Europe, LATAM & Asia).

Q1FY27 reports (for TP changes): SBICAP Securities Limited: Buy TP 9802.0; Motilal Oswal Financial Services: Buy TP 11900; Nuvama Institutional Equities: Buy TP 10510; PL Capital (Prabhudas Lilladher): Buy TP 10764

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-20 [Global Expansion & Innovation in Cable Solutions; +0.9/-0.0]: Polycab India Ltd. showcased advanced cable solutions at RE+ 2026, indicating a strategic focus on strengthening its global energy infrastructure ambitions. This highlights the company's commitment to product innovation and expanding its international market presence.
- 2026-11-20 [Near-term Margin Pressure & Potential Underperformance; +0.0/-0.9]: Polycab India Ltd. is anticipated to experience near-term margin pressure. This follows a period of strong growth over the past four years, but there is a concern that the company might underperform its peers in the near future.
- 2026-10-28 [MSCI Index Deletion Deferral; +0.1/-0.2]: MSCI has announced a deferral of the deletion of Polycab India from its indexes. This decision is pending further developments and clarifications from relevant authorities, indicating a temporary hold on a potentially negative event for the company.
- 2026-10-20 [IBC Proceedings Against Polycab for Small Dues; +0.4/-0.3]: An insolvency plea was admitted against Polycab India by the NCLT Ahmedabad bench over an alleged operational debt of Rs. 2.79 crore claimed by supplier Asier Metals. This raised concerns given Polycab's strong financial position (net cash balance of Rs. 4,194 crore and shareholders' net worth of Rs. 12,009 crore in FY26). The National Company Law Appellate Tribunal (NCLAT) subsequently stayed the
- 2026-10-16 [Robust Q2FY27 Performance Driven by Demand Across Segments; +0.9/-0.05]: Polycab India reported a strong Q2FY27 with consolidated revenue surging 53% year-on-year to nearly Rs.10,000 crore, fueled by robust demand across its business segments. The core Wires & Cables (W&C) business, which constitutes 84% of revenue, grew by 47%. The Fast-Moving Electrical Goods (FMEG) segment demonstrated exceptional growth of over 120%, doubling its contribution to 10% of consolidated
- 2026-10-16 [Intensifying Competition, Margin Pressures, and Cautious Outlook; +0.1/-0.7]: Despite strong operational performance, Polycab India faces significant headwinds from intensifying competition, notably with UltraTech Cement's entry into the wires segment with its 'Ultravolt' brand. Analysts highlight concerns over significant capacity additions by peers and the potential for disrupted pricing discipline, which could impact market share and profitability. Raw material costs, pa
- 2026-10-16 [Polycab India's Robust Performance Amidst Rising Market Caution; +0.65/-0.25]: Polycab India has shown strong financial performance, delivering on growth and reporting a robust Q2. Despite these positive results, there is a growing sense of caution in the market, and competition is intensifying, indicating potential future challenges for the company.
- 2026-10-15 [Sept-Quarter Financial Results; +0.4/-0.0]: Polycab India Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 98.99 billion rupees and a consolidated net profit of 9.77 billion rupees.
- 2026-10-13 [Polycab India's F&O Ban and Insolvency Dispute; +0.05/-0.85]: Polycab India's shares dropped over 5% following the National Stock Exchange's (NSE) announcement to exclude the company from the Futures & Options (F&O) segment, effective December 30, 2026. This decision stemmed from the National Company Law Tribunal (NCLT) admitting an insolvency petition against Polycab concerning an alleged operational debt of ₹2.79 crore. Although the National Company Law Ap
- 2026-10-13 [Intensified Competition in Cable & Wire Market; +0.15/-0.65]: Polycab India's stock, along with other cable and wire companies, saw declines of up to 5% due to heightened competition in the sector. The Aditya Birla Group's launch of 'Ultravolt,' a new wires and cables business with a ₹1,800 crore investment, is set to increase competitive pressure, particularly in house wires, flexible wires, and low-voltage segments. While new entrants will take time to est

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **C&W volume growth** (`sales_volume`, shared; infra / cables_wires): volume growth (not just value; copper inflates value). row in B:   (Q2 FY27, not_disclosed)
- **Mix** (`mix_institutional_b2c_export`, shared; infra / cables_wires): institutional vs B2C; export share. row in B: 5.0% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / cables_wires): vs guided band. row in B: 14.4% % (Q2 FY27, ok)
- **Capacity and capex** (`capacity_capex`, shared; infra / cables_wires): capacity added on schedule; utilisation. row in B: 2,924 Rs mn (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / cables_wires): debtor and inventory days. row in B: 33 days (Q2 FY27, ok)
- **DC orders / EHV and specialty cable demand** (`dc_ehv_cable_demand`, shared; ai_dc / cables): named DC orders; EHV share. row in B:   (Q2 FY27, not_disclosed)
- **C&W volume growth** (`sales_volume`, shared; ai_dc / cables): as in Infra. row in B:   (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

