# BLUESTARCO: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Blue Star Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BLUESTARCO/`.

- **ai_dc** (SCNM_0027): held, start weight 6.00%; sub-sector **cooling** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/BLUESTARCO.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: BLUESTARCO
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/BLUESTARCO/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2FY27 and H1FY27 (quarter and half ended 30-Sep-26), consolidated per deck p.2", doc_date: 2026-10-30, note: "Pack file is named Nov 2026; the cover letter is dated 30-Oct-26 and encloses a revised deck correcting a typo on the original p.9 (divider slide in this version)"}
  - {path: "cycles/2026Q4/stocks/BLUESTARCO/concall/Q2FY27/OverallSummary_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c42454500.txt", kind: concall_summary, period: "Q2FY27 with FY27 outlook", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/BLUESTARCO/concall/Q2FY27/Pos_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c42454500.json", kind: concall_summary, period: "Q2FY27 with FY27 outlook", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/BLUESTARCO/concall/Q2FY27/Neg_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c42454500.json", kind: concall_summary, period: "Q2FY27 with FY27 outlook", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/BLUESTARCO/concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c42454500.json", kind: concall_summary, period: "FY27 full year, FY30 outlook", doc_date: 2026-11-05}
business_type: order_book_contractor
template_fit: partly_fits
template_fit_reason: "Nearest label is order_book_contractor because the largest segment (about 66% of Q2 revenue) is electro-mechanical projects and commercial AC systems (MEP/EPC, data centres, factories). What does not fit: Unitary products (about 31% of revenue: room ACs, commercial refrigeration) are sold through channel as equipment, not on an order book; the professional and industrial solutions line (about 3%) is small; and the US heat pump business is a product line with no revenue figure."
template_fit_source: "deck p.12, p.13, p.14 (segment revenues, sum to deck p.10 revenue of Rs 2,930.95 cr, (d) exact)"
segments:
  - {name: "Electro-mechanical projects and commercial air conditioning systems (EMP/CACS)", what_it_does: "MEP and EPC projects, commercial air-conditioning systems; data centres and factories are the growth focus; infrastructure work is being de-emphasised", share: "~66.1% of Q2FY27 revenue, (d) 1,935.99 / 2,930.95", base: "Q2FY27 consolidated", source: "deck p.12, p.10"}
  - {name: "Data-centre MEP, EPC and chiller business (inside EMP/CACS)", what_it_does: "Data-centre projects; standalone margin about 10% to 12% per management; company can compete mainly in chillers, not yet in liquid cooling", share: "not_in_this_document as a share; management cites current data-centre revenue of about Rs 2,000 cr (basis unclear)", base: "unclear", source: "concall: Pos_BLUESTARCO bullet 'Large Data Center Opportunity'; concall: Plan_BLUESTARCO bullets on data centres and margins"}
  - {name: "Infrastructure projects (inside EMP/CACS)", what_it_does: "Infrastructure contracts; billing shrinking as no major orders are booked; cost overruns and delivery issues reported", share: "not_in_this_document", base: "n/a", source: "concall: Neg_BLUESTARCO bullet 'Shrinking Infrastructure Contribution'; concall: Plan_BLUESTARCO bullet 'Infrastructure projects are being defocused'"}
  - {name: "Unitary products (room ACs, commercial refrigeration, US heat pump supply)", what_it_does: "Room air conditioners (extended summer, early festival stocking), commercial refrigeration (deep freezers, bottled water dispensers, storage water coolers) in degrowth, and heat pumps for the US", share: "~30.6% of Q2FY27 revenue, (d) 897.66 / 2,930.95", base: "Q2FY27 consolidated", source: "deck p.13, p.10"}
  - {name: "Room air conditioners (inside Unitary)", what_it_does: "Room ACs; primary growth about 42% in Q2 vs industry 35% to 40%; cumulative price increases about 13% vs about 18% cost inflation", share: "not_in_this_document as a separate revenue figure", base: "n/a", source: "concall: Pos_BLUESTARCO bullet 'Robust Room AC Demand'; concall: OverallSummary_BLUESTARCO; concall: Neg_BLUESTARCO bullet 'Margin Compression'"}
  - {name: "Commercial refrigeration (inside Unitary)", what_it_does: "Deep freezers, bottled water dispensers, storage water coolers; in degrowth; management expects about 10% H2 growth and single-digit FY growth", share: "not_in_this_document", base: "n/a", source: "deck p.13; concall: Neg_BLUESTARCO bullet 'Commercial Refrigeration Underperformance'; concall: Plan_BLUESTARCO bullet 'Commercial refrigeration remains weak'"}
  - {name: "US heat pump supply (inside Unitary)", what_it_does: "Approved heat pump products gaining traction with a couple of US customers; supply limited; management reiterated potential of about USD 100 million of additional revenue", share: "not_in_this_document", base: "n/a", source: "deck p.12 (US heat pump supplies); concall: Pos_BLUESTARCO bullet 'U.S. Heat Pump'; concall: Plan_BLUESTARCO bullet 'U.S. heat pump supply'"}
  - {name: "Professional equipment and industrial solutions", what_it_does: "Industrial solutions (manufacturing and testing sectors); MedTech business sold on 31-Aug-26; warranty provision write-back lifted margin", share: "~3.3% of Q2FY27 revenue, (d) 97.30 / 2,930.95", base: "Q2FY27 consolidated", source: "deck p.14, p.10"}
  - {name: "MedTech business (sold)", what_it_does: "Sold on 31 August 2026; exceptional gain Rs 23.02 cr in Q2; consideration not in the documents read", share: "n/a (divested)", base: "n/a", source: "deck p.10 footnote, p.14"}
  - {name: "Wholly owned subsidiary in North America and Europe", what_it_does: "Overseas subsidiary set up for North America and Europe (name and year not clear from the slide); not described further in the documents read", share: "not_in_this_document", base: "n/a", source: "deck p.5 (timeline)"}
  - {name: "Arab Malaysian joint venture (South-East Asia)", what_it_does: "Entry into South-East Asia through a joint venture (year not clear from the slide); no figures in the documents read", share: "not_in_this_document", base: "n/a", source: "deck p.5 (timeline)"}
  - {name: "Middle East markets", what_it_does: "Forayed into Middle East markets (timeline only); no figures in the documents read", share: "not_in_this_document", base: "n/a", source: "deck p.5 (timeline)"}
company_leads_with:
  - {fact: "Q2FY27 revenue from operations Rs 2,930.95 cr, +21.0% YoY (Rs 2,422.37 cr); EBITDA excl. other income Rs 202.58 cr, +10.5%; PBT before exceptionals Rs 134.28 cr, +1.6%", period: "Q2FY27", base: consolidated, source: "deck p.10"}
  - {fact: "Net profit Rs 123.91 cr, +25.4% YoY, but includes an exceptional gain of Rs 23.02 cr on the MedTech sale. Excluding it (d) 123.91 - 23.02 = 100.89 vs 98.78, about +2.1%", period: "Q2FY27", base: consolidated, source: "deck p.10 footnote #; (d) arithmetic"}
  - {fact: "Room AC primary growth about 42% in Q2 vs industry 35% to 40%; management says full-year room AC revenue growth could reach 25%", period: "Q2FY27 and FY27 outlook", base: "primary sales (industry basis)", source: "concall: OverallSummary_BLUESTARCO; concall: Pos_BLUESTARCO bullet 'Robust Room AC Demand'; concall: Plan_BLUESTARCO bullet 'Room air conditioner revenue growth'"}
  - {fact: "Unitary products revenue Rs 897.66 cr, +29.4% YoY, but segment EBIT margin 2.3%, down 390 bps; RAC pricing is about 5% below cost even after the October hike", period: "Q2FY27", base: segment, source: "deck p.13; concall: Plan_BLUESTARCO bullet 'pricing remaining about 5% below costs'; concall: Neg_BLUESTARCO bullet 'Margin Compression'"}
  - {fact: "Data centres are the main growth engine: management puts current data-centre revenue at about Rs 2,000 cr, a path to Rs 4,000 cr in three years, and standalone data-centre margins of 10% to 12%. Basis of the Rs 2,000 cr is conflicting in the concall", period: "FY27 and three-year path", base: "not stated", source: "concall: Pos_BLUESTARCO bullet 'Large Data Center Opportunity'; concall: Plan_BLUESTARCO bullets on data centres"}
  - {fact: "Electro-mechanical projects revenue Rs 1,935.99 cr, +16.3%; EBIT margin 6.9%, down 190 bps; segment result down 9.5% on execution delays; order inflows strong", period: "Q2FY27", base: segment, source: "deck p.12"}
  - {fact: "Net cash Rs 289.43 cr at H1FY27 against net borrowings of Rs 417.06 cr a year earlier; net worth Rs 3,486.70 cr (H1FY26 Rs 3,110.96 cr)", period: "H1FY27 vs H1FY26", base: "consolidated (deck p.2 header; p.17 not labelled)", source: "deck p.17"}
memory_draft_check: []
kpis:
  - {id: revenue_from_operations, name_in_document: "Revenue from operations (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.16", kind: own, latest: {value: 2930.95, period: "Q2FY27", base: consolidated, source: "deck p.10 (Q2FY26 2,422.37)"}}
  - {id: h1_revenue, name_in_document: "Revenue from operations, H1 (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.16", kind: own, latest: {value: 6308.87, period: "H1FY27", base: consolidated, source: "deck p.16 (H1FY26 5,404.62)"}}
  - {id: ebitda_excl_oi, name_in_document: "EBITDA (excl. other income) (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.16", kind: own, latest: {value: 202.58, period: "Q2FY27", base: consolidated, source: "deck p.10 (Q2FY26 183.41); H1FY27 377.53 on deck p.16"}}
  - {id: net_profit, name_in_document: "Net profit (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 123.91, period: "Q2FY27", base: consolidated, source: "deck p.10 (includes Rs 23.02 cr exceptional gain; Q2FY26 98.78)"}}
  - {id: eps_q2, name_in_document: "EPS, not annualised (Rs)", unit: "Rs", disclosed: yes, where: "deck p.10", kind: own, latest: {value: 6.03, period: "Q2FY27", base: consolidated, source: "deck p.10 (Q2FY26 4.80)"}}
  - {id: order_book, name_in_document: "Carried-forward order book (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.10, p.16", kind: own, latest: {value: 7229.22, period: "date not stated", base: "not stated", source: "deck p.10 (comparison shown as 30 Sep 2026: Rs 7,120.44 cr)"}}
  - {id: emp_revenue, name_in_document: "EMP/CACS segment revenue (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 1935.99, period: "Q2FY27", base: segment, source: "deck p.12 (Q2FY26 1,664.21)"}}
  - {id: emp_ebit_margin, name_in_document: "EMP/CACS EBIT margin (%)", unit: "%", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 6.9, period: "Q2FY27", base: segment, source: "deck p.12 (Q2FY26 8.8%)"}}
  - {id: unitary_revenue, name_in_document: "Unitary products revenue (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 897.66, period: "Q2FY27", base: segment, source: "deck p.13 (Q2FY26 693.81)"}}
  - {id: unitary_ebit_margin, name_in_document: "Unitary EBIT margin (%)", unit: "%", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 2.3, period: "Q2FY27", base: segment, source: "deck p.13 (Q2FY26 6.2%); company target at least 6.5% for FY27 (concall)"}}
  - {id: professional_ebit_margin, name_in_document: "Professional equipment and industrial solutions EBIT margin (%)", unit: "%", disclosed: yes, where: "deck p.14", kind: own, latest: {value: 23.7, period: "Q2FY27", base: segment, source: "deck p.14 (includes warranty write-back; Q2FY26 9.6%)"}}
  - {id: net_cash, name_in_document: "Net borrowings / (cash) (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.17", kind: own, latest: {value: -289.43, period: "H1FY27", base: "not labelled; deck p.2 says consolidated", source: "deck p.17 (H1FY26 417.06)"}}
  - {id: net_debt_equity, name_in_document: "Net debt / equity (x)", unit: "x", disclosed: yes, where: "deck p.17", kind: own, latest: {value: -0.08, period: "H1FY27", base: "not labelled", source: "deck p.17 (H1FY26 0.13)"}}
  - {id: net_worth, name_in_document: "Net worth (Rs cr)", unit: "Rs cr", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 3486.70, period: "H1FY27", base: "not labelled", source: "deck p.17 (H1FY26 3,110.96)"}}
  - {id: capital_turns, name_in_document: "Capital turns (x)", unit: "x", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 4.0, period: "H1FY27", base: "not labelled", source: "deck p.17 (H1FY26 4.0x)"}}
  - {id: rac_primary_growth, name_in_document: "Room AC primary growth (YoY)", unit: "%", disclosed: yes, where: "concall Pos, OverallSummary", kind: own, latest: {value: 42, period: "Q2FY27", base: "primary sales; industry 35% to 40%", source: "concall: Pos_BLUESTARCO bullet 'Robust Room AC Demand'"}}
  - {id: rac_cumulative_price, name_in_document: "Cumulative RAC price increases vs cost inflation (%)", unit: "%", disclosed: yes, where: "concall Neg, Plan", kind: own, latest: {value: "13 vs 18", period: "cumulative to date", base: "RAC", source: "concall: Neg_BLUESTARCO bullet 'Margin Compression'"}}
  - {id: outsourced_product_mix, name_in_document: "Outsourced product mix (%)", unit: "%", disclosed: yes, where: "concall Plan", kind: own, latest: {value: 15, period: "current (rising to as high as 30)", base: "not stated", source: "concall: Plan_BLUESTARCO bullet 'outsourced product mix'"}}
