# DIACABS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Diamond Power Infrastructure Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/DIACABS/`.

- **infra** (SCTR_0005): universe; sub-sector **cables_wires** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **cables** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/DIACABS.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: DIACABS
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/DIACABS/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-03}
  - {path: "cycles/2026Q4/stocks/DIACABS/concall/Q2FY27/OverallSummary_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-07}
  - {path: "cycles/2026Q4/stocks/DIACABS/concall/Q2FY27/Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-07}
  - {path: "cycles/2026Q4/stocks/DIACABS/concall/Q2FY27/Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-07}
  - {path: "cycles/2026Q4/stocks/DIACABS/concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-07}
business_type: commodity_converter
template_fit: partly_fits
template_fit_reason: "Cables (ex data-centre, 40%) and conductors (31%) are metal-spread products with metal pass-through. Data-centre cables (23% of Q2 revenue) are sold through EPC contractors with a 28% price-variation clause. The polymer complex is a new backward-integration build."
template_fit_source: "deck p.5, p.10, p.17; concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"
segments:
  - {name: "Cables ex data-centre (MV, EHV, solar, LT)", what_it_does: "11/33 kV MV, 66 kV EHV, 3.3 kV solar and 1.1 kV LT cables. Split: 33 kV Rs 199 cr, 11 kV Rs 128 cr, 3.3 kV solar Rs 39 cr, 66 kV EHV Rs 34 cr, 1.1 kV LT Rs 11 cr, 22 kV under Rs 1 cr", share: "40% of Q2 FY27 revenue (Rs 412 cr)", base: "Q2 FY27 revenue Rs 1,032 cr", source: "deck p.10"}
  - {name: "Conductors (AL-59, ECO, HTLS; ACSR exited)", what_it_does: "AL-59 conductors incl. Rs 974 cr of AL-59 Lapwing for the HVDC programme in the order book. ACSR production stopped. HTLS is a small niche, below 5% of topline at best; HTLS runs through a partnership named TS Conductor (nature of the tie-up not described)", share: "31% of Q2 FY27 revenue (Rs 315 cr, deck chart)", base: "Q2 FY27 revenue Rs 1,032 cr", source: "deck p.10 (share); deck p.17 (HVDC); concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json (HTLS, ACSR); concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json (TS Conductor)"}
  - {name: "Data-centre cables", what_it_does: "Copper cable line, nil in Q1 FY27, live from Q2. Sold on EPC orders from L&T, AurionPro, Sterling & Wilson and Blue Star. Data-centre orders Rs 485 cr basic, about Rs 620 cr with 28% PV clause; Rs 242 cr executed in Q2", share: "23% of Q2 FY27 revenue (Rs 242 cr)", base: "Q2 FY27 revenue Rs 1,032 cr", source: "deck p.5, p.10; deck p.18 (orders)"}
  - {name: "Others (not described in the documents)", what_it_does: "Not described in the documents read", share: "6% of Q2 FY27 revenue (Rs 62 cr)", base: "Q2 FY27 revenue Rs 1,032 cr", source: "deck p.10"}
  - {name: "Integrated polymer complex (planned, captive; under build)", what_it_does: "Polymer compounding on existing land, total 84,500 t. Phase 1 (Rs 78 cr): 66,500 t, six compounding lines, commissioning Jun-Dec 2027. Phase 2 (18,000 t): Swiss-engineered XLPE line for 66-400 kV, early 2028. Polymers are 35-40% of MV/EHV cable cost", share: "not_in_document (no revenue; captive input)", base: "n/a", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; deck p.29 (machinery frozen at 28 Sep 2026 review)"}
  - {name: "Exports (UAE and Middle East distributor; US and Europe pre-qualification underway)", what_it_does: "Export team formed; distributors appointed in UAE and Middle East; management expects material exports in FY27-28", share: "not_in_document", base: "n/a", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; concall: OverallSummary_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.txt"}
  - {name: "Green hydrogen and offshore cables (named priority, not yet sized)", what_it_does: "Management says it prioritises these markets and expects to share positive developments shortly. No figures given", share: "not_in_document", base: "n/a", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {name: "Single-core 3.3 kV solar cable line (planned 1,000 km per month)", what_it_does: "Plan to build a 1,000 km-per-month single-core 3.3 kV plant in about 18 months for solar cable demand. The same file also says a single-core solar cable project is already on stream", share: "not_in_document", base: "n/a", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
company_leads_with:
  - {fact: "Data-centre cables started in Q2 FY27 at Rs 242 cr, 23% of quarterly revenue, nil in Q1 (from nil, so ranked first). Rs 240 cr of it was delivered in September alone", period: "Q2 FY27", base: "not stated", source: "deck p.5, p.10; concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Net debt Rs 527 cr turned into net cash Rs 572 cr after the July QIP (Rs 1,614 cr raised); net worth from negative Rs 604 cr to Rs 764 cr. Swing of about Rs 1,099 cr (d) 572 + 527", period: "post-QIP vs before it (balance-sheet dates not stated)", base: "not stated", source: "concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Q2 FY27 PAT Rs 108 cr against Rs 28 cr a year earlier, 3.9x (+286%, d: 108 / 28 - 1); EBITDA Rs 133 cr, +189% YoY, margin 12.9%", period: "Q2 FY27", base: "not stated", source: "deck p.2; concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Q2 FY27 revenue Rs 1,032 cr, +135% YoY and +50% QoQ (d: 1,032 / 690 - 1 = 50%)", period: "Q2 FY27", base: "not stated", source: "deck p.2; concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json (QoQ)"}
  - {fact: "Polymer complex: total capacity 84,500 t, Rs 170 cr investment; Phase 1 66,500 t fully captive, commissioning Jun-Dec 2027. Management expects the EBITDA margin band to move from 11-13% to 14-16% after it starts (about +25% at the midpoints, (d) 15 / 12 - 1)", period: "plan to Dec 2027", base: "not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Firm order book Rs 3,735 cr at quoted value at Sep-26, up from Rs 3,240 cr at Mar-26 (+15%, d: 3,735 / 3,240 - 1). H1 FY27 order inflow Rs 2,217 cr, against Rs 3,122 cr for all of FY26. Book-to-bill 1.29x (check: (d) 3,735 - 3,240 + 1,722 = 2,217)", period: "H1 FY27", base: "not stated", source: "deck p.19, p.17; concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Legacy receivables overhang Rs 957 cr. Rs 300 cr expected to be recovered, Rs 116 cr acknowledged payable by customers. About 24 months to resolve (no change measured)", period: "Mar-26 to Q2 FY27", base: "not stated", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Sales to Adani Group now below 30% of topline, against a stated long-term cap of 20% (no change measured)", period: "Q2 FY27", base: "not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
memory_draft_check: []
kpis:
  - {id: dc_cable_revenue, name_in_document: "Data-centre cables revenue", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.10", kind: own, latest: {value: 242, period: "Q2 FY27", base: "not stated", source: "deck p.10"}}
  - {id: revenue, name_in_document: "Revenue", unit: "Rs cr", disclosed: yes, where: "deck p.2", kind: own, latest: {value: 1032, period: "Q2 FY27", base: "not stated", source: "deck p.2"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.2", kind: own, latest: {value: 12.9, period: "Q2 FY27", base: "not stated", source: "deck p.2"}}
  - {id: pat, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.2", kind: own, latest: {value: 108, period: "Q2 FY27", base: "not stated", source: "deck p.2"}}
  - {id: order_inflow, name_in_document: "Order inflow (implied)", unit: "Rs cr", disclosed: yes, where: "deck p.19 (chart); deck p.17 (book)", kind: own, latest: {value: 2217, period: "H1 FY27", base: "not stated", source: "deck p.19"}}
  - {id: order_book, name_in_document: "Firm order book at quoted value", unit: "Rs cr", disclosed: yes, where: "deck p.17, p.19", kind: own, latest: {value: 3735, period: "Sep-26", base: "not stated", source: "deck p.17"}}
  - {id: book_to_bill, name_in_document: "Book-to-bill", unit: "x", disclosed: yes, where: "concall: Pos_DIACABS file", kind: own, latest: {value: 1.29, period: "H1 FY27", base: "not stated", source: "concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}}
  - {id: net_cash, name_in_document: "Net debt / net cash", unit: "Rs cr", disclosed: yes, where: "concall: Pos_DIACABS file (not in deck text)", kind: own, latest: {value: 572, period: "post-QIP (date not stated)", base: "not stated", source: "concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}}
  - {id: legacy_receivables, name_in_document: "Legacy receivables overhang", unit: "Rs cr", disclosed: yes, where: "concall: Neg_DIACABS file", kind: own, latest: {value: 957, period: "Q2 FY27 call", base: "not stated", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}}
  - {id: adani_share, name_in_document: "Adani Group share of sales", unit: "%", disclosed: yes, where: "concall: Plan_DIACABS file", kind: own, latest: {value: "below 30", period: "Q2 FY27 call", base: "not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}}
guidance:
  - {item: "FY27 revenue", status: given, value: "Rs 4,300 cr (deck p.34 chart). Implies about Rs 2,578 cr in H2 after Rs 1,722 cr in H1 (d: 4,300 - 1,722 = 2,578). Perimeter not stated", source: "deck p.34"}
  - {item: "FY28 and FY29 revenue targets", status: given, value: "FY28 Rs 7,500 cr; FY29 Rs 10,000 cr (chart labels, labelled as targets). Perimeter not stated", source: "deck p.34"}
  - {item: "Data-centre revenue, current year", status: given, value: "about Rs 750 cr. Perimeter: data-centre customers; perimeter not stated otherwise", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "Order inflow, Q3-Q4", status: given, value: "Rs 350-400 cr a month; about 50% of next-year target by end Q3; full next-year book by end Q4. Perimeter not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "EBITDA margin band", status: given, value: "11-13% until polymer plant runs (Dec 2027); 14-16% after. Perimeter not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "EHV share of topline", status: given, value: "double-digit % of topline in Q3 and Q4 FY27. Perimeter not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "Polymer EBITDA benefit", status: given, value: "about 3.5% EBITDA uplift (polymer initiative); Rs 120 cr EBITDA from EHV compounding plant at 30% post-tax IRR. Perimeter: polymer initiative and EHV plant; phase not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "Capacity", status: given, value: "polymer 84,500 t total (66,500 t Phase 1, 18,000 t Phase 2); 1,000 km-per-month single-core 3.3 kV plant in about 18 months; sixth CCV line in under one year. Perimeter: company cable and polymer plants", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "Exports", status: given, value: "material contribution expected in FY27-28; not quantified. Perimeter not stated", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "Legacy receivables", status: given, value: "Rs 300 cr recovery viewed as positive; Rs 116 cr confirmed payable; about 24 months. Perimeter: legacy pool of Rs 957 cr", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {item: "Tax", status: given, value: "carry-forward losses Rs 1,432 cr at 31 Mar; normal tax from Q1 2029. Perimeter: company", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [pe_on_5y_avg_eps, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a margin peak)", "pb (not computed by code and the equity base was reset by the QIP and the resolution plan)"]
  reason: "Cables and conductors are a spread on aluminium and copper with price-variation clauses, so EV/EBITDA is the main measure; the data-centre line is cable sold through EPC contractors and is valued with the rest, without a data-centre premium."
  follows: "ai_dc/cables note (valuation adjustment: none) and infra/cables_wires note section 4 (commodity_converter default); ev_per_tonne replaced by ex-metal volume growth read next to the multiple"
  needs_input: ["ev_ebitda_ttm: code uses FY26 EBITDA and 31-Mar-26 net debt, both before the July QIP and the H1 FY27 step-up; the company reports net cash after the QIP (concall Pos), so the code figure is not the current balance sheet; refresh with a 4-quarter TTM and post-QIP net cash and date", "pe_on_5y_avg_eps and ltm_vs_5y_avg_eps: the 5-year EPS base is from the pre-QIP, pre-resolution years (tiny base, share count has risen after the QIP, count not in pack); the infra note says the maximum of the range is a distorted base, read the median", "ex-metal volume growth: company says growth is inflated by metal pass-through and should be judged on volume, but no tonnage is in the profile", "share count and market cap after the QIP: not in pack (code takes market cap from the workbook)", "legacy receivables (not in EV/EBITDA): treatment of the recoverable part is a manager decision; amounts are in valuation_inputs", "legacy receivables (Rs 957 cr overhang, about Rs 300 cr expected recoverable) are read as a separate line next to EV/EBITDA, not netted into EV (decided 2026-12-13); net debt: use the company-reported post-QIP net cash of Rs 572 cr (concall) over the DB 31-Mar-26 figure (deck-number rule, 2026-12-13)"]
valuation_inputs:
  - {fact: "Firm order book Rs 3,735 cr at quoted value; about Rs 4,300 cr at current market prices (about 15% more, all orders carry price-variation clauses)", source: "deck p.17"}
  - {fact: "Net worth Rs 764 cr (from negative Rs 604 cr); net cash Rs 572 cr (from net debt Rs 527 cr)", balance_sheet_date: "post-QIP; exact date not stated", base: "not stated", source: "concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "July QIP raised Rs 1,614 cr; Rs 78 cr of it in the QIP GCP account for the polymer Phase 1", share_count: "not in pack", source: "concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Market cap and share count: not in the documents read", share_count: "not in pack", source: "not_in_this_document (deck text layer, Overall, Pos, Neg, Plan)"}
  - {fact: "Carry-forward tax losses Rs 1,432 cr at 31 Mar; normal corporate tax from Q1 2029", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Legacy receivables Rs 957 cr; Rs 300 cr expected to be recovered; Rs 116 cr acknowledged payable", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Polymer complex investment Rs 170 cr (Phase 1 Rs 78 cr); funding Rs 78 cr from QIP GCP account and Rs 100 cr internal accruals, plus debt if needed", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Incremental capex Rs 366 cr across six to seven projects, of which about Rs 75 cr for balancing equipment; mainly margin (backward integration) rather than volume", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Polymer EBITDA uplift about 3.5%; EHV compounding plant Rs 120 cr EBITDA via captive use, 30% post-tax IRR", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {fact: "Company targets: revenue Rs 7,500 cr FY28 and Rs 10,000 cr FY29 (perimeter not stated)", source: "deck p.34"}
break_signals:
  - {signal: "Data-centre revenue concentrated in one month: Rs 240 cr of Rs 242 cr in September", source: "concall: Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {signal: "Management says top-line growth is inflated by metal pass-through and should be judged on volume", source: "concall: OverallSummary_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.txt"}
  - {signal: "Metal price lag about 30 days; can move margins by about 1% depending on aluminium direction", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {signal: "Legacy receivables Rs 957 cr; recovery expected to take about 24 months", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {signal: "Undercutting in MV and EHV cables; management cites quality issues in the market", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {signal: "Dependence on power, roads and government tenders; policy and geopolitical risk flagged by management", source: "concall: Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json"}
  - {signal: "H2 must deliver about Rs 2,578 cr (d: 4,300 - 1,722) against Rs 1,722 cr in H1, a 50% step-up; order book must convert", source: "concall: Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json; deck p.34"}
web_facts: []
flags: []
```

## B. KPI values for DIACABS (`cycles/2026Q4/data/kpi/kpi_values.csv`, 42 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1032 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 115 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 11 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 18 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 12 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 13 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 109 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 108 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 1.8 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 5.0724 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 2536.5 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 648.064 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 276.663 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 74.0337 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| dc_cable_revenue |  | Q2 FY27 | 242 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-03 | extract | ok | data-centre cables; 23% of Q2 revenue (also p.5) |
| revenue |  | Q2 FY27 | 1,032 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-03 | extract | ok |  |
| ebitda_margin | yes | Q2 FY27 | 12.9% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-03 | extract | ok | EBITDA Rs 133 cr; SHARED line |
| pat |  | Q2 FY27 | 108 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-03 | extract | ok |  |
| order_inflow |  | H1 FY27 | 2,217 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.j | 2026-11-07 | extract | ok | half-year inflow per concall Pos file; deck p.19 chart does not map labels to periods |
| order_book |  | Sep-26 | 3,735 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-03 | extract | ok | firm order book at quoted value |
| book_to_bill |  | H1 FY27 | 1.29 |  |  |  | x | not stated | concall/Q2FY27/Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.j | 2026-11-07 | extract | ok | printed as 1.29x |
| net_cash |  | post-QIP (date not stated) | 572 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.j | 2026-11-07 | extract | ok | net cash after July QIP, printed as net cash of INR572 crores; not in deck text |
| legacy_receivables |  | Q2 FY27 call | 957 |  |  |  | Rs cr | not stated | concall/Q2FY27/Neg_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.j | 2026-11-07 | extract | ok | legacy receivables overhang; recovery about 24 months |
| adani_share |  | Q2 FY27 call | below 30% |  |  |  | % | not stated | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | extract | ok | Adani Group sales printed as below 30% of topline; long-term cap 20% |
| sales_volume | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; volume growth not printed as a number (concall says growth is partly real volume) |
| mix_institutional_b2c_export | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; institutional vs B2C and export share not printed (product mix on p.10 only) |
| capacity_capex | yes | Q2 FY27 | 366 |  |  |  | Rs cr | not stated | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | extract | ok | incremental investment across six to seven projects; utilisation not disclosed |
| working_capital_days | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; no debtor or inventory days printed |
| dc_ehv_cable_demand | yes | Q2 FY27 | 485 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-03 | extract | ok | DC orders basic Rs cr (about 620 with 28% PV clause); EHV share has no number, see G06 |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue | INR4,300 crore to INR4,500 crore | FY27 | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | reaffirmed on call; deck p.34 bar shows 4,300 |
| guidance_fy28_and_fy29_revenue_targets | Rs 7,500 cr (FY28 target); Rs 10,000 cr (FY29 target) | FY28 and FY29 | screener/Q2FY27/ppt_Nov_2026.txt: p.34 | 2026-11-03 | ok | deck chart labels |
| guidance_data_centre_revenue_current_year | about INR750 crore | current year | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | data-centre customers topline; same figure in Pos file |
| guidance_order_inflow_q3_q4 | expects order inflows to rise materially in Q3 and Q4 | Q3 and Q4 | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | monthly intake INR350-400 crore; about 50% of next-year target by end Q3 |
| guidance_ebitda_margin_band | remain in the 11% to 13% range until the polymer plant starts operating in December 2027 | until December 2027 | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | after polymer plant start, 14% to 16% band (same file) |
| guidance_ehv_share_of_topline | EHV cables to contribute double-digit percentages of topline in Q3 and Q4 | Q3 and Q4 | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | no number given |
| guidance_polymer_ebitda_benefit | expects the initiative to add about 3.5% to EBITDA | not stated | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | backward integration into polymers; Pos file says roughly 3.5% |
| guidance_capacity | total capacity of 84,500 tons | Phase 1 June to December 2027; | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | Phase 1 adds 66,500 tons; Phase 2 18,000 tons |
| guidance_exports | expects exports to contribute materially in FY27-28 | FY27-28 | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok |  |
| guidance_legacy_receivables | the remaining legacy receivables recovery process is expected to take about 24 months | about 24 months | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | INR957 crore pool; INR116 crore confirmed payable |
| guidance_tax | carry-forward tax losses of INR1,432 crores as of 31 March | until Q1 2029 | concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b513529a3b5fb8155. | 2026-11-07 | ok | normal corporate tax from Q1 2029 per same file |

**Profile may be stale** (fetch agent, 2026-11-07): September resolution plan prepaid in full a year early; company exits NCLT process, lender charge releases to follow (source concall/Q2FY27/Pos_DIACABS_Q2FY27_6af5351b513529a3b5fb8155.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['pe_on_5y_avg_eps', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a margin peak)', 'pb (not computed by code and the equity base was reset by the QIP and the resolution plan)']
- reason: Cables and conductors are a spread on aluminium and copper with price-variation clauses, so EV/EBITDA is the main measure; the data-centre line is cable sold through EPC contractors and is valued with the rest, without a data-centre premium.; follows: ai_dc/cables note (valuation adjustment: none) and infra/cables_wires note section 4 (commodity_converter default); ev_per_tonne replaced by ex-metal volume growth read next to the multiple; needs input: ['ev_ebitda_ttm: code uses FY26 EBITDA and 31-Mar-26 net debt, both before the July QIP and the H1 FY27 step-up; the company reports net cash after the QIP (concall Pos), so the code figure is not the current balance sheet; refresh with a 4-quarter TTM and post-QIP net cash and date', 'pe_on_5y_avg_eps and ltm_vs_5y_avg_eps: the 5-year EPS base is from the pre-QIP, pre-resolution years (tiny base, share count has risen after the QIP, count not in pack); the infra note says the maximum of the range is a distorted base, read the median', 'ex-metal volume growth: company says growth is inflated by metal pass-through and should be judged on volume, but no tonnage is in the profile', 'share count and market cap after the QIP: not in pack (code takes market cap from the workbook)', 'legacy receivables (not in EV/EBITDA): treatment of the recoverable part is a manager decision; amounts are in valuation_inputs', 'legacy receivables (Rs 957 cr overhang, about Rs 300 cr expected recoverable) are read as a separate line next to EV/EBITDA, not netted into EV (decided 2026-12-13); net debt: use the company-reported post-QIP net cash of Rs 572 cr (concall) over the DB 31-Mar-26 figure (deck-number rule, 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 21270.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 2417.4 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 648.06 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 193.0 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 23687.8 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 122.71 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 76.8819 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 573.85 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 0.6198 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 8.184 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 0.6198 (DB freeze 2026-12-04) |
| pb |  | x | not_found |  |  |  | no pb_derived and no screener page |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 21,270 cr; rank (trading universe) 366; GICS Electrical Components & Equipment; last results 2026-11-03.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 0.0 | -19 cr |  | -25 cr | -0.09 |  | -3.18 | 9 cr | 9 cr |
| 2023 | 15 cr | -42 cr | -274.9 | -43 cr | -0.81 |  | -0.37 | -1,953 cr | -1,955 cr |
| 2024 | 343 cr | 23 cr | 6.7 | 17 cr | 0.33 |  | -0.33 | 16 cr | -1 cr |
| 2025 | 1,115 cr | 47 cr | 4.2 | 34 cr | 0.65 |  | -0.53 | 77 cr | 10 cr |
| 2026 | 1,910 cr | 193 cr | 10.1 | 158 cr | 3.03 |  | -4.20 | 36 cr | -45 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 277 cr; 1y / 3y TTM NI CAGR 376.412 / 146.954; quality comment: valid data
- Net debt Rs 2,417 cr at 31-Mar-26 (total debt 2,536 - cash 119, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 648 cr at 30-Sep-26; gross debt FY22 1,978, FY23 367, FY24 319, FY25 463, FY26 2,537. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B ; P/E 76.9; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close 355.65; change 1m / 3m / 6m / 1y 3.3% / 4.4% / 88.5% / 136.9%; distance from 52-week high -12.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 74.03% (-9.99 pp), MF 8.85% (8.76 pp), FII 4.14% (2.38 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality 1.1747, STG 100, LTG 100, value 4.8387, RS 1y 100, momentum 91.8398; bottom-quintile: quality [cutoff: 0.98185, got: 0.4432], value [cutoff: 0.49325, got: 0.2957], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.2414 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.8516 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 8.8472 | >= 2.5 |
| default probability (SDP) | 0.1047 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):    roe [cutoff: 5.52644, got: nan],  fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  quality_score [cutoff: 0.98185, got: 0.4432], value_score [cutoff: 0.49325, got: 0.2957], .
Liquidity: avg Rs 41.4235 cr/day; % days 98.3051; one-mil % 0.2414; max 0.8516.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/DIACABS/quarterly.csv` <- https://www.screener.in/company/DIACABS/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 2 of 8** Sep 2025: screener 24 vs workbook 27.73; Mar 2026: screener 57 vs workbook 60.61

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 250.0 | 236.0 | 13.0 | 5.0 | 0.0 | 4.0 | 4.0 | 0.08 |
| Dec 2024 | 307.0 | 413.0 | 16.0 | 5.0 | 0.0 | 6.0 | 6.0 | 0.12 |
| Mar 2025 | 334.0 | 148.0 | 14.0 | 4.1 | 0.0 | 8.0 | 8.0 | 0.15 |
| Jun 2025 | 302.0 | 35.0 | 31.0 | 10.0 | -3.0 | 16.0 | 16.0 | 0.31 |
| Sep 2025 | 438.0 | 75.0 | 46.0 | 10.0 | -4.0 | 25.0 | 24.0 | 0.46 |
| Dec 2025 | 474.0 | 54.0 | 69.0 | 15.0 | 1.0 | 51.0 | 50.0 | 0.94 |
| Mar 2026 | 696.0 | 108.0 | 78.0 | 11.0 | 3.0 | 58.0 | 57.0 | 1.08 |
| Jun 2026 | 690.0 | 129.0 | 77.0 | 11.0 | 8.0 | 59.0 | 58.0 | 1.11 |
| Sep 2026 | 1032.0 | 135.0 | 115.0 | 11.0 | 18.0 | 109.0 | 108.0 | 1.8 |

## 3. Return since the last rebalance

- infra: -7.8% (2026-09-16 -> 2026-12-03); vs benchmark -14.5 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -3.2% (2026-09-17 -> 2026-12-03); vs benchmark -9.3 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/DIACABS/Q2FY27/`)

Call: 2026-11-07; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89181.pdf

**Summary**

Management’s message was that the company has moved into a new scale phase, with Q2 FY27 becoming its first INR1,000 crore quarter and showing sharp year-over-year and sequential growth. Revenue momentum was supported by a major mix shift into data-centre cables, which contributed INR242 crore, while operating leverage improved as employee and other expenses fell to 5.7% of revenue and EBITDA margin expanded by 240 basis points. Management also emphasised that the balance sheet has been reset after the July QIP, with net worth turning positive at INR764 crore and net debt shifting to net cash of INR572 crore, and said the order book remains strong at about INR3,735 crore with book-to-bill above 1.0x. At the same time, it stressed that top-line growth is being inflated by metal pass-through and should be assessed on volumes, while margins are being protected through contract price variation clauses. Looking ahead, management kept its FY27 revenue guide of INR4,300 crore to INR4,500 crore intact, said the second half must be much stronger than the first, and expected order inflows to accelerate further through Q3 and Q4.

**Positives**

- **Record Revenue and Profit Scaling**: The company delivered a major step-up in financial performance, posting its first INR1,000 crore quarter with Q2 FY27 revenue of INR1,032 crores, up 135% year over year and 50% sequentially. EBITDA including other income rose to INR133 crores at a 12.9% margin, while PAT increased to INR108 crores from INR28 crores a year earlier. First-half revenue reached INR1,722 crores, already equal to 90% of last year’s full-year revenue, and H1 PAT of INR166 crores exceeded the entire FY26 profit base, showing that the business has moved into a much larger earnings scale.
- **Improving Operating Leverage and Margin Quality**: Profitability improved not only from higher revenue but also from better cost efficiency and mix. Employee and other expenses fell to 5.7% of revenue from 8.2% a year earlier, supporting EBITDA margin expansion despite commodity-driven revenue dilution. Management also emphasized that a meaningful share of top-line growth came from real volume expansion rather than only metal pass-through, and that contract structures protect absolute contribution per ton. This indicates that the business is gaining scale benefits while preserving underlying profitability.
- **Shift Toward Higher-Value Cable and Conductor Mix**: The company is increasingly focused on higher-barrier, more attractive product categories such as medium-voltage cables, extra-high-voltage cables, and AL59 conductors. These segments accounted for the bulk of growth, with cables contributing 40% of revenue and conductors 31%, while management highlighted their qualification-led nature and lower competitive intensity. The mix shift toward premium products is also expected to support stronger margins over time and reduce reliance on lower-value tonnage.
- **Data Centre Business Becoming a Major Growth Engine**: Data centre cables have emerged as a meaningful new revenue stream, generating INR242 crores or 23% of quarterly revenue, with INR240 crores delivered in a single month in September. The copper cable line that was absent earlier is now live and being scaled, and management said the company is already a preferred vendor with approvals from leading consultants. Orders are already in hand, with current-year data centre revenue expected to be about INR750 crores, while the company is actively covering opportunities across 66 cities and more than 230 developers, suggesting a sizeable runway for future growth.
- **Strong Order Book and Visibility**: Demand visibility remains strong, supported by a firm order book of INR3,735 crores at quoted value and around INR4,300 crores at current market prices. Half-year inflow of INR2,217 crores exceeded revenue, producing a 1.29x book-to-bill ratio, and management expects inflows to strengthen further in the second half as government tenders convert through EPC channels. The order book is well diversified across conductors, MV cables, EHV cables, solar, underground cabling, and data centres, giving the business a solid base for continued execution.
- **Capacity Expansion and Backward Integration as Future Margin Upside**: The company is investing heavily in capacity and backward integration to strengthen its competitive position and improve profitability. A sixth CCV line has been ordered, copper cable capacity is being expanded, and an integrated polymer complex is under development with Phase 1 adding 66,500 tons of captive capacity and Phase 2 targeted for super-clean EHV compounds. Management expects the polymer initiative alone to lift EBITDA by roughly 3.5%, with additional margin upside from captive sourcing and higher-value products, making this a major future earnings driver.
- **Balance Sheet Repair and Financial Flexibility**: The company has undergone a dramatic balance sheet turnaround, with net worth moving from negative INR604 crores to positive INR764 crores and net debt of INR527 crores turning into net cash of INR572 crores. This improvement was driven by the July QIP raising INR1,614 crores, promoter loan repayment, and profit generation. In addition, the September resolution plan was prepaid in full a year ahead of schedule, enabling the company to exit the NCLT process, with lender charge releases and fresh credit facilities now expected to follow.
- **Broadening Market Reach and Export Optionality**: The company is building a more diversified commercial platform by expanding beyond its historical strongholds and reducing customer concentration over time. Management has created a national marketing organization, city teams, key-account coverage, a separate conductor desk, and a dedicated export team, while appointing distributors in the UAE and Middle East. Export pre-qualification is already underway for the US and Europe, and management expects exports to contribute materially in FY27-28, creating an important new growth avenue.
- **Favorable Industry Demand Drivers**: Management sees strong structural support for demand across transmission, renewable evacuation, underground cabling, data centres, and railway-related infrastructure. The MV and EHV opportunity set is expanding quickly, with about INR32,000 crores of live enquiries expected to convert over the next 90 days and a sharp rise in EHV tendering activity from major utilities. This backdrop supports both near-term order conversion and a longer runway for growth as India continues to invest in electrification and grid upgrades.
- **Future Profitability Uplift from EHV and Advanced Product Capability**: The company is positioning itself deeper into EHV cables and advanced polymer capabilities, where pricing and margins are structurally better than lower-voltage products. Management described EHV margins as roughly 5% to 6% above MV and close to 10% above LV, and expects EHV to become a double-digit contributor to revenue in upcoming quarters. The planned super-clean polymer capability is seen as a key differentiator for approvals and long-life EHV performance, with meaningful upside in both margins and strategic positioning.

**Negatives**

- **Metal Price Lag Compressing Margins**: The company remains exposed to short-term margin volatility because contract pricing is linked to commodity escalation with roughly a 30-day pass-through lag. When metal prices fall, this delay can temporarily compress contribution and EBITDA margins, with management indicating the impact can move margins by about 1% depending on the direction of aluminum prices. While the underlying contract economics are unchanged, reported profitability can still weaken in periods of adverse raw material movement.
- **Policy and Geopolitical Dependence in Infrastructure Markets**: The business faces structural risk from its reliance on infrastructure end markets such as power and roads, where demand and execution are heavily influenced by government activity, regulation, and broader geopolitical conditions. Management explicitly flagged this exposure as a key risk, indicating that adverse policy shifts, public-sector spending delays, or external geopolitical disruption could negatively affect orders and operating visibility.
- **HTLS Remains a Niche and Strategically Limited Opportunity**: Management sees HTLS as a small, non-core market rather than a meaningful growth engine, estimating it at only 2% to 4% of the conductor market and expecting it to stay below 5% of topline even at best. The company has shifted away from ACSR production entirely and is focusing on AL59 eco-conductors instead, while keeping only a minimal team on HTLS. It also views underground MV and EHV cables as stronger substitutes because they can reduce power theft, which limits the long-term attractiveness of the HTLS opportunity despite tender activity in the market.
- **Legacy Receivables Recovery Risk**: The company has a substantial legacy receivables overhang of INR957 crores, and recovery remains uncertain and likely protracted. Although management is confident about recovering INR300 crores and has quantified about INR116 crores as acknowledged payable by customers, the remainder is still subject to reconciliation, arbitration, and negotiation over an expected timeline of roughly 24 months. This creates ongoing balance-sheet and cash collection risk until the outstanding amounts are fully resolved.
- **Competitive Pressure and Pricing Undercut in Cable Markets**: The company is operating in a market it describes as facing serious quality issues and significant undercutting, particularly in medium-voltage and extra-voltage cables. This suggests ongoing competitive pressure on pricing and margins, even as the company emphasizes product quality over heavier branding spend. The environment may constrain profitability and make it harder to defend realizations if aggressive competitors continue to win business through lower pricing.

**Plans / guidance**

- Management plans to leverage a large distributor already in place in the UAE and Middle East to make exports a material contributor in FY2027-28, while building a broader export franchise in medium- and extra-high-voltage cables.
- The company intends to maintain a premium conductor strategy centered on AL59, ECO conductor and HTLS through its TS Conductor partnership, while deliberately avoiding ACSR tonnage and continuing the shift toward medium-voltage and extra-high-voltage cables.
- Management expects exports to contribute materially in FY27-28 and is broadening the customer base through a national sales organization, dedicated key accounts, conductor and export teams, and reduced reliance on Adani Group sales, which are now below 30% of topline versus a stated long-term cap of 20%.
- The company plans to build a 1,000 kilometre-per-month single-core 3.3 kV cable plant, expected to come on stream in the next 18 months, to capture growing solar-related cable demand.
- Management is pursuing a back-to-back arrangement at the pre-bid stage to improve its chances of winning TBCB-related orders, and it expects very large order inflows from Tata Power Solar while also servicing Waaree, ACME, CleanMax and Enrich through dedicated teams.
- The company is expanding into newer markets in the south and east, including more than 5,000 kilometres of 33 kV tenders emerging in Bengal, as part of a broader plan to build a geographically diversified pan-India franchise.
- Management is prioritizing green hydrogen and offshore cables and expects to share positive developments in these markets shortly, while also advancing export pre-qualifications in Europe and the US following earlier efforts in the Middle East.
- The company plans an integrated polymer complex with INR170 crore of investment in a 1.5 lakh sq. ft. building on existing land, with total capacity of 84,500 tons; Phase 1 will cost INR78 crore, include six compounding lines, add 66,500 tons of annual capacity, and be fully captive, with the PVC and catalyst line commissioned first and the remainder of Phase 1 scheduled progressively between June and December 2027.
- Phase 2 of the polymer project is planned as a Swiss-engineered reciprocating line for super-clean peroxide XLPE insulation for 66 kV to 400 kV cables, with 18,000 tons of capacity and commissioning targeted for early 2028 after pilot trials.
- Management expects the EHV compounding plant to be a first-of-its-kind capability, likely the sixth of its kind globally, and believes it can generate an additional INR120 crore of EBITDA through captive use, with a projected 30% post-tax IRR.
- The project funding is planned to come from INR78 crore from the QIP GCP account, INR100 crore from internal accruals, and a small amount of debt if required, while the LV cable project is scheduled for commissioning before April 2027 and the single-core solar cable project is already on stream.
- Management reaffirmed FY27 revenue guidance of INR4,300 crore to INR4,500 crore, implying about INR2,580 crore of H2 revenue after INR1,722 crore delivered in H1, and said seasonal demand should help deliver the second-half ramp.
- The company has initiated succession planning through a director’s office to involve the next generation in decision-making over the next five to seven years.
- Management expects order inflows to rise materially in Q3 and Q4 as government tenders finalized in Q2 and early Q3 are converted through EPC contractors, with monthly order intake running at INR350 crores to INR400 crores and a goal of securing about 50% of next year’s target by the end of Q3 and the full next-year order book by the end of Q4.
- The company is actively expanding its data centre pipeline across 66 Indian cities and more than 230 developers, and management expects about INR750 crore of current-year topline from data centre customers, with opportunities spanning projects from 40 MW to gigawatt scale.
- Management plans to accelerate delivery of the sixth CCV line to under one year by taking over an existing order, versus the typical two-year lead time for such equipment.
- The company is pursuing backward integration into polymers, which represent 35% to 40% of MV and EHV cable cost, and management expects the initiative to add about 3.5% to EBITDA, while retaining roughly 10% additional profit on the polymer portion even after passing 3% to 5% of the benefit to customers.
- Management expects the 2028 to 2032 roadmap to be outlined by the end of Q4 and says the company should remain ahead of other domestic cable players in MV and EHV capacity and capabilities, while negotiations continue with global players on the number of lines, pricing and assured delivery.
- The company expects carry-forward tax losses of INR1,432 crores as of 31 March to shield earnings until it begins paying normal corporate taxes from Q1 2029.
- Management targets EHV cables to contribute double-digit percentages of topline in Q3 and Q4 as the product mix shifts toward higher-voltage applications.

**Delivered this quarter (executed actions)**

- Q2 FY27 marked Diamond Power Infrastructure’s first INR1,000 crore quarter, with revenue from operations of INR1,032 crores, up 135% year over year and 50% sequentially; EBITDA including other income was INR133 crores at a 12.9% margin, PAT was INR108 crores versus INR28 crores a year ago, and EPS was INR1.87.
- H1 FY27 revenue reached INR1,722 crores, EBITDA was INR218 crores, and PAT was INR166 crores, with management noting that six-month revenue equaled 90% of last year’s full-year revenue and H1 profit already exceeded FY26 full-year profit of INR158 crores.
- Growth was driven by a product mix led by medium-voltage cables, EHV products, and AL59 conductors, with cables contributing 40% of revenue, conductors 31%, and the balance from data centre cables; these were described as higher-entry-barrier segments with fewer competitors.
- A newly commissioned copper cable line added a data centre cable business that did not exist in Q1, contributing INR242 crores or 23% of quarterly revenue, and September delivered record production of INR575 crores plus GST, including INR240 crores of data centre cables in a single month.
- Operating leverage improved as employee and other expenses fell to 5.7% of revenue from 8.2% a year earlier, helping EBITDA margin expand by 240 basis points despite a lower contribution margin percentage.
- Underlying operating activity strengthened, with actual production, kilometres of cables, and tons of conductors made and dispatched up more than 60% to 70% year over year, and conductor dispatches reaching 6,850 kilometres in the quarter.
- The company’s balance sheet turned sharply stronger, with net worth improving from negative INR604 crores at 31 March to positive INR764 crores at 30 September, and net debt of INR527 crores becoming net cash of INR572 crores.
- The turnaround in balance sheet metrics was driven by the July QIP raising INR1,614 crores, full repayment of promoter loans, and profit generation; other income of INR18 crores came from treasury income on QIP funds invested in fixed deposits.
- The September resolution plan was prepaid in full with INR501 crores cash consideration, a year ahead of the September 2027 deadline, generating a prepayment discount of almost INR9.5 crores, and the company has exited the NCLT process entirely.
- The firm order book stood at INR3,735 crores at quoted value and about INR4,300 crores at current market prices, while H1 order inflow of INR2,217 crores exceeded revenue of INR1,722 crores, resulting in a book-to-bill ratio of 1.29x versus 1.63x in financial 2026.
- The order book is 46% conductors, including a INR974 crore AL59 order for an 800 kV HVDC line, and management said the company supplied over 40,000 kilometres of conductors to TBCB developers and Power Grid over the last year.
- Recent order wins included additional MV and LT cable orders from Adani Electricity Mumbai, a third consecutive year of 66 kV EHV cable supply for the GETCO Jamnagar project, INR1,370 crores of 11 kV cables for PGVCL coastal underground schemes, and AL59 conductors from TBCB supply.
- India’s transmission investment cycle remained a key demand driver, with conductors making up 46% of the order book, or INR1,718 crores, and management highlighted the large HVDC 800 kV project as the single biggest order this year.
- Renewable evacuation business continued to scale, with Khavda in Kutch used as a key reference point, 3.3 kV solar cables contributing INR39 crores in Q2, and solar-related firm order book reaching INR221 crores from developers including Tata Power Solar.
- Medium-voltage cables now represent INR1,328 crores, or 36% of the order book, supported by underground cabling demand including a INR152 crores LOI from Adani Electricity in Mumbai, nearly INR195 crores of related contractor orders in the last quarter, and a INR164.5 crores EHV order for Jamnagar.
- Data centre business became a meaningful new revenue stream, with a dedicated team in place, approvals from leading consultants, preferred-vendor status, and September output of INR240 crores in a single month.
- Industrial capex exposure broadened across projects and customers including Yamuna Expressway, Mundra Port, Delhi International Airport, NTPC Vindhyachal, the bio-CNG plant at Jhajjar for Reliance, and recent 132 kV supply work for Siemens India, Duttipuram Port, and Indian Oil Tanking.
- Customer diversification continued, with Adani’s sales below 30% of top line in the quarter and management noting a longer-term cap of 20%; the company also built out a national marketing organization, city teams, a key accounts group, a separate conductor desk, and a dedicated export team.
- Export readiness advanced as the company applied for UL approval for medium-voltage cables in the US, sent samples for type testing in Europe, and formed a dedicated cross-functional team across marketing, operations, production, and quality assurance.
- The company ordered a sixth CCV line, shortened the normal two-year lead time by acquiring an existing order, and finalized the design for polymer compound backward integration as a differentiator; several other capacity projects, including balancing equipment, copper cable doubling, and additional CCV lines, were already underway with equipment largely in place.
- ... more in `stocks/DIACABS/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident but measured tone, saying the quarter was strong despite monsoon disruption and seasonal weakness, with revenue, EBITDA and profit after tax all rising sharply and the company still meeting its internal revenue target of INR700 crores. They said unusually heavy rainfall in Gujarat reduced installation activity and trimmed top line by INR70-80 crores, yet operating leverage helped profit grow faster than revenue as newer, higher-value lines gained mix and fixed costs were better absorbed. Management highlighted its integrated Vadodara manufacturing platform as a core advantage and said growth is being pursued through largely brownfield additions, including low-capex upgrades in higher-value cable categories and a low-voltage conversion project aimed at data center and other demand. The order book of INR3,688 crores, about 2x last year’s revenue, supported reiterated FY27 revenue guidance of INR4,300 crores to INR4,500 crores. Near term, management expects Q2 to remain partly affected, with Q3 and Q4 stronger, gradual rather than back-ended growth, and improving utilization driving earnings as newly commissioned capacity ramps through FY27 and beyond.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.5** (previous 8.2 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Capital goods — electrical equipment (cables & conductors)

**MGS (management narrative): 9** (previous 8)
- Delivered first INR 1,000 crore quarter: Q2 FY27 revenue INR 1,032 cr, up 135% YoY and 50% QoQ; EBITDA INR 133 cr (12.9% margin) and PAT INR 108 cr
- H1 FY27 revenue INR 1,722 cr (~90% of FY26 full-year) and H1 PAT INR 166 cr already above FY26 full-year profit, indicating a step-change in earnings scale
- Data-centre cables emerged as a new growth engine with INR 242 cr in Q2 (INR 240 cr in September alone) and current-year DC revenue guided to ~INR 750 cr with orders in hand
- Strong visibility: firm order book INR 3,735 cr at quoted value (~INR 4,300 cr at current prices) with H1 inflows INR 2,217 cr (book-to-bill 1.29x) and management expecting inflows to accelerate in H2
- Balance sheet reset post July QIP: net worth positive at INR 764 cr; moved from net debt to net cash of INR 572 cr; exited NCLT by prepaying the resolution plan a year early, enabling fresh credit lines and execution capacity
- Credible execution and wins in higher-value segments: MV/EHV cables and AL59 conductors led growth; cited large orders including a ~INR 974 cr AL59 order for an 800 kV HVDC line and repeat EHV supply to GETCO
- Capacity and capability build-out underway: sixth CCV line ordered with accelerated delivery; polymer backward-integration designed and expected to add ~3.5% to EBITDA, supporting sustained margin and scale

**RSS (risks from the call): 6** (previous 6)
- Legacy receivables pool of INR 957 cr with uncertain recovery; management confident on ~INR 300 cr and INR 116 cr acknowledged by customers, but the remainder subject to reconciliation/arbitration over ~24 months
- Commodity pass-through timing risk: ~30-day lag on metal price adjustments can move margins by ~1% when prices fall, temporarily compressing contribution/EBITDA
- Competitive intensity and pricing undercut in MV/EHV cable markets flagged by management, posing ongoing pressure on realizations
- Policy/geopolitical dependence in core infrastructure end-markets acknowledged, which could delay orders/execution if adverse conditions emerge
- Mitigations cited but not fully de-risked: contract price variation clauses protect absolute contribution per ton; shift to higher-value mix and planned polymer integration to bolster margins; strengthened balance sheet (net cash) reduces financial stress

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for DIACABS

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for DIACABS

**NPS (news positives): 9** (previous 9)
- Early NCLT insolvency exit (2026-09-15): company redeemed INR 19.0 billion of bonds and prepaid INR 5.01 billion, regaining eligibility for credit ratings and market access; stock rose ~5% on the news
- Large, named order from Adani Energy Solutions (2026-11-25): INR 4.88 billion for 6,659.66 km of AL-59 conductors — concrete, company-specific revenue visibility
- Further order flow reinforcing momentum: INR 2.63 billion order (2026-09-17); INR 1.79 billion LoA for MV/LV underground cables (2026-09-15); INR 1.16 billion UG cable order for Gujarat (2026-09-21); INR 760.6 million 66 kV EHV order (~293 km) (2026-09-03/04)
- Capacity expansion commitments: INR 1.70 billion capex for an integrated polymer complex at Vadodara (2026-11-03) and INR 250 million CCV line enabling up to 132 kV cable production (2026-10-22)
- Profitability marker: Q2 consolidated net profit of INR 1,078.8 million reported (2026-11-03)

**NNS (news negatives): 10** (previous 10)
- No items met the NNS margin filter (margin ≤ −0.2); the only governance-related item — CFO change (2026-10-19) — carried a neutral margin (~0.0) and read as administrative
- No news reported enforcement actions (SEBI/CBI/ED/IT), fraud/accounting allegations, major defaults, or bankruptcy within the window
- Multiple articles were duplicates of positive themes (order wins, capex, insolvency exit), and none introduced company-specific negative developments
- Overall coverage is company-specific and favorable (order wins, capacity expansion, profitability, early insolvency exit), leaving no substantive negative to weigh

## 6. Broker reports (S3 `aiBrokerReport_output/DIACABS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/DIACABS/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-02 [Strategic MOU with Adani Energy Solutions; +0.85/-0.05]: Diamond Power Infrastructure Ltd entered into a Memorandum of Understanding (MOU) with Adani Energy Solutions for the supply of conductors. The aggregate value of the MOU is 23.14 billion rupees excluding GST and 27.31 billion rupees including GST. This agreement signifies a substantial business opportunity and potential revenue stream for Diamond Power Infrastructure.
- 2026-11-25 [Significant Order from Adani Energy Solutions; +0.9/-0.0]: Diamond Power Infrastructure Ltd has received new orders totaling 4.88 billion rupees from Adani Energy Solutions. These orders are for the supply of 6,659.66 kilometers of AL-59 conductors.
- 2026-11-03 [Capex Plan for Integrated Polymer Complex; +0.8/-0.0]: Diamond Power Infrastructure Ltd has approved a capital expenditure plan of INR 1.70 billion for the development of an integrated polymer complex in Vadodara.
- 2026-11-03 [Q2 Consolidated Net Profit; +0.9/-0.0]: Diamond Power Infrastructure Ltd reported a consolidated net profit of INR 1,078.8 million for the second quarter.
- 2026-10-22 [Expansion of Cable Manufacturing Capacity; +0.85/-0.05]: Diamond Power Infrastructure Ltd is set to invest 250 million rupees to establish a new Catenary Continuous Vulcanisation (CCV) line. This expansion will enable the company to manufacture cables up to 132 KV, indicating an upgrade and increase in its production capabilities and product range.
- 2026-10-19 [Change in Chief Financial Officer (CFO); +0.05/-0.05]: Diamond Power Infrastructure Ltd has announced a significant change in its financial leadership. Pawan Lohiya has ceased to hold the position of Chief Financial Officer and has been re-designated as the Deputy CFO. Concurrently, Kundip S. Thakker has been appointed as the new Chief Financial Officer for the company.
- 2026-09-21 [Order Win for Power Cables & Manufacturing; +0.95/-0.0]: Diamond Power Infrastructure Ltd has secured a significant order valued at 1.16 billion rupees (approximately $12.11 million) for the supply of 11-kilovolt underground power cables. These cables are designated for electricity distribution projects within Gujarat state, specifically for urban underground distribution in the Bhavnagar and Ahmedabad regions. The company confirmed that the manufacturi
- 2026-09-17 [Significant Order Win; +0.9/-0.05]: Diamond Power Infrastructure Ltd has successfully secured a new order valued at 2.63 billion rupees. This indicates new business acquisition and potential future revenue generation for the company.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **C&W volume growth** (`sales_volume`, shared; infra / cables_wires): volume growth (not just value; copper inflates value). row in B:   (Q2 FY27, not_disclosed)
- **Mix** (`mix_institutional_b2c_export`, shared; infra / cables_wires): institutional vs B2C; export share. row in B:   (Q2 FY27, not_disclosed)
- **EBITDA margin** (`ebitda_margin`, shared; infra / cables_wires): vs guided band. row in B: 12.9% % (Q2 FY27, ok)
- **Capacity and capex** (`capacity_capex`, shared; infra / cables_wires): capacity added on schedule; utilisation. row in B: 366 Rs cr (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / cables_wires): debtor and inventory days. row in B:   (Q2 FY27, not_disclosed)
- **DC orders / EHV and specialty cable demand** (`dc_ehv_cable_demand`, shared; ai_dc / cables): named DC orders; EHV share. row in B: 485 Rs cr (Q2 FY27, ok)
- **C&W volume growth** (`sales_volume`, shared; ai_dc / cables): as in Infra. row in B:   (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

