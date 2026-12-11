# POWERGRID: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Power Grid Corporation of India Limited**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POWERGRID/`.

- **infra** (SCTR_0005): held, start weight 11.55%; sub-sector **transmission** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/POWERGRID.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: POWERGRID
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
review: "sonnet spot check 2026-12-10, fixes applied"
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (quarter and half-year ended 30-Sep-2026)", doc_date: 2026-11-03}
  - {path: "cycles/2026Q4/stocks/POWERGRID/concall/Q2FY27/OverallSummary_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/POWERGRID/concall/Q2FY27/Pos_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/POWERGRID/concall/Q2FY27/Neg_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/POWERGRID/concall/Q2FY27/Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json", kind: concall_summary, period: "Q2 FY27 / FY27 guidance", doc_date: 2026-11-10}
business_type: regulated_return
template_fit: fits
template_fit_reason: "Core transmission (TBCB and RTM under the transmission service agreement) is 92.8% of Q2 FY27 consolidated total income (d) 11,191 / 12,055. Consultancy, telecom, smart metering and data centre are small adjacencies, each named in segments."
template_fit_source: "deck p.16 (consolidated P&L); deck p.13 (works in hand split); deck p.21-22 (adjacencies)"
segments:
  - {name: "Transmission (regulated: TBCB and RTM)", what_it_does: "builds and runs inter-state and intra-state transmission lines and substations; 1,87,576 ckm and 6,49,116 MVA in operation", share: "92.8% of Q2 FY27 total income (d) 11,191 / 12,055", base: "consolidated, Q2 FY27", source: "deck p.5, p.16"}
  - {name: "TBCB (tariff-based competitive bidding) projects", what_it_does: "transmission projects won by bidding, held in SPVs; part of the transmission line", share: "89% of works in hand, Rs 1.95 lakh cr", base: "works in hand 30-Sep-26, incl CWIP Rs 55,419 cr", source: "deck p.13"}
  - {name: "RTM (regulated tariff mechanism) projects", what_it_does: "regulated transmission projects; part of the transmission line", share: "11% of works in hand, Rs 0.25 lakh cr", base: "works in hand 30-Sep-26", source: "deck p.13"}
  - {name: "Consultancy (domestic and international)", what_it_does: "consultancy services; Saudi Arabia added in Q2 FY27", share: "3.3% of Q2 FY27 total income (d) 396 / 12,055", base: "consolidated, Q2 FY27", source: "deck p.16, p.21"}
  - {name: "Telecom (POWERGRID Telecom Services, PowerTel)", what_it_does: "bandwidth backbone (100% backbone availability), data-centre and 400G links, ILD services", share: "1.9% of Q2 FY27 total income (d) 229 / 12,055 (P&L line); Rs 283 cr telecom revenue before elimination of inter-segment revenue", base: "consolidated, Q2 FY27", source: "deck p.16; deck p.21 (slide note: before elimination of inter-segment revenue)"}
  - {name: "Smart metering (PESL)", what_it_does: "smart-meter installations for UGVCL (20.4 lakh of 36.5 lakh) and MGVCL (16.4 lakh of 33.6 lakh)", share: "Rs 202 cr in Q2 FY27 (d) 1.7% of total income 202 / 12,055", base: "Q2 FY27", source: "deck p.21"}
  - {name: "Data centre (Telecom Data Centre; pilot at Manesar)", what_it_does: "sovereign cloud, 1,000 racks, 14 MW, Tier-III; expected commissioning FY2027; second site in southern India on land secured per concall", share: "not_in_this_document", base: "n/a", source: "deck p.13, p.22; concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json (data centre bullets)"}
  - {name: "Storage (BESS) under regulated RTM route", what_it_does: "integrated storage under Section 62 RTM route; regional clearances and petitions filed; BESS Rs 250 cr in works in hand", share: "not_in_this_document", base: "n/a", source: "concall: Overall/Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e (storage bullets); deck p.13"}
  - {name: "International transmission and cross-border", what_it_does: "pursuing projects in South Asia, Middle East, Africa, South America, Europe, Australia and North America; International Rs 220 cr and cross-border Rs 275 cr in works in hand", share: "not_in_this_document", base: "n/a", source: "deck p.13, p.21"}
  - {name: "Subsidiary SPVs (28 SPVs to merge into 2)", what_it_does: "SPV rationalisation; named surviving SPVs are POWERGRID Ghiror Transmission Ltd and POWERGRID South Olpad Transmission Ltd", share: "not_in_this_document", base: "n/a", source: "deck p.5"}
  - {name: "Joint ventures (names not in pack)", what_it_does: "equity-method JV share of profit; Q2 FY27 loss Rs 3 cr consolidated", share: "not_in_this_document", base: "n/a", source: "deck p.16; deck p.20 (dividend from JVs Rs 60 cr)"}
company_leads_with:
  - {fact: "Q2 FY27 consolidated PAT Rs 3,867 cr, +8% YoY; transmission charges Rs 11,191 cr, +4% YoY and +3% QoQ", period: "Q2 FY27", base: consolidated, source: "deck p.16"}
  - {fact: "FY27 capex guidance Rs 37,000-40,000 cr and capitalisation guidance Rs 25,000-30,000 cr; concall says capex raised from Rs 37,000 cr toward Rs 40,000 cr", period: "FY27", base: consolidated, source: "deck p.7; concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json; OverallSummary_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.txt"}
  - {fact: "Works in hand Rs 2.20 lakh cr; bidding pipeline Rs 67,233 cr (28 projects under bidding Rs 63,086 cr plus Rs 4,147 cr to be floated)", period: "30-Sep-26 / 31-Oct-26", base: "n/a", source: "deck p.13, p.14"}
  - {fact: "H1 FY27 TBCB wins: nine ISTS and two intra-state projects with annual tariff Rs 8,107 cr (ISTS Rs 7,664 cr, intra-state Rs 443 cr)", period: "H1 FY27", base: "n/a", source: "deck p.12; concall: OverallSummary_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.txt"}
  - {fact: "Commissioned Q2 FY27: 981 ckm lines and 14,600 MVA; H1 FY27: 2,616 ckm and 25,100 MVA", period: "Q2 FY27 / H1 FY27", base: "n/a", source: "deck p.6; concall: OverallSummary_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.txt"}
  - {fact: "Main execution constraint is right-of-way and state clearances rather than equipment; market-rate land compensation may raise project cost, quantum unclear", period: "Q2 FY27 call", base: "n/a", source: "concall: Neg_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json (Right-of-way; land compensation bullets); Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {fact: "Reported growth held back by regulatory timing: Rs 354 cr regulatory impact and Rs 193 cr non-recurring items in the Q2 operating income bridge (Rs 887 cr increase in operating income, net Rs 340 cr after both items)", period: "Q2 FY27 vs Q2 FY26", base: consolidated, source: "deck p.17; concall: Neg_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json (Regulatory and tariff timing bullet)"}
kpis:
  - {id: transmission_charges, name_in_document: "Transmission charges", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 11191, period: "Q2 FY27", base: consolidated, source: "deck p.16"}}
  - {id: total_income, name_in_document: "Total income", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 12055, period: "Q2 FY27", base: consolidated, source: "deck p.16"}}
  - {id: ebitda_gross_margin, name_in_document: "EBITDA - Gross Margin", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 10166, period: "Q2 FY27", base: consolidated, source: "deck p.16"}}
  - {id: pat, name_in_document: "Profit after tax", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 3867, period: "Q2 FY27", base: consolidated, source: "deck p.16"}}
  - {id: pat_h1, name_in_document: "Profit after tax (H1)", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 7465, period: "H1 FY27", base: consolidated, source: "deck p.16"}}
  - {id: pat_standalone, name_in_document: "Profit after tax (standalone)", unit: "Rs cr", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 3819, period: "Q2 FY27", base: standalone, source: "deck p.18"}}
  - {id: availability, name_in_document: "System availability", unit: "%", disclosed: yes, where: "deck p.5, p.8", kind: own, latest: {value: 99.81, period: "H1 FY27", base: "n/a", source: "deck p.8"}}
  - {id: tripping_per_line, name_in_document: "Tripping per line", unit: "count", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 0.17, period: "H1 FY27", base: "n/a", source: "deck p.8"}}
  - {id: commissioned_ckm, name_in_document: "Transmission lines commissioned", unit: "ckm", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 981, period: "Q2 FY27", base: "n/a", source: "deck p.6"}}
  - {id: commissioned_mva, name_in_document: "Transformation capacity commissioned", unit: "MVA", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 14600, period: "Q2 FY27", base: "n/a", source: "deck p.6"}}
  - {id: receivable_days, name_in_document: "Receivable days (dues beyond 45 days)", unit: "days", disclosed: yes, where: "deck p.15", kind: own, latest: {value: 10.54, period: "Q2 FY27", base: "n/a", source: "deck p.15"}}
  - {id: realisation_rate, name_in_document: "Realisation rate", unit: "%", disclosed: yes, where: "deck p.15", kind: own, latest: {value: 102.1, period: "H1 FY27", base: "n/a", source: "deck p.15"}}
  - {id: works_in_hand, name_in_document: "Transmission works in hand", unit: "Rs lakh cr", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 2.20, period: "30-Sep-26", base: "incl CWIP Rs 55,419 cr", source: "deck p.13"}}
  - {id: bidding_pipeline, name_in_document: "TBCB bidding pipeline (total approved cost)", unit: "Rs cr", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 67233, period: "31-Oct-26", base: "n/a", source: "deck p.14"}}
  - {id: debt_equity_split, name_in_document: "Debt : Equity", unit: "%", disclosed: yes, where: "deck p.19", kind: own, latest: {value: "59:41", period: "30-Sep-26", base: consolidated, source: "deck p.19"}}
  - {id: net_worth, name_in_document: "Net worth", unit: "Rs cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 106748, period: "30-Sep-26", base: consolidated, source: "deck p.19"}}
  - {id: roe_h1, name_in_document: "Return on net worth (H1, not annualised)", unit: "%", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 6.99, period: "H1 FY27", base: consolidated, source: "deck p.19"}}
  - {id: eps_h1, name_in_document: "Earnings per share (H1, not annualised)", unit: "Rs", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 8.03, period: "H1 FY27", base: consolidated, source: "deck p.19"}}
  - {id: esg_crisil, name_in_document: "CRISIL ESG score", unit: "0-100", disclosed: yes, where: "deck p.23", kind: own, latest: {value: 66, period: "Sep-26", base: "n/a", source: "deck p.23"}}
