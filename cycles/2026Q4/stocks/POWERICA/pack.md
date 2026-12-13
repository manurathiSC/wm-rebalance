# POWERICA: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); qs (target_period Q1FY27 (not Q2FY27)); qs_as_of (as_of 2026-09-07 before results_cutoff); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Powerica Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POWERICA/`.

- **infra** (SCTR_0005): universe; sub-sector **capital_goods** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **power_backup** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/POWERICA.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: POWERICA
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/POWERICA/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (FY26 and FY25 in the financial pages); deck pp.1-18 are the exchange filing and annexures, pp.19-61 the investor release and presentation", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/POWERICA/screener/Q2FY27/transcript_Nov_2026.txt", kind: concall_transcript, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-16}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Generator sets (80.6% of H1 FY27 revenue) are an equipment maker with an order book; wind IPP (11.4%) is a 25-year PPA asset owner, and wind EPC/O&M for balance of plant (8.0%) is a contractor. The equipment label fits the largest part only."
template_fit_source: "deck p.19"
segments:
  - {name: "Generator set business (parent line)", what_it_does: "DG sets 7.5-3,750 kVA powered by Cummins engines; MSLG 3,000-10,000 kVA with HD Hyundai; allied products", share: "80.6% of H1 FY27 revenue (H1 FY26 80.5%)", base: "consolidated H1 FY27 revenue Rs 1,627.7 cr", source: "deck p.19; deck p.35"}
  - {name: "  > DG sets powered by Cummins", what_it_does: "standard DG sets; data-centre orders sit inside this line", share: "69.7% of H1 FY27 revenue (H1 FY26 63.6%)", base: "consolidated H1 FY27", source: "deck p.19; deck p.28"}
  - {name: "  > MSLG with HD Hyundai", what_it_does: "medium-speed large generators, non-exclusive association, project-led; execution delayed by the Middle East situation", share: "1.0% of H1 FY27 revenue (H1 FY26 5.1%); Rs 16 cr vs Rs 74 cr", base: "consolidated H1", source: "deck p.19; concall: transcript_Nov_2026.txt p.5"}
  - {name: "  > Allied business", what_it_does: "Schneider PRISMA control panels and switchboards (EcoXpert partner); EMI shelters and MIL DG sets for defence (DRDO approvals)", share: "9.9% of H1 FY27 revenue (H1 FY26 11.8%)", base: "consolidated H1", source: "deck p.19; deck p.45"}
  - {name: "Wind power business (parent line)", what_it_does: "owned wind IPP, plus EPC and O&M for balance of plant (BoP) for wind projects, own and third-party", share: "19.4% of H1 FY27 revenue (H1 FY26 19.5%)", base: "consolidated H1", source: "deck p.19"}
  - {name: "  > Wind IPP (owned)", what_it_does: "12 operating projects in Gujarat, 330.85 MW, 25-year PPAs with GUVNL and SECI", share: "11.4% of H1 FY27 revenue (H1 FY26 8.6%)", base: "consolidated H1", source: "deck p.19; deck p.48"}
  - {name: "  > Wind EPC and O&M for BoP (third-party and own)", what_it_does: "EPC for BoP: 12 projects, 450.40 MW; O&M for BoP: 10 projects, 296.50 MW; 2 sites under construction for other IPPs (435.60 MW incl. EPC)", share: "8.0% of H1 FY27 revenue (H1 FY26 10.9%)", base: "consolidated H1", source: "deck p.19; deck p.49"}
  - {name: "Windstride Power Pvt Ltd", what_it_does: "subsidiary; 49% being sold to GE Renewable R&D India Pvt Ltd, 51% retained; no turnover in FY26; business not described", share: "not_in_document (nil turnover FY26)", base: "n/a", source: "deck p.1 item 3; deck p.18 (Annexure C)"}
  - {name: "Platino Automotive Pvt Ltd", what_it_does: "associate; retrofit emission control devices (RECDs) for existing DG sets; ARAI and ICAT certified", share: "50% stake; FY26 revenue Rs 95.1 cr, EBITDA Rs 30.1 cr", base: "Platino standalone, FY26", source: "deck p.35; deck p.46"}
  - {name: "Other legal-entity subsidiaries and associates, names only: Powerica Renewable Infra Pvt Ltd; Paramount Windfarms Pvt Ltd; Vartaman Wind Energy Pvt Ltd; Whisperwind Renewable Pvt Ltd; Windfusion Renewable Pvt Ltd; Powerica Power Systems (FZE); Fuji-Kailash Energy Pvt Ltd (associate; OCR reads Fuii-Kailash)", what_it_does: "no business described in the documents", share: "not_in_document", base: "n/a", source: "deck p.10 (Annexure I)"}
  - {name: "GE Renewable R&D India joint development (adjacent venture)", what_it_does: "joint development agreement for up to 2,000 MW wind-solar hybrid in Gujarat (2024); management says a joint announcement is coming", share: "not_in_document", base: "n/a", source: "deck p.38; concall: transcript_Nov_2026.txt p.14"}
  - {name: "Solar land and transmission services (adjacent)", what_it_does: "land aggregation for a 150 MW and a 50 MW solar project; 7.2 km 400 kV line and 220/400 kV substation under development", share: "not_in_document", base: "n/a", source: "deck p.49"}
