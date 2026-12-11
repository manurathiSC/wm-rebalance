# INDIGRID: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**IndiGrid Infrastructure Trust**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/INDIGRID/`.

- **infra** (SCTR_0005): held, start weight 5.32%; sub-sector **transmission** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/INDIGRID.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: INDIGRID
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 (quarter to 30-Sep-26); portfolio at 30-Sep-26", doc_date: unknown}
  - {path: "cycles/2026Q4/stocks/INDIGRID/screener/Q2FY27/transcript_Nov_2026.txt", kind: concall_transcript, period: "Q2 FY27", doc_date: 2026-11-06}
business_type: contracted_cash_flow
template_fit: partly_fits
template_fit_reason: "Transmission (fixed tariff TSA, about 76 per cent of operating AUM (d) 245,635 / 324,959), solar PPAs (about 20 per cent) and BESS take-or-pay contracts (about 4 per cent) are contracted. Transmission could also be labelled regulated_return; contracted_cash_flow is the nearest label for the trust as a whole."
template_fit_source: "deck p.21 (AUM and tariff type by asset; sums are (d)); concall: transcript_Nov_2026.txt p.10 (BESS take-or-pay)"
segments:
  - {name: "Transmission (operating)", what_it_does: "about 8,965 ckms and 25,050 MVA across 18 states and 2 UTs (68 elements); fixed tariff, TSA; CODs from Mar-2012 onward (p.21); availability 99.4 per cent in Q2 FY27", share: "about 76 per cent of operating AUM (d); Q2 FY27 operational revenue is not split by segment in the deck", base: "operating AUM at 30-Sep-26 (Rs 245,635 mn of Rs 324,959 mn, d)", source: "deck p.6, p.11, p.21"}
  - {name: "Solar (operating)", what_it_does: "19 projects in 14 SPVs, 1,501 MWdc / 1,150 MWac in 8 states; PPAs with SECI, NVVN, GUVNL, MPPMCL, UPPCL, TANGEDCO, PSPCL; 25-year tenures; Q2 FY27 generation 562.3 MU at 22 per cent CUF", share: "about 20 per cent of operating AUM (d) 65,606 / 324,959", base: "operating AUM at 30-Sep-26", source: "deck p.11, p.22; concall: transcript_Nov_2026.txt p.5"}
  - {name: "BESS (operating)", what_it_does: "three standalone projects: KBPL Delhi 20 MW / 40 MWh (Apr-25), GBPL Gujarat 180 MW / 360 MWh (Mar-26), RBPL Rajasthan 250 MW / 500 MWh (Oct-26); take-or-pay annuity contracts (mgmt); round-trip efficiency 88.6 per cent", share: "about 4 per cent of operating AUM (d) 13,651 / 324,959", base: "operating AUM at 30-Sep-26", source: "deck p.6, p.21; concall: transcript_Nov_2026.txt p.2, p.10"}
  - {name: "EnerGrid acquisitions signed and under construction", what_it_does: "definitive agreements to buy two transmission assets after commissioning: Shongtong (about 450 ckms, 630 MVA, EV up to Rs 5,300 cr, COD Q4 FY29 per deck) and Luhri (about 104 ckms, 1,050 MVA, EV up to Rs 1,350 cr, COD Q3 FY30 per deck); IPTL and RBPL already commissioned and to be acquired", share: "not_in_this_document (no current revenue or AUM)", base: "EV, not revenue", source: "deck p.6, p.23; concall: transcript_Nov_2026.txt p.3"}
  - {name: "EnerGrid under-construction portfolio", what_it_does: "9 projects: transmission (about 1,225 ckms, about 9,180 MVA) and BESS (SJVN 187.5 MW / 750 MWh; NVVN 125 MW / 500 MWh; about 1.25 GWh in total); proposed acquisition EV about Rs 12,310 cr in total", share: "not_in_this_document", base: "proposed EV, not revenue", source: "deck p.23; concall: transcript_Nov_2026.txt p.11"}
  - {name: "EnerGrid pipeline (greenfield, not yet owned)", what_it_does: "about 2.5 GW of projects in development across the IndiGrid and EnerGrid group; mgmt plans to add about Rs 2,000 cr of assets from the EnerGrid pipeline in FY27", share: "n/a", base: "n/a", source: "deck p.4, p.18; concall: transcript_Nov_2026.txt p.3, p.7"}
  - {name: "Bid pipeline (not owned)", what_it_does: "active transmission and BESS bids about Rs 1,24,644 cr (incl. about Rs 92,594 cr bid pipeline); mgmt has stopped bidding on aggressive utility-scale BESS and targets 12-13 per cent IRR on BESS", share: "n/a", base: "n/a", source: "deck p.10; concall: transcript_Nov_2026.txt p.4, p.9, p.10"}
  - {name: "Investment manager (IndiGrid Investment Managers Ltd, IIML)", what_it_does: "manages the trust; shown at 100 per cent on the deck's structure chart (ownership of IIML otherwise not stated); fee income not in pack", share: "not_in_this_document", base: "n/a", source: "deck p.24"}
