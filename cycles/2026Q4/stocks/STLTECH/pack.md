# STLTECH: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Sterlite Technologies Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/STLTECH/`.

- **ai_dc** (SCNM_0027): universe; sub-sector **connectivity** (from universe.csv)
- **ai_dc candidate status: override.** ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/STLTECH.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: STLTECH
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/STLTECH/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-23}
  - {path: "cycles/2026Q4/stocks/STLTECH/concall/Q2FY27/OverallSummary_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/STLTECH/concall/Q2FY27/Pos_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/STLTECH/concall/Q2FY27/Neg_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/STLTECH/concall/Q2FY27/Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json", kind: concall_summary, period: "Q2 FY27 (plans for FY27-FY29)", doc_date: 2026-10-27}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Optical fibre, cable and connectivity are equipment sold into a demand upcycle (order book 4.6x FY26). Fibre preforms and plain cable are closer to commodity converters, and the software-linked DC services (Digital segment) do not fit any label. Revenue split between these parts is not given in the pack."
template_fit_source: "deck p.36 (segment revenue), deck p.11 (Lakshya strategy)"
segments:
  - {name: "Optical networking business (fibre, cables, optical connectivity)", what_it_does: "design and manufacture of optical fibre, cables and optical interconnect products", share: "~97% of H1 FY27 revenue (d) 4,302 / 4,439, before -22 elimination", base: "H1 FY27 consolidated", source: "deck p.36"}
  - {name: "Data-centre business (within optical networking)", what_it_does: "cable, connectivity and termination for hyperscale and AI data centres; DC and cloud customer group", share: "33% of H1 FY27 revenue (d) approx 1,465 cr if applied to 4,439", base: "H1 FY27 revenue; base not stated in concall; deck p.27 chart shows a 33 label in the H1 FY27 bar over revenue Rs 4,439 cr (sum test 53 + 14 + 33 = 100, mapping uncertain)", source: "concall: OverallSummary_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.txt; deck p.27"}
  - {name: "Telecom, citizen networks and large enterprise (customer groups within optical)", what_it_does: "telecom operators, neutral fibre providers, citizen networks, large enterprises", share: "deck p.27 segment-distribution chart, sum test (mapping uncertain): H1 FY27 values 53 / 14 / 33 sum to 100, with DC & Cloud 33 (matches the concall's 33%) and 53 / 14 split between Telecom & Citizen Networks and Large Enterprise in an order the text layer does not settle; H1 FY26 values 75 / 25 sum to 100 (only two labels show, mapping unknown)", base: "H1 FY27 and H1 FY26 revenue from continued operations (Rs 4,439 cr and Rs 2,054 cr)", source: "deck p.27 (chart values, sum test)"}
  - {name: "Optical connectivity (within optical networking)", what_it_does: "connectivity products, MMC/MPO cabling, factory-terminated assemblies; sold as bundles with cable", share: "24% attach rate = connectivity revenue / OFC revenue, H1 FY27 (not a share of total revenue)", base: "OFC revenue", source: "deck p.20"}
  - {name: "Neuralis AI-DC portfolio (within optical; launched Sep 2026)", what_it_does: "pre-terminated trunk assemblies 48F to 6,912F, plenum-rated fibre trunk for AI data centres", share: "not_in_document", base: "n/a", source: "deck p.22"}
  - {name: "Hollow-core fibre (within optical)", what_it_does: "first commercial pilot phase; scale-up expected in about 1.5-2 years", share: "not_in_document", base: "n/a", source: "deck p.21, p.23; concall: Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json (bullet 22)"}
  - {name: "Multi-core fibre (within optical)", what_it_does: "field trials and India's first QKD experiment with C-DOT (100 km); IIT Madras testbed", share: "not_in_document", base: "n/a", source: "deck p.21, p.23"}
  - {name: "Digital and technology solutions (segment; STL Digital Ltd is the wholly owned entity)", what_it_does: "enabling digital transformation of telcos and enterprises", share: "~3.6% of H1 FY27 revenue (d) 159 / 4,439, before elimination", base: "H1 FY27 consolidated", source: "deck p.36; deck p.42 note 9"}
  - {name: "Green hydrogen and oxygen plant (adjacent)", what_it_does: "commissioned; has started supply", share: "not_in_document", base: "n/a", source: "deck p.32"}
  - {name: "Other legal-entity subsidiaries (deck p.50 list; STL Digital Ltd is on the Digital line above)", what_it_does: "names only, no business described: Sterlite Global Ventures (Mauritius) Ltd; Speedon Network Ltd; Elitecore Technologies SDN BHD (Malaysia); Sterlite (Shanghai) Trading Company Ltd; Sterlite Tech Holding Inc (USA); Metallurgica Bresciana S.p.A; Sterlite Tech Cables Solutions Ltd; Sterlite Technologies Pty Ltd; Sterlite Technologies DMCC; STL Tech Solutions Ltd (UK); step-down: Jiangsu Sterlite Fiber Technology Co Ltd; Elitecore Technologies (Mauritius) Ltd; Sterlite Technologies Inc (South Carolina); Optotec S.p.A; Optotec International S.A; STL Digital Inc (USA); STL Optical Connectivity NA LLC; STL Solutions Germany GmbH; STL Digital UK Ltd", share: "not_in_document", base: "n/a", source: "deck p.50"}
company_leads_with:
  - {fact: "Q2 PAT INR 517 cr vs INR 4 cr in Q2 FY26 (about 129x, (d) 517 / 4, rounded base) and includes a one-time US tariff refund gain of INR 161 cr (net); reported EBITDA INR 846 cr (33.5%) vs INR 141 cr, +500% (company figure, (d) 846 / 141 - 1). Operational EBITDA INR 685 cr (27.1%) excludes the gain", period: "Q2 FY27", base: consolidated, source: "deck p.3; deck p.4; deck p.26; deck p.42 note 11; deck p.29"}
  - {fact: "Open order book INR 35,274 cr at 30 Sep 2026, 4.6x the INR 7,687 cr at FY26 ((d) +359%). H1 FY27 order intake INR 32,026 cr, 4.2x the same FY26 figure", period: "H1 FY27 (30 Sep 2026)", base: consolidated, source: "deck p.28; deck p.19"}
  - {fact: "Hyperscaler awards: US$1.2 bn (~INR 11,500 cr) multi-year agreement for CY26-30; US$1.11 bn (~INR 10,500 cr) product award letter for FY27-29; US$288 mn (~INR 2,700 cr) high-density fibre cable deal for CY27-29; together about INR 24,700 cr, (d) 3.2x the FY26 order book of INR 7,687 cr", period: "H1 FY27 wins", base: "not stated", source: "deck p.3; deck p.19"}
  - {fact: "Q2 FY27 revenue INR 2,529 cr, +145% YoY (d 2,529 / 1,034) and +32% QoQ (d 2,529 / 1,910), the highest in company history", period: "Q2 FY27", base: consolidated, source: "deck p.26; deck p.35"}
  - {fact: "Data centre is 33% of H1 FY27 revenue; management wants it at 50% of revenue in the current fiscal year ((d) 50 / 33 - 1 = +52%)", period: "H1 FY27; FY27 aim", base: "not stated in concall", source: "concall: OverallSummary_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.txt; concall: Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json (bullet 12); deck p.27 (chart label, mapping uncertain)"}
  - {fact: "FY29 EBITDA margin target raised to >30% from >27% ((d) +3 pp, about +11%); FY29 revenue target of INR 20,000 cr unchanged", period: "FY29", base: "perimeter not stated", source: "deck p.30; deck p.11"}
  - {fact: "Capex of about INR 1,000 cr a year in FY27-29, to raise preform, fibre and cable capacity by 50% and build a greenfield pre-termination facility", period: "FY27-29", base: "perimeter not stated", source: "deck p.11; concall: Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json (bullet 3)"}
  - {fact: "Net cash INR 703 cr at 30 Sep 2026 (company calls it net debt-free); the figure includes restricted cash items of about INR 396 cr for a legal matter related to the US entity (footnote #), so net cash without them is about INR 307 cr (d) 703 - 396. Cross-check (d): cash 528 + other bank balances 110 + current investments 534 = 1,172, less borrowings 547 + 317 = 864, gives 308, excluding leases", period: "30 Sep 2026", base: consolidated, source: "deck p.29 (footnote #); deck p.37"}
