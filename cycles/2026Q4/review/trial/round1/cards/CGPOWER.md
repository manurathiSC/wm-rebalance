# CG Power and Industrial Solutions (CGPOWER): infra HOLD | ai_dc HOLD-REVIEW

**Thesis (one line):** A T&D equipment maker turning a record order book (Rs 236 bn, 1.73x trailing-12-month sales (d)) into revenue through new transformer and switchgear capacity at about 25% power-systems margins, carrying a pre-profit semiconductor venture as a cost (proposed thesis, setup quarter).
**Quarter in one line:** The numbers moved up on every core KPI (orders +78% YoY, sales +30%, EBITDA margin 14.2%); the price fell (-3.5% since the last rebalance) and the only new negative is a post-quarter regulatory closure order at one plant (MPCB, 2026-11-05).

### Eligibility (model workbook, 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All hard checks pass (1 = pass, workbook s.1; pack does not print the cut-offs for hard checks). No dedicated review needed. Liquidity: avg Rs 250.5 cr/day, 94.9% of days (workbook). Pledge value is blank in the workbook (`code_pledged_pct` not_found); the pledge check shows 1. Soft checks that fail (workbook, context only): pe 93.49 vs cut-off 92.69; fwd_pe_1y 77.41 vs 74.03; fwd_pe_2y_smart_est 58.88 vs 52.90; value_score 0.2784 vs 0.49325. No banner (held; no override or HOLD-REVIEW banner in the pack).

### KPI marks (heavy_electrical for infra; electrical_infra for ai_dc; against the company's own guidance and trend)
Company gives no numeric revenue/EBITDA guidance (guidance row: not given), so marks rest on trend plus the qualitative guidance. Trend comparators: screener.in quarterly table (pack s.2, pulled 2026-12-09), Q1FY27 concall summary (pack s.4).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (`order_inflow`) | yes | G | +78% YoY, Rs 85 bn (consolidated); power systems +137% | Standalone inflow Rs 8,016 cr, +90% YoY. Broker p.1 has a stray "INR78b" line; concall Rs 8,485 cr = 85 bn agrees with 85 (conflict shown, not resolved). No Q1 inflow figure in pack | B: Q2 FY27, broker p.1 (2026-10-25); concall Pos (2026-10-29) |
| Order book (`order_book`) | yes | G | Rs 236 bn, +58% YoY; book-to-bill 23,646 / 13,700 = 1.73x (d; TTM sales = 3,175+3,442+3,281+3,802 = 13,700 cr, pack s.2) | Standalone book Rs 21,820 cr vs Q1FY27 Rs 17,333 cr = +25.9% QoQ (d) | B: Sep-26, broker p.1; concall Pos; pack s.2, s.4 |
| Revenue execution (`revenue_growth`) | yes | G | +30.1% YoY | Jun-26 +14%, Sep-25 +21% (screener); management: sustain high double-digit power-systems growth | B: Q2 FY27, broker p.4; pack s.2 |
| EBITDA margin (`ebitda_margin`) | yes | G | 14.2% (EBITDA Rs 5,396 m) | Jun-26 12.1% (d 397/3,281), Sep-25 12.9% (d 377/2,923); improving QoQ and YoY | B: Q2 FY27, broker p.4; pack s.2 |
| Capacity expansion (`capacity_expansion`) | yes | G | T3 Bhopal +10,000 MVA to 75,000 MVA for Rs 680 m (Rs 68 cr) | Guided 12-15 months; Sehore plant commissioned Sep-26 in 13 months (concall), originally slated FY28 (YES Securities p.1) | B: Q2 FY27, broker p.2; concall Plan, Exec |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed | Row status not_disclosed; no H1 working-capital days found | B: Q2 FY27 (not_disclosed) |
| DC orders (`dc_orders`) | yes | n/d | not disclosed as a number | Row status not_disclosed (qualitative naming only, see ai_dc lens) | B: Q2 FY27 (not_disclosed) |
| Order inflow and book (`order_inflow_book`) | yes | G | inflow Rs 85 bn; book Rs 236 bn, +58% YoY | as above | B: Q2 FY27, broker p.1 |
| Capacity (`capacity_additions`) | yes | G | EHV circuit breakers +3,600 units to 10,800 (S3, Rs 153 m) | Guided 6-9 months from approval (2026-10-23); not yet complete | B: Q2 FY27, broker p.2 |

