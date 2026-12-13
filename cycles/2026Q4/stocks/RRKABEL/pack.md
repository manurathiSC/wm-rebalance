# RRKABEL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**R R Kabel Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/RRKABEL/`.

- **infra** (SCTR_0005): universe; sub-sector **cables_wires** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/RRKABEL.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: RRKABEL
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (consolidated; cover letter dated 28-Oct-2026, pack header says 2026-11)", doc_date: 2026-10-28}
  - {path: "cycles/2026Q4/stocks/RRKABEL/concall/Q2FY27/OverallSummary_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/RRKABEL/concall/Q2FY27/Pos_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/RRKABEL/concall/Q2FY27/Neg_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/RRKABEL/concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.json", kind: concall_summary, period: "Q2 FY27 / FY27-FY28 outlook", doc_date: 2026-11-04}
business_type: commodity_converter
template_fit: partly_fits
template_fit_reason: "Wires and cables (about 92% of Q2 FY27 revenue) fit commodity_converter: copper and aluminium converted into cables and wires with a spread. FMEG (fans, lights, appliances; about 8%) is a consumer electrical business and is not in the label."
template_fit_source: "deck p.6 and p.7 (segment revenue); deck p.9 (total revenue Q2 32,840 mn)"
segments:
  - {name: "Wires and cables (W&C)", what_it_does: "Wires and cables; wires grew double digits and cables single digits in H1 volume; exports rising and now about a third of revenue (see KPIs)", share: "91.7% of Q2 FY27 revenue (d: 30,103 / 32,840); 91.3% of H1 FY27 (d: 58,903 / 64,522)", base: "consolidated revenue", source: "deck p.6; deck p.9"}
  - {name: "W&C segment profit margin (within wires and cables)", what_it_does: "Segment profit before tax and interest; 9.4% in Q2 FY27, 9.6% in H1 FY27", share: "not_in_document", base: "n/a", source: "deck p.6 (computed check: 2,824 / 30,103 = 9.4%)"}
  - {name: "Wires (within wires and cables)", what_it_does: "Volume growth in double digits in H1 (management)", share: "not_in_document", base: "n/a", source: "concall: Pos_RRKABEL_Q2FY27 (healthy demand bullet)"}
  - {name: "Cables (within wires and cables)", what_it_does: "Volume growth in single digits in H1; new cable capacity adding export and domestic opportunities", share: "not_in_document", base: "n/a", source: "concall: Pos_RRKABEL_Q2FY27 (healthy demand and export bullets)"}
  - {name: "FMEG (fans, lights, appliances)", what_it_does: "Fans are the core category; appliances and new products drove growth; Roorkee relocation adds FMEG capacity", share: "8.3% of Q2 FY27 revenue (d: 2,737 / 32,840); 8.7% of H1 FY27 (d: 5,619 / 64,522)", base: "consolidated revenue", source: "deck p.7; deck p.9; concall: Pos_RRKABEL_Q2FY27 (FMEG bullet); concall: Pos_RRKABEL_Q2FY27 (capacity bullet)"}
  - {name: "UM Cables optical fibre and related cables undertaking (agreed, not yet controlled)", what_it_does: "Agreed to acquire for about INR 77 cr, subject to post-closing adjustments and completion conditions; control not yet secured; no meaningful FY27 revenue expected", share: "0% in FY27 (not expected to contribute)", base: "n/a", source: "concall: Plan_RRKABEL_Q2FY27 (UM Cables bullets); concall: Neg_RRKABEL_Q2FY27 (UM Cables bullet)"}
  - {name: "Joint venture (not named in the pack)", what_it_does: "Equity-method joint venture; H1 FY27 share of profit INR 47 mn; investment INR 341 mn at Sep-26", share: "not_in_document", base: "n/a", source: "deck p.9; deck p.10"}
  - {name: "Rajasthan land, new expansion (not yet a business)", what_it_does: "INR 200 cr land acquisition approved by the board as first step of a new wire and cable capacity plan; detailed capex plan in one to two quarters", share: "0% (land, no revenue)", base: "n/a", source: "concall: Pos_RRKABEL_Q2FY27 (capacity bullet); concall: Plan_RRKABEL_Q2FY27 (land bullet)"}
company_leads_with:
  - {fact: "FMEG Q2 FY27 segment loss INR 124 mn (-4.5%) after a breakeven Q1 (swing from zero to loss, so ranked first); H1 loss narrower than a year ago (INR 124 mn vs INR 188 mn); full-year FY27 breakeven target kept", period: "Q2 FY27 / H1 FY27", base: "FMEG segment", source: "deck p.7; concall: Neg_RRKABEL_Q2FY27 (FMEG bullet); concall: Plan_RRKABEL_Q2FY27 (FMEG breakeven bullet)"}
  - {fact: "Finance cost Q2 INR 326 mn vs INR 162 mn (2.0x, +101% d); gross margin Q2 FY27 17.9%, down about 100 bp YoY (18.9%) on adverse mix and high raw-material base prices", period: "Q2 FY27", base: "consolidated", source: "deck p.9; concall: Neg_RRKABEL_Q2FY27 (gross margin and finance cost bullets)"}
  - {fact: "H1 FY27 PAT INR 3,858 mn, +87% YoY (+INR 180 cr (d)); operating EBITDA INR 5,714 mn (INR 571 cr), +79% YoY (+INR 252 cr (d)); margin 8.9%, +130 bp", period: "H1 FY27", base: "consolidated", source: "deck p.5; deck p.9; concall: Pos_RRKABEL_Q2FY27 (margin bullet)"}
  - {fact: "Record H1 FY27 revenue INR 6,452 cr, +53% YoY (+INR 2,230 cr (d)); driver W&C +INR 2,086 cr (+55%, d: 58,903 - 38,047 mn) and FMEG +INR 144 cr (+35%, d: 5,619 - 4,177 mn)", period: "H1 FY27", base: "consolidated", source: "deck p.5; deck p.9; deck p.6; deck p.7"}
  - {fact: "FY27 capex plan INR 550-600 cr on track; board approved INR 200 cr for Rajasthan land (about 36% of the FY27 capex plan, d: 200 / 550)", period: "FY27", base: "company capex (perimeter not stated)", source: "concall: Pos_RRKABEL_Q2FY27 (capacity bullet); concall: Plan_RRKABEL_Q2FY27 (capex bullets)"}
  - {fact: "FY27 volume guidance: wire and cable volume growth 14-15%; Plan summary says it was narrowed to about 15% from 16-18% (about -12% vs the 17% midpoint, (d) 15 / 17 - 1)", period: "FY27", base: "wire and cable volume", source: "concall: Pos_RRKABEL_Q2FY27 (guidance bullet); concall: Plan_RRKABEL_Q2FY27 (volume bullets)"}
  - {fact: "UM Cables: agreed to acquire for about INR 77 cr; no meaningful FY27 revenue because control is not secured and the revenue ramp has not begun (no change measurable, no base)", period: "FY27", base: "UM Cables", source: "concall: Plan_RRKABEL_Q2FY27 (UM Cables bullet); concall: Neg_RRKABEL_Q2FY27 (UM Cables bullet)"}
