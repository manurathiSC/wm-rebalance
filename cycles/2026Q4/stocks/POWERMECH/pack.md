# POWERMECH: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Power Mech Projects Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POWERMECH/`.

- **infra** (SCTR_0005): universe; sub-sector **epc** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **construction_mep** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/POWERMECH.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: POWERMECH
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/POWERMECH/screener/Q2FY27/ppt_Dec_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (consolidated); some history FY23-FY26", doc_date: 2026-12-08}
  - {path: "cycles/2026Q4/stocks/POWERMECH/screener/Q2FY27/transcript_Dec_2026.txt", kind: concall_transcript, period: "Q2 FY27 (call held 13 Nov 2026)", doc_date: 2026-11-13}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "Mostly construction and O&M contracts (industrial construction, infrastructure construction, industrial services) at about 95% of Q2 FY27 revenue. MDO (coal mine development and operation, KBP and Tasra) is about 5% of revenue today and is a mining-type business with its own capex and margin ramp. Its order book, not its revenue, dominates: MDO backlog Rs 39,243 cr of Rs 56,729 cr."
template_fit_source: "deck p.15 (segment revenue Q2 FY27), deck p.5, deck p.9 (MDO contracts), deck p.10 (order backlog); concall: transcript_Dec_2026.txt p.4, p.17"
segments:
  - {name: "Industrial construction (ETC of BTG/BOP, EPC of BOP; power, nuclear, oil and gas, steel)", what_it_does: "Erection, testing and commissioning of BTG and BOP systems (incl. FGD/SCR) and BOP EPC. Q2 FY27 split per management: ETC about Rs 286 cr, EPC about Rs 87 cr. Rabigh (Saudi) Rs 492 cr erection order, Nov 2026. Singareni BOP EPC Rs 2,550 cr (deck, past)", share: "23% of Q2 FY27 revenue (Rs 372 cr)", base: "Q2 FY27 revenue from operations (consolidated), Rs 1,609 cr", source: "deck p.15, p.5, p.11; concall: transcript_Dec_2026.txt p.3, p.7, p.9"}
  - {name: "Industrial services (O&M: AMC, comprehensive O&M, field O&M; incl. urban mobility)", what_it_does: "O&M of power plants in India and abroad (AMC, field O&M, comprehensive O&M) and Mumbai Monorail O&M (Rs 296 cr, 60 months). Recent wins: Athena Rs 970 cr, Adani Tuticorin Rs 549 cr, Butibori Rs 266 cr, Yadadri Rs 279 cr. Management says O&M segment EBITDA margin 16-18%", share: "35% of Q2 FY27 revenue (Rs 570 cr)", base: "Q2 FY27 revenue from operations, Rs 1,609 cr", source: "deck p.15, p.8, p.11; concall: transcript_Dec_2026.txt p.3, p.17"}
  - {name: "Infrastructure construction (civil and structural; power and non-power; T&D clubbed in from FY27)", what_it_does: "Civil and structural works (foundations, cooling towers, CHPs, roads), railway depots and metro work, JJM water and T&D. JSW Salboni civil Rs 855 cr, Vande Bharat depot Rs 228 cr. Management: segment EBITDA margin 8-9%. Civil power backlog about Rs 4,100 cr (transcript)", share: "36% of Q2 FY27 revenue (Rs 582 cr)", base: "Q2 FY27 revenue from operations, Rs 1,609 cr", source: "deck p.15, p.5, p.11; concall: transcript_Dec_2026.txt p.3, p.13, p.18"}
  - {name: "MDO (mine development and operations): KBP mine (CCL) and Tasra mine (SAIL KTMPL)", what_it_does: "Coal mine development and operation under long MDO contracts. KBP: agreement Jun 2021, 25 years, project value Rs 9,294 cr, investment Rs 330 cr, 5 MTPA, 16% EBITDA margin at peak rated capacity (PRC). Tasra: agreement Sep 2023, 26 years, project value Rs 30,300 cr, investment Rs 1,350 cr, 4 MTPA, 25% margin at PRC. KBP earning since Nov 2025; Tasra in steady state; washery construction about 85% done. Mining order backlog Rs 39,243 cr", share: "5% of Q2 FY27 revenue (Rs 85 cr); H1 Rs 169 cr", base: "Q2 FY27 revenue from operations, Rs 1,609 cr", source: "deck p.15, p.9, p.5; concall: transcript_Dec_2026.txt p.4, p.8, p.14"}
  - {name: "Entities named on the leadership slide with no described business of their own: KTMPL, KBP Mining, PM Green Pvt Ltd (KTMPL and KBP Mining are the Tasra and KBP mine companies already on the MDO line)", what_it_does: "names only", share: "not_in_document", base: "n/a", source: "deck p.18"}
  - {name: "International operations (MENA, West Africa; UAE operations head)", what_it_does: "About 6.3 GW of O&M in MENA and West Africa (deck); Nigeria piping project; Saudi Rabigh 2 erection order Rs 492 cr (with Elsewedy and Sinohydro JV). Management: more MENA and West Africa opportunities if peace holds", share: "not_in_document (international revenue not stated in the pack)", base: "n/a", source: "deck p.3, p.4, p.11, p.18; concall: transcript_Dec_2026.txt p.7"}
  - {name: "Steel-sector packages (SAIL Bhilai and Rourkela raw material handling; sinter and pellet packages) (pipeline)", what_it_does: "Pipeline only, not a business yet. Management: Bhilai RMH combined EPC Rs 4,000-4,500 cr, steel pipeline about Rs 5,000 cr; needs a technology tie-up (Thyssenkrupp discussed). Company share of each package about Rs 2,000 cr (management)", share: "not_in_document", base: "n/a", source: "concall: transcript_Dec_2026.txt p.7, p.15"}
  - {name: "NMDC Vizag blending and material handling (pipeline, RVNL holds the contract)", what_it_does: "Pipeline. Roughly Rs 2,500 cr contract awarded by NMDC to RVNL; company evaluating with qualification issues. Earlier NMDC tender lost to low bids (management)", share: "not_in_document", base: "n/a", source: "concall: transcript_Dec_2026.txt p.16"}
  - {name: "Data centres (exploratory diversification)", what_it_does: "Management has visited data centres in Mumbai and is discussing with developers. Government plan of about 9,000 MW cited. No order or figure", share: "not_in_document", base: "n/a", source: "concall: transcript_Dec_2026.txt p.18"}
