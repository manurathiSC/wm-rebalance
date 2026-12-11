# NETWEB: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Netweb Technologies India Ltd**. Built 2026-12-11 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NETWEB/`.

- **ai_dc** (SCNM_0027): held, start weight 6.89%; sub-sector **compute_it** (from universe.csv)
- **ai_dc candidate status: held.** HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/NETWEB.yaml`)

Profile status: **approved** (approved 2026-12-10); valuation section status: **proposed**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: NETWEB
status: approved
approved_on: 2026-12-10
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/profiles/packs/NETWEB.txt", kind: input_pack, period: "Q2 FY27", doc_date: 2026-12-10}
  - {path: "cycles/2026Q4/stocks/NETWEB/screener/Q2FY27/ppt_Oct_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (results quarter ended 30 Sep 2026)", doc_date: 2026-10-24}
  - {path: "cycles/2026Q4/stocks/NETWEB/concall/Q2FY27/OverallSummary_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.txt", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/NETWEB/concall/Q2FY27/Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json", kind: concall_summary, period: "Q2 FY27 / H1 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/NETWEB/concall/Q2FY27/Neg_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-29}
  - {path: "cycles/2026Q4/stocks/NETWEB/concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json", kind: concall_summary, period: "Q2 FY27 / FY27 outlook", doc_date: 2026-10-29}
business_type: compute_systems_integration
template_fit: fits
template_fit_reason: "Designs and manufactures high-end computing systems in India: AI systems (GPU), HPC/supercomputing, private cloud and HCI, storage. All revenue lines are systems or their deployment. Software services, spares and others are about 5% of H1 FY27 revenue (d)."
template_fit_source: "deck p.6, p.10 (H1 revenue breakdown), p.5; concall Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (AI-led demand bullet)"
segments:
  - {name: "AI Systems (GPU-based AI systems, OEM partnership with NVIDIA and AMD)", what_it_does: "AI systems built on latest GPU architectures, designed and manufactured in India", share: "58.4% of Q2 FY27 revenue (Rs 7,731 Mn of Rs 13,233 Mn); 59.9% of H1 FY27 revenue (Rs 12,836 Mn of Rs 21,430 Mn)", base: "Q2 FY27 and H1 FY27 revenue from operations", source: "deck p.5, p.10 (d for 7,731 / 13,233 = 58.4%; 12,836 / 21,430 = 59.9%)"}
  - {name: "High-performance computing (supercomputing) systems", what_it_does: "Purpose-built HPC systems and clusters; National Supercomputing Mission 2.0 is a key demand driver", share: "Rs 2,482 Mn in Q2 FY27; H1 FY27 share 17.4% or 17.7% (label-to-number mapping on deck p.10 not recoverable from the extracted text)", base: "Q2 FY27 revenue; H1 FY27 revenue", source: "deck p.5 (Q2 amount); deck p.10 (H1 shares); concall Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (NSM 2.0 bullet)"}
  - {name: "Private cloud and hyperconverged infrastructure (HCI) (Tyrone Skylus)", what_it_does: "Indigenous private cloud and HCI stack as an alternative to public cloud, for sovereignty and localisation needs", share: "Rs 2,448 Mn in Q2 FY27; H1 FY27 share 17.4% or 17.7% (see HPC line on mapping)", base: "Q2 FY27 revenue; H1 FY27 revenue", source: "deck p.5 (Q2 amount); deck p.10 (H1 shares); deck p.14 (strategy)"}
  - {name: "Data centre servers, HPS (high-performance storage) solutions, software services, spares and others", what_it_does: "Storage solutions (unified, parallel file system), data centre servers, software and services", share: "about 5.0% of H1 FY27 revenue (d) 100 - 59.9 - 17.4 - 17.7", base: "H1 FY27 revenue", source: "deck p.10 (d)"}
  - {name: "Taiwan subsidiary (wholly owned R&D entity, new)", what_it_does: "R&D centre in Taiwan to access local engineering talent and deepen hardware design", share: "not_in_this_document", base: "n/a", source: "concall: Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Future Growth Optionality bullet); Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Taiwan subsidiary bullet)"}
  - {name: "Vera Rubin systems (product in development)", what_it_does: "New GPU system generation; design under way; first system expected to be installed at the facility soon", share: "not_in_this_document", base: "n/a", source: "concall: Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Future Growth Optionality bullet); Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Vera Rubin bullet)"}
  - {name: "Physical AI and quantum computing (R&D)", what_it_does: "Early-stage R&D: quantum simulators and emulators on classical HPC; physical AI stack. Management declined to give monetisation timing or size", share: "not_in_this_document", base: "n/a", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (physical AI bullet; last bullet)"}
  - {name: "Banking and BFSI vertical (new customers SBI and IDFC First Bank)", what_it_does: "Expansion into banking as a long-term vertical, driven by data localisation needs", share: "not_in_this_document", base: "n/a", source: "concall: Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Customer Diversification bullet); Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (BFSI bullet)"}
company_leads_with:
  - {fact: "Q2 FY27 revenue from operations Rs 13,233 Mn, up 335.7% YoY and 61.4% QoQ; H1 FY27 Rs 21,430 Mn, up 254.2% YoY", period: "Q2 FY27; H1 FY27", base: "not labelled in deck p.7 and p.11", source: "deck p.5, p.7, p.11"}
  - {fact: "AI Systems Rs 7,731 Mn, 58.4% of Q2 revenue, up 1,068.1% YoY", period: "Q2 FY27", base: "revenue from operations", source: "deck p.5"}
  - {fact: "Order book Rs 26,290 Mn plus L1 Rs 6,525 Mn; pipeline Rs 1,11,518 Mn", period: "30 Sep 2026", base: "company-reported visibility", source: "deck p.5, p.15"}
  - {fact: "First capital raise since listing: QIP net proceeds Rs 12,000 Mn; Rs 7,744 Mn utilised and Rs 4,256 Mn unutilised at 30 Sep 2026", period: "30 Sep 2026", base: "QIP use of proceeds", source: "deck p.5, p.21"}
  - {fact: "Q2 FY27 operating EBITDA Rs 1,973 Mn at 14.9% margin; PAT Rs 1,367 Mn at 10.2% margin", period: "Q2 FY27", base: "not labelled", source: "deck p.5, p.7, p.11"}
  - {fact: "H1 FY27 PAT Rs 2,220 Mn, already above FY26 PAT of Rs 2,058 Mn", period: "H1 FY27 vs FY26", base: "not labelled", source: "deck p.5, p.11"}
  - {fact: "Management reaffirmed FY27 revenue target of Rs 4,000 cr and a 30 to 40% CAGR ambition for 2 to 3 years", period: "FY27; next 2 to 3 years", base: "company revenue", source: "concall: OverallSummary_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.txt; Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (full-year target and CAGR bullets)"}
  - {fact: "Cash conversion cycle 94 days at Sep 2026, up from 84 at Mar 2026, from inventory built for the order book", period: "Sep 2026 vs Mar 2026", base: "not labelled", source: "deck p.20; concall: Neg_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Working Capital bullet)"}
kpis:
  - {id: revenue_from_operations, name_in_document: "Revenue from operations", unit: "Rs Mn", disclosed: yes, where: "deck p.7, p.11", kind: own, latest: {value: 13233, period: "Q2 FY27", base: "not labelled", source: "deck p.11"}}
  - {id: op_ebitda_margin, name_in_document: "Operating EBITDA margin", unit: "%", disclosed: yes, where: "deck p.7, p.11", kind: own, latest: {value: 14.9, period: "Q2 FY27 (H1 FY27: 15.1%)", base: "not labelled", source: "deck p.11"}}
  - {id: pat, name_in_document: "Profit after tax", unit: "Rs Mn", disclosed: yes, where: "deck p.7, p.11", kind: own, latest: {value: 1367, period: "Q2 FY27 (H1 FY27: 2,220)", base: "not labelled", source: "deck p.11"}}
  - {id: pat_margin, name_in_document: "PAT margin", unit: "%", disclosed: yes, where: "deck p.7, p.11", kind: own, latest: {value: 10.2, period: "Q2 FY27 (H1 FY27: 10.3%)", base: "on total income", source: "deck p.11 (footnote 3)"}}
  - {id: ai_systems_revenue, name_in_document: "AI Systems revenue", unit: "Rs Mn", disclosed: yes, where: "deck p.5, p.10", kind: own, latest: {value: 7731, period: "Q2 FY27 (H1 FY27: 12,836)", base: "revenue from operations", source: "deck p.5; H1 amount deck p.10"}}
  - {id: order_book, name_in_document: "Order book", unit: "Rs Mn", disclosed: yes, where: "deck p.5, p.15", kind: own, latest: {value: 26290, period: "30 Sep 2026", base: "company-defined", source: "deck p.15"}}
  - {id: l1_position, name_in_document: "L1 position", unit: "Rs Mn", disclosed: yes, where: "deck p.5, p.15", kind: own, latest: {value: 6525, period: "30 Sep 2026", base: "company-defined", source: "deck p.15"}}
  - {id: pipeline, name_in_document: "Pipeline", unit: "Rs Mn", disclosed: yes, where: "deck p.5, p.15", kind: own, latest: {value: 111518, period: "30 Sep 2026", base: "company-defined", source: "deck p.15"}}
  - {id: net_cash_debt, name_in_document: "Net debt (negative = net cash)", unit: "Rs Mn", disclosed: yes, where: "deck p.12 (definition footnote 5)", kind: own, latest: {value: -136, period: "30 Sep 2026", base: "not labelled", source: "deck p.12; (d) borrowings 3,213 + leases 115 - free cash 3,464 = -136"}}
  - {id: total_borrowings, name_in_document: "Total borrowings", unit: "Rs Mn", disclosed: yes, where: "deck p.12", kind: own, latest: {value: 3213, period: "30 Sep 2026 (Mar 2026: 2,717)", base: "not labelled", source: "deck p.12"}}
  - {id: cash_conversion_cycle, name_in_document: "Cash conversion cycle (days)", unit: "days", disclosed: yes, where: "deck p.12, p.20", kind: own, latest: {value: 94, period: "Sep 2026 (Mar 2026: 84)", base: "not labelled", source: "deck p.20; (d) receivable 62 + inventory 117 - payable 85 = 94"}}
  - {id: inventory_days, name_in_document: "Inventory days", unit: "days", disclosed: yes, where: "deck p.20", kind: own, latest: {value: 117, period: "Sep 2026 (Mar 2026: 86)", base: "not labelled", source: "deck p.20"}}
  - {id: top10_customer_share, name_in_document: "Customer concentration, top 10", unit: "% of revenue from operations", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 85.2, period: "H1 FY27 (FY26: 76.4%)", base: "revenue from operations, excludes other operating revenue", source: "deck p.13"}}
  - {id: top5_customer_share, name_in_document: "Customer concentration, top 5", unit: "% of revenue from operations", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 76.5, period: "H1 FY27 (FY26: 62.2%)", base: "revenue from operations, excludes other operating revenue", source: "deck p.13"}}
  - {id: repeat_customer_revenue, name_in_document: "Revenue from repeat customers", unit: "%", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 94.4, period: "H1 FY27 (FY26: 75.6%)", base: "revenue from operations", source: "deck p.13"}}
  - {id: new_customers_onboarded, name_in_document: "New customers onboarded", unit: "count", disclosed: yes, where: "deck p.13", kind: own, latest: {value: 49, period: "H1 FY27 (FY24 171, FY25 147, FY26 131)", base: "not labelled", source: "deck p.13; (d) 171 + 147 + 131 + 49 = 498"}}
  - {id: roce_annualised, name_in_document: "ROCE (annualised)", unit: "%", disclosed: yes, where: "deck p.6, p.12", kind: own, latest: {value: 38.6, period: "Sep 2026 (annualised)", base: "company-defined", source: "deck p.6, p.12 (footnote 10)"}}
  - {id: roe_annualised, name_in_document: "ROE (annualised)", unit: "%", disclosed: yes, where: "deck p.6, p.12", kind: own, latest: {value: 31.4, period: "Sep 2026 (annualised)", base: "company-defined", source: "deck p.6, p.12 (footnote 9)"}}
guidance:
  - {item: "FY27 revenue", status: given, value: "Rs 4,000 cr for FY27, reaffirmed; H2 to be judged on order book, not quarter-on-quarter; (d) H1 Rs 2,143 cr, so H2 needs about Rs 1,857 cr (below H1)", source: "concall: Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Long-Term Revenue Guidance bullet); Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (full-year target bullet); deck p.11 (H1 revenue)"}
  - {item: "Growth ambition", status: given, value: "30% to 40% CAGR over the next 2 to 3 years (management ambition)", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (CAGR bullet); Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Long-Term Revenue Guidance bullet)"}
  - {item: "Working capital cycle", status: given, value: "cash conversion cycle expected in 90 to 110 day range", source: "concall: Neg_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Working Capital bullet); Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (working capital bullet)"}
  - {item: "Pipeline conversion", status: given, value: "about 60%, gradual; pipeline above Rs 10,000 cr replenishing", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (pipeline conversion bullet); Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (pipeline conversion ratio)"}
  - {item: "Vera Rubin commercial sales", status: given, value: "to begin in January (year not stated)", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Vera Rubin bullet); Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Future Growth Optionality bullet)"}
  - {item: "National Supercomputing Mission 2.0", status: given, value: "aim to capture potentially more than half of the programme outlay over five years (management aim)", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (NSM 2.0 bullet)"}
  - {item: "C-DAC India AI GPU empanelment RFP", status: given, value: "expected to add pipeline; opportunity could extend beyond the initial 10,000 GPU target (management view)", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (C-DAC bullet)"}
  - {item: "Server roadmap", status: given, value: "supports business and new products for the next 2 to 3 years", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (server roadmap bullet)"}
  - {item: "Physical AI and quantum monetisation", status: none_stated_by_company, value: "management declined to give monetisation timing or size", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (physical AI bullet)"}
  - {item: "Capex plan", status: not_in_this_document, value: null, source: "deck (pp.1-22) and concall files read; neither gives a capex figure"}
  - {item: "Dividend", status: not_in_this_document, value: null, source: "deck (pp.1-22) and concall files read"}
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [pe_on_5y_avg_eps, order_book_cover]
  cross_check: [ev_ebitda_ttm, receivable_days, roce]
  not_used: ["pb (asset-light, book value is not the earning base)", "ev_ebitda_ttm alone (net cash and working capital swing it)"]
  reason: "GPU and HPC systems maker with lumpy orders and heavy working capital; earnings read against the 5-year average with the order book, which matters more because the 5-year base is short and low."
  follows: "ai_dc/compute_it note section 4 (default kept)"
  needs_input:
    - "order_book_cover: order book Rs 26,290 Mn and L1 Rs 6,525 Mn at 30-Sep-26 (deck p.15) are in valuation_inputs, metric not yet computed by code"
    - "receivable_days: not in valuation_inputs, not computed by code"
    - "roce: not in valuation_inputs, not computed by code"
    - "post-QIP net cash at 30-Sep-26 (deck p.12) vs FY-end net debt used by code"
    - "pe_on_5y_avg_eps is very wide for this stock and weak as an anchor; manager to confirm it stays primary (LTM vs 5-year average EPS is the alternative read)"
valuation_inputs:
  - {fact: "H1 FY27 revenue Rs 21,430 Mn; operating EBITDA Rs 3,230 Mn; PAT Rs 2,220 Mn; FY26 revenue Rs 21,836 Mn, PAT Rs 2,058 Mn", base: "not labelled", period: "H1 FY27; FY26", source: "deck p.11"}
  - {fact: "Equity share capital Rs 119 Mn and other equity Rs 20,923 Mn; net worth Rs 21,041 Mn at 30 Sep 2026 (d) 119 + 20,923 = 21,042, rounding", balance_sheet_date: "30 Sep 2026 (post-QIP)", base: "not labelled", source: "deck p.12"}
  - {fact: "Net debt (net cash) Rs -136 Mn: borrowings Rs 3,213 Mn, lease liabilities Rs 115 Mn, free cash Rs 3,464 Mn (d) 3,213 + 115 - 3,464 = -136", balance_sheet_date: "30 Sep 2026 (post-QIP)", base: "not labelled", source: "deck p.12"}
  - {fact: "Diluted EPS (annualised) Rs 23.54 for Q2 FY27; Rs 38.60 for H1 FY27 (annualised per deck footnote)", base: "not labelled", period: "Q2 FY27; H1 FY27", source: "deck p.11"}
  - {fact: "Share count and market price: not in this pack", source: "deck and concall files read; neither gives share count or price"}
  - {fact: "QIP: Rs 12,000 Mn net proceeds (first raise since listing in July 2023); working capital Rs 9,705 Mn, GCP Rs 1,995 Mn, issue expenses Rs 300 Mn (d) totals Rs 12,000 Mn", balance_sheet_date: "30 Sep 2026 use of proceeds", source: "deck p.5, p.21"}
  - {fact: "Order book Rs 26,290 Mn and L1 Rs 6,525 Mn at 30 Sep 2026; pipeline Rs 1,11,518 Mn", source: "deck p.15"}
break_signals:
  - {signal: "Cash conversion cycle 94 days (Sep 2026) vs 84 (Mar 2026) and 73 (Mar 2025); management expects 90 to 110 days", source: "deck p.20; concall: Neg_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Working Capital bullet)"}
  - {signal: "Inventory days 117 at Sep 2026 vs 86 at Mar 2026; receivable days fell to 62", source: "deck p.20"}
  - {signal: "Customer concentration up: top 10 customers 85.2% of H1 FY27 revenue (FY26 76.4%); top 5 76.5% (FY26 62.2%)", source: "deck p.13"}
  - {signal: "AI Systems dependence: 58.4% of Q2 revenue and 59.9% of H1 revenue", source: "deck p.5, p.10"}
  - {signal: "Borrowings up to Rs 3,213 Mn from Rs 2,717 Mn at Mar 2026 while QIP cash is being used for working capital (Rs 7,667 Mn of Rs 9,705 Mn working capital allocation used)", source: "deck p.12, p.21"}
  - {signal: "FY27 target implies H2 revenue of about Rs 1,857 cr, below H1 Rs 2,143 cr (d) 4,000 - 2,143", source: "concall: Pos_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Long-Term Revenue Guidance bullet); deck p.11"}
  - {signal: "Pipeline conversion about 60%; order book growth depends on conversion of pipeline and L1", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (pipeline conversion bullet)"}
  - {signal: "New products and timing: Vera Rubin commercial sales targeted January; physical AI and quantum at early stage with no timing or size", source: "concall: Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json (Vera Rubin bullet; physical AI bullet)"}
web_facts: []
flags: []
```