kpis:
  - {id: revenue_h1, name_in_document: "Revenue from operations", unit: "INR mn", disclosed: yes, where: "deck p.5; deck p.9", kind: own, latest: {value: 64522, period: "H1 FY27", base: "consolidated", source: "deck p.9"}}
  - {id: revenue_q2, name_in_document: "Revenue from operations", unit: "INR mn", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 32840, period: "Q2 FY27", base: "consolidated", source: "deck p.9"}}
  - {id: ebitda_margin, name_in_document: "Operating EBITDA margin", unit: "%", disclosed: yes, where: "deck p.5; deck p.9", kind: own, latest: {value: 8.9, period: "H1 FY27", base: "consolidated", source: "deck p.9"}}
  - {id: pat_h1, name_in_document: "PAT", unit: "INR mn", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 3858, period: "H1 FY27", base: "consolidated", source: "deck p.9"}}
  - {id: gross_margin, name_in_document: "GP%", unit: "%", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 17.9, period: "Q2 FY27", base: "consolidated", source: "deck p.9"}}
  - {id: wc_segment_margin, name_in_document: "Segment profit margin (W&C)", unit: "%", disclosed: yes, where: "deck p.6", kind: own, latest: {value: 9.6, period: "H1 FY27", base: "W&C segment", source: "deck p.6"}}
  - {id: fmeg_segment_margin, name_in_document: "Segment margin (FMEG)", unit: "%", disclosed: yes, where: "deck p.7", kind: own, latest: {value: -2.2, period: "H1 FY27", base: "FMEG segment", source: "deck p.7"}}
  - {id: export_share, name_in_document: "Export share of revenue (chart)", unit: "%", disclosed: yes, where: "deck p.8 chart; concall says 'around 35%' (OverallSummary; Pos)", kind: own, latest: {value: 32, period: "Q2 FY27", base: "consolidated", source: "deck p.8 chart; mapping checked by sum and cross-check: pairs 73/27, 71/29, 68/32 each sum to 100 and map to Q2FY26, Q1FY27, Q2FY27; (d) H1 FY27 export share (29% x 31,682 + 32% x 32,840) / 64,522 = 30.5%, matching the 30% shown for H1 FY27 on the same page; concall says 'around 35%' (rule 8: deck number used, gap of about 3 points)"}}
  - {id: working_capital_days, name_in_document: "Working capital days", unit: "days", disclosed: yes, where: "deck p.8; concall: Pos (46 days; 49 Mar; 50 Jun)", kind: own, latest: {value: 46, period: "Sep-26", base: "consolidated", source: "deck p.8; concall: Pos_RRKABEL_Q2FY27 (working capital bullet)"}}
