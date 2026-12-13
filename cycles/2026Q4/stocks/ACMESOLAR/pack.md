# ACMESOLAR: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**ACME Solar Holdings Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ACMESOLAR/`.

- **infra** (SCTR_0005): universe; sub-sector **renewable_ipp** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ACMESOLAR.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ACMESOLAR
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (quarter and half-year ended 30 Sep 2026); file name says Nov, cover letter dated 28 Oct 2026", doc_date: 2026-10-28}
  - {path: "cycles/2026Q4/stocks/ACMESOLAR/concall/Q2FY27/OverallSummary_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/ACMESOLAR/concall/Q2FY27/Pos_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/ACMESOLAR/concall/Q2FY27/Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/ACMESOLAR/concall/Q2FY27/Plan_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json", kind: concall_summary, period: "Q2 FY27 (file empty after the 'planned_actions:' key in the pack; nothing read)", doc_date: 2026-11-04}
business_type: contracted_cash_flow
template_fit: partly_fits
template_fit_reason: "Long-term solar, wind and FDRE PPAs (25-year, fixed tariff) fit the template; short-term BESS peak-power contracts (Rs 1,600+ cr FY27 lock-in) and the in-house EPC business (standalone Q2 EPC revenue Rs 3,313 cr) do not."
template_fit_source: "deck p.5, p.7, p.26, p.33"
segments:
  - {name: "Operational RE portfolio (solar, wind; PPA-based)", what_it_does: "Solar and wind assets selling power under 25-year PPAs; 2,990 MW operational incl. 150 MW wind", share: "35.7% of 8,370 MW total portfolio (d: 2,990 / 8,370); 37% solar, 2% wind on the p.26 chart", base: "MW, 30 Sep 2026", source: "deck p.26, p.28-29 (d: 590 + 2,400 = 2,990 MW), p.10 (wind 150 MW)"}
  - {name: "Partially commissioned projects (within the RE portfolio)", what_it_does: "Projects online in part (solar plus BESS), some still under installation", share: "22.9% of total portfolio (d: 1,920 / 8,370)", base: "MW, 30 Sep 2026", source: "deck p.22, p.26"}
  - {name: "Under-construction FDRE, hybrid and solar projects with PPAs (within the RE portfolio)", what_it_does: "FDRE and hybrid projects with signed PPAs, with BESS co-located; tariff INR 3.3-6.7/kWh", share: "4,310 MW PPA-signed (within 5,380 MW UC contracted); 3,460 MW under construction", base: "MW, 30 Sep 2026", source: "deck p.5, p.7, p.26, p.30 (d: 4,310 + 1,070 = 5,380; 5,380 - 1,920 = 3,460)"}
  - {name: "Under-construction LOA-awarded projects (within the RE portfolio)", what_it_does: "Hybrid, solar and FDRE projects with LOA, PPA not yet signed", share: "1,070 MW (d)", base: "MW", source: "deck p.31"}
  - {name: "BESS (battery storage), short-term peak-power and RTC contracts", what_it_does: "About 5.2 GWh commissioned (2nd largest in India); sells peak power under short-term contracts; ~17 GWh BESS with PPA-signed projects; ~19 GWh contracted with suppliers", share: "Q2 FY27 BESS sale of power Rs 324 cr = 32% of Q2 total income Rs 1,007 cr (d); H1 Rs 550 cr", base: "quarterly and half-year, consolidated; BESS line only", source: "deck p.5, p.7, p.21 (BESS table; cost of power Rs 70 cr Q2)"}
  - {name: "In-house EPC business (standalone)", what_it_does: "EPC construction of the group's own projects; in-house O&M also listed as a capability", share: "standalone Q2 FY27 EPC revenue Rs 3,313 cr; not comparable with consolidated", base: "standalone, quarterly", source: "deck p.33 (table headed standalone EPC), p.25 (in-house EPC and O&M)"}
  - {name: "Floating solar (adjacent opportunity)", what_it_does: "Named as a new opportunity under the PM Surya Sarovar Yojana (5,000 MW floating solar with 2-hour storage); no ACME project named", share: "not_in_this_document", base: "n/a", source: "deck p.9"}
  - {name: "Green hydrogen and data-centre power (adjacent; target use)", what_it_does: "Named as target uses for 15 GW RE capacity by 2030; no project or revenue given", share: "not_in_this_document", base: "n/a", source: "deck p.5"}
company_leads_with:
  - {fact: "Q2 FY27 PAT Rs 269 cr, +133.5% YoY; total income (incl. other income) Rs 1,007 cr, +67.5%; the Q2 FY26 base includes a Rs 55 cr non-recurring hedging gain in other income", period: "Q2 FY27 vs Q2 FY26", base: consolidated, source: "deck p.5, p.13; deck p.34 (hedging gain note)"}
  - {fact: "Revenue from operations Rs 887 cr in Q2 FY27 vs Rs 468 cr in Q2 FY26 (d: +89.5%); other income Rs 120 cr vs Rs 134 cr", period: "Q2 FY27 vs Q2 FY26", base: consolidated (table basis caveat), source: "deck p.33 (table 1; d: 887 / 468 = 1.895); deck p.34"}
  - {fact: "Long-term targets raised: 2030 storage 25 GWh to 50 GWh (+100%) and RE generation 10 GW to 15 GW (+50%); new 2032 target 20 GW and 70 GWh", period: "2030, 2032", base: "portfolio (operational, partially commissioned and under construction)", source: "deck p.23; deck p.5 (2030 RE target)"}
  - {fact: "FY27 BESS commissioning target raised from 10 GWh to 12+ GWh (+20%); about 5.2 GWh already commissioned against an initial 5 GWh half-year target", period: "FY27 (target); to date (actual)", base: "portfolio, as per current configuration and subject to optimisation", source: "deck p.5, p.7, p.23"}
  - {fact: "Short-term BESS revenue lock-in: Rs 1,600+ cr for partial FY27 BESS capacity and Rs 1,500+ cr for partial FY28 capacity; BESS sale of power Rs 324 cr in Q2 FY27 and Rs 550 cr in H1 FY27", period: "FY27, FY28 (lock-in); Q2 and H1 FY27 (actual)", base: "consolidated", source: "deck p.5, p.7, p.21"}
  - {fact: "Full FY27 FDRE or hybrid commissioning now expected at about 1.5 GW, which could slip by a quarter, because of transmission and GNA delays", period: "FY27", base: "FDRE and hybrid projects; no prior figure in the pack", source: "concall: OverallSummary_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.txt (summary paragraph); concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (grid connectivity and GNA bullet)"}
  - {fact: "PPA-signed capacity 7.3 GW, 87% of the 8,370 MW portfolio; 430 MW of new FDRE PPAs signed in Q2 FY27 (4,310 MW UC contracted PPA-signed)", period: "as at deck date (28 Oct 2026); Q2 FY27", base: "MW", source: "deck p.5, p.26 (d: 7,300 / 8,370 = 87%)"}
