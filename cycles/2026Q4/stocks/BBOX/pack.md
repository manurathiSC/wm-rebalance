# BBOX: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Black Box Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BBOX/`.

- **ai_dc** (SCNM_0027): held, start weight 7.49%; sub-sector **compute_it** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/BBOX.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: BBOX
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/BBOX.txt", kind: input_pack, period: "Q2 FY27 / H1 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/BBOX/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (FY26 and Mar-21 to Mar-26 history inside)", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/BBOX/concall/Q2FY27/OverallSummary_BBOX_Q2FY27_6affc112513529a3b5185bf0.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-19}
  - {path: "cycles/2026Q4/stocks/BBOX/concall/Q2FY27/Pos_BBOX_Q2FY27_6affc112513529a3b5185bf0.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-19}
  - {path: "cycles/2026Q4/stocks/BBOX/concall/Q2FY27/Neg_BBOX_Q2FY27_6affc112513529a3b5185bf0.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-19}
  - {path: "cycles/2026Q4/stocks/BBOX/concall/Q2FY27/Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json", kind: concall_summary, period: "Q2 FY27 / FY27 / FY28 outlook", doc_date: 2026-11-19}
business_type: compute_systems_integration
template_fit: partly_fits
template_fit_reason: "Data-centre build-out and hyperscaler integration fit a systems integrator, but about 84% of FY26 revenue is network, connectivity, enterprise and managed-services integration, about 14% is technology products, and about 2% other services."
template_fit_source: "deck p.29, p.31; deck p.5"
segments:
  - {name: "Global Solutions Integration", what_it_does: "network and system integration, support services, managed services, data-centre build-out and connectivity, enterprise networking, modern workplace, cybersecurity", share: "~84% of revenue", base: "FY26", source: "deck p.29"}
  - {name: "Technology Product Solutions", what_it_does: "hardware and products: KVM/AV switching, video wall control, IoT monitoring, factory pre-configuration, consulting bundles", share: "~14% of revenue", base: "FY26", source: "deck p.31"}
  - {name: "Other Services", what_it_does: "other services; not itemised in the pack", share: "~2% of revenue", base: "FY26", source: "deck p.29"}
  - {name: "Data centre (inside Global Solutions Integration)", what_it_does: "hyperscale and colocation data-centre build-out, connectivity, DC support; company is running multiple gigawatt-scale projects", share: "20% of revenue (17% in FY26)", base: "Q2 FY27 revenue (FY26 for the 17%)", source: "deck p.5; concall: Pos_BBOX_Q2FY27_6affc112513529a3b5185bf0.json (data-centre contribution)"}
  - {name: "Enterprise networking, cabling and modern workplace (inside Global Solutions Integration)", what_it_does: "LAN/WAN, wireless, private LTE, structured cabling, AV/UC, contact centre, cybersecurity for banks, healthcare, retail, airports", share: "not_in_this_document", base: "n/a", source: "deck p.29, p.36"}
  - {name: "2S Inovacoes Tecnologicas (Brazil) - acquired", what_it_does: "Brazil-based acquisition, about USD 50 mn revenue per company", share: "~4.8% of H1 FY27 revenue (d) 177 / 3,655 = 4.8%", base: "H1 FY27 consolidated revenue", source: "deck p.14; deck p.15 (USD 50 mn)"}
company_leads_with:
  - {fact: "Data-centre share of revenue 20% in Q2 FY27 (17% in FY26); management guides about 30% in FY27", period: "Q2 FY27 / FY27 guide", base: "consolidated (company statement)", source: "deck p.5; concall: Pos_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {fact: "Order backlog USD 1,044 mn at Sep-26, up 88% YoY; Q2 bookings USD 298 mn, H1 bookings USD 637 mn; data-centre bookings in H1 above USD 250 mn", period: "Sep-26; Q2 FY27; H1 FY27", base: "company (USD)", source: "deck p.6, p.5"}
  - {fact: "Q2 FY27 revenue Rs 1,936 cr, +22% YoY and +13% QoQ; H1 FY27 revenue Rs 3,655 cr, +23% YoY (record)", period: "Q2 FY27; H1 FY27", base: consolidated, source: "deck p.5; deck p.9"}
  - {fact: "H1 FY27 EBITDA Rs 335 cr (+29% YoY), margin 9.2% (+50 bps YoY); H1 PAT Rs 129 cr (+25% YoY per deck)", period: "H1 FY27", base: consolidated, source: "deck p.9; deck p.5"}
  - {fact: "Q2 FY27 USD 55 mn multi-site data-centre order from a US global hyperscaler; a USD 131 mn hyperscaler account is being mobilised", period: "Q2 FY27; post-quarter mobilisation", base: "company (USD)", source: "deck p.6; concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {fact: "Operating cash flow H1 FY27 Rs 115 cr vs Rs 97 cr H1 FY26; receivable collections running 90-105 days against 60-day terms (temporary, per management)", period: "H1 FY27", base: consolidated, source: "deck p.11; concall: Neg_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {fact: "About 300 employees added in the last two months; about 700 more planned over 6-9 months", period: "Oct-Nov 2026 (company statement)", base: "company", source: "deck p.5"}
kpis:
  - {id: revenue_cr, name_in_document: "Revenue from Operations", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.5", kind: own, latest: {value: 1936, period: "Q2 FY27", base: consolidated, source: "deck p.9"}}
  - {id: ebitda_margin, name_in_document: "EBITDA Margin", unit: "%", disclosed: yes, where: "deck p.9, p.5", kind: own, latest: {value: 9.2, period: "H1 FY27", base: consolidated, source: "deck p.9"}}
  - {id: pat_cr, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.5", kind: own, latest: {value: 129, period: "H1 FY27", base: consolidated, source: "deck p.9"}}
  - {id: dc_revenue_share, name_in_document: "Data center revenue contribution", unit: "%", disclosed: yes, where: "deck p.5; concall Pos", kind: own, latest: {value: 20, period: "Q2 FY27", base: "not stated in document", source: "deck p.5"}}
  - {id: order_backlog_usd_mn, name_in_document: "Order backlog ($ million)", unit: "USD mn", disclosed: yes, where: "deck p.6, p.16", kind: own, latest: {value: 1044, period: "Sep-26", base: "company (USD)", source: "deck p.6"}}
  - {id: order_bookings_usd_mn, name_in_document: "Order booking (in $mn)", unit: "USD mn", disclosed: yes, where: "deck p.6, p.16", kind: own, latest: {value: 298, period: "Q2 FY27", base: "company (USD)", source: "deck p.6"}}
  - {id: operating_cf_cr, name_in_document: "Net Cash from Operating Activities (A)", unit: "Rs cr", disclosed: yes, where: "deck p.11, p.26", kind: own, latest: {value: 115, period: "H1 FY27", base: consolidated, source: "deck p.11"}}
  - {id: cash_conversion, name_in_document: "operating cash-to-EBITDA ratio", unit: "%", disclosed: yes, where: "concall: Neg_BBOX_Q2FY27_6affc112513529a3b5185bf0.json", kind: own, latest: {value: 34.3, period: "H1 FY27", base: "not stated in document", source: "deck p.11 operating cash Rs 115 cr / deck p.9 EBITDA Rs 335 cr (d)"}}
  - {id: headcount, name_in_document: "Global Workforce (~4,000 employees)", unit: "count", disclosed: yes, where: "deck p.34", kind: own, latest: {value: 4000, period: "Mar-26", base: "company", source: "deck p.34 (footnote: information as of March 2026)"}}
guidance:
  - {item: "FY27 revenue", status: given, value: "Rs 7,800-8,000 cr, +23-27% YoY", source: "deck p.16"}
  - {item: "FY27 EBITDA", status: given, value: "Rs 725-750 cr, +27-32%; margin 9.3-9.4%", source: "deck p.16"}
  - {item: "FY27 PAT", status: given, value: "Rs 300-325 cr, +38-50%", source: "deck p.16"}
  - {item: "FY27 order booking", status: given, value: "USD 1,325-1,450 mn (deck); USD 1.31-1.5 bn (concall)", source: "deck p.16; concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {item: "FY27 exit order backlog", status: given, value: "USD 1,300-1,400 mn", source: "deck p.16; concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {item: "FY27 revenue growth (concall wording)", status: given, value: "around 20-23%; target upper end of Rs 7,800-8,000 cr (see flags)", source: "concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {item: "EBITDA margin", status: given, value: "10% in Q4 FY27; 10% or higher medium term; 10-12% by FY30 possible (not yet stated as guidance)", source: "deck p.5; concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {item: "FY30 organic revenue", status: given, value: "about Rs 12,000 cr (about USD 1.3 bn), about 17% CAGR from FY26 Rs 6,322 cr", source: "deck p.13"}
  - {item: "FY30 revenue aspiration", status: given, value: "Rs 18,000 cr (USD 2 bn) = organic about Rs 12,000 cr + inorganic about Rs 6,000 cr", source: "deck p.15"}
  - {item: "Inorganic acquisitions", status: given, value: "Rs 6,000 cr (about USD 700 mn) of revenue intended via acquisitions; USD 600-700 mn of acquisitive assets over three years; no close committed this FY", source: "deck p.14; concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {item: "Net margin", status: given, value: "about 6-6.5% over the next two to three years", source: "concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {item: "Capacity", status: not_in_this_document, value: null, source: "deck (whole), concall Pos/Neg/Plan read"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck (whole), concall Pos/Neg/Plan read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, receivable_days, roce]
  not_used: ["pb (asset-light, book value is not the earning base)", "ev_ebitda_ttm alone (net cash and working capital swing it)"]
  reason: "Systems integrator with lumpy projects and working-capital needs: earnings power against the 5-year average read with the order book; goodwill and the Brazil acquisition make the earnings base recent."
  follows: "ai_dc/compute_it note section 4 (default kept)"
  needs_input:
    - "order_book_cover: BBOX order book not in valuation_inputs, metric not computed by code"
    - "receivable_days: not in valuation_inputs, not computed by code"
    - "roce: listed in the note, not in valuation_inputs, not computed by code"
    - "5-year average EPS predates the Brazil acquisition and the preferential issue; share count not stated (profile implies about 17.8 cr, derived)"
valuation_inputs:
  - {fact: "Basic EPS Q2 FY27 Rs 4.09 (not annualised) with PAT Rs 73 cr implies about 17.8 cr shares (d) 73 / 4.09 = 17.8 cr", share_count: "not_in_this_document; implied weighted count", source: "deck p.9"}
  - {fact: "Preferential issue Rs 386 cr: 25% raised in FY25 and 75% at end Mar-26 (regulatory timelines); equity share capital Rs 34 cr (Mar-25) to Rs 36 cr (Mar-26)", share_count: "not stated; issue completed mostly by Mar-26", source: "deck p.23 footnote; deck p.25"}
  - {fact: "Borrowings Sep-26: non-current Rs 1,185 cr + current Rs 26 cr = Rs 1,211 cr (d); cash and cash equivalents Rs 610 cr; lease liabilities Rs 340 cr (d) 266 + 74", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.10"}
  - {fact: "Borrowings Mar-26: non-current Rs 797 cr + current Rs 30 cr = Rs 827 cr (d); cash Rs 540 cr; lease liabilities Rs 326 cr (d) 263 + 63", balance_sheet_date: "31-Mar-26", base: consolidated, source: "deck p.10"}
  - {fact: "Total equity Rs 1,416 cr at Sep-26 (Rs 1,287 cr at Mar-26)", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.10"}
  - {fact: "FY26 consolidated: revenue Rs 6,322 cr, EBITDA Rs 570 cr, PAT Rs 218 cr, basic EPS Rs 12.78", period: "FY26", base: consolidated, source: "deck p.24"}
  - {fact: "Goodwill Rs 381 cr (Mar-26) to Rs 963 cr (Sep-26), a rise of Rs 582 cr (d)", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.10"}
  - {fact: "Brazil acquisition (2S Inovacoes) Rs 177 cr revenue in H1 FY27, about 4.8% of H1 revenue (d) 177 / 3,655", period: "H1 FY27", base: consolidated, source: "deck p.14"}
break_signals:
  - {signal: "Operating cash flow FY25 Rs -88 cr, FY26 Rs +84 cr, H1 FY27 Rs +115 cr", source: "deck p.26; deck p.11"}
  - {signal: "Working-capital outflow H1 FY27 Rs -200 cr vs Rs -135 cr H1 FY26", source: "deck p.11"}
  - {signal: "Collections 90-105 days vs 60-day customer terms; operating cash-to-EBITDA 35-36%", source: "concall: Neg_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
  - {signal: "Total borrowings Rs 827 cr (Mar-26) to Rs 1,211 cr (Sep-26) (d)", source: "deck p.10"}
  - {signal: "Gross margin H1 FY27 30.0% vs 30.5% H1 FY26; Q2 FY27 29.6% vs 30.2% Q2 FY26", source: "deck p.9"}
  - {signal: "Contract assets Rs 280 cr (Mar-26) to Rs 562 cr (Sep-26); current contract liabilities Rs 535 cr to Rs 844 cr", source: "deck p.10"}
  - {signal: "Ramp of about 1,000 hires (300 added, 700 planned) ahead of hyperscaler revenue; hyperscaler revenue expected in H2 FY27", source: "deck p.5; concall: Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.json"}
web_facts: []
flags:
  - {type: guidance_mismatch, detail: "FY27 revenue growth guidance: +23-27% YoY on Rs 7,800-8,000 cr (deck p.16, used) vs about +20-23% (concall Plan_BBOX_Q2FY27)"}
```

## B. KPI values for BBOX (`cycles/2026Q4/data/kpi/kpi_values.csv`, 42 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1936 | 1585 (Q2 FY26) | 1718 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 175 | 143 (Q2 FY26) | 149 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 9 | 9 (Q2 FY26) | 9 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | -9 | -13 (Q2 FY26) | -4 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 50 | 39 (Q2 FY26) | 48 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 35 | 29 (Q2 FY26) | 36 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 81 | 61 (Q2 FY26) | 61 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 73 | 56 (Q2 FY26) | 56 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 4.09 | 3.27 (Q2 FY26) | 3.15 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 13.8747 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 1153 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1265.81 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 243.04 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 69.9539 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_cr |  | Q2 FY27 | 1,936 | 1,585 (Q2 FY26; p.9) | 1,719 (Q1 FY27; p.9) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | extract | ok | Revenue from operations Q2 FY27, +22% YoY; Consolidated P&L Revenue from Operations row |
| ebitda_margin |  | H1 FY27 | 9.2% | 8.7% (H1 FY26; p.9) |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | extract | ok | EBITDA margin H1 FY27; Q2 9.0% on same page; pq empty: half-year line and previous half not printed |
| pat_cr |  | H1 FY27 | 129 | 103 (H1 FY26; p.9) |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | extract | ok | PAT H1 FY27, +25% YoY; pq empty: half-year line and previous half not printed |
| dc_revenue_share |  | Q2 FY27 | 20% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-13 | extract | ok | Data centre revenue contribution in Q2; 17% in FY26 (deck p.5); Deck gives Q2 FY27 at 20 percent and FY26 at 17 percent; no Q2 FY26 or Q1 FY |
| order_backlog_usd_mn |  | 30 Sep 2026 | 1,044 | not disclosed | 949 (Jun '26; p.6) | 792 (31-Mar-2026; p.6) | USD mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-13 | extract | ok | Order backlog in $ million; deck p.6 also prints ~Rs 9,975 cr; py not printed (no Sep 25 backlog; chart has Mar 25 and Mar 26); pq is Jun 26 |
| order_bookings_usd_mn |  | Q2 FY27 | 298 | not disclosed | not disclosed |  | USD mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-13 | extract | ok | Order booking Q2 in $ million; H1 $637 mn (deck p.5); Deck gives Q2 FY27 298 and H1 FY27 637 only; no Q2 FY26 or Q1 FY27 bookings printed; s |
| operating_cf_cr |  | H1 FY27 | 115 | 97 (H1 FY26; p.11) |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-13 | extract | ok | Net cash from operating activities (A), H1 FY27; pq empty: half-year line and previous half not printed |
| cash_conversion |  | H1 FY27 | 35% to 36% | not disclosed | not disclosed | not disclosed | % | not stated | concall/Q2FY27/Neg_BBOX_Q2FY27_6affc112513529a3b5185bf0.json | 2026-11-19 | extract | ok | Operating cash-to-EBITDA ratio, verbal on call; call does not name the period explicitly; Concall gives 35 to 36 percent operating cash to E |
| headcount |  | Mar-26 | ~4,000 | not disclosed |  | ~4,000 (31-Mar-2026; p.34) | count | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.34 | 2026-11-13 | extract | ok | Global workforce; footnote says information as of March 2026; Only Mar-26 headcount (about 4,000) printed; Mar-25 not printed; year-end line |
| ai_gpu_revenue | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-13 | extract | not_disclosed | searched deck and concall: no AI or GPU systems revenue; data centre share is K04 |
| order_book | yes | Q2 FY27 | 1,044 | not disclosed | 949 (Jun '26; p.6) | 792 (31-Mar-2026; p.6) | USD mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-13 | extract | ok | Copied from K05 (order backlog Sep-26); py not printed (no Sep 25 backlog); pq is Jun 26 total on the backlog chart (same as order_backlog_u |
| gross_ebitda_margin | yes | Q2 FY27 | 29.6% | 30.2% (Q2 FY26; p.9) | 30.5% (Q1 FY27; p.9) |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | extract | ok | Gross profit margin Q2 FY27 (prior-year Q2 30.2%); EBITDA margin Q2 9.0% on same page; Gross Profit Margin row of consolidated P&L |
| receivable_days_concentration | yes | Q2 FY27 | 908 | not disclosed | not disclosed | 1,153 (31-Mar-2026; p.10) | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-13 | extract | ok | Trade receivables at 30 Sep 2026 (Mar-26: 1,153); top-10 clients 48% of revenue (deck p.8); Trade receivables printed only for Sep-26 and Ma |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue | Rs 7,800 – 8,000 cr (revenue) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-13 | ok | Guidance table; YoY growth guided at 23-27% |
| guidance_fy27_ebitda | Rs 725 – 750 cr (EBITDA) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-13 | ok | EBITDA guided at 27-32% YoY |
| guidance_fy27_pat | Rs 300 – 325 cr (PAT) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-13 | ok | PAT guided at 38-50% YoY |
| guidance_fy27_order_booking | $1,325 – 1,450 mn (order booking) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-13 | ok | Deck used; call Plan file gives $1.31-1.5 bn, a small difference, not flagged |
| guidance_fy27_exit_order_backlog | $1,300 – 1,400 mn (exit order backlog) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-13 | ok | Deck table; call Plan file agrees |
| guidance_fy27_revenue_growth_concall_wording | Revenue is expected to grow around 20% to 23% | next two to two and a half yea | concall/Q2FY27/Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.jso | 2026-11-19 | ok | Medium-term wording, not FY27; FY27 growth is guided at 23-27% on deck p.16 |
| guidance_ebitda_margin | 9.3% – 9.4% (EBITDA margin) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-13 | ok | Deck p.16, 30-40bps YoY; deck p.5 also names a 10% EBITDA margin target in Q4 FY27 |
| guidance_fy30_organic_revenue | ~₹12,000cr (~$1.3bn) organic revenue | FY30 | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-13 | ok | Organic revenue aim; FY26 6,322 cr (deck p.13) |
| guidance_fy30_revenue_aspiration | ₹18,000cr ($2bn) revenue aspiration | FY30 | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-13 | ok | Organic ~12,000cr plus inorganic ~6,000cr (deck p.15) |
| guidance_inorganic_acquisitions | ₹6,000cr (~$700mn) through INORGANIC acquisitions | FY30 | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-13 | ok | Deck p.14 and p.15; call Plan file: $600-700 mn of acquisitive assets over three years (no page) |
| guidance_net_margin | net margins of roughly 6% to 6.5% | next two to three years | concall/Q2FY27/Plan_BBOX_Q2FY27_6affc112513529a3b5185bf0.jso | 2026-11-19 | ok | Call Plan file; no deck figure |
| guidance_capacity | not given |  |  | 2026-11-13 | not_disclosed | searched deck and concall: no company capacity guidance; 100 GW in call is US industry capacity |
| guidance_dividend | not given |  |  | 2026-11-13 | not_disclosed | searched deck and concall: no dividend guidance |

**Profile may be stale** (fetch agent, 2026-11-13): Acquisition of Brazil-based 2S Inovações Tecnológicas; contributed Rs 177 cr revenue in H1 FY27 (as printed); no form line covers acquisitions (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'receivable_days', 'roce']; not used: ['pb (asset-light, book value is not the earning base)', 'ev_ebitda_ttm alone (net cash and working capital swing it)']
- reason: Systems integrator with lumpy projects and working-capital needs: earnings power against the 5-year average read with the order book; goodwill and the Brazil acquisition make the earnings base recent.; follows: ai_dc/compute_it note section 4 (default kept); needs input: ['order_book_cover: BBOX order book not in valuation_inputs, metric not computed by code', 'receivable_days: not in valuation_inputs, not computed by code', 'roce: listed in the note, not in valuation_inputs, not computed by code', '5-year average EPS predates the Brazil acquisition and the preferential issue; share count not stated (profile implies about 17.8 cr, derived)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 15607.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 70.1 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1265.81 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 635.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/BBOX/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 15677.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 24.69 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 64.2175 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 88.45 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 9.936 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.396 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 9.936 (DB freeze 2026-12-04) |
| pb | 12.1278 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.09 | % | ok | screener | stocks/BBOX/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 15,607 cr; rank (trading universe) 431; GICS IT Consulting & Other Services; last results 2026-11-13.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 5,370 cr | 151 cr | 2.8 | 73 cr | 4.79 | 31.1 | 1.85 | 95 cr | 44 cr |
| 2023 | 6,288 cr | 103 cr | 1.6 | 24 cr | 3.03 | 8.5 | 2.12 | 18 cr | -81 cr |
| 2024 | 6,282 cr | 272 cr | 4.3 | 138 cr | 9.99 | 35.4 | 1.48 | 140 cr | 89 cr |
| 2025 | 5,967 cr | 359 cr | 6.0 | 205 cr | 15.90 | 33.0 | 1.24 | -88 cr | -132 cr |
| 2026 | 6,322 cr | 378 cr | 6.0 | 218 cr | 15.97 | 21.3 | 0.90 | 84 cr | 12 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 243 cr; 1y / 3y TTM NI CAGR 10.659 / 40.951; quality comment: valid data
- Net debt Rs 70 cr at 31-Mar-26 (total debt 1,153 - cash 1,083, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,266 cr at 30-Sep-26; gross debt FY21 328, FY22 481, FY23 628, FY24 712, FY25 942, FY26 1,153. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 12.13; P/E 64.2; fwd P/E 1y / 2y 50.5 / 29.1
- Estimates: FY1 revenue growth 23.621; FY1 / FY2 EPS growth 25.408 / 117.494
- Price: close 878.80; change 1m / 3m / 6m / 1y 10.3% / 22.1% / -16.8% / 64.6%; distance from 52-week high -20.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 69.95% (0.00 pp), MF 3.32% (-0.08 pp), FII 3.78% (-0.90 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 29.0749, STG 66.7732, LTG 63.5958, value 14.5161, RS 1y 90.3125, momentum 73.1454; bottom-quintile: value [cutoff: 0.49325, got: 0.3969], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1191 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.7037 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.3184 | >= 2.5 |
| default probability (SDP) | 0.1062 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       value_score [cutoff: 0.49325, got: 0.3969], .
Liquidity: avg Rs 83.9705 cr/day; % days 100; one-mil % 0.1191; max 0.7037.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BBOX/quarterly.csv` <- https://www.screener.in/company/BBOX/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1497.0 | -5.0 | 133.0 | 9.0 | -17.0 | 55.0 | 51.0 | 3.04 |
| Dec 2024 | 1502.0 | -9.0 | 134.0 | 9.0 | -12.0 | 59.0 | 56.0 | 3.31 |
| Mar 2025 | 1545.0 | 4.0 | 143.0 | 9.0 | -10.0 | 58.0 | 60.0 | 3.57 |
| Jun 2025 | 1387.0 | -3.0 | 116.0 | 8.0 | -11.0 | 45.0 | 47.0 | 2.79 |
| Sep 2025 | 1585.0 | 6.0 | 143.0 | 9.0 | -13.0 | 61.0 | 56.0 | 3.27 |
| Dec 2025 | 1660.0 | 11.0 | 147.0 | 9.0 | -21.0 | 57.0 | 50.0 | 2.92 |
| Mar 2026 | 1691.0 | 9.0 | 164.0 | 10.0 | -12.0 | 76.0 | 65.0 | 3.65 |
| Jun 2026 | 1718.0 | 24.0 | 149.0 | 9.0 | -4.0 | 61.0 | 56.0 | 3.15 |
| Sep 2026 | 1936.0 | 22.0 | 175.0 | 9.0 | -9.0 | 81.0 | 73.0 | 4.09 |

## 3. Return since the last rebalance

- ai_dc: 23.7% (2026-09-17 -> 2026-12-03); vs benchmark 17.6 pp; contribution 1.78 pp; sub-sector -10.6 pp; stock-specific 28.1 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BBOX/Q2FY27/`)

Call: 2026-11-19; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/90326.pdf

**Summary**

Management struck an upbeat tone, saying the quarter extended a strong growth run driven by backlog execution, project progress and new wins. Revenue reached INR1,936 crores in Q2 FY27, a record quarter, while H1 FY27 revenue of INR3,655 crores was also a record, and bookings of $298 million in the quarter helped lift backlog to a record $1.04 billion, up 88% year on year. A major focus was the expanding data center opportunity, which contributed 20% of Q2 revenue and is expected to rise to about 30% in FY27, supported by AI, cloud and hyperscale infrastructure demand. Management also emphasized broader diversification across enterprise solutions and technology products, while noting that the current hiring surge, including about 300 employees added recently and plans for 700 to 800 more, is intended to support delivery scale. At the same time, they acknowledged temporary cash collection pressure from large projects and said cash conversion should improve as the investment phase tapers off. For the near term, they guided to materially stronger second-half bookings, FY27 bookings of $1.31 billion to $1.5 billion, and an exit backlog of $1.3 billion to $1.4 billion.

**Positives**

- **Record Revenue and Earnings Growth**: The company delivered its highest-ever quarterly and half-yearly revenue, with Q2 FY27 revenue reaching INR1,936 crores, up 22% year on year and 13% sequentially, and H1 FY27 revenue rising 23% year on year to INR3,655 crores. Profitability also improved, with Q2 EBITDA increasing 23% year on year to INR175 crores and H1 profit after tax rising 16% year on year to INR129 crores. The performance was supported by strong execution across segments, healthy order momentum, and a growing contribution from enterprise and data center activities, indicating that growth is translating into stronger operating results.
- **Strong Order Inflow and Expanding Backlog Visibility**: Order intake remained robust across the core business, with Q2 FY27 bookings of $298 million and H1 bookings of $637 million, while backlog climbed to a record $1.04 billion, up 88% year on year. The backlog now includes a larger share of multi-year, project-led engagements, which extends revenue visibility over the next 24 to 36 months and supports a more durable growth profile. Management also expects the backlog tenure to lengthen further as larger data center projects are added, reinforcing confidence in continued execution and stronger revenue conversion ahead.
- **Hyperscale Data Center Opportunity and Market Tailwinds**: Data centers have become a major growth driver, with bookings crossing $250 million in H1 FY27 and management expecting this business to expand further as AI infrastructure, cloud computing, and hyperscale spending accelerate. Data center revenue contribution rose to 20% of Q2 revenue from about 17% in FY26, and management expects it to increase to around 30% in FY27. The company highlighted a substantial pipeline of large hyperscale opportunities, a favorable U.S. market buildout, and broad industry investment trends that should continue to support demand for connectivity, network infrastructure, and mission-critical project delivery.
- **Enterprise Diversification and Broader Customer Wins**: Beyond hyperscale, the company is broadening its revenue base through enterprise solutions and technology products, with Q2 engagements spanning technology, healthcare, financial services, industrial, and retail customers. Several notable customer wins in data center and enterprise businesses demonstrate expanding participation across larger infrastructure projects and a wider customer set. Management also sees momentum in the technology products business as customers modernize critical operations, which adds a second growth engine alongside hyperscale data center demand.
- **Strong Future Revenue Visibility and Guidance Confidence**: Management expressed confidence in meeting FY27 guidance and believes the second half will be materially stronger, supported by backlog conversion, improving project execution, and a robust pipeline. It expects second-half organic bookings to be significantly higher than the first half, which could lift the exit backlog to about $1.3 billion to $1.4 billion and support organic growth of roughly 15% to 20% or more. The company is also targeting the upper end of its revenue guidance and has already begun FY28 booking discussions, suggesting sustained momentum into the next fiscal year.
- **Margin Expansion and Cash Flow Improvement Potential**: Management expects revenue from hyperscaler projects to ramp in the second half, improving cost absorption and operating leverage and helping margins move toward a 10% EBITDA target in Q4 FY27. Over the medium term, the company sees the potential to sustain 10% or higher EBITDA margins, with further upside at scale as operating leverage increases. Cash conversion is also expected to improve materially as heavy upfront investments taper off and project mobilization normalizes, allowing a larger share of profitability to flow through to cash and supporting stronger returns on equity and capital employed.
- **Structural AI Infrastructure Growth Tailwind**: The company views AI infrastructure spending as a long-duration structural opportunity, with no expected rollback in demand in the U.S. or globally. Management cited major industry announcements, continued customer engagement, and ongoing investment in land, power, core, and shell capacity as evidence that the cycle remains strong. The favorable backdrop is reinforced by expectations for massive hyperscaler capex and large increases in data center capacity, creating a multi-year opportunity set for the company.
- **Global Footprint and International Expansion**: The company’s presence across 35 countries and its global-local operating model are key competitive advantages that are helping it win more business outside the U.S. Europe is showing continued growth across hyperscalers, enterprise customers, and American clients operating in the region, while India remains a strategically important center of excellence and development hub. Recent expansion into LATAM and expectations for further wins in Europe, Asia Pacific, and India suggest that the international platform can continue to diversify and enlarge the growth base.
- **Acquisition Strategy as a Growth Accelerator**: Management continues to actively pursue accretive, capital-efficient acquisitions as a complement to organic growth, with a three-year ambition to acquire $600 million to $700 million of assets. The company believes acquired businesses can be improved over time and eventually lift margins as scale and stability increase. This creates an additional pathway to accelerate revenue growth toward the long-term $2 billion target while preserving discipline around returns and shareholder value.
- **Operational Scale-Up Supporting Longer-Term Profitability**: The company is investing in leadership, engineering, sales, and delivery capabilities to support larger and more complex projects, especially in the U.S. hyperscale market. Hiring is already underway, with roughly 300 employees added recently and further expansion planned to support major data center execution. Management believes the business is asset-light, with depreciation and interest costs remaining broadly contained even as revenue grows, which should help convert operating gains into stronger net margins over time.

**Negatives**

- **Working Capital Drag from Large Project Ramp-Up Delays**: The company is experiencing a temporary but meaningful cash conversion setback because large projects are taking longer to cycle into normal billing and collection patterns. Customer payment terms are 60 days, but initial receipts are only arriving after 90 to 105 days due to setup, mobilization, and reconciliation frictions. This has kept the operating cash-to-EBITDA ratio suppressed at about 35% to 36%, creating a working capital drag despite underlying profitability. Management expects the issue to ease as the heavy investment phase fades and projects normalize, but near-term cash generation remains adversely affected.

**Plans / guidance**

- Management plans to deepen strategic customer relationships and broaden the mix of technology solutions offered, while continuing to position data centers as a major growth driver supported by AI, cloud computing, and hyperscale infrastructure investment.
- Data center order bookings are expected to keep building on the more than $250 million booked in H1 FY27, with a sizable hyperscale pipeline expected to convert into additional wins over the coming quarters and data centers’ revenue mix projected to rise from 20% of Q2 FY27 revenue to roughly 30% in FY27.
- The company intends to expand its hyperscale participation by leveraging established relationships, technical expertise, and gigawatt-scale project delivery capabilities, while strengthening engineering and delivery capacity, particularly in the United States, to support expected U.S. capacity additions of more than 100 gigawatts over the next few years.
- Management sees a strong multi-year AI infrastructure opportunity, citing expected spending of about $725 billion to $750 billion by the four largest hyperscalers in 2026 and trillions more over the next few years, and expects demand for data center capacity, connectivity, and related infrastructure to remain sustained.
- The company plans to extend its enterprise solutions and technology products businesses alongside the hyperscale opportunity, supported by stronger leadership, engineering, sales, and delivery capabilities, and is progressing toward recruiting nearly 3,000 professionals by FY30, primarily in the United States, with hiring already underway for major data center projects.
- Management expects a growing backlog and deeper participation in large-scale data center programs to help convert demand into sustainable revenue growth, and said second-half order-booking and execution momentum should support the next fiscal year.
- To support hyperscaler delivery, the company front-loaded hiring, having added approximately 300 employees recently and planning to add 700 to 800 more over the next six to nine months; revenue from these projects is expected to ramp in the second half, supporting cost absorption, operating leverage, and a move toward a 10% EBITDA margin in Q4 FY27.
- Management targets sustained EBITDA margins of 10% or higher over the medium term while maintaining healthy returns on capital, with near-term margins expected to remain within guidance due to disciplined cost control and improving operating efficiency.
- The company expects to accelerate conversion of its order backlog into revenue in H2, remain confident in meeting FY27 guidance, and focus on disciplined project execution, working capital management, and capital allocation to support higher-quality earnings and long-term growth.
- Management believes there is no sign of slowdown in backlog, pipeline, or customer demand, and expects current AI infrastructure spending and commercial engagement to continue supporting goals over the coming years without any rollback this year or over the next several years.
- For the broader business, the company expects second-half organic order bookings to be materially stronger than the first half and close to $1 billion, with full-year bookings guided at $1.31 billion to $1.5 billion; this should support an exit backlog of about $1.3 billion to $1.4 billion for the next fiscal year and organic growth of about 15% to 20% or higher, helping the company aim for the upper end of INR7,800 crores to INR8,000 crores revenue guidance.
- Management reiterated plans to pursue accretive, capital-efficient acquisitions, targeting growth acceleration toward 25% to 30% and a combined organic-inorganic revenue objective of $2 billion by FY30, while keeping acquisition decisions disciplined and shareholder-value focused.
- The company remains focused on order backlog and bookings as the core near-term priority, and said it will continue evaluating inorganic opportunities only if they are accretive, capital-efficient, and supportive of return on capital and equity returns.
- Management expects strong cash generation and an asset-light model to keep depreciation and interest expense broadly contained even as revenue grows toward $2 billion, with operating profitability expected to flow through to net margins of roughly 6% to 6.5% over the next two to three years and return on equity and capital employed improving over time.
- Revenue is expected to grow around 20% to 23%, while depreciation and interest costs are expected to stay broadly flat over the next two to two and a half years, and incremental debt from selective inorganic opportunities is expected to have only a limited impact on profitability.
- The company expects backlog tenure to lengthen as larger data center orders with 18- to 36-month terms are added, rising from about 18 months to roughly 20 to 22 months and potentially 24 months over the next year, while FY28 order-booking discussions are already underway and are expected to be stronger than FY27.
- Management expects enterprise demand to ramp through airports, banking centers, and healthcare customers, alongside continued hyperscaler demand, and sees the resulting demand spillover broadening the order pipeline in FY28.
- The company is targeting the higher end of full-year guidance, and cash conversion is expected to improve as profitability scales, most investment spending has already been absorbed, and project setup, mobilization, and reconciliation delays normalize; management also expects the current 35% to 36% operating cash-to-EBITDA ratio to rise substantially by the exit of Q4.
- In data centers, management is intentionally shifting toward larger, more complex projects and deeper, wider customer engagement across more sites and geographies, including newer hyperscalers, co-location providers, and additional regions, with a recently won $131 million hyperscaler account being mobilized into revenue generation.
- The company plans to continue expanding internationally, with Europe expected to keep growing through work for hyperscalers, enterprise customers, and American clients in the region, and management expects further wins in Europe followed by Asia Pacific and India.

**Delivered this quarter (executed actions)**

- {'text': 'Black Box Limited submitted the transcript of its Q2 and H1 FY27 earnings conference call held on November 14, 2026 to the Bombay Stock Exchange and National Stock Exchange under Regulation 30(6) of the SEBI Listing Obligations and Disclosure Requirements Regulations, 2015.'}
- {'text': 'The company reported record quarterly revenue of INR1,936 crores in Q2 FY27, up 22% year on year and 13% sequentially, and record H1 FY27 revenue of INR3,655 crores, up 23% year on year, driven by execution of order backlog, progress on ongoing projects, and new customer wins.'}
- {'text': 'Order bookings were $298 million in Q2 FY27 and $637 million in H1 FY27, while backlog increased to approximately $1.04 billion as of September 2026 from $555 million a year earlier, representing 88% year-on-year growth and a record level.'}
- {'text': 'Management highlighted that the backlog now includes a larger mix of multi-year, project-led wins, improving revenue visibility over the next 24 to 36 months, and that several notable customer wins were secured in data center and enterprise businesses across a broader customer base.'}
- {'text': 'Data center order bookings crossed $250 million in H1 FY27, data centers contributed 20% of Q2 FY27 revenue versus about 17% in FY26, and the company mobilized a recently won $131 million hyperscaler account into the revenue cycle.'}
- {'text': 'Q2 FY27 EBITDA increased 23% year on year to INR175 crores and 10% quarter on quarter, with EBITDA margin at 9%.'}
- {'text': 'Quarterly profit after tax increased 31% year on year to INR73 crores, H1 FY27 EBITDA rose 29% to INR335 crores with margin at 9.2%, H1 FY27 profit after tax increased 16% year on year to INR129 crores, and operating cash flow was INR115 crores.'}
- {'text': 'Enterprise relationships broadened across technology, healthcare, financial services, industrial, and retail customers, with Q2 FY27 engagements spanning network infrastructure, connectivity, data center integration, and digital workplace solutions, while the technology products business gained momentum as customers modernized critical operations and invested in secure, resilient control room platforms.'}
- {'text': 'Management said large hyperscaler and enterprise contracts are predominantly services-led, with equipment and most materials generally outside scope, while any included materials typically represent only about 2% to 3% of order value; when customer breakups are provided, material margins are typically 12% to 18% and services margins are 22% to 30%.'}
- {'text': 'The company stated that it is not seeing any slowdown in its current order backlog despite U.S. political concerns, is observing faster uptake and increased mobilization needs in some locations, and has already added roughly 300 employees since the last update while targeting about 700 employees by fiscal year-end.'}
- {'text': 'Management highlighted increasing announcements and investments across land, power, core, and shell, said customer conversations remain very positive, and noted that prior investments already made in land, power, core, and shell position the company to deliver on its goals.'}
- {'text': 'The company emphasized that execution is occurring on both prior backlog and current-quarter bookings, that bookings are exceeding burn, and that order inflows are growing the order book even as revenue is recognized.'}
- {'text': 'Black Box said its global footprint across 35 countries remains a key advantage, and that a recent acquisition expanded its LATAM footprint, strengthening the overall platform.'}
- ... more in `stocks/BBOX/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Black Box described a strong start to FY27, with record quarterly revenue, a backlog of about US$950 million, and a major US hyperscaler order of US$131 million underscoring momentum in digital infrastructure. Management framed the backdrop as a large AI-led investment cycle, with demand supported by cloud, cybersecurity and next-generation networking, and said the business has been reshaped toward roughly 300 strategic accounts rather than a fragmented long tail. The emphasis was on improving revenue quality, visibility and profitability through larger enterprise and hyperscaler relationships, backed by centralized delivery, AI-led productivity, procurement discipline and tighter project controls. Management also highlighted that the Brazil acquisition broadens capabilities in networking, cybersecurity and managed services, while adding to the Latin American platform. At the same time, they noted that large hyperscaler programs convert over a longer period, often spilling into FY28, and that Q1 is typically softer. For FY27, they reiterated revenue guidance of INR7,800 crore to INR8,000 crore, with EBITDA and PAT expected to improve and operating cash flow conversion set to rise meaningfully versus FY26.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 8.0 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: IT services / systems integration (data center and enterprise infrastructure)

**MGS (management narrative): 8** (previous 8)
- Record Q2 FY27 revenue of INR 1,936 crores (up 22% YoY, 13% QoQ) and record H1 FY27 revenue of INR 3,655 crores, evidencing strong execution momentum
- Q2 bookings of $298 million and H1 bookings of $637 million drove backlog to a record $1.04 billion, up 88% YoY, with a larger mix of multi‑year project-led engagements extending 24–36 months visibility
- Data center bookings crossed $250 million in H1; data center revenue mix rose to 20% in Q2 (from ~17% in FY26) with management expecting ~30% in FY27
- A recently won $131 million hyperscaler account has been mobilized into the revenue cycle, indicating tangible conversion of large deals
- Management guided materially stronger H2 bookings with FY27 bookings of $1.31–$1.5 billion and exit backlog of $1.3–$1.4 billion, and is targeting the upper end of INR 7,800–8,000 crores revenue guidance
- Operational scale-up underway with ~300 hires already added and plans for 700–800 more to support delivery on backlog and hyperscale programs

**RSS (risks from the call): 6** (previous 6)
- Working capital drag from large project ramp-up: initial collections at 90–105 days versus 60-day terms due to setup/mobilization/reconciliation
- Operating cash-to-EBITDA ratio suppressed at ~35%–36%, evidencing near-term cash conversion pressure despite profitability
- Management expects improvement as heavy upfront investments taper and projects normalize, with stronger H2 execution and cost absorption targeted (10% EBITDA in Q4)
- Guidance indicates cash conversion should improve materially by Q4 exit as mobilization phases roll off
- No legal, regulatory, governance, or enforcement issues acknowledged on the call

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for BBOX

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for BBOX

**NPS (news positives): 8** (previous 8)
- Black Box secured a major $131 million data-center infrastructure order from a US-based hyperscaler (2026-10-14), a large, named contract win in its core market
- Record order backlog of US$1.044 billion, up 88% YoY, providing 24–36 months of revenue visibility (2026-11-13)
- Strong Q2 FY27 results: record revenue ₹19,363 million, PAT ₹726.8 million (+31% YoY), EBITDA ₹175 crore (+23% YoY), driven by hyperscale data-center infrastructure and enterprise solutions, with momentum in Technology Products and the consolidation of 2S Inovações (2026-11-13)
- Ambitious outlook: FY27 guidance for revenue growth 23–27%, EBITDA 27–32%, PAT 38–50%, and exit backlog target US$1.3–1.4 billion; bookings target US$1.3–1.5 billion; hiring plan toward US$2 billion revenue by FY30 (2026-11-13)

**NNS (news negatives): 7** (previous 10)
- RBI imposed a monetary penalty of ₹12.6 million on Black Box Ltd for regulatory non-compliance (reported 2026-11-23), a company-specific formal penalty
- The penalty size is modest versus the quarterly revenue base (₹19,363 million in Q2 FY27) and there is no indication of operational restrictions, fraud, or default, suggesting a bounded, non-severe issue
- Two separate articles on 2026-11-23 report the same RBI penalty event; treated as one underlying incident rather than multiple negatives
- No news in the window reports CBI/IT/SEBI/ED actions, fraud/accounting irregularities, or bankruptcy/default, and the remainder of coverage is operationally positive

## 6. Broker reports (S3 `aiBrokerReport_output/BBOX/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/BBOX/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-23 [RBI Monetary Penalty; +0.0/-0.9]: The Reserve Bank of India (RBI) has imposed a monetary penalty of 12.6 million Indian Rupees on Black Box Ltd. This indicates a regulatory action against the company, likely due to non-compliance with certain regulations.
- 2026-11-13 [Q2 FY27 Financial Results; +0.85/-0.0]: Black Box Ltd. reported its Q2 FY27 consolidated financial results, achieving a revenue from operations of INR 19,363 million. The company's consolidated net profit for the quarter was INR 726.8 million. The increase in revenue was driven by strong momentum in technology products.
- 2026-10-14 [Black Box Secures Major Data Center Order; +0.9/-0.05]: Black Box Ltd. secured a significant data-center order valued at $131 million from a US-based hyperscaler. This contract win positions Black Box as a key participant in providing physical infrastructure for the global artificial intelligence boom, contributing to the growing demand for data centers and related services, amidst a broader market trend of increased investment in AI-related infrastruc

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **AI systems / GPU revenue** (`ai_gpu_revenue`, shared; ai_dc / compute_it): AI/HPC systems revenue; GPU capacity (E2E). row in B:  as printed (Q2 FY27, not_disclosed)
- **Order book** (`order_book`, shared; ai_dc / compute_it): order book incl. government AI mission orders. row in B: 1,044 USD mn (Q2 FY27, ok)
- **Gross / EBITDA margin** (`gross_ebitda_margin`, shared; ai_dc / compute_it): hardware pass-through lowers margins; track the trend. row in B: 29.6% % (Q2 FY27, ok)
- **Receivables and concentration** (`receivable_days_concentration`, shared; ai_dc / compute_it): debtor days; top-customer share. row in B: 908 Rs cr (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