company_leads_with:
  - {fact: "Q2 FY27 reported revenue Rs 1,315 cr, +59.0% YoY (Q2 FY26 Rs 827 cr); the growth comes from acquisitions over the past year (mgmt)", period: "Q2 FY27", base: "trust, reported", source: "deck p.13; concall: transcript_Nov_2026.txt p.5-6"}
  - {fact: "Of reported revenue Rs 1,315 cr, operational revenue Rs 872 cr (+8.4% YoY) and service concession accounting contribution Rs 443 cr (d 34 per cent of the total); operational EBITDA Rs 782 cr (+7.9%), margin 85.4 per cent", period: "Q2 FY27", base: "trust", source: "deck p.6, p.13"}
  - {fact: "Q2 FY27 DPU Rs 4.12, +3.0% YoY (Q2 FY26 Rs 4.00); FY27 DPU guidance Rs 16.48 kept", period: "Q2 FY27 / FY27", base: "unit", source: "deck p.6, p.13, p.14"}
  - {fact: "Q2 FY27 NDCF generated Rs 380 cr, +4.7% YoY (Q2 FY26 Rs 363 cr); NDCF at SPV level Rs 810 cr", period: "Q2 FY27", base: "trust / SPV", source: "deck p.13, p.15; concall: transcript_Nov_2026.txt p.6"}
  - {fact: "AUM Rs 33,667 cr (independent valuation, 30-Sep-26); net debt to AUM 60.4 per cent; cost of debt 7.46 per cent; 86 per cent of Rs 215 bn gross borrowing fixed-rate; EBITDA to interest 1.99x", period: "30-Sep-26", base: "trust", source: "deck p.6, p.16; concall: transcript_Nov_2026.txt p.6-7"}
  - {fact: "NAV per unit Rs 138.5 at Q2 FY27 vs Rs 148.4 at Q2 FY26, -6.7 per cent YoY (d); mgmt puts about 50 per cent of the fall on the risk-free rate increase and 25-30 per cent on the SPV tax-rate change (analyst cites 6.8 to 7.2 per cent for the risk-free rate)", period: "Q2 FY27 vs Q2 FY26", base: "trust, valuation", source: "deck p.14; concall: transcript_Nov_2026.txt p.6, p.8"}
  - {fact: "Transmission collections 103 per cent (Q2 FY26 108 per cent); solar collections 94 per cent (89 per cent); transmission DSO 37 days (35 days Sep-25)", period: "Q2 FY27", base: "trust, by segment", source: "deck p.13; concall: transcript_Nov_2026.txt p.6"}
