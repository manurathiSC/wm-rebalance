# ANANTRAJ: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); broker (none this quarter)

**Anant Raj Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ANANTRAJ/`.

- **ai_dc** (SCNM_0027): held, start weight 6.41%; sub-sector **dc_platforms** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ANANTRAJ.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ANANTRAJ
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json", kind: deck, period: "Q2 FY27 / H1 FY27 (deck; cover letter dated 28 Oct 2026)", doc_date: 2026-10-28}
business_type: realty_developer
template_fit: partly_fits
template_fit_reason: "Residential and commercial projects are realty (sold or leased), valued on NAV. Data centres and cloud (Ashok Cloud) are about 17% of Q2 revenue (d) 115.41 / 661.53 and are a separate infrastructure business. Hotels and leased commercial space (annuity) are not split out in revenue, so the rent_owner part is not sized."
template_fit_source: "deck p.8 (DC revenue); deck p.14, p.23-24 (annuity assets)"
segments:
  - {name: "Residential (Sector 63A Gurugram and other sites)", what_it_does: "Luxury apartments, independent floors, plots and villas, group housing (The Estate Floors, Ashok Estate, The Estate Apartments, The Estate Residences, Anant Raj Estate Phases IV and V, The Estate One upcoming)", share: "not_in_this_document (no split of revenue by segment)", base: "n/a", source: "deck p.16, p.18-20"}
  - {name: "Affordable housing (Aashray II, Tirupati, AP)", what_it_does: "Affordable housing: 1,848 units on 10.14 acres; completion expected June 2027; 2,663 affordable units already completed", share: "not_in_this_document", base: "n/a", source: "deck p.14, p.20"}
  - {name: "Commercial leasing (Ashok Tower, Sector 44, Anant Raj Tech Park Panchkula)", what_it_does: "Leased commercial space; Sector 44 building fully leased; Panchkula part leased; Ashok Tower under development", share: "not_in_this_document", base: "n/a", source: "deck p.23"}
  - {name: "Hotels (Bel-La Monde, Chattarpur; Bellanta Resorts)", what_it_does: "Operating hotels with leased space: 70,000 sq ft and 90,000 sq ft operational; FSI expansion planned", share: "not_in_this_document", base: "n/a", source: "deck p.24"}
  - {name: "Data centres and cloud (Ashok Cloud, to be demerged)", what_it_does: "Colocation and cloud (IaaS, AI-ready), MeitY sovereign cloud empanelment; 28 MW IT load live (21 MW Manesar + 7 MW Panchkula)", share: "Rs 115.41 cr = 17.4% of Q2 revenue (d) 115.41 / 661.53; H1 Rs 205.41 cr", base: "Q2 FY27 revenue from operations (incl. DC)", source: "deck p.8, p.10, p.29"}
  - {name: "Anant Raj Cloud Singapore Pte. Ltd.", what_it_does: "Wholly owned subsidiary to source clients from Singapore and Southeast Asia; MoU with Government of Haryana and Orange Business Services Singapore", share: "not_in_this_document", base: "n/a", source: "deck p.10, p.11"}
  - {name: "Joint development receipts (Birla Navya, developed and sold by Birla Estates)", what_it_does: "Anant Raj's share of a project developed and sold by Birla Estates; company estimate Rs 1,000 cr across all phases", share: "not_in_this_document", base: "n/a", source: "deck p.20"}
company_leads_with:
  - {fact: "Q2 FY27 revenue Rs 661.53 cr, +4.87% YoY; EBITDA Rs 215.37 cr, +21.04% YoY (EBITDA includes other income); PAT Rs 156.49 cr, +13.25% YoY", period: "Q2 FY27", base: "not stated (includes DC)", source: "deck p.8"}
  - {fact: "Data centre, infrastructure and allied services revenue Rs 115.41 cr in Q2 and Rs 205.41 cr in H1", period: "Q2 FY27 / H1 FY27", base: "not stated", source: "deck p.8"}
  - {fact: "Composite scheme: data-centre and cloud business to be demerged into Ashok Cloud; 1 Ashok Cloud share (FV Rs 2) for each Anant Raj share (FV Rs 2) on the record date; scheme filed with NSE and BSE, NOCs awaited", period: "Oct 2026", base: "n/a", source: "deck p.10, p.12"}
  - {fact: "Data centre IT load: 28 MW live; target 63 MW by end FY27 (35 MW to be added at Manesar and Rai); 357 MW by FY2031-32", period: "FY27 to FY32", base: "IT load", source: "deck p.10, p.29, p.33"}
  - {fact: "The Estate One: 352 units on 5.09 acres, 1.22 msf built-up, est. revenue Rs 2,180 cr; RERA obtained, 'ready for launch'", period: "Oct 2026", base: "n/a", source: "deck p.9, p.20, p.21"}
  - {fact: "Rating upgraded by Infomerics to A- Stable; IVR long-term A-/Stable and short-term A2+", period: "H1 FY27", base: "n/a", source: "deck p.8"}
  - {fact: "Net debt fell from Rs 306 cr (FY24) to Rs 50 cr (FY25); FY26 dividend 50% of face value vs 36.5% in FY25", period: "FY25 / FY26", base: "not stated", source: "deck p.7"}
kpis:
  - {id: revenue_q2, name_in_document: "Revenue from Operations (including income from Data Centers)", unit: "Rs cr", disclosed: yes, where: "deck p.5 (chart), p.8", kind: own, latest: {value: 661.53, period: "Q2 FY27", base: "not stated", source: "deck p.8"}}
  - {id: ebitda_q2, name_in_document: "EBITDA (includes other income)", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.8", kind: own, latest: {value: 215.37, period: "Q2 FY27", base: "includes other income", source: "deck p.8"}}
  - {id: ebitda_margin_q2, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 31.72, period: "Q2 FY27", base: "total income incl. other income (implied, d)", source: "deck p.8"}}
  - {id: pbt_q2, name_in_document: "PBT", unit: "Rs cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 187.78, period: "Q2 FY27", base: "not stated", source: "deck p.8"}}
  - {id: pat_q2, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.8", kind: own, latest: {value: 156.49, period: "Q2 FY27", base: "not stated", source: "deck p.8"}}
  - {id: pat_margin_q2, name_in_document: "PAT margin", unit: "%", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 23.05, period: "Q2 FY27", base: "total income incl. other income (implied, d)", source: "deck p.8"}}
  - {id: dc_revenue_q2, name_in_document: "Revenue from Data Center, Infrastructure and Allied services", unit: "Rs cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 115.41, period: "Q2 FY27", base: "not stated", source: "deck p.8"}}
  - {id: dc_revenue_h1, name_in_document: "Revenue from Data Center, Infrastructure and Allied services (H1)", unit: "Rs cr", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 205.41, period: "H1 FY27", base: "not stated", source: "deck p.8"}}
  - {id: revenue_h1, name_in_document: "H1 revenue", unit: "Rs cr", disclosed: yes, where: "deck p.6 (chart), p.8 (text)", kind: own, latest: {value: 1293, period: "H1 FY27", base: "not stated", source: "deck p.6"}}
  - {id: ebitda_h1, name_in_document: "EBITDA H1 (includes other income)", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.8", kind: own, latest: {value: 418.11, period: "H1 FY27", base: "includes other income", source: "deck p.8"}}
  - {id: pat_h1, name_in_document: "PAT H1", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.8", kind: own, latest: {value: 305.68, period: "H1 FY27", base: "not stated", source: "deck p.8"}}
  - {id: operational_dc_capacity, name_in_document: "Operationalised data centre campuses (combined capacity)", unit: "MW IT load", disclosed: yes, where: "deck p.10, p.29", kind: own, latest: {value: 28, period: "Oct 2026", base: "IT load", source: "deck p.10"}}
  - {id: dc_capacity_target_fy27, name_in_document: "Expected aggregate IT load by end of FY 2026-27", unit: "MW IT load", disclosed: yes, where: "deck p.10, p.33 (35 MW incremental)", kind: own, latest: {value: 63, period: "FY27 target", base: "IT load", source: "deck p.10"}}
  - {id: roe, name_in_document: "Return on Equity", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 9.6, period: "FY26", base: "not stated", source: "deck p.7"}}
  - {id: roce, name_in_document: "Return on Capital Employed", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 9.3, period: "FY26", base: "not stated", source: "deck p.7"}}
  - {id: net_debt, name_in_document: "Net Debt", unit: "Rs cr", disclosed: yes, where: "deck p.7 (chart to FY25 only)", kind: own, latest: {value: 50, period: "FY25", base: "not stated", source: "deck p.7"}}
  - {id: dividend_pct_fv, name_in_document: "Dividend (% of face value)", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 50, period: "FY26", base: "% of face value", source: "deck p.7"}}
  - {id: land_bank, name_in_document: "Prime, debt-free land in Delhi-NCR", unit: "acres", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 320, period: "Oct 2026", base: "n/a", source: "deck p.14"}}
  - {id: completed_area, name_in_document: "Completed residential and commercial projects", unit: "msf", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 11.30, period: "Oct 2026", base: "n/a", source: "deck p.14"}}
  - {id: commercial_leasable_claim, name_in_document: "Annuity commercial leasable area (fully leased per deck)", unit: "msf", disclosed: yes, where: "deck p.34", kind: own, latest: {value: 1.92, period: "not stated", source: "deck p.34 (see flags)"}}
guidance:
  - {item: "Revenue and profit guidance", status: not_in_this_document, value: null, source: "deck (whole); concall MISSING for Q2FY27, not read"}
  - {item: "DC IT load: 63 MW by end FY27; 357 MW by FY2031-32", status: given, value: "63 MW (end FY27); 357 MW (FY2031-32); roadmap shows 107 MW and 357 MW by 2032", source: "deck p.10, p.26"}
  - {item: "Ashray II (Tirupati) completion", status: given, value: "June 2027; projected revenue Rs 350 cr", source: "deck p.20"}
  - {item: "Ashok Tower completion", status: given, value: "FY2029; lease rental expected Rs 100 per sq ft per month", source: "deck p.23"}
  - {item: "Another group housing licence", status: given, value: "expected in Q3 of the current year (deck Oct 2026); not confirmed in pack", source: "deck p.9"}
  - {item: "Anant Raj Estate Phase V approvals (9.11875 acres)", status: given, value: "expected in Q4 FY27", source: "deck p.9"}
  - {item: "Birla Navya Phase III deliveries (project of Birla Estates; drives Anant Raj's joint development receipts)", status: given, value: "planned by end FY28 (deck p.9); third phase completion by April 2027 (deck p.20)", source: "deck p.9, p.20"}
  - {item: "Anant Raj's expected cash flow from the Birla Navya joint development (Avarna)", status: given, value: "Rs 1,000 cr across all phases (incl. received and to be received, company's estimate)", source: "deck p.20"}
  - {item: "Capacity of 50 MW Andhra Pradesh DC: direct investment", status: given, value: "about Rs 4,500 cr by ARCPL in 2 phases", source: "deck p.29"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [nav, presales_vs_guide]
  cross_check: [pb, implied_dc_value]
  not_used: ["pe_ltm and pe_on_5y_avg_eps (group P/E mixes a developer with a data centre business; revenue booked on completion)", "ev_ebitda_ttm on group numbers (inventory and non-DC income distort it)"]
  reason: "Developer with a data centre business to be demerged: value the realty and the data centre parts separately, not on one group multiple."
  follows: "realty/residential_developers note section 4 for the realty part and ai_dc/dc_platforms note section 4 for the DC part (sum of the parts, implied DC value as cross-check). Birla Navya is a Birla Estates project: Anant Raj holds only joint-development receipts, kept as a small separate part, not read as pre-sales."
  sotp_parts:
    - {part: "Realty (residential, affordable, hotels, commercial leasing, land bank)", method: "nav and pre-sales", input: "project estimated revenue, hotel expansion rentals, land bank (deck p.14, p.19-24); no pre-sales guide in profile"}
    - {part: "Data centres and cloud (Ashok Cloud, to be demerged)", method: "ev per contracted MW against build cost, or DCF of contracted rent", input: "live MW and AP 50 MW project cost (deck p.29); demerger ratio (deck p.12); contracted MW and DC revenue not_in_profile"}
    - {part: "Birla Navya joint-development receipts (Birla Estates project)", method: "present value of the company's estimated receipts across phases, small part at most", input: "company estimate across all phases (deck p.20); timing of receipts not_in_profile"}
  needs_input: ["nav: company NAV not computed by code; not in valuation_inputs", "presales_vs_guide: from deck/concall, not computed by code; no guide in profile", "implied_dc_value: not computed by code; needs share price and share count, not in profile (code uses workbook market cap)", "sotp: DC contracted MW (as against live MW) and DC EBITDA not_in_profile", "sotp: Birla Navya receipt timing and discount basis not_in_profile", "net_debt_cr: only FY25 net debt in deck (p.7); FY26 not in deck, code uses Mar-26 freeze", "demerger: record date not stated; the holder's split after the demerger is unconfirmed"]
valuation_inputs:
  - {fact: "Net debt Rs 50 cr at FY25 (FY24 Rs 306 cr, FY21 Rs 1,626 cr); FY26 net debt not in the deck", balance_sheet_date: "FY25 (March year-end not stated in deck)", base: "not stated", source: "deck p.7"}
  - {fact: "Estimated revenue (company estimates, not guidance): The Estate One Rs 2,180 cr (0.90 msf saleable); another luxury group housing Rs 2,886 cr (1.20 msf saleable); The Estate Apartments Rs 750 cr; Aashray II Rs 350 cr", base: "project level", source: "deck p.19, p.20"}
  - {fact: "The Estate Residences: 248 units, 0.99 msf saleable, achieved average selling price Rs 18,000 per sq ft", base: "project level", source: "deck p.20"}
  - {fact: "Hotel expansion: Bel-La Monde additional rental Rs 55 cr p.a. after completion (4.90 lakh sq ft, FSI approved); Bellanta Rs 75 cr p.a. after FSI approval", base: "project level", source: "deck p.24"}
  - {fact: "Ashok Tower: 1.6 lakh sq ft, lease rental expected Rs 100 per sq ft per month (d) = Rs 19.2 cr p.a. at full lease", base: "project level, not yet leased", source: "deck p.23"}
  - {fact: "Anant Raj Cloud AP 50 MW: investment about Rs 4,500 cr (d) = Rs 90 cr per MW of IT load", base: "project level", source: "deck p.29"}
  - {fact: "Demerger ratio: 1 Ashok Cloud share (FV Rs 2) for each Anant Raj share (FV Rs 2) held on record date; record date not stated", base: "n/a", source: "deck p.12"}
  - {fact: "Share count, share price and market cap: not in this document (no broker report, no market data in pack)", base: "n/a", source: "not_in_this_document (deck whole)"}
  - {fact: "Land: about 320 acres of prime debt-free land in Delhi-NCR; 5.25 acres greenfield at AP with FSI 0.6 msf", base: "n/a", source: "deck p.14, p.29"}
break_signals:
  - {signal: "Other income is inside EBITDA and PAT growth; deck footnote says so, and the deck says the operating margin rose by 395.65 bps", source: "deck p.5, p.8"}
  - {signal: "Data-centre revenue Rs 115.41 cr in Q2 is 17.4% of revenue (d); the rest of revenue is not split by segment", source: "deck p.8"}
  - {signal: "Live DC base 28 MW; ramp to 63 MW by end FY27 needs 35 MW more in the same year", source: "deck p.10, p.33"}
  - {signal: "Approvals still open: another group housing licence (Q3), Phase V approvals (Q4 FY27), FSI approval for Hotel Bellanta (after receipt)", source: "deck p.9, p.24"}
  - {signal: "ROE fell from 10.2% (FY25) to 9.6% (FY26) while ROCE rose to 9.3%", source: "deck p.7"}
  - {signal: "Ashok Tower under development, completion FY2029; Ashray II at Tirupati; AP and Rai DC capacity not yet built", source: "deck p.23, p.20, p.29"}
  - {signal: "Scheme of arrangement: NOCs from stock exchanges and SEBI still awaited", source: "deck p.10"}
web_facts: []
flags:
  - {type: total_mismatch, detail: "Leasable area: deck p.34 says 1.92 msf commercial leasable, 'fully leased under long-term agreements'; deck p.23 says Anant Raj Tech Park Panchkula part of building is leased, and Ashok Tower is not built. Listed operating leasable areas on p.23-24 sum to (d) 0.12 + 0.44 + 0.07 + 0.09 = 0.72 msf"}
```

