# GMRAIRPORT: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**GMR Airports Ltd (India)**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/GMRAIRPORT/`.

- **infra** (SCTR_0005): universe; sub-sector **airports** (from universe.csv)
- **infra candidate status: override.** ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.32 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/GMRAIRPORT.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: GMRAIRPORT
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/GMRAIRPORT/broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470a.json", kind: broker, period: "Q2 FY27 / H1 FY27 (Emkay result update; no company deck for Q2 FY27 in pack)", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/GMRAIRPORT/concall/Q2FY27/OverallSummary_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c42452152.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/GMRAIRPORT/concall/Q2FY27/Pos_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c42452152.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/GMRAIRPORT/concall/Q2FY27/Neg_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c42452152.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/GMRAIRPORT/concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c42452152.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
business_type: volume_asset_owner
template_fit: partly_fits
template_fit_reason: "Aero revenue (passengers x aero yield per passenger) fits volume_asset_owner. Non-aero retail, F&B, cargo, hotels and Aerocity real estate do not fit the list; real-estate and hotel parts are closer to rent_owner (not used, the company is not a REIT). Airports are held through stakes, so holding_company overlay set; stake percentages are not in the pack."
template_fit_source: "broker p.2-3 (Exh 2, 3, 5, 6); concall Plan and Pos"
holding_company: true
segments:
  - {name: "Delhi Airport (DIAL)", what_it_does: "Delhi airport: aero (YPP Rs 430) and non-aero (IPP Rs 567); parking pricing lifted yield; Aerocity real estate", share: "~50% of consolidated revenue (d) 20,517 / 40,954 (airport revenue at 100%; consolidation basis not stated); stake not stated in pack", base: "2QFY27 total revenue", source: "broker p.3 (Exh 4), broker p.1; concall Plan (Delhi parking yield)"}
  - {name: "Hyderabad airport (GHIAL)", what_it_does: "Hyderabad airport: passengers 6.5 mn (-11% YoY), aero revenue -8%, non-aero +5%; international recovered; route cuts by IndiGo and West Asia conflict", share: "~15% of consolidated revenue (d) 6,022 / 40,954; stake not stated in pack", base: "2QFY27 total revenue", source: "broker p.4 (Exh 5), broker p.2; concall Overall and Neg"}
  - {name: "Goa airport (MOPA)", what_it_does: "Goa airport: passengers 0.86 mn (-24% YoY), aero revenue +35%, non-aero -5%", share: "~2% of consolidated revenue (d) 990 / 40,954; stake not stated in pack", base: "2QFY27 total revenue", source: "broker p.4 (Exh 6), broker p.1"}
  - {name: "Nagpur airport", what_it_does: "Newly commissioned airport; Q2 revenue Rs 420 mn, EBITDA Rs 85 mn, PAT Rs 80 mn per broker; concall says it contributed positively.", share: "~1% of consolidated revenue (d) 420 / 40,954 (if broker figure is right)", base: "2QFY27 revenue per broker", source: "broker p.2 (Nagpur and Vizag snapshot); concall Overall (Nagpur positive)"}
  - {name: "Vizag airport (Bhogapuram)", what_it_does: "Newly operational airport in ramp-up: 46 days of revenue Rs 42 cr, EBITDA loss Rs 4.2 cr, net loss Rs 82 cr; depreciation about Rs 240 cr a year on ad hoc tariff; tariff process (AERA consultation) started", share: "~1% of consolidated revenue (d) 420 / 40,954 (46 days only)", base: "2QFY27, 46 days of operation", source: "concall Neg (Vizag start-up loss); concall Plan (depreciation, AERA); broker p.2 (Vizag snapshot)"}
  - {name: "Medan airport (Indonesia)", what_it_does: "Traffic only in pack: 1.6 mn passengers in 2QFY27 (-11% YoY); revenue and stake not in pack", share: "not_in_document", base: "n/a", source: "broker p.3 (Exh 2)"}
  - {name: "GAL platform (GMR Airports Ltd standalone)", what_it_does: "Platform company. Q2 total revenue Rs 11,330 mn (+20%), EBITDA Rs 3,119 mn, PAT Rs 21 mn.", share: "not_in_document (standalone; consolidated share not stated)", base: "2QFY27 standalone", source: "broker p.4 (Exh 7); broker p.1 (GAL platform snapshot)"}
  - {name: "GHL (airport F&B and consumer platform: Goa, Hyderabad, Vizag, Delhi outlets)", what_it_does: "Airport food and beverage, concessions; will bid for future re-concessioning; revenue and EBITDA said to be approaching Hyderabad scale (no figure in pack)", share: "not_in_document", base: "n/a", source: "concall Plan (GHL bullet); concall Pos (consumer platform bullet)"}
  - {name: "Non-aero revenue across airports (retail, F&B, advertising, parking, kerbside, duty-free, rentals) - revenue type, not a separate business", what_it_does: "Non-aero IPP Rs 772 (+86% YoY, not comparable; +12% QoQ); DIAL non-aero revenue Rs 10,262 mn (+20%); GHIAL Rs 2,143 mn (+5%); MOPA Rs 196 mn (-5%)", share: "not_in_document (consolidated split not stated)", base: "2QFY27", source: "broker p.3 (Exh 3, Exh 4), broker p.4 (Exh 5, 6)"}
  - {name: "Cargo (Delhi, Hyderabad; express cargo arrangements)", what_it_does: "Record cargo throughput at Delhi and Hyderabad; new express cargo arrangements; no volume or revenue figure in pack", share: "not_in_document", base: "n/a", source: "concall Overall; concall Pos (cargo bullet)"}
  - {name: "Real estate and hotels (Aerocity commercial, self-development hotels, land bank)", what_it_does: "First self-development commercial building at Delhi Aerocity (handover FY27); 1 mn sq ft Delhi project (completion end-FY27); Taj Delhi terminal hotel 380 keys (partial ops from Q4); Aerocity hotel 500 keys (Hilton and Waldorf); Vizag Vivanta hotel about 150 keys; REIT or asset sales planned over 3-4 years; land bank line in broker SOTP", share: "not_in_document", base: "n/a", source: "concall Plan (real estate bullets); concall Pos (real estate bullet); broker p.2 (hotels); broker p.3 (Exh 1 land bank line)"}
  - {name: "Greece airport (named in broker SOTP only)", what_it_does: "Named as a separate line in the broker SOTP; no operating data, stake or perimeter in pack", share: "not_in_document", base: "n/a", source: "broker p.3 (Exh 1)"}
company_leads_with:
  - {fact: "PAT Rs 105 mn vs Rs -106 mn a year ago (loss to profit); adjusted PAT loss narrowed to Rs -149 mn from Rs -721 mn; PBT before exceptional items Rs 825 mn vs Rs 575 mn (+44%); share of equity-accounted profit Rs 548 mn vs Rs 106 mn", period: "Q2 FY27 vs Q2 FY26", base: "consolidated", source: "broker p.5 (Exh 8), broker p.1"}
  - {fact: "GAL standalone PAT Rs 21 mn vs Rs -1,334 mn (loss to profit); EBITDA Rs 3,119 mn vs Rs 2,389 mn (+31%); total revenue Rs 11,330 mn (+20%)", period: "Q2 FY27 vs Q2 FY26", base: "GAL standalone", source: "broker p.4 (Exh 7)"}
  - {fact: "Vizag (new, consolidated from this quarter) start-up: 46 days of revenue Rs 42 cr, EBITDA loss Rs 4.2 cr, net loss Rs 82 cr; management expects the full interest cost from Vizag in the next two quarters. A new asset, so no % change; ranked by its effect on consolidated margin", period: "Q2 FY27", base: "Vizag (100%)", source: "concall Neg (Vizag ramp-up bullet); concall Plan (interest bullet); broker p.2"}
  - {fact: "MOPA (Goa) EBITDA Rs 193 mn vs Rs 67 mn (+188%), aero revenue +35% on YPP Rs 885 vs Rs 497, while passengers fell 24% (0.86 mn); PAT still a loss of Rs 954 mn (Rs -1,014 mn a year ago)", period: "Q2 FY27 vs Q2 FY26", base: "MOPA (100%)", source: "broker p.4 (Exh 6)"}
  - {fact: "DIAL PAT Rs 1,212 mn vs Rs 736 mn (+65%); non-aero revenue Rs 10,262 mn, +20% YoY (+Rs 1,730 mn); EBITDA +10%; YPP Rs 430 vs Rs 424 (+1%) from parking pricing, which management expects to last about a year and treats as over-recovery in the next control period; TDSAT ruled in favour of DIAL on the CP4 tariff appeal (date not stated; AERA to implement unless the Supreme Court grants a stay); management expects around 15% secular non-aero growth", period: "Q2 FY27 (TDSAT ruling: after Q2, date not stated)", base: "DIAL (100%)", source: "broker p.3 (Exh 4), broker p.2; concall Plan (yield, non-aero growth and TDSAT bullets); concall Pos (regulatory bullet); concall Neg (yield normalisation bullet)"}
  - {fact: "Consolidated revenue Rs 40,954 mn, +12% YoY (+Rs 4,254 mn); growth from non-aero and commissioning of Nagpur and Vizag; consolidated EBITDA Rs 14,755 mn, +2% only, margin 36% vs 39% (-340 bps, d); non-aero IPP Rs 772, +12% QoQ", period: "Q2 FY27", base: "consolidated", source: "broker p.5 (Exh 8), broker p.1, broker p.3 (Exh 3)"}
  - {fact: "Passenger traffic soft: GHIAL 6.5 mn (-11%, -800k), MOPA 0.86 mn (-24%), DIAL 18.1 mn (+3%); 25.5 mn at the three airports (-2% YoY); like-for-like -3%", period: "Q2 FY27", base: "airports as listed (excl. Medan, Nagpur, Vizag)", source: "broker p.3 (Exh 2), broker p.1"}
  - {fact: "Interest cost Rs 9,927 mn vs Rs 10,426 mn (-Rs 499 mn, -4.8%); net debt Rs 340 bn, unchanged QoQ; management says debt has peaked and refinancing costs are trending down; credit ratings improved", period: "Q2 FY27", base: "consolidated", source: "broker p.1, p.2, p.5 (Exh 8); concall Plan (refinancing bullet); concall Pos (balance sheet bullet)"}
