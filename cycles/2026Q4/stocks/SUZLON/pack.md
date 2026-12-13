# SUZLON: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**Suzlon Energy Limited**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SUZLON/`.

- **infra** (SCTR_0005): universe; sub-sector **renewable_equipment** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **renewable_power_for_dc** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/SUZLON.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: SUZLON
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/SUZLON/broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.json", kind: broker, period: "Q2 FY27 results with FY27E to FY29E model (Centrum Broking)", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/SUZLON/concall/Q2FY27/OverallSummary_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/SUZLON/concall/Q2FY27/Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/SUZLON/concall/Q2FY27/Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-04}
  - {path: "cycles/2026Q4/stocks/SUZLON/concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json", kind: concall_summary, period: "Q2 FY27 (outlook to FY31)", doc_date: 2026-11-04}
business_type: policy_protected_manufacturer
template_fit: partly_fits
template_fit_reason: "The wind turbine generator business (WTG) is 86.5% of Q2 FY27 revenue; it is a turbine maker whose cost position rests on ALMM localisation, which fits policy_protected_manufacturer. O&M (about 13% of Q2 FY27 revenue) is a service business, and EPC is 38% of the order book, which is contract work (order_book_contractor). Equipment-upcycle dynamics also apply to WTG."
template_fit_source: "broker p.1 (WTG 86.5% of revenue; EPC 38% of order book); broker p.3 exhibit 1 (segment revenue); concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (ALMM and localisation bullets)"
segments:
  - {name: "Wind turbine generators (WTG), incl. exports and repowering (sub-lines below)", what_it_does: "wind turbines (S175 5.x and S163 6.x platforms being added; 3.3 MW turbines in the 4.5 GW manufacturing base); customers are PSU, C&I and EPC", share: "86.5% of Q2 FY27 revenue (Rs 4,212 cr, INR mn 42,116 of 48,691 (d))", base: "Q2 FY27, consolidated components", source: "broker p.1; broker p.3 (exhibit 1); concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (capacity bullets)"}
  - {name: "Exports (within WTG; not yet reported as a line)", what_it_does: "Blue-Sky 5 MW and 6.3 MW platforms in certification; first export orders expected from FY28; target 3 GW export order book and 1 GW export sales by FY31", share: "not_in_document", base: "n/a", source: "broker p.1; concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (export bullets)"}
  - {name: "Repowering (within WTG)", what_it_does: "company sees about 25 GW domestic repowering opportunity; initial Tata project secured", share: "not_in_document", base: "n/a", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (repowering bullet); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (adjacencies)"}
  - {name: "O&M and RE AMS India (asset management; installed base above 16.5 GW)", what_it_does: "operations and maintenance and asset management on the installed base; EBITDA margin above 40% (company)", share: "13.1% of Q2 FY27 revenue (Rs 640 cr, INR mn 6,396 of 48,691 (d))", base: "Q2 FY27, consolidated components", source: "broker p.3 (exhibit 1); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (services bullet)"}
  - {name: "Foundry and forging (within manufacturing)",what_it_does: "foundry and forging revenue of Rs 167 cr and EBITDA of Rs 50 cr in Q2 FY27 (company), domestic and export demand", share: "3.4% of Q2 FY27 revenue (INR mn 1,672 of 48,691 (d))", base: "Q2 FY27, consolidated components", source: "broker p.3 (exhibit 1); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (services bullet)"}
  - {name: "Others (small)", what_it_does: "other revenue line in the company's exhibit", share: "under 0.1% (INR mn 31 of 48,691 (d))", base: "Q2 FY27", source: "broker p.3 (exhibit 1)"}
  - {name: "Inter-segment elimination", what_it_does: "eliminated revenue between segments", share: "INR mn 1,524 in Q2 FY27", base: "Q2 FY27", source: "broker p.3 (exhibit 1)"}
  - {name: "DevCo (asset-light developer model; within WTG and project development)", what_it_does: "about 900 MW of DevCo orders; COD expected within 18 months; Rs 125-130 cr deployed against a Rs 500 cr capital allocation", share: "not_in_document", base: "n/a", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (DevCo bullets); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (DevCo bullet); concall: Pos file (Rs 500 cr allocation)"}
  - {name: "Renom (acquired EPC-related business)",what_it_does: "acquired EPC-related business targeted for scale-up to multi-GW; 178 MW added in H1 FY27 and about 200 MW won in the last quarter (company)", share: "not_in_document", base: "n/a", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (acquisition bullet); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (Renom bullet); broker p.5"}
  - {name: "Solar, BESS and FDRE (under development, within renewables)", what_it_does: "asset-light; no capex committed yet; teams being built; negotiations over the next couple of quarters", share: "none yet", base: "n/a", source: "broker p.5; concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (solar and BESS bullet)"}
company_leads_with:
  # ranked by size of % change, largest first (rule 15 / 18e); the Renom item has no % base, so it is last
  - {fact: "Commissioning 454 MW in Q2 FY27, +196% YoY (broker) and +69% QoQ (concall: 269 MW in Q1)", period: "Q2 FY27", base: "company", source: "broker p.1; concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (execution bullet)"}
  - {fact: "Q2 FY27 adjusted PAT Rs 394 cr (INR mn 3,942), down 69.2% YoY from INR mn 12,794 in Q2 FY26 (d) -Rs 885 cr; up 29% QoQ. Reason for the Q2 FY26 base is not in the pack", period: "Q2 FY27 vs Q2 FY26 and Q1 FY27", base: "consolidated per concall; broker base not stated", source: "broker p.1 (summary table); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (financial bullet)"}
  - {fact: "Q2 FY27 revenue INR mn 48,757 (broker actual), +26.0% YoY and +27.3% QoQ; concall Rs 4,869 cr. Driver: WTG +30.0% YoY (86.5% of revenue) and Foundry & Forging +38.4% YoY; O&M +11.2% YoY", period: "Q2 FY27", base: "consolidated (concall); broker base not stated", source: "broker p.1; concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (financial bullet)"}
  - {fact: "Deliveries 710 MW in Q2 FY27 (+40% QoQ from 506 MW, +26% YoY vs 565 MW)", period: "Q2 FY27", base: "company", source: "broker p.1; broker p.3 (exhibit 1); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (execution bullet)"}
  - {fact: "Q2 FY27 EBITDA margin 15.0% (broker) / 14.8% (concall) vs 18.8% a year ago, down about 380 bps (broker) to 400 bps (concall), -20.3% relative (broker table); WTG contribution margin 21.2% vs 26.9% ((d) -21% relative)", period: "Q2 FY27 vs Q2 FY26", base: "consolidated (concall); broker base not stated", source: "broker p.1; broker p.3 (margin chart); concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (margin bullet)"}
  - {fact: "FY27 EBITDA margin reset to about 15% plus or minus 1% from earlier higher expectations; broker cut FY27E EPS by 9.1% and FY28E by 9.4%", period: "FY27; FY28", base: "consolidated (concall wording)", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (guidance bullet); concall: Neg file (margin bullet); broker p.2 (estimate revision)"}
  - {fact: "Order book 6,009 MW at Q2 FY27 (Q1 5,933 MW; Q2 FY26 6,222 MW, (d) -3.4% YoY), about 18 months of visibility; 1,500 MW booked in H1 FY27; 78% of the book is C&I and PSU; EPC share 38% (target 50% by FY28)", period: "30-Sep-26", base: "order book (company)", source: "broker p.3 (exhibit 1); broker p.1; concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (order book bullet)"}
  - {fact: "Renom acquisition: implied cost about Rs 700 cr (Suzlon's outlay, as raised by an investor on the call); the Rs 3-4 cr FY26 profit is Renom's own, not Suzlon's", period: "FY26 profit (Renom); deal date not stated", base: "implied cost: Suzlon; FY26 profit: Renom (acquired entity); stake and perimeter not stated", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (acquisition bullet)"}
memory_draft_check: []
kpis:
  - {id: revenue_quarter, name_in_document: "Total revenue", unit: "INR mn", disclosed: yes, where: "broker p.1 (headline); broker p.3 (exhibit 1 components)", kind: own, latest: {value: 48757, period: "Q2 FY27", base: "not stated (broker); concall Rs 4,869 cr", source: "broker p.1"}}
  - {id: ebitda_quarter, name_in_document: "EBITDA", unit: "INR mn", disclosed: yes, where: "broker p.1; concall Pos and Neg files", kind: own, latest: {value: 7298, period: "Q2 FY27", base: "not stated (broker); concall Rs 720 cr", source: "broker p.1; concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (financial bullet)"}}
  - {id: adj_pat, name_in_document: "Adj. Net profit", unit: "INR mn", disclosed: yes, where: "broker p.1", kind: own, latest: {value: 3942, period: "Q2 FY27", base: "not stated", source: "broker p.1"}}
  - {id: order_book_mw, name_in_document: "Order book (MW)", unit: "MW", disclosed: yes, where: "broker p.3 (exhibit 1)", kind: own, latest: {value: 6009, period: "30-Sep-26", base: "company", source: "broker p.3 (exhibit 1)"}}
  - {id: deliveries_mw, name_in_document: "Wind turbines delivered (MW)", unit: "MW", disclosed: yes, where: "broker p.3 (exhibit 1)", kind: own, latest: {value: 710, period: "Q2 FY27", base: "company", source: "broker p.3 (exhibit 1)"}}
  - {id: commissioning_mw, name_in_document: "Commissioning (MW)", unit: "MW", disclosed: yes, where: "concall Pos file", kind: own, latest: {value: 454, period: "Q2 FY27", base: "company", source: "concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (execution bullet)"}}
  - {id: wtg_revenue, name_in_document: "Wind Turbine Generator revenue", unit: "INR mn", disclosed: yes, where: "broker p.3 (exhibit 1)", kind: own, latest: {value: 42116, period: "Q2 FY27", base: "company segment", source: "broker p.3 (exhibit 1)"}}
  - {id: om_revenue, name_in_document: "O&M revenue", unit: "INR mn", disclosed: yes, where: "broker p.3 (exhibit 1)", kind: own, latest: {value: 6396, period: "Q2 FY27", base: "company segment", source: "broker p.3 (exhibit 1)"}}
  - {id: net_cash, name_in_document: "Net cash", unit: "Rs cr", disclosed: yes, where: "broker p.1; concall Pos file", kind: own, latest: {value: 2048, period: "30-Sep-26", base: "not stated", source: "broker p.1 (INR bn 20.48); concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (balance sheet bullet)"}}
  - {id: net_worth, name_in_document: "Net worth", unit: "Rs cr", disclosed: yes, where: "concall Pos file", kind: own, latest: {value: 10277, period: "30-Sep-26", base: "not stated", source: "concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (balance sheet bullet)"}}
  - {id: encumbered_cash, name_in_document: "Encumbered share of cash", unit: "%", disclosed: yes, where: "concall Neg file", kind: own, latest: {value: "40-50", period: "Q2 FY27", base: "not stated", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (encumbrance bullet)"}}
  - {id: debtor_days, name_in_document: "Debtors (days)", unit: "days", disclosed: yes, where: "broker p.6", kind: own, latest: {value: 111, period: "FY26A", base: "not stated", source: "broker p.6"}}
  - {id: inventory_days, name_in_document: "Inventory (days)", unit: "days", disclosed: yes, where: "broker p.6", kind: own, latest: {value: 131, period: "FY26A", base: "not stated", source: "broker p.6"}}
guidance:
  - {item: "FY27 EBITDA margin", status: given, value: "about 15% plus or minus 1%; H2 upside of about 100 bps from operating leverage", perimeter: "consolidated (broker p.5 wording; concall)", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (guidance bullets); broker p.1"}
  - {item: "Normalised EBITDA margin", status: given, value: "16.5% to 17% excluding one-offs, FX and commodity effects", perimeter: "consolidated; company-adjusted, not reported", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (normalised margin bullet); concall: Pos file (margin bullet)"}
  - {item: "H2 FY27 deliveries", status: given, value: "1.5x to 1.65x H1 deliveries", perimeter: "company", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (H2 bullet); broker p.1"}
  - {item: "WTG contribution margin FY27", status: given, value: "22% to 23%", perimeter: "WTG segment", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (WTG margin bullet); broker p.5"}
  - {item: "Suzlon 2.0 targets to FY31", status: given, value: "25% CAGR; order book 15 GW (from 6 GW); annual sales close to 10 GW; India share 33% to 40%", perimeter: "company (India plus exports as stated)", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (FY31 bullets)"}
  - {item: "Exports to FY31", status: given, value: "3 GW export order book; 1 GW export sales; first orders next year", perimeter: "export business", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (export bullets)"}
  - {item: "DevCo", status: given, value: "900 MW orders to COD within 18 months; Rs 500 cr capital allocation, Rs 125-130 cr deployed", perimeter: "DevCo model", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (DevCo bullets); concall: Pos file (allocation)"}
  - {item: "India wind installations (sector view)", status: given, value: "above 10 GW a year near term; 15 GW by FY31", perimeter: "India sector (company view)", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (sector bullet)"}
  - {item: "Market share target", status: given, value: "40% by FY31 (from about 28-29% now, orders)", perimeter: "India orders", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (share bullets); broker p.5"}
  - {item: "Solar and BESS capex", status: none_stated_by_company, value: "no capex committed yet", perimeter: "solar, BESS, FDRE", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (solar and BESS bullet)"}
  - {item: "Deferred tax asset on unabsorbed losses", status: given, value: "assessed annually; next evaluation March 2027; amount not in pack", perimeter: "consolidated (not stated)", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (DTA bullet)"}
  - {item: "Dividend", status: none_stated_by_company, value: "DPS nil in FY25A to FY29E (model)", perimeter: "not stated", source: "broker p.6"}
  - {item: "FY28 and FY29 revenue and EBITDA", status: not_in_this_document, value: null, perimeter: "broker estimates only (no company guidance in pack)", source: "broker p.2, p.6 (estimates)"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [pe_on_5y_avg_eps, margin_with_without_protection]
  not_used: ["pe_ltm (FY25 and FY26 profit carry tax credits, so P/E on reported profit is not a clean earnings read; a low P/E at a margin peak is a warning here)", "pb (book value is not the earning base for a turbine maker)"]
  reason: "Turbine maker whose cost position rests on ALMM localisation: EV/EBITDA looks through the tax credits and the cash pile, with P/E on the 5-year average and the margin with and without policy support as the checks; the O&M line is a different business and is valued apart."
  follows: "infra/renewable_equipment note section 4 (default kept; ai_dc/renewable_power_for_dc defers to it)"
  sotp_parts:
    - {part: "Wind turbine manufacturing with foundry and forging (WTG, EPC scope in orders)", method: "ev_ebitda_ttm on manufacturing EBITDA at the WTG contribution margin the company guides", input: "WTG and Foundry & Forging revenue Q2 FY27 (broker p.3 exhibit 1); WTG contribution margin guide (concall: Plan_SUZLON_Q2FY27)"}
    - {part: "O&M and RE asset management (installed base above 16.5 GW)", method: "ev_ebitda_ttm on O&M EBITDA, valued as recurring service earnings", input: "O&M revenue Q2 FY27 (broker p.3 exhibit 1); O&M EBITDA margin above 40% (concall: Pos_SUZLON_Q2FY27)"}
  needs_input: ["ev_ebitda_ttm as computed uses FY26 EBITDA (no four consecutive quarters) and net debt at 31-Mar-26 from the DB; the profile's net cash is at 30-Sep-26 and its definition is not stated, so the two cash figures differ; 40-50% of cash is encumbered (concall Neg), so the usable cash needs the company's own split", "margin_with_without_protection: no deck in the pack; the company's normalised margin (guidance rows) is there, the share of margin resting on ALMM and policy is not", "segment EBITDA for WTG, O&M and foundry: the pack gives revenue and some margins, not EBITDA by segment, so the sotp EV/EBITDA parts cannot be run from it", "Renom revenue and profit as disclosed by the company: only the investor-raised figures are in the profile", "pe_on_5y_avg_eps: 5-year EPS includes tax-credit years (broker p.6 taxes) and the deferred tax asset evaluation due March 2027 can change PAT; adjust or read with care", "no deck for Q2 FY27 (broker report and concall only): balance-sheet facts for the sotp parts need the company filing", "DevCo and Renom dropped from sotp_parts (small, undisclosed; decided 2026-12-13); watch items only"]
valuation_inputs:
  - {fact: "Market data at broker date: share price Rs 37; market cap Rs 505.7 bn (= Rs 50,570 cr); 52-week high/low 62/36; free float 84%", share_count: "13,746.6 mn shares outstanding (broker p.1)", source: "broker p.1 (dated 29-Oct-26)"}
  - {fact: "Broker target price Rs 68 (previous Rs 74), dated 29-Oct-26; no view taken here", source: "broker p.1, p.2 (dated 29-Oct-26)"}
  - {fact: "Net cash Rs 2,048 cr at 30-Sep-26 (broker INR bn 20.48; concall); 40-50% of cash encumbered (concall)", balance_sheet_date: "30-Sep-26", base: "not stated", source: "broker p.1; concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (balance sheet bullet); concall: Neg file (encumbrance bullet)"}
  - {fact: "Net cash at 31-Mar-26 (d): cash INR mn 12,457 less total debt INR mn 2,640 = INR mn 9,817 (Rs 982 cr)", balance_sheet_date: "31-Mar-26 (FY26A)", base: "not stated (broker model)", source: "broker p.6 (balance sheet)"}
  - {fact: "Net worth Rs 10,277 cr at Sep-26 (concall); shareholders' funds INR mn 94,635 at Mar-26 (broker)", balance_sheet_date: "30-Sep-26 (concall); 31-Mar-26 (broker)", base: "not stated", source: "concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (balance sheet bullet); broker p.6"}
  - {fact: "H1 FY27 revenue Rs 8,688 cr and PAT Rs 699 cr (concall); H1 EBITDA Rs 1,315 cr (concall); broker H1 revenue INR mn 87,048 and EBITDA INR mn 13,338 (d)", base: "not stated", source: "concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (financial bullet); broker p.1"}
  - {fact: "Renom acquisition: implied cost about Rs 700 cr (Suzlon's outlay); FY26 profit Rs 3-4 cr is Renom's own figure (acquired entity, not Suzlon); both as raised by an investor in the concall; stake and perimeter not stated", base: "cost: Suzlon; profit: Renom (acquired entity)", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (acquisition bullet)"}
  - {fact: "DevCo: Rs 500 cr capital allocation; Rs 125-130 cr deployed (concall Plan)", base: "DevCo", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (DevCo bullet)"}
  - {fact: "O&M installed base above 16.5 GW; EBITDA margin above 40% (company); Q2 FY27 O&M revenue INR mn 6,396 (13.1% (d))", base: "O&M segment", source: "concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (services bullet); broker p.3"}
  - {fact: "Broker estimates (not guidance): FY27E revenue INR mn 2,27,614, adj. PAT INR mn 22,975; FY28E adj. PAT INR mn 29,505; FY29E INR mn 32,788", base: "not stated (broker model)", source: "broker p.1, p.2, p.6"}
  - {fact: "Capex (broker model): FY26A INR mn 9,209; FY27E INR mn 10,642; FY28E INR mn 7,625; FY29E INR mn 7,637", base: "not stated (broker model)", source: "broker p.6 (cash flow)"}
  - {fact: "Installed erected turbines awaiting commissioning about 1.25-1.3 GW; delivered turbines pending installation about 3.9 GW", base: "company", source: "broker p.5; concall: Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (execution bullet)"}
break_signals:
  - {signal: "Margin compression: WTG contribution 21.2% vs 26.9% a year ago; commodity and FX about 50 bps drag; opex up about Rs 80 cr YoY (about 1% of margin)", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (margin and cost bullets); concall: Plan file (opex bullet)"}
  - {signal: "Working capital: debtor days 111 (FY26A) rising to 119 (FY27E); inventory built for H2 volumes; receivable days up sequentially in Q2", source: "broker p.6 (days); concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (working capital bullet)"}
  - {signal: "Execution backlog: about 3.9 GW delivered but not installed; about 1.25-1.3 GW erected awaiting commissioning; regional reorganisation to take 12-18 months", source: "broker p.5; concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (execution bullets)"}
  - {signal: "Mix shift to lower-margin EPC and customer scope; competition with pricing pressure in the Indian wind market", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (mix and competition bullets); broker p.1 (EPC share 38%)"}
  - {signal: "Renom returns: implied cost about Rs 700 cr (Suzlon) vs FY26 profit of Rs 3-4 cr (Renom's own, acquired entity); 40-50% of cash encumbered (Suzlon)", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (acquisition bullet)"}
  - {signal: "Commodity and West Asia-linked input costs; partial pass-through only", source: "concall: Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (commodity bullet)"}
  - {signal: "Deferred tax asset recognition on unabsorbed losses: evaluation March 2027; amount not in pack, so PAT effect unknown", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (DTA bullet)"}
  - {signal: "Policy dependency: ALMM localisation deadline cited as January 2027; cost advantage of China-based competitors to narrow", source: "concall: Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json (ALMM bullet)"}
web_facts: []
flags: []
```

## B. KPI values for SUZLON (`cycles/2026Q4/data/kpi/kpi_values.csv`, 48 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 4876 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 720 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 15 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 32 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 123 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 111 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 518 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 394 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 0.29 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 1.59 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 555.78 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1393.18 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 2259 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 11.7027 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_quarter |  | Q2 FY27 | 48,757 |  |  |  | INR mn | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.1 | 2026-10-29 | extract | ok | no deck for Q2FY27; broker report used; Exhibit 1 on p.3 prints total revenue 48,961; concall says Rs 4,869 crore |
| ebitda_quarter |  | Q2 FY27 | 7,298 |  |  |  | INR mn | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.1 | 2026-10-29 | extract | ok | concall prints Rs 720 crore (Pos and Neg files) |
| adj_pat |  | Q2 FY27 | 3,942 |  |  |  | INR mn | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.1 | 2026-10-29 | extract | ok | adjusted net profit; reported PAT also 3,942 on p.1; concall prints PAT Rs 394 crore |
| order_book_mw |  | 30-Sep-26 | 6,009 |  |  |  | MW | company | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.3 | 2026-10-29 | extract | ok | order book, Exhibit 1; p.1 text says 6.01 GW |
| deliveries_mw |  | Q2 FY27 | 710 |  |  |  | MW | company | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.3 | 2026-10-29 | extract | ok | wind turbines delivered, Exhibit 1 |
| commissioning_mw |  | Q2 FY27 | 454 |  |  |  | MW | company | concall/Q2FY27/Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.js | 2026-11-04 | extract | ok | commissioning rose to 454 MW; up from 269 MW in Q1 per same file |
| wtg_revenue |  | Q2 FY27 | 42,116 |  |  |  | INR mn | company segment | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.3 | 2026-10-29 | extract | ok | Wind Turbine Generator segment revenue, before inter-segment elimination (Rs 1,524 mn) |
| om_revenue |  | Q2 FY27 | 6,396 |  |  |  | INR mn | company segment | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.3 | 2026-10-29 | extract | ok | O&M segment revenue, Exhibit 1 |
| net_cash |  | 30-Sep-26 | 20.48 |  |  |  | Rs bn | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.1 | 2026-10-29 | extract | definition_changed | printed in Rs bn (net cash Rs 20.48 bn); concall Pos file prints INR2,048 crores |
| net_worth |  | 30-Sep-26 | 10,277 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.js | 2026-11-04 | extract | ok | printed as net worth crossing INR10,277 crores |
| encumbered_cash |  | Q2 FY27 | 40% to 50% |  |  |  | % | not stated | concall/Q2FY27/Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.js | 2026-11-04 | extract | ok | approximate range of cash still encumbered, as discussed on the call |
| debtor_days |  | FY26A | 111 |  |  |  | days | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.6 | 2026-10-29 | extract | ok | debtors in turnover (days) block |
| inventory_days |  | FY26A | 131 |  |  |  | days | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.6 | 2026-10-29 | extract | ok | inventory in turnover (days) block |
| order_book | yes | Q2 FY27 | 6,009 |  |  |  | MW | company | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.3 | 2026-10-29 | extract | ok | same as profile kpi order_book_mw (30 Sep 2026); customer mix 78% PSU and C&I per p.1 |
| execution_mw | yes | Q2 FY27 | 710 |  |  |  | MW | company | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.3 | 2026-10-29 | extract | ok | wind turbines delivered; commissioning 454 MW (Pos file); H2 deliveries 1.5x to 1.65x of H1 (G03) |
| manufacturing_capacity | yes | Q2 FY27 | 4.5 |  |  |  | GW | not stated | concall/Q2FY27/Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.js | 2026-11-04 | extract | ok | fully operational 4.5 GW manufacturing capacity built on 3.3 MW turbines (Plan file); three smart blade factories |
| ebitda_margin | yes | Q2 FY27 | 15.0 |  |  |  | % | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.1 | 2026-10-29 | extract | ok | broker p.1 result table; concall (Pos, Neg, Highlights) prints 14.8% for Q2 FY27 |
| receivable_days | yes | FY26A | 111 |  |  |  | days | not stated | broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.js: p.6 | 2026-10-29 | extract | definition_changed | period differs: debtor days printed for FY26A only (not Q2 FY27); concall says receivable days rose sequentially, no number |
| dc_green_power_orders | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched broker and concall; no MW of named DC or C&I captive orders; DevCo 900 MW and Renom 178 MW are not labelled DC or C&I; 78% of order |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_ebitda_margin | Full-year EBITDA margin guidance was reset to about 15% plus or minus 1% | full year | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | broker p.5 prints guidance approximately 15.1%; the 15.1% in the Plan file is the H1 margin; broker p.1 says 15% plus about 1% upside from H |
| guidance_normalised_ebitda_margin | normalized EBITDA margin is expected to be about 16.5% to 17% | not stated | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | after adjusting for non-recurring Suzlon 2.0 costs, FX, commodity and West Asia crisis effects; margin could move back toward 17% if commodi |
| guidance_h2_fy27_deliveries | Higher H2 volumes are expected to be 1.5x to 1.65x of H1 | H2 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | about 100 basis points of operating leverage from H2 volumes (same file); broker p.1 says the same range |
| guidance_wtg_contribution_margin_fy27 | expects WTG contribution margins to remain in the 22% to 23% range for FY27 until external conditions improve | FY27 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | Q2 WTG contribution margin 21.2% per Neg file; broker p.5 prints 22% to 23% |
| guidance_suzlon_2_0_targets_to_fy31 | expanding the order book from 6 GW to 15 GW, and lifting annual sales to close to 10 GW | FY31 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | also 25% CAGR and India share targets (Plan file and broker p.5) |
| guidance_exports_to_fy31 | targeted a 3 GW export order book and 1 GW of export sales by FY31 | by FY31 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | export orders expected to be reported from FY28 (broker p.1) |
| guidance_devco | The 900 MW of announced DevCo orders are expected to reach COD within the next 18 months | within the next 18 months | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | Rs 125 to 130 crore deployed against Rs 500 crore allocation (broker p.5) |
| guidance_india_wind_installations_sector_view | annual wind installations projected to rise above 10 GW near term and reach 15 GW by FY31 | near term; by FY31 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | sector view, not a company number |
| guidance_market_share_target | Management targets 40% market share by FY31 | FY31 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | broker p.5 prints 30 to 40% domestic market share by FY31; H1 share about 28% to 29% of orders |
| guidance_solar_and_bess_capex | with no capex yet committed as teams are built and negotiations are prepared over the next couple of quarters before capex begins | next couple of quarters | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | asset-light solar and BESS; no amount given |
| guidance_deferred_tax_asset_on_unabsorbed_losses | Deferred tax asset recognition on unabsorbed losses will be assessed as an annual exercise | March 2027 | concall/Q2FY27/Plan_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.j | 2026-11-04 | ok | next evaluation expected in March 2027 (same file) |
| guidance_dividend | not given |  |  | 2026-10-29 | not_disclosed | no company dividend statement; broker p.6 shows DPS 0.0 in broker estimates, which are not company guidance |
| guidance_fy28_and_fy29_revenue_and_ebitda | not given |  |  | 2026-10-29 | not_disclosed | no company guidance in pack; broker estimates on p.2 and p.6 (FY28E and FY29E revenue and EBITDA) are not company guidance |

**Profile may be stale** (fetch agent, 2026-11-04): Renom acquisition with implied cost of roughly INR700 crores against INR3 to 4 crores of FY26 profitability; Renom added 178 MW in H1 (Pos file) (source concall/Q2FY27/Neg_SUZLON_Q2FY27_6aecc67bbf0d3c9c4245130c.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['pe_on_5y_avg_eps', 'margin_with_without_protection']; not used: ['pe_ltm (FY25 and FY26 profit carry tax credits, so P/E on reported profit is not a clean earnings read; a low P/E at a margin peak is a warning here)', 'pb (book value is not the earning base for a turbine maker)']
- reason: Turbine maker whose cost position rests on ALMM localisation: EV/EBITDA looks through the tax credits and the cash pile, with P/E on the 5-year average and the margin with and without policy support as the checks; the O&M line is a different business and is valued apart.; follows: infra/renewable_equipment note section 4 (default kept; ai_dc/renewable_power_for_dc defers to it); needs input: ["ev_ebitda_ttm as computed uses FY26 EBITDA (no four consecutive quarters) and net debt at 31-Mar-26 from the DB; the profile's net cash is at 30-Sep-26 and its definition is not stated, so the two cash figures differ; 40-50% of cash is encumbered (concall Neg), so the usable cash needs the company's own split", "margin_with_without_protection: no deck in the pack; the company's normalised margin (guidance rows) is there, the share of margin resting on ALMM and policy is not", 'segment EBITDA for WTG, O&M and foundry: the pack gives revenue and some margins, not EBITDA by segment, so the sotp EV/EBITDA parts cannot be run from it', 'Renom revenue and profit as disclosed by the company: only the investor-raised figures are in the profile', 'pe_on_5y_avg_eps: 5-year EPS includes tax-credit years (broker p.6 taxes) and the deferred tax asset evaluation due March 2027 can change PAT; adjust or read with care', 'no deck for Q2 FY27 (broker report and concall only): balance-sheet facts for the sotp parts need the company filing', 'DevCo and Renom dropped from sotp_parts (small, undisclosed; decided 2026-12-13); watch items only']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 50381.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -1131.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1393.18 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 2816.1 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 49249.9 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 17.49 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 22.3025 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 43.53 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 0.8419 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.889 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 0.8419 (DB freeze 2026-12-04) |
| pb | 5.3237 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 50,381 cr; rank (trading universe) 211; GICS Heavy Electrical Equipment; last results 2026-10-29.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 6,582 cr | 662 cr | 10.1 | -200 cr | -0.23 |  | -1.83 | 1,301 cr | 1,225 cr |
| 2023 | 5,971 cr | 3,245 cr | 54.4 | 2,849 cr | 0.12 |  | 1.76 | 491 cr | 390 cr |
| 2024 | 6,529 cr | 803 cr | 12.3 | 660 cr | 0.53 | 26.3 | 0.04 | 79 cr | -148 cr |
| 2025 | 10,890 cr | 1,574 cr | 14.5 | 2,072 cr | 1.52 | 41.3 | 0.05 | 1,095 cr | 724 cr |
| 2026 | 16,732 cr | 2,816 cr | 16.8 | 3,163 cr | 2.27 | 40.6 | 0.06 | 1,202 cr | 625 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 2,259 cr; 1y / 3y TTM NI CAGR -28.803 / 59.051; quality comment: valid data
- Net cash Rs 1,131 cr at 31-Mar-26 (total debt 556 - cash 1,687, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,393 cr at 30-Sep-26; gross debt FY21 6,566, FY22 6,465, FY23 1,938, FY24 150, FY25 323, FY26 556. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.32; P/E 22.3; fwd P/E 1y / 2y 22.8 / 18.7
- Estimates: FY1 revenue growth 30.401; FY1 / FY2 EPS growth 1.116 / 23.344
- Price: close 36.65; change 1m / 3m / 6m / 1y 8.1% / -21.2% / -32.6% / -32.1%; distance from 52-week high -39.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 11.70% (-0.00 pp), MF 6.54% (0.07 pp), FII 23.63% (-0.52 pp), pledged n/a%
- Street: 11 recommendations, buy ratio 0.909090909090909 (3m ago 0.833333333333333)
- Quant percentiles: quality 76.2115, STG 70.4473, LTG 97.0282, value 66.129, RS 1y 5.7812, momentum 1.9288; bottom-quintile: rs1yr [cutoff: 0.7344, got: 0.5619], momentum [cutoff: 0.70165, got: 0.4617], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0382 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0887 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 6.5385 | >= 2.5 |
| default probability (SDP) | 0.0317 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       change_3m [cutoff: -0.17797, got: -0.2118], change_6m [cutoff: -0.21094, got: -0.3263], change_12m [cutoff: -0.26923, got: -0.3214], 52wk_dist [cutoff: -0.3603, got: -0.3937], rs1yr_score [cutoff: 0.7344, got: 0.5619], momentum_score [cutoff: 0.70165, got: 0.4617], .
Liquidity: avg Rs 261.5393 cr/day; % days 100; one-mil % 0.0382; max 0.0887.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SUZLON/quarterly.csv` <- https://www.screener.in/company/SUZLON/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2103.0 | 48.0 | 294.0 | 14.0 | 18.0 | 202.0 | 201.0 | 0.15 |
| Dec 2024 | 2975.0 | 91.0 | 500.0 | 17.0 | 28.0 | 391.0 | 388.0 | 0.29 |
| Mar 2025 | 3790.0 | 73.0 | 693.0 | 18.0 | 35.0 | 551.0 | 1181.0 | 0.87 |
| Jun 2025 | 3132.0 | 55.0 | 599.0 | 19.0 | 33.0 | 459.0 | 324.0 | 0.24 |
| Sep 2025 | 3871.0 | 84.0 | 721.0 | 19.0 | 27.0 | 562.0 | 1279.0 | 0.94 |
| Dec 2025 | 4236.0 | 42.0 | 738.0 | 17.0 | 23.0 | 567.0 | 445.0 | 0.33 |
| Mar 2026 | 5493.0 | 45.0 | 964.0 | 18.0 | 97.0 | 833.0 | 1114.0 | 0.82 |
| Jun 2026 | 3829.0 | 22.0 | 595.0 | 16.0 | 33.0 | 389.0 | 305.0 | 0.22 |
| Sep 2026 | 4876.0 | 26.0 | 720.0 | 15.0 | 32.0 | 518.0 | 394.0 | 0.29 |

## 3. Return since the last rebalance

- infra: -16.3% (2026-09-16 -> 2026-12-03); vs benchmark -23.0 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -17.3% (2026-09-17 -> 2026-12-03); vs benchmark -23.5 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SUZLON/Q2FY27/`)

Call: 2026-11-04; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88288.pdf

**Summary**

Management presented the quarter as one of strong execution in a wind market they see entering a structural upcycle, while also acknowledging that margin pressure from external volatility tempered the near-term earnings profile. Deliveries reached 710 MW in Q2 FY27, the highest second quarter in India for the company, and commissioning rose to 454 MW, while the order book ended at 6 GW with about 18 months of visibility. They emphasised that India’s wind sector is expanding on the back of policy support, stronger transmission readiness and a growing project pipeline, with annual installations expected to move beyond 10 GW near term. Strategic priorities centred on scaling the 4.5 GW manufacturing base, improving product mix with new turbine platforms, and maintaining discipline on order quality rather than chasing volume. At the same time, Q2 EBITDA margins were hit by lower turbine contribution margins, mix effects and higher non-recurring opex, and full-year EBITDA margin guidance was reset to around 15% plus or minus 1%. Management said second-half volumes should be materially stronger, supporting operating leverage and cost recovery.

**Positives**

- **Sector Inflection Point and Policy-Backed Wind Growth**: India’s wind sector is being positioned as a strategic pillar for energy security, domestic manufacturing, and decarbonization, marking a clear long-term positive shift in industry relevance. The policy environment is also improving, with Green Energy Corridor Phase-III approved to strengthen intrastate transmission and enable evacuation of up to 135 GW of renewable energy capacity, which should reduce project execution risk and support India’s FY30 goals for 100 GW of wind and 300 GW of solar capacity. This backdrop reinforces demand visibility for the sector and supports a multi-year growth cycle.
- **Strong Industry Demand, Localization, and Export Opportunity**: The broader wind market continues to show healthy expansion, supported by more than 40 GW of projects under implementation, annual manufacturing capacity above 20 GW, and nearly 8 to 9 GW of wind RTC, FDRE, and wind-dominated tenders awarded in H1 FY27. India has crossed 59 GW of installed wind capacity and maintains one of the world’s largest indigenized wind manufacturing ecosystems, while exports exceeded INR12,000 crores in FY26, highlighting improving global competitiveness. Localization rules under ALMM further strengthen the domestic supply chain, narrow the price gap versus imported equipment, and support Indian OEMs that already have high local content.
- **Record Execution Momentum and Improving Delivery Visibility**: Suzlon delivered strong operational performance in Q2 FY27, with deliveries of 710 MW rising 40% sequentially and setting a second-quarter India record despite monsoon seasonality. Commissioning also accelerated to 454 MW from 269 MW in the prior quarter, while H1 deliveries reached 723 MW and commissioning rose sharply to 723 MW, demonstrating materially better execution. Visibility remains strong with about 1.25 GW of erected turbines in the pipeline and roughly 3,900 MW pending installation, including around 1,300 MW already erected, supporting an expected step-up in deliveries over the coming quarters.
- **Robust Order Book and Multi-Year Demand Visibility**: The company’s order position remains a key strength, with a 6 GW order book, about 1.5 GW of new orders booked in H1 FY27, and roughly 18 months of backlog visibility. Demand is coming from a healthy mix of C&I and PSU utility-scale customers, with around 78% of the order book tied to these segments and supported by repeat relationships, end-to-end EPC engagement, and DevCo participation. Management also expects the pipeline to remain strong through FY28 to FY31, underpinned by corporate decarbonization demand and a healthy run rate of order inflow.
- **Improving Financial Performance and Strong Balance Sheet**: Suzlon showed strong sequential financial momentum in Q2 FY27, with revenue up 27% quarter on quarter to INR4,869 crores, EBITDA up 21% to INR720 crores, and PAT up 29% to INR394 crores. For H1 FY27, revenue increased 24% to INR8,688 crores, while EBITDA reached INR1,315 crores and PAT was INR699 crores, indicating broad-based operating improvement. The balance sheet remains a major strength, with net worth crossing INR10,277 crores and a net cash position of INR2,048 crores, reinforcing liquidity, resilience, and financial flexibility.
- **High-Return Services and Manufacturing Platform Strength**: Suzlon’s services and manufacturing ecosystem continues to support profitable scaling, with RE AMS India remaining a high-margin business on an installed base of more than 16.5 GW and EBITDA margins above 40%. Foundry and forging also scaled well, delivering INR167 crores of revenue and INR50 crores of EBITDA in Q2, supported by both domestic and export demand. Fully operational 4.5 GW manufacturing capacity, alongside three AI-enabled smart blade factories, strengthens the company’s ability to support current execution and future growth.
- **Technology-Led Product Expansion and Competitive Differentiation**: The company is broadening its turbine portfolio with newer S175 5.x and S163 6.x platforms designed to deliver higher yields, better reliability, and lower LCOE, which should support both repowering and new-build opportunities. The prototype of the S175 5 MW turbine has already been commissioned, and the first customer order for 21 turbines totaling 105 MW has been secured, showing early market acceptance. These product upgrades, together with strong reliability and O&M execution, support Suzlon’s positioning as a preferred partner over the project life cycle.
- **Operational Reorganization Driving Faster Execution**: Management has reorganized the India business into three regional project leadership teams and is already seeing efficiency gains from the new structure. This operating reset is intended to improve commissioning speed, sharpen field execution, and support stronger throughput over the next 12 to 18 months. The company also highlighted 169% growth in on-ground activity and said execution on the ground has materially improved, which should help convert the existing pipeline more efficiently.
- **Margin Recovery Supports from Volume Leverage and Cost Actions**: Although margins faced some near-term pressure from mix, commodity, FX, and non-recurring costs, management expects these effects to be partly offset by higher second-half volumes and ongoing COGS improvement initiatives. H2 volumes are typically 1.5x to 1.65x of H1, and management expects this seasonal step-up to add roughly 100 basis points of operating leverage. Excluding one-offs and external pressures, normalized EBITDA margin is indicated at around 16.5% to 17%, suggesting underlying profitability remains healthy.
- **Strategic Optionality from DevCo, Renom, and New Growth Adjacencies**: The DevCo model continues to add meaningful commercial traction, with about 900 MW of orders booked in H1 FY27 and a broader capital allocation framework that remains well below the total INR500 crore plan. Renom is also emerging as a growth platform, with 178 MW added in H1 and close to 200 MW won in the last quarter, supported by a large opportunity as market installations rise. In parallel, solar, BESS, export, and repowering initiatives provide additional optionality for future scaling, with certification and customer engagement already underway in several areas.

**Negatives**

- **Margin Compression from Mix, Cost, and External Input Headwinds**: The core negative theme is sustained pressure on profitability, with EBITDA and contribution margins weakening from a combination of lower-margin customer and scope mix, a higher share of wind turbine business, non-recurring operating expenses, and volatility in foreign exchange and commodity costs. Reported EBITDA margin fell to 14.8% from 18.8% year over year, while WTG contribution margin declined from 26.9% to 21.2%. Management indicated that the combined impact from customer/scope mix, segment mix, opex, and commodity/FX headwinds was meaningful enough to reduce margins by roughly 1.5 percentage points, and full-year margin expectations were revised down to around 15% plus or minus 1% from earlier higher expectations. Although some of the pressure is described as non-recurring or mix-related, near-term profitability remains constrained and normalization depends partly on external co
- **Persistent Input-Cost Inflation and Uncertain Normalization**: A second negative theme is the ongoing exposure to commodity and foreign exchange volatility, which management linked to the West Asia crisis and described as difficult to time or reverse with confidence. Commodity and FX movements were estimated to have caused about 50 basis points of margin drag, and pricing remains dynamic because only partial pass-through is possible in a competitive bidding environment. The company is pursuing supplier diversification, manufacturing initiatives, and broader cost-out programs to reduce the impact, but these measures only mitigate rather than eliminate the near-term pressure. This leaves margins vulnerable until external input costs stabilize, making the recovery path uncertain.
- **Elevated Operating Costs and Working-Capital Strain**: Another clear negative development is the rise in operating expenses and tighter working-capital dynamics. Operating expenses increased by about INR80 crores year over year, mainly from branding, travel, and SG&A-related costs, and management said these costs reduced EBITDA margin by roughly 1% before they phase down. At the same time, working capital remained under pressure because inventories were built to support higher second-half deliveries and receivable days increased sequentially. This suggests that the company is funding growth through higher short-term capital usage, which can weigh on cash conversion even when operational execution is strong.
- **Execution and Competitive Mix Pressure in a Crowded Wind Market**: The business also faced margin headwinds from customer, site, and execution mix changes in a competitive wind market. Management repeatedly pointed to mix shifts, site availability issues, and a larger wind turbine share as reasons profitability came in below expectations despite strong deliveries and ground execution. The discussion also highlighted that competition in the Indian wind market remains open, with pricing pressure limiting the ability to pass through costs fully. While demand is expanding, the combination of competition and mix sensitivity means that revenue growth does not translate cleanly into profit expansion, leaving operating leverage less certain than top-line momentum might suggest.
- **Acquisition Payback and Encumbrance Concerns**: Investor concern was also raised around the Renom acquisition, with the implied acquisition cost of roughly INR700 crores contrasting with only INR3 crores to INR4 crores of FY26 profitability, indicating weak near-term returns and a long payback period. In addition, cash encumbrance remains significant, with roughly 40% to 50% of cash still encumbered according to the discussion, limiting the full flexibility of an otherwise strong cash position. Although management views Renom as a long-term platform and balance sheet strength remains intact, the combination of low current profitability at the acquired asset and substantial encumbrance suggests some capital is tied up with limited immediate benefit.

**Plans / guidance**

- Management said improved transmission readiness from Green Energy Corridor Phase-III should reduce evacuation risk, provide greater certainty for project execution, and support India’s FY30 targets of 100 GW of wind capacity and 300 GW of solar capacity.
- The commercial and industrial pipeline is expected to support a multi-year growth cycle, with annual wind installations projected to rise above 10 GW near term and reach 15 GW by FY31, backed by more than 40 GW of projects under implementation, annual manufacturing capacity above 20 GW, and nearly 8-9 GW of wind RTC, FDRE and wind-dominated tenders awarded in H1 FY27.
- Suzlon expects 1.25 GW of erected turbines in the pipeline to provide additional upside to near-term execution, while prioritizing quality orders over quarterly run-rate growth.
- The company is expanding its turbine portfolio with S175 5.x and S163 6.x models, which are intended to deliver higher yields, better reliability, and lower LCOE while opening opportunities in repowering and new-build projects.
- Exports are expected to gain traction over the next few quarters as customer orders are received, with the Blue-Sky 5 MW and 6.3 MW platforms in certification, active customer engagement in 2.1 MW small turbines, and FDRE partnership terms being actively discussed and finalized.
- Operating expenses are expected to phase down in subsequent quarters after increasing by about INR80 crores year on year in Q2 FY27, including around INR50 crores of Suzlon 2.0 branding, travel and SG&A-related costs, which management said reduced EBITDA margin by about 1%.
- Adequate working capital limits are in place to support execution of the current order book, while higher net working capital is being driven mainly by seasonality and preparation for higher H2 volumes.
- Management is pursuing initiatives to normalize the impact of FX and commodity volatility and optimize COGS, and expects WTG contribution margins to remain in the 22% to 23% range for FY27 until external conditions improve.
- Management expects the recurring portion of non-recurring opex not to persist in future periods and is accelerating COGS improvement programs to offset part of the margin pressure.
- Higher H2 volumes are expected to be 1.5x to 1.65x of H1 and to contribute about 100 basis points of operating leverage, while normalized EBITDA margin is expected to be about 16.5% to 17% after adjusting for non-recurring Suzlon 2.0 costs, FX, commodity impacts and the West Asia crisis.
- The company is pursuing an asset-light solar and BESS strategy, with no capex yet committed as teams are built and negotiations are prepared over the next couple of quarters before capex begins.
- Renom is being targeted for scale-up to multi-gigawatt levels over time, with management expecting operating leverage to improve as the business expands and seeing a large opportunity ahead as market installations rise to 8 GW to 10 GW over the next 3 to 4 years.
- Full-year EBITDA margin guidance was reset to about 15% plus or minus 1%, with H1 margin at 15.1% and H2 expected to be 1.5x to 1.65x of H1; management said margins could move back toward 17% if commodity conditions improve.
- The export and repowering pipeline is progressing, with the Blue-Sky 5 MW and 6.3 MW platforms in certification, interest in 2.1 MW turbines, and active customer engagements supported by the Germany-based technical center; management expects first orders to begin showing next year.
- Repowering is viewed as a substantial medium- to long-term opportunity, with management estimating a 25 GW market in India and additional international opportunity over time.
- Management believes the current localization policy already covers key turbine cost components and could reach about 85% of cost coverage, with a view that 100% localization in India is achievable and should be the roadmap ahead.
- Management expects ALMM to narrow the cost advantage of China-based competitors, support a more level playing field, and potentially increase Suzlon’s market share after a key deadline referenced as January 2027.
- Management targets 40% market share by FY31, up from about 28% to 29% currently, and cited an order book above 6 GW after record first-half deliveries of 1,200 MW and 1,500 MW of new orders from marquee, repeat, and new customers.
- The company described a healthy pipeline and ongoing dialogue with C&I and other customers for business spanning FY28 to FY31, supporting its longer-term growth outlook.
- Management believes the current INR 12,000 crore export base from India could eventually triple, while supplier diversification, manufacturing initiatives and broader COGS programs are being used to mitigate commodity risk.

**Delivered this quarter (executed actions)**

- India crossed 59 GW of installed wind capacity and maintained one of the world’s largest, most indigenized wind manufacturing ecosystems, while the Cabinet approved Green Energy Corridor Phase-III to strengthen intrastate transmission infrastructure and enable evacuation of up to 135 GW of renewable energy capacity.
- Suzlon reported a strong execution pipeline with over 40 GW of projects under various stages of implementation, annual manufacturing capacity above 20 GW, FY26 wind equipment exports exceeding INR12,000 crores, and nearly 8–9 GW of wind RTC, FDRE and wind-dominated tenders awarded in H1 FY27.
- Q2 FY27 deliveries reached 710 MW, up 40% quarter-on-quarter and Suzlon’s highest-ever second-quarter India deliveries, while installations increased from 269 MW to 454 MW and H1 installations totaled 723 MW.
- Suzlon ended Q2 FY27 with a 6 GW order book, 1.5 GW of new orders secured in H1 FY27, and roughly 18 months of backlog visibility, while 4.5 GW of manufacturing capacity remained fully operational.
- The company advanced Suzlon 2.0 by running three AI-enabled smart blade factories, commissioning the prototype of its first S175 5 MW turbine, securing the first customer order for 21 turbines totaling 105 MW, and booking 900 MW of DevCo orders in H1 FY27.
- RE AMS India remained a high-margin business with an installed base above 16.5 GW and EBITDA margins above 40%, while the foundry and forging business generated INR167 crore of revenue and INR50 crore of EBITDA in Q2.
- Revenue rose 27% quarter-on-quarter to INR4,869 crores in Q2 FY27, EBITDA increased 21% to INR720 crores, and PAT grew 29% to INR394 crores.
- H1 FY27 deliveries rose 21% year on year to 1,217 MW, commissioning increased 168% to 723 MW, revenue increased 24% to INR8,688 crores, EBITDA reached INR1,315 crores, and PAT came to INR699 crores.
- Consolidated net worth increased to INR10,277 crores and the company ended the period with net cash of INR2,048 crores, later referenced at about INR2,300 crores of cash as of September, supporting liquidity and financial flexibility.
- CRISIL upgraded Suzlon’s long-term rating to AA-/Stable and short-term rating to A1+, reflecting improved credit standing.
- Working capital remained elevated due to seasonality and inventory build ahead of stronger second-half volumes, with inventories and receivables increasing to support H2 deliveries and commissioning-related cash conversion.
- DevCo capital deployment reached roughly INR125 crore to INR130 crore against an overall target of about INR500 crore, while nearly 900 MW of the order book has come through the DevCo model.
- Renom added 178 MW in H1, won close to 200 MW in the last quarter, and continued customer discussions, indicating early growth momentum in that platform.
- Suzlon said its cash balance of about INR2,300 crores as of September allowed it to fund capex and volume growth while maintaining a healthy balance sheet.
- Deliveries and ground execution were described as running at 26% to 27%, and wind turbine business mix increased by about two percentage points, affecting margin performance.
- The company stated that no price reduction was taken, with Q2 FY27 ASP at about INR5.9 crores per MW versus INR5.7 crores in Q2 FY26, indicating realizations remained stable.
- The 31 July 2025 ALMM notification introduced grandfathering for 18 months for C&I and 36 months for IPP projects, with extended relief for yaw and pitch bearings until 31 January 2028 and main bearings until 31 January 2029 in case of constrained supply.
- Suzlon said it already has more than 80% local content and benefits from the new localization regime, while its forging and foundry subsidiary is exporting to multiple geographies and supporting backward integration.
- The company’s current localization policy covers nacelles, blades, towers, generators, gearboxes and key bearings, representing roughly 85% of turbine cost, and management said India could localize nearly 100% of the cost base over time.
- Suzlon said major customers such as Aditya Birla Group continue to place repeat orders, and it is currently executing some of the largest projects announced recently.
- ... more in `stocks/SUZLON/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Suzlon said the quarter was marked by strong execution and a healthy growth pipeline, even as near-term profitability was weighed down by upfront investments and delivery timing. Consolidated Q1 FY27 revenue rose 23% year on year to INR 3,819 crores, while India deliveries hit a first-quarter record of 506 MW and the order book remained robust at 6.1 GW after about 1 GW of new orders in the first four months of FY27. Management pointed to improved pricing, with average selling prices rising to INR 6.3 crores per MW from INR 5.6 crores a year earlier, helped by a richer EPC mix, and said the pipeline remains strong across STU, PSU and C&I demand. At the same time, EBITDA was INR 595 crores and margins were pressured by lower deliveries and roughly INR 40–50 crores of one-time and upfront costs under Suzlon 2.0. Management highlighted a large erected backlog of more than 1,257 MW, new turbine platforms, and a stronger balance sheet, and said EBITDA margins should stay within plus or minus 1%–2% of the 17%–18% framework, with improvement expected in the second half.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: capital goods / renewables (wind OEM/EPC)

**MGS (management narrative): 8** (previous 8)
- Q2 FY27 deliveries reached 710 MW (highest second quarter in India for the company) and commissioning rose to 454 MW, evidencing execution momentum
- Order book at 6 GW with ~18 months visibility; ~3,900 MW pending installation with ~1,300 MW already erected supports near-term throughput
- H1 FY27 deliveries up 21% YoY to 1,217 MW and commissioning up 168% to 723 MW, indicating step-up in execution versus prior year
- 4.5 GW manufacturing capacity fully operational; three AI-enabled smart blade factories commissioned, strengthening delivery capability
- New product traction: S175 5 MW prototype commissioned and first customer order secured for 21 turbines (105 MW), validating platform acceptance
- Services (RE AMS India) remains a high-margin annuity base (EBITDA >40% on >16.5 GW installed), supporting mix and profitability
- DevCo model booked ~900 MW orders in H1 FY27 with land in place and COD expected within 18 months, adding to near-term conversion
- Financial strength reinforced with net cash of ~INR2,048–2,300 crores and CRISIL rating upgrade (LT AA-/Stable, ST A1+), supporting growth execution

**RSS (risks from the call): 6** (previous 7)
- EBITDA margin contracted to 14.8% vs 18.8% YoY; WTG contribution margin declined to 21.2% from 26.9%, indicating real margin pressure
- Full-year EBITDA margin guidance reset to ~15% (±1%), down from earlier higher expectations, reflecting tempered profitability outlook
- Commodity and FX volatility (linked to West Asia crisis) cited as difficult to time; estimated ~50 bps margin drag and limited pass-through ability amid pricing pressure
- Operating expenses rose by ~INR80 crores YoY (branding, travel, SG&A), reducing margins by ~100 bps near term
- Working capital strain from inventory build for H2 and higher receivable days; significant portion of cash (≈40–50%) encumbered, limiting flexibility
- Competition and execution/site mix shifts constrain margin recovery despite volume growth, limiting clean operating leverage
- Mitigations articulated but still developing: supplier diversification and COGS programs, WTG contribution margin targeted at 22–23% for FY27, H2 volumes expected at 1.5x–1.65x H1 adding ~100 bps operating leverage
- Balance sheet remains strong (net cash ~INR2,048–2,300 crores; CRISIL upgrade), but does not fully offset near-term margin/wc risks

**BOS (brokers' opinion): 8** (previous 8)
- All three brokers rate Buy with sizable implied upside: ICICI TP 55 vs CMP 37 (+49%), Motilal Oswal TP 65 vs CMP 38 (+73%), Centrum TP 68 vs CMP 37 (+84%)
- Specific near-term catalysts repeatedly cited: 6 GW order book providing ~18 months visibility, H2 commissioning ramp and operating leverage, and erected turbines ~1.25 GW awaiting commissioning to convert to revenue/cash
- DevCo model highlighted across reports with ~900 MW of orders, alongside higher‑capacity turbine launches, rising EPC share, and export traction as incremental growth drivers
- Management margin guide called out by ICICI (15–16% FY27) with thesis tied to margin normalization on delivery/commissioning catch‑up
- Policy and market tailwinds corroborated by Motilal Oswal (ALMM/local content, MNRE 7.5–8.0 GW FY27 additions, stronger evening merchant prices) supporting medium‑term demand
- Cross‑broker convergence on the same thesis: backlog conversion and 2H delivery ramp as the anchor for EBITDA growth and multiple support, despite trimmed estimates and TP resets

**BRS (brokers' risks): 8** (previous 7)
- Worst risk flagged is execution/commissioning timing: delays in converting the 6 GW order book into deliveries and revenue would compromise the expected earnings recovery (explicit across ICICI, Centrum, Motilal)
- Brokers emphasize 2H seasonality with 60–65% EBITDA skew, heightening sensitivity to H2 delivery slippage (Motilal Oswal)
- Margin headwinds noted: commodity/FX cost pressures and a mix shift toward lower‑margin EPC could keep EBITDA in mid‑teens if not reversed (ICICI, Centrum)
- Working‑capital intensity (receivables/inventory tied to commissioning) flagged as a constraint that could pressure cash flow and debt/valuation metrics if normalization lags (ICICI, Centrum)
- External enablers cited as dependencies rather than structural threats: policy/transmission readiness and evening merchant prices sustaining project economics (Motilal Oswal)
- No governance, fraud, or enforcement actions mentioned; sentiment aligned across three Buys and Centrum points to a net cash position of ₹20.48 bn providing flexibility

**NPS (news positives): 8** (previous 9)
- Standout positive: Suzlon laid the foundation for a new 1‑GW smart blade factory in Thoothukudi, Tamil Nadu (Nov 25, 2026) to produce 95‑meter blades for S175/5MW turbines; the plant will run on renewable energy, use AI, create 1,000+ jobs, and is positioned to support delivery of the ~6‑GW order book — a concrete capacity expansion that cleared the +0.2 margin filter (positive 0.95, negative 0.0).
- Order momentum: Secured a 200 MW wind order from Ayana Renewable Power (Sep 8–11, 2026), specifying 64 S144 turbines and full EPC scope — a company‑specific, named revenue driver (margin ≥ +0.2).
- Strategic de‑risking of supply chain: Multi‑year supply agreement extension with Exel Composites’ JV KECI worth > EUR 100 million through Mar 2029 for carbon fiber blade planks (Sep 24, 2026), reinforcing execution capacity (margin ≥ +0.2).
- Innovation positioning: Partnership with Grasim to develop and scale recyclable wind turbine blades (Nov 4, 2026), enhancing product differentiation and sustainability credentials (margin ≥ +0.2).
- Additional catalyst: Win of India’s first wind repowering project from the Tata Group (Nov 28, 2026) — initially small but opens a new addressable stream backed by policy; treated as reinforcing, not the anchor event.

**NNS (news negatives): 5** (previous 6)
- Most significant negative: Q2 FY27 print and guidance reset (Oct 30, 2026) — consolidated net profit down 69% YoY to Rs 394 crore (high prior‑year DTA base), EBITDA margin contracted to 14.8% vs 18.6%, and full‑year margin guidance cut to ~15% ± from 17% ±; article margin −0.6 (positive 0.1, negative 0.7).
- Market reaction and external validation: Stock plunged 8–10% to a 52‑week low on the day; brokerages (e.g., JM Financial, Nuvama) downgraded/cut targets citing margin pressure, rising competition, and weak cash conversion/negative OCF — a real, company‑specific setback.
- Contextual weakness: Multiple reports highlighted a 30–36% share decline over recent months tied to execution/margin worries, reinforcing the materiality of the margin miss and guidance cut (but treated as context, not separate negatives).
- Other negatives were minor: A disclosed cyber incident (Nov 23, 2026) had no impact on business‑critical applications and was promptly mitigated (margin −0.2), so it does not anchor severity.

## 6. Broker reports (S3 `aiBrokerReport_output/SUZLON/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal, 2026-10-11** (Q2FY27): Buy; TP 65 (previous None); CMP 38  [`Main_SUZLON_Q2FY27_7f04194f639152df0f5b4bb7.json`]

Thesis: The call is predicated on an improving earnings outlook driven by a seasonal 2H earnings skew and a large, visible order book that management expects to convert into a delivery ramp; the report cites a recent price correction and a valuation anchored to forward FY28E earnings multiples as supportive. Management and the analyst note a material order backlog and delivery ramp which underpin projected EBITDA growth and the firm's ability to monetise its pipeline. The thesis also relies on regulatory tailwinds and rising evening peak merchant prices to improve project economics and support higher deployments across wind, wind-solar hybrid and FDRE projects.

Catalysts: Large order book (reported at 5.9GW as of 1QFY27-end) providing near-term delivery visibility; Expected delivery ramp in the second half which should drive earnings momentum and EBITDA growth; Strong national capacity additions and MNRE targets that underpin market demand for wind; Rising evening peak demand and stronger merchant power prices improving project economics; Regulatory tailwinds including local content mandates (ALMM for wind) supporting domestic market share; Three new growth engines highlighted by management: repowering, exports and DevCo

Risks: Seasonal concentration of earnings with 2H typically contributing 60-65% of annual EBITDA, making results vulnerable to 2H delivery timing; Execution risk in converting the reported order book into timely deliveries and revenues; Dependence on merchant evening power prices to sustain project economics if those prices weaken; Reliance on transmission readiness and policy clarity to enable capacity additions in key states; Repowering and DevCo growth is contingent on securing and converting repowering orders as planned; International export opportunity execution risk as new markets need development and approvals

**ICICI Securities, 2026-10-30** (Q2FY27): Buy; TP 55 (previous 65); CMP 37  [`Main_SUZLON_Q2FY27_c4fed4b2850f567be97c42ee.json`]

Thesis: Suzlon is transitioning from a turbine manufacturer to a full-stack renewable solutions platform under 'Suzlon 2.0', with an order book near multi‑GW levels and a meaningful portion of recent H1 orders driven by its DevCo model, which increases revenue visibility. Deliveries and commissioning are ramping, and management guides materially higher full‑year margins with operating leverage expected to aid H2 profitability, making the call reliant on execution timing. The firm’s strategy to increase EPC share within the order book supports medium‑term growth and export prospects, and the revised target price reflects expected outer‑year earnings recovery contingent on these operational improvements.

Catalysts: Faster conversion of the order book into commissioned assets; Commissioning catch-up that improves recognised revenue and margins; Large DevCo-driven orders converting into deliveries; Increase in EPC share of order book improving revenue mix; H2 operating leverage translating to margin recovery; Acceleration in India renewable capacity additions supporting demand

Risks: Any surprises in order intake (OI) and profitability; Material delays in execution and commissioning; Commodity and forex inflation pressures; Higher Suzlon 2.0 set-up costs and related spend; Weaker margins and realisations than assumed; Slower conversion of order backlog into commissioned projects

**Centrum Broking, 2026-10-29** (Q2FY27): Buy; TP 68 (previous 74); CMP 37  [`Main_SUZLON_Q2FY27_cb62535b74bc374f803a5156.json`]

Thesis: Suzlon's near-term thesis rests on a strong order book and improving delivery momentum, underpinned by a 6 GW order book and 710 MW of deliveries that drove revenue of ₹48.8 bn in the latest quarter. Management's Suzlon 2.0 initiatives — including higher-capacity turbines, DevCo wins and exports — plus a net cash position of ₹20.48 bn support the view that medium-term growth can be delivered. Margin recovery is expected from operating leverage in H2 and optimisation measures, and the buy rating is anchored to a revised target price of Rs68 at a 30x Sept'28E multiple. The call therefore depends on execution of commissioning and cost recovery to convert backlog into profitable revenue.

Catalysts: Strong 6 GW order book providing multi-quarter visibility; Commissioning ramp-up and higher H2 deliveries as guided by management; DevCo order wins (900 MW) and deployment of DevCo assets; Higher-capacity turbine launches and localisation improvements; Growth in exports and repowering opportunities

Risks: Commodity and forex volatility impacting input costs and margins; Execution and commissioning delays that delay revenue recognition; High working-capital intensity (receivables and inventory) linked to commissioning timelines; Customer and EPC mix shifting towards lower-margin work; Dependence on successful rollout of Suzlon 2.0 initiatives (DevCo, higher-capacity turbines, exports)

Q1FY27 reports (for TP changes): ICICI Securities: Buy TP 65; Anand Rathi: Buy TP 56

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-28 [Suzlon's Turnaround & Wind Repowering Opportunity; +0.7/-0.2]: Suzlon Energy shares have experienced a 36% decline over six months, but the company is actively pursuing a turnaround from debt to profitability. Having achieved debt-free status, it is now focused on becoming profit-making, which is expected to trigger a fresh stock re-rating. A key development is winning India's first wind repowering project from the Tata Group. This order, though initially sma
- 2026-11-28 [Suzlon Share Price Technical Analysis; +0.1/-0.1]: Technical analysis indicates that Suzlon shares have support levels at Rs.33 and Rs.30.80. On the upside, the stock faces resistance at Rs.39.60, with a potential to reach Rs.45 if this resistance level is breached.
- 2026-11-27 [India's Electricity Demand Growth Outlook; +0.85/-0.0]: Girish Tanti, a director at Suzlon Energy, a leading Indian wind energy company and pioneer in the country's renewable energy industry, projects a fivefold increase in India's electricity demand over the next 25 years. This outlook highlights significant long-term growth potential for the renewable energy sector, directly benefiting companies like Suzlon.
- 2026-11-25 [Suzlon's New 1-GW Smart Blade Factory in Tamil Nadu; +0.95/-0.0]: Suzlon Energy Ltd. has laid the foundation for a new 1-GW smart blade manufacturing plant in Thoothukudi, Tamil Nadu. This facility, Suzlon's third in the state, will produce 95-meter turbine blades for its S175/5MW machines. The factory is designed to use artificial intelligence (AI) and operate solely on renewable energy, creating over 1,000 jobs. Its strategic location near wind-rich sites will
- 2026-11-23 [Cyber Incident and Business Continuity; +0.1/-0.3]: Suzlon Energy Limited reported being impacted by a cyber incident. However, the company confirmed that no impact was observed on its business-critical applications. Suzlon took immediate action to mitigate the impact of the incident and initiated precautionary measures to ensure system security and operational continuity.
- 2026-11-08 [Analyst Stock Recommendation for Muhurat Trading; +0.8/-0.0]: Financial analyst Sumeet Bagadia recommended Suzlon Energy as a 'Buy' stock pick for Diwali Muhurat trading 2026 (Samvat 2083). The recommendation includes a buy price of Rs. 38.80, a target price of Rs. 43, and a stop loss at Rs. 36.50.
- 2026-11-04 [Partnership for Recyclable Wind Turbines; +0.9/-0.0]: Suzlon Energy Ltd. has entered into a pact with Grasim Industries Limited to jointly develop, commercialize, and scale India's first wind turbines equipped with recyclable blades. This collaboration signifies a strategic move towards enhancing sustainability in wind energy solutions and positions Suzlon as an innovator in eco-friendly technology within the Indian market.
- 2026-10-30 [Q2 Financial Underperformance and Stock Decline; +0.0/-0.95]: Suzlon Energy Ltd. reported weak financial results for Q2, leading to a significant negative impact on its stock performance. The company's net profit for the fiscal Q2 fell by a substantial 69%, despite experiencing some revenue growth. This underperformance was primarily due to the company missing margin expectations. Consequently, Suzlon Energy's share price tanked by 10% to a 52-week low and a
- 2026-10-29 [Q2 FY24 Financial Results; +0.7/-0.0]: Suzlon Energy Limited reported its consolidated financial results for the September quarter (Q2 FY24). The company achieved a consolidated net profit of 3.94 billion rupees and consolidated revenue from operations of 48.69 billion rupees for the quarter.
- 2026-10-22 [Suzlon Energy Share Price Dip and Positive Expert Outlook Ahead of Q2 2026 Results; +0.7/-0.1]: Suzlon Energy's shares experienced a three-day dip, opening lower at Rs.39.05 and hitting an intraday low of Rs.38.26, following six consecutive days of gains. This decline occurred despite the upcoming Q2 2026 results announcement on October 29, 2026. However, market experts view the current dip as a buying opportunity, noting that shares are trading at a significant discount with limited downsid
- 2026-10-21 [Suzlon Energy's Q2 FY27 Outlook, Financial Health, and Stock Performance; +0.85/-0.1]: Suzlon Energy Ltd. has announced that its Q2 FY27 financial results (July-September 2026 quarter) will be declared on October 29, 2026. Market experts anticipate strong performance, projecting approximately 690 MW of execution for the quarter and an EBITDA margin of around 16.6%. The company's robust order book, ranging from 5.9 GW to 6.1 GW, is expected to support a 22% EBITDA CAGR through FY28. 
- 2026-10-19 [Suzlon Stock Performance & Future Re-rating Potential; +0.6/-0.3]: Suzlon Energy Ltd's shares have experienced a significant decline, falling over 20% in the past six months, with a recent intraday dip. Despite this, market experts anticipate a strong rebound and a potential re-rating for the stock. This positive outlook is primarily driven by expectations that Suzlon will successfully control its expenses and improve profit margins, a factor that previously led 
- 2026-10-14 [Investment Rationale & Future Outlook; +0.8/-0.1]: Suzlon Energy shares have experienced a recent uptrend, gaining 12% in four sessions, despite previous negative returns. Experts attribute the positive investment outlook to the company's transition to profitability, anticipation of significant margin improvements (especially with Q2 2026 results), limited downside risk due to prior corrections, and robust demand for green energy products driven b
- 2026-10-14 [Stock Technicals & Trading Recommendations; +0.6/-0.1]: Technical analysis for Suzlon Energy shares indicates a strong support base at Rs. 40 to Rs. 40.50. The stock faces immediate resistance at Rs. 42. Experts recommend existing shareholders and new investors to buy or hold the stock, maintaining a stop-loss at Rs. 40, with a potential upside target of Rs. 46 if the Rs. 42 resistance level is breached on a closing basis.
- 2026-10-08 [Future Growth Strategy, Operational Execution, and Market Tailwinds; +0.6/-0.3]: Suzlon Energy is undergoing a strategic transformation ('Suzlon 2.0') to become a wind-first full-stack renewable energy solutions provider. The company has set ambitious targets for FY31, aiming for 10 GW in annual renewable energy sales, a 15 GW order book, and 70 GW in assets under management, alongside securing a 40% market share in India's wind sector. Suzlon currently holds a solid 6+ GW ord
- 2026-10-08 [Stock Performance and Valuation Analysis; +0.2/-0.5]: Suzlon Energy's shares have experienced a significant decline of 29% over the last year, falling from 52-week highs. This correction has brought its Price-to-Earnings (PE) ratio to a more reasonable 16.9, although its Price-to-Book (P/B) ratio remains elevated at 5.6. Investors are advised to focus on fundamental aspects such as execution capabilities, margin performance, cash flow generation, and
- 2026-10-07 [Suzlon's Financial Performance & Share Outlook; +0.6/-0.3]: Suzlon Energy's share price has experienced a 25% year-to-date dip, partly attributed to margin pressure from Trump's tariffs. However, market experts anticipate a trend reversal, driven by expectations of strong Q2 FY27 results. Projections for Q2 FY27 include revenue of Rs.4,815 crore (up 24% YoY) and adjusted PAT of Rs.578 crore (up 3% YoY), suggesting improved margins. This follows Q1 FY27, wh
- 2026-10-07 [India's Wind Energy Sector Growth & Suzlon's Strategic Role; +0.9/-0.0]: Suzlon's co-founder projects India's wind power capacity to exceed 250 GW by 2035, significantly surpassing the current government target of 155 GW, driven by rising demand and supply readiness. This growth is expected to save approximately ~2 trillion in imports. India is on track to meet its 2030 target of 100 GW and is poised to become a global supply-chain hub for wind energy, with substantial
- 2026-09-25 [Suzlon Share Price Decline & Technical Analysis; +0.0/-0.8]: Suzlon's shares have experienced a significant decline, falling 30% in three months and showing consistent drops across shorter timeframes. Technical analysis indicates a prevailing downtrend, with strong resistance at Rs.61 and crucial support levels identified around Rs.39 and Rs.37-38. The stock is currently in a consolidation phase, with further downside pressure expected if it breaks below ke
- 2026-09-25 [Strategic Growth Initiatives & Market Opportunities; +0.9/-0.0]: Suzlon is strategically focusing on the largely untapped wind repowering market in India (30 GW potential) and Europe (50 GW), identified as a significant growth opportunity. The company also anticipates a shift in its order book composition, with approximately 50% coming from DevCo projects and an increasing share from EPC contracts and Firm and Dispatchable Renewable Energy (FDRE) projects, indi
- 2026-09-25 [Indian Renewable Energy Sector Challenges; +0.0/-0.2]: India's ambitious wind energy targets (100 GW by 2030) face significant hurdles, primarily the slow expansion of the power transmission network, which takes around five years compared to less than two years for wind/solar project development. Suzlon's Vice Chairman emphasizes the critical need to reduce grid development timelines to 12-18 months and ensure consistent renewable energy auctions to m
- 2026-09-25 [Competitive Landscape; +0.0/-0.0]: Suzlon's Vice Chairman, Girish Tanti, expressed no significant concern regarding increasing competition from Chinese Original Equipment Manufacturers (OEMs) in India. He views the Indian market as open to competition, believing that healthy rivalry fosters competitiveness among companies and helps reduce costs for customers.
- 2026-09-25 [Shareholding Pattern Overview; +0.0/-0.0]: As of the June 2026 quarter, promoters held an 11.71% stake in Suzlon Energy, while public shareholders owned 88.29%. Indian mutual funds held 6.47%, with Motilal Oswal Manufacturing Fund being a prominent shareholder at 2.88%.
- 2026-09-25 [Share Price Decline & Future Outlook; +0.0/-0.8]: Suzlon Energy Ltd.'s shares have experienced a significant decline, crashing 30% over a three-month period. The market is now questioning whether the stock will recover or face further downward pressure, with analysis focusing on technical support and resistance levels.
- 2026-09-24 [Extended Supply Agreement with Exel Composites; +0.9/-0.0]: Suzlon Energy Ltd. has extended its collaboration with Exel Composites' Indian joint venture, Kineco Exel Composites India (KECI), through a new multi-year supply agreement. This agreement is for the supply of pultruded carbon fiber planks, essential components for wind turbine blades, with a potential value exceeding EUR 100 million through March 2029. The products will be manufactured in India, 
- ... 4 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order book** (`order_book`, shared; infra / renewable_equipment): GW / MW order book; growth; customer mix. row in B: 6,009 MW (Q2 FY27, ok)
- **Execution** (`execution_mw`, shared; infra / renewable_equipment): MW delivered/commissioned vs guidance. row in B: 710 MW (Q2 FY27, ok)
- **Manufacturing capacity** (`manufacturing_capacity`, shared; infra / renewable_equipment): module/cell/wafer capacity and backward integration on schedule. row in B: 4.5 GW (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / renewable_equipment): vs guidance; module price pass-through. row in B: 15.0 % (Q2 FY27, ok)
- **Receivables and working capital** (`receivable_days`, shared; infra / renewable_equipment): debtor days; advances. row in B: 111 days (FY26A, definition_changed)
- **DC / C&I green-power orders** (`dc_green_power_orders`, shared; ai_dc / renewable_power_for_dc): named DC or C&I captive orders (MW). row in B:   (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

