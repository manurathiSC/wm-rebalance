# JKCEMENT: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**J K Cement Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/JKCEMENT/`.

- **infra** (SCTR_0005): universe; sub-sector **cement** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/JKCEMENT.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: JKCEMENT
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 (Jul-Sep 2026) and H1 FY27; standalone and consolidated", doc_date: 2026-10-24}
  - {path: "cycles/2026Q4/stocks/JKCEMENT/concall/Q2FY27/OverallSummary_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea.txt", kind: concall_summary, period: "Q2 FY27 / H1 FY27 (machine summary; no full transcript in pack)", doc_date: 2026-10-28}
  - {path: "cycles/2026Q4/stocks/JKCEMENT/concall/Q2FY27/Pos_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27 (machine summary)", doc_date: 2026-10-28}
  - {path: "cycles/2026Q4/stocks/JKCEMENT/concall/Q2FY27/Neg_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27 (machine summary)", doc_date: 2026-10-28}
  - {path: "cycles/2026Q4/stocks/JKCEMENT/concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea.json", kind: concall_summary, period: "Q2 FY27 and forward plans FY27-FY29 (machine summary)", doc_date: 2026-10-28}
business_type: commodity_converter
template_fit: partly_fits
template_fit_reason: "Grey cement, about 76% of consolidated net sales (deck p.17), is a commodity spread on fuel, power and freight. White cement, wall putty, paints (Rs 116 cr in Q2), ready-mix concrete (tolling model) and construction chemicals do not fit the spread model and are named as separate parts."
template_fit_source: "deck p.5, p.12, p.16, p.17; concall: Overall summary and Plan item 9-11"
segments:
  - {name: "Grey cement, India (standalone plus subsidiary)", what_it_does: "Grey cement from Nimbahera, Mangrol, Muddapur, Panna and Bihar GU; 32.3 MTPA grey capacity incl. 0.42 MTPA in subsidiary (31 Mar 2026); 7 MTPA North India expansion in progress", share: "about 80% of standalone net sales (d: 2,665 / 3,318) and 76% of consolidated net sales (d: 2,693 / 3,561)", base: "Q2 FY27; standalone per deck p.16 basis; consolidated per deck p.17", source: "deck p.5, p.6, p.12, p.16, p.17, p.21"}
  - {name: "White cement and wall putty, India", what_it_does: "White cement volume 0.49 MT in Q2 (+13%); Nathdwara 6 lakh MT wall putty plant commissioned 12 Aug 2026, about 90% utilised per concall", share: "about 20% of standalone net sales (d: 653 / 3,318)", base: "Q2 FY27; deck p.16 basis", source: "deck p.10, p.12, p.14, p.16; concall: Pos item 8"}
  - {name: "White cement, UAE subsidiary (Fujairah)", what_it_does: "Subsidiary white cement; cannot export outside the GCC, so it cannot fully replace lost supply to markets beyond India; subsidiary white volume halved YoY", share: "0.6 of 5.6 lakh t combined white volume in Q2 (d: 11%)", base: "Q2 FY27 volume", source: "deck p.14; concall: Neg item 4"}
  - {name: "Paints", what_it_does: "Paint business, included in consolidated white revenue; plant near full use, extra capacity planned; EBITDA status disputed in the summaries", share: "about 3% of consolidated net sales (d: 116 / 3,561)", base: "Q2 FY27 consolidated; Rs 116 cr is the figure in the deck note", source: "deck p.17 (note); concall: Pos item 4, Plan item 9-11"}
  - {name: "Ready-mix concrete (RMC), tolling model", what_it_does: "23 plants operating; target 50 plants by March 2027; each plant about six months to break even; loss-making at EBITDA level per Neg", share: "about 2% of consolidated net sales (d: about 60 / 3,561); RMC and construction chemicals above Rs 50 cr in Q2 per deck", base: "Q2 FY27 revenue", source: "deck p.12; concall: Plan item 11-12; Neg item 5"}
  - {name: "Construction chemicals, tile adhesives and grouts, gypsum plaster", what_it_does: "Named product lines on the company overview; no separate figures in the pack", share: "not_in_document", base: "n/a", source: "deck p.5"}
  - {name: "Mahan coal block (captive coal, under development)", what_it_does: "Site work begun; targeted operational in H1 FY29; expected coal cost Rs 1-1.25 per unit; West Shahdol under evaluation", share: "not_in_document", base: "n/a", source: "concall: Pos_JKCEMENT_Q2FY27 item 6; Plan item 14"}
  - {name: "Captive power (green power, solar and wind)", what_it_does: "342.3 MW green power capacity, of which 223.0 MW captive solar and wind; 119.3 MWh waste heat recovery", share: "not_in_document", base: "n/a", source: "deck p.5"}
company_leads_with:
  - {fact: "Fujairah (UAE white cement subsidiary) white volume 0.6 lakh t vs 1.2 lakh t a year ago (-50%, d); combined white volume flat at 5.6 lakh t because India standalone white rose 13% (5.0 vs 4.4 lakh t); management says full-year white growth will fall short of the earlier 8-10% expectation", period: "Q2 FY27 vs Q2 FY26; FY27 outlook", base: "UAE subsidiary; combined white", source: "deck p.14, p.12; concall: Neg item 4"}
  - {fact: "Net debt Rs 4,571 cr at 30 Sep 2026, up from Rs 3,370 cr at 31 Mar 2026 (+36%); net debt/EBITDA 1.95x; net debt/equity 0.63x; management expects net debt to peak near Rs 6,000 cr as the expansion runs", period: "30 Sep 2026", base: "not labelled on deck p.25", source: "deck p.25; concall: Neg item 1; Plan item 6"}
  - {fact: "Standalone EBITDA Rs 500 cr, -22% QoQ and +14% YoY; EBITDA per tonne Rs 852 vs Rs 983 in Q1 (-13%) and Rs 902 a year ago (-6%) (d); margin 14.2% vs 16.9% in Q1", period: "Q2 FY27", base: "standalone", source: "deck p.12, p.23"}
  - {fact: "Grey volume 5.37 MT, +21% YoY (Q2 FY26 4.43 MT); -10% QoQ on seasonality; H1 grey 11.33 MT, +19.4% (d: 113.3 / 94.9); reaffirmed FY27 grey guidance of 23 MT, possibly close to 24 MT", period: "Q2 FY27; H1 FY27", base: "standalone grey, incl. subsidiary 0.5 lakh t in Q2", source: "deck p.12, p.14, p.15; concall: Overall summary, Plan item 4"}
  - {fact: "Input cost shock: fuel cost Rs 1.71 per kcal, +12% QoQ (Rs 1.53) and +10% YoY (Rs 1.56); fuel cost Rs 857 per tonne, +10% QoQ; management expects Rs 80-100 cr more power and fuel cost in each of the next two quarters and fuel cost near Rs 2 per kcal", period: "Q2 FY27; Q3-Q4 FY27 outlook", base: "standalone (fuel cost per deck p.20)", source: "deck p.20; concall: Neg item 2; Plan item 16 (range conflict with Plan item 5)"}
  - {fact: "Expansion: Jaisalmer (Rs 3,630 cr, Rs 1,831 cr spent to Sep-26) and Bikaner (Rs 565 cr, Rs 315 cr spent) for H1 FY28; Bhatinda (Rs 610 cr, Rs 108 cr spent) for H1 FY28, concall now says about September 2027; wall putty plant (Rs 195 cr) completed. No % change; ranked by the size of the spend", period: "FY28", base: "projects", source: "deck p.7, p.8, p.9, p.10; concall: Plan item 1, item 17"}
  - {fact: "Pricing: Q2 grey net realisation Rs 4,963 per tonne vs Rs 4,958 in Q1 (+0.1%, d, flat); average realisation up about Rs 20 per bag from mid-September into early Q3; management says a further Rs 10-15 per bag is needed to offset inflation and may be feasible after Diwali", period: "Q2 FY27 to Q3 FY27", base: "grey", source: "deck p.13; concall: Pos item 5; Neg item 3; Plan item 12, item 13"}