company_leads_with:
  # ranked by size of % change, largest first (rule 15 / 18e); the steel-price item has no number, so it is last
  - {fact: "MSLG revenue H1 FY27 Rs 16 cr vs Rs 74 cr in H1 FY26, (d) -78%; project execution delayed by the Middle East situation and a Saudi attack; management expects restart in one to two months", period: "H1 FY27", base: "MSLG (Hyundai), consolidated", source: "concall: transcript_Nov_2026.txt p.5; concall: transcript_Nov_2026.txt p.6; concall: transcript_Nov_2026.txt p.12"}
  - {fact: "Wind: 250 MW of additional projects won in reverse auctions (three projects: two GUVNL, one SECI; work started on the 100 MW GUVNL project, machines arriving). (d) 250 / 330.85 = +76% on the operating base", period: "since the deck (Nov-26)", base: "wind IPP", source: "concall: transcript_Nov_2026.txt p.8"}
  - {fact: "Generator set segment EBITDA margin: H1 FY27 6.5% vs 10.1% H1 FY26 (-360 bps, (d) -36% relative); Q2 FY27 7.4% vs Q1 FY27 5.6% (+180 bps QoQ), attributed to earlier price revisions", period: "H1 FY27 and Q2 FY27", base: "generator set segment", source: "deck p.19; deck p.20; deck p.27"}
  - {fact: "PAT Rs 70.9 cr in Q2 FY27, -15.6% YoY (Rs 84.0 cr in Q2 FY26)", period: "Q2 FY27", base: "consolidated", source: "deck p.19; deck p.30"}
  - {fact: "Cummins DG order book INR 1,950 cr as of Oct-26, up 14.7% from INR 1,700 cr at Jul-26 (+INR 250 cr); data-centre share INR 1,200 cr = 61.5% of the book (d) 1,200 / 1,950", period: "as of Oct-26", base: "Cummins-powered DG sets", source: "deck p.28; concall: transcript_Nov_2026.txt p.3"}
  - {fact: "Allied business H1 FY27 9.9% of revenue vs 11.8% H1 FY26: (d) Rs 161 cr vs Rs 171 cr, -5.7%; management is deliberately slowing defence orders; Schneider PRISMA growing", period: "H1 FY27", base: "consolidated", source: "deck p.19; concall: transcript_Nov_2026.txt p.12"}
  - {fact: "Q2 FY27 consolidated revenue Rs 847.6 cr, +1.9% YoY; deck calls it the highest ever quarterly revenue. Driver: Cummins genset business up 14% YoY in Q2 (management). Reported EBITDA Rs 128.4 cr, -2.8% YoY (includes Rs 2.9 cr share of associates' profit; EBITDA before associates Rs 125.5 cr, 14.8% margin, deck p.30)", period: "Q2 FY27", base: "consolidated", source: "deck p.19; deck p.27; deck p.30; concall: transcript_Nov_2026.txt p.5"}
  - {fact: "Steel prices up again since the start of Q3 FY27, with further supplier hikes announced; copper and aluminium also rising; management plans further calibrated price hikes this quarter and says margins stay under pressure near term (no figure given)", period: "Q3 FY27", base: "generator set business", source: "concall: transcript_Nov_2026.txt p.4; deck p.21"}