guidance:
  - {item: "W&C volume growth FY27", status: given, value: "14-15% (Pos, Plan); Plan summary: narrowed to about 15% from 16-18%", perimeter: "wire and cable volumes (FMEG excluded)", source: "concall: Pos_RRKABEL_Q2FY27 (guidance bullet); concall: Plan_RRKABEL_Q2FY27 (volume bullets)"}
  - {item: "H2 FY27 volume growth", status: given, value: "mid-teens, against a tougher prior-year base", perimeter: "wire and cable volumes", source: "concall: Plan_RRKABEL_Q2FY27 (H2 bullet)"}
  - {item: "W&C EBIT margin", status: given, value: "about 9.5% FY27; about 10.5% by FY28", perimeter: "wire and cable business (deck calls it segment profit before tax and interest)", source: "concall: Pos_RRKABEL_Q2FY27 (guidance bullet); concall: Plan_RRKABEL_Q2FY27 (margin bullet)"}
  - {item: "FMEG profitability", status: given, value: "full-year EBIT breakeven targeted in FY27", perimeter: "FMEG segment", source: "deck p.7; concall: Plan_RRKABEL_Q2FY27 (FMEG bullets)"}
  - {item: "FY27 capex", status: given, value: "INR 550-600 cr, on track", perimeter: "perimeter not stated (concall calls it core capex)", source: "concall: OverallSummary_RRKABEL_Q2FY27; concall: Plan_RRKABEL_Q2FY27 (capex bullet)"}
  - {item: "Rajasthan land", status: given, value: "INR 200 cr board-approved; spend this year and in H1 FY28; detailed capex plan in one to two quarters", perimeter: "new wire and cable expansion", source: "concall: Plan_RRKABEL_Q2FY27 (land bullets); concall: Pos_RRKABEL_Q2FY27 (capacity bullet)"}
  - {item: "FY28 capex", status: given, value: "about INR 300 cr (variance possible)", perimeter: "perimeter not stated", source: "concall: Plan_RRKABEL_Q2FY27 (next year capex bullet)"}
  - {item: "Working capital", status: given, value: "45-50 days", perimeter: "consolidated", source: "concall: Pos_RRKABEL_Q2FY27 (working capital bullet)"}
  - {item: "Export share", status: given, value: "30-35% for the rest of FY27", perimeter: "consolidated revenue", source: "concall: Plan_RRKABEL_Q2FY27 (export share bullet)"}
  - {item: "FY28 volume outlook", status: none_stated_by_company, value: null, perimeter: "wire and cable volumes", source: "concall: Plan_RRKABEL_Q2FY27 (FY28 bullet): management declined a specific FY28 volume outlook"}
  - {item: "UM Cables FY27 revenue", status: given, value: "no significant revenue contribution in FY27; fuller plan next quarter", perimeter: "UM Cables undertaking", source: "concall: Plan_RRKABEL_Q2FY27 (UM Cables bullets); concall: Neg_RRKABEL_Q2FY27 (UM Cables bullet)"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [pe_on_5y_avg_eps, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a margin peak)", "ev_per_tonne (tonnage is not disclosed; ex-metal volume growth is read next to the multiple instead)"]
  reason: "Wires and cables are a spread on copper and aluminium, so EV/EBITDA is the main measure; P/E on 5-year average EPS shows how far current earnings sit above the cycle."
  follows: "infra/cables_wires note section 4 (commodity_converter default); adds a separate FMEG part because it is a consumer business above 5% of revenue (rule 3)"
  sotp_parts:
    - {part: "Wires and cables (about 91% of H1 FY27 revenue)", method: "ev_ebitda_ttm read as the W&C multiple, as FMEG adds almost no EBITDA", input: "W&C segment revenue and result (deck p.6)"}
    - {part: "FMEG (fans, lights, appliances; loss-making)", method: "ev_sales_fmeg while the segment is at or below breakeven; ev_ebitda once it earns", input: "FMEG revenue and segment result (deck p.7, p.9; valuation_inputs)"}
  needs_input: ["ev_sales_fmeg: not computed by code; FMEG revenue is in valuation_inputs, no peer set chosen", "ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net debt; the 30-Sep-26 balance sheet (deck p.10) shows higher borrowings and lower cash, refresh when a 4-quarter TTM exists", "ex-metal volume growth: company gives only a % guidance for volume (concall), no tonnage in the profile", "market price and share count: not in pack (code takes market cap from the workbook)"]
valuation_inputs:
  - {fact: "Borrowings INR 4,734 mn (d: non-current 2,431 + current 2,303); cash and equivalents INR 189 mn; bank balances INR 72 mn; current investments INR 200 mn; non-current investments INR 3,422 mn", balance_sheet_date: "30-Sep-26", base: "consolidated", source: "deck p.10 (d)"}
  - {fact: "Total equity INR 30,381 mn (Mar-26: INR 25,744 mn)", balance_sheet_date: "30-Sep-26", base: "consolidated", source: "deck p.10"}
  - {fact: "Share count not stated in pack; implied about 113.1 mn (d: Q2 PAT 1,806 mn / Q2 EPS 15.97); equity share capital INR 566 mn; face value not stated", period: "Q2 FY27", base: "consolidated", source: "deck p.9; deck p.10"}
  - {fact: "H1 FY27 operating EBITDA INR 5,714 mn; PAT INR 3,858 mn; Q2 EPS INR 15.97; H1 EPS INR 34.11", period: "H1 FY27", base: "consolidated", source: "deck p.9"}
  - {fact: "FMEG segment (8.7% of H1 FY27 revenue): H1 FY27 revenue INR 5,619 mn, segment result INR -124 mn (-2.2%); Q2 FY27 revenue INR 2,737 mn, segment result INR -124 mn (-4.5%); Q1 FY27 breakeven", period: "H1 FY27 / Q2 FY27", base: "FMEG segment, consolidated", source: "deck p.7; deck p.9"}
  - {fact: "UM Cables consideration about INR 77 cr, subject to post-closing adjustments", base: "UM Cables undertaking", source: "concall: Plan_RRKABEL_Q2FY27 (UM Cables bullet)"}
  - {fact: "Capex: FY27 INR 550-600 cr; Rajasthan land INR 200 cr; FY28 about INR 300 cr", base: "company capex (perimeter not stated)", source: "concall: Plan_RRKABEL_Q2FY27 (capex bullets)"}
  - {fact: "Market price and market cap are not in the pack", source: "gap (no price source in pack)"}
break_signals:
  - {signal: "Gross margin Q2 17.9% vs 18.9% a year earlier; concall ties it to adverse mix and high raw-material base prices", source: "deck p.9; concall: Neg_RRKABEL_Q2FY27 (gross margin bullet)"}
  - {signal: "Finance cost Q2 INR 326 mn vs INR 162 mn; LC-backed trade financing utilisation about INR 1,290 cr", source: "deck p.9; concall: Neg_RRKABEL_Q2FY27 (finance cost bullet)"}
  - {signal: "Working capital build: inventory INR 17,706 mn (Mar-26) to 22,237 mn (Sep-26), +26% (d); trade payables 13,490 to 17,954 mn, +33% (d); H1 working-capital outflow INR 3,630 mn", source: "deck p.10; deck p.11"}
  - {signal: "FY27 volume growth guidance cut from 16-18% to about 15% (Plan summary)", source: "concall: Plan_RRKABEL_Q2FY27 (volume bullet)"}
  - {signal: "FMEG Q2 loss INR 124 mn after breakeven Q1; cumulative losses about INR 17 cr per concall", source: "deck p.7; concall: Neg_RRKABEL_Q2FY27 (FMEG bullet)"}
  - {signal: "UM Cables revenue delayed beyond FY27 because control is not secured", source: "concall: Neg_RRKABEL_Q2FY27 (UM Cables bullet)"}
web_facts: []
flags: []
```

## B. KPI values for RRKABEL (`cycles/2026Q4/data/kpi/kpi_values.csv`, 39 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 3284 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 284 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 9 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 22 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 33 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 31 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 242 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 181 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 15.97 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 61.08 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 336.156 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 118.5 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 671.997 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 59.3226 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_h1 |  | H1 FY27 | 64,522 |  |  |  | INR mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | extract | ok | Revenue from operations, consolidated P&L |
| revenue_q2 |  | Q2 FY27 | 32,840 |  |  |  | INR mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | extract | ok | Revenue from operations, consolidated P&L |
| ebitda_margin | yes | H1 FY27 | 8.9% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | extract | ok | EBITDA % row of consolidated P&L (printed as Operating EBITDA on p.5) |
| pat_h1 |  | H1 FY27 | 3,858 |  |  |  | INR mn | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | extract | ok | Profit for the year, consolidated P&L |
| gross_margin |  | Q2 FY27 | 17.9% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | extract | ok | GP% row, Q2 FY27 column |
| wc_segment_margin |  | H1 FY27 | 9.6% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-10-28 | extract | ok | Wires and cables segment profit before tax and interest, % margin |
| fmeg_segment_margin |  | H1 FY27 | -2.2% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-28 | extract | ok | FMEG segment loss margin; slide text says loss margin narrowed to 2.2% from 4.5% YoY |
| export_share |  | Q2 FY27 | 32% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | extract | ok | Domestic vs export revenue mix chart, Q2 FY27 export 32%; concall summary says around 35% (not used) |
| working_capital_days | yes | Sep-26 | 46 |  |  |  | days | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | extract | ok | Working capital days chart, Sep-26 value; concall summary also says 46 days |
| sales_volume | yes | Q2 FY27 | high single digits |  |  |  | as printed | not stated | concall/Q2FY27/OverallSummary_RRKABEL_Q2FY27_6aecc67abf0d3c9 | 2026-11-04 | extract | ok | Concall summary: overall volumes grew in high single digits; wires double digits, cables single digit; period not specified in summary; deck |
| mix_institutional_b2c_export | yes | Q2 FY27 | 32% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | extract | ok | Export share of Q2 FY27 revenue (deck p.8); institutional vs B2C split not printed |
| capacity_capex | yes | FY27 | 550 to 600 |  |  |  | Rs cr | not stated | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | extract | ok | FY27 capex plan INR 550 crores to INR 600 crores per concall plan; deck has no capex or capacity figure |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_w_c_volume_growth_fy27 | full-year volume growth of around 14% to 15% | full-year | concall/Q2FY27/Pos_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.j | 2026-11-04 | ok | Plan file: narrowed to about 15% from 16% to 18% |
| guidance_h2_fy27_volume_growth | expects second-half volume growth to remain in the mid-teens | H2 FY27 | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | ok | Even against a tougher prior-year base |
| guidance_w_c_ebit_margin | wire and cable EBIT margin guidance of about 9.5% for the current year and around 10.5% by FY2028 | current year; by FY2028 | concall/Q2FY27/Pos_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.j | 2026-11-04 | ok | Unchanged per plan file; half-year margin about 9.6% per Pos file |
| guidance_fmeg_profitability | a target of achieving full-year operating breakeven in FY27 | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-10-28 | ok | Concall plan file: full-year EBIT breakeven, cumulative FMEG losses about Rs 17 crore |
| guidance_fy27_capex | planned FY27 capex program of about INR 550 crores to INR 600 crores remains on track | FY27 | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | ok | Also in overall summary and Pos file |
| guidance_rajasthan_land | The board has approved INR 200 crores for land acquisition in Rajasthan | this year and first half of ne | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | ok | Spending split between this year and first half of next year; detailed capex plan in one to two quarters |
| guidance_fy28_capex | Next year's capex budget was indicated at about INR 300 crores, with management noting there may be some variance around that level | next year | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | ok |  |
| guidance_working_capital | expects working capital to stay in the 45 to 50 day range | not stated | concall/Q2FY27/Pos_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.j | 2026-11-04 | ok | Net working capital 46 days at Sep-26 (49 Mar-26, 50 Jun-26) |
| guidance_export_share | Export share is expected to stay in the 30%–35% range for the remaining half of the year | remaining half of the year | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | ok | Value growth may fluctuate quarter to quarter |
| guidance_fy28_volume_outlook | not given |  |  | 2026-11-04 | not_disclosed | Management declined to give a specific FY28 volume outlook (concall plan file) |
| guidance_um_cables_fy27_revenue | does not expect to include a significant revenue contribution from UM Cables in the current year | current year | concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662. | 2026-11-04 | ok | Control of the business not yet secured; detailed guidance next quarter (plan file) |

**Profile may be stale** (fetch agent, 2026-11-04): Agreed to acquire UM Cables' optical fibre and related cables undertaking for approximately INR 77 crores, subject to post-closing adjustments and completion conditions (source concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d3c9c42450662.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['pe_on_5y_avg_eps', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a margin peak)', 'ev_per_tonne (tonnage is not disclosed; ex-metal volume growth is read next to the multiple instead)']
- reason: Wires and cables are a spread on copper and aluminium, so EV/EBITDA is the main measure; P/E on 5-year average EPS shows how far current earnings sit above the cycle.; follows: infra/cables_wires note section 4 (commodity_converter default); adds a separate FMEG part because it is a consumer business above 5% of revenue (rule 3); needs input: ['ev_sales_fmeg: not computed by code; FMEG revenue is in valuation_inputs, no peer set chosen', 'ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net debt; the 30-Sep-26 balance sheet (deck p.10) shows higher borrowings and lower cash, refresh when a 4-quarter TTM exists', 'ex-metal volume growth: company gives only a % guidance for volume (concall), no tonnage in the profile', 'market price and share count: not in pack (code takes market cap from the workbook)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 20303.6 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 200.6 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 118.5 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 673.0 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 20504.1 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 30.47 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 30.2138 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 66.65 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 26.9331 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.268 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 26.9331 (DB freeze 2026-12-04) |
| pb | 7.8867 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 20,304 cr; rank (trading universe) 384; GICS Electrical Components & Equipment; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,386 cr | 259 cr | 5.9 | 214 cr | 18.83 | 18.6 | 0.43 | 98 cr | 30 cr |
| 2023 | 5,599 cr | 265 cr | 4.7 | 190 cr | 16.82 | 14.2 | 0.41 | 454 cr | 345 cr |
| 2024 | 6,595 cr | 397 cr | 6.0 | 298 cr | 26.66 | 18.4 | 0.20 | 339 cr | 149 cr |
| 2025 | 7,618 cr | 415 cr | 5.5 | 312 cr | 27.60 | 15.7 | 0.13 | 494 cr | 127 cr |
| 2026 | 9,722 cr | 673 cr | 6.9 | 492 cr | 44.75 | 20.8 | 0.13 | 295 cr | 4 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 672 cr; 1y / 3y TTM NI CAGR 66.449 / 33.072; quality comment: valid data
- Net debt Rs 201 cr at 31-Mar-26 (total debt 336 - cash 136, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 118 cr at 30-Sep-26; gross debt FY21 507, FY22 533, FY23 580, FY24 359, FY25 289, FY26 336. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 7.89; P/E 30.2; fwd P/E 1y / 2y 27.7 / 22.5
- Estimates: FY1 revenue growth 34.381; FY1 / FY2 EPS growth 6.207 / 30.756
- Price: close 1,795.10; change 1m / 3m / 6m / 1y -12.7% / -37.5% / -16.7% / 27.9%; distance from 52-week high -39.8%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 59.32% (-2.06 pp), MF 9.70% (-1.60 pp), FII 12.51% (1.84 pp), pledged n/a%
- Street: 14 recommendations, buy ratio 0.785714285714286 (3m ago 0.769230769230769)
- Quant percentiles: quality 63.7298, STG 100, LTG 61.8128, value 55.4252, RS 1y 76.25, momentum 24.7774; bottom-quintile: momentum [cutoff: 0.70165, got: 0.6988], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 93.2203 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0781 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.3439 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 9.6978 | >= 2.5 |
| default probability (SDP) | 0.0402 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.1268], change_3m [cutoff: -0.17797, got: -0.3745], 52wk_dist [cutoff: -0.3603, got: -0.3984], momentum_score [cutoff: 0.70165, got: 0.6988], .
Liquidity: avg Rs 127.9695 cr/day; % days 93.2203; one-mil % 0.0781; max 0.3439.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/RRKABEL/quarterly.csv` <- https://www.screener.in/company/RRKABEL/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1810.0 | 12.0 | 86.0 | 4.7 | 7.0 | 60.0 | 50.0 | 4.38 |
| Dec 2024 | 1782.0 | 9.0 | 111.0 | 6.0 | 14.0 | 90.0 | 69.0 | 6.06 |
| Mar 2025 | 2218.0 | 26.0 | 194.0 | 9.0 | 13.0 | 173.0 | 129.0 | 11.42 |
| Jun 2025 | 2059.0 | 14.0 | 142.0 | 7.0 | 13.0 | 120.0 | 90.0 | 7.93 |
| Sep 2025 | 2164.0 | 20.0 | 176.0 | 8.0 | 17.0 | 155.0 | 116.0 | 10.28 |
| Dec 2025 | 2536.0 | 42.0 | 204.0 | 8.0 | -3.0 | 159.0 | 118.0 | 10.46 |
| Mar 2026 | 2964.0 | 34.0 | 262.0 | 9.0 | 15.0 | 225.0 | 168.0 | 14.84 |
| Jun 2026 | 3168.0 | 54.0 | 283.0 | 9.0 | 49.0 | 276.0 | 205.0 | 18.14 |
| Sep 2026 | 3284.0 | 52.0 | 284.0 | 9.0 | 22.0 | 242.0 | 181.0 | 15.97 |

## 3. Return since the last rebalance

- infra: -28.7% (2026-09-16 -> 2026-12-03); vs benchmark -35.4 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/RRKABEL/Q2FY27/`)

Call: 2026-11-04; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88296.pdf

**Summary**

Management opened the call on a strong note, saying the business delivered its highest ever half-year revenue, operating EBITDA and profit after tax, with H1 FY27 momentum carrying into the second half. Performance was led by wires and cables, where overall volumes grew in the high single digits and wires expanded in double digits, helping lift the EBITDA margin by 130 basis points year on year as gross profit improved and costs were kept under control. Exports also strengthened, rising ahead of domestic growth in Q2 and lifting their share of revenue to around 35%, supported by Europe and the Middle East and by added cable capacity. At the same time, management acknowledged some tension in the model: higher raw material prices and mix effects दबressed gross margin, while finance costs rose with greater working-capital use. FMEG scaled quickly, with Q2 revenue up 42%, though it remained loss-making despite a better H1 margin. Management said working capital improved to 46 days, core capex of about INR 550 crores to INR 600 crores remains on track, and it still expects 14% to 15% wire and cable volume growth and about 9.5% EBIT margin for FY27.

**Positives**

- **Strong Core Business Growth and Margin Expansion**: The company delivered exceptional growth in its core wires and cables business, which remained the primary driver of performance across the quarter and first half. Revenue in the segment rose about 53% in Q2 and 55% in H1, while segment profit grew even faster, with H1 profit up around 78% and margins expanding meaningfully on the back of higher gross profit, operating leverage, disciplined pricing, and commodity management. Consolidated results mirrored this strength, with H1 revenue up 53%, operating EBITDA up 79%, and PAT up 87%, alongside improved EBITDA and PAT margins, showing that growth is translating into stronger profitability.
- **Healthy Demand Momentum and Positive Industry Outlook**: Management remains constructive on the industry backdrop, citing India’s infrastructure push, electrification, housing, and industrial investment as durable structural drivers for demand. The company reported high single-digit volume growth overall, with wires growing in double digits and cables in single digits, while exports outpaced domestic growth and continued to reinforce the company’s competitive position abroad. Management also indicated there is no fundamental slowdown in demand, expects to outperform the industry, and remains confident in delivering stronger second-half volumes despite a higher comparable base.
- **Export Expansion and International Mix Improvement**: Exports are becoming a more important growth lever, with the export share moving toward roughly 35% of revenue from a historical 25% to 30% range. Growth is increasingly being driven by the cable business, supported by new capacity additions that are opening further opportunities in both export and domestic markets. Export growth has been broad-based across geographies, with Europe and the Middle East highlighted as the largest contributors, indicating both diversification and a strengthened international presence.
- **FMEG Scaling with Improving Profitability Trajectory**: The FMEG business continued to scale well, with revenue growth of 42% in Q2 and 35% in H1, supported by broad-based category momentum and especially strong contributions from appliances and new products. While the segment still posted losses, the loss margin improved significantly, reflecting better cost absorption and operating discipline, and management reiterated its goal of full-year breakeven in FY27. The business is clearly moving in the right direction as scale builds and profitability improves.
- **Capacity Expansion and Capital Allocation to Support Future Growth**: The company is actively investing to support future growth, with its FY27 capex plan of about INR 550 crores to INR 600 crores remaining on track and execution progressing on schedule. In addition, the board approved INR 200 crores for land acquisition in Rajasthan as the first step in a new expansion plan, and management expects the acquired UM Cables plant to improve utilization and quickly lift revenue. The Roorkee relocation is also being handled without disrupting ongoing production while adding FMEG capacity, underscoring a disciplined approach to scaling the business.
- **Improving Working Capital and Financial Quality**: Operational efficiency improved further as net working capital declined to 46 days from 49 days in March and 50 days in June, while receivables also remained under control. Management expects working capital to stay in the 45 to 50 day range, suggesting tighter cash management even as volumes grow. This improvement, combined with stronger margins and rising profitability, points to better financial quality and stronger cash generation ahead.
- **Confident Growth Guidance and Execution Visibility**: Management reaffirmed confidence in the company’s growth plan, including full-year volume growth of around 14% to 15% and wire and cable EBIT margin guidance of about 9.5% for the current year and around 10.5% by FY2028. Half-year margins are already running at about 9.6%, indicating the company is broadly on track against its improvement plan. The tone throughout remained constructive, with management emphasizing sustained execution, stronger second-half growth, and continued outperformance versus the industry.

**Negatives**

- **FMEG Profitability Remains Under Pressure from Seasonality and Cumulative Losses**: The FMEG business showed a clear deterioration in quarterly profitability, with Q2 turning weaker after a breakeven Q1 and the segment remaining loss-making on a cumulative basis of about INR 17 crore. Management attributed the setback mainly to seasonal softness in the fan category, which is the core of the business, while lights and appliances carried a larger share of revenue during the quarter. Although the company still expects a stronger second half and is targeting full-year EBIT breakeven, the current trend highlights that profitability remains fragile and highly dependent on seasonal normalization.
- **Gross Margin Compression from Adverse Mix and Elevated Input Costs**: Gross margin contracted by about 100 basis points, reflecting an unfavorable product mix and the impact of elevated raw-material base prices. Management indicated that the pricing environment for inputs is weighing on realizations and margins, and the issue is also linked to the composition of sales, suggesting profitability could remain under pressure if the mix does not improve. The commentary implies that margin recovery will depend on both commodity price stability and a more favorable sales mix, making this a meaningful near-term earnings headwind.
- **Higher Finance Costs Driven by Working-Capital Intensity and Raw Material Prices**: Finance costs increased as the company relied more on LC-backed trade financing to support metal purchases, with utilization rising to around INR 1,290 crores. Management described this as normal working-capital behavior in a high raw-material-price environment, but the practical effect is a higher interest burden and reduced earnings. The combination of elevated input prices and greater use of trade financing suggests continued pressure on profitability if commodity prices remain high and working-capital needs stay elevated.
- **Near-Term Revenue Contribution from UM Cables Remains Uncertain**: The company does not expect meaningful revenue from UM Cables in the current year because control of the business has not yet been secured and the revenue ramp has not begun. Management also said it is too early to model a material contribution, which leaves an important acquisition-related growth lever effectively delayed. This creates execution and timing risk for future revenue and earnings expectations, particularly if the transaction or operational integration takes longer than planned.

**Plans / guidance**

- Management plans to focus on deepening market penetration, strengthening execution capabilities, and capturing opportunities in infrastructure, construction, and industrial segments to sustain volume-led growth.
- The board has approved INR 200 crores for land acquisition in Rajasthan to support the company’s future expansion, and the spending is expected to be split between this year and the first half of next year.
- The company agreed to acquire UM Cables’ optical fibre and related cables undertaking for approximately INR 77 crores, subject to post-closing adjustments and completion conditions, and expects to develop a fuller business plan next quarter.
- Management expects the acquired UM Cables business to benefit from higher plant capacity utilization, which should lift revenue in the near term, while the longer-term three- to four-year roadmap is still being developed.
- In the wires and cables business, management intends to maintain growth momentum, deepen its international footprint, and benefit from domestic market opportunities.
- Across both segments, the company expects margin expansion, operating efficiencies, and stronger cash generation to support sustainable growth.
- Management aims to achieve full-year breakeven at the FMEG segment profit level in FY27 by building scale, improving cost absorption, and maintaining operating discipline.
- Priorities for the coming quarters are to strengthen wire and cable volumes, maintain operating cost efficiency, manage working capital closely, and continue moving toward FMEG profitability.
- Management expects annual growth of around 14% to 15% and reaffirmed full-year wire and cable volume growth expectations of 14% to 15%.
- The wire and cable segment margin outlook was kept unchanged, with a target of 9.5% EBIT margin for the current year and approximately 10.5% by FY2028.
- The company expects second-half volume growth to remain in the mid-teens, even against a tougher prior-year base, and said it remains confident in delivering the overall growth plan.
- The planned FY27 capex program of about INR 550 crores to INR 600 crores remains on track, and management said execution is proceeding on schedule.
- The separate INR 200 crores land acquisition is part of a new capex initiative, with most of the outflow expected this year and the balance in the first half of next year.
- The company regularly secures three to four international approvals each year and is currently working on additional approvals to enter new markets and product categories.
- Management declined to provide a specific FY28 volume outlook because of volatile market conditions, but said it will continue focusing on the company’s growth plan in terms of volumes.
- The INR 200 crore land acquisition will support the company’s wire and cable growth plan, with a detailed capex plan to be shared in one to two quarters and capacity expansion targeted in that product range.
- Management remains confident it can deliver growth plans despite industry-wide volume softness and increasing capacity additions, supported by ongoing capex and expected demand support from domestic and export markets.
- The company expects to keep outperforming the industry despite the revised volume guidance, indicating continued confidence in its relative performance.
- The company trimmed its volume view only marginally, with management stating there was no major change in the scenario and no specific factor driving lower industry growth.
- Management expects higher revenue and better profitability in H2, supported by improvement in the fan category, and still expects to achieve annual EBIT breakeven despite cumulative losses of around INR 17 crore.

**Delivered this quarter (executed actions)**

- R R Kabel filed the transcript of its Q2 and H1 FY27 earnings conference call with BSE and NSE under SEBI listing regulations and made it available on its website.
- The company delivered its highest ever half-yearly revenue, operating EBITDA, and profit after tax, and the board declared an interim dividend of INR 6.50 per equity share.
- The board also sanctioned INR 200 crores for land acquisition in Rajasthan, and the company entered into a business transfer agreement with UM Cables Limited for the proposed acquisition of its optical fibre and related cables undertaking.
- Consolidated revenue from operations increased 52% year on year to INR 3,284 crores in Q2 from INR 2,164 crores a year earlier.
- For H1 FY27, consolidated revenue grew 53% to INR 6,452 crores, operating EBITDA advanced 79% to about INR 571 crores, EBITDA margin improved to 8.9% from 7.6%, PAT rose to about INR 386 crores from INR 206 crores, and PAT margin improved to 6% from 4.9%.
- In Q2, operating EBITDA rose 63% to about INR 286 crores and EBITDA margin expanded by roughly 60 basis points to 8.7%, while PBT increased 56% year on year to about INR 242 crores and PAT climbed 55% to about INR 181 crores with PAT margin broadly stable at 5.5%.
- The wires and cables business remained the main growth engine, with Q2 revenue up about 53% to approximately INR 3,010 crores and H1 revenue up 55% to approximately INR 5,890 crores.
- Wires and cables segment profit before interest and tax rose 57% to about INR 282 crores in Q2 with margin at 9.4%, and H1 segment profit grew 78% to around INR 568 crores with margin expanding to 9.6% from 8.4%.
- Wires and cables segment profit improved about 78% in H1 and margin expanded by roughly 124 basis points, reflecting commodity management, operating leverage, and better cost absorption.
- Wires and cables volumes grew by high single digits in Q2 and low teens in H1, with overall volume growth in the high single digits, wires growing in double digits, and cables posting single-digit growth.
- Exports outpaced domestic sales growth in Q2, and export contribution moved toward about 35% of revenue from the historical 25% to 30% range, led mainly by cable exports after new capacity additions.
- The FMEG business grew 42% in Q2 to about INR 274 crores and 35% in H1 to about INR 562 crores, with broad-based growth across categories and a particularly strong contribution from appliances and new products.
- The FMEG segment remained loss-making, with Q2 loss of about INR 12 crores similar to last year, loss margin narrowing to 4.5% from 6.1%, and H1 losses reducing to about INR 12 crores from INR 19 crores with margin improving to 2.2% from 4.5%.
- Net working capital cycle improved to 46 days as of September 2026 from 49 days in March and 50 days in June, and receivable days improved from 34 to 32 despite higher volumes.
- The company said the acquired UM Cables plant had very low capacity utilization and expects higher utilization to improve revenue in the near term.
- Trade payables and LC-backed purchases increased as the company used higher limits for metal procurement, with roughly INR 1,290 crores of LC-backed exposure cited.
- The Roorkee plant is being shifted without disrupting current production, and the move is intended to add FMEG capacity.
- The company continues to add export approvals to enter new markets and product categories, with three to four international approvals typically added each year and additional approvals currently in process.
- The company reaffirmed that its planned capex for the year remains on schedule at INR 550 crores to INR 600 crores, and separately confirmed that the INR 600 crore capex program excludes Rajasthan land payments and the UM Cables payout.
- The Rajasthan land acquisition is being treated as a separate new capex item, with about INR 100 crore expected to be budgeted separately in the second half, and the investment has already begun execution.
- ... more in `stocks/RRKABEL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a clearly upbeat tone, saying the quarter delivered record revenue, earnings and profit, while also noting that the business is still investing heavily for the next phase of growth. Revenue from operations rose 54% year over year to INR3,168 crores, operating EBITDA nearly doubled to INR285 crores, and PAT increased to INR205 crores, supported by a 57% rise in wires and cables revenue and broad-based growth across domestic and export markets. Management emphasized that the core wires and cables franchise remained the main growth engine, with margin improvement coming from better product mix, disciplined commodity management and operating efficiency, even as capacity expansion and market development continue to absorb capital. The FMEG business also turned operationally breakeven for the first time, helped by premiumization, new product launches and tighter cost control, though management noted that earlier raw material inflation had delayed that milestone. Near term, the company expects to keep pursuing double-digit margins over time, maintain the Wires & Cables FY28 margin guidance of 10.5%, and sustain FMEG breakeven on a full-year basis this year.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 7.3 at 2026-09-07); NA: none; caps: none; sector label: Electricals — wires & cables and FMEG

