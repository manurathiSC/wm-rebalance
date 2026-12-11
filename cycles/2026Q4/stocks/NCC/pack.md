# NCC: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**NCC Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NCC/`.

- **infra** (SCTR_0005): held, start weight 6.54%; sub-sector **epc** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/NCC.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: NCC
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/NCC/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (quarter and half-year ended 30-Sep-2026); standalone and consolidated", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/NCC/concall/Q2FY27/OverallSummary_NCC_Q2FY27_6af686a3513529a3b5f85ebb.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/NCC/concall/Q2FY27/Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27 (YTD to Oct-26 in part)", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/NCC/concall/Q2FY27/Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-10}
  - {path: "cycles/2026Q4/stocks/NCC/concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json", kind: concall_summary, period: "Q2 FY27 / FY27 and FY28 guidance", doc_date: 2026-11-10}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "Core is EPC construction across seven verticals (standalone Rs 4,917 cr = 82% of Q2 FY27 consolidated revenue from operations (d) 4,917 / 6,015). Pachhwara mine developer-operator (14%) is a commodity_miner-type MDO, and smart metering is a DBFOOT annuity (4.2%). Real estate is under 1%."
template_fit_source: "deck p.13 (revenue by entity); deck p.27 (Pachhwara); deck p.29 (smart metering model); deck p.28 (real estate)"
segments:
  - {name: "Construction (NCC Limited standalone): buildings, transportation, water and environment, electrical T&D, railways, irrigation", what_it_does: "EPC across seven verticals; order book Rs 80,167 cr consolidated at 30-Sep-26", share: "82% of Q2 FY27 consolidated revenue from operations (d) 4,917 / 6,015", base: "consolidated, Q2 FY27", source: "deck p.6, p.7, p.13"}
  - {name: "Pachhwara Coal Mining (51%, material subsidiary)", what_it_does: "mine developer and operator (MDO) for WBPDCL, Pachhwara North, Jharkhand; rated 15 MTPA; 30-year life; project cost Rs 50,000 cr (current price)", share: "14% of Q2 FY27 consolidated revenue from operations (d) 843 / 6,015", base: "consolidated, Q2 FY27", source: "deck p.5, p.13, p.27"}
  - {name: "Smart metering (NCC Quantum Technologies, 100%; two MSEDCL SPVs in Maharashtra; Bihar NBPDCL contract executed directly by NCC Limited and reported in construction)", what_it_does: "DBFOOT annuity model under RDSS/AMISP; capex funded by mobilisation advance, equity and project debt; per-meter payments over concession", share: "4.2% of Q2 FY27 consolidated revenue from operations (d) 253 / 6,015 (Maharashtra SPVs only); 6% of FY26 group revenue", base: "consolidated, Q2 FY27 and FY26", source: "deck p.5, p.13, p.29, p.30"}
  - {name: "Tunnels (GMLR tunnel JV, 51%)", what_it_does: "tunnelling in Mumbai; TBM operations started in Q2 FY27", share: "4.2% of Q2 FY27 consolidated revenue from operations (d) 250 / 6,015", base: "consolidated, Q2 FY27", source: "deck p.5, p.13, p.33"}
  - {name: "Real estate (NCC Urban Infrastructure, 80%)", what_it_does: "residential development in Bengaluru, Hyderabad, Chennai, Ranchi, Mumbai; NCC Urban Retreat, Hennur Road", share: "0.7% of Q2 FY27 consolidated revenue from operations (d) 44 / 6,015 (deck p.13)", base: "consolidated, Q2 FY27", source: "deck p.5, p.13, p.28"}
  - {name: "Hyderabad investment property (under construction, Rs 107 cr)", what_it_does: "linked to a Hyderabad project stopped midway after developer problems; RERA hold or cancellation; before NCLT", share: "not_in_this_document", base: "n/a", source: "concall: Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json (Stalled Hyderabad project)"}
  - {name: "Vizag land sale (asset sold)", what_it_does: "Rs 270 cr receivable from the land sale; full recovery expected by end of Q4 FY27", share: "not_in_this_document", base: "n/a", source: "concall: Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json; Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {name: "Jal Jeevan Mission (JJM) and BharatNet, AP Capital City work (within construction)", what_it_does: "government water and fibre projects; JJM backlog excluding O&M Rs 5,412 cr; current JJM projects about Rs 2,128 cr; legacy portfolio about Rs 3,200 cr to be substantially completed by Mar-27; H1 JJM receipts about Rs 1,720 cr", share: "not_in_this_document", base: "n/a", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json; Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {name: "Amrapali project", what_it_does: "named in the concall Plan as capital-intensive (may need extra FY28 capex); the pack does not describe it", share: "not_in_this_document", base: "n/a", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json (FY28 capex bullet)"}