Own-KPI rows from the profile:

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source |
|---|---|---|---|---|---|
| Consolidated revenue (`consolidated_revenue`) | no | G | Rs 38,015 m | Sep-25 Rs 2,923 cr = 29,230 m; +30.1% | B: broker p.4; pack s.2 |
| Consolidated EBITDA (`consolidated_ebitda`) | no | G | Rs 5,396 m | Sep-25 operating profit 377 cr = 3,770 m; +43.1% (d) | B: broker p.4; pack s.2 |
| EBITDA margin, broker basis (`consolidated_ebitda_margin`) | no | G | 14.2% | as `ebitda_margin` | B: broker p.4 |
| Power systems order book (`power_systems_order_book`) | no | G | Rs 190 bn, +81% YoY | Q2 power systems inflow Rs 63 bn, +137% | B: broker p.1 |
| Power systems EBIT margin (`power_systems_ebit_margin`) | no | G | 25.1% | Guided "sustain or improve"; year ago 20.7% (concall Pos). Broker says +440bp, concall +430bp (small gap, dropped) | B: broker p.4; concall Pos |
| Industrial EBIT margin (`industrial_ebit_margin`) | no | A | 8.6% (broker p.4) | Broker: +100bp QoQ; concall shows 9.4% PBIT margin, +60bp QoQ (both shown, differing basis). Year-ago not in pack; Q1FY27 base carried a railway provision (Q1 summary). Pricing: no further hikes expected | B: broker p.4; concall Exec |
| Standalone sales (`standalone_sales`) | no | G | Rs 3,505 cr, +32% YoY | Q1FY27 Rs 3,061 cr; +14.5% QoQ (d) | B: concall OverallSummary |
| Standalone PBT (`standalone_pbt`) | no | G | Rs 602 cr, +47% YoY; margin 17.2% vs 15.4% | | B: concall OverallSummary, Pos |
| PBT margin, consolidated (`consolidated_pbt_margin_concall`) | no | G | 14.7% (559/3,802) | 13.3% a year ago (concall Exec) | B: concall Pos |
| Semiconductor revenue (`semiconductor_revenue`) | no | A | Rs 1,616 m | No company guidance; no prior quarter in pack | B: broker p.4 |
| Semiconductor EBIT (`semiconductor_ebit`) | no | A | Rs -342 m (-21.2% margin) | Company gave no breakeven guidance; FY28 breakeven is the broker's view (broker p.2); losses expected to persist during OSAT ramp (Q1FY27 summary) | B: broker p.4 |
| Company RoCE (`roce_company`) | no | A | 25% to 27% (concall; basis not stated) | Basis conflict: broker p.12 FY26 20.9%, FY27E 18.9% (profile flag; both shown) | B: concall Pos |

