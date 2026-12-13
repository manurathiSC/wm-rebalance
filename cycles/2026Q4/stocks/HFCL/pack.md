# HFCL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**HFCL Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/HFCL/`.

- **ai_dc** (SCNM_0027): universe; sub-sector **connectivity** (from universe.csv)
- **ai_dc candidate status: override.** ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/HFCL.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: HFCL
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/HFCL/screener/Q2FY27/ppt_Dec_2026.txt", kind: deck, period: "H1 FY27 (Q2 FY27 results plus demerger announcement)", doc_date: 2026-12-09}
  - {path: "cycles/2026Q4/stocks/HFCL/concall/Q2FY27/OverallSummary_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-26}
  - {path: "cycles/2026Q4/stocks/HFCL/concall/Q2FY27/Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-26}
  - {path: "cycles/2026Q4/stocks/HFCL/concall/Q2FY27/Neg_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-26}
  - {path: "cycles/2026Q4/stocks/HFCL/concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json", kind: concall_summary, period: "Q2 FY27 (outlook)", doc_date: 2026-10-26}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Products (optical fibre, OFC, connectivity, telecom and defence equipment) are about 91% of H1 FY27 revenue and fit equipment_upcycle. The EPC and system integration business (about 9% of H1 FY27 revenue, 32% in FY26) is project work that fits order_book_contractor, and it is being demerged into HCSL. Defence and aerospace is an equipment-type business still being set up."
template_fit_source: "deck p.11, p.12, p.19"
segments:
  - {name: "Optical fibre and OFC (cables; fibre capacity 28 to 43 mn fibre-km, cable capacity 39 to 63 mn fibre-km)", what_it_does: "optical fibre, armoured, micro, ribbon, FTTH, IBR and data-centre cables; company states it is the #1 OFC supplier in India", share: "not_in_document", base: "n/a", source: "deck p.11; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (capacity bullets)"}
  - {name: "Connectivity solutions (within OFC and passive connectivity)", what_it_does: "passive connectivity and data-centre connectivity products; expected above Rs 800 cr in FY27 and about Rs 2,000 cr in FY28 (company)", share: "about 12% of Q2 FY27 revenue (d) 300 / 2,541.79; concall says Q2 'around INR 300 crores', Q1 nil", base: "Q2 FY27; base not stated", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (connectivity bullets)"}
  - {name: "Telecom and networking products (UBR, Wi-Fi 6/7 access points, L2/L3 switches, 5G FWA CPE, IP/MPLS routers)", what_it_does: "telecom equipment sold to telcos, enterprises and hyperscalers", share: "not_in_document (HFCL products and defence together about 91% of H1 FY27 revenue)", base: "H1 FY27, consolidated", source: "deck p.11, p.13"}
  - {name: "Defence equipment (electronic fuzes, HCRR, surveillance radars, thermal sights, MMHG, tactical cables)", what_it_does: "defence products; thermal weapon sights for AK-203 delivered in second batch", share: "not_in_document", base: "n/a", source: "deck p.11; concall: Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (defence bullet)"}
  - {name: "Aerospace and aerostructures (proposed acquisition, within defence; name HASPL in deck)", what_it_does: "aerospace business being acquired; unexecuted order book about Rs 1,600 cr; expected to close in the current quarter (concall, Oct-26); stake, price and perimeter not stated", share: "none in revenue yet (not stated)", base: "n/a", source: "deck p.11, p.12, p.18, p.20; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (aerospace bullets)"}
  - {name: "Ammunition complex, Andhra Pradesh (under set-up, within defence)", what_it_does: "ammunition manufacturing; 1,000 acres allotted; construction to start soon; revenue expected in about two years; 800,000 hand-grenade tender bid", share: "none yet (pre-revenue)", base: "n/a", source: "deck p.8; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (ammunition bullets)"}
  - {name: "Preform and backward integration (own preform, within OFC)", what_it_does: "own preform on stream late 2028 (company); mid-term preform solution from Q1 of next calendar year; preform facility in Madhya Pradesh (deck)", share: "none yet (pre-revenue)", base: "n/a", source: "deck p.8; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (preform bullets)"}
  - {name: "HTL Limited (subsidiary; Chennai defence manufacturing)", what_it_does: "manufacturing facility in Chennai run through subsidiary HTL Limited", share: "not_in_document", base: "n/a", source: "deck p.8"}
  - {name: "EPC and system integration = HFCL Connectivity Systems Ltd (HCSL), to be demerged", what_it_does: "design, build and O&M of public, defence and railway communication networks, BharatNet, Jal Jeevan; resulting company of the demerger", share: "9% of H1 FY27 revenue (Rs 416 cr); 32% of FY26 (pro-forma)", base: "consolidated pro-forma (unaudited)", source: "deck p.19; deck p.18"}
  - {name: "BharatNet (within EPC and SI)", what_it_does: "BharatNet execution and O&M", share: "order book Rs 5,494 cr (incl. O&M Rs 3,162 cr)", base: "order book 30-Sep-26", source: "deck p.14"}
  - {name: "Defence communication networks (within EPC and SI)", what_it_does: "dedicated nationwide MPLS network for the Army and defence communication projects", share: "order book Rs 1,214 cr", base: "order book 30-Sep-26", source: "deck p.14, p.18"}
  - {name: "Jal Jeevan and railway communication (within EPC and SI)", what_it_does: "Jal Jeevan projects; railway communication projects", share: "order book Rs 1,402 cr (Jal Jeevan) and Rs 229 cr (railway)", base: "order book 30-Sep-26", source: "deck p.14"}
  - {name: "Public communication and annuity O&M (within EPC and SI)", what_it_does: "public telecom projects, mobile backhaul, FTTH; annuity O&M on all EPC projects", share: "order book Rs 821 cr public; O&M order book Rs 5,070 cr across EPC", base: "order book 30-Sep-26", source: "deck p.14, p.18"}
company_leads_with:
  - {fact: "Connectivity solutions: nil in Q1 FY27, about Rs 300 cr in Q2 FY27 (about 12% of Q2 revenue, (d) 300 / 2,541.79); company expects above Rs 800 cr in FY27 and about Rs 2,000 cr in FY28", period: "Q2 FY27 vs Q1 FY27", base: "not stated", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (connectivity bullets)"}
  - {fact: "Exports up about 493% YoY in Q2 (company); exports about 63% of H1 FY27 revenue", period: "Q2 FY27 (growth); H1 FY27 (share)", base: "consolidated (exports share); base not stated (growth)", source: "deck p.12; concall: Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (export bullet)"}
  - {fact: "Q2 FY27 PAT Rs 394.22 cr and PBT Rs 538.60 cr; company says PBT and PAT rose more than fivefold YoY (more than +400%)", period: "Q2 FY27", base: "company level; base not stated in concall", source: "concall: OverallSummary_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.txt; concall: Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (amounts)"}
  - {fact: "Q2 FY27 revenue Rs 2,541.79 cr, +143.62% YoY and +32.73% QoQ; EBITDA Rs 658 cr (25.89%)", period: "Q2 FY27", base: "company level; base not stated in concall", source: "concall: Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (record quarterly performance)"}
  - {fact: "Order book Rs 28,911 cr at 30-Sep-26 (products Rs 19,751 cr + EPC Rs 9,160 cr), up from Rs 21,206 cr at FY26 end (+36%) (d) 28,911 / 21,206", period: "30-Sep-26 vs 31-Mar-26", base: "consolidated", source: "deck p.13, p.14"}
  - {fact: "Defence and aerospace: company expects about Rs 500 cr defence revenue in FY27 and at least Rs 2,000 cr the next year (+300%, (d) 2,000 / 500 - 1; the Plan file also says Rs 500-600 cr this year); aerospace acquisition brings about Rs 1,600 cr unexecuted order book", period: "FY27 (expected)", base: "perimeter: defence and aerospace segment", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (defence bullets); deck p.12"}
  - {fact: "FY27 revenue growth guidance raised to at least 80%, from a 20% aspiration and a 40% revision after Q1 (doubled vs the Q1 revision, +100%)", period: "FY27", base: "perimeter not stated", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (guidance bullet)"}
  - {fact: "Demerger approved by board on 9-Dec-26: EPC business moves to HCSL, 1 HCSL share per 10 HFCL shares; EPC share of revenue fell from 32% (FY26) to 9% (H1 FY27), a 72% fall in share (d) 9 / 32 - 1", period: "FY26 and H1 FY27", base: "consolidated pro-forma", source: "deck p.1, p.5, p.19"}
memory_draft_check: []
kpis:
  - {id: revenue_from_operations, name_in_document: "Revenue from operations", unit: "Rs cr", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 4457, period: "H1 FY27", base: consolidated, source: "deck p.13"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 24.75, period: "H1 FY27", base: consolidated, source: "deck p.13"}}
  - {id: pat, name_in_document: "PAT", unit: "Rs cr", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 640, period: "H1 FY27", base: consolidated, source: "deck p.13"}}
  - {id: order_book, name_in_document: "Total order book", unit: "Rs cr", disclosed: yes, where: "deck p.13, p.14", kind: own, latest: {value: 28911, period: "30-Sep-26", base: consolidated, source: "deck p.13"}}
  - {id: products_share_of_revenue, name_in_document: "Revenue from products", unit: "%", disclosed: yes, where: "deck p.12, p.13", kind: own, latest: {value: 91, period: "H1 FY27", base: consolidated, source: "deck p.13"}}
  - {id: export_share, name_in_document: "Revenue from exports", unit: "%", disclosed: yes, where: "deck p.12, p.13", kind: own, latest: {value: 63, period: "H1 FY27", base: consolidated, source: "deck p.12"}}
  - {id: export_growth, name_in_document: "Export growth", unit: "% YoY", disclosed: yes, where: "concall Pos file", kind: own, latest: {value: 493, period: "Q2 FY27", base: "not stated", source: "concall: Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (strategic investments bullet)"}}
  - {id: connectivity_revenue, name_in_document: "Connectivity solutions revenue", unit: "Rs cr", disclosed: yes, where: "concall Plan file (not in deck)", kind: own, latest: {value: 300, period: "Q2 FY27 (approximate)", base: "not stated", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (connectivity bullets)"}}
  - {id: epc_pbit, name_in_document: "PBIT (HCSL, EPC)", unit: "Rs cr", disclosed: yes, where: "deck p.19", kind: own, latest: {value: -210, period: "H1 FY27", base: "pro-forma (unaudited)", source: "deck p.19"}}
  - {id: epc_order_book, name_in_document: "Order book (EPC)", unit: "Rs cr", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 9160, period: "30-Sep-26", base: consolidated, source: "deck p.14"}}
guidance:
  - {item: "FY27 revenue growth", status: given, value: "at least 80%", perimeter: "perimeter not stated", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (guidance bullet); Pos file"}
  - {item: "HFCL (post-demerger, product and defence): revenue above Rs 10,000 cr and EBITDA margin 25-27% by FY28", status: given, value: "Rs 10,000 cr+ revenue; EBITDA margin 25-27%", perimeter: "HFCL Ltd after demerger (products and defence platform); deck p.20 column", source: "deck p.20; target year conflicts with concall"}
  - {item: "HCSL (EPC): revenue above Rs 1,500 cr by FY28; EBITDA margin 8-10%", status: given, value: "Rs 1,500 cr+; 8-10%", perimeter: "HCSL after demerger (EPC, SI and O&M)", source: "deck p.20"}
  - {item: "HFCL exports above 60% of revenue from FY27", status: given, value: "above 60%", perimeter: "HFCL Ltd after demerger", source: "deck p.20"}
  - {item: "HFCL defence revenue FY28", status: given, value: "Rs 1,000-1,500 cr", perimeter: "HFCL Ltd after demerger (defence)", source: "deck p.20; conflicts with concall"}
  - {item: "Capex FY27 and FY28 (incl. preform)", status: given, value: "Rs 700 cr FY27; Rs 1,200 cr FY28", perimeter: "HFCL Ltd (HCSL asset-light, deck p.20)", source: "deck p.20"}
  - {item: "ROCE", status: given, value: "above 25% by FY28", perimeter: "perimeter not stated (shown under common capital allocation)", source: "deck p.20"}
  - {item: "Defence revenue FY27", status: given, value: "about Rs 500 cr", perimeter: "defence and aerospace segment", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (defence bullet)"}
  - {item: "Connectivity revenue FY27 and FY28", status: given, value: "above Rs 800 cr FY27; about Rs 2,000 cr FY28", perimeter: "connectivity solutions segment", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (connectivity bullets)"}
  - {item: "Fibre and cable capacity", status: given, value: "optical fibre 28 to 38 to 43 mn fibre-km; cable 39 to 56 to 63 mn fibre-km", perimeter: "HFCL OFC plants", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (capacity bullets)"}
  - {item: "Own preform on stream", status: given, value: "late 2028", perimeter: "HFCL", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (preform bullet)"}
  - {item: "EPC segment loss path", status: given, value: "about Rs 121 cr in Q2 FY27; Rs 75-100 cr in each of the next two quarters; profit expected in Q1 of next calendar year", perimeter: "EPC segment (HCSL perimeter)", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (EPC loss bullet)"}
  - {item: "FY28 revenue (formal guidance)", status: none_stated_by_company, value: null, perimeter: "company declined formal FY28 guidance; the deck gives FY28 aspirations (row above)", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (FY28 bullet)"}
  - {item: "Debt", status: not_in_this_document, value: null, perimeter: "not stated", source: "deck (whole); concall says debt reduction begins this year, no figure"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (earnings are lumpy and sit far above the 5-year average)", "pb (book value is historic cost, not what the product and defence business earns)"]
  reason: "Equipment maker in an order and capacity upcycle: earnings are read against the 5-year average and the order book; the EPC business is being demerged into its own listed company and is valued apart."
  follows: "ai_dc/connectivity note section 4, equipment-makers track (equipment_upcycle default); adds an EPC (HCSL) part because of the demerger (rule 3)"
  sotp_parts:
    - {part: "HFCL products and defence (OF/OFC, connectivity, telecom and networking, defence; stays in HFCL)", method: "P/E on 5-year average EPS read with order book cover (products order book)", input: "products order book and H1 FY27 pro-forma PAT (deck p.14, p.19)"}
    - {part: "HCSL EPC and system integration (to be demerged and listed)", method: "order_book_cover with net worth until listed; market value of HCSL shares once listed (1 HCSL share per 10 HFCL shares)", input: "EPC order book, pro-forma net worth and share entitlement (deck p.5, p.14, p.19)"}
  needs_input: ["order_book_cover: order book is in valuation_inputs/kpis (deck p.13, p.14) but code does not compute order book / revenue", "ex-EPC EPS: pe_on_5y_avg_eps and ev_ebitda_ttm are for the whole company (EPC included); pro-forma HFCL vs HCSL split exists for H1 FY27 only (deck p.19), carve-out accounts to follow", "ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net debt; H1 FY27 EBITDA and 30-Sep-26 cash are much newer, refresh when a 4-quarter TTM exists", "aerospace acquisition (HASPL): consideration, stake and closing not in profile; add a part when disclosed", "HCSL standalone value: HCSL is loss-making in H1 FY27, so P/E is not meaningful; its market value exists only after listing (expected around Q4 FY28)"]
valuation_inputs:
  - {fact: "Demerged HCSL post-scheme shares: 15,30,60,246 (non-diluted); promoter 4,33,04,459 (28.292%), public 10,97,34,717 (71.694%)", share_count: "HCSL post-scheme, before warrants", source: "deck p.4"}
  - {fact: "HCSL fully diluted total 16,05,60,246 (promoter 5,08,04,459 = 31.642%); footnote says 7,50,00,000 warrants, the table adds 75,00,000 (d) 16,05,60,246 - 15,30,60,246; see flags", share_count: "HCSL post-scheme, incl. warrants as per table", source: "deck p.5"}
  - {fact: "Entitlement: 1 HCSL share per 10 HFCL shares held on the record date (record date to be fixed); no cash consideration; HFCL share count not stated in pack", share_count: "HFCL pre-scheme not stated", source: "deck p.3, p.5, p.15"}
  - {fact: "Net worth H1 FY27 (unaudited, pro-forma): HFCL Rs 3,372 cr; HCSL Rs 2,383 cr; total Rs 5,755 cr (d)", balance_sheet_date: "30-Sep-26 (unaudited); carve-out accounts to follow", base: "consolidated, pro-forma split", source: "deck p.19"}
  - {fact: "Capital employed H1 FY27: HFCL Rs 4,632 cr; HCSL Rs 2,964 cr; total Rs 7,596 cr (d)", balance_sheet_date: "30-Sep-26 (unaudited)", base: "consolidated, pro-forma split", source: "deck p.19"}
  - {fact: "H1 FY27 PBIT: HFCL Rs 1,199 cr (29.68% margin); HCSL Rs -210 cr (-50.46%); combined Rs 989 cr (d)", base: "pro-forma (unaudited)", source: "deck p.18, p.19"}
  - {fact: "H1 FY27 PAT: HFCL Rs 820 cr; HCSL Rs -180 cr; combined Rs 640 cr (d) 820 - 180", base: "pro-forma (unaudited)", source: "deck p.19"}
  - {fact: "Revenue: FY25 Rs 4,065 cr; FY26 Rs 4,949 cr; H1 FY27 Rs 4,457 cr (HFCL Rs 4,041 cr + HCSL Rs 416 cr)", base: "consolidated; split pro-forma", source: "deck p.13, p.19"}
  - {fact: "EPC business undertaking turnover per scheme: FY26 Rs 1,661.63 cr (about 36.70% of standalone turnover); H1 FY27 Rs 416.39 cr (about 11.00% of standalone turnover)", base: "standalone; scheme perimeter", source: "deck p.3; see flags for FY26 gap to the pro-forma"}
  - {fact: "Capex plan: Rs 700 cr FY27 and Rs 1,200 cr FY28 including preform (HFCL); concall: about Rs 1,800 cr across fibre, cable and preform", base: "HFCL", source: "deck p.20; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (capex bullet)"}
  - {fact: "Aerospace acquisition: unexecuted order book about Rs 1,600 cr; consideration, stake, revenue and closing date not stated", perimeter: "aerospace business (name HASPL, deck p.20)", source: "deck p.12, p.18; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (aerospace bullets)"}
  - {fact: "Ammunition complex Andhra Pradesh: 1,000 acres allotted; capex not stated; revenue in about two years (concall)", perimeter: "HFCL defence manufacturing", source: "deck p.8; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (ammunition bullets)"}
  - {fact: "EPC H1 FY27 revenue Rs 416 cr; FY26 pro-forma Rs 1,573 cr (32%); HFCL FY26 pro-forma Rs 3,376 cr", base: "pro-forma, consolidated reporting", source: "deck p.19"}
break_signals:
  - {signal: "EPC loss: H1 FY27 PBIT Rs -210 cr, EBITDA Rs -206 cr, PAT Rs -180 cr (pro-forma)", source: "deck p.19"}
  - {signal: "EPC billing delayed by milestone verification and approvals; costs booked ahead of invoices; Q2 EPC loss about Rs 121 cr", source: "concall: Neg_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (EPC billing); concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (EPC loss bullet)"}
  - {signal: "Spot preform prices up about 600% to about USD 300/kg; company expects normalisation over 2-3 years", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (preform price bullet)"}
  - {signal: "Germanium supply for own preform not yet contracted; need about two years out", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (germanium bullet)"}
  - {signal: "Customer concentration: about 92% of H1 FY27 revenue from private customers; hyperscaler share of order book not quantified; slowdown from one or two data-centre customers named as a risk", source: "deck p.13; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (data-centre bullet)"}
  - {signal: "Aerospace acquisition still pending in Dec-26 deck ('being acquired'); concall said expected to close in the current quarter", source: "deck p.12; concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (aerospace bullet)"}
  - {signal: "Demerger approvals outstanding: BSE/NSE observation letters, shareholders and creditors, NCLT Chandigarh, SEBI relaxation; listing of HCSL expected around Q4 FY28", source: "deck p.15, p.8"}
  - {signal: "External risk: geopolitical developments; Middle East demand may be constrained", source: "concall: Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json (demand bullets)"}
web_facts: []
flags:
  - {type: warrants_footnote_vs_table, detail: "Warrants: footnote says 7,50,00,000 (deck p.5) vs table difference 75,00,000 (16,05,60,246 less 15,30,60,246)."}
```

## B. KPI values for HFCL (`cycles/2026Q4/data/kpi/kpi_values.csv`, 41 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2542 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 630 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 25 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 27 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 65 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 54 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 539 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 394 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 2.37 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 5.6941 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 1896.33 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1233.83 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 867.63 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 28.2963 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing | 16.3716 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv pledged_shareholding_pct_t |
| revenue_from_operations |  | H1 FY27 | 4,457 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-09 | extract | ok |  |
| ebitda_margin | yes | H1 FY27 | 24.75% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-09 | extract | ok |  |
| pat |  | H1 FY27 | 640 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-09 | extract | ok |  |
| order_book | yes | 30-Sep-26 | 28,911 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-12-09 | extract | ok | Total order book; products 19,751 and EPC 9,160 |
| products_share_of_revenue |  | H1 FY27 | ~91% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-09 | extract | ok |  |
| export_share |  | H1 FY27 | ~63% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.13 | 2026-12-09 | extract | ok |  |
| export_growth |  | Q2 FY27 | approximately 493% |  |  |  | % YoY | not stated | concall/Q2FY27/Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json | 2026-10-26 | extract | ok | Concall summary (no page); summary does not state the period explicitly |
| connectivity_revenue |  | Q2 FY27 (approximate) | around INR 300 crores |  |  |  | Rs cr | not stated | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | extract | ok | Management expectation in concall summary (Q2 around INR 300 crores; full year about 800); not a reported figure; deck silent |
| epc_pbit |  | H1 FY27 | -210 |  |  |  | Rs cr | not stated | screener/Q2FY27/ppt_Dec_2026.txt: p.19 | 2026-12-09 | extract | ok | Pro-forma HCSL (EPC) segment PBIT, unaudited, derived from H1 FY27 consolidated reporting |
| epc_order_book |  | 30-Sep-26 | 9,160 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Dec_2026.txt: p.14 | 2026-12-09 | extract | ok | EPC projects total order book |
| dc_enterprise_revenue | yes | Q2 FY27 |  |  |  |  | as printed | not stated |  | 2026-12-09 | extract | not_disclosed | searched deck and concall; only connectivity revenue expectation in concall (see connectivity_revenue) |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue_growth | FY27 revenue growth guidance to at least 80% | FY27 | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok | Raised from earlier 20% aspiration and 40% after Q1 (Plan summary); also in Pos and Overall summary |
| guidance_hfcl_post_demerger_product_and_defence_r | Revenue >₹10,000 Cr and EBITDA margin 25–27% by FY28 | FY28 | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-09 | ok | Concall summary says the ₹10,000 crore revenue could come before FY29 and declines formal FY28 guidance |
| guidance_hcsl_epc_revenue_above_rs_1_500_cr_by_fy | Revenue >₹ 1500 Cr by FY28; EBITDA margin 8-10 % | FY28 | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-09 | ok | HCSL (EPC) medium-term aspiration |
| guidance_hfcl_exports_above_60_of_revenue_from_fy | exports >60% from FY27 | FY27 | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-09 | ok |  |
| guidance_hfcl_defence_revenue_fy28 | defence ₹1000-1500 Cr in FY28 | FY28 | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-09 | ok | Concall summary (Plan) says at least INR 2,000 crore next year; the two conflict, deck figure used |
| guidance_capex_fy27_and_fy28_incl_preform | ~₹700 Cr in FY27 and ~₹1200Cr in FY28 including preform as high level backward integration | FY27 and FY28 | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-09 | ok | Concall summary (Plan) says about ₹1,800 crore for fibre, cable and preform; the two conflict, deck figure used |
| guidance_roce | ROCE target : > 25% by FY28 | FY28 | screener/Q2FY27/ppt_Dec_2026.txt: p.20 | 2026-12-09 | ok |  |
| guidance_defence_revenue_fy27 | remain on track for about ₹500 crore of Defence revenue in FY27 | FY27 | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok | Plan summary says INR 500-600 crore this year in another bullet |
| guidance_connectivity_revenue_fy27_and_fy28 | Connectivity solutions revenue is expected to exceed INR 800 crores this year and rise to INR 2,000 crores next year | this year; next year | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok |  |
| guidance_fibre_and_cable_capacity | Optical fiber capacity is being expanded from 28 million to 38 million and then to 43 million | not stated | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok | Cable capacity from 39 million to 56 million and then 63 million fiber kilometers (same summary) |
| guidance_own_preform_on_stream | Management expects the company’s own preform to come on stream in late 2028 | late 2028 | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok |  |
| guidance_epc_segment_loss_path | expected to moderate to roughly INR 75 crores to INR 100 crores over the next two quarters | next two quarters | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok | From an EPC loss of about INR 121 crores in the current quarter; profit expected in first quarter of next year |
| guidance_fy28_revenue_formal_guidance | declined to provide formal FY28 guidance | FY28 | concall/Q2FY27/Pos_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.json | 2026-10-26 | ok | Statement only, no number; profile said none stated |
| guidance_debt | Debt reduction is expected to begin in the current year | current year | concall/Q2FY27/Plan_HFCL_Q2FY27_6ae01d1261c4c8ff4b3d30fb.jso | 2026-10-26 | ok | Statement only, no figure |

**Profile may be stale** (fetch agent, 2026-12-09): Aerospace business being acquired, unexecuted order book of around ₹1,600 Cr (p.12) (source screener/Q2FY27/ppt_Dec_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (earnings are lumpy and sit far above the 5-year average)', 'pb (book value is historic cost, not what the product and defence business earns)']
- reason: Equipment maker in an order and capacity upcycle: earnings are read against the 5-year average and the order book; the EPC business is being demerged into its own listed company and is valued apart.; follows: ai_dc/connectivity note section 4, equipment-makers track (equipment_upcycle default); adds an EPC (HCSL) part because of the demerger (rule 3); needs input: ['order_book_cover: order book is in valuation_inputs/kpis (deck p.13, p.14) but code does not compute order book / revenue', 'ex-EPC EPS: pe_on_5y_avg_eps and ev_ebitda_ttm are for the whole company (EPC included); pro-forma HFCL vs HCSL split exists for H1 FY27 only (deck p.19), carve-out accounts to follow', 'ev_ebitda_ttm: code uses FY26 EBITDA (no 4 consecutive quarters) and 31-Mar-26 net debt; H1 FY27 EBITDA and 30-Sep-26 cash are much newer, refresh when a 4-quarter TTM exists', 'aerospace acquisition (HASPL): consideration, stake and closing not in profile; add a part when disclosed', 'HCSL standalone value: HCSL is loss-making in H1 FY27, so P/E is not meaningful; its market value exists only after listing (expected around Q4 FY28)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 27660.3 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 684.3 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1233.83 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 606.3 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 28344.6 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 46.75 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 31.8803 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 87.54 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 2.0647 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.758 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 2.0647 (DB freeze 2026-12-04) |
| pb | 5.6556 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 27,660 cr; rank (trading universe) 310; GICS Integrated Telecommunication Services; last results 2026-10-19.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,727 cr | 565 cr | 12.0 | 313 cr | 2.42 | 13.3 | 0.27 | 206 cr | 23 cr |
| 2023 | 4,743 cr | 536 cr | 11.3 | 301 cr | 2.18 | 10.2 | 0.25 | 236 cr | -105 cr |
| 2024 | 4,465 cr | 510 cr | 11.4 | 330 cr | 2.33 | 9.3 | 0.25 | -45 cr | -455 cr |
| 2025 | 4,065 cr | 346 cr | 8.5 | 177 cr | 1.25 | 4.4 | 0.37 | 396 cr | -13 cr |
| 2026 | 4,949 cr | 606 cr | 12.2 | 312 cr | 2.15 | 7.0 | 0.39 | -378 cr | -723 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 868 cr; 1y / 3y TTM NI CAGR 3,016.487 / 41.621; quality comment: valid data
- Net debt Rs 684 cr at 31-Mar-26 (total debt 1,896 - cash 1,212, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,234 cr at 30-Sep-26; gross debt FY21 942, FY22 756, FY23 768, FY24 991, FY25 1,522, FY26 1,896. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.66; P/E 31.9; fwd P/E 1y / 2y 21.3 / 15.9
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth 49.277 / 100.207
- Price: close 180.74; change 1m / 3m / 6m / 1y -21.9% / -23.6% / -9.4% / 157.6%; distance from 52-week high -36.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 28.30% (-0.00 pp), MF 8.03% (-0.39 pp), FII 17.24% (1.50 pp), pledged 16.37%
- Street: 1 recommendations, buy ratio 1 (3m ago )
- Quant percentiles: quality 23.2012, STG 100, LTG 3.4175, value 58.5044, RS 1y 100, momentum 61.8694; bottom-quintile: quality [cutoff: 0.98185, got: 0.9581], ltg [cutoff: 0.638753, got: 0.509092], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 0 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 94.9153 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0535 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.3276 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | 57.8576 | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | 16.3716 | < 17.1442 (same) |
| MF holding, % | 8.0269 | >= 2.5 |
| default probability (SDP) | 0.1164 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:   in_asm,   . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.2186], change_3m [cutoff: -0.17797, got: -0.2362], in_asm, quality_score [cutoff: 0.98185, got: 0.9581], ltg_score [cutoff: 0.638753, got: 0.509092], .
Liquidity: avg Rs 186.9799 cr/day; % days 94.9153; one-mil % 0.0535; max 0.3276.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/HFCL/quarterly.csv` <- https://www.screener.in/company/HFCL/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 6 of 8** Jun 2025: screener -29 vs workbook -32.24; Sep 2025: screener 72 vs workbook 67.86; Dec 2025: screener 102 vs workbook 97.62; Mar 2026: screener 184 vs workbook 178.5

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1094.0 | -2.0 | 158.0 | 14.0 | 15.0 | 102.0 | 73.0 | 0.51 |
| Dec 2024 | 1012.0 | -2.0 | 152.0 | 15.0 | 21.0 | 100.0 | 73.0 | 0.51 |
| Mar 2025 | 801.0 | -40.0 | -37.0 | -4.6 | 14.0 | -105.0 | -83.0 | -0.56 |
| Jun 2025 | 871.0 | -25.0 | 28.0 | 3.3 | 15.0 | -45.0 | -29.0 | -0.22 |
| Sep 2025 | 1043.0 | -5.0 | 190.0 | 18.0 | 13.0 | 106.0 | 72.0 | 0.47 |
| Dec 2025 | 1211.0 | 20.0 | 228.0 | 19.0 | 17.0 | 138.0 | 102.0 | 0.64 |
| Mar 2026 | 1824.0 | 128.0 | 314.0 | 17.0 | 22.0 | 228.0 | 184.0 | 1.17 |
| Jun 2026 | 1915.0 | 120.0 | 414.0 | 22.0 | 31.0 | 332.0 | 246.0 | 1.49 |
| Sep 2026 | 2542.0 | 144.0 | 630.0 | 25.0 | 27.0 | 539.0 | 394.0 | 2.37 |

## 3. Return since the last rebalance

- ai_dc: -14.8% (2026-09-17 -> 2026-12-03); vs benchmark -20.9 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/HFCL/Q2FY27/`)

Call: 2026-10-26; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87009.pdf

**Summary**

Management said the quarter marked a clear inflection point, with the company delivering its best-ever Q2 performance as revenue rose 143.62% year on year and profitability surged more than fivefold in both PBT and PAT. They linked that strength to earlier investments in capacity, backward integration, technology products and global reach, saying those choices are now translating into stronger scale, operating leverage and visibility. A ₹28,900 crore order book provided multi-year revenue support, with a large share tied to hyperscalers, while demand was described as accelerating across AI infrastructure, hyperscale data centers and telecom networks. Management also highlighted defense and aerospace as a new growth engine, alongside plans for an ammunition complex in Andhra Pradesh. At the same time, they noted that execution remains critical, debt reduction is beginning, and the mix is shifting toward higher-value connectivity products that should support margins. Looking ahead, management raised FY27 revenue growth guidance to at least 80%, said the ₹10,000 crore revenue target could arrive before FY29, and declined formal FY28 guidance while expecting further revenue and profit improvement.

**Positives**

- **Record Quarterly Performance and Profitability Surge**: The company delivered its strongest quarterly performance to date, which management described as a defining milestone in its growth trajectory. Revenue rose sharply to ₹2,541.79 crore, up 143.62% year on year and 32.73% sequentially, while EBITDA increased to ₹658 crore and margins expanded to 25.89%, reflecting strong operating leverage. Profitability improved dramatically as Q2 FY27 PBT reached ₹538.60 crore and PAT ₹394.22 crore, and first-half PBT and PAT also surged materially, showing that earlier strategic investments are translating into meaningful earnings acceleration.
- **Strategic Investments Driving Scalable Growth**: Management said prior investments in capacity enhancement, backward integration, technology products, and global market access are now producing tangible business gains. The export business was a standout, growing approximately 493% year on year, and management attributed the current momentum to these structural initiatives rather than one-off effects. The company indicated that the operating model is becoming more scalable, with stronger visibility and a firmer foundation for sustaining revenue and profit growth.
- **Robust Order Book and Visibility Supporting Multi-Year Growth**: HFCL highlighted a very strong order book of ₹28,900 crore, providing multi-year revenue visibility and underpinning confidence that the current quarter is not a peak. Management said the pipeline is deep, with several opportunities at advanced stages that are expected to convert into orders over time, and noted that the order book is likely to strengthen further as new contracts are won. The business has also begun delivering against a large hyperscaler order and continues to add new orders even as execution proceeds, reinforcing visibility across both near-term and long-term revenue streams.
- **Raised FY27 Revenue Outlook and Earlier Achievement of Long-Term Targets**: Management sharply increased FY27 revenue growth guidance to at least 80%, up from earlier expectations, and said the company could reach its ₹10,000 crore revenue milestone earlier than FY29. The commentary indicated that current run-rate momentum and order execution are stronger than previously anticipated, while the company declined to provide formal FY28 guidance and instead emphasized improving performance versus the current quarter, year, and half year. This reflects a materially more optimistic revenue trajectory supported by business visibility and capacity expansion.
- **Capacity Expansion and Product Mix Shift to Higher-Value Connectivity Solutions**: The company is expanding optical fiber capacity from 28 million to 38 million and then 43 million, while cable capacity is increasing from 39 million fiber kilometers to 56 million and then 63 million. At the same time, HFCL is broadening its portfolio into higher-value connectivity solutions and data-center products, with this segment expected to scale from above ₹800 crore this year to about ₹2,000 crore next year. Management expects the changing mix toward higher-demand products and improved utilization to support both revenue growth and margin expansion over time.
- **Margin Expansion Potential from Mix Improvement, Pricing, and Backward Integration**: Management expects margins to improve gradually as the business mix shifts toward connectivity solutions and higher-fiber-capacity cables, which carry better realizations than telecom products. Pricing trends were described as becoming more favorable, with both supplier and customer contracts resetting periodically and recent price movements skewing upward. The company also sees a longer-term margin uplift from backward integration, including its own preform planned for late 2028, which should further strengthen profitability and reduce cost dependence.
- **Strong Data Center and Telco Demand Outlook**: HFCL sees sustained demand from AI infrastructure, hyperscale data centers, and telecom networks, with management arguing that AI is making data centers a necessity rather than a discretionary spend. The company does not expect higher U.S. rates to materially slow demand and believes growth will broaden beyond North America into Europe, Asia, and India. Telco fiber demand is also expected to recover after a two-year pause, with concrete inquiries already coming in and the possibility of large orders from carriers.
- **Defense and Aerospace Emerging as a Major Second Growth Engine**: The company is converting years of indigenous defense R&D and qualification into orders and deliveries, positioning defense and aerospace as a major new growth pillar. Recent execution includes successful delivery of the second batch of Thermal Weapon Sights for AK-203, while the aerospace acquisition brings an unexecuted order book of about ₹1,600 crore that adds immediate visibility. Management expects this segment to contribute about ₹500 crore of defense revenue in FY27 and sees significant further upside from additional opportunities, exports, and future manufacturing capacity.
- **Long-Term Defense Capacity Buildout and New Manufacturing Platform**: HFCL is setting up an ammunition manufacturing complex in Andhra Pradesh after receiving 1,000 acres of land, which should broaden the company’s defense manufacturing footprint. Management said the site is expected to begin generating revenue in about two years and has already been linked to an 800,000-unit multi-mode hand grenade tender. The planned facility, together with the aerospace acquisition, is intended to strengthen the defense platform and support a larger contribution from the segment in the coming years.
- **Healthy Execution Momentum and Sustained Future Growth Potential**: Management repeatedly emphasized that the current performance is not viewed as a peak but as the start of a sustained growth phase. The company expects sequential revenue growth in the next quarter and continued improvement into next year as existing orders are executed, capacity expands, and more pipeline opportunities convert into contracts. The closing tone remained constructive, with management expressing confidence that the business cycle is favorable and that revenue and profitability should remain sustainable going forward.

**Negatives**

- **EPC delayed billing and pre-revenue cost pressure**: The EPC business is under clear near-term pressure because costs are being incurred before revenue can be recognized. BharatNet-related work and AMC activity have created losses as billing is delayed by milestone completion, verification, and approval processes, leaving expenses on the books ahead of invoices. Management expects some deferred bills to be raised soon and sees relief once the BSNL-led AMC contract is approved, but the current pattern has already hurt profitability and remains dependent on execution and approval timing.

**Plans / guidance**

- Management expects export-led growth to remain a key driver, with exports already up approximately 493% year on year, and believes the company can sustain its revenue and profitability trajectory as business visibility improves.
- HFCL expects its order book to strengthen further as the current pipeline converts into orders, supported by long-term agreements and firm commitments from large, financially strong global technology customers.
- Management raised FY27 revenue growth guidance to at least 80%, up from the earlier 20% aspiration and the 40% revision after Q1, and said current momentum could bring the ₹10,000 crore revenue milestone well before FY29.
- The company plans to invest approximately ₹1,800 crore in optical fiber, cable and preform manufacturing to expand capacity and deepen integration, while its advanced cable portfolio and data center connectivity capabilities continue to progress.
- Defense and aerospace are being positioned as a major second growth engine, with management expecting the segment to remain on track for about ₹500 crore of Defence revenue in FY27 and to pursue additional large opportunities beyond the acquisition.
- The aerospace business being acquired carries an unexecuted order book of approximately ₹1,600 crore, is expected to close in the current quarter, and should begin contributing revenue upon consolidation.
- Management expects the defense business to scale from INR 500-600 crore this year to at least INR 2,000 crore next year and INR 5,000 crore within three years, supported by export orders and indigenously developed products.
- The company is setting up an ammunition manufacturing complex in Andhra Pradesh, with 1,000 acres already allotted by the state government, construction expected to start soon, and revenue contribution expected in about two years.
- HFCL has already bid for 800,000 multi-mode hand grenades to be manufactured at the Andhra Pradesh site and expects the new facility to strengthen the Defense and Aerospace platform over the coming years.
- Management expects growth momentum to continue over the next six to seven years and beyond, with the aim of converting the current opportunity into sustained revenue growth, stronger profitability and lasting stakeholder value.
- The company expects its margin profile to improve as the mix shifts toward connectivity solutions and higher-fiber-capacity cables, with limited supplier competition and rising volumes supporting pricing power.
- Cable and fiber optic revenues are expected to increase as capacity expands, and management said EBITDA and PBT margins should rise modestly from current levels over time.
- Optical fiber capacity is being expanded from 28 million to 38 million and then to 43 million, while cable capacity is increasing from 39 million fiber kilometers to 56 million and then to 63 million fiber kilometers.
- Management expects the company’s own preform to come on stream in late 2028, and said this backward integration should significantly strengthen the margin profile.
- The company is installing higher-capacity connectivity solutions and introducing additional products beyond fiber-based offerings, including products used inside data centers.
- Connectivity solutions revenue is expected to exceed INR 800 crores this year and rise to INR 2,000 crores next year, reinforcing stronger top-line growth.
- The company expects the current capacity expansion, improving utilization, backward integration and connectivity solutions to support both margin improvement and higher bottom-line growth.
- Revenue is expected to grow sequentially in Q3 versus the current quarter and continue growing into next year as capacity expands and orders already in hand convert into sales.
- The company expects the order book to keep growing rather than remaining static, with more orders still coming in and being added to the pipeline as execution continues.
- Management said the INR 29,000 crore order book will be delivered across a broad timeline, with some orders completing in 4 to 6 months and others stretching 3 to 5 years, including contracts now being discussed for the next 4 to 5 years.

**Delivered this quarter (executed actions)**

- {'action': 'Q2 FY27 delivered HFCL’s strongest quarterly performance to date, with consolidated revenue rising to ₹2,541.79 crore, EBITDA increasing to ₹658.00 crore, EBITDA margin expanding to 25.89% (up 640 basis points year on year and 264 basis points sequentially), and PAT margin reaching 15.51%.'}
- {'action': 'Quarterly profitability improved sharply, with Q2 FY27 consolidated PBT increasing to ₹538.60 crore and PAT rising to ₹394.22 crore, while first-half FY27 PBT reached ₹870.12 crore and PAT increased to ₹639.86 crore versus ₹61.64 crore and ₹42.62 crore, respectively, in the prior year.'}
- {'action': 'Revenue grew 143.62% year on year and 32.73% sequentially to ₹2,541.79 crore, while EBITDA increased 223.55% year on year and 47.78% quarter on quarter to ₹658.00 crore, reflecting strong operating leverage.'}
- {'action': 'Management said the improved results were driven by prior investments in capabilities, capacity enhancement, backward integration, world-class technology products, and global market access, which are now translating into meaningful business growth.'}
- {'action': 'Export performance increased by approximately 493% year on year, demonstrating strong commercial traction from HFCL’s strategic initiatives.'}
- {'action': 'The company ended the period with an order book of ₹28,900 crore, and management highlighted that it had increased from about ₹26,000 crore despite roughly ₹2,500 crore of deliveries, with about ₹5,500 crore of orders received against that supply.'}
- {'action': 'HFCL reported that customer demand is accelerating across AI infrastructure, hyperscale data centres and telecom networks, with telco inquiries beginning to materialize again after a weak period.'}
- {'action': 'The company has begun executing deliveries against the USD 1.1 billion hyperscaler order and confirmed that additional hyperscaler orders are already in hand.'}
- {'action': 'Fiber operations are running at 100% capacity, while cable utilization varies by product mix but is effectively being utilized at 100% on a revenue basis.'}
- {'action': 'Optical fiber capacity has been expanded from 28 million to 38 million and then 43 million, and cable capacity has increased from 39 million fiber kilometers to 56 million and then 63 million fiber kilometers.'}
- {'action': 'The preform expansion is progressing from 300 metric tons to 600 metric tons, with management stating there is no material headwind despite 2–3 months of machine supply delays and that the October 2028 timeline remains unchanged.'}
- {'action': 'The 600 MT preform capacity will cover only about half of the planned 45 million fiber-kilometer requirement, with the balance to be sourced from external suppliers under long-term contracts.'}
- {'action': 'The company said it is already supplying connectivity solutions inside data centres and has started generating revenue from this business after obtaining certification.'}
- {'action': 'Quarter-on-quarter connectivity growth was driven by higher volumes and improved realizations, and management indicated that Q2 interconnect revenue was around ₹300 crore with full-year connectivity revenue expected to be about ₹800 crore.'}
- {'action': 'Defence and Aerospace continued to be converted from R&D into orders and deliveries, including successful trials for indigenously developed products such as Foliage Penetration Radar, Drone Detection Radar and Ground Surveillance Radar.'}
- {'action': 'In September, HFCL successfully delivered the second batch of Thermal Weapon Sights for AK-203 to the Indian Defence Forces.'}
- {'action': 'The aerospace acquisition carries an unexecuted order book of approximately ₹1,600 crore and is expected to contribute to consolidated revenue after closing this quarter.'}
- {'action': 'Management said the Defence business is on track to contribute roughly ₹500 crore of revenue in FY27, with a longer-term ambition of INR 500–600 crore this year, at least INR 2,000 crore next year, and INR 5,000 crore over the next three years.'}
- {'action': 'HFCL has received 1,000 acres of land in Andhra Pradesh and has begun setting up an ammunition manufacturing complex to strengthen its defence platform.'}
- {'action': 'The company said its pricing environment is supported by annual or 18-month customer and supplier contract resets, which allow commercial adjustments and help pass through changes.'}
- ... more in `stocks/HFCL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described the quarter as a record start to FY27, marked by sharp operating improvement and a much stronger growth outlook. Revenue rose to Rs. 1,914.98 crore, EBITDA more than tenfold to Rs. 445.27 crore, and EBITDA margin expanded to 23.25%, while the order book reached an all-time high of about Rs. 26,665 crore, giving management visibility into future execution. Alongside the standout quarter, the company raised its FY27 revenue growth aspiration to 40% and above from 20%, citing healthy order inflows, favorable industry conditions and traction across multiple businesses rather than any single large order. Management emphasized that the margin step-up reflects structural business quality, supported by product mix, exports, operating leverage and innovation, and said telecom margins near 30% can be sustained under long-term contracts. They also outlined a broad investment cycle across data center connectivity, fiber, preforms and defence, including capex of about INR640 crore this year and INR615 crore next year. Near term, the company expects defence revenue to begin contributing from Q2 and reiterated a disciplined, conservative approach to delivery.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.7** (previous 8.8 at 2026-09-07); NA: none; caps: none; sector label: Telecom equipment and optical fiber/cable manufacturing with EPC/defence exposure

**MGS (management narrative): 9** (previous 9)
- FY27 revenue growth guidance explicitly raised to at least 80%, with management indicating ₹10,000 crore revenue could be achieved before FY29
- Order book disclosed at ₹28,900 crore, up from ~₹26,000 crore even after ~₹2,500 crore of deliveries, with ~₹5,500 crore of new orders added
- Execution commenced on the USD 1.1 billion hyperscaler order, with additional hyperscaler orders already in hand
- Record Q2 FY27 delivery: revenue ₹2,541.79 crore (+143.62% YoY), EBITDA ₹658 crore (margin 25.89%), PAT ₹394.22 crore — evidencing operating leverage
- Capacity already ramped: optical fiber to 43 million and cable to 63 million fiber-km; fiber and cable operations effectively at 100% utilization
- Exports grew ~493% YoY; connectivity solutions revenue started and tracking ~₹800 crore FY run-rate, with management targeting ~₹2,000 crore next year
- Defence/aerospace engine building with an unexecuted order book of ~₹1,600 crore from the acquisition and deliveries underway (e.g., Thermal Weapon Sights)

**RSS (risks from the call): 7** (previous 7)
- EPC segment incurred a loss of ~₹121 crore in Q2 due to delayed billing (BharatNet, AMC) where costs are incurred before revenue recognition
- Billing depends on milestone verification/approvals; management expects BSNL AMC approval within ~1 week to 10 days to unlock revenue
- Management guides EPC losses to moderate to ~₹75–100 crore over the next two quarters, turning profitable by Q1 next year — mitigation articulated but unproven
- Company states insulation from preform spot price spike (~USD 300/kg) via predetermined long-term supply contracts
- Debt reduction is beginning, with leverage expected to decline over time, reducing balance sheet risk
- No legal, regulatory, or governance actions acknowledged on the call; risks framed as execution/working-capital timing within the EPC sub-segment

**BOS (brokers' opinion): 9** (previous NA)
- Both brokers reiterate Buy with substantial upside: Arihant TP INR 495 vs CMP 265 (+86.8%); Nuvama TP raised to INR 410 vs Price 269
- Named, dated catalysts: preform backward-integration commissioning targeted Oct-2028; cable capacity rising toward ~63mn fibre‑km by Jul-28; fibre capacity roadmap to 43mn fibre‑km
- Large, specific order book (~INR 28,911cr/289bn) highlighted as export-led and hyperscaler-driven, providing clear revenue-conversion visibility
- Management upgraded FY27 revenue guidance to at least ~80% YoY and brought forward the INR100bn revenue milestone — corroborated across both brokers
- Defence & Aerospace acquisition closing expected Q3FY27E with executed order book ~INR 1,600–1,800cr; defence revenue targeted ~INR 20bn in FY28, offering a second growth engine
- Margin uplift tied to higher-value connectivity solutions and improved OFC realisations, with working-capital improvement turning OCF positive in H1FY27 per Nuvama (INR 4.6bn)

**BRS (brokers' risks): 7** (previous NA)
- EPC/turnkey segment stress flagged as material: Arihant cites Q2FY27 EPC loss of ~INR 121cr and ongoing restructuring; persistence would impair profitability and deleveraging
- Execution/commissioning risk on large capex: preform and cable capacity timelines into Oct-2028; Nuvama notes machinery-sourcing delays could slip schedules
- Demand and concentration risk: hyperscaler/AI data-centre capex moderation or reversal of supply–demand tightness could hurt volumes/realisations; order concentration under NDA highlighted
- Raw-material availability/price volatility (preform, germanium) specifically cited as margin risks; volatile spot preform prices could pressure costs
- Certification/qualification delays for data-centre products could slow commercialisation and delay the mix-led margin thesis
- Despite these risks, broker sentiment is aligned on Buy with raised targets and no governance/regulatory flags, indicating risks are viewed as real but manageable

**NPS (news positives): 8** (previous 9)
- Record Q2 FY27 results: revenue ₹2,541.79 crore (+143.6% YoY), EBITDA ₹658 crore (+223.6% YoY), PAT ₹394.22 crore (+448% YoY), EBITDA margin 25.89% — repeatedly reported as the company’s best-ever quarter (2026-10-19, 2026-11-09, 2026-11-23)
- Order book of ~₹28,900–28,911 crore providing 6–7 years of visibility, with management guiding at least 80% revenue growth in FY27 versus FY26 (2026-10-19 to 2026-11-23 coverage)
- Announced ~₹1,800 crore capacity expansion in optical fibre/cable/preform (part of ~₹3,000 crore total by FY28-29) to support growth and backward integration (2026-09-14 and 2026-09-16)
- Secured new export orders of ₹834 crore for optical fibre cables, expanding international business (2026-11-12)
- Signed a three-year OFC supply agreement worth ~$244 million (~₹2,329 crore) with a global MNC, bolstering medium-term revenue (2026-09-07)

**NNS (news negatives): 6** (previous 10)
- Placed under Long-Term Additional Surveillance Measure Stage 4 (LT ASM-4) by the exchanges due to abnormal volatility/high concentration/speculation (2026-10-06)
- Categorised in BSE ‘T’ group/Trade-to-Trade (delivery-only) segment, restricting intraday trading (2026-09-16 and reiterated 2026-11-23)
- Multiple 5% lower-circuit days and sharp drawdowns: down ~14% in a week and ~29% in a month by 2026-11-25; ~34% off October highs amid volatility (2026-11-02, 2026-11-23, 2026-11-25)
- Technicals turned negative with price below 20- and 50-day SMAs and a bearish crossover indicating heightened near-term selling pressure (2026-11-25)

## 6. Broker reports (S3 `aiBrokerReport_output/HFCL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Nuvama Institutional Equities, 2026-10-19** (Q2FY27): Buy; TP 410 (previous 380); CMP 269  [`Main_HFCL_Q2FY27_ce34e6e03363c57d45bfc8b2.json`]

Thesis: HFCL is positioned to benefit from a structural upcycle in optical connectivity driven by AI-led data-centre investments and global network expansion, and management has guided materially higher revenue growth with an earlier-than-planned path to the INR100bn milestone. The company is shifting to a product-led, export-oriented model with growing contribution from higher-value connectivity solutions and improving OFC realisations, and capacity additions across optical fibre, OFC and planned backward integration into preforms should bolster supply resilience. The emerging Defence & Aerospace business and the proposed aerospace acquisition provide diversification and a medium-term revenue pipeline, supporting the investment case if execution and order conversion remain on track.

Catalysts: Record order book (exports-led) providing revenue visibility; Management raising FY27 revenue guidance and earlier target date for INR100bn milestone; Strong hyperscaler-driven export demand for telecom products; Capacity additions across optical fibre, OFC and preform manufacturing (backward integration); Defence & Aerospace acquisition and order book expansion; Margin improvement from higher-value connectivity solutions and product mix; Improved working capital leading to stronger operating cash flow

Risks: Moderation in AI/data-centre capex; Reversal of industry supply-demand tightness; Delays in HFCL's preform and cables capacity completion; Availability/volatility in key raw-materials

**Arihant Capital Markets Ltd, 2026-10-21** (Q2FY27): Buy; TP 495 (previous 506); CMP 265  [`Main_HFCL_Q2FY27_ee0a65ad24747382a849f59d.json`]

Thesis: HFCL is transitioning to a data-center-led, higher-realisation telecom products business anchored by a large executed order book, and the analyst view is a Buy because management has upgraded growth guidance and the company is scaling capacity and backward-integration to protect margins. The thesis rests on converting a large OFC and data-center interconnect order backlog into revenue while preform backward integration and higher-capacity fiber mixes sustain expanded EBITDA margins. The defense and aerospace acquisition and executed order book are viewed as a de-risking second growth engine that should provide medium-term revenue visibility and higher-margin revenue. The call therefore depends on execution of capacity expansion, timely commissioning of preform integration and conversion of the order book into billed revenue; if these fail, margin and cash-flow outcomes would disappoint and the valuation would need to be re-rated.

Catalysts: Conversion of an order book of ~INR 28,900cr into revenues; Hyperscaler demand and continued strong OFC/data-center order inflows; Capacity expansion to target cable/fiber kilometers (cable capacity doubling toward ~63mn fiber km by Jul-28); Preform backward-integration (commissioning targeted Oct-2028) reducing raw-material cost pressure; Defense/aerospace acquisition closing (expected Q3FY27E) and executed order book of ~INR 1,600-1,800cr; Management-upgraded guidance (at least ~80% YoY growth guidance for FY27E) and delivery against that guidance; Price-reset contract clauses insulating margins from spot inflation

Risks: Geopolitical disruption; Germanium availability constraints; Hyperscaler capex sensitivity to interest rates; Pace of telco demand revival; EPC milestone-linked billing delays (BharatNet) and pending Army AMC/BSNL approval; Volatile spot preform prices and preform inflation; Execution risk on large capex and capacity commissioning; Order-concentration risk with hyperscalers (large share under NDA); Uncertainty around EPC restructuring and potential continued EPC losses; Certification and product-specific qualification delays for data-center products

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/HFCL/screener/Q2FY27/ppt_Dec_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-09 [Board Approval of Demerger of EPC and System Integration Business; +0.7/-0.1]: HFCL Ltd's board has approved the demerger of its EPC (Engineering, Procurement, and Construction) and System Integration business into a separate entity named HFCL Connectivity Systems Limited. This strategic move aims to streamline operations by segregating the connectivity systems business, potentially enhancing focus and operational efficiency within each segment.
- 2026-12-07 [Aircraft Components Manufacturing Facility Proposal; +0.75/-0.05]: HFCL Ltd's unit HASPL has proposed establishing a 40 billion rupees aircraft components manufacturing facility in Telangana, India. This initiative indicates HFCL's strategic expansion into the aerospace manufacturing sector, potentially enhancing its product portfolio and tapping into the growing demand for aircraft components within India.
- 2026-11-25 [HFCL Stock Correction and Technical Analysis; +0.15/-0.65]: HFCL's stock experienced a significant correction, hitting a 5% lower circuit for the second time in a week. The stock declined 14% in a week, 29% in a month, and 29% over three months, despite a 140% gain over the past year. This correction follows a spectacular rally driven by strong demand for optical fibre cables, increasing telecom infrastructure investments, AI, hyperscale data centers, stro
- 2026-11-23 [Strong Financial Performance & Growth Outlook; +0.9/-0.05]: HFCL reported robust financial results for Q2 FY27, with consolidated revenue increasing 143.6% year-on-year to Rs.2,541.79 crore, EBITDA growing 223.6% to Rs.658 crore, and net profit surging 448% to Rs.394.22 crore, achieving an EBITDA margin of 25.89%. The company maintains a substantial order book of approximately Rs.28,911 crore, ensuring strong revenue visibility. Management anticipates sign
- 2026-11-23 [Analyst Views & Investment Considerations; +0.4/-0.3]: Financial analysts generally hold a positive view on HFCL, highlighting its strong Q2 profitability, diversified business portfolio, and robust management growth outlook. While some experts suggest Sterlite Technologies for investors with a higher risk appetite, HFCL is often favored for a more balanced investment approach. However, analysts also caution investors to monitor potential risks, inclu
- 2026-11-23 [Stock Performance & Market Volatility; +0.1/-0.6]: HFCL's shares recently experienced a significant fall, slipping 34% from their October 2026 highs and hitting a lower circuit. This decline occurred amidst a broader global sell-off in AI-related stocks and intensified concerns over AI valuations. Despite this recent downturn, the stock had previously demonstrated strong growth, surging 372% in calendar year 2026. Currently, HFCL shares are catego
- 2026-11-23 [Industry Tailwinds & Strategic Positioning; +0.85/-0.05]: HFCL is strategically positioned to benefit from the increasing global demand for optical fibre cables, driven by key industry trends such as AI-led hyperscale data centers, cloud computing, 5G deployments, and Fiber-to-the-Home (FTTH) expansion. The global optical fibre cable industry is recovering from a previous slowdown, with demand accelerating in FY26, particularly from AI data centers which
- 2026-11-12 [Securing Export Orders for Optical Fiber Cables; +0.9/-0.0]: HFCL Ltd has successfully secured new export orders totaling 8.34 billion Rupees for its optical fiber cables. This indicates a significant expansion of the company's international business and potential for revenue growth from global markets.
- 2026-11-09 [Ambitious Growth Strategy, Investments, and Diversification; +1.0/-0.0]: HFCL has outlined an ambitious growth trajectory, projecting at least 80% revenue growth in FY27 and aiming to reach Rs. 10,000 crore in revenue significantly ahead of its FY29 target. The company boasts a substantial order book exceeding Rs. 28,900 crore, providing multi-year revenue visibility. To support this growth, HFCL plans to invest approximately Rs. 1,800 crore in expanding its optical fi
- 2026-11-09 [Share Price Decline and Technical Outlook Despite Strong Fundamentals; +0.0/-0.8]: Despite reporting record Q2 profits and an optimistic growth outlook, HFCL's shares experienced a significant decline, locking in a 5% lower circuit and falling 21% over the past month. Technical analysts note potential 'bull-trap' patterns and caution that the stock is trading near a crucial support level of Rs. 200. A decisive break below this level could trigger further weakness towards Rs. 160
- 2026-11-09 [Strong Financial Performance and Growth Drivers; +1.0/-0.0]: HFCL reported its best-ever quarterly performance in Q2 FY27, with consolidated net profit surging multi-fold to Rs. 394.22 crore and revenue more than doubling to Rs. 2,541.79 crore. The company's PAT margin expanded significantly to 14.36%. This robust performance was primarily driven by strong demand for optical fibre cables, particularly from AI data centers, alongside growing opportunities in
- 2026-11-02 [Robust Order Book and Future Growth Outlook; +0.9/-0.0]: HFCL reported a strong order book of ₹28,900 crore as of Q2FY27, providing multi-year revenue visibility, with additional orders in the pipeline. The company anticipates accelerating demand in AI infrastructure, hyperscale data centers, and telecom networks, with international market opportunities converting into firm contracts. HFCL's strategic investments in technology, customer relationships, a
- 2026-11-02 [HFCL Shares Hit Lower Circuit Amidst Broader Market Correction; +0.1/-0.7]: HFCL shares experienced a 5% lower circuit on the BSE for two consecutive days, correcting 22-25% from their 52-week highs. This occurred in an otherwise firm market. Despite this recent correction, HFCL's market price has more than doubled (up 151%) thus far in calendar year 2026, significantly outperforming the BSE Sensex.
- 2026-10-19 [Strong Q2 FY27 Financial Performance and Positive Outlook; +1.0/-0.0]: HFCL Ltd reported its 'best-ever quarterly performance' in Q2 FY27, leading to its shares hitting a 5% upper circuit for two consecutive sessions and a significant year-to-date gain of 290-300%. The company's consolidated Profit After Tax (PAT) surged by 448.14% year-on-year to ₹394.22 crore, with PAT margin expanding by 862 basis points to 15.51%. Revenue from operations grew by 143.6% year-on-ye
- 2026-10-06 [Strong Financial Turnaround & Order Book Growth; +0.95/-0.0]: The company returned to profitability in Q1FY27, reporting a net profit of Rs. 245.64 crore compared to a loss in the prior year. Revenue more than doubled to Rs. 1,914.98 crore during the quarter. HFCL also achieved its highest-ever order book of Rs. 26,665 crore, which is nearly five times its FY26 revenue, indicating a robust growth outlook and contributing to the recent stock rally.
- 2026-10-06 [Extension of Nivetti Systems Stake Sale Deadline; +0.1/-0.1]: HFCL's proposed sale of its entire stake in Nivetti Systems Private Limited has seen its completion deadline extended from September 30, 2026, to on or before December 31, 2026, via an addendum to the Share Purchase Agreement. No revised transaction value or additional financial details were disclosed.
- 2026-10-06 [Exceptional Stock Performance & Technical Outlook; +0.9/-0.05]: HFCL shares have experienced a significant rally, hitting a 5% upper circuit and reaching a new 52-week high. The stock has surged 338% from its 52-week low and delivered a multibagger return of 245% year-to-date, significantly outperforming the broader market. Technical analysis indicates a strengthened setup, breaking resistance levels, with immediate support at Rs. 250-255 and upside targets pr
- 2026-10-06 [Regulatory Surveillance (LT ASM-4); +0.05/-0.85]: Due to the sharp rise in share price and abnormal price volatility, high concentration, or heavy speculation, HFCL has been placed under Long-Term Additional Surveillance Measure Stage 4 (LT ASM-4) by exchanges.
- 2026-10-01 [Exceptional Stock Performance & Bullish Technical Indicators; +0.85/-0.1]: HFCL's stock has demonstrated remarkable strength, hitting a 5% upper circuit for three consecutive days and achieving a 16% gain in three sessions. It has delivered a 245% multibagger return in 2026, significantly outperforming the Nifty 50. Technical analysis indicates a sustained broader uptrend, robust buying interest at support levels (Fibonacci retracement, 100-day EMA), and renewed bullish 
- 2026-10-01 [Significant Financial Turnaround & Record Order Book; +0.95/-0.0]: HFCL achieved a substantial financial turnaround in Q1FY27, reporting a net profit of ₹245.64 crore compared to a net loss of ₹29.30 crore in the prior year (Q1FY26). Revenue more than doubled to ₹1,914.98 crore. Crucially, the company secured its highest-ever order book of ₹26,665 crore, which is nearly five times its FY26 revenue, providing strong revenue visibility and indicating robust future 
- 2026-09-29 [HFCL Ltd Annual Shareholders Meeting Scheduled; +0.0/-0.0]: HFCL Ltd is scheduled to hold its Annual Shareholders Meeting on September 29, 2026, at 11:00 AM. This event is listed as part of the broader diary of economic and corporate events in India for that date.
- 2026-09-16 [HFCL Stock Price Drop and T2T Segment Listing; +0.1/-0.7]: HFCL shares were locked in a 5% lower circuit at ₹210.75, representing an 18% decline from its record high of ₹257 touched on August 31, 2026. The stock is currently trading in the 'T' group (Trade to Trade segment), which mandates delivery-based transactions and prohibits intraday trading. Despite this recent correction, the stock had seen a significant 142% increase year-to-date.
- 2026-09-16 [HFCL's Significant Capacity Expansion for Optical Fiber & Connectivity; +0.9/-0.0]: HFCL's Board of Directors approved a substantial capital expenditure of ₹1,800 crore for enhancing its Optical Fiber, Optical Fiber Cable, and Preform manufacturing capacities. This includes an additional ₹820 crore on top of ₹980 crore previously approved. The company also plans a total investment of ₹3,000 crore by FY2028-29, funded through internal accruals and/or debt, for capacity additions. 

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC / enterprise revenue** (`dc_enterprise_revenue`, shared; ai_dc / connectivity): Nxtra MW and revenue (Bharti); data / enterprise segment (Tata Comm). row in B:  as printed (Q2 FY27, not_disclosed)
- **Order book (equipment makers)** (`order_book`, shared; ai_dc / connectivity): order book; DC/optical share. row in B: 28,911 Rs cr (30-Sep-26, ok)
- **Margin** (`ebitda_margin`, shared; ai_dc / connectivity): EBITDA margin trend. row in B: 24.75% % (H1 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

