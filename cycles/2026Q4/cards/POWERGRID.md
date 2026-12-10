# Power Grid Corporation of India Limited (POWERGRID): infra HOLD

**Thesis (one line):** Regulated transmission anchor of the infra portfolio: earns an allowed return on a growing asset base (works in hand Rs 2.20 lakh cr), so the thesis lives on capitalisation converting capex into earning assets, continued TBCB wins and availability above the incentive level. Status: proposed (setup quarter; no register row).
**Quarter in one line:** Numbers up modestly and in line with the company's own trend (consolidated PAT Rs 3,866 cr, +8.4% YoY (d)), capex guidance raised to a Rs 37,000-40,000 cr range, but only 31-37% (d) of the FY27 capitalisation guide is done in H1, so it is back-ended into H2.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All seven hard checks pass (pack s.1). Liquidity: avg Rs 263.87 cr/day, 100% of days traded (pack s.1). Pledged % is `not_found` in the workbook (kpi `code_pledged_pct`); the pledge check itself passes. The workbook fail comment lists soft flags only, none a hard check: in_psu (PSU flag 0 = a PSU; Government of India holds 51.34%, pack s.1), quality_score (got 0.8592 vs cut-off 0.98185) and ltg_score (got 0.55131 vs cut-off 0.638753). No dedicated review needed. No override or HOLD-REVIEW banner in the pack.

