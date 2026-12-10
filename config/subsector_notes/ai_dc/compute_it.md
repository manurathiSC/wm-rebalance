# AI & DC sub-sector note: compute_it (Compute, AI infrastructure, systems integration)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed). Scope and KPIs: `config/sectors/ai_dc.yaml` layers.compute_it.

Members: NETWEB (held), BBOX (held), LTTS, ESDS (lead), E2E.
- NETWEB: HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90). Show it on the card.
- BBOX: held (candidate_status.csv shows no Dec-26 fail). Added Sep-26 with no recorded reason; ai_dc.yaml overrides_to_resolve asks the manager to re-check and log it.
- E2E: BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442)

## 1. What it is and how it makes money
- Servers and AI systems makers (Netweb), data-centre systems integrators (Black Box), GPU clouds (E2E, ESDS) and engineering services (LTTS). Revenue is project and order based, thin margin on pass-through hardware, working-capital heavy.
- Example: Netweb's AI Systems revenue was Rs 7,731 Mn, 58.4% of Q2 FY27 revenue (deck p.5). Black Box DC share is 20% of Q2 FY27 revenue, guided to about 30% in FY27 (deck p.5; concall Pos).

## 2. The KPIs that matter
From ai_dc.yaml (compute_it.kpis):
1. AI systems / GPU revenue (E2E: GPU capacity), on H1 or trailing four quarters, not one quarter.
2. Order book, including government AI-mission orders. Black Box backlog USD 1,044 mn at Sep-26 (deck p.6).
3. Gross and EBITDA margin trend (hardware pass-through lowers it).
4. Receivable days and top-customer concentration (Netweb top 5 customers 76.5% of revenue, LEARN section 5.2).
5. For GPU clouds (proposed): depreciation life against EBITDA.

## 3. The cycle
- Drivers: IndiaAI mission GPU allocations; hyperscaler capex; GPU product cycles.
- Reading the phase: order book vs revenue billed; does the next large order arrive before the current one is billed out (LEARN section 5.2).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: compute_systems_integration. P/E against the 5-year average EPS and the order book; cross-check EV/EBITDA, ROCE, receivable days; not P/B, and not EV/EBITDA alone (net cash and working capital swing it).
- **Main method (proposed):** as the default, using H1 or TTM earnings. For GPU clouds (E2E, ESDS) use EV/EBITDA less depreciation, i.e. EBIT, because FY26 depreciation exceeded EBITDA at E2E (LEARN section 5.2) (proposed).
- **Cross-check:** EV/EBITDA; ROCE; receivable days; cash conversion.
- **Not used:** P/B; EV/EBITDA alone; one-quarter P/E.
- **Normal range:** current peer range (d), market cap 2-Dec-26: P/E LTM 35.65x-100.0x, n=5 (BBOX, E2E, LTTS, NETWEB, ESDS). EV/EBITDA TTM 24.69x-48.37x, n=3 (BBOX, LTTS, NETWEB). P/E on 5y average EPS 3.43x-574.12x, n=5, too wide to anchor on. Source `valuation_metrics.csv`. Historical range: no history yet.

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) order book and growth, (2) AI/DC revenue share on H1 or TTM, (3) margin trend, (4) cash conversion and receivable days.
- Valuation shown beside, never as a mark.
- Filters: liquidity (Netweb fails it), promoter pledge (E2E blocked), theme-fit tier, model eligibility.

## 6. Red flags and traps
- One large order making a quarter; revenue falling once it is billed out (LEARN section 5.2, ICICI Securities FY28E on Netweb).
- Customer concentration; receivables and inventory rising; borrowing funding working capital (Black Box CFO Rs 115 cr on EBITDA Rs 335 cr in H1, LEARN section 5.2).
- GPU depreciation life of 6 years against a faster technology cycle.
- Hiring ahead of revenue (Black Box about 1,000 hires, profile BBOX deck p.5).

## 7. Hypothesis template
"[Company]'s AI revenue is [x]% of sales, with the top 5 customers at [y]%. The price (~[z]% EPS growth for ten years) needs the next large order before the current one is billed out. It breaks if trailing revenue falls once [named order] completes, inventory rises, or borrowing funds working capital." (LEARN section 5.2)

## 8. Macro to watch
- IndiaAI mission GPU tenders and allocations (IndiaAI / MeitY announcements).
- NVIDIA data-centre revenue (NVIDIA quarterly results, read-across).
- Hyperscaler capex (MSFT, GOOGL, AMZN, META quarterly results).

## 9. What changed this quarter
Dec-26 is the setup quarter.
- Black Box: Q2 USD 55 mn US hyperscaler DC order; backlog USD 1,044 mn, +88% YoY (deck p.6). Stock +23.7% between 17-Sep and 3-Dec (LEARN section 6).
- Netweb: AI Systems 58.4% of Q2 revenue (deck p.5); fails the liquidity check (Dec-26 workbook).
