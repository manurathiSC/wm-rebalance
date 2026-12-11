# CGPOWER: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**CG Power and Industrial Solutions Limited**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/CGPOWER/`.

- **infra** (SCTR_0005): held, start weight 5.65%; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.44%; sub-sector **electrical_infra** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/CGPOWER.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: CGPOWER
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
review: "sonnet spot check 2026-12-10, fixes applied"
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/CGPOWER/broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.json", kind: broker, period: "Q2 FY27 result update; FY27E to FY29E estimates; H1 FY27 comments", doc_date: 2026-10-25}
  - {path: "cycles/2026Q4/stocks/CGPOWER/concall/Q2FY27/OverallSummary_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.txt", kind: concall_summary, period: "Q2 FY27 (standalone and consolidated)", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/CGPOWER/concall/Q2FY27/Pos_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.json", kind: concall_summary_pos, period: "Q2 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/CGPOWER/concall/Q2FY27/Neg_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.json", kind: concall_summary_neg, period: "Q2 FY27 and near-term outlook", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/CGPOWER/concall/Q2FY27/Plan_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.json", kind: concall_summary_plan, period: "FY27 to FY28 capex and plans", doc_date: 2026-10-29}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Power systems (transformers, switchgear, circuit breakers, GIS) and industrial systems (motors, railway signalling via GG Tronics) are equipment makers in an order-book upcycle, which fits. Semiconductor (CG Semi G1/G2, Axiro, TOSIL) is a pre-profit OSAT and design venture with losses and no revenue model yet; it does not fit the template and is valued separately (DCF) by the broker."
template_fit_source: "broker p.1, p.2, p.4 (segment table); broker p.9 (Exhibit 15 SoTP)"
segments:
  - {name: "Power systems (power and EHV transformers, switchgear, EHV circuit breakers, GIS, OIP bushings and instrument transformers)", what_it_does: "Transformers and switchgear for utilities, AI and data-centre infrastructure, and exports; plants at Bhopal (T3), Sehore (new, commissioned Sep-26), Nashik (S1, S3, GIS)", share: "Q2 FY27 revenue Rs 17,668 m, 46.5% of segment total 38,036 (d); +41% YoY; EBIT Rs 4,426 m, margin 25.1%", base: "consolidated segment, Q2 FY27", source: "broker p.1; broker p.4 (segment table)"}
  - {name: "Power systems order book and inflow", what_it_does: "Order book Rs 190 bn at Sep-26 (+81% YoY); Q2 inflow Rs 63 bn (+137% YoY); export inflows up about 200% sequentially", share: "order book 190 bn", base: "Sep-26, consolidated", source: "broker p.1; concall: Pos_CGPOWER_Q2FY27 (Power Systems bullet) (Rs 6,258 cr inflow, Rs 18,964 cr backlog)"}
  - {name: "Industrial systems (motors and other industrial products; GG Tronics railway and Kavach)", what_it_does: "Motors (IE3/IE4 launches from Aug-26, IE5+ and permanent magnet in development), other industrial products, railway signalling (GG Tronics), with railway guided flat to slightly down for about a year", share: "Q2 FY27 revenue Rs 18,686 m, 49.1% of segment total (d); +22% YoY; EBIT Rs 1,608 m, margin 8.6%", base: "consolidated segment, Q2 FY27", source: "broker p.2; broker p.4 (segment table)"}
  - {name: "Industrial systems order book", what_it_does: "Standalone industrial order book about Rs 28.5-29 bn; GG Tronics railway order book about Rs 10.7-11 bn (p.2 and p.5 round the same figures differently; rounding only)", share: "not_in_this_document as a share", base: "Sep-26", source: "broker p.2; broker p.5 (management commentary)"}
  - {name: "Semiconductor (CG Semi G1 and G2 units, Axiro, TOSIL)", what_it_does: "OSAT and chip design. G1 customer development ongoing; G2 construction in progress; Axiro near breakeven; TOSIL acquired 100% for Rs 164 m (Aug-26)", share: "Q2 FY27 revenue Rs 1,616 m, 4.2% of segment total (d); EBIT Rs -342 m (margin -21.2%, d)", base: "consolidated segment, Q2 FY27", source: "broker p.4 (segment table); broker p.2 (Semiconductor section); concall: Plan_CGPOWER_Q2FY27 (G2 bullet)"}
  - {name: "Consumer (scale-up named in the concall summary)", what_it_does: "Named as a business being scaled up alongside semiconductor; no description, segment revenue or capex in the documents read", share: "not_in_this_document", base: "n/a", source: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4 (first paragraph of the management section)"}
  - {name: "Others", what_it_does: "Other businesses not described in the documents read", share: "Q2 FY27 revenue Rs 66 m, 0.2% of segment total (d)", base: "consolidated segment, Q2 FY27", source: "broker p.4 (segment table)"}
  - {name: "Standalone company (for concall figures)", what_it_does: "The concall gives standalone numbers; the broker gives only consolidated. Standalone covers the parent business", share: "standalone Q2 FY27 sales Rs 3,505 cr, +32%, which is 92% of consolidated Rs 3,802 cr (d)", base: "standalone vs consolidated, Q2 FY27", source: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4 (first paragraph); concall: Pos_CGPOWER_Q2FY27 (Record Operating Performance bullet)"}
  - {name: "Transformer manufacturing capacity (Sehore, Bhopal T3)", what_it_does: "Sehore plant commissioned Sep-26 (50+ acres, 220 kV to 1,200 kV, peak 35 transformers per month); Bhopal T3 at 65 GVA going to 75 GVA; company says total power transformer capacity about 120 GVA with the greenfield plant", share: "not_in_this_document (no revenue split)", base: "n/a", source: "concall: Pos_CGPOWER_Q2FY27 (Transformer Manufacturing bullet); concall: Plan_CGPOWER_Q2FY27 (T3 and capacity bullets); broker p.1"}
  - {name: "Switchgear capacity (Nashik S1, S3, GIS)", what_it_does: "S1: OIP bushings and instrument transformers to 800 kV, +4,236 units, to 11,436 units (INR 3 bn, 30-36 months); S3: EHV circuit breakers +3,600 units to 10,800 (INR 153 m, 6-9 months); GIS: 228 to 468 equivalent units (INR 446 m, revised from INR 351 m)", share: "not_in_this_document (no revenue split)", base: "n/a", source: "broker p.2 and p.5; broker p.8 (Exhibit 13); concall: Plan_CGPOWER_Q2FY27 (S1, S3, GIS bullets)"}
company_leads_with:
  - {fact: "Consolidated order inflow Rs 85 bn (up 78% YoY); closing order book Rs 236 bn, up 58% YoY", period: "Q2 FY27 / Sep-26", base: "consolidated", source: "broker p.1; concall: OverallSummary_CGPOWER_Q2FY27_6ae4 (Rs 8,485 cr inflow, Rs 23,646 cr backlog)"}
  - {fact: "Power systems order inflow Rs 63 bn, up 137% YoY; order book Rs 190 bn, up 81%; power systems revenue Rs 17,668 m, up 41%, EBIT margin 25.1% (up 440bp YoY)", period: "Q2 FY27 / Sep-26", base: "consolidated segment", source: "broker p.1; broker p.4; concall: Pos_CGPOWER_Q2FY27 (Power Systems bullet)"}
  - {fact: "Q2 FY27 consolidated revenue Rs 38,015 m, up 30% YoY; EBITDA Rs 5,396 m, up 43%; reported PAT Rs 4,120 m, up 44%", period: "Q2 FY27", base: "consolidated", source: "broker p.1; broker p.4 (quarterly model)"}
  - {fact: "Capacity additions: Sehore transformer plant commissioned Sep-26; new capex about Rs 4.3 bn (Bhopal T3 +10 GVA, S1 +4,236 units, S3 +3,600 breakers, GIS to 468 units); management says these can broadly support about 2x revenue over one to two years", period: "Sep-26 to FY29", base: "company plan", source: "broker p.8 (Exhibit 13); broker p.2; concall: Pos_CGPOWER_Q2FY27 (Capacity Expansion bullet)"}
  - {fact: "Industrial systems revenue Rs 18,686 m, up 22%; EBIT margin 8.6%, up 100bp sequentially; motors back to double-digit margin after price hikes above 30% over 12 months", period: "Q2 FY27", base: "consolidated segment", source: "broker p.2; broker p.4; broker p.5 (Industrial margin)"}
  - {fact: "Semiconductor EBIT loss Rs -342 m in Q2 (about 90bp of consolidated sales in investments, Rs 350 m); G2 commercial production guided for late FY28 by the broker; qualification timing conflicts", period: "Q2 FY27 and FY28", base: "consolidated segment", source: "broker p.2; broker p.4; broker p.6 (management)"}
  - {fact: "Core business capex about Rs 10 bn in FY27 (Rs 6 bn in H1, Rs 3-4 bn planned in H2) and Rs 7-8 bn in FY28, excluding semiconductor", period: "FY27, FY28", base: "core business, company", source: "broker p.2 and p.6; concall: Plan_CGPOWER_Q2FY27 (capex bullet, Rs 1,000 cr and Rs 700-800 cr)"}
kpis:
  - {id: consolidated_revenue, name_in_document: "Consolidated net sales", unit: "Rs m", disclosed: yes, where: "broker p.4 (quarterly model); broker p.1", kind: own, latest: {value: 38015, period: "Q2 FY27", base: consolidated, source: "broker p.4"}}
  - {id: consolidated_ebitda, name_in_document: "EBITDA", unit: "Rs m", disclosed: yes, where: "broker p.4", kind: own, latest: {value: 5396, period: "Q2 FY27", base: consolidated, source: "broker p.4"}}
  - {id: consolidated_ebitda_margin, name_in_document: "EBITDA margin (%)", unit: "%", disclosed: yes, where: "broker p.4; broker p.1", kind: own, latest: {value: 14.2, period: "Q2 FY27", base: consolidated, source: "broker p.4"}}
  - {id: consolidated_pbt, name_in_document: "PBT before EO expense", unit: "Rs m", disclosed: yes, where: "broker p.4; concall: Pos_CGPOWER_Q2FY27 (PBT consolidated Rs 559 cr)", kind: own, latest: {value: 5592, period: "Q2 FY27", base: consolidated, source: "broker p.4"}}
  - {id: consolidated_reported_pat, name_in_document: "Reported PAT", unit: "Rs m", disclosed: yes, where: "broker p.4", kind: own, latest: {value: 4120, period: "Q2 FY27", base: consolidated, source: "broker p.4"}}
  - {id: consolidated_pbt_margin_concall, name_in_document: "Margin (concall, labelled margin; equals PBT margin, d 559/3802 = 14.7%)", unit: "%", disclosed: yes, where: "concall: Pos_CGPOWER_Q2FY27 (Record Operating Performance bullet)", kind: own, latest: {value: 14.7, period: "Q2 FY27", base: "consolidated (PBT basis, d)", source: "concall: Pos_CGPOWER_Q2FY27"}}
  - {id: standalone_sales, name_in_document: "Standalone sales", unit: "Rs cr", disclosed: yes, where: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4", kind: own, latest: {value: 3505, period: "Q2 FY27", base: standalone, source: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4"}}
  - {id: standalone_pbt, name_in_document: "Standalone PBT", unit: "Rs cr", disclosed: yes, where: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4", kind: own, latest: {value: 602, period: "Q2 FY27", base: standalone, source: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4"}}
  - {id: consolidated_order_inflow, name_in_document: "Order inflow", unit: "Rs bn", disclosed: yes, where: "broker p.1; concall: Pos_CGPOWER_Q2FY27", kind: own, latest: {value: 85, period: "Q2 FY27", base: consolidated, source: "broker p.1"}}
  - {id: consolidated_order_book, name_in_document: "Order book / backlog", unit: "Rs bn", disclosed: yes, where: "broker p.1; concall: Pos_CGPOWER_Q2FY27", kind: own, latest: {value: 236, period: "Sep-26", base: consolidated, source: "broker p.1; concall: Pos_CGPOWER_Q2FY27 (Rs 23,646 cr)"}}
  - {id: power_systems_order_book, name_in_document: "Power systems order book", unit: "Rs bn", disclosed: yes, where: "broker p.1; broker p.5", kind: own, latest: {value: 190, period: "Sep-26", base: "power systems", source: "broker p.1"}}
  - {id: power_systems_ebit_margin, name_in_document: "Power systems EBIT margin (%)", unit: "%", disclosed: yes, where: "broker p.4; broker p.1", kind: own, latest: {value: 25.1, period: "Q2 FY27", base: "power systems segment", source: "broker p.4"}}
  - {id: industrial_ebit_margin, name_in_document: "Industrial systems EBIT margin (%)", unit: "%", disclosed: yes, where: "broker p.4; broker p.2", kind: own, latest: {value: 8.6, period: "Q2 FY27", base: "industrial segment", source: "broker p.4"}}
  - {id: semiconductor_revenue, name_in_document: "Semiconductor revenue", unit: "Rs m", disclosed: yes, where: "broker p.4", kind: own, latest: {value: 1616, period: "Q2 FY27", base: consolidated segment, source: "broker p.4"}}
  - {id: semiconductor_ebit, name_in_document: "Semiconductor EBIT", unit: "Rs m", disclosed: yes, where: "broker p.4", kind: own, latest: {value: -342, period: "Q2 FY27", base: consolidated segment, source: "broker p.4"}}
  - {id: ocf_h1, name_in_document: "Operating cash flow (1HFY27)", unit: "Rs bn", disclosed: yes, where: "broker p.1", kind: own, latest: {value: 3.1, period: "H1 FY27", base: consolidated, source: "broker p.1 (OCF down 30% YoY on higher NWC)"}}
  - {id: roce_company, name_in_document: "Return on capital employed (company)", unit: "%", disclosed: yes, where: "concall: Pos_CGPOWER_Q2FY27", kind: own, latest: {value: "25-27", period: "Q2 FY27 (as stated)", base: "not stated (see flags)", source: "concall: Pos_CGPOWER_Q2FY27 (Record Operating Performance bullet)"}}