**MGS (management narrative): 7** (previous 8)
- Delivered highest-ever H1 results: revenue up 53% YoY to ₹6,452 cr, operating EBITDA up 79% to ~₹571 cr, PAT up ~87% to ~₹386 cr; H1 EBITDA margin improved to 8.9% (from 7.6%)
- Core wires & cables engine strong: Q2 segment revenue ~₹3,010 cr (+53% YoY); H1 EBIT margin at 9.6% vs 8.4% YoY, with volume growth high single digits in Q2 and low teens in H1
- Exports accelerating and mix improving: export share moved toward ~35% of revenue (vs historical 25%–30%), led by cable exports after new capacity additions; Europe and Middle East cited as key contributors
- Guidance intact with delivery visibility: FY27 wires & cables volume growth guided at ~14%–15% and EBIT margin ~9.5% (H1 already ~9.6%); longer-term margin aspiration ~10.5% by FY2028
- Capacity-backed growth: FY27 core capex of ₹550–₹600 cr on track; Board sanctioned ₹200 cr for Rajasthan land to support expansion; BTA signed to acquire UM Cables’ optical fibre & related cables undertaking
- Operational discipline supports scaling: working capital cycle improved to 46 days (from 49 in March, 50 in June) even as volumes grew; management expects to outperform industry and sees stronger H2 volumes

