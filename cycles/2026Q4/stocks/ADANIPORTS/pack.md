# ADANIPORTS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**Adani Ports and Special Economic Zone Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ADANIPORTS/`.

- **infra** (SCTR_0005): held, start weight 6.61%; sub-sector **ports** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ADANIPORTS.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ADANIPORTS
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/broker/Q2FY27/Main_ADANIPORTS_Q2FY27_bf9559d46a90626aceec3a8d.json", kind: broker, period: "Q2 FY27 update; FY25 to FY29E financials; Dec-27 / Dec-28E valuation", doc_date: 2026-12-06}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefba.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce5685.txt", kind: concall_summary (Evos BV acquisition call), period: "Q2 FY27 / Evos transaction", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefba.json", kind: concall_summary_pos, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce5685.json", kind: concall_summary_pos (Evos), period: "Evos transaction", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/Neg_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefba.json", kind: concall_summary_neg, period: "Q2 FY27", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/Neg_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce5685.json", kind: concall_summary_neg (Evos), period: "Evos transaction", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefba.json", kind: concall_summary_plan, period: "FY27 H2 and FY27 guidance", doc_date: 2026-11-02}
  - {path: "cycles/2026Q4/stocks/ADANIPORTS/concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce5685.json", kind: concall_summary_plan (Evos), period: "Evos transaction", doc_date: 2026-11-02}