kpis:
  - {id: dpu, name_in_document: "DPU (Rs per unit)", unit: "Rs per unit", disclosed: yes, where: "deck p.6, p.13, p.14", kind: own, latest: {value: 4.12, period: "Q2 FY27", base: unit, source: "deck p.13"}}
  - {id: reported_revenue, name_in_document: "Reported Revenue", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.13", kind: own, latest: {value: 1315, period: "Q2 FY27", base: trust, source: "deck p.13"}}
  - {id: operational_revenue, name_in_document: "Operational Revenue", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.13", kind: own, latest: {value: 872, period: "Q2 FY27", base: trust, source: "deck p.13"}}
  - {id: operational_ebitda_margin, name_in_document: "operational EBITDA margin", unit: "%", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 85.4, period: "Q2 FY27", base: trust, source: "deck p.6"}}
  - {id: ndcf_generated, name_in_document: "NDCF Generated", unit: "Rs cr", disclosed: yes, where: "deck p.13, p.15", kind: own, latest: {value: 380, period: "Q2 FY27", base: trust, source: "deck p.13"}}
  - {id: net_debt_to_aum, name_in_document: "Net Debt/AUM", unit: "%", disclosed: yes, where: "deck p.6, p.16", kind: own, latest: {value: 60.4, period: "30-Sep-26", base: trust, source: "deck p.16"}}
  - {id: avg_cost_of_debt, name_in_document: "Average Cost of Debt", unit: "%", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 7.46, period: "30-Sep-26", base: trust, source: "deck p.16"}}
  - {id: ebitda_to_interest, name_in_document: "EBITDA/Interest", unit: "x", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 1.99, period: "Q2 FY27", base: trust, source: "deck p.16"}}
  - {id: nav_per_unit, name_in_document: "NAV per Unit (Rs)", unit: "Rs per unit", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 138.5, period: "30-Sep-26", base: trust, source: "deck p.14"}}
  - {id: units_outstanding, name_in_document: "Outstanding Units (Cr)", unit: "crore units", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 95.26, period: "Q2 FY27", base: trust, source: "deck p.14"}}
  - {id: transmission_availability, name_in_document: "Weighted average transmission availability (revenue basis)", unit: "%", disclosed: yes, where: "deck p.6, p.11", kind: own, latest: {value: 99.37, period: "Q2 FY27", base: transmission, source: "deck p.11"}}
  - {id: solar_cuf, name_in_document: "CUF", unit: "%", disclosed: yes, where: "deck p.6, p.11", kind: own, latest: {value: 22, period: "Q2 FY27", base: solar, source: "deck p.11"}}
  - {id: bess_rte, name_in_document: "Round Trip Efficiency (RTE)", unit: "%", disclosed: yes, where: "deck p.6, p.11", kind: own, latest: {value: 88.56, period: "Q2 FY27", base: BESS, source: "deck p.11"}}
  - {id: collections_transmission, name_in_document: "Collections (transmission)", unit: "%", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 103, period: "Q2 FY27", base: transmission, source: "deck p.13"}}