### KPI marks (transmission; against the company's own guidance and trend)
Marks are G / A / R vs the company's own guidance and trend. Year-ago and last-quarter figures are screener.in `quarterly.csv` rows (consolidated, pulled 2026-12-09) unless stated.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| Capex and capitalisation (capex_capitalisation) | yes | A | Q2 FY27 capex Rs 9,099 cr; capitalisation Rs 4,023 cr | FY27 guide: capex Rs 37,000-40,000 cr, capitalisation Rs 25,000-30,000 cr. H1 capitalisation Rs 9,300 cr = 5,277 (Q1) + 4,023 (Q2) (d); that is 31.0-37.2% of the guide (d 9,300/30,000, 9,300/25,000); H2 needs Rs 15,700-20,700 cr (d). H1 capex Rs 16,864 cr = 42.2-45.6% of the capex guide (d) | row capex_capitalisation, Q2 FY27, ppt_Nov_2026.txt p.7, 2026-11-03; H1 figures pack s.8 (2026-11-03); Q1 capitalisation pack s.4 (Q1FY27 summary) |
| Project wins, TBCB (project_wins_tbcb) | yes | G | H1 FY27 annual tariff Rs 8,107 cr (9 ISTS + 2 intra-state); definition_changed: H1 to 31-Oct-26, not Q2 only | Q1: won 6 of 19 bids (pack s.4). Bidding pipeline Rs 67,233 cr (31-Oct-26). No numeric guide | row project_wins_tbcb, H1 FY27, ppt p.12, 2026-11-03; deck p.14 |
| System availability (availability) | yes | G | 99.81% (H1 FY27) | Above 99.75% incentive level (deck p.8); Q1 99.8% (pack s.4) | row availability, H1 FY27, ppt p.5, p.8 |
| DPU (InvIT) (dpu) | yes | n/d | not disclosed | InvIT KPI; POWERGRID is not an InvIT. Company dividend: interim Rs 3/share (pack s.8, 2026-11-03) | row dpu, not_disclosed |
| Leverage, net debt / EBITDA (leverage) | yes | n/d | not printed in deck or concall | Debt:equity is printed (below) | row leverage, not_disclosed |
| Transmission charges (transmission_charges) | no | G | Rs 11,191 cr consolidated, +4% YoY, +3% QoQ (deck p.16) | Screener sales 11,816 vs 11,476 (Sep-25, +3.0% (d)) vs 11,497 (Jun-26, +2.8% (d)). Standalone H1 -1% YoY (deck p.16, p.18) | row transmission_charges, Q2 FY27, ppt p.16 |
| Total income (total_income) | no | G | Rs 12,055 cr | +3% YoY (pack s.8, 2026-11-02); screener sales above | row total_income, Q2 FY27, ppt p.16 |
| EBITDA - gross margin (ebitda_gross_margin) | no | G | Rs 10,166 cr (deck definition) | Screener operating profit (different definition) 9,716 vs 9,055 YoY (+7.3% (d)) vs 9,430 QoQ (+3.0% (d)); OPM 82 vs 79 YoY, 82 QoQ | row ebitda_gross_margin, Q2 FY27, ppt p.16; code_operating_profit |
| Commissioned lines (commissioned_ckm) | no | A | 981 ckm | Q1 1,635 ckm (d 2,616 - 981); H1 2,616 (pack s.4). Down QoQ; no year-ago in pack; no ckm guide | row commissioned_ckm, Q2 FY27, ppt p.6 |
| Commissioned transformation (commissioned_mva) | no | G | 14,600 MVA | Q1 10,500 MVA (d 25,100 - 14,600); H1 25,100 | row commissioned_mva, Q2 FY27, ppt p.6 |
| Receivable days (receivable_days) | no | G | 10.54 days | Q1 12 days (pack s.4); concall: dues beyond 45 days fell | row receivable_days, Q2 FY27, ppt p.15 |
| Realisation rate (realisation_rate) | no | A | 102.1% (H1 FY27) | H1 FY26 102.7% (row note); Q1 FY27 104% (pack s.4) | row realisation_rate, H1 FY27, ppt p.15 |
| Works in hand (works_in_hand) | no | G | Rs 2.20 lakh cr (30-Sep-26), incl CWIP Rs 55,419 cr | Up 45% YoY (QS broker note, pack s.5); excludes Pang-Kaithal HVDC | row works_in_hand, ppt p.13 |
| Bidding pipeline (bidding_pipeline) | no | n/d | Rs 67,233 cr (31-Oct-26) | No prior-period pipeline in pack, so no mark | row bidding_pipeline, ppt p.14 |
| **Balance sheet** | | | | | |
| Debt : equity (debt_equity_split) | no | A | 59:41 (30-Sep-26) | Debt Rs 1,51,207 cr vs Rs 1,35,923 cr YoY (+11.2% (d)) (deck p.18-19); FY-end total debt 1,48,071 (kpi code_total_debt, 2026-03-31) | row debt_equity_split, ppt p.19 |
| Net worth (net_worth) | no | G | Rs 1,06,748 cr consolidated | No prior in pack; context only | row net_worth, ppt p.19 |
| Return on net worth H1 (roe_h1) | no | A | 6.99% (not annualised) | Crude annualised 13.98% (d 6.99 x 2); FY26 derived ROE 16.5% (pack s.1) so lower | row roe_h1, ppt p.19 |
| **Cash flow** | | | | | |
| Operating cash flow | no | n/d | no H1 FY27 figure in pack | FY26 CFO Rs 40,800 cr, FCF Rs 3,521 cr vs FY25 FCF Rs 12,089 cr (pack s.1, workbook) | pack s.1; Data gaps |
| **Profit (low weight)** | | | | | |
| PAT consolidated (pat) | no | G | Rs 3,867 cr (deck); screener 3,866 | Sep-25 3,566 (+8.4% (d)); Jun-26 3,598 (+7.4% (d)) | row pat, Q2 FY27, ppt p.16 |
| PAT H1 (pat_h1) | no | G | Rs 7,465 cr | Q1 3,598 + Q2 3,866 = 7,464 (d), ties to deck within rounding | row pat_h1, ppt p.16 |
| PAT standalone (pat_standalone) | no | n/d | Rs 3,819 cr | No standalone comparator in pack | row pat_standalone, ppt p.18 |
| EPS H1 (eps_h1) | no | n/d | Rs 8.03 (not annualised) | Quarter EPS 4.16 vs 3.83 YoY (kpi code_eps_quarter; screener) | row eps_h1, ppt p.19 |
| CRISIL ESG (esg_crisil) | no | G | 66 (Sep-26) | 58 in 2025-26 (row note) | row esg_crisil, ppt p.23 |