## B. KPI values for NETWEB (`cycles/2026Q4/data/kpi/kpi_values.csv`, 48 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 1323 | 304 (Q2 FY26) | 820 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 197 | 45 (Q2 FY26) | 121 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 15 | 15 (Q2 FY26) | 15 (Q1 FY27) |  | % | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 13 | 1 (Q2 FY26) | 8 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 24 | 1 (Q2 FY26) | 12 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 4 | 3 (Q2 FY26) | 3 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 183 | 42 (Q2 FY26) | 114 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 137 | 31 (Q2 FY26) | 85 (Q1 FY27) |  | Rs cr | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 22.99 | 5.55 (Q2 FY26) | 14.98 (Q1 FY27) |  | Rs | standalone | quarterly.csv | 2026-12-09 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 63.89 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 282.223 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 1133.69 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 365.883 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 64.16 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing |  |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | not_found | stock_master.csv pledged_shareholding_pct_t |
| revenue_from_operations |  | Q2 FY27 | 13,233 | 3,037 (Q2 FY26; p.11) | 8,197 (Q1 FY27; p.11) |  | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | extract | ok | P&L summary table |
| op_ebitda_margin |  | Q2 FY27 | 14.9% | 15.0% (Q2 FY26; p.11) | 14.7% (Q1 FY27; p.11) |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | extract | ok | operating EBITDA margin; Operating EBITDA Margin row of P&L summary |
| pat |  | Q2 FY27 | 1,367 | 314 (Q2 FY26; p.11) | 853 (Q1 FY27; p.11) |  | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | extract | ok | P&L summary table |
| pat_margin |  | Q2 FY27 | 10.2% | 10.3% (Q2 FY26; p.11) | 10.3% (Q1 FY27; p.11) |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | extract | ok | on total income (annexure note 3); PAT Margin row of P&L summary |
| ai_systems_revenue |  | Q2 FY27 | 7,731 | not disclosed | not disclosed |  | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-24 | extract | ok | 58.4% of revenue from operations; Quarterly AI Systems revenue for Q2 FY26 and Q1 FY27 not printed (H1 and FY only) |
| order_book | yes | 30 Sep 2026 | 26,290 | not disclosed | not disclosed | not disclosed | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10-24 | extract | ok | SHARED; company-defined; 30 Sep 2025 and 30 Jun 2026 order book not printed; searched deck and concall |
| l1_position |  | 30 Sep 2026 | 6,525 | not disclosed | not disclosed | not disclosed | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10-24 | extract | ok | company-defined; Prior-period L1 not printed; searched deck and concall |
| pipeline |  | 30 Sep 2026 | 111,518 | not disclosed | not disclosed | not disclosed | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10-24 | extract | ok | company-defined; Prior-period pipeline not printed; searched deck and concall |
| net_cash_debt |  | 30 Sep 2026 | (136) | not disclosed | not disclosed | (1,244) (Mar’26; p.12) | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-24 | extract | ok | brackets = net cash (negative net debt); Only Mar'25, Mar'26, Sep'26 printed; Sep-25 and Jun-26 not printed; Net Debt row |
| total_borrowings |  | 30 Sep 2026 | 3,213 | not disclosed | not disclosed | 2,717 (Mar’26; p.12) | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-24 | extract | ok | Mar 2026: 2,717; Only Mar'25, Mar'26, Sep'26 printed; Sep-25 and Jun-26 not printed |
| cash_conversion_cycle |  | Sep 2026 | 94 | not disclosed | not disclosed | 84 (Mar’26; p.12) | days | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-24 | extract | ok | Mar 2026: 84; Only Mar'25, Mar'26, Sep'26 printed; Sep-25 and Jun-26 not printed |
| inventory_days |  | Sep 2026 | 117 | not disclosed | not disclosed | 86 (Mar’26; p.20) | days | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-24 | extract | ok | Mar 2026: 86; Only Mar'25, Mar'26, Sep'26 printed; Sep-25 and Jun-26 not printed |
| top10_customer_share |  | H1 FY27 | 85.2% | not disclosed |  | 76.4% (FY26; p.13) | % of revenue fro | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | ok | FY26: 76.4%; H1 line: H1 FY26 not printed; pq left empty |
| top5_customer_share |  | H1 FY27 | 76.5% | not disclosed |  | 62.2% (FY26; p.13) | % of revenue fro | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | ok | FY26: 62.2%; H1 line: H1 FY26 not printed; pq left empty |
| repeat_customer_revenue |  | H1 FY27 | 94.4% | not disclosed |  |  | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | ok | FY26: 75.6%; H1 line: H1 FY26 not printed; pq left empty |
| new_customers_onboarded |  | H1 FY27 | 49 | not disclosed |  | 131 (FY26; p.13) | count | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.13 | 2026-10-24 | extract | ok | concall Pos file says 449 new customers in first half; deck figure used; H1 line: H1 FY26 not printed; pq left empty; full-year count (FY26) |
| roce_annualised |  | Sep 2026 (annualised) | 38.6% | not disclosed | not disclosed | 37.5% (Mar' 26; p.12) | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-24 | extract | ok | company-defined; Only Mar'25, Mar'26, Sep'26 printed |
| roe_annualised |  | Sep 2026 (annualised) | 31.4% | not disclosed | not disclosed | 32.9% (Mar' 26; p.12) | % | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.12 | 2026-10-24 | extract | ok | company-defined; Only Mar'25, Mar'26, Sep'26 printed |
| ai_gpu_revenue | yes | Q2 FY27 | 7,731 | not disclosed | not disclosed |  | Rs Mn | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.5 | 2026-10-24 | extract | ok | AI Systems revenue; no GPU capacity figure printed; Quarterly AI Systems revenue for Q2 FY26 and Q1 FY27 not printed |
| gross_ebitda_margin | yes | Q2 FY27 | 14.9% | 15.0% (Q2 FY26; p.11) | 14.7% (Q1 FY27; p.11) |  | as printed | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.7 | 2026-10-24 | extract | ok | operating EBITDA margin; no gross margin printed; Same printed line as op_ebitda_margin (current 14.9% is the Operating EBITDA Margin, p7) |
| receivable_days_concentration | yes | Q2 FY27 | 62 | not disclosed | not disclosed | 86 (Mar’26; p.20) | days | not stated | screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-24 | extract | ok | receivable days at Sep 2026; top-5 share H1 FY27 76.5% is on K14; Only Mar'25, Mar'26, Sep'26 printed |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_fy27_revenue | INR4,000 crores | FY27 | concall/Q2FY27/OverallSummary_NETWEB_Q2FY27_6ae411a061c4c8ff | 2026-10-29 | ok | reaffirmed; H1 FY27 revenue 21,430 Mn (deck p.11) |
| guidance_growth_ambition | continues to target 30% to 40% CAGR over the next two to three years | next two to three years | concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.j | 2026-10-29 | ok |  |
| guidance_working_capital_cycle | 90 to 110 day range |  | concall/Q2FY27/Neg_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.js | 2026-10-29 | ok | cash conversion cycle; expected to stay elevated |
| guidance_pipeline_conversion | pipeline conversion to remain gradual at roughly 60% |  | concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.j | 2026-10-29 | ok |  |
| guidance_vera_rubin_commercial_sales | plans to begin commercial sales by January | by January | concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.j | 2026-10-29 | ok |  |
| guidance_national_supercomputing_mission_2_0 | aiming to capture potentially more than half of the program’s outlay over the five-year rollout | five-year rollout | concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.j | 2026-10-29 | ok |  |
| guidance_c_dac_india_ai_gpu_empanelment_rfp | the opportunity could extend beyond the initial 10,000 GPU target |  | concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.j | 2026-10-29 | ok |  |
| guidance_server_roadmap | the current server roadmap should support the business and new product introductions for the next 2 to 3 years | next 2 to 3 years | concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.j | 2026-10-29 | ok |  |
| guidance_physical_ai_and_quantum_monetisation | not given |  |  | 2026-10-29 | not_disclosed | company declined to give monetisation timing or size (Plan file) |
| guidance_capex_plan | not given |  |  | 2026-10-29 | not_disclosed | searched deck and concall |
| guidance_dividend | not given |  |  | 2026-10-29 | not_disclosed | searched deck and concall |

**Profile may be stale** (fetch agent, 2026-10-29): new 100% wholly owned Taiwan R&D subsidiary for hardware design; not in profile lines (source concall/Q2FY27/Plan_NETWEB_Q2FY27_6ae411a061c4c8ff4b31c1d8.json). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **PROPOSED**

**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**

- primary: ['pe_on_5y_avg_eps', 'order_book_cover']; cross-check: ['ev_ebitda_ttm', 'receivable_days', 'roce']; not used: ['pb (asset-light, book value is not the earning base)', 'ev_ebitda_ttm alone (net cash and working capital swing it)']
- reason: GPU and HPC systems maker with lumpy orders and heavy working capital; earnings read against the 5-year average with the order book, which matters more because the 5-year base is short and low.; follows: ai_dc/compute_it note section 4 (default kept); needs input: ['order_book_cover: order book Rs 26,290 Mn and L1 Rs 6,525 Mn at 30-Sep-26 (deck p.15) are in valuation_inputs, metric not yet computed by code', 'receivable_days: not in valuation_inputs, not computed by code', 'roce: not in valuation_inputs, not computed by code', 'post-QIP net cash at 30-Sep-26 (deck p.12) vs FY-end net debt used by code', 'pe_on_5y_avg_eps is very wide for this stock and weak as an anchor; manager to confirm it stays primary (LTM vs 5-year average EPS is the alternative read)']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 25132.6 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | -317.9 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 1133.69 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 513.0 | Rs cr | ok | TTM Dec 2025..Sep 2026 | stocks/NETWEB/quarterly.csv Operating Profit (screener.in, Rs cr) | 2026-09-30 |  |
| ev_cr | 24814.8 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| ev_ebitda_ttm | 48.37 | x | ok | TTM Dec 2025..Sep 2026 | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA Dec 2025..Sep 2026 |
| pe_ltm | 68.6904 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 254.03 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 16.6428 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 3.839 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 16.6428 (DB freeze 2026-12-04) |
| pb | 34.7473 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield | 0.07 | % | ok | screener | stocks/NETWEB/screener/page.html top ratios Dividend Yield | 2026-12-09 |  |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 25,133 cr; rank (trading universe) 327; GICS Technology Hardware, Storage & Peripherals; last results 2026-10-24.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 247 cr | 33 cr | 13.3 | 22 cr | 4.00 | 67.8 | 0.78 | 5 cr | -0 cr |
| 2023 | 445 cr | 66 cr | 14.9 | 47 cr | 9.07 | 68.0 | 0.38 | 27 cr | 14 cr |
| 2024 | 724 cr | 96 cr | 13.3 | 76 cr | 13.85 | 29.4 | 0.02 | 18 cr | -1 cr |
| 2025 | 1,149 cr | 148 cr | 12.9 | 114 cr | 20.04 | 23.9 | 0.02 | -13 cr | -39 cr |
| 2026 | 2,184 cr | 289 cr | 13.2 | 206 cr | 36.25 | 32.9 | 0.39 | 171 cr | 160 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 366 cr; 1y / 3y TTM NI CAGR 172.555 / ; quality comment: valid data
- Net cash Rs 318 cr at 31-Mar-26 (total debt 282 - cash 600, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,134 cr at 30-Sep-26; gross debt FY21 31, FY22 34, FY23 36, FY24 10, FY25 8, FY26 282. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 34.75; P/E 68.7; fwd P/E 1y / 2y 58.5 / 47.5
- Estimates: FY1 revenue growth 106.619; FY1 / FY2 EPS growth 13.022 / 39.281
- Price: close 4,227.70; change 1m / 3m / 6m / 1y 1.3% / -17.7% / -10.2% / 28.4%; distance from 52-week high -27.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 64.16% (-2.82 pp), MF 6.68% (1.21 pp), FII 9.47% (0.20 pp), pledged n/a%
- Street: 3 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 83.7004, STG 100, LTG 97.3254, value 12.0235, RS 1y 76.7188, momentum 36.2018; bottom-quintile: value [cutoff: 0.49325, got: 0.3724], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 88.1356 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0168 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.045 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 0 | 1 |
| promoter pledge, % of promoter holding | n/a | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | n/a | < 17.1442 (same) |
| MF holding, % | 6.6807 | >= 2.5 |
| default probability (SDP) | 0.036 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:    liq_perc_days [cutoff: 90, got: 88.1356, r: liq_perc_days],  . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan],   liq_perc_days [cutoff: 90, got: 88.1356, r: liq_perc_days], value_score [cutoff: 0.49325, got: 0.3724], .
Liquidity: avg Rs 595.2087 cr/day; % days 88.1356; one-mil % 0.0168; max 0.045.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NETWEB/quarterly.csv` <- https://www.screener.in/company/NETWEB/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 251.0 | 73.0 | 36.0 | 14.0 | 2.0 | 35.0 | 26.0 | 4.64 |
| Dec 2024 | 334.0 | 32.0 | 43.0 | 13.0 | 2.0 | 40.0 | 30.0 | 5.27 |
| Mar 2025 | 415.0 | 56.0 | 59.0 | 14.0 | 2.0 | 57.0 | 43.0 | 7.52 |
| Jun 2025 | 301.0 | 102.0 | 45.0 | 15.0 | 1.0 | 42.0 | 30.0 | 5.38 |
| Sep 2025 | 304.0 | 21.0 | 45.0 | 15.0 | 1.0 | 42.0 | 31.0 | 5.55 |
| Dec 2025 | 805.0 | 141.0 | 98.0 | 12.0 | 7.0 | 98.0 | 73.0 | 12.94 |
| Mar 2026 | 774.0 | 87.0 | 97.0 | 12.0 | 10.0 | 95.0 | 71.0 | 12.4 |
| Jun 2026 | 820.0 | 172.0 | 121.0 | 15.0 | 8.0 | 114.0 | 85.0 | 14.98 |
| Sep 2026 | 1323.0 | 336.0 | 197.0 | 15.0 | 13.0 | 183.0 | 137.0 | 22.99 |

## 3. Return since the last rebalance

- ai_dc: -2.4% (2026-09-17 -> 2026-12-03); vs benchmark -8.6 pp; contribution -0.17 pp; sub-sector -4.0 pp; stock-specific -4.5 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NETWEB/Q2FY27/`)

Call: 2026-10-29; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87357.pdf

**Summary**

Management described the quarter as a record performance, with revenue from operations of INR1,323 crores, operating EBITDA of INR197 crores, and PAT of INR137 crores, all rising by more than 330% year on year. The strongest demand came from AI systems, while HPC and private cloud also contributed meaningfully, and management linked the results to strong execution and operational discipline amid rising demand for high-performance computing and AI infrastructure. At the same time, it noted that visibility remains anchored in a substantial order pipeline, with an order book of INR2,629 crores and an additional INR653 crores in L1 positions, which could take the total to about INR3,100–3,200 crores. Cash remained healthy with zero net debt, though working capital was elevated at a 94-day cash conversion cycle because inventory is being built for the large order book. Management reaffirmed its FY27 revenue target of INR4,000 crores and said the second half should be judged through order-book visibility rather than simple quarter-to-quarter comparisons, while also reiterating its longer-term 30% to 40% CAGR ambition.

**Positives**

- **Record Financial Performance and Margin Expansion**: The company delivered record quarterly results in Q2 FY27, with revenue from operations reaching INR1,323 crores and profit after tax at INR137 crores, both the highest ever reported by the business. Revenue grew 335.7% year on year, operating EBITDA rose 334% to INR197 crores, and EBITDA margin held at 14.9%, showing that profitability scaled alongside growth. PAT margin remained strong at 10.2%, and H1 FY27 PAT of INR222 crores already exceeded full-year FY26 PAT, underscoring exceptional earnings momentum and operating leverage.
- **AI-Led Demand Strength and Broad-Based Business Growth**: AI systems remained the primary growth engine, contributing INR773 crores or 58.4% of revenue in the quarter and growing more than tenfold year on year. HPC and private cloud also contributed meaningfully, supporting a more diversified revenue mix and confirming that demand is not limited to a single product line. Management described AI-led demand as broad-based across government and private enterprises, with strong traction in India and an expanding set of use cases that continue to support the company’s growth trajectory.
- **Strong Order Visibility and Large Pipeline**: The company ended the period with a robust order book of INR2,629 crores and an additional L1 position of INR653 crores, providing clear near-term revenue visibility. Management also indicated that the pipeline remains very large at about INR11,152 crores, with conversion happening steadily over time and the order book still rising even after strong billing in the quarter. This combination of a healthy backlog, active funnel, and recurring opportunity flow supports confidence in sustained execution over the coming quarters.
- **Structural AI and High-Performance Computing Tailwinds**: Management highlighted an unusually favorable industry backdrop, including surging global AI compute demand, rising enterprise and cloud provider investment in GPU-intensive infrastructure, and India’s growing importance as a destination for high-end computing. The India AI mission and National Supercomputing Mission 2.0 were presented as important structural tailwinds that should accelerate indigenous AI development and demand for sovereign compute infrastructure. These trends create a supportive long-term environment for the company’s core offerings and strengthen its strategic relevance in the domestic market.
- **Competitive Positioning and End-to-End Technology Capability**: The company emphasized that its integrated design, engineering, in-house manufacturing, and end-to-end deployment capabilities position it well to capture demand for sovereign and indigenous compute solutions. Management said its solution-led approach, rather than simple hardware supply, helps customers achieve better token economics and supports adoption across segments. The company also pointed to its long operating history across supercomputing, private cloud/HCI, and AI as evidence of resilience, experience, and the ability to navigate technology cycles effectively.
- **Balance Sheet Strength and Financial Flexibility**: The company ended the quarter with zero net debt and net cash, supported by unutilized QIP proceeds, which materially improves financial flexibility. Management also noted improved receivable days and healthy debtors with no bad debt or collection stress, indicating that rapid growth has not created meaningful working-capital strain. This stronger liquidity position, combined with deliberate inventory deployment for future orders, leaves the company well placed to fund growth initiatives and execute on a larger order base.
- **Customer Diversification and New Account Wins**: The company continued to broaden its customer base, adding 449 new customers in the first half and nearly 500 over the last 3.5 years, with these additions contributing about 8% to 9% of the revenue book. Management also pointed to the addition of new banking customers, including SBI and IDFC First Bank, as evidence that the business is expanding into new, potentially meaningful verticals. This supports a healthier and more diversified demand profile over time.
- **Future Growth Optionality from New Products and Adjacent Opportunities**: The company is building optionality beyond its core business through work on Vera Rubin, physical AI, quantum computing, and a Taiwan-based wholly owned R&D center to deepen hardware design capabilities. Vera Rubin development is already underway, with commercial sales targeted to begin in January, while the Taiwan subsidiary should help accelerate product development by accessing local engineering talent. These initiatives strengthen the medium-term innovation pipeline and could open additional revenue streams as new technology cycles emerge.
- **Long-Term Revenue Guidance and Sustained Growth Outlook**: Management reiterated confidence in delivering INR4,000 crores of revenue in the current financial year and pointed to a long track record of meeting commitments. The company said it has grown from roughly INR400 crores at IPO to an expected INR4,000 crores today while sustaining a 30% to 40% CAGR-like growth profile, and it expects that trajectory to continue for the next two to three years. The company also cited a pipeline conversion ratio of around 60%, supporting confidence in continued expansion and durable growth visibility.

**Negatives**

- **Working Capital Deterioration and Prolonged Cash Conversion Cycle**: The company’s working capital efficiency has weakened, with the cash conversion cycle rising to 94 days in September from 84 days a year earlier. Management expects the cycle to remain elevated in the 90 to 110 day range, indicating that the unfavorable cash timing is likely to persist rather than normalize quickly. The increase was driven by intentional inventory build to support a large order book, which may protect fulfillment capacity but also ties up cash and keeps near-term liquidity efficiency under pressure.

**Plans / guidance**

- The India AI mission is expected to accelerate indigenous AI development, broaden access to advanced computing infrastructure, and strengthen sovereign AI capabilities in India.
- Global cloud providers, CSPs, data center operators, and enterprises are expected to continue expanding GPU-intensive infrastructure for AI training and inference, with India emerging as a key destination for this expansion.
- National Supercomputing Mission 2.0 and rising enterprise HPC adoption are expected to support a stronger domestic preference for indigenous design, manufacturing, and bespoke high-end computing solutions, with an active pipeline of approximately INR11,152 crores indicating demand visibility.
- Management remains confident in growth opportunities beyond the core business, including physical AI and quantum computing, and is building capabilities across the AI stack while continuing R&D on quantum simulators and emulators and engaging institutions, hubs, and startups.
- The Taiwan subsidiary will be a 100% wholly owned R&D entity with no partnership structure, created to access locally available engineering talent and strengthen hardware design and product development capabilities, and management views it as a strategic step toward designing and manufacturing advanced computing solutions in India.
- Management has begun design, schematics, and file creation for Vera Rubin, expects the first Vera Rubin system to be installed at the facility soon, and plans to begin commercial sales by January, while aiming to stay aligned with global launch timing.
- The company is focused on scaling the business, executing customer orders efficiently, and maintaining operating discipline and profitability while continuing to preserve EBITDA and PAT through disciplined margin management.
- The September cash conversion cycle was 94 days, and management expects the working capital cycle to remain in the 90 to 110 day range depending on quarterly growth, with inventory intentionally elevated to support execution.
- Management believes the current server roadmap should support the business and new product introductions for the next 2 to 3 years, while remaining flexible to adapt if architectural changes accelerate.
- Management reiterated a full-year revenue target of INR4,000 crores for the current financial year and said second-half performance should be assessed primarily through the order book rather than simple quarter-to-quarter comparisons.
- Management expects the company’s pipeline conversion to remain gradual at roughly 60%, with a pipeline of more than INR10,000 crores continuing to replenish and support confidence in sustained growth.
- The company continues to target 30% to 40% CAGR over the next two to three years and expects to sustain that growth trajectory, supported by current AI demand, ongoing technology innovation, and its differentiated position in the Indian AI ecosystem.
- Management expects to be well positioned for NSM 2.0, aiming to capture potentially more than half of the program’s outlay over the five-year rollout as the scheme emphasizes Indianization and local manufacturing.
- The C-DAC India AI empanelment RFP is expected to create additional pipeline as CSPs bid for GPU capacity at prevailing market rates, and management believes the opportunity could extend beyond the initial 10,000 GPU target.
- Management expects banking and BFSI to become an important long-term growth avenue, supported by data sovereignty and data localization needs in Indian financial services and reinforced by the appearance of SBI and IDFC First Bank as new customers.
- The company is investing in R&D for physical AI and quantum, but management said these opportunities remain at an early development stage and declined to provide monetization timing or size estimates.

**Delivered this quarter (executed actions)**

- Netweb filed the Q2 FY27 post-results earnings call transcript with BSE and NSE under Regulation 30 of the SEBI (LODR), completing the required disclosure process.
- Q2 FY27 was the company’s highest-ever quarter for revenue from operations and PAT, with revenue rising 335.7% year on year to INR1,323 crores, operating EBITDA increasing 334% year on year to INR197 crores with a 14.9% margin, and PAT rising 334.8% year on year to INR137 crores with a 10.2% margin.
- AI systems remained the primary growth driver, contributing INR773 crores or 58.4% of revenue from operations and growing 1,068.1% year on year, while HPC and private cloud contributed INR248 crores and INR245 crores, respectively.
- H1 FY27 PAT reached INR222 crores, exceeding full-year FY26 PAT of INR206 crores in just six months, and H1 FY27 revenue from operations reached INR2,143 crores, up 254.2% year on year, with operating EBITDA at INR323 crores.
- The company’s order book stood at INR2,629 crores as of September 30, 2026, with an additional L1 position of INR653 crores, and management also cited an active pipeline of approximately INR11,152 crores; the order book had increased to INR2,600 crores from INR2,500 crores in the prior quarter and could reach about INR3,100–3,200 crores including L1 opportunities.
- Netweb completed its first capital raise since listing in July 2023, raising INR1,200 crores, and as of September 2026 had utilized INR767 crores of QIP proceeds with about INR403 crores remaining unutilized, while also reporting a zero net debt position and net cash of INR14 crores.
- Cash conversion cycle was 94 days, receivable days improved to 62 days, inventory days remained elevated at 117 days, and management said the higher inventory was intentional to support execution of the order book and manage supply-chain lead times.
- The company added 449 new customers in the first half and nearly 500 customers over the last 3.5 years, with new customer additions contributing about 8% to 9% of the revenue book and supporting diversification beyond the top 5 and top 10 accounts.
- The Board approved a 100% wholly owned Taiwan subsidiary with no local partner to deepen R&D in IT hardware and access local design and hardware engineering resources, and work on Vera Rubin was already underway with schematic design and file creation in progress and the first system expected to be installed at the company’s facility soon.
- Management said the company has built engineering, system design, and solutioning capabilities over time to support cost-effective token generation, and highlighted integrated capabilities across compute, interconnected storage, and cloud stack layers as a competitive strength that has delivered strong results in supercomputing and private cloud.
- Employee benefit expenses increased due to annual salary increments, variable incentive payouts tied to quarterly growth, and a headcount rise of more than 120 employees versus the prior-year quarter.
- Management said the company’s long operating history spans more than 25 years in supercomputing, more than 10 years in private cloud and HCI, and 15 years in AI, and used that track record to reinforce the robustness of the business model and its ability to navigate technology cycles.
- The standard execution timeline for orders was stated to be 10 to 16 weeks, and management said the company has not experienced meaningful cash-flow blockage from working-capital needs, with receivable days improving and debtors remaining healthy.
- Management said the earlier India AI RFP capacity had already been utilized, and under the new process CSPs will bid for allocations and then place orders that the company will fulfill as received.
- SBI and IDFC First Bank were disclosed as customers for the first time, which management said supports the view that banking and BFSI can become a meaningful growth driver because of data sovereignty and localization requirements in India.
- Revenue and PAT increased about 4x year on year, and management said the company has expanded from about INR400 crores at IPO to roughly INR4,000 crores today while sustaining a 30% to 40% CAGR-style growth profile.
- Management said gross margin should not be judged quarter to quarter, while overhead costs do not rise proportionally on large deals, creating operating leverage and supporting operating EBITDA margins of around 14%.

**Previous quarter (Q1FY27) summary, for comparison**

Netweb said Q1 FY27 was a record quarter, with revenue from operations and profit reaching all-time highs as strong demand and disciplined execution drove broad-based growth across its core businesses. The AI segment was the main engine, contributing INR5,105.70 million and 62% of revenue, while HPC and private cloud also added meaningful traction, reinforcing management’s point that momentum is not dependent on a single end market. Visibility remained strong, supported by an order book of INR25,069.35 million, an L1 position of INR8,480.47 million and a pipeline of INR104,100 million, which management said together should support the business for about two years. At the same time, it emphasized margin discipline, saying profitability stayed within its long-standing 13% to 14% range even as turnover rose sharply, helped by pricing discipline, repeat customers and advance inventory planning amid supply tightness. Management also highlighted a positive debt closing position of INR1,999 million and said no major capex expansion is planned. Near term, it continues to guide to a 60% pipeline conversion ratio and expects revenue timing to remain difficult to forecast quarter by quarter.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.0** (previous 7.8 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Technology hardware — high-performance computing and AI systems

**MGS (management narrative): 8** (previous 9)
- Record Q2 FY27 delivery: revenue ₹1,323 cr (+335.7% YoY), operating EBITDA ₹197 cr (14.9% margin), PAT ₹137 cr (10.2% margin) — growth with maintained profitability
- Order book ₹2,629 cr plus L1 ₹653 cr, implying ~₹3,100–3,200 cr visibility; active pipeline ~₹11,152 cr with order book rising QoQ despite strong billing
- AI systems contributed ₹773 cr (58.4% of revenue), with HPC ₹248 cr and private cloud ₹245 cr — demand breadth beyond a single line
- H1 FY27 PAT ₹222 cr already above full-year FY26 PAT ₹206 cr; H1 revenue ₹2,143 cr (+254% YoY) evidencing momentum
- FY27 revenue target of ₹4,000 cr reiterated; pipeline conversion ratio around 60% and long-term 30%–40% CAGR ambition restated
- New customer wins and diversification: 449 new customers added in H1; SBI and IDFC First Bank disclosed as first-time customers
- Near-term product and capability expansion: Vera Rubin commercial sales targeted from January; 100% owned Taiwan R&D subsidiary approved to deepen hardware design

**RSS (risks from the call): 8** (previous 8)
- Working capital cycle stretched to 94 days vs 84 days YoY and expected to remain 90–110 days; inventory days at 117, driven by intentional build for execution
- Management frames the inventory build as deliberate to service a large order book and manage lead times — operational, not distress-driven
- Liquidity cushion: zero net debt, net cash ₹14 cr; QIP proceeds of ₹1,200 cr raised with ~₹403 cr unutilized as of September 2026
- Receivable days improved to 62 with healthy debtors and no bad-debt stress; management states no meaningful cash-flow blockage despite growth
- Execution cadence of 10–16 weeks and strong backlog (₹2,629 cr + L1 ₹653 cr) support visibility, containing the risk to working-capital timing rather than demand or governance

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for NETWEB in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 7)
- no broker score for NETWEB in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Record Q2 FY27 results: revenue Rs.1,323.3 crore (+61.5% QoQ), PAT Rs.136.7 crore (+60.6% QoQ), EBITDA Rs.197 crore with 14.9% margin — multiple articles (positive−negative margin ≥ +0.85) explicitly cite these company figures
- AI systems were the key driver, contributing 58.4% of Q2 revenue with 1,068% YoY growth, indicating strong company-specific demand in its core segment
- Order book of Rs.2,629 crore as of Sep 30, 2026, plus L1 of Rs.652.5 crore, provides revenue visibility — a concrete company datapoint
- Q1 FY27 was also strong: revenue Rs.819.6 crore and PAT Rs.85.32 crore; AI Systems made up 62.29% with 484.2% YoY growth, reinforcing momentum
- Complementary broker coverage (e.g., BofA Buy, TP Rs.5,000) and other positive items clear the +0.2 margin filter but the anchor positive is the quantified record quarterly performance

**NNS (news negatives): 8** (previous 7)
- Brokerage Equirus highlighted a need to tighten working capital and free cash flow generation on a consistent basis (margin filter ≤ −0.2), a company-specific operational weakness
- A negative-toned article (margin ≈ −0.8) cited valuation concerns (P/E 58–70x) and a slight NPM contraction to 10.3% (−9 bps YoY, −8 bps QoQ), alongside a 7% one-day/15% seven-day decline and ~38% drawdown from 52-week high
- Portions of the correction were attributed to a broader global AI/tech sell-off, making the negative partly sector-driven rather than entirely company-specific
- No reports of enforcement action, fraud, default, or other severe company-specific events in the window — negatives are moderate and bounded

## 6. Broker reports (S3 `aiBrokerReport_output/NETWEB/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): ICICI Securities: Buy TP 5360

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/NETWEB/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-18 [Strong Q2 FY27 Financial Performance & AI-driven Growth; +0.95/-0.0]: Netweb Technologies reported record Q2 FY27 results, with revenue surging 61.5% QoQ to Rs.1,323 crore, net profit increasing 60.6% QoQ to Rs.137 crore, and EBITDA growing 64.4% QoQ to Rs.197 crore. The EBITDA margin improved to 14.9%. The company's order book stood at Rs.2,629 crore. AI systems were the primary growth driver, contributing 58.4% of Q2 revenue with 1,068.1% YoY growth, alongside sig
- 2026-11-18 [Stock Performance & Positive Brokerage Outlook; +0.85/-0.0]: Netweb Technologies shares have seen a 42% surge from their 52-week low but remain 28% below their 52-week high, experiencing short-term pressure despite positive returns over six months and one year. Brokerages ICICI Securities and IIFL Capital have issued 'Buy' ratings with optimistic target prices of Rs.5,990 and Rs.5,700 respectively for September 2027. They project strong future growth, with 
- 2026-11-18 [Short-term Technical Stock Analysis; +0.1/-0.2]: The stock is currently trading around Rs.4,084.30 within an ascending channel pattern. However, it is positioned below key moving averages, indicating short-term weakness, and the Daily RSI reflects subdued momentum. Key support levels are identified at Rs.3,850 and Rs.3,700, with immediate resistance at Rs.4,420 (50 EMA) and Rs.4,500. A sustained move above these resistance levels is necessary to
- 2026-11-12 [Robust Q2 FY27 Financial Performance Driven by AI Demand; +0.9/-0.0]: Netweb Technologies reported a record Q2 FY27 with consolidated Profit After Tax (PAT) surging to Rs. 136.7 crore (from Rs. 31.4 crore YoY) and revenue climbing to Rs. 1,323.3 crore (from Rs. 303.7 crore YoY). The company's H1 FY27 PAT of Rs. 222 crore already surpassed its full-year FY26 profit of Rs. 205.8 crore. This strong performance is primarily attributed to robust demand for AI infrastruct
- 2026-11-12 [Volatile Stock Price Movement and Mixed Technical Outlook; +0.3/-0.3]: Netweb Technologies' share price has rebounded over 13% in four sessions, following a prolonged downtrend where it declined 16.92% in a month and 14.12% over three months. Despite the recent recovery, the stock's technical indicators show mixed signals. One analyst notes a rejection near the 20-day EMA and a weak bias below Rs. 4,220, suggesting a 'wait-and-watch' approach. Another analyst anticip
- 2026-11-11 [Netweb Technologies Stock Rebound Amidst Nvidia's Decline; +0.7/-0.1]: Netweb Technologies shares jumped nearly 8% on a day when global AI heavyweight Nvidia experienced a 5.5% crash due due to an investigation into its CEO. This rebound for Netweb followed a 13% decline in the previous month and 15% over three months, driven by value buying, strong Q2 FY27 earnings, a growing AI infrastructure business, and a substantial order pipeline. Despite the rally, the stock 
- 2026-11-11 [Record Q2 FY27 Financial Performance; +1.0/-0.0]: Netweb Technologies reported a record Q2 FY27, with consolidated profit after tax (PAT) more than quadrupling year-over-year to Rs. 136.7 crore and revenue more than quadrupling to Rs. 1,323.3 crore. The company also demonstrated strong sequential growth, with revenue up 61.5%, net profit up 60.6%, and EBITDA up 64.4%, accompanied by an improved EBITDA margin of 14.9%. First-half FY27 PAT of Rs. 2
- 2026-11-11 [Strong Growth Outlook and Positive Brokerage Confidence; +0.9/-0.0]: Brokerage firms maintain positive outlooks for Netweb Technologies, citing India's expanding AI infrastructure requirements, the company's technological capabilities, and a robust order book of Rs. 2,629 crore as of September 30, 2026. BofA Securities initiated coverage with a 'Buy' rating and a target price of Rs. 5,000 (34.5% upside), projecting a 40% revenue CAGR between FY26 and FY29. Equirus 
- 2026-11-11 [Focus on Working Capital and Free Cash Flow Management; +0.0/-0.6]: Despite the overall positive outlook, one brokerage, Equirus, highlighted a specific area for improvement, stating that Netweb Technologies needs to 'tighten its working capital and FCF generation on a consistent basis.' This indicates a need for operational efficiency in these areas.
- 2026-11-06 [Netweb Technologies Stock Price Correction and Valuation Concerns; +0.0/-0.8]: Netweb Technologies' share price has experienced a significant downturn, falling over 7% in a single day and 15% in seven days, now trading approximately 38% below its 52-week high. This correction is primarily attributed to a broader global sell-off in artificial intelligence and technology stocks, investor concerns regarding the company's high valuations (trading at a P/E multiple of 58-70 times
- 2026-11-06 [Robust Q2 FY27 Financial Performance and Positive Growth Outlook; +0.85/-0.0]: Despite recent stock price weakness, Netweb Technologies reported a record-breaking Q2 FY27. Consolidated profit after tax (PAT) surged to Rs. 136.7 crore, and revenue from operations jumped to Rs. 1,323.3 crore, marking substantial year-on-year growth. EBITDA also rose significantly to Rs. 197 crore, with a slight improvement in EBITDA margin. The company's H1 FY27 PAT of Rs. 222 crore has alread
- 2026-10-27 [Netweb Technologies' Exceptional Stock Growth and Positive Future Outlook; +0.85/-0.1]: Netweb Technologies has demonstrated exceptional stock performance, becoming a multibagger with a 780% increase since its July 2023 IPO. This growth is primarily attributed to strong Q2 2026 results, fueled by high demand for AI infrastructure, leading to exponential growth in sales, order book (Rs. 2,630 crore), and net profit. The company also boasts a significant order pipeline of Rs. 11,150 cr
- 2026-10-13 [Netweb Technologies Share Price Movement and Technical Analysis; +0.6/-0.2]: Netweb Technologies shares experienced a 5% fall on October 13 due to profit booking, despite significant gains of 50% over six months and 29% over the past year. The stock is 18% below its 52-week high but 61% above its 52-week low. Technical analysts Hitesh Tailor (Choice Broking) and Jigar S Patel (Anand Rathi) suggest a possible recovery. Tailor notes an intact long-term uptrend, support near 
- 2026-10-13 [Record Quarterly Financial Performance Driven by AI Systems; +0.95/-0.0]: Netweb Technologies reported record financial results for the quarter ended June 30, 2026 (Q1 FY27). Net profit more than doubled year-over-year to Rs. 85.32 crore, and revenue from operations also more than doubled to Rs. 819.6 crore. The AI Systems segment was the primary growth driver, contributing 62.29% of the total revenue (Rs. 5,105.70 million) and experiencing a significant 484.2% year-ove
- 2026-10-05 [Netweb Technologies Share Price Performance and Technical Outlook; +0.35/-0.35]: Netweb Technologies' share price surged 3.70% intraday, driven by positive market sentiment and high trading volume. The stock has delivered a strong 50.13% return year-to-date and an impressive 459.69% over three years, maintaining a long-term uptrend above its 200-day moving average. However, it has declined 11.07% over the past month, with its short-term structure remaining weak, trading below 

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **AI systems / GPU revenue** (`ai_gpu_revenue`, shared; ai_dc / compute_it): AI/HPC systems revenue; GPU capacity (E2E). row in B: 7,731 Rs Mn (Q2 FY27, ok)
- **Order book** (`order_book`, shared; ai_dc / compute_it): order book incl. government AI mission orders. row in B: 26,290 Rs Mn (30 Sep 2026, ok)
- **Gross / EBITDA margin** (`gross_ebitda_margin`, shared; ai_dc / compute_it): hardware pass-through lowers margins; track the trend. row in B: 14.9% as printed (Q2 FY27, ok)
- **Receivables and concentration** (`receivable_days_concentration`, shared; ai_dc / compute_it): debtor days; top-customer share. row in B: 62 days (Q2 FY27, ok)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