company_leads_with:
  - {fact: "Q2 FY27 consolidated revenue Rs 6,042 cr, +32% YoY, highest second-quarter revenue in company history; EBITDA Rs 528 cr, +34% YoY; PAT attributable Rs 184 cr, +19% YoY", period: "Q2 FY27", base: consolidated, source: "deck p.10, p.12; concall: OverallSummary_NCC_Q2FY27_6af686a3513529a3b5f85ebb.txt"}
  - {fact: "Order book Rs 80,167 cr at 30-Sep-26, +11% YoY; Q2 inflow Rs 4,838 cr; year-to-date inflow Rs 11,108 cr including October additions, against FY27 guidance of Rs 22,000-25,000 cr", period: "30-Sep-26 / Oct-26", base: consolidated, source: "deck p.6, p.10, p.32; concall: Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {fact: "FY27 guidance retained: revenue growth 8-10%, EBITDA margin 8.5-9%, order inflow Rs 22,000-25,000 cr; H1 revenue growth 21%", period: "FY27", base: consolidated, source: "deck p.32; concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {fact: "Smart metering: about 4 mn of about 8 mn meters installed by 30-Sep-26 (about 50%); three contracts combined Rs 8,080 cr, basis to be confirmed", period: "30-Sep-26", base: "n/a", source: "deck p.29, p.33"}
  - {fact: "Collections better: trade receivables Rs 2,697 cr from Rs 3,055 cr in Q1 FY27; receivable days 53 from 68; unbilled revenue Rs 7,175 cr from Rs 7,414 cr", period: "30-Sep-26 vs 30-Jun-26", base: standalone, source: "deck p.22, p.23; concall: Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {fact: "Working capital pressure: retention money Rs 2,547 cr, up about Rs 151 cr QoQ; cash and equivalents Rs 178 cr (standalone) from Rs 402 cr in June", period: "30-Sep-26", base: standalone, source: "deck p.23; concall: Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json (Working-capital strain)"}
  - {fact: "Consolidated net debt Rs 3,887 cr vs Rs 2,815 cr at 31-Mar-26; consolidated gross debt Rs 4,110 cr vs Rs 3,457 cr", period: "30-Sep-26 vs 31-Mar-26", base: consolidated, source: "deck p.20, p.22"}
  - {fact: "Pachhwara H1 FY27 revenue Rs 1,558 cr (+19% YoY) and PBT Rs 62 cr (H1 FY26 Rs 52 cr)", period: "H1 FY27", base: "subsidiary", source: "deck p.27"}
kpis:
  - {id: revenue_total, name_in_document: "Revenue (total income line)", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.12", kind: own, latest: {value: 6042, period: "Q2 FY27", base: consolidated, source: "deck p.12"}}
  - {id: revenue_from_ops, name_in_document: "Consolidated revenue from operations", unit: "Rs cr", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 6015, period: "Q2 FY27", base: consolidated, source: "deck p.13"}}
  - {id: ebitda_consol, name_in_document: "EBITDA", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.12", kind: own, latest: {value: 528, period: "Q2 FY27", base: consolidated, source: "deck p.12"}}
  - {id: ebitda_margin_consol, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 8.79, period: "Q2 FY27", base: "as printed; 528 / 6,015 = 8.78 (d)", source: "deck p.12"}}
  - {id: pat_consol, name_in_document: "PAT (attributable to shareholders)", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.12, p.17", kind: own, latest: {value: 184, period: "Q2 FY27", base: consolidated, source: "deck p.12"}}
  - {id: pat_standalone, name_in_document: "PAT (standalone)", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.11", kind: own, latest: {value: 163, period: "Q2 FY27", base: standalone, source: "deck p.11"}}
  - {id: eps, name_in_document: "Earnings per share", unit: "Rs", disclosed: yes, where: "deck p.9 (standalone), p.10 (consolidated)", kind: own, latest: {value: 2.60, period: "Q2 FY27", base: "standalone per p.9; consolidated 2.93 on p.10", source: "deck p.9, p.10"}}
  - {id: order_book, name_in_document: "Order book", unit: "Rs cr", disclosed: yes, where: "deck p.6, p.10, p.17", kind: own, latest: {value: 80167, period: "30-Sep-26", base: consolidated, source: "deck p.10"}}
  - {id: order_inflow_q2, name_in_document: "Order inflow", unit: "Rs cr", disclosed: yes, where: "deck p.14, p.15, p.32", kind: own, latest: {value: 4838, period: "Q2 FY27", base: "n/a (Q2 same on both p.14 and p.15)", source: "deck p.15"}}
  - {id: order_inflow_h1, name_in_document: "Order inflow H1", unit: "Rs cr", disclosed: yes, where: "deck p.32", kind: own, latest: {value: 8727, period: "H1 FY27", base: "n/a", source: "deck p.32"}}
  - {id: net_debt_consol, name_in_document: "Net debt", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.19, p.22", kind: own, latest: {value: 3887, period: "30-Sep-26", base: consolidated, source: "deck p.22"}}
  - {id: net_debt_standalone, name_in_document: "Net debt", unit: "Rs cr", disclosed: yes, where: "deck p.9, p.22", kind: own, latest: {value: 2293, period: "30-Sep-26", base: standalone, source: "deck p.22"}}
  - {id: gross_debt_consol, name_in_document: "Gross debt", unit: "Rs cr", disclosed: yes, where: "deck p.20, p.22", kind: own, latest: {value: 4110, period: "30-Sep-26", base: consolidated, source: "deck p.22"}}
  - {id: de_standalone, name_in_document: "Debt-equity ratio", unit: "x", disclosed: yes, where: "deck p.19, p.22", kind: own, latest: {value: 0.32, period: "30-Sep-26", base: standalone, source: "deck p.22"}}
  - {id: trade_receivables, name_in_document: "Trade receivables", unit: "Rs cr", disclosed: yes, where: "deck p.22, p.23", kind: own, latest: {value: 2697, period: "30-Sep-26", base: standalone, source: "deck p.23"}}
  - {id: receivable_days, name_in_document: "Receivable days", unit: "days", disclosed: yes, where: "deck p.22", kind: own, latest: {value: 53, period: "Q2 FY27", base: standalone, source: "deck p.22"}}
  - {id: unbilled_revenue, name_in_document: "Unbilled revenue", unit: "Rs cr", disclosed: yes, where: "deck p.23", kind: own, latest: {value: 7175, period: "30-Sep-26", base: standalone, source: "deck p.23"}}
  - {id: retention_money, name_in_document: "Retention money", unit: "Rs cr", disclosed: yes, where: "deck p.23", kind: own, latest: {value: 2547, period: "30-Sep-26", base: standalone, source: "deck p.23"}}
  - {id: mobilisation_advances, name_in_document: "Mobilisation advances", unit: "Rs cr", disclosed: yes, where: "deck p.23", kind: own, latest: {value: 2925, period: "30-Sep-26", base: standalone, source: "deck p.23"}}
  - {id: wc_pct_turnover, name_in_document: "Working capital excl cash and margin money, % of turnover", unit: "%", disclosed: yes, where: "deck p.22", kind: own, latest: {value: 28, period: "Q2 FY27", base: standalone, source: "deck p.22"}}
  - {id: cfo_h1, name_in_document: "Net cash from operating activities (H1)", unit: "Rs cr", disclosed: yes, where: "deck p.21", kind: own, latest: {value: 138, period: "H1 FY27", base: standalone, source: "deck p.21"}}
  - {id: cfo_h1_consol, name_in_document: "Net cash from operating activities (H1)", unit: "Rs cr", disclosed: yes, where: "deck p.21", kind: own, latest: {value: -100, period: "H1 FY27", base: consolidated, source: "deck p.21"}}
  - {id: cash_equivalents, name_in_document: "Cash and cash equivalents", unit: "Rs cr", disclosed: yes, where: "deck p.23", kind: own, latest: {value: 178, period: "30-Sep-26", base: standalone, source: "deck p.23"}}
  - {id: smart_meter_revenue, name_in_document: "Smart meters (two MSEDCL SPVs) revenue", unit: "Rs cr", disclosed: yes, where: "deck p.13, p.30", kind: own, latest: {value: 253, period: "Q2 FY27", base: consolidated, source: "deck p.13"}}
  - {id: pachhwara_revenue, name_in_document: "Pachhwara revenue", unit: "Rs cr", disclosed: yes, where: "deck p.27", kind: own, latest: {value: 843, period: "Q2 FY27", base: "subsidiary", source: "deck p.27"}}
  - {id: order_book_mix, name_in_document: "Order book mix (Buildings / Transportation)", unit: "%", disclosed: yes, where: "deck p.26", kind: own, latest: {value: "Buildings 28, Transportation 20", period: "30-Sep-26", base: "mapping of other segments inferred from text order", source: "deck p.26"}}
  - {id: meters_installed_share, name_in_document: "Meters installed (share of total)", unit: "%", disclosed: yes, where: "deck p.30, p.33", kind: own, latest: {value: 54, period: "30-Sep-26", base: "p.33 states 50%; see flags", source: "deck p.30"}}
guidance:
  - {item: "FY27 order inflow", status: given, value: "Rs 22,000-25,000 cr (retained)", source: "deck p.32; concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "FY27 revenue growth", status: given, value: "8-10% (retained); management hopes to exceed", source: "deck p.32; concall: Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "FY27 EBITDA margin", status: given, value: "8.5-9% (retained)", source: "deck p.32; concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "FY27 cash capex", status: given, value: "Rs 500 cr reaffirmed (concall); H1 capex Rs 388 cr (deck p.33); H2 about Rs 250 cr (concall) (see flags)", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json; deck p.33"}
  - {item: "FY28 capex", status: given, value: "about Rs 500 cr broadly stable; to be revisited later; Jharkhand mining and Amrapali may need more", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Working capital and debt", status: given, value: "expected to improve and potentially return to Mar-26 level by end FY27", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Finance cost", status: given, value: "about Rs 166 cr per quarter, about 9.21% of sales", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json; Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Depreciation", status: given, value: "to rise in Q3 and Q4 (TBM and mining); ratio about 1.48%", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Retention money", status: given, value: "to decline over time as DLP ends or bank guarantees substitute; no amount", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Vizag land receivable", status: given, value: "Rs 270 cr fully recovered by end of Q4 FY27", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json; Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "JJM legacy portfolio", status: given, value: "substantially complete by Mar-27", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Hyderabad project resolution", status: given, value: "resolved over time; timing uncertain (NCLT)", source: "concall: Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck (whole); concall OverallSummary, Pos, Neg, Plan read"}
  - {item: "Smart-metering installation target", status: not_in_this_document, value: null, source: "deck (whole); concall files read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [order_book_cover, pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, working_capital_days]
  not_used: ["pb (asset-light contractor; default)", "pe_ltm without checking cash conversion (large unbilled revenue and retention money)"]
  reason: "NCC is an order-book contractor, so order cover and P/E on average EPS fit; the captive coal mining subsidiary is a different business and is shown as a part."
  follows: "infra/epc note section 4"
  sotp_parts:
    - {part: "Pachhwara coal mining (51%)", method: "earnings multiple on NCC share of profit", input: "51% stake, FY26 PBT Rs 107 cr, H1 FY27 PBT Rs 62 cr (deck p.27)"}
  needs_input: ["order_book_cover: order book not in valuation_inputs, metric not computed by code", "working_capital_days: not computed by code (unbilled revenue, receivables and retention are in deck p.23)", "sotp_parts: mining PAT after tax and a peer multiple for coal mining"]
valuation_inputs:
  - {fact: "Consolidated net worth attributable to shareholders Rs 8,132 cr; total consolidated equity Rs 8,300 cr (incl NCI, d 8,300 - 8,132 = 168)", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.20"}
  - {fact: "Standalone net worth Rs 7,786 cr", balance_sheet_date: "30-Sep-26", base: standalone, source: "deck p.19, p.22"}
  - {fact: "Consolidated net debt Rs 3,887 cr, gross debt Rs 4,110 cr", balance_sheet_date: "30-Sep-26", base: consolidated, source: "deck p.20, p.22"}
  - {fact: "Share count not stated in the pack; implied about 62.8 crore shares (d) 184 / 2.93 (consolidated Q2 EPS on PAT attributable)", base: consolidated, source: "deck p.10, p.12 (derived)"}
  - {fact: "Smart metering (Maharashtra SPVs): NCC investment Rs 469 cr (equity and loans), project debt Rs 1,461 cr, net worth Rs 417 cr, FY26 PAT Rs 111 cr, H1 FY27 PAT Rs 38 cr, FY26 revenue Rs 1,254 cr", balance_sheet_date: "30-Sep-26", base: "two SPVs combined", source: "deck p.30"}
  - {fact: "Smart metering contract value Rs 8,080 cr for three contracts (basis to be confirmed by company); about 8 mn meters", source: "deck p.29"}
  - {fact: "Pachhwara: NCC stake 51%; FY26 revenue Rs 2,711 cr, FY26 PBT Rs 107 cr; H1 FY27 PBT Rs 62 cr; project cost Rs 50,000 cr (current price); 30-year project life", base: "subsidiary", source: "deck p.27"}
  - {fact: "NCC Urban Infrastructure: NCC stake 80%; net worth Rs 455 cr, total debt Rs 160 cr, NCC investment Rs 216 cr at 30-Sep-26; FY26 PAT Rs 29 cr", source: "deck p.28"}
  - {fact: "GMLR tunnel JV: NCC stake 51%; Q2 FY27 revenue Rs 250 cr", base: "JV", source: "deck p.5, p.13"}
  - {fact: "Unbilled revenue Rs 7,175 cr, trade receivables Rs 2,697 cr, retention money Rs 2,547 cr, mobilisation advances Rs 2,925 cr (standalone, 30-Sep-26)", balance_sheet_date: "30-Sep-26", base: standalone, source: "deck p.23"}
  - {fact: "Vizag land receivable Rs 270 cr", source: "concall: Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {fact: "Hyderabad investment property under construction Rs 107 cr; matter before NCLT", source: "concall: Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {fact: "CARE credit rating AA- (Stable), short-term A1+, reaffirmed 27 Aug 2026", source: "deck p.5"}
  - {fact: "No share price, market cap, pledge data or broker target in the pack", source: "not in documents read"}
break_signals:
  - {signal: "Consolidated H1 FY27 operating cash flow Rs -100 cr vs PAT Rs 401 cr (deck p.21, p.12); standalone H1 CFO Rs 138 cr vs PAT Rs 350 cr (d) CFO/PAT 0.39", source: "deck p.21, p.24"}
  - {signal: "Cash and equivalents (standalone) Rs 178 cr at 30-Sep-26 vs Rs 402 cr at 30-Jun-26 and Rs 585 cr at 31-Mar-26", source: "deck p.23"}
  - {signal: "Consolidated gross debt Rs 4,110 cr vs Rs 3,457 cr at Mar-26 (d) +19%; net debt Rs 3,887 cr vs Rs 2,815 cr", source: "deck p.20"}
  - {signal: "Retention money Rs 2,547 cr, up about Rs 151 cr QoQ; concall puts retention at about 13.3% of revenue vs about 8.5% about 1.5 years ago", source: "deck p.23; concall: Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {signal: "Interest-bearing share of mobilisation advances shown as 64%, 60%, then 0% at 30-Sep-26", source: "deck p.23"}
  - {signal: "Finance cost about Rs 166 cr per quarter and depreciation rising in Q3 and Q4", source: "concall: Neg_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json; Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json"}
  - {signal: "Smart-metering revenue Rs 253 cr in Q2 vs Rs 264 cr in Q1 (d) -4%", source: "deck p.13"}
web_facts: []
flags:
  - {type: installed_share, detail: "Meters installed at 30-Sep-26: deck p.30 says about 54%; deck p.29 (about 4 mn of 8 mn) and p.33 say 50%."}
  - {type: capex_h1, detail: "H1 FY27 capex: deck p.33 Rs 388 cr vs concall Plan cash capex Rs 253 cr; basis not stated."}
```

## B. KPI values for NCC (`cycles/2026Q4/data/kpi/kpi_values.csv`, 62 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 6015 | 4543 (Q2 FY26) | 5812 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 528 | 393 (Q2 FY26) | 545 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 9 | 9 (Q2 FY26) | 9 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 28 | 44 (Q2 FY26) | 34 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 211 | 172 (Q2 FY26) | 198 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 75 | 57 (Q2 FY26) | 69 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 270 | 209 (Q2 FY26) | 312 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 199 | 167 (Q2 FY26) | 229 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 2.94 | 2.46 (Q2 FY26) | 3.45 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 11.6177 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 3457 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 2956.81 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 729.16 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 23.188 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing | 0.876 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv pledged_shareholding_pct_t |
| revenue_total |  | Q2 FY27 | 6,042 | 4,585 (Q2 FY26; p.12) | 5,842 (Q1 FY27; p.12) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok |  |
| revenue_from_ops |  | Q2 FY27 | 6,015 | not disclosed | 5,812 (Q1 FY27; p.13) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | extract | ok | Q2 FY26 consolidated revenue from operations not printed |
| ebitda_consol |  | Q2 FY27 | 528 | 393 (Q2 FY26; p.12) | 545 (Q1 FY27; p.12) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok |  |
| ebitda_margin_consol |  | Q2 FY27 | 8.79% | 8.66% (Q2 FY26; p.12) | 9.38% (Q1 FY27; p.12) |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok |  |
| pat_consol |  | Q2 FY27 | 184 | 155 (Q2 FY26; p.12) | 216 (Q1 FY27; p.12) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok | PAT attributable to shareholders |
| pat_standalone |  | Q2 FY27 | 163 | 102 (Q2 FY26; p.11) | 187 (Q1 FY27; p.11) |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | extract | ok |  |
| eps |  | Q2 FY27 | 2.60 | 1.62 (Q2 FY26; concall/Q2FY27/OverallSummary_NCC_Q2FY27_6af686a3513529a3b5f85ebb.txt) | not disclosed |  | Rs | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | extract | ok | consolidated EPS 2.93 on p.10; Concall summary text (no page markers): EPS INR1.62 a year earlier; Q1 FY27 EPS not printed |
| order_book | yes | 30-Sep-26 | 80,167 | not disclosed | not disclosed | not disclosed | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | extract | ok | Year-ago and 30-Jun-26 order book not printed (only growth 11%); searched deck and concall |
| order_inflow_q2 |  | Q2 FY27 | 4,838 | 6,223 (Q2 FY26; p.15) | 3,889 (Q1 FY27; p.15) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11 | extract | ok | p.14 standalone chart also prints 4,838; Consolidated quarterly chart |
| order_inflow_h1 |  | H1 FY27 | 8,727 | not disclosed | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11 | extract | ok | H1 FY26 order inflow not printed; H1 row has no prior-quarter figure |
| net_debt_consol |  | 30-Sep-26 | 3,887 | 2,711 (Q2 FY26; p.22) | 3,513 (Q1 FY27; p.22) | 2,815 (31-Mar-26; p.20) | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11 | extract | ok |  |
| net_debt_standalone |  | 30-Sep-26 | 2,293 | 1,958 (Q2 FY26; p.22) | 2,008 (Q1 FY27; p.22) | not disclosed | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | extract | ok | searched deck and concall |
| gross_debt_consol |  | 30-Sep-26 | 4,110 | 2,923 (Q2 FY26; p.22) | 4,020 (Q1 FY27; p.22) | 3,457 (31-Mar-26; p.20) | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11 | extract | ok |  |
| de_standalone |  | 30-Sep-26 | 0.32 | 0.28 (Q2 FY26; p.22) | 0.31 (Q1 FY27; p.22) | 0.30x (31-Mar-26; p.19) | x | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11 | extract | ok |  |
| trade_receivables |  | 30-Sep-26 | 2,697 | not disclosed | 3,055 (30-Jun-26; p.23) | 3,336 (31-Mar-26; p.23) | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11 | extract | ok | Year-ago receivables not printed |
| receivable_days |  | Q2 FY27 | 53 | not disclosed | 68 (Q1 FY27; p.22) | 73 (FY26; p.22) | days | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11 | extract | ok | Year-ago receivable days not printed |
| unbilled_revenue |  | 30-Sep-26 | 7,175 | not disclosed | 7,414 (30-Jun-26; p.23) | 6,675 (31-Mar-26; p.23) | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11 | extract | ok | Year-ago unbilled revenue not printed |
| retention_money |  | 30-Sep-26 | 2,547 | not disclosed | 2,396 (30-Jun-26; p.23) | 2,253 (31-Mar-26; p.23) | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11 | extract | ok | Year-ago retention money not printed |
| mobilisation_advances |  | 30-Sep-26 | 2,925 | not disclosed | 3,163 (30-Jun-26; p.23) | 3,386 (31-Mar-26; p.23) | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11 | extract | ok | Year-ago mobilisation advances not printed |
| wc_pct_turnover |  | Q2 FY27 | 28% | not disclosed | 27% (Q1 FY27; p.22) |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11 | extract | ok | Year-ago working capital % not printed |
| cfo_h1 |  | H1 FY27 | 138 | (379) (H1 FY26; p.21) | not disclosed |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11 | extract | ok | H1 row: no prior-quarter figure printed |
| cfo_h1_consol |  | H1 FY27 | (100) | (1343) (H1 FY26; p.21) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11 | extract | ok | H1 row: no prior-quarter figure printed |
| cash_equivalents |  | 30-Sep-26 | 178 | not disclosed | 402 (30-Jun-26; p.23) | 585 (31-Mar-26; p.23) | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11 | extract | ok | Year-ago cash not printed; concall summary says 404 for June, deck 402 used |
| smart_meter_revenue |  | Q2 FY27 | 253 | not disclosed | 264 (Q1 FY27; p.13) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | extract | ok | two MSEDCL smart-meter SPVs; Year-ago smart-meter revenue not printed |
| pachhwara_revenue |  | Q2 FY27 | 843 | not disclosed | 715 (Q1 FY27; p.27) |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.27 | 2026-11 | extract | ok | subsidiary, NCC stake 51%; Year-ago Q2 not printed (H1 FY26 only) |
| order_book_mix |  | 30-Sep-26 | 28% | not disclosed | 28% (30-Jun-26; p.26) | not disclosed | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.26 | 2026-11 | extract | ok | Buildings share; Transportation 20%; p.26 text also quotes a 30-Jun mix, check the period; Buildings share; year-ago mix not printed; search |
| meters_installed_share |  | 30-Sep-26 | 54% | not disclosed | ~45% (30-Jun-26; p.30) | ~38% (31-Mar-26; p.30) | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11 | extract | ok | p.33 states 50% at 30-Sep-26; conflict flagged; Year-ago meter share not printed |
| order_inflow | yes | Q2 FY27 | 4,838 | 6,223 (Q2 FY26; p.15) | 3,889 (Q1 FY27; p.15) |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11 | extract | ok | same figure as order_inflow_q2; Consolidated quarterly chart |
| revenue_growth | yes | Q2 FY27 | 32% | not disclosed | not disclosed |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok | Q2 YoY; standalone 31% (p.11); FY27 guide on guidance_fy27_revenue_growth; Growth rate only; prior-year and Q1 FY27 growth not printed |
| ebitda_margin | yes | Q2 FY27 | 8.79% | 8.66% (Q2 FY26; p.12) | 9.38% (Q1 FY27; p.12) |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11 | extract | ok | same figure as ebitda_margin_consol; FY27 guide on guidance_fy27_ebitda_margin |
| nwc_pct_revenue | yes | Q2 FY27 | 28% | not disclosed | 27% (Q1 FY27; p.22) | 28% (FY26; p.22) | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.22 | 2026-11 | extract | ok | same figure as wc_pct_turnover; Year-ago NWC % not printed |
| net_debt | yes | 30-Sep-26 | 2,293 | 1,958 (Q2 FY26; p.22) | 2,008 (Q1 FY27; p.22) | not disclosed | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11 | extract | ok | same figure as net_debt_standalone; standalone trend Q2 FY26 1,958 and Q1 FY27 2,008 on p.22; Standalone net debt; searched deck and concall |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_order_inflow | Rs 22,000-25,000 cr | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11 | ok | retained on Q2 call |
| guidance_fy27_revenue_growth | 8%-10% revenue growth | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11 | ok | retained on Q2 call |
| guidance_fy27_ebitda_margin | 8.5%-9% EBITDA margin | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11 | ok | retained on Q2 call |
| guidance_fy27_cash_capex | reaffirmed its FY2027 cash capex guidance of INR500 crore | FY27 | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok | concall: H1 spend INR253 cr; deck p.33 prints INR388 cr H1 capex (conflict) |
| guidance_fy28_capex | Capex is expected to remain broadly stable at around INR500 crore in FY2028 | FY28 | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok | to be revisited later |
| guidance_working_capital_and_debt | expects working capital and debt to improve further and potentially return to the March FY26 level by the end of FY27 | by the end of FY27 | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok |  |
| guidance_finance_cost | Finance cost is expected to run at around 9.21% of sales, with a similar quarterly run-rate of roughly INR166 crore | second half | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok |  |
| guidance_depreciation | keeping the depreciation ratio manageable at 1.48% | third and fourth quarters | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok | depreciation to rise in Q3 and Q4 as TBM machine and mining project flow through |
| guidance_retention_money | Retention money should decline over time as contracts complete their DLP period | over time | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok |  |
| guidance_vizag_land_receivable | The INR270 crore receivable from the Vizag land sale is expected to be fully recovered by the end of Q4 | end of Q4 | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok |  |
| guidance_jjm_legacy_portfolio | The remaining legacy Jal Jeevan portfolio of about INR3,200 crore is expected to be substantially completed by March 2027 | by March 2027 | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok |  |
| guidance_hyderabad_project_resolution | The Hyderabad project tied to the INR107 crore investment property under construction is expected to be resolved over time | over time | concall/Q2FY27/Plan_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json | 2026-11-10 | ok | timing uncertain; matter before NCLT |
| guidance_dividend | not given |  |  | 2026-11 | not_disclosed | searched deck and concall |
| guidance_smart_metering_installation_target | not given |  |  | 2026-11 | not_disclosed | searched deck and concall; meter counts printed but no installation target |

**Profile may be stale** (fetch agent, 2026-11-10): Memorandum of Association changes expanded scope into TBM-based tunnelling and other emerging infrastructure (source concall/Q2FY27/Pos_NCC_Q2FY27_6af686a3513529a3b5f85ebb.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['order_book_cover', 'pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'working_capital_days']; not used: ['pb (asset-light contractor; default)', 'pe_ltm without checking cash conversion (large unbilled revenue and retention money)']
- reason: NCC is an order-book contractor, so order cover and P/E on average EPS fit; the captive coal mining subsidiary is a different business and is shown as a part.; follows: infra/epc note section 4; needs input: ['order_book_cover: order book not in valuation_inputs, metric not computed by code', 'working_capital_days: not computed by code (unbilled revenue, receivables and retention are in deck p.23)', 'sotp_parts: mining PAT after tax and a peer multiple for coal mining']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 8064.7 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 557.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 2956.81 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 2059.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/NCC/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 8622.2 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 4.19 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 11.0603 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 12.8 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 10.0334 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.158 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 10.0334 (DB freeze 2026-12-04) |
| pb | 1.0249 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 1.78 | % | ok | screener | stocks/NCC/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 8,065 cr; rank (trading universe) 664; GICS Construction & Engineering; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 11,138 cr | 1,048 cr | 9.4 | 482 cr | 5.33 | 9.0 | 0.23 | 1,416 cr | 1,197 cr |
| 2023 | 15,553 cr | 1,256 cr | 8.1 | 609 cr | 9.38 | 10.4 | 0.16 | 1,100 cr | 753 cr |
| 2024 | 20,845 cr | 1,538 cr | 7.4 | 711 cr | 11.65 | 11.1 | 0.15 | 1,359 cr | 1,074 cr |
| 2025 | 22,199 cr | 1,715 cr | 7.7 | 820 cr | 12.67 | 11.7 | 0.22 | 742 cr | 422 cr |
| 2026 | 20,823 cr | 1,573 cr | 7.6 | 675 cr | 11.14 | 8.9 | 0.44 | -459 cr | -1,414 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 729 cr; 1y / 3y TTM NI CAGR -8.148 / 6.748; quality comment: valid data
- Net debt Rs 558 cr at 31-Mar-26 (total debt 3,457 - cash 2,899, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,957 cr at 30-Sep-26; gross debt FY21 2,062, FY22 1,302, FY23 974, FY24 980, FY25 1,594, FY26 3,457. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 1.02; P/E 11.1; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth 12.584; FY1 / FY2 EPS growth  / 
- Price: close 128.45; change 1m / 3m / 6m / 1y 12.2% / -12.3% / -12.8% / -25.1%; distance from 52-week high -25.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 23.19% (0.10 pp), MF 14.38% (0.24 pp), FII 10.45% (-0.84 pp), pledged 0.88%
- Street: 10 recommendations, buy ratio 0.8 (3m ago 0.636363636363636)
- Quant percentiles: quality 29.6623, STG 27.476, LTG 42.9421, value 97.0674, RS 1y 12.8125, momentum 14.2433; bottom-quintile: rs1yr [cutoff: 0.7344, got: 0.6276], momentum [cutoff: 0.70165, got: 0.5877], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 96.6102 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.2728 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 1.0128 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | 3.7779 | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | 0.876 | < 17.1442 (same) |
| MF holding, % | 14.3771 | >= 2.5 |
| default probability (SDP) | 0.0599 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  rs1yr_score [cutoff: 0.7344, got: 0.6276], momentum_score [cutoff: 0.70165, got: 0.5877], .
Liquidity: avg Rs 36.6609 cr/day; % days 96.6102; one-mil % 0.2728; max 1.0128.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NCC/quarterly.csv` <- https://www.screener.in/company/NCC/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 206 vs workbook 193.18; Mar 2025: screener 265 vs workbook 253.82; Jun 2025: screener 205 vs workbook 192.14; Sep 2025: screener 167 vs workbook 154.7 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 5196.0 | 10.0 | 443.0 | 9.0 | 29.0 | 250.0 | 175.0 | 2.6 |
| Dec 2024 | 5345.0 | 2.0 | 441.0 | 8.0 | 48.0 | 270.0 | 206.0 | 3.08 |
| Mar 2025 | 6131.0 | -5.0 | 555.0 | 9.0 | 58.0 | 367.0 | 265.0 | 4.04 |
| Jun 2025 | 5179.0 | -6.0 | 456.0 | 9.0 | 31.0 | 268.0 | 205.0 | 3.06 |
| Sep 2025 | 4543.0 | -13.0 | 393.0 | 9.0 | 44.0 | 209.0 | 167.0 | 2.46 |
| Dec 2025 | 4868.0 | -9.0 | 436.0 | 9.0 | 0.0 | 182.0 | 135.0 | 1.95 |
| Mar 2026 | 6233.0 | 2.0 | 550.0 | 9.0 | 21.0 | 294.0 | 217.0 | 3.28 |
| Jun 2026 | 5812.0 | 12.0 | 545.0 | 9.0 | 34.0 | 312.0 | 229.0 | 3.45 |
| Sep 2026 | 6015.0 | 32.0 | 528.0 | 9.0 | 28.0 | 270.0 | 199.0 | 2.94 |

## 3. Return since the last rebalance

- infra: -7.0% (2026-09-16 -> 2026-12-03); vs benchmark -13.7 pp; contribution -0.46 pp; sub-sector -8.9 pp; stock-specific -4.8 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NCC/Q2FY27/`)

Call: 2026-11-10; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89279.pdf

**Summary**

Management’s message on the call was one of strong execution with a still-cautious near-term stance. Consolidated revenue rose 32% year over year in Q2 FY27, reaching the company’s highest-ever second-quarter level, while EBITDA margin held stable and EPS improved to INR2.60 from INR1.62 a year earlier. The order book also strengthened, ending the quarter at INR80,167 crore, about 3.5x trailing 12-month revenue, with new inflows led by buildings, water, and railway work. Management said the backlog remains diversified across seven divisions and supported by an established project management framework, while also highlighting expansion into new infrastructure areas such as smart meters and TBM-based tunneling. At the same time, working capital stayed elevated at 28% of turnover, and management pointed to execution frictions tied to funding, approvals, land availability, utility shifting, and billing milestones. Despite a strong first half, the company left FY27 guidance unchanged, retaining 8% to 10% revenue growth, 8.5% to 9% EBITDA margin, and INR22,000 crore to INR25,000 crore of order inflow.

**Positives**

- **Diversification into Emerging Infrastructure Segments**: The company is broadening its addressable market by actively pursuing emerging infrastructure opportunities, especially technology-enabled and adjacent sectors. It has already entered new businesses such as smart meters and TBM-based tunneling, and it has also expanded its stated scope through Memorandum of Association changes. This indicates both early execution and a deliberate medium-term strategy to diversify beyond traditional project areas.
- **Strong Order Book and Revenue Visibility**: The business is supported by a very strong and diversified order book across seven divisions, providing multi-year execution visibility. As of 30 September 2026, the order book stood at INR80,167 crore, up 11% year over year, with INR4,838 crore of new orders during the quarter and year-to-date inflows of INR11,108 crore including October additions, which is about half of the lower end of FY27 guidance. The order book is around 3.5 times trailing 12-month revenue, reinforcing confidence in sustained workload and delivery capacity.
- **Robust Revenue Growth and Execution Momentum**: The company delivered strong top-line growth in both the quarter and first half, with consolidated Q2 FY27 revenue rising 32% year over year to INR6,042 crore and H1 revenue increasing 21% to INR11,884 crore. Management highlighted that execution remained steady despite monsoon seasonality, and revenue reached the highest second-quarter level in the company’s history. This shows that operating momentum remains strong even in a seasonally softer period.
- **Improving Profitability and Earnings Performance**: Profitability improved meaningfully alongside growth in revenue, showing that scale is translating into better earnings. Standalone EBITDA margin rose to 8.48% from 7.45% a year earlier, while consolidated EBITDA margin increased to 8.79%, with higher PBT and PAT at both standalone and consolidated levels. EPS also improved to INR2.60 from INR1.62 in the prior-year quarter, indicating a clear year-on-year enhancement in shareholder earnings.
- **Better Collections and Working Capital Quality**: Collection efficiency improved during the quarter, with trade receivables falling to INR2,697 crore from INR3,055 crore and receivable days declining to 53 from 68. Management also described broader payment-cycle improvement across the business, including more regular receipts from Jal Jeevan Mission projects. In parallel, unbilled revenue is being converted progressively and appears to be of better quality, which supports cash conversion and reduces balance-sheet strain over time.
- **Healthy Project Pipeline and Guidance Confidence**: Management retained its FY27 order inflow guidance of INR22,000 crore to INR25,000 crore and indicated confidence in meeting it, with year-to-date inflows already at about INR11,108 crore. The company also reaffirmed its FY27 growth outlook and expressed hopes of exceeding it, reflecting constructive visibility into the remainder of the year. A large prospective bid pipeline of roughly INR2.5 lakh crore further supports future growth opportunities.
- **Improving Cash Recovery and Low-Stress Receivable Streams**: The company expects full recovery of the INR270 crore Vizag land sale receivable by the end of Q4, adding to cash visibility. Smart meter collections are also structured favorably, with an upfront payment at installation and the remaining amount spread over 93 months, and management reported no working capital stress in that business. These features, together with improving receipt patterns in key projects, point to stronger cash realization ahead.
- **Execution Progress in Large Government-Backed Projects**: Key government-linked projects are showing improving execution and collections, especially in Jal Jeevan Mission and BharatNet-related work. Current Jal Jeevan projects of about INR2,128 crore are progressing well, the legacy backlog is moving toward substantial completion by March 2027, and first-half JJM receipts were about INR1,720 crore. BharatNet and AP Capital City work are also contributing materially to unbilled revenue, which management expects to realize over time without sticky receivables.

**Negatives**

- **Rising leverage and weaker liquidity position**: The company’s debt burden increased modestly during the quarter, with standalone debt rising to INR2,471 crore and consolidated gross debt increasing to INR4,110 crore. Net debt also moved higher on both a standalone and consolidated basis, and year over year leverage is clearly elevated versus the prior period. At the same time, cash and cash equivalents fell sharply to INR178 crore from INR404 crore in June and INR584 crore in March, indicating a weaker immediate liquidity buffer even though other deposits and balances partly offset the decline.
- **Working-capital strain from elevated retention money**: Retention money has increased materially and is now about 13.3% of revenue, compared with roughly 8.5% about 1.5 years ago. Management attributed the buildup to the current contract mix, including contracts with retention clauses as high as 20% in some electrical and road projects, and noted a quarter-on-quarter increase of about INR150 crore. This keeps a larger amount of cash tied up in working capital and may continue to pressure liquidity until projects progress and retention is released.
- **Higher financing and depreciation burden ahead**: Finance costs are expected to remain elevated at roughly INR166 crore per quarter in the near term, leaving little room for meaningful relief from the current interest burden. Depreciation is also expected to rise in coming quarters as the TBM machine is capitalized and the capital-intensive mining project ramps up, which will increase non-cash charges and weigh on reported profitability. Although management described the depreciation ratio as manageable, the direction of travel is clearly unfavorable for earnings.
- **Stalled Hyderabad project creates legal and execution uncertainty**: The company’s INR107 crore investment property under construction is tied to a Hyderabad project that has been stopped midway because of developer problems and a RERA-related hold or cancellation. The matter is now moving through NCLT proceedings, so resolution timing remains uncertain despite management’s view that the investment is secured. This introduces legal complexity, delays monetization, and leaves open the risk of prolonged project-level disruption.

**Plans / guidance**

- {'type': 'guidance', 'text': 'Management retained FY27 order inflow guidance at INR22,000 crore to INR25,000 crore, revenue growth guidance at 8% to 10%, and EBITDA margin guidance at 8.5% to 9%.'}
- {'type': 'strategy', 'text': 'The company intends to broaden its addressable market by pursuing new infrastructure opportunities, particularly technology-enabled infrastructure and adjacent areas such as smart meters and TBM-based tunneling.'}
- {'type': 'guidance', 'text': 'Management expects working capital and debt to improve further and potentially return to the March FY26 level by the end of FY27.'}
- {'type': 'guidance', 'text': 'Retention money should decline over time as contracts complete their DLP period or where retention can be substituted with bank guarantees, though it will continue to be part of the working-capital structure depending on project mix and contract clauses.'}
- {'type': 'guidance', 'text': 'Management reaffirmed its FY2027 cash capex guidance of INR500 crore, with second-half capex expected at about INR250 crore after INR253 crore was spent in the first half.'}
- {'type': 'guidance', 'text': 'Capex is expected to remain broadly stable at around INR500 crore in FY2028, although the Jharkhand mining project and the capital-intensive Amrapali project may require incremental spending, and management will revisit the FY2028 number later.'}
- {'type': 'guidance', 'text': 'The Jal Jeevan Mission backlog excluding O&M stood at INR5,412 crore, the large U.P. backlog is expected to be substantially completed by March 2027, and management remains open to taking additional JJM projects if opportunities arise.'}
- {'type': 'guidance', 'text': 'Management believes payment conditions under JJM should be less tight than in prior periods as more state governments roll out the scheme, including Andhra Pradesh and other states.'}
- {'type': 'guidance', 'text': 'The INR270 crore receivable from the Vizag land sale is expected to be fully recovered by the end of Q4.'}
- {'type': 'guidance', 'text': 'Management said it remains willing to bid for and execute new JJM projects if opportunities arise, while expecting payment release conditions to be less strained than before as more governments launch the scheme.'}
- {'type': 'guidance', 'text': 'The company said it is on track to complete a large part of its order backlog in the current financial year.'}
- {'type': 'guidance', 'text': 'Full-year order inflow guidance of INR22,000 crore to INR25,000 crore was retained, with total inflows reaching about INR11,108 crore after October additions, or roughly 50% of the lower end of the guidance band.'}
- {'type': 'guidance', 'text': 'Management expects depreciation to increase in the third and fourth quarters as the TBM machine capitalized in September and the capital-intensive mining project flow through the P&L, while keeping the depreciation ratio manageable at 1.48%.'}
- {'type': 'guidance', 'text': 'Finance cost is expected to run at around 9.21% of sales, with a similar quarterly run-rate of roughly INR166 crore expected to persist into the second half.'}
- {'type': 'guidance', 'text': 'The remaining legacy Jal Jeevan portfolio of about INR3,200 crore is expected to be substantially completed by March 2027, with management indicating the legacy issues are nearing an end.'}
- {'type': 'guidance', 'text': 'The Hyderabad project tied to the INR107 crore investment property under construction is expected to be resolved over time, although timing remains uncertain because the matter is before the NCLT and subject to legal proceedings.'}

**Delivered this quarter (executed actions)**

- NCC Limited submitted the Q2 FY2026-27 earnings conference call transcript to the stock exchanges under Regulation 30 and made it available on its website, and the company had already announced and uploaded its unaudited Q2 and first-half FY27 results before the call.
- The company entered new infrastructure businesses, including smart meters and TBM-based tunneling, and the Board approved modifications to the Memorandum of Association to widen the company’s scope of activities in support of its medium-term strategy.
- Despite monsoon-related seasonality, project execution remained steady and consolidated revenue reached the highest second-quarter level in the company’s history.
- As of 30 September 2026, the order book rose to INR80,167 crore, up 11% year on year, with quarterly new orders of INR4,838 crore led by buildings, water, and railway; including October inflows, year-to-date order inflow reached INR11,108 crore, about 50% of the lower end of FY27 guidance, and the backlog provided about 3.5x trailing 12-month revenue visibility.
- Consolidated Q2 FY27 turnover increased 32% year on year to INR6,042 crore and standalone turnover rose 31% to INR4,957 crore, while first-half FY27 consolidated turnover reached INR11,884 crore, up from INR9,793 crore in the prior year period.
- EBITDA margin was 8.8% in Q2 versus 8.7% a year ago and 9.1% for H1 versus 8.7% in the prior-year period, indicating stable quarter performance and improved half-year profitability.
- Standalone profitability improved in Q2 FY27, with EBITDA margin rising to 8.48% from 7.45% a year earlier, EBITDA at INR417.05 crore, PBT at INR218.19 crore, and PAT at INR163.17 crore.
- Consolidated profitability also strengthened in Q2 FY27, with EBITDA at INR528.46 crore, PBT at INR269.85 crore before exceptional items, and PAT attributable to shareholders at INR184.29 crore.
- The order book ended Q2 FY27 at INR80,167 crore, comprising INR71,293 crore at the standalone level and INR8,874 crore from subsidiaries, after INR4,838 crore of orders were received during the quarter.
- Standalone debt increased to INR2,471 crore at quarter-end from INR2,410 crore at the beginning of Q2 FY27, with net debt at INR2,293 crore and a debt-equity ratio of 0.32 versus 0.31 in the prior quarter.
- Consolidated gross debt rose from INR4,020 crore at the start of the quarter to INR4,110 crore at the end of Q2 FY27, while net debt increased from INR3,513 crore to INR3,887 crore.
- Trade receivables improved sequentially to INR2,697 crore from INR3,055 crore, with receivable days declining to 53 from 68, indicating better collection efficiency.
- Unbilled revenue declined to INR7,174 crore, or 37% of revenue, from INR7,414 crore or 38% in the prior quarter, though it remained above the year-ago level of INR6,663 crore.
- Mobilization advances declined to INR2,925 crore from INR3,163 crore in the previous quarter and INR3,386 crore at the end of March, with interest-bearing advances falling to 53% from 60% and an average interest rate of 9.07%.
- Cash and cash equivalents stood at INR178 crore at quarter-end, down from INR404 crore in June and INR584 crore in March, while margin money deposits and other balances increased to INR740 crore.
- Capex totaled INR83 crore in Q2 and INR253 crore in the first six months, versus a budgeted full-year capex of INR512 crore.
- EPS improved to INR2.60 in Q2 from INR1.62 in the comparable quarter last year.
- Inventory stood at INR1,742 crore at the end of September, down from INR1,815 crore in June and INR1,787 crore in March.
- Loans to group companies increased to INR306 crore from INR290 crore in June, while Vizag receivables were about INR270 crore at September end versus INR291 crore in March.
- Retention money rose to about 13.3% of revenue from roughly 8.5% about 1.5 years ago, with management attributing the increase to the current contract mix and higher retention clauses in recent awards; many current contracts carry 5% retention, while some electrical contracts and Mumbai CC road jobs have retention as high as 20%.
- ... more in `stocks/NCC/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management opened the call on a strong note, saying the quarter was a record start to FY27, with standalone revenue of INR 4,912 crores and consolidated turnover of INR 5,842 crores, both up 12% year over year, while consolidated EBITDA margin improved to 9.4% from 8.8%. They paired that performance with a constructive but cautious outlook, guiding FY27 order inflows of INR 22,000–25,000 crores, revenue growth of 8%–10%, and EBITDA margin of 8.5%–9.0%, which they described as conservative given the external environment. Management emphasized the depth of the backlog, with an order book of INR 81,214 crores and a book-to-bill ratio of about 3.5x supporting multi-year visibility, alongside better execution across the portfolio despite approval, land, utility, and billing bottlenecks. They also noted stable working capital and improving JJM collections, even as debt rose to INR 3,513 crores consolidated and BharatNet remained exposed to input-cost pressure under a fixed-price contract. Near term, they expect JJM projects to be substantially completed this year if fund releases continue, smart meter capex to finish by March 2027, and debt levels to remain difficult to forecast beyond the next fiscal year because contract mix could change materially.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: capital goods / EPC / infra

**MGS (management narrative): 7** (previous 7)
- Order book at INR80,167 crore as of 30 Sep 2026, about 3.5x trailing 12‑month revenue, providing multi‑year visibility
- Q2 FY27 consolidated revenue grew 32% YoY to INR6,042 crore, the highest-ever second quarter; H1 revenue up 21% YoY to INR11,884 crore
- Year-to-date order inflows at ~INR11,108 crore including October, about 50% of the lower end of FY27 guidance already achieved
- EBITDA margin held stable/improved (consolidated 8.79% in Q2; H1 at 9.1% vs 8.7% YoY), with EPS rising to INR2.60 vs INR1.62
- Executed diversification into smart meters and TBM-based tunneling; Board approved MoA changes broadening scope
- Large prospective bid pipeline of roughly INR2.5 lakh crore supports future order inflow visibility
- Guidance retained (8–10% revenue growth; 8.5–9% EBITDA margin; INR22,000–25,000 crore inflows), signaling confidence but not a guidance raise

**RSS (risks from the call): 6** (previous 5)
- Working capital elevated at ~28% of turnover; management cited execution frictions (funding, approvals, land, utility shifting, billing milestones)
- Retention money increased to ~13.3% of revenue (vs ~8.5% ~1.5 years ago), tying up more cash; some contracts have retention up to 20%
- Cash and cash equivalents fell to INR178 crore (from INR404 crore in June and INR584 crore in March), weakening immediate liquidity buffer
- Debt moved higher: standalone debt INR2,471 crore; consolidated gross debt INR4,110 crore; consolidated net debt INR3,887 crore
- Finance cost expected to persist at ~INR166 crore per quarter near term; depreciation to rise as TBM is capitalized and mining project ramps
- Hyderabad investment property (~INR107 crore) stalled; matter before NCLT, with uncertain resolution timing (legal/execution overhang)
- Mitigants noted but still developing: receivable days improved to 53 from 68; unbilled reduced QoQ to INR7,174 crore (still high vs YoY)
- Collections improving in key schemes (JJM receipts ~INR1,720 crore in H1; AP Capital City receivables realized in 30–40 days)
- Management expects Vizag land-sale receivable (~INR270 crore) recovery by Q4 and working capital/debt to improve by FY27-end

**BOS (brokers' opinion): 6** (previous 7)
- ICICI Direct maintains Hold with target ₹150 vs CMP ₹137 (+9%) and values at 11x FY28E EPS, indicating modest upside conviction
- Named catalysts include sustained H2 execution for higher revenue recognition and conversion of BharatNet/smart-meter execution into billing and cash flows
- Execution specificity: smart-meter rollout ~4 million of 8 million installs completed, making near-term collections a monitorable trigger
- Orderbook visibility supports the runway: standalone orderbook ₹71,293 crore (consolidated ₹80,167 crore) and guided inflows of ₹22,000–25,000 crore; prospective bidding pipeline ~₹2.5 lakh crore
- Thesis framed as contingent on execution/backlog conversion with conservative guidance (mid-single-digit revenue growth, 8.5–9% EBITDA margin), limiting immediate re-rating potential

**BRS (brokers' risks): 7** (previous 7)
- Explicit broker risk factors: 'Delay in collection of receivables' and 'Increasing debt levels'
- Working capital intensity highlighted — 'net current assets and working-capital lines are significant drivers of funding needs', with operating cash flow tempered by WC/capex swings
- Margin sustainability caution: Q2FY27 margins compressed sequentially despite EBITDA margin of 8.5%, indicating sensitivity to mix and expenses
- Broker notes execution/backlog conversion risk as central to the call rather than a structural re-rating
- No governance/regulatory/legal issues flagged; balance sheet described as having a controlled debt profile, indicating manageable (not severe) risk

**NPS (news positives): 8** (previous 7)
- Q2 FY27 results named and quantified: turnover INR 6,041.68 crore (+32% YoY), EBITDA INR 528.46 crore (vs INR 393.31 crore YoY), PAT INR 184.29 crore (vs INR 154.70 crore), EPS INR 2.93; H1 turnover INR 11,884.16 crore, PAT INR 400.69 crore; new orders INR 4,838 crore in Q2; consolidated order book INR 80,167 crore as of Sep 30, 2026 (margin filter +0.85)
- October order inflows totaled INR 31.48 billion (8 contracts worth INR 18.62 billion plus an earlier INR 12.86 billion order), with shares up 3.41% and analysts maintaining a Buy rating (median PT INR 195) (margin filter +0.80)
- Discrete large order: INR 12.86 billion Hyderabad Growth Corridor project (NH 167N radial road), with share price reaction of +3.6% to INR 124.20 (margin filter +0.95)
- Discrete large order: INR 10.76–10.77 billion Andhra Pradesh drinking water infrastructure contract (24‑month execution), with shares up ~2.7–3.0% on the day (margin filter +0.95)
- Supporting positives include leadership continuity (reappointment of MD/ED/Director for 5 years) and FY27 guidance (8–10% revenue growth, ~9% EBITDA margin), both clearing the +0.2 margin filter

**NNS (news negatives): 10** (previous 10)
- Only negative‑leaning item: 'External Risks & Mitigation Strategies' (2026‑10‑27; margin −0.2) lists generic sector risks (funding/approvals/land/billing delays) without a company‑specific incident or confirmed setback
- No news in the window reports SEBI/CBI/ED/IT enforcement actions, fraud/accounting allegations, or defaults — no auto‑cap triggers
- References to YTD share price decline appear in otherwise positive order‑win pieces and do not cite any operational or financial miss
- Remainder of coverage is company‑specific positives (order wins, strong quarterly results, robust order book) with no reported disputes, guidance misses, or executive exits

## 6. Broker reports (S3 `aiBrokerReport_output/NCC/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Direct, 2026-11-11** (Q2FY27): Hold; TP 150 (previous None); CMP 137  [`Main_NCC_Q2FY27_f0ff72f0d44a5807274c7fd9.json`]

Thesis: The stock is supported by a large standalone orderbook (reported at ₹71,293 crore) and diversified project mix across buildings, roads, water, mining and electrical, with management maintaining FY27 guidance of 8-10% revenue growth and EBITDA margins of 8.5-9%. The company is seeing improved execution momentum (including Smart Meter and BharatNet projects) and management expects meaningful order inflows (guided at ₹22,000-25,000 crore), which underpins the revenue runway. Given the conservative guidance, ICICI Direct values the company at 11x FY28E EPS and sets a target price of ₹150 while maintaining a Hold rating, making the call contingent on execution and backlog conversion into billing and cash flows.

Catalysts: Sustained execution momentum through H2 leading to higher revenue recognition; Conversion of BharatNet execution into billing and cash flows; Margin sustainability around the management-guided range; Further improvement in working capital and reduction in standalone net debt; Healthy order inflows from prospective bidding pipeline

Risks: Delay in collection of receivables; Increasing debt levels

Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Buy TP 195

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/NCC/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-06 [Investor Presentation Release; +0.0/-0.0]: NCC Limited published an investor presentation in September 2026. The full text content of this document is not available.
- 2026-11-06 [Strong Quarterly Financial Performance; +0.9/-0.0]: NCC Limited reported strong quarterly results, with revenue from operations increasing by 32.4% year-over-year and net profit climbing by 19.1%. This positive performance led to a 2% rise in the company's share price. The stock's forward 12-month PE ratio of 9.73 is also favorable compared to the industry median of 14.46.
- 2026-11-05 [Q2 and Half-Year Financial Performance & Order Book; +0.9/-0.05]: NCC Ltd reported strong financial performance for the second quarter (Q2) and half-year ended September 30, 2026. Consolidated turnover for Q2, including other income, increased by 32% year-over-year to INR 6041.68 Crore. Consolidated EBIDTA for Q2 grew to INR 528.46 Crore from INR 393.31 Crore in the prior year, and net profit attributable to shareholders rose to INR 184.29 Crore (from INR 154.70
- 2026-11-05 [Strategic Business Diversification and MoA Alteration; +0.8/-0.1]: NCC Ltd's Board approved significant alterations to its Memorandum of Association (MoA) to broaden its business activities and capitalize on new opportunities. The proposed changes aim to include new business activities in Technology Services, Digital Infrastructure (e.g., smart cities, toll management systems, CCTV, drones, video surveillance, security systems, integrated command centers, intelli
- 2026-11-05 [Continuity in Key Management Leadership; +0.7/-0.1]: The Board of Directors of NCC Ltd approved the reappointment of three key management personnel for a further five-year term, effective from April 1, 2027, to March 31, 2032. These reappointments include Sri A.A.V. Ranga Raju as Managing Director, Sri A.G.K. Raju as Executive Director, and Sri J.V. Ranga Raju as Whole-time Director. All reappointments are subject to approval by the company's member
- 2026-11-02 [Significant Order Wins and Positive Market Reaction; +0.85/-0.05]: NCC Ltd secured substantial new orders totaling 31.48 billion Indian rupees (approximately $331.16 million) in October. This includes eight new contracts worth 18.62 billion rupees for water, building, and transportation projects, alongside an additional 12.86 billion rupee order announced earlier. Following these announcements, the company's shares rose 3.41%. Analysts maintain a 'buy' rating wit
- 2026-10-27 [Diversified Growth Opportunities; +0.8/-0.0]: Beyond its core EPC business, NCC is pursuing diversified growth. Its smart-meter Special Purpose Vehicles (SPVs) are expected to generate a longer-duration, annuity-based income stream, enhancing revenue diversification. Furthermore, its presence across multiple business verticals positions the company to capitalize on civil and structural work within large national infrastructure programs, offer
- 2026-10-27 [Financial Outlook & Valuation Considerations; +0.4/-0.2]: For FY27, NCC has guided for 8-10% revenue growth and an EBITDA margin of approximately 9%. Investors are advised to monitor actual results against this guidance, particularly regarding execution and working capital. The stock's valuation (P/E 10.2, P/B 1 at Rs. 120) should be assessed in conjunction with its earnings outlook, cash flows, balance sheet strength, and ability to execute its substant
- 2026-10-27 [External Risks & Mitigation Strategies; +0.3/-0.5]: NCC's performance is subject to external factors such as funding constraints, client approval delays, land availability, utility shifting, and billing delays, which can impact revenue recognition, cash flows, and project profitability. Management is actively working to mitigate these inherent industry risks through disciplined project planning, execution, and proactive stakeholder engagement to pr
- 2026-10-27 [Business Overview & Market Position; +0.1/-0.0]: NCC Ltd. is a Hyderabad-based infrastructure and construction company established in 1978, specializing in EPC projects across diverse sectors including buildings, roads, water, railways, and power. With over 48 years of experience, it serves government, public, and private clients across India, demonstrating a broad market presence and extensive operational history.
- 2026-10-27 [Strong Order Book & Execution Focus; +0.7/-0.1]: NCC holds a substantial order book of Rs. 81,214 crore as of June 30, 2026, spread across seven business verticals, providing significant medium-term revenue visibility. The company's growth hinges on its ability to systematically execute projects, leveraging its established project management framework and in-house design capabilities to translate this order book into revenue and cash flow withou
- 2026-10-27 [Profitability & Working Capital Management; +0.6/-0.1]: Management is prioritizing profitable growth through project selection and cost management, leading to an EBITDA margin expansion to 9.4% in Q1 FY27 from 8.8% in Q1 FY26, alongside increased consolidated EBITDA and PAT. A critical focus is on efficient working capital management, including accelerating collections, reducing unbilled revenue, and shortening the cash conversion cycle, which is vital
- 2026-10-09 [NCC Secures New Construction Order; +0.95/-0.0]: NCC Ltd has secured a new civil construction order valued at 12.86 billion Indian rupees (approximately $133 million). This order, awarded by the Hyderabad Growth Corridor, is for the construction of a radial road on National Highway 167N in Telangana state. Following this announcement, NCC's shares reacted positively, rising by 3.6% to 124.20 rupees, and up 4.5% according to different reports.
- 2026-10-08 [New Order Win for Radial Road Construction; +0.9/-0.05]: NCC Ltd has received a significant order for the construction of Radial Road-2 in Telangana. The contract is valued at 12.86 billion Rupees, which will contribute to the company's order book and future revenue.
- 2026-09-29 [New Order Win and Stock Performance; +0.95/-0.0]: NCC Ltd secured a significant order worth 10.76 billion rupees ($111.97 million) from the Andhra Pradesh state government. This order is for a drinking water infrastructure project with a construction period of 24 months. Following this announcement, NCC Ltd's shares experienced a positive market reaction, rising 2.72% in pre-open trade and further climbing 3% during the trading session. This mark
- 2026-09-28 [New Order Win; +0.9/-0.05]: NCC Ltd has been awarded a new order valued at 10.77 billion rupees. This signifies new business and potential revenue for the company.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow** (`order_inflow`, shared; infra / epc): YoY; vs the FY inflow guide. row in B: 4,838 Rs cr (Q2 FY27, ok)
- **Order book and book-to-bill** (`order_book`, shared; infra / epc): order book / TTM revenue; share from government and from slow-moving projects. row in B: 80,167 Rs cr (30-Sep-26, ok)
- **Revenue growth vs guidance** (`revenue_growth`, shared; infra / epc): execution vs the FY guide. row in B: 32% % (Q2 FY27, ok)
- **EBITDA margin vs guidance** (`ebitda_margin`, shared; infra / epc): core EPC margin. row in B: 8.79% % (Q2 FY27, ok)
- **Working capital** (`nwc_pct_revenue`, shared; infra / epc): NWC % of revenue; government receivables; arbitration claims. row in B: 28% % (Q2 FY27, ok)
- **Net debt** (`net_debt`, shared; infra / epc): standalone net debt trend. row in B: 2,293 Rs cr (30-Sep-26, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