kpis:
  - {id: total_income_q, name_in_document: "Total Revenue (incl. other income)", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.13, p.33", kind: own, latest: {value: 1007, period: "Q2 FY27", base: consolidated, source: "deck p.13"}}
  - {id: revenue_from_ops_q, name_in_document: "Revenue from operations", unit: "Rs cr", disclosed: yes, where: "deck p.33 (table basis caveat)", kind: own, latest: {value: 887, period: "Q2 FY27", base: consolidated, source: "deck p.33"}}
  - {id: ebitda_q, name_in_document: "EBITDA (incl. other income)", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.13, p.33", kind: own, latest: {value: 874, period: "Q2 FY27", base: consolidated, source: "deck p.13"}}
  - {id: ebitda_margin_blended, name_in_document: "Blended EBITDA margin", unit: "%", disclosed: yes, where: "deck p.13, p.14", kind: own, latest: {value: 86.7, period: "Q2 FY27", base: consolidated, source: "deck p.13 (EBITDA includes other income: deck p.5 footnote)"}}
  - {id: pat_q, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.13, p.14", kind: own, latest: {value: 269, period: "Q2 FY27", base: consolidated, source: "deck p.13"}}
  - {id: cash_pat_q, name_in_document: "Cash PAT", unit: "Rs cr", disclosed: yes, where: "deck p.13, p.14", kind: own, latest: {value: 441, period: "Q2 FY27", base: consolidated, source: "deck p.13 (d: PAT 269 + D&A 172 = 441)"}}
  - {id: generation_q, name_in_document: "Generation", unit: "mn units", disclosed: yes, where: "deck p.10, p.11", kind: own, latest: {value: 1840, period: "Q2 FY27", base: "portfolio", source: "deck p.10"}}
  - {id: cuf_q, name_in_document: "Capacity Utilization Factor (CUF)", unit: "%", disclosed: yes, where: "deck p.10, p.11", kind: own, latest: {value: 27.8, period: "Q2 FY27", base: "portfolio", source: "deck p.10 (H1 FY27: 29.4%, deck p.11)"}}
  - {id: bess_commissioned, name_in_document: "Commissioned BESS capacity", unit: "GWh", disclosed: yes, where: "deck p.5, p.7, p.21", kind: own, latest: {value: 5.2, period: "to date (after 30 Sep 2026)", base: portfolio, source: "deck p.5 (p.7: 5.24 GWh)"}}
  - {id: net_debt, name_in_document: "Net Debt", unit: "Rs cr", disclosed: yes, where: "deck p.15, p.16", kind: own, latest: {value: 15945, period: "Q2 FY27 (30 Sep 2026)", base: consolidated, source: "deck p.16 (operational 10,662 + CWIP 5,283)"}}
  - {id: net_debt_to_ttm_ebitda_operational, name_in_document: "Net Debt to TTM EBITDA (operational)", unit: "x", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 3.6, period: "Q2 FY27", base: "operational projects", source: "deck p.16 (d: 10,662 / 2,904 = 3.7; deck shows 3.6x)"}}
  - {id: dso_billed, name_in_document: "DSO (as billed, excl. BESS)", unit: "days", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 13, period: "Q2 FY27", base: "excl. BESS; 29 days incl. BESS", source: "deck p.17"}}
  - {id: wacd_operational, name_in_document: "Weighted average cost of debt (fully operational projects)", unit: "%", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 8.4, period: "Q2 FY27", base: "fully operational projects", source: "deck p.8"}}
