# LODHA: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Lodha Developers Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/LODHA/`.

- **ai_dc** (SCNM_0027): universe; sub-sector **dc_platforms** (from universe.csv)
- **ai_dc candidate status: override.** ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/LODHA.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: LODHA
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/LODHA/ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json", kind: deck, period: "Q2 FY27 / H1 FY27 (FY26 comparatives)", doc_date: "2026-11 (day not in pack)"}
  - {path: "cycles/2026Q4/stocks/LODHA/concall/Q2FY27/OverallSummary_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/LODHA/concall/Q2FY27/Pos_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/LODHA/concall/Q2FY27/Neg_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/LODHA/concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-05}
business_type: realty_developer
template_fit: partly_fits
template_fit_reason: "DevCo (sells homes; pre-sales INR 205 bn in FY26) fits realty_developer. RentCo (data centre, warehousing, retail and office annuity) is a rent_owner part. LandCo land sales fit neither label. Split of 1H FY27 collections: DevCo 97 per cent, RentCo 3 per cent (d)."
template_fit_source: "deck p.5, p.11, p.31"
segments:
  - {name: "DevCo: residential development (MMR, Pune, Bengaluru; NCR pilot separate)", what_it_does: "builds and sells homes across luxury, premium and mid-income; FY26 pre-sales INR 205 bn", share: "~97% of 1H FY27 collections (d) 74.4 / 76.6", base: "1H FY27 collections", source: "deck p.11, p.5"}
  - {name: "DevCo NCR pilot (JDA, Gurugram)", what_it_does: "two JDA projects, GDV INR 33 bn, 1.1 msf; operations to start in FY27; dedicated NCR team and CEO appointed", share: "not_in_this_document", base: "n/a", source: "deck p.50"}
  - {name: "RentCo: data centre park (Navi Mumbai, 1 GW build-to-suit and land sales)", what_it_does: "~660 acre DC Park; land sold to data-centre operators and BTS power shell planned; no leased area yet", share: "0% of annualised rent (none leased, shown as dash)", base: "annualised rent as of 30 Sep 2026 (INR 3.2 bn)", source: "deck p.32, p.29, p.5"}
  - {name: "RentCo: retail and office (incl. One Lodha Place, Palava malls)", what_it_does: "leases high-street retail and select offices; 3.9 msf, 2.2 msf completed, 1.3 msf leased", share: "~59% of annualised rent (d) 1.9 / 3.2", base: "annualised rent as of 30 Sep 2026", source: "deck p.32, p.33"}
  - {name: "RentCo: warehousing and industrial (Palava)", what_it_does: "5.1 msf across 5 locations; 2.5 msf completed, 2.8 msf leased incl. 0.4 msf pre-leased in under-construction asset", share: "~41% of annualised rent (d) 1.3 / 3.2", base: "annualised rent as of 30 Sep 2026", source: "deck p.32, p.34"}
  - {name: "LandCo: Palava and Upper Thane land", what_it_does: "~3,700 acres of land held for DevCo (up to FY31) and DC Park; land sales to third parties", share: "not_in_this_document", base: "n/a", source: "deck p.5; concall Plan file (one land transaction ~INR 15 bn expected Q4)"}
  - {name: "Named entities with no described business (land-value chart labels): Lodha Morgan Stanley JV, Lodha GDIP", what_it_does: "names only", share: "not_in_this_document", base: "n/a", source: "deck p.30"}
company_leads_with:
  - {fact: "Bangalore sales about INR 2,300 cr in FY26 from about INR 700 cr the year before (about 3.3x, d +229%); 1H FY27 Bengaluru pre-sales INR 20.6 bn (Q2 INR 18.6 bn); FY27 Bangalore target above INR 3,000 cr", period: "FY26 vs FY25; 1H FY27", base: "Bangalore market", source: "concall: Pos_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json (Bangalore expansion bullet); deck p.14, p.13"}
  - {fact: "Data-centre land price: Digital Edge pays INR ~425 mn per acre (Jun-26), against ~210 mn per acre in CY25 (about 2x, d +102%); 132 of 365 Phase 1 acres sold as of 30 Sep 2026", period: "Jun-26; as of 30 Sep 2026", base: "not labelled", source: "deck p.30, p.29"}
  - {fact: "1H FY27 PAT up 63 per cent YoY to INR 23.9 bn (Q2 PAT up 28 per cent to INR 10.1 bn); company calls it the strongest first half on record, driven by price growth (5 to 7 per cent a year) running ahead of cost growth (about 4 per cent)", period: "1H FY27 vs 1H FY26", base: "not labelled on the P&L page", source: "deck p.21; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json (margin bullets); Pos_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json (record first half)"}
  - {fact: "Q2 collections flat YoY at INR 34.5 bn while Q2 pre-sales rose 10 per cent to INR 50.4 bn; 1H collections up 19 per cent to INR 76.5 bn", period: "Q2 FY27; 1H FY27", base: "not labelled", source: "deck p.10"}
  - {fact: "Q2 net debt rose INR 3.5 bn QoQ to INR 52.8 bn ((d) +7% on INR 49.3 bn) because the INR 3.7 bn dividend exceeded the INR 0.3 bn surplus left for capital providers after growth investment; net debt/equity 0.21x against a 0.5x ceiling", period: "Q2 FY27 / Sep-26", base: "not labelled", source: "deck p.10, p.11"}
  - {fact: "Annuity rent target: INR 30.0+ bn by FY32 against INR 3.2 bn annualised at Sep-26 (about 9x, d 30.0 / 3.2 = 9.4); data-centre part INR 20.0+ bn of this, with only INR 0.3 bn invested so far and INR 100-110 bn balance", period: "FY32 target; Sep-26 actual", base: "RentCo annuity portfolio", source: "deck p.32, p.31"}
  - {fact: "FY27 pre-sales guidance INR 240 bn, (d) +17% on FY26 pre-sales of INR 205 bn (240 / 205); 1H pre-sales INR 96.7 bn, i.e. 40.3 per cent of target (d) 96.7 / 240", period: "FY27", base: "DevCo per concall (deck p.10 gives the same figure without perimeter)", source: "deck p.10, p.6; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {fact: "NCR entry as pilot (new market, no % change): two JDA projects signed in Gurugram (GDV INR 33 bn, 1.1 msf), operations to start in FY27; NCR absorption cited at INR 1,355 bn", period: "FY27 start", base: "NCR", source: "deck p.50"}
kpis:
  - {id: presales, name_in_document: "Pre-sales", unit: "INR bn", disclosed: yes, where: "deck p.10, p.13, p.14", kind: own, latest: {value: 50.4, period: "Q2 FY27 (1H FY27: 96.7)", base: "not labelled on page", source: "deck p.10"}}
  - {id: collections, name_in_document: "Collections (total / DevCo)", unit: "INR bn", disclosed: yes, where: "deck p.10, p.11, p.13, p.14", kind: own, latest: {value: 34.5, period: "Q2 FY27 (1H FY27: 76.5)", base: "not labelled on page", source: "deck p.10; DevCo-only Q2 33.3 at deck p.11"}}
  - {id: revenue, name_in_document: "Revenue", unit: "INR bn", disclosed: yes, where: "deck p.20, p.21", kind: own, latest: {value: 44.7, period: "Q2 FY27 (1H FY27: 94.6)", base: "not labelled on P&L page", source: "deck p.21"}}
  - {id: adj_ebitda_margin, name_in_document: "Adj. EBITDA (%)", unit: "%", disclosed: yes, where: "deck p.20, p.21", kind: own, latest: {value: 36.2, period: "Q2 FY27 (1H FY27: 39.8)", base: "not labelled on P&L page", source: "deck p.21"}}
  - {id: pat, name_in_document: "PAT (adjusted for forex and exceptional items, per deck p.6 footnote)", unit: "INR bn", disclosed: yes, where: "deck p.9, p.20, p.21", kind: own, latest: {value: 10.1, period: "Q2 FY27 (1H FY27: 23.9)", base: "not labelled on P&L page", source: "deck p.21"}}
  - {id: pat_margin, name_in_document: "PAT (%)", unit: "%", disclosed: yes, where: "deck p.9, p.21", kind: own, latest: {value: 22.1, period: "Q2 FY27 (1H FY27: 24.6)", base: "base not stated; does not equal PAT / revenue", source: "deck p.21"}}
  - {id: net_debt, name_in_document: "Net debt / Net D/E", unit: "INR bn; x", disclosed: yes, where: "deck p.5, p.6, p.10, p.21", kind: own, latest: {value: 52.8, period: "Sep-26 (Net D/E 0.21x)", base: "not labelled; definition not stated", source: "deck p.10, p.21"}}
  - {id: annuity_income, name_in_document: "Annuity income (annualised exit rental)", unit: "INR bn", disclosed: yes, where: "deck p.10, p.32", kind: own, latest: {value: 3.2, period: "Sep-26 (annualised)", base: "RentCo", source: "deck p.10, p.32"}}
  - {id: dc_land_sold, name_in_document: "Phase 1 land sold (data-centre park)", unit: "acres", disclosed: yes, where: "deck p.29", kind: own, latest: {value: 132, period: "30 Sep 2026 (of 365 acres Phase 1)", base: "DC Park", source: "deck p.29"}}
  - {id: dc_land_price, name_in_document: "Latest DC land transaction price", unit: "INR mn per acre", disclosed: yes, where: "deck p.30", kind: own, latest: {value: 425, period: "Jun-26 (Digital Edge)", base: "DC Park land", source: "deck p.30"}}
  - {id: launches_gdv, name_in_document: "Launches (new projects and phases)", unit: "INR bn GDV", disclosed: yes, where: "deck p.15, p.16", kind: own, latest: {value: 40.8, period: "1H FY27 (7 projects, 3.5 msf)", base: "DevCo", source: "deck p.15"}}
  - {id: bd_gdv, name_in_document: "Business development additions (saleable area; GDV)", unit: "msf; INR bn", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 71, period: "1H FY27 (2.8 msf)", base: "DevCo", source: "deck p.17"}}
  - {id: residual_collections, name_in_document: "Residual collections from sold units", unit: "INR bn", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 258.3, period: "Sep-26", base: "DevCo and RentCo table", source: "deck p.18"}}
  - {id: price_growth, name_in_document: "Price growth (average, YTD)", unit: "%", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 4, period: "YTD FY27 (like-to-like)", base: "not labelled", source: "deck p.10"}}
  - {id: cost_of_debt, name_in_document: "Average cost of debt", unit: "%", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 7.8, period: "Sep-26 (steady)", base: "not labelled", source: "deck p.10"}}
  - {id: market_share_top6, name_in_document: "Market share, primary housing sales, top 6 cities", unit: "%", disclosed: yes, where: "deck p.25", kind: market, latest: {value: 3.5, period: "CY25 market base (INR 5,900 bn); FY26 pre-sales INR 205 bn", base: "top 6 cities", source: "deck p.25 (market data: Anarock CY2025)"}}