kpis:
  - {id: grey_volume, name_in_document: "Grey cement volume (lakh tonne)", unit: "lakh t", disclosed: yes, where: "deck p.12 (MT), p.14 (chart, standalone and subsidiary)", kind: own, latest: {value: 53.7, period: "Q2 FY27 standalone (+21% YoY; subsidiary 0.5; combined 54.2)", base: "standalone", source: "deck p.14"}}
  - {id: white_volume, name_in_document: "White cement volume (lakh tonne)", unit: "lakh t", disclosed: yes, where: "deck p.14, p.12", kind: own, latest: {value: 5.0, period: "Q2 FY27 standalone (flat YoY combined 5.6)", base: "standalone; subsidiary 0.6", source: "deck p.14"}}
  - {id: net_sales_standalone, name_in_document: "Net sales (standalone)", unit: "Rs cr", disclosed: yes, where: "deck p.23 (also p.16, different figure, see flags)", kind: own, latest: {value: 3516, period: "Q2 FY27 (+28% YoY; -7% QoQ)", base: "standalone", source: "deck p.23"}}
  - {id: net_sales_consolidated, name_in_document: "Net sales (consolidated)", unit: "Rs cr", disclosed: yes, where: "deck p.24, p.17", kind: own, latest: {value: 3561, period: "Q2 FY27 (+21% YoY; -9% QoQ)", base: "consolidated", source: "deck p.24"}}
  - {id: ebitda_standalone, name_in_document: "EBITDA", unit: "Rs cr", disclosed: yes, where: "deck p.23, p.16", kind: own, latest: {value: 500, period: "Q2 FY27", base: "standalone", source: "deck p.23"}}
  - {id: ebitda_consolidated, name_in_document: "EBITDA", unit: "Rs cr", disclosed: yes, where: "deck p.24, p.17", kind: own, latest: {value: 507, period: "Q2 FY27", base: "consolidated", source: "deck p.24"}}
  - {id: ebitda_per_tonne, name_in_document: "EBITDA (Rs per tonne)", unit: "Rs/t", disclosed: yes, where: "deck p.12, p.23", kind: own, latest: {value: 852, period: "Q2 FY27", base: "standalone", source: "deck p.12"}}
  - {id: net_realisation_grey, name_in_document: "Net sales realisation (grey)", unit: "Rs/t", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 4963, period: "Q2 FY27 (Q1 FY27 4,958)", base: "grey, standalone", source: "deck p.13"}}
  - {id: fuel_cost_kcal, name_in_document: "Fuel cost (Rs/kcal)", unit: "Rs/kcal", disclosed: yes, where: "deck p.20", kind: own, latest: {value: 1.71, period: "Q2 FY27 (Q1 1.53; Q2 FY26 1.56)", base: "grey standalone", source: "deck p.20"}}
  - {id: fuel_cost_tonne, name_in_document: "Fuel cost (Rs/MT)", unit: "Rs/MT", disclosed: yes, where: "deck p.20", kind: own, latest: {value: 857, period: "Q2 FY27 (Q1 778)", base: "grey standalone", source: "deck p.20"}}
  - {id: logistics_cost, name_in_document: "Logistics cost (Rs/MT)", unit: "Rs/MT", disclosed: yes, where: "deck p.21", kind: own, latest: {value: 1290, period: "Q2 FY27 (Q1 1,315; Q2 FY26 1,234)", base: "grey standalone", source: "deck p.21"}}
  - {id: pet_coke_price, name_in_document: "Pet coke cost (6.5% sulphur USA CFR, USD/MT)", unit: "USD/MT", disclosed: yes, where: "deck p.19 (chart read by position)", kind: own, latest: {value: 164, period: "Sep 2026 (Jul 2025: 110)", base: "market price", source: "deck p.19"}}
  - {id: net_debt, name_in_document: "Net debt", unit: "Rs cr", disclosed: yes, where: "deck p.25", kind: own, latest: {value: 4571, period: "30 Sep 2026 (31 Mar 2026: 3,370)", base: "not labelled", source: "deck p.25"}}
  - {id: net_debt_ebitda, name_in_document: "Net Debt / EBITDA", unit: "x", disclosed: yes, where: "deck p.25", kind: own, latest: {value: 1.95, period: "30 Sep 2026", base: "not labelled (LTM basis not stated)", source: "deck p.25"}}
  - {id: paint_revenue, name_in_document: "Paints revenue (in consolidated white)", unit: "Rs cr", disclosed: yes, where: "deck p.17 (note)", kind: own, latest: {value: 116, period: "Q2 FY27", base: "consolidated", source: "deck p.17"}}
  - {id: rmc_plants, name_in_document: "RMC plants operating", unit: "plants", disclosed: partly, where: "concall: Plan item 11 (not in deck)", kind: own, latest: {value: 23, period: "Q2 FY27 (target 50 by March 2027)", base: "n/a", source: "concall: Plan item 11"}}