## B. KPI values for ANANTRAJ (`cycles/2026Q4/data/kpi/kpi_values.csv`, 49 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 662 | 631 (Q2 FY26) | 631 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 198 | 168 (Q2 FY26) | 183 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 30 | 27 (Q2 FY26) | 29 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 17 | 10 (Q2 FY26) | 19 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 1 | 3 (Q2 FY26) | 1 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 26 | 11 (Q2 FY26) | 16 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 188 | 164 (Q2 FY26) | 185 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 156 | 138 (Q2 FY26) | 149 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 4.36 | 4.02 (Q2 FY26) | 4.16 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 16.7938 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 680.547 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 2150.39 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 599.538 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 57.4246 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_q2 |  | Q2 FY27 | 661.53 | 631 (Q2 FY26; p.5) | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | revenue from operations incl. data centre income; chart p.5 shows 662; py from Q2FY26 bar label on p5 (rounded as printed, includes Data Cen |
| ebitda_q2 |  | Q2 FY27 | 215.37 | 178 (Q2 FY26; p.5) | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | EBITDA includes other income (deck note); py from Q2FY26 bar label on p5; EBITDA includes other income per footnote; Q1 FY27 not printed; se |
| ebitda_margin_q2 |  | Q2 FY27 | 31.72% | 27.76% (Q2 FY26; p.8) | not disclosed |  | % | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | EBITDA margin as printed by company; py from p8 text: up 395.65 bps YoY from 27.76 percent; Q1 FY27 margin not printed; searched deck only |
| pbt_q2 |  | Q2 FY27 | 187.78 | not disclosed | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | Q2 FY26 PBT value not printed (p8 gives only 14.20 percent YoY growth); Q1 FY27 not printed; searched deck only |
| pat_q2 |  | Q2 FY27 | 156.49 | 138 (Q2 FY26; p.5) | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | chart p.5 shows 156; py from Q2FY26 bar label on p5; Q1 FY27 not printed; searched deck only |
| pat_margin_q2 |  | Q2 FY27 | 23.05% | 21.56% (Q2 FY26; p.8) | not disclosed |  | % | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | PAT margin as printed by company; py from p8 text: up 148.82 bps YoY from 21.56 percent; Q1 FY27 not printed; searched deck only |
| dc_revenue_q2 |  | Q2 FY27 | 115.41 | not disclosed | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | Data Center, Infrastructure and Allied services revenue; Q2 FY26 Data Center revenue not printed; Q1 FY27 not printed; searched deck only |
| dc_revenue_h1 |  | H1 FY27 | 205.41 | not disclosed |  |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | Data Center, Infrastructure and Allied services revenue, H1 table; H1 FY26 Data Center revenue not printed; pq not defined for H1 line; sear |
| revenue_h1 |  | H1 FY27 | 1,293 | 1,223 (H1 FY26; p.6) |  |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.6 | 2026-10-28 | extract | ok | value from H1 chart p.6; p.8 H1 text prints 1,223.20 with garbled YoY 1,292.93 % (1,223 is the H1 FY26 chart value); chart used as it agrees |
| ebitda_h1 |  | H1 FY27 | 418.11 | 339 (H1 FY26; p.6) |  |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | EBITDA includes other income (deck note); chart p.6 shows 418; py from H1FY26 bar label on p6; EBITDA includes other income; pq not defined  |
| pat_h1 |  | H1 FY27 | 305.68 | 264 (H1 FY26; p.6) |  |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | chart p.6 shows 306; py from H1FY26 bar label on p6; pq not defined for H1 line |
| operational_dc_capacity |  | Oct 2026 | 28 | not disclosed | not disclosed | not disclosed | MW IT load | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.10 | 2026-10-28 | extract | ok | two campuses operationalised; p.29 splits it as 21 MW and 7 MW; Year-ago or prior-quarter operational MW not printed as a same-period line ( |
| dc_capacity_target_fy27 |  | FY27 target | 63 | not disclosed | not disclosed | not disclosed | MW IT load | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.10 | 2026-10-28 | extract | ok | expected aggregate IT load by end FY 2026-27; p.33 cites 35 MW incremental; FY27 target has no prior-period figure printed; searched deck on |
| roe |  | FY26 | 9.6% | 10.2% (FY25; p.7) |  | 9.6% (FY26; p.7) | % | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.7 | 2026-10-28 | extract | ok | Return on Equity chart, FY26 bar; py from ROE chart FY25=10.2% on p7; pq not defined for FY line |
| roce |  | FY26 | 9.3% | 8.8% (FY25; p.7) |  | 9.3% (FY26; p.7) | % | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.7 | 2026-10-28 | extract | ok | Return on Capital Employed chart, FY26 bar; py from ROCE chart FY25=8.8% on p7; pq not defined for FY line |
| net_debt |  | FY25 | 50 | 306 (FY24; p.7) |  | not disclosed | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.7 | 2026-10-28 | extract | ok | net debt chart; deck prints FY25 as its last bar; py from Net Debt chart FY24=306 on p7; pq not defined for FY line; FY26 net debt not in de |
| dividend_pct_fv |  | FY26 | 50% | 36.50% (FY25; p.7) |  |  | % of face value | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.7 | 2026-10-28 | extract | ok | dividend as % of face value (deck footnote); py from Dividend chart FY25=36.50% on p7 (percent of face value); pq not defined for FY line |
| land_bank |  | Oct 2026 | ~320 | not disclosed | not disclosed | not disclosed | acres |  | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.14 | 2026-10-28 | extract | ok | prime debt-free land in Delhi-NCR; No year-ago or prior-quarter land bank figure printed (p14 gives ~320 acres only); searched deck only; ye |
| completed_area |  | Oct 2026 | 11.30 | not disclosed | not disclosed | not disclosed | msf |  | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.14 | 2026-10-28 | extract | ok | completed residential and commercial projects; No year-ago or prior-quarter completed area printed (p14 gives 11.30 msf only); searched deck |
| commercial_leasable_claim |  | not stated | 1.92 | not disclosed | not disclosed | not disclosed | msf | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.34 | 2026-10-28 | extract | ok | deck states 1.92 million sq ft commercial leasable area, fully leased under long-term agreements; Period not stated on the line and no prior |
| dc_capacity_mw | yes | Q2 FY27 | 28 | not disclosed | not disclosed | not disclosed | MW | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.10 | 2026-10-28 | extract | ok | operational IT load 28 MW; 63 MW expected by end FY27 and 357 MW by FY2031-32 (p.10); Year-ago or prior-quarter operational DC MW not printe |
| dc_contracted_mw | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck (concall not in pack); no contracted or pre-leased MW printed |
| dc_revenue_ebitda | yes | Q2 FY27 | 115.41 | not disclosed | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.8 | 2026-10-28 | extract | ok | DC revenue Q2 FY27 (H1 205.41 Rs cr); no DC EBITDA or rent per MW printed; Current value copied as printed is Data Center revenue (115.41);  |
| dc_capex_funding | yes | Q2 FY27 | 4,500 | not disclosed | not disclosed |  | Rs cr | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.29 | 2026-10-28 | extract | ok | approx. direct investment for the 50 MW Andhra Pradesh DC (2 phases); funding split not printed; Value is the planned 4,500 Cr investment fo |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_and_profit_guidance | not given |  |  |  | not_disclosed | searched deck (concall not in pack); no revenue or profit guidance printed |
| guidance_dc_it_load_63_mw_by_end_fy27_357_mw_by_f | 63 MW by end of FY 2026-27; 357 MW by FY 2031-32 | FY27 and FY2031-32 | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.10 | 2026-10-28 | ok | p.26 roadmap also shows 357 MW by 2032 |
| guidance_ashray_ii_tirupati_completion | Completion is expected in June 2027 | June 2027 | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.20 | 2026-10-28 | ok | Aashray 2, Tirupati; 1,848 units; projected revenue Rs 350 Cr |
| guidance_ashok_tower_completion | Target date of completion: FY2029 | FY2029 | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.23 | 2026-10-28 | ok | Ashok Tower, Gurugram |
| guidance_another_group_housing_licence | expected to be received in Q3 of the current year | Q3 of the current year | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.9 | 2026-10-28 | ok | licence for another group housing, 6.38 acres, Sector 63A |
| guidance_anant_raj_estate_phase_v_approvals_9_118 | expected to be received in Q4 FY27 | Q4 FY27 | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.9 | 2026-10-28 | ok | Phase V approvals for 9.11875 acres |
| guidance_birla_navya_phase_iii_deliveries_project | Deliveries for Phase III are planned by end of FY28 | end of FY28 | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.9 | 2026-10-28 | ok | Birla Navya is a Birla Estates project; no Birla Navya sales are Anant Raj's |
| guidance_anant_raj_s_expected_cash_flow_from_the_ | Expected cash flow of ₹1,000 Cr* across all phases | all phases | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.20 | 2026-10-28 | ok | Avarna / Birla Navya JV; footnote: estimated cash flow for Anant Raj incl. received and to be received amounts; joint-development receipts,  |
| guidance_capacity_of_50_mw_andhra_pradesh_dc_dire | approx. direct investment of Rs. 4,500 Cr by ARCPL | not stated | ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json: p.29 | 2026-10-28 | ok | 50 MW IT load Andhra Pradesh DC, 2 phases; no period printed |

**Profile may be stale** (fetch agent, 2026-10-28): Composite scheme of arrangement: demerger of data centre and cloud business into Ashok Cloud Ltd., 1 share for every 1 Anant Raj share; filed with NSE and BSE (p.26) (source ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['nav', 'presales_vs_guide']; cross-check: ['pb', 'implied_dc_value']; not used: ['pe_ltm and pe_on_5y_avg_eps (group P/E mixes a developer with a data centre business; revenue booked on completion)', 'ev_ebitda_ttm on group numbers (inventory and non-DC income distort it)']
- reason: Developer with a data centre business to be demerged: value the realty and the data centre parts separately, not on one group multiple.; follows: realty/residential_developers note section 4 for the realty part and ai_dc/dc_platforms note section 4 for the DC part (sum of the parts, implied DC value as cross-check). Birla Navya is a Birla Estates project: Anant Raj holds only joint-development receipts, kept as a small separate part, not read as pre-sales.; needs input: ['nav: company NAV not computed by code; not in valuation_inputs', 'presales_vs_guide: from deck/concall, not computed by code; no guide in profile', 'implied_dc_value: not computed by code; needs share price and share count, not in profile (code uses workbook market cap)', 'sotp: DC contracted MW (as against live MW) and DC EBITDA not_in_profile', 'sotp: Birla Navya receipt timing and discount basis not_in_profile', 'net_debt_cr: only FY25 net debt in deck (p.7); FY26 not in deck, code uses Mar-26 freeze', "demerger: record date not stated; the holder's split after the demerger is unconfirmed"]

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 16091.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -1545.7 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 2150.39 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 718.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/ANANTRAJ/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 14546.2 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 20.26 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 26.8405 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 52.26 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 8.5568 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.963 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 8.5568 (DB freeze 2026-12-04) |
| pb | 2.7799 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.22 | % | ok | screener | stocks/ANANTRAJ/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 16,092 cr; rank (trading universe) 434; GICS Real Estate Development; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 462 cr | 59 cr | 12.8 | 55 cr | 1.69 | 2.1 | 0.49 | 423 cr | 422 cr |
| 2023 | 957 cr | 181 cr | 18.9 | 151 cr | 4.66 | 5.5 | 0.39 | -6 cr | -48 cr |
| 2024 | 1,483 cr | 316 cr | 21.3 | 266 cr | 8.12 | 8.2 | 0.17 | -26 cr | -69 cr |
| 2025 | 2,060 cr | 461 cr | 22.4 | 426 cr | 12.44 | 10.9 | 0.12 | 97 cr | 20 cr |
| 2026 | 2,512 cr | 607 cr | 24.2 | 557 cr | 15.87 | 11.2 | 0.12 | -435 cr | -638 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 600 cr; 1y / 3y TTM NI CAGR 21.551 / 43.318; quality comment: valid data
- Net cash Rs 1,546 cr at 31-Mar-26 (total debt 681 - cash 2,226, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,150 cr at 30-Sep-26; gross debt FY21 1,663, FY22 1,283, FY23 1,104, FY24 627, FY25 482, FY26 681. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.78; P/E 26.8; fwd P/E 1y / 2y 22.2 / 17.3
- Estimates: FY1 revenue growth 27.277; FY1 / FY2 EPS growth 19.687 / 53.628
- Price: close 447.15; change 1m / 3m / 6m / 1y -0.0% / -23.9% / -18.4% / -22.4%; distance from 52-week high -31.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 57.42% (0.00 pp), MF 3.08% (0.05 pp), FII 10.96% (0.22 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 24.8164, STG 51.7572, LTG 92.422, value 56.305, RS 1y 16.5625, momentum 8.9021; bottom-quintile: quality [cutoff: 0.98185, got: 0.9776], rs1yr [cutoff: 0.7344, got: 0.656], momentum [cutoff: 0.70165, got: 0.5387], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0854 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.3658 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 3.0844 | >= 2.5 |
| default probability (SDP) | 0.0594 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       change_3m [cutoff: -0.17797, got: -0.2393], quality_score [cutoff: 0.98185, got: 0.9776], rs1yr_score [cutoff: 0.7344, got: 0.656], momentum_score [cutoff: 0.70165, got: 0.5387], .
Liquidity: avg Rs 117.1134 cr/day; % days 100; one-mil % 0.0854; max 0.3658.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ANANTRAJ/quarterly.csv` <- https://www.screener.in/company/ANANTRAJ/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 513.0 | 54.0 | 113.0 | 22.0 | 11.0 | 114.0 | 106.0 | 3.09 |
| Dec 2024 | 535.0 | 36.0 | 134.0 | 25.0 | 9.0 | 132.0 | 110.0 | 3.23 |
| Mar 2025 | 541.0 | 22.0 | 142.0 | 26.0 | 10.0 | 141.0 | 119.0 | 3.46 |
| Jun 2025 | 592.0 | 26.0 | 151.0 | 25.0 | 10.0 | 150.0 | 126.0 | 3.67 |
| Sep 2025 | 631.0 | 23.0 | 168.0 | 27.0 | 10.0 | 164.0 | 138.0 | 4.02 |
| Dec 2025 | 642.0 | 20.0 | 170.0 | 26.0 | 19.0 | 172.0 | 144.0 | 4.01 |
| Mar 2026 | 647.0 | 20.0 | 167.0 | 26.0 | 29.0 | 175.0 | 149.0 | 4.07 |
| Jun 2026 | 631.0 | 7.0 | 183.0 | 29.0 | 19.0 | 185.0 | 149.0 | 4.16 |
| Sep 2026 | 662.0 | 5.0 | 198.0 | 30.0 | 17.0 | 188.0 | 156.0 | 4.36 |

## 3. Return since the last rebalance

- ai_dc: -24.7% (2026-09-17 -> 2026-12-03); vs benchmark -30.9 pp; contribution -1.58 pp; sub-sector -3.4 pp; stock-specific -27.4 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ANANTRAJ/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 6.8 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 7)
- no broker score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 6)
- Commissioning: Anant Raj operationalized two data center campuses totaling 28 MW — a concrete, revenue-generating capacity addition (Oct 28, 2026).
- Strategic partnership and market access: MoU signed by Anant Raj Cloud Singapore with Orange Business Services and the Government of Haryana to market Haryana-based cloud/data center services globally, tied to a 307 MW IT-load target across Manesar, Panchkula, and Rai (Oct 7, 2026).
- Data center traction quantified: DC revenue ramp from Rs 35.47 crore (Q2FY26) to Rs 90 crore (Q1FY27), ~14% of quarterly operating revenue; FY DC revenue target Rs 650 crore with potential Rs 1,200 crore at 63 MW (Sep 25, 2026).
- Corporate action intent: Company plans to carve out the data center business into a standalone entity; broker commentary cited ~16% upside on the announcement (Sep 25, 2026).
- Financial performance: September quarter consolidated net profit Rs 1.57 billion and revenue Rs 6.62 billion reported (Oct 28, 2026).
- Regulatory milestone: RERA registration received for residential project 'The Estate One', enabling project launch/sales (Oct 28, 2026).
- Deduplication note: Multiple articles repeat the same DC commissioning and RERA approval themes; these are treated as single underlying events.

**NNS (news negatives): 10** (previous 6)
- No items met the negative-margin filter (margin ≤ -0.2); all retrieved articles skew positive.
- Scan across all articles shows no enforcement/raid or fraud keywords (CBI, SEBI, ED, IT), no defaults/bankruptcy, and no regulatory penalties.
- No company-specific reports of disputes, missed milestones/guidance, market share loss, or executive departures within the window.
- Coverage is centered on capacity commissioning, strategic MoUs, revenue growth, and regulatory approvals — no genuine negative development identified.

## 6. Broker reports (S3 `aiBrokerReport_output/ANANTRAJ/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 710; Motilal Oswal Financial Services: Buy TP 710

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/ANANTRAJ/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json` (38 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=a2512159-2289-49d9-9269-e9ffdc3bca4d.pdf). Check the deck type on the cover before citing it as results.
- p5 [financial_data]: Anant Raj Limited's Q2 FY27 shows profitability growth materially outpacing top-line expansion — PAT rose to ₹156 Cr (+160% vs Q2FY24) while Revenue was ₹662 Cr (+99%), supported by EBITDA increasing to ₹215 Cr (+144%), signaling pronounced operating leverage. The magnitude of EBITDA and PAT expansion relative to revenue suggests margin improvement is a key driver, although the slide's footnote ('*Includes Other Income') implies some portion of net profit uplift may come from non-operating income rather than pure core-margin gains. The four-quarter progression (Revenue: 332 → 513 → 631 → 662₹ 
- p6 [financial_data]: Anant Raj Limited's H1 FY27 results show top-line scale with disproportionate profitability gains: revenue doubled versus H1 FY24 while EBITDA and PAT rose 165% and 178% respectively, indicating meaningful margin expansion and operating leverage. Revenue reached ₹1,293 Cr (from ₹648 Cr), EBITDA increased to ₹418 Cr (from ₹158 Cr) and PAT to ₹306 Cr (from ₹110 Cr), so profitability scaled faster than the top line. The EBITDA header carries an asterisk noting "Includes Other Income," which could be a contributor to the outsized EBITDA/PAT growth and should be reviewed in the detailed notes.
- p7 [financial_data]: Anant Raj Limited shows a coordinated improvement in returns and capital structure: net debt fell markedly from ₹1,626 Cr in FY21 to ₹50 Cr in FY25 while ROE expanded from 2.1% in FY22 to a peak of 10.2% in FY25 (9.6% in FY26) and ROCE rose to 9.3% by FY26. The simultaneous rise in dividend payout to 50% in FY26 alongside deleveraging indicates management is re-allocating freed cash toward shareholder returns rather than incremental leverage. The small divergence — ROE easing from 10.2% to 9.6% in FY26 while ROCE continued to climb — suggests improving capital efficiency on employed capital ev
- p8 [financial_data]: Anant Raj Limited reported H1 FY27 revenue of ₹ 1,223.20 Cr accompanied by an expanded EBITDA margin of 31.44% (up 421.14 bps YoY), indicating that top-line expansion in the half was matched by meaningful operating leverage. By comparison, Q2 revenue was ₹ 661.53 Cr (up 4.87% YoY) with a 31.72% EBITDA margin (up 395.65 bps YoY), while Data Center revenues of ₹ 115.41 Cr in Q2 and ₹ 205.41 Cr in H1 show the data-center business materially contributing to the half-year outperformance. The margin strength translated into earnings growth — H1 PBT/ PAT of ₹ 373.11 Cr and ₹ 305.68 Cr (up 18.52% and 
  - table 'Q2 FY27 Highlights' (₹ Cr): Highlights :: Revenue from Operations (including income from Data Centers) stood at ₹ 661.53 Cr, up 4.87% YoY; Revenue from Data Center, Infrastructure and Allied services stood at ₹ 115.41 Cr.; EBITDA stood at ₹ 215.37 Cr., up 21.04 % YoY.; EBITDA Margins for the quarter stood at 31.72 % up 395.65 bps YoY from 27.76 %; PBT grew by 14.20% YoY to ₹ 187.78 Cr; PAT grew by 13.25% YoY to ₹ 156.49 Cr; PAT Margins for the quarter stood at 23.05% up 148.82 bps YoY from 21.56 %; Infomerics Valuation and Rating Ltd. has upgraded rating of the Company to ‘A- Stable’ outlook.
  - table 'H1 FY27 Highlights' (₹ Cr): Highlights :: Revenue from Operations (including income from Data Centers) grew by ₹ 1,292.93 % YoY to ₹ 1,223.20 Cr.; Revenue from Data Center, Infrastructure and Allied services stood at ₹ 205.41 Cr.; EBIDTA stood at ₹ 418.11 Cr, up 23.49% YoY.; EBIDTA margins for the H1 FY26 stood at 31.44 % up 421.14 bps YoY from 27.23 %; PBT grew by 18.52 % YoY to ₹ 373.11 Cr; PAT grew by 15.75 % YoY to ₹ 305.68 Cr; PAT Margins stood at 22.99% up 174.82 bps YoY from 21.24 %; Credit Rating improved for Long Term IVR A -/Stable and Short Term IVR A2+
- p9 [strategic_overview]: Anant Raj's Real Estate pipeline shows tangible near-term supply and saleable-area expansion, with approvals and commencements across its Gurugram township (e.g., The Estate One: 5.09 acres / 352 units / 1.22 million sq. ft.; another group housing: 6.38 acres / approx. 1.20 million sq. ft.). The mix of recent commencements (Phase IV: 6.075 acres / ~5 lakh sq. ft.) and imminent approvals (Phase V: 9.11875 acres expected in Q4 FY27), together with delivered or nearly delivered assets (Birla Navya Phase I delivered; Ashok Estate: over 20 Acres / ~1.34 million sq. ft. nearing completion), implies 
  - table 'Real Estate Key Highlights' (): Item | Details :: The Estate One (RERA approval) | RERA approval for the new Group Housing , (The Estate One), spread across 5.09 acres of land in Sector 63 A, Gurugram has been received besides license and other approvals. The project, comprising 352 units, will have approximately built-up area potential of 1.22 million sq. ft. having mix of 3 BHK+SQ and 4 BHK+SQ with ultra-modern amenities and facilities. The Project is to be launched soon.; Another group housing (License pending) | License of another group housing over 6.38 acres in Sector 63 A, Gurugram, is at an advanced stage and expected to be received in Q3 of the current year. The project will have tentative saleable area of approx. 1.20 million sq. 
- p10 [operating_metrics]: Anant Raj Cloud Private Limited's infrastructure rollout has operationalized two data‑centre campuses (combined 28 MW) while targeting an aggressive long‑term aggregate IT load of 357 MW by FY 2031–32, implying a multi‑year buildout and sizeable future capex. The company has set an interim milestone of 63 MW by end‑FY 2026–27 with AI‑enabled infrastructure under the "Ashok Cloud" brand at Manesar and Panchkula, which shows a staged ramp where near‑term deployments must scale quickly to stay on the FY2031–32 pathway. Establishing Anant Raj Cloud Singapore Pte. Ltd. and signing an MoU with Orang
  - table 'Data Center & Cloud Services – Operational metrics' (MW): Metric | Value | Notes :: Operationalized data centre campuses (combined capacity) | 28 MW | two data Centre campuses operationalized; Target aggregate IT load capacity by FY 2031–32 | 357 MW | in North and South India; Expected aggregate IT load capacity by end of FY 2026–27 | 63 MW | with AI enabled Infrastructure/ Workload; Brand for additional cloud services | “Ashok Cloud” | at Manesar and Panchkula; expansion progressing as scheduled; AI enabled services commencement | current financial year | on track to commence AI enabled services; Anant Raj Cloud Singapore Pte. Ltd. | established | wholly owned subsidiary to source clients from Singapore, Southeast Asia and other global markets; Memorandum of Understanding 
- p11 [strategic_overview]: Anant Raj Limited — via its wholly owned Singapore subsidiary and a partnership with Orange Business Services — has executed an MoU with the Government of Haryana, signaling a deliberate move to convert regional data-centre capacity into a channel for international hosting demand and cross-border services. By pairing a government-backed local hosting proposition with a Singapore-based operating arm and an international network services partner, the company positions itself to increase its addressable market outside traditional real-estate operations, which implies an upcoming need for incremen
- p12 [corporate_structure]: Anant Raj Limited's strategic demerger separates its real estate & infrastructure assets from data centre and cloud operations and effects a one-for-one share distribution (eligible shareholders will receive 1 Ashok Cloud share for every 1 Anant Raj share), creating two pure-play listed entities intended to unlock independent market value. Consolidating all Data Centre & Cloud Services into Ashok Cloud centralises offerings (Data Centres, Cloud Services, AI-ready infrastructure, Sovereign Public Cloud, Co-location, DC & DR including migration and backup), which should simplify governance and i
  - table 'DEMERGER JOURNEY' (): Step | Description :: ANANT RAJ LIMITED | One integrated company; Composite Scheme of Arrangement | Approved by the Board of Directors; Consolidation of Data Centre & Cloud Services Business | Into a single entity; Strategic Demerger into Ashok Cloud Ltd. | Dedicated digital infrastructure platform
  - table 'ANANT RAJ LIMITED - REAL ESTATE & INFRASTRUCTURE' (): Offering / Activity :: Residential Townships; Luxury Housing; Commercial Developments; Hospitality; Infrastructure Development; Focused on execution excellence and sustainable growth in real estate and infrastructure
- p14 [strategic_overview]: Anant Raj Limited emphasizes a diversified operating footprint: 11.30 msf of completed residential and commercial projects sits alongside a 28 MW operational data center and cloud services, indicating a mix of traditional real-estate completions and infrastructure assets that can support recurring revenue. The company pairs scale (5 decades of experience and presence across 4 key states) with a meaningful land bank — ~320 acres of prime, debt-free land in Delhi‑NCR — which supports optionality for future development without immediate land financing needs. A completed portfolio that includes 2,
  - table 'Key highlights' (): Highlights :: 5 Decades of Excellence in Real Estate; Presence across 4 Key States of India; 28 MW Operational Data Center along with Cloud Services; Presence across ~320 Acres of Prime, Debt-Free Land in Delhi-NCR; 11.30 msf completed Residential and Commercial Projects; 2,663 Units of Affordable Housing – Completed
- p15 [strategic_overview]: Anant Raj Limited's strategic pivot from traditional real estate into data centers and cloud services accelerated materially from 2021, with a JV pedigree (Aditya Birla in 2019) and a 2024 Rs.1,100 cr. QIP that coincided with operationalising 28 MW IT load — evidence the company is directing capital into high‑capex digital infrastructure. The timeline shows this shift accompanied by continued residential and hospitality activity (Birla Navya, Anant Raj Estate Apartments, Birla Phase 4), implying management is balancing legacy development cashflows while scaling data‑center capacity. The 2020 d
  - table 'Timeline - 50 Years of Excellence: Real Estate Legacy & Proven Execution' (): Year | Event :: 1969-90 | Land Acquisition, Worked as Contractors for Govt. Projects; 1990-2010 | Developed Commercial & Hospitality Projects for Leasing; 2010 | Entered residential real estate & launched one of the largest township in Gurugram; 2012 | Forayed into low-cost housing; 2019 | JV with Aditya Birla Group; 2020 | Demerged*; 2021 | Launched Birla Navya and entered into Data Center Business | Launched Ashok Estate in Sec 63 A, Gurugram; 2022 | 
- p16 [strategic_overview]: Anant Raj Limited's business portfolio is segmented into a Residential Business and an Annuity Business, reflecting a deliberate balance between cyclical project sales (Residential Projects, Luxury Group Housing, *Affordable Housing, Plots & Villas) and recurring-income assets (Data Centers, Commercial Buildings, Hotels, IT Parks & Office Space). The residential arm's spread across luxury, affordable and plots/villas should moderate revenue volatility across housing cycles, while the annuity assets are positioned to generate steadier cashflows to fund development activity. Inclusion of Data Ce
- p18 [strategic_overview]: Anant Raj Limited's Residential Portfolio presents a mix of visible, deliverable assets and pipeline renders — five tiles are labelled 'Actual image/Actual picture' while two are explicitly 'Render image' and one lists a project location (Aashray II, Tirupati), indicating a blend of completed/in-construction projects and future developments. The presence of a named JV (Birla Navya JV) alongside both group and affordable housing tiles suggests the company is pursuing partnership routes and scale-oriented product types to diversify revenue sources. Inclusion of a 'Religious site' and standalone 
  - table 'Residential Portfolio - Projects' (): Project | Caption / note :: Ashok Estate | Actual image; Religious site | Actual image; Group Housing | Render image; The Estate Floors | Actual image; Affordable Housing Projects | Aashray II, Tirupati; Birla Navya JV | Actual picture; Plots & Villas Projects | Actual image; Next Group Housing | Render image
- p19 [pipeline_launches]: Anant Raj Estate in Sector 63A, Gurugram presents a staged portfolio — completed independent floors, sold plots across a 20.14‑acre Ashok Estate, and a luxury apartment launch in Q1 FY26 — linking completed asset conversions to an active near‑term revenue program from apartments. Ashok Estate shows fully realized development activity ("project successfully sold", infrastructure completed, possession delivered in record time) while The Estate Floors have Phase 1 completed and handed over, which together imply limited remaining build‑to‑sell exposure on those assets; by contrast The Estate Apart
  - table 'The Estate Floors (Golf Course Extension, Sector 63A, Gurugram)' (): Section | Details :: Project Highlight | 3-4 bhk luxury floors launched considering the potential demand for luxury homes; Project Status | Independent Floors
Phase 1: Completed, handed over & occupied
  - table 'Ashok Estate (Sector 63A, Gurugram)' (): Section | Details :: Project Highlight | Spread across 20.14 acres of land
Offerings include plots of various sizes; Project Status | Project successfully sold
Development of infrastructure completed
Possession delivered in record time; Expansion Outlook | Construction of dedicated club over 2 acres commenced
- p20 [strategic_overview]: Anant Raj Estate's flagship township combines concentrated near-term delivery with meaningful monetization: management cites expected cash flow of ₹1,000 Cr across phases while identified projects carry estimated revenues from ₹350 Cr (Aashray 2) to ₹2,886 Cr (another luxury group housing), implying substantial cash conversion potential as units complete. Construction is explicitly "in full swing" at The Estate Residences and Aashray 2 and Avarna's phased roll-out shows milestones (fourth phase launched March 2025; third phase completion by April 2027), indicating a clustered delivery window t
  - table 'Project summaries' (): Location | Project Name | Project Highlight | Project Status | Expansion Outlook :: Sector 63A, Gurugram | Avarna Independent Floors / Birla Navya | JV project with Birla Estate Private Ltd; 191 residential plots, planned in 4 phases with 764 luxury independent floors | Fourth phase launched in March 2025; First phase delivered and delivery of second phase commenced.; Completion of third phase by April 2027. | Expected cash flow of ₹1,000 Cr* across all phases; Sector 63A, Gurugram | The Estate Residences | High rise luxury residences with 248, 4 BHK units; Spread across 5.43 acres with saleable area of 0.99 msf. | Construction & development is in full swing; Achieved an impressive average selling price of ₹18,000/sq.ft. | Upcoming Luxury Group Housing (The Estate One) with
- p21 [pipeline_launches]: The Estate One packs 352 premium residences onto a 5.09-acre site in Sector 63A, Gurugram, and the combination of a limited land area with exclusively 3 BHK/4 BHK units signals a dense, amenity-led luxury product positioned to capture high-end demand in the Golf Course Extension Road micro-market. Securing a full suite of pre-launch approvals — Revised FAR, Green Building FAR, Zoning Plan, AAI clearance, Building Plan — plus RERA reduces execution and regulatory risk and supports an imminent market introduction. The integrated clubhouse and retail components complement the unit mix and locatio
  - table 'Project highlights' (): Attribute | Detail :: Project name | The Estate One; Status | Upcoming luxury residential development, proposed for launch shortly; Location | Sector 63A, Gurugram; within Anant Raj Estate, Golf Course Extension Road, Gurugram; Site area | 5.09 acres; Number of residences | 352 premium residences; Apartment mix | 3 BHK and 4 BHK; Staff accommodation | Dedicated staff accommodation; Positioning / amenities | Envisioned as an integrated lifestyle development with a clubhouse and retail amenities
- p23 [operating_metrics]: Anant Raj Limited’s portfolio mixes development-stage and cash-generating commercial assets: Ashok Tower (0.80 acres / 1,60,000 sq. ft.) is a development with explicit lease-rental guidance, while the Sector 44 and Panchkula assets (0.12 msf and 0.44 msf leasable) are largely operational and leased. The Sector 44 asset is LEED-certified and fully leased (built on 8,400 sq. mts.), and Panchkula already hosts a 7 MW data center with part-leased space while planning a 50 MW adjacent expansion, combining immediate rental cash flows with higher-margin data-center growth optionality. Ashok Tower's s
  - table 'Ashok Tower, Ashok Estate, Sector 63 A, Gurugram - Project Details' (): Detail :: To be developed in 0.80 acres having branded outlets and 2 Screen Multiplex; Comprises of commercial shops and offices having total space of 1,60,000 sq. ft.; To be operated on lease model; Lease rental expected: ₹.100 per sq.ft./month; Target date of completion: FY2029
  - table 'Commercial Building @ Sector 44, Gurugram - Project Details' (): Detail :: Built on a land area of 8,400 sq. mts.; Total leasable area of 0.12 msf.; LEED certified Grade A building; Fully operational & leased; Similar projects are proposed in Sector 63 A, Gurugram
- p24 [strategic_overview]: Anant Raj Limited's hotel assets combine modest current operational leasing (Anant Raj Center 1: 70,000 sq.ft; Anant Raj Center 2: 90,000 sq.ft) with a materially larger development runway (4.90 lakh sq.ft and 6.10 lakh sq.ft) and projected incremental rentals of ₹55 Cr and ₹75 Cr p.a., indicating that most near-term income upside is delivery- and approval-driven. Center 1 already has approval to increase FSI from 0.15 to 1.75 and is progressing construction, which makes its ₹55 Cr p.a. uplift more actionable; Center 2's ₹75 Cr p.a. upside remains conditional on securing the same FSI approval.
- p26 [operating_metrics]: Anant Raj Limited is targeting a step‑change in scale — a roadmap to 357 MW of data‑center IT load driven by phased expansion (21 → 50 → 107 → 357 MW) and concentrated additions of 200 MW at Rai plus 50 MW in Andhra Pradesh — all slated to be operational by 2032, implying an aggressive multi‑year buildout. The acceleration in capacity amplifies the strategic importance of non‑financial enablers highlighted on the slide (TIA Tier III certification, land availability, strategic partnerships and cloud service partnerships), meaning certification and site readiness will be key to realizing revenue
  - table 'Key Drivers Fueling Our Growth' (): Driver :: Strategic Partnerships; TIA certifications Tier III Certificate; Ready Commercial Property and Land Availability for major expansions; Partnership for development of cloud services; Advanced DC Design and Low Power Usage Efficiency; Cost advantage due to preowned facility and land; End-to-End Services Ranging from Colocation to Cloud Platform Solutions; Favourable Macro & Regulatory Factors
- ... 11 more slides not shown (budget 18 KB); read `stocks/ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-28 [Q3 Financial Performance; +0.95/-0.0]: Anant Raj Ltd reported a consolidated net profit of 1.57 billion rupees and consolidated revenue from operations of 6.62 billion rupees for the September quarter.
- 2026-10-28 [Data Center Expansion and Strategic Partnership; +0.95/-0.0]: Anant Raj Ltd operationalized two data center campuses with a combined capacity of 28 MW. Additionally, its Singapore unit, in collaboration with Orange Business Services, signed a Memorandum of Understanding (MOU) with the Government of Haryana to expand the reach of Haryana-based cloud and data center services into international markets.
- 2026-10-28 [Residential Project Regulatory Approval; +0.9/-0.0]: Anant Raj Ltd received the RERA (Real Estate Regulatory Authority) registration certificate for its residential project, 'The Estate One,' indicating regulatory approval for the development.
- 2026-10-07 [Strategic Expansion in Cloud & Data Centers with International Focus; +0.95/-0.02]: Anant Raj Cloud Singapore (a subsidiary of Anant Raj Ltd) and Orange Business Services Singapore have signed an MoU with the Haryana government to promote the state as a global destination for data workloads, cloud services, and AI infrastructure. This partnership aims to facilitate hosting overseas data in Haryana and market Anant Raj's 'Ashok Cloud' and data center services internationally. This
- 2026-09-25 [Anant Raj's Ambitious Data Center Expansion & Self-Funding Strategy; +0.85/-0.0]: Anant Raj Ltd. is embarking on a substantial Rs.25,000 crore investment to expand its data center capacity to 357 MW across India by 2032. The company plans to fund this expansion primarily through internal accruals, utilizing cash generated from its real estate business and the rapidly growing data center revenues, thereby avoiding external debt or equity. This strategy makes Anant Raj an excepti
- 2026-09-25 [Rapid Data Center Revenue Growth and Business Carve-out; +0.8/-0.0]: Anant Raj's data center business is demonstrating significant revenue growth, increasing from Rs.35.47 crore in Q2FY26 to Rs.90 crore in Q1FY27, now contributing approximately 14% to the company's quarterly operating revenue. The company targets Rs.650 crore in data center revenue this fiscal year, with potential to reach Rs.1,200 crore from 63 MW capacity. This strong performance is critical for 

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-15 (SCNM_0027, Manu)**

DC business contributes 14% to total revenue and 35% to the EBITDA, DC capex planned is 3000 cr funded through 1000 of available fund + 2000 of internal accruals. 
Anant Raj is priced as a data centre story while the cash to build the data centres has to come out of a residential business whose launches keep slipping. Motilal Oswal reiterated Buy twice with a SoTP target of Rs 710 against CMP of Rs 606-616, of which Rs 12,300 cr is the DC and cloud arm alone; the board has approved a composite scheme to demerge that arm into ACPL and list it separately. The forward book is RERA-cleared Group Housing 2 at about 0.90 msf and Rs 2,000-2,200 cr GDV slated for Q2 FY27, an FY27 launch pipeline of Rs 5,000-5,500 cr, and DC capex of Rs 3,000 cr across FY27-28 against Rs 1,000 cr in hand, toward 63MW by FY27. the problem : Roughly four quarters at 28MW while the headline target went up by 50MW. Getting to 63MW by March 2027 means adding 35MW in three quarters after adding about zero in four. The delay history is consistent, not one-off.
Nomura on 24 June cut its target to Rs 650 from Rs 700 and its FY26-29 EBITDA CAGR to 30-35% from 50% on what is being relied upon - cloud ramp delays and slower residential launches. Motilal flags the same risks plus FY28E FCF of -Rs 280 cr and post-demerger promoter dilution. At 37.1x against a 24.1x median and 28.5x forward, with the stock down 13.9% over a year and 38.1% year to date, the fall has not made it cheap. Hold; a GH2 launch that actually prints in Q2 changes it, a slip or a QIP to plug the capex gap makes it a candidate for reiteration.

**2026-09-15 (SCTR_0010, Manu)**

DC business contributes 14% to total revenue and 35% to the EBITDA, DC capex planned is 3000 cr funded through 1000 of available fund + 2000 of internal accruals. Anant raj looks to be betting on the data centre aggressively with real estate business is becoming the funding source for this capex. It better to relook at the firm once the demerger of the DC business concludes. 
Anant Raj is priced as a data centre story while the cash to build the data centres has to come out of a residential business whose launches keep slipping. Motilal Oswal reiterated Buy twice with a SoTP target of Rs 710 against CMP of Rs 606-616, of which Rs 12,300 cr is the DC and cloud arm alone; the board has approved a composite scheme to demerge that arm into ACPL and list it separately. The forward book is RERA-cleared Group Housing 2 at about 0.90 msf and Rs 2,000-2,200 cr GDV slated for Q2 FY27, an FY27 launch pipeline of Rs 5,000-5,500 cr, and DC capex of Rs 3,000 cr across FY27-28 against Rs 1,000 cr in hand, toward 63MW by FY27. Nomura on 24 June cut its target to Rs 650 from Rs 700 and its FY26-29 EBITDA CAGR to 30-35% from 50% on what is being relied upon - cloud ramp delays and slower residential launches. Motilal flags the same risks plus FY28E FCF of -Rs 280 cr and post-demerger promoter dilution. At 37.1x against a 24.1x median and 28.5x forward, with the stock down 13.9% over a year and 38.1% year to date, the fall has not made it cheap. Hold; a GH2 launch that actually prints in Q2 changes it, a slip or a QIP to plug the capex gap makes it a candidate for reiteration.

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC capacity** (`dc_capacity_mw`, shared; ai_dc / dc_platforms): MW operational / under construction / planned; additions vs the stated plan. row in B: 28 MW (Q2 FY27, ok)
- **Contracted / pre-leased capacity** (`dc_contracted_mw`, shared; ai_dc / dc_platforms): MW contracted or leased; named hyperscaler or enterprise customers. row in B:   (Q2 FY27, not_disclosed)
- **DC revenue / EBITDA** (`dc_revenue_ebitda`, shared; ai_dc / dc_platforms): DC segment revenue and EBITDA where disclosed; rent per MW. row in B: 115.41 Rs cr (Q2 FY27, ok)
- **Capex and funding** (`dc_capex_funding`, shared; ai_dc / dc_platforms): capex per MW; funding (equity, JV, debt). row in B: 4,500 Rs cr (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