company_leads_with:
  - {fact: "Capital spent on the mines: CWIP rose from Rs 182 cr (Mar-26) to Rs 576 cr (Sep-26), +Rs 394 cr, +217% (d: 575.98 / 181.66 - 1). Investing outflow H1 Rs 422 cr. Management: washery and CHP/rail siding capex about Rs 900 cr; Tasra about Rs 600 cr spent with Rs 300 cr more by March", period: "H1 FY27", base: "consolidated", source: "deck p.20, p.21; concall: transcript_Dec_2026.txt p.9, p.10"}
  - {fact: "MDO revenue Rs 85 cr in Q2 FY27 against Rs 31 cr a year earlier (+174%). H1 Rs 169 cr (d: 84 + 85). FY27 MDO revenue target about Rs 500 cr (KBP about Rs 350 cr, Tasra about Rs 150 cr); H1 KBP Rs 119 cr and Tasra about Rs 50 cr", period: "Q2 FY27, FY27 target", base: "consolidated", source: "deck p.15; concall: transcript_Dec_2026.txt p.4, p.8, p.9, p.14"}
  - {fact: "Operating cash flow still negative in H1 FY27 but the outflow fell 95%: Rs -3 cr (H1 FY26 Rs -63 cr) (d: 2.85 / 62.59 = 4.6%, so -95%). Receivable days about 120 (management); about Rs 150 cr of WIP pending certification at the Jal Jeevan Mission water business", period: "H1 FY27", base: "consolidated", source: "deck p.21; concall: transcript_Dec_2026.txt p.13, p.14"}
  - {fact: "Order inflow (ex-MDO) Rs 4,801 cr to mid-Nov 2026, 40% of the Rs 12,000 cr FY27 target. H1 Rs 3,754 cr against Rs 2,290 cr in H1 FY26 (+64%) (d: 3,754 / 2,290 - 1). Q3-to-date about Rs 1,046 cr is inside the YTD figure", period: "H1 FY27 and YTD to mid-Nov 2026", base: "ex-MDO order inflow (deck p.10 basis)", source: "deck p.10; concall: transcript_Dec_2026.txt p.5 (H1 3,754), p.10 (Q3 1,046)"}
  - {fact: "Revenue from operations Rs 1,609 cr, +30% YoY and -0.9% QoQ. EBITDA Rs 187 cr (+18% YoY) at 11.55% (-110 bps YoY, +77 bps QoQ). PAT Rs 88 cr (+12% YoY). H1 revenue Rs 3,233 cr (+28%)", period: "Q2 FY27", base: "consolidated", source: "deck p.14, p.16, p.19"}
  - {fact: "Industrial construction down in Q2: Rs 372 cr against Rs 497 cr a year earlier (-25%, d: 372 / 497 - 1) on the deck's segment chart. Management's call gives a different prior-year base, Rs 435 cr (about -14%); see flags", period: "Q2 FY27", base: "consolidated", source: "deck p.15; concall: transcript_Dec_2026.txt p.3"}