guidance:
  - {item: "FY27 BESS commissioning", status: given, value: "12+ GWh (from 10 GWh)", perimeter: "portfolio BESS, as per current configuration, subject to optimisation", source: "deck p.5, p.23"}
  - {item: "2030 RE generation and storage target", status: given, value: "15 GW RE (from 10 GW) and 50 GWh storage (from 25 GWh)", perimeter: "portfolio (operational, partially commissioned and UC); subject to external factors", source: "deck p.23"}
  - {item: "2032 RE and storage target", status: given, value: "20 GW RE and 70 GWh BESS", perimeter: "portfolio; subject to external factors", source: "deck p.23"}
  - {item: "FY27 full FDRE or hybrid commissioning", status: given, value: "about 1.5 GW, could slip by a quarter (no prior figure in pack)", perimeter: "FDRE and hybrid projects only", source: "concall: OverallSummary_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.txt (summary paragraph)"}
  - {item: "Net debt to EBITDA", status: given, value: "under about 5.5x on operational run-rate EBITDA", perimeter: "operational portfolio only", source: "deck p.16"}
  - {item: "Central offtaker share", status: given, value: "84% from 67% (operational), expected to reduce DSO", perimeter: "operational offtaker split", source: "deck p.17"}
  - {item: "FY27 full-year revenue or PAT", status: not_in_this_document, value: null, source: "deck (whole) and concall Overall, Pos, Neg read; no FY27 P&L guidance found"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [nav_dcf_contracts, remaining_ppa_life, pb]
  not_used: ["pe_ltm and pe_on_5y_avg_eps (depreciation and early-stage interest distort earnings; the Q2 FY26 base carried a non-recurring hedging gain)", "dividend_yield (growth company, funds the pipeline from operations and borrowings rather than distributing)"]
  reason: "Long-term PPAs with fixed tariffs make EBITDA the earning base and debt funds the plants, so EV/EBITDA is the main measure; short-term BESS peak-power contracts and plants still under construction have different life and risk and are separate parts."
  follows: "infra/renewable_ipp note section 4 (default kept); sotp_parts added under rule 3 because BESS short-term contracts are a large share of Q2 income and the build-out is a large capex plan"
  sotp_parts:
    - {part: "Operational long-term PPA portfolio (solar and wind, about 25-year fixed tariffs)", method: "EV/EBITDA on operational EBITDA with operational net debt", input: "operational net debt (valuation_inputs) and TTM operational EBITDA (kpis), deck p.16; RE EBITDA by rupee amount not_in_profile (margin only, deck p.13, p.14)"}
    - {part: "BESS short-term peak-power and RTC contracts", method: "EV/EBITDA on BESS EBITDA over the contracted years only, not a 25-year multiple", input: "BESS EBITDA (valuation_inputs, deck p.21) and revenue lock-in (company_leads_with, deck p.5, p.7); tenor of each contract not_in_profile"}
    - {part: "Partially commissioned and under-construction projects (PPA signed, LOA awarded)", method: "capital spent at cost until commissioned, with CWIP net debt deducted", input: "CWIP net debt and asset base (valuation_inputs, deck p.15, p.16); capital spent by project not_in_profile"}
  needs_input: ["ev_ebitda_ttm: csv uses the FY26 operating-profit fallback and net debt at 31-Mar-26; deck TTM EBITDA includes other income (deck p.5 footnote) and net debt is Sep-26 split operational and CWIP (deck p.16); basis differs, reconcile before use", "pb: csv uses equity at 31-Mar-26; net worth at 30-Sep-26 is in valuation_inputs (deck p.15) and the QIP date and post-QIP share count are not in the pack", "nav_dcf_contracts: not computed by code; tariff, tenor and COD by project are in the deck (p.28-p.30) but opex, CUF and debt schedule are not in the profile", "remaining_ppa_life: not computed by code; PPA tenor and COD on deck p.28-p.29", "dividend_yield: not_found in csv", "sotp_parts: operational RE EBITDA in rupees, BESS contract tenors, capital spent by project, share count"]
valuation_inputs:
  - {fact: "Net debt Rs 15,945 cr (operational Rs 10,662 cr; CWIP Rs 5,283 cr); net worth Rs 8,361 cr; asset base Rs 28,462 cr", balance_sheet_date: "30 Sep 2026 (deck p.25 'as on 30th September 2026')", base: consolidated, source: "deck p.15, p.16"}
  - {fact: "Net debt rose 78.7% YoY (d: 15,945 / 8,923 = 1.787) from Rs 8,923 cr; net debt to net worth 1.9x (both years)", balance_sheet_date: "30 Sep 2026 and 30 Sep 2025", base: consolidated, source: "deck p.15, p.16"}
  - {fact: "QIP of about Rs 2,800 cr used to repay debt (concall); share count and QIP date not in pack", share_count: "not_in_this_document (post-QIP count needed for any per-share or market-cap figure)", base: consolidated, source: "concall: Pos_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (lower funding costs bullet)"}
  - {fact: "Cash PAT Rs 441 cr Q2 FY27 (H1 Rs 831 cr); PAT Rs 269 cr Q2 (H1 Rs 504 cr)", share_count: "not_in_this_document", base: consolidated, source: "deck p.13, p.14"}
  - {fact: "Operational weighted average tariff INR 3.4/kWh (2,990 MW); under-construction INR 4.5/kWh; PPA tenor 25 years for most operational projects", share_count: "n/a", base: "portfolio", source: "deck p.26, p.28-29"}
  - {fact: "NTPC PPA tariff reduction of about INR 0.33/kWh (tentative change-in-law plus voluntary cut)", share_count: "n/a", base: "one new contract", source: "concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (tariff compression bullet); not in deck"}
  - {fact: "BESS EBITDA Rs 254 cr Q2 (78%) and Rs 441 cr H1 (80%) after cost of power Rs 70 cr and Rs 109 cr; RE EBITDA margin 93.2% Q2 and 89.6% H1", share_count: "n/a", base: "consolidated, commissioned BESS", source: "deck p.21, p.13, p.14"}
  - {fact: "Ratings: CRISIL AA-/Positive (upgraded from AA-/Stable); ICRA AA-/Stable reaffirmed Oct 2026", share_count: "n/a", base: "company", source: "deck p.5, p.8, p.25"}
  - {fact: "Shareholding: promoter group 71.40%, institutions 23.90%, non-institutional and other 4.70%", share_count: "basis as at 30 Sep 2026 (deck footnote 1)", base: "company", source: "deck p.25"}
  - {fact: "Broker target price: none in pack; market price and market capitalisation: not in pack", share_count: "not_in_this_document", base: "n/a", source: "deck (whole), concall files read"}
break_signals:
  - {signal: "Transmission and GNA delays: full FY27 FDRE or hybrid commissioning now about 1.5 GW, could slip by a quarter; partial commissioning used to earn revenue before grid access", source: "concall: OverallSummary_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.txt; concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (GNA delays bullet)"}
  - {signal: "Net debt Rs 15,945 cr, up 78.7% YoY, as CWIP net debt rose from Rs 775 cr to Rs 5,283 cr", source: "deck p.16"}
  - {signal: "No PPA for BESS charging power; charging bought from IEX, exposing battery margins to power prices; lithium and copper cost moves and a 6% Chinese export tax from January", source: "concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (battery economics and power procurement bullets)"}
  - {signal: "Near-term RTC business tied to the DEEP portal; a disruption in that channel affects conversion of bids", source: "concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (RTC and peak power channel bullet)"}
  - {signal: "Tariff pressure on new contracts: about INR 0.33/kWh cut on the NTPC PPA", source: "concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (tariff compression bullet)"}
  - {signal: "Partial commissioning: summary notes generation may be constrained by curtailment or incomplete integration on the 1.9 GW partially commissioned capacity", source: "concall: Neg_ACMESOLAR_Q2FY27_6aecc679bf0d3c9c4244f16c.json (partial commissioning bullet); deck p.22"}
web_facts: []
flags: []
```

## B. KPI values for ACMESOLAR (`cycles/2026Q4/data/kpi/kpi_values.csv`, 40 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 887 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 753 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 85 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 120 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 345 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 172 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 356 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 269 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 3.8 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 11.561 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 19896.3 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 10730.8 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 756.741 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 71.4936 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| total_income_q |  | Q2 FY27 | 1,007 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-28 | extract | ok | Total revenue including other income of 120 Cr (p.34) |
| revenue_from_ops_q |  | Q2 FY27 | 887 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.33 | 2026-10-28 | extract | ok | Revenue from operations, consolidated (sale of power) table; excludes other income; standalone EPC revenue 3,313 Cr on same page not used |
| ebitda_q |  | Q2 FY27 | 874 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-28 | extract | ok | Deck footnote: EBITDA includes other income |
| ebitda_margin_blended |  | Q2 FY27 | 86.7% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-28 | extract | ok | Blended EBITDA margin; H1 FY27 86.9% not used |
| pat_q |  | Q2 FY27 | 269 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-28 | extract | ok | Q2 FY26 115 printed on same page |
| cash_pat_q |  | Q2 FY27 | 441 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-28 | extract | ok | Cash PAT = PAT + depreciation +/- exceptional items (deck footnote 2) |
| generation_q |  | Q2 FY27 | 1,840 |  |  |  | mn units | portfolio | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-28 | extract | ok | Q2 FY26 1,539 printed on same page |
| cuf_q |  | Q2 FY27 | 27.8% |  |  |  | % | portfolio | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-28 | extract | ok | Q2 FY26 24.1% printed on same page |
| bess_commissioned |  | to date (after 30 Sep 2026) | ~5.24 |  |  |  | GWh | portfolio | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-28 | extract | ok | Cumulative commissioned BESS; p.5 rounds to ~5.2 GWh; p.21 shows ~5 GWh as at Sep'26 |
| net_debt |  | Q2 FY27 (30 Sep 2026) | 15,945 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-10-28 | extract | ok | Operational 10,662 + CWIP 5,283 Cr (p.16); Q2 FY26 8,923 printed on same page |
| net_debt_to_ttm_ebitda_operational |  | Q2 FY27 | 3.6x |  |  |  | x | operational projects | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-10-28 | extract | ok | Net debt of operational projects / TTM EBITDA (deck footnote 2); Q2 FY26 4.3x printed on same page |
| dso_billed |  | Q2 FY27 | 13 |  |  |  | days | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-10-28 | extract | ok | Excludes BESS; 29 days including BESS (p.17 footnote) |
| wacd_operational |  | Q2 FY27 | 8.4% |  |  |  | % | fully operational projects | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | extract | ok |  |
| capacity_gw | yes | Q2 FY27 | 2,990 |  |  |  | MW | portfolio | screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-10-28 | extract | ok | Operational MW; partially commissioned 1,920 MW and under construction 3,460 MW on same page; total 8,370 MW |
| contracted_pipeline_gw | yes | Q2 FY27 | 7.3 |  |  |  | GW | portfolio | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-10-28 | extract | ok | PPAs signed, 87% of total portfolio; p.7 chart prints PPAs signed 4.9 GW (Oct'26) and p.7 says 4,310 MW UC PPA signed |
| cuf | yes | Q2 FY27 | 27.8% |  |  |  | % | portfolio | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-28 | extract | ok | Copied from cuf_q (same item: portfolio CUF, solar and wind combined); Q2 FY26 24.1%; Rajasthan solar 29.6% and wind 41.6% also on p.10 |
| net_debt_to_ebitda | yes | Q2 FY27 | 3.6x |  |  |  | x | operational projects | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-10-28 | extract | ok | Operational portfolio basis, TTM EBITDA; not the total-company ratio |
| ebitda | yes | Q2 FY27 | 874 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.33 | 2026-10-28 | extract | ok | Consolidated P&L table; Q2 FY26 534 printed on same page |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_bess_commissioning | 12+ GWh (revised from 10 GWh) | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-10-28 | ok | Also p.23; BESS plan on p.21 shows 5.2 GWh commissioned to date, 8+ GWh Q3E, 12+ GWh Q4E |
| guidance_2030_re_generation_and_storage_target | 15 GW generation and 50 GWh storage (revised from 10 GW and 25 GWh) | 2030 | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-10-28 | ok | Also p.5 (15 GW, FDRE/CfD/data centre opportunities) |
| guidance_2032_re_and_storage_target | 20 GW generation capacity and 70 GWh BESS capacity | 2032 | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-10-28 | ok | Target portfolio; as per current estimates and subject to external factors |
| guidance_fy27_full_fdre_or_hybrid_commissioning | around 1.5 GW, though it could slip by a quarter | FY27 | concall/Q2FY27/OverallSummary_ACMESOLAR_Q2FY27_6aecc679bf0d3 | 2026-11-04 | ok | Concall summary; not a deck figure |
| guidance_net_debt_to_ebitda | under ~5.5x on operational portfolio basis | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-10-28 | ok | Run-rate EBITDA target as printed in deck footnote |
| guidance_central_offtaker_share | 84% from present 67% | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-10-28 | ok | Operational portfolio central offtaker share; total portfolio already 85%; expected to reduce DSO days |
| guidance_fy27_full_year_revenue_or_pat | not given |  |  | 2026-11-04 | not_disclosed | searched deck and all four concall files |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['nav_dcf_contracts', 'remaining_ppa_life', 'pb']; not used: ['pe_ltm and pe_on_5y_avg_eps (depreciation and early-stage interest distort earnings; the Q2 FY26 base carried a non-recurring hedging gain)', 'dividend_yield (growth company, funds the pipeline from operations and borrowings rather than distributing)']
- reason: Long-term PPAs with fixed tariffs make EBITDA the earning base and debt funds the plants, so EV/EBITDA is the main measure; short-term BESS peak-power contracts and plants still under construction have different life and risk and are separate parts.; follows: infra/renewable_ipp note section 4 (default kept); sotp_parts added under rule 3 because BESS short-term contracts are a large share of Q2 income and the build-out is a large capex plan; needs input: ['ev_ebitda_ttm: csv uses the FY26 operating-profit fallback and net debt at 31-Mar-26; deck TTM EBITDA includes other income (deck p.5 footnote) and net debt is Sep-26 split operational and CWIP (deck p.16); basis differs, reconcile before use', 'pb: csv uses equity at 31-Mar-26; net worth at 30-Sep-26 is in valuation_inputs (deck p.15) and the QIP date and post-QIP share count are not in the pack', 'nav_dcf_contracts: not computed by code; tariff, tenor and COD by project are in the deck (p.28-p.30) but opex, CUF and debt schedule are not in the profile', 'remaining_ppa_life: not computed by code; PPA tenor and COD on deck p.28-p.29', 'dividend_yield: not_found in csv', 'sotp_parts: operational RE EBITDA in rupees, BESS contract tenors, capital spent by project, share count']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 30625.6 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 13738.2 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 10730.75 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1325.6 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 44363.8 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 33.47 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 40.4704 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 169.41 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 2.5607 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 4.515 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 2.5607 (DB freeze 2026-12-04) |
| pb | 6.0507 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 30,626 cr; rank (trading universe) 299; GICS Renewable Electricity; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,488 cr | 696 cr | 46.8 | 62 cr | -2.52 | 3.3 | 4.15 | 904 cr | -3,114 cr |
| 2023 | 1,295 cr | 706 cr | 54.5 | -3 cr | -0.29 | -0.2 | 4.74 | 1,263 cr | 495 cr |
| 2024 | 1,319 cr | 808 cr | 61.3 | 698 cr | 2.54 | 31.1 | 3.29 | 1,277 cr | -1,546 cr |
| 2025 | 1,405 cr | 931 cr | 66.3 | 252 cr | 4.74 | 7.1 | 2.43 | 1,543 cr | -1,723 cr |
| 2026 | 2,023 cr | 1,326 cr | 65.5 | 499 cr | 8.34 | 10.4 | 3.93 | 1,249 cr | -4,073 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 757 cr; 1y / 3y TTM NI CAGR 57.221 / ; quality comment: valid data
- Net debt Rs 13,738 cr at 31-Mar-26 (total debt 19,896 - cash 6,158, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 10,731 cr at 30-Sep-26; gross debt FY21 9,732, FY22 7,915, FY23 9,014, FY24 8,536, FY25 10,976, FY26 19,896. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 6.05; P/E 40.5; fwd P/E 1y / 2y 31.5 / 17.2
- Estimates: FY1 revenue growth 102.850; FY1 / FY2 EPS growth 19.116 / 118.088
- Price: close 433.80; change 1m / 3m / 6m / 1y 7.2% / 7.5% / 31.8% / 88.5%; distance from 52-week high -9.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 71.49% (-0.04 pp), MF 14.98% (-1.25 pp), FII 6.45% (2.05 pp), pledged n/a%
- Street: 14 recommendations, buy ratio 0.714285714285714 (3m ago 0.818181818181818)
- Quant percentiles: quality 2.4963, STG 100, LTG 81.2779, value 44.7214, RS 1y 93.9062, momentum 92.1365; bottom-quintile: quality [cutoff: 0.98185, got: 0.5093], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1479 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 1.0149 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 14.9772 | >= 2.5 |
| default probability (SDP) | 0.1038 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan],   quality_score [cutoff: 0.98185, got: 0.5093], .
Liquidity: avg Rs 67.635 cr/day; % days 98.3051; one-mil % 0.1479; max 1.0149.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ACMESOLAR/quarterly.csv` <- https://www.screener.in/company/ACMESOLAR/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 260.0 | -20.0 | 221.0 | 85.0 | 36.0 | 18.0 | 15.0 | 0.29 |
| Dec 2024 | 349.0 | 5.0 | 307.0 | 88.0 | 45.0 | 103.0 | 112.0 | 1.85 |
| Mar 2025 | 487.0 | 65.0 | 436.0 | 90.0 | 38.0 | 166.0 | 122.0 | 2.04 |
| Jun 2025 | 511.0 | 65.0 | 458.0 | 90.0 | 57.0 | 174.0 | 131.0 | 2.16 |
| Sep 2025 | 468.0 | 80.0 | 400.0 | 86.0 | 138.0 | 156.0 | 115.0 | 1.9 |
| Dec 2025 | 497.0 | 42.0 | 444.0 | 89.0 | 120.0 | 156.0 | 114.0 | 1.88 |
| Mar 2026 | 548.0 | 13.0 | 479.0 | 87.0 | 171.0 | 190.0 | 138.0 | 2.3 |
| Jun 2026 | 858.0 | 68.0 | 734.0 | 86.0 | 96.0 | 331.0 | 235.0 | 3.33 |
| Sep 2026 | 887.0 | 90.0 | 753.0 | 85.0 | 120.0 | 356.0 | 269.0 | 3.8 |

## 3. Return since the last rebalance

- infra: -1.8% (2026-09-16 -> 2026-12-03); vs benchmark -8.6 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ACMESOLAR/Q2FY27/`)

Call: 2026-11-04; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88312.pdf

**Summary**

Management struck an upbeat but disciplined tone, saying stronger execution in battery storage and renewable buildout drove a sharp year-on-year rise in quarterly revenue, EBITDA and profit. Operating momentum improved as capacity utilization rose to 27.8% from 24.1% and power generation increased 19.6% to 1,840 million units, helped by 324 million units sold through short-term peak power BESS contracts. The company said it had already commissioned about 5.2 GWh of BESS, slightly ahead of its half-year target, while around 1.9 GW of capacity has been partially commissioned so revenue is flowing before full grid connectivity is available. At the same time, management acknowledged transmission and GNA delays are reshaping the commissioning path, with full FY27 FDRE or hybrid commissioning now expected at around 1.5 GW, though it could slip by a quarter. Despite that tension, it raised FY27 BESS commissioning guidance to more than 12 GWh and lifted its 2030 target to 15 GW with 50 GWh of storage, while saying substantial revenue is already locked in for FY27 and FY28.

**Positives**

- **BESS commissioning leadership and project ramp-up**: The company demonstrated strong execution in battery energy storage deployment by commissioning about 5.2 GWh of BESS capacity to date, exceeding its initial half-year target of 5 GWh and making it the second-largest BESS capacity in India. This progress was supported by broader project delivery momentum, including 1.9 GW of contracted projects partially commissioned, 1.7 GW of modules delivered to site, 1.1 GW installed, and 200 MWp already charged. The commissioning progress is material because it is already translating into revenue, improving the operating base, and creating a larger platform for future growth.
- **Strong financial growth and high operating leverage**: The quarter showed sharply improved financial performance, with revenue rising 67.5% year on year to INR1,007 crore, EBITDA increasing 63.6% to INR874 crore, and PAT jumping 133.5% to INR269 crore. Margins remained exceptionally strong, with blended EBITDA margin at 86.7%, reflecting the high operating leverage of the expanding renewable and BESS portfolio. The company also grew its asset base by INR11,466 crore year on year to INR28,462 crore, underscoring the earnings and balance-sheet benefits of recent commissioning activity.
- **Rising operational efficiency and monetization of assets**: Operating performance improved meaningfully, with CUF rising to 27.8% from 24.1% a year earlier and power generation increasing 19.6% to 1,840 million units. The company also monetized storage assets through 324 million units sold under short-term peak power BESS contracts, while a significant part of solar output was being used to charge batteries, improving utilization of installed assets. These results indicate that the portfolio is not only expanding but also operating more efficiently and generating stronger cash flow.
- **Visible revenue pipeline and commercial traction**: The company has built strong forward revenue visibility through both long-term PPAs and short-term BESS contracts. It signed 430 MW of FDRE PPAs in the quarter, added another 400 MW FDRE PPA with NTPC, and brought the PPA-signed portfolio to 92% of the total contracted 8,370 MW portfolio. In parallel, short-term BESS contracts have already locked in more than INR1,600 crore of revenue for partial FY27 capacity and more than INR1,500 crore for partial FY28 capacity, providing substantial visibility for future earnings.
- **Improving credit profile and lower financing risk**: Credit sentiment strengthened as CRISIL upgraded the company’s rating outlook to AA-positive from AA-stable, which supports funding access and reflects stronger confidence in the business profile. Financing conditions also improved operationally, with debt costs around 8.4% for fully operational projects and about 65% of borrowings sourced from state-backed lenders, helping reduce volatility. Management also indicated that refinancing is already progressing on some projects even before full commissioning, reinforcing lender appetite and improving the outlook for future funding costs.
- **Policy tailwinds supporting storage and renewable expansion**: Several regulatory and policy developments are creating a more favorable environment for growth. The Union Cabinet approved INR1.36 lakh crore for interstate and intrastate transmission and INR50,000 crore for 50 GWh of BESS, which should improve evacuation capability and expand renewable opportunities. In addition, CTUIL’s non-ROFR BESS connectivity route should speed deployment, and rules allowing curtailed solar energy to charge BESS should increase operating flexibility and reduce execution risk. These measures strengthen the company’s ability to deploy projects faster and with better economics.
- **Upgraded growth targets backed by a deep pipeline**: Management raised its outlook meaningfully, increasing FY27 BESS commissioning guidance from 10 GWh to more than 12 GWh and lifting the 2030 renewable target from 10 GW with 25 GWh of storage to 15 GW with 50 GWh of storage. The upgraded roadmap is supported by a robust tender pipeline of more than 20 GW across solar-plus-BESS, FDRE, CfD and PHSP, along with strong near-term bidding activity in the market. This combination of stronger execution and a deeper opportunity set suggests a more ambitious but still supported growth trajectory.
- **Strong demand and pricing environment for peak power and BESS**: The company described a highly supportive demand backdrop, with states increasingly shifting from RTC, thermal and gas procurement toward battery-backed peak power solutions. Management cited strong bid activity, rising awareness among state buyers, and materially higher tariffs in newer bids versus previously contracted levels, signaling stronger forward pricing. It also highlighted a large rollout of peak power bids through September 2027 and more than 20 GWh of upcoming tenders, indicating that market depth is expanding and that the company is well positioned to benefit from sustained demand.
- **Execution readiness and cost discipline in BESS buildout**: The company appears well prepared to convert its pipeline into operating assets, with more than 5 GW of BESS connectivity already granted and roughly 19 GWh of BESS contracted with major suppliers. Cost discipline is also evident, as BESS capitalized cost has stayed below INR1 crore per MWh, helped by deployment at operational substations that avoid greenfield transformer and AC infrastructure and save about INR20 lakh per MWh. By placing batteries only where grid connectivity is already live, the company is reducing execution risk and shortening the path from installation to revenue.
- **Lower funding costs and improved cash flow resilience**: Interest expense has stayed broadly flat because the INR2,800 crore QIP was used to repay debt, BESS cash flows are reducing the need for fresh drawdowns, and refinancing of higher-cost borrowings has lowered funding costs. The fully rupee-denominated debt book and the expected decline in borrowing costs as projects move from construction to operation should provide further support to earnings quality. This improves the company’s resilience and creates room for growth without proportionate balance-sheet strain.

**Negatives**

- **Grid Connectivity and GNA Delays Weigh on Commissioning**: The company is facing meaningful execution friction from transmission and GNA delays, which are already slowing full commissioning of projects and forcing a revised rollout strategy. Management is increasingly relying on partial commissioning, BESS deployment, and early solar charging to monetize assets before grid connectivity is fully available, but full FY27 commissioning still depends on uncertain GNA timing and could vary materially. The issue is broad enough to affect existing projects as well as near-term additions, creating ongoing risk to schedule, revenue timing, and the pace of capacity ramp-up.
- **Partial Commissioning and Potential Output Curtailment**: A large amount of capacity is online only partially, and the quarter’s operating results suggest that generation may have been constrained by curtailment or incomplete integration of assets. The comparison between expected generation and limited BESS supply and external purchases implies that output may not yet be fully realizable from the 1.9 GW of partially commissioned capacity. While this allows some early revenue recognition, it also signals that asset utilization is below potential and that near-term performance may remain uneven until grid access and full commissioning improve.
- **Battery Economics and Input-Cost Pressure**: Battery project economics face a mixed but clearly negative cost backdrop, with management citing falling lithium carbonate prices offset by rising copper prices and a new 6% Chinese export tax starting in January. In addition, the company is still dependent on external electricity procurement for battery charging because it has no dedicated purchase tie-up, leaving operating economics exposed to IEX price volatility. Although the company expects more of its own solar generation to reduce this dependence over time, near-term margins and cost predictability remain vulnerable to commodity and power-price swings.
- **Exposure to External Power Procurement Costs**: The company currently has no tie-up for battery charging power and must buy power from the market, which leaves it exposed to IEX prices and potential margin pressure. Management expects this exposure to decline as more in-house solar generation becomes available at additional sites, but that relief is not yet fully in place. Until then, battery charging economics remain sensitive to market power costs and procurement timing, creating an ongoing adverse risk to returns.
- **RTC and Peak Power Sales Channel Risk**: A significant portion of near-term RTC business is tied to the DEEP portal, making it vulnerable to disruption in that market channel. This concentration creates execution and commercialization risk for a key growth avenue, particularly if the channel becomes less effective or less reliable. The company still sees demand for RTC and peak power, but the dependence on a specific procurement route adds uncertainty to conversion of bidding activity into contracted revenue.
- **Tariff Compression on New Contracting**: The newly signed NTPC PPA includes an approximate INR 0.33/kWh tariff reduction, split between a tentative change-in-law impact and a voluntary reduction. This points to weaker realized pricing on at least one new contract and suggests that competitive or contractual pressures may be forcing lower returns on incremental volumes. Even if demand remains healthy, reduced tariffs can limit margin expansion and dilute the profitability of new awards.

**Plans / guidance**


**Delivered this quarter (executed actions)**

- ACME Solar Holdings uploaded the Q2 FY27 earnings conference call transcript to its website and filed it with stock exchanges for public access in compliance with regulatory disclosure requirements.
- The company achieved strong execution across commissioning, PPA signing, and short-term peak power BESS contracting, with approximately 5.2 GWh of BESS capacity commissioned to date, making it the second-largest BESS capacity in India and exceeding its initial half-year target of 5 GWh.
- Following BESS and solar commissioning, 1.9 GW of contracted projects were partially commissioned, 1.7 GW of modules were delivered to site, 1.1 GW was installed, and 200 MWp was already charged.
- Quarterly revenue increased 67.5% year on year to INR1,007 crore, EBITDA rose 63.6% to INR874 crore, and PAT jumped 133.5% to INR269 crore, supported by BESS and renewable capacity additions.
- The company’s asset base increased by INR11,466 crore year on year to INR28,462 crore following commissioning of BESS and renewable energy projects.
- ACME Solar signed 430 MW of FDRE PPAs during the quarter and added another 400 MW FDRE PPA with NTPC, bringing the overall PPA-signed portfolio to 92% of the total contracted 8,370 MW portfolio.
- CUF improved from 24.1% to 27.8% year on year, while power generation increased 19.6% to 1,840 million units.
- The company sold 324 million units through short-term peak power BESS contracts during the period.
- CRISIL upgraded ACME Solar Holdings’ rating outlook to AA-positive from AA-stable, improving the company’s credit profile.
- Policy changes allowing curtailed solar energy to be used for BESS charging were highlighted as reducing execution risk and broadening the company’s storage deployment opportunity set.
- SECI launched a 4 GW/16 GWh auction for four hours of assured peak power, requiring commissioning within 12 months and carrying VGF funding of INR15 lakh per MWh.
- The company has about 10 GW of secured renewable energy connectivity inventory for upcoming bids and more than 5 GW of BESS connectivity already granted, while roughly 19 GWh of BESS has been contracted with suppliers including CATL, Hithium, Ganfeng, Trina, and CLOU.
- Curtailed solar is being charged into BESS to lift EBITDA and cash flow, and the company has tied up capex for both BESS and solar below budgeted costs.
- About 1.9 GW of capacity has been partially commissioned through solar and BESS, with revenue already being recognized from these assets before full commissioning is complete.
- The company has partially commissioned around 1.9 GW of capacity through solar and BESS, while AC commissioning has already reached 2.5 GW, and partial commissioning is being used to realize revenue ahead of full grid connectivity.
- Year-to-date capex reached roughly INR6,500 crore, including about INR3,500 crore capitalized and INR3,000 crore in CWIP, with a similar or higher amount expected in the second half.
- Fatehgarh-II is the primary contributor to the buildout, with around 700 MWp already installed and the transmission line largely ready pending GNA activation.
- Two projects are already in the refinancing process before full construction completion, supported by battery commissioning, near-term solar commissioning, and upcoming GNA commissioning.
- The 400 MW NTPC FDRE PPA remains intact with NTPC as offtaker, and the apparent tariff change reflects a GST adjustment from 12% to 5% and a move from a 4-hour to a 4.5-hour battery.
- Battery deployment is progressing without GNA dependency because installations are being done only at sites where GNA is already available, and module deployment is similarly limited to locations where batteries can be charged or power can be supplied to the grid.
- ... more in `stocks/ACMESOLAR/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

ACME Solar described a record quarter, with its highest-ever revenue and EBITDA in Q1 FY27, driven by stronger operating utilization, new renewable capacity and a sharp ramp-up in battery storage. Capacity utilization reached a company-record 30.9%, while power generation rose 23% year over year to 2,020 million units, and the company also commissioned 2.3 GWh of BESS, bringing cumulative commissioned capacity to 3.62 GWh. Management emphasized that the business is in an active expansion phase, with a materially larger asset base, a substantially higher full-year capex plan and the recently completed QIP intended to accelerate spending on projects under construction. It also highlighted strong contracting visibility in storage, with more than INR1,400 crores of short-term BESS revenue already secured for partial FY27 and contracted volumes above 10 GWh, even as it works to eliminate merchant exposure. Management acknowledged the need for tight execution and safety discipline after the Suryodaya incident, but said controls worked effectively. Looking ahead, it said BESS EBITDA margins should remain broadly similar to Q1 and raised its BESS commissioning target to more than 10 GWh by FY27.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 8.2 at 2026-09-07); NA: none; caps: none; sector label: Renewables / power (solar + BESS IPP)