**Balance sheet:** net cash Rs 3,101 cr at 2026-03-31 (debt 118.51 cr, cash 3,220 cr; DB 2026-12-04); cash and short-term investments Rs 3,245.12 cr at 2026-09-30; no Sep-26 debt figure (`code_total_debt` is FY-end). Net debt used: FY-end (the company's half-year figure is not in the pack). Direction: net cash, flat to slightly up in cash since March; no equity raise found.
**Cash flow:** `ocf_h1` Rs 3.1 bn in H1 FY27, down 30% YoY on higher working capital (broker p.1) vs FY26 CFO Rs 702 cr against FY25 Rs 944 cr (workbook s.1): worse YoY in both periods, mark **R** (not a core KPI; it does not trigger a sector-KPI rule).
**Profit (low weight):** G. Reported PAT Rs 4,120 m (broker p.4; screener net profit Rs 409 cr, small gap, dropped), +44% YoY (d 409/284 = 1.44 on Sep-25 Rs 284 cr); EPS Rs 2.62 vs Rs 1.82 a year ago (screener).

### Guidance and earnings quality
- **Guidance:** no formal forward revenue or EBITDA guidance ("it did not provide formal forward-looking revenue guidance", concall Plan). Qualitative guidance kept or raised: high double-digit power-systems growth, power-systems margin "sustain or improve" (broker p.5); capacity "could broadly support about 2x revenue over one to two years" (concall Pos); capex about Rs 10 bn FY27 and Rs 7-8 bn FY28 (broker p.2). Railway "flat or even decline slightly for about a year" (concall Neg), a cut in expectations for that segment.
- **Misses in the last 4 quarters:** no numeric miss found (none given). One qualitative slip: the Q1FY27 call expected railway-solution approvals in about 4 to 6 weeks (Q1 summary); the Q2 call says Kavach final approval is still pending and now expected this quarter, with some orders possibly lapsing at the next quarter-end (concall Plan, Neg). A Kavach order of Rs 4.33 bn from Chittaranjan Locomotive Works was reported 2026-10-26 (news).
- **Earnings quality:** other income Rs 82 cr is 14.7% of PBT Rs 559 cr (d 82/559); a year ago Rs 66 cr of Rs 388 cr = 17.0% (d). Depreciation Rs 58 cr and interest Rs 4 cr (screener). Tax: PBT 559 to net profit 409 implies about 26.8% (d). No one-off named in the quarter; Q1FY27 had a railway provision.
- **Profit vs cash:** H1 profit about Rs 717 cr (d 308+409) vs OCF Rs 310 cr (3.1 bn): OCF is 43% of profit (d). FY26: CFO 702 vs net income 1,204 cr = 58% (d); FCF Rs -75 cr (workbook). Broker FY27E FCF Rs -1,836 m on capex Rs 21.9 bn (broker p.12).
- **Receivables / working capital:** days not disclosed; the cash gap is blamed on higher working capital (broker p.1).

### Return since the last rebalance
- infra: -3.5% (2026-09-16 to 2026-12-03), -10.2 pp vs benchmark; sub-sector -3.6 pp, stock-specific -6.6 pp (pack s.3).
- ai_dc: -6.3% (2026-09-17 to 2026-12-03), -12.5 pp vs benchmark; sub-sector -6.6 pp, stock-specific -5.9 pp (pack s.3).
- Dated cause (partial): MPCB directive to close all manufacturing at the Chhatrapati Sambhajinagar plant, 2026-11-05; shares fell about 4-4.3% that day (news_themes). This explains part only. The rest of the stock-specific gap: no cause found. Workbook 3m price change -8.0%, 52-week-high distance -16.9% (2026-12-02).

### The story
1. **Hypothesis.** Management: "These investments are designed to support the business plan over the next one to two years" and "sustain high double-digit growth" (concall Plan, 2026-10-29). Street: Motilal Oswal Buy, TP Rs 1,140 (previous Rs 1,020), 2026-10-25, CMP Rs 815, SoTP two-year forward; YES Securities Buy, TP Rs 985, initiation 2026-10-24; Nuvama Buy TP Rs 1,000 (Q1FY27). Workbook: 18 recommendations, buy ratio 0.78 (0.67 three months ago). What has to be true: order conversion on schedule, new capacity commissioned without cost overrun, margins held near 25% in power systems, exports converting.
2. **Catalysts.** Sehore ramp (commissioned Sep-26); S3 breaker capacity in 6-9 months from 2026-10-23; T3 in 12-15 months; Kavach approval expected in Q3 FY27; US utility qualification (lengthy, customer by customer); G2 semiconductor qualification toward mid-next year, commercial production late FY28 or 2029 (concall Plan; broker p.2).
3. **Risks, ranked.** (a) Plant closure order, impact "cannot be determined" (news 2026-11-05); number that shows it: Q3 revenue and Industrial margin vs 8.6%. (b) Cash conversion: H1 OCF Rs 3.1 bn, FY27E FCF Rs -1,836 m. (c) Semiconductor loss Rs -342 m a quarter; cumulative spend about Rs 20 bn including about Rs 10 bn government support (broker p.6). (d) Railway flat to down; Kavach slippage. (e) Pricing: motor prices up above 30% in 12 months, no more hikes expected; competition in LT motors (YES Securities risks, 2026-10-24).
4. **QS vs marks.** QS 7.3 (previous 8.0, 2026-12-01). By dimension (previous): MGS 8 (9), RSS 8 (7), BOS 8 (8), BRS 8 (7), NPS 8 (9), NNS 4 (8). QS agrees with the marks on operations; the whole fall comes from news negatives (MPCB), which happened after quarter-end and which the marks do not carry. Not a disagreement on the quarter.
5. **Bear case not in the marks.** The valuation already prices a large step-up (see below); street FY27E free cash flow is negative; the MPCB order's scope is unknown (no source names the segment); FII holding -0.88 pp and MF -0.49 pp since 2026-08-31. Profile may-be-stale item: Axiro bought 100% of TOSIL for Rs 164 m (Aug-26); that is 0.8% of the about Rs 20 bn cumulative semiconductor spend (d 0.164/20) and adds design capability, not revenue; it does not change the thesis.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval)**. Primary: P/E on 5-year average EPS read with order-book cover; cross-check: EV/EBITDA TTM and LTM EPS vs 5-year average (profile; segment-level SoTP and the semiconductor DCF are broker figures, not computed).
- P/E on 5-year average EPS 147.2x (mean EPS FY22-26 Rs 5.5366, DB 2026-12-04); LTM EPS 1.577x the 5-year average (workbook 2026-12-02). P/E LTM 93.49x vs GICS Capital Goods median 26.01x (an industry-group median, not own history); fwd P/E 1y / 2y 77.6x / 58.9x; P/B 16.11x.
- EV/EBITDA TTM 69.61x (market cap Rs 128,402.5 cr on 2026-12-02, net cash Rs 3,101 cr at 2026-03-31, EBITDA Rs 1,800 cr Dec-25 to Sep-26).
- Order-book cover: market cap / consolidated order book = 128,402.5 / 23,646 = 5.4x (d; dates differ: 2026-12-02 and Sep-26).
- Broker TP Rs 1,140 vs Rs 815 reference (2026-10-25); street EPS growth FY1 / FY2 20.3% / 58.5% (workbook).
- Questions the numbers raise: can earnings grow about 59% in the second year (workbook FY2 EPS growth) while capex turns free cash flow negative? Does the order book at 1.73x sales convert at 25% power-systems margins? How much of the price is the semiconductor venture, which is loss-making today?
- Shareholding 2026-11-20 vs 2026-08-31: promoter 56.34% (-0.02 pp), MF 9.44% (-0.49 pp), FII 11.08% (-0.88 pp), pledge not found.

### Data gaps
- No Q2FY27 investor presentation (pack gap: ppt not posted); marks lean on broker and concall summaries, not the deck.
- `working_capital_days` and `dc_orders` not disclosed (rows not_disclosed); no receivables data.
- Sep-26 net debt not in the pack (FY-end net cash used); `code_pledged_pct` not_found.
- No formal company guidance for revenue, EBITDA or semiconductor breakeven; no Q1FY27 inflow figure, so inflow is marked on YoY only.
- Industrial margin differs by source (8.6% broker EBIT vs 9.4% concall PBIT); RoCE differs (concall 25-27% vs broker 20.9% FY26); G2 qualification start differs (mid-FY27, mid-FY28, mid-next-year across sources).
- MPCB order: affected segment and financial impact not in any source.

## Lens: infra
**Role:** held (start weight 5.65%). **Sub-sector:** heavy_electrical (review group electrical_equipment).
**Theme fit:** passes. CGPOWER is on the heavy_electrical include list (core ring); power systems is 46.5% of segment revenue and industrial 49.1% (d, broker p.4); the end-market split of motors is not disclosed, so the share from infra end-markets is not computed.
**Rule result:** HOLD because no core KPI is R, no hard check fails, theme fit holds and no governance event on accounts. **Call: HOLD**
**Why:** every core KPI is G on the company's own trend, with the order book 1.73x TTM sales and new capacity arriving. **Main worry:** the open MPCB closure order and weak cash conversion (OCF 43% of profit in H1 (d)).
**Next-quarter triggers (from break_signals):**
1. Power systems EBIT margin, `power_systems_ebit_margin`, shared no: below 23% (the Q1FY27 level) at Q3 FY27 results -> REVIEW.
2. FY27 operating cash flow, `ocf_h1`, shared no: FY27 CFO below FY26 Rs 702 cr at FY27 results (Q4 FY27), after H1 Rs 3.1 bn -> REVIEW.
3. Kavach approval / industrial margin, `industrial_ebit_margin`, shared no: approval not received by 2026-12-31 or Industrial EBIT margin below 8.6% at Q3 FY27 -> REVIEW.
**Thesis:** proposed (first cycle). Drivers: order conversion (`order_book`, `revenue_growth`); power-systems margin held near 25% (`power_systems_ebit_margin`); capacity on time (`capacity_expansion`); cash conversion (`ocf_h1`). Kill criteria: two core KPIs R; power-systems margin below 20.7% (year-ago level) with inflow falling YoY; MPCB closure lasting and large enough to cut Industrial revenue (impact undisclosed).

## Lens: ai_dc
**Role:** held (start weight 7.44%). **Sub-sector:** electrical_infra (review group electrical_dc).
**Theme fit:** tier **low** (narrative plus one quantified order that is not recurring), grades concall B / PPT D / broker A / news D.
- Concall B: "management said the order mix was broad-based across utilities, AI-related demand, data centers, and domestic and export markets, but did not disclose the export share of backlog or intake" (Exec_CGPOWER_Q2FY27, Q2FY27, 2026-10-29; no page, JSON bullet).
- PPT D: no Q2FY27 deck posted.
- Broker A: "In Jan'26, CG secured its single largest order worth INR9bn from the US for supplying power transformers to be installed in Tallgrass' hyperscale data center" (YES Securities, Main_CGPOWER_Q2FY27_3ca37bb0..., Q2FY27, p.1, 2026-10-24). Motilal Oswal p.5: orders "across utilities, data centers and exports" (grade B, no number). The Rs 9 bn order is not on the Motilal pages and no deck or concall confirms it (single-source number).
- News D: none of the news themes is about a data-centre order (pack s.8).
- Tier basis: no disclosed DC share of orders or revenue; Rs 9 bn is 3.8% of the Rs 236 bn closing book (d 9/236; dates differ, and whether it is still in backlog is not stated). Below the 5% threshold, narrative plus one dated order, so low.
**Rule result:** EXIT on the strict reading of the rule ("tier below medium with no dated DC order in the last 2 quarters": the only dated order is Jan-26, Q4 FY26, outside Q1-Q2 FY27); the tier rests on one broker-sourced order and a concall B. **Call: HOLD-REVIEW**
Deviation: Jan-26 is just outside the two-quarter window and the order is real and quantified, so I suggest HOLD-REVIEW and leave the window question and the EXIT to the manager; this is a rule-reading point, not a business-quality view.
**Why:** the business is strong and sells into DC projects (named in the concall and in a Rs 9 bn US hyperscale order), but the DC share is not measured. **Main worry:** DC exposure is not disclosed in any number the company gives; the tier may fall below the "medium or better" rule for holdings.
**Next-quarter triggers (from break_signals and rule):**
1. DC orders, `dc_orders`, shared yes: no named DC order with a value in the Q3 FY27 call or deck, a second quarter running -> EXIT under the theme-fit rule.
2. EBITDA margin, `ebitda_margin`, shared yes: below 12.1% (Q1 FY27 level, d) at Q3 FY27 results, as management flagged talent-cost pressure in subsidiaries -> REVIEW.
3. Capacity, `capacity_additions`, shared yes: S3 EHV breaker capacity (10,800 units) not complete by about July-27 (6-9 months from 2026-10-23) -> REVIEW.
**Thesis:** proposed (first cycle). Line: DC-linked demand for transformers and switchgear inside a wider T&D upcycle; electrical_infra says tier needs evidence, and the evidence is thin. Drivers: `dc_orders` (named, valued DC orders), `order_inflow_book` (inflow +78% YoY, book Rs 236 bn), `capacity_additions` (breakers, transformers on schedule), `ebitda_margin` (14.2%). Kill criteria: tier stays low with no dated DC order for another quarter; EBITDA margin below 12.1%. Proposed new thesis if the manager reads the rule strictly: none proposed; the stock fits the theme only through the Tallgrass order and the "AI and data centers" order-mix language, so the manager should decide whether that is enough.