guidance:
  - {item: "DPU FY27", status: given, value: "Rs 16.48 per unit for FY27; mgmt says it is most likely to stay at least Rs 16.48", source: "deck p.6, p.14, p.18; concall: transcript_Nov_2026.txt p.12"}
  - {item: "DPU FY28 and beyond", status: none_stated_by_company, value: "no decision until the Q4 board meeting; mgmt aims to raise DPU over time but gives no five-year guidance", source: "concall: transcript_Nov_2026.txt p.11-13"}
  - {item: "Acquisitions FY27", status: given, value: "add about Rs 2,000 cr of assets from the EnerGrid pipeline during FY27", source: "deck p.18; concall: transcript_Nov_2026.txt p.7"}
  - {item: "EnerGrid signed projects", status: given, value: "about Rs 12,000 cr of EnerGrid projects under agreements, to be acquired over 3-4 years, not in current NAV (mgmt)", source: "concall: transcript_Nov_2026.txt p.11; deck p.23"}
  - {item: "Leverage ceiling and capital raising", status: given, value: "leverage cap 70 per cent (deck vision page); mgmt goes to market for capital at 64-65 per cent net debt/AUM; no capital raise planned now", source: "deck p.3; concall: transcript_Nov_2026.txt p.8"}
  - {item: "Shongtong and Luhri commissioning", status: given, value: "Shongtong COD Q4 FY29; Luhri COD Q3 FY30", source: "deck p.6"}
  - {item: "GPTL Sohna substation ICT replacement", status: given, value: "full operations expected by May 2027; insurance claim filed; cost in latest valuation", source: "deck p.11; concall: transcript_Nov_2026.txt p.4"}
  - {item: "Availability target", status: given, value: "sustain 99.5 per cent or more across operating transmission", source: "deck p.18; concall: transcript_Nov_2026.txt p.11"}
  - {item: "Return threshold on BESS", status: given, value: "12-13 per cent IRR target on BESS (mgmt); recent projects above that", source: "concall: transcript_Nov_2026.txt p.10"}
  - {item: "Capex plan (augmentation and greenfield)", status: not_in_this_document, value: null, source: "deck p.18 (execution of augmentation and greenfield named, no amount); concall read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [distribution_yield_dpu, nav_per_unit]
  cross_check: [ev_ebitda_ttm, remaining_concession_life]
  not_used: ["pe_ltm (depreciation distorts; cash is distributed)", "pb on workbook equity (trust book value is not a valuation base; NAV is)"]
  reason: "An InvIT pays out cash flow, so distribution per unit against the 10-year G-sec and the price against NAV per unit are the measures; EV/EBITDA and concession life support."
  follows: "infra/transmission note section 4 (InvIT branch)"
  needs_input: ["distribution_yield_dpu: not computed by code; DPU in the deck (p.14, p.15) but unit market price not in pack; screener dividend_yield only counts the dividend part", "nav_per_unit: NAV in profile (deck p.14) but not computed by code; unit price not in pack", "ev_ebitda_ttm: status not_found (no DB net debt for trusts); gross borrowings and cash are in the deck (p.16)", "remaining_concession_life: not in valuation_inputs", "10-year G-sec reference yield: not in profile"]
valuation_inputs:
  - {fact: "Units outstanding 95.26 crore at Q2 FY27 (83.45 crore a year earlier), after a fundraise earlier this year (mgmt)", share_count: "95.26 cr (Q2 FY27); 83.45 cr (Q2 FY26)", source: "deck p.14; concall: transcript_Nov_2026.txt p.6"}
  - {fact: "NAV Rs 138.5 per unit at Q2 FY27 (independent valuation); Rs 148.4 at Q2 FY26", share_count: "NAV basis: valuation report (not in pack)", source: "deck p.14, p.4"}
  - {fact: "AUM Rs 33,667 cr at 30-Sep-26 (independent valuation); operating AUM about Rs 324,959 mn (d sum of deck p.21 and p.22 operating tables)", base: "trust, valuation", source: "deck p.4, p.21, p.22"}
  - {fact: "Gross borrowings about Rs 215 bn (69 per cent NCDs, 31 per cent term loans and ECB); cash balance Rs 15.68 bn; FY27 refinancing Rs 8.5 bn", balance_sheet_date: "30-Sep-26", base: trust, source: "deck p.16; concall: transcript_Nov_2026.txt p.6-7"}
  - {fact: "Net debt to AUM 60.4 per cent (equity raised at 64-65 per cent per mgmt)", balance_sheet_date: "30-Sep-26", base: trust, source: "deck p.6; concall: transcript_Nov_2026.txt p.8"}
  - {fact: "Q2 FY27 operational revenue Rs 872 cr, operational EBITDA Rs 782 cr; reported EBITDA Rs 858 cr (Q2 FY26 Rs 725 cr)", period: "Q2 FY27", base: trust, source: "deck p.6, p.13"}
  - {fact: "NDCF at SPV Rs 810 cr; NDCF generated at trust level Rs 380 cr; distribution Rs 392 cr (waterfall) vs about Rs 396 cr (distribution table); NDCF reserve balance about Rs 510 cr", period: "Q2 FY27", base: trust, source: "deck p.14, p.15"}
  - {fact: "Distributions since listing Rs 125.56 per unit, Rs 8,433 cr including Q2 FY27", base: trust, source: "deck p.14"}
  - {fact: "EV of signed EnerGrid transmission acquisitions: Shongtong up to Rs 5,300 cr; Luhri up to Rs 1,350 cr; cumulative up to about Rs 6,650 cr", source: "deck p.6; concall: transcript_Nov_2026.txt p.3"}
  - {fact: "EnerGrid under-construction portfolio proposed acquisition EV about Rs 12,310 cr (single total in deck, Rs 1,23,100 mn)", source: "deck p.23"}
  - {fact: "Total return since listing 203 per cent (13 per cent annualised); beta 0.09 vs NSE 500 (sponsor-supplied Bloomberg data)", source: "deck p.17"}
  - {fact: "Market price of the unit, market capitalisation and traded yield: not in pack", source: "gap"}
  - {fact: "Investment manager fee and sponsor fee terms: not in pack", source: "gap"}
break_signals:
  - {signal: "Q2 FY27 DPU has no dividend component: interest Rs 3.1878 and capital repayment Rs 0.9322 (total Rs 4.12); Q2 FY26 had dividend Rs 0.0907 and capital repayment Rs 0.7465", source: "deck p.14"}
  - {signal: "NAV down 6.7 per cent YoY (Rs 148.4 at Q2 FY26 to Rs 138.5 at Q2 FY27); mgmt calls the fall non-cash valuation movement, not NAV growth", source: "deck p.14; concall: transcript_Nov_2026.txt p.8, p.11"}
  - {signal: "Q2 FY27 NDCF distributed Rs 392 cr vs NDCF generated Rs 380 cr; Rs 12 cr taken from reserves, leaving about Rs 510 cr (about 1.5 quarters of distribution)", source: "deck p.15; concall: transcript_Nov_2026.txt p.6"}
  - {signal: "Net debt to AUM 60.4 per cent; mgmt says it goes to market for capital at 64-65 per cent and has no plan to do so now; EBITDA to interest 1.99x", source: "deck p.16; concall: transcript_Nov_2026.txt p.8"}
  - {signal: "Mgmt does not track PAT; PAT has fallen as acquisition interest comes before the acquired EBITDA (mgmt)", source: "concall: transcript_Nov_2026.txt p.12-13"}
  - {signal: "Transmission collections fell to 103 per cent from 108 per cent YoY; transmission DSO 37 days vs 35 days", source: "deck p.13"}
  - {signal: "Reported revenue includes Rs 443 cr of service concession accounting contribution (34 per cent of Q2 FY27 reported revenue); the deck does not explain the line", source: "deck p.13"}
  - {signal: "GPTL Sohna substation fire (8-Aug-26) impaired ICTs; GPTL availability 95.32 per cent; full operations by May 2027", source: "deck p.11, p.21; concall: transcript_Nov_2026.txt p.4-5"}
  - {signal: "Competition on BESS bids: mgmt has stopped bidding on aggressive utility-scale BESS; more competition in the sector (mgmt)", source: "concall: transcript_Nov_2026.txt p.9, p.14"}
web_facts: []
flags: []
```

## B. KPI values for INDIGRID (`cycles/2026Q4/data/kpi/kpi_values.csv`, 41 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1315 | 827 (Q2 FY26) | 1087 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 814 | 714 (Q2 FY26) | 870 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 62 | 86 (Q2 FY26) | 80 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 70 | 37 (Q2 FY26) | 64 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 431 | 425 (Q2 FY26) | 396 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 306 | 291 (Q2 FY26) | 301 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 146 | 35 (Q2 FY26) | 238 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 79 | 39 (Q2 FY26) | 246 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 0.79 | 0.52 (Q2 FY26) | 2.55 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM |  |  |  |  | Rs |  | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c |  | code | not_found | ticker not in DB freeze |
| code_net_income_ltm |  | LTM |  |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | not_found | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 1.1133 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| dpu | yes | Q2 FY27 | 4.12 | 4.00 (Q2 FY26; p.13) | not disclosed |  | Rs per unit | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | extract | ok | Q1 FY27 DPU not printed in deck or concall |
| reported_revenue |  | Q2 FY27 | 1,315 | 827 (Q2 FY26; p.13) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | extract | ok | Q1 FY27 not printed |
| operational_revenue |  | Q2 FY27 | 872 | 805 (Q2 FY26; p.13) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | extract | ok | py from revenue bar label on chart; Q1 FY27 not printed |
| operational_ebitda_margin |  | Q2 FY27 | 85.4% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | extract | ok | Year-ago margin not printed |
| ndcf_generated |  | Q2 FY27 | 380 | 363 (Q2 FY26; p.13) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | extract | ok | Q1 FY27 not printed |
| net_debt_to_aum |  | 30-Sep-26 | 60.4% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | extract | ok | Only 30-Sep-26 printed; searched deck and concall |
| avg_cost_of_debt |  | 30-Sep-26 | 7.46% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11 | extract | ok | Only 30-Sep-26 printed; searched deck and concall |
| ebitda_to_interest |  | Q2 FY27 | 1.99 | not disclosed | not disclosed |  | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11 | extract | ok | Only Q2 FY27 printed |
| nav_per_unit |  | 30-Sep-26 | 138.5 | ~148.4 (Q2 FY26; p.14) | not disclosed | not disclosed | Rs per unit | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11 | extract | ok | Q1 FY27 NAV not printed; searched deck and concall |
| units_outstanding |  | Q2 FY27 | 95.26 | 83.45 (Q2 FY26; p.14) | not disclosed | not disclosed | crore units | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11 | extract | ok | Q1 FY27 not printed; searched deck and concall |
| transmission_availability |  | Q2 FY27 | 99.37% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | p.6 prints 99.4% (rounded); Year-ago availability not printed |
| solar_cuf |  | Q2 FY27 | 22% | 20.9% (Q2 FY26; p.11) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | Q2 FY27 column on p.11; p.6 prints 20.9%, which is the Q2 FY26 column on p.11; py from Key Indicators table (CUF/Plant Availability); Q1 FY2 |
| bess_rte |  | Q2 FY27 | 88.56% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | p.6 prints 88.6% (rounded); Only Q2 FY27 printed; searched deck and concall |
| collections_transmission |  | Q2 FY27 | 103% | 108% (Q2 FY26; p.13) | 95% (Q1 FY27; p.13) |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | extract | ok | py from slide text; pq from collections chart label by position |
| capex_capitalisation | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-11 | extract | not_disclosed | searched deck and concall |
| project_wins_tbcb | yes | Q2 FY27 | 1,24,644 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | extract | ok | active bids worth (pipeline), not projects won in the quarter; Active bids shown for Q2 FY27 only; searched deck and concall |
| availability | yes | Q2 FY27 | 99.37% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok | same figure as K11 (transmission revenue-basis availability); Year-ago availability not printed |
| leverage | yes | Q2 FY27 | 60.4% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | extract | ok | Net Debt/AUM as printed; no net debt/EBITDA printed; Only 30-Sep-26 printed; searched deck and concall |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_dpu_fy27 | Rs 16.48 per unit (annual DPU guidance) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11 | ok |  |
| guidance_dpu_fy28_and_beyond | Will it remain INR16.48? Yes, most likely it will remain at least INR16.48. | next year | screener/Q2FY27/transcript_Nov_2026.txt: p.12 | 2026-11 | ok | profile said none stated; FY28 implied by next year; any increase decided at Q4 board |
| guidance_acquisitions_fy27 | Add assets worth INR 2,000 crore from EnerGrid's identified pipeline during the fiscal | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11 | ok |  |
| guidance_energrid_signed_projects | INR12,000 crores of projects EnerGrid is executing, for which we have signed agreements | next three, four years | screener/Q2FY27/transcript_Nov_2026.txt: p.11 | 2026-11 | ok |  |
| guidance_leverage_ceiling_and_capital_raising | Cap on leverage at 70% | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.3 | 2026-11 | ok | concall p.8: capital raised typically at 64%-65% leverage; no plan to raise now |
| guidance_shongtong_and_luhri_commissioning | Shongtong COD expected in Q4 FY29; Luhri COD expected in Q3 FY30 | Q4 FY29; Q3 FY30 | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | ok |  |
| guidance_gptl_sohna_substation_ict_replacement | ICT being replaced; full operations expected by May, 2027 | May, 2027 | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | ok |  |
| guidance_availability_target | Sustain 99.5%+ availability across the operational portfolio | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11 | ok |  |
| guidance_return_threshold_on_bess | We would like to still make 12%-13% IRR on battery project. | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.10 | 2026-11 | ok |  |
| guidance_capex_plan_augmentation_and_greenfield | Execution of augmentation work in existing assets as well as all the greenfield under-construction projects | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11 | ok | no amount printed |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['distribution_yield_dpu', 'nav_per_unit']; cross-check: ['ev_ebitda_ttm', 'remaining_concession_life']; not used: ['pe_ltm (depreciation distorts; cash is distributed)', 'pb on workbook equity (trust book value is not a valuation base; NAV is)']
- reason: An InvIT pays out cash flow, so distribution per unit against the 10-year G-sec and the price against NAV per unit are the measures; EV/EBITDA and concession life support.; follows: infra/transmission note section 4 (InvIT branch); needs input: ['distribution_yield_dpu: not computed by code; DPU in the deck (p.14, p.15) but unit market price not in pack; screener dividend_yield only counts the dividend part', 'nav_per_unit: NAV in profile (deck p.14) but not computed by code; unit price not in pack', 'ev_ebitda_ttm: status not_found (no DB net debt for trusts); gross borrowings and cash are in the deck (p.16)', 'remaining_concession_life: not in valuation_inputs', '10-year G-sec reference yield: not in profile']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 18663.0 | Rs cr | ok | screener | stocks/INDIGRID/screener/page.html top ratios Market Cap | 2026-12-09 |  |
| net_debt_cr |  | Rs cr | not_found |  | stock_master.csv net_debt_flag |  | no rebal_data_bank row |
| ebitda_ttm_cr | 3336.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/INDIGRID/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr |  | Rs cr | not_found |  | derived |  | no net debt (no rebal_data_bank row) |
| ev_ebitda_ttm |  | x | not_found |  | derived |  | no net debt (no rebal_data_bank row) |
| pe_ltm | 31.2 | x | ok | screener | stocks/INDIGRID/screener/page.html top ratios Stock P/E | 2026-12-09 | screener basis, not the workbook |
| pe_on_5y_avg_eps |  | x | not_found |  | stock_master.csv eps_fy22_26 |  | no rebal_data_bank row |
| ltm_vs_5y_avg_eps |  | x | not_found |  | stock_master.csv eps_fy22_26 |  | no rebal_data_bank row |
| pb | 2.78 | x | ok | screener | stocks/INDIGRID/screener/page.html top ratios Current Price / Book Val | 2026-12-09 | screener basis, not the workbook |
| dividend_yield | 6.85 | % | ok | screener | stocks/INDIGRID/screener/page.html top ratios Dividend Yield | 2026-12-09 | screener counts only the dividend part of REIT/InvIT distributions; may understate: check distribution per unit in the d |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 448; GICS ; last results .

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 |  |  |  |  |  |  |  |  |  |
| 2023 |  |  |  |  |  |  |  |  |  |
| 2024 |  |  |  |  |  |  |  |  |  |
| 2025 |  |  |  |  |  |  |  |  |  |
| 2026 |  |  |  |  |  |  |  |  |  |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income ; 1y / 3y TTM NI CAGR  / ; quality comment: none
- Net debt: blank: not in rebal_data_bank (trusts are not covered). Trust: IR numbers: use the IR databook's net debt / LTV with its date.
- P/B ; P/E ; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close ; change 1m / 3m / 6m / 1y % / % / % / %; distance from 52-week high %
- Shareholding 2026-11-20 vs 2026-08-31: promoter 1.11% (0.00 pp), MF 4.27% (-0.23 pp), FII 23.92% (-2.69 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG , value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 98.3051 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.7713 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 1.9102 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 4.2723 | >= 2.5 |
| default probability (SDP) | n/a | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],     . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],  sdp_smlcap [cutoff: 0.2, got: nan],   roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 12.965 cr/day; % days 98.3051; one-mil % 0.7713; max 1.9102.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/INDIGRID/quarterly.csv` <- https://www.screener.in/company/INDIGRID/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 836.0 | 17.0 | 759.0 | 91.0 | 4.0 | 103.0 | 99.0 | 1.22 |
| Dec 2024 | 772.0 | -1.0 | 692.0 | 90.0 | 32.0 | 75.0 | 58.0 | 0.66 |
| Mar 2025 | 874.0 | 8.0 | 710.0 | 81.0 | 46.0 | 120.0 | 117.0 | 1.36 |
| Jun 2025 | 840.0 | 1.0 | 696.0 | 83.0 | 33.0 | 74.0 | 75.0 | 0.87 |
| Sep 2025 | 827.0 | -1.0 | 714.0 | 86.0 | 37.0 | 35.0 | 39.0 | 0.52 |
| Dec 2025 | 862.0 | 12.0 | 763.0 | 88.0 | 46.0 | 110.0 | 100.0 | 1.12 |
| Mar 2026 | 2240.0 | 156.0 | 889.0 | 40.0 | 67.0 | 230.0 | 185.0 | 1.91 |
| Jun 2026 | 1087.0 | 29.0 | 870.0 | 80.0 | 64.0 | 238.0 | 246.0 | 2.55 |
| Sep 2026 | 1315.0 | 59.0 | 814.0 | 62.0 | 70.0 | 146.0 | 79.0 | 0.79 |

## 3. Return since the last rebalance

- infra: -6.1% (2026-09-16 -> 2026-12-03); vs benchmark -12.8 pp; contribution -0.32 pp; sub-sector -9.2 pp; stock-specific -3.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/INDIGRID/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/INDIGRID/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: Q2 FY27 x7, second quarter x2). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.0** (previous 8.5 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for INDIGRID in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for INDIGRID in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for INDIGRID

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for INDIGRID

**NPS (news positives): 8** (previous 7)
- Acquisition: IndiGrid agreed to acquire 100% of Shongtong Power Transmission Ltd from Enerica ReGrid Infra for an enterprise value up to USD 562.41 million (news dated 2026-09-10); company-specific, sizeable inorganic expansion aligned with its transmission InvIT model (margin ≈ +0.7).
- Operational milestone: Rajasthan BESS project achieved COD on 2026-10-27 (articles dated 2026-10-28); now operational and expected to contribute to asset base and revenue streams (margins ≈ +0.85 and +0.8; duplicate reports of the same event).

**NNS (news negatives): 8** (previous 10)
- Administrative setback: Withdrawal of the proposed amalgamation scheme among SPVs reported on 2026-10-29; one article carries a negative margin of −0.20 and cites no reasons, indicating a minor, company-specific negative without operational impact.
- No enforcement action, fraud/accounting allegation, or default/bankruptcy reported in the window; another version of the withdrawal item is neutral and reflects the same underlying event, reinforcing that the negative is limited and non-recurring (no auto-caps triggered).

## 6. Broker reports (S3 `aiBrokerReport_output/INDIGRID/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-29 [Withdrawal of SPV Amalgamation Scheme; +0.1/-0.1]: IndiGrid Infrastructure Trust has officially withdrawn its previously proposed scheme of amalgamation among its Special Purpose Vehicles (SPVs). The announcement is a brief factual update regarding this corporate action.
- 2026-10-28 [Rajasthan BESS Project COD; +0.9/-0.05]: IndiGrid Infrastructure Trust's Battery Energy Storage System (BESS) project in Rajasthan has successfully achieved its Commercial Operation Date (COD) on October 27, 2026. This milestone indicates the project's readiness to commence operations and contribute to the trust's asset base and future revenue streams.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Capex and capitalisation** (`capex_capitalisation`, shared; infra / transmission): capex spent and assets capitalised vs the FY guide. row in B:   (Q2 FY27, not_disclosed)
- **Project wins (TBCB)** (`project_wins_tbcb`, shared; infra / transmission): projects won in the quarter (cost, count); bid pipeline. row in B: 1,24,644 Rs cr (Q2 FY27, ok)
- **System availability** (`availability`, shared; infra / transmission): availability % vs the incentive threshold. row in B: 99.37% % (Q2 FY27, ok)
- **DPU (InvIT)** (`dpu`, shared; infra / transmission): distribution per unit vs guidance. row in B: 4.12 Rs per unit (Q2 FY27, ok)
- **Leverage** (`leverage`, shared; infra / transmission): net debt / EBITDA (LTV for InvIT). row in B: 60.4% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