guidance:
  - {item: "Consolidated revenue or EBITDA for FY27", status: none_stated_by_company, value: null, source: "concall: Plan_CGPOWER_Q2FY27 (no formal forward-looking revenue guidance); concall: Pos_CGPOWER_Q2FY27"}
  - {item: "Power systems growth", status: given, value: "sustain high double-digit growth over the next one to two years (qualitative)", source: "concall: Plan_CGPOWER_Q2FY27 (capacity bullet); broker p.5 (power systems execution)"}
  - {item: "Capacity additions", status: given, value: "could broadly support about 2x revenue over one to two years (management, qualitative)", source: "concall: Pos_CGPOWER_Q2FY27 (Capacity Expansion bullet)"}
  - {item: "Power systems margin", status: given, value: "sustain or improve segment margin through efficiency, price and mix (qualitative)", source: "broker p.5; concall: Plan_CGPOWER_Q2FY27"}
  - {item: "Industrial pricing", status: given, value: "no further price increases expected near term unless input costs warrant", source: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4; broker p.2"}
  - {item: "Railway business", status: given, value: "flat to slightly down for about a year as the company prioritises technology and capability building", source: "concall: Neg_CGPOWER_Q2FY27 (Railway bullet); concall: Plan_CGPOWER_Q2FY27 (railway bullet); broker p.2"}
  - {item: "Kavach production and commissioning", status: given, value: "approval expected this quarter (Q3 FY27); if it slips, orders may lapse at quarter end and be retendered", source: "concall: Plan_CGPOWER_Q2FY27 (Kavach bullet); concall: Neg_CGPOWER_Q2FY27 (Certification Delay bullet)"}
  - {item: "Core business capex", status: given, value: "about Rs 10 bn in FY27 (Rs 6 bn H1 plus Rs 3-4 bn H2); Rs 7-8 bn in FY28; excludes semiconductor", source: "broker p.2; broker p.6; concall: Plan_CGPOWER_Q2FY27 (capex bullet, Rs 1,000 cr and Rs 700-800 cr)"}
  - {item: "T3 Bhopal capacity", status: given, value: "Rs 680 m for +10,000 MVA to 75,000 MVA in 12-15 months", source: "broker p.2; concall: Plan_CGPOWER_Q2FY27 (T3 bullet, Rs 68 cr)"}
  - {item: "Semiconductor G2 qualification", status: given, value: "qualification 2-3 quarters; start timing conflicting (mid-FY28 in broker p.2; mid-FY27 in broker p.6; mid-next year in concall Plan); commercial production late FY28", source: "broker p.2; broker p.6; concall: Plan_CGPOWER_Q2FY27 (G2 bullet)"}
  - {item: "Semiconductor EBIT breakeven", status: given, value: "from FY28 (broker estimate, not company guidance)", source: "broker p.2"}
  - {item: "Motors upgrade", status: given, value: "phased IE3/IE4 frame launches, a new frame about every 45 days over 9-12 months; PM and IE5+ motors in development", source: "concall: Plan_CGPOWER_Q2FY27 (motors bullet); broker p.5"}
  - {item: "Export qualification (US utilities)", status: given, value: "lengthy, customer by customer; not the only route for the American business", source: "concall: Plan_CGPOWER_Q2FY27 (US utilities bullet); broker p.6"}
  - {item: "Consolidated FY27E / FY28E / FY29E estimates", status: not_in_this_document, value: null, source: "broker estimates only (broker p.1, p.9, p.12); company gives no numeric guidance"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (equipment maker; book value is not the earning base)"]
  reason: "Power and industrial systems are equipment makers in an order-book upcycle, so P/E on the 5-year average EPS read with order growth; the pre-profit semiconductor venture is valued as a separate part."
  follows: "infra/heavy_electrical note section 4 (including its CG Power segment-parts adjustment); ai_dc/electrical_infra uses the same method"
  sotp_parts:
    - {part: "Power systems (transformers, switchgear, GIS)", method: "P/E on 5-year average EPS read with order book", input: "segment table and order book (broker p.1, p.4)"}
    - {part: "Industrial systems (motors, GG Tronics railway signalling)", method: "P/E on 5-year average EPS read with order book", input: "segment table (broker p.4); segment PAT basis (broker p.9, Exhibit 15)"}
    - {part: "Semiconductor (CG Semi OSAT, Axiro, TOSIL)", method: "DCF of the venture, valued separately (pre-profit, own capex plan)", input: "broker DCF in Exhibit 15 (broker p.9); cumulative spend (broker p.6)"}
  needs_input: ["order_book_cover: order book in valuation_inputs (broker p.1), metric not computed by code", "sotp parts: code gives one consolidated multiple only; segment-level earnings and the semiconductor DCF inputs are broker figures, not computed", "net debt at Sep-26 not in the pack (FY26 net cash only; broker p.12)"]
valuation_inputs:
  - {fact: "Broker target price Rs 1,140 (previous Rs 1,020), report dated 2026-10-25; SoTP two-year forward basis (broker)", share_count: "1,575 m shares (broker p.1; share capital Rs 3,150 m at Rs 2 face value, broker p.12)", source: "broker p.1; broker p.9 (Exhibit 15)"}
  - {fact: "Reference price Rs 815 on report date 2026-10-25; market cap Rs 1,283.9 bn", share_count: "1,575 m", source: "broker p.1"}
  - {fact: "Broker SoTP segment PAT (Rs m): power systems 22,373; industrial systems 7,023; CG Semi OSAT valued by DCF at Rs 105,965 m", period: "broker valuation basis (two-year forward)", base: "broker estimate", source: "broker p.9 (Exhibit 15)"}
  - {fact: "Consolidated FY26 balance sheet: cash and bank Rs 10,276 m; total loans Rs 3 m (net cash); net worth Rs 79,705 m; minority interest Rs 2,278 m", balance_sheet_date: "Mar-26 (FY26)", base: "consolidated", source: "broker p.12 (Balance Sheet, columns FY21 to FY29E, FY26 = 6th column)"}
  - {fact: "Broker FY27E balance sheet: cash Rs 6,470 m, net worth Rs 93,410 m, minority interest Rs 2,164 m; FY28E: cash Rs 13,558 m, net worth Rs 112,501 m", balance_sheet_date: "Mar-27E, Mar-28E (broker)", base: "consolidated, broker estimate", source: "broker p.12 (FY27E = 7th column, FY28E = 8th column)"}
  - {fact: "Sep-26 balance sheet, net debt and cash are not in the pack (only Sep-26 order book and H1 OCF)", balance_sheet_date: "not_in_this_document", base: "n/a", source: "broker p.1; concall (all four files)"}
  - {fact: "Consolidated FY26 P&L: revenue Rs 124,180 m; EBITDA Rs 16,253 m; adjusted PAT Rs 12,399 m. FY27E: revenue Rs 155,014 m; EBITDA Rs 21,870 m; adj PAT Rs 16,367 m. FY28E: Rs 202,580 m; Rs 30,670 m; Rs 22,551 m", period: "FY26 actual; FY27E-FY28E broker", base: "consolidated", source: "broker p.12; broker p.9 (Exhibit 14)"}
  - {fact: "Broker FY27E free cash flow Rs -1,836 m (CFO Rs 20,024 m less capex Rs 21,860 m); FY28E Rs 9,936 m", period: "FY27E, FY28E", base: "consolidated, broker estimate", source: "broker p.12 (Cash flows)"}
  - {fact: "Semiconductor cumulative spend about Rs 20 bn including about Rs 10 bn government capital support netted against assets; Q2 investments about Rs 350 m (90bp of sales)", period: "cumulative to Q2 FY27", base: "company", source: "broker p.6; broker p.2"}
  - {fact: "TOSIL System acquired 100% by Axiro for Rs 164 m (Aug-26)", period: "Aug-26", base: "subsidiary", source: "broker p.2; concall: Pos_CGPOWER_Q2FY27 (Rs 16.44 cr)"}
  - {fact: "Core capex: FY27 about Rs 10 bn, FY28 Rs 7-8 bn, excluding semiconductor OSAT capex", period: "FY27, FY28", base: "core business", source: "broker p.2; concall: Plan_CGPOWER_Q2FY27"}
break_signals:
  - {signal: "Railway (GG Tronics) guided flat to slightly down for about a year; Kavach approval delay could lapse orders at quarter end", source: "concall: Neg_CGPOWER_Q2FY27 (Railway and Certification bullets); broker p.2"}
  - {signal: "Pricing: price hikes above 30% over 12 months to offset commodity inflation; no further hikes expected near term unless input costs rise", source: "broker p.2; concall: OverallSummary_CGPOWER_Q2FY27_6ae4"}
  - {signal: "Semiconductor EBIT loss Rs -342 m in Q2 FY27 (-21.2% margin); G1/G2 qualification cycles described as lengthy", source: "broker p.4; broker p.2; concall: Plan_CGPOWER_Q2FY27 (G2 bullet)"}
  - {signal: "1HFY27 operating cash flow down 30% YoY to Rs 3.1 bn on higher working capital; free cash outflow Rs 2.9 bn", source: "broker p.1"}
  - {signal: "Broker FY27E free cash flow negative (Rs -1,836 m) as capex rises to Rs 21.9 bn", source: "broker p.12"}
  - {signal: "Pressure from talent investment in subsidiaries (management acknowledged margin pressure)", source: "concall: OverallSummary_CGPOWER_Q2FY27_6ae4"}
  - {signal: "Lengthy customer-by-customer qualification for US utilities; export growth depends on converting the pipeline", source: "concall: Plan_CGPOWER_Q2FY27 (US utilities bullet); concall: Neg_CGPOWER_Q2FY27"}
web_facts: []
flags:
  - {type: basis_conflict, detail: "RoCE: concall 25% to 27% (Pos_CGPOWER_Q2FY27, basis not stated) vs broker p.12 FY26 20.9% and FY27E 18.9%; KPI roce_company shows the concall figure"}
```

## B. KPI values for CGPOWER (`cycles/2026Q4/data/kpi/kpi_values.csv`, 56 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 3802 | 2923 (Q2 FY26) | 3281 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 540 | 377 (Q2 FY26) | 397 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 14 | 13 (Q2 FY26) | 12 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 82 | 66 (Q2 FY26) | 84 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 4 | 3 (Q2 FY26) | 4 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 58 | 52 (Q2 FY26) | 54 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 559 | 388 (Q2 FY26) | 423 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 409 | 284 (Q2 FY26) | 308 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 2.62 | 1.82 (Q2 FY26) | 1.99 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 8.73 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 118.51 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 3245.12 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 1373.42 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 56.343 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| consolidated_revenue |  | Q2 FY27 | 38,015 | 29,228 (2QFY26; p.4) | 32,808 (1QFY27; p.4) |  | Rs m | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | Quarterly model net sales row |
| consolidated_ebitda |  | Q2 FY27 | 5,396 | 3,767 (2QFY26; p.4) | 3,973 (1QFY27; p.4) |  | Rs m | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | Quarterly model EBITDA row |
| consolidated_ebitda_margin |  | Q2 FY27 | 14.2 | 12.9 (2QFY26; p.4) | 12.1 (1QFY27; p.4) |  | % | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | EBITDA margins row also on page 6 Exhibit 6 |
| consolidated_pbt |  | Q2 FY27 | 5,592 | 3,881 (2QFY26; p.4) | 4,229 (1QFY27; p.4) |  | Rs m | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | PBT before EO expense; PBT row of quarterly model |
| consolidated_reported_pat |  | Q2 FY27 | 4,120 | 2,867 (2QFY26; p.4) | 3,130 (1QFY27; p.4) |  | Rs m | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | Reported PAT; Reported PAT row of quarterly model |
| consolidated_pbt_margin_concall |  | Q2 FY27 | 14.7% | not disclosed | not disclosed |  | % | consolidated | concall/Q2FY27/Pos_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.j | 2026-10-29 | extract | ok | concall summary; consolidated margin as labelled; Concall gives 14.7 percent consolidated margin with no year-ago or prior-quarter figure; s |
| standalone_sales |  | Q2 FY27 | 3,505 | not disclosed | not disclosed |  | Rs cr | standalone | concall/Q2FY27/OverallSummary_CGPOWER_Q2FY27_6ae4119261c4c8f | 2026-10-29 | extract | ok | concall summary; +32% YoY; Concall gives +32 percent YoY only; no year-ago or prior-quarter value printed; searched broker and concall summa |
| standalone_pbt |  | Q2 FY27 | 602 | not disclosed | not disclosed |  | Rs cr | standalone | concall/Q2FY27/OverallSummary_CGPOWER_Q2FY27_6ae4119261c4c8f | 2026-10-29 | extract | ok | PBT; concall summary, +47% YoY; Concall gives +47 percent YoY only; no year-ago or prior-quarter value printed; searched broker and concall  |
| consolidated_order_inflow |  | Q2 FY27 | 85 | 47,720 (2QFY26; p.7) | 52,110 (1QFY27; p.7) |  | Rs bn | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | broker p.1 also has a line saying INR78b; concall gives 8,485 cr; Exhibit 3 values printed in INR m (current 85 bn is 84,850 in the same exh |
| consolidated_order_book |  | Sep-26 | 236 | 1,49,530 (2QFY26; p.7) | 1,89,650 (1QFY27; p.7) | 1,71,070 (31-Mar-2026; p.7) | Rs bn | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | closing order book; concall gives 23,646 cr; Exhibit 1 values printed in INR m (current 236 bn is 2,36,460 in the same exhibit); Exhibit 1 d |
| power_systems_order_book |  | Sep-26 | 190 | not disclosed | not disclosed | not disclosed | Rs bn | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | power systems closing order book; Segment order book printed only for Sep-26; no year-ago or Jun-26 value in broker or concall; searched dec |
| power_systems_ebit_margin |  | Q2 FY27 | 25.1 | 20.7 (2QFY26; p.4) | 23.2 (1QFY27; p.4) |  | % | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | power systems margin row; Segment table EBIT margin row; same series in Exhibit 8 on page 8 |
| industrial_ebit_margin |  | Q2 FY27 | 8.6 | 8.9 (2QFY26; p.4) | 7.6 (1QFY27; p.4) |  | % | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | industrial systems margin row; Segment table EBIT margin row; same series in Exhibit 10 on page 8 |
| semiconductor_revenue |  | Q2 FY27 | 1,616 | 1,279 (2QFY26; p.4) | 940 (1QFY27; p.4) |  | Rs m | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | semiconductor revenue row; Segment table Semiconductor revenue row |
| semiconductor_ebit |  | Q2 FY27 | -342 | -217 (2QFY26; p.4) | -500 (1QFY27; p.4) |  | Rs m | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | semiconductor EBIT row; Segment EBIT table Semiconductor row |
| ocf_h1 |  | H1 FY27 | 3.1 | not disclosed |  |  | Rs bn | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | OCF down 30% YoY; H1 FY27 OCF declined 30 percent YoY to 3.1 bn; H1 FY26 value not printed; half-year line so pq empty |
| roce_company |  | Q2 FY27 (as stated) | 25% to 27% | not disclosed | not disclosed | not disclosed | % | not stated | concall/Q2FY27/Pos_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.j | 2026-10-29 | extract | ok | ROCE range as stated in concall summary; Concall gives 25 to 27 percent range with no year-ago or prior-quarter figure; no company FY-end Ro |
| order_inflow | yes | Q2 FY27 | 78% | not disclosed | not disclosed |  | % YoY | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | consolidated order inflow growth; inflow Rs 85 bn (K09); power systems +137%; YoY growth of order inflow for 2QFY26 or 1QFY27 not printed in |
| order_book | yes | Q2 FY27 | 236 | 1,49,530 (2QFY26; p.7) | 1,89,650 (1QFY27; p.7) | 1,71,070 (31-Mar-2026; p.7) | Rs bn | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | closing order book, +58% YoY; Exhibit 1 values printed in INR m (same as consolidated_order_book); Exhibit 1 data label 4QFY26 printed in IN |
| revenue_growth | yes | Q2 FY27 | 30.1 | 21.1 (2QFY26; p.4) | 14.0 (1QFY27; p.4) |  | % | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | net sales YoY change, quarterly model; YoY change row of consolidated net sales |
| ebitda_margin | yes | Q2 FY27 | 14.2 | 12.9 (2QFY26; p.4) | 12.1 (1QFY27; p.4) |  | % | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.4 | 2026-10-25 | extract | ok | copied from K03 (same item); Same as consolidated_ebitda_margin |
| capacity_expansion | yes | Q2 FY27 | 10,000 | not disclosed | not disclosed |  | MVA | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.2 | 2026-10-25 | extract | ok | T3 Bhopal +10,000 MVA to 75,000 MVA in 12-15 months; Announced 10,000 MVA T3 addition; no year-ago or prior-quarter capacity addition printe |
| working_capital_days | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-25 | extract | not_disclosed | searched broker and concall; no H1 working-capital days (broker p.13 has FY26 annual days only) |
| dc_orders | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-10-25 | extract | not_disclosed | searched broker and concall; no data-centre order value |
| order_inflow_book | yes | Q2 FY27 | 85 | 47,720 (2QFY26; p.7) | 52,110 (1QFY27; p.7) |  | Rs bn | consolidated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.1 | 2026-10-25 | extract | ok | order inflow; closing book Rs 236 bn, +58% YoY; Exhibit 3 values printed in INR m (same as consolidated_order_inflow) |
| capacity_additions | yes | Q2 FY27 | 3,600 | not disclosed | not disclosed |  | units | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.2 | 2026-10-25 | extract | ok | EHV circuit breakers +3,600 to 10,800 units in 6-9 months; EHV circuit breaker addition of 3,600 units announced; no year-ago or prior-quart |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_consolidated_revenue_or_ebitda_for_fy27 | not given |  |  | 2026-10-25 | not_disclosed | searched broker and concall; no formal revenue guidance |
| guidance_power_systems_growth | The company expects to sustain high double-digit growth. | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.5 | 2026-10-25 | ok | power systems growth |
| guidance_capacity_additions | these investments are designed to support the business plan over the next one to two years | next one to two years | concall/Q2FY27/Pos_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.j | 2026-10-29 | ok | Bhopal to 75,000 MVA; Nashik expansions (concall summary) |
| guidance_power_systems_margin | The company expects to sustain or improve margins on further price hikes, operational efficiency and product mix. | not stated | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.5 | 2026-10-25 | ok | power systems margin |
| guidance_industrial_pricing | with further near-term hikes unlikely unless input costs warrant them | near term | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.2 | 2026-10-25 | ok | concall summary: no further price increases near term |
| guidance_railway_business | the railway business is expected to remain flat or even decline slightly for about a year | about a year | concall/Q2FY27/Neg_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd.j | 2026-10-29 | ok | broker p.2 also says weak over the next year |
| guidance_kavach_production_and_commissioning | management expects approval this quarter so that production, installation, and commissioning can start soon thereafter | this quarter | concall/Q2FY27/Plan_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd. | 2026-10-29 | ok | if approval slips, orders may be retendered; broker p.2 says coming months |
| guidance_core_business_capex | Core business capex is expected to be at ~INR10b in FY27 and INR7-8b in FY28, excluding the semiconductor investments. | FY27 and FY28 | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.2 | 2026-10-25 | ok | concall summary: about Rs 1,000 cr FY27; Rs 700-800 cr FY28 |
| guidance_t3_bhopal_capacity | the company will invest INR680m to add 10,000 MVA at the existing T3 facility over 12-15 months | 12-15 months | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.2 | 2026-10-25 | ok | INR680m = Rs 68 cr per concall summary |
| guidance_semiconductor_g2_qualification | qualification expected to commence from mid-FY28 and take 2-3 quarters to complete | mid-FY28 | broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.j: p.2 | 2026-10-25 | ok | broker p.6 says mid-FY27; concall says mid-next year |
| guidance_semiconductor_ebit_breakeven | not given |  |  | 2026-10-25 | not_disclosed | broker FY28 breakeven is broker view; company gave no EBIT guidance |
| guidance_motors_upgrade | upgrading the motors portfolio over the next 9 to 12 months through phased launches | next 9 to 12 months | concall/Q2FY27/Plan_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd. | 2026-10-29 | ok | additional frames every 45 days |
| guidance_export_qualification_us_utilities | Qualification efforts for U.S. utilities are progressing in parallel, but management emphasized that the process is lengthy and customer-by-customer | not stated | concall/Q2FY27/Plan_CGPOWER_Q2FY27_6ae4119261c4c8ff4b304bbd. | 2026-10-29 | ok | no timing stated |
| guidance_consolidated_fy27e_fy28e_fy29e_estimates | not given |  |  | 2026-10-25 | not_disclosed | broker estimates only; company gave no numeric guidance |

**Profile may be stale** (fetch agent, 2026-10-25): Axiro acquired 100% of TOSIL System for INR164m (Aug-26) (source broker/Q2FY27/Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (equipment maker; book value is not the earning base)']
- reason: Power and industrial systems are equipment makers in an order-book upcycle, so P/E on the 5-year average EPS read with order growth; the pre-profit semiconductor venture is valued as a separate part.; follows: infra/heavy_electrical note section 4 (including its CG Power segment-parts adjustment); ai_dc/electrical_infra uses the same method; needs input: ['order_book_cover: order book in valuation_inputs (broker p.1), metric not computed by code', 'sotp parts: code gives one consolidated multiple only; segment-level earnings and the semiconductor DCF inputs are broker figures, not computed', 'net debt at Sep-26 not in the pack (FY26 net cash only; broker p.12)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 128402.5 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -3101.0 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 3245.12 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1800.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/CGPOWER/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 125301.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 69.61 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 93.4911 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 147.2 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 5.5366 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.577 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 5.5366 (DB freeze 2026-12-04) |
| pb | 16.1098 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.16 | % | ok | screener | stocks/CGPOWER/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 128,403 cr; rank (trading universe) 81; GICS Electrical Components & Equipment; last results 2026-10-23.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 5,484 cr | 659 cr | 12.0 | 629 cr | 2.93 | 137.0 | 0.37 | 485 cr | 411 cr |
| 2023 | 6,973 cr | 951 cr | 13.6 | 796 cr | 4.93 | 57.0 | 0.01 | 947 cr | 861 cr |
| 2024 | 8,046 cr | 1,055 cr | 13.1 | 871 cr | 5.56 | 36.2 | 0.01 | 397 cr | 163 cr |
| 2025 | 9,909 cr | 1,193 cr | 12.0 | 975 cr | 6.37 | 28.4 | 0.01 | 944 cr | 517 cr |
| 2026 | 12,418 cr | 1,400 cr | 11.3 | 1,204 cr | 7.88 | 20.4 | 0.01 | 702 cr | -75 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,373 cr; 1y / 3y TTM NI CAGR 28.543 / 13.871; quality comment: valid data
- Net cash Rs 3,101 cr at 31-Mar-26 (total debt 119 - cash 3,220, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 3,245 cr at 30-Sep-26; gross debt FY21 1,484, FY22 367, FY23 17, FY24 18, FY25 41, FY26 119. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 16.11; P/E 93.5; fwd P/E 1y / 2y 77.6 / 58.9
- Estimates: FY1 revenue growth 24.854; FY1 / FY2 EPS growth 20.264 / 58.542
- Price: close 815.00; change 1m / 3m / 6m / 1y 1.4% / -8.0% / -10.1% / 21.1%; distance from 52-week high -16.9%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 56.34% (-0.02 pp), MF 9.44% (-0.49 pp), FII 11.08% (-0.88 pp), pledged n/a%
- Street: 18 recommendations, buy ratio 0.777777777777778 (3m ago 0.666666666666667)
- Quant percentiles: quality 62.1145, STG 57.6677, LTG 59.7325, value 2.9326, RS 1y 70.9375, momentum 44.362; bottom-quintile: value [cutoff: 0.49325, got: 0.2784], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 94.9153 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0399 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.1171 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 9.437 | >= 2.5 |
| default probability (SDP) | 0.0128 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):      fwd_pe_1y [cutoff: 74.0258, got: 77.4053], fwd_pe_1y_smart_est [cutoff: 73.0106, got: 77.6258], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 58.8843], pe [cutoff: 92.6869, got: 93.4911],  value_score [cutoff: 0.49325, got: 0.2784], .
Liquidity: avg Rs 250.5088 cr/day; % days 94.9153; one-mil % 0.0399; max 0.1171.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/CGPOWER/quarterly.csv` <- https://www.screener.in/company/CGPOWER/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2413.0 | 21.0 | 295.0 | 12.0 | 29.0 | 294.0 | 220.0 | 1.45 |
| Dec 2024 | 2516.0 | 27.0 | 331.0 | 13.0 | 34.0 | 335.0 | 238.0 | 1.57 |
| Mar 2025 | 2753.0 | 26.0 | 347.0 | 13.0 | 71.0 | 384.0 | 274.0 | 1.78 |
| Jun 2025 | 2878.0 | 29.0 | 381.0 | 13.0 | 28.0 | 364.0 | 267.0 | 1.76 |
| Sep 2025 | 2923.0 | 21.0 | 377.0 | 13.0 | 66.0 | 388.0 | 284.0 | 1.82 |
| Dec 2025 | 3175.0 | 26.0 | 397.0 | 13.0 | 41.0 | 384.0 | 284.0 | 1.81 |
| Mar 2026 | 3442.0 | 25.0 | 466.0 | 14.0 | 79.0 | 492.0 | 363.0 | 2.32 |
| Jun 2026 | 3281.0 | 14.0 | 397.0 | 12.0 | 84.0 | 423.0 | 308.0 | 1.99 |
| Sep 2026 | 3802.0 | 30.0 | 540.0 | 14.0 | 82.0 | 559.0 | 409.0 | 2.62 |

## 3. Return since the last rebalance

- infra: -3.5% (2026-09-16 -> 2026-12-03); vs benchmark -10.2 pp; contribution -0.2 pp; sub-sector -3.6 pp; stock-specific -6.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -6.3% (2026-09-17 -> 2026-12-03); vs benchmark -12.5 pp; contribution -0.47 pp; sub-sector -6.6 pp; stock-specific -5.9 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/CGPOWER/Q2FY27/`)

Call: 2026-10-29; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87329.pdf

**Summary**

Management struck an upbeat but disciplined tone, highlighting record growth alongside continued investment in capacity and capabilities. Standalone sales rose 32% year over year to INR 3,505 crores, while profit before tax increased 47% to INR 602 crores and the margin expanded 180 basis points to 17.2%, supported by operational excellence and a better mix. Demand visibility also strengthened, with standalone order intake of INR 8,016 crores and an unexecuted order book of INR 21,820 crores, which management said provides multi-quarter visibility. Across businesses, power systems saw strong growth, export inflows rose about 200%, and motor margins improved through pricing discipline and operational efficiency, even as no further price increases are expected near term. At the same time, management acknowledged pressure from talent investments in subsidiaries, and said the railway business will likely stay flat to slightly lower for about a year as it prioritizes capability building. Near term, management expects the backlog and broad-based demand to support execution, while new capacity additions in transformers and switchgear, along with semiconductor and consumer scale-up, continue to be rolled out.

**Positives**

- **Record Operating Performance and Profitability Expansion**: The company delivered a very strong quarter marked by record or near-record revenue momentum, with standalone sales up 32% year over year to INR 3,505 crores and consolidated sales up 30% to INR 3,802 crores. Profitability improved sharply as PBT rose 47% to INR 602 crores on a standalone basis and 44% to INR 559 crores on a consolidated basis, while margins expanded by 180 basis points to 17.2% standalone and improved to 14.7% consolidated. Return on capital employed remained strong at 25% to 27%, underscoring efficient capital deployment and reinforcing the quality of earnings growth.
- **Exceptional Order Momentum and Multi-Quarter Visibility**: Order inflows accelerated meaningfully across the business, with quarterly intake rising about 78% to 90% year over year depending on the reporting basis and reaching INR 8,016 crores standalone and INR 8,485 crores consolidated. The backlog strengthened to INR 21,820 crores standalone and INR 23,646 crores consolidated, representing substantial year-over-year growth and providing multi-quarter revenue visibility. Management also described the order mix as diversified across utilities, domestic customers, exports, AI-related demand and data centers, which supports a more resilient demand profile and a favorable near-term outlook.
- **Power Systems Segment Strength**: Power Systems remained the primary growth engine, delivering 41% year-over-year sales growth to INR 1,769 crores and PBIT of INR 443 crores, with margins expanding to 25% from 20.7% a year earlier. The segment benefited from strong price realization, operating leverage and resilient demand, while order intake surged 137% year over year to INR 6,258 crores and backlog increased to INR 18,964 crores. Management also indicated that margins at this level should be sustainable or improvable through efficiency gains, pointing to continued strength in the segment.
- **Industrial Segment Profit Recovery and Portfolio Upgrade**: The Industrial business showed solid improvement, with sales rising 25% year over year to INR 1,738 crores and PBIT increasing to INR 164 crores, supported by a 60 basis point sequential margin improvement. Motors have already moved into double-digit margins, and management attributed the improvement to operational excellence, portfolio optimization, waste reduction and the CG EDGE initiative rather than pricing alone. The segment is also being upgraded through phased launches of IE3 and IE4 motors, with additional frame launches every 45 days over the next 9 to 12 months, alongside development of permanent magnet motors and IE5-plus motors to expand the offering and support export opportunities.
- **Capacity Expansion Supporting Future Growth**: The company is executing a substantial capacity expansion program across transformers, switchgear and related power equipment, which should support future growth and market share gains. New facilities and approved expansions include the Sehore transformer plant, the Bhopal transformer buildout toward 75,000 MVA, additional capacity at Nashik for OIP bushings, instrument transformers and EHV circuit breakers, and switchgear capacity expansion from 228 to 468 equivalent bays. Management said these investments are designed to support the business plan over the next one to two years and could broadly support about 2x revenue over that period, highlighting meaningful medium-term upside.
- **Transformer Manufacturing Scale-Up and Execution Readiness**: The new Sehore transformer facility was commissioned within 13 months and has already rolled out its first transformer, demonstrating fast execution on a major greenfield project. The plant spans more than 50 acres, is designed for 220 kV to 1,200 kV transformers and has a peak capacity of 35 transformers per month, underscoring a significant increase in manufacturing scale. Management also emphasized that hiring and training were completed well in advance, avoiding labor or skilled-worker issues at commissioning, and said the current order book does not create a bottleneck for ramp-up.
- **Strategic Expansion into Semiconductors and Embedded Engineering**: The company strengthened its technology footprint through Axiro Semiconductor’s acquisition of TOSIL Systems for INR 16.44 crores, bringing semiconductor and embedded engineering capabilities into the group. TOSIL adds expertise in silicon design, verification, physical implementation, embedded software, Linux BSP development and edge AI engineering services for global OEMs. Management framed the deal as a strategic step toward building semiconductor design competence, supporting a broader long-term technology strategy beyond the core power equipment business.
- **Broader Technology and Solutions Expansion**: Management reiterated a strategic push beyond conventional transformers and switchgear into power electronics and a broader holistic solutions offering. This expansion is expected to deepen over the next few quarters and years and may be pursued through both organic development and inorganic opportunities. The company is also addressing product gaps and building new capabilities across industrial and power solutions, which should enlarge the addressable market and enhance long-term growth prospects.

**Negatives**

- **Railway Segment Weakness and Delayed Improvement**: The railway business is expected to remain flat or even decline slightly for about a year, reflecting a deliberate shift away from near-term growth in favor of bottom-line protection, technology upgrades, and capability building. Management is essentially accepting subdued performance in the segment while it works on market-required upgrades, which means limited operational improvement and weak top-line momentum in the near term. This creates a clear negative outlook for the railway business despite the broader effort to strengthen its long-term competitiveness.
- **Certification Delay Risk for Kavach Orders**: There is a timing risk around Kavach approvals, and any delay could cause some orders to lapse by the next quarter-end. Although management expects those orders to be retendered rather than permanently lost, the immediate implication is a risk of deferred execution and near-term order softness if approvals do not arrive on schedule. The issue is therefore not a demand collapse, but a real short-term disruption risk tied to certification timing.

**Plans / guidance**

- Management plans to invest INR300 crores in the S1 unit at Ambad, Nashik to expand OIP bushings and instrument transformer capacity up to 800 kV by 4,236 equivalent units per year, increasing total S1 capacity to 11,436 equivalent units per year, with manufacturing, assembly, testing, and related infrastructure upgrades and production tentatively expected within 30 to 36 months.
- The Board approved an additional INR15.31 crores for the S3 Unit 2 facility in Nashik to add 3,600 EHV circuit breaker units of annual capacity, lifting total capacity there to 10,800 units per annum, with completion expected within 6 to 9 months.
- The GIS brownfield project at Vilholi, Nashik was increased from INR35.17 crores to INR44.62 crores, an incremental INR9.45 crores, primarily to fund an 800 kV high-voltage testing system with contingency capability for 245 kV and 400 kV gas-insulated switchgear testing, and roughly 90% of the project assets are expected to be transferred to the future greenfield facility after full commissioning.
- Greenfield switchgear investments are expected to expand annual capacity from 228 equivalent bays to 468 equivalent bays as the project matures.
- Management plans to add 10,000 MVA of capacity at the existing T3 power transformer site under the CG EDGE lean manufacturing initiative, taking total T3 capacity to 75,000 MVA, with a net project investment of INR68 crores and expected completion in 12 to 15 months.
- Management expects the expansion program to materially boost plant capacity, support rising market demand, strengthen the division’s competitive position, and, including the planned greenfield facility, eventually raise total power transformer capacity to around 120,000 MVA, with the Bhopal facility moving from 65,000 MVA to 75,000 MVA.
- The company said recent capacity additions in transformers and switchgear are intended to support the business plan over the next one to two years and sustain high double-digit growth, though it did not provide formal forward-looking revenue guidance.
- Management plans to maintain strong order momentum by leveraging a diversified pipeline across domestic and export demand, while acknowledging that external global conditions could affect outcomes.
- In the Industrial segment, Kavach execution has not yet begun because final approval is still pending, but management expects approval this quarter so that production, installation, and commissioning can start soon thereafter; if approval slips, some orders may lapse next quarter-end but are expected to be retendered rather than permanently lost.
- Core business capex is expected to remain elevated at about INR1,000 crores this year after roughly INR550–600 crores spent in the first half and another INR300–400 crores planned for the next six months, with next year’s spend guided at INR700–800 crores, excluding OSAT capex.
- Management expects the railway business to remain flat or decline slightly for about a year as it prioritizes bottom-line protection, technology upgradation, and capability building over top-line growth.
- The company is upgrading the motors portfolio over the next 9 to 12 months through phased launches, starting with the 280 frame on 3 August and introducing additional frames every 45 days, while also developing permanent magnet motors and IE5-plus motors to broaden the offering, open export markets, and reinforce technology leadership.
- Qualification efforts for U.S. utilities are progressing in parallel, but management emphasized that the process is lengthy and customer-by-customer, and that the American business is not dependent solely on this route.
- CG Semi’s G2 facility is progressing, with qualification targeted to begin in mid-next year and commercial production expected only after a 2 to 3 quarter qualification cycle, implying first output toward late 2028 or 2029.
- Management said the company is expanding its power-side portfolio into power electronics and a broader holistic solutions offering beyond transformers and switchgear over the next few quarters and years, and that this expansion strategy could be pursued through either organic initiatives or inorganic acquisitions.
- The company said it can offer priority delivery when customer requirements are shared, and that a 765 kV transformer would typically require 18 to 24 months for delivery.

**Delivered this quarter (executed actions)**

- CG Power delivered a record quarter with standalone sales of INR 3,505 crores, up 32% year over year; profit before tax rose 47% to INR 602 crores; and PBT margin expanded to 17.2% from 15.4%, while order intake increased 90% year over year to INR 8,016 crores and the unexecuted order backlog rose to INR 21,820 crores, up 61% year over year.
- At the consolidated level, sales increased 30% year over year to INR 3,802 crores and profit before tax rose 44% to INR 559 crores, lifting PBT margin to 14.7% from 13.3%, while return on capital employed was 25%, order intake grew 78% year over year to INR 8,485 crores, and backlog expanded 58% year over year to INR 23,646 crores.
- The Industrial segment generated sales of INR 1,738 crores, up 25% year over year, with PBIT rising to INR 164 crores or 9.4% of sales and improving 60 basis points sequentially, while order intake reached INR 1,758 crores, up 12% year over year, and backlog stood at INR 2,856 crores.
- The Power Systems segment posted sales of INR 1,769 crores, up 41% year over year, with PBIT increasing to INR 443 crores and margin expanding to 25% from 20.7% a year earlier, supported by a 430 basis point margin improvement, while order intake surged 137% year over year to INR 6,258 crores and backlog reached INR 18,964 crores, up 81%.
- The company rolled out the first transformer from its new Sehore facility in Madhya Pradesh, which was commissioned in 13 months, spans over 50 acres, is designed for 220 kV to 1,200 kV power transformers, and has a peak capacity of 35 transformers per month.
- Management said the Madhya Pradesh transformer plant reached peak output capacity, with the 35-unit monthly figure representing an average across the 220 kV to 1,200 kV product mix and roughly 70,000 MVA of output direction, and noted that staffing was arranged well in advance so the plant had no labor or skilled-worker issues at commissioning after 6 to 12 months of on-the-job training at the existing facility.
- The existing Bhopal transformer plant has about 65,000 MVA of capacity, the new MP plant is expected to add a little over 10,000 MVA, distribution transformer capacity is around 12,000 MVA, and the company said the long-term transformer capacity base could ultimately reach about 120,000 MVA.
- Board approval was received for the T3 capacity enhancement, adding 10,000 MVA and taking total installed capacity to 75,000 MVA, with an estimated net project investment of INR 68 crores and a completion timeline of 12 to 15 months.
- Axiro Semiconductor acquired 100% of TOSIL Systems Private Limited for INR 16.44 crores on 20 August, making TOSIL a wholly owned subsidiary and adding semiconductor and embedded engineering capabilities including silicon design, verification, physical implementation, embedded software, Linux BSP development, and edge AI engineering services.
- The company also completed a strategic semiconductor investment program in which CG has invested about INR 1,000 crores so far, total project spending is roughly INR 2,000 crores including nearly INR 1,000 crores of central government capital support, and management said there has been no delay in either spending or receiving government money.
- Government capital support for the semiconductor project is being netted against assets on the balance sheet and reported as net numbers.
- Export order inflows in Power Systems increased about 200% year over year during the quarter, and order booking increased by about 200%, reflecting a sharp pickup in demand; management said the order mix was broad-based across utilities, AI-related demand, data centers, and domestic and export markets, but did not disclose the export share of backlog or intake.
- The company said some orders were larger in size but not material enough to warrant stock exchange disclosure.
- Motor prices were increased by more than 30% over the last 12 months to offset commodity inflation, while margin improvement in the motors business has been driven primarily by CG EDGE-led operational excellence, portfolio optimization, and waste reduction rather than pricing alone.
- Industrial margins are improving steadily by about 50 to 60 basis points sequentially each quarter, and the motors business has already reached double-digit margins.
- Management said Power Systems margins have reached 25% and that the business can maintain or modestly improve profitability through continued efficiency gains rather than pricing alone.
- The industrial motor portfolio upgrade has begun with IE3 and IE4 launches starting from the 280 frame on August 3, and additional frames are being rolled out every 45 days over the next 9 to 12 months.
- The company appointed a new Chief Technology Officer to strengthen technology leadership and support innovation capabilities.
- The GIS brownfield project will primarily add an 800 kV high-voltage testing system, with contingency included to support testing of 245 kV and 400 kV gas-insulated switchgears.
- Management said the ramp-up plan for the new facility is not facing any bottleneck from the current order book, and short-circuit testing approvals are being handled case by case depending on customer and country requirements.

**Previous quarter (Q1FY27) summary, for comparison**

Management described a record quarter marked by strong growth, expanding backlog, and continued investment across the portfolio. Standalone revenue rose 16% year over year to INR3,061 crore, PAT increased to INR364 crore, and the order book climbed 45% to INR17,333 crore, giving the company multi-quarter visibility. Tone on the call was constructive, with emphasis on execution, capacity expansion, and broadening customer reach across industrial, power, and export markets. Power Systems remained resilient despite industry additions, with no meaningful pricing stress and margins around 23%, while motors delivered high-teens growth and further price increases to offset commodity inflation. At the same time, management acknowledged pressure from one-offs in Industrial, including a Railway provision and ramp-up delays, and said semiconductor losses will persist during the Sanand OSAT ramp as costs rise and earnings are reinvested. Near term, the company expects approvals for the railway solution in roughly 4 to 6 weeks, rapid production readiness thereafter, and continued benefit from new transformer and switchgear capacity as delivery constraints ease.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / electrical equipment

**MGS (management narrative): 8** (previous 9)
- Record execution delivered: standalone sales up 32% YoY to INR 3,505 crores; PBT up 47% to INR 602 crores; margin expanded 180 bps to 17.2%
- Order intake surged ~90% YoY to INR 8,016 crores with an unexecuted order book of INR 21,820 crores, providing multi-quarter visibility
- Power Systems momentum: order intake up 137% YoY to INR 6,258 crores; backlog INR 18,964 crores; PBIT margin expanded to 25% and described as sustainable
- Sehore transformer plant commissioned in 13 months and already rolled out first transformer; peak capacity 35 units/month with no ramp-up bottleneck from orders
- Capacity scale-up underway (e.g., T3 +10,000 MVA to 75,000 MVA; switchgear capacity to 468 equivalent bays) with management stating additions can support roughly 2x revenue over 1–2 years

**RSS (risks from the call): 8** (previous 7)
- Railway business expected to be flat to slightly down for ~1 year as management prioritizes bottom-line protection and capability upgrades — a contained segment risk
- Kavach certification timing risk: some orders could lapse next quarter-end if approvals slip, though management expects retendering rather than permanent loss
- No legal, regulatory, or governance issues acknowledged; semiconductor project funding and government support reported as on track with no delays
- Broad, diversified order mix and large backlog cited as providing ongoing execution support, mitigating near-term softness in the railway segment

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers rate Buy with explicit upside: Motilal Oswal TP INR1,140 (+40% vs CMP 815) and YES Securities TP INR985 (+21.1% vs CMP 813)
- Named, specific catalysts: conversion of a materially larger order book (INR236b; Power Systems INR190b, +81% YoY) and strong 2QFY27 inflows (INR84.9b) driving near-term revenue
- Capacity-ramp triggers with dated/verified milestones: Sehore facility commenced Sep’26; Bhopal transformer capacity add (+10,000 MVA; INR680m) and a roadmap toward 120,000 MVA installed transformer capacity
- Export traction as a concrete catalyst: single largest US order of INR9bn and ~200% sequential increase in export inflows; certifications/FTAs called out as enablers
- Semiconductor/OSAT optionality with a real timeline: G2 qualification and targeted commercial production mid-to-end CY27
- Estimates and framework upgrades signal conviction: MOFSL raises FY27–29 estimates by 5%/9%/10% with SoTP-based TP; YES Sec initiation at 60x Sep-28E EPS with PS-led mix-driven margin expansion

**BRS (brokers' risks): 8** (previous 7)
- Execution risk on large capacity additions and timely commissioning/order conversion flagged as central—brokers note the investment case weakens if milestones slip
- Near-term cash-flow strain: high capex leads to negative FCF and working-capital stretch until ramps materialize (YES Sec)
- Semiconductor/OSAT is nascent with lengthy customer qualification cycles; delays could weigh on consolidated profitability and push out the CY27 ramp
- Competitive/pricing risks in Industrial: aggressive LT motors pricing and tender-based Rail margins; inability to pass through input inflation could compress margins
- Macro exposure: slowdown in T&D capex would directly impact order inflows and the PS-led earnings path
- Broker sentiment aligned on Buy with no governance/regulatory flags—risks are operational/manageable rather than structural or credibility-related

**NPS (news positives): 8** (previous 9)
- Unit Secures Significant Kavach Order: CG Power’s unit won a quantified Rs 4.33 billion order from Chittaranjan Locomotive Works for ‘Kavach’ (anti-collision system), a clear, company-specific commercial win (2026-10-26).
- Power Transformer Facility Capacity Enhancement: approval to add 10,000 MVA capacity with Rs 680 million capex, targeted completion in 12–15 months, signaling growth investment (2026-10-23).
- Ambad S1 Unit Expansion Project: Rs 3 billion capex approved, indicating expansion of manufacturing footprint (2026-10-23).
- GIS Brownfield Project Capex Enhancement: increased investment to Rs 446.2 million at Vilholi, reinforcing ongoing capacity upgrades (2026-10-23).
- Strategic Investment by Axiro Semiconductor in Thinsic: company-specific move to strengthen semiconductor capabilities (2026-10-29).
- September quarter PAT reported at Rs 4.12 billion, adding supportive context to positive coverage (2026-10-23).

**NNS (news negatives): 4** (previous 8)
- MPCB issued a formal directive to close all manufacturing operations at the Chhatrapati Sambhajinagar plant due to alleged air and water law violations, indicating a regulatory action affecting operations (2026-11-05).
- Management indicated the financial impact cannot be determined at this point, elevating uncertainty around the operational disruption (2026-11-05).
- The news flow records an immediate market reaction with shares down about 4–4.3%, underscoring materiality (2026-11-05).
- A second report the same day reiterates the regulatory closure order and compliance issues; while duplicative in event terms, it confirms the severity and company-specific nature of the action (2026-11-05).

## 6. Broker reports (S3 `aiBrokerReport_output/CGPOWER/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal Financial Services, 2026-10-25** (Q2FY27): Buy; TP 1140 (previous 1020); CMP 815  [`Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.json`]

Thesis: CG Power's outperformance is driven by a broad-based surge in order inflows and execution in its power systems business, a materially larger closing order book that underpins near-term revenue visibility, and improving margins in industrial systems supported by price increases and operating leverage. The firm is expanding manufacturing capacity across transformers, switchgear and circuit breakers and is investing in its semiconductor/OSAT businesses with a phased scale-up plan tied to G2 commissioning and customer qualification. Analysts have raised estimates to bake in higher power-systems growth while moderating industrial margin assumptions and derive a revised SoTP-based two-year forward TP of INR1,140. The call is therefore predicated on sustained order conversion, timely capacity commissioning and semiconductor qualification; any slippage in these execution points would undermine the earnings and valuation trajectory.

Catalysts: Conversion of a materially larger order book into revenue through steady execution; Commissioning and ramp-up of new facilities (eg: Sehore/Bhopal capacity additions); Successful G2 semiconductor unit qualification and commercial production; Sustained export traction and customer qualification in international utilities; Price realisation and margin retention from product mix optimisation

Risks: Slowdown in T&D capex; Increase in commodity input prices; Weak motor demand impacting industrial systems; Limited OSAT/semiconductor experience and lengthy qualification cycles; Delays or cost overruns in capacity expansion projects

**YES Securities, 2026-10-24** (Q2FY27): Buy; TP 985 (previous None); CMP 813  [`Main_CGPOWER_Q2FY27_3ca37bb0d923fd38e99b19ae.json`]

Thesis: We initiate coverage with a BUY and a target price of INR985 versus a CMP of Rs813, arguing that CG Power is positioned to monetise the T&D supercycle and export opportunities. The thesis rests on capacity additions—including ramping transformer capacity towards an installed base of 120,000 MVA—and large pipeline opportunities such as the draft NEP/GEC-III investment potential and BESS spending cited in the report. The company also has tangible early wins, including a single largest US order of INR9bn and a sizeable order book, which support near-term revenue visibility while Power Systems (PS) is expected to drive margin expansion. The call is therefore a play on execution (capacity commissioning, export conversion and maintaining pricing) translating the backlog and investments into sustainable cash flows and higher profitability.

Catalysts: T&D supercycle and government-linked programmes (draft NEP / GEC-III) expanding opportunity pool; Capacity additions and commissioning toward 120,000 MVA installed transformer capacity; Large export wins including the INR9bn US order and management focus on exports; Price realisation in Power Systems and motors that supports margin expansion; Commercial ramp-up of OSAT/semiconductor operations (targeted commercial production mid-to-end CY27); Order inflow momentum and a larger opening order book (reported order book figure cited in results); Certifications and FTAs enabling access to export markets

Risks: Aggressive pricing competition in LT motors weighing on margins; Margin pressure in Railways due to tender-based contracts and stiff competition; Inability to pass on input inflation to customers, compressing margins; Execution risk on greenfield and brownfield capacity additions and commissioning delays; Semiconductor/OSAT business is nascent and may not contribute near-term; High capex leading to negative FCF in the short term and working-capital strain; Dependence on export certifications (e.g., American Association for Railroads) for international expansion; If order inflows slow or prices normalise, operating leverage and forecasted margins may not materialise

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Buy TP 1000

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-05 [Manufacturing Unit Closure due to Environmental Violations; +0.0/-0.95]: CG Power and Industrial Solutions Ltd received a directive from the Maharashtra Pollution Control Board (MPCB) to close down all manufacturing operations at its plant in Chhatrapati Sambhajinagar. This action was taken due to alleged violations of India's clean air and water laws. Following this news, the company's shares experienced a decline of approximately 4-4.3%. The company has stated that t
- 2026-10-29 [Strategic Investment by Axiro Semiconductor; +0.8/-0.1]: CG Power and Industrial Solutions Ltd's unit, Axiro Semiconductor, has made a strategic investment in Thinsic. This move indicates an expansion or strengthening of CG Power's presence and capabilities within the semiconductor sector, potentially through technology acquisition or market development.
- 2026-10-26 [Unit Secures Significant Kavach Order; +0.9/-0.0]: CG Power and Industrial Solutions' unit has received a substantial order worth approximately 4.33 billion rupees. This order is specifically for 'Kavach' and was awarded by Chittaranjan Locomotive Works.
- 2026-10-23 [Power Transformer Facility Capacity Enhancement; +0.95/-0.0]: CG Power and Industrial Solutions Ltd. has approved a significant capacity enhancement of its power transformer facility by 10,000 MVA. This expansion project is estimated to cost 680 million rupees and is expected to be completed within 12 to 15 months.
- 2026-10-23 [September Quarter Consolidated Net Profit; +0.7/-0.0]: CG Power and Industrial Solutions Ltd. reported a consolidated net profit after tax (PAT) of 4.12 billion rupees for the September quarter.
- 2026-10-23 [GIS Brownfield Project Capex Enhancement; +0.85/-0.0]: CG Power and Industrial Solutions Ltd. has approved an increase in the capital expenditure (CAPEX) for its GIS Brownfield project located at Vilholi, raising the investment to 446.2 million rupees.
- 2026-10-23 [Ambad S1 Unit Expansion Project Investment; +0.9/-0.0]: CG Power and Industrial Solutions Ltd. is undertaking an expansion project for its S1 Unit in Ambad, which entails a substantial investment of 3 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / heavy_electrical): YoY growth; large orders; export share. row in B: 78% % YoY (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / heavy_electrical): order book / TTM revenue; growth. row in B: 236 Rs bn (Q2 FY27, ok)
- **Revenue execution** (`revenue_growth`, shared; infra / heavy_electrical): revenue growth vs the order book and guidance. row in B: 30.1 % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. row in B: 14.2 % (Q2 FY27, ok)
- **Capacity expansion** (`capacity_expansion`, shared; infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). row in B: 10,000 MVA (Q2 FY27, ok)
- **Working capital** (`working_capital_days`, shared; infra / heavy_electrical): net working capital days; advances. row in B:  as printed (Q2 FY27, not_disclosed)
- **DC orders** (`dc_orders`, shared; ai_dc / electrical_infra): DC share of order inflow or named DC orders. row in B:  as printed (Q2 FY27, not_disclosed)
- **Order inflow and book** (`order_inflow_book`, shared; ai_dc / electrical_infra): total; YoY. row in B: 85 Rs bn (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / electrical_infra): vs guidance. row in B: 14.2 % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. row in B: 3,600 units (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