guidance:
  - {item: "FY27 capex", status: given, value: "Rs 37,000-40,000 cr", source: "deck p.7; concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {item: "FY27 capitalisation", status: given, value: "Rs 25,000-30,000 cr, intact", source: "deck p.7; concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {item: "Capex beyond FY27", status: given, value: "qualitative only: expected to stay materially above Rs 40,000 cr (management, no year given)", source: "concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {item: "Pang evacuation scheme", status: given, value: "changed from HVDC to EHVAC 3.75 GW; about Rs 31,000 cr; discussed at 44th NCT on 29 Oct 2026", source: "deck p.13; concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {item: "Data centre commissioning", status: given, value: "expected in FY2027 (Telecom Data Centre)", source: "deck p.22"}
  - {item: "HVDC awards", status: given, value: "some awards may come by FY28; no number given", source: "concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {item: "Project timing", status: given, value: "most projects on schedule if clearances improve; revised timeline applies to new bids only", source: "concall: Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {item: "Net debt or borrowing plan", status: not_in_this_document, value: null, source: "deck (whole); concall OverallSummary, Pos, Neg, Plan read"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck (whole); concall OverallSummary, Pos, Neg, Plan read"}
  - {item: "Tariff or RoE outlook", status: not_in_this_document, value: null, source: "deck (whole); concall OverallSummary, Pos, Neg, Plan read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pb_vs_regulated_roe]
  cross_check: [pe_on_5y_avg_eps, dividend_yield]
  not_used: ["ev_ebitda_ttm as the main measure (regulated utility; default)", "ev_ebitda_ttm without CWIP adjustment (CWIP of about Rs 55,419 cr consolidated earns nothing until capitalised)"]
  reason: "Regulated transmission earns an allowed return on equity, so P/B against that return fits; the non-regulated lines are each small."
  follows: "infra/transmission note section 4"
  needs_input: ["pb_vs_regulated_roe: allowed RoE and regulated equity not in valuation_inputs; code computes P/B only"]
valuation_inputs:
  - {fact: "Market cap about Rs 2.42 lakh cr (date not stated on the slide)", source: "deck p.5"}
  - {fact: "Net worth Rs 1,06,748 cr consolidated, Rs 1,06,090 cr standalone; book value per share Rs 114.78 consolidated", balance_sheet_date: "30-Sep-26", base: "consolidated and standalone", source: "deck p.19"}
  - {fact: "Debt Rs 1,51,207 cr at 30-Sep-26 (same figure shown for standalone and consolidated)", balance_sheet_date: "30-Sep-26", base: "as shown", source: "deck p.19"}
  - {fact: "Gross fixed assets Rs 3,29,852 cr consolidated, Rs 2,80,070 cr standalone; CWIP Rs 55,419 cr consolidated, Rs 7,186 cr standalone", balance_sheet_date: "30-Sep-26", source: "deck p.19"}
  - {fact: "Works in hand Rs 2.20 lakh cr (TBCB Rs 1.95 lakh cr, RTM Rs 0.25 lakh cr); Pang scheme Rs 0.31 lakh cr listed separately and the footnote says the total excludes Pang-Kaithal HVDC", as_of: "30-Sep-26", source: "deck p.13"}
  - {fact: "Bidding pipeline Rs 67,233 cr (ISTS 10 projects Rs 45,620 cr; InSTS 18 projects Rs 17,466 cr); GEC-III total Rs 1.86 lakh cr (InSTS Rs 1.36 lakh cr, BESS Rs 50,000 cr)", as_of: "31-Oct-26", source: "deck p.14"}
  - {fact: "H1 FY27 TBCB wins annual tariff Rs 8,107 cr (ISTS Rs 7,664 cr; intra-state Rs 443 cr)", source: "deck p.12"}
  - {fact: "Equity in TBCB SPVs (standalone): operational Rs 10,684 cr, under construction Rs 4,642 cr", balance_sheet_date: "30-Sep-26", base: standalone, source: "deck p.20"}
  - {fact: "Short-term loan Rs 400 cr (standalone, incl bill discounting); H1 FY27 funds tied up: JBIC JPY 80 bn, SBI Rs 10,000 cr, UBI Rs 5,000 cr, bonds Rs 2,000 cr", source: "deck p.20"}
  - {fact: "Ratings: domestic CRISIL, ICRA and CareEdge AAA; international S&P BBB (Stable, reaffirmed Sep-26), Fitch BBB-, Moody's Baa3 (Stable, reaffirmed Aug-26)", source: "deck p.4"}
  - {fact: "Government of India holds 51.34% (date not stated); FII 24.03%, DII 20.91% per slide", source: "deck p.5"}
  - {fact: "Share count and pledge data: not in the documents read", source: "deck (whole); concall files (whole)"}
  - {fact: "No broker target price in the pack", source: "not in documents read"}
break_signals:
  - {signal: "Standalone transmission charges H1 FY27 Rs 19,473 cr, -1% YoY; consolidated transmission charges Q2 +4% YoY", source: "deck p.16, p.18"}
  - {signal: "Standalone EBITDA of Rs 10,295 cr includes other income of Rs 1,851 cr (d) 18% of standalone EBITDA; other income +37% YoY", source: "deck p.18"}
  - {signal: "Debt up to Rs 1,51,207 cr from Rs 1,35,923 cr YoY (d) +11.2%; standalone finance cost +7% YoY in Q2", source: "deck p.18, p.19"}
  - {signal: "Realisation rate 102.1% in H1 FY27 vs 102.7% in H1 FY26", source: "deck p.15"}
  - {signal: "Market-rate land compensation may raise capex; quantum unknown; state-by-state adoption uneven", source: "concall: Neg_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json"}
  - {signal: "Regulatory timing: Rs 354 cr regulatory impact and Rs 193 cr non-recurring impact in the Q2 operating income bridge", source: "deck p.17"}
web_facts: []
flags: []
```

## B. KPI values for POWERGRID (`cycles/2026Q4/data/kpi/kpi_values.csv`, 49 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 11816 | 11476 (Q2 FY26) | 11497 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 9716 | 9055 (Q2 FY26) | 9430 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 82 | 79 (Q2 FY26) | 82 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 333 | 712 (Q2 FY26) | 202 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 2191 | 2148 (Q2 FY26) | 2023 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 3196 | 3223 (Q2 FY26) | 3128 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 4663 | 4395 (Q2 FY26) | 4481 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 3866 | 3566 (Q2 FY26) | 3598 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 4.16 | 3.83 (Q2 FY26) | 3.87 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 17.15 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 148071 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 14206 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 16195.9 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 51.3395 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| transmission_charges |  | Q2 FY27 | 11,191 | 10,736 (Q2 FY26; p.16) | 10,905 (Q1 FY27; p.16) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-03 | extract | ok | Consolidated P&L |
| total_income |  | Q2 FY27 | 12,055 | 11,670 (Q2 FY26; p.16) | 11,697 (Q1 FY27; p.16) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-03 | extract | ok | Consolidated P&L |
| ebitda_gross_margin |  | Q2 FY27 | 10,166 | 9,880 (Q2 FY26; p.16) | 9,612 (Q1 FY27; p.16) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-03 | extract | ok | EBITDA - Gross Margin line; Consolidated P&L, EBITDA Gross Margin row |
| pat |  | Q2 FY27 | 3,867 | 3,566 (Q2 FY26; p.16) | 3,598 (Q1 FY27; p.16) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-03 | extract | ok | Consolidated P&L |
| pat_h1 |  | H1 FY27 | 7,465 | 7,197 (H1 FY26; p.16) |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-03 | extract | ok | H1 line: pq left empty |
| pat_standalone |  | Q2 FY27 | 3,819 | 3,555 (Q2 FY26; p.18) | 3,411 (Q1 FY27; p.18) |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-03 | extract | ok | Standalone P&L |
| availability | yes | H1 FY27 | 99.81% | 99.83% (H1 FY26; p.8) |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-03 | extract | ok | above 99.75% incentive level (p.8); H1 line: pq left empty |
| tripping_per_line |  | H1 FY27 | 0.17 | not disclosed |  | not disclosed | count | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-03 | extract | ok | unchanged from H1 FY26; p8 says 0.17 is unchanged from H1 FY26 but does not print the H1 FY26 value; searched deck and concall; only H1 FY26 |
| commissioned_ckm |  | Q2 FY27 | 981 | not disclosed | not disclosed |  | ckm | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-03 | extract | ok | major elements commissioned Q2 FY27; searched deck and concall; only Q2 FY27 commissioning printed |
| commissioned_mva |  | Q2 FY27 | 14,600 | not disclosed | not disclosed |  | MVA | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-03 | extract | ok | major elements commissioned Q2 FY27; searched deck and concall; only Q2 FY27 commissioning printed |
| receivable_days |  | Q2 FY27 | 10.54 | 15.16 (Q2 FY26; p.15) | 12.11 (Q1 FY27; p.15) | not disclosed | days | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-03 | extract | ok | Q2 FY27 column of receivable days chart; Chart p15 labels in order Q2 FY26, Q1 FY27, Q2 FY27; searched deck and concall; only Q2 FY26, Q1 FY |
| realisation_rate |  | H1 FY27 | 102.1% | 102.7% (H1 FY26; p.15) |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-03 | extract | ok | H1 FY26: 102.7%; H1 line: pq left empty |
| works_in_hand |  | 30-Sep-26 | 2.20 | not disclosed | not disclosed | not disclosed | Rs lakh cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-03 | extract | ok | incl CWIP of Rs 55,419 cr; excludes Pang-Kaithal HVDC and offshore; searched deck and concall; no earlier balance printed |
| bidding_pipeline |  | 31-Oct-26 | 67,233 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-03 | extract | ok | under bidding Rs 63,086 cr plus Rs 4,147 cr to be floated; searched deck and concall; no earlier pipeline printed |
| debt_equity_split |  | 30-Sep-26 | 59:41 | 58:42 (30-Sep-25; p.19) | not disclosed | not disclosed | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-03 | extract | ok | printed as ratio; Consolidated; 30-Jun-26 not printed; searched deck and concall; only 30.09.26 and 30.09.25 printed |
| net_worth |  | 30-Sep-26 | 1,06,748 | 98,932 (30-Sep-25; p.19) | not disclosed | not disclosed | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-03 | extract | ok | net worth, consolidated column; Consolidated; 30-Jun-26 not printed; searched deck and concall; only 30.09.26 and 30.09.25 printed |
| roe_h1 |  | H1 FY27 | 6.99 | 7.27 (H1 FY26; p.19) |  | not disclosed | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-03 | extract | ok | H1, not annualised (deck note); Consolidated, column As on 30.09.25; H1 line: pq left empty; searched deck and concall; only H1 FY27 and H1  |
| eps_h1 |  | H1 FY27 | 8.03 | 7.74 (H1 FY26; p.19) |  |  | Rs | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-03 | extract | ok | H1, not annualised (deck note); Consolidated, column As on 30.09.25; H1 line: pq left empty |
| esg_crisil |  | Sep-26 | 66 | not disclosed | not disclosed | 58 (2025-26; p.23) | 0-100 | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11-03 | extract | ok | CRISIL ESG score; 58 in 2025-26; p23 chart shows 58 for FY 2025-26, not a Sep-25 point; not used; CRISIL ESG score chart, year label 2025-26 |
| capex_capitalisation | yes | Q2 FY27 | 9,099 | 8,404 (Q2 FY26; p.7) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | extract | ok | Q2 FY27 capex from chart; Q2 FY27 capitalisation 4,023; Chart p7 values read by label order (Q2 FY26 first); Q1 FY27 not printed |
| project_wins_tbcb | yes | H1 FY27 | 8,107 | not disclosed |  | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11-03 | extract | definition_changed | annual tariff; H1 FY27 wins (9 ISTS + 2 InSTS) to 31 Oct 2026, not Q2 only; H1 line: H1 FY26 TBCB wins not printed; pq left empty; searched  |
| dpu | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-03 | extract | not_disclosed | searched deck and concall; no InvIT distribution per unit in pack |
| leverage | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-03 | extract | not_disclosed | searched deck and concall; net debt/EBITDA not printed (debt:equity is K15) |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_capex | ₹37,000 - 40,000 crore | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | ok | deck range used; concall says raised from 37k |
| guidance_fy27_capitalisation | ₹25,000 - 30,000 crore | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | ok | capitalisation guidance |
| guidance_capex_beyond_fy27 | Future capex is expected to stay well above ₹40,000 crore | not stated | concall/Q2FY27/Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450 | 2026-11-10 | ok | concall summary |
| guidance_pang_evacuation_scheme | Being changed to EHVAC scheme of 3.75 GW system. | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-03 | ok | was HVDC route; Rs 31,000 cr estimate per concall summary |
| guidance_data_centre_commissioning | Expected Commissioning: FY2027 | FY2027 | screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11-03 | ok | PowerTel telecom data centre, 14 MW |
| guidance_hvdc_awards | A few HVDC projects are being actively considered and should move into bidding or further discussion, with some awards potentially materializing by FY28. | FY28 | concall/Q2FY27/Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450 | 2026-11-10 | ok | concall summary |
| guidance_project_timing | The company expects most planned projects to remain on schedule if state and local administration issues continue to improve | not stated | concall/Q2FY27/Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450 | 2026-11-10 | ok | concall summary |
| guidance_net_debt_or_borrowing_plan | not given |  |  | 2026-11-03 | not_disclosed | searched deck and concall |
| guidance_dividend | not given |  |  | 2026-11-03 | not_disclosed | searched deck and concall |
| guidance_tariff_or_roe_outlook | not given |  |  | 2026-11-03 | not_disclosed | searched deck and concall |

**Profile may be stale** (fetch agent, 2026-11-10): integrated storage systems allowed under Section 62 RTM route; POWERGRID sees a new opportunity to enter storage (source concall/Q2FY27/Plan_POWERGRID_Q2FY27_6af686a1513529a3b5f8450e.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pb_vs_regulated_roe']; cross-check: ['pe_on_5y_avg_eps', 'dividend_yield']; not used: ['ev_ebitda_ttm as the main measure (regulated utility; default)', 'ev_ebitda_ttm without CWIP adjustment (CWIP of about Rs 55,419 cr consolidated earns nothing until capitalised)']
- reason: Regulated transmission earns an allowed return on equity, so P/B against that return fits; the non-regulated lines are each small.; follows: infra/transmission note section 4; needs input: ['pb_vs_regulated_roe: allowed RoE and regulated equity not in valuation_inputs; code computes P/B only']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 260184.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 131937.3 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 14205.96 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 35056.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/POWERGRID/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 392121.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 11.19 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 16.0649 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 17.01 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 16.4474 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.043 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 16.4474 (DB freeze 2026-12-04) |
| pb | 2.5891 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 3.32 | % | ok | screener | stocks/POWERGRID/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 260,184 cr; rank (trading universe) 35; GICS Electric Utilities; last results 2026-11-01.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 41,616 cr | 27,124 cr | 65.2 | 16,824 cr | 15.04 | 23.0 | 1.82 | 26,124 cr | 18,157 cr |
| 2023 | 45,581 cr | 26,812 cr | 58.8 | 15,417 cr | 16.60 | 19.4 | 1.55 | 40,203 cr | 31,960 cr |
| 2024 | 45,843 cr | 27,063 cr | 59.0 | 15,573 cr | 16.77 | 18.3 | 1.42 | 37,290 cr | 25,886 cr |
| 2025 | 45,792 cr | 26,696 cr | 58.3 | 15,521 cr | 16.69 | 17.3 | 1.41 | 36,223 cr | 12,089 cr |
| 2026 | 46,733 cr | 26,363 cr | 56.4 | 15,928 cr | 17.14 | 16.5 | 1.47 | 40,800 cr | 3,521 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 16,196 cr; 1y / 3y TTM NI CAGR 6.544 / 1.817; quality comment: valid data
- Net debt Rs 131,937 cr at 31-Mar-26 (total debt 148,071 - cash 16,133, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 14,206 cr at 30-Sep-26; gross debt FY21 143,232, FY22 138,876, FY23 128,584, FY24 123,516, FY25 131,030, FY26 148,071. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.59; P/E 16.1; fwd P/E 1y / 2y 15.5 / 14.5
- Estimates: FY1 revenue growth 7.728; FY1 / FY2 EPS growth 5.091 / 12.194
- Price: close 279.75; change 1m / 3m / 6m / 1y 5.6% / 5.8% / -1.9% / 3.6%; distance from 52-week high -13.9%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.34% (0.00 pp), MF 12.76% (-0.86 pp), FII 24.03% (-0.30 pp), pledged n/a%
- Street: 26 recommendations, buy ratio 0.692307692307692 (3m ago 0.608695652173913)
- Quant percentiles: quality 16.7401, STG 28.754, LTG 6.9837, value 79.1789, RS 1y 52.6563, momentum 58.1602; bottom-quintile: quality [cutoff: 0.98185, got: 0.8592], ltg [cutoff: 0.638753, got: 0.55131], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 100 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0379 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0906 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 12.7626 | >= 2.5 |
| default probability (SDP) | 0.1169 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       in_psu, quality_score [cutoff: 0.98185, got: 0.8592], ltg_score [cutoff: 0.638753, got: 0.55131], .
Liquidity: avg Rs 263.8718 cr/day; % days 100; one-mil % 0.0379; max 0.0906.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POWERGRID/quarterly.csv` <- https://www.screener.in/company/POWERGRID/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 11278.0 | 0.0 | 9597.0 | 85.0 | 814.0 | 4678.0 | 3793.0 | 4.08 |
| Dec 2024 | 11233.0 | -3.0 | 9533.0 | 85.0 | 552.0 | 4952.0 | 3862.0 | 4.15 |
| Mar 2025 | 12275.0 | 2.0 | 10194.0 | 83.0 | 366.0 | 5062.0 | 4143.0 | 4.45 |
| Jun 2025 | 11196.0 | 2.0 | 9102.0 | 81.0 | 461.0 | 4499.0 | 3631.0 | 3.9 |
| Sep 2025 | 11476.0 | 2.0 | 9055.0 | 79.0 | 712.0 | 4395.0 | 3566.0 | 3.83 |
| Dec 2025 | 12395.0 | 10.0 | 10607.0 | 86.0 | 463.0 | 5497.0 | 4185.0 | 4.5 |
| Mar 2026 | 11666.0 | -5.0 | 5303.0 | 45.0 | 322.0 | 155.0 | 4546.0 | 4.89 |
| Jun 2026 | 11497.0 | 3.0 | 9430.0 | 82.0 | 202.0 | 4481.0 | 3598.0 | 3.87 |
| Sep 2026 | 11816.0 | 3.0 | 9716.0 | 82.0 | 333.0 | 4663.0 | 3866.0 | 4.16 |

## 3. Return since the last rebalance

- infra: 0.5% (2026-09-16 -> 2026-12-03); vs benchmark -6.2 pp; contribution 0.06 pp; sub-sector -11.4 pp; stock-specific 5.1 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POWERGRID/Q2FY27/`)

Call: 2026-11-10; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89288.pdf

**Summary**

POWERGRID said it is entering the next phase of expansion with strong commissioning momentum, a deeper project pipeline, and a still-solid balance sheet, while execution challenges remain centered on clearances rather than equipment supply. In Q2 FY27, the company commissioned 981 circuit kilometres of transmission lines and 14,600 MVA of transformation capacity, lifting H1 commissioning to 2,616 circuit kilometres and 25,100 MVA, and it raised capex guidance from ₹37,000 crore toward ₹40,000 crore. Management highlighted network availability above 99%, including 99.81%, and pointed to rapid restoration of the Srinagar-to-Dras line as evidence of operational resilience. The orderbook also strengthened, with nine ISTS projects and two intrastate projects won in H1 FY27, carrying annual tariff of about ₹8,107 crore, while works in hand stand near ₹2.20 lakh crore. Management said reported growth was tempered by tariff timing differences and regulatory assets, even though transmission operating income rose 7.7% and consolidated PAT about 8%. Near term, the company expects most planned projects to stay on schedule if right-of-way and state clearances improve, and it signaled continued focus on monitoring, simplification, and disciplined expansion.

**Positives**

- **Scale, Reliability and Execution Strength**: POWERGRID highlighted its position as a high-quality infrastructure company entering a new growth phase, supported by its large transmission footprint and long operating track record. The company reported fixed assets of about ₹3.29 lakh crore, 1.87 lakh circuit kilometres of transmission lines, and nearly 6.5 lakh MVA of transformation capacity, while maintaining system availability above 99% and a very strong credit profile. Management also emphasized proven execution in difficult high-voltage projects, including 765 kV and HVDC works, and cited completion of major projects such as Koppal, Gadag, Kurnool, Anantapuram, and Bidar, reinforcing the company’s operational reliability and delivery capability.
- **Strong Project Commissioning and Order Momentum**: The company delivered substantial commissioning progress in Q2 and H1 FY27, including 981 circuit kilometres and 14,600 MVA in Q2, and 2,616 circuit kilometres and 25,100 MVA in H1, with major assets commissioned across Karnataka, Rajasthan, and renewable evacuation corridors. It also fully commissioned complete TBCB SPV projects such as Ramgarh-II and Bidar, demonstrating end-to-end delivery rather than partial completion. On the growth side, POWERGRID won nine ISTS projects and two intrastate projects in the half year for total annual tariff of about ₹8,107 crore, while also expanding future visibility through a works-in-hand position of about ₹2.20 lakh crore and a sizeable bidding pipeline.
- **Renewable Integration and Future Transmission Pipeline**: Management described a very large medium- to long-term opportunity set driven by renewable energy integration, electrification, and grid modernization. The company cited about ₹67,233 crore of bidding opportunities already visible, Green Energy Corridor III of about ₹1.36 lakh crore, and BESS opportunities of about ₹50,000 crore, much of which is expected to come through the TBCB route. It also noted around 22 envisaged HVDC projects totaling roughly 127 GW of connectivity needs, indicating that transmission demand should remain structurally strong as India adds more renewable capacity and requires evacuation, balancing, and storage infrastructure.
- **Healthy Financial Performance and Cash Collection**: POWERGRID reported solid quarterly financial performance, with consolidated PAT up 8%, PBT up 6%, and transmission operating income up 7.7%, showing resilience in the core franchise despite regulatory timing effects. Management also highlighted strong collections, with receivables improving to 10.54 days and overdue dues above 45 days falling significantly, which supports cash conversion and working capital discipline. The company further pointed to a strong balance sheet, including a debt-equity ratio of 59.41 and large fixed-asset base, leaving room to fund the ongoing project pipeline.
- **Execution Readiness and Cost-Supply Comfort**: Management said the key execution bottleneck has shifted away from equipment supply toward right-of-way and local clearances, which is a favorable change because transformer shortages have largely been resolved through bulk procurement. The company stated that it is comfortably placed on ordering, tendering, and receiving transformers on time, and that the revised capex and capitalization targets of roughly ₹37,000 crore to ₹40,000 crore and ₹25,000 crore to ₹30,000 crore remain achievable. It also expects market-based land compensation guidelines to gradually ease routing constraints, which should help improve project execution visibility.
- **Technology, Digitalization and Operational Innovation**: POWERGRID continued to advance operational efficiency and technology localization through several completed initiatives. The National Transmission Asset Management Centre has been fully upgraded, cybersecurity has been strengthened through the operationalization of the I3SOC Security Operations Centre, and a 220 kV mobile GIS has already been developed with an OEM partner and deployed. The company also reported progress on indigenous development efforts, including a silicon carbide MOSFET program for HVDC applications and a 100 kg payload-capacity drone for remote tower construction, showing a broader push toward domestic capability and practical field innovation.
- **Adjacencies in Data Centres, Telecom and Storage**: Beyond core transmission, POWERGRID is building adjacent growth options that could expand future earnings. The pilot data centre at Manesar is fully ready, has in-house development pedigree, and is being prepared for market launch, while a second data centre in southern India already has secured land and additional locations are under evaluation. The company also sees meaningful opportunity in telecom, where it already provides bandwidth services, and in regulated storage, where recent framework changes now allow integrated storage systems under the Section 62/RTM route. Management has secured regional clearances and filed petitions for storage projects, suggesting an early but credible platform for diversification.
- **Sustainability Progress and External Recognition**: POWERGRID reported strong ESG progress, with its 50% renewable energy target already achieved, zero waste to landfill above 90%, and net water positivity above 50%, while remaining on track toward net zero. The company’s ESG score improved materially, with CRISIL rising from 58 to 66 and NSE sustainability standing at 70, indicating better external assessment of its sustainability profile. It also earned broader recognition through finalist positions at the S&P Global Energy Awards and the TERI UNDP Water Sustainability Award, reinforcing its credibility on environmental and governance performance.

**Negatives**

- **Regulatory and tariff timing are suppressing reported growth**: Reported performance is being held back by regulatory-related timing effects rather than core operating weakness, but this still reduces near-term earnings visibility. Transmission operating income growth was tempered by tariff movement, delayed regulator orders, and timing differences, with a ₹354 crore impact from regulatory tariff changes and a further ₹193 crore impact from order timing and differential tariff recognition. As a result, effective growth was reduced to around 3% in one period despite stronger underlying operating income expansion, showing that regulatory pass-through and recognition lags can materially distort reported results.
- **Transmission project costs may rise due to land and right-of-way complications**: Project execution costs face an adverse risk from rising land-related compensation requirements and a more complex right-of-way framework. Management flagged that market-rate land compensation could increase project costs further, although the eventual quantum remains uncertain. The compensation regime now extends beyond crop or physical damage to include land-value diminution across tower footprints and transmission corridors, which broadens payout obligations and makes project economics less predictable. This adds pressure to capex and could gradually erode margin visibility if compensation norms continue to move higher.
- **Right-of-way implementation remains operationally difficult and state-dependent**: Right-of-way execution continues to be a practical bottleneck because compensation claims require identification of exact landowners and depend on each state adopting and notifying central guidelines. The process is more cumbersome than before because corridor compensation must now be handled alongside land-value loss claims, and states are adjusting at different speeds to the new market-rate framework. Although some progress is visible, the lack of uniform state-level implementation means delays, administrative friction, and uneven execution remain ongoing risks for project rollout.

**Plans / guidance**

- ['POWERGRID plans to continue positioning itself as a high-quality infrastructure company in a new growth phase, with a substantial investment pipeline driven by the energy transition, renewable energy integration, and rising electricity-intensive demand across industry, agriculture, transport, and digitalization.']
- ['Management plans to support sustained earnings, expansion, and long-term shareholder value through execution, operations, sector competition, order pipeline, outlook, financial performance, sustainability, and recognitions.']
- ['The company plans to maintain growth momentum from the energy transition, renewable integration, and broad-based electricity-intensive demand across multiple sectors, while continuing to view transmission as the common enabler of power movement.']
- ['Management said it would present a broad update covering highlights and overview, execution and operations, competition, sector dynamics, order pipeline and outlook, financial performance, sustainability, and recognitions.']
- ['Capex guidance has been raised from ₹37,000 crore to ₹40,000 crore, while capitalization guidance is set at ₹25,000 crore to ₹30,000 crore.']
- ['Management raised its project execution outlook, with capex guidance increasing from ₹37,000 crore to ₹40,000 crore and capitalization guidance set at ₹25,000 crore to ₹30,000 crore.']
- ['The company is working with the Ministry of Power and MeitY to indigenously design and develop a silicon carbide MOSFET for HVDC applications, and expects about 13,000 SiC power modules to be developed for deployment in a POWERGRID substation, supporting domestic capability in VSC-based power modules.']
- ['POWERGRID plans to continue developing indigenous technology, with substantial progress already made on the silicon carbide MOSFET program and strong participation interest supporting the effort.']
- ['POWERGRID’s future pipeline includes about ₹63,086 crore already under bidding and a total bidding pipeline of about ₹67,233 crore when including ₹4,147 crore of interstate projects still to be floated, alongside Green Energy Corridor III of about ₹1.36 lakh crore and BESS opportunities of about ₹50,000 crore, much of which is expected to come through the TBCB route and support about 135 GW of renewable energy integration.']
- ['The Pang evacuation scheme has been revised from an HVDC route to an AC solution due to high-altitude technical challenges, with the project estimated at about ₹31,000 crore.']
- ['POWERGRID’s total works in hand stand at about ₹2.20 lakh crore, comprising TBCB and RTM projects, and the company expects a large future opportunity pipeline including ₹63,086 crore already under bidding and a total bidding pipeline of ₹67,233 crore when interstate projects are isolated.']
- ['The bidding pipeline totals about ₹67,233 crore, including ₹63,086 crore already under bidding and ₹4,147 crore of interstate projects to be floated, with Green Energy Corridor III adding about ₹1.36 lakh crore of intrastate opportunity and BESS adding ₹50,000 crore, much of it expected through the TBCB route.']
- ['The announced pipeline is positioned to facilitate about 135 GW of renewable energy across states, which management sees as a significant opportunity for transmission companies.']
- ['Management expects market-based land compensation guidelines adopted by states to ease right-of-way constraints, improve availability of routes for transmission-line construction, and reduce local execution friction.']
- ['The company expects most planned projects to remain on schedule if state and local administration issues continue to improve, with delays now driven mainly by clearances rather than equipment supply.']
- ['The ₹25,000 crore to ₹30,000 crore capitalization target remains intact, with most equipment supplies not a challenge and transformer availability normalized after bulk procurement initiatives.']
- ['Execution risk is now centered on state and local administration clearances, especially right-of-way and land access, although market-based compensation guidelines are expected to ease the situation and improve transmission-line buildout.']
- ['Future capex is expected to stay well above ₹40,000 crore, supported by recent project wins and a pipeline that includes a major HVDC project, synchronous condensers, and intrastate projects.']
- ['Market-rate compensation for landowners is expected to increase capex further by improving land acquisition and right-of-way economics, although the final quantum remains unclear.']
- ['Management expects the company’s order book and capex to continue expanding as recently secured projects and a strong pipeline support stronger future commissioning, with spend remaining materially above ₹40,000 crore.']

**Delivered this quarter (executed actions)**

- POWERGRID submitted the transcript of its analysts’ and institutional investors’ meet held on 3 November 2026 in Mumbai for Q2 and H1 FY2026-27 under Regulation 30 of SEBI LODR requirements.
- Management emphasized financial discipline, a highly competent workforce, and strong execution capability in challenging transmission projects, including 765 kV and HVDC works.
- As part of governance simplification, 28 SPVs were merged into two SPVs to better consolidate TBCB project structures and improve oversight.
- The company reported a large operating base with fixed assets of about ₹3.29 lakh crore, 1.87 lakh circuit kilometres of transmission lines, nearly 6.5 lakh MVA of transformation capacity, and system availability above 99%.
- During Q2 FY27, POWERGRID commissioned 981 circuit kilometres of transmission lines and 14,600 MVA of transformation capacity, including major 765 kV links such as Koppal-II PS–Raichur, Bidar PS–Maheshwaram, and Sikar-II–Khetri, along with new substations at Koppal-II and Bidar and the 400 kV Bikaner II–Bikaner-III line.
- In H1 FY26-27, commissioning reached 2,616 circuit kilometres and 25,100 MVA, and the Ramgarh-II Transmission System and the Bidar transmission system were fully commissioned as complete TBCB SPV projects.
- Management stressed that the full scope of each entrusted TBCB project was completed end-to-end, not just select line or substation elements.
- After September 2026, the company commissioned the 765 kV Koppal-II PS–Narendra (New) line, the 400 kV Koppal-II PS–Gadag-II PS line linking two RE pooling stations, and the Gadag-II PS 400 kV substation.
- POWERGRID restored the Srinagar–Dras transmission line to Leh in record time after a trip on 29 October, despite extreme conditions at about 11,800 feet and minus 10 degrees Celsius.
- The National Transmission Asset Management Centre was fully upgraded, and cybersecurity was strengthened through operationalization of the I3SOC Security Operations Centre.
- A 220 kV mobile GIS developed with an OEM partner was deployed in one of the company’s substations.
- POWERGRID advanced indigenous technology work on a silicon carbide MOSFET for HVDC applications with the Ministry of Power and MeitY, and deployed an insulated aerial work platform to improve operational ease and reduce outage requirements.
- The company also successfully developed and began deploying a 100 kg payload-capacity drone to transport materials to remote tower-construction sites.
- In the FY27 half-yearly TBCB outcome, POWERGRID secured nine ISTS projects and two intrastate projects, representing about ₹7,664 crore of annual tariff from inter-state projects and ₹443 crore from intrastate projects, or roughly ₹8,107 crore in total.
- Management noted the Barmer HVDC project and the first deployment of about eight synchronous condensers.
- Billing and realization remained strong, with receivable dues improving to 10.54 days and overdue balances above 45 days declining significantly.
- For the quarter, consolidated PAT increased 8%, PBT rose 6%, and transmission operating income grew 7.7% to ₹887 crore.
- Income from subsidiaries rose from ₹794 crore to ₹1,201 crore, dividends from joint ventures increased from ₹24 crore to ₹60 crore, and dividend income from subsidiaries rose to ₹345 crore, while incentive income declined to ₹98 crore.
- The company secured a financing mix including a JBIC green loan of Japanese yen 80 billion, an SBI term loan of ₹10,000 crore, UBI funding of ₹5,000 crore, and bonds of about ₹2,000 crore.
- Telecom and consultancy contributed about ₹283 crore and close to ₹400 crore, respectively.
- ... more in `stocks/POWERGRID/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a quarter of strong operating execution and expanding growth visibility, even as reported profit was held back by regulatory timing effects. The transmission network remained highly reliable, with gross fixed assets above Rs. 3.25 lakh crore, system availability at 99.8%, and a footprint spanning 1,86,000 circuit kilometers and 291 substations. Capitalization accelerated to Rs. 5,277 crore, well ahead of the prior quarter’s Rs. 1,683 crore, supported by commissioning activity and a pipeline of upcoming projects. At the same time, management said Q1 profit was diluted by about Rs. 560 crore from regulatory mechanics, rather than operational weakness, while collections stayed strong with realization at 104% and receivable days improving to 12. The company also broadened its portfolio by winning 6 of 19 bid projects and securing its first synchronous condenser asset. Looking ahead, management said capitalization should remain on a steadier path despite quarterly lumpiness, with a large order book, a robust bid pipeline, and a multi-year transmission capex cycle underpinning continued growth.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.7** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Power transmission utility / capital goods-infrastructure

**MGS (management narrative): 8** (previous 8)
- Raised capex guidance from ₹37,000 crore toward ₹40,000 crore with capitalization guidance of ₹25,000–₹30,000 crore, signaling a higher execution run-rate
- Won nine ISTS and two intrastate projects in H1 FY27 with ~₹8,107 crore of annual tariff — a concrete, material addition to future revenues
- Works in hand around ₹2.20 lakh crore and visible bidding pipeline of ~₹67,233 crore, with additional tailwinds from Green Energy Corridor-III (~₹1.36 lakh crore) and BESS (~₹50,000 crore)
- Delivered commissioning of 981 circuit km and 14,600 MVA in Q2, taking H1 to 2,616 circuit km and 25,100 MVA; fully commissioned TBCB SPV projects (Ramgarh-II, Bidar) demonstrating end-to-end delivery
- System availability above 99% (e.g., 99.81%) and rapid restoration of the Srinagar–Dras line, underscoring reliable operations that support growth execution

**RSS (risks from the call): 7** (previous 8)
- Regulatory/tariff timing effects explicitly quantified: ~₹354 crore impact from tariff changes and ~₹193 crore from order timing/differential recognition, dampening reported growth near-term
- Land/right-of-way compensation broadening to include corridor value diminution; market-rate model could increase project costs with impact quantum uncertain
- ROW implementation remains state-dependent and administratively intensive (owner identification, uneven guideline adoption), posing schedule and execution friction
- Mitigations articulated but still developing: expectation of easing via market-based compensation guidelines and state adoption; regulator-recognized delays under TSA; bulk procurement has normalized transformer supply; commodity exposure managed via fixed-price and price-variation clauses
- No legal/regulatory enforcement or governance issues acknowledged; collections strong with receivables at 10.54 days, containing counterparty risk

**BOS (brokers' opinion): 8** (previous 7)
- Both covering brokers maintain Buy; ICICI Sec TP INR 350 vs CMP INR 260 (~35% upside), PL Capital TP INR 321, signalling conviction
- Specific, corroborated execution catalysts: FY27 commissioning target INR 250–300bn and raised FY27 capex guidance INR 370–400bn (both brokers reference these)
- Record transmission award environment cited: TBCB awards >INR 3.4trn over 30 months; H1FY27 ~INR 1.4trn bid awards; work-in-hand up 45% YoY to ~INR 2.2trn supporting multi-year visibility
- Named pipeline drivers: HVDC awards (incl. Barmer HVDC; ~22 HVDC projects planned) and new regulated adjacencies (storage, data centres) as incremental upside avenues
- Valuation frameworks tied to execution: ICICI at 16x FY29E EPS; PL at 2.5x 1HFY29 BV with ~4% dividend yield, reinforcing a clear pathway to rerating if milestones are delivered

**BRS (brokers' risks): 8** (previous 6)
- Material but manageable execution/regulatory risks flagged by both brokers: RoW and state adoption of market-rate land compensation can delay projects and raise costs
- Timing risk explicitly highlighted: revised (lower) FY27 capitalisation guidance; delays in awards/commissioning would push out earnings and cash flows
- Competitive and input-cost risks noted: new entrants in intra-state bids could compress returns; commodity/supply price variation clauses add margin sensitivity
- Pipeline-dependence risk: need for fresh HVDC awards to refill the bidding pipeline; failure would hurt forward visibility
- Financial leverage sensitivity acknowledged: large capex funded by borrowings makes net debt and FCF dependent on timely conversion/collections, yet no governance or enforcement red flags raised and sentiment remains aligned on Buy

**NPS (news positives): 8** (previous 8)
- Six new transmission projects won in Q2FY27, including a ±800 kV Barmer-II–South Kalamb HVDC project, signaling substantial, company-specific order intake (2026-11-02)
- Declared successful bidder under TBCB with annual transmission charges of ₹32.44 billion for an interstate project (2026-09-02)
- Awarded an inter-state transmission project in Gujarat on BOOT basis with annual transmission charges of ₹11.52 billion (2026-09-03)
- Commissioned a Renewable Energy Zone transmission scheme in Karnataka, effective October 23, 2026, indicating execution progress (2026-10-23)
- Reported strong Q2FY27 financials with PAT up ~8% YoY to ₹3,866 crore and declared an interim dividend of ₹3/share, reinforcing operational strength (2026-11-02 to 2026-11-03)

**NNS (news negatives): 7** (previous 6)
- Coverage highlights company-specific execution risks: high competition in TBCB and land acquisition/ROW issues that can delay projects (2026-11-05)
- A technical analyst issued a short-term 'Sell' call on PowerGrid futures based on chart patterns, a company-specific but non-fundamental negative (2026-10-01)
- No news items reported enforcement actions, fraud/accounting irregularities, or major defaults in the window — hence no automatic caps triggered

## 6. Broker reports (S3 `aiBrokerReport_output/POWERGRID/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-11-04** (Q2FY27): Buy; TP 350 (previous 360); CMP 260  [`Main_POWERGRID_Q2FY27_190900000cea6019199b5f8e.json`]

Thesis: The investment case rests on sustained transmission tailwinds and a large secured work-in-hand, which the analyst highlights as providing multi-year revenue visibility and underpinning near-term commissioning and capex. Management's commissioning guidance was widened while capex guidance was raised, signalling continued investment to capture renewable connectivity opportunities. The company’s market position and scale in competitive bidding are cited as a structural advantage to win high-value transmission projects. The Buy rating is a bet on execution of the pipeline and timely commissioning to convert backlog into cash flow and earnings.

Catalysts: Higher-than-expected commissioning; Higher-than-expected margins; Sustained transmission tailwinds from renewable capacity additions and government-preferred transmission projects

Risks: Delays in project execution; Delays in awarding new projects; Uncertainty from revised land compensation guidelines causing project delays or timing shifts

**PL Capital (Prabhudas Lilladher), 2026-11-03** (Q2FY27): Buy; TP 321 (previous 317); CMP 260  [`Main_POWERGRID_Q2FY27_b53981960f8551e63e7e5a9d.json`]

Thesis: The stock's thesis rests on strong order inflows and a large works-in-hand position that provide multi-year revenue visibility, evidenced by the reported order inflow and higher works-in-hand. Management has raised FY27 capex guidance, and the company expects sustained annual capex which underpins future regulated asset growth and capitalisation. The firm retains a favourable payout and valuation framework in the note (TP INR 321, valuation at 2.5x 1HFY29 BV and a stated dividend yield of ~4%), making this a Buy on execution of the capex and project pipeline. The call is therefore a bet on timely project awards and conversion of works-in-hand into capitalisation; if those do not materialise, the valuation and yield thesis weakens.

Catalysts: Large TBCB wins and order inflows (including the Barmer HVDC) which boost the works-in-hand and revenue visibility.; Raised FY27 capex guidance and management's expectation of ~INR400bn pa capex in outer years which should expand regulated equity if executed.; Award and execution of planned HVDC projects (management cited ~22 HVDC projects planned) that would materially add to the bidding pipeline.; Successful conversion of works-in-hand into capitalisation (management revised FY27 capitalisation guidance) which drives earnings and regulated asset base.; Scale-up of TBCB equity and new avenues such as regulated battery storage and data-centre projects that can create new regulated revenue streams.; Continued commissioning momentum and high system availability that supports near-term operating income and margin stability.

Risks: Right-of-way (RoW) and market-rate land compensation — central guidelines must be adopted by states and this can raise project costs, as explicitly stated.; Execution delays — management notes that delays shift capitalisation into the next quarter and repeated delays could depress capitalisation and cashflow.; Competition from new entrants (e.g., road EPC companies) in intra-state bids that could compress returns, as flagged by management.; Commodity and supply-price risk — bids carry price-variation clauses and supply contracts are partly indexed, exposing returns to commodity moves.; Dependence on HVDC awards to refill the bidding pipeline — management expects new HVDCs to refill the pipeline and failure would hurt future visibility.; Regulatory / one-off items impacting reported PAT — regulatory adjustments and non-recurring items have materially affected underlying PAT in the period.

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Hold TP 283; PL Capital: Buy TP 331; ICICI Securities: Buy TP 360

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-09 [Approval and Allocation of 7.5 GW Renewable Energy Transmission Scheme; +0.85/-0.05]: The Ministry of Power has approved a 7.5 GW renewable energy transmission scheme, which has been allotted to Power Grid Corporation of India Ltd under the regulated tariff mechanism. The scheme involves the integration of 7.5 GW of renewable energy into the grid with an estimated cost of 314.28 billion rupees. This initiative positions Power Grid as a key player in supporting India's renewable ene
- 2026-12-07 [Credit Rating Affirmation by Fitch; +0.6/-0.1]: Fitch Ratings has affirmed Power Grid Corporation of India Ltd's credit rating at 'BBB-' with a stable outlook. This rating affirmation reflects Fitch's confidence in Power Grid's creditworthiness and stable financial outlook, suggesting steady operational performance and manageable risk profile.
- 2026-12-07 [Power Grid Awards Major Transmission Projects to Tata Projects; +0.85/-0.05]: Power Grid Corporation of India Ltd has awarded Tata Projects Ltd contracts worth over ₹4,000 crore for the construction of an 800 kV High Voltage Direct Current (HVDC) transmission system and associated substation civil works. Additionally, Tata Projects secured the 400 kV Tumkur-II–Madhugiri transmission line package. These projects cover more than 600 kilometers of transmission lines across Guj
- 2026-12-02 [Commissioning of Fibre Optic Communication System in Southern Region; +0.8/-0.0]: Power Grid Corporation of India Ltd has commissioned a new fibre optic communication system in its Southern Region, effective October 1, 2026. This development enhances the company's communication infrastructure, potentially improving operational efficiency and network reliability in the region.
- 2026-12-01 [Funding Approvals and Borrowing Plans; +0.3/-0.0]: Power Grid Corporation's board has approved significant borrowing plans for FY27. This includes raising up to Rs. 45,000 crore through Non-Convertible Debentures (NCDs). Additionally, the company plans to secure external commercial borrowings (ECBs) totaling $800 million, comprising a $600 million facility from Export Development Canada and a $200 million facility from the Asian Development Bank. 
- 2026-11-30 [Borrowing and Loan Approvals for FY2026-27; +0.6/-0.1]: Power Grid Corporation of India Ltd has approved a significant borrowing plan of up to 450 billion Indian Rupees for the fiscal year 2026-27. As part of this financial strategy, the company is set to avail unsecured External Commercial Borrowing (ECB) term loans totaling USD 800 million. This includes a USD 600 million loan from EDC and an additional USD 200 million loan from ADB.
- 2026-11-19 [Share Purchase Agreement Execution; +0.0/-0.0]: Power Grid Corporation of India Ltd (PGRD.NS) has executed a Share Purchase Agreement along with GRID-INDIA and CTUIL. This indicates a corporate action involving these entities, though the specific details or financial implications of the agreement are not provided in this brief.
- 2026-11-17 [Power Grid's Battery Energy Storage System (BESS) Tender; +0.7/-0.1]: Power Grid Corporation of India has initiated a tender process, inviting bids for the development of a 100MW/400MWh battery energy storage system (BESS) at the Rayalaseema Thermal Power Plant in Andhra Pradesh. This project will be executed under a tariff-based competitive bidding process on a build-own-operate (BOO) basis, with a bid submission deadline of November 20. This BESS project is part o
- 2026-11-05 [Q2FY27 Performance & Capitalisation Outlook; +0.4/-0.3]: PGCIL reported a mixed Q2FY27 performance with revenue up 3% YoY to ₹11,800 crore, EBITDA up 7% to ₹9,700 crore, and adjusted net profit up 24% to ₹3,800 crore, alongside margin expansion to 82%. Capex for H1FY27 increased 10% YoY to ₹16,860 crore, and capitalisation jumped 139% to ₹9,300 crore. However, these results were slightly below consensus. The company revised its FY27 capitalisation guida
- 2026-11-05 [Long-Term Growth & Diversification; +0.95/-0.0]: Power Grid Corporation of India Ltd (PGCIL) is positioned for substantial long-term growth, driven by India's energy transition towards renewables and expanding generation capacity. The company has a significant work-in-hand of ₹2.2 trillion and a robust bidding pipeline of ₹67,200 crore. Key growth avenues include major participation in the Green Energy Corridor Phase III (GEC III) with potential
- 2026-11-05 [Execution Challenges & Management Confidence; +0.4/-0.1]: PGCIL faces persistent operational challenges, primarily concerning land acquisition and right-of-way (ROW) issues, which are complex due to varying state regulations and potential disputes, posing risks to project timelines. The company also navigates high competition in tariff-based competitive bidding (TBCB) and identifies delays in grid capacity expansion as a significant risk to renewable ene
- 2026-11-04 [Contract Award to GE Vernova T&D India; +0.2/-0.0]: Power Grid Corporation of India Ltd. issued a Letter of Award (LOA) to GE Vernova T&D India Ltd. on November 3, 2026. This indicates Power Grid is actively engaging in new projects or expanding its existing infrastructure by awarding contracts to external vendors.
- 2026-11-03 [New Director (Operations) Appointed; +0.2/-0.0]: Pankaj Pandey has been appointed as the new Director (Operations) for Power Grid Corporation of India Limited (PGCIL), effective December 1, 2026. He brings approximately three decades of experience in India's power transmission industry, having previously served as Executive Director (TBCB) and Chief General Manager. He will succeed Naveen Srivastava and his tenure is set until June 30, 2030.
- 2026-11-03 [Robust Q2FY27 Financial Performance and Interim Dividend; +0.9/-0.0]: Power Grid reported a strong financial performance for Q2FY27, with consolidated net profit rising over 8% year-on-year to Rs. 3,866.16 crore and total income increasing to Rs. 12,055.11 crore. The company's board also approved a first interim dividend of Rs. 3 per equity share for the financial year 2026-27, to be paid by November 30, 2026.
- 2026-11-03 [Significant Capital Expenditure and Transmission Asset Expansion; +0.8/-0.0]: The company incurred substantial capital expenditure of Rs. 16,864 crore and capitalized assets worth Rs. 9,300 crore till September 30, 2026. Its Gross Fixed Assets stood at Rs. 3,29,852 crore. By the end of Q2FY27, Power Grid's total transmission assets included 1,87,576 ckm of lines, 293 substations, and 6,49,116 MVA of transformation capacity, maintaining an average transmission system availab
- 2026-11-02 [New Project Acquisitions; +1.0/-0.0]: POWERGRID successfully secured six new transmission projects through competitive bidding in Q2FY27. These include five inter-state transmission system (ISTS) projects, such as the significant ±800kV Barmer-II-South Kalamb high-voltage direct current (HVDC) project, and one intra-state transmission system (InSTS) project, indicating continued growth and market leadership in transmission infrastruct
- 2026-11-02 [Q2FY27 Financial Performance and Dividend; +1.0/-0.0]: Power Grid Corporation of India Ltd reported strong consolidated financial results for Q2FY27, with profit after tax (PAT) increasing by 8% year-on-year to Rs.3,866 crore, outpacing the 3% growth in total income to Rs.12,055 crore. The company also declared its first interim dividend of Rs.3 per equity share for FY27, equivalent to 30% of the face value.
- 2026-11-02 [Capital Expenditure and Operational Expansion; +1.0/-0.0]: The company demonstrated significant investment in its infrastructure, incurring a consolidated capital expenditure of Rs.16,864 crore up to September 30, and capitalizing assets worth Rs.9,300 crore during the period. This expansion supports its vast operational network, which includes 1,87,576 circuit kilometers of transmission lines and 293 substations, maintaining a high system availability of
- 2026-10-29 [Power Grid Corp Share Price Increase; +0.9/-0.05]: Shares of Power Grid Corporation of India Ltd (PGRD.NS) have risen by 2%.
- 2026-10-26 [Power Grid Corporation Places Orders; +0.1/-0.1]: Power Grid Corporation of India Ltd. has awarded orders worth 9.49 billion rupees to Jyoti Structures Ltd. This signifies ongoing operational activities and investment in its infrastructure or projects, reflecting routine business expenditure for network expansion or maintenance.
- 2026-10-25 [PGCIL Awards Large Transmission Line Order; +0.8/-0.0]: Power Grid Corporation of India Ltd (PGCIL) has awarded significant turnkey orders worth Rs. 2,872 crore to KEC International. These orders are for the design, supply, and installation of 765 kV transmission lines, which are essential for evacuating 8.5 GW of renewable energy from Gujarat. This initiative underscores PGCIL's ongoing investment in strengthening India's power transmission infrastruc
- 2026-10-23 [Karnataka REZ Transmission Project Commissioned; +0.75/-0.0]: Power Grid Corporation of India Ltd. has commissioned a transmission scheme for a Renewable Energy Zone (REZ) in Karnataka. This project is effective as of October 23, 2026, indicating the completion of infrastructure development aimed at supporting renewable energy integration.
- 2026-10-23 [Power Grid Commissions RE Transmission Scheme in Karnataka; +0.7/-0.0]: Power Grid Corporation of India Ltd. has commissioned a transmission scheme specifically for a Renewable Energy Zone (REZ) located in Karnataka. This project is set to become effective on October 23, 2026, indicating the company's ongoing infrastructure development and support for renewable energy integration.
- 2026-10-16 [Successful Bidder for Intra-State Transmission Project in Maharashtra; +0.85/-0.05]: Power Grid Corporation of India Ltd has been declared as the successful bidder to establish an intra-state transmission system in Maharashtra. This project involves the establishment of a new 765/400 KV GIS Pune West Substation and the construction of associated 765KV and 400KV transmission lines within Maharashtra.
- 2026-10-16 [Successful Bidder for Intra-State Transmission Project in Maharashtra; +0.85/-0.05]: Power Grid Corporation of India Ltd has been declared as the successful bidder to establish an intra-state transmission system in Maharashtra. This project involves the establishment of a new 765/400 KV GIS Pune West Substation and the construction of associated 765KV and 400KV transmission lines within Maharashtra.
- ... 11 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Capex and capitalisation** (`capex_capitalisation`, shared; infra / transmission): capex spent and assets capitalised vs the FY guide. row in B: 9,099 Rs cr (Q2 FY27, ok)
- **Project wins (TBCB)** (`project_wins_tbcb`, shared; infra / transmission): projects won in the quarter (cost, count); bid pipeline. row in B: 8,107 Rs cr (H1 FY27, definition_changed)
- **System availability** (`availability`, shared; infra / transmission): availability % vs the incentive threshold. row in B: 99.81% % (H1 FY27, ok)
- **DPU (InvIT)** (`dpu`, shared; infra / transmission): distribution per unit vs guidance. row in B:  as printed (Q2 FY27, not_disclosed)
- **Leverage** (`leverage`, shared; infra / transmission): net debt / EBITDA (LTV for InvIT). row in B:  as printed (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