memory_draft_check: []
kpis:
  - {id: passengers_dial_ghial_mopa, name_in_document: "Passenger traffic (DIAL, GHIAL, MOPA total)", unit: "mn", disclosed: yes, where: "broker p.3 (Exh 2)", kind: own, latest: {value: 25.5, period: "2QFY27 (2QFY26: 26.0, -2%)", base: "airports as listed", source: "broker p.3 (Exh 2)"}}
  - {id: passengers_lfl, name_in_document: "LFL passenger growth", unit: "%", disclosed: yes, where: "broker p.2, p.3 (Exh 2)", kind: own, latest: {value: -3, period: "2QFY27 (1HFY27: -1%)", base: "LFL airports", source: "broker p.3 (Exh 2)"}}
  - {id: aero_ypp, name_in_document: "Aero YPP", unit: "Rs per passenger", disclosed: yes, where: "broker p.1, p.3 (Exh 3)", kind: own, latest: {value: 497, period: "2QFY27 (+6% YoY)", base: "consolidated", source: "broker p.3 (Exh 3)"}}
  - {id: nonaero_ipp, name_in_document: "Non-aero IPP", unit: "Rs per passenger", disclosed: yes, where: "broker p.1, p.3 (Exh 3)", kind: own, latest: {value: 772, period: "2QFY27 (+12% QoQ; +86% YoY not comparable)", base: "consolidated", source: "broker p.3 (Exh 3)"}}
  - {id: consolidated_revenue, name_in_document: "Revenue", unit: "Rs mn", disclosed: yes, where: "broker p.5 (Exh 8)", kind: own, latest: {value: 40954, period: "2QFY27 (+12% YoY)", base: "consolidated", source: "broker p.5 (Exh 8)"}}
  - {id: consolidated_ebitda, name_in_document: "EBITDA", unit: "Rs mn", disclosed: yes, where: "broker p.5 (Exh 8)", kind: own, latest: {value: 14755, period: "2QFY27 (+2% YoY; margin 36%)", base: "consolidated", source: "broker p.5 (Exh 8)"}}
  - {id: adj_pat, name_in_document: "Adjusted PAT (reported PAT Rs 105 mn)", unit: "Rs mn", disclosed: yes, where: "broker p.5 (Exh 8)", kind: own, latest: {value: -149, period: "2QFY27 (2QFY26: -721)", base: "consolidated", source: "broker p.5 (Exh 8)"}}
  - {id: net_debt, name_in_document: "Net debt", unit: "Rs bn", disclosed: yes, where: "broker p.1, p.2", kind: own, latest: {value: 340, period: "2QFY27 (unchanged QoQ)", base: "consolidated", source: "broker p.1"}}
  - {id: dial_nonaero_revenue, name_in_document: "Non-aero revenue (DIAL)", unit: "Rs mn", disclosed: yes, where: "broker p.3 (Exh 4)", kind: own, latest: {value: 10262, period: "2QFY27 (+20% YoY)", base: "DIAL 100%", source: "broker p.3 (Exh 4)"}}
  - {id: ghial_pax, name_in_document: "Passengers (GHIAL)", unit: "mn", disclosed: yes, where: "broker p.4 (Exh 5)", kind: own, latest: {value: 6.5, period: "2QFY27 (-11% YoY)", base: "GHIAL", source: "broker p.4 (Exh 5)"}}
  - {id: cargo_throughput, name_in_document: "Cargo throughput", unit: "tonnes", disclosed: no, where: "not in pack (concall says record at Delhi and Hyderabad)", kind: own, latest: {value: null, period: "n/a", base: "n/a", source: "concall Overall (no figure)"}}
