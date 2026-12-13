# WABAG: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**VA TECH WABAG LIMITED**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/WABAG/`.

- **infra** (SCTR_0005): universe; sub-sector **water** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/WABAG.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: WABAG
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/WABAG/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-05}   # deck p.1 letter dated 05 Nov 2026; pack header says 2026-11
  - {path: "cycles/2026Q4/stocks/WABAG/concall/Q2FY27/OverallSummary_WABAG_Q2FY27_6afbcca1513529a3b50617c5.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-16}
  - {path: "cycles/2026Q4/stocks/WABAG/concall/Q2FY27/Pos_WABAG_Q2FY27_6afbcca1513529a3b50617c5.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-16}
  - {path: "cycles/2026Q4/stocks/WABAG/concall/Q2FY27/Neg_WABAG_Q2FY27_6afbcca1513529a3b50617c5.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-16}
  - {path: "cycles/2026Q4/stocks/WABAG/concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-16}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "EPC (water treatment and desalination contracts) is 82% of H1 FY27 segment revenue and fits the label. O&M is 18% and is a recurring service stream. HAM and BOOT projects are a small owner-operator exposure with net borrowing Rs 1,081 mn (d)."
template_fit_source: "deck p.25 (EPC Rs 15,381 mn, O&M Rs 3,301 mn of Rs 18,682 mn); deck p.18 (HAM net borrowing)"
segments:
  - {name: "EPC (engineering, procurement and construction; water and wastewater, desalination)", what_it_does: "design, procure, build and commission plants; municipal Rs 11,988 mn and industrial Rs 3,393 mn in H1 FY27; revenue up 22% YoY (H1 FY26 Rs 12,570 mn)", share: "82.3% of H1 FY27 segment revenue (d) 15,381 / 18,682", base: "H1 FY27 segment total Rs 18,682 mn", source: "deck p.25; deck p.28"}
  - {name: "O&M (operations and maintenance of plants)", what_it_does: "recurring service; municipal Rs 2,734 mn and industrial Rs 567 mn; revenue up 13% YoY (H1 FY26 Rs 2,919 mn); O&M backlog Rs 6,510 cr (d) 65,098 mn", share: "17.7% of H1 FY27 segment revenue (d) 3,301 / 18,682", base: "H1 FY27 segment total Rs 18,682 mn", source: "deck p.25; deck p.27; deck p.30; concall: Pos_WABAG_Q2FY27 (O&M backlog Rs 6,500 cr)"}
  - {name: "Subsidiaries (consolidated less standalone)", what_it_does: "subsidiaries are not named in the deck; H1 FY27 revenue Rs 2,999 mn (d) 18,870 - 15,871 and H1 FY27 PAT Rs 260 mn (d) 1,947 - 1,687 (both from the consolidated and standalone P&L)", share: "15.9% of H1 FY27 consolidated revenue (d) 2,999 / 18,870", base: "consolidated H1 FY27", source: "deck p.19; deck p.20"}
  - {name: "International projects (Middle East, Europe, Africa, Nepal, Sri Lanka, Malaysia and others)", what_it_does: "international share of H1 FY27 revenue; order book Rs 89,498 mn outside India; Kuwait SWRO (272 MLD) and Vienna WTP (86 MLD) in the H1 order intake", share: "53.9% of H1 FY27 segment revenue (d) 10,070 / 18,682", base: "H1 FY27 segment total Rs 18,682 mn", source: "deck p.25; deck p.30; deck p.29; concall: Pos_WABAG_Q2FY27 (Middle East, Europe, Africa, Nepal)"}
  - {name: "HAM projects (hybrid annuity, e.g. Namami Gange Kolkata)", what_it_does: "owner-operator exposure on HAM contracts; HAM net borrowing Rs 1,081 mn (d) 11,442 - 10,361", share: "not_in_document (no HAM revenue or profit figure)", base: "n/a", source: "deck p.6 (footnote); deck p.18; deck p.12 (Namami Gange HAM project)"}
  - {name: "Desalination (product line within EPC; named in orders)", what_it_does: "largest order-book theme: Saudi Yanbu 300 MLD (Mega), Kuwait Doha 272 MLD SWRO (Mega, DBO), RIL Jamnagar 201 MLD SWRO plus 72 MLD remineralisation (Mega, EP), CMWSSB Perur 400 MLD (Mega)", share: "not_in_document (no split by product)", base: "n/a", source: "deck p.31; deck p.29; deck p.12; concall: Plan_WABAG_Q2FY27 (Yanbu)"}
  - {name: "Biogas to CBG (compressed biogas) and waste-to-energy", what_it_does: "tie-up with Peak Sustainability Ventures for 100 CBG plants; Bio-gas upgradation BOT order from one Indian client, mobilisation started; waste-to-energy named as a sustainability target", share: "not_in_document", base: "n/a", source: "deck p.15; deck p.11"}
  - {name: "Sunrise sectors: semiconductor, data centre, PV solar and green hydrogen water solutions", what_it_does: "dedicated team and vertical (concall); mega desalination order from the PV solar sector and an UPW, ETP and ZLD order for a solar cell plant (deck, not separately sized); modular projects, 12-15 month execution for smaller tickets", share: "not_in_document", base: "n/a", source: "deck p.15; concall: Plan_WABAG_Q2FY27 (sunrise sectors, 12-15 months)"}
  - {name: "Blue Seed (start-up investment initiative)", what_it_does: "first investment committed to Nimble Vision (IoT water infrastructure); exploring further start-up investments", share: "not_in_document", base: "n/a", source: "deck p.15"}
  - {name: "Digital and AI operations (pilots)", what_it_does: "AI operations and decision support at Koyambedu TTRO and Bahrain AMAS plant; AI NRW reduction pilot at GNN TTRO; no revenue or capex figure", share: "not_in_document", base: "n/a", source: "deck p.15; concall: Plan_WABAG_Q2FY27 (AI knowledge platforms)"}
company_leads_with:
  # sorted by % change, largest first (rule 18e); order intake ranked on its size against the opening backlog (no prior-year intake in the pack)
  - {fact: "Forex gain inside EBITDA Rs 570 mn in H1 FY27 against Rs 176 mn in H1 FY26, +224% (d) 570 / 176 - 1; Q2 FY27 Rs 202 mn against Rs 312 mn in Q2 FY26, -35% (d) 202 / 312 - 1", period: "H1 FY27", base: consolidated, source: "deck p.19"}
  - {fact: "Net cash excl HAM Rs 11,442 mn (Rs 10,361 mn incl HAM), +69.4% against Q2 FY26 Rs 6,753 mn (d) 11,442 / 6,753 and +20.4% against Q4 FY26 Rs 9,500 mn (d) 11,442 / 9,500; net cash positive for the 15th consecutive quarter. Chart labels on p.18 are scrambled: periods mapped by the sum test (cash less borrowing equals net cash in every column, e.g. 12,104 - 661 = 11,443) and by the FY26 balance-sheet cash (10,591 vs 10,592 on p.21); the Q2 FY26 column is uncertain", period: "30 Sep 2026 (H1 FY27)", base: "not stated", source: "deck p.6; deck p.18; deck p.21; deck p.5"}
  - {fact: "Order book Rs 20,207 cr, first time above Rs 20,000 cr; +37% YoY (deck p.28 'Order Backlog Growth (YoY) 37%'; (d) 202,071 / 147,643 = +36.9%, where 147,643 = 92,101 + 55,542 EPC and O&M H1 FY26 from the p.28 charts, mapping inferred and matching the stated EPC +49% p.26 and O&M +17% p.27); up Rs 3,584 cr from the opening Rs 16,624 cr (d) 202,071 - 166,235 mn (opening per deck p.31). Figure excludes framework orders (footnote p.30). The deck roll-forward 166,235 + 51,908 - 18,682 = 199,461 mn is Rs 2,610 mn below the stated closing; the deck does not explain the gap", period: "H1 FY27", base: "not stated", source: "deck p.5; deck p.28; deck p.30; deck p.31; concall: OverallSummary_WABAG_Q2FY27"}
  - {fact: "H1 FY27 order intake Rs 5,191 cr excluding framework orders (footnote p.29), equal to 31.2% of the opening backlog (d) 51,908 / 166,235; the two Mega orders were RIL Jamnagar (201 MLD SWRO plus 72 MLD remineralisation) and MEWRE Kuwait (272 MLD SWRO, debut in Kuwait); 51% of intake outside India (d) 26,713 / 51,908", period: "H1 FY27", base: "not stated", source: "deck p.6; deck p.29; deck p.31; concall: OverallSummary_WABAG_Q2FY27 (intake above Rs 5,200 cr, rounded)"}
  - {fact: "H1 PAT Rs 1,947 mn, +29.3% (+Rs 441 mn); Q2 PAT Rs 1,046 mn, +23.3%; PAT margin 10.3%", period: "H1 FY27", base: consolidated, source: "deck p.19; deck p.6"}
  - {fact: "H1 EBITDA Rs 2,608 mn, +20.7% (+Rs 447 mn); margin 13.8% (H1 FY26 13.8%, flat); this EBITDA includes the forex gain in the first item", period: "H1 FY27", base: consolidated, source: "deck p.19; deck p.6"}
  - {fact: "H1 revenue Rs 18,870 mn, +20.3% (+Rs 3,185 mn); Q2 revenue Rs 10,002 mn, +19.9%", period: "H1 FY27 and Q2 FY27", base: consolidated, source: "deck p.6; deck p.19"}
  - {fact: "O&M revenue Rs 3,301 mn, +13% (+Rs 382 mn (d)); O&M share of segment revenue 17.7% against a medium-term target of 20%", period: "H1 FY27", base: "segment (group)", source: "deck p.25; deck p.27; deck p.17; concall: Plan_WABAG_Q2FY27 (20% target)"}
kpis:
  - {id: order_book_cr, name_in_document: "Closing backlog (Rs cr) (EPC and O&M; page footnote: Excludes Framework)", unit: "Rs cr", disclosed: yes, where: "deck p.6; deck p.30; deck p.5", kind: own, latest: {value: 20207, period: "H1 FY27 (30 Sep 2026 assumed; page has no date)", base: "not stated", source: "deck p.30"}}
  - {id: order_intake_h1_cr, name_in_document: "Order intake (Rs cr, excl framework)", unit: "Rs cr", disclosed: yes, where: "deck p.6; deck p.29", kind: own, latest: {value: 5191, period: "H1 FY27", base: "not stated", source: "deck p.29"}}
  - {id: revenue_h1_mn, name_in_document: "Revenue from operations (Rs mn)", unit: "Rs mn", disclosed: yes, where: "deck p.6; deck p.19", kind: own, latest: {value: 18870, period: "H1 FY27", base: consolidated, source: "deck p.19"}}
  - {id: ebitda_margin_h1, name_in_document: "EBITDA margin (%)", unit: "%", disclosed: yes, where: "deck p.6; deck p.19", kind: own, latest: {value: 13.8, period: "H1 FY27", base: consolidated, source: "deck p.19"}}
  - {id: ebitda_margin_q2, name_in_document: "EBITDA margin (%)", unit: "%", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 14.5, period: "Q2 FY27", base: consolidated, source: "deck p.19"}}
  - {id: pat_margin_h1, name_in_document: "PAT margin (%)", unit: "%", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 10.3, period: "H1 FY27", base: consolidated, source: "deck p.19"}}
  - {id: nwc_days, name_in_document: "NWC days", unit: "days", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 101, period: "H1 FY27", base: "not stated", source: "deck p.6"}}
  - {id: roce, name_in_document: "RoCE (%)", unit: "%", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 20.5, period: "H1 FY27", base: "not stated", source: "deck p.6"}}
  - {id: roe, name_in_document: "RoE (%)", unit: "%", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 16.3, period: "H1 FY27", base: "not stated", source: "deck p.6"}}
  - {id: net_cash_excl_ham_mn, name_in_document: "Net cash excl HAM (Rs mn)", unit: "Rs mn", disclosed: yes, where: "deck p.6; deck p.18", kind: own, latest: {value: 11442, period: "H1 FY27", base: "not stated", source: "deck p.18"}}
  - {id: international_share_h1, name_in_document: "Revenue by geography: International (%)", unit: "%", disclosed: yes, where: "deck p.25", kind: own, latest: {value: 53.9, period: "H1 FY27", base: "segment total", source: "deck p.25 (d) 10,070 / 18,682"}}
