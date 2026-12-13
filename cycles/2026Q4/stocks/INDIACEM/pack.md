# INDIACEM: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**The India Cements Limited**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/INDIACEM/`.

- **infra** (SCTR_0005): universe; sub-sector **cement** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/INDIACEM.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: INDIACEM
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (consolidated after inter-company elimination)", doc_date: 2026-10-17}
  - {path: "cycles/2026Q4/stocks/INDIACEM/concall/Q2FY27/OverallSummary_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.txt", kind: concall_summary, period: "Q2 FY27 (parent UltraTech call; see flags)", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/INDIACEM/concall/Q2FY27/Pos_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json", kind: concall_summary, period: "Q2 FY27 (parent UltraTech call; see flags)", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/INDIACEM/concall/Q2FY27/Neg_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json", kind: concall_summary, period: "Q2 FY27 (parent UltraTech call; see flags)", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/INDIACEM/concall/Q2FY27/Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json", kind: concall_summary, period: "Q2 FY27 (parent UltraTech call; see flags)", doc_date: 2026-10-27}
business_type: commodity_converter
template_fit: fits
template_fit_reason: "India Cements is cement only in the deck. The concall covers the parent UltraTech group (wires and cables, UBS network, group capacity); those are excluded from this profile and listed on a separate line."
template_fit_source: "deck p.2, p.5, p.7; concall Pos and Plan"
segments:
  - {name: "Cement (India Cements: Sankar Nagar, Sankari, Chilamkur, Dalavoi, Yerraguntla, Vishnupuram, Malkapur, Banswara, Chennai)", what_it_does: "Domestic cement. Q2 FY27 volume 2.83 Mt (+16.2% YoY); net realisation Rs 3,798/t; operating EBITDA Rs 510/t. The deck labels volume MTPA, but the figures are for the quarter (Rs 144 cr / 2.83 Mt = Rs 509/t, d)", share: "no segment split in deck; cement is the only business shown", base: "Q2 FY27 standalone-style consolidated (after inter-company elimination)", source: "deck p.5, p.9, p.17"}
  - {name: "Cement capacity expansion (within cement)", what_it_does: "14.45 Mtpa (FY25) to 17.55 Mtpa (FY28), +3.10 Mtpa: Dalavoi +0.40, Banswara +0.90, Chennai +1.80. Deck p.6 gives 2.8 Mtpa expansion", share: "not_in_document (capacity, not revenue)", base: "Mtpa capacity", source: "deck p.7 (roadmap table), deck p.6"}
  - {name: "Plant upgrades (within cement): 4/5-stage to 6-stage preheaters, cooler upgrades, process optimisation", what_it_does: "Rs 2,000 cr investment approved; about Rs 1,728 cr committed to Sep-26; upgrades continue in Q3 and Q4; shutdown effects in Q2 cost lines", share: "not_in_document", base: "investment, Rs cr", source: "deck p.6; deck p.16 (shutdown note in other costs)"}
  - {name: "Captive power: renewable energy (263 MW per deck) and waste heat recovery (24 MW WHRS)", what_it_does: "Renewable power rose to 24.7% of power mix (from 7.1%) at Rs 4.86/kWh; WHRS 6.6% (from 5.9%) at Rs 0.03/kWh; captive thermal fell to 5.6% (from 23.8%)", share: "power mix, not revenue: RE + WHRS 31.3% of Q2 FY27 power (d) 24.7 + 6.6", base: "Q2 FY27 power mix (kWh)", source: "deck p.6, p.13, p.21"}
  - {name: "UltraTech Cement Ltd (parent; India Cements is its subsidiary). Not India Cements: Ultravolt wires and cables; UBS retail network (about 6,500 stores); parent cement capacity 204.7 Mt", what_it_does: "Named in the concall only. These are parent businesses and figures; they are kept off this profile's numbers. Ultravolt: production and sales started, customer response described as strong, board-approved capex beyond Rs 1,800 cr not in place", share: "not India Cements (parent group)", base: "parent group, not India Cements", source: "deck p.2 (subsidiary of UltraTech); concall Pos (Ultravolt, UBS, capacity) and Plan (Ultravolt capex)"}
company_leads_with:
  - {fact: "PAT Rs 39 cr vs Rs 9 cr a year ago (+333%, d: 39 / 9 = 4.33); PAT before exceptional items Rs 39 cr vs Rs 15 cr (+160%); tax Rs 13 cr vs Rs -4 cr", period: "Q2 FY27 vs Q2 FY26", base: "consolidated after inter-company elimination", source: "deck p.10, p.18"}
  - {fact: "Renewable power 24.7% of power mix vs 7.1% (+248%, d: 24.7 / 7.1 = 3.48); captive thermal 5.6% vs 23.8% (-76%, d); power cost Rs 527/t vs Rs 615/t (-14%) YoY", period: "Q2 FY27 vs Q2 FY26", base: "India Cements", source: "deck p.13, p.11"}
  - {fact: "Operating EBITDA Rs 144 cr, +78% YoY (from Rs 81 cr) (d); operating EBITDA Rs 510/t, +Rs 177/t YoY. Reported EBITDA Rs 148 cr, +34% YoY, held back by other income falling to Rs 4 cr from Rs 29 cr (-86%, d)", period: "Q2 FY27", base: "consolidated after inter-company elimination", source: "deck p.5, p.17"}
  - {fact: "Packing cost Rs 241/t vs Rs 176/t, +37% YoY and -6% QoQ; driver given: increase in raw material cost", period: "Q2 FY27", base: "India Cements", source: "deck p.15"}
  - {fact: "Net debt Rs 1,591 cr at 30-Sep-26, up Rs 320 cr from Rs 1,271 cr at Mar-26 (+25%, d); deck gives no leverage ratio", period: "Sep-26", base: "consolidated", source: "deck p.19"}
  - {fact: "Other costs Rs 582/t, -Rs 116/t (-17%) YoY, from brand transition in marketing and operating leverage", period: "Q2 FY27", base: "India Cements", source: "deck p.16"}
  - {fact: "Volume 2.83 Mt, +16.2% YoY (about +0.40 Mt, d); net realisation Rs 3,798/t, +1.0% YoY (d) and -1.3% QoQ", period: "Q2 FY27", base: "India Cements domestic", source: "deck p.5, p.9"}
  - {fact: "Fuel cost Rs 1,143/t, +Rs 139/t (+14%) YoY and +9% QoQ; the largest cost increase; fuel is 34% of total costs per tonne", period: "Q2 FY27", base: "India Cements", source: "deck p.12, p.11"}
memory_draft_check: []
kpis:
  - {id: domestic_volume, name_in_document: "Domestic cement volume (labelled MTPA; quarterly figure)", unit: "Mt", disclosed: yes, where: "deck p.5", kind: own, latest: {value: 2.83, period: "Q2 FY27 (+16.2% YoY)", base: "India Cements domestic", source: "deck p.5"}}
  - {id: net_realisation, name_in_document: "Sales realisation net of logistics cost (domestic)", unit: "Rs/t", disclosed: yes, where: "deck p.9", kind: own, latest: {value: 3798, period: "Q2 FY27 (Q2 FY26: 3,761; QoQ comparator labelled Q1FY26 in deck)", base: "India Cements domestic", source: "deck p.9"}}
  - {id: operating_ebitda_per_t, name_in_document: "Operating EBITDA/t", unit: "Rs/t", disclosed: yes, where: "deck p.5", kind: own, latest: {value: 510, period: "Q2 FY27 (+Rs 177/t YoY)", base: "India Cements", source: "deck p.5"}}
  - {id: ebitda, name_in_document: "EBITDA", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.17", kind: own, latest: {value: 148, period: "Q2 FY27 (Q2 FY26: 110; Q1 FY27: 159)", base: "consolidated", source: "deck p.17"}}
  - {id: pat_before_exceptional, name_in_document: "PAT (before exceptional items)", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.18", kind: own, latest: {value: 39, period: "Q2 FY27 (Q2 FY26: 15; Q1 FY27: 52)", base: "consolidated", source: "deck p.18"}}
  - {id: raw_material_per_t, name_in_document: "Raw material cost", unit: "Rs/t", disclosed: yes, where: "deck p.14, p.11", kind: own, latest: {value: 890, period: "Q2 FY27 (-6% YoY, +0.3% QoQ)", base: "India Cements", source: "deck p.14"}}
  - {id: fuel_per_t, name_in_document: "Fuel cost", unit: "Rs/t", disclosed: yes, where: "deck p.12, p.11", kind: own, latest: {value: 1143, period: "Q2 FY27 (+14% YoY)", base: "India Cements", source: "deck p.12"}}
  - {id: power_per_t, name_in_document: "Power cost", unit: "Rs/t", disclosed: yes, where: "deck p.13, p.11", kind: own, latest: {value: 527, period: "Q2 FY27 (Q2 FY26: 615)", base: "India Cements", source: "deck p.13"}}
  - {id: renewable_power_share, name_in_document: "Renewable energy share of power mix", unit: "%", disclosed: yes, where: "deck p.13, p.21", kind: own, latest: {value: 24.7, period: "Q2 FY27 (Q2 FY26: 7.1)", base: "India Cements", source: "deck p.13"}}
  - {id: clinker_conversion, name_in_document: "Clinker conversion", unit: "x", disclosed: yes, where: "deck p.21", kind: own, latest: {value: 1.55, period: "Q2 FY27 (Q2 FY26: 1.45)", base: "India Cements", source: "deck p.21 (label order read from chart text; not fully certain)"}}
  - {id: net_debt, name_in_document: "Net debt", unit: "Rs cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 1591, period: "30-Sep-26 (Mar-26: 1,271)", base: "consolidated", source: "deck p.19"}}
  - {id: installed_capacity, name_in_document: "Cement capacity", unit: "Mtpa", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 14.45, period: "FY25 (target 17.55 by FY28)", base: "India Cements plants", source: "deck p.7"}}
guidance:
  - {item: "EBITDA per tonne, India Cements: exit-March 2028 target", status: given, value: "Rs 1,400/t (reaffirmed)", base: "India Cements target, stated by management on the UltraTech (parent) call", perimeter: "India Cements (named in concall)", source: "concall: Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (EBITDA/t target bullet); concall: Pos_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (March 2028 target)"}
  - {item: "Kiln shutdowns and upgrades at India Cements (WHRS coolers, higher preheater): Jan-Mar 2028 quarter strong", status: given, value: "significant cost improvement; no figure", perimeter: "India Cements", source: "concall: Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (kiln shutdown bullet)"}
  - {item: "Capacity by FY28", status: given, value: "17.55 Mtpa (from 14.45 Mtpa)", perimeter: "India Cements plants", source: "deck p.7 (deck p.6 says 2.8 Mtpa expansion)"}
  - {item: "Green power (RE + WHRS) share of power, FY29", status: given, value: "from 6% to 80% by FY29", perimeter: "India Cements", source: "deck p.22 (ESG roadmap)"}
  - {item: "Cement prices and EBITDA per tonne over next two quarters (India Cements)", status: not_in_this_document, value: null, parent_value: "EBITDA/t higher YoY in next two quarters; Q3 run-rate materially better; no India Cements figure", kind: parent, base: "UltraTech (parent call)", perimeter: "perimeter not stated (concall is the parent call)", source: "concall: Pos_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (pricing bullet); concall: Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (EBITDA/t bullet)"}
  - {item: "Fuel cost outlook (India Cements)", status: not_in_this_document, value: null, parent_value: "about Rs 2.2 per kcal in Q3 and Q4 (from 2.1 to 2.2)", kind: parent, base: "UltraTech (parent call)", perimeter: "perimeter not stated (concall is the parent call); India Cements own Q2 FY27 fuel rate is in the deck chart, p.12", source: "concall: Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (fuel bullet); deck p.12"}
  - {item: "Net debt / EBITDA below 1x by March (India Cements)", status: not_in_this_document, value: null, parent_value: "below 1x by March", kind: parent, base: "UltraTech (parent call)", perimeter: "perimeter not stated; concall is the parent call (India Cements deck figures give about 2.6x, d: 1,591 / (307 x 2) = 2.59; see flags)", source: "concall: Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (leverage bullet)"}
  - {item: "India Cements capex FY27 (own)", status: not_in_this_document, value: null, parent_value: "about Rs 10,000 cr full year", kind: parent, base: "UltraTech group (parent call), not India Cements", perimeter: "parent group (concall), not India Cements", source: "deck (whole); concall: OverallSummary_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.txt gives the parent figure only"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, runbook step R7, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [ev_per_tonne]
  not_used:
    - "pe_ltm alone (flatters at a margin peak; earnings are still recovering from a loss-making base)"
    - "pe_on_5y_avg_eps (mean FY22-26 EPS is not positive, so the metric is not_meaningful)"
  reason: "Cement is a spread on fuel, power and freight per tonne, so EV/EBITDA on a normalised EBITDA per tonne and EV per tonne of the disclosed capacity (deck p.7) fit; India Cements is in a recovery plan, so a trailing figure alone misreads it."
  follows: "differs from infra/cement note section 4: ev_ebitda_ttm is not_meaningful in the workbook (FY26 EBITDA is not positive) and the 5-year EPS cross-check is not_meaningful, so only EV per tonne remains as the cross-check"
  needs_input:
    - "ev_ebitda_ttm: status not_meaningful in valuation_metrics.csv (FY26 fallback EBITDA not positive); rebuild TTM from four consecutive quarters (screener quarterly.csv) or from deck Q1 and Q2 FY27 plus H2 FY26"
    - "ev_per_tonne: capacity is in valuation_inputs (deck p.7); metric not yet computed by code"
    - "net debt date: valuation_metrics.csv uses 31-Mar-26 net debt; deck p.19 gives 30-Sep-26 net debt (use the deck figure, per the manager's rule)"
    - "share count and stake held by UltraTech: not in pack"
    - "concall summaries are the parent's (UltraTech): India Cements guidance items on pricing, fuel, leverage and capex are not in this document"
valuation_inputs:
  - {fact: "Net debt Rs 1,591 cr (Mar-26: Rs 1,271 cr); shareholders' fund incl. minority Rs 10,189 cr; deferred tax liability Rs 617 cr; net working capital Rs 128 cr; non-current investments Rs 94 cr", balance_sheet_date: "30-Sep-26 (Mar-26 comparative)", base: "consolidated after inter-company elimination", source: "deck p.19"}
  - {fact: "Net fixed assets incl. assets held for sale Rs 12,175 cr, which include revaluation reserves of Rs 5,294 cr (deck footnote)", balance_sheet_date: "30-Sep-26", base: "consolidated", source: "deck p.19 (footnote ^)"}
  - {fact: "Q2 FY27 P&L: revenue Rs 1,142 cr (Q2 FY26: 1,117); operating EBITDA Rs 144 cr (81); other income Rs 4 cr (29); EBITDA Rs 148 cr (110); finance cost Rs 24 cr (25); D&A Rs 72 cr (74); tax Rs 13 cr (-4); PAT before exceptional Rs 39 cr (15); PAT Rs 39 cr (9)", base: "consolidated", source: "deck p.17, p.18"}
  - {fact: "H1 FY27 (d): EBITDA Rs 307 cr (Q1 159 + Q2 148); PAT before exceptional Rs 91 cr (52 + 39)", base: "consolidated", source: "deck p.10 (d)"}
  - {fact: "Upgrade programme: Rs 2,000 cr investment approved; about Rs 1,728 cr committed to Sep-26; cement capacity 14.45 Mtpa to 17.55 Mtpa by FY28 (new 3.10 Mtpa per roadmap)", base: "India Cements", source: "deck p.6, p.7"}
  - {fact: "Tamil Nadu levy related to India Cements already booked; management expects no reversal or relief; amount not in pack", base: "India Cements (stated on the UltraTech parent call)", source: "concall: Neg_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (one-time cost bullet)"}
  - {fact: "Ownership: subsidiary of UltraTech Cement Ltd; stake percentage not in pack. Share count and market cap: not in pack", source: "deck p.2; gap"}
break_signals:
  - {signal: "Reported PAT before exceptional Rs 39 cr vs Rs 52 cr in Q1 FY27 (-25% QoQ)", source: "deck p.10"}
  - {signal: "EBITDA Rs 148 cr vs Rs 159 cr in Q1 FY27 (-7% QoQ), with other income at Rs 4 cr", source: "deck p.10, p.17"}
  - {signal: "Fuel cost Rs 1,143/t, +9% QoQ and +14% YoY (India Cements); the UltraTech (parent) call says parent fuel stays near Rs 2.2/kcal in Q3 and Q4", source: "deck p.12; concall: Plan_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (fuel bullet; parent's)"}
  - {signal: "Net debt up Rs 320 cr in six months to Rs 1,591 cr", source: "deck p.19"}
  - {signal: "Logistics cost in the P&L fell to Rs 40 cr from Rs 198 cr while revenue rose 2%; reason not given", source: "deck p.17"}
  - {signal: "Monsoon disruption: East utilisation about 60% and prices down; this is from the UltraTech (parent) call and is not India Cements' figure (kind: parent)", source: "concall: Neg_INDIACEM_Q2FY27_6ae16e9261c4c8ff4ba32a8d.json (monsoon bullet)"}
web_facts: []
flags:
  - {type: perimeter, detail: "pack is the parent's: the four concall summaries are UltraTech (parent) group calls, not India Cements (e.g. volume +13.8% concall vs +16.2% deck p.5; capacity 204.7 Mt concall vs 14.45 Mtpa deck p.7); parent figures are kept off this profile's numbers."}
```

## B. KPI values for INDIACEM (`cycles/2026Q4/data/kpi/kpi_values.csv`, 41 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1142 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 144 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 13 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 4 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 24 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 72 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 52 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 39 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 1.25 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 4.3032 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 1304.8 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 111.21 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 133.441 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 74.9999 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| domestic_volume |  | Q2 FY27 | 2.83 |  |  |  | MTPA | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-17 | extract | definition_changed | Printed in MTPA (quarterly volume, deck label); 16.2% YoY on same page |
| net_realisation |  | Q2 FY27 | 3,798 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-17 | extract | ok | Net of GST, discounts and logistics; Q2 FY26 3,761 printed; QoQ comparator 3,847 labelled Q1FY26 in deck (1.3% decrease implies Q1 FY27), no |
| operating_ebitda_per_t |  | Q2 FY27 | 510 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-17 | extract | ok | Rs 177/t YoY on same page |
| ebitda |  | Q2 FY27 | 148 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10-17 | extract | ok | Total EBITDA incl. other income 4 (operating EBITDA 144); Q2 FY26 110 printed |
| pat_before_exceptional |  | Q2 FY27 | 39 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10-17 | extract | ok | PAT before exceptional items; Q2 FY26 15 printed |
| raw_material_per_t |  | Q2 FY27 | 890 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.14 | 2026-10-17 | extract | ok | Q2 FY26 945 and Q1 FY27 887 on same page |
| fuel_per_t |  | Q2 FY27 | 1,143 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-17 | extract | ok | Q2 FY26 1,004 printed on same page |
| power_per_t |  | Q2 FY27 | 527 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-17 | extract | ok | Q2 FY26 615 printed on same page |
| renewable_power_share |  | Q2 FY27 | 24.7% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-17 | extract | ok | Renewable energy share of power mix; Q2 FY26 7.1% printed on same page |
| clinker_conversion |  | Q2 FY27 | 1.55 |  |  |  | x | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-17 | extract | ok | Q2 FY26 1.45x printed on same page |
| net_debt | yes | 30-Sep-26 | 1,591 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Oct_2026.txt: p.19 | 2026-10-17 | extract | ok | Mar-26 1,271 printed on same page |
| installed_capacity |  | FY25 | 14.45 |  |  |  | Mtpa | India Cements plants | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-17 | extract | ok | FY25 capacity 14.45 MTPA; FY28 17.55 MTPA on same page |
| sales_volume | yes | Q2 FY27 | 16.2% |  |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-17 | extract | ok | Domestic cement volume growth YoY (growth, not the volume level in domestic_volume) |
| capacity_utilisation | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-10-17 | extract | not_disclosed | Searched deck; no utilisation figure printed. Concall utilisation figures are UltraTech's and not used |
| ebitda_per_tonne | yes | Q2 FY27 | 510 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-17 | extract | ok | Same item as profile kpi operating_ebitda_per_t; Rs 177/t YoY on same page |
| realisation_cost_per_tonne | yes | Q2 FY27 | 3,798 |  |  |  | Rs/t | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-17 | extract | ok | Net realisation per tonne; power 527 Rs/t (p.13) and fuel 1,143 Rs/t (p.12) also printed |
| capacity_additions | yes | FY28 (plan) | 3.10 |  |  |  | MTPA | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-17 | extract | definition_changed | Planned new capacity FY25 to FY28 (not Q2 additions); deck p.6 says expansion of 2.8 Mtpa |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_ebitda_per_tonne_india_cements_exit_marc | not given |  |  | 2026-10-27 | not_disclosed | Only in concall files, which are UltraTech's call; not used. Deck prints no March 2028 EBITDA per tonne target |
| guidance_kiln_shutdowns_and_upgrades_at_india_cem | Upgradation Projects started across Plants and expected to be continued in Q3 and Q4 | Q3 and Q4 FY27 | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-17 | ok | Deck statement; the Jan-Mar 2028 strength is only in the concall (UltraTech call), not used |
| guidance_capacity_by_fy28 | 17.55 MTPA | FY28 | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-17 | ok | Deck p.6 says expansion of 2.8 Mtpa; p.7 table gives 3.10 MTPA new capacity to 17.55 (deck p.7 number used) |
| guidance_green_power_re_whrs_share_of_power_fy29 | from 6% to 80% by FY29 (Green Power RE+WHRS) | FY29 | screener/Q2FY27/ppt_Oct_2026.txt: p.22 | 2026-10-17 | ok | Deck ESG roadmap |
| guidance_cement_prices_and_ebitda_per_tonne_over_ | not given |  |  | 2026-10-27 | not_disclosed | Only in concall files (UltraTech's call); not used. Deck gives no price or EBITDA/t outlook |
| guidance_fuel_cost | not given |  |  | 2026-10-27 | not_disclosed | Fuel outlook only in concall files (UltraTech's call); not used. Deck gives no forward fuel cost |
| guidance_net_debt_ebitda_below_1x_by_march | not given |  |  | 2026-10-27 | not_disclosed | Only in concall Plan file (UltraTech's call); not used |
| guidance_capex_fy27 | not given |  |  | 2026-10-27 | not_disclosed | Only in concall files (UltraTech group capex); not used |
| guidance_india_cements_capex_fy27_own | Rs. 2,000 Cr investment approved; ~Rs. 1,728 Cr committed till September 2026 (upgrade programme) | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-17 | ok | Deck investment figures for the upgrade programme, not specific to FY27; no FY27 India Cements capex figure printed |

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['ev_per_tonne']; not used: ['pe_ltm alone (flatters at a margin peak; earnings are still recovering from a loss-making base)', 'pe_on_5y_avg_eps (mean FY22-26 EPS is not positive, so the metric is not_meaningful)']
- reason: Cement is a spread on fuel, power and freight per tonne, so EV/EBITDA on a normalised EBITDA per tonne and EV per tonne of the disclosed capacity (deck p.7) fit; India Cements is in a recovery plan, so a trailing figure alone misreads it.; follows: differs from infra/cement note section 4: ev_ebitda_ttm is not_meaningful in the workbook (FY26 EBITDA is not positive) and the 5-year EPS cross-check is not_meaningful, so only EV per tonne remains as the cross-check; needs input: ['ev_ebitda_ttm: status not_meaningful in valuation_metrics.csv (FY26 fallback EBITDA not positive); rebuild TTM from four consecutive quarters (screener quarterly.csv) or from deck Q1 and Q2 FY27 plus H2 FY26', 'ev_per_tonne: capacity is in valuation_inputs (deck p.7); metric not yet computed by code', "net debt date: valuation_metrics.csv uses 31-Mar-26 net debt; deck p.19 gives 30-Sep-26 net debt (use the deck figure, per the manager's rule)", 'share count and stake held by UltraTech: not in pack', "concall summaries are the parent's (UltraTech): India Cements guidance items on pricing, fuel, leverage and capex are not in this document"]

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 9750.9 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 1186.4 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 111.21 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | -51.8 | Rs cr | not_meaningful | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 | EBITDA <= 0 |
| ev_cr | 10937.3 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm |  | x | not_meaningful | FY26 (fallback: no 4 consecutive quarters) | derived | 2026-12-02 | EBITDA <= 0 |
| pe_ltm | 73.0729 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps |  | x | not_meaningful |  | stock_master.csv eps_fy22_26 |  | mean of FY22-26 EPS <= 0 |
| ltm_vs_5y_avg_eps |  | x | not_meaningful |  | stock_master.csv eps_fy22_26 |  | mean of FY22-26 EPS <= 0 |
| pb | 0.9631 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 9,751 cr; rank (trading universe) 598; GICS Construction Materials; last results 2026-10-17.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,858 cr | 260 cr | 5.4 | 78 cr | 2.53 | 1.3 | 0.52 | 439 cr | 271 cr |
| 2023 | 5,608 cr | -474 cr | -8.5 | -127 cr | -1.89 | -2.2 | 0.51 | -19 cr | -77 cr |
| 2024 | 4,998 cr | -136 cr | -2.7 | -231 cr | -8.43 | -4.1 | 0.47 | 344 cr | 217 cr |
| 2025 | 4,149 cr | -95 cr | -2.3 | -124 cr | -13.74 | -1.6 | 0.11 | -256 cr | -319 cr |
| 2026 | 4,485 cr | -52 cr | -1.2 | -67 cr | 0.08 | -0.7 | 0.13 | -27 cr | -249 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 133 cr; 1y / 3y TTM NI CAGR 280.195 / 35.922; quality comment: valid data
- Net debt Rs 1,186 cr at 31-Mar-26 (total debt 1,305 - cash 118, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 111 cr at 30-Sep-26; gross debt FY21 3,043, FY22 3,091, FY23 2,945, FY24 2,618, FY25 1,165, FY26 1,305. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 0.96; P/E 73.1; fwd P/E 1y / 2y  / 
- P/E on 5y avg EPS: blank (a year missing or the 5-year mean EPS <= 0; EPS FY22-26 [2.53, -1.89, -8.43, -13.74, 0.08]; rebal_data_bank 04-Dec-26)
- Estimates: FY1 revenue growth 21.201; FY1 / FY2 EPS growth  / 
- Price: close 314.65; change 1m / 3m / 6m / 1y 0.8% / -12.6% / -17.9% / -19.9%; distance from 52-week high -35.2%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 9.20% (-0.20 pp), FII 3.42% (0.02 pp), pledged n/a%
- Street: 3 recommendations, buy ratio 0.666666666666667 (3m ago 0.25)
- Quant percentiles: quality 12.6285, STG 32.4281, LTG 0, value 80.4985, RS 1y 20.625, momentum 18.546; bottom-quintile: quality [cutoff: 0.98185, got: 0.7719], ltg [cutoff: 0.638753, got: 0.444997], rs1yr [cutoff: 0.7344, got: 0.686], momentum [cutoff: 0.70165, got: 0.6281], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1514 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 8.3463 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 9.2002 | >= 2.5 |
| default probability (SDP) | 0.0961 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):    roe [cutoff: 5.52644, got: -0.6248],  fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  quality_score [cutoff: 0.98185, got: 0.7719], ltg_score [cutoff: 0.638753, got: 0.444997], rs1yr_score [cutoff: 0.7344, got: 0.686], momentum_score [cutoff: 0.70165, got: 0.6281], .
Liquidity: avg Rs 66.0445 cr/day; % days 100; one-mil % 0.1514; max 8.3463.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/INDIACEM/quarterly.csv` <- https://www.screener.in/company/INDIACEM/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 3 of 8** Dec 2024: screener 119 vs workbook 139.05; Mar 2025: screener 18 vs workbook 20.14; Mar 2026: screener 60 vs workbook 70.44

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1022.0 | -19.0 | -163.0 | -16.0 | -64.0 | -355.0 | -339.0 | -10.94 |
| Dec 2024 | 940.0 | -16.0 | -190.0 | -20.0 | 396.0 | 77.0 | 119.0 | 3.95 |
| Mar 2025 | 1198.0 | -3.0 | -2.0 | -0.2 | 110.0 | -5.0 | 18.0 | 0.47 |
| Jun 2025 | 1025.0 | -0.0 | 83.0 | 8.0 | -115.0 | -132.0 | -133.0 | -4.29 |
| Sep 2025 | 1117.0 | 9.0 | 81.0 | 7.0 | 23.0 | 4.0 | 9.0 | 0.28 |
| Dec 2025 | 1114.0 | 19.0 | 79.0 | 7.0 | 15.0 | -5.0 | -3.0 | -0.09 |
| Mar 2026 | 1229.0 | 3.0 | 153.0 | 12.0 | 15.0 | 69.0 | 60.0 | 1.92 |
| Jun 2026 | 1019.0 | -1.0 | 156.0 | 15.0 | -22.0 | 36.0 | 27.0 | 0.87 |
| Sep 2026 | 1142.0 | 2.0 | 144.0 | 13.0 | 4.0 | 52.0 | 39.0 | 1.25 |

## 3. Return since the last rebalance

- infra: -8.6% (2026-09-16 -> 2026-12-03); vs benchmark -15.3 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/INDIACEM/Q2FY27/`)

Call: 2026-10-27; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87107.pdf

**Summary**

Management’s message was that strong volume growth and improving pricing are beginning to translate into better operating performance, even as fuel inflation and ongoing expansion spending kept near-term costs elevated. Cement volumes rose 13.8% year on year, ahead of management’s estimate of roughly 10% industry demand growth, while capacity utilization improved to 71% from 66% last year. Pricing also firmed through the quarter, with trade prices exiting September above the Q1 average and spot realizations running about 5% above the Q2 average, supporting margin improvement. Management emphasized that operating leverage is improving as fixed costs per ton fell 6% despite new capacity additions, and that the South remained the standout region, with fully sold-out capacity and 15% to 20% volume growth. At the same time, higher pet coke costs lifted energy expense and the company noted fuel could stay around INR 2.2 per kcal over the next two quarters. Looking ahead, management expects further pricing improvement, clearer fixed-cost benefits next quarter, net debt below 1x EBITDA by March, and full-year capex of about INR 10,000 crores.

**Positives**

- **Pricing Strength and Margin Recovery**: The company reported a clear improvement in cement pricing after a softer August, with trade prices rising meaningfully in the second half of September and remaining elevated into October. Exit prices were above the Q1 average, the Q3 run-rate was described as materially better, and management expects further price improvement in the coming months. This firmer pricing backdrop is already supporting earnings, with realizations improving, EBITDA per ton expected to stay higher year over year in the next two quarters, and pricing increasingly becoming the main driver of margin expansion as the market absorbs prior capacity additions.
- **Strong Volume Growth and Market Share Gains**: UltraTech continued to outperform industry demand, with volumes growing 13.8% year on year versus estimated industry growth of about 10%, indicating ongoing market share gains and a larger market presence. Growth was broad-based across regions, especially in the North and South, and management noted that sales could have been even higher if more capacity had been available. The company’s trade mix remained stable, showing that housing and retail demand are intact, while continued volume momentum is expected to carry forward as demand improves seasonally and through new capacity additions.
- **Capacity Expansion and Execution of Growth Strategy**: The company made substantial progress on its growth program by commissioning 4.6 million tons of cement capacity in September, lifting domestic cement capacity to 204.7 million tons. It remains on track to reach 240 million tons as planned, while a newly commissioned greenfield plant in the South and debottlenecking at other units support the next phase of expansion. Management also highlighted that demand conditions and pricing are improving in key markets, providing a favorable setup for the incremental capacity to translate into future growth.
- **Operating Leverage and Cost Efficiency Gains**: UltraTech improved profitability through operating leverage, with fixed costs per ton falling 6% year on year even after adding new capacity, as absolute fixed costs rose only 4% against 13.8% volume growth. The company also reported better operating performance despite inflationary pressure, aided by higher utilization, efficiency gains, and stable to higher realizations. Looking ahead, management expects further benefits from scale, price increases, and fixed-cost absorption, which should continue to support margin improvement.
- **Regional Momentum in the South and Recovery in the East**: The South emerged as the strongest regional market, with robust demand, improving prices, strong capacity utilization, and volumes growing 15% to 20% on a large installed base. Southern capacities were described as fully sold out, and management sees continued support from housing, the auto sector, data centers, and metro construction. In the East, prices weakened temporarily due to monsoon disruption but recovered with catch-up increases from early October, while future project activity and improving utilization should support a more constructive medium-term trend.
- **Favorable Demand Outlook Through 2029**: Management remains highly constructive on cement demand over the medium term, expecting very strong consumption momentum through March 2029. The outlook is supported by urban housing, private sector capex, data centers, semiconductor investment, metro extensions, highways, and a large project pipeline worth roughly INR 13.4 lakh crores. Industry growth has already been solid in the first half of the year, and management expects demand to strengthen further from November onward as seasonal disruptions fade.
- **Distribution Expansion and UBS Network Scaling**: UltraTech continues to strengthen its route-to-market capabilities through the UBS network, which now routes more than a quarter of trade sales and has expanded to about 6,500 stores. Management is targeting 10,000 stores over the next three years, indicating continued investment in reach and sales penetration. This widening distribution base should deepen customer access, support trade sales growth, and strengthen the company’s competitive position over time.
- **New Wires and Cables Business Gaining Traction**: The Ultravolt wires and cables business is showing early but encouraging momentum, with production and sales already underway and customer response described as phenomenal. The company has built a broad channel base, established supply-chain and warehouse infrastructure, and expanded distribution reach significantly across the country. Management is now planning to scale the business faster than originally intended, while differentiating the offering through unique products and market-parity pricing rather than discounting.
- **Sustainability and Lower-Cost Power Progress**: UltraTech made further progress on sustainability and energy efficiency by adding 116 MW of renewable power and 10 MW of waste heat recovery during the quarter. The share of power needs met from non-fossil sources rose to 47%, and thermal substitution advanced to about 7.2% through AFR systems at two plants. These initiatives not only strengthen the company’s environmental profile but also support long-term cost competitiveness and operational resilience.
- **Long-Term Margin and Expansion Ambition**: Management reiterated confidence in long-term value creation, including the March 2028 EBITDA per ton target for India Cements and the broader plan to grow beyond 240 million tons of cement capacity through organic expansion. Cost programs, AI-driven efficiency work, and planned upgrades at India Cements are expected to support future margin improvement, while management believes the current pricing and demand environment is conducive to earnings growth. The overall strategy remains disciplined and growth-oriented, with a clear emphasis on execution and medium-term scale benefits.

**Negatives**

- **Fuel and Energy Cost Inflation from West Asia and Coal/Diesel Tightness**: The quarter was hurt by a sharp rise in fuel and logistics costs tied to the West Asia conflict, which pushed pet coke prices to about $180 per ton and lifted fuel costs from roughly INR 45 to INR 51.5 per bag, with some estimates implying a further INR 10 to INR 20 per bag increase if current spot levels persist. Coal availability is also tight because domestic supply is being prioritized for power plants, while industrial diesel prices are at all-time highs and continue to raise mining, transport, and raw material costs. Management expects these pressures to continue into the second half, with only partial near-term cushioning from inventory and a reduced pet coke mix, and also flagged indirect risks from sustained inflation, tighter monetary conditions, and reduced fiscal flexibility if elevated fuel prices continue.
- **Monsoon-Driven Regional Demand and Utilization Disruption**: Weather-related disruption was a clear negative in the quarter, especially in the East where prolonged and torrential monsoons, flooding, and local heavy spells reduced construction activity, pushed down both volumes and prices, and kept capacity utilization around 60%. The broader operating backdrop was also affected by a weak monsoon that disrupted normal seasonal patterns and weighed on activity in some regions, even if other parts of the country were less affected. Management indicated that weak monsoons can also hurt rural incomes and housing demand with a lag, creating a potential follow-on risk beyond the immediate quarter.
- **Persistently Elevated Cost Pressure Despite Pricing Improvement**: Although prices improved later in the quarter, the company still faced material cost pressure from higher fuel and raw material inputs, with fuel up about 13% quarter-on-quarter and raw material costs up about 3%. Management explicitly noted that the second half will not be free of cost inflation, and that current spot levels remain elevated even if pipeline inventory delays the full impact. The expected margin support from firmer realizations is therefore offset by ongoing input-cost inflation, meaning profitability remains exposed to further cost drift even as the company tries to manage through price discipline and cost control.
- **Weather and Infrastructure-Related Weakness in the East and South**: Regional operating performance was uneven, with the East suffering from weather disruptions that cut utilization and pressured pricing, while the South experienced temporary weakness tied to local issues such as an aggregates crisis and movement restrictions. Even in the South, management described recent disruptions as temporary, which still implies a period of lost momentum and operational friction. These regional issues matter because they reduce capacity efficiency and can delay the benefit from broader demand improvement and new capacity additions.
- **Operational Frictions in New Capacity and Distribution Ramp-Up**: Despite an expanding distribution network and added capacity, production is still not ramping fast enough in some areas, leading to periodic stock-outs. This indicates execution challenges in converting the enlarged footprint into fully available supply, even as the company builds inventory and broadens reach across a large number of pin codes. The issue is not a demand problem but an operational one, and it can limit near-term sales capture and service levels until the ramp-up normalizes.
- **Unresolved One-Time and Structural Cost Burdens**: The company has already booked the Tamil Nadu levy related to India Cements and does not expect any reversal or relief, making this a confirmed cost burden rather than a temporary item. In addition, management acknowledged that even with reduced pet coke dependence, the business still remains exposed to elevated fuel-related costs and tightening supply conditions in key inputs. This leaves the cost base burdened by both one-off charges and persistent structural inflation.

**Plans / guidance**

- ['Management expects cement prices to improve further over the next couple of months, with the Q3 run rate described as materially better and October prices already substantially higher and remaining elevated.', 'Management expects the full benefit of October price increases to show in Q3 earnings rather than immediately, as festive weeks may slow price absorption.', 'The company expects additional sales could have been generated if more capacity were available, and it is positioning for an upcoming next phase of growth.', 'Management expects new awards and the expanding project pipeline to support higher cement demand and utilization in coming quarters and years, including about 100 announcements worth roughly INR 13.4 lakh crores by early September across power, industrial parks, data centers, metro, and highway projects.', 'Management expects demand in Bihar and West Bengal to improve

**Delivered this quarter (executed actions)**

- Trade cement prices strengthened in the second half of September, rising 7% to 10% per bag month-on-month, while non-trade prices increased even more, leaving exit-September trade prices about 3% above the Q1 average.
- UltraTech delivered improved operating performance despite higher costs, supported by higher capacity utilization on a larger base, better efficiency, stable-to-higher realizations, and a 21% increase in net profit.
- Fuel costs rose about 13% quarter-on-quarter and raw material costs increased about 3%, with fuel moving from INR 45 to INR 51.5 per bag, while other fixed costs per ton fell 6% year-on-year as absolute fixed costs rose only 4% against 13.8% volume growth.
- Cement demand was estimated to grow close to 10% year-on-year, while UltraTech’s volumes increased 13.8% and outpaced the industry, indicating continued market share gains.
- Capacity utilization improved to 71% from 66% last year, with North and South above 70%, West near 70%, and Central and East around 60% due to prolonged monsoons.
- Regional volume growth was broad-based, with the North growing more than 20%, the South up 15% to 20%, the West close to 10%, the Central region around 10%, and the East around 5%.
- A greenfield cement capacity was commissioned in the Southern markets during the quarter, adding new production capacity and supporting growth in the region.
- UltraTech commissioned 4.6 million tons of cement capacity in September, lifting domestic cement capacity to 204.7 million tons, including 3.6 million tons from the greenfield Petnikota plant in Andhra and 1 million tons from debottlenecking at three other units.
- During the quarter, the company added 116 MW of renewable power and 10 MW of waste heat recovery, lifting the green power share to 47% of total power needs from non-fossil fuel sources.
- AFR systems were commissioned at two plants, taking the thermal substitution rate to about 7.2%, and the company said its captive green power footprint reached 2 GW.
- UltraTech launched its Ultravolt wires and cables business on 3 September, had already spent about INR 1,100 crores of the planned INR 1,800 crores investment, and expects the balance to be spent over the next two quarters.
- The company built a distribution base of more than 1,500 UBS channel partners and retail reach above 80,000 points, with manufacturing and go-to-market execution underway through a mother plant in Jhagadia, one main warehouse, five regional distribution centres and 16 branch warehouses.
- Ultravolt’s distribution coverage was expanded to around 15,000 pin codes, with inventory pre-positioned across the network, while production and sales of house wire, panel wire and multicore cable had already started, although stock-outs were still occurring as ramp-up lagged.
- Ultravolt is positioned at market parity, with differentiation coming from Class 5 insulation material and e-beam technology products that management said are not available elsewhere in the market and that are commanding a premium.
- The company has reduced its dependence on pet coke to about 25% of the fuel mix, and management said the response to higher input costs centers on price discipline, product mix optimization, premium products and cost reduction across fuel sourcing, power and logistics.
- Higher quarterly interest expense was linked to the issuance of about INR 5,000 crores of NCDs at 7.25% for two months, which management described as a favorable funding decision in hindsight.
- Spot realizations are running about 5% above the second-quarter average, reflecting firmer pricing into the current period.
- Capex spending on the wires and cables division has reached INR 1,100 crore, including committed amounts, out of an INR 1,800 crore plan, with equipment still to be delivered to support ramp-up.
- The cables and wires operation has reached number two in installed capacity with 78,000 tons of annualized copper consumption, and management said no further investment is required to maintain that position.
- The wires and cables division remains part of standalone financials, with management clarifying that it is a division within the company rather than a subsidiary.
- ... more in `stocks/INDIACEM/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

UltraTech said it opened FY27 with its strongest first quarter ever, led by record volumes, revenue, EBITDA and profit, as domestic grey cement volumes rose 13.1% year over year and capacity utilisation improved to 81%. Management framed demand as the main driver of performance, citing broad-based strength across infrastructure, housing and urban real estate, alongside a pipeline supported by government policy and India’s urbanisation trend. It also stressed that pricing held up better than expected as customers increasingly paid for trusted brands, helping blended realisations despite monsoon conditions. At the same time, management acknowledged tension between growth and costs: operating EBITDA per ton stayed above INR1,200 even with fuel pressure, but the July-September quarter is expected to face an additional INR130 to INR140 per ton of cost impact from war-related fuel inflation and kiln maintenance. The company said it is expanding aggressively, with capacity set to rise beyond 242 million tons by FY27, while keeping leverage below 1x and funding capex through internal accruals.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 7.0 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Cement / building materials

**MGS (management narrative): 8** (previous 9)
- Volumes up 13.8% YoY versus ~10% industry growth; capacity utilization improved to 71% from 66%, indicating market share gains and better asset sweat
- Clear pricing momentum: trade prices rose 7–10% MoM in late September; exit-September trade prices ~3% above Q1 average; spot realizations ~5% above Q2 average with Q3 run-rate described as materially better
- Commissioned 4.6 MT cement capacity in September (3.6 MT Petnikota greenfield + 1 MT debottlenecking), lifting domestic capacity to 204.7 MT and tracking toward 240 MT
- South region fully sold out with 15–20% volume growth on a large base, supporting forward utilization and mix
- Operating leverage visible: fixed cost/ton down 6% YoY despite new capacity; net profit up 21%
- Distribution strength scaling: UBS network expanded to ~6,500 stores with >25% of trade routed through it, deepening reach
- Energy-cost resilience build-out executed: 116 MW renewable + 10 MW WHRS added; 47% of power from non-fossil sources, aiding long-term cost competitiveness
- Balance sheet trajectory supportive: management expects net debt/EBITDA to fall below 1x by March alongside ~INR 10,000 crore full-year capex to fund growth

**RSS (risks from the call): 6** (previous 7)
- Input-cost inflation is material: pet coke at ~$180/ton; fuel cost/ton rose ~13% QoQ with bag-level fuel cost moving from ~INR 45 to ~INR 51.5; energy cost guided near INR 2.2/kcal in 3Q–4Q
- Coal availability tight (priority to power plants) and industrial diesel at all-time highs, lifting mining, transport and raw material costs; management does not expect H2 to be free of cost inflation
- Weather disruptions in the East (prolonged monsoons/flooding) cut utilization to ~60% and pressured prices; weak monsoons could dampen rural incomes/housing with a lag
- Operational frictions in ramp-up: periodic stock-outs despite capacity/distribution expansion, indicating near-term execution constraints on fully capturing demand
- A confirmed cost burden booked: Tamil Nadu levy related to India Cements accounted with no reversal expected, cementing a one-time cost without relief
- Mitigation exists but is partial/unproven near term: pet coke mix reduced to ~25% and some inventory cushioning, yet management acknowledges exposure to elevated fuel-related costs will persist into H2

**BOS (brokers' opinion): NA** (previous 4)
- no broker score for INDIACEM in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 5)
- no broker score for INDIACEM in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 7)
- Q2 FY27 beat: EBITDA up 78% YoY to ~Rs 140 crore with a 32% beat, OPM +5.4 pp to 13%, PAT up 2.6x to Rs 38.8 crore; triggered a 22% two-day stock rally to ~Rs 359 (articles dated 2026-10-21/22)
- Capacity expansion underway: adding 3.1 mtpa to reach 17.6 mtpa by FY28E; analysts project ~49% EBITDA CAGR over FY26–28 and rising EBITDA/t to ~Rs 568 (FY27) and ~Rs 717 (FY28) (2026-10-22)
- Supreme Court legal win vs Zuari Cement: arbitration award of Rs 264 million plus interest upheld; India Cements to initiate recovery proceedings (2026-11-19/20)
- Energy-cost optimization moves: acquisition of 3.62% in Zenataris Renewable to secure 11 MW and investment of ~INR 209m; plan to acquire 26% in Amplus TN One Energy to bolster captive power and compliance (2026-10-18/21)

**NNS (news negatives): 8** (previous 10)
- Near-term operational headwinds flagged (margin filter ≤ −0.2): elevated fuel and freight costs, relatively muted price hikes, and intensifying competition from industry-wide capacity additions likely to pressure margins (2026-10-22)
- Risks cited include external factors (crude oil movements, rural demand variability, and tariff policies), indicating largely sector-wide pressures rather than a company-specific incident
- No reports in the window of enforcement action, fraud, defaults, or operational disruptions specific to India Cements; other mixed-tone items are technical/sectoral rather than event-driven negatives

## 6. Broker reports (S3 `aiBrokerReport_output/INDIACEM/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Sell TP 350

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/INDIACEM/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-20 [Supreme Court Upholds Arbitration Award; +0.95/-0.0]: India Cements Ltd. experienced a rise in its stock price after the Supreme Court dismissed a petition filed by Zuari Cement, thereby upholding an arbitration award in favor of India Cements. This award mandates Zuari Cement to pay 264 million rupees ($2.83 million) plus interest to India Cements, resolving a dispute related to a 2002 marketing agreement. India Cements plans to initiate proceedings
- 2026-11-19 [Legal Victory & Recovery Proceedings Against Zuari Cement; +0.8/-0.1]: The Supreme Court has dismissed a special leave petition filed by Zuari Cement on November 18, 2026. This ruling allows India Cements Ltd. to initiate recovery proceedings against Zuari Cement, indicating a favorable legal outcome for India Cements in its efforts to recover dues or assets.
- 2026-10-22 [Strong Q2FY27 Performance & Market Reaction; +0.9/-0.0]: India Cements reported exceptional Q2FY27 results, with EBITDA surging 78% year-on-year (32% beat), EBITDA/t up 53%, Operating Profit Margin (OPM) expanding 5.4 percentage points, and Profit After Tax (PAT) growing 2.6x year-on-year. This strong financial performance, driven by increased capacity utilization and cost-saving initiatives, fueled a 22% stock surge in two days on heavy volume, outperf
- 2026-10-22 [Capacity Expansion & Positive Future Growth Projections; +0.85/-0.0]: The company is undertaking a significant capacity expansion, adding 3.1 million tonnes per annum (mtpa) to reach 17.6 mtpa by FY28E. Analysts project a robust EBITDA Compound Annual Growth Rate (CAGR) of 49% over FY26-28, with substantial increases in EBITDA/t for FY27 and FY28, indicating a positive long-term growth outlook supported by strong sector fundamentals.
- 2026-10-22 [Near-Term Operational Challenges; +0.0/-0.75]: India Cements faces several near-term challenges, including elevated fuel prices, relatively subdued price hikes, and intensifying competitive pressure from industry-wide capacity additions. Rising fuel and freight costs are expected to pressure margins, and external factors like crude oil prices, rural demand fluctuations, and US tariff policies pose additional risks.
- 2026-10-21 [Renewable Energy Investment for Operational Efficiency; +0.8/-0.0]: India Cements is acquiring a 3.62% stake in Zenataris Renewable Energy for an investment exceeding Rs. 20 crore. This strategic move aims to secure 11 MW of renewable power for its cement manufacturing operations, thereby optimizing energy costs, meeting captive power requirements, and ensuring regulatory compliance. The transaction is expected to be completed within 120 days.
- 2026-10-21 [Robust Q2 FY27 Financial Performance; +0.9/-0.0]: India Cements reported a significant improvement in its Q2 FY27 financial results, with consolidated net profit increasing nearly fourfold year-on-year to Rs. 38.82 crore. Revenue from operations rose by 2.23% to Rs. 1,142.03 crore, and domestic sales volume grew by 16.2%. This enhanced profitability is attributed to operational efficiencies, higher capacity utilization, and a 3.7% decline in tota
- 2026-10-21 [Share Price Movement and Technical Outlook; +0.2/-0.2]: Following recent positive news, India Cements' share price jumped 8%. However, technical analysts view this movement cautiously, suggesting it might be a relief rally or pullback within a broader long-term downtrend. Key resistance levels are identified around Rs. 330-335, with crucial support at Rs. 285-290. Experts advise a cautious outlook, noting that a confirmed trend reversal requires a more
- 2026-10-18 [Investment in Renewable Energy for Cost Optimization; +0.75/-0.0]: India Cements Ltd is acquiring a 3.62% stake in Zenataris Renewable Energy Pvt Ltd for INR 209 million (USD 2.19 million). This strategic investment aims to fulfill the company's green energy requirements, optimize energy costs, and ensure compliance with regulatory mandates for captive power consumption under electricity laws.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Volume growth** (`sales_volume`, shared; infra / cement): MT sold YoY; vs industry growth. row in B: 16.2% % (Q2 FY27, ok)
- **Capacity utilisation** (`capacity_utilisation`, shared; infra / cement): %. row in B:   (Q2 FY27, not_disclosed)
- **EBITDA per tonne** (`ebitda_per_tonne`, shared; infra / cement): Rs/t vs the previous year and the company's target. row in B: 510 Rs/t (Q2 FY27, ok)
- **Realisation and cost per tonne** (`realisation_cost_per_tonne`, shared; infra / cement): price per tonne; power and fuel cost per tonne. row in B: 3,798 Rs/t (Q2 FY27, ok)
- **Capacity additions** (`capacity_additions`, shared; infra / cement): MTPA added vs plan; acquisitions integrated. row in B: 3.10 MTPA (FY28 (plan), definition_changed)
- **Net debt** (`net_debt`, shared; infra / cement): net debt trend through the capex cycle. row in B: 1,591 Rs cr (30-Sep-26, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