kpis:
  - {id: dg_order_book, name_in_document: "Order book for DG sets powered by Cummins", unit: "INR cr", disclosed: yes, where: "deck p.28; concall p.3", kind: own, latest: {value: 1950, period: "as of Oct-26", base: "Cummins-powered DG sets", source: "deck p.28"}}
  - {id: dc_order_book, name_in_document: "Data centre order book within the Cummins DG order book", unit: "INR cr", disclosed: yes, where: "deck p.28; concall p.3", kind: own, latest: {value: 1200, period: "as of Oct-26", base: "Cummins-powered DG sets", source: "deck p.28"}}
  - {id: wind_operating_mw, name_in_document: "Operating wind IPP portfolio", unit: "MW", disclosed: yes, where: "deck p.35; deck p.48", kind: own, latest: {value: 330.85, period: "Nov-26 (12 projects)", base: "owned IPP", source: "deck p.48"}}
  - {id: revenue_quarter, name_in_document: "Revenue from operations", unit: "INR cr", disclosed: yes, where: "deck p.19; deck p.30", kind: own, latest: {value: 847.6, period: "Q2 FY27", base: "consolidated", source: "deck p.30"}}
  - {id: reported_ebitda_margin, name_in_document: "Reported EBITDA margin (includes share of associates' profit; before associates 14.8% in Q2 FY27, deck p.30)", unit: "%", disclosed: yes, where: "deck p.19; deck p.30", kind: own, latest: {value: 15.2, period: "Q2 FY27", base: "consolidated", source: "deck p.19"}}
  - {id: gross_margin, name_in_document: "Gross profit margin (revenue less cost of goods sold)", unit: "%", disclosed: yes, where: "deck p.19; deck p.30", kind: own, latest: {value: 35.1, period: "Q2 FY27", base: "consolidated", source: "deck p.19"}}
  - {id: genset_ebitda_margin, name_in_document: "Segmental EBITDA margin, generator set", unit: "%", disclosed: yes, where: "deck p.19; deck p.20; deck p.27; concall p.5", kind: own, latest: {value: 6.5, period: "H1 FY27", base: "generator set segment", source: "deck p.19"}}
  - {id: wind_ebitda_margin, name_in_document: "Segmental EBITDA margin, wind power", unit: "%", disclosed: yes, where: "deck p.19; deck p.27", kind: own, latest: {value: 47.4, period: "H1 FY27", base: "wind power segment", source: "deck p.19"}}
  - {id: mslg_share, name_in_document: "MSLG contribution to revenue", unit: "% of revenue", disclosed: yes, where: "deck p.19; concall p.5", kind: own, latest: {value: 1.0, period: "H1 FY27", base: "consolidated", source: "deck p.19"}}
  - {id: allied_share, name_in_document: "Allied business contribution to revenue", unit: "% of revenue", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 9.9, period: "H1 FY27", base: "consolidated", source: "deck p.19"}}
  - {id: wind_epc_bop_share, name_in_document: "EPC and O&M for BoP contribution to revenue", unit: "% of revenue", disclosed: yes, where: "deck p.19", kind: own, latest: {value: 8.0, period: "H1 FY27", base: "consolidated", source: "deck p.19"}}
  - {id: cfo_h1, name_in_document: "Net cash from operating activities", unit: "INR cr", disclosed: yes, where: "deck p.32", kind: own, latest: {value: 120.6, period: "H1 FY27", base: "consolidated", source: "deck p.32"}}
  - {id: net_cash, name_in_document: "Net cash position (company definition: borrowings less cash and other bank balances)", unit: "INR cr", disclosed: yes, where: "deck p.30; deck p.55", kind: own, latest: {value: 181, period: "30-Sep-26", base: "consolidated", source: "deck p.30"}}
  - {id: top10_customer_share, name_in_document: "Top 10 customers as % of revenue from operations", unit: "%", disclosed: yes, where: "deck p.42", kind: own, latest: {value: 27.6, period: "FY26", base: "consolidated", source: "deck p.42"}}
guidance:
  - {item: "Revenue growth FY27", status: given, value: "double-digit % growth (no number)", perimeter: "perimeter not stated", source: "deck p.21; concall: transcript_Nov_2026.txt p.4"}
  - {item: "Generator set steady-state EBITDA margin", status: given, value: "about 9%", perimeter: "generator set business, consolidated basis (as the company stated it)", source: "concall: transcript_Nov_2026.txt p.9"}
  - {item: "Wind IPP steady-state EBITDA margin", status: given, value: "60-65% blended, average 62% (p.9); blended 62-65% (p.13); new projects 82-85%", perimeter: "wind IPP, old and new projects blended", source: "concall: transcript_Nov_2026.txt p.9; concall: transcript_Nov_2026.txt p.13"}
  - {item: "Wind EPC steady-state margin", status: given, value: "about 10%", perimeter: "wind EPC for BoP", source: "concall: transcript_Nov_2026.txt p.9"}
  - {item: "Wind IPP capacity", status: given, value: "330 MW to 638 MW in about two and a half years (first phase, bids already secured); then 100-150 MW a year; ambition up to 1 GW", perimeter: "owned wind IPP", source: "concall: transcript_Nov_2026.txt p.4; concall: transcript_Nov_2026.txt p.13"}
  - {item: "Debt funding of wind expansion", status: given, value: "about 70% debt for the first phase", perimeter: "wind IPP projects", source: "concall: transcript_Nov_2026.txt p.13"}
  - {item: "Price revisions, genset", status: given, value: "further calibrated price hikes in the current quarter (no number)", perimeter: "generator set business", source: "concall: transcript_Nov_2026.txt p.4"}
  - {item: "Execution of Cummins DG order book", status: given, value: "INR 1,950 cr expected to execute over 12-18 months (concall); deck: data-centre orders 6-18 months, other orders a week to 12 months", perimeter: "Cummins-powered DG sets", source: "concall: transcript_Nov_2026.txt p.4; deck p.28"}
  - {item: "MSLG project restart", status: given, value: "start expected in about one to two months, depending on the Middle East situation", perimeter: "MSLG (Hyundai)", source: "concall: transcript_Nov_2026.txt p.12"}
  - {item: "Data-centre share of H2 execution", status: none_stated_by_company, value: null, perimeter: "Cummins-powered DG sets", source: "concall: transcript_Nov_2026.txt p.6 (management declined to quantify)"}
  - {item: "Timing of genset margin normalisation", status: none_stated_by_company, value: null, perimeter: "generator set business", source: "concall: transcript_Nov_2026.txt p.10 (depends on pass-on lag; no date)"}
  - {item: "DG manufacturing installed capacity (units p.a., FY26; installed capacity, not a plan)", status: given, value: "map slide lists, in text order: Bengaluru 8,956 DG sets; Silvassa 1,320 DG sets, 3,000 PRISMA panels; Khopoli 50 MIL DG sets, 110 EMI-EMC shelters, 1,800 canopies. Plant-to-figure mapping uncertain (labels and values are separate text lines; no stated total, so the sum test cannot confirm it); (d) DG sets 8,956 + 1,320 = 10,276 plus 50 MIL DG sets", perimeter: "three plants, generator set business", source: "deck p.36; no capacity addition plan in the deck or the concall"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps, order_book_cover]
  not_used: ["pe_ltm alone (flatters at a cycle peak)", "pb (book value is not the earning base for the genset part; the wind IPP is valued on its contracted earnings in sotp_parts)"]
  reason: "Generator sets are about four-fifths of revenue and are an equipment business with an order book, so earnings against the 5-year average are read with order-book cover; the wind IPP is a contracted-cash-flow asset and the wind EPC is contract work, so each is valued apart."
  follows: "infra/capital_goods note section 4 (ai_dc/power_backup defers to it); differs on one point: adds wind IPP and wind EPC parts, because the note has no line for contracted wind assets and POWERICA has a wind capacity plan funded mostly by debt"
  sotp_parts:
    - {part: "Generator sets (Cummins DG sets, MSLG, allied)", method: "pe_on_5y_avg_eps on genset earnings, with order_book_cover", input: "genset segment revenue and result H1 FY27 (deck p.15, p.33); Cummins DG order book (deck p.28)"}
    - {part: "Wind IPP (owned, long PPAs)", method: "ev_ebitda_ttm on wind segment EBITDA, with ev_per_mw on operating MW and remaining PPA life", input: "330.85 MW operating, 12 projects, PPAs mostly 25 years (deck p.48); wind segment revenue, assets and liabilities (deck p.15)"}
    - {part: "Wind EPC and O&M for balance of plant (third-party and own)", method: "ev_ebitda_ttm on contractor earnings at the steady-state EPC margin the company states", input: "about 8.0% of H1 FY27 revenue (deck p.19); steady-state EPC margin (concall: transcript_Nov_2026.txt p.9)"}
  needs_input: ["order_book_cover: not computed by code; the Cummins DG order book is in the profile (deck p.28), but the matching genset revenue base (order execution is 12-18 months, concall p.4) has to be chosen", "ev_per_mw and remaining PPA life: not computed by code; MW is in the profile, PPA remaining life per project is not", "ev_ebitda_ttm and pe_on_5y_avg_eps as computed: net debt is at 31-Mar-26 (pre-IPO) and EBITDA is FY26, while the profile's net cash is at 30-Sep-26 (post-IPO); the 5-year EPS history predates the April 2026 listing, so the share-count basis of that EPS needs checking", "wind segment EBITDA (deck gives segment result before corporate items and a segment EBITDA margin, not an EBITDA amount): needed for the wind IPP part", "Platino: earnings multiple input and the carrying value split are not in the profile beyond FY26 revenue and EBITDA", "data-centre share of genset revenue: Q2 FY27 share is in the deck (p.28) but not in the profile's facts; the H2 execution share is not quantified by management (concall p.6)", "Platino (50% associate) dropped from sotp_parts (small; decided 2026-12-13); read as an equity-method line"]