guidance:
  - {item: "Passenger traffic: H2 FY27 about 10% above H1; FY27 full-year growth about 3-4%", status: given, value: "H2 about +10% vs H1; FY27 +3% to +4%", perimeter: "perimeter not stated (appears to be all airports; Nagpur and Vizag included in H2 drivers)", source: "concall Plan (traffic bullets); concall Pos (traffic outlook)"}
  - {item: "Non-aero revenue growth", status: given, value: "around 15% secular; 15-17% period to period; underlying spend growth 7-8%", perimeter: "non-aero revenue, company level (per broker p.2: 15%)", source: "concall Plan (non-aero growth bullets); concall Pos; broker p.2"}
  - {item: "Consolidated non-aero EBITDA margin", status: given, value: "around 20%", perimeter: "consolidated non-aero EBITDA", source: "concall Plan (non-aero margin bullet); concall Pos"}
  - {item: "Operating expense run-rate next quarter", status: given, value: "Rs 875-900 cr per quarter (normal run-rate)", perimeter: "perimeter not stated (broker consolidated expenses Q2 are Rs 26,199 mn = Rs 2,620 cr, broker p.5)", source: "concall Plan (expense bullet); broker p.5 (Exh 8)"}
  - {item: "Operational capex, all airports", status: given, value: "Rs 1,000-1,500 cr a year; about Rs 1,000 cr balance for FY27", perimeter: "operational capex across all airports (broker FY27E total capex Rs 3,550 cr is a different perimeter, broker p.6)", source: "concall Plan (capex bullet); broker p.6"}
  - {item: "Debt and interest cost", status: given, value: "debt has peaked; refinancing cost trending down; Vizag full interest for next two quarters, then stable", perimeter: "consolidated", source: "concall Plan (debt bullets); concall Neg (interest bullet)"}
  - {item: "Delhi Aerocity commercial building handover; 1 mn sq ft Delhi project completion", status: given, value: "handover FY27; completion end-FY27; remaining space leased 6-9 months into next FY", perimeter: "Delhi Aerocity / Delhi airport projects", source: "concall Plan (real estate bullets)"}
  - {item: "Taj Delhi terminal hotel partial operations", status: given, value: "from Q4 (FY27)", perimeter: "Delhi airport hotel", source: "concall Plan (hotel bullet)"}
  - {item: "Real estate monetisation (REIT or asset sales)", status: given, value: "over next 3-4 years; no amount", perimeter: "real estate portfolio", source: "concall Overall; concall Pos; concall Plan"}
  - {item: "Vizag tariff", status: given, value: "AERA consultation paper issued for first control period; no order date", perimeter: "Vizag airport", source: "concall Plan (Vizag tariff bullet)"}
  - {item: "HRAB (hypothetical RAB) matter", status: given, value: "finality within about 3 months after Supreme Court hearings (concall); broker says 3-4 months", perimeter: "HRAB case", source: "concall Plan (RAB bullet); broker p.2 (HRAB ruling)"}
  - {item: "GMR Power demerger payment", status: given, value: "about Rs 520 cr due this year; about 2.5 years of balance payments", perimeter: "receivable from GMR Power demerger", source: "concall Plan (demerger payment bullet)"}
  - {item: "Acquiring airports or bidding outside own network", status: none_stated_by_company, value: "not bidding outside own airport network at this stage", perimeter: "n/a", source: "concall Plan (strategy bullet)"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, runbook step R7, 2026-12-13"
  primary: [sotp_ev_ebitda, ev_ebitda_ttm]
  cross_check: [dcf_at_stated_cost_of_capital, ev_per_passenger]
  not_used:
    - "pe_ltm and pe_on_5y_avg_eps (interest and depreciation absorb most of EBITDA; 5-year mean EPS is not positive, so not_meaningful; holding-company overlay forbids one group P/E)"
    - "pb (net worth is negative in the broker's balance sheet, broker p.6; pb not_found in valuation_metrics.csv)"
  reason: "Value sits in several airports held through stakes plus real estate, so each part is valued on its own EBITDA or NAV and summed; the group EV/EBITDA is a check on that sum. The method choice moves the answer a lot, so the method is always stated beside any number."
  follows: "infra/airports note section 4 (SOTP built from aero plus non-aero EBITDA; DCF and EV per passenger as cross-checks)"
  sotp_parts:
    - {part: "Delhi airport (DIAL)", method: "EV/EBITDA on DIAL EBITDA at 100%, then GMR's stake share", input: "DIAL EBITDA (valuation_inputs, broker p.3 Exh 4); stake not_in_profile"}
    - {part: "Hyderabad airport (GHIAL)", method: "EV/EBITDA on GHIAL EBITDA at 100%, then GMR's stake share", input: "GHIAL EBITDA (valuation_inputs, broker p.4 Exh 5); stake not_in_profile"}
    - {part: "Goa airport (MOPA)", method: "EV/EBITDA on MOPA EBITDA at 100%, then GMR's stake share; ramp-up asset, PAT still a loss", input: "MOPA EBITDA (valuation_inputs, broker p.4 Exh 6); stake not_in_profile"}
    - {part: "Nagpur and Vizag (new airports)", method: "EV/EBITDA once EBITDA is stable; until then cost-based or DCF", input: "Nagpur and Vizag Q2 figures (valuation_inputs, broker p.2); full-year EBITDA not_in_profile"}
    - {part: "Medan airport (Indonesia)", method: "EV/EBITDA on Medan EBITDA, then GMR's stake share", input: "Medan EBITDA in the broker SOTP (valuation_inputs, broker p.3 Exh 1); company-reported Medan EBITDA and stake not_in_profile"}
    - {part: "Greece airport", method: "carried at the broker's SOTP value until operating data exists", input: "broker SOTP value (valuation_inputs, broker p.3 Exh 1); operating data not_in_profile"}
    - {part: "Real estate, hotels and land bank (Aerocity, Vizag)", method: "nav of land bank and leased or self-developed assets", input: "broker SOTP land bank line (valuation_inputs, broker p.3 Exh 1); company NAV or leasing income not_in_profile"}
    - {part: "GHL airport F&B and consumer platform", method: "EV/EBITDA on platform EBITDA", input: "not_in_profile (concall says scale is approaching Hyderabad, no figure)"}
  needs_input:
    - "stake percentage in each airport (DIAL, GHIAL, MOPA, Nagpur, Vizag, Medan, Greece) and minority interest: not in pack; consolidated EBITDA counts each airport at 100%"
    - "sotp_ev_ebitda: per-airport EBITDA for the forward year, from the company or broker; only Q2 FY27 and the broker's FY28E and FY29E totals are in the pack; not computed by code"
    - "ev_ebitda_ttm: valuation_metrics.csv uses FY26 EBITDA from the workbook (no four consecutive quarters) with 31-Mar-26 net debt; its FY26 EBITDA differs from the broker's FY26 EBITDA (broker p.6), so confirm the consolidated basis before use"
    - "net debt: broker headline (broker p.1) and the net debt inside the broker SOTP (broker p.3) differ; date of the SOTP figure not stated"
    - "dcf_at_stated_cost_of_capital: no cost of capital or cash-flow forecast in the pack; not computed by code"
    - "ev_per_passenger: passengers are in the pack (broker p.3 Exh 2) but EV is not at the same date as traffic; metric not computed by code"
    - "GHL, real estate and hotels: no revenue, EBITDA or NAV figure in the pack"
    - "no company deck for Q2 FY27 (broker and concall only); a deck would give consolidation basis and stakes"
    - "net debt: no deck; use the Mar-26 balance sheet figure Rs 369,124 mn (broker p.6) over the broker headline Rs 340 bn (p.1) and the broker SOTP Rs 344,399 mn (p.3); the workbook FY26 EBITDA is below the broker's, so check the 35.8x EV/EBITDA basis before use (decided 2026-12-13)"
valuation_inputs:
  - {fact: "Q2 FY27 consolidated: revenue Rs 40,954 mn; EBITDA Rs 14,755 mn; other income Rs 930 mn; interest Rs 9,927 mn; D&A Rs 4,933 mn; PBT Rs 825 mn; tax Rs 720 mn; PAT Rs 105 mn; adj PAT Rs -149 mn; minority interest Rs 803 mn; JV share Rs 548 mn", base: "consolidated", source: "broker p.5 (Exh 8)"}
  - {fact: "Net debt Rs 340 bn (stated unchanged QoQ); broker FY26 net debt Rs 369,124 mn; broker FY27E Rs 385,863 mn (broker estimate)", balance_sheet_date: "2QFY27 end as stated by broker; FY26 Mar-26", base: "consolidated", source: "broker p.1, p.6"}
  - {fact: "Shares: 10,661.0 mn outstanding (stock data); 10,559 mn used in EPS for all years; 13,800 mn diluted used in SOTP. Market cap Rs 933 bn at CMP Rs 88 (29-Oct-26)", share_count: "before or after any fundraise not stated; three different counts in the report", source: "broker p.1, p.3, p.6"}
  - {fact: "Broker target price Rs 120 (report dated 29-Oct-2026, Emkay Global Financial Services); CMP Rs 88 same date; 52-week range Rs 84-116", source: "broker p.1 (target price is the broker's, quoted as required)"}
  - {fact: "Broker estimates (not company figures): consolidated revenue FY27E Rs 164,155 mn, FY28E Rs 189,297 mn, FY29E Rs 215,945 mn; EBITDA FY27E Rs 62,899 mn, FY28E Rs 75,478 mn, FY29E Rs 89,877 mn", base: "consolidated, broker estimate", source: "broker p.6"}
  - {fact: "Broker estimate revision: FY27E EBITDA cut 3% (Rs 64,859 mn to Rs 62,899 mn); FY28E -2%; FY29E -1%; passenger traffic assumptions reduced at GHIAL and MOPA", base: "consolidated, broker estimate", source: "broker p.5 (Exh 9), broker p.1"}
  - {fact: "Vizag: depreciation about Rs 240 cr a year on current ad hoc tariff; hotel of about 150 keys (Vivanta) to be handed over in phases in FY27", base: "Vizag (100%)", source: "concall Plan (depreciation and hotel bullets)"}
  - {fact: "Delhi Aerocity hotel about 500 keys (Hilton and Waldorf) and Taj Delhi hotel 380 keys; no Rs capex figure in pack", base: "Delhi Aerocity", source: "concall Plan (hotel bullets); broker p.2 (500 keys)"}
  - {fact: "Operational capex Rs 1,000-1,500 cr a year across airports; no board-level total capex figure in pack", base: "all airports", source: "concall Plan (capex bullet)"}
  - {fact: "Broker FY27E total capex Rs 35,500 mn (cash flow line; includes airport build-out)", base: "consolidated, broker estimate", source: "broker p.6"}
  - {fact: "Airport-level EBITDA at 100% for Q2 FY27 (not GMR's share; stakes not in pack): DIAL Rs 7,267 mn, GHIAL Rs 3,716 mn, MOPA Rs 193 mn; GAL standalone Rs 3,119 mn. Nagpur EBITDA Rs 85 mn; Vizag EBITDA loss Rs 42 mn (46 days)", period: "Q2 FY27", base: "each airport at 100%; GAL standalone", source: "broker p.3 (Exh 4), broker p.4 (Exh 5, 6, 7), broker p.2"}
  - {fact: "Broker's own SOTP lines (broker estimates, quoted as inputs, not accepted): airport EBITDA FY28E Rs 60,981 mn, FY29E Rs 72,457 mn; Medan EBITDA FY29E Rs 945 mn; Greece airport value Rs 7,733 mn; land bank value Rs 258,407 mn; net debt used Rs 344,399 mn (date not stated, differs from the Rs 340 bn headline); diluted shares 13,800 mn", base: "broker estimate", source: "broker p.3 (Exh 1)"}
break_signals:
  - {signal: "GHIAL passengers -11% YoY (6.5 mn); H1 FY27 -12% (13.6 mn)", source: "broker p.4 (Exh 5), broker p.2"}
  - {signal: "Consolidated EBITDA +2% YoY against revenue +12%; margin 36% vs 39%", source: "broker p.5 (Exh 8)"}
  - {signal: "MOPA passengers -24% YoY; GHIAL and MOPA are the main drag on LFL traffic (-3%)", source: "broker p.3 (Exh 2), broker p.2"}
  - {signal: "Vizag net loss Rs 82 cr in first 46 days; a similar loss possible next quarter; about Rs 240 cr depreciation a year", source: "concall Neg (Vizag bullet); concall Plan (depreciation bullet)"}
  - {signal: "Other expenses up about Rs 100 cr (period not stated in concall), mainly Vizag and Nagpur; fixed costs limit EBITDA conversion", source: "concall Neg (cost bullets)"}
  - {signal: "Delhi yield gain expected to normalise in about a year as airlines shorten turnaround times", source: "concall Plan (yield bullet); concall Neg (yield bullet)"}
  - {signal: "Broker FY27E net debt Rs 385.9 bn, rising to Rs 438 bn FY28E and Rs 439 bn FY29E (broker estimates) against management saying debt has peaked", source: "broker p.6; concall Plan (debt bullet)"}
  - {signal: "Interest cost Rs 9,927 mn, -4.8% YoY, but management says the next two quarters carry full Vizag interest", source: "broker p.5 (Exh 8); concall Plan (interest bullet)"}
web_facts: []
flags: []
```

## B. KPI values for GMRAIRPORT (`cycles/2026Q4/data/kpi/kpi_values.csv`, 43 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 4100 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 1480 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 36 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 143 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 993 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 493 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 137 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 65 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | -0.01 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 0.3204 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 43282.5 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 11998.1 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 500.3 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 67.4758 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing | 11.1153 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv pledged_shareholding_pct_t |
| passengers_dial_ghial_mopa |  | 2QFY27 | 25.5 |  |  |  | mn | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.3 | 2026-10-29 | extract | ok | DIAL+GHIAL+MOPA total as printed (Exh 2); 2QFY26 26.0 |
| passengers_lfl |  | 2QFY27 | -3% |  |  |  | % | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.2 | 2026-10-29 | extract | ok | LFL growth; 1HFY27 -1% |
| aero_ypp |  | 2QFY27 | 497 |  |  |  | Rs per passenger | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.3 | 2026-10-29 | extract | ok | Exh 3; +6% YoY |
| nonaero_ipp |  | 2QFY27 | 772 |  |  |  | Rs per passenger | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.3 | 2026-10-29 | extract | ok | Exh 3; footnote: not comparable to prior period (+86% YoY) |
| consolidated_revenue |  | 2QFY27 | 40,954 |  |  |  | Rs mn | consolidated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.5 | 2026-10-29 | extract | ok | Exh 8; +12% YoY |
| consolidated_ebitda |  | 2QFY27 | 14,755 |  |  |  | Rs mn | consolidated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.5 | 2026-10-29 | extract | ok | Exh 8; margin 36% |
| adj_pat |  | 2QFY27 | -149 |  |  |  | Rs mn | consolidated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.5 | 2026-10-29 | extract | ok | Exh 8 Adj PAT; reported PAT 105 |
| net_debt |  | 2QFY27 | 340 |  |  |  | Rs bn | consolidated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.1 | 2026-10-29 | extract | ok | Unchanged QoQ |
| dial_nonaero_revenue |  | 2QFY27 | 10,262 |  |  |  | Rs mn | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.3 | 2026-10-29 | extract | ok | Exh 4 DIAL snapshot; +20% YoY |
| ghial_pax |  | 2QFY27 | 6.5 |  |  |  | mn | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.4 | 2026-10-29 | extract | ok | Exh 5 GHIAL; -11% YoY |
| cargo_throughput |  | n/a |  |  |  |  | tonnes | not stated |  |  | extract | not_disclosed | searched broker and concall; concall says record cargo at Delhi and Hyderabad, no tonnage |
| passenger_traffic | yes | Q2 FY27 | 1% |  |  |  | % | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.1 | 2026-10-29 | extract | ok | Total yoy; LFL -3% |
| non_aero_revenue | yes | Q2 FY27 | 20% |  |  |  | % | not stated | broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470: p.3 | 2026-10-29 | extract | definition_changed | DIAL only (+20% YoY, Exh 4); no consolidated non-aero revenue printed |
| tariff_orders | yes | Q2 FY27 | AERA issued a consultation pap |  |  |  |  | not stated | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | extract | ok | Qualitative: AERA consultation paper issued for Vizag first control period tariff order (Plan); favourable TDSAT ruling on Delhi CP4 appeal  |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_passenger_traffic_h2_fy27_about_10_above | around 10% growth over the first half and roughly 3%-4% growth for the full year | H2 FY27; FY27 | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | H2 about 10% above H1; FY27 full-year 3-4% |
| guidance_non_aero_revenue_growth | Non-aero revenue growth is expected to continue at around 15% on a secular basis | secular, not dated | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Plan also: 15-17% period-on-period; broker p.2 says 15% |
| guidance_consolidated_non_aero_ebitda_margin | consolidated non-aero EBITDA margins are expected to remain around the 20% level | not stated | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok |  |
| guidance_operating_expense_run_rate_next_quarter | normal run rate of about INR875 crores to INR900 crores | next quarter | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Higher expense base mostly continues next quarter |
| guidance_operational_capex_all_airports | annual operational capex in the INR1,000 crores to INR1,500 crores range; balance FY27 around INR1,000 crores | annual; balance FY27 | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | All airports |
| guidance_debt_and_interest_cost | cost of all refinancings is on a downward trajectory | not stated | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Neg: next two quarters show full Vizag interest burden before it stabilises |
| guidance_delhi_aerocity_commercial_building_hando | first self-development commercial building at Delhi Aerocity targeted for handover in FY27 | FY27 | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Also Delhi 1 mn sq ft project completion targeted end-FY27 |
| guidance_taj_delhi_terminal_hotel_partial_operati | start partial operations at the 380-key Taj Delhi International terminal hotel from Q4 | from Q4 | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok |  |
| guidance_real_estate_monetisation_reit_or_asset_s | expects significant real estate development and monetization through a REIT or asset sales | next 3-4 years | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Also in OverallSummary and Pos; no number |
| guidance_vizag_tariff | AERA issued a consultation paper for the first control period tariff order | first control period | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Summary: Vizag losses expected to narrow after tariff reset |
| guidance_hrab_hypothetical_rab_matter | expects the hypothetical RAB matter to reach finality within the next three months | next three months | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Broker p.2 says finalisation in next 3-4 months |
| guidance_gmr_power_demerger_payment | expected to be received by March under an annual payment plan, with around INR520 crores still due this year | by March | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | About 2.5 years of balance payments left |
| guidance_acquiring_airports_or_bidding_outside_ow | currently focused on its own airports and is not bidding outside its airport network at this stage | at this stage | concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c424521 | 2026-11-04 | ok | Profile said none stated; Plan states it; long-term plan is to acquire GMR airports, then bid for others |

**Profile may be stale** (fetch agent, 2026-11-04): Consumer platform (F&B, GHL) approaching Hyderabad scale in revenue and EBITDA; Plan: outlets in Goa, Hyderabad, Vizag, Delhi (source concall/Q2FY27/Pos_GMRAIRPORT_Q2FY27_6aecc67bbf0d3c9c42452152.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['sotp_ev_ebitda', 'ev_ebitda_ttm']; cross-check: ['dcf_at_stated_cost_of_capital', 'ev_per_passenger']; not used: ['pe_ltm and pe_on_5y_avg_eps (interest and depreciation absorb most of EBITDA; 5-year mean EPS is not positive, so not_meaningful; holding-company overlay forbids one group P/E)', "pb (net worth is negative in the broker's balance sheet, broker p.6; pb not_found in valuation_metrics.csv)"]
- reason: Value sits in several airports held through stakes plus real estate, so each part is valued on its own EBITDA or NAV and summed; the group EV/EBITDA is a check on that sum. The method choice moves the answer a lot, so the method is always stated beside any number.; follows: infra/airports note section 4 (SOTP built from aero plus non-aero EBITDA; DCF and EV per passenger as cross-checks); needs input: ['stake percentage in each airport (DIAL, GHIAL, MOPA, Nagpur, Vizag, Medan, Greece) and minority interest: not in pack; consolidated EBITDA counts each airport at 100%', "sotp_ev_ebitda: per-airport EBITDA for the forward year, from the company or broker; only Q2 FY27 and the broker's FY28E and FY29E totals are in the pack; not computed by code", "ev_ebitda_ttm: valuation_metrics.csv uses FY26 EBITDA from the workbook (no four consecutive quarters) with 31-Mar-26 net debt; its FY26 EBITDA differs from the broker's FY26 EBITDA (broker p.6), so confirm the consolidated basis before use", 'net debt: broker headline (broker p.1) and the net debt inside the broker SOTP (broker p.3) differ; date of the SOTP figure not stated', 'dcf_at_stated_cost_of_capital: no cost of capital or cash-flow forecast in the pack; not computed by code', 'ev_per_passenger: passengers are in the pack (broker p.3 Exh 2) but EV is not at the same date as traffic; metric not computed by code', 'GHL, real estate and hotels: no revenue, EBITDA or NAV figure in the pack', 'no company deck for Q2 FY27 (broker and concall only); a deck would give consolidation basis and stakes', "net debt: no deck; use the Mar-26 balance sheet figure Rs 369,124 mn (broker p.6) over the broker headline Rs 340 bn (p.1) and the broker SOTP Rs 344,399 mn (p.3); the workbook FY26 EBITDA is below the broker's, so check the 35.8x EV/EBITDA basis before use (decided 2026-12-13)"]

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 109754.7 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 35737.2 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 11998.09 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 4067.2 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 145491.9 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 35.77 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 219.3779 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps |  | x | not_meaningful |  | stock_master.csv eps_fy22_26 |  | mean of FY22-26 EPS <= 0 |
| ltm_vs_5y_avg_eps |  | x | not_meaningful |  | stock_master.csv eps_fy22_26 |  | mean of FY22-26 EPS <= 0 |
| pb |  | x | not_found |  |  |  | no pb_derived and no screener page |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 109,755 cr; rank (trading universe) 111; GICS Airport Services; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,601 cr | 891 cr | 19.4 | -644 cr | -0.65 |  | -32.57 | 3,109 cr | -28 cr |
| 2023 | 6,674 cr | 1,034 cr | 15.5 | -188 cr | -0.56 |  | -40.56 | 2,299 cr | -1,622 cr |
| 2024 | 8,755 cr | 1,621 cr | 18.5 | -561 cr | -1.05 |  | -16.59 | 3,880 cr | -644 cr |
| 2025 | 10,414 cr | 2,475 cr | 23.8 | -393 cr | -0.85 |  | -15.27 | 3,443 cr | -686 cr |
| 2026 | 14,807 cr | 4,067 cr | 27.5 | 175 cr | 0.20 |  | -17.45 | 4,896 cr | 1,567 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 500 cr; 1y / 3y TTM NI CAGR 327.948 / 49.090; quality comment: valid data
- Net debt Rs 35,737 cr at 31-Mar-26 (total debt 43,283 - cash 7,545, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 11,998 cr at 30-Sep-26; gross debt FY21 36,864, FY22 26,633, FY23 32,157, FY24 35,905, FY25 38,218, FY26 43,283. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B ; P/E 219.4; fwd P/E 1y / 2y 326.9 / 83.7
- Estimates: FY1 revenue growth 10.860; FY1 / FY2 EPS growth -1.717 / 284.079
- Price: close 102.95; change 1m / 3m / 6m / 1y 18.4% / 9.4% / 4.2% / -5.0%; distance from 52-week high -11.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 67.48% (0.31 pp), MF 2.32% (-0.19 pp), FII 22.94% (1.21 pp), pledged 11.12%
- Street: 9 recommendations, buy ratio 0.888888888888889 (3m ago 0.857142857142857)
- Quant percentiles: quality 15.7122, STG 45.2077, LTG 68.0535, value 67.0088, RS 1y 42.8125, momentum 56.3798; bottom-quintile: quality [cutoff: 0.98185, got: 0.8426], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 100 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0698 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.2433 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | 16.473 | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | 11.1153 | < 17.1442 (same) |
| MF holding, % | 2.3176 | >= 2.5 |
| default probability (SDP) | 0.0645 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 2.3176],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 2.3176],    roe [cutoff: 5.52644, got: nan],   fwd_pe_1y [cutoff: 74.0258, got: 269.235], fwd_pe_1y_smart_est [cutoff: 73.0106, got: 326.929], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 83.6591], pe [cutoff: 92.6869, got: 219.378], pe_dist_median [cutoff: 2.80839, got: 9.41665],  quality_score [cutoff: 0.98185, got: 0.8426], .
Liquidity: avg Rs 143.1719 cr/day; % days 100; one-mil % 0.0698; max 0.2433.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/GMRAIRPORT/quarterly.csv` <- https://www.screener.in/company/GMRAIRPORT/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 202 vs workbook 266.79; Mar 2025: screener -253 vs workbook -237.59; Jun 2025: screener -137 vs workbook -211.59; Sep 2025: screener 35 vs workbook -37.09

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2495.0 | 21.0 | 859.0 | 34.0 | 260.0 | -386.0 | -429.0 | -0.27 |
| Dec 2024 | 2653.0 | 19.0 | 992.0 | 37.0 | 562.0 | 246.0 | 202.0 | 0.25 |
| Mar 2025 | 2863.0 | 17.0 | 1009.0 | 35.0 | 241.0 | -196.0 | -253.0 | -0.23 |
| Jun 2025 | 3205.0 | 33.0 | 1165.0 | 36.0 | 208.0 | -65.0 | -137.0 | -0.2 |
| Sep 2025 | 3670.0 | 47.0 | 1447.0 | 39.0 | 130.0 | 103.0 | 35.0 | -0.04 |
| Dec 2025 | 3994.0 | 51.0 | 1701.0 | 43.0 | -73.0 | 246.0 | 174.0 | 0.12 |
| Mar 2026 | 3938.0 | 38.0 | 1445.0 | 37.0 | 260.0 | 302.0 | 400.0 | 0.29 |
| Jun 2026 | 3967.0 | 24.0 | 1450.0 | 37.0 | 167.0 | 223.0 | 148.0 | 0.09 |
| Sep 2026 | 4100.0 | 12.0 | 1480.0 | 36.0 | 143.0 | 137.0 | 65.0 | -0.01 |

## 3. Return since the last rebalance

- infra: 8.4% (2026-09-16 -> 2026-12-03); vs benchmark 1.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/GMRAIRPORT/Q2FY27/`)

Call: 2026-11-04; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88292.pdf

**Summary**

Management framed the quarter as mixed, with softer passenger traffic offset by stronger monetization across the airport ecosystem and portfolio gains led by Delhi. Total income, EBITDA and PAT improved year over year in Q2, while PAT stayed positive for a fifth straight quarter, supported by resilient non-aeronautical revenue and record cargo throughput at Delhi and Hyderabad. Delhi remained the standout, delivering a sixth consecutive quarter of positive PAT, alongside higher aero and non-aero revenue and a lift in yield per passenger from dynamic parking pricing; leasing momentum also remained strong, with an 80,000 square foot transaction at INR270 per square foot. By contrast, Hyderabad weakened as lower traffic weighed on results, with management citing route rationalization and Middle East disruption, even as international traffic has recovered fully. Mopa posted sharp growth, while Vizag remained a startup drag with an INR82 crore loss and higher interest expense. Management said the medium- and long-term aviation outlook remains intact, and near term it expects Hyderabad to improve, Vizag losses to narrow after tariffs reset, and debt costs to trend lower.

**Positives**

- **Long-Term Structural Growth in Indian Aviation**: Management remains strongly constructive on the long-term outlook for Indian aviation, citing fleet expansion, new route development, rising mobility demand, and India’s growing role as an international aviation hub. Recent capacity and network additions by major carriers such as Lufthansa, Air India, IndiGo, and Emirates reinforce that structural demand is still building, even in a softer near-term traffic environment. Boeing’s certification of the 737 MAX 10 was also highlighted as a future enabler for airlines to expand capacity and improve offerings.
- **Airport Traffic Resilience and Seasonal Recovery Outlook**: Despite softer first-half passenger trends, the company expects a materially stronger second half supported by normal seasonality, festive travel, and robust airline slot demand. Management sees especially healthy momentum in metro and international markets such as Delhi and Hyderabad, where booked slots and advance reservations indicate underlying demand strength. It also expects second-half traffic to improve by about 10% versus the first half, with full-year growth of roughly 3% to 4%.
- **Strong Non-Aeronautical Monetization and Ancillary Revenue Growth**: Non-aeronautical income remains a major positive driver, supported by higher spend per passenger, stronger penetration, and new commercial areas coming onstream across key airports. Growth has been broad-based across F&B, duty-free, kerbside, and digital channels, with non-aero IPP rising above 12% in the period and management expecting secular growth around 15% with EBITDA margins near 20%. The company also sees traction from its app, expanded duty-free space, and reworked retail areas as longer-term levers to lift monetization further.
- **Cargo, Hospitality, and Ecosystem Expansion**: The company is deepening its airport ecosystem through cargo, hospitality, and real estate adjacencies that can support growth beyond passenger traffic alone. Record cargo throughput at Delhi and Hyderabad, new express cargo arrangements, and improved international cargo connectivity point to cargo becoming a strategic growth engine. In hospitality and F&B, the business is expanding with new concessions and outlets, including a major footprint increase at Delhi, which broadens the non-aero platform and supports future revenue diversification.
- **Real Estate and Premium Land Monetization Pipeline**: The land development portfolio is advancing well, with strong leasing activity and multiple premium projects under construction or planned. Delhi Aerocity is seeing pre-leasing interest above INR250 per square foot per month, while the first self-development commercial building, new terminal hotel capacity, and premium branded hospitality projects are all progressing toward future monetization. Management expects real estate to become a major value-creation lever over the next three to four years, potentially through a REIT or asset sales to long-duration investors.
- **Core Airport Asset Resilience and Profitability**: The core airport portfolio continues to demonstrate resilience, with Delhi and Hyderabad showing EBITDA growth and margin expansion even in a softer traffic backdrop. Delhi delivered strong income growth and a sixth consecutive quarter of positive PAT, while Mopa also posted robust top-line and EBITDA gains, indicating that the platform can still generate earnings growth despite near-term industry weakness. Nagpur also contributed positively, underscoring that the portfolio contains multiple profit-generating assets.
- **Balance Sheet Improvement and Lower Financing Costs**: The company has made clear progress on its capital structure, with net debt having peaked and refinancing driving borrowing costs lower. Recent non-convertible debenture issuances replaced more expensive debt at meaningfully lower rates, and management said the blended refinancing cost is trending down. Credit ratings also improved across key entities, which supports lower future finance costs and a stronger balance sheet profile.
- **Regulatory and Legal Upside in Tariff Matters**: A favorable TDSAT ruling on Delhi Airport’s CP4 tariff appeal is a meaningful positive development because it supports the company’s tariff position and may improve future revenue realization. In Hyderabad, the new tariff framework has already been implemented, and Vizag’s tariff process is progressing toward finalization. These outcomes strengthen revenue visibility and reduce regulatory uncertainty over time.
- **Improving Per-Passenger Yield and Commercial Pricing Power**: The company has demonstrated the ability to improve yield per passenger through targeted commercial actions, especially dynamic parking pricing at Delhi. This helped lift parking revenue materially and pushed yield above the regulator-approved level, while Hyderabad also benefited from traffic mix effects. Although management expects normalization over time, the episode shows meaningful pricing power within the airport ecosystem.
- **Strengthening Consumer Platform and F&B Growth Strategy**: The consumer platform is becoming a more meaningful part of the overall business, with revenue and EBITDA now approaching the scale of Hyderabad. Management views this as evidence that the model is working and expects continued expansion through airport F&B, digital sales, and future concession opportunities. The group’s broader transition from a pure utility model to a utility-plus-consumer platform appears to be gaining traction.

**Negatives**

- **Soft Passenger Traffic and Weaker Throughput**: Passenger traffic growth remained soft in the quarter, reflecting a mixed operating backdrop and short-term industry challenges. The weakness was most evident in Hyderabad, where lower throughput weighed on standalone revenue growth even though spend per passenger and non-aero monetization remained strong. Management indicated that some of the traffic pressure was temporary, but domestic volumes in Hyderabad are still expected to feel residual effects from route rationalization before easing later.
- **New Asset Ramp-Up Losses and Margin Drag**: The newly operational Vizag/Bhogapuram airport is a clear source of near-term earnings drag, reporting roughly INR42 crores of quarterly revenue over 46 days but still posting negative EBITDA of about INR4.2 crores and a loss of around INR82 crores. Management also expects the asset to carry a heavy depreciation burden of about INR240 crores under the current tariff structure. This start-up loss, together with a similar loss potentially persisting in the following quarter, is weighing on consolidated profitability and making the overall EBITDA trend look weaker despite resilience in the core airports.
- **Traffic Weakness and Fixed-Cost Pressure Limiting EBITDA Conversion**: Higher non-aeronautical revenue and total income have not translated proportionately into EBITDA because lower traffic reduced aeronautical revenue while operating expenses stayed broadly fixed. This cost rigidity is limiting operating leverage across the portfolio, and the problem has been compounded by weaker contribution from Goa and the consolidation of Vizag, both of which diluted reported EBITDA growth. As a result, consolidated performance has been softer than the underlying strength in core revenue lines would suggest.
- **Temporary Yield Benefits and Normalization Risk**: Some recent strength in yield per passenger, especially at Delhi, appears temporary rather than structural. Delhi benefited from dynamic parking pricing, but management said airlines are already adapting their turnaround behavior and the elevated run rate should not be assumed for the full control period; the benefit is expected to normalize over roughly a year and the higher collections may be treated as over-recovery in the next period. This creates a future risk that current yield levels, and the revenue boost they support, will fade.
- **Short-Term Cost and Interest Headwinds**: Consolidated expenses are facing near-term pressure from Vizag-related interest and operating costs, with the next two quarters expected to show the full interest burden before it stabilizes. Management also noted that a regulatory requirement to hold cash before debt repayment created a brief negative carry, and that the roughly INR100 crores increase in other expenses was mainly driven by Vizag and Nagpur spending. Although debt is expected to ease over time, these items are depressing near-term earnings and cash efficiency.

**Plans / guidance**

- Management remains bullish on the long-term outlook for Indian aviation, citing fleet expansion, international network development, rising mobility demand, and India’s growing role as a global aviation hub as key structural drivers.
- Construction is underway across multiple airport land development projects, with the first self-development commercial building at Delhi Aerocity targeted for handover in FY27 and pre-leasing discussions already in progress at rentals above INR250 per square foot per month.
- The company plans to start partial operations at the 380-key Taj Delhi International terminal hotel from Q4 and has begun work on a roughly 500-key self-development hotel at Delhi Aerocity to be operated under Hilton and Waldorf brands, signaling a premium positioning of the asset base.
- At Vizag-Bhogapuram, the Vivanta-branded hotel with about 150 keys is expected to be handed over in phases within FY27, and Waldorf Astoria is planned for Delhi Aerocity.
- Management stated that the cost of all refinancings is on a downward trajectory, indicating an improving debt profile and lower finance costs ahead.
- Vizag Airport has entered the tariff-setting process, as AERA issued a consultation paper for the first control period tariff order.
- Management said business performance has remained resilient despite temporarily muted traffic, stated that debt has peaked, and maintained its medium-term outlook for free cash generation at the two largest airports and the listed entity.
- Management expects the elevated Delhi parking-driven yield run-rate to persist for about another year before normalizing as airlines shorten turnaround times, and said the excess will be treated as over-recovery in the next control period.
- The interest rate environment is expected to remain broadly stable over time, with the absolute interest outgo declining as principal repayments reduce debt levels and no fresh debt being taken for major expansion; the next two quarters will reflect the full interest cost from Vizag before the expense stabilizes.
- Leasing at Delhi Airport’s one million square feet project is progressing strongly, with completion targeted for end-FY27 and the remaining space expected to be fully leased within six to nine months into the next financial year.
- Second-half passenger traffic is expected to strengthen meaningfully versus the first half, driven by normal fiscal-year seasonality, the festive travel season, and heavier international travel in December and January.
- Management expects around 10% growth over the first half and roughly 3%–4% growth for the full year, with second-half momentum led by Goa, Hyderabad, and Delhi while Nagpur improves only slightly and Vizag remains stable.
- GHL remains the vehicle for airport F&B expansion, with operations currently in Goa, Hyderabad, Vizag, and newly added Delhi outlets; management said it will participate in future re-concessioning and new airport concession bids.
- Management expects non-aero growth to remain in the 15% to 17% range from period to period, above the underlying 7% to 8% spend-growth baseline.
- DIAL has started development planning for a dual-branded hotel in Aerocity under Hilton and Waldorf Astoria, with the project size still being finalized and construction scheduled to begin in January 2027.
- AERA is expected to implement the TDSAT order unless the Supreme Court grants a stay, and management plans to wait three to four months before pushing for implementation.
- The company expects the hypothetical RAB matter to reach finality within the next three months after hearings before the Supreme Court.
- The remaining amount from the GMR Power demerger-related payment stream is expected to be received by March under an annual payment plan, with around INR520 crores still due this year and about 2.5 years left for the balance payments.
- Depreciation at the Bhogapuram/Vizag airport is expected to run at about INR240 crores, with management specifying that the figure is based on the current ad hoc tariff.
- Management reiterated that the company is currently focused on its own airports and is not bidding outside its airport network at this stage, though external opportunities could be considered later.

**Delivered this quarter (executed actions)**

- Q2 consolidated total income rose 12% year over year to INR41.9 billion, EBITDA increased 2% to INR15.7 billion, and PAT improved to INR654 million from INR351 million a year earlier, marking a fifth straight quarter of positive reported PAT.
- Consolidated net debt, excluding INR29.1 billion of FCCBs described as deep in the money, remained unchanged at INR340 billion versus both last quarter and Q2 FY26, and management stated net debt has peaked after completion of the Vizag/Bhogapuram airport.
- Traffic at GAL-operated airports increased 1% year over year to 28 million passengers in Q2 FY27 and 1% for H1FY27 to 58.4 million, outperforming a 3% decline in India overall.
- Delhi Airport posted 13% year-over-year total income growth in Q2 to INR20.8 billion, with aero revenue up 5% and non-aero revenue up 20%; H1FY27 total income rose 15% to INR41.5 billion, EBITDA increased 12% to INR7.6 billion in Q2 and INR14.6 billion in H1, and PAT stayed positive for a sixth consecutive quarter at INR1.2 billion.
- Hyderabad reported a 6% year-over-year decline in Q2 total income to INR6.3 billion and a 3% decline in H1FY27 to INR12.6 billion, as aero revenue fell on lower traffic; however, non-aero revenue still grew about 5% and non-aero IPP reached a record INR330 in the quarter, while EBITDA declined 7% to INR4 billion in Q2 and 3.5% to INR7.9 billion in H1FY27 and PAT fell 9% to INR907 million.
- Mopa Airport delivered strong growth with Q2 total income up 25% year over year to INR1 billion and H1FY27 income up 24% to INR2.3 billion; aero revenue rose 35% after tariffs reverted to normal, non-aero IPP increased 25% to INR228 million, and EBITDA doubled to INR244 million.
- GMR Hospitality won the concession to operate F&B outlets at Delhi Airport Terminal 3, replacing the prior JV structure, with consolidation into GAL financials beginning in Q3.
- GAL began operationalizing non-aero concessions at Vizag Airport, expanding its non-aero business footprint.
- GMR Cargo and Logistics entered a licensing agreement with FedEx to operate the Express Cargo Terminal at Cargo City in Delhi Airport, and Hyderabad Airport signed an MOU with Brussels Airport to strengthen air cargo connectivity between Hyderabad and Europe.
- Credit ratings improved during the quarter: S&P upgraded Delhi Airport's senior secured notes to BB+ from BB, Hyderabad Airport was upgraded by S&P and Fitch to BBB-, and GAL was upgraded to AA- by CRISIL and CARE.
- Delhi Airport raised INR35 billion through 15-year non-convertible debentures at 8.7% to refinance USD 522 million notes at a 10.9% effective cost, while GAL raised INR15 billion via NCDs at 9.56% to refinance debt bearing 10.75% interest.
- Delhi Airport refinanced USD 522 million of notes through INR35 billion of 15-year non-convertible debentures at 8.7%, below the prior effective cost of 9%, supporting lower funding costs.
- GAL raised INR15 billion through non-convertible debentures at 9.56% and used the proceeds to refinance existing debt carrying 10.75% interest, further reducing borrowing costs.
- Hyderabad Airport’s fourth control period tariff has been implemented, with the weighted average YPP maintained at INR538 over five years excluding expansion capex and at INR640 including expansion capex.
- The TDSAT ruled in the company’s favour on all issues related to Delhi Airport’s CP4 tariff order appeal, including the non-implementation of the prior TDSAT order, and AERA must implement the judgment within three months unless it appeals.
- GAL issued 102 million equity shares to a Group ADP subsidiary following conversion of INR2.5 million of OCRPS under the merger scheme.
- Delhi’s yield per passenger rose above the regulator-approved level primarily due to dynamic parking pricing, with charges increasing steeply after four hours and reaching about 5x by 24 hours, boosting parking revenue.
- Vizag’s addition during the quarter and weaker performance at Goa were cited as key drags on EBITDA; excluding Vizag consolidation, management said EBITDA growth would have been decent.
- Hyderabad’s yield per passenger improved because transfer passenger volumes came in below assumptions while total passengers were maintained.
- Consolidated interest expense increased after Vizag Airport began operations on 17 August, as capitalization ended and related costs started flowing through the P&L.
- ... more in `stocks/GMRAIRPORT/concall/Q2FY27/` (Plan_*, Exec_*)

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.7** (previous 6.2 at 2026-09-07); NA: none; caps: none; sector label: Airports / transportation infrastructure

**MGS (management narrative): 7** (previous NA)
- Favorable TDSAT ruling on Delhi Airport’s CP4 tariff appeal with AERA to implement within three months unless stayed, potentially improving revenue realization
- Delhi Airport delivered 13% YoY total income growth in Q2 to INR20.8b, non-aero up 20%, and a sixth consecutive quarter of positive PAT
- Non-aero monetization strengthening: global IPP up ~12% to ~INR772 with secular 15% growth and ~20% EBITDA margin guided
- Concession wins and ecosystem expansion: GMR Hospitality to operate F&B at Delhi T3 (consolidation from Q3) and FedEx licensing for Express Cargo Terminal at Delhi
- Balance sheet improvements evidenced: DIAL raised INR35b 15-year NCD at 8.7% to refinance USD 522m notes (prior ~10.9% effective), GAL issued INR15b NCD at 9.56% to refinance 10.75%
- Credit rating upgrades across key assets (e.g., DIAL BB+ from BB; Hyderabad to BBB-; GAL to AA-) supporting lower future finance costs
- Real estate monetization pipeline gaining traction with strong pre-leasing at Aerocity (80,000 sq ft done at INR270/sq ft; broader interest >INR250/sq ft) and multiple premium hospitality projects in execution

**RSS (risks from the call): 6** (previous NA)
- Hyderabad traffic softness due to route rationalization and Middle East disruption weighed on aero revenue and PAT (Q2 total income down 6% YoY; EBITDA down 7%)
- New Vizag/Bhogapuram asset is an earnings drag: ~INR42cr revenue over 46 days but ~INR4.2cr negative EBITDA and ~INR82cr loss; depreciation expected at ~INR240cr under current tariff
- Fixed-cost rigidity limiting EBITDA conversion as lower traffic reduced aero revenue while opex stayed broadly fixed; Goa weakness and Vizag consolidation diluted EBITDA
- Temporary yield uplift at Delhi from dynamic parking expected to normalize within ~1 year and may be treated as over-recovery in the next control period
- Near-term finance cost headwinds: interest expense rose post Vizag capitalization end; regulatory cash-hold created brief negative carry; next two quarters to reflect full Vizag interest cost
- Mitigations articulated but still developing: 2H traffic expected ~10% above 1H; Hyderabad international connectivity to improve; Vizag tariff process underway; refinancing lowers blended cost and net debt said to have peaked

**BOS (brokers' opinion): 7** (previous 6)
- Emkay reiterates Buy with TP Rs120 vs CMP Rs88 (+36.4% upside), grounded in an SOTP framework and an implied 23x FY29E EV/EBITDA
- Specific, dated catalysts: DIAL hotel construction start envisaged Jan’27 and commercial leasing targeted by Q3FY28, offering identifiable monetisation triggers
- Regulatory catalyst named with timing: potential implementation of the TDSAT order for DIAL’s 4th control period (management-indicated around FY28) could reset aero economics
- Operational ramp-up catalysts corroborated across brokers: commissioning and traffic ramp-up at Nagpur/Vizag/Bhogapuram plus seasonal slot demand supporting 2HFY27 passenger recovery
- Non‑aero resilience is a shared thesis pillar: management guidance for ~15% non‑aero growth (Emkay) and improved duty‑free/leasing momentum cited by both brokers

**BRS (brokers' risks): 4** (previous 5)
- Severe regulatory/legal uncertainty flagged by both brokers (TDSAT order implementation timing, HRAB ruling, and a Supreme Court matter on the Delhi concession) that can directly alter DIAL cash flows
- ICICI highlights a tariff setback at Hyderabad with approved YPP cut to INR 426 vs 445 prior, demonstrating earnings sensitivity to regulatory outcomes
- High net debt (~Rs340bn per Emkay) elevates refinancing and financial‑flexibility risk if operating cash flows or monetisation slip
- Newly commissioned airports operating on ad‑hoc tariffs with early‑stage losses and depreciation drag; execution delays would prolong the cash‑flow drag (ICICI/Emkay)
- Broker divergence (ICICI Hold with modest +5% vs Emkay Buy +36%) and trimmed duty‑free multiples (ICICI) indicate risks materially temper the thesis

**NPS (news positives): 8** (previous 8)
- Fitch upgraded GMR Hyderabad International Airport (GHIAL) to BBB- (Stable) on 2026-09-07, citing leverage <5.0x, regulated returns, concession till 2068, and EBITDA margin improvement to 54% by FY31 — a material improvement in credit quality enabling lower-cost funding
- Moody’s upgraded Delhi International Airport Ltd (DIAL) to Ba2 (Stable) on 2026-10-27, improving parent group financing optics and potentially reducing borrowing costs
- DIAL successfully raised Rs 24.5bn via 15-year bonds at an 8.71% coupon on 2026-09-29, demonstrating strong market access for long-tenor capital
- GMR Airports raised Rs 15bn three-year bonds (effective yield ~10.3%) with AA– ratings from Crisil/CareEdge on 2026-09-08, supported by marquee anchor investors — reinforces financing strength
- Delhi Airport announced a ~₹7,000 crore expansion to lift capacity from 106m to 125m by 2036 (2026-10-06), alongside a 50% T3 international capacity uplift via Pier C (2026-09-09) and third-runway resumption (2026-09-19), pointing to tangible volume and revenue growth potential

**NNS (news negatives): 8** (previous 6)
- Coverage on 2026-10-21 flagged weak September traffic: overall up 0.9% y/y but Hyderabad down 12.7% and Goa down 26.9%, with organic traffic down 3.4%; stock fell ~2.8%, with brokers expecting weakness to persist till November before recovering
- AERA rejected GMR’s proposed distance-based UDF for Bhogapuram (2026-11-24), reflecting regulatory pushback on the structure; while a high flat UDF (Rs 890 in FY27 rising to Rs 1,325 by FY31) was approved, the company’s preferred pricing framework was termed “unfair”/“bad” by a consultant, indicating some regulatory friction

## 6. Broker reports (S3 `aiBrokerReport_output/GMRAIRPORT/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-10-30** (Q2FY27): Hold; TP 91 (previous 99); CMP 87  [`Main_GMRAIRPORT_Q2FY27_09375a4481fb5e468585d5af.json`]

Thesis: GMR's near-term thesis rests on a resilience in consolidated revenue driven by higher non-aero income that offsets subdued passenger traffic, producing stable EBITDA despite passenger softness. The stock's valuation is SoTP-based and assumes successful monetisation of non-aero assets and execution of new commercial developments alongside tariff clarity. The call expects ramp-up at recently acquired/operational airports and better non-aero yields to normalise profitability; the target price is explicitly conditioned on these outcomes. If traffic recovery and monetisation do not materialise, the SoTP valuation support for the current target will weaken and require estimate downgrades.

Catalysts: Ramp-up in traffic at Nagpur and Bhogapuram airports; Implementation of the TDSAT order for the fourth control period at DIAL; A ruling on HRAB for Delhi Airport by the Delhi High Court; A Supreme Court ruling on the Delhi concession agreement; Monetisation of self-development / city-side development assets over the next few years; New airport privatisation opportunities and concession wins; Improved duty-free sales and non-aero revenue recovery

Risks: Muted traffic growth across key airports; Delay in improvement of non-aero revenue and monetisation; Rise in competition for Delhi Airport from Jewar Airport (Noida); Uncertainty around tariff implementation / judicial rulings (TDSAT / Supreme Court / Delhi High Court); Route rationalisation by Indigo causing traffic loss; Geopolitical exposure impacting Hyderabad demand (Middle East travel); Lower approved YPP at Hyderabad versus prior control period; Execution risk on hotel and commercial space developments; Near-term losses at newly commissioned airports due to ad-hoc tariffs and depreciation run-rate

**Emkay Global Financial Services Ltd., 2026-10-29** (Q2FY27): Buy; TP 120 (previous None); CMP 88  [`Main_GMRAIRPORT_Q2FY27_0c94b9136992cce9d427470a.json`]

Thesis: Emkay reiterates a Buy on GMR Airports with an unchanged SOTP-based target price of Rs120, driven by an implied 23x FY29E EV/EBITDA multiple. The thesis is predicated on resilient non-aero revenues and recent commissioning activity at new airports that should support revenue and EBITDA recovery. Management commentary and seasonal slot demand are expected to underpin passenger recovery into the second half, while per-passenger pricing and commercial area expansion bolster non-aero income. The call assumes timely execution of airport commissioning and sustained non-aero momentum; slippage in either would necessitate revisions to the valuation.

Catalysts: Commissioning and commercial ramp-up of Nagpur and Vizag airports.; Seasonal demand and increased airline slot requirements supporting passenger recovery in 2HFY27.; Management guidance and fleet/network expansion by airlines (Air India route expansions; Indigo fleet additions) improving connectivity.; Continued resilience and growth in non-aero revenue driven by higher per-passenger spend and commercial area leasing.; Leasing momentum and execution in the self-development commercial complex and hotel construction starts (two self-development hotels in Delhi).; Recovery in international traffic at GHIAL and improved performance at performing assets (GAL).

Risks: Weak passenger traffic driven by geopolitical conflicts and airline route rationalization (explicitly noted for Hyderabad and Indigo actions).; Ramp-up phase and consolidation at newly commissioned airports (e.g., Vizag, MOPA) that can compress margins while operations stabilise.; High net debt position on the balance sheet, which limits financial flexibility and raises refinancing risk.; Outcome of regulatory/legal matters (HRAB ruling) remains uncertain and could affect cash flows or liabilities.; Execution risk on commissioning and commercialisation of new assets (Nagpur, Vizag) — delays would defer revenue recognition.; Airline network and capacity decisions (fleet deployment and route rationalisation) that reduce passenger volumes at key airports.; Margin volatility from consolidation of new airports and variations in aero vs non-aero mix.; Dependence on non-aero monetisation continuing at current rates; any slowdown would weaken the earnings cushion.; Potential multiple compression versus the implied valuation multiple used in the SOTP if market sentiment weakens.; Project-level operational risks at standalone assets (GHIAL, MOPA, GAL) that can drag consolidated performance.

Q1FY27 reports (for TP changes): ICICI Securities: Hold TP 99

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-07 [Expansion of Rajiv Gandhi International Airport Capacity; +0.85/-0.05]: GMR Airports Ltd is undertaking a major expansion project at Rajiv Gandhi International Airport in Hyderabad, aiming to more than double its passenger handling capacity to 77 million by 2030. The expansion includes constructing a second terminal, adding a second runway, developing a Maintenance, Repair, and Overhaul (MRO) facility, and building a larger cargo city. These developments are expected 
- 2026-11-24 [AERA's UDF Decision for Bhogapuram Airport; +0.5/-0.3]: The Airports Economic Regulatory Authority of India (AERA) rejected GMR Airports' proposal for distance-based User Development Fees (UDF) at the new Bhogapuram airport, citing administrative complexity and a preference for simplicity. GMR had proposed a differentiated UDF structure to recover its approved annual revenue requirement. Instead, AERA approved a flat domestic departure fee of Rs. 890 f
- 2026-11-19 [Near-Term Stock Recommendation & Technical Outlook; +0.9/-0.05]: Nagaraj Shetti, Senior Technical Research Analyst at HDFC Securities, has issued a 'buy' recommendation for GMR Airports Ltd. The suggested entry price is Rs. 105, with a target price of Rs. 114 and a stop-loss at Rs. 100, for an investment horizon of two to three weeks. This recommendation is supported by the stock's strong upside momentum, observed bullish patterns (higher tops and bottoms), and
- 2026-11-04 [Short-Term Buy Recommendation & Bullish Technicals for GMR Airports; +0.8/-0.1]: Nagaraj Shetti, Senior Technical Research Analyst at HDFC Securities, has recommended GMR Airports as a short-term buy. The stock is suggested for purchase at Rs.94.45, with a target price of Rs.103 and a stop-loss of Rs.89.50, for a trading horizon of two to three weeks. Technical analysis indicates a sharp reversal of a recent downtrend, with a crucial bottom reversal pattern observed at Rs.85 l
- 2026-10-27 [Moody's Rating Upgrade for Delhi International Airport; +0.9/-0.05]: Moody's Ratings has upgraded Delhi International Airport Limited's (DIAL) ratings to Ba2 and revised its outlook to stable. This positive rating action for DIAL, a key asset operated by GMR Airports Ltd, indicates improved creditworthiness and financial stability, potentially leading to lower borrowing costs and enhanced investor confidence for GMR Airports Ltd.
- 2026-10-21 [Weak Passenger Traffic & Stock Performance with Future Recovery Outlook; +0.4/-0.45]: GMR Airports Ltd. experienced a 2.8% stock decline following weak September passenger traffic. While overall traffic saw a marginal 0.9% year-over-year increase to 9.24 million, Hyderabad and Goa airports reported significant declines (12.7% and 26.9% respectively), and organic traffic (excluding newly added airports) fell by 3.4%. A brokerage anticipates this weakness to persist until November, w
- 2026-10-14 [GMR Airports Incorporates Real Estate Subsidiary; +0.6/-0.0]: GMR Airports Limited has incorporated GMR Aero Realty Limited (GARL) as a wholly-owned subsidiary. This new entity, established on October 13 with an initial subscribed and paid-up share capital of ₹1 crore, is designed to pursue real estate and land development opportunities. GMR Airports has subscribed to GARL's memorandum of association, and the subsidiary is yet to commence business operations
- 2026-10-06 [Delhi Airport (DIAL) Expansion & Investment; +0.85/-0.05]: Delhi's Indira Gandhi International Airport, operated by Delhi International Airport Ltd (DIAL), a GMR entity, is undertaking a major expansion plan over the next decade. This initiative involves an estimated investment of ?7,000 crore to increase its annual passenger handling capacity from 106 million to 125 million. The expansion includes terminal upgrades (T1 to 45 million, T3 to 66 million), a
- 2026-09-29 [Delhi International Airport Bond Issuance; +0.8/-0.1]: Delhi International Airport (DIAL), a key asset of GMR Airports Ltd, successfully accepted bids for 15-year bonds, raising 24.50 billion rupees ($255.26 million) at a coupon rate of 8.71%. This indicates a successful capital raise for the airport's operations or expansion.
- 2026-09-28 [Debt Refinancing for Delhi International Airport; +0.4/-0.3]: GMR's Delhi International Airport is raising Rs35bn (US$365m) through 15-year bonds at an 8.71% coupon, payable quarterly. The proceeds will be used to refinance US$522.6m 6.125% bonds maturing on October 31. The new bonds include a call option after five years and a coupon reset at the 5 and 10-year marks based on the prevailing repo rate plus a spread. Anchor investors include NIIF Infrastructur
- 2026-09-19 [Delhi Airport Runway Resumption; +0.8/-0.0]: Delhi Airport's third runway is scheduled to resume operations from September 20. This development is expected to significantly enhance the airport's operational capacity and efficiency, directly benefiting GMR Airports Ltd, which operates the airport.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Passenger traffic** (`passenger_traffic`, shared; infra / airports): pax growth. row in B: 1% % (Q2 FY27, ok)
- **Non-aero revenue** (`non_aero_revenue`, shared; infra / airports): growth; share. row in B: 20% % (Q2 FY27, definition_changed)
- **Tariff orders** (`tariff_orders`, shared; infra / airports): AERA orders received or pending. row in B: AERA issued a consultation paper for the first control period tariff order  (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