**MGS (management narrative): 9** (previous 9)
- Raised FY27 BESS commissioning guidance from 10 GWh to >12 GWh and lifted the 2030 target to 15 GW with 50 GWh of storage, citing delivered execution
- Commissioned ~5.2 GWh of BESS to date (ahead of H1 target), making the company the second-largest BESS capacity in India
- About 1.9 GW of capacity partially commissioned with revenue already flowing prior to full grid connectivity
- Strong revenue visibility: 430 MW of FDRE PPAs signed in the quarter plus 400 MW with NTPC; 92% of the total contracted 8,370 MW now under PPA
- Short-term BESS contracts have already locked in >INR1,600 crore revenue for partial FY27 capacity and >INR1,500 crore for partial FY28
- Financial outperformance: revenue +67.5% YoY to INR1,007 crore; EBITDA +63.6% to INR874 crore; PAT +133.5% to INR269 crore; blended EBITDA margin at 86.7%
- Execution readiness: >5 GW of BESS connectivity granted; ~19 GWh of BESS contracted with suppliers; BESS capitalized cost kept below INR1 crore/MWh
- Improved funding backdrop: CRISIL outlook upgraded to AA-positive; refinancing progressing and borrowing costs flat-to-lower

**RSS (risks from the call): 6** (previous 7)
- Transmission and GNA delays are reshaping the commissioning path; full FY27 FDRE/hybrid commissioning now expected at ~1.5 GW and could slip by a quarter
- Large share of capacity is only partially commissioned, implying potential curtailment and below-potential utilization until grid access improves
- No dedicated tie-up for battery charging power; exposed to IEX prices, creating margin and cost-volatility risk
- Input-cost headwinds for batteries: rising copper prices and a new 6% Chinese export tax from January
- Tariff compression on a new NTPC PPA by ~INR0.33/kWh, indicating pressure on realized pricing for incremental volumes
- Mitigations articulated but still developing: prioritizing BESS at operational substations, strong connectivity inventory (>5 GW BESS), policy allowing curtailed solar to charge BESS, and partial commissioning to monetize earlier