valuation_inputs:
  - {fact: "Paid-up equity Rs 63.28 cr at Rs 5 face value = 12.66 crore shares (d) 63.28 / 5; listed 2 Apr 2026", share_count: "post-IPO, 12.66 cr (d)", balance_sheet_date: "30-Sep-26", source: "deck p.31; deck p.7 note 4"}
  - {fact: "IPO at Rs 395 per share (employees Rs 358); fresh issue 1,77,26,477 shares (Rs 700 cr); offer for sale 1,01,26,581 shares (Rs 400 cr)", source: "deck p.7 note 4"}
  - {fact: "Net cash Rs 181.0 cr (d) = borrowings 27.4 (non-current 2.1 + current 25.3) less cash 90.0 and other bank balances 118.4; lease liabilities 18.8 excluded. The other bank balances include IPO proceeds not yet used: Rs 107.20 cr in fixed deposits of Rs 107.21 cr unutilised (deck p.14 note 5; p.16 Annexure B)", base: "consolidated", balance_sheet_date: "30-Sep-26 (post-IPO)", source: "deck p.31; deck p.30 (text); deck p.55 (definition); deck p.14 note 5 (IPO proceeds in FDs)"}
  - {fact: "Net cash Rs 402.7 cr (d) on the same definition: borrowings 558.3 less cash 80.9 and other bank balances 880.1", base: "consolidated", balance_sheet_date: "31-Mar-26 (pre-IPO)", source: "deck p.31 (Mar-26 column)"}
  - {fact: "Investments Sep-26: current Rs 331.2 cr; non-current Rs 223.7 cr, of which equity-method associates Rs 45.9 cr and other Rs 177.8 cr (d)", base: "consolidated", balance_sheet_date: "30-Sep-26", source: "deck p.31; deck p.12"}
  - {fact: "Non-controlling interest Rs 18.3 cr; total equity Rs 2,143.3 cr", base: "consolidated", balance_sheet_date: "30-Sep-26", source: "deck p.31"}
  - {fact: "IPO net proceeds Rs 661.51 cr (gross Rs 700 cr less Rs 38.49 cr issue costs); Rs 554.30 cr used by 30-Sep-26 (Rs 525 cr debt prepayment, Rs 29.30 cr general corporate purposes); Rs 107.21 cr unutilised, of which Rs 107.20 cr in fixed deposits", base: "IPO proceeds, consolidated", source: "deck p.14 note 5; deck p.16 (Annexure B)"}
  - {fact: "Generator set segment, H1 FY27: revenue Rs 1,313.8 cr; segment result Rs 90.3 cr (pre-tax, before corporate items; EBITDA not given); segment assets Rs 1,245.4 cr; segment liabilities Rs 717.8 cr", base: "segment, consolidated, Sep-26", source: "deck p.15 (Annexure I)"}
  - {fact: "Wind power segment, H1 FY27: revenue Rs 315.8 cr; segment result Rs 78.1 cr (pre-tax, before corporate items; EBITDA not given); segment assets Rs 1,540.2 cr; segment liabilities Rs 232.0 cr", base: "segment, consolidated, Sep-26", source: "deck p.15 (Annexure I)"}
  - {fact: "Allied business, H1 FY27: about Rs 161 cr (d) = 9.9% x 1,627.7; H1 FY26 about Rs 171 cr (d) = 11.8% x 1,447.4; above 5% of revenue", base: "consolidated", source: "deck p.19"}
  - {fact: "Wind EPC for BoP, H1 FY27: about Rs 130 cr (d) = 8.0% x 1,627.7; wind IPP about Rs 186 cr (d) = 11.4% x 1,627.7", base: "consolidated", source: "deck p.19"}
  - {fact: "Platino (50% associate): FY26 revenue Rs 95.1 cr, EBITDA Rs 30.1 cr (FY25 Rs 75.9 cr and Rs 26.1 cr)", base: "Platino standalone", source: "deck p.46; deck p.35"}
  - {fact: "Windstride: 49% sold for Rs 2,11,54,525 (Rs 2.12 cr), implying about Rs 4.3 cr for 100% (d) 2.12 / 0.49; no turnover FY26; share purchase agreement within 6 months", base: "subsidiary, standalone", source: "deck p.18 (Annexure C, items a, b, d)"}
  - {fact: "Wind IPP: 330.85 MW operating; tariff range Rs 2.4-4.19/kWh; 25-year PPAs (one 4.80 MW project 20 years)", source: "deck p.48"}
  - {fact: "FY26 consolidated: revenue Rs 3,011.5 cr; reported EBITDA Rs 386.3 cr; PBT Rs 287.1 cr; current tax Rs 60.8 cr; deferred tax credit Rs 51.0 cr; PAT Rs 277.3 cr", base: "consolidated, FY26", source: "deck p.11 (FY26 column); deck p.52"}