memory_draft_check: []
kpis:
  - {id: order_book, name_in_document: "Open order book / backlog", unit: "INR cr", disclosed: yes, where: "deck p.28, p.19", kind: own, latest: {value: 35274, period: "30 Sep 2026", base: consolidated, source: "deck p.28"}}
  - {id: order_intake, name_in_document: "Order intake", unit: "INR cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 32026, period: "H1 FY27", base: consolidated, source: "deck p.19"}}
  - {id: revenue, name_in_document: "Revenue from operations", unit: "INR cr", disclosed: yes, where: "deck p.26, p.35", kind: own, latest: {value: 2529, period: "Q2 FY27", base: consolidated, source: "deck p.35"}}
  - {id: operational_ebitda_margin, name_in_document: "EBITDA margin excluding one-time tariff refund", unit: "%", disclosed: yes, where: "deck p.26", kind: own, latest: {value: 27.1, period: "Q2 FY27", base: consolidated, source: "deck p.26"}}
  - {id: dc_share_of_revenue, name_in_document: "Data-centre share of revenue", unit: "%", disclosed: yes, where: "concall only (Overall and Pos files)", kind: own, latest: {value: 33, period: "H1 FY27", base: "not stated", source: "concall: OverallSummary_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.txt"}}
  - {id: attach_rate, name_in_document: "Optical connectivity attach rate", unit: "%", disclosed: yes, where: "deck p.20", kind: own, latest: {value: 24, period: "H1 FY27", base: "OFC revenue", source: "deck p.20"}}
  - {id: ex_china_share, name_in_document: "Global (ex-China) OFC market share", unit: "%", disclosed: yes, where: "deck p.20", kind: own, latest: {value: 9, period: "H1 FY27", base: "STL sales volume / total market demand", source: "deck p.20"}}
  - {id: net_cash, name_in_document: "Net cash balance", unit: "INR cr", disclosed: yes, where: "deck p.29", kind: own, latest: {value: 703, period: "30 Sep 2026", base: "consolidated; includes restricted cash items of about Rs 396 cr for a US-entity legal matter (footnote #)", source: "deck p.29"}}
guidance:
  - {item: "Revenue in FY29 (Lakshya)", status: given, value: "INR 20,000 cr", perimeter: "perimeter not stated", source: "deck p.11; deck p.30"}
  - {item: "EBITDA margin in FY29", status: given, value: ">30% (raised from >27%)", perimeter: "perimeter not stated", source: "deck p.30; concall: Overall file"}
  - {item: "Capex", status: given, value: "about INR 1,000 cr a year, FY27-29", perimeter: "perimeter not stated", source: "deck p.11; concall: Plan bullet 3"}
  - {item: "Data-centre share of revenue", status: given, value: "50% in the current fiscal year (management aim)", perimeter: "not stated", source: "concall: Plan bullet 12"}
  - {item: "Optical connectivity attach rate", status: given, value: "25% and beyond in the current fiscal year", perimeter: "not stated", source: "concall: Plan bullet 2"}
  - {item: "EBITDA margin in coming quarters", status: given, value: "match or exceed Q2 FY27 (qualitative, no number)", perimeter: "not stated", source: "concall: Plan bullet 20"}
  - {item: "Net finance costs", status: given, value: "decline from Q3 FY27 (qualitative)", perimeter: "not stated", source: "concall: Plan bullet 18"}
  - {item: "Net working capital days", status: given, value: "stay at about 45-50 days; debtor and inventory improvement from next quarter", perimeter: "not stated", source: "concall: Plan bullet 23"}
  - {item: "Full-year FY27 revenue", status: not_in_this_document, value: null, perimeter: "n/a", source: "deck and concall summaries read; Plan bullet 15 says revenue updates will be reassessed on order book"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps, order_book_cover]
  not_used: ["pe_ltm alone (lumpy earnings; Q2 includes a one-time tariff refund gain)", "pb (book value is historic cost, not the earning base)"]
  reason: "Optical fibre, cable and connectivity maker selling into a hyperscaler and telecom upcycle, with a multi-year order book: earnings are read against the 5-year average EPS together with the order book, with EV/EBITDA as the cross-check."
  follows: "ai_dc/connectivity note section 4, equipment-makers track; no sotp_parts because the Digital segment is below 5% of revenue and the data-centre business sits inside the optical segment"
  needs_input:
    - "order_book_cover: order book and revenue are in the profile (deck p.19, p.28, p.35) but the metric is not computed by code"
    - "ev_ebitda_ttm: CSV EBITDA is the FY26 fallback (no four consecutive quarters) and differs from the deck's FY26 EBITDA (deck p.35); net debt is dated 31-Mar-26, before the QIP of 1-Jul-26 and before the Q2 FY27 step-up; Q2 EBITDA includes a one-time tariff refund gain (deck p.26)"
    - "net cash for any EV: headline net cash includes restricted cash for the US legal matter (deck p.29); decide whether to treat it as cash; Prysmian contingent liability has no amount (deck p.40 note 6)"
    - "pe_on_5y_avg_eps: the 5-year average EPS pre-dates the recent earnings step-up and Q2 PAT includes the one-time gain (PAT without it is not stated); manager to decide whether EV/EBITDA should be primary instead"
valuation_inputs:
  - {fact: "Equity shares outstanding after QIP and ESOP allotments: 514,057,433 (Rs 2 face value)", share_count: "post-QIP (QIP allotted 1 Jul 2026) and post-ESOP", source: "deck p.40 note 4"}
  - {fact: "QIP: 25,728,500 shares at Rs 583.01 each, Rs 1,500 cr; promoter holding 44.44% (31 Mar 2026) to 42.29%", share_count: "post-QIP", source: "deck p.40 note 3; deck p.57 (Annexure III, allotment 1 Jul 2026)"}
  - {fact: "Cash and cash equivalents Rs 528 cr; other bank balances Rs 110 cr; current investments Rs 534 cr", balance_sheet_date: "30 Sep 2026 (post-QIP)", base: consolidated, source: "deck p.37"}
  - {fact: "Company's headline net cash Rs 703 cr includes restricted cash items of about Rs 396 cr for a legal matter related to the US entity (footnote #); without them about Rs 307 cr (d) 703 - 396, which matches the three lines above less borrowings (d) 528 + 110 + 534 - 864 = 308, ex-leases. Where the restricted items sit on the balance sheet is not stated. The ratio definition on deck p.41 counts only unencumbered other bank balances", balance_sheet_date: "30 Sep 2026 (post-QIP)", base: consolidated, source: "deck p.29 (footnote #); deck p.37; deck p.41"}
  - {fact: "Borrowings: non-current Rs 547 cr and current Rs 317 cr; lease liabilities Rs 125 cr (d 99 + 26; also 125 on the consolidated security-cover page, p.65; p.63 is the standalone statement at Rs 40 cr)", balance_sheet_date: "30 Sep 2026 (post-QIP)", base: consolidated, source: "deck p.37; deck p.65"}
  - {fact: "Total equity Rs 4,543 cr (share capital 103 + other equity 4,440) (d)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.37"}
  - {fact: "Net worth Rs 4,174 cr per the ratio disclosure (differs from total equity)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.41"}
  - {fact: "H1 FY27 operating cash flow Rs 692 cr; purchase of PPE Rs 257 cr in the same half (d 692 - 257 = 435 before lease payments and tax paid in investing)", period: "H1 FY27", base: consolidated, source: "deck p.38; deck p.39"}
  - {fact: "FY26 (year to 31 Mar 2026): revenue Rs 4,745 cr, EBITDA Rs 628 cr, PAT Rs 56 cr", period: "FY26", base: consolidated, source: "deck p.35 (March 26 column)"}
  - {fact: "Q2 FY27 one-time US tariff refund gain Rs 161 cr (net), included in Q2 EBITDA and PBT", period: "Q2 FY27", base: consolidated, source: "deck p.26; deck p.42 note 11"}
  - {fact: "Contingent liability, Prysmian case against Sterlite Technologies Inc: jury award confirmed at US$101.25 mn incl. US$4.75 mn fees; US$41.53 mn bond deposited; appeal filed; financial effect 'cannot be ascertained'", balance_sheet_date: "30 Sep 2026", base: "consolidated (subsidiary; STL not a party per note)", source: "deck p.40 note 6; deck p.50 para 6 (auditor's emphasis)"}
break_signals:
  - {signal: "Trade receivables Rs 1,606 cr at 30 Sep 2026, up from Rs 1,066 cr at 31 Mar 2026; receivables absorbed Rs 568 cr of H1 operating cash", source: "deck p.37; deck p.38"}
  - {signal: "Speedon Networks: Rs 49 cr impairment and Rs 22 cr additional depreciation; subsidiary fully written off", source: "concall: Neg_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json"}
  - {signal: "Rs 22 cr impairment on PPE in Q2 depreciation and amortisation", source: "deck p.42 note 10"}
  - {signal: "Labour Codes one-off in FY26: gratuity Rs 12 cr and compensated absences Rs 3 cr (consolidated); company calls it non-recurring", source: "deck p.41 note 8(i)"}
  - {signal: "Data-centre execution: land, power and water constraints and community opposition can delay delivery", source: "concall: Neg_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json"}
  - {signal: "Finance costs up 15% YoY from loan prepayments and penalties; management expects a decline from Q3 FY27", source: "concall: Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json (bullet 18)"}
  - {signal: "Q2 PAT includes the Rs 161 cr one-off; EBITDA excluding it is Rs 685 cr (d 846 - 161). PAT excluding it is not stated in the documents", source: "deck p.26; deck p.42 note 11"}
web_facts: []
flags: []
```

## B. KPI values for STLTECH (`cycles/2026Q4/data/kpi/kpi_values.csv`, 35 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2529 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 812 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 32 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 34 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 63 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 109 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 674 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 517 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 10.06 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 13.8477 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 1942 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1334 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 756 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 42.2833 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_book | yes | 30 Sep 2026 | 35,274 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.28 | 2026-10-23 | extract | ok | open order book / backlog at H1FY27; also deck p.3 |
| order_intake |  | H1 FY27 | 32,026 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.19 | 2026-10-23 | extract | ok | order intake H1FY27; FY26 printed as 7,687 |
| revenue |  | Q2 FY27 | 2,529 |  |  |  | INR cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-23 | extract | ok | revenue from continued operations, abridged consolidated P&L |
| operational_ebitda_margin |  | Q2 FY27 | 27.1% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.26 | 2026-10-23 | extract | ok | operational EBITDA excludes ~Rs 161 cr US tariff refund; reported EBITDA % is 33.5% (p.29) |
| dc_share_of_revenue |  | H1 FY27 | 33% |  |  |  | % | not stated | concall/Q2FY27/OverallSummary_STLTECH_Q2FY27_6ae16e9961c4c8f | 2026-10-27 | extract | ok | data center business contributed 33% of H1 FY27 revenue; Pos file repeats |
| attach_rate |  | H1 FY27 | 24% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-23 | extract | ok | optical connectivity revenue / OFC revenue; H1FY26 printed as 20% |
| ex_china_share |  | H1 FY27 | 9% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-23 | extract | ok | STL sales volume / total market demand; H1FY26 printed as 7% |
| net_cash |  | 30 Sep 2026 | 703 |  |  |  | INR cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-23 | extract | ok | net cash balance, key updates on consolidated financials page |
| dc_enterprise_revenue | yes | Q2 FY27 |  |  |  |  | as printed |  |  |  | extract | not_disclosed | no Q2 FY27 data-centre revenue in Rs; concall gives 33% share of H1 FY27 revenue (see dc_share_of_revenue); deck segment split not readable |
| ebitda_margin | yes | Q2 FY27 | 33.5% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.29 | 2026-10-23 | extract | ok | reported EBITDA %; operational margin 27.1% on p.26 |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_in_fy29_lakshya | ₹20,000 Cr revenue in FY29 (Lakshya) | FY29 | screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10-23 | ok | also deck p.30 and Overall file |
| guidance_ebitda_margin_in_fy29 | >30% EBITDA margin | FY29 | screener/Q2FY27/ppt_Oct_2026.txt: p.30 | 2026-10-23 | ok | margin raised from >27%; Overall file says about 30% from 27% |
| guidance_capex | Capex of INR 1,000 Cr each year, FY27-29 | FY27-29 | screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10-23 | ok | Plan file: around INR1,000 crores annually through FY29 |
| guidance_data_centre_share_of_revenue | Data Center segment to scale to 50% of revenues in the current fiscal year | current fiscal year | concall/Q2FY27/Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1. | 2026-10-27 | ok | from 33% of H1 FY27 revenue |
| guidance_optical_connectivity_attach_rate | increase attach rates to 25% and beyond | current financial year | concall/Q2FY27/Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1. | 2026-10-27 | ok | Pos file repeats 25% and beyond |
| guidance_ebitda_margin_in_coming_quarters | Margins are expected to improve from current levels, with management aiming to match or exceed Q2 performance | coming quarters | concall/Q2FY27/Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1. | 2026-10-27 | ok | qualitative; no number |
| guidance_net_finance_costs | management expects net finance costs to decline from Q3 onward | from Q3 onward | concall/Q2FY27/Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1. | 2026-10-27 | ok | qualitative; no number |
| guidance_net_working_capital_days | Net working capital days are expected to stay around the current range of 45 to 50 days | not stated | concall/Q2FY27/Plan_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1. | 2026-10-27 | ok | Plan file |
| guidance_full_year_fy27_revenue | not given |  |  |  | not_disclosed | deck and concall summaries read; no FY27 revenue figure given |

**Profile may be stale** (fetch agent, 2026-10-27): Subsidiary Speedon Networks fully written off: INR49 crore impairment and INR22 crore additional depreciation (as printed) (source concall/Q2FY27/Neg_STLTECH_Q2FY27_6ae16e9961c4c8ff4ba395a1.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps', 'order_book_cover']; not used: ['pe_ltm alone (lumpy earnings; Q2 includes a one-time tariff refund gain)', 'pb (book value is historic cost, not the earning base)']
- reason: Optical fibre, cable and connectivity maker selling into a hyperscaler and telecom upcycle, with a multi-year order book: earnings are read against the 5-year average EPS together with the order book, with EV/EBITDA as the cross-check.; follows: ai_dc/connectivity note section 4, equipment-makers track; no sotp_parts because the Digital segment is below 5% of revenue and the data-centre business sits inside the optical segment; needs input: ['order_book_cover: order book and revenue are in the profile (deck p.19, p.28, p.35) but the metric is not computed by code', "ev_ebitda_ttm: CSV EBITDA is the FY26 fallback (no four consecutive quarters) and differs from the deck's FY26 EBITDA (deck p.35); net debt is dated 31-Mar-26, before the QIP of 1-Jul-26 and before the Q2 FY27 step-up; Q2 EBITDA includes a one-time tariff refund gain (deck p.26)", 'net cash for any EV: headline net cash includes restricted cash for the US legal matter (deck p.29); decide whether to treat it as cash; Prysmian contingent liability has no amount (deck p.40 note 6)', 'pe_on_5y_avg_eps: the 5-year average EPS pre-dates the recent earnings step-up and Q2 PAT includes the one-time gain (PAT without it is not stated); manager to decide whether EV/EBITDA should be primary instead']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 33063.7 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 1500.0 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1334.0 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 271.0 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 34563.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 127.54 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 43.7351 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 357.25 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 1.7998 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 7.694 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 1.7998 (DB freeze 2026-12-04) |
| pb | 14.5784 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 33,064 cr; rank (trading universe) 260; GICS Communications Equipment; last results 2026-10-23.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 5,437 cr | 373 cr | 6.9 | 162 cr | 4.26 | 8.2 | 1.78 | 584 cr | -103 cr |
| 2023 | 6,925 cr | 586 cr | 8.5 | 245 cr | 6.19 | 12.1 | 1.83 | 226 cr | -149 cr |
| 2024 | 4,083 cr | 161 cr | 3.9 | -65 cr | -1.36 | -3.2 | 1.67 | 791 cr | 511 cr |
| 2025 | 3,996 cr | 100 cr | 2.5 | -72 cr | -1.18 | -3.6 | 0.97 | 136 cr | -1 cr |
| 2026 | 4,745 cr | 271 cr | 5.7 | 56 cr | 1.09 | 2.6 | 0.86 | 520 cr | 327 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 756 cr; 1y / 3y TTM NI CAGR 75,500.000 / 47.832; quality comment: valid data
- Net debt Rs 1,500 cr at 31-Mar-26 (total debt 1,942 - cash 442, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,334 cr at 30-Sep-26; gross debt FY21 2,944, FY22 3,475, FY23 3,834, FY24 3,376, FY25 1,926, FY26 1,942. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 14.58; P/E 43.7; fwd P/E 1y / 2y 23.7 / 17.8
- Estimates: FY1 revenue growth 113.528; FY1 / FY2 EPS growth 96.069 / 160.649
- Price: close 643.00; change 1m / 3m / 6m / 1y -22.0% / -7.3% / 3.6% / 514.5%; distance from 52-week high -38.8%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 42.28% (-2.23 pp), MF 12.31% (2.83 pp), FII 17.77% (-0.45 pp), pledged n/a%
- Street: 4 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 9.9853, STG 100, LTG 2.9718, value 39.0029, RS 1y 100, momentum 75.0742; bottom-quintile: quality [cutoff: 0.98185, got: 0.7083], ltg [cutoff: 0.638753, got: 0.503582], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 0 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 98.3051 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0554 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.4518 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 12.3114 | >= 2.5 |
| default probability (SDP) | 0.0813 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:   in_asm,   . All checks failing (incl. soft):    roe [cutoff: 5.52644, got: 5.0258],    change_1m [cutoff: -0.03469, got: -0.2201], 52wk_dist [cutoff: -0.3603, got: -0.3883], in_asm, quality_score [cutoff: 0.98185, got: 0.7083], ltg_score [cutoff: 0.638753, got: 0.503582], .
Liquidity: avg Rs 180.3807 cr/day; % days 98.3051; one-mil % 0.0554; max 0.4518.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/STLTECH/quarterly.csv` <- https://www.screener.in/company/STLTECH/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 1 of 8** Mar 2025: screener -40 vs workbook 10

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1074.0 | -28.0 | 117.0 | 11.0 | 5.0 | -19.0 | -14.0 | -0.29 |
| Dec 2024 | 998.0 | -25.0 | 106.0 | 11.0 | -4.0 | -36.0 | -24.0 | -0.49 |
| Mar 2025 | 1052.0 | 25.0 | 125.0 | 12.0 | -24.0 | -43.0 | -40.0 | -0.82 |
| Jun 2025 | 1019.0 | 17.0 | 132.0 | 13.0 | 8.0 | 13.0 | 10.0 | 0.2 |
| Sep 2025 | 1034.0 | -4.0 | 129.0 | 12.0 | 12.0 | 6.0 | 4.0 | 0.08 |
| Dec 2025 | 1257.0 | 26.0 | 120.0 | 10.0 | -6.0 | -21.0 | -17.0 | -0.35 |
| Mar 2026 | 1441.0 | 37.0 | 195.0 | 14.0 | 54.0 | 109.0 | 59.0 | 1.21 |
| Jun 2026 | 1910.0 | 87.0 | 385.0 | 20.0 | 12.0 | 257.0 | 197.0 | 4.04 |
| Sep 2026 | 2529.0 | 145.0 | 812.0 | 32.0 | 34.0 | 674.0 | 517.0 | 10.06 |

## 3. Return since the last rebalance

- ai_dc: -19.1% (2026-09-17 -> 2026-12-03); vs benchmark -25.2 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/STLTECH/Q2FY27/`)

Call: 2026-10-27; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87123.pdf

**Summary**

Management framed the call around a strong step-up in execution and a more ambitious, higher-margin growth plan. The company said Q2 FY27 was its strongest quarter and half-year to date, with revenue, EBITDA and PAT all at record levels, while its open order book reached INR35,274 crores, giving much greater visibility into future execution. Against that backdrop, management kept the FY29 revenue target at INR20,000 crores but raised the FY29 EBITDA margin goal to about 30% from 27%, citing a record backlog, stronger-than-expected performance and increasing confidence in the model. A richer mix of data center business, which contributed 33% of H1 FY27 revenue, helped expand margins, alongside higher utilization and a shift toward integrated, higher-value connectivity solutions. Management also highlighted multiyear hyperscaler contracts and a backlog increasingly replacing spot orders, but noted that scaling newer technologies and adding capacity will require ongoing investment. Near term, the company reiterated that FY27 is the first year of Lakshya execution, expects the data center mix shift to continue supporting profitability, and plans about INR1,000 crores of annual capex through FY29.

**Positives**

- **Leadership in Digital Connectivity Infrastructure**: STL is positioned as a global leader in digital connectivity infrastructure with an end-to-end optical manufacturing footprint, roughly 9% global optical fiber cable market share outside China, more than 805 patents, and over 10 advanced manufacturing facilities. Its vertically integrated model from silicon and glass preforms through fiber, cables, and connectivity products supports quality, cost efficiency, and innovation, while its sustainability profile is strengthened by zero waste to landfill, zero liquid discharge, and expanded green power usage.
- **Strong Multi-Year Demand Tailwinds**: The company is benefiting from a favorable long-term demand backdrop across data centers, 5G, 6G, and fiber-to-the-x. Industry forecasts point to rapidly rising fiber demand, including material upgrades in data center optical fiber growth expectations, a global optical cable demand outlook of 851 million fiber kilometers by 2031, and expanding FTTx deployment through 2030. The combination of AI infrastructure buildout, broadband expansion, and next-generation mobile networks supports a durable growth runway.
- **AI and Data Center Opportunity Gaining Scale**: STL is increasingly positioned around the AI data center opportunity, where optical fiber intensity is rising as copper reaches performance limits in high-speed architectures. The company’s Neuralis portfolio, pre-terminated trunk assemblies, and next-generation fiber technologies are designed for AI whitespace connectivity, high-density interconnects, and faster deployment. Management highlighted that global data center capacity could more than double by 2030, with AI-specific workloads accounting for the majority of growth, creating a substantial multi-year opportunity for the business.
- **Order Book Growth and Long-Term Revenue Visibility**: Order momentum has strengthened sharply, with H1 FY27 bookings reaching INR32,000 crores and the open order book rising to a record INR35,274 crores, up 4.6 times from the start of the year. The backlog includes multiyear agreements with hyperscalers and telecom operators, including a five-year hyperscaler contract worth up to $1.2 billion, which improves revenue predictability, capacity planning, and visibility toward FY29 targets. The mix is shifting away from spot orders toward scheduled backlog, reinforcing a more stable revenue base.
- **Improving Market Position and Solution Attach Rates**: STL is gaining commercial traction in higher-value optical connectivity, with ex-China market share rising to 9% from 7% year over year and attach rates reaching an all-time high of 24%. Management expects attach rates to move to 25% and beyond as the company sells more bundled solutions such as cable plus connectivity and cable plus termination. This shift indicates strengthening competitiveness and a more valuable product mix.
- **Premium Product Innovation and Commercialization Progress**: The company is advancing its product portfolio through new launches and emerging technologies that broaden its premium offering. Neuralis has been strengthened with high-density pre-terminated fiber trunks and plenum-rated products, while hollow-core fiber has entered its first commercial pilot phase and multi-core fiber is already being trialed and deployed. These innovations support differentiation in high-performance AI and data center networks and should help drive future mix improvement.
- **Record Financial Performance and Operating Leverage**: STL delivered its strongest quarterly and half-year performance to date, with Q2 revenue of INR2,529 crores, operational EBITDA of INR685 crores, and PAT of INR517 crores, all at record levels. H1 revenue reached INR4,439 crores, while H1 PAT rose to INR714 crores from a much lower base a year earlier, reflecting strong operating leverage. Margin expansion was supported by higher utilization, a richer customer and product mix, and a greater share of high-value optical connectivity.
- **Data Center Mix Shift Supporting Higher Margins**: The business mix is shifting toward the higher-margin data center segment, which is improving profitability and supporting a higher margin outlook. Data center revenue contributed 33% of H1 FY27 sales and management expects it to scale to 50% this fiscal year, with potential to rise further over time. This mix shift was a key factor behind the upgrade in FY29 EBITDA margin ambition from 27% to about 30%.
- **Balanced Growth Roadmap with Higher Profitability Ambition**: Management has reaffirmed the Lakshya roadmap with FY29 revenue targeted at INR20,000 crores, while also raising the EBITDA margin target to about 30% from 27% earlier. The company is investing about INR1,000 crores annually through FY29 to expand preform, fiber, cable, and termination capacity, while also allocating 2% of revenue to R&D. This combination of growth, capacity expansion, and innovation should support scale and profitability over the medium term.
- **Financial Strength and Improved Credit Profile**: The company’s balance sheet remains strong, with net cash increasing to INR703 crores and no debt on the books. External validation of its financial profile also improved, as CRISIL upgraded the long-term credit rating to AA stable and reaffirmed the short-term rating at A1+, with both CRISIL and ICRA now at AA stable. This provides additional confidence in funding capacity expansion and executing the growth plan.
- **Sustainability and ESG Leadership**: STL continues to strengthen its sustainability credentials through concrete operational actions. The Chhatrapati Sambhajinagar plant moved to 100% green power, reducing the optical fiber carbon footprint by more than 80%, while green hydrogen and oxygen plants contributed further to emissions reduction. The company also maintained zero waste to landfill and zero liquid discharge standards and received external ESG recognition, reinforcing its positioning as a more sustainable industrial technology provider.

**Negatives**

- **Write-off and Asset Impairment at Subsidiary**: The company has already recognized a material loss tied to Speedon Networks, including an INR49 crore impairment and INR22 crore of additional depreciation, and it has fully written off the subsidiary. This indicates a completed deterioration in asset value rather than a temporary issue, with the adverse impact already reflected in earnings and balance sheet strength.
- **Execution and Infrastructure Constraints in Data Center Expansion**: The data center opportunity is being held back by significant near-term execution risks, including difficulties securing land, power and water as well as community opposition. Management acknowledged that these constraints can delay delivery timelines even as demand remains constructive, meaning operational bottlenecks could slow the pace of capacity additions and execution quality.
- **Margin Pressure from Financing Costs and Loan Prepayments**: Finance costs rose year over year despite lower borrowing because the company prepaid debt and incurred penalties, creating a near-term drag on profitability. Although management expects some easing from the next quarter onward, the current period has already absorbed the negative impact of these prepayment-related charges.

**Plans / guidance**

- Lakshya, the FY29 growth roadmap, remains focused on becoming a top-five global connectivity player and reaching INR 20,000 crores of revenue by FY29, with FY27 identified as the first year of execution across five priorities.
- Management is shifting the revenue mix toward higher-value integrated connectivity solutions, expanding rapidly in data centers, and aiming to increase attach rates to 25% and beyond in the current financial year.
- The company plans to allocate 2% of annual revenue to R&D for next-generation optical platforms, expand capacity by 50% across preform, fiber and cable, build a new greenfield facility for pre-term related solutions, and commit around INR1,000 crores of capex annually through FY29, or from 2027 to 2029.
- Global 5G adoption is expected to keep scaling rapidly, with subscriptions projected to reach 6.4 billion by 2031, including about 1 billion in India, while 6G subscriptions are forecast to exceed 180 million by the end of 2031.
- Global FTTx deployment is expected to accelerate from 157 million fiber kilometers in 2025 to about 166 million fiber kilometers by 2030, supported by government programs such as BEAD in the U.S. and BharatNet in India.
- AI-driven infrastructure is expected to be a major multi-year demand driver, with global data center capacity projected to rise from about 82 gigawatts to about 219 gigawatts by 2030 and more than 70% of demand expected to come from AI-specific infrastructure.
- STL says its Neuralis end-to-end AI data center portfolio is positioned to capture this multi-year structural growth opportunity, including rising fiber intensity from scale-out architectures where fiber per switch rack has increased from 500 fibers in the cloud era to 12,000 in current 72-GPU AI nodes and is expected to move toward 16,000 in future architectures.
- India’s live data center capacity is about 1.8 GW, including 258 MW of additions in the first half of FY27, and is projected to expand to nearly 10.5 GW by 2031, supported by substantial hyperscaler and domestic investment commitments.
- Adani has announced a $100 billion plan to build 5 gigawatts of green AI data centers by 2035, including a 240-megawatt Navi Mumbai campus with CoreWeave powered by NVIDIA’s Vera Rubin platform, and supportive state incentives such as stamp duty waivers, 10 to 20 year electricity-duty exemptions, power availability, and tax holidays extending to 2047 are expected to de-risk and accelerate buildout.
- CRU upgraded its global optical cable demand outlook to 851 million fiber kilometers by 2031, implying a 7.5% CAGR, with demand growth expected to be concentrated in North America and APAC ex-China, including India and Southeast Asia.
- Management expects fiber demand growth to be led by North America and APAC ex-China, with AI data centers, DCI builds, and broadband rollouts driving North America and India and Southeast Asia contributing incremental demand in APAC; CRU expects AI data centers to represent one-third of total volume share by 2030 outside China, and STL’s focus markets are projected to grow at a 15.7% CAGR in 2030.
- Management wants the Data Center segment, which contributed 33% of H1 FY27 revenue, to scale to 50% of revenues in the current fiscal year and ultimately toward roughly 50% and then 50% to 60% over time as the business mix becomes more premium.
- Revenue is expected to become more predictable as the company shifts away from same-quarter spot orders toward scheduled backlog from multiyear agreements with hyperscalers and telecom operators, with roughly INR3,021 crores of the INR35,274 crores open order book scheduled for execution in Q3 FY27 and the remainder extending into Q4 FY27 and beyond.
- The Lakshya revenue target remains INR 20,000 crores, while the FY29 EBITDA margin target has been raised to about 30% from 27% earlier, reflecting stronger order-book visibility, a richer mix toward higher-margin data center business, and improved attach rates.
- Management said it will reassess future revenue updates based on order book movement, execution, and capacity ramp, while continuing to evaluate customer and geographic diversification across telecom operators, neutral fiber providers, and data center customers.
- The company continues to pursue long-term, technology-led partnerships rather than transactional business, with a focus on deepening relationships across telecom operators, neutral fiber providers, and data center customers as new capacity comes onstream over the next 2 to 3 years.
- Future sales are expected to increasingly come from Neuralis portfolio products and high-end connectivity offerings, including CONCAT and MMC connectivity, as management shifts the product mix toward premium, cutting-edge solutions.
- Finance costs rose 15% year over year because of loan prepayments and related penalties, and management expects net finance costs to decline from Q3 onward as the benefit of debt reduction flows through.
- Management expects hyperscaler investment and AI data center build-out to continue well beyond 2030, supported by power-side contracts extending into 2031, 2032 and beyond, which it believes implies a 7 to 10 year runway for the cycle.
- Margins are expected to improve from current levels, with management aiming to match or exceed Q2 performance and stay aligned with the 30% FY29 target under Project Lakshya.

**Delivered this quarter (executed actions)**

- STL formally filed the Q2 FY27 earnings call transcript with the National Stock Exchange of India and BSE following its October 6, 2026 letter, and also made the transcript available on its website in the investor earnings transcript section; the results presentation was uploaded to the company website and stock exchanges ahead of the call.
- STL executed its end-to-end 'Glass to Gigabit' integrated model, converting silicon into ultra-pure glass preforms, fiber, high-density cables, and connectivity products for data centers and telecom networks, and said this full-stack structure supports quality, cost efficiency, and innovation across the value chain.
- Recent execution in the market included nearly 3 gigawatts of development plans announced by Meta and Reliance, and AirTrunk’s roughly $30 billion commitment across Maharashtra and Andhra Pradesh for 5 gigawatts of data center capacity.
- Order intake accelerated sharply in H1 FY27, with INR32,000 crores of orders booked, around four times the full-year FY26 level, including a new five-year hyperscaler agreement worth up to $1.2 billion for AI-ready optical solutions.
- STL signed a new five-year agreement with another global hyperscaler for AI-ready optical solutions with potential value of $1.2 billion, extending a prior $1.11 billion optical connectivity award and strengthening multiyear demand visibility, and it also signed multiyear supply agreements with major global telecom operators plus a significant optical cable supply contract with a leading telecom operator in India.
- Global ex-China OFC market share increased to 9% in H1 FY27 from 7% in H1 FY26, while optical connectivity attach rate reached an all-time high of 24% in H1 FY27 versus 20% in H1 FY26, both achieved on a larger OFC revenue base.
- STL strengthened its Neuralis portfolio with high-density pre-terminated fiber trunks and launched a plenum-rated product for inside data hall connectivity, while hollow-core fiber advanced into its first commercial pilot phase.
- The Chhatrapati Sambhajinagar plant was transitioned to 100% green power, reducing the fiber carbon footprint by more than 80%, and the company said commissioned green hydrogen and oxygen plants helped drive this reduction while maintaining zero waste to landfill and zero liquid discharge standards.
- STL was recognized on IAM’s Asia IP Elite 2026 list and said its innovation engine is supported by more than 805 patents and 49 new filings in the quarter, alongside multiple global awards.
- Pre-Terminated Trunk Assemblies were launched in September as factory-built, 100% factory-tested, ready-to-install data center solutions designed to enable faster deployment, fewer onsite issues, and earlier commissioning through plug-and-play installation.
- G.654.E fiber was fully commercialized and delivers 30% lower signal loss, while Multi-Core fiber is positioned to provide 4x to 7x higher data capacity within the same footprint and has already seen real-world deployment in India and the U.K. with C-DOT, IIT Madras and Colt.
- Q2 FY27 marked a second straight quarter of record performance, with revenue of INR2,529 crores, up 145% year on year and 32% sequentially, and H1 revenue of INR4,439 crores, up 116%.
- Operational EBITDA was INR685 crores in Q2 FY27 with a 27.1% margin, up 624 basis points sequentially, and H1 operational EBITDA was INR1,082 crores at a 24.4% margin; reported EBITDA was INR846 crores in Q2, including a one-time net gain of INR161 crores from a U.S. tariff refund.
- PAT reached a record INR517 crores in Q2 FY27 and INR714 crores in H1, versus INR14 crores in H1 FY26, reflecting strong revenue growth, margin expansion, and operating leverage.
- The open order book reached a record INR35,274 crores, up 4.6x from INR7,687 crores at the start of the financial year, with INR3,021 crores scheduled for execution in Q3 FY27 and the balance expected in Q4 FY27 and beyond.
- Revenue is increasingly being derived from multiyear scheduled backlog rather than spot orders, improving revenue predictability, capacity planning, and realization stability.
- Net cash improved to INR703 crores from INR483 crores in the prior quarter, and the company remains net debt-free.
- CRISIL upgraded STL’s long-term credit rating to AA stable from AA-, while the short-term rating was reaffirmed at A1+, leaving both CRISIL and ICRA at AA stable.
- The company reiterated its net-zero 2030 commitment and said its Chhatrapati Sambhajinagar factories transitioned to 100% green power during the quarter.
- Back-to-back record quarters, a nearly doubled order book, and an all-time-high attach rate were cited as evidence of strong execution and improving business momentum.
- ... more in `stocks/STLTECH/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a record quarter marked by sharp growth and an expanding pipeline, with revenue rising 87% year on year to INR 1,910 crores and EBITDA up 184% to INR 397 crores, while the open order book reached a record INR 18,618 crores. Order intake was especially strong at INR 13,100 crores, led by a $1.1 billion multiyear hyperscaler contract and additional large hyperscaler wins, reinforcing visibility into future revenue. The company emphasized its integrated optical connectivity model, spanning raw material processing through fiber, cable and connectivity products, and said this structure supports quality, cost efficiency and innovation. Management highlighted data centers as the fastest-growing source of demand and said AI-led workloads and hyperscaler investment are driving a larger role for integrated connectivity solutions. At the same time, it pointed to ongoing capacity expansion, raw material sourcing diversification and some polyethylene cost pressure that is partly passed through. Financially, the business turned net cash positive at INR 483 crores. Near term, management raised EBITDA margin guidance to 23% from 20% and said execution from the order book should support continued growth.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.8** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Telecom equipment — optical fiber & connectivity manufacturing

**MGS (management narrative): 9** (previous 9)
- Record open order book at INR 35,274 crores, up 4.6x from the start of the year, with INR 3,021 crores scheduled for Q3 FY27 execution
- H1 FY27 bookings of INR 32,000 crores, including a new five-year hyperscaler agreement worth up to $1.2 billion and additional multi‑year operator contracts
- Back‑to‑back record financials: Q2 revenue INR 2,529 crores, operational EBITDA INR 685 crores (27.1% margin), and PAT INR 517 crores
- FY29 EBITDA margin ambition raised to ~30% (from 27%) citing stronger-than-expected performance, richer mix, and record backlog
- Data center revenue mix at 33% in H1 FY27 with management guiding to ~50% for FY27; attach rate at all‑time high 24% and ex‑China OFC share up to 9%
- Shift from spot to scheduled multi‑year backlog improves revenue predictability and capacity planning

**RSS (risks from the call): 7** (previous 8)
- Subsidiary Speedon Networks fully written off with INR 49 crores impairment and INR 22 crores additional depreciation — a crystallized, bounded loss already recognized
- Execution constraints acknowledged for data center expansion (land, power, water, community opposition) that can delay delivery timelines
- Finance costs rose due to loan prepayment penalties; management guides net finance costs to decline from Q3 as debt reduction benefits flow through
- Balance sheet positioned conservatively with net cash of INR 703 crores and long‑term rating upgraded to AA Stable (CRISIL), reinforcing capacity to absorb shocks
- Improved input availability and diversification across key materials (germanium, helium) support execution and reduce supply risk; no legal/regulatory or governance issues disclosed on the call

**BOS (brokers' opinion): 8** (previous 8)
- Broker rates Buy with Sep-27 TP raised to INR1,310 (from INR1,100) vs CMP INR955, citing improved visibility and earnings upgrades
- Named, dated catalyst: USD1.2bn hyperscaler LTSA with supply through CY26–30, explicitly tied to FY29 ‘Lakshya’ INR200bn revenue goal
- Additional specific contract wins: USD210mn and USD288mn LTSAs, INR9.6bn (~USD100mn) domestic telecom supply, and >USD100mn Neuralis AI data-centre order
- Integrated manufacturing footprint and planned US plant expansion expected to lower logistics intensity and support margin expansion as higher‑margin optical‑network volumes scale
- Analysts increased FY27E EBITDA by 8% and highlight reciprocal risk‑sharing in LTSAs as supporting a structural re‑rating and multi‑year revenue visibility

**BRS (brokers' risks): 7** (previous 8)
- Core thesis explicitly hinges on contract conversion and capacity execution; broker warns under‑delivery on large contracts or US ramp would undercut earnings upgrades and TP rationale
- End‑market cyclicality risk flagged: downturn in hyperscaler/data‑centre or telecom capex could materially impact volumes and margins
- Operational/financial execution risks: working‑capital stretch and interest costs could weaken cash conversion and leverage; capex overruns or plant delays would pressure margins
- Input/logistics risks noted: high gas prices and higher logistics costs could affect profitability
- No governance, regulatory enforcement, or fraud issues flagged; single broker sentiment remains Buy, indicating risks are viewed as manageable rather than thesis‑breaking

**NPS (news positives): 9** (previous 9)
- Secured a long-term supply agreement with a hyperscale partner valued at nearly $1.2 billion for optical connectivity products (2026–2030) — a thesis-changing, company-specific win (duplicates in multiple articles treated as one event)
- Approved ~50% capacity addition with a Rs 30 billion investment, signaling committed scale-up to serve large orders and AI-led demand
- Reported record September-quarter results: revenue Rs 25.29 billion and net profit Rs 5.17 billion, with shares up ~2.1% on the print (one item notes a one-time tariff refund within profit)
- Launched AI-focused products (Neuralis suite; high-density pre-terminated trunk assemblies) and gained US OFNP plenum certification, bolstering data center positioning
- Brokerage news flow (Nirmal Bang ‘Buy’ TP Rs 1,340; Nomura ‘Buy’ TP Rs 1,350 with margin estimate hikes) reinforces the positive outlook in press coverage

**NNS (news negatives): 7** (previous 6)
- Shares hit a 5% lower circuit for two consecutive days, contributing to a 22–25% correction from 52-week highs (company-specific price action reported in multiple articles)
- October and November saw sharp sell-offs (-10% and -22%, respectively) post a multibagger rally, indicating profit-booking pressure
- No news items report enforcement actions, fraud/accounting issues, major defaults, or operational setbacks — negatives are limited to market price corrections rather than fundamentals

## 6. Broker reports (S3 `aiBrokerReport_output/STLTECH/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Nuvama Institutional Equities, 2026-10-02** (Q2FY27): Buy; TP 1310 (previous 1100); CMP 955  [`Main_STLTECH_Q2FY27_d44329d7cf2ac89c4242fdbe.json`]

Thesis: Sterlite’s investment case is driven by a large long-term hyperscaler agreement that meaningfully improves multi-year revenue visibility and supports the company’s FY29 “Lakshya” of INR200bn revenue. The agreement and multiple LTSA wins materially de-risk the top-line outlook and have prompted the analyst team to raise FY27E EBITDA estimates by 8% and to set a Sep-27 target price of INR1,310. The company’s integrated manufacturing footprint and planned capacity expansion, including a new US plant, should lower logistics intensity and enable margin expansion as higher-margin optical-network volumes scale. The recommendation is therefore a play on contract conversion and capacity execution; if large contract deliveries or the US ramp underperform, the earnings and valuation upgrades would need to be revised downward.

Catalysts: USD1.2bn long-term hyperscaler agreement (supply through CY26–30); Conversion of multiple LTSAs (e.g., USD210mn and USD288mn LTSAs); Multi-year supply agreement with domestic telecom (INR9.6bn equivalent to USD100mn); Order from Neuralis (more than USD100mn) for AI data-centre connectivity; Planned capacity expansion including a new manufacturing plant in the US; Further hyperscaler / data-centre order wins and LTSA renewals

Risks: Downturn in global economy, particularly data-centre capex; Alternate connectivity technology; Continuing raw material inflation with high gas prices; Higher logistics costs; Telecom capex dip

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Buy TP 770

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/STLTECH/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-09 [Launch of 'Take Strides' Campaign Positioning STL as AI Infrastructure Partner; +0.85/-0.05]: Sterlite Technologies Ltd (STL) launched the 'Take Strides' brand campaign to reinforce its commitment as a leading partner for AI-led digital infrastructure over the next decade. The campaign builds on STL's strategic purpose 'Lakshya' to achieve INR 20,000 Cr revenue by FY29. It emphasizes customer-centric innovation, co-creation, and close collaboration with hyperscalers, enterprises, and telec
- 2026-11-17 [Positive Brokerage Outlook and Ratings; +0.9/-0.0]: Domestic brokerage Nirmal Bang initiated coverage on Sterlite Technologies with a 'Buy' rating and a target price of Rs.1,340. Global brokerage Nomura maintained its 'Buy' rating with a target price of Rs.1,350 and raised its EBITDA margin estimates for FY27, FY28, and FY29.
- 2026-11-17 [Recent Stock Correction Amidst Strong Long-Term Gains; +0.2/-0.6]: Sterlite Technologies' shares experienced a 5% lower circuit and a significant sell-off in October (-10%) and November (-22%) following a substantial multibagger rally (521% YTD, 920% from peak). This indicates profit booking after a period of exceptional growth.
- 2026-11-17 [Robust Q2 Financial Performance; +0.8/-0.0]: Sterlite Technologies reported an upbeat Q2 performance with net profit increasing to Rs.517 crore (from Rs.4 crore YoY) and revenue surging 145% YoY to a record Rs.2,529 crore. EBITDA also saw a sharp rise to Rs.846 crore (from Rs.141 crore YoY). However, the reported profit included a one-time gain from a tariff refund.
- 2026-11-02 [Share Price Correction; +0.0/-0.6]: Sterlite Technologies Ltd (STL) shares experienced a 5% lower circuit for two consecutive days, leading to a 22-25% correction from their 52-week highs. This short-term negative movement occurs despite the stock having surged 664% year-to-date in calendar year 2026, indicating a significant run-up prior to the recent dip.
- 2026-11-02 [Future Growth & Market Leadership; +0.9/-0.0]: STL is identified as a global leader in advanced connectivity solutions, focusing on AI-ready infrastructure, FTTx, Rural, and Enterprise networks. The company projects future growth primarily in North America and APAC ex-China, fueled by AI-led data centers, data center interconnect (DCI) builds, and broadband expansion. Industry analysis (CRU) supports a sustained up-cycle in fiber demand, with 
- 2026-10-23 [Sterlite Technologies Ltd Q3 Financial Performance & Market Reaction; +0.9/-0.05]: Sterlite Technologies Ltd reported its September quarter consolidated financial results. The company's consolidated revenue from operations reached 25.29 billion rupees, and its consolidated net profit stood at 5.17 billion rupees. Following the announcement of the quarterly profit rise, the company's shares experienced a positive market reaction, increasing by 2.1%.
- 2026-10-08 [Exceptional Stock Performance & Analyst Confidence; +0.98/-0.0]: Sterlite Technologies Ltd. experienced an 880% stock surge in 2026, reaching Rs. 1,011, defying market gloom. This marks its biggest annual gain since listing, building on past multibagger returns. Nirmal Bang Institutional Equities initiated a 'buy' call on the stock with a target price of Rs. 1,340, expecting the rally to persist.
- 2026-10-08 [Strong Market Position & Long-Term Growth Outlook; +0.95/-0.0]: Sterlite Technologies is positioned as the largest optical fiber and optical fiber cable manufacturer in India, holding an 8% global share. The company anticipates continued recovery in optical demand and long-term growth driven by US and European hyperscalers, BharatNet rural fiber, and 5G/6G rollouts. It is also advancing next-generation hollow core and multicore technologies towards commercial 
- 2026-10-08 [Strategic Focus on AI & Advanced Connectivity Solutions; +0.95/-0.0]: The company's growth is significantly driven by rising AI-led demand for optical fiber cables. In FY26, Sterlite launched Neuralis, a purpose-built connectivity suite for AI data centers, and introduced India's first Hollow Core Fiber cable, offering 46% faster transmission and near-zero latency. This positions the company to capitalize on the AI, FTTH, and sovereign infrastructure waves.
- 2026-10-08 [Significant Order Wins & Global Expansion; +0.98/-0.0]: Sterlite Technologies secured a long-term supply agreement (LTSA) with a hyperscale partner, valued at nearly $1.2 billion, for optical connectivity products from 2026 to 2030. The company has also expanded its presence in North America and strengthened its position in the global optical fiber market.
- 2026-10-01 [$1.2 Billion Contract Win and Stock Performance; +0.9/-0.0]: Sterlite Technologies Ltd.'s unit secured a significant long-term contract valued at approximately $1.2 billion. This contract, spanning from 2026 to 2030, involves the supply of optical connectivity products to an international hyperscale partner. Following this announcement, the company's shares (STTE.NS) surged, hitting a record high of 955.35 rupees, reflecting a 5% rise, and were last up 3.6%
- 2026-09-24 [STL Launches High-Density Pre-Terminated Fiber Trunk Assemblies for Hyperscale Data Centers; +0.9/-0.0]: Sterlite Technologies Ltd (STL) has significantly strengthened its Neuralis Data Center portfolio by introducing new Pre-Terminated Fiber Trunk Assemblies, with fiber counts ranging from 48F to 6912F. These assemblies are purpose-built to meet the unprecedented surge in bandwidth demand from AI, cloud, and high-performance computing workloads in hyperscale and enterprise data centers. The products

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

VERY HIGH PE, Sterlite Technologies converted a shrinking fibre commodity business into a data centre
connectivity story in one quarter, and the whole question is whether the capital base can
carry it. Q1 FY27 revenue was Rs 1,910 cr, up 87% YoY, EBITDA Rs 397 cr, up 184%, and
full-year EBITDA margin guidance was raised to 23% from 20%. Order intake of Rs 13,100 cr
in the quarter alone exceeded all of FY26's Rs 7,687 cr, taking the open order book to a
record Rs 18,618 cr - Rs 2,228 cr executing in Q2 FY27, Rs 16,390 cr beyond - anchored by a
$1.1bn hyperscaler contract running to FY29 plus $100mn of further hyperscaler wins; data
centre mix went from 1% of FY26 revenue to 21%, with management targeting DC plus
enterprise at roughly half of FY27 revenue and a 25% connectivity attach rate by Q4. A
Rs 1,500 cr QIP on 2 July, 2.5x subscribed, took the balance sheet to net cash Rs 483 cr
and the rating to AA Stable; the board approved a further Rs 3,000 cr capex for about 50%
capacity expansion on 3 September, a $210mn order landed on 5 August, CONCAT FTTH launched
in the US on 17 July with field trials at a major operator claiming up to 71% labour and
cost reduction, and the EPO revoked Fujikura's EP 3796060 with no appeal on 10 July,
clearing a patent overhang. Against that, management held gross margin broadly flat on
war-linked raw material and polyethylene costs and is turning away orders on capacity
constraints, committing about Rs 500 cr a year for three years to debottleneck - which sits
awkwardly beside a margin guide raised 300bps - and China extended anti-dumping duties on
Indian single-mode fibre for five years on 13 August, naming STL at 7.4%. Coverage is one
house: Nuvama, Buy, target raised to Rs 770 from Rs 440 against CMP Rs 530 on 28 July, and
its single stated condition is execution and ramp of precisely those multi-year contracts,
so the thesis and its risk are the same sentence. The stock trades at 189.8x trailing
against a 37.2x median and 47.3x forward, down 15.7% over a year and 4.3% YTD but up 47.5%
in three months, so that 45% implied upside is a pre-run mark. Hold - the order book is
real and the mix shift is genuine, but you are paying a forward multiple for a 23% margin
that management's own input-cost commentary has not yet evidenced; move to buy on the Q2
print if margin lands near 23% with the scheduled Rs 2,228 cr delivered.

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC / enterprise revenue** (`dc_enterprise_revenue`, shared; ai_dc / connectivity): Nxtra MW and revenue (Bharti); data / enterprise segment (Tata Comm). row in B:  as printed (Q2 FY27, not_disclosed)
- **Order book (equipment makers)** (`order_book`, shared; ai_dc / connectivity): order book; DC/optical share. row in B: 35,274 INR cr (30 Sep 2026, ok)
- **Margin** (`ebitda_margin`, shared; ai_dc / connectivity): EBITDA margin trend. row in B: 33.5% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

