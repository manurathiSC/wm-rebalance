# KIRLOSENG: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Kirloskar Oil Engines Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/KIRLOSENG/`.

- **infra** (SCTR_0005): universe; sub-sector **capital_goods** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **power_backup** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/KIRLOSENG.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: KIRLOSENG
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/KIRLOSENG/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-05}
  - {path: "cycles/2026Q4/stocks/KIRLOSENG/concall/Q2FY27/OverallSummary_KIRLOSENG_Q2FY27_6af6869d513529a3b5f81303.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-11-11}
  - {path: "cycles/2026Q4/stocks/KIRLOSENG/concall/Q2FY27/Pos_KIRLOSENG_Q2FY27_6af6869d513529a3b5f81303.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-11}
  - {path: "cycles/2026Q4/stocks/KIRLOSENG/concall/Q2FY27/Neg_KIRLOSENG_Q2FY27_6af6869d513529a3b5f81303.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-11-11}
  - {path: "cycles/2026Q4/stocks/KIRLOSENG/concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f81303.json", kind: concall_summary, period: "Q2 FY27 / FY27 outlook", doc_date: 2026-11-11}
business_type: equipment_upcycle
template_fit: partly_fits
template_fit_reason: "Engines and gensets are an equipment maker with share gains in high-horsepower nodes (fits). Margins track raw-material inflation (crude, copper, aluminium, pig iron), which is commodity_converter behaviour. Pumps (Fluid Dynamics, 14.5% of Q2 revenue) and Arka financial services (9.1%) are not equipment upcycle. No upcycle length is stated in the documents."
template_fit_source: "deck p.6 (product lines), p.9 (B2B), p.10 (B2C), p.11 (financial services), p.18 (segment revenue); concall: Neg_KIRLOSENG_Q2FY27 (input inflation)"
segments:
  - {name: "Power and Energy (B2B), consolidated: parent of the four B2B lines below", what_it_does: "engines, gensets and power systems for power generation, industrial, marine and defence; aftermarket; distribution and retail", share: "76.4% (d) 1,745.3 / 2,284.0 Q2 FY27; 75.5% (d) 3,233.6 / 4,283.8 H1 FY27", base: "consolidated revenue from operations", source: "deck p.18 (segment revenue); deck p.9 (segment mix)"}
  - {name: "Powergen (within B2B): gensets, LHP / MHP / HHP nodes", what_it_does: "domestic genset sales; 1010 kVA node is the first high-horsepower entry point; node-by-node expansion planned", share: "Rs 792 cr standalone Q2 FY27 (46.0% (d) 792 / 1,722); pie on deck p.9 says 48% of B2B revenue", base: "standalone Q2 FY27 sales Rs 1,722 cr (p.7 bar); B2B pie basis (p.9)", source: "deck p.7 (Rs 678 to 792 cr); deck p.9 (pie); concall: Overall summary and Pos (1010 kVA share)"}
  - {name: "Industrial (within B2B)", what_it_does: "industrial engines and power systems; marine, agri and fluid handling growth cited by management", share: "Rs 381 cr standalone Q2 FY27 (22.1% (d) 381 / 1,722); +2% YoY from Rs 373 cr", base: "standalone Q2 FY27 sales", source: "deck p.7; deck p.9 (pie 22%); concall: Neg file (slowing to 2%)"}
  - {name: "Distribution and aftermarket, DABU (within B2B)", what_it_does: "spares and aftermarket service, retail and distribution channel; whole goods and Nulife businesses sit within it", share: "Rs 293 cr standalone Q2 FY27 (17.0% (d) 293 / 1,722); +29% YoY from Rs 227 cr", base: "standalone Q2 FY27 sales", source: "deck p.7; concall: Pos file (whole goods, Nulife)"}
  - {name: "Whole goods and Nulife (within DABU)", what_it_does: "named in the concall as diversifying beyond engine spares; no figures given", share: "not_in_document", base: "n/a", source: "concall: Pos_KIRLOSENG_Q2FY27 (aftermarket paragraph)"}
  - {name: "International and exports (within B2B)", what_it_does: "exports to Africa, Middle East, East Asia, UAE (record secondary sales), early wins in China and Zambia; target 30% of revenue from international by FY30", share: "two figures on the same standalone basis: Exports Rs 222 cr (13% of Q2 sales) and International bar Rs 257 cr (+50% from 171); H1 Exports 314, International 363; definitions not given", base: "standalone Q2 FY27 sales", source: "deck p.7 (Exports and International charts), deck p.8 (H1), deck p.9 (consolidated exports Rs 235 cr Q2); concall: Overall summary and Pos (Rs 413 cr, +59%: not in deck)"}
  - {name: "Fluid Dynamics (B2C), Kirloskar Fluid Dynamics (P) Ltd (KFD), 100% subsidiary", what_it_does: "agri and commercial pumps (engine-driven and electric pump sets); standalone B2C business moved into KFD from 11 Oct 2025 (no consolidated effect); domestic 70%, export 30%", share: "14.5% (d) 330.2 / 2,284.0 Q2 FY27; 14.7% (d) 631.2 / 4,283.8 H1 FY27; +28% YoY in Q2", base: "consolidated revenue from operations", source: "deck p.18 (segment), deck p.10 (domestic and export split), deck p.4 (100%), deck p.7 footnote; concall: Pos file (Rs 331 cr, +28%)"}
  - {name: "Financial services (Arka group), Arka Financial Holdings (P) Ltd (100%)", what_it_does: "secured retail and used-vehicle finance, small-ticket loan against property; investment cycle in distribution and technology; 7 states, 146 branches, more than 2,000 employees (concall)", share: "9.1% (d) 208.6 / 2,284.0 Q2 FY27; 9.8% (d) 419.0 / 4,283.8 H1 FY27; AFHPL revenue Rs 209 cr Q2 (down 11% from Rs 236 cr)", base: "consolidated revenue from operations; AFHPL standalone basis per deck p.11", source: "deck p.11 (AFHPL, AUM, debt), deck p.18 (segment); deck p.4 (ownership)"}
  - {name: "Arka Fincap Ltd (within financial services; 99.998%)", what_it_does: "the lending company: AUM Rs 7,781 cr (excludes treasury assets, includes off-balance-sheet loan book per deck p.11 footnote *), on-balance-sheet loan book Rs 5,754 cr at 30 Sep 2026; net NPA 0.5% (concall)", share: "part of the 9.1% above; loan book and AUM are the disclosed measures", base: "30 Sep 2026", source: "deck p.11 (AUM, loan book); deck p.4 (99.998%); concall: Overall summary and Pos (NPA, branches)"}
  - {name: "Kirloskar Advanced Systems Private Limited (100%, new from 30 Mar 2026)", what_it_does: "defence and aerospace venture; completed its first commercial billing in Q2 FY27 (concall)", share: "not_in_document (first billing; no amount)", base: "n/a", source: "deck p.4 (note 8, date); concall: Pos file (first billing)"}
  - {name: "Kirloskar Americas Corporation (100%, from 1 Jul 2015)", what_it_does: "US subsidiary for the Americas; Tier 4 final certification being pursued for PowerGen products through a DEUTZ-linked programme (concall)", share: "not_in_document", base: "n/a", source: "deck p.4 (ownership); concall: Plan file (Tier 4 final)"}
  - {name: "Engines LPG, LLC dba Wildcat Power Gen6 (within Kirloskar Americas; 100% from 6 Aug 2026, 51% from Nov 2023)", what_it_does: "US power-generation business; ownership moved to 100% at the end of 6 Aug 2026 (US time)", share: "not_in_document", base: "n/a", source: "deck p.4 (ownership and note 6)"}
  - {name: "DEUTZ flexible service agreement (partnership, not a stake)", what_it_does: "global distribution of the 1.6 L engine platform, initially for the Americas; management calls it validation of advanced-emission engineering", share: "not_in_document (no amount)", base: "n/a", source: "concall: Pos file (DEUTZ)"}
  - {name: "Other legal-entity subsidiaries, names only: Arka Investment Advisory Services (P) Ltd (100%, within the Arka group); Kirloskar International ME FZE (100% from 7 Jan 2025)", what_it_does: "no business described in the documents", share: "not_in_document", base: "n/a", source: "deck p.4 (ownership, notes 5 and 7)"}
company_leads_with:
  # ranked by size of % change, largest first (rule 15 / 18e); items with no % base (capex plan) last
  - {fact: "Financial services segment result Rs 6.1 cr vs Rs 33.5 cr a year earlier, -82% (d) 6.1 / 33.5; segment revenue Rs 208.6 cr, -11%; result is after interest (deck p.18 note ##) while B2B and B2C results are before interest; planned investment phase with 12-18 month payback", period: "Q2 FY27", base: "consolidated, financial services segment", source: "deck p.18; concall: Neg file (investment cycle, 12-18 month payback)"}
  - {fact: "International standalone +Rs 86 cr (171 to 257, +50%) per the deck bar; concall summaries say +59% to Rs 413 cr (consolidated basis not shown in deck); deck number used", period: "Q2 FY27", base: "standalone (deck) vs unstated (concall)", source: "deck p.7; concall: Overall summary and Pos file"}
  - {fact: "DABU (distribution and aftermarket) standalone +Rs 66 cr (227 to 293, +29%)", period: "Q2 FY27", base: "standalone", source: "deck p.7"}
  - {fact: "Standalone EBITDA margin 11.0% vs 14.0% a year earlier (-300 bps (d); -21% relative per deck p.14); EBITDA Rs 191 cr, -6% (-Rs 13 cr (d)) on input inflation with incomplete pass-through", period: "Q2 FY27", base: "standalone", source: "deck p.14; concall: Neg file, Plan file (pricing actions)"}
  - {fact: "Net sales Rs 2,257 cr in Q2 FY27, +Rs 322 cr (+17%) YoY (d 2,257.1 - 1,935.3), first quarter above Rs 2,000 cr; standalone sales Rs 1,722 cr, an all-time high, +19% (record driver: Powergen +17% and DABU +29%, see items below)", period: "Q2 FY27", base: "consolidated net sales (standalone in second clause)", source: "deck p.17 (consolidated), deck p.14 (standalone); concall: Overall summary and Pos file"}
  - {fact: "Consolidated PAT Rs 130 cr, -18% YoY (-Rs 29 cr (d)); PBT -19% (216.3 to 175.5, -Rs 41 cr (d))", period: "Q2 FY27", base: "consolidated, continuing operations", source: "deck p.17 (PAT), deck p.18 (PBT)"}
  - {fact: "Powergen standalone +Rs 114 cr (678 to 792, +17%): the main driver of the record standalone quarter, led by high-horsepower share gains", period: "Q2 FY27", base: "standalone", source: "deck p.7; concall: Pos file (1010 kVA node)"}
  - {fact: "Full-year capex plan Rs 2,100 cr, execution underway; an earlier Rs 1,400 cr project has started, production around FY28 / FY29. The deck shows no capex figure (no prior-year base, so no % change)", period: "full year (year not stated in summary)", base: "perimeter not stated", source: "concall: Plan_KIRLOSENG_Q2FY27 (planned actions)"}
memory_draft_check: []
kpis:
  - {id: net_sales_consol, name_in_document: "Net sales (consolidated, incl. financial services)", unit: "Rs cr", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 2257.1, period: "Q2 FY27", base: consolidated, source: "deck p.17"}}
  - {id: net_sales_standalone, name_in_document: "Net sales (standalone)", unit: "Rs cr", disclosed: yes, where: "deck p.14; deck p.13", kind: own, latest: {value: 1722.5, period: "Q2 FY27", base: standalone, source: "deck p.14"}}
  - {id: standalone_ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.14; deck p.13", kind: own, latest: {value: 11.0, period: "Q2 FY27 (H1: 11.1)", base: standalone, source: "deck p.14"}}
  - {id: consol_pat, name_in_document: "PAT from continuing operations", unit: "Rs cr", disclosed: yes, where: "deck p.17", kind: own, latest: {value: 130.3, period: "Q2 FY27", base: consolidated, source: "deck p.17"}}
  - {id: standalone_net_cash, name_in_document: "Net cash position (net of debt; incl. treasury investments)", unit: "Rs cr", disclosed: yes, where: "deck p.15", kind: own, latest: {value: 309, period: "30 Sep 2026 (Sep 2025: 475)", base: standalone excl. B2C, source: "deck p.15"}}
  - {id: powergen_sales, name_in_document: "Powergen sales", unit: "Rs cr", disclosed: yes, where: "deck p.7; deck p.8 (H1)", kind: own, latest: {value: 792, period: "Q2 FY27", base: standalone, source: "deck p.7"}}
  - {id: exports_share, name_in_document: "Export sales (standalone)", unit: "Rs cr", disclosed: yes, where: "deck p.7; deck p.8", kind: own, latest: {value: 222, period: "Q2 FY27 (13% of sales)", base: standalone, source: "deck p.7 (exports chart; International bar shows 257 for the same quarter)"}}
  - {id: fs_aum, name_in_document: "Total AUM (Arka Fincap)", unit: "Rs cr", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 7781, period: "30 Sep 2026", base: "Arka Fincap, AUM incl. off-balance-sheet", source: "deck p.11"}}
  - {id: fs_loan_book, name_in_document: "Loan book (on balance sheet, Arka Fincap)", unit: "Rs cr", disclosed: yes, where: "deck p.11", kind: own, latest: {value: 5754, period: "Q2 FY27", base: "Arka Fincap on-balance-sheet", source: "deck p.11"}}
  - {id: fs_debt, name_in_document: "Total debt (Arka) and debt to equity", unit: "Rs cr; x", disclosed: yes, where: "deck p.11", kind: own, latest: {value: "5,332 cr; 3.9x", period: "30 Sep 2026 (3.9x vs 4.0x a year earlier)", base: "Arka group", source: "deck p.11"}}
  - {id: industrial_growth, name_in_document: "Industrial sales (standalone)", unit: "Rs cr", disclosed: yes, where: "deck p.7", kind: own, latest: {value: 381, period: "Q2 FY27 (+2% YoY)", base: standalone, source: "deck p.7"}}
  - {id: b2c_sales, name_in_document: "Fluid Dynamics (B2C) segment revenue", unit: "Rs cr", disclosed: yes, where: "deck p.18; deck p.10", kind: own, latest: {value: 330.2, period: "Q2 FY27", base: consolidated, source: "deck p.18"}}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [pe_on_5y_avg_eps]
  cross_check: [ev_ebitda_ttm, ltm_vs_5y_avg_eps]
  not_used: ["pe_ltm alone (flatters at a cycle peak; earnings are below last year while sales rise)", "pb on the group (book value is not the earning base for the engine business; the lending arm is handled in sotp_parts)"]
  reason: "Equipment maker with node-by-node share gains: P/E against the 5-year average EPS shows how far today's earnings sit from the cycle's average, read with Powergen and international sales growth because no order book is disclosed; the Arka lending arm is a different business and is valued apart."
  follows: "infra/capital_goods note section 4 (ai_dc/power_backup defers to it); differs on one point: adds a separate lender part, because the note has no line for a lender and consolidated net debt appears to include Arka's lending borrowings"
  sotp_parts:
    - {part: "Engines, gensets, industrial, aftermarket and pumps (B2B and KFD)", method: "pe_on_5y_avg_eps on the industrial earnings, with ev_ebitda_ttm on industrial EBITDA", input: "B2B segment revenue and KFD revenue (deck p.18); standalone net cash excluding B2C (deck p.15)"}
    - {part: "Arka financial services (Arka Financial Holdings, 100%)", method: "pb_vs_roe of the lender (book value against its return on equity), not a group multiple", input: "KOEL's investment in AFHPL, includes a profit on holding structure change (deck p.11 footnote #); AFHPL Q2 PAT and AUM (deck p.11)"}
  needs_input: ["ev_ebitda_ttm: the computed value uses consolidated net debt at 31-Mar-26, which appears to include Arka's lending borrowings (the standalone industrial business is net cash, deck p.15; Arka total debt is on deck p.11); an industrial-only EV needs the industrial net debt (standalone net cash excl. B2C is in the profile, KFD's is not) and industrial EBITDA excluding the financial services segment", "pb_vs_roe for Arka: AFHPL net worth and return on equity are not in the profile; only the investment carrying value, PAT and AUM", "pe_on_5y_avg_eps: consolidated EPS includes the lender's profit; industrial-only earnings per share not in the profile", "Powergen and international sales growth as the read-across (no order book disclosed): in the profile as Q2 and H1 figures, not computed by code", "data-centre share of Powergen: not in the profile (the data-centre order is delayed, no size given)"]
valuation_inputs:
  - {fact: "Standalone net cash Rs 309 cr (net of debt, incl. treasury investments; excl. B2C business moved to KFD); Sep 2025 was Rs 475 cr", share_count: "not stated in the documents", balance_sheet_date: "30 Sep 2026", base: "standalone excl. B2C", source: "deck p.15 (chart and note 2, note 3)"}
  - {fact: "Arka group (financial services) total debt Rs 5,332 cr; treasury assets Rs 935 cr (unencumbered, deck p.11 footnote ^); KOEL's investment in AFHPL Rs 1,053 cr, which includes a Rs 53 cr profit on holding structure change (deck p.11 footnote #); debt to equity 3.9x; this debt is operating funding for the lending book and is not netted against the industrial business", balance_sheet_date: "30 Sep 2026", base: "Arka group (consolidated financial services)", source: "deck p.11"}
  - {fact: "Financial services: Q2 revenue Rs 208.6 cr (-11%), segment result Rs 6.1 cr (Q2 FY26 Rs 33.5 cr); AFHPL Q2 PAT Rs 4.4 cr and YTD PAT Rs 11.4 cr", period: "Q2 FY27; H1 FY27", base: "consolidated segment; AFHPL", source: "deck p.18; deck p.11"}
  - {fact: "Power and Energy (B2B) consolidated revenue Rs 1,745.3 cr in Q2 (+20%), Rs 3,233.6 cr H1 (+18%); the largest line (about three-quarters of revenue)", period: "Q2 FY27; H1 FY27", base: consolidated, source: "deck p.18"}
  - {fact: "Powergen standalone Rs 792 cr Q2 (+17%); H1 Rs 1,512 cr (+17%)", period: "Q2 FY27; H1 FY27", base: standalone, source: "deck p.7; deck p.8"}
  - {fact: "Industrial standalone Rs 381 cr Q2 (+2%); H1 Rs 749 cr (+10%)", period: "Q2 FY27; H1 FY27", base: standalone, source: "deck p.7; deck p.8"}
  - {fact: "DABU (distribution and aftermarket) standalone Rs 293 cr Q2 (+29%); H1 Rs 560 cr (+24%)", period: "Q2 FY27; H1 FY27", base: standalone, source: "deck p.7; deck p.8"}
  - {fact: "Fluid Dynamics (KFD, B2C) Rs 330.2 cr Q2 (+28%), Rs 631.2 cr H1 (+15%); 30% export", period: "Q2 FY27; H1 FY27", base: consolidated, source: "deck p.18; deck p.10"}
  - {fact: "Standalone H1 FY27 EBITDA Rs 356.6 cr (H1 FY26 Rs 375.6 cr); H1 EBITDA margin 11.1% (H1 FY26 13.8%)", period: "H1 FY27", base: standalone, source: "deck p.14"}
  - {fact: "Capital raise under evaluation: management is weighing private and public capital-raising options, no decision and no size given", period: "Nov 2026", base: "group", source: "concall: Plan_KIRLOSENG_Q2FY27 (planned actions)"}
guidance:
  - {item: "Exports / international share of revenue", status: given, value: "30% of revenue by FY30 (also described as 'next two to three years' in one Plan bullet)", perimeter: "perimeter not stated (exports vs international business not defined)", source: "concall: Pos_KIRLOSENG_Q2FY27 (FY30 ambition); Plan_KIRLOSENG_Q2FY27 (FY30; two to three years)"}
  - {item: "Revenue ambition", status: given, value: "USD 2 billion by FY30 ('$2 billion ambition'; one Plan bullet says 'INR 2 billion', see flags)", perimeter: "perimeter not stated", source: "concall: Plan_KIRLOSENG_Q2FY27 (several bullets)"}
  - {item: "Capex", status: given, value: "full-year plan Rs 2,100 cr; earlier Rs 1,400 cr project started, production around FY28 / FY29", perimeter: "perimeter not stated; year of the full-year plan not stated", source: "concall: Plan_KIRLOSENG_Q2FY27 (planned actions)"}
  - {item: "Margin recovery", status: none_stated_by_company, value: "no timeline or magnitude given; depends on raw-material inflation flattening; operating leverage expected from H2 or FY28", perimeter: "perimeter not stated", source: "concall: Plan_KIRLOSENG_Q2FY27; Neg_KIRLOSENG_Q2FY27"}
  - {item: "Pricing pass-through", status: given, value: "incomplete; will continue; tender and signed contracts delay pass-through", perimeter: "perimeter not stated", source: "concall: Plan_KIRLOSENG_Q2FY27; Overall summary"}
  - {item: "Financial services returns", status: given, value: "payback 12-18 months; higher-margin mix improving ROA from Q1 of next year (FY28)", perimeter: "Arka group", source: "concall: Neg_KIRLOSENG_Q2FY27; Plan_KIRLOSENG_Q2FY27"}
  - {item: "Data-centre order timing", status: not_in_this_document, value: null, perimeter: "data-centre business", source: "concall: Plan_KIRLOSENG_Q2FY27 (delayed; no revised date)"}
  - {item: "High-horsepower nodes", status: none_stated_by_company, value: "no share by node disclosed (per Plan); the Overall summary and Pos say above 30% in the 1010 kVA node", perimeter: "Powergen, India", source: "concall: Plan_KIRLOSENG_Q2FY27; Overall summary; Pos file"}
  - {item: "Seasonality", status: given, value: "Q4 normally the strongest quarter", perimeter: "consolidated", source: "concall: Plan_KIRLOSENG_Q2FY27"}
break_signals:
  - {signal: "Standalone EBITDA margin 11.0% vs 14.0% a year earlier; standalone EBITDA -6% while sales +19%", source: "deck p.14"}
  - {signal: "Consolidated PAT -18% YoY on net sales +17%: earnings falling while revenue rises", source: "deck p.17"}
  - {signal: "Standalone net cash fell to Rs 309 cr from Rs 475 cr a year earlier (-Rs 166 cr (d))", source: "deck p.15"}
  - {signal: "Industrial sales +2% YoY, which management ascribes to execution challenges and a tougher base", source: "deck p.7; concall: Neg_KIRLOSENG_Q2FY27 (execution)"}
  - {signal: "Financial services segment result Rs 6.1 cr vs Rs 33.5 cr; investment cycle with 12-18 month payback", source: "deck p.18; concall: Neg_KIRLOSENG_Q2FY27"}
  - {signal: "Raw-material inflation (crude, copper, aluminium, pig iron) with pass-through incomplete", source: "concall: Neg_KIRLOSENG_Q2FY27 (input cost); Plan_KIRLOSENG_Q2FY27"}
  - {signal: "Data-centre order delayed by customer; no revised date", source: "concall: Plan_KIRLOSENG_Q2FY27"}
web_facts: []
flags:
  - {type: currency_unit_conflict, detail: "Revenue ambition '$2 billion' (four Plan bullets) vs 'INR 2 billion' (one Plan bullet)."}
```

## B. KPI values for KIRLOSENG (`cycles/2026Q4/data/kpi/kpi_values.csv`, 42 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 2284 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 338 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 15 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 11 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 121 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 52 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 175 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 130 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 9.03 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 35.3576 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 5374.33 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1336.91 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 515.16 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 41.029 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| net_sales_consol |  | Q2 FY27 | 2,257.1 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-04 | extract | ok | net sales incl. financial services as printed |
| net_sales_standalone |  | Q2 FY27 | 1,722.5 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | extract | ok | P&L table; page 13 also prints 1,722 |
| standalone_ebitda_margin |  | Q2 FY27 | 11.0% |  |  |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | extract | ok | Q2 FY27 column; H1 FY27 11.1% not used |
| consol_pat |  | Q2 FY27 | 130.3 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-04 | extract | ok | PAT from continuing operations (A) |
| standalone_net_cash |  | 30 Sep 2026 | 309 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.15 | 2026-11-04 | extract | ok | net of debt, incl. treasury investments; excludes B2C transferred to KFD per page note |
| powergen_sales |  | Q2 FY27 | 792 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | extract | ok | standalone Powergen, Q2 FY26 printed as 678 |
| exports_share |  | Q2 FY27 | 222 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | extract | ok | exports value; printed share 13% of standalone sales |
| fs_aum |  | 30 Sep 2026 | 7,781 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-04 | extract | ok | Total AUM excludes treasury assets, includes off balance sheet loan book of Arka Fincap |
| fs_loan_book |  | Q2 FY27 | 5,754 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-04 | extract | ok | on balance sheet loan book of Arka Fincap; chart read in label order Q2 FY26 to Q2 FY27 |
| fs_debt |  | 30 Sep 2026 | 5,332 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11-04 | extract | ok | total debt as printed; debt to equity 3.9x at 30 Sep 2026 vs 4.0x a year earlier |
| industrial_growth |  | Q2 FY27 | 381 |  |  |  | Rs cr | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | extract | ok | standalone industrial sales; Q2 FY26 printed as 373; +2% YoY printed |
| b2c_sales |  | Q2 FY27 | 330.2 |  |  |  | Rs cr | consolidated | screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-04 | extract | ok | Fluid Dynamics segment revenue, continuing operations; page 10 chart also totals 330 |
| order_inflow_book | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; no order inflow or book figure |
| power_infra_share | yes | Q2 FY27 | 48% |  |  |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | extract | ok | Powergen share of standalone sales as printed in the pie; infra not reported separately |
| ebitda_margin | yes | Q2 FY27 | 11.0% |  |  |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | extract | ok | standalone quarterly P&L; same item as K03, copied |
| dc_share_powergen_orders | yes | Q2 FY27 |  |  |  |  |  | not stated |  |  | extract | not_disclosed | searched deck and concall; data centre order delayed, no share or value given |
| powergen_segment_growth | yes | Q2 FY27 | 17% |  |  |  | % | standalone | screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-04 | extract | ok | standalone Powergen YoY as printed; Q2 FY26 678 to Q2 FY27 792 |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_exports_international_share_of_revenue | grow exports to 30% of revenue by fiscal 2030 | by fiscal 2030 | concall/Q2FY27/Pos_KIRLOSENG_Q2FY27_6af6869d513529a3b5f81303 | 2026-11-11 | ok | concall summary, no page markers; Plan file says 30% of total revenue over the next two to three years |
| guidance_revenue_ambition | progress toward the $2 billion revenue target by FY30 | by FY30 | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | currency conflict: Plan file also has INR 2 billion ambition in one item; not resolved |
| guidance_capex | full-year capex plan of INR2,100 crores | full-year | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | year not named in summary; earlier INR1,400 crore project with output around FY28/FY29 |
| guidance_margin_recovery | Management reiterated that protecting margins is the core objective and said it is looking to improve margins sequentially. |  | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | qualitative, no number; profile said none stated, Plan file has this statement |
| guidance_pricing_pass_through | cost pass-through is still incomplete and likely to remain an ongoing process |  | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | concall summary, no page markers |
| guidance_financial_services_returns | Management expects the higher-margin business mix to improve ROA from quarter one of next year | quarter one of next year | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | Neg file gives 12 to 18 month payback on FS investments |
| guidance_data_centre_order_timing | delayed on the customer side, though the company is still actively working on the revised schedule |  | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | no revised date given; profile said not in document |
| guidance_high_horsepower_nodes | with the stated intent to expand across all HHP nodes |  | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | qualitative, no number; profile said none stated |
| guidance_seasonality | the business typically sees a stronger fourth quarter than other quarters | Q4 | concall/Q2FY27/Plan_KIRLOSENG_Q2FY27_6af6869d513529a3b5f8130 | 2026-11-11 | ok | concall summary, no page markers |

**Profile may be stale** (fetch agent, 2026-11-04): Kirloskar Advanced Systems Private Limited (100%, footnote 8) with effect from 30 March 2026; concall Pos file says the defense and aerospace subsidiary completed its first commercial billing (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['pe_on_5y_avg_eps']; cross-check: ['ev_ebitda_ttm', 'ltm_vs_5y_avg_eps']; not used: ['pe_ltm alone (flatters at a cycle peak; earnings are below last year while sales rise)', 'pb on the group (book value is not the earning base for the engine business; the lending arm is handled in sotp_parts)']
- reason: Equipment maker with node-by-node share gains: P/E against the 5-year average EPS shows how far today's earnings sit from the cycle's average, read with Powergen and international sales growth because no order book is disclosed; the Arka lending arm is a different business and is valued apart.; follows: infra/capital_goods note section 4 (ai_dc/power_backup defers to it); differs on one point: adds a separate lender part, because the note has no line for a lender and consolidated net debt appears to include Arka's lending borrowings; needs input: ["ev_ebitda_ttm: the computed value uses consolidated net debt at 31-Mar-26, which appears to include Arka's lending borrowings (the standalone industrial business is net cash, deck p.15; Arka total debt is on deck p.11); an industrial-only EV needs the industrial net debt (standalone net cash excl. B2C is in the profile, KFD's is not) and industrial EBITDA excluding the financial services segment", 'pb_vs_roe for Arka: AFHPL net worth and return on equity are not in the profile; only the investment carrying value, PAT and AUM', "pe_on_5y_avg_eps: consolidated EPS includes the lender's profit; industrial-only earnings per share not in the profile", 'Powergen and international sales growth as the read-across (no order book disclosed): in the profile as Q2 and H1 figures, not computed by code', 'data-centre share of Powergen: not in the profile (the data-centre order is delayed, no size given)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 25112.3 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 4284.8 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1336.91 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 1205.8 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 29397.1 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 24.38 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 48.7466 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 62.48 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 27.6126 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.28 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 27.6126 (DB freeze 2026-12-04) |
| pb | 6.9367 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 25,112 cr; rank (trading universe) 320; GICS Industrial Machinery & Supplies & Components; last results 2026-11-04.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,022 cr | 312 cr | 7.8 | 175 cr | 12.00 | 8.7 | 0.94 | -1,041 cr | -1,166 cr |
| 2023 | 5,024 cr | 631 cr | 12.6 | 332 cr | 22.87 | 15.2 | 1.45 | -920 cr | -1,191 cr |
| 2024 | 5,898 cr | 892 cr | 15.1 | 442 cr | 31.13 | 17.7 | 1.55 | -469 cr | -867 cr |
| 2025 | 6,329 cr | 1,078 cr | 17.0 | 487 cr | 31.33 | 16.9 | 1.89 | -739 cr | -1,047 cr |
| 2026 | 7,701 cr | 1,206 cr | 15.7 | 570 cr | 40.73 | 17.0 | 1.48 | 932 cr | 592 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 515 cr; 1y / 3y TTM NI CAGR 2.993 / 11.608; quality comment: valid data
- Net debt Rs 4,285 cr at 31-Mar-26 (total debt 5,374 - cash 1,090, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,337 cr at 30-Sep-26; gross debt FY21 843, FY22 1,965, FY23 3,338, FY24 4,142, FY25 5,819, FY26 5,374. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 6.94; P/E 48.7; fwd P/E 1y / 2y 40.7 / 30.9
- Estimates: FY1 revenue growth 21.126; FY1 / FY2 EPS growth 19.945 / 57.673
- Price: close 1,725.10; change 1m / 3m / 6m / 1y -4.0% / -19.3% / -8.7% / 53.4%; distance from 52-week high -36.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 41.03% (-0.04 pp), MF 24.08% (0.23 pp), FII 11.06% (-0.27 pp), pledged n/a%
- Street: 6 recommendations, buy ratio 0.833333333333333 (3m ago 0.833333333333333)
- Quant percentiles: quality 17.3275, STG 25.0799, LTG 52.1545, value 54.2522, RS 1y 87.8125, momentum 50.4451; bottom-quintile: quality [cutoff: 0.98185, got: 0.8773], 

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
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 93.2203 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0998 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.3918 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 24.0824 | >= 2.5 |
| default probability (SDP) | 0.0578 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.0395], change_3m [cutoff: -0.17797, got: -0.1932], 52wk_dist [cutoff: -0.3603, got: -0.3658], quality_score [cutoff: 0.98185, got: 0.8773], .
Liquidity: avg Rs 100.2373 cr/day; % days 93.2203; one-mil % 0.0998; max 0.3918.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/KIRLOSENG/quarterly.csv` <- https://www.screener.in/company/KIRLOSENG/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 6 of 8** Dec 2024: screener 68 vs workbook 69.97; Mar 2025: screener 127 vs workbook 130.62; Sep 2025: screener 159 vs workbook 162.46; Dec 2025: screener 109 vs workbook 111.38

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1505.0 | 15.0 | 298.0 | 20.0 | 19.0 | 166.0 | 125.0 | 8.79 |
| Dec 2024 | 1454.0 | 4.0 | 255.0 | 18.0 | 11.0 | 95.0 | 68.0 | 4.91 |
| Mar 2025 | 1749.0 | 5.0 | 312.0 | 18.0 | 36.0 | 179.0 | 127.0 | 9.03 |
| Jun 2025 | 1762.0 | 8.0 | 327.0 | 19.0 | 39.0 | 187.0 | 139.0 | 9.77 |
| Sep 2025 | 1951.0 | 30.0 | 382.0 | 20.0 | 12.0 | 216.0 | 159.0 | 11.18 |
| Dec 2025 | 1873.0 | 29.0 | 331.0 | 18.0 | -13.0 | 148.0 | 109.0 | 7.66 |
| Mar 2026 | 2116.0 | 21.0 | 376.0 | 18.0 | 2.0 | 210.0 | 155.0 | 10.91 |
| Jun 2026 | 2000.0 | 14.0 | 301.0 | 15.0 | 15.0 | 151.0 | 111.0 | 7.82 |
| Sep 2026 | 2284.0 | 17.0 | 338.0 | 15.0 | 11.0 | 175.0 | 130.0 | 9.03 |

## 3. Return since the last rebalance

- infra: -13.0% (2026-09-16 -> 2026-12-03); vs benchmark -19.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -13.3% (2026-09-17 -> 2026-12-03); vs benchmark -19.5 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/KIRLOSENG/Q2FY27/`)

Call: 2026-11-11; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89378.pdf

**Summary**

Management framed the quarter as a milestone, with record top-line performance even as margin pressure persisted from commodity inflation. Consolidated revenue crossed INR2,000 crore for the first time at INR2,257 crore, while standalone revenue reached an all-time high of INR1,722 crore, up 19% year over year. They said EBITDA was broadly stable sequentially despite a difficult macro backdrop, supported by pricing actions, better mix, higher volumes, and cost discipline, although standalone EBITDA still fell 6% in the quarter and margins compressed to 11.0% as crude-linked and other input costs weighed on profitability. PowerGen remained the main domestic growth engine, helped by market share gains in higher-horsepower applications, including above 30% share in the 1010 kVA node. International business also accelerated, rising 59% to INR413 crore, with broader traction across Africa, the Middle East, and East Asia. Management emphasized that the expansion into new HHP nodes and exports is structural, but said pricing pass-through remains incomplete and margin recovery depends on inflation easing and continued execution.

**Positives**

- **Record Revenue Growth and Broad-Based Top-Line Momentum**: The quarter delivered the company’s strongest revenue performance to date, with consolidated sales crossing INR2,000 crore for the first time at INR2,257 crore, up 17% year on year and 14% sequentially. Standalone revenue also reached an all-time high of INR1,722 crore, rising 19% year on year and 18% quarter on quarter, while first-half standalone sales increased 17% year on year to INR3,184 crore. The growth was broad-based across power generation, distribution and aftermarket, industrial, and international operations, showing that demand strength was not limited to a single business line.
- **Power Generation Leadership and High-Horsepower Share Gains**: Power generation remained the core growth engine and a clear source of competitive strength, generating INR792 crore of revenue in the quarter, up 17% year on year. The company highlighted market share gains in the domestic genset market, including especially strong traction in high-horsepower applications. The 1010 kVA node has become an important milestone because it is now above 30% market share and represents the first high-horsepower segment where mainstream execution has started, reinforcing the success of the company’s node-by-node strategy and its expanding position in more technically demanding markets.
- **International Expansion and Export Build-Out**: International business was a standout positive, with revenue rising 59% year on year to INR413 crore and contributing about 20% of total sales. Growth was broad-based across regions and end markets, supported by stronger execution in Africa, the Middle East, and East Asia, new distributor additions, record secondary sales in the UAE, and early wins in China and Zambia. Management also emphasized that this expansion is being driven by prior internal investments in organization, market selection, partnerships, and product readiness, and reiterated its ambition to grow exports to 30% of revenue by fiscal 2030, suggesting a meaningful medium-term growth runway.
- **Strategic Partnerships and New Business Platforms**: The company continues to create new growth avenues through strategic partnerships and adjacent business platforms. A flexible service agreement with DEUTZ expands global distribution of the 1.6 L engine platform, initially focused on the Americas, and management described this relationship as validation of the company’s engineering capability in advanced-emission markets. The newly formed defense and aerospace subsidiary also completed its first commercial billing, marking an important commercial start in a specialized, high-potential segment. Together, these initiatives broaden the company’s addressable market and enhance its long-term strategic positioning.
- **Aftermarket, Distribution, and Product Diversification Strength**: Distribution and aftermarket continued to perform well, with DABU revenue growing 29% year on year to INR293 crore and the whole goods and Nulife businesses contributing to diversification beyond traditional engine spares. Fluid dynamics was another strong contributor, with operating revenue rising about 28% year on year to INR331 crore, supported by gains in domestic sales and exports across diesel pump sets, industrial pumps, and electric products. The company also reported market leadership in the engine-driven industrial pump segment, reflecting the benefits of channel expansion, new dealers, broader SKU availability, and a more diversified product mix.
- **Healthy Balance Sheet, Cash Discipline, and Operating Resilience**: Despite cost inflation, the company maintained a strong financial foundation. Net cash remained positive at INR309 crore, the cash conversion cycle stayed stable at 31 days, inventory days improved to 63, and receivables days were held at 43, indicating disciplined working capital management. Even with raw material and commodity pressure, management highlighted pricing actions, product mix improvements, higher volumes, and cost control as effective responses, while stating that much of the capability cost for future growth has already been incurred and should support operating leverage as incremental revenue comes through.
- **Arka Fincap Growth, Quality, and Future Retail Opportunity**: Arka Fincap delivered a solid half-year performance with assets under management of INR7,781 crore, profit after tax of INR11.5 crore, and improved asset quality as net NPAs fell to 0.5% in the quarter. The business expanded its footprint to 146 branches with more than 2,000 employees, while maintaining strong capital metrics, including Tier 1 capital above 21%, leverage below 3.8x, and GNPA around 1%. Management is also building a secured retail franchise focused on used vehicle finance and small-ticket loan against property, with expectations that the higher-margin mix will begin improving returns from the next fiscal year.
- **Positive Medium-Term Outlook from Product and Market Expansion**: Management repeatedly framed current efforts as laying the foundation for further upside, not just capturing one-off gains. It expects margin recovery if raw material inflation stabilizes, supported by fixed-cost discipline and internal cost controls, and believes PowerGen margins may already be near a bottom if inflation stays current. The company also sees ongoing volume growth in LHP and MHP nodes, further HHP expansion beyond the 1010 kVA entry point, and stronger operating leverage from future revenue absorption. This suggests the business is positioned for continued growth with improving profitability as its newer initiatives scale.

**Negatives**

- **Input Cost Inflation and Margin Pressure**: The most consistent negative theme is sharp inflation in raw materials and operating inputs, including crude oil, copper, aluminium, and pig iron, which has created meaningful margin pressure across the business. Although revenue reached record levels, EBITDA and net profit were weaker year on year in multiple periods, showing that top-line growth has not fully translated into earnings because pricing actions and cost pass-through remain incomplete. Management expects inflation to remain a recurring issue in the near term, and the company continues to work through a lag between rising input costs and customer pricing adjustments.
- **Profitability Weakness Despite Strong Revenue Growth**: A separate but related negative development is the deterioration in bottom-line performance even as sales growth remained strong. Standalone EBITDA declined 6% in the quarter and 5% in the half year, with margins falling to 11% and 11.1%, while net profit from continuing operations fell 14% in the quarter and 12% in the half year. Consolidated net profit also declined 18% year on year despite double-digit revenue growth, indicating that cost pressures and mix effects have outweighed operating leverage and that earnings quality remains under strain.
- **Execution Challenges and Slower Segment Growth**: The company also faced execution-related weakness in parts of the business, with industrial revenue growth slowing to 2% year on year and management attributing the deceleration to execution challenges and a tougher comparison base rather than demand softness. In addition, the announced data center order has been delayed by the customer, creating uncertainty around timing and near-term revenue recognition. These issues suggest that some growth opportunities are being deferred or slowed by operational and customer-side delays even as management remains constructive on the longer-term demand outlook.
- **Financial Services Investment Phase Depressing Near-Term Earnings**: Profitability in the financial services business has been deliberately suppressed by an active investment cycle, with spending on retail distribution expansion, technology upgrades, used-vehicle financing capabilities, and small-ticket LAP. Management indicated that the payback period for these investments is 12 to 18 months, and profit before tax is currently below both last year and the prior quarter. This means near-term earnings are being sacrificed for future growth, with results likely to remain under pressure until the new model begins contributing meaningfully.

**Plans / guidance**

- Management is responding to cost pressure with a three-part approach: targeted price increases, engineering efforts to improve power density and product value, and higher volumes with tighter control over discretionary spending.
- Arka is expanding its branch network, which stands at 146 branches and more than 2,000 employees, while continuing to scale its retail business and expecting returns from that segment to begin flowing in from the next fiscal.
- Management said it is preparing for ongoing macroeconomic volatility by staying disciplined and prioritizing profitability enhancement and efficient resource allocation.
- Export-building efforts remain at an early, foundational stage, but management said demand is strong and the company continues progressing toward its stated INR 2 billion ambition.
- The exports business is being built out across multiple global markets, with management saying the underlying demand remains strong and the company is progressing toward its stated 2 billion ambition.
- Export expansion remains an early-stage priority, with management saying underlying demand is strong and the business is progressing toward its stated $2 billion ambition.
- Management reiterated its goal of increasing exports to 30% of revenue by fiscal 2030, emphasizing that the earlier effort focused on internal organization, talent, country selection, and choosing the right business models for each market.
- The export opportunity expanded after the company’s main PowerGen portfolio became ready for advanced-emissions countries, enabling a broader international push, and management reiterated its target of making exports 30% of revenue by fiscal 2030, aligned with its 2X3Y ambition.
- The company reaffirmed its aspiration for international business to account for 30% of total revenue over the next two to three years.
- Management is endeavoring to pass on inflation where possible, but emphasized that cost pass-through is still incomplete and likely to remain an ongoing process, while also continuing product management, product upgrades, and product tailoring to create value and improve margins over time.
- Management reiterated that protecting margins is the core objective and said it is looking to improve margins sequentially.
- Management expects inflation to remain recurring and will keep working to pass through higher raw material and cost inflation, with pricing adjustments not yet fully complete.
- Management characterized higher spend as investment to support the 4X5Y growth journey and said the company will continue investing in talent and brand-building activities.
- Operating leverage is expected to improve as incremental revenue better absorbs already-incurred capability costs, with leverage gains anticipated to start in H2 if execution is strong.
- Incremental revenue is expected to improve absorption and drive operating leverage gains in coming quarters, with management suggesting the benefit should start showing from H2 or FY28 onward.
- Management reiterated its margin improvement strategy of focusing on more complex and technically advanced products, higher international business contribution and aftermarket growth, saying all related costs have already been booked and no further cost burden is expected from these initiatives.
- The company said it will continue focusing on complex HHP products, international business, and aftermarket to improve margins going forward.
- Management indicated that HHP is the next focus area, starting with the 1010 kVA node, and plans to expand its presence across HHP nodes.
- The company plans to broaden its HHP footprint beyond the 1010 kVA node, which management described as the first HHP entry point, with the stated intent to expand across all HHP nodes.
- Management reiterated its intent to expand its presence across all higher-horsepower nodes and highlighted continued execution toward its $2 billion ambition, noting that Q4 is normally the strongest quarter.

**Delivered this quarter (executed actions)**

- Q2 FY27 delivered record quarterly revenue, with consolidated sales surpassing INR2,000 crores for the first time at INR2,257 crores, up 17% year on year and 14% sequentially, while standalone revenue reached an all-time high of INR1,722 crores, growing 19% year on year and 18% quarter on quarter.
- Performance was supported by strong execution across the power generation business, distribution and aftermarket operations, and the international business, alongside robust domestic demand and a wider overseas footprint.
- Standalone EBITDA was INR191 crores with an 11% margin; margins were down year on year due to input cost inflation but were held broadly stable sequentially, declining only 30 basis points through disciplined execution.
- Management implemented a three-tiered framework to counter cost pressures, including targeted price increases, engineering improvements to power density and product value, and higher-volume absorption supported by disciplined control of discretionary spending.
- The power generation business delivered revenue of INR792 crores, up 17% year on year, and strengthened its leadership in the domestic genset market with market share gains across the portfolio.
- In high-horsepower applications, the company reported market share above 30% in the 1010 kVA node, underscoring traction in a strategic segment where reliability, controls, and service capability matter most.
- The industrial business posted INR381 crores of revenue, up 2% year on year.
- The company formalized a flexible service agreement with DEUTZ to expand global distribution of its 1.6 L global standard engine platform, initially focused on the Americas.
- Kirloskar Advanced Systems completed its maiden commercial billing, marking entry into specialized high-precision defense and aerospace systems.
- The DABU business maintained strong momentum, growing 29% year on year to INR293 crores.
- The company continued diversifying beyond traditional engine spares through the whole goods segment, including the Nulife repowering and reconditioning business.
- Fluid dynamics operating revenue increased about 28% year over year to INR331 crores, supported by growth in domestic sales of about 24% and exports of about 32%.
- Growth in fluid dynamics was broad-based across diesel pump sets, industrial pumps, and electric products, with channel expansion driven by new dealers, master distributors, new SKUs, and allied products.
- The company reported market leadership in the engine-driven industrial pump segment, reflecting share gains in the areas it focused on.
- International revenue rose 59% year over year to INR413 crores on a gross consolidated basis and contributed roughly 20% of total sales, indicating a materially stronger quarter for the overseas business.
- PowerGen became the key growth engine within the international segment, contributing over 45% of the business.
- International growth was broad-based across regions and end markets, with strong execution in African mining and infrastructure, new distributor additions in Angola and the Democratic Republic of Congo, record secondary sales in the UAE, and early wins in East Asia including an Optiprime order in Zambia and first system dispatches to China.
- Africa contributed through strong execution in high-horsepower power generation for mining and infrastructure, alongside new distributor relationships in Angola and the Democratic Republic of Congo.
- Rental and contractor demand in the UAE drove record secondary sales through the channel in the Middle East.
- East Asia became a meaningful contributor, with an Optiprime order secured in Zambia and first systems dispatched to China as early steps in the international data center and mission-critical business.
- ... more in `stocks/KIRLOSENG/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a constructive but cautious tone, saying the quarter was defined by strong domestic momentum offset by weak exports and short-term margin pressure. Standalone revenue rose 16% year on year to INR1,461 crores, while consolidated revenue reached INR2,000 crores, helped by broad-based growth in power generation, industrial, distribution and aftermarket businesses even as international sales fell 11%. EBITDA margin eased to 11.2% as lower export volumes, elevated commodity costs and timing lags in pricing weighed on profitability, though management said gross margins were broadly stable and pricing actions were already in place. The company highlighted share gains in the power generation franchise, validation in data center solutions through a first hyperscale order of about 192 MW, and continued diversification in industrial applications, including an oil and gas win. It also stressed the durability of the distribution and aftermarket franchise and the strengthening balance sheet, with borrowings down to INR77 crores and a net cash position of INR485 crores. Near term, management expects export logistics to normalize over the next 3 to 6 months and profitability to improve as pricing, cost optimization and operational excellence flow through.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: Capital goods — engines/gensets and pumps (industrial)

**MGS (management narrative): 8** (previous 8)
- Record top-line delivered: consolidated revenue at INR 2,257 crore (first time >INR 2,000 crore), standalone at INR 1,722 crore (+19% YoY, +18% QoQ)
- High-horsepower entry gaining traction: >30% market share at the 1010 kVA node with mainstream execution underway
- International business inflected: revenue up 59% YoY to INR 413 crore (~20% of sales), with new distributors (e.g., Angola, DRC), UAE record secondary sales, Optiprime order in Zambia, first dispatches to China
- Strategic partnership executed: DEUTZ flexible service agreement to expand global distribution of the 1.6L platform (Americas), enabling Tier 4 final pathway and advanced-emission market access
- Capacity and platform build-out committed: INR 2,100 crore capex on track with first line operational next financial year; earlier INR 1,400 crore project started with production around FY28/FY29; new Defense/Aerospace subsidiary completed first commercial billing

**RSS (risks from the call): 6** (previous 6)
- Input-cost inflation (crude, copper, aluminium, pig iron) creating margin pressure; management admits pricing pass-through remains incomplete
- Profitability deterioration despite growth: standalone EBITDA down 6% YoY with margin at 11%; consolidated net profit down 18% YoY
- Execution headwinds: industrial segment growth slowed to 2% YoY; announced data center order delayed on the customer side, affecting near-term recognition
- Mitigation is articulated but contingent: targeted price hikes, engineering for power density/value, cost control, and volume leverage; margin recovery said to depend on inflation stabilizing
- Arka Fincap in investment phase suppressing near-term earnings (PBT below LY and QoQ) with 12–18 month payback guidance

**BOS (brokers' opinion): 8** (previous 7)
- Broker upgrades to Buy with a 20% upside (TP Rs 1,919 vs CMP Rs 1,593) using an SOTP anchored to FY28E (incl. 40x on standalone), indicating high-conviction valuation framing
- Specific, dated capacity catalyst: Rs21bn capex with first line operational next financial year and full scale-up by FY28–FY29
- Named partnership/product catalysts: DEUTZ global distribution agreement (1.6L platform) and Optiprime range to drive international/product-led growth
- Demonstrated traction in catalysts: distribution up 29% YoY and international sales up 50% YoY in Q2FY27 supporting the ramp thesis
- Clear strategic targets that act as triggers: $2bn revenue and 30% international mix by FY30; HHP node expansion and cost pass-through via targeted price hikes

**BRS (brokers' risks): 7** (previous 7)
- Most material broker-flagged risk: execution on the large Rs21bn phased capex program (timeline to FY28–FY29) that underpins the earnings/valuation case
- Profitability under pressure now: Q2FY27 EBITDA down YoY with margin compression to 14.8%, making recovery contingent on price realization and operating leverage
- Leverage/financing sensitivity highlighted: consolidated debt projected around Rs31,238mn in FY27E/FY28E and cash flows sensitive to working-capital swings
- Scale-up/market-risk elements: international expansion and commercialization of new defence & aerospace subsidiary may underdeliver vs. assumptions
- No governance/legal flags; standalone net cash (Rs3.1bn) and AA+ ratings, plus improving NBFC asset quality (Net NPA 0.5%), suggesting risks are operational, not structural

**NPS (news positives): 8** (previous 9)
- Strategic co-operation agreement with DEUTZ focused on a 1.6-litre engine platform (2026-09-02) — a credible, core-business partnership that can drive product development/manufacturing/market expansion
- TPG’s Rise Funds to invest INR 5.25 billion (with a potential additional INR 2.75 billion) in Arka Fincap, an NBFC promoted by KOEL (2026-11-09/11-07), signaling strong external validation and potential value creation for KOEL as promoter
- Spares supply contract to RCF Kapurthala for ‘B Check kits’ for 500 KVA Kirloskar engines (2026-11-27) evidences ongoing demand from a named institutional customer, albeit likely modest in size
- Duplicate coverage of the DEUTZ tie-up and Arka investment reflects the same underlying events; the DEUTZ partnership is the most directly material positive for KOEL’s core operations

**NNS (news negatives): 8** (previous 8)
- Show-cause tax demand notice received for INR 90.7 million (2026-09-28) — a company-specific negative development reported in the window
- It is a notice, not a concluded penalty/raid or formal enforcement with operational consequence; no SEBI/CBI/ED action cited — therefore no auto-cap trigger
- Magnitude appears modest versus reported Q2 revenue from operations of INR 22,840.4 million (2026-11-04), indicating bounded financial impact if crystallized
- No other company-specific negative items identified in the window; tax notice is a single, non-recurring issue

## 6. Broker reports (S3 `aiBrokerReport_output/KIRLOSENG/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**IDBI Capital, 2026-11-06** (Q2FY27): Buy; TP 1919 (previous None); CMP 1593  [`Main_KIRLOSENG_Q2FY27_453b8f21100b5071aba20a64.json`]

Thesis: KOEL delivered top-line growth while standalone profitability was subdued, driven by raw-material inflation that pressured margins even as the business expanded its distribution and international mix. Management has been executing targeted price hikes and channel expansion, and the company is investing in higher-kVA HHP capacity and new subsidiaries to broaden addressable markets. The firm is also pursuing international scale and strategic partnerships while committing large capex to expand capacity; the research house upgrades to Buy and prices the stock using an SOTP framework anchored to FY28 earnings multiples. The investment case therefore rests on successful cost pass-through, capex execution and international ramp-up as the primary drivers of earnings recovery.

Catalysts: Successful pass-through of input cost inflation through targeted price hikes; Revenue ramp from distribution and international businesses; Commissioning and ramp-up of phased capex lines on schedule; Commercial traction from the DEUTZ strategic partnership and Optiprime product range; Progress on the company’s long-term revenue target and HHP node expansion

Risks: Raw material price inflation from geopolitical pressures that compresses margins if not fully passed to customers; Near-term macro headwinds that could weaken demand across end markets; Execution risk on the committed capex programme and phased expansion; International expansion targets may not materialise, reducing anticipated revenue diversification; Commercialisation risk for the new defence and aerospace subsidiary

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 2800

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/KIRLOSENG/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-03 [Equity and Preference Share Allotment to TPG via Arka Fincap; +0.7/-0.1]: Kirloskar Oil Engines Ltd announced that Arka Fincap allotted equity shares and preference shares to TPG for a total consideration of 5.25 billion rupees. This transaction indicates a significant capital infusion involving a private equity investor, which could support the company's growth initiatives or financial restructuring.
- 2026-12-03 [SEBI Exemption Order Regarding Kirloskar Oil Engines Ltd; +0.2/-0.3]: India's Securities and Exchange Board (SEBI) issued an exemption order related to Kirloskar Oil Engines Ltd. The order pertains specifically to regulatory or compliance matters involving the company, indicating a formal decision or relief granted by SEBI. The exact nature of the exemption is not detailed in the summary, but it reflects regulatory engagement with the company.
- 2026-11-27 [Kirloskar Engine Spares Supply Contract; +0.8/-0.1]: Kirloskar Oil Engines Ltd has secured a contract for the supply of 'B Check kits' for its 500KVA Kirloskar Engines (CPCB-II, models DVO.9019, DVO.9021, DVO.9027). This contract is with RCF Kapurthala, under a rate contract dated August 20, 2024, indicating ongoing business and demand for its products and spares.
- 2026-11-16 [Exhaust Temperature Sensor Supply Contract; +0.1/-0.0]: Kirloskar Oil Engines Limited (KOEL) has awarded a contract for the supply of a specific exhaust temperature sensor (K-thermocouple, with Omega make socket-OSTW-K-F, adjustable fitting: M14x1.5) manufactured by Radix. The contract specifies the KOEL part number DVO.861.14.0.PR.
- 2026-11-09 [TPG Investment in Kirloskar-backed Arka Fincap; +0.9/-0.0]: TPG's The Rise Funds has committed an initial investment of INR 5.25 billion (525 crore) in Arka Fincap, a non-banking financial company (NBFC) promoted by Kirloskar Oil Engines Limited. A potential additional INR 2.75 billion (275 crore) investment is contingent on achieving specific business milestones and regulatory approvals. This strategic funding aims to accelerate Arka Fincap's growth, supp
- 2026-11-07 [Kirloskar Group's NBFC Arka Secures Significant Investment; +0.7/-0.0]: Arka Fincap Ltd, an NBFC promoted by the Kirloskar Group (of which Kirloskar Oil Engines Ltd (KOEL) is a flagship company), has secured an initial investment of Rs.525 crore from TPG's Rise Funds, with a potential for an additional Rs.275 crore. This investment aims to fuel Arka's growth, expand its geographical reach, and enhance its technology and risk management capabilities in the secured reta
- 2026-11-04 [Q2 Financial Results; +0.0/-0.0]: Kirloskar Oil Engines Ltd reported its Q2 consolidated financial results. The company's Q2 consolidated net profit was INR 1,314.7 million, and its Q2 consolidated revenue from operations reached INR 22,840.4 million.
- 2026-09-28 [Tax Demand Notice Received; +0.0/-0.9]: Kirloskar Oil Engines Ltd. has received a show cause notice regarding a total tax demand amounting to 90.7 million rupees. This indicates a potential financial liability or regulatory scrutiny concerning past tax assessments.

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

Kirloskar Oil Engines has bought a genuine structural growth option with its 192 MW hyperscale data centre order, and the market paid for it in a quarter where earnings went backwards. Standalone revenue rose 16% YoY to Rs 1,461 cr and consolidated 13% to about Rs 2,000 cr - power generation up 18%, industrial 19%, distribution and aftermarket 20% - but standalone EBITDA margin fell to 11.2% from 13.5% and consolidated PAT dropped 17% to Rs 111 cr, with B2B PBIT -18%, B2C -7% and Financial Services PBT -31%. The forward book carries the case: the HyperNext order brings 5-6 years of O&M income, alongside a landmark oil and gas order for gas gensets up to 500 kVA, marine up 125%, railways up 62% and share gains in sub-750 kVA, all funded off borrowings of Rs 77 cr, net cash of Rs 485 cr and an upgrade to AA; capex of Rs 700 cr in FY25 and Rs 1,400 cr in FY26 backs the capacity, and a co-operation agreement with DEUTZ on a 1.6-litre engine platform followed on 2 September. Against that, exports fell 11% on Middle East logistics bottlenecks management expects to clear only in 3-6 months, with price pass-through lagging cost inflation. The sole broker report in the quarter holds a buy with a Rs 2,800 target against a Rs 2,162 price, valuing the core at 35x two-year forward EPS, while flagging HyperNext execution risk and cutting FY27/FY28/FY29 estimates 7%/4%/2%; Axis Capital downgraded to add from buy on 30 June purely on valuation - forward PE near 62 against an industry 34 - and the shares fell 3.6%. Shares hit the 20% upper circuit on the June win, yet the stock is down 34% over twelve months, 13.9% YTD and flat over three months, and still trades at 57.8x against a 30.2 median and 45.4x forward. Hold - the data centre entry is real but unrecognised while the multiple already assumes it; move to add when standalone EBITDA margin recovers toward 13.5% and HyperNext revenue actually lands.

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Order inflow and book** (`order_inflow_book`, shared; infra / capital_goods): as for heavy_electrical. row in B:   (Q2 FY27, not_disclosed)
- **Power-gen / infra share of revenue** (`power_infra_share`, shared; infra / capital_goods): end-market share. row in B: 48% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; infra / capital_goods): vs guidance. row in B: 11.0% % (Q2 FY27, ok)
- **DC share of power-gen orders** (`dc_share_powergen_orders`, shared; ai_dc / power_backup): DC orders / share of the power-gen segment; HHP gensets. row in B:   (Q2 FY27, not_disclosed)
- **Power-gen segment growth** (`powergen_segment_growth`, shared; ai_dc / power_backup): segment revenue YoY. row in B: 17% % (Q2 FY27, ok)
- **EBITDA margin** (`ebitda_margin`, shared; ai_dc / power_backup): vs guidance. row in B: 11.0% % (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