break_signals:
  - {signal: "Operating cash flow H1 FY27 Rs 120.6 cr vs Rs 219.7 cr H1 FY26, (d) -45%; change in working capital Rs (86.2) cr vs +Rs 31.3 cr", source: "deck p.32"}
  - {signal: "Inventories Rs 405.2 cr at 30-Sep-26 vs Rs 321.0 cr at 31-Mar-26, (d) +26%", source: "deck p.31"}
  - {signal: "Gross margin Q2 FY27 35.1% vs 38.6% in Q2 FY26, (d) -350 bps", source: "deck p.19"}
  - {signal: "Generator set EBITDA margin H1 FY27 6.5% vs 10.1% H1 FY26, (d) -360 bps", source: "deck p.19; deck p.27"}
  - {signal: "MSLG revenue H1 FY27 Rs 16 cr vs Rs 74 cr, (d) -78%; project delays from the Middle East situation", source: "concall: transcript_Nov_2026.txt p.5; concall: transcript_Nov_2026.txt p.12"}
  - {signal: "Steel and copper inflation again in Q3 FY27; management says the pass-on lag has lengthened and margins stay under pressure near term", source: "concall: transcript_Nov_2026.txt p.4; concall: transcript_Nov_2026.txt p.10; deck p.21"}
  - {signal: "Data-centre concentration: INR 1,200 cr of the INR 1,950 cr order book, (d) 61.5%; top 10 customers 27.6% of FY26 revenue vs 13.32% in FY23", source: "deck p.28; deck p.42"}
  - {signal: "FY26 PAT includes a deferred tax credit of Rs 51.0 cr; PAT before that credit about Rs 226 cr, (d) 287.13 - 60.83", source: "deck p.11"}
  - {signal: "Net cash fell from Rs 402.7 cr (31-Mar-26, pre-IPO) to Rs 181.0 cr (30-Sep-26, post-IPO; its other bank balances include Rs 107.20 cr of unused IPO proceeds in fixed deposits, deck p.14 note 5) on the company definition; over the same period investments rose about Rs 152 cr, (d) and CWIP rose about Rs 103 cr, (d)", source: "deck p.31"}
  - {signal: "Allied business H1 revenue down about 5.7%, (d); defence orders deliberately slowed; analyst question put it at -6%", source: "deck p.19; concall: transcript_Nov_2026.txt p.12"}