memory_draft_check: []
kpis:
  - {id: revenue_from_ops, name_in_document: "Revenue from operations", unit: "Rs cr", disclosed: yes, where: "deck p.14, p.19; concall p.3", kind: own, latest: {value: 1609.34, period: "Q2 FY27", base: consolidated, source: "deck p.19"}}
  - {id: ebitda, name_in_document: "EBITDA (incl. other income)", unit: "Rs cr", disclosed: yes, where: "deck p.16, p.19", kind: own, latest: {value: 186.85, period: "Q2 FY27", base: consolidated, source: "deck p.19"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.16, p.19", kind: own, latest: {value: 11.55, period: "Q2 FY27", base: consolidated, source: "deck p.19"}}
  - {id: pat, name_in_document: "PAT (total) / PAT after NCI", unit: "Rs cr", disclosed: yes, where: "deck p.16, p.19", kind: own, latest: {value: 87.75, period: "Q2 FY27", base: "consolidated; PAT after NCI Rs 83.84 cr", source: "deck p.19"}}
  - {id: order_inflow_ytd, name_in_document: "Order inflow (exc. MDO), FY27 YTD", unit: "Rs cr", disclosed: yes, where: "deck p.10; concall p.4-5", kind: own, latest: {value: 4801, period: "FY27 YTD to mid-Nov 2026", base: "exc. MDO", source: "deck p.10"}}
  - {id: order_backlog_incl_mdo, name_in_document: "Order backlog (incl. MDO)", unit: "Rs cr", disclosed: yes, where: "deck p.10; concall p.4", kind: own, latest: {value: 56729, period: "FY27 YTD (Q2 results basis)", base: "incl. MDO", source: "deck p.10"}}
  - {id: mdo_backlog, name_in_document: "Mining (MDO) order book", unit: "Rs cr", disclosed: yes, where: "deck p.5; concall p.4", kind: own, latest: {value: 39243, period: "Sep-26 basis", base: "MDO", source: "deck p.5"}}
  - {id: om_backlog, name_in_document: "O&M backlog", unit: "Rs cr", disclosed: yes, where: "concall only", kind: own, latest: {value: 4642, period: "Nov 2026 (management, a year earlier Rs 2,972 cr)", base: "O&M", source: "concall: transcript_Dec_2026.txt p.6"}}
  - {id: mdo_revenue, name_in_document: "MDO revenue", unit: "Rs cr", disclosed: yes, where: "deck p.15; concall p.4", kind: own, latest: {value: 85, period: "Q2 FY27", base: consolidated, source: "deck p.15"}}
  - {id: cwip, name_in_document: "CWIP", unit: "Rs cr", disclosed: yes, where: "deck p.20 (line-item order read from the text layer)", kind: own, latest: {value: 575.98, period: "Sep-26", base: consolidated, source: "deck p.20"}}
  - {id: cfo_h1, name_in_document: "Net cash from operating activities", unit: "Rs cr", disclosed: yes, where: "deck p.21", kind: own, latest: {value: -2.85, period: "H1 FY27", base: consolidated, source: "deck p.21"}}
  - {id: om_capacity_india, name_in_document: "Capacity under O&M in India (AMC + field + comprehensive)", unit: "GW", disclosed: yes, where: "deck p.8; concall p.6", kind: own, latest: {value: 38.55, period: "Nov 2026", base: "India only; d: 10.18 + 19.40 + 8.97", source: "deck p.8"}}
guidance:
  - {item: "EBITDA margin FY27 (operating, ex other income)", status: given, value: "minimum 11.6%, reiterated (management). Including other income: 12.25-12.5%. Perimeter: consolidated", source: "concall: transcript_Dec_2026.txt p.11, p.14"}
  - {item: "EBITDA margin FY28 onward", status: given, value: "operating margin up 0.25-0.5 points over FY27 from FY28 as new orders stabilise. Perimeter: consolidated", source: "concall: transcript_Dec_2026.txt p.11"}
  - {item: "Order inflow FY27", status: given, value: "Rs 12,000 cr target. Perimeter: ex-MDO (deck chart label)", source: "deck p.10; concall: transcript_Dec_2026.txt p.4, p.5"}
  - {item: "MDO revenue FY27", status: given, value: "about Rs 500 cr (KBP about Rs 350 cr, Tasra about Rs 150 cr). Perimeter: MDO, KBP and Tasra", source: "concall: transcript_Dec_2026.txt p.14, p.9"}
  - {item: "KBP production FY27 and Tasra FY28", status: given, value: "KBP about 3 MT in FY27 (revenue plan at 2.5 MT); Tasra about 2 MT in FY28 (management yes). Perimeter: mines", source: "concall: transcript_Dec_2026.txt p.8, p.9"}
  - {item: "O&M revenue", status: given, value: "about Rs 2,100 cr in the current year, rising about Rs 500 cr to about Rs 2,600 cr by FY28. Wording in the answer is ambiguous (it also says around Rs 2,600 cr for the current year); the arithmetic supports FY28 = 2,600. Perimeter: O&M (industrial services)", source: "concall: transcript_Dec_2026.txt p.8"}
  - {item: "EPC revenue FY27", status: given, value: "about Rs 694 cr projected (management). Perimeter: EPC division", source: "concall: transcript_Dec_2026.txt p.9"}
  - {item: "Washery", status: given, value: "construction complete by end Jan 2027; trial runs Feb 2027; about 1 month of washed coal revenue in FY27. Deck p.5 says commissioning Jan 2027. Perimeter: KBP washery", source: "concall: transcript_Dec_2026.txt p.8; deck p.5"}
  - {item: "Capex FY27", status: given, value: "about Rs 350 cr additional in H2 (structural and new opportunities); washery and CHP/rail siding about Rs 900 cr; KBP project capex Rs 300-330 cr (Rs 150 cr spent). Perimeter: company, MDO assets", source: "concall: transcript_Dec_2026.txt p.9, p.10, p.16"}
  - {item: "MDO EBITDA margin", status: given, value: "10-12% now; blended 20-21% at PRC by 2029 (management). Perimeter: MDO", source: "concall: transcript_Dec_2026.txt p.17"}
  - {item: "Segment EBITDA margins (management statement)", status: given, value: "industrial services 16-18%; industrial construction and infrastructure construction 8-9%. Perimeter: segments as defined since the T&D clubbing", source: "concall: transcript_Dec_2026.txt p.17"}
  - {item: "Pipeline and hit rate", status: not_in_this_document, value: "about Rs 18,000 cr high-probability bids (management); hit rate 30-40% (management), about one-third (on another answer). Not guidance", source: "concall: transcript_Dec_2026.txt p.12, p.15"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [order_book_cover, pe_ltm]
  cross_check: [ev_ebitda_ttm, pe_on_5y_avg_eps, cfo_vs_ebitda]
  not_used: ["pb (asset-light contractor; book value is not the earning base)", "one group multiple on the whole order book (most of the book is mining contracts with their own capex and margin ramp, a different business from erection and O&M)"]
  reason: "Order-book contractor whose revenue follows order inflow and execution, so order-book cover read with P/E fits the construction and O&M part; the MDO mines are a separate mining business with a capex programme and a margin ramp, so they are valued apart."
  follows: "infra/epc note section 4 (order-book cover with P/E; cash conversion beside the multiple); differs: adds sotp_parts for the MDO mines, which the epc note reserves for L&T and Techno Electric, because MDO is most of the total order book and has its own capex plan"
  sotp_parts:
    - {part: "Construction and O&M (industrial construction, infrastructure construction, industrial services)", method: "order-book cover on the ex-MDO order book, read with P/E and cash conversion", input: "ex-MDO order book and inflow (deck p.3, p.10); Q2 FY27 segment revenue (deck p.15)"}
    - {part: "MDO (KBP and Tasra mines)", method: "EV/EBITDA at the peak-rated-capacity margin, or DCF of the contract cash flows against the stated investment; not an order-book multiple", input: "contract value, investment, tenure and peak-rated-capacity margin per mine (deck p.9); mining order book (deck p.5); mine-level debt not_in_profile"}
  needs_input: ["order_book_cover: order book and revenue are in the profile (deck p.3, p.10, p.15) but the ratio is not computed by code; use the ex-MDO book against ex-MDO revenue", "cfo_vs_ebitda: H1 operating cash flow and EBITDA are in the profile (deck p.19, p.21) but the ratio is not computed by code", "ev_ebitda_ttm: code uses FY26 EBITDA and DB FY-end net debt (net cash); the deck balance sheet (p.20) gives net debt on a different basis, reconcile before reading", "sotp: debt funding the mine assets and MDO EBITDA by mine are not split out in the profile", "sotp: peak-rated-capacity margins are contract targets (deck p.9) and the ramp timing is guidance only; manager to set the ramp view", "net debt: use the deck figure, about Rs 230 cr net debt at Mar-26 (deck p.20), over the DB net cash of Rs 943.5 cr (deck-number rule, 2026-12-13)"]
valuation_inputs:
  - {fact: "Market cap and share count: not in the documents read. Implied share count from Q2 EPS: Rs 83.84 cr PAT after NCI / EPS Rs 26.52 = 3.16 cr shares (d); share capital Rs 31.62 cr consistent with Rs 10 face value", share_count: "3.16 cr (implied, d)", source: "deck p.19, p.20"}
  - {fact: "Borrowings Rs 651 cr (non-current Rs 108 cr + current Rs 543 cr); cash and bank Rs 422 cr (cash Rs 101 cr + bank Rs 320 cr); net debt about Rs 230 cr excluding leases (d: 651.30 - 421.80 = 229.50)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.20"}
  - {fact: "Same basis at Mar-26: borrowings Rs 723 cr, cash and bank Rs 493 cr, net debt Rs 230 cr (d)", balance_sheet_date: "31 Mar 2026", base: consolidated, source: "deck p.20"}
  - {fact: "Lease liabilities Rs 12 cr at Sep-26 (non-current Rs 9.29 cr + current Rs 3.05 cr)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.20"}
  - {fact: "Non-controlling interest Rs 71 cr at Sep-26 (Rs 23 cr at Mar-26); reserves Rs 2,487 cr (Rs 2,128 cr at Mar-26)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.20"}
  - {fact: "Reserves rose Rs 358 cr in H1 FY27 against PAT after NCI of Rs 164 cr; the pack shows no equity issue or dividend to explain about Rs 195 cr (gap, not a flag)", source: "deck p.20, p.19"}
  - {fact: "Working capital at Sep-26: trade receivables Rs 1,383 cr (Mar-26 Rs 1,547 cr), inventories Rs 550 cr (Mar-26 Rs 264 cr), other current financial assets Rs 1,208 cr (Mar-26 Rs 1,114 cr, composition not stated), trade payables Rs 1,174 cr (Mar-26 Rs 930 cr)", balance_sheet_date: "30 Sep 2026", base: consolidated, source: "deck p.20"}
  - {fact: "MDO contracts: KBP project value Rs 9,294 cr, investment Rs 330 cr, 25 years; Tasra project value Rs 30,300 cr, investment Rs 1,350 cr, 26 years. Contract values from the deck, not forecasts", source: "deck p.9"}
  - {fact: "Mining order book Rs 39,243 cr; O&M backlog Rs 4,642 cr (management); ex-MDO executable order book Rs 17,486 cr (transcript) or Rs 17,317 cr (deck p.3)", source: "deck p.5, p.3; concall: transcript_Dec_2026.txt p.4, p.6"}
  - {fact: "Finance cost Rs 33.5 cr in Q2 (Rs 26.6 cr in Q1), rising on equipment loans for capex (management)", period: "Q2 FY27", base: consolidated, source: "deck p.19; concall: transcript_Dec_2026.txt p.16"}
break_signals:
  - {signal: "H1 operating cash flow Rs -3 cr against Rs -63 cr a year earlier, with a working-capital outflow of Rs 257 cr", source: "deck p.21"}
  - {signal: "EBITDA margin 11.55% in Q2 against 12.65% a year earlier; H1 11.17% against 13.33%. Management attributes the gap to a one-off high base in Uttarakhand riverbed minerals last year and to West Asia material costs", source: "deck p.19; concall: transcript_Dec_2026.txt p.4, p.10"}
  - {signal: "Client concentration: Adani about 9,720 MW of about 38,500 MW operated (about 25%), Vedanta about 5,000 MW (about 13%), Tata Power 4,000 MW (d)", source: "concall: transcript_Dec_2026.txt p.6"}
  - {signal: "Order inflow needs about Rs 7,200 cr more after mid-Nov to reach Rs 12,000 cr (d: 12,000 - 4,801); management relies on high-end opportunities (about Rs 16,000 cr identified) and steel packages", source: "concall: transcript_Dec_2026.txt p.7, p.12"}
  - {signal: "Finance cost up about 26% QoQ (Rs 26.6 cr to Rs 33.5 cr) and depreciation up to Rs 24.9 cr from Rs 17.4 cr a year earlier", source: "deck p.19; concall: transcript_Dec_2026.txt p.16"}
  - {signal: "Headcount in construction up 20-25% since the start of the year ahead of new orders (management), so cost is front-loaded", source: "concall: transcript_Dec_2026.txt p.12"}
  - {signal: "Mining ramp dependent on coal production, rainy-season low volumes in Q1 (KBP H1 about 7 lakh tonnes); H2 must carry Rs 231 cr of KBP revenue (d: 350 - 119)", source: "concall: transcript_Dec_2026.txt p.8"}
  - {signal: "Receivables held at about 120 days; JJM water certification delay; about Rs 150 cr WIP pending certification", source: "concall: transcript_Dec_2026.txt p.13, p.14"}
  - {signal: "Steel packages and NMDC opportunities depend on technology tie-ups and qualification; NMDC earlier tender won at low prices by others", source: "concall: transcript_Dec_2026.txt p.15, p.16"}
web_facts: []
flags:
  - {type: deck_vs_concall, detail: "Q2 FY26 segment bases differ: deck p.15 gives industrial construction Rs 497 cr, industrial services Rs 378 cr, infrastructure construction Rs 332 cr (sum with MDO Rs 31 cr = Rs 1,238 cr, equal to revenue on deck p.14); transcript p.3 gives Rs 435 cr, Rs 440 cr and Rs 322 cr (sum with MDO Rs 31 cr = Rs 1,228 cr, Rs 10 cr short of Rs 1,238 cr). Q2 FY27 figures agree (Rs 372 cr, Rs 570 cr, Rs 582 cr). Profile uses the deck base. Cause (a recast of segments, for instance T&D clubbed into infrastructure construction from FY27) is not stated in either document; tried (a)-(d)"}
```

## B. KPI values for POWERMECH (`cycles/2026Q4/data/kpi/kpi_values.csv`, 48 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1609 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 176 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 11 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 8 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 34 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 25 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 126 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 88 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 26.52 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 126.553 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 663.64 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1630.15 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 400.17 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 58.4166 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_from_ops |  | Q2 FY27 | 1,609.34 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | extract | ok |  |
| ebitda |  | Q2 FY27 | 186.85 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | extract | ok | EBITDA as printed on consolidated statement |
| ebitda_margin | yes | Q2 FY27 | 11.55% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | extract | ok |  |
| pat |  | Q2 FY27 | 87.75 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | extract | ok | PAT total as printed; PAT after NCI 83.84 on same page |
| order_inflow_ytd |  | FY27 YTD to mid-Nov 2026 | 4,801 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-08 | extract | ok | Order inflow exc. MDO, FY27 YTD chart |
| order_backlog_incl_mdo |  | FY27 YTD (Q2 results basis) | 56,729 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-08 | extract | ok | Footnote: based on Q2 results |
| mdo_backlog |  | Sep-26 basis | 39,243 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.5 | 2026-12-08 | extract | ok | Printed as INR 39,243 Cr of the order book sits in mining |
| om_backlog |  | Nov 2026 | 4,642 |  |  |  | Rs cr | not stated | screener/Q2FY27/transcript_Dec_2026.txt: p.6 | 2026-11-13 | extract | ok | Management statement on call; prior year Rs 2,972 cr |
| mdo_revenue |  | Q2 FY27 | 85 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.15 | 2026-12-08 | extract | ok | Q2 FY26 31 cr also on call p.4 |
| cwip |  | Sep-26 | 575.98 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-08 | extract | ok | Mar-26 181.66; line-item read from text layer |
| cfo_h1 |  | H1 FY27 | (2.85) |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.21 | 2026-12-08 | extract | ok | Sep-26 six-month column; Sep-25 (62.59) |
| om_capacity_india |  | Nov 2026 | 10.18 + 19.40 + 8.97 |  |  |  | GW | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.8 | 2026-12-08 | extract | ok | India: AMC 10.18, Field O&M 19.40, Comprehensive 8.97 as printed; total not printed, not summed |
| order_inflow | yes | Q2 FY27 | 1,890 |  |  |  | Rs cr | not stated | screener/Q2FY27/transcript_Dec_2026.txt: p.4 | 2026-11-13 | extract | ok | Approximately INR1,890 crores fresh orders in Q2 (call); not the YTD figure |
| order_book | yes | Q2 FY27 | 56,729 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-08 | extract | ok | Copied from order_backlog_incl_mdo (same item); book-to-bill not printed |
| revenue_growth | yes | Q2 FY27 | 30% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-08 | extract | ok | YoY growth, Q2 FY27 vs Q2 FY26 |
| nwc_pct_revenue | yes | Q2 FY27 | 120 |  |  |  | days | not stated | screener/Q2FY27/transcript_Dec_2026.txt: p.13 | 2026-11-13 | extract | definition_changed | Not a % of revenue: management says average net current assets at 120 days; collection period 90-120 days |
| net_debt | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall; net debt not printed; borrowings and cash on p.20 not netted |
| dc_order_inflow_book | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall; no data centre order figure (management only says exploring data centres) |
| own_dc_assets_mw | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall |
| execution_margin | yes | Q2 FY27 | 8%-9% |  |  |  | % | not stated | screener/Q2FY27/transcript_Dec_2026.txt: p.17 | 2026-11-13 | extract | ok | Industrial and infrastructure construction EBITDA: management said less than 10%, 8%-9% level (verbal range) |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_ebitda_margin_fy27_operating_ex_other_in | 11.6% operating margin without other income | FY27 | screener/Q2FY27/transcript_Dec_2026.txt: p.11 | 2026-11-13 | ok | Q&A p.14: 12.25%-12.5% including other income |
| guidance_ebitda_margin_fy28_onward | operating margin improvement of 0.25%-0.5% over the FY 2027 numbers | FY28 onward | screener/Q2FY27/transcript_Dec_2026.txt: p.11 | 2026-11-13 | ok |  |
| guidance_order_inflow_fy27 | INR 12,000 Cr milestone in FY 27 | FY27 | screener/Q2FY27/ppt_Dec_2026.txt: p.10 | 2026-12-08 | ok | Same target on call p.4 |
| guidance_mdo_revenue_fy27 | Rs 500 crore combined (KBP Rs 350 crore, Tasra Rs 150 crore) | FY27 | screener/Q2FY27/transcript_Dec_2026.txt: p.14 | 2026-11-13 | ok |  |
| guidance_kbp_production_fy27_and_tasra_fy28 | KBP around 3 million tons FY27; Tasra 2 million tons FY28 | FY27 (KBP); FY28 (Tasra) | screener/Q2FY27/transcript_Dec_2026.txt: p.8 | 2026-11-13 | ok | Tasra 2 million tons FY28 confirmed on p.9 (analyst assumption, management said Yes) |
| guidance_o_m_revenue | INR2,100 crores for the current year; further INR500 crores by 2028 | FY27; 2028 | screener/Q2FY27/transcript_Dec_2026.txt: p.8 | 2026-11-13 | ok | Same passage also says projected around INR2,600 crores for the current year; conflicting, not resolved |
| guidance_epc_revenue_fy27 | INR694 crores projected from EPC | FY27 | screener/Q2FY27/transcript_Dec_2026.txt: p.9 | 2026-11-13 | ok |  |
| guidance_washery | washery construction complete by end January 2027; trial runs February 2027; one month of washed-coal revenue in FY27 | FY27 | screener/Q2FY27/transcript_Dec_2026.txt: p.8 | 2026-11-13 | ok |  |
| guidance_capex_fy27 | Overall capex around INR900 crores (washery and CHP railway siding together); KBP project capex INR300-330 crores | FY27 | screener/Q2FY27/transcript_Dec_2026.txt: p.9 | 2026-11-13 | ok | Tasra another INR300 crores by March 2027 on p.10 |
| guidance_mdo_ebitda_margin | 20%-21% blended average EBITDA margin at peak rated capacity | 2029 (at peak rated capacity) | screener/Q2FY27/transcript_Dec_2026.txt: p.17 | 2026-11-13 | ok | Management: MDO currently 10%-12% of EBITDA |
| guidance_segment_ebitda_margins_management_statem | O&M 16%-18%; industrial and infrastructure construction 8%-9% | not stated | screener/Q2FY27/transcript_Dec_2026.txt: p.17 | 2026-11-13 | ok | Current segment margins as stated, not a forward guide |
| guidance_pipeline_and_hit_rate | bid pipeline about INR18,000 crores high-probability (ETC, EPC, civil, O&M); steel about INR5,000 crores; hit ratio 30%-40% minimum | not stated | screener/Q2FY27/transcript_Dec_2026.txt: p.12 | 2026-11-13 | ok | Profile status said not in this document; it is on p.12. p.15 says hit rate about one-third |

**Profile may be stale** (fetch agent, 2026-11-13): New segment as printed: the steel segment is coming up in a big way; Bhilai raw material handling EPC package INR4,000-4,500 crore being tied up with a technology partner (source screener/Q2FY27/transcript_Dec_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['order_book_cover', 'pe_ltm']; cross-check: ['ev_ebitda_ttm', 'pe_on_5y_avg_eps', 'cfo_vs_ebitda']; not used: ['pb (asset-light contractor; book value is not the earning base)', 'one group multiple on the whole order book (most of the book is mining contracts with their own capex and margin ramp, a different business from erection and O&M)']
- reason: Order-book contractor whose revenue follows order inflow and execution, so order-book cover read with P/E fits the construction and O&M part; the MDO mines are a separate mining business with a capex programme and a margin ramp, so they are valued apart.; follows: infra/epc note section 4 (order-book cover with P/E; cash conversion beside the multiple); differs: adds sotp_parts for the MDO mines, which the epc note reserves for L&T and Techno Electric, because MDO is most of the total order book and has its own capex plan; needs input: ['order_book_cover: order book and revenue are in the profile (deck p.3, p.10, p.15) but the ratio is not computed by code; use the ex-MDO book against ex-MDO revenue', 'cfo_vs_ebitda: H1 operating cash flow and EBITDA are in the profile (deck p.19, p.21) but the ratio is not computed by code', 'ev_ebitda_ttm: code uses FY26 EBITDA and DB FY-end net debt (net cash); the deck balance sheet (p.20) gives net debt on a different basis, reconcile before reading', 'sotp: debt funding the mine assets and MDO EBITDA by mine are not split out in the profile', 'sotp: peak-rated-capacity margins are contract targets (deck p.9) and the ramp timing is guidance only; manager to set the ramp view', 'net debt: use the deck figure, about Rs 230 cr net debt at Mar-26 (deck p.20), over the DB net cash of Rs 943.5 cr (deck-number rule, 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 7729.2 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -943.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1630.15 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 638.8 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 6785.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 10.62 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 19.3149 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 29.31 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 83.41 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.517 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 83.41 (DB freeze 2026-12-04) |
| pb | 3.0691 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 7,729 cr; rank (trading universe) 675; GICS Construction & Engineering; last results 2026-11-11.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 2,710 cr | 253 cr | 9.3 | 139 cr | 47.99 | 14.3 | 0.51 | 175 cr | 131 cr |
| 2023 | 3,601 cr | 362 cr | 10.1 | 209 cr | 69.75 | 18.0 | 0.37 | 182 cr | 129 cr |
| 2024 | 4,207 cr | 456 cr | 10.8 | 248 cr | 80.70 | 15.9 | 0.22 | 205 cr | 112 cr |
| 2025 | 5,234 cr | 551 cr | 10.5 | 326 cr | 104.25 | 16.3 | 0.34 | 1 cr | -162 cr |
| 2026 | 6,062 cr | 639 cr | 10.5 | 364 cr | 114.35 | 15.6 | 0.26 | 387 cr | 52 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 400 cr; 1y / 3y TTM NI CAGR 22.485 / 20.612; quality comment: valid data
- Net cash Rs 944 cr at 31-Mar-26 (total debt 664 - cash 1,607, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,630 cr at 30-Sep-26; gross debt FY21 515, FY22 531, FY23 477, FY24 396, FY25 735, FY26 664. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.07; P/E 19.3; fwd P/E 1y / 2y 17.4 / 12.5
- Estimates: FY1 revenue growth 19.007; FY1 / FY2 EPS growth 11.337 / 55.113
- Price: close 2,444.70; change 1m / 3m / 6m / 1y 13.0% / -1.5% / -3.2% / 2.8%; distance from 52-week high -18.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 58.42% (0.00 pp), MF 20.17% (0.39 pp), FII 6.34% (-0.21 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 57.2687, STG 36.262, LTG 60.1783, value 86.9501, RS 1y 51.25, momentum 44.8071; bottom-quintile: none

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.7767 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 2.6504 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 20.1715 | >= 2.5 |
| default probability (SDP) | 0.0671 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 12.8753 cr/day; % days 98.3051; one-mil % 0.7767; max 2.6504.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POWERMECH/quarterly.csv` <- https://www.screener.in/company/POWERMECH/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 87 vs workbook 82.03; Mar 2025: screener 130 vs workbook 117.24; Jun 2025: screener 81 vs workbook 52.52; Sep 2025: screener 78 vs workbook 74.92 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1035.0 | 11.0 | 123.0 | 12.0 | 10.0 | 101.0 | 70.0 | 21.22 |
| Dec 2024 | 1338.0 | 21.0 | 151.0 | 11.0 | 9.0 | 121.0 | 87.0 | 25.95 |
| Mar 2025 | 1853.0 | 42.0 | 214.0 | 12.0 | 17.0 | 181.0 | 130.0 | 37.08 |
| Jun 2025 | 1293.0 | 28.0 | 170.0 | 13.0 | 11.0 | 136.0 | 81.0 | 16.61 |
| Sep 2025 | 1238.0 | 20.0 | 146.0 | 12.0 | 11.0 | 111.0 | 78.0 | 23.7 |
| Dec 2025 | 1420.0 | 6.0 | 160.0 | 11.0 | 13.0 | 124.0 | 100.0 | 29.73 |
| Mar 2026 | 2111.0 | 14.0 | 226.0 | 11.0 | 10.0 | 187.0 | 153.0 | 45.09 |
| Jun 2026 | 1624.0 | 26.0 | 167.0 | 10.0 | 9.0 | 126.0 | 89.0 | 25.23 |
| Sep 2026 | 1609.0 | 30.0 | 176.0 | 11.0 | 8.0 | 126.0 | 88.0 | 26.52 |

## 3. Return since the last rebalance

- infra: 9.9% (2026-09-16 -> 2026-12-03); vs benchmark 3.2 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: 7.3% (2026-09-17 -> 2026-12-03); vs benchmark 1.2 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POWERMECH/Q2FY27/`)

Not in S3. Transcript from screener.in (Dec 2026): `stocks/POWERMECH/screener/Q2FY27/transcript_Dec_2026.txt` (read it in full; quarter check: ok: Q2 FY27 x4, Q2FY27 x1). 

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as one of strong execution and continued growth, with revenue rising 26% year on year to INR 1,632 crore as core civil infrastructure, industrial EPC, O&M and international projects all improved. EBITDA was INR 176 crore with a 10.8% margin, but profitability was held back by higher material and execution costs, including conflict-related expenses, royalty changes at KRBM and weaker mining margins, even as profit after tax and EPS of INR 25.23 moved higher year on year. Order inflows of about INR 1,864 crore kept intake diversified across infrastructure, industrial construction and O&M, while the backlog remained large at about INR 55,398 crore, supported by a domestic business mix of 96% and a power-heavy revenue base. Management emphasised opportunities in thermal power, BOP systems and civil work, alongside private-sector traction with Adani and JSW, and said mining ramp-up should lift margins over time. Near term, it expects KRBM margins to stay around 10% to 11% and reiterated confidence in meeting full-year execution, order book and margin targets.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.5** (previous 8.2 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for POWERMECH in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for POWERMECH in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for POWERMECH in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 7)
- no broker score for POWERMECH in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Significant order win: Rs 9.7 billion (~$102m) O&M contract from Vedanta Power for a 2x600 MW thermal plant in Chhattisgarh over 60 months (2026-09-09) — a large, multi‑year, company-specific revenue driver
- Material O&M win: Rs 5.49 billion (~$57.2m) contract from Moxie Power Generation with 60‑month tenor; shares rose ~3.8% pre-open and ~3.4% to Rs 2,478.7 on the news (2026-09-30)
- State utility O&M award: Rs 2.7 billion contract from Telangana Power Generation Corporation for Yadadri TPS (CHP/AHP, 3-year scope); shares up as much as 3.2% post‑announcement (2026-09-29)
- Additional new business flow: Rs 3.27 billion order announced (2026-10-19), reinforcing sustained order intake momentum
- Further order inflow: unit secured a $52.1 million (~Rs 4.3 billion) order (2026-11-06), adding to executable pipeline

**NNS (news negatives): 9** (previous 10)
- No enforcement actions, fraud allegations, or defaults reported in any article within the window (no CBI/SEBI/ED/IT actions mentioned)
- The only clearly negative‑toned item is a generic 'Key Risks' overview (2026-09-11) that lists potential risks but cites no adverse event or confirmed setback
- Quarterly result coverage (Q2) was neutral, with no press-reported miss, dispute, or executive exit (2026-11-11)
- Market reactions to multiple order wins were positive (e.g., 3.2%–3.8% share price upticks), and no company‑specific negative developments surfaced to offset these

## 6. Broker reports (S3 `aiBrokerReport_output/POWERMECH/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): ICICI Securities: Buy TP 2950

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POWERMECH/screener/Q2FY27/ppt_Dec_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-11 [Q2 Financial Results; +0.0/-0.0]: Power Mech Projects Ltd reported its Q2 consolidated financial results. The company's Q2 consolidated net profit stood at INR 838.4 million, and its Q2 consolidated revenue from operations reached INR 16,093.4 million.
- 2026-11-06 [Unit Secures New Order; +0.9/-0.05]: A unit of Power Mech Projects Ltd has successfully secured a new order with an aggregate value of $52.1 million. This indicates new business for the company.
- 2026-10-19 [New Order Win; +0.95/-0.0]: Power Mech Projects Ltd has secured a new order valued at 3.27 billion Rupees. This order represents new business for the company.
- 2026-09-30 [Power Mech Projects Secures New Order & Share Price Increase; +0.98/-0.0]: Power Mech Projects Ltd (POMP.NS) has secured an order worth 5.49 billion rupees ($57.2 million) from Moxie Power Generation. This contract is for providing operation and maintenance services and has a duration of 60 months. Following this announcement, the company's shares saw a significant increase, rising 3.83% in pre-open trade and 3.4% to 2,478.7 rupees, marking its sharpest gain since end-Ju
- 2026-09-29 [Order for Yadadri Thermal Power Station Maintenance; +0.9/-0.0]: Power Mech Projects Ltd secured an order worth 2.7 billion rupees ($28.1 million) from Telangana Power Generation Corporation. This contract is for the maintenance and operation of the coal handling plant and ash handling plant for units 1 to 5 of the Yadadri thermal power station, to be executed over a three-year period. The announcement led to a positive market response, with the company's share
- 2026-09-29 [New Order Valued at 5.49 Billion Rupees; +0.8/-0.0]: Power Mech Projects Ltd announced receiving a new order valued at 5.49 billion rupees. Specific details regarding the client or project scope were not disclosed in the brief.
- 2026-09-28 [New Order Win from Telangana Power Generation Corporation; +0.95/-0.0]: Power Mech Projects Ltd has secured an Operation & Maintenance (O&M) contract from Telangana Power Generation Corporation. This order is valued at approximately Rs. 279.20 crore (or 2.79 billion rupees) and encompasses the comprehensive O&M and upkeep of the ash handling plant and coal handling plant at the YTPS facility, specifically covering five 800 MW units. This contract is highlighted as a k

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / epc): YoY; vs the FY inflow guide. row in B: 1,890 Rs cr (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / epc): order book / TTM revenue; share from government and from slow-moving projects. row in B: 56,729 Rs cr (Q2 FY27, ok)
- **Revenue growth vs guidance** (`revenue_growth`, shared; infra / epc): execution vs the FY guide. row in B: 30% % (Q2 FY27, ok)
- **EBITDA margin vs guidance** (`ebitda_margin`, shared; infra / epc): core EPC margin. row in B: 11.55% % (Q2 FY27, ok)
- **Working capital** (`nwc_pct_revenue`, shared; infra / epc): NWC % of revenue; government receivables; arbitration claims. row in B: 120 days (Q2 FY27, definition_changed)
- **Net debt** (`net_debt`, shared; infra / epc): standalone net debt trend. row in B:   (Q2 FY27, not_disclosed)
- **DC order inflow and book** (`dc_order_inflow_book`, shared; ai_dc / construction_mep): DC-related orders (MEP, EPC, pre-engineered buildings). row in B:   (Q2 FY27, not_disclosed)
- **Own DC assets (Techno)** (`own_dc_assets_mw`, shared; ai_dc / construction_mep): MW built / operated in the DC platform. row in B:   (Q2 FY27, not_disclosed)
- **Execution and margin** (`execution_margin`, shared; ai_dc / construction_mep): as for Infra EPC. row in B: 8%-9% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