**RSS (risks from the call): 6** (previous 8)
- Gross margin contracted by ~100 bps due to adverse product mix and elevated raw material prices, indicating near-term earnings pressure if mix/commodity backdrop doesn’t improve
- FMEG remains loss-making: Q2 loss ~₹12 cr; cumulative H1 loss ~₹17 cr; management cites seasonality (fans) and aims for FY27 EBIT breakeven, highlighting fragility in profitability trajectory
- Higher finance costs with increased LC-backed purchases for metals (~₹1,290 cr exposure) and greater working-capital intensity, pressuring earnings amid high input-price environment
- Execution timing risk on UM Cables: no meaningful contribution expected in the current year as control not yet secured, delaying an acquisition-linked growth lever
- Mitigants cited but still developing: working capital improved to 46 days; leverage moderate at ~0.55x; wires & cables margin guidance reiterated at ~9.5% for FY27; management expects stronger H2

**BOS (brokers' opinion): 9** (previous 7)
- Specific, dated capacity ramp catalyst corroborated across brokers: Motilal Oswal notes Silvassa C&W commercial start mid-Sep'26 with ramp to 18,000 mtpa by Dec'26; PL Capital/Choice frame FY27–28 capex and land acquisition backing expansion
- Differentiated thesis on mix shift and new adjacencies: all brokers emphasize pivot to higher-value cables and entry into OFC via U M Cables to broaden TAM beyond legacy wires
- Clear margin milestones tied to execution: management’s W&C EBIT margin target of ~10.5% by FY28 is cited by PL Capital and Motilal Oswal as the anchor for re-rating
- Export-led growth with certification triggers: Choice and Motilal Oswal highlight export diversification contingent on international certifications as a concrete driver
- Multiple named catalysts with trigger conditions: UM Cables acquisition closure/integration (Choice, Motilal), commissioning of HV/EHV including 220kV (Motilal), FY27–FY28 capex programs with quantified spends (PL Capital: INR6.0bn FY27; INR3.0bn FY28; INR2.0bn land)
- Strong cross-broker conviction and upside: all three rate Buy with TPs INR2,735–2,960 implying ~30–35% potential from CMPs cited (PL: INR2,735 vs CMP 2,123; Choice: INR2,870 vs CMP 2,127; Motilal: INR2,960 vs CMP 2,269)

**BRS (brokers' risks): 8** (previous 7)
- Worst broker-flagged risk is execution/integration: repeated emphasis on timely capacity rollouts and ramp (Silvassa to 18k mtpa by Dec'26) and successful integration/scale-up of U M Cables’ OFC business (Motilal, Choice)
- Working capital/financing strain identified: PL Capital notes higher LC utilisation, increased trade payables and potential interest-cost pressure if collections weaken
- Demand/volume guidance cut underscores sensitivity: FY27 volume guidance reduced to 14–15% (from 16–18%) due to market volatility (PL Capital, Choice)
- Competitive/pricing pressure in domestic wires & cables flagged as a margin headwind (Choice, Motilal)
- Dependence on export certifications/market access creates realization/margin delivery risk (Motilal; echoed by Choice)
- No governance/regulatory enforcement or fraud flags; broker sentiment remains aligned on Buy, indicating risks are operational/manageable rather than severe

**NPS (news positives): 8** (previous 8)
- Board-approved acquisition of U M Cables (INR 770 million cash; slump sale) marks entry into the optical fibre cable segment, expanding RR Kabel’s product portfolio and capabilities (2026-09-25/30).
- New Silvassa manufacturing unit commenced commercial production with planned capacity of 18,000 MTPA, indicating tangible capacity expansion (2026-09-15).
- Q2 FY24 reported revenue of INR 32.84 billion and profit of INR 1.81 billion with EBITDA margin expansion to 8.6%, alongside interim dividend of INR 6.5/share (2026-10-28).
- Additional strategic investment approved for land acquisition in Rajasthan (up to INR 2 billion) for future capacity/expansion (2026-10-28).
- Multiple GeM contract awards for XLPE and copper cables indicate ongoing order inflow and execution momentum (2026-11-11 to 2026-11-27; specific GeM contract numbers cited in articles).

**NNS (news negatives): 6** (previous 6)
- JM Financial downgraded the stock from ‘add’ to ‘reduce’, citing expectations of muted volume growth and pressure from elevated copper prices (2026-09-02).
- Article reports immediate market impact with the stock falling 6.6% on the downgrade day, indicating investor sensitivity to the negative view (2026-09-02).
- Valuation concern highlighted: cable and wire stocks, including RR Kabel, trading at a 5%–25% premium to 5-year average P/E, suggesting limited near-term upside (2026-09-02).
- No enforcement actions, fraud allegations, or defaults reported in the window — the negative flow is analyst-driven rather than operational or regulatory.

## 6. Broker reports (S3 `aiBrokerReport_output/RRKABEL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-29** (Q2FY27): Buy; TP 2735 (previous 2725); CMP 2123  [`Main_RRKABEL_Q2FY27_505e088e7fc1b622134a7315.json`]

Thesis: RRKABEL's upgrade to BUY is based on a strong Q2FY27 operational performance driven by robust execution in the W&C (wires & cables) business and higher realizations, with wires growing faster than cables and exports contributing strongly. Management reiterated W&C EBIT margin guidance (9.5% for FY27 and 10.5% by FY28) and set an overall volume growth target for FY27, while the company plans sizable capex and land investment to support capacity expansion. The analyst call-out of FMEG revenue growth and new product launches supports a turnaround case in the consumer/industrial appliances segment, though breakeven in that segment remains a key step. The revised TP of INR2,735 (from INR2,725) and the rating upgrade reflect a valuation anchored to future earnings (30x Sep'28 earnings) and an expectation that scale, export traction and margin recovery will materialize as capex and capacity plans execute.

Catalysts: Execution of planned capex (INR6.0bn planned for FY27 and additional capex/INR3.0bn planned for FY28) enabling higher capacity; Completion of land acquisition in Rajasthan (INR2.0bn approved) to support future expansion; Acceleration in exports following capacity additions and securing international product approvals; Improvement in W&C EBIT margin towards management target (10.5% by FY28); FMEG recovery driven by new product launches and Roorkee plant relocation improving manufacturing capacity; Realisation gains in wires & cables supporting revenue and EBITDA growth; Dividend declaration (INR6.5 per share) that may support investor sentiment

Risks: Execution risk on capex and Roorkee plant relocation could disrupt production and delay capacity-led revenue growth; Rising commodity prices have increased trade payables and LC utilisation, creating working-capital pressure; FMEG remains loss-making historically and achieving management's breakeven target is a material operational risk; Volume guidance was revised downward from earlier guidance, indicating demand-normalisation risk; Land acquisition and incremental investments (INR2.0bn) may not convert to immediate revenue if project timelines slip; Higher interest / financing from increased LC utilisation could pressure margins if collection dynamics worsen; Margin targets (W&C EBIT margin guidance) are contingent on scale and cost absorption and may not be achieved if mix or realisations change

**Choice Institutional Equities, 2026-10-29** (Q2FY27): Buy; TP 2870 (previous 2930); CMP 2127  [`Main_RRKABEL_Q2FY27_7dd484c033dc5904815330fd.json`]

Thesis: Choice values RRKABEL using a DCF-based approach and sets a target price of INR 2,870, implying a premium multiple versus recent trading. The Q2FY27 performance showed strong topline momentum driven by higher realisation and a favourable product mix, with revenue and operating profitability improving materially in the quarter. Management reiterated aggressive margin targets and is executing capacity expansion and acquisitions to cement a higher-margin mix, supporting the medium-term earnings trajectory. The recommendation is contingent on continued product-mix improvement and execution of capex and integration plans that underpin the valuation.

Catalysts: Execution of FY27 capex and FY28 capex plan to expand capacity and support margin improvement; Successful acquisition and integration of UM Cables (subject to approvals); Sustained favourable product mix and higher realisation in cables versus wires; Stronger export traction particularly in Europe and the Middle East; Management achieving targeted wires & cables segment margins through operating leverage

Risks: Market volatility that led management to reduce FY27 volume guidance; Competitive intensity in the wires and cables segment may fluctuate and pressure margins; Seasonality in the FMEG (fans) business affected profitability in the quarter; UM Cables acquisition is subject to regulatory approvals and payment is yet to be made; Execution risk on capacity expansion and land acquisition plans; Dependence on export markets which could be affected by external demand shifts

**Motilal Oswal Financial Services, 2026-10-22** (Q2FY27): Buy; TP 2960 (previous None); CMP 2269  [`Main_RRKABEL_Q2FY27_7e6b21c567fb75195512d586.json`]

Thesis: RRKABEL is pivoting to a cable-led mix and entering optical fiber through the acquisition of U M Cables, supported by phased capacity additions including the Silvassa C&W plant (commercial production at the new 12,000mtpa unit commenced in mid-Sep'26 and capacity is expected to reach 18,000mtpa by Dec'26). The shift toward higher-value cables and institutional/B2B demand, plus export diversification and certifications, should improve capacity utilisation and operating leverage and support margin expansion. Management's INR12b cable capex program and the firm's valuation at 35x FY28E EPS underpin the TP of INR2,960, while improving cash flows are expected to transition the company to a net-cash position by the outer-year forecast. The call is therefore conditional on timely capacity rollouts and successful integration/scale-up of the OFC business rather than on already-delivered structural improvements.

Catalysts: Commercial production at the Silvassa 12,000mtpa C&W facility and ramp to 18,000mtpa; Successful integration and scale-up of U M Cables' optical fiber business; Commissioning of high-voltage (HV/EHV) cable capacities and entry into 220kV segment; Export diversification aided by international certifications and increasing export mix; Realisation of INR12b cable capex program and higher cable volume growth

Risks: Intensifying competition in domestic wires and cables; Potential pricing pressure in the domestic wires segment; Valuation moderation following recent stock rally; Execution risk on phased capacity additions (timing and ramp-up); Risk of delayed or underperforming integration of the U M Cables OFC business; Dependence on export certifications and market access to justify margin assumptions; Working-capital and capex build-up that could stress cash flow if utilisation lags

Q1FY27 reports (for TP changes): Choice Institutional Equities: Buy TP 2930; PL Capital (Prabhudas Lilladher): Hold TP 2596

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-27 [GeM Contract Award for Cable Supply; +0.6/-0.0]: R R Kabel Ltd has been awarded a contract (GeM Contract No. GEMC-511687761399056, dated 21/11/2026) for the supply of 403005260013 units of 1 Core, PVC Insulated Copper Cable with a conductor area of 10 sq. mm. This indicates ongoing business operations and product sales for the company.
- 2026-11-18 [Contract Award for Cable Supply; +0.8/-0.1]: R R Kabel Ltd has been awarded a contract (GeM Contract No. GEMC-511687792721712, dated 12/11/2026) for the supply of 95 Sq. mm., 6.35/11 kV (Earthed System) XLPE cables. This indicates a new business order for the company.
- 2026-11-16 [GeM Contract Award for Cable Supply; +0.6/-0.0]: R R Kabel Ltd has been awarded a contract (GeM Contract No. GEMC-511687717154419, dated 11/11/2026) for the supply of 4 Core XLPE Cables with a conductor area of 50 sq mm. This indicates a specific business transaction and product delivery for the company.
- 2026-11-08 [Q2 FY24 Performance, Share Rally, and Future Expansion Plans; +0.7/-0.1]: RR Kabel's shares rallied 8% during Muhurat Trading, recovering from previous losses, driven by high trading volumes. This surge followed strong Q2 FY24 results, where consolidated net profit increased by 55.7% year-on-year to Rs.180.6 crore and revenue rose 51.8% to Rs.3,284 crore. This growth was attributed to improved realizations, a favorable product mix, and operational efficiencies, leading 
- 2026-10-28 [Q2 FY24 Financial Results, Dividend Declaration, and Strategic Investment; +0.7/-0.0]: R R Kabel Ltd announced its consolidated financial results for the September quarter (Q2 FY24), reporting a revenue from operations of 32.84 billion rupees and a consolidated profit of 1.81 billion rupees. The company also declared an interim dividend of 6.5 rupees per share, indicating a return of value to shareholders. Additionally, the board approved a strategic investment of up to 2 billion ru
- 2026-10-07 [Nuvama Initiates Coverage with 'Buy' Rating, Citing Strong Growth Drivers and Market Position; +0.9/-0.05]: Nuvama Research has initiated coverage on R R Kabel Ltd with a 'buy' rating and a price target of 3,310 rupees, implying an 18.7% upside from its last close. The positive outlook is underpinned by anticipated demand growth from key sectors including renewable energy, power transmission and distribution, data centers, EV charging infrastructure, and real estate. Nuvama highlights the company's subs
- 2026-09-30 [Acquisition of U M Cables; +0.85/-0.05]: R R Kabel Limited has approved the 100% acquisition of U M Cables Limited, a subsidiary of Usha Martin Limited, for a cash consideration of INR 770 million (USD 8.02 million). This strategic acquisition, undertaken via a slump sale, marks R R Kabel's entry into the Optical Fibre Cable (OFC) segment and expands its presence in the broader communication cables market. The acquisition provides an est
- 2026-09-25 [Acquisition of U M Cables & Entry into Optical Fibre Segment; +0.85/-0.05]: R R Kabel Ltd's board has approved the acquisition of U M Cables. This acquisition will be completed for a cash consideration of 770 million rupees. This strategic move marks R R Kabel's entry into the optical fibre cable segment, expanding its product portfolio and market reach.
- 2026-09-25 [Acquisition of U M Cables and Entry into Optical Fibre Cable Segment; +0.75/-0.05]: R R Kabel Ltd's board has approved the acquisition of U M Cables for a cash consideration of 770 million rupees. This strategic acquisition marks R R Kabel's entry into the optical fibre cable segment, diversifying its product portfolio.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **C&W volume growth** (`sales_volume`, shared; infra / cables_wires): volume growth (not just value; copper inflates value). row in B: high single digits as printed (Q2 FY27, ok)
- **Mix** (`mix_institutional_b2c_export`, shared; infra / cables_wires): institutional vs B2C; export share. row in B: 32% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / cables_wires): vs guided band. row in B: 8.9% % (H1 FY27, ok)
- **Capacity and capex** (`capacity_capex`, shared; infra / cables_wires): capacity added on schedule; utilisation. row in B: 550 to 600 Rs cr (FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / cables_wires): debtor and inventory days. row in B: 46 days (Sep-26, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