web_facts: []
flags: []
```

## B. KPI values for POWERICA (`cycles/2026Q4/data/kpi/kpi_values.csv`, 47 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 848 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 126 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 15 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 12 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 1 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 40 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 96 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 71 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 5.51 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 25.8067 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 584.93 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 560.17 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 299.01 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 77.1818 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| dg_order_book |  | as of Oct-26 | 1,950 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-05 | extract | ok | Cummins-powered DG sets |
| dc_order_book |  | as of Oct-26 | 1,200 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-05 | extract | ok | data centre part of the Cummins DG order book |
| wind_operating_mw |  | Nov-26 | 330.85 |  |  |  | MW | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.48 | 2026-11-05 | extract | ok | 12 operational projects |
| revenue_quarter |  | Q2 FY27 | 847.6 |  |  |  | INR cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| reported_ebitda_margin |  | Q2 FY27 | 15.2% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| gross_margin |  | Q2 FY27 | 35.1% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| genset_ebitda_margin |  | H1 FY27 | 6.5% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| wind_ebitda_margin |  | H1 FY27 | 47.4% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11-05 | extract | ok | Wind Power Segment: 47.4% / 37.3% (H1FY27/H1FY26) printed on p.20 |
| mslg_share |  | H1 FY27 | 1.0% |  |  |  | % of revenue | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| allied_share |  | H1 FY27 | 9.9% |  |  |  | % of revenue | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| wind_epc_bop_share |  | H1 FY27 | 8.0% |  |  |  | % of revenue | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | ok |  |
| cfo_h1 |  | H1 FY27 | 120.6 |  |  |  | INR cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.32 | 2026-11-05 | extract | ok |  |
| net_cash |  | 30-Sep-26 | 181 |  |  |  | INR cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-05 | extract | ok | net cash position as printed (company definition) |
| top10_customer_share |  | FY26 | 27.60% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.42 | 2026-11-05 | extract | ok |  |
| order_inflow_book | yes | as of Oct-26 | 1,950 |  |  |  | INR cr | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-05 | extract | definition_changed | order book, not inflow; printed +14.7% vs Jul-26 (1,700) |
| power_infra_share | yes | H1 FY27 | 19.4% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-05 | extract | definition_changed | wind power segment share of H1 revenue; not an end-market split |
| ebitda_margin | yes | Q2 FY27 | 15.2% |  |  |  | % | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.30 | 2026-11-05 | extract | ok | reported EBITDA margin |
| dc_share_powergen_orders | yes | Q2 FY27 | ~20% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.28 | 2026-11-05 | extract | definition_changed | data centre share of Q2 FY27 generator set revenue, not of orders |
| powergen_segment_growth | yes | Q2 FY27 | 14% |  |  |  | % | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.5 | 2026-11-16 | extract | definition_changed | Cummins-powered genset YoY per transcript p5; deck gives generator set segment H1 YoY 12.7% on p33 |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_revenue_growth_fy27 | double-digit revenue growth | FY27 | screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11-05 | ok |  |
| guidance_generator_set_steady_state_ebitda_margin | genset margin would be considered as a consolidated basis about 9% | steady state | screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-16 | ok |  |
| guidance_wind_ipp_steady_state_ebitda_margin | wind IPP business would be close to, on a blended basis, including new and old, would be between 60%-65%, on average 62% | steady state | screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-16 | ok |  |
| guidance_wind_epc_steady_state_margin | and the EPC about 10% | steady state | screener/Q2FY27/transcript_Nov_2026.txt: p.9 | 2026-11-16 | ok |  |
| guidance_wind_ipp_capacity | make it double the capacity, which we will be achieving in the next two and a half years time, to make from 330-638 MW | next two and a half years | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-16 | ok |  |
| guidance_debt_funding_of_wind_expansion | we will be taking 70% of the debt for this project | not stated | screener/Q2FY27/transcript_Nov_2026.txt: p.13 | 2026-11-16 | ok |  |
| guidance_price_revisions_genset | The company is planning further very calibrated price hikes during the current quarter | current quarter | screener/Q2FY27/transcript_Nov_2026.txt: p.4 | 2026-11-16 | ok |  |
| guidance_execution_of_cummins_dg_order_book | These orders are expected to be executed over the next 12-18 months | next 12-18 months | screener/Q2FY27/transcript_Nov_2026.txt: p.4 | 2026-11-16 | ok |  |
| guidance_mslg_project_restart | We believe that is going to start from about a month or two | about a month or two | screener/Q2FY27/transcript_Nov_2026.txt: p.12 | 2026-11-16 | ok |  |
| guidance_data_centre_share_of_h2_execution | not given |  |  |  | not_disclosed | management declined to quantify the data centre share of H2 execution (transcript p6) |
| guidance_timing_of_genset_margin_normalisation | not given |  |  |  | not_disclosed | no date or timing given (transcript p10) |
| guidance_dg_manufacturing_capacity_units_p_a | Bengaluru 8,956 DG sets; Silvassa 1,320 DG sets | FY26 | screener/Q2FY27/ppt_Nov_2026.txt: p.36 | 2026-11-05 | ok | installed capacity units p.a. per p36 heading; FY26 actual, not a forward target |

**Profile may be stale** (fetch agent, 2026-11-05): Sale of 49% of Windstride Power to GE Renewable R&D India; Windstride ceases to be wholly owned, remains a 51% subsidiary (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps', 'order_book_cover']; not used: ['pe_ltm alone (flatters at a cycle peak)', 'pb (book value is not the earning base for the genset part; the wind IPP is valued on its contracted earnings in sotp_parts)']
- reason: Generator sets are about four-fifths of revenue and are an equipment business with an order book, so earnings against the 5-year average are read with order-book cover; the wind IPP is a contracted-cash-flow asset and the wind EPC is contract work, so each is valued apart.; follows: infra/capital_goods note section 4 (ai_dc/power_backup defers to it); differs on one point: adds wind IPP and wind EPC parts, because the note has no line for contracted wind assets and POWERICA has a wind capacity plan funded mostly by debt; needs input: ['order_book_cover: not computed by code; the Cummins DG order book is in the profile (deck p.28), but the matching genset revenue base (order execution is 12-18 months, concall p.4) has to be chosen', 'ev_per_mw and remaining PPA life: not computed by code; MW is in the profile, PPA remaining life per project is not', "ev_ebitda_ttm and pe_on_5y_avg_eps as computed: net debt is at 31-Mar-26 (pre-IPO) and EBITDA is FY26, while the profile's net cash is at 30-Sep-26 (post-IPO); the 5-year EPS history predates the April 2026 listing, so the share-count basis of that EPS needs checking", 'wind segment EBITDA (deck gives segment result before corporate items and a segment EBITDA margin, not an EBITDA amount): needed for the wind IPP part', 'Platino: earnings multiple input and the carrying value split are not in the profile beyond FY26 revenue and EBITDA', "data-centre share of genset revenue: Q2 FY27 share is in the deck (p.28) but not in the profile's facts; the H2 execution share is not quantified by management (concall p.6)", 'Platino (50% associate) dropped from sotp_parts (small; decided 2026-12-13); read as an equity-method line']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 6044.8 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -862.5 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 560.17 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 262.0 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 5182.3 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 19.78 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 20.2159 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 40.31 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 11.85 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 2.178 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 11.85 (DB freeze 2026-12-04) |
| pb | 3.0359 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 6,045 cr; rank (trading universe) 781; GICS Heavy Electrical Equipment; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,488 cr | 72 cr | 4.8 | 20 cr | 1.30 |  | 0.56 | 214 cr | 133 cr |
| 2023 | 2,378 cr | 216 cr | 9.1 | 106 cr | 7.83 | 14.3 | 0.88 | 252 cr | 190 cr |
| 2024 | 2,210 cr | 237 cr | 10.7 | 226 cr | 13.31 | 26.5 | 0.44 | 283 cr | 30 cr |
| 2025 | 2,653 cr | 223 cr | 8.4 | 167 cr | 12.30 | 16.7 | 0.43 | 247 cr | -86 cr |
| 2026 | 3,012 cr | 262 cr | 8.7 | 267 cr | 24.51 | 17.4 | 0.29 | 453 cr | -123 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 299 cr; 1y / 3y TTM NI CAGR 24.354 / ; quality comment: valid data
- Net cash Rs 862 cr at 31-Mar-26 (total debt 585 - cash 1,447, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 560 cr at 30-Sep-26; gross debt FY22 386, FY23 698, FY24 400, FY25 467, FY26 585. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.04; P/E 20.2; fwd P/E 1y / 2y 23.4 / 19.0
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth -20.951 / -2.351
- Price: close 477.65; change 1m / 3m / 6m / 1y 2.2% / -6.8% / -11.9% / %; distance from 52-week high -29.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 77.18% (0.00 pp), MF 15.85% (0.39 pp), FII 1.19% (-0.85 pp), pledged n/a%
- Street: 1 recommendations, buy ratio 1 (3m ago )
- Quant percentiles: quality 36.2006, STG , LTG 83.2748, value 83.0769, RS 1y , momentum 31.8595; bottom-quintile: stg [cutoff: 1.1653, got: nan], rs1yr [cutoff: 0.7344, got: nan], 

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
| liquidity: Rs 10 lakh as % of average daily traded value | 1.0546 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 4.5709 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 15.8474 | >= 2.5 |
| default probability (SDP) | 0.0591 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: -20.9508], fy2_eps_growth_smart_est [cutoff: 2.37227, got: -2.35094],   stg_score [cutoff: 1.1653, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], .
Liquidity: avg Rs 9.4824 cr/day; % days 94.9153; one-mil % 1.0546; max 4.5709.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POWERICA/quarterly.csv` <- https://www.screener.in/company/POWERICA/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 5 of 8** Dec 2024: screener 30 vs workbook 47.91; Jun 2025: screener 51 vs workbook 49.22; Sep 2025: screener 84 vs workbook 106.64; Dec 2025: screener 98 vs workbook 123.64

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Dec 2024 | 704.0 |  | 82.0 | 12.0 | 5.0 | 48.0 | 30.0 | 2.55 |
| Mar 2025 | 722.0 |  | 68.0 | 9.0 | 22.0 | 53.0 | 37.0 | 3.37 |
| Jun 2025 | 616.0 |  | 85.0 | 14.0 | 25.0 | 77.0 | 51.0 | 4.52 |
| Sep 2025 | 832.0 |  | 129.0 | 15.0 | 9.0 | 105.0 | 84.0 | 7.32 |
| Dec 2025 | 763.0 | 8.0 | 78.0 | 10.0 | 13.0 | 58.0 | 98.0 | 8.81 |
| Mar 2026 | 801.0 | 11.0 | 84.0 | 10.0 | 6.0 | 48.0 | 45.0 | 3.36 |
| Jun 2026 | 780.0 | 27.0 | 106.0 | 14.0 | 19.0 | 85.0 | 64.0 | 4.98 |
| Sep 2026 | 848.0 | 2.0 | 126.0 | 15.0 | 12.0 | 96.0 | 71.0 | 5.51 |