**BOS (brokers' opinion): 9** (previous 9)
- Both ICICI Securities and Centrum rate Buy with raised target prices (INR 520/506) implying +25%/+22% upside
- Differentiated, specific thesis anchored to BESS scale-up and monetisation — 5.2 GWh commissioned (2.1 GWh in Q2), roadmap to 12 GWh by FY27, with ICICI citing 72% of incremental YoY EBITDA from BESS
- Clear, named catalysts with trigger conditions: further PPA tie-ups (0.8 GW signed in the quarter) to increase locked-in EBITDA; commissioning against FY27 targets; acceleration of BESS commissioning
- Valuation explicitly tied to locked-in EBITDA and contracted portfolio (locked-in portfolio ~7.7 GW; EV/locked-in EBITDA 9.5x–10.5x), with target hikes driven by newly tied PPAs
- Quantified revenue visibility from short-term BESS contracts (locked short-term revenues INR 16bn/15bn for FY27/FY28), corroborated across brokers
- Cross-broker corroboration on the same upside drivers: BESS monetisation, PPA conversions, and timely commissioning; additional potential uplift from regulatory enablers (e.g., curtailment-based charging, improved grid connectivity)

**BRS (brokers' risks): 7** (previous 8)
- Execution and commissioning risk repeatedly flagged, including grid/evacuation connectivity delays that could derail the FY27–FY28 ramp
- Dependence on converting tender pipeline and PPA awards into signed contracts; slippage would weaken EBITDA trajectory and valuation anchored to locked-in portfolio
- Elevated leverage and refinancing risk during expansion — ICICI projects FY27E borrowings of INR 341,205 mn; Centrum’s valuation build assumes net debt of INR 410,592 mn
- Operational underperformance of BESS and battery equipment cost/procurement inflation could compress currently high margins
- Regulatory uncertainty around connectivity allocation and grid readiness; revenue vulnerability to curtailment and market electricity prices
- Despite real risks, broker sentiment is aligned on Buy with no governance/legal flags, indicating risks are viewed as manageable rather than thesis-breaking

**NPS (news positives): 8** (previous 8)
- Signed 25-year PPA with SECI for 300 MW/1,200 MWh assured peak supply at INR 6.00/kWh (effective Oct 6, 2026), providing high-tariff, contracted offtake for FDRE capacity
- Secured 25-year NTPC PPA for a 400 MW FDRE project at Rs 4.37/kWh (NTPC FDRE-01 tranche), materially enhancing revenue visibility
- Executed 25-year PPA with RUMSL for a 220 MW Solar+BESS project at Rs 2.764/kWh (COD by Dec 31, 2027), expanding the PPA-locked pipeline
- Won 25-year NTPC PPA for a 150 MW hybrid (solar+wind+storage) project at Rs 3.21/unit (CERC-adopted tariff), supply start targeted for June 30, 2028
- Multiple BESS and solar commissionings in Rajasthan (e.g., 107.36 MW/437.49 MWh BESS on Oct 5; 66.68 MW solar in Bikaner) lifting operational storage to ~4.96 GWh and supporting merchant/contracted revenues

**NNS (news negatives): 6** (previous 8)
- ‘High Debt-Funded Capex and Execution Risk’ (Oct 8, 2026) flags ~Rs 43,300 crore largely debt-funded capex with projected net D/E ~3.9x, making execution critical — a company-specific financial risk
- ‘Identified Risks & Challenges’ (Sept 15, 2026) highlights high leverage (80-20 debt-to-equity financing), rising equipment/borrowing costs, and potential commissioning delays
- ‘Hold recommendation due to valuation & limited near-term upside’ (Oct 8, 2026) suggests current valuation prices in much of the visible growth, constraining near-term upside despite execution pipeline

## 6. Broker reports (S3 `aiBrokerReport_output/ACMESOLAR/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Centrum Broking, 2026-10-29** (Q2FY27): Buy; TP 506 (previous 458); CMP 414  [`Main_ACMESOLAR_Q2FY27_2baddf5529e7c7ce89081198.json`]

Thesis: ACME's thesis is driven by BESS-led revenue monetisation and rapid capacity additions: commissioned BESS capacity reached 5.2 GWh and operational capacity stood at 2,990 MW, giving the company an enlarged contracted revenue base. Management has upgraded growth targets — renewable capacity to 15 GW by 2030 and BESS to 50 GWh — and the firm has secured near-term contracted revenue from BESS sales that improves revenue visibility. High blended CUF and strong EBITDA margins supported by cost-efficient BESS execution underpin cash-generation prospects and justify the revised target at an EV/EBITDA multiple of 10.5x. The call is therefore a play on storage-led earnings growth and execution of an expanded commissioning pipeline rather than a short-term commodity recovery.

Catalysts: Ramp-up and monetisation of commissioned BESS capacity (recently at 5.2 GWh); Conversion of signed pipeline and tenders into PPAs and awards; Earlier-than-expected full-capacity commissioning of projects to unlock revenue; Further improvement in blended CUF supported by capacity additions; Regulatory changes enabling curtailment-based charging and improved grid connectivity; Realisation of targeted contracted revenue from short-term BESS contracts

Risks: Execution risk from project commissioning and grid connectivity delays; Dependence on conversion of tender pipeline and PPA awards into signed contracts; Higher leverage and refinancing risk as net debt is elevated during expansion; Battery equipment price and procurement inflation affecting BESS economics; Revenue vulnerability to curtailed solar availability and market electricity prices; Regulatory uncertainty around connectivity allocation and grid readiness; Concentration risk from large near-term capex and working-capital needs

**ICICI Securities, 2026-10-30** (Q2FY27): Buy; TP 520 (previous 450); CMP 416  [`Main_ACMESOLAR_Q2FY27_88c7c93b9626c97079f2fb05.json`]

Thesis: Acme's expansion of its BESS portfolio is the core earnings lever as battery contributions and higher generation have materially driven EBITDA and revenue growth. The company has accelerated its BESS commissioning roadmap and increased operational battery capacity, improving short-term revenue visibility through PPA tie-ups and raising locked-in EBITDA. Management’s commissioning targets for renewable capacity underpin the medium-term growth outlook and valuation upside, with the research house revising the target price upward on the back of higher locked-in EBITDA. The investment case is therefore a play on rapid BESS scale-up and timely execution of contracted PPAs.

Catalysts: Further PPA tie-ups that increase locked-in EBITDA; Commissioning of planned RE capacity (management’s FY27 commissioning targets); Acceleration of BESS commissioning toward the 12GWh roadmap; Monetisation of locked portfolio and tariff-arbitrage capture from BESS operations; Reduction in execution or evacuation delays improving revenue recognition

Risks: Delays in PPA signing for the balance capacity; Delays in execution/commissioning of under-construction capacity; Operational underperformance of BESS projects; Delays in commissioning of evacuation infrastructure; Execution risk around meeting accelerated BESS commissioning roadmap

Q1FY27 reports (for TP changes): ICICI Securities: Buy TP 450; Centrum Broking: Buy TP 458

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ACMESOLAR/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-04 [Commissioning of Energy Storage System at FDRE Project; +0.85/-0.05]: ACME Solar Holdings Ltd announced that its unit has commissioned a 17.22 MW / 68.88 MWh battery energy storage system (BESS) at a project in the Federal Democratic Republic of Ethiopia (FDRE). This development indicates progress in the company's project execution capabilities and expansion in energy storage solutions, potentially enhancing operational efficiency and revenue streams.
- 2026-12-02 [Operational Capacity Expansion; +0.8/-0.05]: ACME Solar has commissioned 217MW of renewable capacity as of November, increasing its total installed portfolio to 3.34GW. This includes the initial 57.69MW of its 250MW FDRE project in Neemuch and 117MW of solar capacity at its hybrid project in Bikaner. The company plans to progressively commission the remaining capacity at Neemuch over the next six months, signaling steady operational growth a
- 2026-12-02 [Project Financing and Capital Raising; +0.85/-0.05]: ACME Solar Holdings Ltd has successfully raised significant project financing totaling Rs106.97bn (approximately US$1.15bn) during FY2026-27 to support its under-construction renewable energy projects. The latest funding includes an 18-year Rs25.54bn (US$275m) loan from India Infrastructure Finance Co (IIFCL), with a portion allocated to ACME Suryodaya, rated AA-/Stable. Other recent financings in
- 2026-11-26 [BESS Project Commissioning and PPA; +0.85/-0.0]: ACME Solar Holdings Ltd's unit has commissioned a Battery Energy Storage System (BESS) with a discharge capacity of 63.78 MW / 255.120 MWh. A Power Purchase Agreement (PPA) for this BESS project has been signed with NHPC. The Commercial Operation Date (COD) for the BESS component is scheduled for November 27, 2026.
- 2026-11-25 [ACME Sigma Urja Commissions New Discharge Capacity; +0.95/-0.0]: ACME Solar Holdings Ltd announced that its entity, ACME Sigma Urja, has successfully commissioned a discharge capacity of 17.91 MW / 74.323 MWh. This operational milestone signifies an expansion of the company's energy storage or generation capabilities, contributing to its overall asset base and potential for future revenue.
- 2026-11-18 [150 MW Hybrid Power Project PPA with NTPC; +0.9/-0.0]: ACME Solar Holdings, through its subsidiary ACME Alpha Renewables, has secured a 25-year Power Purchase Agreement (PPA) with state-run NTPC for a 150 MW hybrid power project. This project, awarded under NTPC's Hybrid-IV tranche, will integrate solar and wind power with energy storage solutions across Bhadla (Rajasthan), Jambkhabalia (Gujarat), and Mandsaur (Madhya Pradesh). The agreed tariff is ₹3
- 2026-11-18 [Significant Stock Price Appreciation; +1.0/-0.0]: ACME Solar Holdings' shares have demonstrated robust market performance, rising as much as 3.1% to ₹416.05 following the announcement of the NTPC deal. The stock has delivered multibagger returns, trading 113% up from its 52-week low of ₹195.90 touched on January 27, 2026. Year-to-date, the company's stock has gained approximately 70-73%, reflecting strong investor confidence and positive market r
- 2026-11-18 [Expansion of Renewable Energy Portfolio and Battery Storage Capacity; +0.95/-0.0]: ACME Solar is actively expanding its project portfolio and energy storage capabilities. The company recently commissioned an additional 52.32 MW/209.28 MWh of battery energy storage capacity at its Rajasthan project, bringing the cumulative commissioned capacity there to 247.67 MW/990.68 MWh, operating under a PPA with SJVN. Furthermore, a wholly-owned subsidiary, ACME Greentech Sixteen Private Li
- 2026-11-17 [ACME Signs PPA for Morena Solar/BESS Project; +0.9/-0.05]: ACME Greentech Sixteen, a subsidiary of ACME Solar Holdings, has secured a 25-year Power Purchase Agreement (PPA) with Rewa Ultra Mega Solar (RUMSL) for a 220MW solar project integrated with a Battery Energy Storage System (BESS) at the Morena Solar Park in Madhya Pradesh. The project was awarded at a tariff of Rs2.764/kWh and is slated for commercial operations by December 31, 2027. This PPA repr
- 2026-11-17 [ACME Commissions BESS Component in Bikaner; +0.9/-0.05]: A unit of ACME Solar Holdings Ltd has successfully commissioned the Battery Energy Storage System (BESS) component of its 52.32 MW / 209.28 MWh FDRE project located in Bikaner, Rajasthan. This commissioning marks a key operational milestone, bringing the BESS asset online and contributing to the company's operational capacity and potential revenue generation.
- 2026-11-03 [New Solar Capacity Commissioned; +0.9/-0.05]: ACME Solar Holdings Ltd. has successfully commissioned 66.68 MW of solar capacity. This new capacity is part of a hybrid project located in Rajasthan, indicating operational expansion and growth in its renewable energy portfolio.
- 2026-11-02 [Commissioning of Solar Component in Hybrid Project; +0.6/-0.1]: A unit of ACME Solar Holdings has successfully commissioned a 66.68 MW solar component as part of a hybrid power project located in Bikaner.
- 2026-11-02 [Battery Storage Expansion and Broker Optimism; +0.9/-0.05]: ACME Solar Holdings has commissioned an additional 88.02 MW of Battery Energy Storage System (BESS) capacity. This strategic move has garnered significant broker optimism, with Elara Securities highlighting the company's strategy to monetize these assets through merchant and short-term power markets to unlock incremental value. Antique Stock Broking views ACME as evolving into a self-funded energy
- 2026-10-30 [Power Purchase Agreement (PPA) for 400 MW Project; +0.9/-0.0]: ACME Solar Holdings Ltd has signed a Power Purchase Agreement (PPA) with NTPC for its 400 MW Inter-State Transmission System (ISTS)-connected Flexible and Dispatchable Renewable Energy (FDRE) project. The agreement specifies a tariff of 4.37 rupees per unit and falls under NTPC's FDRE-01 tranche. This PPA secures the off-take for a significant portion of ACME Solar's generation capacity, providing
- 2026-10-29 [Strategic Power Purchase Agreements and Expansion in FDRE & Storage; +0.9/-0.0]: ACME Solar, through its unit ACME Marigold Urja, has secured a significant 25-year Power Purchase Agreement (PPA) with National Thermal Power Corporation of India (NTPC) for a 400 MW firm and dispatchable renewable energy (FDRE) project at a tariff of Rs4.37/kWh. This agreement is part of ACME's broader strategy to expand its FDRE and energy storage portfolio. The company also recently secured a 3
- 2026-10-29 [Robust Quarterly Financial Performance and Market Optimism; +0.9/-0.0]: ACME Solar Holdings Ltd reported a strong financial performance for its September quarter, with consolidated profit more than doubling to 2.69 billion rupees ($28.25 million) from 1.15 billion a year ago. This was accompanied by a nearly 90% year-over-year increase in consolidated revenue, driven by capacity additions in its renewable power and battery energy storage businesses. The positive resul
- 2026-10-27 [Unit Commissions BESS Component in Rajasthan; +0.95/-0.0]: ACME Solar Holdings Ltd's unit has successfully commissioned a 35.77 MW/143.08 MWh Battery Energy Storage System (BESS) component in Rajasthan. This project became operational on October 27, 2026, marking a significant step in the company's operational expansion and asset development.
- 2026-10-23 [Commissioning of Battery Energy Storage System (BESS) Component; +0.85/-0.05]: ACME Solar Holdings Ltd has announced the commissioning of an additional Battery Energy Storage System (BESS) component. This new operational asset comprises a capacity of 17.91 MW / 74.323 MWh, indicating an expansion of the company's energy storage capabilities and operational portfolio.
- 2026-10-21 [Nomura's 'Buy' Rating and Growth Outlook; +0.95/-0.0]: Global brokerage Nomura has initiated coverage on ACME Solar Holdings Ltd. with a 'Buy' rating and a target price of Rs. 505, indicating a 21% upside from its current market price. Nomura forecasts robust revenue and EBITDA Compound Annual Growth Rates (CAGRs) of 66% and 65% respectively between FY26 and FY29. This positive outlook is underpinned by ACME Solar's strategic transition towards Firm a
- 2026-10-19 [ACME Solar Secures 300 MW/1,200 MWh Peak Supply PPA with SECI; +0.9/-0.05]: ACME Solar Holdings Ltd. has signed a Power Procurement Agreement (PPA) with the state-owned Solar Energy Corporation of India Limited (SECI) for 300 MW/1,200 MWh of assured peak supply. This FDRE-IX tranche project, awarded to ACME Solar in August, will combine solar and battery energy storage to provide 4 MWh per MW for four hours daily during non-solar periods, maintaining 90% monthly availabil
- 2026-10-16 [Power Purchase Agreement for Peak Power Project; +0.8/-0.05]: ACME Solar Holdings Ltd has executed a Power Purchase Agreement (PPA) with the Solar Energy Corporation of India (SECI) for an assured peak power project. This agreement secures a contract capacity of 300 MW at a tariff of 6 rupees per unit.
- 2026-10-15 [Brokerage Coverage & Strategic Shift; +0.85/-0.05]: Axis Capital has initiated coverage on ACME Solar Holdings with a 'buy' rating and a target price of 550 rupees. This positive outlook is based on ACME's strategic transition from a traditional solar independent power producer (with 3 GW operational capacity) to a developer of complex renewable energy projects, incorporating significant Battery Energy Storage Systems (BESS). The brokerage projects
- 2026-10-08 [Strong Growth & Strategic Shift to High-Value Renewables; +0.8/-0.0]: Anand Rathi identifies ACME Solar as having the 'strongest growth trajectory' among peers, targeting 10-11GW capacity by FY30e (40-60% CAGR). The company is strategically transitioning from a plain-solar IPP to a higher-value dispatchable renewable platform (FDRE, hybrid, BESS), aiming for 8.4GW by FY29E. This shift is expected to drive robust financial performance with projected CAGRs of 64.5% (r
- 2026-10-08 [High Debt-Funded Capex and Execution Risk; +0.0/-0.8]: ACME's ambitious expansion plans involve substantial financial risk, with nearly Rs.43,300 crore in largely debt-funded capital expenditure. This is projected to elevate the net debt-to-equity ratio to approximately 3.9 times, making successful project execution "critical" for the company's financial stability and growth realization.
- 2026-10-08 ["Hold" Recommendation Due to Valuation & Limited Near-Term Upside; +0.0/-0.3]: Anand Rathi has issued a "hold" recommendation for ACME Solar Holdings, setting a target price of Rs.449. The brokerage firm indicates that the current valuation already incorporates a significant portion of the company's visible growth, thereby limiting its potential for near-term stock price appreciation.
- ... 6 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Operational capacity and additions** (`capacity_gw`, shared; infra / renewable_ipp): GW operational; additions vs the FY guide. row in B: 2,990 MW (Q2 FY27, ok)
- **Contracted pipeline** (`contracted_pipeline_gw`, shared; infra / renewable_ipp): GW with PPA/PSA signed vs awarded but unsigned. row in B: 7.3 GW (Q2 FY27, ok)
- **CUF** (`cuf`, shared; infra / renewable_ipp): solar and wind CUF vs the previous year (weather-adjusted where disclosed). row in B: 27.8% % (Q2 FY27, ok)
- **Leverage** (`net_debt_to_ebitda`, shared; infra / renewable_ipp): net debt / EBITDA; refinancing. row in B: 3.6x x (Q2 FY27, ok)
- **Profit (low weight)** (`ebitda`, shared; infra / renewable_ipp): EBITDA growth. row in B: 874 Rs cr (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