business_type: volume_asset_owner
template_fit: partly_fits
template_fit_reason: "Ports are volume x tariff (fits). Logistics (trucking, freight forwarding, ICDs) and marine (138 vessels) are manpower and asset-light services, not port assets. Evos BV (liquid storage, take-or-pay, CPI-linked contracts) fits contracted_cash_flow more than volume_asset_owner. No revenue split by business is in the pack except international ports."
template_fit_source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (segment bullets); concall: Pos_ADANIPORTS_Q2FY27_6aef (Evos); broker p.1"
segments:
  - {name: "Domestic ports", what_it_does: "Port terminals on India's coasts: Mundra, Hazira, Dhamra, Kattupalli, Ennore, Krishnapatnam, Paradip (18 MT expansion completed), Vizhinjam (see separate line)", share: "Q2 FY27 revenue up 13% YoY; level not in documents; EBITDA margin 72.5%", base: "consolidated segment, Q2 FY27", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Domestic Port Network bullet)"}
  - {name: "Domestic port volumes", what_it_does: "Volume (mntpa) of domestic ports", share: "FY26 451 mntpa; FY27E 474 mntpa (broker estimate); total 500 mntpa FY26 with international 49", base: "volume, FY26 actual per chart", source: "broker p.2 (Exhibit 1 chart)"}
  - {name: "International ports", what_it_does: "Colombo (CWIT, automated terminal, doubling 1.6 to 3.2 mn TEU), Australia, Tanzania (berth extension planned), Haifa (war-related drag)", share: "16.2% of Q2 FY27 consolidated revenue (d) 1,839 / 11,340; 12.9% of EBITDA (d) 878 / 6,807", base: "Q2 FY27 consolidated", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (International Ports bullet); concall: Plan_ADANIPORTS_Q2FY27_6aea (Colombo, Australia, Tanzania bullets)"}
  - {name: "International port volumes", what_it_does: "Volume (mntpa) of international ports", share: "FY26 49 mntpa; FY27E 94 mntpa (broker estimate)", base: "volume", source: "broker p.2 (Exhibit 1 chart)"}
  - {name: "Logistics", what_it_does: "Trucking, integrated freight forwarding, ICDs (Virochan Nagar, Malur), EXIM yards, empty-yard and warehouse integration; asset-light and manpower-led", share: "Q2 FY27 revenue up 21% YoY; level not in documents", base: "Q2 FY27 consolidated segment", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Logistics bullets); concall: Plan_ADANIPORTS_Q2FY27_6aea (logistics bullet)"}
  - {name: "Marine", what_it_does: "Vessel fleet (138 vessels), offshore logistics, subsea solutions", share: "Q2 FY27 revenue up 57%, EBITDA up 32% YoY; level not in documents", base: "Q2 FY27 consolidated segment", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Logistics and Marine bullet)"}
  - {name: "Container terminals (Mundra CT5 and others)", what_it_does: "CT5 at Mundra expected to start operations in coming weeks (as of 2 Nov 2026); Mundra transshipment mix to return to 20-22% after CT5", share: "not_in_this_document", base: "n/a", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (CT5 bullets)"}
  - {name: "Karanja Terminal and Logistics (KTLPL)", what_it_does: "Acquired 100% under IBC (NCLT Mumbai approval); multipurpose terminal at Karanja Creek, Raigad; 5 mntpa today; plan to double to 10 mntpa with Rs 20 bn+ over 10 years; no rail connection yet; described as the 17th domestic port", share: "not_in_this_document (acquisition completed per broker)", base: "n/a", source: "broker p.1 (Deal contours); broker p.3 (Exhibit 7)"}
  - {name: "Vizhinjam (AVVPL)", what_it_does: "Vizhinjam port, Phase 2 scheduled for delivery by December 2028, on track per management; shown as a separate line in the broker SOTP", share: "not_in_this_document", base: "n/a", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (Vizhinjam bullet); broker p.4 (Exhibit 10)"}
  - {name: "Dry bulk and coastal coal", what_it_does: "Coal and iron-ore handling; Dhamra iron-ore exports hit by an export ban after a vessel incident; coastal coal share lower at discharge ports; rail-sea-rail strategy", share: "not_in_this_document", base: "n/a", source: "concall: Neg_ADANIPORTS_Q2FY27_6aea (Dry Bulk bullet); concall: Plan_ADANIPORTS_Q2FY27_6aea (coastal coal bullet)"}
  - {name: "SEZ, land and warehousing", what_it_does: "Mundra empty-container yard on 120 acres (full), plans for 200 more acres and an integrated warehouse; industrial-zone development at Krishnapatnam and Dhamra", share: "not_in_this_document", base: "n/a", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Commercial Monetization bullet); concall: Plan_ADANIPORTS_Q2FY27_6aea (SEZ bullet)"}
  - {name: "Evos BV (European liquid storage; agreed to acquire 100%)", what_it_does: "Eight port-based liquid terminals in five countries; take-or-pay, CPI-linked contracts with Tier-1 customers; blending and distribution; capacity from about 5.5 to 11.5 million cubic metres", share: "CY25 revenue EUR 392 mn; EBITDA margin 56%; not in APSEZ revenue yet (pending closing)", base: "Evos CY25 (not APSEZ)", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aef (Evos); concall: Pos_ADANIPORTS_Q2FY27_6aef (Evos bullets)"}
  - {name: "GMB (Pipavav) concession", what_it_does: "Concession process progressing; comfort letter issued to Pipavav", share: "not_in_this_document", base: "n/a", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (GMB bullet)"}
company_leads_with:
  - {fact: "Q2 FY27 consolidated revenue Rs 11,340 cr, up 24% YoY; EBITDA Rs 6,807 cr, up 23% (d) margin 60.0%", period: "Q2 FY27", base: "consolidated", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea"}
  - {fact: "FY27 guidance raised: revenue Rs 44,000-46,000 cr and EBITDA Rs 26,000-26,500 cr, each up Rs 1,000 cr; capex guidance up Rs 3,000 cr", period: "FY27", base: "consolidated (company guidance)", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (first bullet); concall: Pos_ADANIPORTS_Q2FY27_6aea (Broad-Based bullet)"}
  - {fact: "Evos BV (100%) agreed: enterprise value EUR 2.56 bn, equity EUR 1.18 bn; CY25 revenue EUR 392 mn; 56% EBITDA margin; all-cash, debt-funded", period: "CY25 (Evos); transaction agreed", base: "Evos standalone", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aef; concall: Pos_ADANIPORTS_Q2FY27_6aef"}
  - {fact: "International ports Q2 revenue Rs 1,839 cr, up 71%; EBITDA Rs 878 cr, more than tripled; margin 47.7% vs 24.2% a year ago", period: "Q2 FY27", base: "international ports segment", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (International Ports bullet)"}
  - {fact: "Karanja Terminal (KTLPL) acquisition completed: 100% for about Rs 6.8 bn upfront cash under IBC; plan to invest Rs 20 bn+ over 10 years to take capacity from 5 to 10 mntpa", period: "completed (broker dated 2026-12-06)", base: "KTLPL standalone", source: "broker p.1 (Deal contours); broker p.3 (Exhibit 6)"}
  - {fact: "Domestic ports revenue up 13% YoY with EBITDA margin 72.5%; Marine revenue up 57%, EBITDA up 32%, fleet 138 vessels; Logistics revenue up 21%", period: "Q2 FY27", base: "segment", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}
  - {fact: "Second-half drivers named by management: CT5 (Mundra), Colombo and Vizhinjam; volume and cost visibility described as largely in hand", period: "H2 FY27", base: "company outlook", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (second-half bullets); concall: Pos_ADANIPORTS_Q2FY27_6aea (Visible Second-Half bullet)"}
kpis:
  - {id: consolidated_revenue, name_in_document: "Consolidated revenue", unit: "Rs cr", disclosed: yes, where: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea", kind: own, latest: {value: 11340, period: "Q2 FY27", base: consolidated, source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea"}}
  - {id: consolidated_ebitda, name_in_document: "EBITDA", unit: "Rs cr", disclosed: yes, where: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea; Pos_ADANIPORTS_Q2FY27_6aea", kind: own, latest: {value: 6807, period: "Q2 FY27", base: consolidated, source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea"}}
  - {id: international_revenue, name_in_document: "International ports revenue", unit: "Rs cr", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea (International Ports bullet)", kind: own, latest: {value: 1839, period: "Q2 FY27", base: "international ports", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: international_ebitda, name_in_document: "International ports EBITDA", unit: "Rs cr", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea (International Ports bullet)", kind: own, latest: {value: 878, period: "Q2 FY27", base: "international ports", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: domestic_ebitda_margin, name_in_document: "Domestic ports EBITDA margin", unit: "%", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Domestic Port Network bullet)", kind: own, latest: {value: 72.5, period: "Q2 FY27", base: "domestic ports", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: domestic_revenue_growth, name_in_document: "Domestic ports revenue growth", unit: "% YoY", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea", kind: own, latest: {value: 13, period: "Q2 FY27", base: "domestic ports", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: logistics_revenue_growth, name_in_document: "Logistics revenue growth", unit: "% YoY", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea", kind: own, latest: {value: 21, period: "Q2 FY27", base: "logistics", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: marine_revenue_growth, name_in_document: "Marine revenue growth", unit: "% YoY", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea", kind: own, latest: {value: 57, period: "Q2 FY27", base: "marine", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: fleet_vessels, name_in_document: "Fleet", unit: "vessels", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Logistics and Marine bullet)", kind: own, latest: {value: 138, period: "Q2 FY27 (as stated)", base: "marine", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea"}}
  - {id: net_debt_to_ebitda, name_in_document: "Net debt to EBITDA", unit: "x", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Strong Balance Sheet bullet); concall: Pos_ADANIPORTS_Q2FY27_6aef; concall: Plan_ADANIPORTS_Q2FY27_6aef", kind: own, latest: {value: 1.8, period: "not stated (bullet: over the past two years)", base: "not stated", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (see flags for other figures)"}}
  - {id: pro_forma_net_debt_to_ebitda_evos, name_in_document: "Pro forma net debt/EBITDA after Evos", unit: "x", disclosed: yes, where: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aef; Plan_ADANIPORTS_Q2FY27_6aef", kind: own, latest: {value: 2.76, period: "pro forma at closing", base: "pro forma", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aef"}}
  - {id: capacity_target_mntpa, name_in_document: "Port capacity target", unit: "bn tonnes per year", disclosed: yes, where: "concall: Pos_ADANIPORTS_Q2FY27_6aea; broker p.2 (Exhibit 1)", kind: own, latest: {value: 1, period: "by FY31 (slightly ahead of 2031 if on track)", base: "company target", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Strategic Capacity bullet)"}}
guidance:
  - {item: "FY27 revenue", status: given, value: "Rs 44,000-46,000 cr (raised by Rs 1,000 cr)", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea; Plan_ADANIPORTS_Q2FY27_6aea (first bullet)"}
  - {item: "FY27 EBITDA", status: given, value: "Rs 26,000-26,500 cr (raised by Rs 1,000 cr); margin guidance is assumption-based, not formulaic", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea; Plan_ADANIPORTS_Q2FY27_6aea (margin bullet)"}
  - {item: "FY27 capex", status: given, value: "raised by Rs 3,000 cr, focused on India (Mundra, Dhamra, Hazira, Vizhinjam); absolute FY27 capex figure not in the pack", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea; Plan_ADANIPORTS_Q2FY27_6aea (capex bullets)"}
  - {item: "Port capacity", status: given, value: "1 bn tonnes per year by FY31, potentially slightly ahead of 2031", source: "concall: Pos_ADANIPORTS_Q2FY27_6aea (Strategic Capacity bullet); Plan_ADANIPORTS_Q2FY27_6aea (CT5 bullet)"}
  - {item: "Vizhinjam Phase 2", status: given, value: "delivery by December 2028; no change to timeline", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (Vizhinjam bullet)"}
  - {item: "Colombo", status: given, value: "CWIT Phase 2 doubles capacity to 3.2 mn TEU; improved realization and cost efficiency expected to be sustainable", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (Colombo bullets)"}
  - {item: "International ports margin by entity", status: given, value: "no entity-by-entity margin view yet (1-2 more quarters); Australia stable in a 1-2% band; Tanzania broadly constant", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (international portfolio bullet)"}
  - {item: "Mundra transshipment mix", status: given, value: "back to about 20-22% after CT5 starts", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (Mundra transshipment bullet)"}
  - {item: "Logistics margin", status: given, value: "around current levels (manpower-led, no material machine or fuel cost)", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (logistics margin bullet)"}
  - {item: "Evos leverage", status: given, value: "pro forma net debt/EBITDA 2.76x at closing, back to about 2.5x (target) by end-FY27; another bullet says 'next year' (see flags)", source: "concall: Plan_ADANIPORTS_Q2FY27_6aef (first bullet); concall: OverallSummary_ADANIPORTS_Q2FY27_6aef"}
  - {item: "Evos ROCE", status: given, value: "about 7% now; double-digit in 2-3 years without incremental capex", source: "concall: Pos_ADANIPORTS_Q2FY27_6aef (Return and Deleveraging bullet); concall: OverallSummary_ADANIPORTS_Q2FY27_6aef"}
  - {item: "Evos financing", status: given, value: "local-currency debt at about 4.5% cost of capital; no capacity capex planned near term", source: "concall: Plan_ADANIPORTS_Q2FY27_6aef (financing and capex bullets)"}
  - {item: "Evos closing", status: given, value: "regulatory approvals and works council consultation to begin immediately; detailed plan after due diligence and closing", source: "concall: Plan_ADANIPORTS_Q2FY27_6aef (first and business-plan bullets)"}
  - {item: "Acquisition pipeline", status: given, value: "more than 20 international opportunities under evaluation; only accretive deals; focus on container and liquid assets in developed markets", source: "concall: Plan_ADANIPORTS_Q2FY27_6aea (international bullets); concall: Plan_ADANIPORTS_Q2FY27_6aef (pipeline bullet)"}
  - {item: "Fiscal PAT and EBITDA margin beyond FY27", status: not_in_this_document, value: null, source: "concall: OverallSummary and Plan read for both calls; broker p.1 and p.5 contain broker forecasts, not company guidance"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm]
  cross_check: [ev_per_tonne, pe_on_5y_avg_eps]
  not_used: ["pb (book is historic cost; default)", "ev_ebitda_ttm on current EV with Evos in the EBITDA or the deal debt left out (Evos not closed, not in consolidated)"]
  reason: "A port owner earns on volume through long-life assets, so EV/EBITDA is the main measure; capacity per tonne is a cross-check, and the pending Evos deal and the non-port lines are separate parts."
  follows: "infra/ports note section 4 (SOTP for multi-segment owners)"
  sotp_parts:
    - {part: "Ports (domestic and international)", method: "ev_ebitda_ttm on consolidated port EBITDA", input: "Q2 FY27 international ports EBITDA share (deck-based segment data); domestic split not_in_profile"}
    - {part: "Logistics and marine", method: "EV/EBITDA on segment EBITDA", input: "not_in_profile (segment levels not in documents; broker SOTP EBITDA is an estimate)"}
    - {part: "Evos BV (European liquid storage, not yet closed)", method: "EV/EBITDA on the deal, shown apart from consolidated EV", input: "EV EUR 2.56 bn, equity EUR 1.18 bn, CY25 EBITDA margin 56% (concall: OverallSummary_ADANIPORTS_Q2FY27); web facts carry URL and date and do not become KPI values"}
  needs_input: ["ev_per_tonne: port capacity in the profile (volumes only), metric not computed by code", "sotp_parts: logistics and marine segment EBITDA, domestic port split", "Evos: closing date and acquisition debt; consolidated EV excludes it until closing"]
valuation_inputs:
  - {fact: "Broker target price Rs 2,300 (previous Rs 2,200), dated 2026-12-06; target date printed as Dec-27 on p.1 and valuation on Dec-28E on p.4 (see flags)", share_count: "n/a", source: "broker p.1 (header and TP box); broker p.4 (Exhibit 10); broker p.6 (recommendation history)"}
  - {fact: "Report price Rs 1,917 at 2026-12-06; market cap Rs 4,417 bn; 2,304.0 mn shares outstanding", share_count: "2,304.0 mn (broker p.1); 2,304 mn in FY26 and FY27E (broker p.5)", balance_sheet_date: "not_in_this_document", source: "broker p.1 (Stock Data)"}
  - {fact: "Net debt FY26 Rs 466,195 mn (actual); FY27E Rs 392,222 mn; FY28E Rs 374,694 mn (broker forecast)", balance_sheet_date: "Mar-26 (FY26), Mar-27E", base: "consolidated, broker", source: "broker p.5 (Balance Sheet); broker p.1 (Net-debt FY27E)"}
  - {fact: "Total debt FY26 Rs 551,030 mn; cash and equivalents FY26 Rs 51,616 mn; minority interests FY26 Rs 28,562 mn", balance_sheet_date: "Mar-26", base: "consolidated, broker", source: "broker p.5 (Balance Sheet)"}
  - {fact: "KTLPL: upfront cash about Rs 6.8 bn for 100%; capital employed Rs 13 bn (FY29) rising to Rs 27 bn (FY32-35) per broker; capex Rs 20 bn+ over 10 years", period: "FY29-FY35", base: "KTLPL standalone", source: "broker p.1 (Deal contours); broker p.3 (Exhibit 6)"}
  - {fact: "Evos BV: enterprise value EUR 2.56 bn; equity value EUR 1.18 bn; CY25 revenue EUR 392 mn; 56% EBITDA margin; 'all-cash', debt-funded", period: "CY25", base: "Evos standalone (not in APSEZ consolidated yet)", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aef; concall: Pos_ADANIPORTS_Q2FY27_6aef"}
  - {fact: "FY26 consolidated: revenue Rs 387,358 mn; EBITDA Rs 228,514 mn; adjusted PAT Rs 138,352 mn; reported PAT Rs 128,062 mn", period: "FY26", base: "consolidated, broker", source: "broker p.5 (Profit & Loss)"}
  - {fact: "FY27E consolidated: revenue Rs 452,159 mn; EBITDA Rs 269,025 mn; adjusted PAT Rs 154,458 mn", period: "FY27E", base: "consolidated, broker estimate", source: "broker p.1 (Financial snapshot); broker p.5; broker p.4 (Exhibit 9)"}
  - {fact: "FY27E capex Rs 178,433 mn; FY26 capex Rs 153,203 mn (cash flow)", period: "FY26 actual, FY27E", base: "consolidated, broker", source: "broker p.5 (Cash flows)"}
  - {fact: "Broker SOTP segment EBITDA (Dec-28E, Rs bn): domestic ports ex AVVPL 265; international ports 36; marine 25; logistics 18; AVVPL (Vizhinjam) 5", period: "Dec-28E", base: "broker estimate", source: "broker p.4 (Exhibit 10)"}
  - {fact: "Q2 FY27 consolidated revenue Rs 11,340 cr and EBITDA Rs 6,807 cr (company); broker quarterly base not given in the report", period: "Q2 FY27", base: "consolidated", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aea"}
break_signals:
  - {signal: "Broker: capex per mntpa for Karanja about Rs 2.7 bn vs Rs 1.7 bn per mntpa in the Ambition 2031 roadmap for domestic ports", source: "broker p.1 (Deal contours and capex paragraph)"}
  - {signal: "Broker risk: KTLPL lacks rail connectivity; concession extension (15-40 years) depends on conditions; utilization and realization assumptions (80%, 5% CAGR) are broker assumptions", source: "broker p.1 (risk_factors); broker p.3 (Exhibit 6)"}
  - {signal: "Marine margins fell in July and August as 7-8 vessels could not transit the Strait of Hormuz; fixed costs and war insurance continued", source: "concall: Neg_ADANIPORTS_Q2FY27_6aea (Marine Margin Pressure bullet)"}
  - {signal: "Haifa: war-related drag persists; management expects stability at a depressed level, not recovery", source: "concall: Neg_ADANIPORTS_Q2FY27_6aea (Persistent Haifa bullet)"}
  - {signal: "Dhamra iron-ore exports hit by an export ban after a vessel incident (described as a lasting volume setback)", source: "concall: Neg_ADANIPORTS_Q2FY27_6aea (Dry Bulk bullet)"}
  - {signal: "Q1 container throughput disrupted (manual storage, congestion), improved since: transshipment volumes above 800,000 in August", source: "concall: Neg_ADANIPORTS_Q2FY27_6aea (Temporary Container bullet)"}
  - {signal: "Leverage after Evos: pro forma net debt/EBITDA 2.76x vs 2.5x target, with return to target by end-FY27 (company) or next year (Plan)", source: "concall: OverallSummary_ADANIPORTS_Q2FY27_6aef; Neg_ADANIPORTS_Q2FY27_6aef; Plan_ADANIPORTS_Q2FY27_6aea (leverage bullet)"}
web_facts:
  - {fact: "Karanja Terminal (KTLPL): existing capacity about 5 mntpa, target 10 mntpa with Rs 2,000 cr+ over about 10 years; NCLT Mumbai approved the Rs 682.01 cr resolution plan, giving APSEZ 100%; 17th domestic port. Confirms the broker's 671 mntpa is not Karanja's own capacity", source: web, url: "https://www.businesstoday.in/latest/corporate/story/adani-ports-adds-17th-domestic-port-to-acquire-karanja-terminal-for-rs-682-crore-571484-2026-12-06", date: 2026-12-06}
  - {fact: "Evos BV: 100% from Igneo Infrastructure Partners, all-cash, debt-funded; EV EUR 2.56 bn, equity about EUR 1.18 bn (subject to closing adjustments); 11.7x CY25 EV/EBITDA (CY25 revenue EUR 392 mn, EBITDA EUR 219 mn); subject to regulatory approvals and works council consultation; announced 5 Nov 2026", source: web, url: "https://www.deccanherald.com/business/adani-ports-to-acquire-100-evos-bv-at-enterprise-value-of-256-billion-euros-4208603", date: 2026-11-05}
  - {fact: "APSEZ net debt/EBITDA 1.8x at 30 Sep 2026 (Q2 FY27; Q1 FY27 1.9x), TTM basis; guidance ceiling up to 2.5x unchanged; gross debt Rs 57,717 cr, cash Rs 12,502 cr. Pre-Evos", source: web, url: "https://www.freepressjournal.in/business/apsez-q2-net-profit-jumps-to-3682-crore-revenue-hits-11340-crore-fy27-guidance-increased", date: 2026-10-28}
flags:
  - {type: basis_conflict, detail: "Leverage basis: 1.8x is reported Q2 FY27 (pre-Evos, concall Pos_6aea); ~2.5x is broker net debt/FY27E EBITDA incl. Evos (broker p.1); 2.76x is pro forma at Evos closing (concall Overall_6aef)."}
  - {type: period_conflict, detail: "TP horizon: broker p.1 calls Rs 2,300 a Dec-27 target; broker p.4 Exhibit 10 values on Dec-28E EBITDA."}
```

## B. KPI values for ADANIPORTS (`cycles/2026Q4/data/kpi/kpi_values.csv`, 46 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 11340 | 9167 (Q2 FY26) | 10821 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 6807 | 5340 (Q2 FY26) | 6253 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 60 | 58 (Q2 FY26) | 58 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 378 | 837 (Q2 FY26) | 853 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 1006 | 1223 (Q2 FY26) | 1087 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 1713 | 1264 (Q2 FY26) | 1711 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 4466 | 3690 (Q2 FY26) | 4307 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 3682 | 3120 (Q2 FY26) | 3650 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 15.72 | 14.39 (Q2 FY26) | 15.71 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 60.99 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 63399 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 10927.5 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 13624.9 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 66.0314 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| consolidated_revenue |  | Q2 FY27 | 11,340 | not disclosed | not disclosed |  | Rs cr | consolidated | concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aea2379bf0d | 2026-11-02 | extract | ok | up 24% YoY; Only YoY growth (24%) printed in concall summary; no year-ago or Q1 FY27 value |
| consolidated_ebitda |  | Q2 FY27 | 6,807 | not disclosed | not disclosed |  | Rs cr | consolidated | concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aea2379bf0d | 2026-11-02 | extract | ok | up 23% YoY; Only YoY growth (23%) printed; no year-ago or Q1 FY27 value |
| international_revenue |  | Q2 FY27 | 1,839 | not disclosed | not disclosed |  | Rs cr | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | up 71% YoY; Only YoY growth (71%) printed; no year-ago or Q1 FY27 value |
| international_ebitda |  | Q2 FY27 | 878 | not disclosed | not disclosed |  | Rs cr | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | international EBITDA margin 47.7%; Year-ago EBITDA margin 24.2% is a margin, not Rs cr; no year-ago EBITDA value |
| domestic_ebitda_margin |  | Q2 FY27 | 72.5% | not disclosed | not disclosed |  | % | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | domestic ports; Summary says margins held at 72.5%; no year-ago or prior-quarter figure printed |
| domestic_revenue_growth |  | Q2 FY27 | 13% | not disclosed | not disclosed |  | % YoY | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | domestic ports; Growth rate only; no prior-year growth printed |
| logistics_revenue_growth |  | Q2 FY27 | 21% | not disclosed | not disclosed |  | % YoY | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | Growth rate only; no prior-year growth printed |
| marine_revenue_growth |  | Q2 FY27 | 57% | not disclosed | not disclosed |  | % YoY | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | marine EBITDA up 32%; Growth rate only; no prior-year growth printed |
| fleet_vessels |  | Q2 FY27 | 138 | not disclosed | not disclosed | not disclosed | vessels | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | marine fleet expanded to 138 vessels; No year-ago or Q1 FY27 vessel count printed; searched broker and concall |
| net_debt_to_ebitda | yes | not stated | 1.8 | not disclosed | not disclosed | 2.0 (31-Mar-2026; p.5; broker/Q2FY27/Main_ADANIPORTS_Q2FY27_bf9559d46a90626aceec3a8d.json) | x | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | bullet: over the past two years; No year-ago or prior-quarter leverage printed; 2.5x is a target; broker table Net Debt/EBITDA FY26 (Y/E Mar |
| pro_forma_net_debt_to_ebitda_evos |  | pro forma at closing | 2.76 | not disclosed | not disclosed | not disclosed | x | not stated | concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aef69845fc8 | 2026-11-02 | extract | ok | printed as about 2.76x; target 2.5x by end-FY27; Pro forma at closing; no year-ago or prior-quarter comparator printed; pro forma at closing |
| capacity_target_mntpa |  | by FY31 (slightly ahead of 203 | 1 | not disclosed | not disclosed | not disclosed | bn tonnes per ye | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | company target: 1 billion capacity; Forward target; no comparator printed; target is forward-looking; no year-end value printed |
| cargo_volume | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-11-02 | extract | not_disclosed | searched broker and concall; no Q2 cargo volume in MMT, concall gives trend only |
| capacity_additions | yes | Q2 FY27 | 18 | not disclosed | not disclosed |  | million metric t | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | completed 18 million metric ton expansion at Paradip; No year-ago or prior-quarter capacity addition printed |
| ebitda_margin_per_tonne | yes | Q2 FY27 | 72.5% | not disclosed | not disclosed |  | as printed | not stated | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | extract | ok | domestic port EBITDA margin; no per-tonne figure printed; Summary gives 72.5% only; no year-ago or prior-quarter figure printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue | INR44,000 crore–INR46,000 crore | FY27 | concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aea2379bf0d | 2026-11-02 | ok | raised by INR1,000 crore |
| guidance_fy27_ebitda | INR26,000 crore–INR26,500 crore | FY27 | concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aea2379bf0d | 2026-11-02 | ok | raised by INR1,000 crore |
| guidance_fy27_capex | capex guidance was increased by INR3,000 crore | FY27 | concall/Q2FY27/OverallSummary_ADANIPORTS_Q2FY27_6aea2379bf0d | 2026-11-02 | ok | absolute capex guidance not printed in this file |
| guidance_port_capacity | potentially reach the 1 billion capacity target slightly ahead of 2031 if execution remains on track | slightly ahead of 2031 | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aefb | 2026-11-02 | ok | CT5 to start operations in the coming weeks (Plan file) |
| guidance_vizhinjam_phase_2 | Vizhinjam Phase 2 remains scheduled for delivery by December 2028 | December 2028 | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aef | 2026-11-02 | ok |  |
| guidance_colombo | Colombo’s CWIT Phase 2 to lift Colombo’s share of aggregate revenue at a higher margin as volumes rise toward 3.2 million |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aef | 2026-11-02 | ok | Colombo doubling capacity to 3.2 million TEUs (overview file) |
| guidance_international_ports_margin_by_entity | Australia is expected to remain broadly stable within a 1%–2% margin band |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aef | 2026-11-02 | ok | entity-by-entity view deferred one to two quarters |
| guidance_mundra_transshipment_mix | Mundra’s transshipment mix is expected to return to about 20% to 22% after CT5 starts |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aef | 2026-11-02 | ok |  |
| guidance_logistics_margin | it expects margins to remain around current levels |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aef | 2026-11-02 | ok |  |
| guidance_evos_leverage | pro forma net debt/EBITDA to rise to 2.76x initially and then move back to the 2.5x guidance by end-FY27 | end-FY27 | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce56 | 2026-11-02 | ok |  |
| guidance_evos_roce | expects returns to move into double-digit territory over the next two to three years without incremental capex | next two to three years | concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce568 | 2026-11-02 | ok | starts from about 7% ROCE |
| guidance_evos_financing | The acquisition is planned to be funded with local-currency debt at an approximate 4.5% cost of capital |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce56 | 2026-11-02 | ok |  |
| guidance_evos_closing | APSEZ will begin regulatory approvals and works council consultation immediately for the 100% acquisition of Evos BV |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce56 | 2026-11-02 | ok | closing date not stated |
| guidance_acquisition_pipeline | The company is evaluating more than 20 international acquisition opportunities |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aea2379bf0d3c9c423aef | 2026-11-02 | ok |  |
| guidance_fiscal_pat_and_ebitda_margin_beyond_fy27 | expects PAT to trend into double-digit percentage terms as a share of revenue going forward |  | concall/Q2FY27/Plan_ADANIPORTS_Q2FY27_6aef69845fc8280d73ce56 | 2026-11-02 | ok | profile said not in document; Plan file has a PAT margin statement |

**Profile may be stale** (fetch agent, 2026-12-06): Karanja Terminal (KTLPL) 100% acquisition completed under IBC, about Rs6.8bn upfront; capacity 5 to 10 mntpa planned; not in profile lines (source broker/Q2FY27/Main_ADANIPORTS_Q2FY27_bf9559d46a90626aceec3a8d.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['ev_ebitda_ttm']; cross-check: ['ev_per_tonne', 'pe_on_5y_avg_eps']; not used: ['pb (book is historic cost; default)', 'ev_ebitda_ttm on current EV with Evos in the EBITDA or the deal debt left out (Evos not closed, not in consolidated)']
- reason: A port owner earns on volume through long-life assets, so EV/EBITDA is the main measure; capacity per tonne is a cross-check, and the pending Evos deal and the non-port lines are separate parts.; follows: infra/ports note section 4 (SOTP for multi-segment owners); needs input: ['ev_per_tonne: port capacity in the profile (volumes only), metric not computed by code', 'sotp_parts: logistics and marine segment EBITDA, domestic port split', 'Evos: closing date and acquisition debt; consolidated EV excludes it until closing']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 427154.0 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 51495.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 10927.47 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 24866.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/ADANIPORTS/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 478649.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 19.25 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 31.351 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 45.27 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 40.9564 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.489 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 40.9564 (DB freeze 2026-12-04) |
| pb | 4.4437 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.39 | % | ok | screener | stocks/ADANIPORTS/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 427,154 cr; rank (trading universe) 16; GICS Marine Ports & Services; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 17,119 cr | 6,955 cr | 40.6 | 4,886 cr | 24.03 | 13.5 | 1.14 | 10,209 cr | 6,395 cr |
| 2023 | 20,852 cr | 8,139 cr | 39.0 | 5,310 cr | 30.51 | 12.1 | 1.17 | 14,744 cr | 5,603 cr |
| 2024 | 26,711 cr | 11,602 cr | 43.4 | 8,566 cr | 41.16 | 17.4 | 0.93 | 15,197 cr | 7,780 cr |
| 2025 | 30,475 cr | 14,396 cr | 47.2 | 11,092 cr | 49.96 | 19.2 | 0.82 | 18,533 cr | 10,484 cr |
| 2026 | 38,736 cr | 17,143 cr | 44.3 | 12,806 cr | 59.11 | 16.2 | 0.66 | 20,429 cr | 5,109 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 13,625 cr; 1y / 3y TTM NI CAGR 13.939 / 26.117; quality comment: valid data
- Net debt Rs 51,495 cr at 31-Mar-26 (total debt 63,399 - cash 11,904, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 10,927 cr at 30-Sep-26; gross debt FY21 35,689, FY22 47,768, FY23 53,268, FY24 49,304, FY25 51,454, FY26 63,399. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.44; P/E 31.4; fwd P/E 1y / 2y 28.6 / 23.5
- Estimates: FY1 revenue growth 17.531; FY1 / FY2 EPS growth 6.437 / 29.269
- Price: close 1,854.00; change 1m / 3m / 6m / 1y 0.2% / 12.5% / 2.8% / 22.2%; distance from 52-week high -6.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 66.03% (0.00 pp), MF 4.95% (-0.29 pp), FII 15.95% (0.37 pp), pledged n/a%
- Street: 24 recommendations, buy ratio 1 (3m ago 0.958333333333333)
- Quant percentiles: quality 35.0954, STG 68.6901, LTG 61.5156, value 41.4956, RS 1y 72.0312, momentum 70.0297; bottom-quintile: none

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 91.5254 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0194 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0638 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 4.9466 | >= 2.5 |
| default probability (SDP) | 0.0319 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 516.2082 cr/day; % days 91.5254; one-mil % 0.0194; max 0.0638.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ADANIPORTS/quarterly.csv` <- https://www.screener.in/company/ADANIPORTS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 7067.0 | 6.0 | 4367.0 | 62.0 | 254.0 | 2885.0 | 2413.0 | 11.32 |
| Dec 2024 | 7964.0 | 15.0 | 4802.0 | 60.0 | 247.0 | 3020.0 | 2518.0 | 11.67 |
| Mar 2025 | 8488.0 | 23.0 | 5006.0 | 59.0 | 426.0 | 3532.0 | 3023.0 | 13.95 |
| Jun 2025 | 9126.0 | 21.0 | 5495.0 | 60.0 | 453.0 | 3848.0 | 3311.0 | 15.34 |
| Sep 2025 | 9167.0 | 30.0 | 5340.0 | 58.0 | 837.0 | 3690.0 | 3120.0 | 14.39 |
| Dec 2025 | 9705.0 | 22.0 | 5786.0 | 60.0 | 189.0 | 3611.0 | 3043.0 | 13.25 |
| Mar 2026 | 10738.0 | 26.0 | 6020.0 | 56.0 | 900.0 | 3700.0 | 3308.0 | 14.45 |
| Jun 2026 | 10821.0 | 19.0 | 6253.0 | 58.0 | 853.0 | 4307.0 | 3650.0 | 15.71 |
| Sep 2026 | 11340.0 | 24.0 | 6807.0 | 60.0 | 378.0 | 4466.0 | 3682.0 | 15.72 |

## 3. Return since the last rebalance

- infra: 10.9% (2026-09-16 -> 2026-12-03); vs benchmark 4.2 pp; contribution 0.72 pp; sub-sector 0.0 pp; stock-specific 4.2 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ADANIPORTS/Q2FY27/`)

Call: 2026-11-02; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87886.pdf

**Summary**

Management’s message was that the Evos acquisition gives APSEZ a strategically important, highly profitable European storage platform while keeping capital allocation disciplined. The company agreed to buy 100% of Evos BV for an enterprise value of EUR 2.56 billion, based on CY25 revenue of EUR 392 million and a 56% EBITDA margin, or 11.7x CY25 EV/EBITDA. Evos brings eight port-based terminals across five countries, strong links to major pipeline networks, and a contracted customer base with take-or-pay, CPI-linked agreements serving Tier-1 blue-chip clients, which management said supports stable cash flows. The growth case is centered less on new capacity and more on lifting utilisation, improving turnaround ratios, and expanding into higher-value services such as blending and distribution, with upside from transition fuels like SAF, biofuels, methanol and bioethanol. Management also pointed to a current ROCE of about 7% and said it could move into double digits over the next few years without incremental capex. Near term, the deal will push pro forma net debt/EBITDA to about 2.76x, before leverage trends back toward the 2.5x target over time.

**Positives**

- **Broad-Based Earnings Growth and Upward Guidance Revisions**: The company delivered a strong quarter with consolidated revenue up 24% year on year to INR11,340 crore and EBITDA up 23% to INR6,807 crore, supported by broad-based momentum across domestic ports, international ports, logistics and marine. Management increased FY27 revenue and EBITDA guidance by INR1,000 crore each and also lifted capex guidance, reflecting improved visibility and confidence that the growth trajectory is sustainable.
- **Domestic Port Network Expansion and High-Quality Asset Performance**: Domestic ports continued to generate industry-leading performance, with revenue up 13% while EBITDA margins held at 72.5%. The network is being expanded toward 1 billion metric tons across key assets including Mundra, Vizhinjam, Dhamra, Kattupalli and Ennore, and the completed 18 million metric ton expansion at Paradip strengthens the East Coast franchise and improves access to mineral and industrial demand in Eastern and Central India.
- **International Ports Becoming a Major Earnings Driver**: International ports posted their best-ever quarter, with revenue up 71% to INR1,839 crore and EBITDA more than tripling to INR878 crore, while margins expanded to 47.7% from 24.2% a year ago. The performance was led by Colombo, where the fully automated terminal delivered stronger-than-expected volumes and realizations, and further upside is expected as capacity is doubled from 1.6 million to 3.2 million TEUs and Phase 2 ramps up.
- **Logistics and Marine Businesses Scaling Rapidly**: The logistics segment grew 21% year on year, with recovery in container volumes and strong traction in asset-light and asset-zero businesses such as trucking and integrated freight forwarding. Marine also delivered standout growth, with revenue up 57% and EBITDA up 32%, supported by fleet additions, geographic expansion and entry into subsea solutions, while the fleet expanded to 138 vessels, reinforcing scale and diversification.
- **Visible Second-Half Growth Catalysts Across New Assets and Projects**: Management has clear visibility on multiple second-half contributors, including CT5, Colombo and Vizhinjam, with volumes, revenue and cost assumptions already largely in hand. Additional upside is expected from new businesses launched in September, EXIM yards moving into peak contribution, and the integration of the empty yard with warehouse operations, all of which should add incremental revenue and EBITDA.
- **Strong Balance Sheet and Disciplined Capital Deployment**: The company is expanding aggressively while maintaining financial discipline, having deployed more than INR30,000 crore of capex over the past two years with net debt to EBITDA at 1.8x. Management emphasized a strong balance sheet, careful capital allocation and a long-term investment horizon, which supports continued investment in capacity and growth without sacrificing financial flexibility.
- **Constructive Logistics Platform with Sustainable Economics**: Management views the logistics business as a durable growth pillar, with sustainable improvement expected as the integrated multimodal strategy is executed. The platform is scaling through trucking, international freight forwarding and ICD ramp-up, and its zero-capex, manpower-led structure supports margins that management says are better than competitors and likely to remain stable over time.
- **Strategic Capacity Investment Ahead of Demand**: Capex is being accelerated primarily in India to prepare for visible demand potential at key assets such as Mundra, Dhamra, Hazira and Vizhinjam. Management sees this as a proactive move to relieve capacity constraints, capture anticipated trade growth and potentially reach the 1 billion capacity target slightly ahead of 2031 if execution remains on track.
- **Improving Asset Mix and Commercial Monetization Opportunities**: The company is actively monetizing land and industrial opportunities within its port ecosystem, particularly at Mundra, Krishnapatnam and Dhamra, through warehousing and industrial-zone development. The empty-yard issue at Mundra was resolved constructively, and the new 120-acre facility is already full with plans for another 200 acres, creating a profitable end-to-end service offering that should improve productivity, turnaround time and cargo capture.
- **Positive Momentum in Commodity and Cargo Trends**: Underlying cargo trends are improving, with container operations normalizing after temporary disruptions, domestic volumes running at double-digit growth and coking coal supported by customer contracts and higher steel consumption. Coastal coal is emerging as a key growth opportunity, and the company believes its presence at both loading and discharge ports gives it a structural advantage in capturing this demand.
- **Disciplined International Expansion and Long-Term Strategic Advantage**: The company is actively evaluating international opportunities while applying strict return discipline, with any acquisition required to be accretive to both top-line and bottom-line growth. Management sees its long-term strategic horizon, automation capabilities and experience in building container terminals as a competitive advantage in developed markets, while liquid terminals are also viewed as attractive due to their role in the energy transition.

**Negatives**

- **Selective International M&A and Disciplined Capital Deployment**: The company is highly selective on overseas acquisitions and has already walked away from a potential transaction because it did not meet its required return-on-capital and shareholder return thresholds. This indicates a constrained M&A posture rather than aggressive expansion, with management unwilling to deploy capital unless the asset is expected to deliver returns comparable to the current business profile. The negative angle is not operational weakness but the failure to find overseas opportunities that clear the company’s investment hurdles.
- **Temporary Container Throughput Disruption**: Container volumes were negatively affected in the first quarter by manual storage operations used to support the maritime industry and congestion at Indian and overseas ports, which reduced productivity at Mundra and weighed on results. Management said the situation has since improved materially, with transshipment recovering and volumes rebounding above 800,000 in August, but the key downside theme is that network performance was vulnerable to operational bottlenecks and external congestion, creating a short-term hit to throughput and earnings.
- **Dry Bulk and Coastal Coal Structural Constraints**: The dry bulk and coastal coal businesses face structural challenges rather than purely temporary weakness. Iron ore exports at Dhamra were hurt after a vessel-related incident led to an export ban, creating a lasting volume setback. In coastal coal, the company captures materially better share at loading ports than at discharge ports, reflecting a fundamental mismatch caused by the location of power plants outside the catchment area. This creates a persistent gap in value-chain capture, even though management is trying to improve it through a rail-sea-rail strategy.
- **Marine Margin Pressure from Strait of Hormuz Disruption**: Marine EBITDA margins deteriorated in July and August because vessels could not transit the Strait of Hormuz, leaving multiple ships stranded and unable to reach contracted jobs while fixed costs and war insurance continued to be incurred. Around 7–8 vessels were affected, creating a direct hit to utilization and margins. Although conditions began to improve from September as transit resumed, the negative theme is the earnings sensitivity of the marine business to geopolitical route disruptions and the resulting inability to absorb fixed costs.
- **Persistent Haifa War-Related Operating Drag**: Haifa remains constrained by war-related or broader disturbance-related conditions, and management does not expect meaningful improvement from current levels. The issue is not a new deterioration but an ongoing adverse operating environment that limits the asset’s margin potential and creates a persistent drag on the international portfolio. Management’s view suggests stability at a depressed level rather than recovery, leaving this geography as a continuing source of weakness.

**Plans / guidance**

- Management raised FY27 revenue and EBITDA guidance by INR1,000 crore each, now targeting revenue of INR44,000 crore to INR46,000 crore and EBITDA of INR26,000 crore to INR26,500 crore, and also increased FY27 capex guidance by INR3,000 crore.
- Management said the FY27 capex increase will be focused primarily on India, with accelerated spending at Mundra, Dhamra, Hazira and Vizhinjam to capture anticipated demand growth and add capacity, while excluding international capex and any inorganic acquisition spend.
- The company expects the CT5 terminal to start operations in the coming weeks, which should add needed capacity after periods of congestion and high utilization, and management said continued execution could help reach the 1 billion capacity target slightly ahead of 2031.
- Vizhinjam Phase 2 remains scheduled for delivery by December 2028, and management said the project is still on track with no change to the timeline.
- Management expects Colombo’s CWIT Phase 2 to lift Colombo’s share of aggregate revenue at a higher margin as volumes rise toward 3.2 million, with further margin upside possible as economies of scale increase.
- Management said the international portfolio should not be assessed on a single EBITDA margin template; it wants one to two more quarters, including after Colombo reaches 3.2 million, before giving a more precise entity-by-entity view, while Australia is expected to remain broadly stable within a 1%–2% margin band and Tanzania should stay broadly constant aside from temporary volume variability from the planned 100-meter berth extension.
- The second half of FY27 is expected to be supported by Colombo, CT5 and Vizhinjam, with management saying volume, revenue and cost visibility is already strong and that CT5 is starting with secured volume, revenue and cost assumptions.
- Management expects new businesses launched in September, including EXIM yards at peak utilization and the integration of the empty yard with the warehouse, to contribute incremental revenue and EBITDA in the second half.
- Management said logistics growth is expected to remain sustainable and improve as it executes its integrated multimodal strategy, using trucking and international freight forwarding to capture Indian trade growth and cargo from neighboring ICDs, including ramp-up at Virochan Nagar and Malur.
- Management said full-year EBITDA margin guidance is assumption-based rather than formulaic, warned against extrapolating quarterly results mechanically, and indicated it will maintain strict operating cost discipline while maximizing revenue opportunities.
- Capex is being stepped up at Mundra, Dhamra, Hazira and Vizhinjam because management sees clear domestic demand potential, wants to anticipate future growth, and expects the higher spending to be driven by accelerated Indian projects rather than international expansion or inorganic acquisitions.
- The company is evaluating more than 20 international acquisition opportunities and will proceed only if a target improves both top-line and bottom-line growth at or above APSEZ’s own growth rate while also clearing filters on geopolitics, macroeconomics, financing conditions and local leadership quality.
- Management said overseas expansion will be more selective than its India playbook, with a primary focus on developed markets and a commodity-first, value-driven framework.
- Container terminals remain the primary international focus because management expects global container trade to keep growing through commoditization and industrialization, and it believes its automation capabilities provide an edge in developed markets.
- Liquid terminals are also under consideration as management expects ports to become gateways to the global energy transition.
- The improved realization and cost efficiency at CWIT are expected to remain sustainable, with further upside as volumes scale toward 3.2 million and revenue mix becomes more favorable.
- SEZ and land monetization remain part of the strategy, with continued warehousing and development efforts at Mundra and industrial-zone opportunities being explored at Krishnapatnam and Dhamra to attract industries and generate more cargo.
- Management said the company is planning to continue capitalizing Mundra land through warehousing and related infrastructure, including an integrated warehouse to support devanning and end-to-end services for customers.
- Coastal coal is being positioned as a key future growth area and the company is working on a rail-sea-rail strategy to improve end-to-end capture across the logistics chain.
- The company expects market share to improve in Q3 and Q4, though management cautioned that some recent cargo flows linked to the Middle East crisis may not repeat.

**Delivered this quarter (executed actions)**

- Consolidated Q2 revenue increased 24% year on year to INR11,340 crore and EBITDA rose 23% to INR6,807 crore, with growth broad-based across domestic ports, international ports, logistics and marine.
- Domestic ports revenue grew 13% while maintaining an industry-leading EBITDA margin of 72.5%, supported by capacity expansion efforts across Mundra, Vizhinjam, Dhamra, Kattupalli and Ennore toward 1 billion metric tons.
- The 18 million metric ton expansion at Paradip was completed, strengthening the East Coast franchise and improving access to mineral and industrial demand in Eastern and Central India.
- International ports delivered record performance, with revenue up 71% to INR1,839 crore and EBITDA more than tripling to INR878 crore, while EBITDA margin expanded to 47.7% from 24.2% a year ago.
- CWIT Colombo handled 2 million TEUs within 18 months of operations, and terminal capacity is being doubled from 1.6 million to 3.2 million TEUs to strengthen its transshipment hub position.
- Logistics revenue rose 21% year on year in Q2 FY27, container volumes rebounded 15% sequentially after the prior-quarter slowdown, truck revenue increased 28%, and integrated freight network revenues more than doubled.
- Marine revenue grew 57% and EBITDA increased 32%, supported by fleet additions, geographic expansion and entry into subsea solutions, while the fleet expanded to 138 vessels.
- More than INR30,000 crore of capex has been deployed over the past two years while net debt to EBITDA remained at 1.8x, indicating disciplined capital deployment alongside expansion.
- Mundra has been operating at about 90% to 92% average utilization in recent quarters, with some terminals above 100%, and Vizhinjam’s EXIM business has shown very good traction after launch.
- The company completed the 18 million metric ton Paradip expansion and continued advancing capacity and infrastructure build-out across key domestic ports including Mundra, Dhamra, Hazira and Vizhinjam.
- International EBITDA margin improved to 47.7% in the quarter, driven mainly by Colombo and also supported by Australia; Colombo’s fully automated terminal exceeded expectations on both revenue and volumes.
- Australia consolidation and stronger Tanzania throughput added to international performance, with Tanzania delivering its highest-ever container volume in 2Q.
- Container operations were temporarily hurt in Q1 by manual handling of stored boxes and congestion across Indian and overseas ports, but conditions improved from July, with more than 800,000 containers handled in August and similar run-rate performance in the current month.
- Liquid cargo continued to gain market share significantly, reinforcing the company’s strength in this commodity category.
- Coking coal performed well, supported by customer contracts and stronger steel consumption, and domestic volume growth was running in double digits by October 28.
- The Mundra empty-container yard dispute was resolved through a transparent, collaborative agreement that moved the activity inside the port premises, improving safety, security, cost efficiency, productivity and end-to-end turnaround time.
- The company has already opened a 120-acre empty yard that is full and is planning an additional 200 acres, alongside an integrated warehouse to provide end-to-end services and capture more cargo.
- Contract renegotiation on the Australian asset is underway, and one contract has already been reset to improve realizations.
- Colombo began operations on October 1, and management said shipping line contracts were already signed, providing direct visibility on revenue and volume for the port.
- EXIM yards are entering their peak phase, the empty yard business has begun, and warehouse integration is expected to add incremental revenue and EBITDA in the back half.
- ... more in `stocks/ADANIPORTS/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a constructive tone, saying the quarter showed resilience and the durability of the business model despite a challenging macro backdrop. Revenue and EBITDA each rose 19% year on year in Q1 FY27, to INR 10,821 crores and INR 6,541 crores, with domestic ports continuing to anchor performance and preserve an industry-leading 74% EBITDA margin. Growth in the core port business outpaced volume because of a better cargo mix, fuel surcharge pass-through, and higher associated services, while temporary disruptions at Krishnapatnam and softer Mundra container levels weighed on volumes. International ports were a standout, with record revenue, sharply higher EBITDA, and nearly tripled cargo volumes as Australian operations and Colombo ramped up. Logistics and marine also expanded, while management emphasized returns discipline, noting logistics RoCE improved to 10% and the balance sheet remained strong at 1.9x net debt-to-EBITDA. The company reiterated its push toward 1 billion metric tons of domestic capacity, with capex slightly ahead of guidance, and said it will continue to pursue selective acquisitions only if they meet strict return hurdles.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 5.9** (previous 7.7 at 2026-09-07); NA: none; caps: NNS capped at 3: SEBI enforcement/adjudication action settled with monetary payment by APSEZ MD and CFO reported in news theme_details; Composite ceiling: worst dimension NNS=3 capped QS at 5.9 (uncapped would be 7.3); sector label: Ports and logistics infrastructure

**MGS (management narrative): 8** (previous 8)
- Signed agreement to acquire 100% of Evos BV for EUR 2.56 billion at 11.7x CY25 EV/EBITDA, with disclosed CY25 revenue of EUR 392 million and 56% EBITDA margin
- Management states the deal is immediately accretive to top line and bottom line without diluting the group’s EBITDA profile
- Liquids handling capacity increases from ~5.5m cbm to ~11.5m cbm (~37 MMT), a step-change expansion of the liquids platform
- Contracted, CPI-linked take-or-pay agreements with Tier-1 customers support high visibility and hard-currency cash flows
- ROCE currently ~7% with management guiding to double-digit ROCE over the next few years without incremental capex, driven by utilization, mix, and efficiency gains
- Positioned to benefit from energy-transition products (SAF, biofuels, methanol/bio-methanol, bioethanol), adding higher-value services (blending, distribution) for incremental EBITDA

**RSS (risks from the call): 8** (previous 6)
- Near-term leverage rises to ~2.76x net debt/EBITDA post-transaction versus the 2.5x target, with a guided path back toward 2.5x by end-FY27
- Acquisition funded with euro-denominated debt at an approximate 4.5% cost of capital, aligning funding currency with hard-currency revenues to reduce currency mismatch risk
- Cash flow stability supported by mostly take-or-pay, CPI-linked mid- to long-term contracts with Tier-1 blue-chip clients
- Management does not flag regulatory, legal, or governance issues; leaseholds are long duration (some to 2070–2092) supporting operational continuity
- Mitigation plan articulated: deleveraging via operating cash generation, efficiency-led ROCE improvement without incremental capex, and balance sheet reorganization over time

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers are positive: PL Capital Buy (TP INR2,248 vs CMP INR1,761) and Motilal Oswal Buy (TP INR2,130; +25% vs CMP INR1,703)
- Upside thesis anchored to raised FY27 guidance (revenue INR440–460bn, EBITDA INR260–270bn, capex INR150–170bn) driven by higher-margin international ports and container terminal ramp-ups (CWIT/NQXT; international EBITDA margin 47.7%)
- Named capacity catalysts with identifiable triggers: CT-5 at Mundra to commence operations shortly with volumes secured; Letter of Award for two dry-bulk berths at Paradip; commissioning of Haldia bulk terminal
- Cross-broker corroboration on network expansion: Colombo transshipment capacity addition and rollout of integrated logistics and marine services to improve mix and margin visibility
- Further upside/valuation levers cited by PL Capital include asset monetisation (Vizhinjam 49% stake sale in process) and sustained international-terminal scale-up

**BRS (brokers' risks): 8** (previous 7)
- Worst broker-flagged risk: geopolitical disruptions at international ports (explicitly Haifa/Middle East) that could depress container/transshipment demand and impact volumes/margins
- Execution risk on named projects (CT-5, Colombo Phase II, Vizhinjam ramp-ups) is a stated condition for the Buy case; delays would affect volume and earnings progression
- Asset-specific operational constraint noted: temporary impact in Tanzania due to a 100m berth extension
- Financial sensitivity highlighted to capex phasing, cash generation and leverage; valuation depends on delivering port EBITDA and assigned multiples
- Despite these risks, broker sentiment is aligned (both Buy) and no governance/regulatory enforcement or fraud flags are raised

**NPS (news positives): 9** (previous 9)
- APSEZ to acquire 100% of Evos B.V. at €2.56bn EV (equity €1.18bn), adding 6.3m cbm across 8 European terminals with 56% EBITDA margin and long-term take-or-pay/CPI-linked contracts — a thesis-changing, company-specific expansion into Europe (items dated 2026-11-05/06)
- Acquisition financing of €2.775bn underwritten by MUFG (five-year term loan + two bridge facilities) at pricing 'well inside' prior group levels; investment-grade ratings (Baa3/BBB/BBB–) cited — evidences credible funding for the deal (2026-11-26/27)
- Strong operating and market validation alongside the deal: record 50 MMT cargo in Aug-2026 (+19% YoY) and raised FY27 guidance to ₹440–460bn revenue and ₹260–270bn EBITDA after Q2 (₹11,340cr revenue, PAT +16.5–17% YoY); Fitch affirmed BBB– Stable (2026-10-28/29 and 2026-09-02/03)

**NNS (news negatives): 3** (previous 8)
- SEBI settlement of disclosure violations involving APSEZ MD Karan Adani and CFO B. Ravi; both paid ~₹1.37m each to dispose adjudication proceedings tied to PMC Projects transactions — a formal regulatory action with monetary consequence (2026-09-10)
- Political/reputational risk: AAP’s Arvind Kejriwal alleged drugs are entering India via APSEZ’s Mundra Port, potentially inviting scrutiny of operations (2026-09-21/22)
- Operational/geopolitical headwinds reported: Haifa port volumes down 24% due to West Asia war and rail container volume declines (–11% in Q2FY27, –19% in Q1) flagged as risks (2026-09-04)

## 6. Broker reports (S3 `aiBrokerReport_output/ADANIPORTS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-28** (Q2FY27): Buy; TP 2248 (previous 2243); CMP 1761  [`Main_ADANIPORTS_Q2FY27_07b790d67f041c7f50fe690f.json`]

Thesis: PL Capital's Buy call is anchored on a raised FY27 guidance that lifts revenue, EBITDA and capex assumptions, driven chiefly by an international-ports led margin expansion and ramp-up of high-margin container terminals such as CWIT/NQXT. The firm highlights accelerating contributions from international ports, marine fleet growth and logistics scale-up alongside capacity additions at domestic ports and new ICDs as the engine for sustainable EBITDA growth. Management's targets — including ambitious domestic port capacity and asset monetisation plans — underpin the valuation and justify the maintained target price. The recommendation is therefore conditional on timely execution of CT-5/Colombo Phase II/Vizhinjam ramp-ups and successful monetisation or acquisitions that sustain the higher-margin mix.

Catalysts: 

Risks: 

**Motilal Oswal, 2026-10-23** (Q2FY27): Buy; TP 2130 (previous None); CMP 1703  [`Main_ADANIPORTS_Q2FY27_16fe5e72ae892936cd137f75.json`]

Thesis: Adani Ports & SEZ is benefiting from a recovery in container and dry bulk volumes and is expanding terminal capacity to capture rising transshipment and cargo demand, which should support volume growth and stronger throughput. The company’s recent project awards and capacity additions (domestic and at Colombo) enhance its network footprint and position it to convert traffic growth into earnings. Integrated marine services and end-to-end logistics initiatives should improve revenue mix and margin visibility over time. The investment case relies on sustained cargo demand recovery and successful ramp-up of new capacity.

Catalysts: Recovery in container and dry bulk volumes; Letter of Award for two dry bulk berths at Paradip (new capacity and long-term concession); Expansion of Colombo Port capacity increasing transshipment handling potential; Commissioning of new terminals (e.g., Haldia bulk terminal) and other capacity additions; Continued roll-out of integrated logistics and marine services improving service offering and cross-sell

Risks: Port disruptions related to geopolitical events (e.g., Middle East crisis) impacting volumes; Ongoing geopolitical uncertainties that could depress container and transshipment demand; Weakness in specific cargo segments (for example coal) which can reduce volumes at some terminals

**Emkay Global Financial Services Ltd., 2026-12-06** (Q2FY27): Buy; TP 2300 (previous 2200); CMP 1917  [`Main_ADANIPORTS_Q2FY27_bf9559d46a90626aceec3a8d.json`]

Thesis: APSEZ's acquisition of Karanja Terminal (KTLPL) gives the company a strategic foothold adjacent to JNPT and expands its domestic footprint, adding the asset as the 17th domestic port in APSEZ's portfolio. The deal is expected to diversify revenue streams into dry bulk, multipurpose and offshore logistics and to be monetised through a planned modernization and capacity expansion to 10mntpa at KTLPL. Management plans to invest in the asset and the firm retains a BUY stance and has rolled forward its SOTP-based target price to factor in the acquisition. The thesis depends on successful commissioning and utilization of the acquired terminal in the near term to support forecasted margin and return improvement.

Catalysts: Completion of the Karanja (KTLPL) acquisition and its brownfield expansion plan (initial investment Rs6.82bn).; Commissioning and ramp-up of KTLPL to targeted capacity (planned doubling to 10mntpa) with commissioning expected within 12 months.; APSEZ's planned portfolio capacity expansion to 1bn tpa by FY31 via domestic and international port additions and efficiency gains.; Efficiency gains at existing ports and congestion at JNPT driving incremental volumes to adjoining ports like Karanja.; Execution of Ambition 2031 investments and internal accrual generation supporting capex and improving return ratios.; Progress on Vizhinjam (AVVPL) and other international port projects that feed into the SOTP valuation.

Risks: Karanja terminal currently lacks rail connectivity, constraining hinterland linkages and throughput potential.; Concession extension is contingent on fulfilment of conditions (extension 15-40 years), creating regulatory/execution risk.; Near-term capex requirements for modernization and capacity doubling are elevated versus historical capex intensity, pressuring free cash flow if execution slips.; ROCE and valuation upside for KTLPL assume high utilization (assumption: 80% utilization); utilization shortfalls would depress returns.; Realization trajectory for KTLPL relies on a 5% realization CAGR assumption; weaker realizations would reduce revenue and EBITDA versus forecasts.; Valuation is dependent on SOTP multiples and EV/EBITDA assumptions for domestic ports; multiple compression would undermine the target price.

**Motilal Oswal Financial Services, 2026-05-29** (UNKNOWN): Buy; TP 2050 (previous None); CMP 1805  [`Main_ADANIPORTS_UNKNOWN_7dd6f669c1ca9b346f29abc4.json`]

Thesis: APSEZ's thesis rests on diversified, multi‑modal growth where container momentum and targeted capacity expansions underpin durable volume growth — the integration of NQXT drove a volume uptick (~15% YoY in Apr'26 vs. ~13% in FY26) that management expects to sustain. The company is expanding logistics and marine capabilities to capture higher wallet share (including plans to grow its MMLP network from 12 to 16 and develop acquired land), while acquisitions (Jaypee land access of ~243 acres and a stake in Meridian) broaden its asset base. Management's guidance and our valuation rely on continued market share gains in containers (domestic share noted at 26% as of Mar'26 and container market share expanding to 45.5% from 36% during Mar'20–Mar'26) and healthy marine growth. The Buy call is predicated on the successful execution of these expansions and integrations and on valuation premised on 16x FY28E EV/EBITDA.

Catalysts: Sustained container momentum and the integration benefit from NQXT (volume growth cited in Apr'26 and FY26).; Planned capacity additions at key ports (Mundra, Vizhinjam, Dhamra) that are expected to raise container handling and throughput.; Acquisition of Jaypee Fertilizers & Industries (provides access to ~243 acres in Kanpur) to develop MMLPs and warehousing.; Acquisition of a 51% stake in Meridian Transportes Marítimos S.A. plus Meridian’s 10‑year contract for deployment of vessels.; Expansion of marine and offshore services via Astro Offshore and partnerships (e.g., with Oceaneering) to capture higher‑margin international work.; Regulatory/legal positive: the US Department of Justice permanently dropping the criminal case against Adani Group (explicitly called a rerating catalyst).

Risks: Subdued dry‑bulk volumes at certain domestic terminals that have impacted volumes and margins (explicitly noted).; Execution and integration risk from recent acquisitions and expansions (examples cited: NQXT integration, Jaypee land development, Meridian stake).; Dependence on external demand drivers and government directives for coal‑based power plants to run at higher utilization, which influences cargo flows.; Ongoing geopolitical tensions that may disrupt international operations and trade flows (document references these tensions).; Large capex and delivery risk tied to the planned capacity additions (explicit multi‑year capex programmes were noted).; Concentration of near‑term growth on container throughput and the ramp‑up of specific terminals (delays or underperformance would hit volumes and margins).

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 2130; Nuvama Institutional Equities: Buy TP 2000; PL Capital: Buy TP 2113

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-08 [Financial Performance and Outlook; +0.65/-0.2]: Adani Ports reported strong financial results with consolidated Q2 revenue growing 24% year-on-year to Rs. 11,340 crore and EBITDA rising 23% to Rs. 6,800 crore. Following these results, management raised FY27 revenue guidance to Rs. 44,000-46,000 crore and EBITDA guidance to Rs. 26,000-27,000 crore, implying growth rates of 19% and 18% respectively, which are lower than the previous year's 27% re
- 2026-12-08 [Strategic Acquisitions to Drive Growth; +0.75/-0.1]: Adani Ports and Special Economic Zone Ltd is actively pursuing acquisitions to sustain and accelerate growth amid moderating organic volume expansion. The company completed the acquisition of Karanja Terminal & Logistics for approximately USD 73.31 million, approved by the National Company Law Tribunal. Karanja Terminal, located in Raigad, Maharashtra, currently has a 5 million tonnes per annum ca
- 2026-12-08 [Moderating Domestic Growth and Market Share Dynamics; +0.6/-0.25]: Adani Ports has experienced robust cargo volume growth recently, with a 22% year-on-year increase in November and 17% growth in the first eight months of FY27, though this is a moderation from previous higher growth rates (27% in October and 24% in FY26). Domestic market share gains have slowed significantly, increasing by only 50 basis points during FY24-26 compared to 12.8 percentage points in F
- 2026-12-07 [Strategic Acquisitions and Expansion; +0.85/-0.05]: Adani Ports and Special Economic Zone Ltd (APSEZ) has secured approval from the National Company Law Tribunal to acquire Karanja Terminal & Logistics through the corporate insolvency resolution process for Rs6.82bn. The acquisition includes plans to invest over Rs20bn in the next decade to upgrade and expand Karanja Terminal's cargo-handling capacity from 5 million tonnes to 10 million tonnes per 
- 2026-12-06 [Planned Investment and Expansion of Karanja Terminal; +0.8/-0.05]: APSEZ plans to invest over Rs.2,000 crore over the next 10 years to modernize and expand Karanja Terminal, aiming to double its cargo handling capacity from 5 MMTPA to 10 MMTPA. The expansion includes development of 1,000 metres of waterfront and reclamation of 200 acres of land, providing significant scope for growth. The terminal's strategic location near Mumbai harbour and the Nhava Sheva port 
- 2026-12-06 [Acquisition of Karanja Terminal by Adani Ports; +0.7/-0.1]: Adani Ports and Special Economic Zone Ltd (APSEZ) completed the acquisition of Karanja Terminal & Logistics Private Limited (KTLPL) for Rs.682.01 crore through the Corporate Insolvency Resolution Process (CIRP), following approval by the National Company Law Tribunal (NCLT) Mumbai Bench. The acquisition involved a resolution plan comprising equity infusion and payments to financial creditors, oper
- 2026-12-04 [Mechanisation of Berths at Paradip Port; +0.8/-0.05]: Adani Ports plans to mechanise two berths at Paradip Port, aiming to improve operational efficiency and throughput capacity. This initiative is expected to modernize port operations, reduce turnaround times, and support increased cargo handling capabilities.
- 2026-12-04 [Resolution Plan Approval for KTLPL; +0.85/-0.05]: The National Company Law Tribunal (NCLT) Mumbai has approved Adani Ports and Special Economic Zone Ltd's resolution plan for KTLPL as of December 4, 2026. This approval signifies a successful restructuring or acquisition effort by Adani Ports, potentially enhancing its asset base and operational footprint.
- 2026-12-03 [Technical Outlook and Buying Interest in Adani Ports; +0.85/-0.05]: The article highlights a positive technical outlook for Adani Ports and Special Economic Zone Ltd, noting renewed buying interest around the ₹1,860 – ₹1,870 support zone, which aligns with the 40-day exponential moving average and the daily lower Bollinger band. Momentum indicators suggest that the stock's consolidation phase has matured, indicating the potential start of a new upward cycle. The r
- 2026-12-02 [Moody's Periodic Rating Review; +0.1/-0.1]: Moody's Ratings completed a periodic review of Adani Ports and Special Economic Zone Ltd's credit ratings. The announcement did not provide specific details on rating changes or outlook adjustments within the provided text, indicating a routine review without immediate impact disclosed.
- 2026-12-02 [Strong Cargo Volume Growth and Earnings Outlook; +0.85/-0.05]: Adani Ports and Special Economic Zone Ltd reported a significant increase in cargo volume, handling 50 million metric tonnes in November 2026, representing a 22% year-on-year growth. Year-to-date cargo volume reached 381 million metric tonnes, up 17% compared to the previous year. This robust cargo throughput is expected to positively impact near-term revenue and earnings through higher port handl
- 2026-12-01 [Executive Appointment - CEO International Ports; +0.2/-0.0]: Adani Ports and Special Economic Zone Ltd has announced the appointment of Shahzad Athar as the new CEO for its International Ports division.
- 2026-12-01 [Stock Recommendation and Valuation; +0.6/-0.2]: Financial experts recommend Adani Ports shares as a good option for investors looking at Adani Group stocks, highlighting its reflection of the group's core business. The stock is currently trading at a PE multiple of 40. Technical analysis suggests buying or holding Adani Ports with a stop-loss at Rs.1,800 for potential upside targets of Rs.2,000 and Rs.2,100. However, it's noted that Adani Group
- 2026-11-30 [APSEZ Dollar Bond Issuance for Refinancing; +0.7/-0.0]: Adani Ports and Special Economic Zone (APSEZ) plans to issue dollar bonds to refinance approximately US$600 million of upcoming maturities. The company aims to replace this debt with longer-term paper, targeting maturities of at least 20 years. This move is part of the broader Adani Group's strategy to tap the dollar bond market post-April, leveraging its investment-grade status to diversify fundi
- 2026-11-27 [Adani Unit Prepares Evos M&A Loan; +0.7/-0.1]: An Adani unit is preparing a loan for a potential merger and acquisition (M&A) related to Evos, a European liquid bulk storage company. This indicates a strategic move by an Adani entity to potentially expand its footprint in the liquid bulk storage sector, which aligns with broader logistics and port infrastructure capabilities.
- 2026-11-26 [Acquisition of Evos and Financing; +0.9/-0.05]: Adani Ports and Special Economic Zone (APSEZ), through its overseas holding company, is acquiring Evos, a Netherlands-headquartered liquid bulk storage provider, for €2.775bn (US$3.05bn). This strategic acquisition is being financed via a syndicated loan facility underwritten by MUFG, consisting of a €750m five-year term loan and two 18-month bridge facilities totaling €2.025bn. The favorable pric
- 2026-11-20 [Jefferies' Positive Outlook on Adani Ports' Growth and Expansion; +0.95/-0.0]: Jefferies has reiterated a 'Buy' rating and a price target of 2,180 rupees for Adani Ports. The brokerage highlights the company's confidence in achieving 1 billion tons of cargo by 2030, driven by organic domestic growth focused on profitability and strategic overseas acquisitions of margin-accretive brownfield assets in stable markets. Jefferies forecasts a consolidated volume Compound Annual Gr
- 2026-11-07 [Adani Ports Stock Recommendation & Bullish Technical Outlook; +0.98/-0.0]: Adani Ports has been identified as a top stock pick for Muhurat trading 2026 by Sumeet Bagadia of Choice Broking. The recommendation is underpinned by a strong technical analysis, indicating an impulsive breakout from a multi-month symmetrical triangle pattern. The stock achieved a new lifetime high of Rs.1,948.90 and closed with solid strength at Rs.1,936.60. Furthermore, it exhibits clear bullis
- 2026-11-06 [Adani Ports' Proposed Acquisition of Evos B.V.; +0.8/-0.1]: Adani Ports and Special Economic Zone Ltd (APSEZ) is reportedly planning a significant acquisition of Evos B.V., a European liquid storage operator. The proposed deal is valued at approximately €2.8 billion, equivalent to about Rs 27,200 crore. In a preparatory step for this acquisition, Adani Ports has incorporated a new unit in the Netherlands. This move indicates APSEZ's strategic intent to exp
- 2026-11-05 [Adani Ports' Strategic Acquisition of Evos B.V.; +0.95/-0.0]: Adani Ports and Special Economic Zone Ltd (APSEZ) is acquiring a 100% stake in Netherlands-based liquid storage operator Evos B.V. from Igneo Infrastructure Partners. The transaction is valued at an enterprise value of €2.56 billion ($2.88 billion), with an equity consideration of €1.18 billion. This acquisition marks APSEZ's entry into the European market and represents its largest transaction by
- 2026-11-04 [Rumored Acquisition of Evos Terminals; +0.8/-0.1]: Adani Ports and Special Economic Zone Ltd (APSEZ) is rumored to be acquiring Evos Management BV (Evos Terminals), a Netherlands-based operator of fuel and chemical storage terminals, from Igneo Infrastructure Partners for USD3.3 billion (EUR3 billion). This strategic acquisition would expand APSEZ into Europe's liquid storage market, providing access to terminals serving fuel, chemical, and growin
- 2026-11-04 [APSEZ Stock Performance and Growth Outlook; +0.95/-0.0]: Adani Ports and Special Economic Zone (APSEZ) hit an all-time high of ₹1,921, gaining 3% intraday and outperforming the market with a 31% year-to-date surge. Analysts at Motilal Oswal noted steady performance in Q2FY27, driven by strong international port operations (Colombo) and consolidation of NQXT. The company is well-positioned for broader industry growth due to ongoing capacity additions and
- 2026-11-02 [Adani Ports Cargo Volume Growth; +0.95/-0.0]: Adani Ports and Special Economic Zone Ltd reported handling a cargo volume of 51 million metric tons (Mmt) in October 2026. This represents a substantial year-over-year (YoY) growth of 27%, indicating strong operational performance.
- 2026-10-30 [Adani Ports Identified as a Breakout Stock; +0.8/-0.1]: An analyst has identified Adani Ports as a 'breakout stock,' placing it on their radar alongside other companies like Nykaa and Saregama. This classification suggests that the stock is showing strong technical indicators and is potentially poised for significant upward price movement or has demonstrated a strong performance trend, according to the analyst's assessment.
- 2026-10-29 [Improved ESG Profile; +0.9/-0.0]: Fitch Ratings revised Adani Ports' ESG Relevance Scores for Group Structure and Governance Structure to '3' from '4'. This improvement is due to the expectation that funding and liquidity risks will substantially ease following the US Department of Justice's decision to drop criminal charges against certain Adani group board members.
- ... 14 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Cargo volume** (`cargo_volume`, shared; infra / ports): MMT; YoY vs the FY guide; market share. row in B:  as printed (Q2 FY27, not_disclosed)
- **Capacity additions** (`capacity_additions`, shared; infra / ports): MTPA added; acquisitions. row in B: 18 million metric ton (Q2 FY27, ok)
- **EBITDA margin / per tonne** (`ebitda_margin_per_tonne`, shared; infra / ports): port EBITDA margin; logistics and marine mix. row in B: 72.5% as printed (Q2 FY27, ok)
- **Leverage** (`net_debt_to_ebitda`, shared; infra / ports): net debt / EBITDA. row in B: 1.8 x (not stated, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