## 3. Return since the last rebalance

- infra: -10.2% (2026-09-16 -> 2026-12-03); vs benchmark -16.9 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -12.7% (2026-09-17 -> 2026-12-03); vs benchmark -18.8 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POWERICA/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/POWERICA/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: Q2 FY27 x2, second quarter x1). 

**Previous quarter (Q1FY27) summary, for comparison**

Management opened the quarter with a message of solid top-line momentum but clear cost pressure, as revenue rose 26.7% year on year to INR780 crore while EBITDA was INR106 crore and PAT INR64 crore. The company said demand remained steady in the core business and strong in rentals, and it reiterated double-digit revenue growth guidance for FY27, with confidence supported by a DG order book of INR1,700 crore as of 31 July, including INR900 crore of data center-specific orders. Management highlighted that data centers are scaling quickly, with the revenue mix now above 20% and the order book rising to about INR1,100 crore by August 7, but noted that profitability on these projects is highly order-specific. At the same time, margin pressure in gensets was linked to commodity inflation, geopolitical and energy uncertainty, and a pricing lag on higher input costs, with improvement expected from Q3 onward and margins returning toward original levels by Q3 or Q4. The wind business remained a priority, with capital expected to support expansion from 330 MW toward 633 MW, while normalized tax rates around 25% were also expected to weigh on PAT.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-09-07 (target Q1FY27); **QS 7.0**; no previous file; NA: bos, brs, nps, nns; caps: Excluded from composite (NA — source absent): BOS, BRS, NPS, NNS — qs_weighted averaged over 2 of 6 dimensions; sector label: Capital goods / renewables