guidance:
  - {item: "FY27 pre-sales", status: given, value: "INR 240 bn", perimeter: "DevCo per concall Plan file; deck p.10 gives the figure without perimeter", source: "deck p.10; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "H2 FY27 DevCo pre-sales (Q3 and Q4 each)", status: given, value: "INR 60-70 bn per quarter", perimeter: "DevCo", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "H2 FY27 new launches", status: given, value: "about INR 200 bn (concall: 'almost INR 20,000 crores')", perimeter: "DevCo; concall states it as almost INR 20,000 cr", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "FY27 PAT growth", status: given, value: "beat 20% growth guidance; no number given", perimeter: "perimeter not stated", source: "deck p.9 (qualitative); concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json (20% growth)"}
  - {item: "FY27 operating cash flow", status: given, value: "about INR 85 bn", perimeter: "perimeter not stated", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "PAT FY31", status: given, value: "INR 85+ bn, about 20 per cent CAGR from INR 34 bn FY26", perimeter: "perimeter not stated (deck p.6 bar note: PAT adjusted for forex and exceptional items)", source: "deck p.7"}
  - {item: "Net debt", status: given, value: "DevCo debt-free in next 2-3 years; group net debt/equity ceiling below 0.5x", perimeter: "DevCo for debt-free; group for the 0.5x ceiling (not stated explicitly)", source: "deck p.5, p.7; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "Annuity rent", status: given, value: "INR 30.0+ bn by FY32; 10x annuity income in six years", perimeter: "RentCo annuity portfolio (data centre, warehousing, retail and office)", source: "deck p.31, p.32"}
  - {item: "Data centre BTS rent (1 GW)", status: given, value: "INR 20.0+ bn by FY32 (deck); INR 20-23 bn (concall, reiterated)", perimeter: "1 GW input power, DC Park, RentCo", source: "deck p.31; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "Data centre capacity and delivery", status: given, value: "1 GW input power signed by FY30; delivery by FY32; first BTS documents and construction in FY27, rent from FY29", perimeter: "DC Park, Navi Mumbai", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json; deck p.31"}
  - {item: "DC land sales cadence", status: given, value: "about INR 15 bn in Q4 FY27 (about INR 1,500 cr), then one transaction about every six months; next price materially above INR 425 mn per acre", perimeter: "DC Park land", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json; deck p.30"}
  - {item: "Bangalore", status: given, value: "pre-sales above INR 30 bn in FY27; 6 operating projects by end FY27", perimeter: "Bangalore", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "Palava and Extended Eastern suburbs", status: given, value: "significant Palava pre-sales uplift from CY27; robust Extended Eastern growth in CY27; no number given", perimeter: "Palava; Extended Eastern suburbs", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "Price and cost growth", status: given, value: "price growth 5-7 per cent a year vs cost about 4 per cent; 100-200 bp margin a year", perimeter: "development business", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {item: "Construction cost inflation impact on COGS", status: given, value: "below 2 per cent a year", perimeter: "portfolio (company's own cost index, Apr-22 to Jun-26)", source: "deck p.56"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [nav, presales_vs_guide]
  cross_check: [pb, net_debt_cr, ev_vs_presales]
  not_used: ["pe_ltm and pe_on_5y_avg_eps (revenue is booked on completion so earnings lag the business; one group P/E mixes homes, rent and data-centre land sales)", "ev_ebitda_ttm (inventory and land spend distort EBITDA; the group figure is not read as a multiple)"]
  reason: "A home developer (DevCo) with a rent arm (RentCo) and a data-centre park whose land sales and power-shell rent are a different business with its own large capex plan; value the parts separately, DevCo on NAV read with pre-sales against the FY guide."
  follows: "realty/residential_developers note section 4 (NAV and pre-sales) for DevCo; differs: adds sotp_parts for the DC Park, RentCo and LandCo, following ai_dc/dc_platforms note section 4 (DC arm on its own yardstick, no group P/E)"
  sotp_parts:
    - {part: "DevCo residential (MMR, Pune, Bengaluru; NCR pilot)", method: "nav of the development business from residual collections, unsold stock and land bank; read with pre-sales against the FY guide", input: "residual collections, unsold stock value and land bank (deck p.17, p.18); FY27 pre-sales guide (deck p.10)"}
    - {part: "DC Park land sales (Navi Mumbai)", method: "land value at the latest per-acre transaction price for the acres still to be sold; keep these acres out of the LandCo part", input: "132 of 365 Phase 1 acres sold; 143 acres to be sold; Digital Edge price (deck p.29, p.30)"}
    - {part: "DC Park 1 GW build-to-suit power shell (RentCo)", method: "DCF of BTS rent against the balance capex, or EV per contracted MW; no rent before FY29, no BTS tenant signed yet", input: "FY32 rent target, invested and balance capex (deck p.31, p.32); BTS documents expected this fiscal year (concall: Plan file)"}
    - {part: "RentCo retail, office and warehousing", method: "cap rate on annualised rent, with the balance investment deducted", input: "annualised rent, FY32 rent target and balance investment by asset type (deck p.32); cap rate not_in_profile"}
    - {part: "LandCo (Palava and Upper Thane land not needed by DevCo or the DC Park)", method: "land value per acre, or land sales as they occur", input: "about 3,700 acres in total (deck p.5); split between DevCo, DC Park and free land not_in_profile"}
  needs_input: ["nav: not computed by code and no company NAV in the deck; build from the DevCo items above", "presales_vs_guide: pre-sales and FY27 guide are in the profile (deck p.10), ratio not computed by code", "ev_vs_presales: ev_cr is computed but the ratio to pre-sales is not; share count not in profile", "net_debt_cr: code value is the 31-Mar-26 DB figure; deck gives Sep-26 and does not state its net debt definition (deck p.10, p.22)", "sotp: cap rate per part and DevCo versus RentCo debt split not in profile; manager to set cap rates", "sotp: LandCo acres free of DevCo and DC Park use not in profile, so acres can be double counted across parts", "net debt: use the deck headline, Rs 52.8 bn, over the DB Mar-26 figure; the deck's borrowings less cash (p.22) gives 68.6 bn, so the definition stays open (deck-number rule, 2026-12-13)"]
valuation_inputs:
  - {fact: "Net debt INR 52.8 bn and net debt/equity 0.21x at Sep-26; company says debt-free target for DevCo in 2-3 years", balance_sheet_date: "30 Sep 2026", base: "not labelled; definition not stated", source: "deck p.5, p.10, p.21"}
  - {fact: "Borrowings INR 103.9 bn, cash and bank balances INR 35.3 bn, other financial liabilities INR 135.2 bn, at Sep-26 (Mar-26: borrowings 98.8, cash 39.4)", balance_sheet_date: "30 Sep 2026", base: "not labelled", source: "deck p.22"}
  - {fact: "Networth INR 253.6 bn (Total equity incl. NCI 0.7); equity share capital INR 10.0 bn", balance_sheet_date: "30 Sep 2026", base: "not labelled", source: "deck p.21, p.22"}
  - {fact: "Share count, share price and market capitalisation are not in the pack", share_count: "not_in_this_document", source: "n/a"}
  - {fact: "FY26 PAT INR 34.3 bn; FY26 adj. EBITDA margin about 34 per cent; PAT margin about 20 per cent; RoE about 16 per cent", period: "FY26", base: "not labelled", source: "deck p.5, p.6"}
  - {fact: "1H FY27 PAT INR 23.9 bn; 1H FY27 adj. EBITDA INR 37.6 bn; 1H FY27 revenue INR 94.6 bn", period: "1H FY27", base: "not labelled", source: "deck p.21"}
  - {fact: "1H FY27 operating cash flow INR 27.6 bn; interest paid INR 3.1 bn; dividend paid INR 3.7 bn", period: "1H FY27", base: "not labelled", source: "deck p.11"}
  - {fact: "DC Park: ~660 acre land; Phase 1 3.5 GW on 365 acres; 132 acres sold; 143 acres to be monetised for about INR 90 bn over 3-4 years; 1 GW power shell on ~90 acres", period: "as of 30 Sep 2026", base: "DC Park", source: "deck p.5, p.29"}
  - {fact: "Acreage bridge (d): 365 Phase 1 = 132 sold + 143 to monetise + 90 power shell; 660 - 132 - 90 = 438, equal to the 438 acre DC figure in the land bank table; the deck does not state this bridge", period: "Sep-26", base: "DC Park", source: "deck p.29, p.18, p.5"}
  - {fact: "Monetisation arithmetic (d): 143 acres at the stated INR 600 mn per acre = INR 85.8 bn, against 'INR ~90 bn' stated; 90 / 143 = INR 629 mn per acre", period: "next 3-4 years", base: "DC Park", source: "deck p.29 (d)"}
  - {fact: "DC land value: Digital Edge INR ~425 mn per acre (Jun-26); CY25 ~210 mn; CY24 ~120 mn; CY21 26 mn; company's fair value estimate about INR 650 mn per acre over 18 months (concall)", period: "CY21 to Jun-26", base: "DC Park", source: "deck p.30; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {fact: "DC rent: BTS 1 GW rent INR 20-23 bn per year (concall reiterated); deck gives INR 20.0+ bn by FY32; DC balance investment INR 100-110 bn", period: "FY32 target", base: "1 GW DC campus", source: "deck p.31, p.32; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {fact: "Retail and office: 3.9 msf, 1.9 bn annualised rent (Sep-26), FY32 rent INR 6.0 bn, balance investment INR 11.9 bn; warehousing: 5.1 msf, 1.3 bn annualised rent, FY32 rent INR 4.0 bn, balance investment INR 6.2 bn", period: "Sep-26; FY32", base: "RentCo", source: "deck p.32"}
  - {fact: "Land bank ~600 msf (MMR ~600 msf per market table); ~3,700 acres Palava and Upper Thane; unsold GDV ~INR 2,000 bn excluding LandCo land", period: "Sep-26", base: "DevCo and LandCo", source: "deck p.5, p.17, p.18"}
  - {fact: "Residual collections from sold units INR 258.3 bn; completed unsold INR ~39 bn; ongoing unsold INR ~370 bn", period: "Sep-26", base: "DevCo", source: "deck p.18 (footnote)"}
  - {fact: "Broker target price: none in pack (no broker report given)", source: "n/a"}
break_signals:
  - {signal: "Q2 collections flat YoY at INR 34.5 bn while pre-sales rose 10 per cent; operating cash flow Q2 INR 8.8 bn against 1H INR 27.6 bn, so H2 must carry the year", source: "deck p.10, p.11; concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json (OCF ~INR 85 bn)"}
  - {signal: "Net debt up in Q2 (INR +3.5 bn QoQ to 52.8 bn); surplus for capital providers only INR 0.3 bn against dividend INR 3.7 bn", source: "deck p.10, p.11"}
  - {signal: "Net debt has risen since FY24 (FY24 30, FY25 40, FY26 54 bn)", source: "deck p.6"}
  - {signal: "Other financial liabilities up from INR 103.2 bn (Mar-26) to 135.2 bn (Sep-26); borrowings up from 98.8 to 103.9 bn; trade receivables up from 35.4 to 44.6 bn; nature of the rise not explained in the pack", source: "deck p.22"}
  - {signal: "Tangible assets up from INR 24.2 bn to 40.6 bn and investments from 14.5 bn to 25.1 bn in six months; the pack does not say what these are", source: "deck p.22"}
  - {signal: "Entry-level demand (INR 1-3 cr) faces rate headwind; NRI sales from Middle East (about 4-5 per cent of sales) affected by West Asia conflict", source: "concall: Neg_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
  - {signal: "Launch timing slip: one project moved from Q4 FY27 to Q1 FY28 (management says outlook unchanged)", source: "concall: Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.json"}
web_facts: []
flags: []
```

## B. KPI values for LODHA (`cycles/2026Q4/data/kpi/kpi_values.csv`, 51 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 4467 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 1488 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 33 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 122 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 185 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 83 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 1342 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 1014 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 10.14 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 43.45 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 9896 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 10711 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 4349.9 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 70.2917 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| presales |  | Q2 FY27 | 50.4 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | extract | ok | up 10% YoY; 1H FY27 pre-sales 96.7 (p.10, p.14); deck date printed only as month in the pack header |
| collections |  | Q2 FY27 | 34.5 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | extract | ok | total collections, flat YoY; DevCo 33.3 (p.11, p.13); 1H FY27 total 76.5 (p.10), DevCo 74.4 (p.14) |
| revenue |  | Q2 FY27 | 44.7 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.21 | 2026-11 | extract | ok | 1H FY27 94.6 |
| adj_ebitda_margin |  | Q2 FY27 | 36.2% |  |  |  | % | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.21 | 2026-11 | extract | ok | 1H FY27 39.8% |
| pat |  | Q2 FY27 | 10.1 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.21 | 2026-11 | extract | ok | PAT adjusted for forex and exceptional items (p.6 footnote); 1H FY27 23.9 |
| pat_margin |  | Q2 FY27 | 22.1% |  |  |  | % | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.21 | 2026-11 | extract | ok | PAT margin as printed; 1H FY27 24.6% |
| net_debt |  | Sep-26 | 52.8 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | extract | ok | Net D/E 0.21x as printed (p.10, p.21); definition of net debt not stated |
| annuity_income |  | Sep-26 | 3.2 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | extract | ok | annualised exit rental on Sept-26; FY26 annuity income INR 2.9 bn (p.5) |
| dc_land_sold |  | 30 Sep 2026 | 132 |  |  |  | acres | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.29 | 2026-11 | extract | ok | of 365 acres in Phase 1 of the DC park |
| dc_land_price |  | Jun-26 | 425 |  |  |  | INR mn per acre | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.30 | 2026-11 | extract | ok | latest transaction with Digital Edge, printed as INR ~425mn/acre |
| launches_gdv |  | 1H FY27 | 40.8 |  |  |  | INR bn GDV | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.15 | 2026-11 | extract | ok | 7 projects, 3.5 Mn sq ft in 1H FY27 (new projects and new phases) |
| bd_gdv |  | 1H FY27 | 2.8 |  |  |  | msf | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.17 | 2026-11 | extract | ok | saleable area added; est. GDV INR 71 bn on same page |
| residual_collections |  | Sep-26 | 258.3 |  |  |  | INR bn | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.18 | 2026-11 | extract | ok | DevCo total of residual collections from sold units |
| price_growth |  | YTD FY27 | 4% |  |  |  | % | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | extract | ok | average YTD price growth, like to like basis |
| cost_of_debt |  | Sep-26 | 7.8% |  |  |  | % | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | extract | ok | average cost of debt, steady |
| market_share_top6 |  | CY25 | 3.5% |  |  |  | % | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.25 | 2026-11 | extract | ok | printed as ~3.5% on p.25 (p.5 prints <3.5%); CY25 top-6 primary sales INR 5,900 bn; FY26 pre-sales INR 205 bn; source Anarock |
| dc_capacity_mw | yes | Q2 FY27 | 3.5 |  |  |  | GW | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.29 | 2026-11 | extract | ok | planned: Phase 1 of 3.5 GW out of 5 GW power; no operational MW printed; 1 GW BTS power shell planned (p.31) |
| dc_contracted_mw | yes | Q2 FY27 | 1+ |  |  |  | GW | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.5 | 2026-11 | extract | ok | AWS, STT and Digital Edge already developing 1+ GW as printed; customers named |
| dc_revenue_ebitda | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall; no DC segment revenue or EBITDA reported; rent is future guidance (G08, G09) |
| dc_capex_funding | yes | Q2 FY27 | 6 |  |  |  | US$ mn per MW | not stated | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.29 | 2026-11 | extract | ok | capex printed as ~US$ 6 mn/MW for turnkey shell; deck p.32 DC balance investment INR 100.0–110.0 bn, invested 0.3 bn; BTS largely self-funde |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_pre_sales | FY27 Guidance: INR 240 bn | FY27 | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.10 | 2026-11 | ok | Plan file: full-year pre-sales of around INR 24,000 crore |
| guidance_h2_fy27_devco_pre_sales_q3_and_q4_each | roughly INR 6,000 crore to INR 7,000 crore of development company pre-sales in both Q3 and Q4 | Q3 and Q4 FY27 | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | plus one DC land transaction of about INR 1,500 crore in Q4 |
| guidance_h2_fy27_new_launches | Almost INR 20,000 crores of new launches are planned for the second half | H2 FY27 | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | one or two launches may shift by a month or two |
| guidance_fy27_pat_growth | comfortably beat its profit guidance of 20% growth | FY27 | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | deck p.9 says expects to easily exceed PAT guidance for the FY; H1 PAT about INR 2,400 crore |
| guidance_fy27_operating_cash_flow | operating cash flow to reach roughly INR 85 billion for the full year | FY27 (full year) | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | 1H FY27 operating cash flow about INR 27 bn (Pos file) |
| guidance_pat_fy31 | PAT from INR 34 Bn in FY26 to INR 85+ Bn in FY31, roughly 20% CAGR | FY31 | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.7 | 2026-11 | ok | conservative leverage ceiling of 0.5x Net D/E |
| guidance_net_debt | net debt-free at the development company over the next 2 to 3 years | next 2 to 3 years | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | deck p.5 and p.7: net debt ceiling below 0.5x D/E; target debt free at DevCo level in next few years |
| guidance_annuity_rent | estimated FY32 annual rental income of INR 30.0+ bn (data centre 20.0+ bn; retail and office 6.0 bn; warehousing and industrial 4.0 bn) | FY32 | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.32 | 2026-11 | ok | annualised rent as of 30.9.2026 INR 3.2 bn (p.32) |
| guidance_data_centre_bts_rent_1_gw | BTS rental guidance of INR 20 billion to INR 23 billion for 1 GW | FY32 (deck); rent from FY29 (P | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | deck p.31: rental potential INR 20.0+ bn by FY32 for 1 GW BTS shell on ~90 acres |
| guidance_data_centre_capacity_and_delivery | reaffirmed its long-term goal of signing up 1 GW of input power by fiscal 2030 and delivering by fiscal 2032 | FY30 (signing); FY32 (delivery | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | first BTS box delivery and rental income beginning in fiscal 2029 (Plan) |
| guidance_dc_land_sales_cadence | at least one land transaction in Q4 worth about INR 15 billion, followed by one transaction every six months | Q4 FY27; then every six months | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | deck p.30 last transaction INR ~425mn per acre (Jun-26) |
| guidance_bangalore | Bangalore pre-sales to cross about INR 3,000 crores this year; six operating projects by the end of FY27 | current financial year (FY27) | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok |  |
| guidance_palava_and_extended_eastern_suburbs | calendar year 2027 to bring a significant uptick in Palava pre-sales due to infrastructure improvement | CY 2027 | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | Extended Eastern suburbs: robust growth in CY 2027 stated, no number given |
| guidance_price_and_cost_growth | price growth of about 5% to 7% annually versus cost growth of around 4% | annual | concall/Q2FY27/Plan_LODHA_Q2FY27_6aecc67abf0d3c9c424503d3.js | 2026-11-05 | ok | Pos file: can add roughly 100 to 200 basis points of margin each year |
| guidance_construction_cost_inflation_impact_on_co | This, in turn, implies impact on COGS of <2% p.a. for our portfolio | p.a. | ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json: p.56 | 2026-11 | ok | construction cost increase since 1 April 2022 at below 3% annualised |

**Profile may be stale** (fetch agent, 2026-11): NCR pilot: two projects signed through JDA in Gurgaon, GDV INR 33 bn and 1.1 msf, to start operations in FY27; dedicated NCR CEO appointed (source ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['nav', 'presales_vs_guide']; cross-check: ['pb', 'net_debt_cr', 'ev_vs_presales']; not used: ['pe_ltm and pe_on_5y_avg_eps (revenue is booked on completion so earnings lag the business; one group P/E mixes homes, rent and data-centre land sales)', 'ev_ebitda_ttm (inventory and land spend distort EBITDA; the group figure is not read as a multiple)']
- reason: A home developer (DevCo) with a rent arm (RentCo) and a data-centre park whose land sales and power-shell rent are a different business with its own large capex plan; value the parts separately, DevCo on NAV read with pre-sales against the FY guide.; follows: realty/residential_developers note section 4 (NAV and pre-sales) for DevCo; differs: adds sotp_parts for the DC Park, RentCo and LandCo, following ai_dc/dc_platforms note section 4 (DC arm on its own yardstick, no group P/E); needs input: ['nav: not computed by code and no company NAV in the deck; build from the DevCo items above', 'presales_vs_guide: pre-sales and FY27 guide are in the profile (deck p.10), ratio not computed by code', 'ev_vs_presales: ev_cr is computed but the ratio to pre-sales is not; share count not in profile', 'net_debt_cr: code value is the 31-Mar-26 DB figure; deck gives Sep-26 and does not state its net debt definition (deck p.10, p.22)', 'sotp: cap rate per part and DevCo versus RentCo debt split not in profile; manager to set cap rates', 'sotp: LandCo acres free of DevCo and DC Park use not in profile, so acres can be double counted across parts', "net debt: use the deck headline, Rs 52.8 bn, over the DB Mar-26 figure; the deck's borrowings less cash (p.22) gives 68.6 bn, so the definition stays open (deck-number rule, 2026-12-13)"]

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 129120.4 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 1114.8 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 10711.0 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 4575.5 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 130235.2 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 28.46 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 29.6835 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 60.11 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 21.4904 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.022 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 21.4904 (DB freeze 2026-12-04) |
| pb | 5.5449 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 129,120 cr; rank (trading universe) 86; GICS Real Estate Development; last results 2026-10-30.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 9,233 cr | 2,112 cr | 22.9 | 1,202 cr | 13.19 | 14.4 | 0.95 | 1,998 cr | 1,954 cr |
| 2023 | 9,470 cr | 796 cr | 8.4 | 487 cr | 13.03 | 3.9 | 0.72 | 2,761 cr | 2,671 cr |
| 2024 | 10,316 cr | 2,367 cr | 22.9 | 1,549 cr | 17.43 | 10.3 | 0.44 | 2,512 cr | 2,343 cr |
| 2025 | 13,780 cr | 3,716 cr | 27.0 | 2,764 cr | 28.56 | 14.7 | 0.35 | 1,703 cr | 1,228 cr |
| 2026 | 16,676 cr | 4,576 cr | 27.4 | 3,428 cr | 35.25 | 15.8 | 0.42 | 960 cr | 710 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 4,350 cr; 1y / 3y TTM NI CAGR 30.647 / 41.688; quality comment: valid data
- Net debt Rs 1,115 cr at 31-Mar-26 (total debt 9,896 - cash 8,781, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 10,711 cr at 30-Sep-26; gross debt FY21 18,167, FY22 11,537, FY23 9,060, FY24 7,698, FY25 7,094, FY26 9,896. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.54; P/E 29.7; fwd P/E 1y / 2y 28.4 / 23.3
- Estimates: FY1 revenue growth 19.022; FY1 / FY2 EPS growth 4.659 / 27.867
- Price: close 1,291.80; change 1m / 3m / 6m / 1y 24.6% / 8.2% / 46.9% / 12.5%; distance from 52-week high -4.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 70.29% (-0.02 pp), MF 0.73% (-1.15 pp), FII 25.33% (1.68 pp), pledged n/a%
- Street: 18 recommendations, buy ratio 0.888888888888889 (3m ago 0.894736842105263)
- Quant percentiles: quality 46.5492, STG 79.393, LTG 75.3343, value 30.0587, RS 1y 62.6562, momentum 70.9199; bottom-quintile: none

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0546 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.2008 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 0.7319 | >= 2.5 |
| default probability (SDP) | 0.0578 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment: mf_shareholding_top100 [cutoff: 2.5, got: 0.7319],     . All checks failing (incl. soft): mf_shareholding_top100 [cutoff: 2.5, got: 0.7319],       .
Liquidity: avg Rs 183.2374 cr/day; % days 100; one-mil % 0.0546; max 0.2008.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/LODHA/quarterly.csv` <- https://www.screener.in/company/LODHA/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2626.0 | 50.0 | 704.0 | 27.0 | 59.0 | 560.0 | 423.0 | 4.25 |
| Dec 2024 | 4083.0 | 39.0 | 1306.0 | 32.0 | 64.0 | 1158.0 | 945.0 | 9.47 |
| Mar 2025 | 4224.0 | 5.0 | 1220.0 | 29.0 | 196.0 | 1186.0 | 923.0 | 9.24 |
| Jun 2025 | 3492.0 | 23.0 | 984.0 | 28.0 | 133.0 | 904.0 | 675.0 | 6.76 |
| Sep 2025 | 3798.0 | 45.0 | 1108.0 | 29.0 | 80.0 | 961.0 | 790.0 | 7.9 |
| Dec 2025 | 4672.0 | 14.0 | 1415.0 | 30.0 | 110.0 | 1243.0 | 958.0 | 9.58 |
| Mar 2026 | 4714.0 | 12.0 | 1413.0 | 30.0 | 129.0 | 1264.0 | 1008.0 | 10.09 |
| Jun 2026 | 4997.0 | 43.0 | 1922.0 | 38.0 | 102.0 | 1776.0 | 1373.0 | 13.73 |
| Sep 2026 | 4467.0 | 18.0 | 1488.0 | 33.0 | 122.0 | 1342.0 | 1014.0 | 10.14 |

## 3. Return since the last rebalance

- ai_dc: 12.0% (2026-09-17 -> 2026-12-03); vs benchmark 5.9 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/LODHA/Q2FY27/`)

Call: 2026-11-05; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88458.pdf

**Summary**

Management said the first half delivered the strongest performance in the company’s history, with profit after tax around INR 2,400 crores and results already ahead of the full-year profit growth plan, while pre-sales and revenue also set records. The tone was confident but disciplined: leadership emphasized that underlying profitability is improving, balance sheet leverage remains conservative at about INR 52 billion of net debt, and the path to being net debt-free at the development company over the next 2 to 3 years remains intact. They highlighted a broad sales pipeline supported by first-half pre-sales at 40.3% of the annual target, nearly INR 20,000 crores of second-half launches, and strength in Bangalore, where sales have climbed sharply and pre-sales are expected to cross about INR 3,000 crores this year. Management also described the data center platform as a strategically important asset and noted upcoming BTS documentation and land transactions. Near term, they expect full-year pre-sales of about INR 24,000 crores and said full-year profit growth should exceed the earlier 20% guidance.

**Positives**

- **Record First-Half Performance and Strong Profit Momentum**: The company delivered its strongest first half on record, with profit after tax, revenue and pre-sales all reaching historical highs. PAT rose 63% to INR 2,386 crores, revenue increased 30% to INR 9,460 crores, and pre-sales reached INR 96 billion, up 7%, while net debt was moderately reduced to about INR 52 billion, or roughly 0.2x equity. Management said first-half execution was in line with plan and expects the business to comfortably beat full-year profit guidance, supported by a stronger second-half pipeline and improving underlying profitability.
- **Strong Sales Pipeline and Launch Execution**: The company has a robust second-half launch and pre-sales pipeline that should support full-year growth. Management guided to roughly INR 6,000 crore to INR 7,000 crore of development company pre-sales in both Q3 and Q4, plus an expected INR 1,500 crore data center land transaction in Q4, implying full-year pre-sales of around INR 24,000 crores. Execution has also been strong at the project level, including a successful Bangalore launch that generated over INR 1,800 crores in Q2, and the company sees nearly INR 20,000 crores of additional launches in the second half as broad-based and geographically diversified.
- **Balance Sheet Improvement and Cash Generation**: The company is showing continued balance sheet discipline alongside growth, with net debt moderately reduced to about INR 52 billion and collections remaining strong. First-half collections were about INR 76 billion, up 19% year on year, and operating cash flow reached about INR 27 billion, with management guiding to roughly INR 85 billion for the full year as second-half cash generation steps up. This supports the view that the business is improving both profitability and financial flexibility at the same time.
- **Underlying Margin Expansion and Return on Equity Upside**: Management believes profitability is improving structurally rather than from one-off factors, with margin gains driven by disciplined pricing, cost control, operational leverage and better supply-chain value capture. The company expects price growth of about 5% to 7% annually versus cost growth of around 4%, which it said can add roughly 100 to 200 basis points of margin each year. This improving earnings quality is expected to support further return on equity expansion and may also feed into stronger future guidance.
- **Premium Housing Demand Strength in Bangalore and Mumbai**: Demand remains strong in premium and luxury housing, especially in Bangalore and Central Mumbai, where branded developers are benefiting from a clear flight to quality. In Bangalore, the market reached over INR 1 lakh crores in FY26, premium homes above INR 2 crores now account for about half of demand, and FY27 first-half absorption reached about INR 52,500 crores with average prices up 6%. In Central Mumbai and South-Central Mumbai, management continues to see healthy luxury demand with buyers prioritizing brand credibility and location, supporting the company’s high-value launch pipeline.
- **Bangalore Expansion and Project Momentum**: Bangalore has become a major growth market for the company, with operations expanding from two projects in FY25 to four in FY26 and expected to reach six by the end of FY27. Sales rose to about INR 2,300 crores from roughly INR 700 crores in the prior year, and management expects Bangalore pre-sales to cross about INR 3,000 crores this year. The success of Lodha Beaumont Estate, which generated more than INR 1,500 crores in its first three months, reinforces the company’s premium positioning and suggests the city platform has moved from brand-building into scale-up mode.
- **Connectivity and Infrastructure Catalysts for Palava and Eastern Suburbs**: Major infrastructure improvements are expected to materially improve demand and pricing in Palava and the extended Eastern suburbs. The Mulund-Airoli-Palava freeway is nearing opening and should improve accessibility within weeks, while the longer-term bullet train project is viewed as an additional catalyst. Management expects these connectivity upgrades to support a significant uplift in Palava pre-sales from calendar year 2027 and to drive robust sales growth in the Extended Eastern suburbs versus fiscal 2026 and the first half of fiscal 2027.
- **Data Center Platform Gaining Scale and Visibility**: The data center business is emerging as a meaningful new growth platform with strong demand traction and a clear execution roadmap. Management said demand is building for both land and BTS boxes, with existing tenants and outside corporates showing strong interest, and three marquee tenants already building on site. The company expects definitive BTS documents and construction to be completed this fiscal year, with delivery and rental income beginning in fiscal 2029, while long-term targets of 1 GW input power by FY30 and delivery by FY32 remain intact and potentially conservative.
- **Recurring Monetization Opportunity from Data Center Land and BTS**: The company sees its data center campus as capable of generating recurring, predictable monetization through both land sales and BTS rentals. Management expects at least one land transaction in Q4 and then roughly one every six months, with the next transaction likely priced materially above the prior deal. It also reiterated BTS rental guidance of INR 20 billion to INR 23 billion for 1 GW, while noting that the current annual estimate of about INR 20 billion is conservative and likely to rise as the platform scales.
- **Sustainability-Led Data Center Design**: The company is positioning its data center strategy around strong environmental sustainability credentials. The facilities are designed to use almost entirely recycled wastewater, minimizing fresh water consumption, and at least 51% of power is expected to come from renewable sources, with management expecting the renewable share to increase over time as India’s renewable generation and storage capacity expands. This supports a differentiated operating model that may enhance stakeholder acceptance and long-term strategic value.
- **Brand Strength, Market Trust and External Recognition**: The company continues to benefit from a strong brand and external validation that support customer confidence and pricing power. Management emphasized that Q2 profitability reflected the strength of the core development business even without land sales, and described the market as increasingly favoring large, organized, branded developers. Separately, Newsweek again named the company among the world’s 1,000 most trustworthy companies, making it the only Indian real estate company on the list for the second consecutive year, reinforcing its credibility and reputation.
- **Constructive Demand Backdrop and Resilient Outlook**: Management remains constructive on demand across multiple segments despite macro noise such as interest rates and geopolitical tensions. It said rising rates should not materially affect demand in most of its portfolio, that the Middle East conflict has had only limited direct impact, and that a stabilizing external environment could even support Indian growth through lower oil prices and a stronger rupee. The company also sees the broader housing market as supported by supply shortages in quality inventory and by resilient demand from higher-income buyers.

**Negatives**

- **Interest Rate Sensitivity in Entry-Level Housing**: The company faces a clear demand headwind from higher interest rates, which management expects to affect the entry-level housing market most materially, especially homes in the INR 1 crore to INR 3 crore range. This is a negative risk because that segment is where the company sees meaningful exposure, while the below-INR 1 crore category is not a major part of its portfolio. The impact is expected to be a drag on demand rather than a one-off issue, although management believes it may be partly offset by other positives.
- **Limited Demand Impact from West Asia Conflict on NRI Sales**: The ongoing West Asia conflict has already caused a visible, though limited, adverse effect on demand, concentrated in NRI sales from the Middle East. These sales account for only about 4% to 5% of total sales and are mostly in the INR 1 crore to INR 3 crore entry-level bracket, indicating that the disruption is narrow but real. Management did not report broader footfall weakness, so the negative impact appears confined to this specific customer cohort rather than the wider business.

**Plans / guidance**

- Management expects second-half pre-sales to be driven by roughly INR 6,000 crore to INR 7,000 crore of development company pre-sales in both Q3 and Q4, plus one data center land transaction of about INR 1,500 crore in Q4, taking full-year pre-sales to around INR 24,000 crore.
- The company expects to comfortably beat its profit guidance of 20% growth, implying profit of just over INR 4,000 crore, supported by already having reached about INR 2,400 crore in the first half.
- Underlying profitability is expected to keep improving over the medium term, which management believes will support further return on equity expansion.
- H1 pre-sales were reported at 40.3% of the full-year target, with the second half expected to be driven by roughly INR 6,000-INR 7,000 crores of development company pre-sales in each of Q3 and Q4 plus an INR 1,500 crores data center land transaction in Q4, supporting full-year pre-sales of about INR 24,000 crores.
- Management expects to comfortably exceed its profit guidance of 20% growth, noting that H1 profit had already reached about INR 2,400 crores versus guidance that would have implied just over INR 4,000 crores for the full year.
- Underlying business profitability is expected to improve over the medium term, with management forecasting further ROE expansion and the DevCo becoming net debt-free over the next 2 to 3 years, consistent with prior guidance.
- The company expects market momentum to continue through the year despite rising interest rates, and says moderate additional rate increases should not materially affect demand in its target segments.
- Almost INR 20,000 crores of new launches are planned for the second half, with management noting that while one or two launches may shift by a month or two, the overall pipeline is broad and geographically diversified and should support full-year guidance.
- Infrastructure improvements around Palava, including the nearly completed Mulund-Airoli-Palava freeway and the planned bullet train, are expected to improve accessibility and drive a significant uplift in Palava pre-sales over time.
- Management expects calendar year 2027 to bring a significant uptick in Palava pre-sales due to infrastructure improvement, with the 2029 bullet train seen as an additional step toward making Palava a primary suburb.
- Operating cash flow is expected to accelerate materially in the second half and reach roughly INR 85 billion for the full year, versus the usual seasonal pattern in collections.
- The first BTS box is expected to move to definitive documentation and construction this fiscal year, with delivery to the end tenant and rental earnings beginning in fiscal 2029.
- Land sales are expected to follow a continuous and predictable cadence of about one transaction every six months, which management said should support cash flow and improve profitability.
- A stabilization in the Middle East is expected to support Indian growth, with lower oil prices potentially aiding the rupee and domestic economic conditions.
- Management believes AI will be positive for Indian jobs and, by extension, residential housing demand, citing the high need for technology, execution, and implementation support.
- Management expects strong job creation, continued investor confidence in the startup ecosystem and infrastructure projects such as the North Bangalore Metro line and Satellite Town Ring Road to act as catalysts for continued residential growth.
- The company launched one project in the second quarter and expects to launch another in the second half of the year, taking Bangalore to six operating projects by the end of FY27.
- Management expects Bangalore pre-sales to cross about INR 3,000 crores in the current financial year, indicating continued momentum in the market.
- The company says it will continue evaluating land parcels that fit its premium luxury criteria to build a healthy Bangalore pipeline, with North-east and South-east Bangalore corridors remaining priority areas and additional opportunities being explored closer to the city.
- Management stated a long-term ambition to become a meaningful player in Bangalore and achieve a mid-teen market share.

**Delivered this quarter (executed actions)**

- Management reported the strongest first half in company history, with profit after tax of INR 2,386 crores up 63%, revenue of INR 9,460 crores up 30%, and pre-sales of INR 96 billion up 7%, while net debt was moderately reduced to about INR 52 billion, or roughly 0.2x equity.
- H1 pre-sales reached about 40.3% of the full-year target, consistent with management’s prior expectation of 40%–42% in the first half.
- A major Bangalore Q2 launch drove second-quarter pre-sales above INR 1,800 crores, helping deliver INR 96 billion of first-half sales despite only about INR 4,000 crores of GDV from new launches in H1.
- First-half collections were about INR 76 billion, up 19% year on year, and operating cash flow was about INR 27 billion; Q2 collections were about INR 35 billion after normalization following a stronger Q1 that included a land transaction.
- The second half began strongly, with October festive-season demand described as robust.
- The company began pre-sales at its first Gurugram NCR project, and management described the initial response as constructive.
- The Mulund-Airoli-Palava Freeway was clinically complete and expected to open within weeks, improving connectivity between Palava, Airoli, and Mulund and supporting future demand in the area.
- Q2 EBITDA and PAT were described as a true reflection of the core development business because there were no land sales in the quarter, underscoring underlying profitability and brand strength.
- Newsweek again named Lodha among the world’s 1,000 most trustworthy companies, making it the only Indian real estate company on the list for the second consecutive year.
- The Lodha Foundation’s Mathematical Sciences Institute hosted 55 researchers during the quarter, with more than 90 researchers from 15 countries expected in the coming semester.
- A six-student team from the Lodha Genius Program placed second at Eking 2026 in Switzerland.
- FY27 first-half Bangalore market absorption reached about INR 52,500 crores, up 10% year over year, while average prices increased about 6% versus H1 FY26.
- Bangalore office absorption reached nearly 17 million square feet in calendar year 2025 and 8.3 million square feet in the first half of the current calendar year, reflecting record demand and strong GCC-led activity.
- The company completed its initial Bangalore entry phase by launching Lodha Mirabelle and building brand recognition, local organization capability, and a differentiated premium offering.
- Bangalore operations expanded from two projects in FY25 to four operating projects in FY26, with sales increasing to about INR 2,300 crores from roughly INR 700 crores in the prior year.
- Lodha Beaumont Estate generated sales of over INR 1,500 crores in its first three months after launch, with large-format premium homes priced above INR 3 crores and some units reaching INR 13–14 crores.
- Beaumont Estate’s premium garden-estate design, open spaces, landscaping, high-quality amenities, and large signature clubhouse resonated strongly with customers, supported by a high-touch customer journey including consultative selling and hospitality-led engagement.
- Management said Beaumont Estate reinforced confidence in Lodha’s premium positioning in Bangalore, with demand spanning ticket sizes and extending to the upper end of the project.
- The newly launched NCR festive-season project received an encouraging initial response, although management said it was still at an early stage.
- The company increased data center power availability to 5 GW based on approvals from the relevant authorities and the existing transmission ecosystem around the site, without requiring a significant network upgrade.
- ... more in `stocks/LODHA/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described the quarter as its strongest yet, with revenue rising 43% year on year to INR 50 billion, adjusted EBITDA up 79% to INR 21.5 billion, and PAT more than doubling to INR 13.7 billion as margins expanded sharply. Alongside the profitability step-up, management emphasised healthy cash generation and balance-sheet discipline: collections increased 46%, operating cash flow reached INR 18.9 billion, and net debt fell to below INR 50 billion, underscoring the message that growth is being funded through operations. At the same time, residential pre-sales were temporarily muted because the company deliberately held back launches, removing about one-third of normal contribution, though management said launch timing delayed by Middle East geopolitical conditions should resume from Q2. The sales mix remained tilted toward premium and luxury housing, while land monetisation was framed as a recurring earnings driver, including about INR 1,200 crore of land sales and roughly INR 600 crore of PAT contribution. Management reiterated FY27 PAT guidance of about INR 41 billion and FY27 pre-sales guidance of INR 240 billion, with sales expected to be weighted more heavily to the second half.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.8** (previous 8.0 at 2026-09-07); NA: nps, nns; caps: Excluded from composite (NA — source absent): NPS, NNS — qs_weighted averaged over 4 of 6 dimensions; sector label: Real estate / property development

**MGS (management narrative): 8** (previous 8)
- Management stated full-year profit growth should exceed the earlier 20% guidance, backed by record H1 delivery
- H1 PAT of INR 2,386 crores (+63% YoY) and revenue of INR 9,460 crores (+30% YoY) — strongest first half in company history
- Guided to FY pre-sales of ~INR 24,000 crores with visibility: ~INR 6,000–7,000 crores DevCo pre-sales in both Q3 and Q4 plus ~INR 1,500 crores data center land deal in Q4
- Nearly INR 20,000 crores of second-half launches with broad, geographically diversified pipeline; H1 pre-sales at 40.3% of annual target consistent with plan
- Bangalore scaling evidenced by a Q2 launch exceeding INR 1,800 crores and expected FY pre-sales >INR 3,000 crores
- Balance sheet and cash momentum support growth: net debt ~INR 52 billion (~0.2x equity), H1 collections ~INR 76 billion (+19% YoY), H1 operating cash flow ~INR 27 billion; FY OCF guided to ~INR 85 billion
- Data center platform gaining traction: power availability increased to 5 GW; three marquee tenants (AWS, STT, Digital Edge) building on site; land monetization expected every six months

**RSS (risks from the call): 8** (previous 8)
- Management flagged higher interest rates as a demand headwind in the INR 1–3 crore entry-level segment, where the company has exposure
- West Asia conflict causing visible but limited impact on NRI sales from the Middle East (about 4%–5% of total sales), with no broader footfall weakness reported
- Mitigation framing: rising rates not expected to materially affect demand in most target segments; premium/luxury demand in Mumbai and Bangalore remains robust
- Pipeline diversification across geographies and ticket sizes, with strong Bangalore momentum and broad H2 launch slate
- Conservative leverage and liquidity provide cushion: net debt ~INR 52 billion (~0.2x equity); strong collections and operating cash flow trajectory
- No legal, regulatory, governance, or enforcement issues acknowledged on the call

**BOS (brokers' opinion): 8** (previous 8)
- ICICI Securities rates Buy with target price Rs. 1,388 vs CMP Rs. 1,037 (+34% implied upside)
- Mirae Asset Sharekhan sets target price Rs. 1,400 vs CMP Rs. 1,001, anchoring upside to launch pipeline and data-centre platform
- Named, time-bound catalysts: planned Q4 data-centre land sale and first DC BTS agreement targeted for near-term completion
- Specific asset/capacity: monetisation of ~660-acre shovel-ready DC land at Palava; land sales in DC Park funding BTS construction and annuity ramp
- Cross-broker corroboration on the same thesis: both reports highlight H2FY27 launch pipeline, multi-city expansion (MMR/Pune/Bengaluru; planned Delhi NCR launches), and growth in annuity income from data-centre assets as primary value drivers

**BRS (brokers' risks): 7** (previous 8)
- Execution dependence flagged: H2 launch pipeline and timely land-sale/data-centre deal closures are critical (Mirae) — slippage risks the thesis
- Cash-flow sensitivity: H1 collections imply a sharp H2 step-up to meet FY27 operating cash flow guidance (~Rs. 8,500 crore); any miss would pressure cash flow and leverage metrics (Mirae page theme)
- Market/macro risks: potential slowdown in Mumbai/MMR and Pune demand; higher interest rates could dampen demand (both brokers)
- Regulatory/operational risks: construction risk from MMR air-quality rules (potential brief disruptions) and approval delays (ICICI) could impact timelines
- Broker sentiment remains aligned (ICICI Buy; no governance/legal flags), indicating risks are operational/manageable rather than structural or credibility-related

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/LODHA/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-11-02** (Q2FY27): Buy; TP 1388 (previous None); CMP 1037  [`Main_LODHA_Q2FY27_0b51ef853fca31035217dfae.json`]

Thesis: Lodha has a healthy near-term launch pipeline and steady sales bookings which should support revenue growth as new projects convert; this is driven by scheduled project launches and targeted GDV across key cities. The company is focusing on monetising large data-centre land holdings and growing annuity income, which should improve cash flow conversion and reduce reliance on fresh land spending. Combined, these factors underpin a constructive outlook on margins and free cash flow, assuming project execution and land-sales progress as planned.

Catalysts: H2FY27 launch pipeline driving sales bookings; Monetisation of ~660-acre shovel-ready DC land at Palava; Planned launches in Delhi NCR; Land sales in DC Park funding BTS construction; Growth in annuity income from data-centre assets

Risks: Slowdown in Mumbai market demand; Approval delays

**Mirae Asset Sharekhan, 2026-11-03** (Q2FY27): None; TP 1400 (previous None); CMP 1001  [`Main_LODHA_Q2FY27_b0ed79dc15ee695a7b7a120e.json`]

Thesis: Lodha's near-term thesis rests on a strong launch pipeline and land monetisation which the analyst expects will support improving margins and cash flow; management is also progressing a data-centre strategy intended to create recurring rental income. The company reported robust pre-sales and steady collections, and management expects further DevCo pre-sales plus a large data-centre land sale in the coming quarters, underpinning the revised price target of Rs. 1,400. Geographic expansion in MMR, Pune and Bengaluru and a targeted rollout of new-city projects provide multi-city growth visibility while recurring land monetisation and data-centre rentals are expected to add long-term value. The call is therefore a bet on timely H2 execution of launches and the successful monetisation and leasing of the data-centre platform.

Catalysts: Planned data-centre land sale in Q4 and progress on the Palava data-centre platform; First data-centre BTS agreement targeted for near-term completion and subsequent rental income; H2 launch pipeline and FY27 launch plan execution; Bengaluru pre-sales momentum and Beaumont sales performance; High-per-acre Q4 land sale expectations that would boost monetisation

Risks: Slowdown in real estate demand, especially in MMR and Pune; Unfavourable macroeconomic indicators (e.g., a rise in interest rates) that can dampen demand; Construction risk relating to MMR air-quality rules and potential brief disruptions; Execution risk on H2 launch pipeline which the guidance depends upon; Dependence on timely land-sale and data-centre deal closures to realise expected cash and rental flows

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 1430; Mirae Asset Sharekhan: Buy TP 1465

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/LODHA/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json` (57 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=6d6846d1-49cf-47b2-a783-a2bc5e622b8d.pdf). Check the deck type on the cover before citing it as results.
- p5 [strategic_overview]: Lodha's FY26 profitability (Adj. EBITDA margin of ~34% and PAT of INR 34.3bn) together with strong pre-sales (INR 205 bn) has generated cash flow that supports a low‑leverage balance sheet and underpins management's medium‑term 20% PAT CAGR target. That cash‑first profile is evident in conservative leverage (Net debt at INR 52.8bn, 0.21x Equity as on Sept‑26 and a stated net‑debt ceiling of <0.5x D/E), and the stated aim to make DevCo debt‑free in the next few years materially lowers execution risk as the group scales. Meanwhile, RentCo's annuity push (FY26 annuity INR 2.9bn and a ~660 acre DC
  - table 'FY26 highlights' (): FY26 highlights :: Adj. EBITDA margin of ~34%; PAT Margin ~20%; PAT at INR 34.3bn, >6x over FY21-26; RoE at ~16%
  - table 'Brand & Operational Excellence' (): Brand & Operational Excellence :: Strong brand – especially on lifestyle and trust; Only large RE company acting as General Contractor, enabled by strong internal engineering and design capabilities; Industry leading ESG practices & ratings
- p6 [financial_data]: The company’s pre-sales trajectory materially outpaced balance-sheet deleveraging, with pre-sales rising from INR 60bn in FY21 to INR 205bn in FY26 (~28% CAGR) while PAT expanded more than six-fold (INR 5bn to INR 34bn), indicating strong operating leverage as scale increased. That operating leverage is consistent with profitability rising faster than top-line growth proportionally, implying improved margin conversion of revenue into PAT during the period. Net debt has fallen sharply overall (INR 160bn to INR 54bn) and Net D/E improved from 3.5x to 0.2x, although net debt bottomed at INR 30bn 
- p7 [financial_data]: The company targets PAT growth from INR 34 Bn in FY26 to 85+ Bn in FY31, implying roughly a ~20% PAT CAGR and significant earnings acceleration over the period. That growth ambition, paired with a stated conservative leverage ceiling of <= 0.5x Net D/E, indicates management expects the PAT ramp to be achieved with limited incremental net debt and lower balance-sheet risk. The FY31 figure is presented as "85+", suggesting upside potential or a range rather than a hardpoint, making outcomes sensitive to execution against this trajectory.
- p9 [financial_data]: Lodha's margin expansion materially outpaced revenue growth in Q2FY27: revenue was INR 44.7 bn (+18% YoY) while PAT increased to INR 10.1 bn (+28% YoY), lifting PAT margin to 22.1% from 20.4% and signaling operating leverage. Over 1HFY27 revenue of INR 94.6 bn (+30% YoY) accompanied a 63% jump in PAT to INR 23.9 bn (PAT margin 24.6% vs 19.5% prior), implying faster profit growth than top-line expansion likely from fixed-cost absorption and mix/pricing gains and underpinning management's view that FY PAT guidance will be easily exceeded. External brand and research credentials (Newsweek recogni
  - table 'Revenue' (INR bn): Detail :: INR 44.7 bn ( [32m[0m 18% YoY) in Q2FY27; INR 94.6 bn ( [32m[0m 30% YoY) in 1HFY27
  - table 'PAT' (INR bn): Detail :: INR 10.1 bn ( [32m[0m 28% YoY); PAT margin at 22.1% vs 20.4% in Q2FY27; INR 23.9 bn ( [32m[0m 63% YoY); PAT margin at 24.6% vs 19.5% in 1HFY27
- p10 [financial_data]: The companys Q2 indicators show INR 50.4 bn in pre-sales (10% YoY) while collections were only INR 34.5 bn (Flat YoY), highlighting a growing gap between new bookings and cash realization that is also evident in 1HFY27 (pre-sales INR 96.7 bn vs collections INR 76.5 bn). YTD price growth of c.4% provides modest topline support and annuity income of INR 3.2 bn adds some recurring cash, but the collections shortfall relative to sales suggests working capital will remain important even with FY27 guidance for pre-sales at INR 240 bn. Net debt of INR 52.8 bn (net debt/equity 0.21x) and an average c
  - table 'Pre-sales' (INR bn): Details :: INR 50.4 bn (10% YoY); INR 96.7 bn in 1HFY27 (7% YoY); FY27 Guidance: INR 240 bn
  - table 'Collections' (INR bn): Details :: INR 34.5 bn (Flat YoY); INR 76.5 bn in 1HFY27 (19% YoY)
- p11 [financial_data]: The company's cashflow profile shows operating cashflow of INR 8.8bn in Q2FY27, where net collections (INR 31.1bn) less operating expenses (INR 22.4bn) produced limited operating leverage. After interest (INR 1.7bn) the surplus for growth and capital providers was INR 7.1bn, but near-term deployment (INR 5.6bn to DevCo and INR 1.2bn to RentCo) consumed almost all of that surplus leaving just INR 0.3bn for capital providers. Because dividends to equity providers (INR 3.7bn) exceed the surplus, net debt moved against the company in the quarter (shown as (3.4)bn), indicating financing was used to
  - table 'Cashflow' (INR Bn): Particulars | Q2FY27 | 1H FY27 :: Total Collections | 34.5 | 76.6; Collections from 'DevCo' | 33.3 | 74.4; Income from 'RentCo' | 1.2 | 2.2; Net Collections1 | 31.1 | 69.9; Operating Expenses | 22.4 | 42.2; Const Expense | 13.2 | 26.5; SG&A | 5.8 | 10.9; Taxes | 3.3 | 4.9
- p13 [financial_data]: The company's market portfolio is led by MMR, which posted the highest pre-sales (INR 24.9bn) and also the largest collections (INR 22.6bn) and construction spend (INR 9.3bn), signaling MMR as the primary sales and capex focus this quarter. Bengaluru recorded strong pre-sales (INR 18.6bn) with a high average selling price (INR 12,997 psf) but comparatively low construction spend (INR 1.4bn), implying a less capex-intensive or more advanced delivery profile versus MMR; Pune and Extended Eastern Suburbs contributed modestly (pre-sales INR 5.3bn and INR 4.0bn) with widely different ASPs. Total pr
  - table 'Market Performance for Q2FY27' (INR Bn): Market | Pre-Sales¹ | Average Sales Price on Saleable Area (INR psf) | Collections² | Construction spends :: MMR | 24.9 | 22,130 | 22.6 | 9.3; Of which Extended Eastern Suburbs | 4.0 | 7,403 | 4.1 | 2.9; Pune | 5.3 | 10,221 | 4.2 | 2.6; Bengaluru | 18.6 | 12,997 | 4.9 | 1.4; Others³ | 1.6 | - | 1.6 | -; Total | 50.4 | - | 33.3 | 13.2
- p14 [financial_data]: The company's market performance for 1H FY27 is concentrated in MMR, where the highest pre-sales (65.7 INR Bn) coincide with the highest ASP (25,552 INR psf), collections (54.2 INR Bn) and construction spend (19.4 INR Bn), concentrating both cash generation and cash deployment risk in that geography. Extended Eastern Suburbs shows meaningful pre-sales (22.9 INR Bn) and collections (21.5 INR Bn) at a much lower ASP (7,241 INR psf), indicating revenue there is driven more by volume/land than per‑sqft pricing, while Pune and Bengaluru sit between these extremes on ASP and spend. Aggregate 1H figu
  - table 'Market' (INR Bn (Average Sales Price in INR psf)): Market | Pre-Sales¹ | Average Sales Price on Saleable Area (INR psf) | Collections² | Construction spends :: MMR | 65.7 | 25,552 | 54.2 | 19.4; Of which Extended Eastern Suburbs | 22.9 | 7,241 | 21.5 | 6.3; Pune | 7.5 | 10,372 | 8.2 | 4.9; Bengaluru | 20.6 | 13,033 | 7.9 | 2.2; Others³ | 2.9 | - | 3.9 | -; Total | 96.7 | - | 74.4 | 26.5
- p15 [pipeline_launches]: Launches in 1H FY27 show a concentration of GDV into a small number of projects: Bangalore's Q2 new project is the single largest new-project GDV (1.8 Mn Sq.ft, Est. GDV INR 21.7bn, 1 project) while MMR's activity in Q1 and Q2 consists only of new phases (Q1: 0.4 Mn Sq.ft, INR 3.3bn, 2 projects; Q2: 0.8 Mn Sq.ft, INR 10.8bn, 3 projects). This split—Bangalore contributing via a standalone new project and MMR via multiple new phases—implies the company's 1H pipeline mixes large single-project launches with phased expansions, concentrating total area of 3.5 Mn Sq.ft and Est. GDV INR 40.8bn across
  - table 'Launches in 1H FY27' (): Market | Launch Period | New Project / Location - Area (Mn .Sq.ft) | New Project / Location - Est. GDV (INR bn) | New Project / Location - No of Projects | New Phase - Area (Mn .Sq.ft) | New Phase - Est. GDV (INR bn) | New Phase - No of Projects | Total - Area (Mn .Sq.ft) | Total - Est. GDV (INR bn) | Total - No of Projects :: MMR | Q1 | - | - | - | 0.4 | 3.3 | 2 | 0.4 | 3.3 | 2; MMR | Q2 | - | - | - | 0.8 | 10.8 | 3 | 0.8 | 10.8 | 3; Pune | Q2 | - | - | - | 0.5 | 5.0 | 1 | 0.5 | 5.0 | 1; Bangalore | Q2 | 1.8 | 21.7 | 1 | - | - | - | 1.8 | 21.7 | 1; Total |  | 1.8 | 21.7 | 1 | 1.7 | 19.1 | 6 | 3.5 | 40.8 | 7
- p16 [pipeline_launches]: Dev Co's remaining FY27 pipeline is weighted toward brownfield expansions: GDV tied to new phases (INR 112.1bn across 6.8 Mn Sq.ft and 11 projects) exceeds GDV from new projects (INR 78.5bn across 4.3 Mn Sq.ft and 6 projects), indicating near-term value will be driven more by existing-project rollouts than greenfield launches. This concentration is amplified by MMR, which alone accounts for INR 107.8bn of the INR 190.7bn total GDV, creating geographic concentration risk even as project counts are distributed (17 total projects). Notably, NCR shows no new-phase activity (dashes) but contributes
  - table 'Robust Dev Co Launch Pipeline for rest of FY27' (Area (Mn .Sq.ft); Est. GDV (INR bn)): Market | New Projects - Area (Mn .Sq.ft) | New Projects - Est. GDV (INR bn) | New Projects - No of Projects | New Phase of existing projects - Area (Mn .Sq.ft) | New Phase of existing projects - Est. GDV (INR bn) | New Phase of existing projects - No of Projects | Total - Area (Mn .Sq.ft) | Total - Est. GDV (INR bn) | Total - No of Projects :: MMR | 1.5 | 29.0 | 2 | 4.1 | 78.8 | 7 | 5.6 | 107.8 | 9; Pune | 1.0 | 10.0 | 1 | 0.6 | 5.2 | 1 | 1.5 | 15.2 | 2; Bangalore | 0.7 | 10.0 | 1 | 2.2 | 28.1 | 3 | 2.9 | 38.1 | 4; NCR | 1.1 | 29.5 | 2 | - | - | - | 1.1 | 29.5 | 2; Total | 4.3 | 78.5 | 6 | 6.8 | 112.1 | 11 | 11.1 | 190.7 | 17
- p17 [pipeline_launches]: Business Development's 1H FY27 additions show a clear value-density divergence: MMR contributed just 0.9 msf but accounted for INR 48 bn of GDV versus Pune's 1.9 msf for INR 23 bn, implying materially higher realization per msf in MMR and a stronger product/pricing mix there. The combined 1H additions total 2.8 msf with an estimated GDV of INR 71 bn, indicating the company is adding both volume and high-value inventory simultaneously rather than a pure area play. With an unsold GDV of ~INR 2,000 bn (excl. LandCo land), the pipeline provides multi-year revenue visibility and capacity to convert
  - table 'Business Development additions 1H FY27' (Saleable Area in msf; Est. GDV in INR bn): Market | Period Added | Saleable Area (msf) | Est. GDV (in INR bn) :: Pune | Q1 | 1.9 | 23; MMR | Q2 | 0.9 | 48; Total |  | 2.8 | 71
- p18 [operating_metrics]: DevCo's supply profile is land‑heavy and MMR‑centric: planned launches in the next 12 months are balanced between own land (8.4 msf) and JDA projects (9.1 msf) with MMR alone contributing 5.3 msf (own) and 4.5 msf (JDA), while residual collections stand at INR 258.3bn. Ongoing unsold inventory (19.1 msf) materially exceeds completed unsold (3.9 msf), which implies near‑term cash conversion depends more on project completions than on already finished stock; Pune and Bengaluru show notable ongoing pipelines (4.2 msf and 2.3 msf) despite minimal completed unsold. The reported ~600 msf land bank —
  - table 'Market wise supply (DevCo & RentCo)' (): Market | Residual Collections from Sold units (INR bn) | Completed unsold | Ongoing unsold | In next 12 months - Own Land (msf) | In next 12 months - JDA Projects (msf) | 12 to 60 months - Own Land (msf) | 12 to 60 months - JDA Projects (msf) | Land Bank :: MMR | 199.4 | 3.9 | 12.6 | 5.3 | 4.5 | 46.8 | 10.0 | ~600 msf; Pune | 24.5 | 0.0 | 4.2 | 1.4 | 0.6 | 5.2 | - | -; Bengaluru | 34.3 | - | 2.3 | 1.7 | 3.0 | 0.7 | 5.6 | -; NCR | - | - | - | - | 1.1 | - | - | -; DevCo Total | 258.3 | 3.9 | 19.1 | 8.4 | 9.1 | 52.7 | 15.6 | ~600 msf; Data Centre | - | - | - | 1 GW | - | - | - | 438 acres; Offices & Retail | - | 2.1 | 1.1 | - | - | - | 0.7 | -; Warehousing & Industrial Park | - | 2.5 | 2.3 | 0.4 | - | - | - | -
- p20 [financial_data]: The company’s adjusted EBITDA and PAT expanded faster than revenue in Q2FY27, signaling operating leverage: revenue rose 18% to INR 44.7bn while Adj. EBITDA increased 24% to INR 16.1bn and PAT grew 28% to INR 10.1bn, lifting Adj. EBITDA margin from 34% to 36% and PAT margin from 20% to 22%. The 1H figures reinforce the conversion of top‑line into profit — 1H revenue increased 30% to INR 94.6bn while Adj. EBITDA and PAT rose 50% and 63% to INR 37.6bn and INR 23.9bn respectively, expanding margins (Adj. EBITDA 34%→40%, PAT 20%→25%). Together these moves point to stronger profitability conversion
- p21 [financial_data]: Company's P&L shows operating leverage: 1H FY27 revenue rose to INR 94.6bn (+29.8% YoY) while Adj. EBITDA increased faster to INR 37.6bn, lifting adjusted EBITDA margin by 540bps to 39.8%, indicating improving profitability beyond top-line growth. The margin expansion translated into disproportionate net income gains — PAT climbed to INR 23.9bn in 1H FY27 (+62.9% YoY) with PAT margin up 510bps to 24.6%, signaling strong flow-through of operating improvements to the bottom line. Reported balance-sheet metrics (Networth INR 253.6bn; Net D/E 0.21x) imply conservative leverage that supports contin
  - table 'P&L' (INR bn): Particulars | Q2FY27 | Q2FY26 | Growth % | 1H FY27 | 1H FY26 | Growth % :: Revenue | 44.7 | 38.0 | 17.6% | 94.6 | 72.9 | 29.8%; Adj. EBITDA¹ | 16.1 | 13.1 | 23.5% | 37.6 | 25.1 | 50.1%; Adj. EBITDA (%) | 36.2% | 34.4% | 180 Bps | 39.8% | 34.4% | 540 Bps; PAT | 10.1 | 7.9 | 28.3% | 23.9 | 14.6 | 62.9%; PAT (%) | 22.1% | 20.4% | 170 Bps | 24.6% | 19.5% | 510 Bps; Networth | 253.6 |  |  |  |  | ; Net D/E (x) | 0.21 |  |  |  |  | 
- p22 [financial_data]: The company's balance sheet expanded to Total Assets of 627.1 INR bn as at Sept-26 from 589.4 INR bn at Mar-26, with the growth concentrated in Inventories (404.0 vs 402.6) and a notable rise in Tangible Assets (40.6 vs 24.2), implying either inventory buildup and/or recent capital expenditure. Financing the expansion came from both equity — Other Equity increased to 242.9 from 222.9, lifting Total Equity to 253.6 — and higher liabilities, as Other Financial Liabilities rose to 135.2 from 103.2 and Borrowings increased to 103.9 from 98.8, which together pushed Total Liabilities to 373.5. The b
  - table 'ASSETS' (INR bn):  | As at Sept - 26 | As at Mar - 26 :: Tangible Assets | 40.6 | 24.2; Intangible Assets | 2.2 | 2.3; Investments | 25.1 | 14.5; Loans | 31.7 | 28.7; Inventories | 404.0 | 402.6; Trade Rec. (Incl. accrued rev.) | 44.6 | 35.4; Cash and Bank Balances | 35.3 | 39.4; Other Financial Assets | 27.5 | 26.6
  - table 'EQUITY AND LIABILITIES' (INR bn):  | As at Sept - 26 | As at Mar - 26 :: Equity Share Capital | 10.0 | 10.0; Other Equity | 242.9 | 222.9; Non-Controlling Interests | 0.7 | 1.4; Total Equity | 253.6 | 234.3; Borrowings | 103.9 | 98.8; Lease Liability | 0.3 | 0.1; Trade Payables | 32.1 | 35.6; Other Financial Liabilities | 135.2 | 103.2
- p23 [strategic_overview]: The presentation's 'Growth Drivers' section (Slide 04) foregrounds expansion as a principal strategic priority, indicating management intends to devote a full section to the levers that will drive future scale. As a standalone, non‑quantitative divider page it provides thematic signalling rather than evidence, so investors must rely on subsequent slides for the revenue, margin or capex metrics that validate these claims. Absent underlying figures here, the title alone implies a shift in narrative focus but carries no measurable financial implication until supported by the following operational
- p24 [strategic_overview]: India's high-income household segment will materially outgrow available supply: the slide shows a structural gap where 14 million new homes are required for high-income households this decade while likely completions in top-7 cities total only ~2.75 mn units (CY21-30), implying a >4x shortfall concentrated geographically. Household composition is shifting — total households rising from 296mn (2021) to 386mn (2030) with the high and upper‑mid cohorts expanding from 9mn+68mn in 2021 to 23mn+152mn in 2030 — which both increases addressable demand and supports higher-priced formal housing that sta
  - table 'Annual HH Income to HH Category mapping' (INR mn): Annual HH Income (AHI) (INR mn) | HH Category :: >2.8 | High; 0.5-2.8 | Upper Mid; 0.2-0.5 | Lower Mid; <0.2 | Low
- p25 [strategic_overview]: Devco's FY26 pre-sales of INR 205 Bn sit against a CY25 primary home-sales market of INR 5,900 Bn across the top six cities, producing the stated market share of ~3.5% and underscoring the company's small footprint relative to market scale. That gap — modest current share versus a multi-trillion-rupee addressable market — implies that even modest share gains would meaningfully scale revenue without requiring a change in market size, providing clear runway for growth. Investors should note the market-data source (Anarock CY2025) and the top-six city definition when assessing the durability and 
- p26 [strategic_overview]: Palava's connectivity improvements — a ~20-minute link to Airoli, a bullet-train station positioned ~5–15 minutes away, and a ~40-minute drive to the new Navi Mumbai airport — meaningfully compress commuter, intercity and air‑travel access and should expand its effective catchment and appeal to buyers and occupiers. The rollout is staggered: the Airoli link is "Opening soon", the bullet-train station is scheduled for 2028/29, while the airport was inaugurated in Oct‑25 with operations scaling in CY26, implying phased demand uplift and timing risk tied to each project's delivery. Investors shou
  - table 'Map panels - key operational metrics and timings' (mins): Map panel | Visible map labels / nodes | Travel times / timing / notes :: Mulund — Airoli — Palava in ~20 mins | Palava; Katai Naka; Airoli Katai Naka Corridor; Tunnel Through Parsik Hills; Airoli – IT Hub; Mulund | ~20 mins (Palava to Airoli); Opening soon; First Bullet Train station after BKC at Palava | Bullet Train Station; Palava; Towards Ahmedabad; To BKC | ~10-15 mins; ~5 mins; (Opening: 2028/29); Proximity to new airport | Palava; Navi Mumbai International Airport (airport icon) | ~40 min Drive; (Inaugurated in Oct-25, operations at scale in CY26)
- ... 28 more slides not shown (budget 18 KB); read `stocks/LODHA/ppt/Q2FY27/PPT_LODHA_Q2FY27_b4dfca855c5751c164eac7a9.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-15 (SCTR_0010, Manu)**

Lodha delivered the best operating quarter in its history and the stock has fallen 19.5% in the three months since - the market is not paying for the annuity pivot the bull case rests on. Q1 FY27 revenue was Rs 5,000 cr (+43% YoY), adjusted EBITDA Rs 2,150 cr (+79%) at a 43% margin and PAT Rs 1,370 cr, more than double, at 26.9%; collections of Rs 4,210 cr drove Rs 1,890 cr of operating cash and cut net debt Rs 450 cr to Rs 4,205 cr, about 0.2x ND/E. Palava data-centre land sold at Rs 4.2 cr an acre against Rs 2.1 cr in prior CY25 deals, for Rs 1,200 cr of land pre-sales and Rs 600 cr of PAT. Management reiterated FY27 pre-sales of Rs 24,000 cr and PAT near Rs 4,100 cr, with over 20 launches carrying Rs 25,000 cr GDV, a first NCR launch, Q2 pre-sales guided above Rs 5,000 cr after Q1 deferrals, and 150 acres to monetise over three to four years against AWS, STT and Digital Edge demand. Q1 launches slipped on geopolitical uncertainty, energy costs threaten 1-1.5% of construction cost and 35-75 bps of project EBITDA versus planned 5-7% price rises, and both brokers warn the deleveraging depends entirely on land monetisation landing on time. Palava monetisation slips a year and, with FCF already at Rs 710 cr, the Rs 25,000 cr pipeline gets debt-funded back through 0.6x debt/equity, ending the ROCE re-rating

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC capacity** (`dc_capacity_mw`, shared; ai_dc / dc_platforms): MW operational / under construction / planned; additions vs the stated plan. row in B: 3.5 GW (Q2 FY27, ok)
- **Contracted / pre-leased capacity** (`dc_contracted_mw`, shared; ai_dc / dc_platforms): MW contracted or leased; named hyperscaler or enterprise customers. row in B: 1+ GW (Q2 FY27, ok)
- **DC revenue / EBITDA** (`dc_revenue_ebitda`, shared; ai_dc / dc_platforms): DC segment revenue and EBITDA where disclosed; rent per MW. row in B:   (Q2 FY27, not_disclosed)
- **Capex and funding** (`dc_capex_funding`, shared; ai_dc / dc_platforms): capex per MW; funding (equity, JV, debt). row in B: 6 US$ mn per MW (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