Red marks: 0. Amber: 5 (capex_capitalisation, commissioned_ckm, realisation_rate, debt_equity_split, roe_h1).

### Guidance and earnings quality
- **Capex:** deck gives FY27 capex Rs 37,000-40,000 cr (p.7). Concall summary: "raised from Rs 37,000 crore to Rs 40,000 crore" (Plan, 2026-11-10). Read as: capex guide raised toward the top of the range; deck and concall word it differently, both shown.
- **Capitalisation:** Rs 25,000-30,000 cr, "remains intact" (concall Plan, 2026-11-10). Conflict in sources: both brokers say capitalisation guidance was "revised (lower)" (QS BRS, pack s.5; PL Capital 2026-11-03) and news says the guide was revised (pack s.8, 2026-11-05). Prior guide value is not in the pack, so the size of the cut is not known. Misses or cuts in the last four quarters: one possible (capitalisation), unquantified.
- **Beyond FY27:** "Future capex is expected to stay well above Rs 40,000 crore" (concall, no year given). Tariff / RoE outlook, dividend policy, borrowing plan: not given in deck or concall.
- **Regulatory timing:** Rs 354 cr regulatory impact and Rs 193 cr non-recurring items in the Q2 operating income bridge (deck p.17); net Rs 340 cr of the Rs 887 cr rise in operating income (profile, deck p.17). Management attributes reported growth restraint to timing, not operations. Q1 had about Rs 560 cr of regulatory mechanics (pack s.4). Two quarters running of regulatory drag: a pattern to watch, not yet a mark.
- **One-offs and other income:** consolidated other income Rs 333 cr vs 712 cr YoY and 202 cr QoQ (screener), i.e. 7.1% (d 333/4,663) of PBT. Standalone EBITDA includes other income Rs 1,851 cr, 18% (d) of standalone EBITDA, +37% YoY (deck p.18). Dividend income from subsidiaries Rs 345 cr; incentive income fell to Rs 98 cr (concall Exec). Consolidated depreciation Rs 3,196 cr, interest Rs 2,191 cr (screener).
- **Profit vs cash:** no H1 operating cash flow in the pack. FY26 CFO Rs 40,800 cr but FCF only Rs 3,521 cr (workbook), as capex absorbs cash. Capex running above capitalisation (H1 capex 16,864 vs capitalisation 9,300 (d)) means CWIP of Rs 55,419 cr (deck p.19) earns nothing until capitalised.
- **Net debt:** pack C uses FY-end Rs 131,937 cr (2026-03-31). Later figures: deck debt Rs 1,51,207 cr (30-Sep-26) and cash Rs 14,206 cr (2026-09-30, DB) give about Rs 1,37,001 cr (d 151,207 - 14,206; mixed sources), up Rs 5,064 cr (d) from FY-end. Direction: rising. Board approved FY27 borrowing up to Rs 45,000 cr of NCDs plus ECBs of $800 million (news 2026-11-30, 2026-12-01).
- **Receivables:** 10.54 days vs 12 in Q1; overdue above 45 days fell (concall). Counterparty risk contained.
- **Conflict shown:** news (2026-11-05) cites "adjusted net profit up 24% to Rs 3,800 crore"; the deck reports PAT +8%. Deck number used.
- **Profile staleness:** storage under the Section 62 RTM route and a first BESS tender (100 MW / 400 MWh, news 2026-11-17) are new adjacencies. BESS Rs 250 cr is in works in hand (deck p.13). It does not change the thesis today; it adds an optional growth line.

### Return since the last rebalance
+0.5% (2026-09-16 to 2026-12-03), vs benchmark -6.2 pp (pack s.3). Implied benchmark return 6.7% (d 0.5 + 6.2). Split: sub-sector -11.4 pp, stock-specific +5.1 pp (infra_tracker returns_SCTR_0005.csv). Stock-specific cause: no price-reaction data is in the pack, so no single cause is proven. Dated events in the window: Q2 results and Rs 3 interim dividend (2026-11-02/03), six project wins incl. Barmer-II HVDC (2026-11-02), two Buy reports (ICICI Securities 2026-11-04, PL Capital 2026-11-03). Cause: no cause found.

