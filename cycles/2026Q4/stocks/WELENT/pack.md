# WELENT: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Welspun Enterprises Limited**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/WELENT/`.

- **infra** (SCTR_0005): universe; sub-sector **epc** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/WELENT.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: WELENT
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/WELENT/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Investor Day 2026 (order book as on 30-Sep-26; no Q2 P&L in deck)", doc_date: 2026-11-23}
  - {path: "cycles/2026Q4/stocks/WELENT/concall/Q2FY27/OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/WELENT/concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/WELENT/concall/Q2FY27/Neg_WELENT_Q2FY27_6af75279513529a3b579cfe4.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-13}
  - {path: "cycles/2026Q4/stocks/WELENT/concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json", kind: concall_summary, period: "Q2 FY27 (plans run to FY28-29)", doc_date: 2026-11-13}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "Water and urban tunnel EPC with O&M fit order_book_contractor. Road BOT and HAM assets, and their divestments, are closer to contracted cash flow and asset monetisation. Adani Welspun Exploration (AWEL) is pre-revenue oil and gas exploration and fits no label. Revenue split by business is not in the pack."
template_fit_source: "deck p.3, p.5, p.7, p.8, p.9, p.10, p.13; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"
segments:
  - {name: "Water (EPC and O&M)", what_it_does: "Urban water and wastewater: Bhandup WTP 2,000 MLD (under construction, Asia's largest per deck); Dharavi STP 418 MLD (commissioning by Jul-27, 15-year O&M); Panjrapur WTP 910 MLD (repeat BMC order); Dewas 23 MLD; UP Jal Jeevan Mission schemes (2,500+ villages, over 80% physical completion, 450+ schemes completed or in trial/O&M, concall)", share: "likely Rs 5,878 cr, 30% of the FY26 order book of Rs 19,739 cr (mapping to Water uncertain; see kpis order_book note); O&M (Rs 5,400 cr across the book) is a contract type, not a vertical", base: "FY26 order book (31-Mar-26)", source: "deck p.5; deck p.7; deck p.3; concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {name: "Urban infra utilities (tunnels, pipeline rehabilitation, storm water)", what_it_does: "Dharavi-Ghatkopar water tunnel (about 150 m deep, among the longest and deepest per deck), Mithi tunnel (about Rs 400 cr, Jan-28), Priority Sewer Tunnel PST-1 (Sep-27) and PST-2 (4.6 km, Jan-28), storm water pumping stations", share: "likely Rs 3,217 cr, 16% of the FY26 order book of Rs 19,739 cr (mapping to Tunnels uncertain; see kpis order_book note)", base: "FY26 order book (31-Mar-26)", source: "deck p.5; deck p.4; deck p.8; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {name: "Welspun Michigan (WMEL; ownership not stated in pack, deck p.3 cites 'Michigan Engineers' capability)", what_it_does: "Rehabilitation, micro-tunnelling and specialised utility work, incl. World Bank-funded municipal contracts; order book Rs 2,279 cr (about 3 years of run rate); about Rs 450 cr inflows to date; bidding pipeline Rs 1,500 to 1,800 cr", share: "not_in_document", base: "n/a", source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; deck p.23 (MD, WMEL)"}
  - {name: "Transportation (roads: EPC, BOT and HAM assets; divestments)", what_it_does: "Pune-Shirur BOT (about 36 km elevated out of about 53 km; debt sanction Rs 6,334 cr; appointed date by Q4 FY27); Aunta-Simaria (firm agreement to divest to Alpha Alternatives at EV about Rs 1,000 cr, close Q3 FY27); Varanasi-Aurangabad (nearing provisional completion); Sattanathapuram-Nagapattinam (90% complete); Delhi-Meerut HAM (first India HAM); 6 road assets divested to Actis at EV Rs 9,000 cr; Mukarba Chowk Panipat 51% stake sold (gain Rs 194 cr in Q2)", share: "likely Rs 5,244 cr, about 27% of the FY26 order book of Rs 19,739 cr (d) (mapping to Transport uncertain; see kpis order_book note)", base: "FY26 order book (31-Mar-26)", source: "deck p.5; deck p.3; deck p.9; concall: Overall and Plan files (WELENT Q2FY27_6af75279513529a3b579cfe4)"}
  - {name: "SmartOps (decentralised STPs, lake and kund rejuvenation, retrofits)", what_it_does: "EPC-led deployment with multi-year O&M or BOOT; 8 awarded projects; EPC contract value Rs 126.4 cr, O&M Rs 20.4 cr, cumulative secured Rs 146.8 cr", share: "not_in_document", base: "n/a", source: "deck p.29; deck p.30"}
  - {name: "Adani Welspun Exploration Ltd (AWEL, JV with Adani Group)", what_it_does: "Three offshore blocks in Mumbai High (MB, B9, C-37), GIIP about 1.1 TCF; development on ONGC facilities; first gas targeted FY29; pre-revenue; excluded from company medium-term outlook", share: "not_in_document; WEL stake 35% if the 65:35 split is in the order printed (deck p.10)", base: "n/a", source: "deck p.4; deck p.10; deck p.13; deck p.21 note; concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
company_leads_with:
  - {fact: "Q2 FY27 EBITDA Rs 425 cr (+122%) includes a Rs 194 cr one-time gain on completing the 51% divestment of the Mukarba Chowk Panipat road project; excluding it, EBITDA about Rs 231 cr and margin about 22% (d)", period: "Q2 FY27", base: consolidated, source: "concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json (margin above 20% ex-MCP)"}
  - {fact: "H1 FY27 PAT +77%, PBT +69%, EBITDA Rs 610 cr (+53%); H1 includes the same Rs 194 cr Mukarba Chowk gain", period: "H1 FY27", base: consolidated, source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {fact: "Consolidated Q2 FY27 revenue Rs 1,035 cr (+32% YoY); H1 FY27 revenue Rs 1,808 cr (+11%)", period: "Q2 FY27; H1 FY27", base: consolidated, source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {fact: "Welspun Michigan order book Rs 2,279 cr (about 3 years of run rate); further Rs 700 to 1,200 cr of inflows expected in the next half (d: +31% to +53% of the current book, 700 / 2,279 to 1,200 / 2,279)", period: "next half FY27", base: "WMEL", source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {fact: "Pune-Shirur: new revenue stream, project not yet at its appointed date (expected by Q4 FY27); revenue guided Rs 300 to 400 cr in FY27 and Rs 1,000 to 1,200 cr in FY28 (d: FY28 is 2.5x to 4x FY27, 1,000 / 400 to 1,200 / 300); Rs 6,334 cr debt sanction (Union Bank of India, PNB)", period: "FY27 / FY28", base: "Pune-Shirur project", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {fact: "FY27 order inflow target Rs 8,000 to 10,000 cr, mostly in H2 (d: 43% to 53% of the Sep-26 book, 8,000 / 18,708 to 10,000 / 18,708); order book Rs 18,708 cr at 30-Sep-26 vs Rs 19,739 cr at FY26, -5.2% (d)", period: "FY27; Sep-26", base: "group, order book", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; deck p.5"}
  - {fact: "AWEL: revised Mumbai block development uses ONGC infrastructure on toll basis, cutting capex by about USD 300 to 400 m (no base figure for a % in the pack); first gas FY29 (DGH approval status unclear)", period: "FY29 (first gas)", base: "AWEL, JV", source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; deck p.13"}
  - {fact: "Aunta-Simaria divestment (EV about Rs 1,000 cr) expected to close and be reflected in Q3 FY27; similar value realisation expected from SNRP", period: "Q3 FY27", base: "transportation, asset-light model", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; deck p.3"}
memory_draft_check: []
kpis:
  - {id: order_book, name_in_document: "Order Book as on 30-Sep-26", unit: "Rs cr", disclosed: yes, where: "deck p.5, p.6", kind: own, latest: {value: 18708, period: "30-Sep-26", base: consolidated, source: "deck p.5"}, note: "FY26 19,739 (deck p.5, p.16). FY26 mix, deck p.5 (labels scrambled in extraction; sum test used): EPC 14,339 + O&M 5,400 = 19,739 (d, bar chart, certain). The three EPC verticals read 5,878 (30%), 3,217 (16%) and 5,244 (about 27% (d) 5,244 / 19,739); 5,878 + 3,217 + 5,244 = 14,339 = EPC (d). Mapping to Water, Tunnels and Transport is UNCERTAIN (likely 5,878 Water, 3,217 Tunnels, 5,244 Transport, by size order only). A '54% / 10,644' label equals 5,400 + 5,244 (d); its meaning is unclear. This mix is at 31-Mar-26; the Sep-26 split is not in the pack."}
  - {id: consolidated_revenue, name_in_document: "Consolidated revenue", unit: "Rs cr", disclosed: yes, where: "concall Pos, Overall", kind: own, latest: {value: 1035, period: "Q2 FY27", base: consolidated, source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}, note: "Up 32% YoY (concall). H1 FY27 1,808 (concall Overall). Not in deck; not checked against a P&L table."}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.16 (FY22-FY26); concall Overall, Pos (Q2 and H1)", kind: own, latest: {value: 22.8, period: "FY26", base: "consolidated (deck chart)", source: "deck p.16"}, note: "Concall: Q2 FY27 39.5%, H1 FY27 32.4% (base not stated). Ex-MCP gain Q2 about 22% (d)."}
  - {id: roce, name_in_document: "ROCE (incl. monetisation gains)", unit: "%", disclosed: yes, where: "deck p.15, p.16, p.17, p.21", kind: own, latest: {value: 18, period: "5-yr average to FY26", base: "company, incl. monetisation gains", source: "deck p.17"}, note: "Deck p.17 footnote: RoCE factors in monetisation gains over the project lifecycle."}
  - {id: net_worth_cash_debt, name_in_document: "Net worth; cash and cash equivalents; net debt", unit: "Rs cr", disclosed: yes, where: "concall Pos, Overall; deck p.5, p.17", kind: own, latest: {value: 1432, period: "not stated in concall summary (cash); deck Mar-26 cash 1,728", base: consolidated, source: "concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}, note: "Net debt Rs 450 cr and net worth Rs 3,581 cr (concall Pos, date not stated)."}
  - {id: cash_conversion_cycle, name_in_document: "Cash Conversion Cycle (days)", unit: "days", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 80, period: "FY26", base: "company (chart value read in order)", source: "deck p.17"}, note: "Chart values extracted without labels; FY26 read as the last value, 80."}
  - {id: michigan_order_book, name_in_document: "Welspun Michigan order book", unit: "Rs cr", disclosed: yes, where: "concall Pos, Plan", kind: own, latest: {value: 2279, period: "Q2 FY27 call (date not stated)", base: WMEL, source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}}
  - {id: cash_returned, name_in_document: "Cash returned to shareholders (buyback and dividend)", unit: "Rs cr", disclosed: yes, where: "deck p.18", kind: own, latest: {value: 601, period: "FY21 to FY26", base: company, source: "deck p.18"}}
  - {id: smartops_secured, name_in_document: "SmartOps cumulative secured value", unit: "Rs cr", disclosed: yes, where: "deck p.29", kind: own, latest: {value: 146.8, period: "not stated", base: SmartOps, source: "deck p.29"}}
  - {id: credit_rating, name_in_document: "Credit rating", unit: "rating", disclosed: yes, where: "deck p.6; concall Pos", kind: own, latest: {value: "AA (CRISIL and ICRA); CRISIL upgraded to AA stable", period: "FY26 / Nov-26", base: company, source: "deck p.6; concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}}
guidance:
  - {item: "Consolidated revenue growth FY27", status: given, value: "10% to 20%, reaffirmed; H1 about 40% of full-year revenue, H2 skew expected", perimeter: "consolidated (concall Plan)", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {item: "EBITDA margin FY27", status: given, value: "above 18%, reaffirmed; current margin above 20% excluding MCP gain (concall)", perimeter: "not stated", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {item: "Order inflows FY27", status: given, value: "Rs 8,000 to 10,000 cr, mostly H2, minor spillover", perimeter: "not stated (group order book implied)", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {item: "Pune-Shirur revenue", status: given, value: "Rs 300 to 400 cr FY27 (depends on appointed date); Rs 1,000 to 1,200 cr FY28", perimeter: "Pune-Shirur project only", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {item: "Medium-term growth and margin ambition", status: given, value: "revenue CAGR about 15%; EBITDA margin 18%+; RoCE about 18% (deck p.21 outlook)", perimeter: "not stated; deck outlook excludes AWEL oil and gas (deck p.21 note)", source: "deck p.21"}
  - {item: "Welspun Michigan inflows and bids", status: given, value: "Rs 700 to 1,200 cr inflows over next half; bidding pipeline Rs 1,500 to 1,800 cr, margin-focused", perimeter: "WMEL", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {item: "Project milestones", status: given, value: "Dharavi 418 MLD commissioning by Jul-27; PST-1 Sep-27; PST-2 and Mithi Jan-28; Aunta-Simaria divestment close Q3 FY27; Pune-Shirur appointed date Q4 FY27", perimeter: "individual projects", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {item: "AWEL first gas and capex saving", status: given, value: "first gas FY29 (deck p.13; concall: early revenue visibility FY29); capex saving about USD 300 to 400 m", perimeter: "AWEL; deck outlook excludes it", source: "deck p.13; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step R7, 2026-12-13"
  primary: [order_book_cover, pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, working_capital_days]
  not_used: ["pe_ltm alone (earnings include one-time road-asset monetisation gains)", "pb (asset-light EPC; book value is not the earning base for the EPC part)"]
  reason: "The water, tunnel and urban-utility EPC and O&M business fits order-book cover with P/E on the 5-year average EPS, taken ex monetisation gains; road assets and the oil and gas JV are different businesses and are valued as separate parts."
  follows: "differs from infra/epc note section 4: sotp_parts added for road assets and the AWEL stake (the note keeps sum of the parts for L&T and Techno Electric only); the rest of the default is kept"
  sotp_parts:
    - {part: "Road assets (Pune-Shirur BOT, other BOT/HAM SPVs; capital recycling by divestment)", method: "value of each asset at its agreed or expected divestment EV, shown apart from EPC earnings", input: "Aunta-Simaria agreed divestment EV and Pune-Shirur debt sanction (deck p.3; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json); WEL equity stake in each SPV not_in_profile"}
    - {part: "AWEL stake (Mumbai High gas blocks, JV with Adani Group, pre-revenue)", method: "value of the stake on the development plan (recoverable gas, capex share, first gas date); no earnings multiple until production", input: "65:35 JV, WEL share 35% if in the order printed (deck p.10); GIIP and recoverable volumes in valuation_inputs (deck p.10; concall Pos and Plan); WEL capex share not_in_profile"}
  needs_input: ["order_book_cover: order book is in kpis and valuation_inputs (deck p.5) but the ratio is not computed by code; FY27 revenue base comes only from concall summaries (the deck is an investor-day deck with no P&L)", "working_capital_days: only the FY26 cash conversion cycle chart (deck p.17) is in the profile; not computed by code", "earnings ex monetisation gains: Q2 FY27 includes a one-time gain on the Mukarba Chowk Panipat stake sale (concall); code pe_ltm, pe_on_5y_avg_eps and ev_ebitda_ttm do not strip it, and earlier years also carry gains", "ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net debt; concall cash and net debt (Sep-26 presumed) have no stated date, and road SPV debt scope is not stated", "share count and market price: not in the pack (investor-day deck has no per-share figure)", "sotp_parts: WEL equity share in each road SPV, AWEL capex share and monetisation price assumptions are not in the profile", "Q2 EBITDA includes the Rs 194 cr Mukarba Chowk monetisation gain: strip it from the EBITDA and from the earnings used for pe before reading either multiple (decided 2026-12-13)"]
valuation_inputs:
  - {fact: "Order book Rs 18,708 cr at 30-Sep-26 (FY26 Rs 19,739 cr, -5.2% (d))", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.5"}
  - {fact: "Cash and cash equivalents Rs 1,432 cr; net debt Rs 450 cr; net worth Rs 3,581 cr (concall, balance-sheet date not stated in summary)", balance_sheet_date: "not stated (Sep-26 presumed)", base: consolidated, source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {fact: "Cash and cash equivalents Rs 1,728 cr at Mar-26", balance_sheet_date: "31-Mar-26", base: consolidated, source: "deck p.5; deck p.17"}
  - {fact: "Q2 one-time gain Rs 194 cr on completing 51% divestment of Mukarba Chowk Panipat road project (in Q2 EBITDA Rs 425 cr)", period: "Q2 FY27", base: consolidated, source: "concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {fact: "AWEL: WEL stake 35% if 65:35 split in printed order (Adani Group and WEL); GIIP about 1.1 TCF; recoverable about 0.6 Tcf gas and about 2 mmboe oil or condensate; capex cut USD 300 to 400 m", period: "pre-revenue; first gas FY29", base: "AWEL", source: "deck p.10; concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {fact: "Pune-Shirur: debt sanction Rs 6,334 cr; revenue Rs 300 to 400 cr FY27 and Rs 1,000 to 1,200 cr FY28 (company forecast)", period: "FY27 / FY28", base: "Pune-Shirur project", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {fact: "Road asset divestments: 6 assets to Actis at EV Rs 9,000 cr; Aunta-Simaria to Alpha Alternatives at EV about Rs 1,000 cr (close Q3 FY27)", period: "past and Q3 FY27", base: "transportation", source: "deck p.3"}
  - {fact: "Cash returned to shareholders Rs 601 cr over FY21 to FY26; 5-year average RoCE about 18%", period: "FY21 to FY26", base: company, source: "deck p.18; deck p.17"}
  - {fact: "Michigan order book Rs 2,279 cr; SmartOps cumulative secured Rs 146.8 cr", period: "not stated", base: "WMEL; SmartOps", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; deck p.29"}
  - {fact: "Share count and market price: not in pack (deck p.18 price chart has no value; no per-share figure in concall summaries)", share_count: "not_in_document", source: "deck p.18; concall summaries (whole)"}
break_signals:
  - {signal: "Bhandup 2,000 MLD WTP: execution temporarily disrupted by debris-disposal restrictions and BMC suspensions tied to Mumbai air quality; civil works progressing after mobilisation", source: "concall: Neg_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {signal: "Q2 margin flattered by the Rs 194 cr MCP gain: reported 39.5% vs about 22% ex-gain (d)", source: "concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {signal: "FY27 order inflows of Rs 8,000 to 10,000 cr depend on most of the inflow arriving in H2; transport orders expected from year-end", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {signal: "Pune-Shirur FY27 revenue (Rs 300 to 400 cr) depends on the appointed date by Q4 FY27; FY28 Rs 1,000 to 1,200 cr depends on construction pace", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
  - {signal: "Cash down from Rs 1,728 cr (Mar-26) to Rs 1,432 cr in the concall summary (-17%, d; date of the Rs 1,432 cr not stated)", source: "deck p.5; concall: OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt"}
  - {signal: "AWEL development plan awaiting approval (revised plan with DGH; EDP approval expected shortly); first gas slips if approvals slip", source: "concall: Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.json; deck p.13"}
  - {signal: "Michigan H2 execution recovery depends on delayed orders converting and recently awarded projects mobilising", source: "concall: Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.json"}
web_facts: []
flags:
  - {type: not_results_deck, detail: "The deck is the Welspun World Investor Day 2026 presentation (cover letter deck p.1; title page deck p.2), not the Q2 FY27 results deck. It holds no Q2 or H1 P&L, no balance sheet and no share count; those come only from the concall summaries."}
```

## B. KPI values for WELENT (`cycles/2026Q4/data/kpi/kpi_values.csv`, 38 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1035 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 383 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 37 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 38 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 63 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 11 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 348 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 296 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 21.02 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 36.2633 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 1986.52 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1466.07 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 546.89 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 57.2908 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| order_book | yes | 30-Sep-26 | 18,708 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-23 | extract | ok | Order book as on 30-Sep-26 per Investor Day deck; FY26 total 19,739 |
| consolidated_revenue |  | Q2 FY27 | 1,035 |  |  |  | Rs cr | consolidated | concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.js | 2026-11-13 | extract | ok | Concall: consolidated revenue up 32% YoY to INR1,035 crores; deck has no Q2 P&L |
| ebitda_margin | yes | FY26 | 22.8% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-23 | extract | ok | FY26 EBITDA margin, last point of FY22-FY26 chart. Q2 FY27 concall margin 39.5% includes INR194 crore one-time gain and is not used |
| roce |  | 5-yr average to FY26 | 18% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-23 | extract | ok | ROCE 5-yr avg 18% as printed; RoCE factors in monetisation gains |
| net_worth_cash_debt |  | Mar-26 | 1,728 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-23 | extract | ok | Cash and cash equivalents Mar-26 per deck. Concall (undated): cash 1,432, net debt 450, net worth 3,581 Rs cr; not used |
| cash_conversion_cycle |  | FY26 | 80 |  |  |  | days | company | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-23 | extract | ok | Cash conversion cycle chart, last point (FY22 24, FY23 -6, FY24 57, FY25 79) |
| michigan_order_book |  | Q2 FY27 call | 2,279 |  |  |  | Rs cr | not stated | concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.js | 2026-11-13 | extract | ok | Welspun Michigan order book INR2,279 crores; call date not stated |
| cash_returned |  | FY21 to FY26 | 601 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-23 | extract | ok | Printed headline: cash return to shareholders Rs 601 Cr; per-year chart values not used |
| smartops_secured |  | not stated | 146.8 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.29 | 2026-11-23 | extract | ok | Cumulative secured value; EPC contract value 126.4, O&M 20.4 Rs cr |
| credit_rating |  | Nov-26 | AA |  |  |  | rating | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11-23 | extract | ok | Deck: AA (CRISIL & ICRA). Concall: CRISIL upgraded to AA stable, ICRA AA stable |
| order_inflow | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; Q2 inflow not stated; FY27 guide in G03 |
| revenue_growth | yes | Q2 FY27 | 32% |  |  |  | % | consolidated | concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.js | 2026-11-13 | extract | ok | Q2 consolidated revenue growth YoY from concall; FY27 guide is 10% to 20% (G01) |
| nwc_pct_revenue | yes | Mar-26 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; deck gives cash conversion cycle only |
| net_debt | yes | Q2 FY27 | 450 |  |  |  | Rs cr | consolidated | concall/Q2FY27/Pos_WELENT_Q2FY27_6af75279513529a3b579cfe4.js | 2026-11-13 | extract | ok | Concall net debt INR450 crores; date not stated; deck has no net debt figure |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_consolidated_revenue_growth_fy27 | reaffirmed consolidated revenue growth guidance of 10% to 20% | FY27 | concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.j | 2026-11-13 | ok | H1 usually about 40% of full-year revenue |
| guidance_ebitda_margin_fy27 | reiterating margin guidance of 18% plus | not stated | concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.j | 2026-11-13 | ok | Plan also says current margins above 20% excluding MCP sale recognition; period not stated |
| guidance_order_inflows_fy27 | targeting incremental orders of INR8,000 crore to INR10,000 crore in FY27 | FY27 | concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.j | 2026-11-13 | ok | Most inflows expected in H2; Overall summary: guidance reiterated |
| guidance_pune_shirur_revenue | revenue of INR300 crore to INR400 crore in FY27 depending on the appointed-date timing | FY27 | concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.j | 2026-11-13 | ok | Same item: INR1,000 crore to INR1,200 crore in FY28 based on the current forecast |
| guidance_medium_term_growth_and_margin_ambition | Revenue to grow at CAGR ~15%; EBITDA margins 18%+; Order book to grow at CAGR ~20% | Medium term | screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11-23 | ok | Deck p.21, also Average RoCE ~18%. Note outlook excludes AWEL oil and gas. Concall Plan gives 15-20% revenue growth and margins above 20%; d |
| guidance_welspun_michigan_inflows_and_bids | expects to add INR700 crore to INR1,200 crore of new orders over the next half year | next half year | concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.j | 2026-11-13 | ok | Bidding pipeline about INR1,500 crore to INR1,800 crore; order book INR2,279 crore |
| guidance_project_milestones | PST-1 remains on track for completion by September 2027 | September 2027 | concall/Q2FY27/Plan_WELENT_Q2FY27_6af75279513529a3b579cfe4.j | 2026-11-13 | ok | Also PST-2 and Mithi tunnel January 2028; Dharavi 418 MLD commissioning by July 2027 |
| guidance_awel_first_gas_and_capex_saving | First gas production by FY29 | FY29 | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11-23 | ok | Concall plan: revised plan using ONGC facilities to cut capital cost by roughly $300 million to $400 million |

**Profile may be stale** (fetch agent, 2026-11-13): Completion of 51% stake divestment in Mukarba Chowk Panipat Road Project, with INR194 crore gain in Q2 EBITDA (source concall/Q2FY27/OverallSummary_WELENT_Q2FY27_6af75279513529a3b579cfe4.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['order_book_cover', 'pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'working_capital_days']; not used: ['pe_ltm alone (earnings include one-time road-asset monetisation gains)', 'pb (asset-light EPC; book value is not the earning base for the EPC part)']
- reason: The water, tunnel and urban-utility EPC and O&M business fits order-book cover with P/E on the 5-year average EPS, taken ex monetisation gains; road assets and the oil and gas JV are different businesses and are valued as separate parts.; follows: differs from infra/epc note section 4: sotp_parts added for road assets and the AWEL stake (the note keeps sum of the parts for L&T and Techno Electric only); the rest of the default is kept; needs input: ['order_book_cover: order book is in kpis and valuation_inputs (deck p.5) but the ratio is not computed by code; FY27 revenue base comes only from concall summaries (the deck is an investor-day deck with no P&L)', 'working_capital_days: only the FY26 cash conversion cycle chart (deck p.17) is in the profile; not computed by code', 'earnings ex monetisation gains: Q2 FY27 includes a one-time gain on the Mukarba Chowk Panipat stake sale (concall); code pe_ltm, pe_on_5y_avg_eps and ev_ebitda_ttm do not strip it, and earlier years also carry gains', 'ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net debt; concall cash and net debt (Sep-26 presumed) have no stated date, and road SPV debt scope is not stated', 'share count and market price: not in the pack (investor-day deck has no per-share figure)', 'sotp_parts: WEL equity share in each road SPV, AWEL capex share and monetisation price assumptions are not in the profile', 'Q2 EBITDA includes the Rs 194 cr Mukarba Chowk monetisation gain: strip it from the EBITDA and from the earnings used for pe before reading either multiple (decided 2026-12-13)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 9699.1 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 231.2 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1466.07 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 701.7 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 9930.3 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 14.15 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 17.735 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 37.31 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 19.167 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.892 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 19.167 (DB freeze 2026-12-04) |
| pb | 3.1862 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 9,699 cr; rank (trading universe) 601; GICS Construction & Engineering; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,342 cr | 134 cr | 10.0 | 78 cr | 5.24 | 4.5 | 0.39 | 287 cr | 280 cr |
| 2023 | 2,758 cr | 718 cr | 26.0 | 681 cr | 15.65 | 32.8 | 0.32 | 253 cr | 247 cr |
| 2024 | 2,872 cr | 399 cr | 13.9 | 325 cr | 23.29 | 13.9 | 0.33 | -338 cr | -408 cr |
| 2025 | 3,584 cr | 473 cr | 13.2 | 352 cr | 25.47 | 14.5 | 0.59 | -271 cr | -323 cr |
| 2026 | 3,615 cr | 702 cr | 19.4 | 363 cr | 26.19 | 13.0 | 0.65 | 112 cr | 78 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 547 cr; 1y / 3y TTM NI CAGR 48.217 / -8.504; quality comment: valid data
- Net debt Rs 231 cr at 31-Mar-26 (total debt 1,987 - cash 1,755, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,466 cr at 30-Sep-26; gross debt FY21 2,204, FY22 707, FY23 764, FY24 762, FY25 1,499, FY26 1,987. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.19; P/E 17.7; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close 715.20; change 1m / 3m / 6m / 1y 15.5% / 1.4% / 37.9% / 36.0%; distance from 52-week high -15.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 57.29% (0.00 pp), MF 5.20% (0.15 pp), FII 8.08% (4.09 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago 0)
- Quant percentiles: quality 32.5991, STG 15.9744, LTG 70.5795, value 59.3842, RS 1y 79.8438, momentum 79.9703; bottom-quintile: stg [cutoff: 1.1653, got: 0.8283], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.2669 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 3.9659 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 5.2041 | >= 2.5 |
| default probability (SDP) | 0.0981 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  stg_score [cutoff: 1.1653, got: 0.8283], .
Liquidity: avg Rs 37.4699 cr/day; % days 100; one-mil % 0.2669; max 3.9659.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/WELENT/quarterly.csv` <- https://www.screener.in/company/WELENT/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 6 of 8** Mar 2025: screener 105 vs workbook 100.26; Jun 2025: screener 101 vs workbook 103.33; Sep 2025: screener 98 vs workbook 87.89; Dec 2025: screener 31 vs workbook 26.72

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 815.0 | 26.0 | 127.0 | 16.0 | 11.0 | 90.0 | 62.0 | 4.23 |
| Dec 2024 | 896.0 | 27.0 | 157.0 | 18.0 | 17.0 | 111.0 | 77.0 | 5.16 |
| Mar 2025 | 1054.0 | 28.0 | 183.0 | 17.0 | 17.0 | 142.0 | 105.0 | 6.83 |
| Jun 2025 | 845.0 | -9.0 | 181.0 | 21.0 | 13.0 | 141.0 | 101.0 | 6.56 |
| Sep 2025 | 784.0 | -4.0 | 172.0 | 22.0 | 22.0 | 128.0 | 98.0 | 6.53 |
| Dec 2025 | 787.0 | -12.0 | 154.0 | 20.0 | -32.0 | 58.0 | 31.0 | 1.74 |
| Mar 2026 | 1199.0 | 14.0 | 239.0 | 20.0 | 32.0 | 205.0 | 163.0 | 10.45 |
| Jun 2026 | 774.0 | -8.0 | 151.0 | 19.0 | 1.0 | 88.0 | 56.0 | 3.36 |
| Sep 2026 | 1035.0 | 32.0 | 383.0 | 37.0 | 38.0 | 348.0 | 296.0 | 21.02 |

## 3. Return since the last rebalance

- infra: -8.6% (2026-09-16 -> 2026-12-03); vs benchmark -15.3 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/WELENT/Q2FY27/`)

Call: 2026-11-13; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89603.pdf

**Summary**

Management struck a confident tone, saying the quarter underscored strong earnings momentum, disciplined capital recycling and a healthy pipeline of future work. Consolidated revenue rose 32% year on year in Q2 FY27, while EBITDA jumped 122% to produce a 39.5% margin, helped materially by an INR194 crore gain from the completion of the 51% stake divestment in the Mukarba Chowk Panipat Road Project. For H1 FY27, revenue reached INR1,808 crores and EBITDA increased 53% to INR610 crores, with margin expansion reflecting stronger operating leverage and bottom-line improvement. Management emphasized the balance sheet, with cash and cash equivalents of INR1,432 crores and net debt of INR450 crores, alongside a CRISIL upgrade to AA stable. Order visibility remained strong, with an order book of about INR18,700 crores and FY27 inflow guidance reiterated at INR8,000 crore to INR10,000 crore, mostly expected in H2. Looking ahead, management guided Pune-Shirur revenue of INR300 crore to INR400 crore in FY27, rising to INR1,000 crore to INR1,200 crore in FY28, while noting continued execution in water, transport and digital initiatives.

**Positives**

- **Strong financial performance and margin expansion**: The company delivered materially stronger reported performance, with Q2 FY27 consolidated revenue up 32% year on year to INR1,035 crores, EBITDA up 122% to INR425 crores, and EBITDA margin expanding to 39.5%. H1 FY27 also showed healthy growth, with revenue up 11%, EBITDA up 53%, PBT up 69%, and PAT up 77%, while margins improved to 32.4%. These results indicate strong operating leverage, better profitability, and an improving earnings profile supported by execution and mix benefits.
- **Asset-light monetization and capital recycling**: A key positive theme is the company’s successful use of its asset-light model to unlock value and recycle capital. The completion of the 51% stake monetization in the Mukarba Chowk Panipat Road Project contributed meaningfully to reported results and reinforced management’s strategy of monetizing mature assets while retaining execution capability. The approach supports profitability, reduces capital lock-up, and is expected to continue creating value as other road assets mature.
- **Strong balance sheet and financial flexibility**: The company’s financial position remains conservative and flexible, with cash and cash equivalents of INR1,432 crores, net debt of only INR450 crores, and net debt-to-equity at 0.2x. Net worth stood at INR3,581 crores, and the long-term credit rating was upgraded by CRISIL to AA stable while ICRA maintained AA stable. This strength provides room to pursue value-accretive opportunities, supports prudent capital allocation, and enhances overall resilience.
- **Healthy order book and growth visibility**: Order visibility remains strong across the business, with a consolidated order book of about INR18,700 crores and management expecting FY27 order additions of INR8,000 crores to INR10,000 crores. In Welspun Michigan, the order book stood at INR2,279 crores, described as roughly three years of revenue at the current run rate, and additional inflows of INR700 crores to INR1,200 crores are expected. This backlog provides solid medium-term revenue visibility and supports the growth outlook beyond the current year.
- **Second-half growth and project ramp-up outlook**: Management expects H2 FY27 to outperform H1, supported by project milestones, order conversion, and the expected appointed date for Pune-Shirur by Q4 FY27. Revenue guidance of 10% to 20% growth and EBITDA margin guidance above 18% were reaffirmed, while management also expects improved momentum in the Michigan division as delayed orders convert into execution. The outlook is further supported by the expectation that transportation and other project flows will strengthen later in the year.
- **Execution progress across transportation projects**: The transportation portfolio continues to demonstrate tangible execution progress, with the Varanasi-Aurangabad project completed and nearing provisional completion, the Sattanathapuram-Nagapattinam project 90% complete, and the 5.84-kilometer Priority Sewer Tunnel Phase-I drive successfully completed. The Vadodara mega drain project is nearing completion almost a year ahead of schedule, while other major tunnels and rehabilitation packages remain on track for FY27 and early FY28 completion. These milestones highlight strong delivery capability on technically complex projects.
- **Water and wastewater pipeline building recurring revenues**: The water business is advancing a large pipeline of urban infrastructure projects that should strengthen long-term revenue visibility. The Dharavi 418 MLD wastewater treatment facility remains on track for commissioning by July 2027, with a 15-year O&M contract expected to add recurring annuity revenue, while Panjarpur has completed mobilization and started excavation. The UP Jal Jeevan Mission portfolio is also progressing well, with over 80% physical completion and more than 450 schemes already completed or in trial/O&M phase, supporting future conversion into stable operating income.
- **Oil and gas project derisking and economics improvement**: The Mumbai block development received an important strategic boost from DGH approval to use ONGC facilities on a toll basis, which should reduce capital intensity, accelerate milestones toward first gas, and improve project economics. Management also said the revised development plan uses existing infrastructure, potentially cutting capital cost by about $300 million to $400 million and reducing execution risk. If development proceeds as planned, the project could generate early revenue visibility in FY29 and create additional monetization optionality.
- **Operational excellence, technology adoption, and ESG recognition**: The company is strengthening its operating model through digital transformation and ESG-led execution. It is deploying AI-based tools for quality assurance, safety monitoring, logistics planning, and project tracking, while also rolling out supply chain and enterprise systems to improve productivity and decision-making. External recognition also supports this theme, including three HSE awards, an improved CRISIL ESG score from 55 to 60, and a Circular Economy Leadership Award, all of which reinforce its execution quality and sustainability positioning.
- **Positive momentum in specialty engineering and rehabilitation orders**: Welspun Michigan is showing encouraging order traction, with around INR450 crores of inflows to date from rehabilitation and micro-tunneling projects, including World Bank-funded municipal contracts that improve revenue visibility and receivables quality. Management expects stronger execution momentum in H2 FY27 as recently awarded projects mobilize, and the company continues to pursue a healthy bidding pipeline. The mix of orders and the expected rebound in execution support improved growth prospects for the division.

**Negatives**

- **Temporary Execution Disruption at Bhandup Water Project**: Execution at the Bhandup 2,000 MLD Water Treatment Plant has been temporarily बाधित by debris disposal restrictions and BMC suspensions related to air quality conditions in Mumbai. Although civil works and excavation are progressing after contractor mobilization, these interruptions have slowed site activity and create near-term execution risk until the restrictions ease. The issue is operational rather than structural, but it has already affected progress and could continue to delay work if regulatory or environmental constraints persist.

**Plans / guidance**

- Management expects similar value realization from the Aunta-Simaria Road Project and the Sattanathapuram-Nagapattinam Road Project under its asset-light model, and expects the Aunta-Simaria divestment to close and be reflected in Q3 FY27.
- Management expects H2 FY27 to be stronger than H1 FY27, supported by Pune-Shirur receiving its appointed date by Q4 FY27, and reaffirmed guidance for 10% to 20% revenue growth and EBITDA margin above 18%.
- The company is targeting incremental orders of INR8,000 crore to INR10,000 crore in FY27, with most inflows expected in H2 and only minor spillover possible, and expects order wins to be concentrated in water, rehabilitation and tunneling with transportation orders beginning by year-end or early next week.
- The revised early development plan for the Mumbai block has been submitted to DGH, approval is expected soon, and management expects the change to reduce capital intensity by about $300 million to $400 million, speed up development, and improve early revenue visibility targeted for FY29.
- Management expects successful development and production of the Mumbai block asset to create value through monetization or revenue accrual, with revenue ultimately driven by production volumes and realized gas and condensate prices.
- The Pune-Shirur Road Project has secured debt sanction of INR 6,334 crores from Union Bank of India and Punjab National Bank, with financial closure and the appointed date expected by Q4 FY27 and construction expected to accelerate toward the end of the financial year.
- The company expects the Dharavi Wastewater Treatment facility, a 418 MLD multilevel plant, to be commissioned by July 2027, after which the 15-year O&M contract is expected to provide recurring revenue and strengthen the annuity profile of the business.
- Management expects substantial scheme completion by FY27 and plans to continue strengthening execution capability in the water vertical while selectively pursuing technology-led opportunities across the water and wastewater treatment value chain.
- Implementation of the e-office platform, unified enterprise application architecture, and AI-led applications for quality assurance, safety monitoring, logistics planning, and project progress tracking is intended to improve governance, internal controls, data security, project visibility, operational productivity, and data-driven decision-making.
- Welspun Michigan expects H2 FY27 execution momentum to improve as projects ramp up and recent orders mobilize, while pursuing bidding opportunities of about INR1,500 crores to INR1,800 crores with a margin-focused approach.
- PST-1 remains on track for completion by September 2027, the 4.6-kilometer PST-2 tunnel is progressing toward a January 2028 completion, the approximately INR400 crore Mithi tunnel project is moving toward completion by January 2028, and multiple micro-tunneling packages in Mumbai are targeted for completion in FY27.
- The company plans to continue selective investment in engineering, digital monitoring and automation to improve productivity and asset utilization, while wastewater and air pollution technologies are expected to expand adjacent capabilities and the addressable market.
- Management reaffirmed its medium-term ambition of 15% to 20% revenue growth and EBITDA margins above 20%, supported by the order book, recent wins and execution track record.
- Using existing ONGC infrastructure under the DGH order and MoPNG infrastructure-sharing policy is expected to reduce capital cost by roughly $300 million to $400 million, lower capital intensity, shift some spending from capex to revenue expense, and reduce overall project risk.
- Management expects the offshore gas and condensate project to be supported by about 0.6 Tcf of recoverable gas and roughly 2 million barrels of oil or condensate, with revenue dependent on eventual gas and condensate pricing assumptions.
- Welspun Michigan’s current order book stands at INR2,279 crore, about three years of projected run-rate, and management expects to add INR700 crore to INR1,200 crore of new orders over the next half year.
- For the Pune-Shirur Road Project, management expects revenue of INR300 crore to INR400 crore in FY27 depending on the appointed-date timing, and INR1,000 crore to INR1,200 crore in FY28 based on the current forecast.
- Management reaffirmed consolidated revenue growth guidance of 10% to 20%, noting that H1 usually contributes about 40% of full-year revenue and that a similar H2 skew is expected this year, while reiterating margin guidance of 18% plus and stating current margins are above 20% excluding MCP sale recognition.

**Delivered this quarter (executed actions)**

- Welspun Enterprises filed the Q2 FY27 earnings call transcript under Regulation 30(6) of the SEBI Listing Regulations, covering the quarter and half year ended September 30, 2026, and uploaded the transcript and investor presentation on its website.
- Q2 FY27 consolidated revenue increased 32% year on year to INR1,035 crores, EBITDA rose 122% to INR425 crores, EBITDA margin expanded to 39.5% from 23.9%, PBT increased to INR351 crores, and PAT rose to INR296 crores.
- H1 FY27 consolidated revenue reached INR1,808 crores, up 11% year on year, while EBITDA rose 53% to INR610 crores, EBITDA margin improved to 32.4% from 23.9%, PBT increased 69% to INR473 crores, and PAT grew 77% to INR352 crores.
- The company completed monetization of a 51% stake in the Mukarba Chowk-Panipat Project, generating a INR194 crore gain and reinforcing its asset-light, capital-recycling strategy.
- DGH approved the use of ONGC’s existing infrastructure to evacuate and process gas from the Mumbai block on a toll basis, using the B-12-11P platform, TCPP, the SBHT pipeline and Hazira facilities, and the revised plan is expected to reduce capital spending by roughly $300 million to $400 million.
- The Aunta-Simaria Road Project received two awards, including the Best Bridge Execution Award and the ICI Awards 2026 for outstanding concrete structure, and the divestment of the project continued progressing toward closure, with the transaction described as involving approximately INR200 crores of equity consideration plus NCA and INR764 crores of debt transferring with the asset.
- The company received three HSE excellence awards at IINA 2026, including a Platinum Award for the Dharavi Wastewater Treatment Plant in Mumbai and gold awards for the Varanasi-Aurangabad Road Project and Welspun Michigan’s Mithi Dharavi Tunnel Project IV, while its CRISIL ESG score improved from 55 to 60 in 2026.
- The Varanasi-Aurangabad Road Project was completed and was awaiting its provisional completion certificate, while the Sattanathapuram-Nagapattinam Road Project reached 90% completion and moved toward provisional completion.
- The Pune-Shirur Road Project advanced through pre-construction with topographical surveys and geotechnical investigations completed, casting yards being established at two locations, design work progressing, test piling begun at select sites, and debt sanction of INR6,334 crores secured from Union Bank of India and Punjab National Bank.
- At the Bhandup 2,000 MLD Water Treatment Plant, excavation and civil works progressed after contractor mobilization, although execution was temporarily disrupted by restrictions on excavated debris disposal and BMC suspensions related to Mumbai air quality conditions.
- At the Panjarpur 910 MLD water treatment plant, mobilization was completed, excavation commenced, and the project was targeted for completion by April 2030.
- On the Dharavi-Ghatkopar Tunnel, court clearance was received, Ghatkopar shaft excavation was underway, and the project remained on track for completion by FY33.
- The UP Jal Jeevan Mission portfolio achieved over 80% physical completion across projects, with more than 450 of 1,068 schemes completed or in trial/O&M phase and substantial completion expected by FY27.
- Project Saksham went live, bringing procurement and supply chain management onto an end-to-end digital platform, alongside broader digital transformation initiatives including AI-led applications for quality assurance, safety monitoring, logistics planning and project progress tracking, plus e-office and unified enterprise architecture.
- Welspun Michigan reported order inflow to date of approximately INR450 crores from three rehabilitation projects and one micro-tunneling project, including World Bank-funded municipal pipeline rehabilitation work for the Ahmedabad Municipal Corporation and a rehabilitation project for the New Delhi Municipal Corporation.
- Main shaft construction for the DGT project began after permissions were received in June, and the shaft reached a depth of 30 meters.
- The 5.84-kilometer Priority Sewer Tunnel Phase-I drive from Don Bosco to New Malad IPS was completed, with the tunnel boring machine breakthrough occurring on 9 October 2026.
- The Vadodara mega drain project is nearing completion almost a year ahead of schedule, the INR24 crore Chandrabhaga River cleaning project is complete and operational with an O&M contract running through June 2027, and sewage treatment plant projects in Mathura and Odisha are being executed and completed.
- As of 30 September 2026, the company reported net worth of INR3,581 crores, cash and cash equivalents of INR1,432 crores, and net debt of INR450 crores, while CRISIL upgraded the long-term credit rating to AA stable and ICRA maintained AA stable.

**Previous quarter (Q1FY27) summary, for comparison**

Management’s message was one of disciplined capital recycling and a solid project pipeline, tempered by a soft quarter and some execution disruption. Consolidated revenue in Q1 FY27 was INR774 crores, but EBITDA margin still held at 22.9%, above guidance, underscoring management’s focus on cost discipline and profitability even as execution was affected by supply chain issues, a temporary Mumbai stoppage, and labor shortages. The company also highlighted balance sheet strength, with cash of INR1,792 crores and net debt of just INR109 crores at 30 June 2026, and said the planned sale of its entire stake in the completed Aunta-Simaria HAM project, valued at about INR1,000 crores, should further reduce debt by around INR800 crores when it closes in Q2 FY27. Against that backdrop, management stressed its long-standing strategy of developing assets, monetizing mature projects, and redeploying capital into higher-return opportunities. It closed with a constructive but measured outlook, pointing to an order book above INR18,700 crores, expected additions of INR8,000 crore to INR10,000 crore in FY27, and improved execution as approvals and milestones are now in place.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 8.0 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Capital goods / EPC / infra

**MGS (management narrative): 8** (previous 7)
- Consolidated order book at ~INR 18,700 crores with FY27 inflow guidance of INR 8,000–10,000 crores, mostly H2-weighted, providing multi-year revenue visibility
- DGH approval to use ONGC infrastructure for the Mumbai offshore block, expected to cut capex by ~$300–$400 million and de-risk execution — a concrete de-risking milestone already secured
- Pune–Shirur project debt sanction of INR 6,334 crores obtained; management guides FY27 revenue of INR 300–400 crores and FY28 of INR 1,000–1,200 crores from this project as execution ramps
- Q2 FY27 revenue up 32% YoY to INR 1,035 crores; EBITDA up 122% to INR 425 crores with 39.5% margin (incl. INR 194 crores gain from MCP stake monetization), evidencing operating momentum and capital recycling
- Execution delivery evidenced: Varanasi–Aurangabad completed (awaiting PCC), Sattanathapuram–Nagapattinam at 90%, PST-1 TBM breakthrough achieved, Vadodara mega drain nearing completion ~1 year early
- Balance sheet strength and rating tailwind: cash & cash equivalents INR 1,432 crores; net debt INR 450 crores; CRISIL long-term rating upgraded to AA (Stable), supporting growth capacity

**RSS (risks from the call): 8** (previous 6)
- Management disclosed a temporary execution disruption at the Bhandup 2,000 MLD WTP due to debris disposal restrictions and BMC suspensions tied to Mumbai air quality — a contained, operational issue
- Civil works and excavation are progressing post mobilization at Bhandup, indicating activity continues despite constraints and suggesting bounded impact
- No legal, regulatory enforcement, governance, or accounting issues acknowledged; in contrast, credit rating was upgraded to AA (Stable) by CRISIL
- Broad-based execution progress across multiple transportation, water, and tunneling projects (e.g., Varanasi–Aurangabad completion, PST-1 breakthrough) reduces concentration risk from the localized Bhandup delay

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for WELENT

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for WELENT

**NPS (news positives): 8** (previous 9)
- Strategic divestment: Announced 100% sale of Welspun New Energy Ltd to Purvah Green Power for INR 25,000 million (~USD 264.5m), providing a significant cash inflow (2026-09-10; margin ~+0.55)
- Order win: Letter of Award from NDMC for a sewer rehabilitation project valued at INR 660 million with an 18‑month execution period; shares rose ~3.5% on the news (2026-10-07; margin ~+0.95)
- Supportive sentiment: PL Capital issued a positive recommendation citing a 23% 3‑month return and projecting +12.6% further upside (2026-11-13; margin ~+0.95), reinforcing bullish positioning though not an operational catalyst
- Deduplication applied: Multiple articles repeated the same NDMC LoA; treated as one underlying positive event per rubric

**NNS (news negatives): 6** (previous 10)
- Regulatory risk: Tax authority show‑cause notice for INR 712.4 million indicates potential liability and scrutiny (2026-09-28; margin ≤ −0.2)
- Additional tax notice: Separate show‑cause notice for INR 153.7 million (2026-09-30; margin ≤ −0.2) adds to potential exposure; duplicates of each notice were present and treated as the same underlying issues
- Materiality context: Combined potential exposure (~INR 866 million) is meaningful relative to reported quarterly net profit of INR 2.91 billion (2026-11-05), but remains at the notice stage with no penalty or enforcement action reported
- No auto-cap trigger: Items are show‑cause notices (not raids, penalties, fraud, or defaults), so severity assessed as a real but non-severe company-specific negative

## 6. Broker reports (S3 `aiBrokerReport_output/WELENT/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/WELENT/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-13 [Analyst Positive Outlook & Stock Performance; +0.95/-0.0]: PL Capital has issued a positive recommendation for Welspun Enterprises, noting a significant 23% return over the past three months. The firm projects an additional 12.6% upside potential for the company, indicating a strong recent stock performance and a bullish analyst outlook.
- 2026-11-05 [Q2 FY24 Financial Performance; +0.0/-0.0]: Welspun Enterprises Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated net profit of 2.91 billion rupees and consolidated revenue from operations of 10.35 billion rupees.
- 2026-10-07 [Order Win for Sewer Rehabilitation Project; +0.95/-0.0]: Welspun Enterprises Ltd.'s unit has received a Letter of Award (LoA) for a new project valued at 660 million rupees (approximately $6.82 million). This order, secured from the New Delhi Municipal Council (NDMC), pertains to a sewer rehabilitation project that involves a 2,100 mm twin barrel pipeline. The company is slated to execute this project within an 18-month timeframe. Following the announce
- 2026-09-30 [Tax Show Cause Notice; +0.0/-0.8]: Welspun Enterprises Ltd has received a tax show cause notice amounting to 153.7 million rupees. This indicates a potential regulatory issue and financial liability for the company.
- 2026-09-28 [Tax Authority Show Cause Notice; +0.0/-0.9]: Welspun Enterprises Ltd. has received a show cause notice from the tax authority regarding the potential imposition of a tax amounting to 712.4 million rupees. This indicates a regulatory concern and potential financial liability for the company.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / epc): YoY; vs the FY inflow guide. row in B:   (Q2 FY27, not_disclosed)
- **Order book and book-to-bill** (`order_book`, shared; infra / epc): order book / TTM revenue; share from government and from slow-moving projects. row in B: 18,708 Rs cr (30-Sep-26, ok)
- **Revenue growth vs guidance** (`revenue_growth`, shared; infra / epc): execution vs the FY guide. row in B: 32% % (Q2 FY27, ok)
- **EBITDA margin vs guidance** (`ebitda_margin`, shared; infra / epc): core EPC margin. row in B: 22.8% % (FY26, ok)
- **Working capital** (`nwc_pct_revenue`, shared; infra / epc): NWC % of revenue; government receivables; arbitration claims. row in B:   (Mar-26, not_disclosed)
- **Net debt** (`net_debt`, shared; infra / epc): standalone net debt trend. row in B: 450 Rs cr (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