guidance:
  - {item: "Revenue CAGR (3-5 years)", status: given, value: "15-20%", source: "deck p.17; concall: Plan_WABAG_Q2FY27 (reaffirmed); perimeter not stated"}
  - {item: "EBITDA margin (medium term)", status: given, value: "13-15%", source: "deck p.17; concall: Plan_WABAG_Q2FY27; perimeter not stated"}
  - {item: "RoCE and RoE (medium term)", status: given, value: "RoCE above 20%; RoE above 15%", source: "deck p.17; concall: Plan_WABAG_Q2FY27; perimeter not stated"}
  - {item: "O&M share of revenue", status: given, value: "20% of total revenue (from 17.7% in H1 FY27)", source: "deck p.17; concall: Plan_WABAG_Q2FY27; perimeter: group"}
  - {item: "Pre-tax operating cash flow, current fiscal year", status: given, value: "at least Rs 500-600 cr", source: "concall: Plan_WABAG_Q2FY27; perimeter: consolidated (as stated in concall)"}
  - {item: "EP share of new orders", status: given, value: "20-30% of orders from EP projects", source: "concall: Plan_WABAG_Q2FY27; perimeter: order intake"}
  - {item: "Net cash", status: given, value: "sustained net cash positive", source: "deck p.17; concall: Plan_WABAG_Q2FY27; perimeter not stated"}
  - {item: "Al Haer sewage treatment plant (Middle East)", status: given, value: "commissioning Q4 FY27", source: "concall: Plan_WABAG_Q2FY27; perimeter: single project"}
  - {item: "Nepal multilateral projects", status: given, value: "liquid stream commissioning by end of FY27; civil concreting about 70%", source: "concall: Plan_WABAG_Q2FY27; perimeter: Nepal projects"}
  - {item: "Bangladesh project", status: given, value: "about six months delay, no margin impact, payments on time", source: "concall: Plan_WABAG_Q2FY27; perimeter: single project"}
  - {item: "Indosol (India) projects", status: given, value: "remaining 100 acres to be secured in about a quarter; 1 GW project near commissioning", source: "concall: Plan_WABAG_Q2FY27; perimeter: Indosol projects"}
  - {item: "Wriddhi 2.0 (next five-year strategy)", status: given, value: "to be unveiled at the investor meet in May 2027", source: "concall: Plan_WABAG_Q2FY27; perimeter: group"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3 (runbook R7), 2026-12-13"
  primary: [order_book_cover, pe_ltm]
  cross_check: [ev_ebitda_ttm, pe_on_5y_avg_eps, working_capital_days]
  not_used: ["pb (asset-light EPC and O&M; book value is not the earning base)", "ev_ebitda_ttm as the main measure (reported EBITDA includes a forex gain, and net debt, EBITDA period and market cap sit on three different dates)"]
  reason: "Water EPC billed against an order book, with an annuity-like O&M stream; order-book cover shows how long the book feeds revenue and P/E reads the earnings, with the forex gain in H1 earnings kept in view."
  follows: "infra/water note section 4 (default order_book_contractor kept)"
  sotp_parts:
    - {part: "O&M (recurring service, about 18% of H1 FY27 segment revenue)", method: "separate earnings multiple on O&M profit (water note: O&M share can support a higher multiple on that part)", input: "O&M revenue and backlog (segments line, deck p.25; valuation_inputs O&M backlog, deck p.30); O&M profit not_in_profile"}
    - {part: "HAM and BOOT projects (owner-operator exposure)", method: "equity invested in the projects, net of HAM borrowing", input: "HAM net borrowing (valuation_inputs, deck p.18); equity invested not_in_profile"}
  needs_input:
    - "order_book_cover: not computed by code; order book is in valuation_inputs (deck p.30) but a full-year or trailing revenue base is not in the profile (only H1 FY27 revenue)"
    - "working_capital_days: not computed by code; the company measure is the nwc_days KPI (deck p.6) and the water note says broker receivable-day definitions differ, so state the definition used"
    - "ev_ebitda_ttm: EBITDA is the FY26 fallback (no four consecutive quarters), net debt is 31-Mar-26 and the latest cash (30-Sep-26) is not used; the code row and the H1 FY27 deck cash differ in date"
    - "pe_ltm: H1 FY27 PAT includes the forex gain inside EBITDA (deck p.19); ex-forex earnings are not in the profile"
    - "sotp_parts O&M: segment profit or margin not disclosed in the deck (revenue and backlog only)"
    - "sotp_parts HAM and BOOT: no revenue, profit or equity-invested figure in the profile"
    - "Yanbu order status: concall (Plan) says engineering is substantially complete, while the water note cites a broker report of cancellation dated 27-Nov-26; confirm before relying on order_book_cover"
    - "Yanbu: held out of order_book_cover until the 27-Nov-26 Motilal Oswal cancellation report is checked against the company (decided 2026-12-13)"
valuation_inputs:
  - {fact: "Market capitalisation Rs 12,854 cr at closing price Rs 2,061 (30 Sep 2026); (d) check 6,23,54,776 x 2,061 = Rs 12,851 cr, within rounding", share_count: "6,23,54,776 as on 30 Sep 2026; no fundraise shown in the pack", source: "deck p.23"}
  - {fact: "Cash and bank balances (consolidated) Rs 12,172 mn; borrowings (consolidated) Rs 1,821 mn; net cash (d) 10,351 mn; deck states 10,361 mn incl. HAM", balance_sheet_date: "H1 FY27 (30 Sep 2026 assumed)", base: consolidated, source: "deck p.21; deck p.6"}
  - {fact: "Net cash excl HAM Rs 11,442 mn; cash balance excl HAM Rs 12,104 mn, borrowing excl HAM Rs 661 mn, HAM net borrowing Rs 1,081 mn. Chart labels are scrambled; mapping by the sum test (d) 12,104 - 661 = 11,443 vs 11,442 stated (rounding) and 11,442 - 1,081 = 10,361 incl HAM (p.6 footnote), so the mapping is supported but marked uncertain", balance_sheet_date: "H1 FY27 (30 Sep 2026 assumed)", base: "not stated", source: "deck p.18; deck p.6"}
  - {fact: "Total equity (net worth) Rs 27,553 mn consolidated (FY26 Rs 25,737 mn); standalone Rs 22,582 mn (FY26 Rs 21,082 mn)", balance_sheet_date: "H1 FY27", base: "consolidated and standalone", source: "deck p.21"}
  - {fact: "Trade receivables Rs 25,807 mn (FY26 Rs 25,236 mn); trade payables Rs 11,863 mn (FY26 Rs 12,622 mn)", balance_sheet_date: "H1 FY27", base: consolidated, source: "deck p.21"}
  - {fact: "Order book Rs 20,207 cr, about 4x annual revenue per concall; O&M backlog Rs 6,510 cr (d) 65,098 mn", source: "deck p.30; deck p.17; concall: OverallSummary_WABAG_Q2FY27"}
  - {fact: "Shareholding as on 30 Sep 2026: promoters 19.03%, strategic investor 8.00%, foreign institutions 18.75%, domestic institutions 5.87%, non-institutions 48.35%", source: "deck p.23"}
  - {fact: "Operating cash flow H1 FY27 Rs 2,246 mn consolidated (FY26 Rs 2,067 mn); standalone Rs 1,912 mn", balance_sheet_date: "H1 FY27", base: "consolidated and standalone", source: "deck p.22"}
  - {fact: "No broker target price, consensus or share count after any fundraise in the pack", source: "not in pack"}
break_signals:
  - {signal: "Middle East shipment delays from logistics and commodity volatility; if no improvement in 3-6 months, air freight or longer routes for critical equipment (cost up)", source: "concall: Neg_WABAG_Q2FY27 (Middle East logistics)"}
  - {signal: "Middle East conversion slowing: governments deferring investment decisions, and water tenders shifting to PPP structures", source: "concall: Neg_WABAG_Q2FY27 (tender activity)"}
  - {signal: "Trade receivables up Rs 571 mn and trade payables down Rs 759 mn since FY26 (d) (consolidated, H1 FY27 vs FY26)", source: "deck p.21"}
  - {signal: "Forex gain inside EBITDA: H1 FY27 Rs 570 mn (21.9% of EBITDA (d) 570 / 2,608); ex-forex EBITDA Rs 2,038 mn, margin 10.8% vs 12.7% in H1 FY26 (d) 1,985 / 15,685", source: "deck p.19"}
  - {signal: "Subsidiaries carry the lower margin: standalone H1 FY27 EBITDA margin 14.3% vs consolidated 13.8%; implied subsidiary EBITDA Rs 339 mn on Rs 2,999 mn revenue, about 11.3% (d) 2,608 - 2,269 = 339; 339 / 2,999", source: "deck p.19; deck p.20"}
web_facts: []
flags: []
```

## B. KPI values for WABAG (`cycles/2026Q4/data/kpi/kpi_values.csv`, 41 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1000 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 124 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 12 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 31 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 18 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 2 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 136 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 104 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 16.74 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 66.3606 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 228.4 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1264.7 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 414.7 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 19.0348 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_book_cr |  | H1 FY27 | 2,02,071 |  |  |  | INR Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-05 | extract | definition_changed | Printed in Rs mn (INR Mn table label); p.6 prints ~INR 202 Bn; form unit Rs cr. Closing backlog EPC and O&M |
| order_intake_h1_cr |  | H1 FY27 | 51,908 |  |  |  | INR Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.29 | 2026-11-05 | extract | definition_changed | Printed in Rs mn; excludes framework (p.29); p.6 prints ~INR 52 Bn; form unit Rs cr |
| revenue_h1_mn |  | H1 FY27 | 18,870 |  |  |  | Rs Mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok | p.6 chart also prints 18,870 |
| ebitda_margin_h1 |  | H1 FY27 | 13.8% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok | p.6 prints 13.8% |
| ebitda_margin_q2 |  | Q2 FY27 | 14.5% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok | Q2 FY27 column of consolidated P&L table |
| pat_margin_h1 |  | H1 FY27 | 10.3% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok | p.6 prints PAT margin 10.3% |
| nwc_days |  | H1 FY27 | 101 |  |  |  | days | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | extract | ok | NWC days, H1 FY2026-27 performance metrics |
| roce |  | H1 FY27 | 20.5% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | extract | ok |  |
| roe |  | H1 FY27 | 16.3% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | extract | ok |  |
| net_cash_excl_ham_mn |  | H1 FY27 | 11,442 |  |  |  | Rs Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-05 | extract | ok | Net cash excluding HAM; footnote gives INR 10,361 Mn including HAM |
| international_share_h1 |  | H1 FY27 | 54% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.25 | 2026-11-05 | extract | ok | Segment total 18,682 Mn (India 8,612; International 10,070); not the consolidated revenue |
| order_inflow_book | yes | H1 FY27 | 51,908 |  |  |  | INR Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.29 | 2026-11-05 | extract | definition_changed | Printed for H1 FY27, not Q2 FY27; Q2 intake not printed; excludes framework. Closing backlog 2,02,071 INR Mn on p.30 |
| ebitda_margin | yes | Q2 FY27 | 14.5% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok | Same item as K05 (ebitda_margin_q2); figure and page copied |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_cagr_3_5_years | Revenues 15 - 20% CAGR | 3-5 years | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Concall summary (Plan) reaffirms 15%-20% revenue CAGR; perimeter not stated |
| guidance_ebitda_margin_medium_term | EBITDA Margin 13 - 15% | 3-5 years | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Concall summary (Plan) reaffirms 13%-15%; perimeter not stated |
| guidance_roce_and_roe_medium_term | RoCE >20%; RoE >15% | 3-5 years | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Concall summary (Plan) reaffirms ROCE above 20% and ROE above 15% |
| guidance_o_m_share_of_revenue | O&M at 20% of Total Revenues | 3-5 years | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Concall summary (Plan): O&M to reach 20% of revenue |
| guidance_pre_tax_operating_cash_flow_current_fisc | consolidated pre-tax operating cash flow could reach at least INR 500 crore to INR 600 crore for the current fiscal year | current fiscal year | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers |
| guidance_ep_share_of_new_orders | continues to target a mix of 20% to 30% of orders from EP projects | not stated | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers |
| guidance_net_cash | Net Cash Positive | 3-5 years | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Outlook column; concall summary says sustained positive net cash position |
| guidance_al_haer_sewage_treatment_plant_middle_ea | the Al Haer sewage treatment plant is targeted for commissioning in Q4 FY2027 | Q4 FY2027 | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers |
| guidance_nepal_multilateral_projects | liquid stream commissioning is expected by the end of the financial year | end of the financial year | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers; civil concreting about 70% done per same summary |
| guidance_bangladesh_project | expects a delay of around six months on the Bangladesh project without margin impact | around six months | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers |
| guidance_indosol_india_projects | the remaining 100 acres to be secured within roughly a quarter, after which the mega project can be kicked off | within roughly a quarter | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers; smaller 1 GW project near commissioning |
| guidance_wriddhi_2_0_next_five_year_strategy | scheduled to be unveiled at the annual investor meet in May 2027 | next five-year strategy; unvei | concall/Q2FY27/Plan_WABAG_Q2FY27_6afbcca1513529a3b50617c5.js | 2026-11-16 | ok | Concall summary, no page markers |

**Profile may be stale** (fetch agent, 2026-11-05): Mega 201 MLD SWRO and 72 MLD remineralisation order for RIL at Jamnagar, India (p.6, p.29) (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['order_book_cover', 'pe_ltm']; cross-check: ['ev_ebitda_ttm', 'pe_on_5y_avg_eps', 'working_capital_days']; not used: ['pb (asset-light EPC and O&M; book value is not the earning base)', 'ev_ebitda_ttm as the main measure (reported EBITDA includes a forex gain, and net debt, EBITDA period and market cap sit on three different dates)']
- reason: Water EPC billed against an order book, with an annuity-like O&M stream; order-book cover shows how long the book feeds revenue and P/E reads the earnings, with the forex gain in H1 earnings kept in view.; follows: infra/water note section 4 (default order_book_contractor kept); needs input: ['order_book_cover: not computed by code; order book is in valuation_inputs (deck p.30) but a full-year or trailing revenue base is not in the profile (only H1 FY27 revenue)', 'working_capital_days: not computed by code; the company measure is the nwc_days KPI (deck p.6) and the water note says broker receivable-day definitions differ, so state the definition used', 'ev_ebitda_ttm: EBITDA is the FY26 fallback (no four consecutive quarters), net debt is 31-Mar-26 and the latest cash (30-Sep-26) is not used; the code row and the H1 FY27 deck cash differ in date', 'pe_ltm: H1 FY27 PAT includes the forex gain inside EBITDA (deck p.19); ex-forex earnings are not in the profile', 'sotp_parts O&M: segment profit or margin not disclosed in the deck (revenue and backlog only)', 'sotp_parts HAM and BOOT: no revenue, profit or equity-invested figure in the profile', 'Yanbu order status: concall (Plan) says engineering is substantially complete, while the water note cites a broker report of cancellation dated 27-Nov-26; confirm before relying on order_book_cover', 'Yanbu: held out of order_book_cover until the 27-Nov-26 Motilal Oswal cancellation report is checked against the company (decided 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 11216.0 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -878.8 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1264.7 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 469.8 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 10337.2 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 22.0 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 27.0461 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 46.06 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 38.9366 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.704 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 38.9366 (DB freeze 2026-12-04) |
| pb | 4.3668 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 11,216 cr; rank (trading universe) 561; GICS Water Utilities; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 2,979 cr | 233 cr | 7.8 | 132 cr | 20.24 | 8.9 | 0.28 | 8 cr | 2 cr |
| 2023 | 2,960 cr | 26 cr | 0.9 | 13 cr | 31.72 | 0.8 | 0.14 | 85 cr | 80 cr |
| 2024 | 2,856 cr | 383 cr | 13.4 | 246 cr | 37.61 | 14.5 | 0.16 | 108 cr | 96 cr |
| 2025 | 3,294 cr | 425 cr | 12.9 | 295 cr | 45.81 | 14.9 | 0.17 | 355 cr | 351 cr |
| 2026 | 3,944 cr | 470 cr | 11.9 | 370 cr | 59.29 | 15.7 | 0.09 | 207 cr | 202 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 415 cr; 1y / 3y TTM NI CAGR 29.472 / 107.765; quality comment: valid data
- Net cash Rs 879 cr at 31-Mar-26 (total debt 228 - cash 1,107, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,265 cr at 30-Sep-26; gross debt FY21 358, FY22 436, FY23 219, FY24 289, FY25 362, FY26 228. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.37; P/E 27.0; fwd P/E 1y / 2y 23.1 / 19.5
- Estimates: FY1 revenue growth 18.016; FY1 / FY2 EPS growth 17.154 / 38.281
- Price: close 1,793.50; change 1m / 3m / 6m / 1y -1.0% / -10.9% / 15.1% / 32.3%; distance from 52-week high -22.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 19.03% (-0.04 pp), MF 4.79% (-0.75 pp), FII 18.75% (0.49 pp), pledged n/a%
- Street: 7 recommendations, buy ratio 1 (3m ago 0.857142857142857)
- Quant percentiles: quality 74.3025, STG 31.6294, LTG 43.8336, value 63.6364, RS 1y 78.75, momentum 56.8249; bottom-quintile: none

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0903 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.4012 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 4.7875 | >= 2.5 |
| default probability (SDP) | 0.0321 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 110.7564 cr/day; % days 96.6102; one-mil % 0.0903; max 0.4012.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/WABAG/quarterly.csv` <- https://www.screener.in/company/WABAG/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 700.0 | 5.0 | 94.0 | 13.0 | 19.0 | 92.0 | 70.0 | 11.35 |
| Dec 2024 | 811.0 | 15.0 | 98.0 | 12.0 | 15.0 | 91.0 | 70.0 | 11.29 |
| Mar 2025 | 1156.0 | 24.0 | 141.0 | 12.0 | 13.0 | 131.0 | 100.0 | 16.0 |
| Jun 2025 | 734.0 | 17.0 | 96.0 | 13.0 | 11.0 | 87.0 | 66.0 | 10.58 |
| Sep 2025 | 834.0 | 19.0 | 89.0 | 11.0 | 43.0 | 111.0 | 85.0 | 13.62 |
| Dec 2025 | 961.0 | 19.0 | 122.0 | 13.0 | 19.0 | 121.0 | 91.0 | 14.72 |
| Mar 2026 | 1414.0 | 22.0 | 156.0 | 11.0 | 32.0 | 170.0 | 128.0 | 20.59 |
| Jun 2026 | 887.0 | 21.0 | 80.0 | 9.0 | 58.0 | 118.0 | 90.0 | 14.45 |
| Sep 2026 | 1000.0 | 20.0 | 124.0 | 12.0 | 31.0 | 136.0 | 104.0 | 16.74 |

## 3. Return since the last rebalance

- infra: -11.9% (2026-09-16 -> 2026-12-03); vs benchmark -18.6 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/WABAG/Q2FY27/`)

Call: 2026-11-16; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89851.pdf

**Summary**

Management said the company delivered its strongest period yet, with record bookings, higher profitability and a balance sheet that remained net cash positive. H1 order intake topped INR 5,200 crore and the order book ended at INR 20,207 crore, more than four times annual revenue, giving strong visibility as execution stayed on track across India and overseas. Q2 revenue crossed INR 1,000 crore and Q2 PAT crossed INR 100 crore, while operating cash flow exceeded PAT and net cash rose above INR 1,000 crore for the 15th straight quarter. Management highlighted that margins and returns improved structurally, with EBITDA margin at 13.8%, ROE at 16.3% and ROCE at 20.5%, supported by project mix and execution quality rather than one-offs. The international footprint expanded with first-time entry into Kuwait and a presence in the UAE, alongside desalination wins that deepened relationships with large industrial customers. Management also noted a strong bid pipeline and said near-term execution remains intact, while equipment delivery risks in the Middle East and logistics disruptions could stay a watchpoint over the next three to six months.

**Positives**

- **Record Order Book, Strong Order Intake and Liquidity**: The company delivered record backlog and balance-sheet strength, with the order book crossing INR 20,000 crore and net cash exceeding INR 1,000 crore, reflecting disciplined execution and financial resilience. H1 order intake was above INR 5,000 crore, and the backlog was described as more than four times annual revenue, providing strong visibility into future execution and cash generation. Management said this combination of scale, liquidity, and a quality order book positions the business well for the next phase of growth.
- **International Expansion and Geographic Diversification**: The company expanded its footprint across the Middle East, India, and Europe, broadening its addressable market and reducing reliance on any single geography. It made its maiden entry into Kuwait, established a presence in the UAE through Ajman, and won a large project in Vienna, while also strengthening its domestic municipal pipeline in cities such as Bangalore and Delhi. Management highlighted this broader mix as evidence of improving geographic diversification and a more balanced project portfolio.
- **Large Technology-Led Project Wins in Core Water Segments**: The business secured several major desalination, wastewater, and O&M contracts that validate its technical capabilities and strengthen customer relationships. Key wins included the Kuwait seawater reverse osmosis project with a five-year O&M phase, the Jamnagar desalination project for Reliance with expandable capacity and a remineralization plant, and repeat business from major industrial customers as well as an O&M contract with a large conglomerate. These wins reinforce the company’s positioning in desalination, wastewater treatment, and resource recovery.
- **Strong Execution Progress Across the Project Pipeline**: Execution remained on track across a broad portfolio in India, the Middle East, Africa, and Nepal, with multiple projects reaching advanced milestones. Examples included substantial construction progress at Chennai, steady engineering and civil works at Bangalore and Delhi, advanced engineering and procurement at Yanbu, pre-commissioning at Ras Tanura, and continued progress at Al Haer, Lusaka, and Nepal projects. This progress supports near-term commissioning visibility and demonstrates operational discipline across geographies.
- **Improving Profitability, Cash Generation and Capital Efficiency**: The company reported strong financial momentum, with revenue, EBITDA, and PAT all growing at healthy double-digit rates and profit growth outpacing sales growth. Operating cash flow remained above PAT, net working capital improved, and return metrics strengthened, with ROE rising to 16.3% and ROCE to 20.5%. Management emphasized that these gains reflect an asset-light model, efficient execution, and a structurally stronger profitability profile.
- **Recurring O&M and High-Quality Revenue Mix**: The revenue mix continued to support long-term quality, with international markets contributing a majority of H1 revenue and O&M remaining an important recurring stream. Management described O&M as a high-margin, asset-light business and highlighted a historic high O&M backlog of INR 6,500 crore, supporting the goal of increasing the O&M share over time. This mix improves visibility, stabilizes earnings, and supports margin expansion.
- **Visible Growth Pipeline and Favorable Demand Outlook**: The company sees a strong pipeline across municipal, industrial, and high-tech water opportunities, supported by broad inquiry momentum in India, the Middle East, and Europe. Management cited active bids in Tamil Nadu, Gujarat, Maharashtra, Andhra Pradesh, and other regions, alongside opportunities in refineries, petrochemicals, and large international projects. Longer term, demand drivers such as water scarcity, urbanization, industrial water needs, and wastewater reuse continue to support a constructive outlook.
- **Emerging Optionality in Sunrise Sectors and Technology Differentiation**: The company is building exposure to smaller but potentially repeatable opportunities in semiconductors, data centers, PV solar, and hydrogen, where its technology capabilities may create differentiated wins. Management noted that these markets can generate modular projects and follow-on orders over one to three years, and that the company is leveraging its patent portfolio and a dedicated team to pursue them. This creates an additional growth avenue beyond traditional large EPC contracts.
- **Disciplined Risk Management and Contract Quality**: The business is supported by a conservative approach to contracting, with emphasis on sovereign-backed, multilateral-funded, and cash-accretive projects that include strong payment security. Management said commodity exposure is mitigated through escalation clauses and hedging, while geographic and currency diversification help reduce concentration risk. This disciplined framework has supported resilience through past geopolitical and macro disruptions and underpins confidence in future execution.
- **Strategic Renewal and Strong Medium-Term Positioning**: Management said the company has exceeded most targets under its current strategic plan and has already started work on the next phase, indicating momentum in strategic delivery. Wriddhi 2.0 is in development as the next five-year roadmap, with a focus on growth priorities, organizational alignment, and capability building. The company also reaffirmed medium-term targets for revenue growth, margins, returns, O&M mix, and sustained positive net cash, reflecting confidence in the operating model and future growth trajectory.

**Negatives**

- **Middle East logistics and supply-chain disruption**: The company is facing ongoing logistics headwinds in the Middle East from regional disruption and commodity price volatility, which have caused shipment delays and complicated supply-chain management. While execution timelines and margins have not yet been materially affected and most project work has shifted to site, the issue remains a near-term operational risk because equipment still needs to be delivered reliably. Management indicated that if conditions do not improve over the next three to six months, it may have to use longer delivery routes or air freight for critical components, which would likely increase costs and add execution complexity.
- **Slower Middle East order conversion and tender activity**: New project awards in the Middle East are expected to convert more slowly as governments delay investment decisions and finalization of their broader strategy. This is creating a timing drag on order intake even though funding continues for projects already underway and some existing opportunities are still moving forward. In parallel, the water market is seeing fewer new tenders as authorities shift toward PPP structures, which could further constrain near-term bidding opportunities and make the market less immediately active despite the company’s continued engagement.

**Plans / guidance**

- Management will remain selective in bidding, prioritizing technology differentiation, margin protection, payment security, and lower execution risk.
- In the Middle East, the Al Haer sewage treatment plant is targeted for commissioning in Q4 FY2027, while shipment delays on current projects may require contingency delivery strategies such as longer routing or air freight for critical components if conditions do not improve over the next three to six months.
- For the Yanbu desalination plant, basic engineering is substantially complete and long-lead equipment procurement has been initiated ahead of formal project commencement.
- In Nepal, procurement on the multilateral fund projects is nearly complete, civil concreting is about 70% done, and liquid stream commissioning is expected by the end of the financial year.
- Management has started working on Wriddhi 2.0, the next five-year strategy, which will focus on growth priorities, organizational alignment, and capability building, and is scheduled to be unveiled at the annual investor meet in May 2027.
- Management intends to convert the all-time-high order book of INR 20,207 crore, supported by H1 order intake of over INR 5,200 crore, into profitable revenue and healthy cash generation while pursuing medium-term targets of 15%–20% revenue CAGR, 13%–15% EBITDA margin, ROCE above 20%, and ROE above 15%.
- The company aims to expand O&M further as a higher-margin, asset-light, recurring revenue stream and has set a medium-term objective for O&M to reach 20% of revenue while maintaining a sustained positive net cash position.
- Middle East order conversion may slow as governments finalize investment strategies, but some preferred-bidder projects in Saudi Arabia are expected to progress in the next quarter, and management expects further progress over the next one to two quarters.
- Management expects the next 12 to 18 months to be a strong period for order intake, with a goal of converting large inquiries into preferred-bidder status and materially expanding the order pipeline within one to two quarters.
- The company continues to target a mix of 20% to 30% of orders from EP projects, using international and industrial opportunities to preserve that balance versus EPC-heavy work.
- WABAG is monitoring the shift toward PPP projects in the Middle East and remains engaged with developers, including ACWA, BESIX, and sovereign-backed investors, while participating as an EPC player.
- For the Indosol Solar project, management expects the remaining 100 acres to be secured within roughly a quarter, after which the mega project can be kicked off, while the smaller 1 GW project is almost ready for commissioning and is expected to be completed before the larger multi-gigawatt project begins.
- Management reaffirmed its strategy of taking cash-accretive projects with full payment security and managing commodity risk through escalation clauses and hedging, and expects a delay of around six months on the Bangladesh project without margin impact while payments continue to be received on time.
- The company is targeting semiconductor, PV solar, and data center opportunities with reuse water, cooling water, and ultra-pure water solutions, expecting these projects to be modular and smaller in initial ticket size, with first wins potentially leading to repeat orders over one to three years.
- WABAG is building a dedicated team and vertical for sunrise sectors such as data centers, PV solar, semiconductors, and hydrogen, with an execution cycle of about 12 to 15 months for smaller-ticket projects.
- Management is pursuing AI-based knowledge management platforms and engaging new agencies to improve both the capture and retrieval of company knowledge over the next few years.
- Management expressed confidence that consolidated pre-tax operating cash flow could reach at least INR 500 crore to INR 600 crore for the current fiscal year.

**Delivered this quarter (executed actions)**

- The company filed the Q2 and H1 FY27 earnings conference call transcript with the stock exchanges under Regulation 30(2) and 46 read with Part A of Schedule III of the SEBI LODR Regulations, and made the transcript available on its website.
- The order book and liquidity reached record levels, with the order book surpassing INR 20,000 crore and later closing H1 FY2027 at INR 20,207 crore, while net cash exceeded INR 1,000 crore for the first time.
- The company achieved record H1 FY2027 order intake of INR 5,200 crore, creating a backlog of more than four times annual revenue and providing strong execution visibility.
- The company recorded its highest-ever second quarter performance, with consolidated revenue from operations up 20% year over year, PAT up 23%, EBITDA at INR 145 crore, and EBITDA margin of about 14.5%.
- For H1 FY2027, consolidated revenue rose 20.3% year over year to INR 1,887 crore, EBITDA increased about 21% to INR 261 crore with a margin of nearly 14%, and PAT grew almost 30% to INR 195 crore as margin expanded to 10.3% from 9.6%.
- Standalone revenue, EBITDA, and PAT also grew at double-digit rates in H1 FY2027, reflecting improved operating profitability.
- Net cash remained above INR 1,000 crore, with net cash excluding HAM at over INR 1,100 crore and including HAM at INR 1,036 crore, marking the 15th consecutive quarter and 7th consecutive year of positive net cash generation.
- Consolidated operating cash flow for H1 FY2027 was INR 225 crore, or more than 1.1x PAT, and net working capital improved to 101 days from 104 days in March 2026.
- Return metrics strengthened, with ROE improving to 16.3% from 15.7% and ROCE rising to 20.5% from 19.5%.
- The company secured two mega orders in the first half, including a maiden entry into Kuwait and a major Reliance project, while also expanding its regional footprint through the UAE and Ajman project.
- The company signed and commenced a 60 MIGD seawater reverse osmosis desalination project in Kuwait with HEISCO, including a five-year O&M phase after EPC completion, marking its first project in that country.
- The company secured a mega desalination order from Reliance Industries in Jamnagar for about 201 million liters per day, expandable to about 302 million liters per day, along with a remineralization plant of about 72 million liters per day.
- The company also received a repeat medium effluent treatment order from Reliance in September and signed an O&M contract with Adani, adding to recurring operations-and-maintenance business.
- The company entered the UAE through the Ajman Wastewater Treatment Project, broadening its Middle East presence.
- The company won a large order for two projects from Bangalore Water Supply and Sewerage Board and a medium order from Delhi Jal Board, strengthening its India municipal pipeline.
- The company announced a large order for expansion of waterworks in Vienna, Austria, extending its presence in Europe.
- At Chennai Metro’s 400 MLD Perur desalination plant, about 90% of concreting was completed, roughly 1 lakh cubic meters of concreting had been poured, 7 million safe man-hours were recorded, and mechanical erection was advancing toward completion next year.
- At the Bangalore Water Supply and Sewerage Board Bommanahalli project, engineering and procurement were at an advanced stage and civil works were progressing steadily.
- At the Delhi Jal Board Mitraon project, engineering and civil works were progressing well, with outfall pipeline supplies expected to begin this month.
- At the Yanbu desalination plant, basic engineering was substantially complete and long-lead equipment procurement had already been initiated.
- ... more in `stocks/WABAG/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as a strong start to FY27, marked by record results, profitable growth and a net cash position for the 14th consecutive quarter. Revenue, EBITDA and PAT all rose year over year, while quarterly order intake exceeded INR 34 billion and backlog reached a record INR 194 billion, giving the company more than four times revenue in visibility. Management emphasized that it is pursuing growth selectively, prioritising payment security, technology fit, contractual risk and returns rather than chasing volume, and said backlog quality matters as much as size. The quarter also brought expansion in the GCC with a first project in Kuwait and a major win in Ajman, while Saudi Arabia and Africa remained active pipeline markets. Execution continued to advance at key projects, including Perur, which is about 75% complete, and operating-services revenue grew about 7% year over year. Management said working capital has improved to close to 100 days and reaffirmed a 13% to 15% EBITDA margin band, with 15% by year-end described as aspirational, alongside a new five-year strategy to be presented next May.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / EPC — water and wastewater treatment (desalination, sewage, O&M)

**MGS (management narrative): 9** (previous 8)
- Order book closed H1 FY27 at INR 20,207 crore (>4x annual revenue), providing multi‑year execution visibility
- Record H1 FY27 order intake of ~INR 5,200 crore, including two mega wins (Kuwait SWRO ~USD 400m with 5‑year O&M; Reliance Jamnagar desalination 201–302 MLD plus remineralization)
- New country entry and footprint expansion (maiden Kuwait, UAE/Ajman; large Vienna order) signaling market access and scale-up
- Q2 strongest yet: revenue > INR 1,000 crore; PAT > INR 100 crore; EBITDA ~INR 145 crore with ~14–14.5% margin
- Net cash position > INR 1,000 crore and positive for 15 consecutive quarters; operating cash flow > PAT
- O&M backlog at a historic high of ~INR 6,500 crore, reinforcing recurring, higher‑margin revenue mix
- Structural profitability and returns improved (EBITDA margin ~13.8%; ROE 16.3%; ROCE 20.5%) backed by project mix/execution, not one‑offs
- Management guides FY pre‑tax operating cash flow of INR 500–600 crore and reiterates medium‑term 15–20% revenue CAGR with 13–15% EBITDA margin

**RSS (risks from the call): 8** (previous 8)
- Middle East logistics/supply disruption acknowledged (shipment delays; potential need for longer routes/air freight over next 3–6 months), but execution timelines/margins not materially affected so far
- Active mitigation in place and already used: air freight and alternative routes; most equipment delivered; project sites operating normally and conditions gradually normalizing
- Order conversion in Middle East expected to slow and shift toward PPP structures, creating timing drag, but pipeline diversified across India/Europe and preferred‑bidder projects expected to progress near term
- Contracting discipline and payment security (sovereign/multilateral/LC‑backed projects) plus escalation clauses and hedging to mitigate commodity/currency exposure
- Bangladesh project delay of ~6 months disclosed with payments on time and no margin impact, indicating bounded execution risk
- No legal, regulatory, governance, or covenant issues acknowledged on the call; balance sheet remains net cash

**BOS (brokers' opinion): 8** (previous 8)
- Cross-broker Buy stance with sizable upside: TP range INR 2,312–2,529 vs CMP ~INR 1,802–2,010 (ICICI Sec, Motilal Oswal, Axis, ICICI Direct, Systematix, Mirae)
- Named, sizable catalysts corroborated across brokers: record order book ~INR 200–202bn (~4–5x revenue) and book-to-bill 4.7x underpin multi‑year growth (ICICI Sec, Motilal, ICICI Direct, Axis, Systematix)
- Specific large project wins drive executable pipeline: 60 MIGD (272 MLD) Kuwait SWRO and Reliance Jamnagar desalination orders repeatedly cited (ICICI Direct, Axis, Systematix, Motilal)
- Recurring revenue kicker: O&M backlog ~Rs 6,500cr with management targeting ~20% revenue mix; H1FY27 O&M contribution at 18% (Mirae, ICICI Direct, Axis, Systematix)
- Operational delivery supports thesis: Q2FY27 beat on revenue/EBITDA/APAT with OPM ~12.4–14.4% and margin guidance 13–15% (Systematix, Mirae, ICICI Sec)
- Balance-sheet strength adds conviction: net cash ex-HAM ~Rs 10–11.4bn, working-capital improvement, enabling large-project execution (Motilal, Systematix, Axis)
- International expansion already reflected in revenues: 54% of H1FY27 revenue from international markets; ME desalination tailwinds cited (ICICI Direct, ICICI Sec)
- Visibility/roadmap trigger disclosed: Vriddhi 2.0 strategic plan slated for May 2027 and 5‑year O&M tail on Kuwait project provide time-linked supports (ICICI Direct, Systematix)

**BRS (brokers' risks): 7** (previous 8)
- Geopolitical execution/award risk in Middle East flagged repeatedly; brokers note it as the single biggest timing risk to the thesis (Motilal 27 Nov; Systematix; ICICI Sec)
- Concrete adverse event cited: 300 MLD Yanbu desalination tender in KSA cancelled by SWA, highlighting award volatility (Motilal Nov 27, Oct 9)
- Order-book concentration risk in a few mega contracts; delays/cancellations would materially compress earnings visibility and threaten valuation premium (Motilal Nov 27; Systematix)
- Country-specific execution slippages: Bangladesh project delays by ~6 months noted (Motilal Nov 27; ICICI Direct; Systematix)
- Working-capital/collections risk explicitly called out; receivables elongation would pressure FCF and could undermine net‑cash targets and multiples (ICICI Direct; Axis; Motilal; ICICI Sec)
- Supply‑chain/freight disruption and logistics risk on international projects could hit execution and margins (ICICI Sec; ICICI Direct; Systematix)
- Broker sentiment remains aligned on Buy with no rating conflict, indicating risks are seen as manageable rather than thesis-breaking (all brokers listed)

**NPS (news positives): 8** (previous 8)
- Mega Desalination Plant Order Win (2026-10-27): secured a >Rs 10 billion contract from Reliance Industries for a large desalination and remineralisation plant at Jamnagar — a clear, named, company-specific order win
- Strong Financial Performance & Order Book (2026-11-15): H1 FY27 revenue up 20% and PAT up 29%; order book remains >Rs 20,000 crore; net cash position >Rs 1,000 crore — reinforces financial strength
- Robust Financial Outlook (2026-11-14): Q2 FY27 revenue ~Rs 1,000 crore and PAT ~Rs 104 crore; CFO guiding to high end (or above) of 15–20% FY27 revenue growth; margins expected 13–15%
- Repeat Reliance order (2026-09-07): additional ETP order at Jamnagar valued at Rs 1–2.5 billion indicates ongoing traction with a marquee client
- Brokerage confidence reported in press (2026-11-14, 2026-09-29): Motilal Oswal ‘Buy’ with TP Rs 2,529; JM Financial ‘Buy’ with TP Rs 2,400, highlighting large MENA and Chennai opportunities — supportive of sustained order inflows

**NNS (news negatives): 5** (previous 8)
- Saudi Yanbu Project Cancellation (2026-11-15): Rs 2,332 crore, 300 MLD seawater desalination contract cancelled by Saudi Water Authority; setback to international order pipeline
- Major Saudi Desalination Project Cancellation (2026-11-14): separate report citing ~Rs 2,400 crore cancellation and noting this is the second such cancellation from the same authority, raising concerns about project stability in the region
- Cancellation cited as due to client’s internal administrative reasons and affecting all bidders (not performance-related for Wabag) — mitigates severity but remains a material lost opportunity
- Company indicated it is seeking clarity on the cancellation and next steps — suggests issue is bounded to a specific client/region rather than the core business

## 6. Broker reports (S3 `aiBrokerReport_output/WABAG/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Mirae Asset Sharekhan, 2026-11-09** (Q2FY27): Buy; TP 2400 (previous None); CMP 2007  [`Main_WABAG_Q2FY27_087912f486d769c29c4384dd.json`]

Thesis: VA Tech Wabag's investment case rests on a record order book of Rs 20,207 crore and strong H1 order wins totalling Rs 5,200 crore, which the analyst expects to deliver multi-year revenue visibility. Recent margin expansion (reported OPM at 12.4%) drove operating profit improvement and supported a rise in adjusted PAT, indicating operational leverage as the company shifts toward higher-margin projects and expands O&M. The Buy call is anchored to management guidance for mid-teens revenue growth and a maintained price target of Rs. 2,400, but it depends critically on continued order conversion and execution.

Catalysts: Record order book of Rs 20,207 crore and H1 order inflows of Rs 5,200 crore.; Management guidance for revenue CAGR of 15-20% with sustainable EBIDTA margins of 13-15% and a RoE target of 20%.; Expansion in O&M backlog to Rs 6,500 crore and management targeting O&M to contribute ~20% of total revenues.; Large international project wins (including Kuwait and Reliance/Jamnagar) and secured projects across UAE, Bengaluru, New Delhi and Vienna.; Push into new-age segments such as ultrapure water, green hydrogen and bio-CNG and exploration of PPP partnerships in the Middle East.

Risks: Lumpiness in order book execution could impact revenues and cash flows.; Non-payment of dues can affect the profitability.; Order conversion in the Middle East has slowed as governments reassess infrastructure spending.

**Axis Direct, 2026-12-08** (Q2FY27): Buy; TP 2045 (previous None); CMP 1860  [`Main_WABAG_Q2FY27_275c32dad7c2c43aa5b32e1d.json`]

Thesis: VA Tech Wabag's investment case is built on a very large order book (reported at Rs 20,207 Cr at the end of H1FY27) that provides multi-year revenue visibility and a record order backlog that supports near-term bid conversion. The company is shifting its business mix toward recurring O&M, where O&M contributed 18% in H1FY27 and management is targeting around 20% revenue contribution over the medium term, improving revenue quality and margin stability. Earnings and balance-sheet trends are presented as healthy, supported by recent operational growth and a net-cash position, while management's asset-light PPP platform (a proposed $100+ Mn municipal water infrastructure vehicle) is positioned to extend long-term, low-capital returns. The broker values the stock at 21x Sep'28E and sets a target price of Rs 2,045, making the recommendation contingent on sustained order wins and timely project execution.

Catalysts: Strong Growth Outlook; Record Order Book Ensures Strong Revenue Visibility; Asset-Light Model Supports Sustainable Returns; Strategic Expansion through proposed $100+ Mn municipal PPP platform; Management targeting 20% O&M revenue contribution; Upcoming Wriddhi 2.0 strategy

Risks: Delays in Order Execution; Long Receivables Cycle or Customer Defaults Leading to Dampening of Cash Flows

**ICICI Securities, 2026-11-10** (Q2FY27): Buy; TP 2312 (previous 2410); CMP 2010  [`Main_WABAG_Q2FY27_749263d77368d9def30125aa.json`]

Thesis: VA Tech Wabag's investment case rests on a swollen order book of INR 202bn and continued strong order inflows (recent INR 18bn), which together with a high book-to-bill of 4.7x and faster on-site execution underpin near-term revenue visibility and margin recovery. The EPC franchise (EPC orderbook INR 137bn) plus a rising share of O&M provides a more resilient, higher-margin revenue mix. Management guidance for mid-teens revenue growth and an improved EBITDA margin is supported by structural tailwinds such as desalination and wastewater recycling demand in the Middle East and higher industrial water treatment activity. The revised TP of INR 2,312 and the Buy stance are contingent on sustained execution and steady order inflows; any slippage would weaken the valuation case.

Catalysts: Strong order inflows (recent INR 18bn) boosting revenue visibility; Healthy order book of INR 202bn supporting multi-year revenue; Higher EPC orderbook (EPC OB INR 137bn) improving backlog quality; Rising desalination investments in the Middle East; Increasing wastewater recycling opportunities and industrial water treatment demand; Improved on-site execution driving margin recovery

Risks: Lower order execution in FY27; Increased operating costs leading to lower EBITDA margin; Freight disruption in project supply chains (persisting) / regional execution risk

**Motilal Oswal Financial Services, 2026-11-27** (Q2FY27): Buy; TP 2529 (previous None); CMP 1802  [`Main_WABAG_Q2FY27_7a62b671203dbe129f5a5b10.json`]

Thesis: The investment case rests on a robust order backlog and strong near-term revenue visibility, with an order book cited at INR180b that underpins management's revenue growth guidance of 18-20% in FY27. The company is generating strong free cash flow and sits with net cash of INR11b+, supporting balance-sheet resilience while enabling an emphasis on large and mega project execution. Improving return ratios (16%/23%/36% RoE/RoCE/RoIC in FY28E) and a low net-debt profile are central to the valuation argument that yields a TP of INR2,529 (the report cites a 28x FY28E P/E underpin). The call therefore depends on continued conversion of the large order book into profitable revenue and steady cash collection to sustain margin expansion and the projected de-leveraging.

Catalysts: Large order book of INR180b (cited as 4.6x FY26 revenue) that can drive multi-year revenue.; Management's revenue growth guidance of 18-20% in FY27 and the company’s ability to convert the backlog.; Potential re-float and re-award of the Yanbu desalination tender once geopolitical conditions ease.; Recent wins of landmark 'Mega' orders (including SWRO projects and large desalination projects) and geographic expansion into UAE/Europe.; Improving returns and cash profile (INR11b+ net cash and rising return ratios) that support valuation re-rating.; Demand from sunrise industrial segments such as semiconductors, PV solar, data centers, and hydrogen that could expand addressable market.

Risks: Cancellation of the Yanbu desalination project by the Saudi Water Authority (SWA) for participants.; Geopolitical conflict in the Middle East has slowed the awarding process for large projects.; Political delays in Bangladesh have caused project timelines to slip by around six months.; Shifts in customer/government priorities (e.g., cancellations due to war-related priorities) can alter project award and execution timing.; Dependence on timely re-tendering and conversion of mega projects exposes revenue and cash flow to award-timing risk.

**Motilal Oswal Financial Services, 2026-10-09** (Q2FY27): Buy; TP 2529 (previous None); CMP 1943  [`Main_WABAG_Q2FY27_7e30dc2e65dcfb60713e46b3.json`]

Thesis: VA Tech Wabag's investment case is built on a large, diversified orderbook and sustained fresh order inflows (including INR34.3b added in 1Q) that underpin multi-year revenue visibility; the report highlights a current order book of ~INR200b (~5x FY26 revenue) and a strong bid pipeline. The company’s overseas focus and desalination/large-EPC project wins across regions, combined with normal project execution, are presented as the mechanism driving improving margins and cash generation. Strong free cash flow generation and a net cash position (INR10b+) plus improving return ratios support the valuation multiple used by the analyst, and the note reiterates a BUY with a TP of INR2,529 (based on 28x FY28E P/E).

Catalysts: Regular fresh order inflows, including INR34.3b added in 1Q; A large current order book of ~INR200b and a strong bid pipeline providing multi-year revenue visibility; Repeat order wins such as the order from Reliance Industries at Jamnagar; Entry into new geographies and large contracts (e.g., a Kuwait SWRO contract and orders in Ajman, UAE); Progress and nearing completion of large desalination projects such as the Chennai desalination project; Overseas project mix contributing a high share of revenue (stated as ~50%), supporting higher margin and return profile

Risks: High concentration of the order book in the Middle East (~40% of the order book), exposing revenues to regional geopolitical and execution risks; Dependence on multiple mega-sized contracts classified as 'Mega (Above INR 10b)', which raises single-project execution and milestone-collection risk; Large desalination and international projects (eg. Chennai desalination, SWRO/STP projects) require timely completion and collections to realise the forecast cash flow and returns

**ICICI Direct, 2026-11-09** (Q2FY27): Buy; TP 2525 (previous None); CMP 1980  [`Main_WABAG_Q2FY27_b63fdeadc71b2f995077f36c.json`]

Thesis: The stock is being pitched on a very large, multi-year backlog that management says reached a record ₹20,207 crore at H1FY27-end, providing several years of revenue visibility and supporting medium-term growth. The business mix is skewed to EPC (about 82% of revenue) with a growing O&M annuity book, which management expects to lift recurring revenue and margin sustainability. Recent international mega-wins (including a Kuwait desalination order and a Reliance Jamnagar desalination order) and a higher share of international revenue support geographic diversification and near-term bid-to-revenue conversion. Strong near-term operating performance, shown by improving EBITDA margins and profit growth in Q2FY27, underpins the Buy recommendation contingent on continued execution and collections.

Catalysts: Conversion of the record order book (₹20,207 crore at H1FY27-end) into revenue.; Recent landmark wins including the 60 MIGD (272 MLD) Kuwait SWRO desalination project and the Reliance Jamnagar desalination order.; Acceleration of O&M backlog monetisation (O&M backlog cited as supporting recurring revenue).; International expansion gains where international markets contributed 54% of H1FY27 revenue.; Successful execution and commissioning of key projects (e.g., Perur desalination project nearing major construction milestones).; New-age opportunities wins with potential customers (mentions engagements including Google, Adani and Reliance).

Risks: Delay in execution (explicitly listed as a key risk).; Increase in receivables can elongate the working capital cycle (explicitly listed).; Delays in equipment shipments due to disruptions in sea freight and supply chains.; Project-specific delays (management noted the Bangladesh project may face an approximately six-month delay).; Concentration risk: a large share of the international order book is in the Middle East (explicitly noted as ~60–70% of international orders).

**Axis Direct, 2026-11-09** (Q2FY27): Buy; TP 2430 (previous 2105); CMP 2008  [`Main_WABAG_Q2FY27_be07159370e508130d7ea0d8.json`]

Thesis: The stock case rests on a large multi-year order backlog and ongoing strong order intake that together create sustained revenue visibility and allow the company to pick higher-quality, low-payment-risk projects. Management guidance for above-market revenue growth and healthy EBITDA margins, combined with an increasing share of O&M revenues and a net-cash positive balance sheet excluding HAM assets, supports earnings and return targets and underpins the revised target price. The Buy recommendation explicitly assumes that high-margin desalination and industrial water wins convert on schedule and that operating leverage from execution continues to improve margins; if project conversion or collections slip, forecasted cash flows and returns would need downward revision.

Catalysts: Large closing order backlog of Rs 20,207 Cr that boosts medium-term revenue visibility; Healthy order inflows during the recent half-year that strengthen the pipeline; Mega desalination and large SWRO contract wins (including the Kuwait mega SWRO order); Strategic orders from large industrial customers such as Reliance Industries; Shift toward high-tech engineering & procurement (EP) model and expansion into desalination, semiconductor cooling, and data‑centre water solutions; Targeted increase in O&M contribution toward management's stated goal of 20% of revenue; Net-cash positive position excluding HAM assets which supports strategic optionality; Management's medium-term targets for revenue CAGR and EBITDA margin guidance

Risks: Delays in order execution; Lengthening receivables cycle or customer defaults which could dampen cash flows; Currency and key commodity price fluctuations

**Systematix, 2026-11-08** (Q2FY27): Buy; TP 2450 (previous 2263); CMP 1988  [`Main_WABAG_Q2FY27_c6f1bac32a3fc6acd9d3911c.json`]

Thesis: VA Tech Wabag demonstrated a beat versus estimates across revenue, EBITDA and adjusted PAT in the latest quarter driven by healthy execution across domestic and international projects and a favourable project mix that supported margins. The company's record order book and strong H1 order inflows underpin medium-term revenue visibility and support higher O&M and EP mix targets, while a net cash position provides financial flexibility. The analyst re-rate to a higher multiple and an increased target price reflects confidence in sustained execution, international expansion and recurring O&M growth; this call therefore hinges on continued order conversion and disciplined execution to translate backlog into profitable revenue.

Catalysts: Record order book providing multi-year revenue visibility; H1 order inflows driven by mega orders from Kuwait and Reliance; Expansion into new international contracts (Kuwait maiden entry, UAE, Saudi projects); Growing O&M backlog and rising recurring revenue contribution; Management’s shift to higher-quality EP projects and targets to increase EP/quality mix; Pursuit of sunrise industries (semiconductors, data centres, PV solar, green hydrogen); Rollout of Vriddhi 2.0 strategic roadmap (to be unveiled in May 2027)

Risks: Geopolitical risks in the Middle East causing shipment delays and supply-chain disruptions; Project delays (country-specific execution risk such as the Bangladesh World Bank-funded project delay); Land reallocation or permitting delays affecting solar/greenfield projects (e.g., Indosol Solar); Execution risk on large EPC projects which would compress margins if not managed; Concentration risk from mega orders—if a few large contracts are delayed it would hurt near-term revenue visibility; Commodity/input price volatility that, if not fully covered by escalation clauses, could pressure margins; Logistics and equipment procurement delays that could push timelines despite early equipment placement; Dependence on international market conditions; moderation in Middle East enquiries could slow inflows

Q1FY27 reports (for TP changes): ICICI Securities: Buy TP 2410; Axis Securities: Buy TP 2105; Systematix Shares and Stocks (India) Limited: Buy TP 2263

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/WABAG/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-08 [Municipal Water Platform Agreement and Equity Investment; +0.85/-0.05]: Va Tech Wabag Ltd has entered into a shareholders' agreement with an investor consortium including Norfund to establish a municipal water platform with an equity commitment exceeding $100 million. The company plans to invest approximately $26.52 million to acquire a 26% equity stake in this platform. This strategic move is expected to enhance Va Tech Wabag's presence and capabilities in the munici
- 2026-12-07 [Establishment of Municipal Water Platform with Significant Equity Commitment; +0.8/-0.05]: Va Tech Wabag Ltd approved entering into a shareholders' agreement with an investor consortium including Norfund to establish a municipal water platform. The platform involves a commitment of over USD 100 million in equity, with Va Tech Wabag investing up to USD 26.52 million for up to 26% equity in the platform entity. This strategic initiative aims to strengthen Va Tech Wabag's position in munic
- 2026-12-07 [Acquisition of Additional Stake in Wabag Belhasa JV, Bahrain; +0.75/-0.05]: Va Tech Wabag Ltd approved the acquisition of an additional 50% stake in its joint venture Wabag Belhasa JV W.L.L, Bahrain. The total consideration for this acquisition shall not exceed USD 18,500. This move indicates Va Tech Wabag's intent to consolidate its presence and control in the Bahrain market through increased ownership in the JV.
- 2026-12-01 [Saudi Order Cancellation & Strategic Outlook; +0.55/-0.35]: Va Tech Wabag faced a significant setback with the second cancellation of a 300 MLD desalination plant order in Yanbu by the Saudi Water Authority (SWA), leading to an 11% stock price drop and an estimated reduction in its order backlog from Rs. 20,200 crore to Rs. 18,200 crore. Despite this, the revised backlog remains robust at 4.3x trailing twelve-month revenue. The company is actively mitigati
- 2026-11-15 [Strong Financial Performance & Order Book; +0.8/-0.0]: Despite the Yanbu project cancellation, VA Tech Wabag reported strong financial performance in H1 FY27, with consolidated revenue up 20% and PAT up 29%. Its total order book remains robust at over Rs. 20,000 crore, supported by recent major wins like the 302 MLD desalination plant for Reliance Industries in Jamnagar and other GCC projects. The company also maintains a net cash-positive position ex
- 2026-11-15 [Saudi Yanbu Project Cancellation; +0.0/-0.6]: VA Tech Wabag's Rs. 2,332 crore contract for a 300 MLD seawater desalination plant in Yanbu, Saudi Arabia, was cancelled by the Saudi Water Authority. The cancellation was due to the client's internal administrative reasons, not related to Wabag's performance or technology, and affected all bidders. This represents a setback in the international order pipeline and highlights risks in large governm
- 2026-11-14 [Major Saudi Desalination Project Cancellation; +0.0/-0.9]: VA Tech Wabag announced the cancellation of a significant Rs. 2,400 crore (approximately $272 million) seawater desalination project in Yanbu, Saudi Arabia, by the Saudi Water Authority due to internal reasons. This marks the second such cancellation from the same authority, raising concerns about project stability in the region. The company is actively seeking further clarity on the reasons for t
- 2026-11-14 [Robust Financial Outlook and Analyst Confidence; +0.85/-0.0]: Despite the recent project cancellation, VA Tech Wabag maintains a strong financial position and positive outlook. The company reported healthy Q2 FY27 results with Rs. 1,000 crore revenue and Rs. 104 crore PAT. The CFO anticipates FY27 revenue growth at the higher end of the 15-20% guidance, potentially exceeding it if anticipated orders materialize. The order book has significantly grown to over
- 2026-11-06 [Quarterly Profit & Strong Order Book; +0.95/-0.0]: Va Tech Wabag Ltd has reported a quarterly profit, which has contributed to gains in its stock. The company also boasts a solid order book, indicating strong future revenue visibility and business prospects.
- 2026-11-05 [September Quarter Financial Performance; +0.3/-0.0]: Va Tech Wabag Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated net profit of 1.05 billion rupees and consolidated revenue from operations of 10 billion rupees.
- 2026-10-27 [Mega Desalination Plant Order Win; +0.9/-0.05]: Va Tech Wabag Ltd has secured a significant order from Reliance Industries Limited (RIL) for a mega desalination and remineralisation plant at Jamnagar. The order is valued at over 10 billion rupees.
- 2026-09-29 [JM Financial's Positive Outlook and MENA/Chennai Opportunities; +0.95/-0.0]: JM Financial has issued a 'buy' rating for Va Tech Wabag Ltd with a price target of 2,400 rupees, leading to a 3.53% jump in the stock. The brokerage highlights a significant $42 billion opportunity for the company in desalination and water treatment projects within the Middle East and North Africa (MENA) region, part of a larger $140 billion overall MENA water project pipeline, with $65 billion a

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow and book** (`order_inflow_book`, shared; infra / water): as for EPC. row in B: 51,908 INR Mn (H1 FY27, definition_changed)
- **Margin** (`ebitda_margin`, shared; infra / water): EBITDA margin. row in B: 14.5% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