### The story
1. **Investment hypothesis.** Management: "entering the next phase of expansion with strong commissioning momentum, a deeper project pipeline, and a still-solid balance sheet" (concall summary, 2026-11-10). Street: ICICI Securities Buy, TP Rs 350 (previous 360), 2026-11-04; PL Capital Buy, TP Rs 321 (previous 317), 2026-11-03; Q1 Nuvama Hold TP 283 (pack s.6). 26 recommendations, buy ratio 0.69 vs 0.61 three months ago (pack s.1). What has to be true: H2 commissioning lifts capitalisation toward Rs 25,000-30,000 cr; wins keep converting works in hand; ROW and land-compensation costs stay manageable.
2. **Catalysts.** FY27 capitalisation delivery at Q3 / Q4 results; HVDC awards (some "by FY28", concall; Barmer HVDC already won); GEC-III about Rs 1.36 lakh cr and BESS about Rs 50,000 cr in the pipeline (concall); 7.5 GW renewable transmission scheme allotted under RTM, estimated Rs 314.28 bn (news 2026-12-09); Rs 4,000 cr+ HVDC contracts awarded to Tata Projects (news 2026-12-07); data centre commissioning expected FY2027 (deck p.22).
3. **Risks, ranked.** (a) Capitalisation slip: H2 must capitalise Rs 15,700-20,700 cr (d) vs Rs 9,300 cr in H1. (b) Land and ROW compensation: market-rate guidance may add capex, quantum unclear (concall Neg). (c) Regulatory timing drag: Rs 354 cr + Rs 193 cr this quarter. (d) Rising debt: +11.2% YoY (d), standalone finance cost +7% YoY (deck p.18). (e) Intra-state competition from new entrants (PL Capital).
4. **QS vs marks.** QS 7.7 (previous 7.2, 2026-12-01): MGS 8 (8), RSS 7 (8), BOS 8 (7), BRS 8 (6), NPS 8 (8), NNS 7 (6). Agree on execution and visibility. QS is more positive on the capitalisation item than our amber mark: BRS rose to 8 even though brokers flag a lower capitalisation guide. RSS fell to 7 for the regulatory and land risks, which our marks only capture indirectly through the amber capitalisation mark.
5. **Bear case not in the marks.** Reported growth is only about 3% (sales) while capex and debt rise faster; the stock-specific return is positive although the sub-sector is weak, so the market may already price delivery. ICICI cut its TP (360 to 350). Quality (0.86) and long-term-growth (0.55) percentiles are below the workbook's bottom-quintile cut-offs (soft flags). Ratings: international BBB / Baa3 (deck p.4), Fitch affirmed BBB- (news 2026-12-07). Not in any source: H1 operating cash flow, tariff or RoE outlook, dividend policy, and the prior capitalisation guide value.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/B against regulated RoE; cross-checks: P/E on 5-year average EPS, dividend yield. Allowed RoE and regulated equity are not in the pack, so code computes P/B only (profile needs_input).
- Market cap Rs 260,184 cr (2026-12-02, workbook); P/B 2.59x on FY26 equity (2026-12-02); P/E LTM 16.06x vs GICS Utilities group median 18.34x (a peer-group median, not own history); P/E on 5-year average EPS 17.01x (mean FY22-26 EPS 16.4474); LTM EPS 17.15 vs 5-year average ratio 1.043; dividend yield 3.32% (screener, 2026-12-09). EV/EBITDA TTM 11.19x (EV Rs 392,122 cr; mcap at 2026-12-02, net debt at 2026-03-31, EBITDA Dec-25 to Sep-26): shown for reference only; the profile says CWIP of Rs 55,419 cr is not earning, so this ratio understates the cost of the earning base. Forward P/E 15.5x (1y) and 14.5x (2y); close Rs 279.75; 13.9% below the 52-week high (pack s.1).
- Questions the numbers raise: H1 return on net worth is 6.99%, about 14% annualised (d); does that, together with a P/B of 2.59x, require the allowed return to stay at or above current levels as CWIP is capitalised? Is a 3.3% dividend yield safe with FCF of Rs 3,521 cr in FY26? Forward P/E of 14.5x two years out assumes EPS growth of 12.2% in FY2 (pack s.1): does that require capitalisation to land in H2?
- Shareholding (2026-11-20 vs 2026-08-31): promoter 51.34% (0.00 pp), MF 12.76% (-0.86 pp), FII 24.03% (-0.30 pp); pledge not available. Street: 26 recommendations, buy ratio 0.69.