guidance:
  - {item: "Grey cement volume FY27", status: given, value: "23 MT reaffirmed; could approach 24 MT if conditions stay favourable; not formally committed to 24 MT", perimeter: "perimeter not stated", source: "concall: Plan item 4; Overall summary"}
  - {item: "Grey capacity", status: given, value: "40 MTPA by FY28; 50 MTPA by FY30 (32.3 MTPA as of 31 Mar 2026)", perimeter: "grey capacity incl. 0.42 MTPA subsidiary (as of 31 Mar 2026)", source: "deck p.5, p.6"}
  - {item: "New grey plants in North India (Jaisalmer, Bikaner, Bhatinda)", status: given, value: "Jaisalmer and Bikaner commissioning H1 FY28; Bhatinda H1 FY28 (deck), about September 2027 (concall, slightly later than earlier expectation)", perimeter: "7 MTPA North India expansion", source: "deck p.7, p.8, p.9; concall: Plan item 1, item 17"}
  - {item: "Capex", status: given, value: "about Rs 3,500 cr in FY27; about Rs 2,500 cr a year in the following years", perimeter: "perimeter not stated", source: "concall: Plan item 3"}
  - {item: "Net debt and leverage", status: given, value: "net debt peaking near Rs 6,000 cr (net debt/EBITDA 2.25-2.35x by end-FY27), then below 1.5x after brownfield expansions begin contributing", perimeter: "perimeter not stated", source: "concall: Neg item 1; Plan item 2, item 6"}
  - {item: "Power and fuel cost", status: given, value: "fuel cost per kcal toward about Rs 2 (from 1.71); extra Rs 80-100 cr in each of the next two quarters (Plan item 5 says Rs 80-90 cr)", perimeter: "perimeter not stated", source: "concall: Neg item 2; Plan item 5, item 16"}
  - {item: "Paints", status: given, value: "revenue about Rs 500 cr this year and a further Rs 150 cr or more in FY28; FY28 EBITDA margin target 3-5%; EBITDA positive this year per Plan item 10, around break-even per Plan item 19", perimeter: "paints business", source: "concall: Plan item 9, item 10, item 19"}
  - {item: "RMC", status: given, value: "50 plants by March 2027 (23 operating); revenue about Rs 100 cr in Q4 FY27 from about Rs 60 cr in Q2", perimeter: "RMC tolling business", source: "concall: Plan item 11, item 12"}
  - {item: "Pricing", status: given, value: "further Rs 10-15 per bag may be feasible after Diwali", perimeter: "cement, trade and non-trade", source: "concall: Plan item 13"}
  - {item: "Mahan coal block", status: given, value: "operational in H1 FY29; coal cost Rs 1-1.25 per unit; West Shahdol schedule in 6-8 months", perimeter: "captive coal block", source: "concall: Plan item 14; Pos item 6"}
  - {item: "EBITDA per tonne vs peers", status: given, value: "to remain among top 3 to 4 peers on EBITDA per ton; Jaisalmer margin-supportive", perimeter: "cement", source: "concall: Plan item 8"}
  - {item: "White cement FY27 growth", status: given, value: "below the earlier 8-10% expectation (Fujairah shortfall)", perimeter: "white cement, consolidated", source: "concall: Neg item 4"}
  - {item: "Paints medium-term margin", status: given, value: "35-38% targeted vs competition at about 40%+; metric (EBITDA or gross) not stated in summary", perimeter: "paints; metric not stated", source: "concall: Plan item 19"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, runbook step R7, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [ev_per_tonne, pe_on_5y_avg_eps]
  not_used:
    - "pe_ltm alone (flatters at a margin peak)"
    - "pb (book value is historic cost of plants under an expansion programme, not what they earn)"
  reason: "Grey cement is about three quarters of sales and earns a per-tonne spread on fuel, power and freight, so EV/EBITDA with EV per tonne of disclosed capacity fits; white cement, putty, paints and RMC are small and are read inside consolidated EBITDA."
  follows: "infra/cement note section 4"
  needs_input:
    - "ev_per_tonne: capacity is in segments (deck p.5, p.6), not in valuation_inputs; metric not yet computed by code. Capacity is in build (7 MTPA North India), so say which capacity (current or on commissioning) is used"
    - "ev_ebitda_ttm: value in valuation_metrics.csv uses FY26 EBITDA (no four consecutive quarters) and 31-Mar-26 net debt; refresh with the four quarters to Q2 FY27 and use deck p.25 net debt at 30-Sep-26"
    - "net debt at 31-Mar-26 in valuation_metrics.csv (DB freeze) differs from deck p.25 at the same date; use the deck figure"
    - "EBITDA by segment (white cement and putty, paints, RMC) is not in the pack; deck gives revenue only, so no separate valuation line is possible"
    - "share count and market cap are not in the pack (market cap comes from valuation_metrics.csv)"
    - "net debt: use the deck figure, Rs 3,370 cr at 31-Mar-26 (deck p.25), over the DB Rs 4,792 cr (deck-number rule, 2026-12-13)"
valuation_inputs:
  - {fact: "Consolidated net sales Rs 3,561 cr Q2 and Rs 7,457 cr H1; EBITDA Rs 507 cr Q2 and Rs 1,155 cr H1; PAT Rs 169 cr Q2 and Rs 444 cr H1", period: "Q2 FY27; H1 FY27", base: "consolidated", source: "deck p.24"}
  - {fact: "Standalone PAT Rs 190 cr Q2 and Rs 481 cr H1; EPS Rs 24.6 Q2 and Rs 62.2 H1", period: "Q2 FY27; H1 FY27", base: "standalone", source: "deck p.23"}
  - {fact: "Consolidated EPS Rs 22.3 Q2 and Rs 58.3 H1 (share count not stated in pack; implied by PAT/EPS about 7.6-7.7 crore shares (d): 169 / 22.3 = 7.58; 190 / 24.6 = 7.72)", period: "Q2 FY27", base: "consolidated; standalone", source: "deck p.23, p.24"}
  - {fact: "Balance sheet at 30 Sep 2026: gross debt Rs 6,255 cr; cash Rs 1,684 cr; net debt Rs 4,571 cr; equity Rs 7,287 cr (31 Mar 2026: gross 5,136, cash 1,765, net 3,370, equity 6,961)", balance_sheet_date: "30 Sep 2026 (vs 31 Mar 2026)", base: "not labelled on deck p.25", source: "deck p.25"}
  - {fact: "Capacity projects: Jaisalmer Rs 3,630 cr (Rs 1,831 cr spent to Sep-26); Bikaner Rs 565 cr (Rs 315 cr); Bhatinda Rs 610 cr (Rs 108 cr); Nathdwara wall putty Rs 195 cr (Rs 160 cr, completed)", period: "as of Sep-26", base: "project cost", source: "deck p.7, p.8, p.9, p.10"}
  - {fact: "Mahan coal block: expected coal cost Rs 1-1.25 per unit; operational target H1 FY29", period: "FY29", base: "captive", source: "concall: Pos item 6; Plan item 14"}
  - {fact: "Subsidiary grey 0.5 lakh t and white 0.6 lakh t in Q2 FY27; Fujairah cannot export beyond the GCC", period: "Q2 FY27", base: "subsidiaries", source: "deck p.14; concall: Neg item 4"}
  - {fact: "Paints Rs 116 cr revenue in Q2 (within consolidated white); H1 about Rs 250 cr per concall", period: "Q2 FY27; H1 FY27", base: "consolidated", source: "deck p.17 (note); concall: Pos item 4"}
  - {fact: "Market capitalisation, share price and share count: not_in_this_document (no market data in deck or summaries)", period: "n/a", base: "n/a", source: "deck p.1-p.33; concall summaries"}
break_signals:
  - {signal: "Fuel cost per kcal Rs 1.71, +12% QoQ; management expects near Rs 2 per kcal", source: "deck p.20; concall: Neg item 2"}
  - {signal: "EBITDA per tonne Rs 852, -13% QoQ and -6% YoY (d: 852 / 983 - 1; 852 / 902 - 1)", source: "deck p.12, p.23"}
  - {signal: "Standalone PAT Rs 190 cr, -35% QoQ from Rs 291 cr (d) and +8% YoY", source: "deck p.23"}
  - {signal: "Pass-through gap: management says Rs 10-15 per bag still needed; customers resisting further increases", source: "concall: Neg item 3, item 6"}
  - {signal: "Net debt up 36% since 31 Mar 2026 to Rs 4,571 cr; net debt/EBITDA 1.95x", source: "deck p.25"}
  - {signal: "White volume at the UAE subsidiary about halved YoY (1.2 to 0.6 lakh t)", source: "deck p.14"}
  - {signal: "Consolidated EBITDA margin 14.2% vs 16.6% in Q1 (d: 507 / 3,561 vs 648 / 3,896 on consolidated basis)", source: "deck p.24"}
web_facts: []
flags:
  - {type: two_figures_one_item, detail: "Standalone Q2 FY27 net sales Rs 3,516 cr (deck p.23) vs Rs 3,318 cr (deck p.16 'Total net sales'); KPI uses p.23."}
```

## B. KPI values for JKCEMENT (`cycles/2026Q4/data/kpi/kpi_values.csv`, 48 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 3733 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 507 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 14 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 38 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 120 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 170 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 256 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 169 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 22.39 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 128.56 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 6182.64 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  |  |  |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | not_found | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 945.54 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 45.6566 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| grey_volume |  | Q2 FY27 | 53.7 |  |  |  | lakh t | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-24 | extract | ok | Standalone grey volume; deck p.12 prints 5.37 MT, up 21% YoY; subsidiary 0.5 lakh t |
| white_volume |  | Q2 FY27 | 5.0 |  |  |  | lakh t | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-24 | extract | ok | Standalone white volume; deck p.12 prints 0.49 MT (up 13% YoY), not reconciled to 5.0; subsidiary 0.6, combined 5.6 |
| net_sales_standalone |  | Q2 FY27 | 3,516 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.23 | 2026-10-24 | extract | ok | Net sales; revenue from operations 3,595 on same page; deck p.16 prints total net sales 3318 on a different basis, not reconciled |
| net_sales_consolidated |  | Q2 FY27 | 3561 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.24 | 2026-10-24 | extract | ok | Net sales; revenue from operations 3,733 on same page; same figure on p.17 |
| ebitda_standalone |  | Q2 FY27 | 500 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.23 | 2026-10-24 | extract | ok | Same figure on p.16 as combined EBITDA |
| ebitda_consolidated |  | Q2 FY27 | 507 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.24 | 2026-10-24 | extract | ok | Same figure on p.17 |
| ebitda_per_tonne | yes | Q2 FY27 | 852 |  |  |  | Rs/t | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.23 | 2026-10-24 | extract | ok | EBITDA per tonne, standalone; also on p.12 |
| net_realisation_grey |  | Q2 FY27 | 4,963 |  |  |  | Rs/t | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | ok | Grey net sales realisation, Nimbahera page; Q1 FY27 4,958 |
| fuel_cost_kcal |  | Q2 FY27 | 1.71 |  |  |  | Rs/kcal | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-24 | extract | ok | Grey standalone fuel cost; Q1 FY27 1.53 |
| fuel_cost_tonne |  | Q2 FY27 | 857 |  |  |  | Rs/MT | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-24 | extract | ok | Grey standalone fuel cost per tonne; Q1 FY27 778 |
| logistics_cost |  | Q2 FY27 | 1,290 |  |  |  | Rs/MT | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-24 | extract | ok | Grey standalone logistics cost; Q1 FY27 1,315 |
| pet_coke_price |  | Sep 2026 | 164 |  |  |  | USD/MT | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.19 | 2026-10-24 | extract | ok | Pet coke 6.5% sulphur USA CFR; chart values read by position in text layer; Jul-25 reads 110 |
| net_debt | yes | 30 Sep 2026 | 4,571 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-24 | extract | ok | 31 Mar 2026: 3,370 |
| net_debt_ebitda |  | 30 Sep 2026 | 1.95 |  |  |  | x | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.25 | 2026-10-24 | extract | ok | Net debt / EBITDA as on 30 Sep 2026 as printed; LTM basis not stated |
| paint_revenue |  | Q2 FY27 | 116 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10-24 | extract | ok | Note on consolidated white business line: includes paints revenue of Rs 116 crores |
| rmc_plants |  | Q2 FY27 | 23 |  |  |  | plants | not stated | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | extract | ok | Concall summary: 23 plants currently operating (as at the call); not in deck |
| sales_volume | yes | Q2 FY27 | 19% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-24 | extract | ok | Combined grey and white volume YoY as printed under Combined on p.14; grey standalone +21% on p.12 |
| capacity_utilisation | yes | Q2 FY27 | 67% |  |  |  | % | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | definition_changed | Nimbahera plant cement utilisation only (clinker 95%); company-wide utilisation not printed |
| realisation_cost_per_tonne | yes | Q2 FY27 | 4,963 |  |  |  | Rs/t | standalone | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | ok | Grey net sales realisation; power and fuel cost per tonne is 857 Rs/MT on p.20 (not combined here) |
| capacity_additions | yes | Q2 FY27 | 6 lakh MT |  |  |  | MT | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10-24 | extract | ok | Wall putty plant at Nathdwara, commissioned 12 Aug 2026; grey capacity 32.3 MTPA at 31 Mar 2026 (p.6) |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_grey_cement_volume_fy27 | 23 million tons full-year grey cement volume guidance reaffirmed; volumes could move closer to 24 million tons if conditions remain favourable | FY27 | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok | Company not formally committing to 24 million tons |
| guidance_grey_capacity | Progressing steadily towards 50 MTPA by FY30; 40 MTPA by FY28 | FY28; FY30 | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-24 | ok | Grey capacity 32.3 MTPA at 31 Mar 2026; 11 MTPA brownfield at Muddapur and Panna; 7 MTPA greenfield Jaisalmer and split grinding |
| guidance_new_grey_plants_in_north_india_jaisalmer | Jaisalmer: 4 MTPA clinker and 3 MTPA cement capacity; ₹3,630 crore project cost; H1 FY28 scheduled commissioning | H1 FY28 | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | ok | Jaisalmer figures on p.7; Bikaner and Bhatinda 2 MTPA split grinding on p.8 and p.9. Bikaner Rs 565 crore and Bhatinda Rs 610 crore project  |
| guidance_capex | annual capex about INR2,500 crore in the coming years, after about INR3,500 crore in the current fiscal year | current fiscal year; coming ye | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok |  |
| guidance_net_debt_and_leverage | net debt-to-EBITDA to peak at about 2.25x to 2.35x by end of FY27, then trend below 1.5x; net debt to peak toward about INR6,000 crore | end FY27; later | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok |  |
| guidance_power_and_fuel_cost | power and fuel costs expected to increase by INR80 to INR100 in each of the next two quarters; fuel cost per kcal from 1.71 toward about INR2 | Q3 FY27 and Q4 FY27 | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok |  |
| guidance_paints | paint revenue to approach INR500 crore this year, with an additional INR150 crore or more in FY28; FY28 EBITDA margin targeted at 3% to 5% | FY27; FY28 | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok | Paint business expected to turn EBITDA positive this fiscal year |
| guidance_rmc | target of 50 plants by March 2027; RMC revenue may step up toward potentially INR100 crore in Q4 | Mar-27; Q4 FY27 | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok | 23 plants operating now; each plant about six months to break even |
| guidance_pricing | incremental pricing action of INR10 to INR15 per bag may be feasible after Diwali | after Diwali (Q3 FY27) | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok | Realisations up about INR20 per bag from mid-September per call summary |
| guidance_mahan_coal_block | Mahan coal block to become operational in the first half of FY29; expected coal cost INR1 to INR1.25 per unit | H1 FY29 | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok |  |
| guidance_ebitda_per_tonne_vs_peers | expected to remain among the top 3 to 4 peers on EBITDA per ton | not stated | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok |  |
| guidance_white_cement_fy27_growth | full-year white cement growth likely to fall short of earlier 8% to 10% expectations | FY27 | concall/Q2FY27/Neg_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea. | 2026-10-28 | ok | Shortfall attributed to Fujairah export limits |
| guidance_paints_medium_term_margin | medium-term margins targeted at 35% to 38% versus competition at roughly 40%+ | medium term | concall/Q2FY27/Plan_JKCEMENT_Q2FY27_6ae2c01861c4c8ff4b7b64ea | 2026-10-28 | ok | Margin basis not stated in the summary |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['ev_per_tonne', 'pe_on_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a margin peak)', 'pb (book value is historic cost of plants under an expansion programme, not what they earn)']
- reason: Grey cement is about three quarters of sales and earns a per-tonne spread on fuel, power and freight, so EV/EBITDA with EV per tonne of disclosed capacity fits; white cement, putty, paints and RMC are small and are read inside consolidated EBITDA.; follows: infra/cement note section 4; needs input: ['ev_per_tonne: capacity is in segments (deck p.5, p.6), not in valuation_inputs; metric not yet computed by code. Capacity is in build (7 MTPA North India), so say which capacity (current or on commissioning) is used', 'ev_ebitda_ttm: value in valuation_metrics.csv uses FY26 EBITDA (no four consecutive quarters) and 31-Mar-26 net debt; refresh with the four quarters to Q2 FY27 and use deck p.25 net debt at 30-Sep-26', 'net debt at 31-Mar-26 in valuation_metrics.csv (DB freeze) differs from deck p.25 at the same date; use the deck figure', 'EBITDA by segment (white cement and putty, paints, RMC) is not in the pack; deck gives revenue only, so no separate valuation line is possible', 'share count and market cap are not in the pack (market cap comes from valuation_metrics.csv)', 'net debt: use the deck figure, Rs 3,370 cr at 31-Mar-26 (deck p.25), over the DB Rs 4,792 cr (deck-number rule, 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 42570.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 4792.3 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash  Rs cr at  not used |
| ebitda_ttm_cr | 1677.9 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 47363.2 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 28.23 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 45.0229 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 56.76 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 97.0588 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.325 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 97.0588 (DB freeze 2026-12-04) |
| pb | 6.0494 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 42,571 cr; rank (trading universe) 230; GICS Construction Materials; last results 2026-07-18.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 7,991 cr | 1,170 cr | 14.6 | 687 cr | 91.57 | 17.0 | 0.95 | 878 cr | -675 cr |
| 2023 | 9,720 cr | 852 cr | 8.8 | 424 cr | 54.82 | 9.4 | 1.13 | 1,382 cr | -229 cr |
| 2024 | 11,556 cr | 1,493 cr | 12.9 | 791 cr | 103.73 | 15.7 | 1.03 | 1,959 cr | 787 cr |
| 2025 | 11,879 cr | 1,535 cr | 12.9 | 861 cr | 102.67 | 15.0 | 0.99 | 1,939 cr | 220 cr |
| 2026 | 13,722 cr | 1,678 cr | 12.2 | 992 cr | 132.50 | 15.1 | 0.88 | 1,873 cr | -393 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 946 cr; 1y / 3y TTM NI CAGR -5.468 / 36.042; quality comment: valid data
- Net debt Rs 4,792 cr at 31-Mar-26 (total debt 6,183 - cash 1,390, same date; DB rebal_data_bank 04-Dec-26); latest cash n/a; gross debt FY21 3,626, FY22 4,115, FY23 5,292, FY24 5,549, FY25 6,028, FY26 6,183. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 6.05; P/E 45.0; fwd P/E 1y / 2y 40.0 / 32.0
- P/E on 5y avg EPS 56.8x vs trailing P/E 45.0x; LTM EPS / 5y avg 1.32 (earnings above normal: peak risk) (EPS FY22-26 [91.57, 54.82, 103.73, 102.67, 132.5]; LTM 128.6; rebal_data_bank 04-Dec-26). Sub-sector opt-in metric; context, not a mark.
- Estimates: FY1 revenue growth 17.036; FY1 / FY2 EPS growth 7.034 / 33.789
- Price: close 5,509.50; change 1m / 3m / 6m / 1y 15.1% / 8.5% / 13.0% / -4.3%; distance from 52-week high -9.8%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 45.66% (0.00 pp), MF 19.38% (-1.79 pp), FII 18.33% (1.50 pp), pledged n/a%
- Street: 28 recommendations, buy ratio 0.821428571428572 (3m ago 0.785714285714286)
- Quant percentiles: quality 24.3759, STG 22.3642, LTG 39.9703, value 62.3167, RS 1y 44.5312, momentum 61.5727; bottom-quintile: quality [cutoff: 0.98185, got: 0.9716], stg [cutoff: 1.1653, got: 1.0774], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.3696 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 2.084 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 19.3792 | >= 2.5 |
| default probability (SDP) | 0.0793 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       quality_score [cutoff: 0.98185, got: 0.9716], stg_score [cutoff: 1.1653, got: 1.0774], .
Liquidity: avg Rs 27.0576 cr/day; % days 98.3051; one-mil % 0.3696; max 2.084.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/JKCEMENT/quarterly.csv` <- https://www.screener.in/company/JKCEMENT/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 190 vs workbook 125.83; Mar 2025: screener 361 vs workbook 189.62; Jun 2025: screener 324 vs workbook 360.36; Sep 2025: screener 159 vs workbook 324.42

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2560.0 | -7.0 | 284.0 | 11.0 | 140.0 | 155.0 | 136.0 | 16.28 |
| Dec 2024 | 2930.0 | -0.0 | 492.0 | 17.0 | 45.0 | 279.0 | 190.0 | 24.54 |
| Mar 2025 | 3581.0 | 15.0 | 765.0 | 21.0 | 46.0 | 535.0 | 361.0 | 46.64 |
| Jun 2025 | 3353.0 | 19.0 | 688.0 | 21.0 | 56.0 | 489.0 | 324.0 | 41.99 |
| Sep 2025 | 3019.0 | 18.0 | 447.0 | 15.0 | 51.0 | 243.0 | 159.0 | 20.78 |
| Dec 2025 | 3463.0 | 18.0 | 557.0 | 16.0 | -2.0 | 268.0 | 174.0 | 22.6 |
| Mar 2026 | 3888.0 | 9.0 | 682.0 | 18.0 | 41.0 | 444.0 | 331.0 | 43.08 |
| Jun 2026 | 4032.0 | 20.0 | 648.0 | 16.0 | 39.0 | 406.0 | 275.0 | 35.91 |
| Sep 2026 | 3733.0 | 24.0 | 507.0 | 14.0 | 38.0 | 256.0 | 169.0 | 22.39 |

## 3. Return since the last rebalance

- infra: 12.4% (2026-09-16 -> 2026-12-03); vs benchmark 5.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/JKCEMENT/Q2FY27/`)

Call: 2026-10-28; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87223.pdf

**Summary**

Management struck a confident but cautious tone, highlighting strong volume-led growth alongside near-term margin pressure. Net sales rose 21% year on year to INR3,561 crores in the quarter and INR7,457 crores in the half year, supported by a 19.38% increase in half-year grey cement volumes to 11.3 million tons and a 19% rise in white cement volumes to 10.32 lakh tons. Management attributed the performance mainly to the completed 6 million ton expansion in Central India, while noting that standalone EBITDA improved year on year but was lower than the prior quarter. The company said capacity additions are progressing on schedule, with the Nathdwara wall putty plant commissioned and major projects such as Jaisalmer, Bikaner and Bathinda advancing toward FY27-FY28 commissioning. At the same time, management emphasized that petcoke and coal inflation should lift power and fuel costs in the next two quarters, and that more pricing pass-through is still needed. It reaffirmed 23 million tons of grey cement volume guidance for the full year, while saying volumes could approach 24 million tons if conditions remain benign.

**Positives**

- **Strong Cement Volume and Revenue Growth**: The company delivered robust top-line growth, with net sales rising 21% year on year to INR3,561 crores in the quarter and INR7,457 crores for the half year. The increase was primarily driven by higher grey cement volumes, which grew 19.38% to 11.3 million tons in the half year, while white cement volumes also increased 19% to 10.32 lakh tons. Standalone revenue strengthened as well, rising 28% sequentially and 25% for the half year, indicating healthy underlying demand and good operating momentum.
- **Capacity Expansion and Project Execution**: Execution of growth projects is progressing well, with the 0.6 million ton wall putty plant at Nathdwara already commissioned and total white cement and putty capacity increased to 3.65 million tons. The company also reported that Jaisalmer remains in an advanced stage and on schedule for commissioning in the first half of FY28, while Bikaner is also progressing toward first-half FY28 commissioning and Bathinda is expected to start by September 2027. The board’s approval of additional paint capacity further reinforces a clear pipeline of expansion that should support future volume growth.
- **Improving Market Share and Premium Mix**: The company is seeing benefits from its completed Central India expansion, with management noting that the incremental volume contribution from that region is now visible in reported results and that market share gains have been achieved there. Trade share and premium product share have improved over the past several quarters, and management highlighted that premium products support profitability through deeper trade-channel penetration and materially higher average profit per ton. Continued marketing investment and premiumization efforts should help the company defend share and absorb future capacity additions more effectively.
- **Constructive Paint Business Ramp-Up**: The paint business is showing encouraging traction, with quarterly revenue of INR116 crores and around INR250 crores already achieved in the first half, allowing management to maintain full-year guidance. The business is approaching scale where the current plant will be fully utilized, which is prompting additional capacity investment to meet rising demand rather than because of weakness. Management expects the segment to turn EBITDA positive this fiscal year and to improve steadily as market share and distribution reach expand, supporting a more favorable profitability profile over time.
- **Positive Pricing Trend and Margin Support**: Pricing conditions have started to improve, with average realizations rising by about INR20 per bag across trade and non-trade sales from mid-September into early Q3. Management indicated that if this trend holds, it should help offset cost inflation and improve quarterly profitability. White cement realizations also improved sequentially, suggesting some ability to pass through costs and preserve pricing discipline in key segments.
- **Favorable Long-Term Cost and Leverage Outlook**: The company’s future cost structure could benefit from the Mahan coal block, where site work has already begun and the expected coal cost is estimated at INR1 to INR1.25 per unit. Management also said subsequent brownfield expansions should be lower cost than the current greenfield phase, which should support profitability improvement as new capacity ramps up. Although leverage may rise temporarily during the investment cycle, the company expects debt metrics to normalize over time and move meaningfully lower once the expansion program matures.
- **Volume Guidance and Demand Visibility Remain Strong**: Management reaffirmed full-year volume guidance of 23 million tons and said the company remains well on track, with the possibility of exceeding that level if conditions remain favorable. It also indicated that water shortages are not expected to materially disrupt demand in Maharashtra and Karnataka, where the company is largely sold out, and expressed confidence in meeting annual targets there. This points to solid demand visibility and continued operating confidence across key markets.
- **White Cement and Putty Capacity Supporting Growth**: The newly commissioned putty plant is already operating at about 90% utilization and is helping the business meet peak demand, which management said was necessary to preserve growth momentum. Standalone white cement volumes rose 13% to 14% year on year, supported by a shift in supply from Fujairah to India and broader market growth in white cement and putty. With capacity now more fully deployed and realizations improving sequentially, the segment appears better positioned to support future volume growth and operating stability.

**Negatives**

- **Rising Leverage and Balance Sheet Stretch**: The company’s leverage has increased materially, with gross debt rising to INR6,255 crores from INR5,136 crores and net debt increasing to INR4,571 crores from INR3,370 crores. Cash also declined slightly, and net debt metrics worsened to 0.63x net debt-to-equity and 1.95x net debt-to-EBITDA. Management has indicated that net debt could peak closer to INR6,000 crores as it executes its broader capacity expansion plan, suggesting continued balance sheet pressure rather than near-term deleveraging.
- **Input Cost Inflation and Fuel Sourcing Pressure**: The company is facing sustained cost inflation, especially from petcoke, domestic coal, packing materials, and PP granules. Management expects fuel cost per Kcal to rise from 1.71 toward around INR2, with the impact spreading across the next two quarters and partially aided only temporarily by inventory. Indian coal supply remains impractical for some plants because there is no linkage and open-market quality and volume are unreliable, forcing reliance on imported US coal or petcoke. Management also guided that power and fuel costs could rise by INR80 to INR100 in each of the next two quarters, indicating ongoing margin headwinds.
- **Margin Compression from Weak Pass-Through**: Profitability is being squeezed because costs are rising faster than realizations and the company has limited ability to pass through higher input costs. In Fujairah, management explicitly said lower EBITDA and margins were caused by costs increasing more than realizations. In cement, management believes another INR10 to INR15 per bag of pricing is still needed to fully offset inflation, but customer resistance is making further price increases difficult. This suggests operating margins may remain under pressure until pricing catches up more convincingly with cost inflation.
- **White Cement and Fujairah Supply Disruption**: The white cement business is being held back by disruption at Fujairah, which cannot export outside the GCC and is therefore unable to fully replace lost supply to markets beyond India. Although Indian operations are improving, management acknowledged that full-year white cement growth is likely to fall short of earlier 8% to 10% expectations because the Fujairah shortfall cannot be fully offset. This creates a continuing drag on consolidated white cement volumes and limits the company’s ability to meet prior growth ambitions.
- **New Businesses Still in Ramp-Up and Not Yet Fully Profitable**: The RMC business remains in an early development stage and is not yet generating EBITDA, with each plant taking roughly six months to break even under the tolling model. The company is still expanding this segment toward 50 plants by March 2027, which implies continued near-term investment and fixed-cost absorption before meaningful profitability emerges. The paint business also remains fragile, having posted a quarterly EBITDA loss, and management previously indicated only that it is approaching break-even rather than already delivering stable earnings.
- **White Cement Pricing Upside is Limited**: White cement realizations have already been raised to offset higher costs, but management sees limited room for additional increases because customers are becoming resistant beyond a certain level. While earlier price actions helped, the company does not sound confident about further pass-through, leaving the business exposed if costs rise again. This limits flexibility in protecting margins and increases the risk that profitability will remain constrained even if volumes improve.

**Plans / guidance**

- {'action': 'JK Cement expects Jaisalmer and Bikaner to be commissioned in the first half of FY28, with Bathinda targeted for September 2027 after approvals are received and site work begins shortly.'}
- {'action': 'The company plans to keep pursuing its 50 million tonne capacity journey, with net debt-to-EBITDA expected to peak at about 2.25x to 2.35x by the end of FY27 and then trend back below 1.5x after brownfield expansions begin contributing and the cycle matures.'}
- {'action': 'Annual capex is expected to remain elevated at about INR2,500 crore in the coming years, following about INR3,500 crore in the current fiscal year, to fund the expansion program.'}
- {'action': 'Management reaffirmed full-year grey cement volume guidance of 23 million tons plus, saying volumes could move closer to 24 million tons if conditions remain favorable, but it is not formally committing to 24 million tons.'}
- {'action': 'Management expects petcoke and domestic coal inflation to lift fuel cost per Kcal from 1.71 toward about INR2, with the impact spread across Q3 and Q4 and roughly INR80–INR90 of quarterly hit in each period.'}
- {'action': 'The company expects net debt of about INR4,571 crore to rise toward a peak near INR6,000 crore as part of the 50 million ton expansion plan.'}
- {'action': 'The company plans continued premium-product and marketing investment across markets to support trade penetration, accelerate absorption of expansion volumes, and strengthen positioning ahead of the large North expansion next fiscal year.'}
- {'action': 'Management expects JK Cement to remain among the top 3 to 4 peers on EBITDA per ton and believes Jaisalmer will be margin-supportive rather than dilutive as the new capacity comes on stream.'}
- {'action': 'In the paint business, management expects revenue to approach INR500 crore this year, with an additional INR150 crore or more in FY28, while the existing plant moves to full utilization and new capacity is added to avoid supply constraints.'}
- {'action': 'The paint business is expected to deliver positive EBITDA this fiscal year, with profitability improving gradually by about 2% to 3% year on year as market share and distribution reach expand, and FY28 EBITDA margin targeted at 3% to 5%, with 5% as the initial aspiration.'}
- {'action': 'The company plans to expand RMC further, with 23 plants currently operating and a target of 50 plants by March 2027, while each plant is expected to take about six months to break even under the tolling model.'}
- {'action': 'RMC revenue is expected to step up from about INR60 crore in the quarter toward potentially INR100 crore in Q4, supported by pricing that improved by about INR20 per bag from mid-September.'}
- {'action': 'Management expects incremental pricing action of INR10 to INR15 per bag may be feasible after Diwali as construction activity slows and labor availability tightens.'}
- {'action': 'The company is targeting the Mahan coal block to become operational in the first half of FY29, with West Shahdol still under evaluation and a clearer schedule expected in six to eight months; Mahan coal cost is expected to be INR1 to INR1.25 per unit.'}
- {'action': 'For North and South plants, imported US coal or petcoke is expected to remain the primary fuel source, while the Central plant will continue to run more economically on local fuel with imported fuel used only as a limited blender of up to 10%.'}
- {'action': 'Power and fuel costs are expected to increase by INR80 to INR100 in each of the next two quarters.'}
- {'action': 'The Bathinda project is expected to receive formal EC and CTE letters within the month, after which site work will begin immediately, although timing is slightly delayed versus earlier expectations.'}
- {'action': 'The company expects the white cement and putty business to remain seasonal and broadly stable quarter to quarter, with October as the peak month ahead of festivals and November likely to be lean, while realization improvements are expected to continue only modestly.'}
- {'action': 'Management expects the paints business to remain around break-even this year, with future capex funded through internal accruals and medium-term margins targeted at 35% to 38% versus competition at roughly 40%+.'}

**Delivered this quarter (executed actions)**

- The company filed and attached the transcript of its earnings call for the unaudited standalone and consolidated results for Q2 and the half year ended September 30, 2026 with BSE and NSE under Regulation 30 and Regulation 46(2)(oa) of the SEBI LODR Regulations, and made the transcript available on its website.
- Net sales increased 21% year on year to INR3,561 crores in the quarter and 21% to INR7,457 crores for the half year, while standalone revenue rose 28% quarter on quarter to INR3,516 crores and 25% for the half year to INR7,301 crores; EBITDA was INR500 crores for the quarter versus INR440 crores a year earlier and INR639 crores in the previous quarter, and INR1,138 crores for the half year, up 2%.
- Half-year grey cement sales rose 19.38% to 11.3 million tons and white cement volumes increased 19% to 10.32 lakh tons, reflecting stronger volume delivery across the business.
- The company commissioned a 0.6 million ton wall putty plant at Nathdwara, taking total white cement and putty capacity to 3.65 million tons.
- The board approved JK Maxx's white cement and paint plant proposal for 75,000 KL at an overall cost of INR130 crores, within the INR600 crores sanctioned limit for the paint business.
- Paint revenue was INR116 crores in the quarter and about INR250 crores in the first half, while RMC and construction chemicals contributed about INR60 crore in the quarter versus INR50 crore in Q1, explaining the gap between segment revenue and total revenue.
- The company said the completed 6 million ton expansion in Central India is now showing through in results, with volume growth driven primarily by that ramp-up and market share gains concentrated in Central India while North India performance was broadly in line with the market.
- Cement prices began improving from mid-September, with average realizations rising by about INR20 per bag across trade and non-trade.
- The company reported a carbon capture ratio of 1.5 and a fuel mix of 55% Indian coal, 13% alternate fuels, and the remainder petcoke.
- Site work has started at the Mahan coal block after all approvals were received, and the company is targeting operational commencement in the first half of FY29.
- The Central plant is relying mainly on local fuel because it is more economical, with imported fuel used only as a small blending component capped at about 10%.
- The commissioned putty plant is helping the white business meet peak demand, with utilization already around 90%, and the Bihar plant is operating at about 50% utilization roughly eight months after commissioning.
- Standalone white cement volumes rose 13%–14% year on year, supported by supplies shifting from Fujairah to India and broader market growth in white cement and putty.
- No unusual maintenance expense was reported during the quarter, with expenses described as routine planned maintenance.
- Advertising costs for the shared Max X brand are being apportioned more specifically across paint, putty, and white, so each business bears a fair share of the expense rather than allocating costs on a top-line basis.

**Previous quarter (Q1FY27) summary, for comparison**

Management said the quarter was marked by strong volume-led growth, but the gains did not fully convert into earnings as margins came under pressure. Combined grey and white cement volumes rose 18% year on year, while standalone net sales increased 23% to INR3,786 crores; however, standalone EBITDA fell to INR639 crores and the margin compressed to 16.9% from 21.9% a year earlier. The company said recent growth was driven mainly by capacity expansion in Central India, including the Bihar grinding unit, and that it gained market share across most of that region while maintaining positions elsewhere. Management stressed that expansion plans remain on schedule, with no intention to delay capacity additions, and pointed to progress on the Bhatinda grinding unit, the Punjab split grinding location and the Rajasthan wall putty expansion. Near term, it expects operating costs in Q2 to rise by about INR150 per ton, mainly due to higher fuel and diesel expenses, partly offset by lower packaging costs. Even with higher debt, management said leverage remained manageable, with net debt to EBITDA at 1.69x.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Cement & building materials

**MGS (management narrative): 8** (previous 7)
- H1FY27 grey cement volumes up 19.38% to 11.3 MT and white cement volumes up 19% to 10.32 lakh tons, driving 21% YoY net sales growth to INR3,561 cr in Q2 and INR7,457 cr in H1
- Completed 6 MT Central India expansion now visibly contributing to market share gains and volume momentum per management
- 0.6 MT wall putty plant at Nathdwara commissioned, taking white/putty capacity to 3.65 MT; utilization already ~90%
- FY27 grey cement volume guidance reaffirmed at 23 MT with potential to approach 24 MT if conditions remain favorable
- Pricing improvement of ~INR20/bag since mid-September across trade and non-trade; sequential realizations in white also improved
- Project pipeline progressing on schedule: Jaisalmer and Bikaner targeted for H1FY28 commissioning; Bathinda by September 2027
- Paints ramping with INR116 cr revenue in the quarter (~INR250 cr H1) and guided to turn EBITDA-positive this fiscal
- Mahan coal block site work started, indicating future structural cost benefits (target operational H1FY29)

**RSS (risks from the call): 5** (previous 5)
- Management guided power & fuel inflation: fuel cost per Kcal to rise from 1.71 toward ~INR2 with INR80–INR100/ton hit in each of the next two quarters
- Pass-through gap acknowledged: another INR10–INR15/bag needed to offset inflation; customer resistance limiting pricing, pressuring near-term margins
- Limited domestic coal linkage for certain plants; reliance on imported US coal/petcoke due to quality/volume constraints in open market
- EBITDA lower QoQ (INR500 cr vs INR639 cr prior quarter) and explicit margin squeeze where costs rose faster than realizations (incl. Fujairah)
- Leverage rising: net debt increased to INR4,571 cr (from INR3,370 cr) and expected to peak near INR6,000 cr; net debt/EBITDA may reach 2.25x–2.35x by end-FY27
- White cement supply disruption at Fujairah (export limits outside GCC) likely to undershoot earlier 8%–10% growth expectations, constraining consolidated white volumes

**BOS (brokers' opinion): 7** (previous 7)
- Both brokers maintain Buy ratings with explicit upside: Axis Direct TP Rs 5,500 vs CMP Rs 4,888 (+13%); Anand Rathi TP Rs 6,078 vs CMP Rs 4,896
- Named, dated capacity catalysts: 7 MTPA North India expansion scheduled H1FY28 (Jaisalmer 4 MTPA clinker + 3 MTPA cement), taking grey capacity to 39.3 MTPA and targeting ~50 MTPA by FY30
- Axis frames a 15% FY26–FY28E volume CAGR from commissioning/ramp-up; Anand Rathi cites market-share gains in Central India from recent additions
- Paints business scale-up as a secondary catalyst: Board-approved Rs 130 Cr, 75,000 KL plant; near-term EBITDA-positive assumption; H1FY27 paint revenue ~Rs 250 Cr (Q2 Rs 1.16bn)
- Cost and sustainability levers identified: captive coal blocks/green power mix (RE share target 75% by FY30e) to reduce fuel-cost volatility, plus selective price hikes/premiumisation
- Cross-broker corroboration on the same thesis elements (capacity ramp, pricing actions, paint/RMC adjacencies) and valuation anchored on forward EV/EBITDA (Axis 15.5x FY28E; AR 17x Sep-28e)

**BRS (brokers' risks): 6** (previous 6)
- Core dependency risk explicitly flagged: Axis calls sustainability of high cement prices the single biggest dependency — if realisations erode, EBITDA/tonne recovery and TP rationale would fail
- Input-cost inflation risk evidenced in Q2FY27 metrics: EBITDA/tonne Rs 849 and per-tonne fuel cost Rs 857; petcoke at $185–$190/MT CFR; Anand Rathi notes per-tonne power & fuel up 15.1% y/y
- Leverage/capex risk: heavy capex lifts debt; Anand Rathi reports net debt-to-EBITDA 1.95x (1.45x earlier) and expects a peak at 2.25–2.35x by end-FY27e; Axis highlights refinancing/interest-coverage pressure if FCF under-delivers
- Execution risk on named projects: delays or higher-than-planned spend on H1FY28 Jaisalmer and brownfield phases (Muddapur, Panna) would undermine returns and extend balance-sheet strain
- Geopolitical/export risk: white cement volumes constrained by Middle East/Iran disruptions, limiting consolidated upside (Anand Rathi)
- Risk salience reflected in estimate/TP cuts: Axis TP cut Rs 6,150 → Rs 5,500; Anand Rathi TP cut Rs 6,818 → Rs 6,078 with EBITDA cuts of (6.2)% FY27e and (8.7)% FY28e

**NPS (news positives): 8** (previous 8)
- Commissioning/expansion: JK Cement (via JK DryChem Industries LLC) inaugurated a new 5,000 m2 construction-chemicals manufacturing facility in RAKEZ, UAE (articles dated 2026-09-03 to 2026-09-07), a company-specific capacity addition and regional expansion into UAE/GCC with plans to export to Africa.
- Strategic renewable energy move: acquisition of a 27.03% stake in Clean Renewable Energy KK 1E (Hero Future Energies SPV) to secure captive solar/wind power for the Muddapur plant; 125.8 MW hybrid (99.4 MW solar, 26.4 MW wind), INR 51.5 million (~US$0.55m) investment (2026-11-20/23) — improves power mix and operational efficiency.
- Brokerage-backed positive coverage in news: Axis Capital upgraded JK Cement to Buy (2026-09-16), citing >10% volume CAGR through FY31 and market share rising to 4.9% by FY29; TP Rs 5,700 — a company-specific positive sentiment reinforcement.
- Operational momentum context: report indicating JK Cement projected market share gains in Q2FY27 with industry volumes +6–7% YoY and realizations +1–2% QoQ (2026-10-07), supporting the growth narrative.

**NNS (news negatives): 9** (previous 10)
- Sector cost headwinds named: 2026-10-07 article highlights near-term margin compression for the cement industry, including JK Cement, due to fuel spikes (imported petcoke +30–35% QoQ), higher packaging costs, and inventory lag pushing pressure into Q3FY27 — implying EBITDA/tonne declines.
- This is a sector-wide, not company-specific, development; no discrete JK Cement incident (missed milestone, dispute, or executive exit) is reported, so the negative is moderate and generic per rubric.
- Across the window, no enforcement actions (CBI/IT/SEBI/ED), fraud/accounting allegations, or major defaults involving JK Cement are reported; no auto-caps triggered.
- Other mildly negative-toned coverage (e.g., investor fatigue/valuation corrections on 2026-10-07) did not clear the −0.2 margin filter and was not company-specific.

## 6. Broker reports (S3 `aiBrokerReport_output/JKCEMENT/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Axis Direct, 2026-10-28** (Q2FY27): Buy; TP 5500 (previous 6150); CMP 4888  [`Main_JKCEMENT_Q2FY27_3063b4a2cae20dc0607cad77.json`]

Thesis: JK Cement is executing an aggressive capacity expansion, adding 7 MTPA to raise grey cement capacity to 39.3 MTPA from 32.3 MTPA, which the report says underpins a projected volume CAGR of 15% over FY26–FY28E. The thesis rests on sustaining pricing discipline and cost optimisation to convert higher volumes into margin expansion, supported by a diversified footprint including white cement, paints and RMC. Valuation is predicated on a premium multiple (15.5x FY28E EV/EBITDA as stated) and the Buy recommendation is a bet on execution of the capacity ramp-up and sustained price realisations.

Catalysts: Ramp-up and commissioning of the 7 MTPA expansion (explicit catalyst).; Completion of Central India greenfield (Jaisalmer) and Eastern expansion contributing incremental capacity (explicit catalyst).; Further cement price increases and successful realisations (explicitly cited as supporting margin recovery).; Development of captive coal blocks reducing fuel cost volatility (explicitly mentioned).; Paint business scale-up including new 75,000 KL plant and Board-approved investments (explicit catalyst).; Operationalisation of Panna Line 2 and other commissioned units improving volumes (explicitly cited).; Ongoing cost-optimisation initiatives sustaining margin improvement (explicitly referenced).

Risks: Sustainability of high cement prices (explicit report headline risk).; Lower realisation and demand in its key market and delay in capacity expansion (explicitly listed key risk).; Higher input costs may impact margins (explicitly listed key risk).; Fuel cost escalation from imported petcoke and rising domestic coal premiums (explicitly discussed).; Temporary leverage increase due to heavy capex and higher net debt (explicitly highlighted in debt/cash section).; Subsidy normalisation and lower fiscal incentives in mature split grinding units (explicitly noted).; If planned price hikes post-inflation do not sustain, EBITDA per tonne recovery may be undermined (explicit concern).

**Anand Rathi, 2026-10-27** (Q2FY27): Buy; TP 6078 (previous 6818); CMP 4896  [`Main_JKCEMENT_Q2FY27_6177325a76efba82267c44a5.json`]

Thesis: JK Cement's Buy call is founded on a strong operational showing in Q2FY27 driven by robust volume growth, capacity ramp-up and market share gains in Central India coupled with ongoing capacity expansion to materially increase grey cement capacity. The analyst view assumes the paints business will turn EBITDA-positive in the near term and that fuel-mix optimisation and selective price hikes will offset elevated fuel costs, supporting margin recovery as new capacity stabilises. The recommendation is conditional on successful execution of expansions and pricing actions; elevated capex and the guided net debt/EBITDA trajectory make the thesis dependent on timely ramp-up and realisation improvement.

Catalysts: Ramp-up of grey cement capacity toward the company's 40/50m tonne target; Market share gains in Central India from recent capacity additions; Paints business turning EBITDA-positive; Successful implementation of price hikes and product premiumisation; Higher share of green power to reduce fuel-cost volatility

Risks: Rise in petcoke/coal/diesel prices increasing per-tonne fuel cost; Demand slowdown in key markets; Geopolitical issues (Middle East / Iran war) impacting white cement export volumes; Elevated capex leading to higher leverage and net debt peaking; Failure to implement sufficient price hikes or premiumisation to offset rising costs

Q1FY27 reports (for TP changes): Axis Direct: Buy TP 6150; Systematix Shares and Stocks (India) Limited: Hold TP 5826

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/JKCEMENT/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-06 [Workplace Accident and Subsequent Worker Protests; +0.0/-0.85]: A fatal accident occurred at the JK Cement plant near Parewar village in Jaisalmer district, where a 28-year-old worker named Govind died from a head injury sustained on site. This incident triggered protests by fellow workers demanding better safety measures and accountability. The protests escalated into violence involving stone-pelting and vandalism of vehicles, leading to police intervention t
- 2026-11-23 [Investment in Renewable Energy for Captive Power; +0.85/-0.05]: J K Cement Ltd. is strategically investing INR 51.5 million (approximately US$553,104) to acquire a 27.03% stake in Clean Renewable Energy KK 1E, a special purpose vehicle of Hero Future Energies. This acquisition establishes a captive power arrangement to secure solar power for J K Cement's Muddapur plant in Karnataka. Clean Renewable Energy KK 1E is developing a 125.8 MW hybrid renewable project
- 2026-11-20 [Acquisition of Stake in Renewable Energy; +0.7/-0.1]: J.K. Cement Ltd. is set to acquire a 27.03% stake in Clean Renewable Energy KK 1E. The transaction value for this acquisition is USD 0.55 million, indicating an investment in renewable energy assets.
- 2026-10-07 [Q2FY27 Performance and Market Share Gains; +0.6/-0.2]: J K Cement, along with other major players, is projected to improve its market share in Q2FY27. The overall cement industry saw 6-7% year-on-year volume growth, and realizations improved by 1-2% quarter-on-quarter due to price increases in August and September.
- 2026-10-07 [Near-term Margin Compression due to High Input Costs; +0.05/-0.9]: The cement industry, including J K Cement, faces significant margin pressure. Rising fuel costs (imported petcoke up 30-35% Q-o-Q, thermal coal, crude) and packaging costs are expected to lead to an appreciable sequential and year-on-year fall in EBITDA per tonne for most companies. The impact of Q2FY27 fuel costs may extend into Q3FY27 due to inventory lags, with margin compression likely to cont
- 2026-10-07 [Investor Sentiment and Valuation Opportunities; +0.3/-0.4]: Investors are experiencing fatigue from holding cement stocks for extended periods without significant returns, leading to recent market corrections. However, these corrections may present more attractive valuations. Key factors for investors to consider include a pan-India market presence, high exposure to infrastructure projects, efficient internal cost optimization (e.g., renewables, WHRS), dom
- 2026-10-07 [Mixed Demand Outlook and Industry Challenges; +0.4/-0.3]: While overall FY27 cement demand is expected to grow 7-8% Y-o-Y, supported by government infrastructure spending and private capex, near-term challenges include tapering rural demand due to erratic monsoon, moderation in Q3 construction activity from festivals and pollution bans in North India. The industry also faces overcapacity, making pricing discipline crucial. Long-term annual volume growth 
- 2026-10-07 [Long-term Strategic Initiatives and Industry Consolidation; +0.7/-0.1]: The long-term outlook for the cement industry is positive, driven by India's economic growth, government infrastructure spending, and policy incentives. Companies are actively investing in renewables, Waste Heat Recovery Systems (WHRS), and alternative fuels to enhance operational efficiencies and reduce costs. Industry consolidation is also ongoing, which is expected to improve pricing discipline
- 2026-09-16 [Analyst Upgrade & Growth Outlook; +0.85/-0.1]: Axis Capital has upgraded J K Cement's rating to 'Buy' from 'Add', citing the company's robust capacity expansion plans and strong volume growth outlook. The brokerage forecasts a compound annual growth rate (CAGR) of over 10% in volumes until FY31, supported by an increasing pan-India market share, projected to reach 4.9% by FY29 from 2.5% in FY20. Axis highlights J K Cement's strong execution tr

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Volume growth** (`sales_volume`, shared; infra / cement): MT sold YoY; vs industry growth. row in B: 19% % (Q2 FY27, ok)
- **Capacity utilisation** (`capacity_utilisation`, shared; infra / cement): %. row in B: 67% % (Q2 FY27, definition_changed)
- **EBITDA per tonne** (`ebitda_per_tonne`, shared; infra / cement): Rs/t vs the previous year and the company's target. row in B: 852 Rs/t (Q2 FY27, ok)
- **Realisation and cost per tonne** (`realisation_cost_per_tonne`, shared; infra / cement): price per tonne; power and fuel cost per tonne. row in B: 4,963 Rs/t (Q2 FY27, ok)
- **Capacity additions** (`capacity_additions`, shared; infra / cement): MTPA added vs plan; acquisitions integrated. row in B: 6 lakh MT MT (Q2 FY27, ok)
- **Net debt** (`net_debt`, shared; infra / cement): net debt trend through the capex cycle. row in B: 4,571 Rs cr (30 Sep 2026, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