**MGS (management narrative): 8**
- DG order book at INR1,700 crore as of 31 July with INR900 crore from data centers; data center order book further rose to ~INR1,100 crore by 7 August, including a single order >INR200 crore — clear, quantified near-term revenue visibility
- Data centers now contribute 20%+ of revenue and are expected to remain above that mix, supported by larger ticket sizes and rapid pipeline conversion
- Wind IPP capacity scaling from 330 MW toward ~633–638 MW; 100 MW GUVNL project PPA signed and construction begun, with 100 MW SECI LOA received and 50 MW GUVNL win awaiting LOA — executed wins plus near-term execution
- EPC activity under execution of ~450 MW with annual EPC volumes guided at 250–300 MW, reinforcing multi-quarter execution runway
- Delivered Q1 FY27 growth: revenue up 26.7% YoY to INR780 crore; DG business up 26.2% YoY; wind segment at 48.6% EBITDA margin — execution backing the growth narrative

**RSS (risks from the call): 6**
- Genset margins compressed by elevated commodity and energy costs and a pricing pass-through lag; West Asia crisis cited as a key driver of subdued EBITDA through Q1 and part of Q2
- Management declined to provide DG margin guidance, indicating lower visibility on near-term profitability despite revenue strength
- Recovery in margins is only expected from Q3 onward and contingent on external conditions normalizing and pricing actions flowing through
- PAT to be weighed down by higher depreciation from added wind assets and normalization of tax rate to ~25%, creating weaker net earnings optics despite operating momentum
- Order conversion delays in certain lines (MSLG, retrofit devices) due to geopolitical uncertainty and GRAP timing pushed revenue into later quarters, highlighting exposure to external shocks

**BOS (brokers' opinion): NA**
- no broker score for POWERICA in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**BRS (brokers' risks): NA**
- no broker score for POWERICA in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**NPS (news positives): NA**
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA**
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/POWERICA/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POWERICA/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow and book** (`order_inflow_book`, shared; infra / capital_goods): as for heavy_electrical. row in B: 1,950 INR cr (as of Oct-26, definition_changed)
- **Power-gen / infra share of revenue** (`power_infra_share`, shared; infra / capital_goods): end-market share. row in B: 19.4% % (H1 FY27, definition_changed)
- **EBITDA margin** (`ebitda_margin`, shared; infra / capital_goods): vs guidance. row in B: 15.2% % (Q2 FY27, ok)
- **DC share of power-gen orders** (`dc_share_powergen_orders`, shared; ai_dc / power_backup): DC orders / share of the power-gen segment; HHP gensets. row in B: ~20% % (Q2 FY27, definition_changed)
- **Power-gen segment growth** (`powergen_segment_growth`, shared; ai_dc / power_backup): segment revenue YoY. row in B: 14% % (Q2 FY27, definition_changed)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / power_backup): vs guidance. row in B: 15.2% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