### Data gaps
- No H1 FY27 operating cash flow; FY26 only (workbook).
- Prior capitalisation guidance value not in pack: the size of the reported "revised lower" cut cannot be checked.
- `code_pledged_pct` not_found; `dpu` and `leverage` not_disclosed (net debt / EBITDA not printed; debt:equity used instead).
- No comparator for pat_standalone, bidding_pipeline, net_worth; share count and broker price date mismatch (brokers' CMP Rs 260 vs close Rs 279.75 at 2026-12-02).
- Guidance not given: tariff or RoE outlook, dividend, net debt or borrowing plan (deck and concall).
- Market cap date on deck p.5 not stated; the workbook value (2026-12-02) is used.
- `project_wins_tbcb` is definition_changed: an H1 / to-31-Oct figure, marked as such.
- Net debt used here (Rs 137,001 cr) mixes a deck debt figure with a DB cash figure; pack C figure is FY-end Rs 131,937 cr.

## Lens: infra
**Role:** held (start weight 11.55%). **Sub-sector:** transmission (review group: networks).
**Theme fit:** Infra: passes the sub-sector inclusion test. Core transmission is 92.8% (d 11,191 / 12,055) of Q2 FY27 consolidated total income (deck p.16); ring core, on the sub-sector include list.
**Rule result:** HOLD because none of the EXIT or HOLD-REVIEW lines fired: no core KPI is R (capex_capitalisation A, project_wins_tbcb G, availability G, leverage and dpu n/d), all hard checks pass, theme fit holds, no governance event in the sources. **Call: HOLD**
**Why:** Operations and order book are on trend (availability 99.81%, wins Rs 8,107 cr annual tariff, works in hand Rs 2.20 lakh cr) and the PAT growth is in line with the company's own trend.
**Main worry:** H2 has to capitalise Rs 15,700-20,700 cr (d) against Rs 9,300 cr in H1, while debt rises +11.2% YoY (d).
**Next-quarter triggers (1-3, from break_signals):**
1. FY27 capitalisation guide cut below Rs 25,000 cr, or 9M FY27 capitalisation not materially above the H1 Rs 9,300 cr; KPI capex_capitalisation; shared yes; Q3 FY27 results (date not in pack) -> REVIEW. Because the KPI is shared, a sector-wide cause would be raised as a D-item only if it moved to EXIT.
2. Standalone transmission charges still below the prior year at 9M FY27 (H1 FY27 Rs 19,473 cr, -1% YoY), or Rs 354 cr-type regulatory impact repeating again; KPI transmission_charges; shared no; Q3 FY27 results -> REVIEW.
3. Realisation rate below 102.1% (H1 FY27) with receivable days above 10.54, or debt above Rs 1,51,207 cr growing faster than operating profit; KPIs realisation_rate and receivable_days; shared no; Q3 FY27 results -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) capitalisation converts capex into earning assets (capex_capitalisation); (2) TBCB wins and works in hand sustain growth (project_wins_tbcb, works_in_hand); (3) availability above the 99.75% incentive threshold (availability); (4) collections stay strong (receivable_days, realisation_rate). Kill criteria: a core KPI R for a second quarter with capitalisation or capex guidance cut or withdrawn; availability below 99.75%; no new TBCB wins for two consecutive half-years; theme fit lost (core transmission share of income falling materially below the 92.8% base).
