# LT: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Larsen and Toubro Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/LT/`.

- **infra** (SCTR_0005): held, start weight 7.60%; sub-sector **epc** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **construction_mep** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/LT.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: LT
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
review: "sonnet spot check 2026-12-10, fixes applied"
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/LT/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (FY22-FY26 history inside)", doc_date: 2026-10-27}
  - {path: "cycles/2026Q4/stocks/LT/concall/Q2FY27/OverallSummary_LT_Q2FY27_6aea2378bf0d3c9c423acfab.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/LT/concall/Q2FY27/Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/LT/concall/Q2FY27/Neg_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/LT/concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json", kind: concall_summary, period: "Q2 FY27 / FY27 outlook", doc_date: 2026-11-02}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "Projects, products and manufacturing (EPC-led) is 74% of Q2 FY27 segment revenue (d) 58,391 / 78,750. Inside it, Infrastructure & Utilities 32% and Energy Conventional 22% are EPC; Energy Green 15% is solar and wind EPC; Manufacturing & Products 6% is a product maker. The rest is Technology, Platforms & Services 19% (engineering services and semiconductor/data-centre platforms), Financial Services 7%, Realty 0.3%."
template_fit_source: "deck p.31, p.12, p.20; deck p.5"
segments:
  - {name: "Infrastructure & Utilities", what_it_does: "transportation infra, heavy civil, buildings and factories, power T&D, metals and minerals, water and effluent treatment (WET)", share: "31.9% of Q2 FY27 net revenue (d) 25,133 / 78,750; EBITDA margin 5.7%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.16"}
  - {name: "Energy - Conventional (Hydrocarbon; CarbonLite Solutions)", what_it_does: "hydrocarbon EPC (onshore and offshore), CarbonLite Solutions; includes Oman six-year PDO EPC framework (one of four contractors)", share: "22.0% of Q2 FY27 net revenue (d) 17,285 / 78,750; EBITDA margin 7.4%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.17; concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {name: "Energy - Green (solar, onshore and offshore wind)", what_it_does: "solar EPC, onshore and offshore wind; offshore wind in first full year of execution", share: "14.6% of Q2 FY27 net revenue (d) 11,493 / 78,750; EBITDA margin 6.0%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.18; concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {name: "Green Assets (green hydrogen / ammonia, electrolyser)", what_it_does: "shown under Energy on the segment composition chart (Hydrogen / Ammonia; Electrolyser Manufacturing); green-hydrogen projects proceed only with long-term take-or-pay", share: "not_in_this_document", base: "n/a", source: "deck p.12 (composition chart); concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json (green hydrogen and ammonia bullet)"}
  - {name: "New business (bucket on the composition chart)", what_it_does: "named as a separate bucket on the segment composition chart; contents not described in the documents read", share: "not_in_this_document", base: "n/a", source: "deck p.12"}
  - {name: "Manufacturing & Products (Heavy Engineering; Precision Engineering & Systems; Electronics and others)", what_it_does: "heavy wall vessels, precision engineering and systems, electronics, electrolyser manufacturing (listed under Others)", share: "5.7% of Q2 FY27 net revenue (d) 4,480 / 78,750; EBITDA margin 15.7%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.19, p.33; deck p.12"}
  - {name: "Technology, Platforms & Services (LTM; LTTS; Others)", what_it_does: "LTM and LTTS engineering services; Others = semiconductor design, data centre, digital platforms (deck says Others mainly include these)", share: "18.8% of Q2 FY27 net revenue (d) 14,826 / 78,750; EBITDA margin 19.5%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.20"}
  - {name: "Financial Services (L&T Finance; retail lending)", what_it_does: "retail lending; book Rs 1,366.4 bn; retail book 99%", share: "6.7% of Q2 FY27 net revenue (d) 5,307 / 78,750; EBITDA margin 26.2%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.21; deck p.28 (L&T Finance cash line)"}
  - {name: "Realty (Lakshya L31 portfolio)", what_it_does: "residential and commercial development; 71 mn sq ft development portfolio under Lakshya L31", share: "0.3% of Q2 FY27 net revenue (d) 225 / 78,750; Q2 FY27 EBITDA margin 54.3%", base: "Q2 FY27 segment net revenue", source: "deck p.31; deck p.22; concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {name: "Development Projects", what_it_does: "development projects (segment listed separately; no Q2 FY27 revenue shown)", share: "0% in Q2 FY27 (Rs 1,533 cr in Q2 FY26)", base: "Q2 FY27 segment net revenue", source: "deck p.31"}
  - {name: "Data Center (AI data centre subsidiaries: Vyoma.AI Limited; LTN Compute Private Limited)", what_it_does: "colocation under Vyoma.AI Limited; AI compute under LTN Compute Private Limited, building an AI factory in Chennai (over 10,000 NVIDIA B300 GPUs, commissioning Jan 2027, deployment agreement with Together AI)", share: "not_in_this_document", base: "n/a", source: "concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json; concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json; deck p.20"}
  - {name: "Semiconductor business", what_it_does: "40 products and platforms (power, compute, connectivity, analog), first 1,200-volt SiC MOSFET platform; moving to sell designs and chips", share: "not_in_this_document", base: "n/a", source: "concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {name: "Electronics Products and Systems (BESS; EV traction motors)", what_it_does: "battery energy storage (BESS) assembly at Kanchipuram; EV traction motors commercial production targeted Q3 FY27", share: "not_in_this_document", base: "n/a", source: "concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {name: "Hyderabad Metro (L&T Metro Rail Hyderabad) - stake", what_it_does: "metro stake; held for sale; not consolidated; divestment now expected to close by 31-Dec-2026", share: "not_in_this_document", base: "n/a", source: "deck p.12 (held for sale, # footnote); deck p.10 (non-consolidation sentence); concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {name: "Nabha Power - stake (divested)", what_it_does: "power business; divested with effect from 25-Jun-2026", share: "not_in_this_document", base: "n/a", source: "deck p.12 footnote *"}
  - {name: "SWC business in LTTS - divested", what_it_does: "divested; one-time gain booked in Q2 FY27 other income", share: "not_in_this_document", base: "n/a", source: "deck p.10; deck p.20"}
company_leads_with:
  - {fact: "Q2 FY27 order inflow Rs 1,477 bn, +28% YoY, a record quarter; PPM inflow Rs 1.26 trn, a record; order book Rs 8,535 bn (+28% YoY); international 54% of order book", period: "Q2 FY27; Sep-26", base: "group (Rs bn)", source: "deck p.5, p.6, p.8; concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Driver of the record: Energy - Conventional order inflow Rs 78,413 cr in Q2 FY27 vs Rs 38,349 cr (+104%), 73% international; Ultra Mega and Mega orders (hydrocarbon and CarbonLite); about 53% of the group's Rs 1,47,665 cr (d)", period: "Q2 FY27", base: "segment (Rs cr)", source: "deck p.34 (order inflow table); deck p.8 (record led by Ultra Mega and Mega orders in Energy-Conventional)"}
  - {fact: "Q2 FY27 revenue Rs 787.5 bn, +16% YoY; H1 Rs 1,466.9 bn, +11% YoY; PP&M revenue +20% to Rs 584 bn", period: "Q2 FY27; H1 FY27", base: "group (Rs bn), consolidated", source: "deck p.6, p.9; concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Group EBITDA (before other income) Rs 68.4 bn, flat YoY (+1%) on revenue +16%; margin 8.7% vs 10.0% (Q2 FY26); H1 margin 8.8% vs 10.0%. Bridge: segment EBITDA Rs 8,495 cr + Corporate Rs 656 cr = Rs 9,151 cr = Rs 68.4 bn EBITDA + Rs 23.1 bn other income (d)", period: "Q2 FY27; H1 FY27", base: "group (Rs bn), consolidated", source: "deck p.9; deck p.31 (EBITDA to PAT table); concall: Neg_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Reported PAT Rs 52.0 bn, +33% YoY (H1 Rs 93.2 bn, +24%); other income Rs 23.1 bn (+67%) incl. one-time gain on SWC divestment in LTTS", period: "Q2 FY27; H1 FY27", base: "group (Rs bn), consolidated", source: "deck p.10; deck p.5"}
  - {fact: "Energy - Green revenue Rs 114.9 bn, +43% YoY; but Energy - Green order inflow down 45% to Rs 66 bn (Middle East solar deferrals)", period: "Q2 FY27", base: "segment (Rs bn)", source: "deck p.18, p.34; concall: Neg_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Infrastructure & Utilities revenue +6% YoY but EBITDA margin 5.7% vs 6.2%, WET project overruns; segment is 32% of Q2 revenue", period: "Q2 FY27", base: "segment (Rs bn)", source: "deck p.16; concall: Neg_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Net working capital 1.7% of revenue (record low) from 10.2% a year earlier; Q2 working-capital inflow Rs 82.9 bn excl. FS", period: "Sep-26; Q2 FY27", base: "group; excl. FS for the inflow", source: "deck p.5, p.6; deck p.30"}
kpis:
  - {id: order_inflow_rs_bn, name_in_document: "Order Inflow", unit: "Rs bn", disclosed: yes, where: "deck p.5, p.6, p.8", kind: own, latest: {value: 1477, period: "Q2 FY27", base: group, source: "deck p.6"}}
  - {id: order_book_rs_bn, name_in_document: "Order Book", unit: "Rs bn", disclosed: yes, where: "deck p.5, p.6, p.14, p.34", kind: own, latest: {value: 8535, period: "30-Sep-26", base: group, source: "deck p.6"}}
  - {id: revenue_rs_bn, name_in_document: "Revenue", unit: "Rs bn", disclosed: yes, where: "deck p.6, p.9, p.15", kind: own, latest: {value: 787.5, period: "Q2 FY27", base: consolidated, source: "deck p.9"}}
  - {id: ebitda_margin_pct, name_in_document: "EBITDA %", unit: "%", disclosed: yes, where: "deck p.6, p.9", kind: own, latest: {value: 8.7, period: "Q2 FY27", base: "consolidated, before other income", source: "deck p.9"}}
  - {id: ppm_ebitda_margin_pct, name_in_document: "Total (Projects, Products & Manufacturing) EBITDA %", unit: "%", disclosed: yes, where: "deck p.31, p.32", kind: own, latest: {value: 7.0, period: "Q2 FY27", base: "PPM segment", source: "deck p.31"}}
  - {id: reported_pat_rs_bn, name_in_document: "Reported PAT", unit: "Rs bn", disclosed: yes, where: "deck p.6, p.10", kind: own, latest: {value: 52.0, period: "Q2 FY27", base: consolidated, source: "deck p.10"}}
  - {id: nwc_pct, name_in_document: "NWC % to Revenue", unit: "%", disclosed: yes, where: "deck p.5, p.6", kind: own, latest: {value: 1.7, period: "30-Sep-26", base: group, source: "deck p.6"}}
  - {id: ops_cf_excl_fs_rs_bn, name_in_document: "Net Cash from Operations (A) excl. Financial Services", unit: "Rs bn", disclosed: yes, where: "deck p.6, p.30", kind: own, latest: {value: 179.9, period: "H1 FY27", base: "excl. FS (memorandum)", source: "deck p.30"}}
  - {id: intl_order_book_share_pct, name_in_document: "International orders % of order book", unit: "%", disclosed: yes, where: "deck p.8", kind: own, latest: {value: 54, period: "Sep-26", base: group, source: "deck p.8"}}
  - {id: fs_book_rs_bn, name_in_document: "Financial Services Book", unit: "Rs bn", disclosed: yes, where: "deck p.21", kind: own, latest: {value: 1366.4, period: "30-Sep-26", base: "Financial Services", source: "deck p.21"}}
  - {id: dc_revenue, name_in_document: "Data centre revenue", unit: "Rs bn", disclosed: no, where: "not_in_this_document", kind: own, latest: {value: null, period: "n/a", base: n/a, source: "deck (whole); concall Pos/Neg/Plan read"}}
guidance:
  - {item: "FY27 revenue growth", status: given, value: "10-12% (reaffirmed)", source: "concall: Overall_LT_Q2FY27_6aea2378bf0d3c9c423acfab.txt; concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "FY27 order inflow growth", status: given, value: "10-12%; prospects pipeline about Rs 10 trn for the next six months", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "PPM EBITDA margin target", status: given, value: "7.8% for the PPM portfolio (Q2 FY27 PPM 7.0%)", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json; deck p.31"}
  - {item: "Group EBITDA margin", status: not_in_this_document, value: null, source: "deck (whole); concall Overall/Pos/Neg/Plan read"}
  - {item: "Net working capital", status: given, value: "full-year NWC below the earlier 10% guidance", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Data-centre build-out", status: given, value: "about USD 750 mn for 10,000 GPUs at 30 MW Chennai plus 50 MW nearby; AI capacity over 100 MW in 1.5-2 years; commissioning Jan 2027", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Semiconductor revenue", status: given, value: "revenue traction within one to two quarters", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Hyderabad Metro divestment", status: given, value: "expected close by 31-Dec-2026 (was 30-Sep-2026)", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Defence order conversion", status: given, value: "conversion to begin Q3 and most likely by year-end; AMCA bid expected imminently", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Solar ordering", status: given, value: "recovery expected in H2, especially Q3 and Q4", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Oman PDO framework", status: given, value: "estimated prospects USD 6-7 bn over 4-5 years; bidding competitive", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Green hydrogen and ammonia", status: given, value: "proceed only with long-term take-or-pay; no dilution to ROE", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {item: "Capacity (group)", status: not_in_this_document, value: null, source: "deck (whole); concall read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [order_book_cover, pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, working_capital_days]
  not_used: ["pb (asset-light contractor; default)", "one group multiple (listed finance and IT arms plus a new data-centre platform sit inside)"]
  reason: "L&T is an order-book contractor with a listed finance arm, listed IT services arms and a data-centre build-out, so the core is valued on order cover and P/E and the rest as parts, with cash conversion beside the multiple."
  follows: "differs from infra/epc note: group ev_ebitda_ttm includes L&T Finance, so it is a cross-check for the core only; also ai_dc/construction_mep note (DC platform valued separately)"
  sotp_parts:
    - {part: "Core projects and manufacturing (EPC)", method: "order_book_cover with P/E and EV/EBITDA excluding Financial Services", input: "segment revenue and margins Q2 FY27 (deck); order book not_in_profile"}
    - {part: "L&T Finance", method: "market value of stake with a holdco discount", input: "financial services PAT attributable H1 FY27 (deck p.21); stake % and market price not_in_profile"}
    - {part: "LTM and LTTS (listed IT services)", method: "market value of stake with a holdco discount", input: "technology segment 18.8% of Q2 FY27 revenue (deck); stake % and market price not_in_profile"}
    - {part: "Data centre (Vyoma.AI, LTN Compute)", method: "EV per MW or DCF of contracted rent (dc_platforms method)", input: "plan of about USD 750 mn for 10,000 GPUs, planned not spent (concall: Plan_LT_Q2FY27); contracted MW not_in_profile"}
    - {part: "Realty (Lakshya L31)", method: "NAV of the development portfolio", input: "71 mn sq ft portfolio (deck p.22); NAV not_in_profile"}
    - {part: "Hyderabad Metro stake (held for sale)", method: "expected sale value", input: "not_in_profile (sale value not in pack)"}
  needs_input: ["order_book_cover: order book not in valuation_inputs, metric not computed by code", "working_capital_days: not computed by code", "ev_ebitda_ttm for the core: needs EBITDA and net debt excluding Financial Services", "sotp_parts: stake percentages and market prices of L&T Finance, LTM and LTTS; DC contracted MW; Realty NAV; Metro sale value", "share count and market cap: not in pack"]
valuation_inputs:
  - {fact: "Equity and reserves Rs 1,130 bn; non-controlling interest Rs 202 bn; borrowings (Financial Services) Rs 1,233 bn; others Rs 130 bn; total sources Rs 2,695 bn", balance_sheet_date: "30-Sep-26", base: group, source: "deck p.27"}
  - {fact: "Cash and current investments Rs 974 bn: standalone 455, LTM and LTTS 187, L&T Finance 135, other subsidiaries 197 (d sum 974); Mar-26 Rs 804 bn", balance_sheet_date: "30-Sep-26", base: group, source: "deck p.28"}
  - {fact: "Company-reported net debt / equity 0.33 (Sep-26) vs 0.35 (Mar-26); gross debt / equity 1.02 vs 0.95 (definitions not in pack)", balance_sheet_date: "30-Sep-26", base: group, source: "deck p.27"}
  - {fact: "Share count and market capitalisation: not in this pack", share_count: "not_in_this_document", source: "none in pack"}
  - {fact: "Financial Services H1 FY27: income Rs 103.5 bn (+27%); PAT net of NCI attributable to group Rs 12.4 bn (+30%); Q2 RoA 2.60%; CRAR 18.67%", period: "H1 FY27", base: "Financial Services", source: "deck p.21"}
  - {fact: "Financial Services Q2 FY27 EBITDA Rs 1,391 cr (Rs 13.9 bn), margin 26.2% on Rs 5,307 cr revenue", period: "Q2 FY27", base: "Financial Services", source: "deck p.31"}
  - {fact: "Data-centre capital plan: about USD 750 mn for 10,000 GPUs at 30 MW Chennai plus 50 MW nearby (total AI capacity possibly over 100 MW in 1.5-2 years)", base: "planned, not yet spent", source: "concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Hyderabad Metro stake: held for sale; divestment expected by 31-Dec-2026; consolidated revenue and profit not in this pack", base: "stake", source: "deck p.12; concall: Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {fact: "Nabha Power: divested with effect from 25-Jun-2026; revenue, profit and stake value not in this pack", base: "stake", source: "deck p.12 footnote *"}
  - {fact: "Realty: 71 mn sq ft development portfolio (Lakshya L31); H1 FY27 Realty revenue Rs 12.3 bn (+45%), H1 EBITDA margin 40.0%", period: "H1 FY27", base: "Realty segment", source: "deck p.22; concall: Pos_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
break_signals:
  - {signal: "Group EBITDA flat YoY in Q2 FY27 (Rs 68.1 bn to Rs 68.4 bn, +1%) while revenue rose 16%; margin 10.0% to 8.7%", source: "deck p.9"}
  - {signal: "Energy - Green order inflow down 45% YoY to Rs 6,558 cr (Rs 66 bn), Middle East solar deferrals", source: "deck p.34; concall: Neg_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {signal: "Infrastructure & Utilities margin 5.7% (Q2 FY27) vs 6.2%; WET projects with time and cost overruns; expected to persist until claims are realised", source: "deck p.16, p.31; concall: Neg_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json"}
  - {signal: "Cash conversion: consolidated net cash from operations (A) H1 FY27 Rs 57.5 bn after loans towards financing Rs (158.6) bn; excl. FS Rs 179.9 bn", source: "deck p.29; deck p.30"}
  - {signal: "Q2 FY27 working-capital inflow Rs 82.9 bn excl. FS (vs Rs -1.6 bn Q2 FY26); may not repeat", source: "deck p.30"}
  - {signal: "Other income Rs 23.1 bn in Q2 (+67%) includes a one-time gain on SWC divestment; PAT growth partly from treasury", source: "deck p.10"}
  - {signal: "Financial Services borrowings up Rs 134 bn to Rs 1,233 bn (Mar-26 to Sep-26); gross debt / equity 0.95 to 1.02", source: "deck p.27"}
  - {signal: "Realty Q2 FY27 revenue Rs 2.2 bn (-43%) and margin 54.3% (from 67.6%) on lower handovers", source: "deck p.22"}
web_facts: []
flags: []
```

## B. KPI values for LT (`cycles/2026Q4/data/kpi/kpi_values.csv`, 49 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 78750 | 67984 (Q2 FY26) | 67942 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 8814 | 8513 (Q2 FY26) | 8149 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 11 | 13 (Q2 FY26) | 12 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 2306 | 1384 (Q2 FY26) | 2377 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 2442 | 2470 (Q2 FY26) | 2571 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 1037 | 1092 (Q2 FY26) | 1032 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 7641 | 6336 (Q2 FY26) | 6922 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 5949 | 4678 (Q2 FY26) | 4988 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 37.81 | 28.54 (Q2 FY26) | 29.97 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 129.32 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 125497 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 105351 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 17865.7 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 0 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_inflow_rs_bn |  | Q2 FY27 | 1477 | 1158 (Q2 FY26; p.6) | not disclosed |  | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | extract | ok | Q1 FY27 order inflow not printed in deck |
| order_book_rs_bn |  | 30-Sep-26 | 8535 | 6670 (30-Sep-25; p.6) | not disclosed | not disclosed | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | extract | ok | 30-Jun-26 order book not printed in deck; searched deck and concall |
| revenue_rs_bn |  | Q2 FY27 | 787.5 | 679.8 (Q2 FY26; p.9) | not disclosed |  | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | extract | ok | page shows Group P&L; p.6 prints 787; Q1 FY27 revenue not printed in deck |
| ebitda_margin_pct |  | Q2 FY27 | 8.7% | 10.0% (Q2 FY26; p.9) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | extract | ok | Q1 FY27 margin not printed in deck |
| ppm_ebitda_margin_pct |  | Q2 FY27 | 7.0% | 7.3% (Q2 FY26; p.31) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.31 | 2026-10 | extract | ok | Q1 FY27 PPM margin not printed in deck |
| reported_pat_rs_bn |  | Q2 FY27 | 52.0 | 39.3 (Q2 FY26; p.10) | not disclosed |  | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.10 | 2026-10 | extract | ok | Q1 FY27 PAT not printed in deck |
| nwc_pct |  | 30-Sep-26 | 1.7% | 10.2% (As on Sep'25; p.6) | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | extract | ok | Jun-26 NWC not printed in deck; searched deck and concall |
| ops_cf_excl_fs_rs_bn |  | H1 FY27 | 179.9 | 105.7 (H1 FY26; p.30) |  |  | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.30 | 2026-10 | extract | ok | p.6 prints 180; H1 line: pq left empty (previous half not printed) |
| intl_order_book_share_pct |  | Sep-26 | 54% | not disclosed | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.8 | 2026-10 | extract | ok | Group international share for Sep-25 and Jun-26 not printed (segment splits only); searched deck and concall |
| fs_book_rs_bn |  | 30-Sep-26 | 1366.4 | 1071.0 (Q2 FY26; p.21) | not disclosed | not disclosed | Rs bn | Financial Services | screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10 | extract | ok | Balance printed under Q2 FY26 column; Q1 FY27 not printed; searched deck and concall |
| dc_revenue |  | n/a |  |  |  |  |  |  |  | 2026-10 | extract | not_disclosed | searched deck and concall |
| order_inflow | yes | Q2 FY27 | 1477 | 1158 (Q2 FY26; p.6) | not disclosed |  | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | extract | ok | same figure as K01; Q1 FY27 order inflow not printed in deck |
| order_book | yes | Q2 FY27 | 8535 | 6670 (30-Sep-25; p.6) | not disclosed | not disclosed | Rs bn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | extract | ok | same figure as K02; book-to-bill not printed, not derived; 30-Jun-26 order book not printed in deck; searched deck and concall |
| revenue_growth | yes | Q2 FY27 | 16% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | extract | ok | Q2 YoY revenue growth; FY27 guide is on G01; Year-ago YoY growth not printed; Q1 FY27 growth not printed |
| ebitda_margin | yes | Q2 FY27 | 8.7% | 10.0% (Q2 FY26; p.9) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10 | extract | ok | same figure as K04; Q1 FY27 margin not printed in deck |
| nwc_pct_revenue | yes | 30-Sep-26 | 1.7% | 10.2% (As on Sep'25; p.6) | not disclosed | not disclosed | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10 | extract | ok | same figure as K07; Jun-26 NWC not printed in deck; searched deck and concall |
| net_debt | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-10 | extract | not_disclosed | searched deck and concall; Net Debt/Equity 0.33 printed on p.27 but net debt amount not printed |
| dc_order_inflow_book | yes | Q2 FY27 |  |  |  |  |  |  |  | 2026-10 | extract | not_disclosed | searched deck and concall; no DC order value printed |
| own_dc_assets_mw | yes | Q2 FY27 | 30 MW | not disclosed | not disclosed | not disclosed | MW | not stated | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | extract | ok | concall plan summary: current 30 MW Chennai facility; deck silent; build status unclear; Prior-period MW not in deck or concall summaries; s |
| execution_margin | yes | Q2 FY27 | 5.7% | 6.2% (Q2 FY26; p.31) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.31 | 2026-10 | extract | ok | Infrastructure and Utilities segment EBITDA margin (Q2 FY26 6.2%); Infrastructure and Utilities segment; Q1 FY27 segment margin not printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue_growth | reiterated confidence in FY27 revenue growth of 10% to 12% | FY27 | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_fy27_order_inflow_growth | supporting FY27 order inflow guidance of 10% to 12% | FY27 | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_ppm_ebitda_margin_target | its 7.8% EBITDA margin target for the PPM portfolio | not stated | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_group_ebitda_margin | not given |  |  | 2026-10 | not_disclosed | searched deck and concall |
| guidance_net_working_capital | Management expects full-year net working capital to finish below the earlier 10% guidance | full-year | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_data_centre_build_out | total planned AI capacity potentially reaching more than 100 MW over the next 1.5 to 2 years | next 1.5 to 2 years | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok | commissioning targeted for January 2027 (Chennai AI facility) |
| guidance_semiconductor_revenue | revenue traction anticipated within the next one to two quarters | next one to two quarters | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_hyderabad_metro_divestment | The divestment of L&T Metro Rail (Hyderabad) Limited is now expected to close by December 31, 2026 | December 31, 2026 | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok | previously communicated as September 30 |
| guidance_defence_order_conversion | order inflow conversion expected to begin in the third quarter and most likely by year-end | third quarter; by year-end | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_solar_ordering | expects ordering momentum to recover in the second half, especially in quarters three and four | second half | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_oman_pdo_framework | estimated order prospects of USD 6 billion to USD 7 billion over the next four to five years | next four to five years | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_green_hydrogen_and_ammonia | Planned investments in green hydrogen and green ammonia will proceed only if backed by long-term take-or-pay arrangements | not stated | concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json | 2026-11-02 | ok |  |
| guidance_capacity_group | not given |  |  | 2026-10 | not_disclosed | searched deck and concall; only the DC capacity (guidance_data_centre_build_out) is printed |

**Profile may be stale** (fetch agent, 2026-11-02): Data centre business reorganised under Vyoma.AI Limited subsidiary; AI compute under LTN Compute Private Limited (Chennai) (source concall/Q2FY27/Plan_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['order_book_cover', 'pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'working_capital_days']; not used: ['pb (asset-light contractor; default)', 'one group multiple (listed finance and IT arms plus a new data-centre platform sit inside)']
- reason: L&T is an order-book contractor with a listed finance arm, listed IT services arms and a data-centre build-out, so the core is valued on order cover and P/E and the rest as parts, with cash conversion beside the multiple.; follows: differs from infra/epc note: group ev_ebitda_ttm includes L&T Finance, so it is a cross-check for the core only; also ai_dc/construction_mep note (DC platform valued separately); needs input: ['order_book_cover: order book not in valuation_inputs, metric not computed by code', 'working_capital_days: not computed by code', 'ev_ebitda_ttm for the core: needs EBITDA and net debt excluding Financial Services', 'sotp_parts: stake percentages and market prices of L&T Finance, LTM and LTTS; DC contracted MW; Realty NAV; Metro sale value', 'share count and market cap: not in pack']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 577884.8 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 37410.8 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 105351.04 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 36572.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/LT/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 615295.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 16.82 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 32.3461 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 46.4 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 90.5115 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.429 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 90.5115 (DB freeze 2026-12-04) |
| pb | 5.2876 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.9 | % | ok | screener | stocks/LT/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 577,885 cr; rank (trading universe) 9; GICS Construction & Engineering; last results 2026-10-27.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 156,520 cr | 15,067 cr | 9.6 | 8,669 cr | 60.98 | 11.0 | 1.52 | 19,164 cr | 16,053 cr |
| 2023 | 183,341 cr | 17,058 cr | 9.3 | 10,471 cr | 72.23 | 12.2 | 1.35 | 22,777 cr | 18,633 cr |
| 2024 | 220,601 cr | 20,200 cr | 9.2 | 13,059 cr | 89.15 | 14.9 | 1.35 | 18,266 cr | 13,750 cr |
| 2025 | 255,547 cr | 22,605 cr | 8.8 | 15,037 cr | 104.15 | 16.3 | 1.36 | 9,151 cr | 4,733 cr |
| 2026 | 285,874 cr | 22,156 cr | 7.8 | 16,084 cr | 126.04 | 15.5 | 1.15 | 16,741 cr | 11,932 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 17,866 cr; 1y / 3y TTM NI CAGR 8.941 / 13.387; quality comment: valid data
- Net debt Rs 37,411 cr at 31-Mar-26 (total debt 125,497 - cash 88,086, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 105,351 cr at 30-Sep-26; gross debt FY21 134,629, FY22 125,508, FY23 120,650, FY24 116,322, FY25 132,409, FY26 125,497. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.29; P/E 32.3; fwd P/E 1y / 2y 27.5 / 23.1
- Estimates: FY1 revenue growth 11.749; FY1 / FY2 EPS growth 18.112 / 40.729
- Price: close 4,200.00; change 1m / 3m / 6m / 1y 8.5% / 5.5% / 6.2% / 3.2%; distance from 52-week high -5.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 0.00% (0.00 pp), MF 19.39% (-0.71 pp), FII 19.21% (0.08 pp), pledged n/a%
- Street: 28 recommendations, buy ratio 0.857142857142857 (3m ago 0.827586206896552)
- Quant percentiles: quality 25.9912, STG 26.3578, LTG 50.3715, value 64.6628, RS 1y 51.875, momentum 62.3145; bottom-quintile: none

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0136 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0271 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 19.3861 | >= 2.5 |
| default probability (SDP) | 0.0332 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 735.4228 cr/day; % days 100; one-mil % 0.0136; max 0.0271.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/LT/quarterly.csv` <- https://www.screener.in/company/LT/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 3974 vs workbook 3358.84; Mar 2025: screener 6156 vs workbook 5497.26; Jun 2025: screener 4318 vs workbook 3617.19; Sep 2025: screener 4678 vs workbook 3926.09 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 61555.0 | 21.0 | 7917.0 | 13.0 | 1101.0 | 5555.0 | 4099.0 | 24.69 |
| Dec 2024 | 64668.0 | 17.0 | 7898.0 | 12.0 | 968.0 | 5333.0 | 3974.0 | 24.43 |
| Mar 2025 | 74392.0 | 11.0 | 9876.0 | 13.0 | 1610.0 | 8014.0 | 6156.0 | 39.97 |
| Jun 2025 | 63679.0 | 16.0 | 8024.0 | 13.0 | 1357.0 | 5860.0 | 4318.0 | 26.3 |
| Sep 2025 | 67984.0 | 10.0 | 8513.0 | 13.0 | 1384.0 | 6336.0 | 4678.0 | 28.54 |
| Dec 2025 | 71450.0 | 10.0 | 9190.0 | 13.0 | -350.0 | 5370.0 | 3825.0 | 23.37 |
| Mar 2026 | 82762.0 | 11.0 | 10419.0 | 13.0 | 1647.0 | 8410.0 | 6133.0 | 38.71 |
| Jun 2026 | 67942.0 | 7.0 | 8149.0 | 12.0 | 2377.0 | 6922.0 | 4988.0 | 29.97 |
| Sep 2026 | 78750.0 | 16.0 | 8814.0 | 11.0 | 2306.0 | 7641.0 | 5949.0 | 37.81 |

## 3. Return since the last rebalance

- infra: 8.2% (2026-09-16 -> 2026-12-03); vs benchmark 1.5 pp; contribution 0.62 pp; sub-sector -10.0 pp; stock-specific 11.4 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: 7.1% (2026-09-17 -> 2026-12-03); vs benchmark 1.0 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/LT/Q2FY27/`)

Call: 2026-11-02; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87872.pdf

**Summary**

Management framed the quarter as one of strong execution and expanding strategic optionality, even as margins faced near-term pressure. Quarterly order inflow hit a record Rs 1.48 trillion and the order book rose 28% year over year to Rs 8.54 trillion, while group revenue climbed 16% to Rs 787 billion on conversion of the backlog rather than one-off gains. International work remained a major contributor, with overseas exposure at 54% of the order book, and management highlighted continued strength in the Middle East alongside a new six-year hydrocarbon framework in Oman that supports a future bid pipeline of roughly USD 6-7 billion. At the same time, EBITDA margin was lower because of a heavier mix of lower-margin PPM business, supply chain inflation and projects not yet at margin-recognition thresholds, although working capital improved to a record low of 1.7%. Management also emphasized growth investments in AI data centers, semiconductors and electronics. Near term, it reaffirmed FY27 guidance for 10% to 12% revenue and order inflow growth and a 7.8% EBITDA margin target for the PPM portfolio.

**Positives**

- **Strong Order Momentum and Backlog Visibility**: The company delivered exceptionally strong order performance, including record quarterly order inflow of Rs 1.48 trillion and record PPM inflows of Rs 1.26 trillion, supported by large wins across hydrocarbons, CarbonLite, infrastructure, and manufacturing. The total order book rose 28% year on year to Rs 8.54 trillion, while the core business prospects pipeline remained healthy at about Rs 10.3 trillion for the next six months. The backlog is diversified across domestic and international markets, with meaningful exposure to Energy Green and a rising private-sector mix, which supports strong revenue visibility and execution momentum over the coming quarters.
- **Hydrocarbon Market Share Gains and Improved Project Economics**: The Hydrocarbon business strengthened its position through selection as one of four contractors under a six-year EPC framework agreement with Petroleum Development of Oman, creating access to major capital investment opportunities in Oman. The segment also benefited from a major NTPC CarbonLite award and a healthy future pipeline, while execution remained resilient in the Middle East and India. Profitability improved as project issues tapered off, hydrocarbon margins rose year on year, and incremental logistics costs were largely passed through to customers, limiting margin pressure despite a difficult external environment.
- **Rapid Expansion in Energy Green and Offshore Wind**: The Energy Green segment posted strong execution-led growth, with quarterly revenue rising 43% year on year to Rs 115 billion as large solar projects commenced and offshore wind activity ramped up. The first offshore wind orders are now moving from booking into execution, improving revenue recognition and broadening the company’s renewable footprint. The segment also carries a sizable opportunity set across solar, onshore wind, and offshore wind, with management indicating that offshore wind should become a meaningful contributor to growth versus FY26.
- **Build-Out of AI Data Center and Technology Infrastructure**: The company is making a significant strategic push into AI infrastructure through a reorganization of the data center business under a dedicated subsidiary structure and a major build-out in Chennai. The planned facility is designed for more than 10,000 NVIDIA B300 GPUs, with commissioning targeted for January 2027 and a long-term deployment agreement already in place with a major AI customer. Management also outlined a broader plan to expand AI data center capacity to more than 100 MW over the next 1.5 to 2 years, signaling a sizable future growth platform in digital infrastructure.
- **Semiconductor Platform Scaling Toward Commercialization**: The semiconductor business expanded its technology platform with 40 products and platforms across power, compute, connectivity, and analog, including its first 1,200-volt silicon carbide MOSFET platform. Strategic partnerships with technology and manufacturing collaborators are helping accelerate SiC development and indigenous semiconductor manufacturing capabilities for domestic and global markets. The business is also transitioning from intellectual property creation toward monetizing designs and chips, with management expecting revenue traction within the next one to two quarters.
- **Electronics and Advanced Manufacturing Capacity Expansion**: The Electronics Products & Systems business secured an initial BESS order and began capacity expansion at Kanchipuram to support battery storage assembly and integration. It also advanced industrial automation development and reached production readiness for EV traction motors, with commercial production scheduled for Q3 FY27. These developments indicate continued capability build-out in energy storage, automation, and EV mobility, all of which support future commercialization and diversification.
- **Resilient Revenue Growth Driven by Execution**: The company generated strong top-line growth through disciplined execution across core businesses, with group revenue rising 16% year on year to Rs 787 billion and PP&M revenue increasing 20% to Rs 584 billion. Energy-related projects, including conventional and solar, along with financial services, were key drivers, while international business accounted for a majority of sales. This shows the company is converting its large order book into revenue effectively despite logistics and supply-chain challenges.
- **Improving Profitability and Cash Generation**: Profitability and cash generation improved meaningfully, with group PAT rising 33% year on year to Rs 52 billion, supported by higher activity in Projects-Products & Manufacturing, treasury income, and better working capital management. Core cash generation exceeded Rs 10,000 crores in the first half, while collections and operating cash flow excluding financial services also improved sharply. These trends highlight stronger conversion of earnings into cash and a healthier financial profile.
- **Exceptional Working Capital Strength and Balance Sheet Liquidity**: Working capital performance was a clear strength, with group net working capital falling to a record low of 1.7% and the PPM portfolio at a favorable negative level. Gross working capital improved from 52% to 48%, supported by customer advances, milestone billing, and timely collections across domestic and international markets. The group also holds almost Rs 1 lakh crore of cash and temporary surplus, providing substantial liquidity and flexibility to fund growth initiatives while maintaining financial discipline.
- **Healthy Infrastructure and Utilities Execution Pipeline**: Infrastructure and Utilities continued to show strong long-term visibility, with an order book of Rs 3.61 trillion and an average execution cycle of about 29 months. The segment also has a sizable six-month prospects pipeline of Rs 5.84 trillion across transportation, heavy civil, buildings, power transmission, metals, and water treatment. Revenue grew 6% year on year, driven by improved execution in domestic private-sector projects and select international civil infrastructure work, reinforcing the durability of the underlying business mix.
- **Constructive Outlook in Defense and Realty**: Defense prospects improved, with management describing the pipeline as more reassuring and expecting order conversion to begin in the near term, particularly in marine systems and armored platforms. The AMCA project is expected to go out for bid soon, adding another potential growth catalyst. In real estate, the company reaffirmed that its 71 million square feet development portfolio remains intact under the Lakshya L31 strategy and continues to pursue attractive land acquisitions, supporting future development optionality.

**Negatives**

- **Geopolitical and supply-chain disruption risk**: The company continues to face a difficult external operating environment marked by heightened geopolitical uncertainty, especially from the West Asia conflict, alongside volatile oil prices, energy-market instability, logistics disruptions, and higher input and financing costs. These pressures are already affecting execution in parts of the portfolio and are expected to remain a near-term risk, with Middle East shipments, renewable project inputs, and broader trade flows all vulnerable to delays and added costs.
- **Margin compression from cost inflation and unfavorable mix**: Profitability has weakened as margins declined across several businesses due to a less favorable revenue mix, particularly a higher share of lower-margin PP&M revenues, along with cost inflation in key project areas such as Water & Effluent Treatment and supply-chain-related pressures. Group EBITDA margin excluding other income fell to 8.7% from 10.0% a year earlier, while PP&M margin also slipped to 7.0%, reflecting both input-cost pressure and projects that have not yet reached margin recognition thresholds.
- **Infrastructure and Utilities execution pressure from WET projects**: The Infrastructure and Utilities segment remains under sustained margin and execution pressure, driven primarily by Water and Effluent Treatment projects. These jobs are suffering from time and cost overruns, delayed claim conversion, and continued execution difficulty, which has kept segment EBITDA margin at 5.7% versus 6.2% in the prior year. Even with some funding resumption on projects, management expects this weakness to persist until claims are realized and project execution improves.
- **Renewables booking, logistics, and revenue deferral risk**: The Energy Green business is facing a materially softer order inflow profile, with inflows down 45% year on year to Rs 66 billion mainly because certain Middle East solar projects were deferred. At the same time, renewable execution is being slowed by module sourcing delays, long material lead times, and higher logistics costs, especially where inputs must come from China. Management expects some revenue deferment and is managing the issue through delayed dispatches and customer reimbursement discussions, indicating that timing risk remains a meaningful headwind.
- **Middle East project delivery constraints**: Middle East operations remain exposed to logistics bottlenecks that can delay fabricated equipment movement from yards to project sites and slow revenue conversion. While the company believes some incremental logistics costs can be passed through to customers, these disruptions still threaten delivery timing and could pressure execution in hydrocarbon, power transmission, and renewable projects. The issue is most acute in solar work, where imported module availability and shipping constraints create the greatest risk of deferred recognition.
- **Segment-specific margin pressure from project mix and timing effects**: Several businesses are seeing temporary but real margin pressure from project mix and recognition timing. CarbonLite Solutions and MRU margins normalized from unusually favorable prior-year claims, while large CarbonLite projects still below margin recognition thresholds also weighed on results. Realty revenue and margin were hurt by lower residential unit handovers, and Technology Platforms & Services margins were pressured by salary hikes and adverse foreign exchange movements. Together, these factors show that reported profitability remains sensitive to timing and mix effects across the portfolio.

**Plans / guidance**

- Management will use the earnings call to review key highlights for Q2 FY27 and then move to Q&A, with the presentation already uploaded to the stock exchange.
- The company is reorganizing its data center business under Vyoma.AI Limited, housing colocation in the subsidiary and placing AI compute operations under LTN Compute Private Limited, which is building an AI factory in Chennai with planned capacity of over 10,000 NVIDIA B300 GPUs and a long-term deployment agreement with Together AI; commissioning is targeted for January 2027.
- The data center strategy includes about USD 750 million for 10,000 NVIDIA GPUs at the current 30 MW Chennai facility, plus an additional 50 MW AI data center nearby, with total planned AI capacity potentially reaching more than 100 MW over the next 1.5 to 2 years through a mix of civil construction and GPU investment.
- Management expects the semiconductor business to move from intellectual property development toward selling designs and chips in the near term, with revenue traction anticipated within the next one to two quarters.
- The divestment of L&T Metro Rail (Hyderabad) Limited is now expected to close by December 31, 2026, versus the previously communicated September 30 timeline.
- The prospects pipeline for the PPM core business for the remaining six months of FY27 is approximately Rs 10.3 trillion, nearly unchanged from last year, with Energy Green prospects at Rs 2.04 trillion versus Rs 0.93 trillion last year and Manufacturing and Products prospects at Rs 0.33 trillion versus Rs 0.29 trillion last year.
- Infrastructure & Utilities has a remaining six-month prospects pipeline of about Rs 5.84 trillion, including Rs 4.59 trillion of domestic prospects and Rs 1.25 trillion of international prospects across transportation infrastructure, heavy civil, buildings and factories, power transmission and distribution, metals and minerals, and water and effluent treatment.
- Energy Conventional has a future opportunity pipeline of about Rs 2.07 trillion over the remaining six months of FY27, led by Rs 1.67 trillion of Hydrocarbon prospects and Rs 0.40 trillion of CarbonLite Solutions prospects.
- Energy Green has a prospects pipeline of Rs 2.04 trillion, comprising Rs 1.47 trillion of solar EPC prospects, Rs 0.19 trillion of onshore wind prospects, and Rs 0.38 trillion of offshore wind prospects, mainly in Europe.
- Manufacturing & Products has a remaining six-month prospects pipeline of around Rs 325 billion, including Rs 284 billion from Precision Engineering and Electronics and about Rs 40 billion from Heavy Engineering.
- Management expects first-half group order inflows to continue sustaining momentum into the second half, with a healthy Rs 10 trillion prospects pipeline supporting FY27 order inflow guidance of 10% to 12%.
- Domestic execution is expected to improve across Residential, Commercial, Precision Engineering and CarbonLite Solutions, supporting stronger revenue conversion over the balance of the year.
- The company reiterated confidence in FY27 revenue growth of 10% to 12% and in meeting its 7.8% EBITDA margin target for the PPM portfolio.
- Management expects full-year net working capital to finish below the earlier 10% guidance, although the ratio may moderate somewhat as operating volumes and revenue targets rise.
- Solar project awards were delayed in the first two quarters, but bidding activity has picked up materially and management expects ordering momentum to recover in the second half, especially in quarters three and four, with overseas solar prospects also expected to regain traction.
- Offshore Wind is entering its first full year of execution and is expected to be a meaningful growth contributor versus FY26, while quarterly segment revenue in Energy Green will continue to be driven more by solar than offshore wind as offshore activity ramps in coming quarters.
- Revenue recognition in the Renewable business may be pushed out by material procurement delays and higher logistics costs, with management expecting to offset part of any shortfall through other domestic and international projects.
- A major part of the hydrocarbon order book relates to newly won large onshore and offshore orders, with roughly 60% from these new orders and execution expected to reach the threshold in Q4 and beyond.
- Defense opportunities appear to be improving after DAC approvals, with order inflow conversion expected to begin in the third quarter and most likely by year-end.
- Solar-related project deferments were observed, but management expects solar order inflow momentum to improve in the second half.

**Delivered this quarter (executed actions)**

- {'executed_actions': 'L&T Hydrocarbon was selected as one of four contractors under a 6-year EPC framework agreement with Petroleum Development of Oman, strengthening its position in Oman’s hydrocarbon sector and improving access to major capital investment opportunities under PDO’s program.'}
- {'executed_actions': 'The data center business was reorganized under Vyoma.AI Limited, with colocation housed in the subsidiary and AI compute operations placed under LTN Compute Private Limited, which is building an AI factory in Chennai with more than 10,000 NVIDIA B300 GPUs and a long-term deployment agreement with Together AI; commissioning is targeted for January 2027.'}
- {'executed_actions': 'The semiconductor subsidiary unveiled 40 products and platforms across power, compute, connectivity and analog technologies, including its first 1,200-volt silicon carbide MOSFET platform, while partnerships with Azuremoto Technologies and Tata Electronics were formed to advance SiC, power semiconductor solutions and indigenous manufacturing.'}
- {'executed_actions': 'The Electronics Products & Systems business secured an initial BESS order and began capacity expansion at the Kanchipuram facility to support assembly and integration of Battery Energy Storage System solutions, while also advancing product development in industrial automation and achieving production readiness for EV traction motors.'}
- {'executed_actions': 'The company signed an agreement to divest its entire stake in L&T Metro Rail (Hyderabad) Limited to Hyderabad Metro Rail Limited, with the expected completion date revised from September 30 to December 31, 2026.'}
- {'executed_actions': 'Quarterly order inflow reached a record Rs 1.48 trillion, up 28% year over year, driven by ultra mega and mega orders across offshore, onshore hydrocarbons and CarbonLite businesses in Energy Conventional; PPM order inflows also reached a record Rs 1.26 trillion.'}
- {'executed_actions': 'PPM core business order inflows reached a record Rs 1.26 trillion, up 32% year over year, with domestic inflows rising 49% and international inflows rising 24%; international orders represented 62% of the portfolio mix versus 66% in the prior-year quarter.'}
- {'executed_actions': 'The total order book, including Realty, increased 28% year on year to Rs 8.54 trillion as of September 2026, with 46% domestic and 54% international exposure and an average execution period of 33 months.'}
- {'executed_actions': 'The domestic PP&M order book stood at Rs 3.72 trillion, with private sector orders increasing to 39% from 30% in September 2025, driven by wins in CarbonLite Solutions, residential and commercial buildings, factories, metals and minerals, and select awards in heavy civil infrastructure, transmission lines and airports.'}
- {'executed_actions': 'Seven percent of the total order book was funded through bilateral and multilateral agencies, slow-moving orders were around 1% of the overall book, and order deletions during the quarter were below Rs 10 crores.'}
- {'executed_actions': 'Group revenues rose to Rs 787 billion, up 16% year over year, supported by strong execution across Energy-related projects and healthy growth in Financial Services; international revenue accounted for 58% of total revenues.'}
- {'executed_actions': 'PP&M revenue reached Rs 584 billion, up 20% year on year, driven by strong execution across the Energy portfolio, progression of recently secured Ultra Mega projects, and continued conversion of the expanded order book into revenue despite logistics and supply chain challenges.'}
- {'executed_actions': 'Group PAT increased 33% year over year to Rs 52 billion, led by a pickup in activity across the Projects-Products & Manufacturing portfolio, higher treasury income, and funds released through improved working capital management.'}
- {'executed_actions': 'Net working capital improved to a record low of 1.7% as of September 26, down from 4.1% as of March 26, supported by a reduction in gross working capital to 48% from 51.7% and customer advances received against recently secured large orders.'}
- {'executed_actions': 'Group-level collections excluding financial services rose to INR740 billion in Q2 FY27 from INR600 billion a year earlier, while cash flow from operations excluding financial services increased to INR128 billion from INR48 billion.'}
- {'executed_actions': 'Infrastructure and Utilities delivered order inflows of Rs 355 billion in the quarter, down 13% year on year, with major orders in airports, power transmission and distribution, ferrous metal plants, data centers, and public buildings.'}
- {'executed_actions': 'The Infrastructure and Utilities order book stood at Rs 3.61 trillion as of September 26, with an average execution cycle of approximately 29 months.'}
- {'executed_actions': 'Infrastructure and Utilities revenue increased 6% year on year, supported by improved execution across domestic private sector projects and steady execution in select international civil infrastructure work.'}
- {'executed_actions': 'Energy Conventional order inflows rose to Rs 784 billion during the quarter, more than doubling year on year, reflecting strong booking momentum across the segment.'}
- {'executed_actions': 'The Hydrocarbon business saw strong traction in the Middle East and India, particularly in offshore work, and CarbonLite Solutions secured a mega order from NTPC for the main plant package of the 2 x 800 MW Lara Stage-III thermal power project.'}
- ... more in `stocks/LT/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as one of strong order momentum, record backlog visibility and continued portfolio reshaping, even as execution timing and mix weighed on near-term revenue and margins. Group order inflows rose 14% year on year to Rs. 1,080 billion, while the order book climbed 27% to Rs. 7.79 trillion, with international business taking a larger share. Demand was especially strong in infrastructure and utilities, where inflows more than doubled, and in energy-green, where offshore wind and HVDC wins added to a pipeline across solar and wind. Management emphasized that private capex was increasingly supporting domestic wins, while the backlog remained healthy with very limited slow-moving orders. At the same time, revenue growth slowed to 7% and EBITDA margin eased to 9.0% because of weaker execution in some projects, supply chain disruptions, forex impacts and higher credit provisions, though PAT still rose 14% to Rs. 41 billion. Management also highlighted improved working capital discipline and ongoing portfolio rationalization under Lakshya 2031. For FY27, it reaffirmed revenue growth guidance of 10% to 12% and said the pipeline for the rest of the year remains healthy.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 7.3 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / EPC / infra

**MGS (management narrative): 9** (previous 8)
- Record quarterly order inflow of Rs 1.48 trillion delivered; total order book up 28% YoY to Rs 8.54 trillion, indicating step-change backlog visibility
- Backlog conversion evidenced by group revenue up 16% YoY to Rs 787 billion and PP&M revenue up 20% to Rs 584 billion
- Six-year EPC framework selection with Petroleum Development of Oman, giving access to an estimated USD 6–7 billion bidding pipeline
- Energy Green execution ramp with revenue up 43% YoY to Rs 115 billion as first offshore wind orders move from booking to execution
- Hydrocarbon business strengthening with margins improving YoY (to 7.5%) and large wins across offshore/onshore and NTPC CarbonLite award
- Record-low group net working capital at 1.7% supports faster execution and cash-backed growth; core cash generation exceeded Rs 10,000 crore in H1
- Strategic optionality expanding with AI data center build (10,000 NVIDIA B300 GPUs; long-term deployment agreement with Together AI; commissioning targeted Jan-2027) and semiconductor platform readying for near-term monetization
- FY27 guidance for 10–12% revenue and order inflow growth reaffirmed alongside a 7.8% EBITDA margin target for PP&M

**RSS (risks from the call): 6** (previous 6)
- Group EBITDA margin (ex other income) declined to 8.7% from 10.0% YoY; PP&M margin slipped to 7.0% due to less favorable mix and cost inflation
- Water & Effluent Treatment driving execution difficulties and time/cost overruns; Infra & Utilities segment EBITDA margin at 5.7% vs 6.2% YoY, with management expecting pressure to persist until claims are realized
- Energy Green order inflows down 45% YoY (Rs 66 billion) due to Middle East solar deferrals; management flags renewable revenue deferment risk
- Heightened geopolitical/logistics risks in West Asia impacting shipments and potentially delaying revenue recognition, especially in solar
- Mitigations articulated but still developing: partial pass-through of logistics costs, reimbursement discussions with customers, and offsetting via other projects
- No legal/regulatory or governance issues acknowledged; strong liquidity (~Rs 1 lakh crore cash/temporary surplus) and record-low NWC provide buffer but do not fully neutralize operational margin/timing risks

**BOS (brokers' opinion): 8** (previous 8)
- Cross-broker Buy stance with upside: Motilal Oswal TP INR 4,700 (+14%), ICICI Securities TP INR 4,450 (+21%) on an upgrade, Emkay TP INR 4,450 (+21.3%)
- Differentiated capacity/catalyst: yard-based modular fabrication strategy at Hazira/Kattupalli to serve HVDC/thermal/nuclear with planned HVDC-related capex of ~INR 50bn and existing boiler/turbine capacity of 4.8–5 GW targeted to scale
- Execution-backed visibility: record order book ~INR 8.5trn and prospects pipeline ~INR 10trn (ICICI/Emkay), with named large thermal orders from NTPC/Adani/Torrent (INR 250/230/180bn) underpinning backlog conversion
- Collections/working-capital improvement cited as a near-term enabler: NWC/sales at ~1.7% (ICICI), supporting cash conversion and execution momentum
- Explicit, model-tied thesis: brokers anchor to margin recovery (core EPC ~8.0%/8.4%/8.6% FY27–29E) and SoTP frameworks (e.g., Motilal 25x Dec’28E core, ICICI 30x FY28E) contingent on continued order conversion and execution

**BRS (brokers' risks): 7** (previous 7)
- Geopolitical/collection exposure flagged: Emkay notes ~40% of order book in the Middle East, elevating regional and receivables risk
- Concentration/timing risk on mega projects: Motilal highlights that delays or cancellations of large NTPC/Adani/Torrent thermal/HVDC orders would materially impact inflows and revenue trajectory
- Segment-specific deferments: ICICI/Emkay flag deferrals in Solar within Energy–Green and early-stage, lower-margin orders driving near-term margin pressure
- Working-capital and cash-flow sensitivity: Motilal/ICICI point to periodic WC absorption and dependence on collections, with leverage/cash generation at risk if WC deteriorates
- Broker sentiment remains aligned on Buy with no governance or enforcement actions cited, indicating risks are operational/executional rather than credibility-related

**NPS (news positives): 8** (previous 9)
- Dec 1: Mega defence order — GRSE awards L&T construction of two next‑gen corvettes valued at INR 100–150 billion, a large, company‑specific order book addition
- Nov 25–26: 300 MW / 900 MWh BESS project at Khavda, Gujarat (LTEPS + Renewable) tagged ‘significant’ at INR 10–20 billion; shares rose up to 2.1% on the news
- Nov 23: ‘Large’ AI cluster deployment order estimated at INR 25–50 billion, marking traction in digital/AI infrastructure
- Nov 9: Noida Metro Aqua Line extension ‘significant’ order (INR 10–25 billion) for 15.1‑km viaduct and 10 stations, adding to transport infra pipeline
- Oct 27: Dhaka Metro Line‑1 systems packages (with Sumitomo) valued INR 50–100 billion, expanding international rail systems footprint
- Oct 5: PT&D ‘mega’ EPC orders totalling INR 100–150 billion across India/international markets to strengthen grid and renewable evacuation

**NNS (news negatives): 6** (previous 6)
- Oct 13: BMC issued a show‑cause notice to L&T/HCC JV on Mumbai Coastal Road for using unauthorized excavation debris, termed a ‘serious violation’; demanded explanation and cessation of non‑compliant work — a formal municipal regulatory action on a key project
- Sep 7: L&T paused electrolyser capacity expansion (400 MW to 1 GW) at Hazira due to weak green H2 demand, deferring planned INR 4.5–5.5 billion capex (INR 2.93 billion already invested) — a setback in a nascent business line
- Oct 28/27 coverage: EBITDA margin contracted 130 bps YoY to 8.7%; projects segment margin dipped 52 bps to 6.3%, with cited cost/supply chain pressures and water business slowdown — genuine operating headwinds
- Nov 26: Risk/valuation piece flags D/E of 1.12 (FY26) and elevated multiples (PE ~27.5, PB ~5.1), indicating heightened sensitivity to rates and expectations, albeit more evaluative than event‑driven

## 6. Broker reports (S3 `aiBrokerReport_output/LT/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-10-28** (Q2FY27): Buy; TP 4450 (previous 4040); CMP 3665  [`Main_LT_Q2FY27_8135efc2b1f2359866086fc3.json`]

Thesis: Larsen & Toubro's investment case rests on a record order book and a large prospects pipeline that together provide execution visibility; the report highlights an order book at INR 8.5trn and a prospects pipeline of INR 10trn. Management has maintained guidance for ~10-12% order/revenue growth and core margin guidance of ~7.8%, while improvements in collections have reduced NWC/sales to 1.7%, supporting cashflow. The upgrade to BUY with a revised TP of INR 4,450 reflects an SoTP valuation and a higher multiple driven by improved execution. The thesis is contingent on continued conversion of the pipeline and margin recovery in H2; failure on those fronts would undermine the thesis.

Catalysts: Robust order inflows and a record order book (OB at INR 8.5trn); Large prospects pipeline (INR 10trn) providing execution visibility; Improved execution and collections reducing NWC/sales to 1.7%; Wins in international large contracts (enabling participation in major projects)

Risks: Subdued execution leading to margin pressure; Lower-than-estimated order inflows; Rising input prices and higher logistics costs; Project timing risk and deferral of large solar projects (Energy-Green segment)

**Motilal Oswal, 2026-11-30** (Q2FY27): Buy; TP 4700 (previous None); CMP 4111  [`Main_LT_Q2FY27_a3d7469519f425410533b35c.json`]

Thesis: LT’s investment case rests on its heavy engineering and modular fabrication capability (Hazira/Kattupalli) combined with plans to scale boiler and turbine capacity (currently c.4.8-5 GW) and expand exports to the Middle East and nuclear/energy-transition projects. The firm has a large prospect pipeline and management guidance underpins strong order inflows and revenue CAGR assumptions (core E&C order inflow/revenue growth assumptions explicitly stated by the broker), with core EPC margins expected to normalise around the mid-single digits to high-single digits in outer years. The brokerage values the core business on a 25x Dec'28E EPS multiple to arrive at a revised TP of INR4,700 and maintains BUY, implying the call is predicated on continued conversion of the prospect pipeline into awarded contracts and timely execution.

Catalysts: Conversion of the strong prospect pipeline into confirmed order inflows; Ramp-up of modular fabrication and export platform activity from Hazira/Kattupalli; Execution and monetisation of large thermal and HVDC orders awarded to the yards; Capacity scaling of boiler and turbine manufacturing (management target to increase capacity); Stronger tender wins in core E&C and improved private-sector share of orderbook; Realisation of subsidiary valuations and holding-company discount crystallisation in a roll-forward to Mar'29 TP

Risks: Slowdown in order inflows; Delays in completion of mega and ultra-mega projects; Sharp rise in commodity prices; Increase in working capital; Increased competition

**Emkay Global Financial Services Ltd., 2026-10-28** (Q2FY27): Buy; TP 4450 (previous None); CMP 3670  [`Main_LT_Q2FY27_a6820e7c362fc8b338023612.json`]

Thesis: Emkay's Buy call is built on a SoTP-based target price of Rs4,450 driven by the core construction business and listed service stakes, and is underpinned by a large, growing order backlog and continued execution in PP&M and Hydrocarbon segments. 2QFY27 operational results were largely inline with estimates but EBITDA expansion was muted due to margin pressure and an adverse revenue mix toward lower-margin PP&M. Management remains confident on double-digit order inflow conversion and has issued guidance for mid-single-digit to double-digit revenue growth and stable margins in FY27, supporting the medium-term earnings trajectory. The thesis depends on continued execution of current large orders and monetisation of backlog alongside stable international market conditions.

Catalysts: Robust order inflow and a large order backlog that supports revenue visibility and potential margin recovery if execution accelerates.; Better-than-expected execution in PP&M and Hydrocarbon/CarbonLite segments which can lift margins.; Conversion and ramp-up of Offshore Wind and Solar execution in Energy–Green which improves segmental revenue mix.; Strong international order share in several segments that can enhance revenues if execution and forex are stable.; Management's guidance and confidence on topline growth and stable PP&M margins which, if met, supports upward estimate revisions.; SoTP valuation dominated by core construction and listed services — better valuation of these assets or stake monetisation would be positive.

Risks: High exposure to the Middle East (noted as ~40% of total order book) which can amplify geopolitical or collection risks.; Adverse revenue mix shifting toward lower-margin PP&M that compresses overall margins.; Cost pressures in WET projects and projects yet to reach margin recognition, delaying profitability recovery.; Order deferments in select segments (e.g., Infrastructure & Utilities) that can slow revenue conversion.; Deferral of orders in the Solar business within the Energy–Green segment reducing near-term inflow visibility.; Execution risk on large, international orders where early-stage projects carry lower margins and timing uncertainty.

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 4400; LKP Securities Limited: Buy TP 4570; JM Financial Institutional Securities Limited: Buy TP 4640; PL Capital: Buy TP 4425

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/LT/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-08 [Residential Construction Orders in Mumbai Metropolitan Region; +0.85/-0.05]: Larsen and Toubro Ltd secured two significant orders for residential construction projects in the Mumbai Metropolitan Region, with the total order value estimated between 10 to 25 billion rupees. These orders reinforce L&T's strong position in the residential construction sector and contribute positively to its order book and revenue visibility.
- 2026-12-08 [Joint Venture with Torrent Power for Green Hydrogen Projects; +0.9/-0.03]: Larsen and Toubro's energy arm, L&T Energy Green Tech Ltd, entered into a joint venture with Torrent Power to develop green hydrogen and ammonia projects in India. The JV aims to establish a 10,000 tonnes per annum green hydrogen facility at the Panipat refinery, incorporating electrolysis technology and renewable energy. Torrent Power will invest 1.30 billion rupees for a 49% equity stake, with L
- 2026-12-02 [L&T Secures Major Navy Shipbuilding Order; +0.85/-0.05]: Larsen & Toubro Ltd has secured a significant order worth Rs.15,000 crore from Garden Reach Shipbuilders & Engineers Ltd (GRSE) for the construction of two next-generation corvettes (NGCs) for the Indian Navy. This subcontract is part of a larger Rs.53,867 crore contract awarded by the defence ministry to GRSE and Goa Shipyard Limited to build eight NGCs, supporting India's self-reliance initiativ
- 2026-12-02 [L&T Wins Major Bengaluru Airport Expansion Contract; +0.8/-0.05]: Larsen & Toubro Ltd has won a major engineering, procurement, and construction (EPC) contract from Bangalore International Airport Ltd (BIAL) for the Phase II expansion of Terminal 2 at Kempegowda International Airport, Bengaluru. The project aims to increase the terminal's passenger handling capacity to 45 million passengers per annum. L&T will undertake structural works, architectural finishes, 
- 2026-12-01 [Mega Order Win for Next-Generation Corvettes; +0.95/-0.0]: Larsen and Toubro Ltd has secured significant 'mega orders' from Garden Reach Shipbuilders & Engineers (GRSE) for the construction of two next-generation corvettes. The total value of these orders is estimated to be in the substantial range of 100 billion to 150 billion rupees, indicating a strong new project pipeline for the company.
- 2026-11-30 [L&T Saudi Arabia Secures Major Steel Tower Supply Contract; +0.8/-0.0]: Larsen & Toubro Saudi Arabia LLC has secured a contract valued at 98,802,000 Saudi Riyals with Al Yamamah Steel Industries Co. The contract involves supplying steel towers for a 380 kV ultra-high voltage line project in the Western Region. This one-year contract is expected to begin impacting financials from the second quarter of 2027.
- 2026-11-26 [L&T Secures Significant Battery Energy Storage System (BESS) Project in Gujarat; +0.9/-0.05]: Larsen & Toubro (L&T) and its subsidiary L&T Electronic Products & Systems (LTEPS) have secured a 'significant' contract, valued between INR 10 billion and INR 20 billion, to develop a 300-MW/900-MWh Battery Energy Storage System (BESS) in Khavda, Gujarat. This project aims to store surplus renewable energy and inject it into the grid during peak demand, enhancing grid stability and power supply f
- 2026-11-25 [Significant Order Win for Battery Energy Storage System; +0.9/-0.0]: Larsen & Toubro (L&T), through its Renewable business and L&T Electronic Products & Systems (LTEPS) units, has secured a significant order to develop a 300 MW / 900 MWh Battery Energy Storage System in Gujarat. The order is valued between 10 billion and 25 billion Indian rupees (approximately $108.11 million). This development led to a positive market response, with L&T's shares rising by up to 2.
- 2026-11-23 [Large Order for AI Cluster Deployment; +0.95/-0.0]: Larsen and Toubro Ltd (LART.NS) has secured a significant order for AI cluster deployment. The value of this large order is estimated to be between 25 billion and 50 billion rupees, indicating new business and growth opportunities for the company in the technology sector.
- 2026-11-11 [Participation in JM Financial Annual India Conference; +0.0/-0.0]: LTM Ltd. (assumed to be Larsen and Toubro Ltd. for this analysis) announced its participation in the JM Financial Annual India Conference - India Xchange 2026. The event included an investor meeting. The detailed text content of the document related to this announcement is not available for further analysis.
- 2026-11-09 [L&T Secures Significant Noida Metro Aqua Line Extension Order; +0.8/-0.0]: Larsen & Toubro's (L&T) Heavy Civil Infrastructure business vertical has secured a 'significant' order from Noida Metro Rail Corporation Ltd (NMRC) for the Aqua Line extension project. The order value is estimated to be between ₹1,000 crore (10 billion rupees) and ₹2,500 crore (25 billion rupees). The project involves the partial design and construction of a 15.1-km elevated metro viaduct across t
- 2026-11-07 [L&T Group's Investment in Vensum Power; +0.8/-0.1]: Larsen & Toubro Group, through Larsen & Toubro Limited, has co-led a EUR9 million (USD10.11 million) Series A financing round for Vensum Power. Vensum Power is a Finland-based deeptech company specializing in software-defined power conversion platforms that reduce electricity losses. This investment will support Vensum Power's transition to mass production by 2027 and its expansion into key applic
- 2026-11-05 [L&T's Strategic Diversification into High-Margin Manufacturing; +0.85/-0.1]: Larsen & Toubro (L&T) is undertaking a significant strategic initiative to expand its manufacturing portfolio beyond its core infrastructure projects. This diversification aims to reduce the company's heavy dependence on project execution, sustain a 12-15% growth rate, and enhance overall profitability by leveraging higher-margin manufacturing businesses (15%+ compared to 8-9% for infrastructure p
- 2026-11-02 [New Orders for Residential and Commercial Developments; +0.95/-0.0]: Larsen & Toubro Ltd has secured multiple new orders for residential and commercial development projects across India. The total value of these orders is estimated to be between 10 billion and 25 billion Indian Rupees.
- 2026-10-28 [Operational Efficiency and Prudent Financial Management; +0.8/-0.1]: Despite some margin pressure in the projects segment (specifically water and effluent treatment projects, which saw a 52 bps dip), L&T's product and manufacturing segment showed strong margin expansion of 226 bps to 15.8%. The company's overall PPM EBITDA margin narrowed slightly by 25 bps to 7.03%, but management maintained its FY27 margin guidance of 7.8%. L&T demonstrated strong financial disci
- 2026-10-28 [Strategic Expansion into New Technologies and Geographies; +0.8/-0.1]: L&T is strategically expanding its business into high-growth technology areas and diversifying its geographical footprint. The product and manufacturing segment is expected to boost profitability with upcoming semiconductor production and the start of commercial production for EV traction motors in Q3. The company also plans to significantly scale its AI data center capacity from 30 MW to 110 MW o
- 2026-10-28 [Strong Q2 FY27 Financial Performance and Order Book Growth; +0.9/-0.0]: Larsen & Toubro reported robust Q2 FY27 results, with net profit surging 33% year-on-year to Rs. 5,202 crore and revenue growing 16% to Rs. 78,750 crore. The company secured record orders worth Rs. 1,47,665 crore, a 28% YoY increase, leading to its highest-ever order book of Rs. 8.5 lakh crore, which provides multi-year revenue visibility. This strong performance led to a 6% jump in L&T's share pr
- 2026-10-27 [Operational Challenges & Geopolitical Headwinds; +0.3/-0.5]: L&T is navigating several operational challenges, including a slowdown in its water business (with orders worth approximately ₹40,000 crore) due to the weak financial health of Indian states, leading to intermittent project execution. Geopolitical headwinds, particularly the West Asia conflict, have caused delays in material shipments, extending project execution timelines and increasing costs. Ri
- 2026-10-27 [Strategic Business Realignment & Divestments; +0.6/-0.1]: L&T has undertaken a strategic realignment of its portfolio effective April 1, 2026, under the Lakshya 2031 plan to enhance strategic focus and operational agility. This includes renaming segments (e.g., Infrastructure Projects to Infrastructure & Utilities, Energy Projects to Energy - Conventional), carving out new segments like Energy - Green, and reclassifying others. The company is also in the
- 2026-10-27 [Q2 Financial Performance & Growth Drivers; +0.6/-0.3]: Larsen & Toubro reported a strong Q2 FY27 performance, with consolidated net profit attributable to shareholders rising 33% year-over-year to ₹52.02 billion. Consolidated revenue from operations climbed 16% year-over-year to ₹787.5 billion. Six-month consolidated net cash generated from operating activities jumped 51% year-over-year to ₹57.51 billion. The profit growth was primarily driven by heal
- 2026-10-27 [Strong Order Inflows & Order Book; +0.95/-0.0]: L&T secured significant new orders in Q2 FY27, with order inflows rising 28% to ₹1.48 trillion ($15.56 billion). A substantial 63% of these new inflows came from international markets, contributing to a record consolidated order book of ₹8.5 trillion. Key contributions were noted from hydrocarbon (onshore and offshore), public spaces, airports, power transmission and distribution, and CarbonLite S
- 2026-10-27 [Strategic Business Expansion & Divestments; +0.7/-0.0]: L&T is strategically expanding its defence technology business, which focuses on drones and unmanned systems, with an expectation for revenue to triple over the next five years, leveraging growing opportunities in India's defence sector. The company has also realigned its reporting segments (Infrastructure & Utilities, Energy - Conventional & Green, Manufacturing & Products, Technology, Platforms 
- 2026-10-27 [Q2 Financial Performance & Outlook; +0.9/-0.05]: Larsen & Toubro (L&T) reported a strong Q2 FY27 with consolidated net profit attributable to shareholders rising 33% year-over-year to ₹52.02 billion (5202.10 Crore). Consolidated revenue from operations climbed 16% year-over-year to ₹787.50 billion (78749.94 Crore). Six-month consolidated net cash generated from operating activities jumped 51% to ₹57.51 billion. This robust performance was driven
- 2026-10-27 [Major Order Wins - Dhaka Metro; +0.85/-0.05]: Larsen & Toubro (L&T) secured major design & build orders for two key system packages of the Dhaka Mass Rapid Transit Development Project (Line 1) in Bangladesh. These orders, valued between 50 billion to 100 billion rupees (or over 5,000 crore rupees), include track works, electrical systems, signaling, telecommunications, and Platform Screen Doors (PSDs) for Bangladesh's first underground metro 
- 2026-10-27 [Business Challenges & Headwinds; +0.05/-0.8]: An L&T executive highlighted a slowdown in the company's water business as a major concern. Additionally, rising logistic costs, input costs, and wages due to international disruptions are identified as significant headwinds impacting the company's operations.
- ... 24 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / epc): YoY; vs the FY inflow guide. row in B: 1477 Rs bn (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / epc): order book / TTM revenue; share from government and from slow-moving projects. row in B: 8535 Rs bn (Q2 FY27, ok)
- **Revenue growth vs guidance** (`revenue_growth`, shared; infra / epc): execution vs the FY guide. row in B: 16% % (Q2 FY27, ok)
- **EBITDA margin vs guidance** (`ebitda_margin`, shared; infra / epc): core EPC margin. row in B: 8.7% % (Q2 FY27, ok)
- **Working capital** (`nwc_pct_revenue`, shared; infra / epc): NWC % of revenue; government receivables; arbitration claims. row in B: 1.7% % (30-Sep-26, ok)
- **Net debt** (`net_debt`, shared; infra / epc): standalone net debt trend. row in B:   (Q2 FY27, not_disclosed)
- **DC order inflow and book** (`dc_order_inflow_book`, shared; ai_dc / construction_mep): DC-related orders (MEP, EPC, pre-engineered buildings). row in B:   (Q2 FY27, not_disclosed)
- **Own DC assets (Techno)** (`own_dc_assets_mw`, shared; ai_dc / construction_mep): MW built / operated in the DC platform. row in B: 30 MW MW (Q2 FY27, ok)
- **Execution and margin** (`execution_margin`, shared; ai_dc / construction_mep): as for Infra EPC. row in B: 5.7% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