guidance:
  - {item: "Unitary products EBIT margin FY27", status: given, value: "at least 6.5%, described by management as difficult but achievable; RAC margin to improve in Q3 and reach at least 6.5% in Q4 if pre-summer sales are robust", source: "concall: Plan_BLUESTARCO bullets 'Management reiterated confidence' and 'Management said the 6.5% unitary products margin target'; concall: OverallSummary_BLUESTARCO"}
  - {item: "FY27 revenue growth", status: given, value: "about 25%: about 5% from price and about 20% from volume; upside to 25% to 30% volume growth if summer starts earlier", source: "concall: Plan_BLUESTARCO bullet 'For the full year, management believes 25% revenue growth'"}
  - {item: "RAC revenue growth FY27", status: given, value: "up to 25% for the full year", source: "concall: Plan_BLUESTARCO bullet 'Room air conditioner revenue growth'; concall: Pos_BLUESTARCO bullet 'Robust Room AC Demand'"}
  - {item: "Commercial refrigeration", status: given, value: "about 10% growth in H2 described as satisfactory; single-digit growth for the year; growth from Q3", source: "concall: Plan_BLUESTARCO bullet 'Commercial refrigeration remains weak'"}
  - {item: "Electro-mechanical projects revenue", status: given, value: "growth to pick up from Q3, led by data centres and factories", source: "concall: Plan_BLUESTARCO bullet 'Electromechanical projects order booking'"}
  - {item: "Data-centre revenue", status: given, value: "from about Rs 2,000 cr (basis unclear) to Rs 4,000 cr over three years; FY30 total revenue about Rs 20,000 cr, with about Rs 4,000 cr from data centres and Rs 6,000 to 7,000 cr from broader EMP", source: "concall: Pos_BLUESTARCO bullet 'Large Data Center Opportunity'; concall: Plan_BLUESTARCO bullet 'Data center revenue is expected to rise'"}
  - {item: "Data-centre orders", status: given, value: "Rs 10,000 to 12,500 cr of orders may be finalised this year; order book about Rs 2,000 cr plus about Rs 2,000 cr expected; total data-centre order booking Rs 8,000 cr by 2030 (conflict)", source: "concall: Plan_BLUESTARCO bullets 'Data centers are now the main growth driver' and 'The company said its current data center order book'"}
  - {item: "Margins by segment", status: given, value: "data-centre projects 10% to 12% standalone; broader segment guided at 7% to 7.5%; could move toward 8.5% with heavier data-centre mix", source: "concall: Plan_BLUESTARCO bullet 'Data center projects could generate 10% to 12% margins'"}
  - {item: "Capex FY27", status: given, value: "around Rs 300 cr at the maximum, including product R&D and digital", source: "concall: Plan_BLUESTARCO bullet 'Full-year capex is guided'"}
  - {item: "Outsourced product mix", status: given, value: "from roughly 15% now to as high as 30%", source: "concall: Plan_BLUESTARCO bullet 'The company expects the outsourced product mix'"}
  - {item: "US heat pump revenue", status: given, value: "potential of about USD 100 million of additional revenue; no date given", source: "concall: Plan_BLUESTARCO bullet 'U.S. heat pump supply remains limited'"}
  - {item: "Further RAC price action", status: given, value: "5% price hike from 1 October flowing into November; management says further price action may be needed if costs keep rising", source: "concall: Plan_BLUESTARCO bullets 'A September price increase' and 'Management said the October price increase'"}
  - {item: "Dividend, buyback, net cash deployment", status: not_in_this_document, value: null, source: "deck (whole); concall Pos, Neg, Plan read for it"}
  - {item: "Price and sale proceeds of the MedTech business", status: not_in_this_document, value: null, source: "deck p.10, p.14 (sale completed 31-Aug-26; consideration not given)"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [order_book_cover, pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (asset-light, book value is not the earning base)"]
  reason: "Two-thirds of revenue is projects (MEP, EPC, data-centre chillers) valued on order book and earnings against the 5-year average; the unitary product business (about 31%) is channel equipment and is carried as its own part."
  follows: "differs from ai_dc/cooling note: note reads Blue Star on the projects segment only; here projects stay the main read (order_book_cover) but unitary products are a separate sotp part because they are over 5% of revenue and a different business type"
  sotp_parts:
    - {part: "Electro-mechanical projects and commercial AC systems (EMP/CACS)", method: "order_book_cover with P/E on projects EBIT", input: "segment revenue Rs 1,935.99 cr Q2 FY27 (deck p.12-14); carried-forward order book Rs 7,229.22 cr, date not stated (deck p.10, p.16)"}
    - {part: "Unitary products (room ACs, commercial refrigeration)", method: "pe_on_5y_avg_eps on segment earnings", input: "segment revenue Rs 897.66 cr Q2 FY27 (deck p.13); segment EBIT not_in_profile"}
  needs_input:
    - "order_book_cover: order book in valuation_inputs but its date is not stated; metric not computed by code"
    - "segment EBIT for projects and unitary: not_in_profile; strip warranty write-back and one-offs before using segment margin (cooling note)"
    - "data-centre revenue vs order book of about Rs 2,000 cr: basis not settled in documents"
    - "professional equipment (about 3%) and MedTech sale gain (Rs 23.02 cr) are one-offs; consideration not in documents"
valuation_inputs:
  - {fact: "Segment revenue Q2FY27: EMP/CACS Rs 1,935.99 cr (66.1%), Unitary Rs 897.66 cr (30.6%), Professional Rs 97.30 cr (3.3%); sum equals revenue Rs 2,930.95 cr exactly (d)", perimeter: "consolidated", period: "Q2FY27", source: "deck p.12, p.13, p.14, p.10"}
  - {fact: "Net cash Rs 289.43 cr against net borrowings Rs 417.06 cr a year earlier; net worth Rs 3,486.70 cr", balance_sheet_date: "H1FY27 (30-Sep-26 implied; not labelled)", base: "consolidated per deck p.2 header; p.17 not labelled", source: "deck p.17"}
  - {fact: "Q2FY27 exceptional gain Rs 23.02 cr on MedTech sale (H1: Rs 32.19 cr including Rs 9.17 cr property sale); MedTech sale completed 31-Aug-26; consideration not in the documents read", perimeter: "MedTech", period: "Q2FY27 and H1FY27", source: "deck p.10 footnote, p.14, p.16 footnote"}
  - {fact: "Implied share count (d) Q2 net profit Rs 123.91 cr / EPS Rs 6.03 = about 20.55 cr shares; no fundraise in the documents read. Market cap: not in the documents read", share_count: "about 20.55 cr (d), not stated by the company", source: "deck p.10 (EPS not annualised)"}
  - {fact: "Carried-forward order book Rs 7,229.22 cr; date of this figure not stated", perimeter: "EMP/CACS and related", source: "deck p.10, p.16"}
  - {fact: "Data-centre current revenue about Rs 2,000 cr (concall Pos) or order book about Rs 2,000 cr (concall Plan); basis not settled in the documents", source: "concall: Pos_BLUESTARCO bullet 'Large Data Center Opportunity'; concall: Plan_BLUESTARCO bullet 'The company said its current data center order book'"}
  - {fact: "FY30 revenue framework: about Rs 20,000 cr total; about Rs 4,000 cr data centres; Rs 6,000 to 7,000 cr broader EMP", perimeter: "management framework, FY30", source: "concall: Plan_BLUESTARCO bullet 'Blue Star indicated FY30 revenue'"}
  - {fact: "Broker target price: no broker report in the pack", source: "not in pack"}
break_signals:
  - {signal: "Unitary EBIT margin 2.3% in Q2FY27, down 390 bps YoY, and segment result down 51.4% despite revenue +29.4%", source: "deck p.13"}
  - {signal: "EMP/CACS EBIT margin 6.9%, down 190 bps YoY (8.8%); segment result down 9.5% while revenue rose 16.3%; execution delays on project billing", source: "deck p.12; concall: Neg_BLUESTARCO bullet 'Execution Delays'"}
  - {signal: "H1FY27 EBITDA excl. other income down 1.5% YoY (Rs 377.53 cr vs Rs 383.41 cr); PBT before exceptionals down 12.1% (Rs 259.70 cr vs Rs 295.40 cr)", source: "deck p.16"}
  - {signal: "RAC cumulative price increases about 13% vs about 18% cost inflation; earlier price increases did not stick and forced customer offers and a temporary margin crash", source: "concall: Neg_BLUESTARCO bullet 'Margin Compression and Cost Inflation Pressure'"}
  - {signal: "Industry capacity well above demand; management does not expect competitors to show pricing discipline", source: "concall: Neg_BLUESTARCO bullet 'Competitive Pricing Pressure'; concall: Plan_BLUESTARCO bullet 'does not expect pricing discipline from competitors'"}
  - {signal: "Commercial refrigeration in degrowth; India-made products costlier than prior Chinese imports, needing bigger price rises", source: "concall: Neg_BLUESTARCO bullet 'Commercial Refrigeration Underperformance'"}
  - {signal: "Strong Q2 run-rate may not continue; weaker monsoon could hit Tier 3 to 5 demand; rising rates and tighter consumer finance flagged", source: "concall: Neg_BLUESTARCO bullet 'Demand Risks and Potential Growth Moderation'"}
  - {signal: "No US data-centre participation yet: EPC not viewed as viable there and no liquid-cooling technology; CDU tie-up talks not finalised", source: "concall: Neg_BLUESTARCO bullet 'Geographic and Technology Gaps'; concall: Plan_BLUESTARCO bullet 'multiple discussions on future data center technology'"}
web_facts: []
flags: []
```

## B. KPI values for BLUESTARCO (`cycles/2026Q4/data/kpi/kpi_values.csv`, 51 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2931 | 2422 (Q2 FY26) | 3378 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 203 | 182 (Q2 FY26) | 175 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 7 | 8 (Q2 FY26) | 5 (Q1 FY27) |  | % | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 39 | 10 (Q2 FY26) | 30 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 17 | 17 (Q2 FY26) | 13 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 68 | 43 (Q2 FY26) | 57 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 157 | 132 (Q2 FY26) | 135 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 124 | 99 (Q2 FY26) | 103 (Q1 FY27) |  | Rs cr | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 6.03 | 4.82 (Q2 FY26) | 4.99 (Q1 FY27) |  | Rs | consolidated | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 26.3 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 809.99 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 835.14 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 534.13 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 36.5036 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_from_operations |  | Q2FY27 | 2,930.95 | 2,422.37 (Q2FY26; p.10) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-30 | extract | ok | deck p.2 titles the results consolidated; +21.0% YoY as printed; Q1 FY27 revenue not printed in deck or concall |
| h1_revenue |  | H1FY27 | 6,308.87 | 5,404.62 (H1FY26; p.16) |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-10-30 | extract | ok | deck p.2 titles the results consolidated; pq empty: half-year line and previous half not printed |
| ebitda_excl_oi |  | Q2FY27 | 202.58 | 183.41 (Q2FY26; p.10) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-30 | extract | ok | EBITDA excluding other income as printed; Q1 FY27 EBITDA not printed in deck or concall |
| net_profit |  | Q2FY27 | 123.91 | 98.78 (Q2FY26; p.10) | not disclosed |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-30 | extract | ok | net profit includes exceptional gain of Rs 23.02 cr on MedTech sale (p.10 footnote); Q1 FY27 net profit not printed in deck or concall; Q2 F |
| eps_q2 |  | Q2FY27 | 6.03 | 4.80 (Q2FY26; p.10) | not disclosed |  | Rs | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-30 | extract | ok | EPS not annualised, as printed; Q1 FY27 EPS not printed in deck or concall |
| order_book |  | date not stated | 7,229.22 | not disclosed | not disclosed | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-10-30 | extract | ok | date of this figure not printed; deck compares it with 30 Sep 2026 figure of Rs 7,120.44 cr (p.10, also p.16); Card value 7,229.22 is undate |
| emp_revenue |  | Q2FY27 | 1,935.99 | 1,664.21 (Q2FY26; p.12) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-10-30 | extract | ok | Electro-Mechanical Projects and Commercial Air Conditioning Systems segment revenue; Q1 FY27 segment revenue not printed in deck or concall |
| emp_ebit_margin |  | Q2FY27 | 6.9% | 8.8% (Q2FY26; p.12) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-10-30 | extract | ok | EMP/CACS segment EBIT margin; Q2FY26 8.8% on same page; Q1 FY27 segment EBIT margin not printed in deck or concall |
| unitary_revenue |  | Q2FY27 | 897.66 | 693.81 (Q2FY26; p.13) | not disclosed |  | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-30 | extract | ok | Unitary Products segment revenue; Q1 FY27 segment revenue not printed in deck or concall |
| unitary_ebit_margin |  | Q2FY27 | 2.3% | 6.2% (Q2FY26; p.13) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-30 | extract | ok | Unitary Products segment EBIT margin; Q2FY26 6.2% on same page; Q1 FY27 segment EBIT margin not printed in deck or concall |
| professional_ebit_margin |  | Q2FY27 | 23.7% | 9.6% (Q2FY26; p.14) | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-10-30 | extract | ok | Professional Equipment and Industrial Solutions segment; margin helped by warranty provision write-back after MedTech sale (p.14); Q1 FY27 s |
| net_cash |  | H1FY27 | -289.43 | 417.06 (H1FY26; p.17) |  | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-10-30 | extract | ok | net borrowings/(cash) as printed with minus sign (net cash); deck page not labelled for basis; Printed as Net Borrowings/(Cash Position) 417 |
| net_debt_equity |  | H1FY27 | -0.08 | 0.13 (H1FY26; p.17) |  | not disclosed | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-10-30 | extract | ok | net debt to equity as printed; pq empty: half-year line and previous half not printed; searched deck and concall |
| net_worth |  | H1FY27 | 3486.70 | 3110.96 (H1FY26; p.17) |  | not disclosed | Rs cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-10-30 | extract | ok | net worth as printed; pq empty: half-year line and previous half not printed; searched deck and concall |
| capital_turns |  | H1FY27 | 4.0 | 4.0x (H1FY26; p.17) |  | not disclosed | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-10-30 | extract | ok | capital turns printed as 4.0x; pq empty: half-year line and previous half not printed; searched deck and concall |
| rac_primary_growth |  | Q2FY27 | 42% | not disclosed | not disclosed |  | % | not stated | concall/Q2FY27/OverallSummary_BLUESTARCO_Q2FY27_6aecc67dbf0d | 2026-11-05 | extract | ok | concall summary, no page; primary growth of about 42% vs industry estimate 35% to 40%; Concall gives about 42 percent primary growth for Q2  |
| rac_cumulative_price |  | cumulative to date | 13% | not disclosed | not disclosed | not disclosed | % | not stated | concall/Q2FY27/Neg_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c4245450 | 2026-11-05 | extract | ok | concall summary, no page; cost inflation about 18% in same file; the October hike is not in the 13%; Concall gives cumulative price action o |
| outsourced_product_mix |  | current (rising to as high as  | 15% | not disclosed | not disclosed | not disclosed | % | not stated | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | extract | ok | concall summary, no page; outsourced product mix roughly 15% now, as high as 30% expected; Concall gives 15 percent current share; no year-a |
| dc_cooling_orders | yes | Q2 FY27 | 2,000 | not disclosed | not disclosed |  | Rs cr | not stated | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | extract | ok | concall summary, no page; current data centre order book about Rs 2,000 cr with another Rs 2,000 cr expected; Rs 10,000-12,500 cr may be fin |
| segment_growth_margin | yes | Q2 FY27 | 16.3% | not disclosed | not disclosed |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-10-30 | extract | ok | EMP/CACS segment revenue growth YoY; EBIT margin 6.9% on same page; commercial refrigeration not reported separately; 16.3 percent is the Q2 |
| capacity_additions | yes | Q2 FY27 |  |  |  |  |  |  |  |  | extract | not_disclosed | searched deck and concall; no Q2 chiller or heat exchanger capacity figure printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_unitary_products_ebit_margin_fy27 | at least 6.5% margin for the year | FY27 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; Neg file calls the target difficult but achievable |
| guidance_fy27_revenue_growth | 25% revenue growth is achievable for the full year, including about 5% from price increases and roughly 20% from volume | FY27 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; upside to 25% to 30% volume growth if summer starts earlier |
| guidance_rac_revenue_growth_fy27 | as high as 25% for the full year | FY27 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; Pos file: room AC revenue growth could reach 25% for the full year |
| guidance_commercial_refrigeration | would be pleased with about 10% growth in H2 despite current weakness | H2 FY27 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; growth from Q3 onward; still expects only single-digit growth for the year |
| guidance_electro_mechanical_projects_revenue | revenue growth is expected to pick up from Q3 | from Q3 FY27 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; led mainly by data centres and factories; infrastructure de-emphasised |
| guidance_data_centre_revenue | data centre revenue expected to rise from about Rs. 2,000 crore in FY27 to Rs. 4,000 crore over three years | FY27 and over three years | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; same file: FY30 total revenue around Rs. 20,000 crore, of which about Rs. 4,000 crore data centres |
| guidance_data_centre_orders | roughly Rs. 10,000 crore to Rs. 12,500 crore of orders may be finalized this year | this year | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; data centre order book about Rs. 2,000 crore now; total data centre order booking Rs. 8,000 crore by 2030 |
| guidance_margins_by_segment | data centre projects could generate 10% to 12% margins on a standalone basis; broader segment guided at 7% to 7.5% | not stated | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; heavier data centre mix could lift segment toward 8.5%; period not given |
| guidance_capex_fy27 | around Rs. 300 crore at the maximum, including product R&D and digital initiatives | FY27 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page |
| guidance_outsourced_product_mix | increase from roughly 15% currently to as high as 30% | not stated | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; period not given |
| guidance_us_heat_pump_revenue | potential for an additional USD 100 million of revenue | not stated | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; US heat pump supply remains limited |
| guidance_further_rac_price_action | a 5% price hike from 1 October is expected to flow through later in the month and into November | from 1 Oct 2026 | concall/Q2FY27/Plan_BLUESTARCO_Q2FY27_6aecc67dbf0d3c9c424545 | 2026-11-05 | ok | concall summary, no page; pricing still about 5% below costs after the hike, further action may be needed |
| guidance_dividend_buyback_net_cash_deployment | not given |  |  |  | not_disclosed | searched deck and concall (Overall, Pos, Neg, Plan); no dividend, buyback or cash deployment guidance |
| guidance_price_and_sale_proceeds_of_the_medtech_b | not given |  |  |  | not_disclosed | searched deck; MedTech sale completed 31 Aug 2026 (p.14) but consideration not printed; p.10 gives only the exceptional gain of Rs 23.02 cr |

**Profile may be stale** (fetch agent, 2026-10-30): Sale of the MedTech business completed on August 31, 2026 (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['order_book_cover', 'pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (asset-light, book value is not the earning base)']
- reason: Two-thirds of revenue is projects (MEP, EPC, data-centre chillers) valued on order book and earnings against the 5-year average; the unitary product business (about 31%) is channel equipment and is carried as its own part.; follows: differs from ai_dc/cooling note: note reads Blue Star on the projects segment only; here projects stay the main read (order_book_cover) but unitary products are a separate sotp part because they are over 5% of revenue and a different business type; needs input: ['order_book_cover: order book in valuation_inputs but its date is not stated; metric not computed by code', 'segment EBIT for projects and unitary: not_in_profile; strip warranty write-back and one-offs before using segment margin (cooling note)', 'data-centre revenue vs order book of about Rs 2,000 cr: basis not settled in documents', 'professional equipment (about 3%) and MedTech sale gain (Rs 23.02 cr) are one-offs; consideration not in documents']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 36102.1 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -89.7 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 835.14 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 924.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/BLUESTARCO/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 36012.5 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 38.97 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 67.5905 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 87.43 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 20.0857 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.309 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 20.0857 (DB freeze 2026-12-04) |
| pb | 10.5211 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.47 | % | ok | screener | stocks/BLUESTARCO/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 36,102 cr; rank (trading universe) 256; GICS Building Products; last results 2026-10-29.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 6,046 cr | 267 cr | 4.4 | 168 cr | 8.73 | 17.6 | 0.54 | 92 cr | -126 cr |
| 2023 | 7,977 cr | 421 cr | 5.3 | 400 cr | 14.65 | 34.1 | 0.50 | 243 cr | -117 cr |
| 2024 | 9,685 cr | 575 cr | 5.9 | 415 cr | 20.94 | 21.1 | 0.09 | 289 cr | -152 cr |
| 2025 | 11,968 cr | 778 cr | 6.5 | 591 cr | 28.92 | 20.8 | 0.12 | 688 cr | 316 cr |
| 2026 | 12,402 cr | 721 cr | 5.8 | 528 cr | 27.18 | 16.2 | 0.24 | 154 cr | -175 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 534 cr; 1y / 3y TTM NI CAGR -2.206 / 6.864; quality comment: valid data
- Net cash Rs 90 cr at 31-Mar-26 (total debt 810 - cash 900, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 835 cr at 30-Sep-26; gross debt FY21 510, FY22 554, FY23 662, FY24 243, FY25 381, FY26 810. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 10.52; P/E 67.6; fwd P/E 1y / 2y 63.8 / 47.1
- Estimates: FY1 revenue growth 16.617; FY1 / FY2 EPS growth 4.726 / 41.842
- Price: close 1,756.00; change 1m / 3m / 6m / 1y 7.9% / 17.8% / 11.1% / -0.5%; distance from 52-week high -13.5%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 36.50% (0.00 pp), MF 21.65% (0.03 pp), FII 12.29% (-0.46 pp), pledged n/a%
- Street: 26 recommendations, buy ratio 0.5 (3m ago 0.5)
- Quant percentiles: quality 52.7166, STG 25.8786, LTG 66.8648, value 15.6891, RS 1y 47.8125, momentum 72.1068; bottom-quintile: value [cutoff: 0.49325, got: 0.4099], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 0.1077 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.5894 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 21.6501 | >= 2.5 |
| default probability (SDP) | 0.0295 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       value_score [cutoff: 0.49325, got: 0.4099], .
Liquidity: avg Rs 92.8561 cr/day; % days 100; one-mil % 0.1077; max 0.5894.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BLUESTARCO/quarterly.csv` <- https://www.screener.in/company/BLUESTARCO/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2276.0 | 20.0 | 149.0 | 7.0 | 19.0 | 131.0 | 96.0 | 4.68 |
| Dec 2024 | 2807.0 | 25.0 | 209.0 | 7.0 | 21.0 | 179.0 | 132.0 | 6.45 |
| Mar 2025 | 4019.0 | 21.0 | 279.0 | 7.0 | 24.0 | 249.0 | 194.0 | 9.42 |
| Jun 2025 | 2982.0 | 4.0 | 199.0 | 7.0 | 16.0 | 163.0 | 121.0 | 5.88 |
| Sep 2025 | 2422.0 | 6.0 | 182.0 | 8.0 | 10.0 | 132.0 | 99.0 | 4.82 |
| Dec 2025 | 2925.0 | 4.0 | 220.0 | 8.0 | -44.0 | 108.0 | 81.0 | 3.92 |
| Mar 2026 | 4072.0 | 1.0 | 326.0 | 8.0 | 45.0 | 300.0 | 227.0 | 11.04 |
| Jun 2026 | 3378.0 | 13.0 | 175.0 | 5.0 | 30.0 | 135.0 | 103.0 | 4.99 |
| Sep 2026 | 2931.0 | 21.0 | 203.0 | 7.0 | 39.0 | 157.0 | 124.0 | 6.03 |

## 3. Return since the last rebalance

- ai_dc: 13.3% (2026-09-17 -> 2026-12-03); vs benchmark 7.1 pp; contribution 0.8 pp; sub-sector -15.2 pp; stock-specific 22.3 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BLUESTARCO/Q2FY27/`)

Call: 2026-11-05; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88486.pdf

**Summary**

Management framed the quarter as a clearer recovery after a weak first quarter, with consolidated Q2 revenue rising about 21% while operating profit increased about 10.5%, even as margins remained under pressure. Growth was broad-based, led by exceptionally strong room air conditioner demand, where primary growth of about 42% outpaced estimated industry growth of 35% to 40%, helped by an extended summer and early festival stocking. At the same time, management acknowledged a tension between volume and profitability, noting that material cost inflation is still running ahead of pricing, with cumulative price actions of about 13% versus roughly 18% inflation and a September increase only flowing through from October. The company reaffirmed its full-year unitary products margin target of at least 6.5%, supported by pricing, portfolio changes, and cost actions. Beyond consumer durables, electromechanical projects were shifting toward data centers and factories, while commercial refrigeration remained weak. Management said the second half should improve with festival-season demand, and full-year revenue growth of around 25% was described as achievable if demand stays strong.

**Positives**

- **Robust Room AC Demand and Market Share Resilience**: The core room air conditioner business delivered strong positive momentum, supported by an extended summer, delayed monsoon conditions, and early festival stocking. Management indicated Q2 and H1 growth remained healthy, with primary demand running around 42% in Q2 and the company broadly holding market share despite pricing actions earlier in the season. The outlook remains constructive, with management expecting room AC revenue growth could reach 25% for the full year and potentially higher volume growth if summer starts earlier, indicating that seasonal demand and market positioning should continue to support top-line performance.
- **Improving Growth Outlook Across Cooling and Refrigeration**: Beyond room air conditioners, the company highlighted signs of revival in commercial refrigeration after a period of weakness, with management expecting growth to resume from Q3 onward. Unit volumes and revenue in the broader unitary products business were also supported by strong seasonal demand, while management noted demand has generally exceeded expectations so far. This points to a favorable near-term trajectory across multiple cooling categories, with the business entering the second half with better demand conditions than earlier in the year.
- **Revenue Growth Momentum with Path to Profit Recovery**: The company posted solid Q2 performance, with consolidated revenue up about 21% and operating profit up about 10.5%, reflecting broad-based strength across segments. Management described the quarter as one of consolidation after a weak Q1 and was more constructive on profitability than before, supported by cost optimization, price actions, product mix changes, and other margin-restoration initiatives. While margins remain under pressure, the company is clearly executing on levers that could improve profitability as demand and pricing normalize.
- **Electromechanical Projects Expansion Led by Data Centers**: The electromechanical projects business showed strong momentum, with segment revenue growing 16.3% and order inflows improving meaningfully. Data centers have become the primary growth engine, with management describing demand as exceptional and expecting substantial order finalization over the coming periods. The business is also seeing healthy inquiry traction from factories, while management has intentionally reduced emphasis on lower-return infrastructure work in favor of specialized, higher-quality growth opportunities.
- **Large Data Center Opportunity with Attractive Economics**: The company sees a sizable and structurally attractive data center opportunity, with management citing a very large near-term addressable order pipeline and long-term revenue potential. Current data center revenue is around Rs. 2,000 crore, with a path toward Rs. 4,000 crore over three years, and management also indicated meaningful order-book expansion ahead. These projects are expected to carry stronger standalone margins of about 10% to 12%, supported by favorable payment terms, short project durations, and some price-escalation protection, which together improve the quality of growth and cash generation potential.
- **Strengthened Balance Sheet and Better Working Capital Management**: The company ended the quarter in a net cash position of Rs. 289 crore, a notable improvement from net borrowings of Rs. 417 crore a year earlier. This turnaround was driven by better working capital management and lower working capital intensity, indicating improved financial discipline. The stronger balance sheet gives the company greater flexibility to fund growth, support product development, and absorb near-term volatility while maintaining financial stability.
- **Positive Product and Cost Actions Supporting Margin Recovery**: Management emphasized several constructive actions aimed at restoring margins without compromising product quality or performance. In room ACs and related cooling products, the company is pursuing value engineering, feature rationalization, alternate components, and portfolio changes to improve affordability and competitiveness. Cost optimization initiatives are already beginning to show results, and unallocable expenses are also trending lower due to tighter cost control and improved allocation discipline, all of which should support future profitability if demand remains firm.
- **U.S. Heat Pump and International Growth Optionality**: The international heat pump opportunity remains an attractive longer-term growth avenue, with approved products beginning to gain traction with customers in the U.S. Management reiterated the potential for this business to add about USD 100 million of revenue, suggesting meaningful optionality beyond the core domestic portfolio. While the opportunity is still developing and supply is limited, early customer adoption indicates a positive pathway for scaling this line over time.

**Negatives**

- **Margin Compression and Cost Inflation Pressure**: The company is facing sustained margin pressure because raw material costs continue to rise faster than pricing actions can fully absorb. In room air conditioners, cumulative price increases of roughly 13% have still trailed an estimated 18% cost increase, leaving about a 5% gap even after the October hike. Earlier pricing actions also failed to stick, forcing customer offers and causing a temporary margin crash, while segment results fell sharply year over year as higher input costs outweighed revenue growth. Management continues to describe the 6.5% unitary margin target as difficult and dependent on strong demand, meaning profitability remains vulnerable if inflation persists or pricing power stays limited.
- **Demand Risks and Potential Growth Moderation**: Although current demand has been strong, management flagged several risks that could weaken future sales momentum. A weaker monsoon could hurt demand in Tier 3, 4 and 5 towns, while rising interest rates and tighter consumer finance could reduce affordability and slow purchases. The company also cautioned that the strong Q2 run-rate may not continue and that growth could taper after the seasonal lift from an extended summer. The full-year outlook still depends heavily on maintaining at least 25% demand growth, making the business exposed to any normalization in seasonal conditions or consumer sentiment.
- **Competitive Pricing Pressure and Weak Industry Discipline**: Management does not expect pricing discipline to improve because industry capacity, including OEMs, remains well above demand. The market is expected to stay highly competitive as players pursue share gains while trying to defend margins, which limits the company’s ability to raise prices and restore profitability. This oversupplied backdrop also increases the risk that price increases will not hold, as seen in the room AC business earlier in the year. As a result, the company must keep fighting for business in a tough pricing environment rather than relying on an orderly industry recovery.
- **Execution Delays and Weakness in Electromechanical Projects and Infrastructure**: The electromechanical projects business has faced execution delays that slowed billing growth despite healthy order inflows, and infrastructure work remains under pressure from cost overruns, delivery issues, and persistent margin weakness. Management is actively reducing its focus on infrastructure and reallocating resources toward data centers and factories because the segment has become less attractive on profitability grounds. The commentary suggests that some parts of the projects portfolio are difficult to execute profitably, with growth increasingly dependent on narrower, more specialized work and less on the legacy infrastructure mix.
- **Commercial Refrigeration Underperformance**: Commercial refrigeration remains a weak spot, with management describing the business as fragmented and still in degrowth. Demand has been hurt by soft FMCG spending, weak deep freezer and cold-chain equipment demand, and the fading of the earlier quick-commerce dark store boost. India-made products also remain more expensive than prior Chinese imports, and the business needs larger price increases than room air conditioners to cover its higher input cost structure, which further restrains demand. Management sees long-term potential, but near-term performance is still below expectations and only modest growth is anticipated.
- **Geographic and Technology Gaps in Data Center Opportunity**: The company is not currently positioned to participate in the U.S. data center market because EPC contracting there is not viewed as viable and it lacks the technology for liquid cooling and related offerings. Management has mentioned possible future partnerships or technology arrangements, but nothing concrete has been finalized. This means part of the global growth opportunity remains inaccessible for now, leaving the company dependent on domestic execution and on future capability-building before it can compete more broadly in higher-value cooling niches.
- **Shrinking Infrastructure Contribution**: Infrastructure billing is still a meaningful part of the business, but it is shrinking as the company no longer books major orders in the segment. Management has indicated that the segment’s contribution varies materially with the order book and that current billing is being reduced as resources are shifted elsewhere. This creates a structural headwind for the mix, since the company is consciously stepping away from a historically important revenue source due to weaker returns and execution issues.

**Plans / guidance**

- Management said Q2 is being used as a recovery and consolidation period after a weak Q1, with initiatives underway to improve margin levels, especially in unitary cooling products, and expects the company to finish the year in the right direction.
- The company identified the key demand windows for the rest of FY27 as the Diwali-to-year-end festival season and the February-March pre-summer period, which management believes will be decisive for final margin outcomes.
- Management reiterated confidence in reaching at least 6.5% margin for the year, saying the target depends on the strength of the festive season and the pre-summer sales window.
- Room air conditioner revenue growth is expected to reach as high as 25% for the full year, supported by a good FY27 season, an extended summer, and positive festival-season demand.
- Commercial refrigeration is showing signs of revival and is expected to begin growing from Q3 onward, with management saying it would be pleased with about 10% growth in H2 despite current weakness.
- The company plans to rejig its product portfolio in room air conditioners as a top priority to rebuild margins, using price increases, value engineering, feature rationalization, alternate components, and possible outsourcing of some entry-level products.
- Management expects room air conditioner margins to improve further in Q3 and believes the segment can reach at least a 6.5% margin in Q4 if pre-summer sales are robust.
- Electromechanical projects order booking has been strong, and revenue growth is expected to pick up from Q3, led mainly by data centers and factories, while infrastructure is being de-emphasized.
- Management expects robust room AC demand during the festival season and anticipates more data center MEP project orders in the coming months, while also seeing a revival in commercial air conditioning and refrigeration demand.
- For the full year, management believes 25% revenue growth is achievable, including about 5% from price increases and roughly 20% from volume growth, with potential upside to 25% to 30% volume growth if the summer starts earlier.
- Management said the 6.5% unitary products margin target is difficult but achievable and will require scale, sustained demand, and a mix of price increases, portfolio rejigging, value engineering, feature removal, alternate components, and selective outsourcing.
- The company expects a significant share of revenue to be realized in Q4, especially in March, making seasonal demand conditions an important execution variable.
- Management does not expect pricing discipline from competitors and anticipates aggressive competition as companies continue to fight for market share while protecting margins.
- A September price increase in RAC was not reflected in Q2 and will only start to contribute from October, while a 5% price hike from 1 October is expected to flow through later in the month and into November.
- Management said the October price increase will still not fully bridge the gap versus cumulative cost inflation, with pricing remaining about 5% below costs even after the hike, implying further price action may be needed if costs keep rising.
- Infrastructure projects are being defocused because of cost overruns, execution delays, and persistent margin pressure, with resources being redirected toward data center and factory opportunities.
- Data centers are now the main growth driver, and management expects unprecedented demand, estimating that roughly Rs. 10,000 crore to Rs. 12,500 crore of orders may be finalized this year.
- The company said its current data center order book is about Rs. 2,000 crore, expects another Rs. 2,000 crore of booking, and sees total data center order booking reaching Rs. 8,000 crore by 2030 as announced projects convert.
- Data center revenue is expected to rise from about Rs. 2,000 crore in FY27 to Rs. 4,000 crore over three years, and Blue Star indicated FY30 revenue could be around Rs. 20,000 crore, with about Rs. 4,000 crore from data centers and Rs. 6,000 crore to Rs. 7,000 crore from the broader electromechanical projects business.
- The electromechanical projects business will prioritize margins and free cash flow over market share, with profitability the core selection criterion as the company shifts resources away from infrastructure and toward specialized data center work.

**Delivered this quarter (executed actions)**

- Q2 FY27 consolidated revenue increased about 21% and operating profit rose about 10.5%, with growth driven broadly across segments and especially by room air conditioners, which benefited from an extended summer and early festival stocking.
- The room air conditioner market remained strong, with Blue Star estimating primary growth of about 42% in Q2 standalone and about 28%–29% in H1 versus industry growth of about 35% to 40% in Q2 and around 30% in H1 value terms, while the company said it broadly held market share despite some April share loss from aggressive price increases.
- Management undertook a series of initiatives in Q2 to rebuild margins, particularly in unitary cooling products, after the weak Q1 performance, and said cost optimization efforts are beginning to show results.
- The company ended the quarter with a carried forward order book of Rs. 7,229 crore, up from Rs. 7,120 crore a year earlier and Rs. 6,923 crore at March 31, 2026, indicating stable order visibility.
- Blue Star reported a net cash position of Rs. 289 crore versus net borrowings of Rs. 417 crore last year, driven by better working capital management and lower working capital levels.
- Electromechanical Projects and Commercial Air Conditioning Systems revenue grew 16.3% to Rs. 1,936 crore, supported by demand from data centers and healthy inquiry traction from factories, while commercial air conditioning demand remained strong across healthcare, education and industrial segments.
- Billing growth in the Electromechanical Projects business lagged during the quarter because execution of several projects was delayed.
- Unitary Products revenue increased 29.4% to Rs. 898 crore, supported by strong room AC demand from a delayed monsoon and an extended summer.
- Segment result in the unitary business fell to Rs. 21 crore, or 2.3% of revenue, from Rs. 43 crore and 6.2% a year ago, reflecting margin compression from input cost inflation and incomplete price pass-through.
- The Professional Electronics and Industrial Systems segment posted 51% revenue growth to Rs. 97 crore in Q2 FY27, with segment result rising to Rs. 23 crore from Rs. 6.2 crore and margin expanding to 23.7% from 9.6%.
- The company completed the sale of its MedTech business on August 31, 2026 for Rs. 35.6 crore, and the removal of related warranty obligations enabled a write-back of provisions that supported profitability.
- Industrial Solutions maintained strong growth momentum while data security solutions delivered steady performance.
- The data center opportunity in segment 1 remained in early execution, with order booking largely occurring in the first half; management described these projects as 8 to 9 month jobs with good payment terms and some contracts containing base-rate pricing with escalation protection.
- Unallocable expenses improved as the company earned more income on surplus funds after moving from a borrowing position to a cash position, while tighter cost control and better allocation discipline further reduced overheads.
- Management said the Rs. 77 crore provision write-back in cash flow was mainly due to routine reversals of warranties and incentive provisions that are typically settled or no longer required by quarter 2.
- MedTech revenue for FY26 was stated at Rs. 41 crore.
- ... more in `stocks/BLUESTARCO/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management said the quarter was marked by strong top-line growth but clear margin pressure, with revenue up 13.3% year over year even as PBT before exceptional items fell 23.7%. The main drag was unprecedented commodity inflation, rupee depreciation and other input-cost pressures, while only about 5% of a planned 13% price increase had been passed through, leaving Segment II particularly weak. Within that segment, commercial refrigeration underperformed and margins were hit by promotional spending and deferred discretionary costs, although management stressed the weakness was genuine rather than a timing issue. In room air conditioners, the company accepted lower margins to defend market share, stepped up consumer schemes, financing, advertising and field marketing, and said share recovered in June after an early-year decline. Segment I held up better, supported by commercial AC, projects and international business, including data centers, which management described as a major growth engine. Near term, management expects only marginal improvement in Q2, stronger recovery in Q3 and Q4, and reiterated full-year Segment II operating margin guidance above 6.5%.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 5.9** (previous 3.9 at 2026-09-07); NA: none; caps: NNS capped at 3: Fraud or accounting irregularity reported in news theme_details (tax credit irregularities tied to fabricated e-waste records naming the company); Composite ceiling: worst dimension NNS=3 capped QS at 5.9 (uncapped would be 6.2); sector label: HVAC consumer durables and electromechanical projects (MEP)

**MGS (management narrative): 8** (previous 8)
- Data center business quantified: current DC revenue ~Rs 2,000 crore with a stated path to Rs 4,000 crore over three years and 10%–12% standalone margins, indicating a material, margin-accretive growth vector
- Strong RAC momentum: Q2 primary demand ~42% (vs industry 35%–40%) with management guiding up to ~25% full-year RAC revenue growth, suggesting above-market execution
- Company-level growth delivery: Q2 consolidated revenue up ~21% with operating profit up ~10.5%, evidencing demand traction beyond narrative
- Order visibility and pipeline: carried-forward order book at Rs 7,229 crore and management expects substantial DC order finalization in coming periods
- Balance sheet strength enabling growth: net cash position of Rs 289 crore (vs net borrowings of Rs 417 crore YoY) improves capacity to fund scaling and product initiatives
- Full-year outlook: management stated ~25% FY27 revenue growth is achievable (c. 5% price, c. 20% volume), reinforcing forward momentum

**RSS (risks from the call): 5** (previous 5)
- Gross margin pressure acknowledged: cumulative price hikes (~13%) lag ~18% input-cost inflation, leaving ~5% gap even after the October increase
- Unitary segment profitability compressed: segment result fell to Rs 21 crore (2.3% margin) from Rs 43 crore (6.2%) YoY due to incomplete cost pass-through
- Competitive intensity: management does not expect pricing discipline to improve given excess industry capacity, constraining ability to recover costs
- Execution risk in projects: E&M billing growth lagged due to execution delays despite healthy inflows, highlighting delivery risk
- End-market softness in commercial refrigeration: business described as fragmented and in degrowth, with India-made products costlier than prior Chinese imports
- Mitigations are in progress but not yet proven sufficient: cost optimization, portfolio rejig, selective outsourcing, and DC contracts with some escalation protection; unitary margin target of at least 6.5% remains described as difficult and demand-dependent
- Demand sensitivity noted: reliance on festival and pre-summer windows; management cautioned Q2 run-rate may not sustain if seasonal lift normalizes

**BOS (brokers' opinion): 8** (previous 7)
- Both brokers identify data-centre MEP as the principal growth lever, with PL citing ~INR20bn order inflow in H1FY27 and management’s target of ~INR40bn bookings in FY27, providing a concrete, dated pipeline catalyst
- Emkay highlights cumulative price hikes of ~13% including ~5% in Oct-26 to restore gross margins — a specific, already-triggered action that underpins margin recovery
- Emkay quantifies near-term operating targets (EMP & CAC EBITM 7–7.5% in FY27; UP EBITM 6–6.5% full year) and management targeting ~25% full-year RAC growth (implying stronger 2H), giving clear trigger conditions
- Ratings lean positive (Emkay Buy, +22.5% implied upside to Rs2,000; PL Accumulate with SOTP-based TP Rs1,783) while reiterating a thesis centered on price pass-through, product re-engineering, and data-centre execution
- Cross-broker corroboration: both notes emphasize RAC demand outperformance (PL: Blue Star RAC primary sales +~42% YoY in Q2FY27) and the same catalysts (price hikes, data-centre conversion/execution)

**BRS (brokers' risks): 6** (previous 6)
- Most material risk flagged is margin pressure from input-cost inflation with incomplete pass-through — PL notes RM costs +~18% since Jan’26 vs ~13% cumulative price hikes leaving ~5% gap; UCP EBIT margin contracted to 2.7% (–320bps), directly tempering earnings
- Execution risk on data-centre/EMP projects is pivotal — PL states valuation is sensitive to delivery and under-delivery would require estimate cuts; Emkay flags PEIS/project-timing volatility leading to earnings volatility
- Working-capital/inventory build and cash-conversion sensitivity are highlighted by both (Emkay: NWC/cash conversion monitorable; PL: WC build could pressure cash flow), raising balance-sheet/FCF risks alongside elevated D&A
- Competitive intensity in RAC and dependence on seasonality (pre-summer) are cited by PL as additional pressures on pricing and margin recovery
- Broker sentiment shows mild divergence (Emkay Buy vs PL downgrade to Accumulate with TP cut), indicating the risks are material enough to temper the thesis despite growth drivers

**NPS (news positives): 7** (previous 2)
- UBS initiated coverage with a 'Buy' and Rs 2,000 target (c.31.6% implied upside); cited structural MEP growth, rising data-centre investments, and Blue Star’s 14.2% room AC market share; shares rose ~2.8% on the note (2026-10-09)
- Q2 print showed company-specific growth: net profit +25% YoY to Rs 1.24 bn and revenue +21% to Rs 29.31 bn; unitary products sales +29.4% and EMPS +16.3%; management pointed to a healthy data-centre project pipeline and planned price hikes/cost optimisations (2026-10-29)
- Lower copper prices highlighted as a margin tailwind for AC components (evaporators, condenser coils); stock up ~5% on the development, directly benefiting Blue Star’s input costs (2026-11-19)
- Company named as a key player in a fast-growing data-centre cooling market (USD 19.5bn in 2026 to USD 42bn by 2031; 16.5% CAGR), reinforcing a structural end-market opportunity (2026-11-11)

**NNS (news negatives): 3** (previous 9)
- Indian tax authorities faulted Blue Star in an e-waste recycling fraud probe; reliance on fabricated recycler records led to wrongly claimed tax credits, with Blue Star’s share at ~$186,600; company ceased dealings with the vendor (2026-09-30)
- Unitary cooling products EBIT margin contracted by 4 ppt YoY to 2.3% in Q2; stock fell ~4.9%, with raw-material inflation and competition cited; Investec downgraded to 'Sell' with Rs 1,485 TP on weak profitability (2026-10-30)
- Separate coverage flagged weak Q2 cooling-products margin as a core-business underperformance that hit sentiment (2026-10-30)
- Given the explicit allegation of tax credit irregularities tied to a fraud investigation naming the company, the fraud/accounting-irregularity auto-cap applies to NNS

## 6. Broker reports (S3 `aiBrokerReport_output/BLUESTARCO/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Emkay Global Financial Services Ltd., 2026-11-01** (Q2FY27): Buy; TP 2000 (previous 1900); CMP 1633  [`Main_BLUESTARCO_Q2FY27_6e54784fd5034069e5d142c3.json`]

Thesis: Blue Star's near-term thesis rests on multi-segment revenue growth led by a recovering Unitary Products business (which delivered the strongest yoy growth in the quarter) while EMP & CAC continue to hold margins better. Management is pursuing calibrated price hikes and product re‑engineering to offset elevated commodity costs, and it targets strong RAC growth for the year which underpins revenue visibility. The call assumes that price actions, mix shifts and outsourcing measures will sustain EBITDA margin recovery from current trough levels and translate into improving EPS through the outer years; if these operational levers fail to offset raw-material inflation, earnings and cashflow forecasts will need to be revised downward.

Catalysts: Management targeting ~25% full-year RAC growth (implying stronger 2H); Calibrated price hikes taken (~13% cumulative, including ~5% in Oct-26) to restore gross margins; Strong UP segment recovery (UP delivered the largest yoy growth in the quarter); EMP and CAC margin target remains intact at 7-7.5% for FY27; UP segment EBITM target of 6-6.5% on a full-year basis; Potential upside from a growing data centre business (standalone operating structure benefits)

Risks: Elevated raw-material and commodity cost inflation (management states cumulative cost inflation since Jan-26); Sustained pressure on Unitary Products (UP) margins (UP margins noted as under stress); Weak macro environment (eg poor monsoons) depressing rural demand and discretionary RAC sales; Rising interest rates increasing finance costs and monitorable for margins; Execution risk on calibrated price hikes and product re‑jigging to recover margins; Project-timing volatility in PEIS leading to earnings volatility; Working-capital and inventory build required for launches could strain cash flows if launches delay

**PL Capital (Prabhudas Lilladher), 2026-10-30** (Q2FY27): Accumulate; TP 1783 (previous 1797); CMP 1628  [`Main_BLUESTARCO_Q2FY27_7fecb3e4ba4b8e99f61a6637.json`]

Thesis: Blue Star reported strong top-line momentum driven by RAC demand and early traction in data-centre MEP projects, with the data-centre pipeline already showing sizeable order inflows and management targeting this segment as the key growth driver. UCP (Unitary Products) profitability has weakened as UCP EBIT margins contracted materially, creating near-term margin pressure that management aims to restore via calibrated price hikes, product rationalisation and cost optimisation while guiding for a significantly higher UCP EBIT margin. The thesis rests on successful pass-through of higher input costs and timely execution of data-centre projects; if commodity inflation persists or pass-through and project execution lag, margin recovery and the revenue contribution assumed from data-centres will not materialise, undermining earnings and the SOTP-backed valuation. The research call and model adjustments reflect a downgrade in stance while still assigning strategic importance to the data-centre opportunity as the structural growth lever for the company.

Catalysts: Conversion of data-centre MEP pipeline into billed order inflows and on-time execution of those projects.; Management’s successful pass-through of raw material cost increases via calibrated price hikes.; Restoration of UCP EBIT margins towards guided levels through product portfolio rationalisation and value engineering.; Further order booking in EMP/data-centre segment that validates the company’s FY27/FY30 targets.; Improvement in operating cash flows through faster collections and inventory turnover.; Any evidence of sustained RAC demand outperformance versus industry that supports volume-led recovery.

Risks: Persistent commodity inflation and limited ability to pass through higher input costs to customers.; Aggressive industry competition in RAC putting pressure on pricing and margins.; Project execution delays in data-centre and EMP projects that would defer revenue recognition and cash inflows.; Concentration risk as management reduces exposure to lower-margin infrastructure orders, impacting near-term booking volatility.; Elevated depreciation and amortisation from capitalised product development adding near-term cost pressure.; Dependence on pre-summer sales and seasonality to achieve targeted UCP margins.; Working capital build from inventories and receivables could pressure cash flow if sales conversion slows.; Margin recovery guidance is contingent on sustained demand and successful cost pass-through.; Any slowdown in RAC industry growth would reduce revenue momentum and likely compress margins.; Valuation is sensitive to delivery on the data-centre orderbook; under-delivery would require estimate cuts.

Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Accumulate TP 1653

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/BLUESTARCO/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-19 [Benefit from Lower Copper Prices; +0.9/-0.0]: Blue Star Ltd.'s stock rose by 5% due to optimism over declining copper prices. Copper is a crucial raw material for AC components like evaporators and condenser coils. The reduction in copper prices is expected to decrease raw material costs for Blue Star, thereby supporting and potentially improving profit margins.
- 2026-11-11 [Blue Star Ltd.'s Presence in Data Center Cooling Market; +0.7/-0.0]: Blue Star Limited is identified as a key player in the global data center cooling market, which is projected to grow significantly from USD 19.5 billion in 2026 to USD 42 billion by 2031, at a CAGR of 16.5%. This growth is driven by factors such as rising data center capacity, increasing AI and high-performance computing workloads, demand for energy efficiency, and evolving regulatory and sustaina
- 2026-10-30 [Weak Q2 Cooling Products Margin; +0.0/-1.0]: Blue Star Ltd's stock experienced a decline following the announcement of a weak margin in its cooling products segment for the second quarter. This indicates underperformance in a core business area, negatively impacting investor sentiment.
- 2026-10-29 [Q2 Financial Performance and Outlook; +0.65/-0.25]: Blue Star Ltd reported a strong Q2 consolidated net profit increase of 25% to 1.24 billion rupees, up from 990 million rupees a year ago. Revenue from operations also saw a significant rise of nearly 21% to 29.31 billion rupees. This growth was primarily driven by robust demand for appliances, particularly room air conditioners, benefiting from an extended summer season. The unitary products busin
- 2026-10-09 [UBS Initiates Coverage with 'Buy' Rating; +0.95/-0.0]: UBS has initiated coverage on Blue Star Ltd. with a 'buy' rating. This positive analyst recommendation has led to a gain in Blue Star's stock price, indicating increased investor confidence and a positive outlook from a major financial institution.
- 2026-09-30 [E-waste Recycling Fraud Investigation & Tax Credit Irregularities; +0.0/-0.7]: Indian tax authorities have faulted Blue Star Ltd., alongside Haier and Godrej & Boyce, for relying on fabricated e-waste recycling records provided by a spurious recycler, WEEE-PRO Resource Recovery Solutions. The investigation revealed that the recycler faked documents and digitally altered photographs to falsely substantiate e-waste processing, leading to $714,000 in wrongly claimed tax credits

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

Blue Star pairs a genuinely accelerating data-centre order book with a core appliance business whose margin has halved, and the multiple is paying for the first while the second still does the earning. Q1 FY27 revenue rose 13.3% to Rs 3,378 cr but PBT before exceptional items fell 23.7% and PAT was Rs 103 cr, with Unitary Products EBIT margin down 290 bps to 2.9% as only ~5% of a targeted 13% price increase passed through against commodity inflation and a weaker rupee; commercial refrigeration degrew 13-15% and room AC market share ended the quarter ~30 bps lower on defensive pricing and higher promotional spend. The carried-forward order book is Rs 7,764 cr, up 13.5% YoY, with E&M Projects and Commercial AC inflow of Rs 2,435 cr, up 24%, led by data centres - ~Rs 1,500 cr of MEP already booked in FY27 against a ~Rs 3,000 cr full-year inflow target, guided to Rs 1,350-1,400 cr of revenue this year and ~Rs 2,100 cr next on shorter cycles and escalation protection - while net cash improved to Rs 900 cr from Rs 371 cr and FY26 exports ran $80-85m against $55-60m two years prior, with US shipments underway and a +$100m FY28 target. PL Capital downgraded to Accumulate on 8 August and cut its target to Rs 1,653 from Rs 1,873, resting the residual upside on that same MEP conversion and a Unitary Products margin recovery past 6.5%, while naming order-to-revenue conversion on large data-centre projects as the risk that would force a valuation and rating revision, alongside inconsistent operating cash flow and an FY27E RoCE of 20.0%; management itself guides only marginal Q2 improvement with recovery weighted to Q3/Q4, against industry capacity running near double demand. The stock trades at 62.9x trailing versus a 30.2x median and 53.6x forward on a 21.6% ROE, down 14.0% YTD but up 22.6% over three months. Avoid at this multiple; revisit if Unitary Products EBIT margin turns back above 6.5% and data-centre MEP inflow tracks the Rs 3,000 cr target.

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **DC / commercial cooling orders** (`dc_cooling_orders`, shared; ai_dc / cooling): named DC projects; commercial projects order book. row in B: 2,000 Rs cr (Q2 FY27, ok)
- **Segment growth and margin** (`segment_growth_margin`, shared; ai_dc / cooling): projects / commercial refrigeration segment. row in B: 16.3% % (Q2 FY27, ok)
- **Capacity** (`capacity_additions`, shared; ai_dc / cooling): heat exchanger / chiller capacity additions (KRN). row in B:   (Q2 FY27, not_disclosed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

