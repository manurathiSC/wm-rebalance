# ADANIENSOL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Adani Energy Solutions Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ADANIENSOL/`.

- **infra** (SCTR_0005): universe; sub-sector **transmission** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ADANIENSOL.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ADANIENSOL
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / 1H FY27", doc_date: 2026-10-23}
  - {path: "cycles/2026Q4/stocks/ADANIENSOL/concall/Q2FY27/OverallSummary_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/ADANIENSOL/concall/Q2FY27/Pos_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/ADANIENSOL/concall/Q2FY27/Neg_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/ADANIENSOL/concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
business_type: regulated_return
template_fit: partly_fits
template_fit_reason: "Transmission (ROA and TBCB) and Mumbai distribution fit regulated_return. Energy Solutions Platform (PPA and power supply, take-or-pay) and smart metering (DBFOOT contracts) do not fit; they are 28.6% and 3.0% of 1H FY27 operating revenue (d)."
template_fit_source: "deck p.8, p.13, p.40, p.42; concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"
segments:
  - {name: "Transmission (AESL)", what_it_does: "TBCB and regulated (ROA) transmission lines and substations; 20,023 ckm operational and 9,779 ckm under construction, total 29,802 ckm; 17% share of TBCB bids in 1HFY27", share: "21.7% of 1H FY27 operating revenue (d) 3,117 / 14,351; SCA revenue of 3,817 is additional", base: "1H FY27 consolidated", source: "deck p.13; deck p.8; deck p.40; deck p.41"}
  - {name: "Distribution (AEML, Mumbai, with MPSEZ Utility Ltd Mundra distribution)", what_it_does: "Mumbai distribution licence, RAB Rs 10,456 cr at Q2 FY27 (+11% YoY); 3.29 Mn consumers; AEML about 40% of reported EBITDA", share: "46.7% of 1H FY27 operating revenue (d) 6,702 / 14,351", base: "1H FY27 consolidated", source: "deck p.13; deck p.9; deck p.25; deck p.31 note 3"}
  - {name: "Smart metering (DBFOOT, discom contracts)", what_it_does: "Smart meter supply and installation for 10 discoms and AEML through 100% owned SPVs; 24.6 Mn meter order book, 14.8 Mn cumulative installed (about 60%); revenue potential Rs 29,519 cr", share: "3.0% of 1H FY27 operating revenue (d) 428 / 14,351 (Ind AS 115 basis); SCA revenue of 1,144 is additional", base: "1H FY27 consolidated", source: "deck p.13; deck p.8; deck p.9; deck p.42"}
  - {name: "Energy Solutions Platform", what_it_does: "Power supply on C&I and utility side, supply-side PPAs and consumer stack; about 4.6 GW of solar and wind tie-up and about 3.5 GWh of BESS (deck); MSEDCL PPA of about 2,500 MW and AEML PPA cleared by regulators (concall)", share: "28.6% of 1H FY27 operating revenue (d) 4,103 / 14,351; 30.7% of Q2 FY27 (d) 2,197 / 7,167", base: "1H FY27 and Q2 FY27 consolidated; 1HFY26 restated 410", source: "deck p.13; deck p.20; deck p.9; concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {name: "Intellismart (acquisition pending, smart metering)", what_it_does: "22.3 Mn additional smart meters; closing subject to regulatory approvals; CCI approval pending, close expected within about one month of sign-off (concall)", share: "not_in_document", base: "n/a", source: "deck p.8 note 1; concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
company_leads_with:
  - {fact: "Energy Solutions Platform revenue Rs 2,197 cr in Q2 FY27 vs Rs 201 cr in Q2 FY26 (restated), (d) +993%; 1H FY27 Rs 4,103 cr vs Rs 410 cr, (d) +900%; segment EBITDA Rs 802 cr in Q2", period: "Q2 FY27 / 1H FY27", base: "consolidated, restated prior year", source: "deck p.20; deck p.13; deck p.21"}
  - {fact: "1H FY27 PAT Rs 2,600 cr, +137% per deck (2,600 / 1,096 = 2.37x (d)); Q2 PAT Rs 1,364 cr, +145%; Q2 total EBITDA Rs 3,548 cr, +67%", period: "Q2 FY27 / 1H FY27", base: "consolidated", source: "deck p.9; deck p.11"}
  - {fact: "Intellismart: acquisition of 22.3 Mn additional smart meters, pending CCI approval; (d) 22.3 / 24.6 = +91% on the current 24.6 Mn meter order book", period: "pending", base: "smart metering", source: "deck p.8 note 1; deck p.42; concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {fact: "Transmission wins: Vizag Power Transmission and Satara Power Transmission, about 2,000 ckm and about Rs 1,474 cr annual tariff (deck gives Rs 856 cr and Rs 618 cr billing on p.41); transformation capacity 97,236 to 143,425 MVA (+48%, d)", period: "Q2 FY27 / 1H FY27", base: "transmission, incl. under construction", source: "deck p.9; deck p.41; deck p.23"}
  - {fact: "1H FY27 capex Rs 7,850 cr, 1.3x YoY (+30%), with transmission capex up 1.7x in the half; Q2 capex Rs 4,353 cr, 1.2x", period: "1H FY27", base: "consolidated", source: "deck p.9; deck p.16"}
  - {fact: "Energy Solutions tie-up target of 7,000 to 8,000 MW over 3 to 4 years, with the 2,500 MW MSEDCL PPA starting around the last quarter of the year. No % change computed: the concall gives different tied-up bases (3.25 GW of PPAs; 4 GW renewables plus 3.5 GW base capacity)", period: "next 3-4 years", base: "Energy Solutions Platform, supply and consumer sides", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json (Energy Solutions bullets); concall: Pos_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {fact: "Smart meter FY27 installation target reset to 8 to 9 Mn meters, with H2 acceleration expected; legacy rollout was below plan in 1H (no % change stated)", period: "FY27", base: "smart metering, consolidated", source: "concall: OverallSummary_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.txt; concall: Neg_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
memory_draft_check: []
kpis:
  - {id: op_revenue, name_in_document: "Operational Revenue", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.11, p.13, p.18, p.20", kind: own, latest: {value: 14351, period: "1H FY27", base: consolidated, source: "deck p.11"}, note: "1HFY26 restated 9,548 (deck p.11); Q2 FY26 originally 4,539 (deck p.18), restated 4,740 (deck p.20). Deck growth of 51% uses the restated base."}
  - {id: total_ebitda, name_in_document: "Total EBITDA", unit: "Rs cr", disclosed: yes, where: "deck p.11, p.14, p.21", kind: own, latest: {value: 6726, period: "1H FY27", base: consolidated, source: "deck p.14"}, note: "Operational EBITDA 5,878 (deck p.14); Q2 FY27 total EBITDA 3,548 (deck p.21)."}
  - {id: pat, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.11, p.18", kind: own, latest: {value: 2600, period: "1H FY27", base: consolidated, source: "deck p.11"}, note: "Q2 FY27 PAT 1,364 (deck p.18)."}
  - {id: capex, name_in_document: "Capex", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.16", kind: own, latest: {value: 7850, period: "1H FY27", base: consolidated, source: "deck p.9"}}
  - {id: net_debt, name_in_document: "Net Debt; Net Debt to EBITDA", unit: "Rs cr; x", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 41067, period: "1H FY27", base: consolidated, source: "deck p.9"}, note: "Net debt to EBITDA 3.63x (1HFY27) vs 4.4x (1HFY26), deck p.9. Ratio basis not shown in the pack."}
  - {id: transmission_ckm, name_in_document: "Transmission Network Length (ckm)", unit: "ckm", disclosed: yes, where: "deck p.23, p.27, p.8", kind: own, latest: {value: 29802, period: "Sep 2026", base: "operational 20,023 + under construction 9,779", source: "deck p.23"}, note: "Deck footnote gives 29,739 total; 29,739 = 20,023 + 9,716, i.e. excludes the 63 ckm augmentation row on p.41 (d). Not treated as a flag."}
  - {id: uc_order_book, name_in_document: "UC Orderbook (transmission)", unit: "Rs cr", disclosed: yes, where: "deck p.8, p.9", kind: own, latest: {value: 87222, period: "not stated (deck p.9 headline, 2026 deck)", base: "transmission", source: "deck p.9"}, note: "Deck p.9 also shows 71,779 Cr labelled vs Q1FY25; stale comparison."}
  - {id: transmission_availability, name_in_document: "Average System Availability", unit: "%", disclosed: yes, where: "deck p.23, p.27", kind: own, latest: {value: 99.63, period: "1H FY27", base: "transmission, revenue-weighted line availability", source: "deck p.23"}}
  - {id: mumbai_distribution_loss, name_in_document: "Distribution Loss (%)", unit: "%", disclosed: yes, where: "deck p.8, p.25, p.29", kind: own, latest: {value: 4.29, period: "1H FY27", base: "AEML Mumbai, provisional", source: "deck p.25"}, note: "Q2 FY27 3.30% (deck p.29, provisional)."}
  - {id: smart_meters_installed, name_in_document: "Meters installed (cumulative)", unit: "Mn", disclosed: yes, where: "deck p.8, p.9, p.16", kind: own, latest: {value: 14.8, period: "Sep 2026", base: "cumulative", source: "deck p.9"}, note: "Order book 24.6 Mn, 60% installed (deck p.8). Period labels on p.9 and p.16 are inconsistent."}
  - {id: energy_solutions_ebitda, name_in_document: "Total EBITDA, Energy Solutions Platform", unit: "Rs cr", disclosed: yes, where: "deck p.14, p.21", kind: own, latest: {value: 802, period: "Q2 FY27", base: "segment, consolidated", source: "deck p.21"}, note: "1H FY27 1,393 (deck p.14)."}
guidance:
  - {item: "Transmission capex FY27", status: given, value: "about Rs 14,000 cr, of which Rs 8,000 to 9,000 cr in H2", perimeter: "transmission capex; perimeter not stated", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json; OverallSummary_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.txt"}
  - {item: "Capitalisation FY27", status: given, value: "about Rs 15,000 cr, kept intact", perimeter: "not stated", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {item: "Transmission capex FY28", status: given, value: "about Rs 18,000 to 19,000 cr", perimeter: "transmission; perimeter not stated", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {item: "Smart meter installations FY27", status: given, value: "8 to 9 Mn meters (80 to 90 lakh), remainder of 40 to 45 lakh in following period", perimeter: "smart metering, AESL and AEML", source: "concall: OverallSummary_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.txt; concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {item: "Energy Solutions contracted capacity", status: given, value: "7,000 to 8,000 MW over 3 to 4 years", perimeter: "Energy Solutions Platform, supply and consumer sides", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {item: "Asset base growth from locked-in capex", status: given, value: "more than Rs 1,00,000 cr capex locked in for 4 to 5 years against asset base of about Rs 83,000 cr (implies 1.3x to 1.4x)", perimeter: "AESL group; asset base not in deck", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json; OverallSummary_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.txt"}
  - {item: "Supply-side PPA spread", status: given, value: "about INR 0.80 to 1 per unit on a consistent basis", perimeter: "Energy Solutions supply-side PPAs", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {item: "Revenue and EBITDA guidance", status: not_in_this_document, value: null, perimeter: "not stated", source: "deck (whole, read in full) and all four concall files: no revenue or EBITDA guidance found"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3 (runbook R7), 2026-12-13"
  primary: [pb_vs_regulated_roe]
  cross_check: [pe_on_5y_avg_eps, ev_ebitda_ttm]
  not_used: ["ev_ebitda_ttm as the main measure (transmission and Mumbai distribution earn an allowed return on a regulated base; debt finances that base; default)", "one group P/B read against the regulated RoE alone (Energy Solutions and smart metering are not regulated returns; they are valued in sotp_parts)"]
  reason: "Transmission (ROA and TBCB) and AEML Mumbai distribution earn an allowed return on a regulated base, so P/B against that return fits the core; Energy Solutions (PPA supply, merchant trading) and smart metering (DBFOOT contracts) are different business types and are valued as separate parts."
  follows: "differs from infra/transmission note section 4: dividend_yield is dropped from the cross-check (code value is not_found and the pack has no dividend data); Energy Solutions and smart metering are added as sotp_parts (note default assumes a single regulated type)"
  sotp_parts:
    - {part: "Energy Solutions Platform (power supply, PPAs, consumer stack)", method: "ev_ebitda on segment EBITDA, read with contracted vs merchant volume and the PPA spread per unit", input: "segment revenue and EBITDA in valuation_inputs (deck p.20, p.21); PPA spread guidance (concall: Plan file)"}
    - {part: "Smart metering (DBFOOT, 10 discom contracts, Intellismart pending)", method: "DCF of contracted meter cash flows against capex, cross-checked with order book revenue potential", input: "order book and revenue potential in valuation_inputs (deck p.42; deck p.8)"}
  needs_input: ["pb_vs_regulated_roe: allowed RoE and regulated equity base not in valuation_inputs; code computes P/B only (pb)", "Energy Solutions part: capex and PPA economics are not split out; EBITDA by contracted vs merchant volume not given (deck p.20, p.21; concall: Plan file)", "Smart metering part: segment EBITDA, capex per meter and contract cash flows not in valuation_inputs (only order book and revenue potential); Intellismart price and share count not in pack", "ev_ebitda_ttm: code value uses FY26 EBITDA (fallback) and 31-Mar-26 net debt; 1H FY27 figures in valuation_inputs (deck p.9, p.11) are later"]
valuation_inputs:
  - {fact: "Net debt Rs 41,067 cr at 1H FY27, net debt to EBITDA 3.63x (1HFY26 4.4x)", balance_sheet_date: "30-Sep-26 (1H FY27)", base: consolidated, source: "deck p.9"}
  - {fact: "1H FY27 consolidated: total income Rs 20,092 cr, operational EBITDA Rs 5,878 cr, total EBITDA Rs 6,726 cr, PAT Rs 2,600 cr, cash profit Rs 3,837 cr", period: "1H FY27", base: consolidated, source: "deck p.11"}
  - {fact: "Transmission 1H FY27 total revenue from operations Rs 6,934 cr = operating revenue 3,117 + SCA revenue 3,817 (d)", period: "1H FY27", base: "transmission segment", source: "deck p.13"}
  - {fact: "Transmission UC order book Rs 87,222 cr; locked-in tariff Rs 10,994 cr (footer of UC table)", period: "Sep 2026 (not stated)", base: transmission, source: "deck p.8; deck p.9; deck p.41"}
  - {fact: "Operational transmission assets 20,023 ckm and 49,150 MVA (ROA and TBCB, not split by segment in the deck)", period: "Sep 2026", base: transmission, source: "deck p.40"}
  - {fact: "UC transmission: 9,779 ckm and 94,275 MVA under construction, 15 projects", period: "Sep 2026", base: transmission, source: "deck p.41"}
  - {fact: "AEML Mumbai RAB Rs 10,456 cr at Q2 FY27 (+11% YoY); AEML about 40% of reported EBITDA of AESL", period: "Q2 FY27", base: "AEML", source: "deck p.9; deck p.31 note 3"}
  - {fact: "Smart metering order book 24.6 Mn meters, revenue potential Rs 29,519 cr across 10 DBFOOT contracts", period: "Sep 2026", base: smart metering, source: "deck p.42; deck p.8"}
  - {fact: "Intellismart: 22.3 Mn additional meters; price and share count not in pack", period: "pending", base: "acquisition", source: "deck p.8 note 1"}
  - {fact: "Energy Solutions Q2 FY27 revenue Rs 2,197 cr, EBITDA Rs 802 cr (capex and PPA economics not split out)", period: "Q2 FY27", base: "segment, consolidated", source: "deck p.20; deck p.21"}
  - {fact: "Share count and market price: not in pack (no market cap or per-share figures in the deck or concall summaries)", share_count: "not_in_document", source: "deck (whole); concall summaries (whole)"}
break_signals:
  - {signal: "Legacy smart meter rollout below plan in 1H; distributions limit installs to narrower meter categories; FY27 target reset to 8 to 9 Mn", source: "concall: Neg_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json; concall: OverallSummary_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.txt"}
  - {signal: "Take-or-pay power arrangement: company pays for allocated power even when curtailed or grid-down", source: "concall: Neg_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {signal: "Transmission commissioning delayed by right-of-way and clearance issues; capitalisation of about Rs 8,000 to 9,000 cr expected in the cited projects", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
  - {signal: "Net debt to EBITDA 3.63x in 1H FY27 vs 4.4x a year earlier (improving; watch the ratio)", source: "deck p.9"}
  - {signal: "Consumer complaints up in Mumbai: 2,38,029 in 1HFY26 to 2,53,756 in 1HFY27 (deck attributes to strong and extended summer load)", source: "deck p.25"}
  - {signal: "Energy Solutions is shifting from merchant to contracted supply; merchant trading exposure remains on the 3.5 GW supply side (about 13 to 14 bn units a year)", source: "concall: Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c56f.json"}
web_facts: []
flags:
  - {type: concall_internal, detail: "H2 FY27 transmission capex: INR 8,000-9,000 cr for H2 (concall Plan and Overall; used in guidance) vs about INR 6,000 cr of additional transmission capex in H2 (concall Plan, another bullet); base of 'additional' not stated."}
```

## B. KPI values for ADANIENSOL (`cycles/2026Q4/data/kpi/kpi_values.csv`, 40 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 10076 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 3101 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 31 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 447 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 1180 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 601 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 1767 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 1364 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 10.82 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 32.06 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 49176.4 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 8636.26 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 3708 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 73.3875 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| op_revenue |  | 1H FY27 | 14,351 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10-23 | extract | ok | Same figure on p.9 headline |
| total_ebitda |  | 1H FY27 | 6,726 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10-23 | extract | ok | Total EBITDA; operating EBITDA 5,878 not used |
| pat |  | 1H FY27 | 2,600 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10-23 | extract | ok |  |
| capex |  | 1H FY27 | 7,850 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.16 | 2026-10-23 | extract | ok | Also p.9 headline |
| net_debt |  | 1H FY27 | 41,067 |  |  |  | Rs cr; x | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | extract | ok | Net Debt to EBITDA printed as 3.63x (1HFY27) on same page, not in this value |
| transmission_ckm |  | Sep 2026 | 29,802 |  |  |  | ckm | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.27 | 2026-10-23 | extract | ok | Operational 20,023 + under construction 9,779 ckm (p.23 note 3) |
| uc_order_book |  | not stated | 87,222 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | extract | ok | Deck p.9 headline; 71,779 Cr (vs Q1FY25) also printed, not used |
| transmission_availability |  | 1H FY27 | 99.63% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.23 | 2026-10-23 | extract | ok | Revenue-weighted line availability, provisional (p.23 note 1) |
| mumbai_distribution_loss |  | 1H FY27 | 4.29% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-23 | extract | ok | AEML Mumbai, provisional and subject to change (p.25 note) |
| smart_meters_installed |  | Sep 2026 | 14.8 |  |  |  | Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | extract | ok | Cumulative; p.16 labels 14.8 Mn as Sep'27 and 7.4 Mn as Sep'26 (deck typo) |
| energy_solutions_ebitda |  | Q2 FY27 | 802 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-23 | extract | ok | Energy Solutions Platform total EBITDA; operating EBITDA 803 printed, not used |
| capex_capitalisation | yes | Q2 FY27 | 4,353 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | extract | ok | Q2 capex; capitalisation not printed in deck |
| project_wins_tbcb | yes | Q2 FY27 | two |  |  |  | projects | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | extract | ok | Vizag Power Transmission and Satara Power Transmission; ~2,000 ckm; ~INR 1,474 Cr annual tariff |
| availability | yes | Q2 FY27 | 99.75% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.27 | 2026-10-23 | extract | ok | Revenue-weighted, provisional; p.9 text rounds to 99.8% |
| dpu | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-10-23 | extract | not_disclosed | searched deck and concall |
| leverage | yes | 1HFY27 | 3.63x |  |  |  | x | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | extract | definition_changed | Printed for 1HFY27 not Q2 FY27 (Net Debt to EBITDA); net debt 41,067 Cr |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_transmission_capex_fy27 | about INR14,000 crore | FY27 | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok | Of which INR8,000 crore to INR9,000 crore in H2 FY27 (also in OverallSummary file) |
| guidance_capitalisation_fy27 | INR15,000 crore | current year | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok | Kept intact; cited transmission projects expected to capitalise INR8,000 crore to INR9,000 crore |
| guidance_transmission_capex_fy28 | INR18,000 crore to INR19,000 crore | FY28 | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok |  |
| guidance_smart_meter_installations_fy27 | 80 to 90 lakh meters | this year (FY27) | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok | OverallSummary file gives 8 to 9 million meters for the year |
| guidance_energy_solutions_contracted_capacity | 7,000 to 8,000 MW | next 3 to 4 years | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok | Aggregate tied-up capacity across supply and consumer sides |
| guidance_asset_base_growth_from_locked_in_capex | more than INR100,000 crore of capex locked in against asset base of about INR83,000 crore; 1.3x to 1.4x | next 4 to 5 years | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok | Also in OverallSummary file |
| guidance_supply_side_ppa_spread | about INR0.80 to INR1 on a consistent basis | long-term | concall/Q2FY27/Plan_ADANIENSOL_Q2FY27_6ae5631bbf0d3c9c42a2c5 | 2026-10-30 | ok | Spread below recent elevated margins |
| guidance_revenue_and_ebitda_guidance | not given |  |  | 2026-10-30 | not_disclosed | searched deck and all four concall files |

**Profile may be stale** (fetch agent, 2026-10-23): Intellismart acquisition: 22.3 Mn additional meters; closing subject to regulatory and other approvals (source screener/Q2FY27/ppt_Oct_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pb_vs_regulated_roe']; cross-check: ['pe_on_5y_avg_eps', 'ev_ebitda_ttm']; not used: ['ev_ebitda_ttm as the main measure (transmission and Mumbai distribution earn an allowed return on a regulated base; debt finances that base; default)', 'one group P/B read against the regulated RoE alone (Energy Solutions and smart metering are not regulated returns; they are valued in sotp_parts)']
- reason: Transmission (ROA and TBCB) and AEML Mumbai distribution earn an allowed return on a regulated base, so P/B against that return fits the core; Energy Solutions (PPA supply, merchant trading) and smart metering (DBFOOT contracts) are different business types and are valued as separate parts.; follows: differs from infra/transmission note section 4: dividend_yield is dropped from the cross-check (code value is not_found and the pack has no dividend data); Energy Solutions and smart metering are added as sotp_parts (note default assumes a single regulated type); needs input: ['pb_vs_regulated_roe: allowed RoE and regulated equity base not in valuation_inputs; code computes P/B only (pb)', 'Energy Solutions part: capex and PPA economics are not split out; EBITDA by contracted vs merchant volume not given (deck p.20, p.21; concall: Plan file)', 'Smart metering part: segment EBITDA, capex per meter and contract cash flows not in valuation_inputs (only order book and revenue potential); Intellismart price and share count not in pack', 'ev_ebitda_ttm: code value uses FY26 EBITDA (fallback) and 31-Mar-26 net debt; 1H FY27 figures in valuation_inputs (deck p.9, p.11) are later']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 162518.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 41467.2 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 8636.26 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 6082.6 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 203985.6 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 33.54 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 43.8291 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 92.07 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 14.4336 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.221 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 14.4336 (DB freeze 2026-12-04) |
| pb | 6.3914 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 162,518 cr; rank (trading universe) 58; GICS Electric Utilities; last results 2026-10-22.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 11,258 cr | 3,468 cr | 30.8 | 1,205 cr | 10.95 | 12.8 | 3.02 | 4,108 cr | -83 cr |
| 2023 | 13,293 cr | 3,965 cr | 29.8 | 1,256 cr | 12.05 | 11.6 | 2.92 | 3,777 cr | -925 cr |
| 2024 | 16,607 cr | 3,966 cr | 23.9 | 1,137 cr | 10.27 | 9.3 | 2.93 | 6,038 cr | 608 cr |
| 2025 | 23,767 cr | 3,701 cr | 15.6 | 1,060 cr | 19.79 | 6.1 | 1.83 | 8,701 cr | -677 cr |
| 2026 | 27,588 cr | 6,083 cr | 22.0 | 2,283 cr | 19.10 | 9.6 | 1.93 | 10,997 cr | -3,435 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 3,708 cr; 1y / 3y TTM NI CAGR 64.407 / 41.273; quality comment: valid data
- Net debt Rs 41,467 cr at 31-Mar-26 (total debt 49,176 - cash 7,709, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 8,636 cr at 30-Sep-26; gross debt FY21 27,095, FY22 29,902, FY23 34,270, FY24 37,070, FY25 40,275, FY26 49,176. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 6.39; P/E 43.8; fwd P/E 1y / 2y 35.8 / 28.8
- Estimates: FY1 revenue growth 52.681; FY1 / FY2 EPS growth 15.626 / 44.022
- Price: close 1,328.90; change 1m / 3m / 6m / 1y -1.5% / -3.8% / -11.0% / 33.6%; distance from 52-week high -25.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 73.39% (-1.32 pp), MF 9.38% (1.31 pp), FII 9.56% (-0.57 pp), pledged n/a%
- Street: 10 recommendations, buy ratio 0.9 (3m ago 0.7)
- Quant percentiles: quality 6.7548, STG 87.0607, LTG 73.6999, value 60.2639, RS 1y 79.0625, momentum 40.8012; bottom-quintile: quality [cutoff: 0.98185, got: 0.6308], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0291 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.1205 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 9.3839 | >= 2.5 |
| default probability (SDP) | 0.1192 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       quality_score [cutoff: 0.98185, got: 0.6308], .
Liquidity: avg Rs 343.8336 cr/day; % days 96.6102; one-mil % 0.0291; max 0.1205.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ADANIENSOL/quarterly.csv` <- https://www.screener.in/company/ADANIENSOL/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 625 vs workbook 561.78; Mar 2025: screener 714 vs workbook 647.15; Jun 2025: screener 539 vs workbook 512.48; Sep 2025: screener 557 vs workbook 533.97 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 6184.0 | 68.0 | 1715.0 | 28.0 | 176.0 | 594.0 | 773.0 | 5.62 |
| Dec 2024 | 5830.0 | 28.0 | 1661.0 | 28.0 | 170.0 | 559.0 | 625.0 | 4.68 |
| Mar 2025 | 6375.0 | 35.0 | 2040.0 | 32.0 | 222.0 | 974.0 | 714.0 | 5.39 |
| Jun 2025 | 6819.0 | 27.0 | 1811.0 | 27.0 | 206.0 | 658.0 | 539.0 | 4.27 |
| Sep 2025 | 6596.0 | 7.0 | 1955.0 | 30.0 | 171.0 | 746.0 | 557.0 | 4.44 |
| Dec 2025 | 6730.0 | 15.0 | 1995.0 | 30.0 | 215.0 | 801.0 | 574.0 | 4.6 |
| Mar 2026 | 7443.0 | 17.0 | 2145.0 | 29.0 | 227.0 | 910.0 | 723.0 | 5.69 |
| Jun 2026 | 9711.0 | 42.0 | 3008.0 | 31.0 | 170.0 | 1441.0 | 1237.0 | 9.57 |
| Sep 2026 | 10076.0 | 53.0 | 3101.0 | 31.0 | 447.0 | 1767.0 | 1364.0 | 10.82 |

## 3. Return since the last rebalance

- infra: 0.1% (2026-09-16 -> 2026-12-03); vs benchmark -6.6 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ADANIENSOL/Q2FY27/`)

Call: 2026-10-30; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87530.pdf

**Summary**

Management presented the quarter as a milestone in AESL’s shift toward a larger, more integrated infrastructure and utility platform, with an asset base of about INR83,000 crore and more than INR100,000 crore of capex already locked in for the next four to five years. Transmission remained the core growth engine, with two new project wins added and the order book staying near INR87,000 crore, while management said execution should accelerate in the second half as weather disruptions fade and mobilized contracts move into construction; full-year transmission capex is guided at around INR14,000 crore, including INR8,000 crore to INR9,000 crore in the second half. At the same time, they acknowledged delays from right-of-way and clearance bottlenecks, even as parts of Khavda-Bhuj phase 4, WRSR and other projects progress. In Energy Solutions, the business delivered revenue above INR2,000 crore and EBITDA above INR800 crore, but management said it is deliberately shifting from merchant exposure to a more stable contracted model, with the MSEDCL PPA and AEML approvals supporting a target of 7,000 to 8,000 MW tied up over three to four years. Smart meter rollout was reset to 8 to 9 million units for the year, with second-half acceleration expected.

**Positives**

- **Scaled Multi-Platform Infrastructure Growth**: AESL is evolving into a more mature integrated infrastructure and utility platform, with all four businesses described as being in growth mode. The company highlighted an asset base of about INR83,000 crore and more than INR100,000 crore of capex already locked in for the next four to five years, implying a potential 1.3x to 1.4x expansion of the asset base. Execution is already strong, with first-half capex reaching an all-time high of about INR7,850 crore, showing that the planned buildout is moving into delivery.
- **Transmission Backlog and Pipeline Strength**: Transmission remains supported by a large and visible project pipeline, with the order book near INR87,000 crore and two new wins added during the quarter, including projects linked to renewable integration, pumped storage and data center demand. Management also indicated the broader transmission opportunity set remains robust, with demand driven by state network upgrades, urban load growth, thermal additions and pumped storage, while the countrywide tender pipeline was described as roughly INR140,000 crore. The company’s ability to select attractive projects within this large pipeline supports a favorable medium-term growth outlook.
- **Strong Execution Ramp-Up in Transmission and Smart Metering**: Operational execution is expected to improve materially, with transmission capex guided at about INR14,000 crore for the year, including INR8,000 crore to INR9,000 crore in the second half, supported by awarded contracts and mobilized teams. Several transmission assets are nearing completion, including WRSR, Halvad, Khavda phase 4 and Lakadia, which should support commissioning progress. In smart metering, deployment is expected to accelerate now that key constraints in Maharashtra and Bihar have been addressed, and the full-year installation guide remains sizable at 8 to 9 million meters.
- **Distribution Operational Improvement**: The distribution business delivered solid operating progress, with Mumbai distribution losses falling further to 4.29% in the first half despite consumption rising by more than 10%. This reflects improving operational efficiency and customer service in a key franchise area, and it suggests the business is capable of handling rising demand while continuing to improve performance. The trend is favorable because it combines volume growth with better network discipline.
- **Energy Solutions Transition to Long-Term Contracted Growth**: The Energy Solutions platform is moving from incubation to scale, with quarterly revenue above INR2,000 crore and EBITDA above INR800 crore, showing that the business is already contributing meaningfully. The company has tied up 4 GW of renewables and 3.5 GW of base capacity, and it is building a larger contracted portfolio through long-term PPAs rather than relying on merchant exposure. Management expects aggregate tied-up capacity to grow to roughly 7,000 MW to 8,000 MW over the next three to four years, supporting a more stable and scalable earnings profile.
- **Broad-Based Financial Momentum**: The quarter showed strong overall financial performance, with total income rising more than 50%, EBITDA increasing close to 67%, and PAT growing 145% year over year. This indicates broad-based operating leverage across the platform and supports confidence that the company’s growth initiatives are translating into stronger profitability. The results also reinforce that the company is benefiting from both scale and improving execution across businesses.
- **Healthy Returns and Stability in Contracted C&I Exposure**: The company is deliberately shifting toward long-term PPAs and away from merchant volatility, while still preserving flexibility to capture upside where economics are attractive. Around 3.25 GW of PPAs are already tied up, and management said these contracts deliver healthy returns with expectations for a very good EBITDA margin as volumes rise. This contract-led model should support steadier cash flow, profitability and volume growth over time while reducing exposure to market swings.
- **Strong Balance Sheet Protection and Governance Positioning**: The company has reduced financial risk by keeping a significant portion of debt fixed-rate or hedged, which should limit volatility from foreign exchange and interest rates. It also highlighted a top global S&P Global Electric Utility ranking with a score of 90, far above the industry average, underscoring strong ESG and governance positioning. These strengths improve financial resilience and may support access to capital and stakeholder confidence over time.

**Negatives**

- **Smart meter rollout delays from external resistance and narrower utility requirements**: Legacy smart meter deployments came in below expectations in the first half because rollout was slowed by factors outside execution control, including customer resistance to smart meters and distribution companies limiting installations to narrower meter categories such as specific consumer meter types. The company is trying to address the issue through stronger education efforts and by completing state-specific pre-installation requirements, but the immediate negative impact has already been a slower pace of deployment and reduced geographic coverage versus plan.
- **Take-or-pay exposure to curtailment and grid downtime**: Under the take-or-pay power arrangement, the company must pay for allocated power even when it cannot be scheduled because of curtailment or grid-related downtime. This creates a direct downside risk to margins and cash efficiency because the company bears the cost regardless of whether the energy is actually monetized, making profitability more vulnerable to operational disruptions outside its control.

**Plans / guidance**

- Management said it has locked in more than INR100,000 crore of capex for delivery over the next 4 to 5 years against a current asset base of about INR83,000 crore, implying the asset base could grow to about 1.3x to 1.4x over that period.
- The company will continue prioritizing large, critical transmission projects that support renewable integration into the grid and rapid consumption growth in the economy.
- Management expects significant further scaling in the Energy Solutions platform on both the supply and consumer sides as the business moves from incubation into scale.
- Management sees strong opportunities across Transmission, Distribution, Smart Metering, and C&I, and says the company is well positioned to capture a robust pipeline across these segments.
- For Intellismart, CCI approval is still pending, but management expects the transaction to close immediately after regulator sign-off, likely within one month.
- Management is ramping up customer education campaigns and adapting to utility-specific rollout preferences, with the aim of improving smart meter deployment in the second half.
- Deployment speed in smart metering is expected to improve significantly in the second half as remaining meter-type requirements are cleared, including broader deployment in Maharashtra and completion of customer tagging in Bihar.
- Management expects transmission capex to accelerate materially in the second half, targeting about INR14,000 crore for the full year and INR8,000 crore to INR9,000 crore in H2, supported by awarded contracts, mobilized teams, and improving execution conditions after monsoon and summer disruptions.
- The company expects about INR14,000 crore of transmission capex for the full year, with INR8,000 to INR9,000 crore scheduled in the second half.
- The energy solutions platform is being repositioned toward long-term contracted capacity on both the supply and consumer sides to reduce merchant-market exposure, with the recently signed MSEDCL PPA due to start from the last quarter of the year.
- Management expects the Energy Solutions platform to keep scaling, with current MSEDCL PPA capacity at about 2,500 MW and an additional PPA with AEML already cleared by regulators, taking aggregate tied-up capacity to roughly 7,000 MW to 8,000 MW over the next 3 to 4 years.
- The company is prioritizing long-term contracted volumes over merchant exposure and expects aggregate tied-up capacity across both sides of the platform to reach 7,000 MW to 8,000 MW over 3 to 4 years.
- Commissioning in transmission has been delayed by right-of-way and clearance issues, but one element of Khavda-Bhuj phase 4 has been commissioned and multiple projects are expected to be commissioned across the current year and early next year, including WRSR, Khavda phase 4, Halvad, Navinal, and phase 1 of Mahan.
- WRSR is expected to be commissioned during the year, and Navinal may be completed either in the current year or spill into the first half of next year.
- The company expects the 7,000 to 8,000 MW Energy Solutions scale-up target to be mainly on the consumer stack side, with higher capacity requirements needed to support that demand.
- Sourcing is intended to mirror consumption needs and will span thermal, pumped storage, renewables, BESS, third-party clients, and market sourcing rather than relying on a single generation type.
- About 50% of the 2,500 MW Maharashtra PPA is currently covered through sourcing, and the company is still negotiating additional capacity across multiple source categories, not only batteries.
- Management kept its INR15,000 crore capitalization guidance intact for now, saying it still expects to complete planned transmission projects in the current year as seasonal conditions improve and ROW constraints ease.
- Management indicated smart meter deployment plans of about 80 to 90 lakh meters this year, with the remaining 40 to 45 lakh expected to shift to the following period.
- The company expects about INR6,000 crore of additional transmission capex in the second half of the year and INR18,000 crore to INR19,000 crore in FY28.

**Delivered this quarter (executed actions)**

- The company submitted the transcript of its Q2 FY27 earnings call to the stock exchanges and uploaded the PDF/web link for investor access, covering unaudited standalone and consolidated results for the quarter and half year ended 30 September 2026.
- Capex execution accelerated, with first-half investment reaching an all-time high of about INR7,850 crore across the business, while transmission added two projects, Vizag Pendurthi and Satara, and the order book remained around INR87,000 crore.
- The distribution business delivered strong operating performance, with Mumbai distribution losses falling to 4.29% in the first half despite consumption rising by more than 10%.
- Smart metering execution reached about 14.8 million meters delivered, with around 60% of the order book completed and the remaining work targeted for completion over the next 12 to 14 months.
- The C&I and Energy Solutions platform moved from incubation to scale, delivering revenue of over INR2,000 crores and EBITDA of over INR800 crores in the quarter, while building 4 GW of renewables and 3.5 GW of base capacity and executing a 2,500 MW RE-RTC contract with MSEDCL.
- Total income rose over 50%, EBITDA increased close to 67%, and PAT grew 145% for the quarter.
- The company said it is now ranked number one globally in S&P Global's Electric Utility category with a score of 90 out of 100.
- A significant portion of debt is fixed-rate or hedged, with all USD bonds and ECBs carrying fixed interest rates and roughly 75% to 80% of the debt portfolio on a fixed-coupon basis; ECB exposure is around 10% of total debt, reducing refinancing and interest-rate variability.
- Smart meter deployment was slower in the first half because of customer resistance, distribution-company preferences for specific meter types in Maharashtra, and required customer tagging in Bihar, but these constraints have now been addressed.
- Execution was fully lined up in transmission, with contracts awarded and teams and contractors mobilized, supporting a sharp increase in on-the-ground activity in the second half.
- The reported transmission work-in-hand was about INR870 billion and includes the recently won Vizag and Satara projects.
- One element of Khavda-Bhuj phase 4 was recently commissioned, while construction continues on Khavda-Lakadia and Khavda-Halvad; Halvad remains delayed due to right-of-way issues.
- The energy solutions segment handled 14,583 million units in Q2 and 28,540 million units in H1, with 3,500 million units from long-term tied-up market sales, 9,500 million units from power trading, and 1,500 million units from power management services.
- The company recognized about INR1,500 crore of past MAT assets for MEGPTCL and ATIL after opting for the new tax regime, with a corresponding recoverable liability booked so there was no impact on profit and loss.
- The business is being diversified across a mix of large and smaller customers, including 2,500 MW from the MSEDCL PPA, 750 MW from AEML, multiple data center customers under advanced discussion, around 400 MW of C&I clients, and other internal consumers.
- Within the Maharashtra PPA, about 50% of the 2,500 MW requirement is already covered on the sourcing side.
- H1 trading revenue was dominated by long-term sales at about INR3,688 crore out of total sales of roughly INR3,800 crore, while C&I customer, power trading and power management contributed margin revenue of about INR52 crore, INR57 crore and INR32 crore, respectively.
- Average trading realization was about INR5.75 per unit, while exchange sales on behalf of others earned only INR0.02 to INR0.03 per unit.
- Khavda phase 4 is partly complete, Lakadia is progressing quickly, Halvad has only 50 locations left, and WRSR is in the final stage of commissioning with substations completed and only limited line work and stringing remaining.
- A long-term PPA with MSEDCL has been signed and will start operating from the last quarter of the year.
- ... more in `stocks/ADANIENSOL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as a transition into a full‑scale utility, highlighting Energy Solutions’ scale with roughly INR 590 crore of EBIT and a growing smart‑meter footprint of 13.4 million installed units as central pillars. They conveyed a disciplined, execution‑focused tone, prioritizing capital discipline, a lower cost of capital and steady credit improvement while integrating transmission, distribution, smart‑metering and downstream solutions. Management emphasized the strategic pull from long‑dated, back‑to‑back contracts and storage-backed products but acknowledged tension between very high trading/service volumes with thin per‑unit margins and a material portion of position‑taking volumes that remain market‑exposed, plus seasonal earnings sensitivity that benefitted recent results from a delayed monsoon. They described substantial near‑term capital deployment to secure STU work and an enlarged meter order book, and positioned upcoming HVDC projects and ongoing state transmission activity as drivers of revenue visibility. Near term, they expect consistent quarter‑on‑quarter performance while pursuing sustained market share in transmission and steady improvement in financial metrics.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 5.9** (previous 6.8 at 2026-09-07); NA: bos, brs; caps: NNS capped at 3: SEBI enforcement action/settlement reported in news (formal regulatory proceeding resolved with monetary payment/fines); Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; Composite ceiling: worst dimension NNS=3 capped QS at 5.9 (uncapped would be 6.8); sector label: Utilities — power transmission/distribution, smart metering and C&I energy solutions

**MGS (management narrative): 8** (previous 8)
- Capex visibility: >INR100,000 crore capex locked for the next 4–5 years versus an ~INR83,000 crore asset base, implying 1.3x–1.4x asset expansion
- Transmission growth engine: order book ~INR87,000 crore with two new interstate wins (Vizag Pendurthi, Satara) added in the quarter
- Execution delivery: H1 capex at an all‑time high ~INR7,850 crore; FY transmission capex guided at ~INR14,000 crore with INR8,000–9,000 crore in H2 as mobilized contracts move into construction
- Near‑term commissioning catalysts: WRSR in final stages; elements of Khavda‑Bhuj Phase 4 commissioned; Halvad/Lakadia progressing
- Energy Solutions scaling with contracted volumes: ~3.25 GW of PPAs tied (2.5 GW MSEDCL, 750 MW AEML) with phased starts (1,000 MW by end‑Feb, 1,000 MW by end‑Apr, 500 MW by end‑Jul next year); Q2 revenue >INR2,000 crore and EBITDA >INR800 crore

**RSS (risks from the call): 7** (previous 6)
- Take‑or‑pay exposure: must pay for allocated power even during curtailment or grid downtime, directly pressuring margins and cash efficiency
- Transmission execution risk: right‑of‑way/clearance bottlenecks causing delays (e.g., Halvad), though management expects H2 acceleration and cites partial commissioning (Khavda‑Bhuj Phase 4) and WRSR nearing completion
- Smart metering rollout below plan in H1 due to customer resistance and DISCOM‑specific meter category limits; 40–45 lakh meters shifted to the following period despite education/rollout adjustments
- Financial risk partially mitigated: ~75%–80% of debt on fixed coupons; all USD bonds/ECBs fixed rate; ~10% ECB exposure, reducing FX/interest‑rate volatility
- No legal/regulatory enforcement or governance issues acknowledged; management highlighted strong S&P Global Electric Utility ESG/governance score (90/100)

**BOS (brokers' opinion): NA** (previous 6)
- no broker score for ADANIENSOL in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 7)
- no broker score for ADANIENSOL in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 9** (previous 8)
- Standout positive: 25-year LoA from WBSEDCL to supply 1,750 MW RE-RTC power with a 750 MW greenshoe (total up to 2,500 MW), with supply slated from Jul 1, 2028 (greenshoe from Apr 1, 2029) via PTSL — a large, long-duration, company-specific contract won through competitive bidding (articles dated 2026-11-21 to 2026-11-23)
- Execution credibility: PTSL has already tied up 4.6 GW of solar/wind and 3.5 GWh of battery storage to backstop RTC delivery, indicating bankable, firm supply arrangements (2026-11-23)
- Reinforcing positive (secondary to the anchor): Bihar transmission project win for Pirpainti evacuation with ~INR 5 bn annual tariff at commissioning; adds 881 ckm lines and 3.16 GVA capacity, targeted by Q4 2028 via Vikramshila Power Transmission (2026-11-19)
- Financing de-risking (supportive): US$750m 5-year syndicated loan closed for the 950 km, 6 GW Bhadla–Fatehpur HVDC corridor (MUFG/SMBC plus seven lenders), strengthening project execution and funding visibility (2026-09-02/09-04)

**NNS (news negatives): 3** (previous 6)
- SEBI settlement: regulator allowed settlement of alleged minimum public shareholding violations involving Adani Energy Solutions among Adani Group companies; Rs 14.82m paid for settlement and two individuals fined Rs 2m each — a formal enforcement outcome (2026-09-28)
- Earnings-related negative market reaction: shares fell ~5.5% post-results as EBITDA margins narrowed ~393–400 bps to ~31%, with transmission margins lower — a real, company-specific operational pressure highlighted by press (2026-10-23)
- Regulatory scrutiny (minor, not anchoring score): UPERC sought independent verification and queried financial capacity in a Noida data-centre distribution licence application; outcome pending (2026-11-08)

## 6. Broker reports (S3 `aiBrokerReport_output/ADANIENSOL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Hold TP 1752

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-02 [Partnership for Supply of Conductors; +0.75/-0.05]: Diamond Power Infrastructure Ltd entered into a Memorandum of Understanding (MoU) with Adani Energy Solutions for the supply of conductors valued at approximately Rs23.14 billion excluding GST (Rs27.31 billion including GST). This agreement supports Adani Energy Solutions' infrastructure expansion and operational capabilities in power transmission.
- 2026-12-02 [Financing of Acquisition and Infrastructure Projects; +0.8/-0.1]: Adani Energy Solutions raised a Rs25 billion (US$269 million) US dollar-denominated senior secured term loan to finance the IntelliSmart acquisition. MUFG acted as mandated lead arranger, bookrunner, and underwriter, fully underwriting the facility with an interest margin of 180 basis points over compounded SOFR and a weighted average life of four years. Additionally, in September, the company sec
- 2026-12-02 [Strategic Acquisition of IntelliSmart Infrastructure; +0.85/-0.05]: Adani Energy Solutions Ltd completed a Rs30.5 billion acquisition of IntelliSmart Infrastructure, a smart metering firm jointly established by NIIF and Energy Efficiency Services. The acquisition includes purchasing 100% equity and redeeming optionally convertible debentures held by NIIF. IntelliSmart had an order book of about 22 million smart meters, with 6.5 million installed as of January 2026
- 2026-11-26 [Adani Energy Solutions' Transmission Project Orders; +0.9/-0.0]: Adani Energy Solutions Ltd. has placed orders totaling approximately 11.96 billion rupees (including a recent $52.91 million order) with Diamond Power Infrastructure for supplying about 6,660 km of power transmission conductors. These conductors are designated for the Uttar Pradesh and Madhya Pradesh sections of the Bhadla-Fatehpur transmission project, which aims to transmit renewable energy from
- 2026-11-25 [Acquisition of Vikramshila Power Transmission; +0.9/-0.05]: Adani Energy Solutions Ltd (AESL) has completed the 100% acquisition of Vikramshila Power Transmission Limited (VPTL) from REC Power Development and Consultancy Ltd. This strategic acquisition aligns with AESL's organic and inorganic growth objectives. The deal is expected to facilitate power evacuation from the 2,400 MW Pirpainti STPP, integrate it into Bihar's transmission network, thereby stren
- 2026-11-23 [Adani Energy Solutions Secures Large RTC Power Deal; +0.9/-0.05]: Adani Energy Solutions, via its Powerpulse Trading Solutions unit, has secured a 25-year contract to supply 1.75GW of renewable round-the-clock (RTC) power to West Bengal State Electricity Distribution. The deal includes a 750MW greenshoe option, which could increase the total contracted capacity to 2.5GW. Power supply for the initial capacity is set to begin on July 1, 2028, with the greenshoe op
- 2026-11-22 [Acquisition of Vikramshila Power Transmission; +0.6/-0.1]: Adani Energy Solutions Ltd has executed a Share Purchase Agreement (SPA) to acquire 100% of Vikramshila Power Transmission. This agreement was finalized on November 21, 2026.
- 2026-11-21 [Large-Scale Renewable Power Supply Contract Win; +0.95/-0.0]: Adani Energy Solutions Ltd. (AESL), via its wholly-owned subsidiary Powerpulse Trading Solutions Ltd. (PTSL), has secured a Letter of Award (LoA) from West Bengal State Electricity Distribution Co. Ltd. (WBSEDCL). This LoA is for the supply of 1,750 MW of Renewable Energy Round-the-Clock (RE-RTC) power for a period of 25 years, with a greenshoe option for an additional 750 MW, potentially increasi
- 2026-11-19 [Adani Energy Solutions Wins Bihar Transmission Project; +0.9/-0.0]: Adani Energy Solutions Ltd has secured a significant transmission project in Bihar for the 2,400 MW Pirpainti thermal power plant. Won through a tariff-based competitive bidding mechanism, the project is projected to generate an annual tariff of approximately 5 billion rupees (US$53.6 million) upon commissioning. The project, to be delivered by Q4 2028 via Vikramshila Power Transmission, will add 
- 2026-11-13 [Moody's Ratings Review for AESL RG1; +0.0/-0.0]: Moody's Ratings has announced the completion of its periodic review of the ratings for Adani Energy Solutions Limited Restricted Group 1 (AESL RG1). The news solely reports the completion of this review without disclosing any specific rating changes or outcomes.
- 2026-11-12 [Moody's Rating Review for Adani Electricity Mumbai; +0.0/-0.0]: Moody's Ratings has announced the completion of its periodic review of the ratings for Adani Electricity Mumbai Limited (AEML). AEML is a key subsidiary of Adani Energy Solutions Ltd. The provided news snippet indicates only the completion of the review, without detailing the specific outcome (e.g., affirmation, upgrade, or downgrade) of the ratings.
- 2026-11-08 [Noida Data Centre Power Project Funding & Regulatory Scrutiny; +0.3/-0.2]: Adani Energy Solutions Step-Eleven has applied for a license to supply and distribute electricity to a proposed Rs. 211 crore data centre park in Noida. The Uttar Pradesh Electricity Regulatory Commission (UPERC) received queries from the Uttar Pradesh Rajya Vidyut Upbhokta Parishad chairman regarding the applicant's financial capacity for the project. Adani Energy Solutions responded by stating i
- 2026-11-02 [Significant Growth and Capital Expenditure Plans; +0.7/-0.1]: AESL is projected to achieve rapid EBITDA growth, expected to double by FY28 from FY26. This growth will be driven by the commissioning of new transmission lines, including the Mumbai high voltage direct current (HVDC) project, strong demand for round-the-clock power, accelerated smart meter installations, and steady expansion in its distribution business. To support these initiatives, Fitch antic
- 2026-11-02 [Eased Contagion Risk and Improved ESG Profile; +0.9/-0.0]: Fitch noted a substantial easing of contagion risk for Adani Energy Solutions Ltd. This improvement is attributed to recent developments, including the US Department of Justice dropping criminal charges against certain Adani Green Energy Limited (AGEL) board members and a related SEC settlement. These events, combined with the Adani Group's continued strong access to diversified funding sources, a
- 2026-11-02 [Credit Rating Affirmation and Stable Outlook; +0.8/-0.0]: Fitch Ratings affirmed Adani Energy Solutions Ltd's (AESL) Long-Term Foreign- and Local-Currency Issuer Default Ratings (IDRs) at 'BBB-' with a Stable Outlook, along with its senior secured notes. This affirmation is underpinned by AESL's well-established regulatory framework, robust operational record ensuring stable cash flows, and expectations of rapid EBITDA growth. The company benefits from a
- 2026-10-30 [Acquisition Approval for Intellismart Infrastructure; +0.8/-0.1]: The Competition Commission of India (CCI) has granted its approval for Adani Energy Solutions Ltd. to acquire a 100% stake in Intellismart Infrastructure. This regulatory clearance allows Adani Energy Solutions to proceed with the full acquisition of Intellismart Infrastructure, indicating progress in its strategic expansion or consolidation efforts.
- 2026-10-23 [Share Price Decline Due to Margin Pressure Post-Q3 Results; +0.2/-0.7]: Adani Energy Solutions Ltd (ADAI.NS) experienced a 5.55% decline in its share price following the announcement of its quarterly results. This market reaction occurred despite a reported surge in profit, as significant margin pressure ultimately overshadowed the positive profit growth, leading to the stock's slide.
- 2026-10-22 [Q2 Financial Performance and Business Growth; +0.85/-0.0]: Adani Energy Solutions reported a strong Q2 financial performance, with consolidated net profit more than doubling to 13.23 billion rupees (from 5.34 billion rupees a year ago), significantly aided by a deferred tax gain of 15.81 billion rupees and higher sales. Consolidated revenue from operations jumped nearly 53% to 100.76 billion rupees. Profit before tax also more than doubled to 17.67 billio
- 2026-10-08 [Adani Energy Solutions Acquires Satara Power Transmission SPV; +0.9/-0.0]: Adani Energy Solutions Ltd (AESL) has successfully acquired Satara Power Transmission, a Special Purpose Vehicle (SPV), from PFC Consulting (a unit of Power Finance). This acquisition, valued at Rs190.1m (US$2m), grants AESL ownership of a project company tasked with developing a Rs47bn (US$563m) 4.5GW renewable and storage transmission network in Maharashtra. The project involves creating a new 7
- 2026-10-07 [Acquisition of Satara Power; +0.8/-0.1]: Adani Energy Solutions Ltd has executed a Share Purchase Agreement to acquire 100% of the shares of Satara Power. This indicates a strategic move by Adani Energy Solutions to expand its portfolio or operational footprint through acquisition.
- 2026-10-05 [Share Price Rally & Performance Drivers; +0.9/-0.05]: Adani Energy Solutions Ltd. has experienced a significant share price rally, surging 43% in six months and 47% over the past year, outperforming most Adani Group stocks. This growth is attributed to strong FY26 quarterly earnings, including a 32% rise in net profit and record EBITDA. Key performance drivers include robust order growth (with an order book exceeding Rs. 29,519 Cr), steady transmissi
- 2026-10-01 [Strong Financials, Strategic Growth, and Regulatory Resolution; +0.8/-0.0]: AESL's positive market performance is underpinned by robust fundamentals, including strong FY26 results (as cited by analysts) with a 32% rise in net profit and record EBITDA, driven by steady transmission income and rapid smart meter rollouts. The company has achieved a milestone by installing one crore meters and holds an order book exceeding ₹29,519 crore, reflecting assured returns from transm
- 2026-10-01 [Government Policy Boosts Renewable Energy Infrastructure for AESL; +0.9/-0.0]: Adani Energy Solutions Ltd (AESL) shares experienced significant gains (5-5.5% in a session, extending a 3-day winning streak with heavy volumes) due to the Union Cabinet's approval of the ₹1.86 trillion PM-DHARA (PM-Developing Harmonised and Accelerated Renewable-energy Access) scheme. This initiative aims to strengthen intra-state transmission systems and deploy 50 GWh of Battery Energy Storage 
- 2026-09-28 [SEBI Settlement of Public Float Violations for Adani Group; +0.5/-0.1]: The Securities and Exchange Board of India (SEBI) has allowed Adani Group companies, including Adani Energy Solutions Ltd (formerly Adani Transmission), and 14 company directors (including Gautam Adani) to settle proceedings related to alleged violations of the 25% minimum public shareholding requirement. A total of 14.82 million rupees was paid for this settlement. Separately, SEBI disposed of a 
- 2026-09-25 [Incorporation of Wholly Owned Subsidiaries; +0.7/-0.1]: Adani Energy Solutions Ltd. incorporated eight new wholly-owned subsidiaries on September 24, 2026. This corporate action typically indicates strategic expansion, diversification, or restructuring of operations to enhance efficiency or pursue new business avenues.
- ... 2 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Capex and capitalisation** (`capex_capitalisation`, shared; infra / transmission): capex spent and assets capitalised vs the FY guide. row in B: 4,353 Rs cr (Q2 FY27, ok)
- **Project wins (TBCB)** (`project_wins_tbcb`, shared; infra / transmission): projects won in the quarter (cost, count); bid pipeline. row in B: two projects (Q2 FY27, ok)
- **System availability** (`availability`, shared; infra / transmission): availability % vs the incentive threshold. row in B: 99.75% % (Q2 FY27, ok)
- **DPU (InvIT)** (`dpu`, shared; infra / transmission): distribution per unit vs guidance. row in B:   (Q2 FY27, not_disclosed)
- **Leverage** (`leverage`, shared; infra / transmission): net debt / EBITDA (LTV for InvIT). row in B: 3.63x x (1HFY27, definition_changed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

