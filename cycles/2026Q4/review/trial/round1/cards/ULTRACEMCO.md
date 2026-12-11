# UltraTech Cement (ULTRACEMCO): infra HOLD
(no banner: candidate_status.csv row is `held`, no override, no HOLD-REVIEW)

**Thesis (one line):** India's largest cement producer is growing volume ahead of the industry while building to 240 mtpa, and the case needs EBITDA per tonne to recover toward the company's Rs 1,400 exit-March-2028 target without leverage rising. First cycle: proposed.
**Quarter in one line:** Volume and utilisation rose YoY and guidance was kept, but Q2FY27 EBITDA per tonne was Rs 974 against a Q1 figure the call summary puts above Rs 1,200, fuel cost per tonne rose 12% QoQ, profit missed street estimates, and consolidated net debt rose 41.6% since March (d). Price hikes from late September are what management leans on for Q3.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment: none (workbook, pack s.1). Liquidity: average Rs 316.7582 cr/day, 98.3051% of days traded (pack s.1; the numeric cut-offs are not printed in the pack, only the pass flag). Pledged %: `code_pledged_pct` is not_found (blank in stock_master.csv); the workbook Pledge check shows 1 (pass). No dedicated review needed.

### KPI marks (cement; against the company's own guidance and trend)
Core KPIs (pack s.10) first. Deck = `screener/Q2FY27/ppt_Oct_2026.txt`, dated 2026-10-19. Call = concall Q2FY27 files, dated 2026-10-27 (no page numbers in the call files).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source |
|---|---|---|---|---|---|
| Volume growth (sales_volume) | yes | G | consolidated +12.9% YoY (38.22 MnT) | grey domestic +13.8% YoY; industry about 10% (call summary) | row sales_volume, Q2FY27, deck p.10 |
| Capacity utilisation (capacity_utilisation) | yes | A | 71% | 66% a year ago (call summary); Q1FY27 81% per Q1 call summary (base not stated on either page); East about 60% | row, Q2FY27, deck p.3; Q1 summary in pack s.4 |
| EBITDA per tonne (ebitda_per_tonne; same value as op_ebitda_ebitda_per_t) | yes | A | Rs 974/t | +Rs 60 YoY, so Rs 914/t a year ago (d: 974 - 60); Q1FY27 "above INR 1,200" (Q1 call summary); Q1 call had guided Rs 130-140/t sequential pressure, i.e. about Rs 1,060 or more (d: 1,200 - 140), so Q2 landed at least Rs 86 below that (d: 1,060 - 974). Company: higher YoY in next two quarters; Rs 1,400 exit-March 2028 reaffirmed | row, Q2FY27, deck p.3; guidance_ebitda_per_tonne_* rows |
| Realisation and cost per tonne (realisation_cost_per_tonne) | yes | A | realisation Rs 5,176/t; fuel Rs 1,030/t; power Rs 337/t | realisation Rs 5,218 Q1FY27 (-0.8%, d) and Rs 5,076 a year ago (+2%); fuel Rs 918 Q1 and Rs 901 a year ago; power Rs 382 a year ago. Mixed: price flat QoQ, fuel up, power down | row, Q2FY27, deck p.21, p.25, p.26 |
| Capacity additions (capacity_additions) | yes | G | 4.6 mtpa commissioned in Sep-26; grey capacity 210.1 mtpa | FY27 plan +16.3 mtpa, FY28 +29.8 mtpa; "on track" to 240 mtpa. Call text gives domestic capacity 204.7 MnT (different perimeter or wording; deck figure used) | row, Q2FY27, deck p.9, p.3, p.13, p.14 |
| Net debt (net_debt; same as consolidated_net_debt) | yes | A | Rs 23,536 cr at 30-Sep-26 consolidated | Rs 16,620 cr at 31-Mar-26 (+41.6%, d: 23,536 / 16,620). Guidance: net debt/EBITDA below 1x by end of March (year not stated). Standalone Rs 21,305 cr | row, 30-Sep-26, deck p.33 |

Other KPIs from the profile with a row in B:

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source |
|---|---|---|---|---|---|
| Consolidated volume (consolidated_volume) | no | G | 38.22 MnT | +12.9% YoY | deck p.10 |
| Grey domestic volume (grey_domestic_volume) | no | G | 35.94 MnT | +13.8% YoY, ahead of industry about 10% | deck p.10 |
| Grey realisation (grey_realisation) | no | A | Rs 5,176/t | Q1 Rs 5,218, year ago Rs 5,076 (restated incl. ICL). Exit pricing about 3% above the Q1 average, spot about 5% above the Q2 average (call) | deck p.21 |
| Operating EBITDA, consolidated (consolidated_operating_ebitda) | no | A | Rs 3,721 cr | +20.3% YoY from Rs 3,094 cr (deck p.3); Q1FY27 Rs 5,015 cr (screener quarterly, pack s.2), so -25.8% QoQ (d: 3,721 / 5,015 - 1) | row, Q2FY27, deck p.31 |
| Fuel cost (grey_fuel_cost_per_t) | no | A | Rs 1,030/t | +14% YoY from Rs 901, +12% QoQ from Rs 918. Guided about Rs 2.2 per kcal in Q3 and Q4 vs Rs 2.09 realised in Q2 (d: +5%), so the guide does not promise relief. Marked A (not R) because only one quarter of YoY is in the pack; it is the lead candidate for R if repeated | deck p.25; guidance_fuel_cost |
| Power cost (grey_power_cost_per_t) | no | G | Rs 337/t | Rs 382 a year ago (d: -11.8%) | deck p.26 |
| Logistics cost (grey_logistics_cost_per_t) | no | A | Rs 1,136/t | Rs 1,151 Q1 (d: -1.3%), Rs 1,134 a year ago (+0.1%): flat YoY | deck p.24 |
| RMC volume (readymix_volume) | no | n/d | 4.65 Mn m3 | no prior-period value in B or the pack; not marked | deck p.12 |
| UBS outlets (ubs_outlets) | no | G | 6,289 | +24% YoY; target 10,000 stores in three years (call) | deck p.9; guidance_ubs_retail_network |
| Green power mix (green_power_mix) | no | A | 46.4% H1FY27 | call Pos says about 47%; no prior number in the pack; 85% by FY30 target. Base not confirmed | deck p.36 |

Balance sheet and cash flow:

| KPI | shared? | Mark | This quarter | Comparison | Source |
|---|---|---|---|---|---|
| Operating cash flow (h1_operating_cash_flow) | no | G | Rs 6,181 cr H1FY27 | Rs 4,875 cr H1FY26 (+26.8%, d). Free cash flow to equity Rs 388 cr vs Rs 599 cr (profile, deck p.34), capex and investments Rs 5,882 cr | deck p.34 |

Profit (low weight):

| KPI | shared? | Mark | This quarter | Comparison | Source |
|---|---|---|---|---|---|
| PAT, consolidated (consolidated_pat) | no | A | Rs 1,501 cr | +21.2% YoY from Rs 1,238 cr (d; deck prints +21.3%); -42.4% QoQ from Rs 2,604 cr (d: 1,501 / 2,604 - 1). Net profit Rs 14.94 bn vs analyst estimate Rs 17.05 bn, a miss of 12.4% (d) (news 2026-10-19) | deck p.32; quarterly.csv |

Core tally: G 2, A 4, R 0. Total red marks: 0.

### Guidance and earnings quality
- **Guidance kept, none cut or withdrawn.** Rs 1,400 EBITDA/t exit-March 2028 "reaffirmed" (Pos bullet); EBITDA/t "remains higher year over year in the next two quarters" (Plan bullet); fuel "around INR 2.2 per kCal through 3Q and 4Q"; net debt/EBITDA "fall below 1x by the end of March"; 240 mtpa "on track". Items that are back-ended: the leverage and Rs 1,400 targets rest on price increases that are still being absorbed.
- **Misses in the last 4 quarters:** the pack holds one dated guide, the Q1 call's Rs 130-140/t sequential pressure for Q2 (above), which Q2 EBITDA/t overshot on the pack's own numbers; profit missed street estimates on 2026-10-19 (shares fell about 2.1% to 2.4% that day, news). Earlier-quarter guidance history: no source in the pack.
- **Earnings quality:** other income Rs 105 cr against PBT Rs 2,059 cr (5.1%, d), versus Rs 174 cr a year ago (quarterly.csv). OPM 16% vs 16% a year ago and 20% in Q1 (quarterly.csv). Interest Rs 552 cr includes the cost of Rs 5,000 cr of NCDs at 7.25% held for two months (Exec bullet). Tamil Nadu levy already recognised, no reversal (Exec bullet).
- **Profit vs cash:** H1FY27 operating cash flow Rs 6,181 cr against H1 PAT of Rs 4,105 cr (d: 2,604 + 1,501), 1.5x. After capex and investments Rs 5,882 cr, free cash flow to equity was Rs 388 cr, lower than Rs 599 cr a year ago (deck p.34 via profile). A dividend of Rs 39.68 bn to Grasim was paid 2026-11-13 (news; after the quarter).
- **Net debt direction:** up. Consolidated Rs 16,620 cr (Mar-26) to Rs 23,536 cr (Sep-26) (deck p.33), gross debt Rs 28,411 cr less treasury Rs 4,875 cr (profile, deck p.33). I use the deck's 30-Sep-26 figure; the workbook FY-end figure is Rs 17,442 cr at 31-Mar-26 (stock_master), against the deck's Rs 16,620 cr for the same date. Shown, not resolved; the deck figure is used. Net debt / TTM EBITDA (d): 23,536 / 18,244 = 1.29x (TTM = 3,911 + 5,599 + 5,015 + 3,719 = 18,244, quarterly.csv); brokers quote about 1.24x to 1.26x (QS BRS). Fitch (2026-11-17) cites leverage of about 1.5x to 1.7x; the sources differ and I do not resolve them.
- **Receivables / working capital:** no figure in the pack.

### Return since the last rebalance
13.4% (2026-09-16 to 2026-12-03), 6.7 pp above the benchmark (pack s.3, `returns_SCTR_0005.csv`). Split: benchmark 6.7 pp, sub-sector -6.3 pp (the 13 peers returned 0.4%), stock-specific 13.0 pp (d: 13.4 - 0.4 = 13.0, the excess over the 13 peers). Cause of the stock-specific part: no single dated cause found. Dated items in the window, none shown to explain the move: Q2 results 2026-10-19 with a negative day (profit miss, news); Fitch affirmation of BBB- Stable 2026-11-17; broker Buy calls 2026-10-19 to 2026-10-22; late-September and October price hikes (call). The pack has no daily price path to match a move to an event.

### The story
1. **Investment hypothesis.** Management: "on track to reach 240 million tons of capacity as planned" and "INR 1,400 EBITDA per ton exit-March 2028" (Plan and Pos bullets, 2026-10-27). Street: PL Capital 2026-10-19 Buy, TP Rs 14,623 (previous Rs 14,691); Axis Direct 2026-10-21 Buy, TP Rs 13,250 (previous Rs 14,000, -5.4%, d); InCred "Add", TP Rs 13,600 (news 2026-10-22). Workbook: 36 recommendations, buy ratio 0.861 (3 months ago 0.865). What has to be true: price hikes hold against fuel cost, EBITDA/t rebuilds toward Rs 1,400, 240 mtpa is commissioned on time, and net debt falls with higher EBITDA.
2. **Catalysts.** Q3FY27 print: higher EBITDA/t YoY and a better price run rate (call, "materially better entering Q3"); demand "even better from November"; North expansion plan "before the end of the financial year"; net debt/EBITDA below 1x by end of March; FY28 additions of 29.8 mtpa (deck p.14); Ultravolt capex done over the next two quarters, mature performance in FY28.
3. **Risks, ranked.** (a) Cost pass-through: fuel Rs 1,030/t, pet coke about $180 (call); the number to watch is Q3 EBITDA/t vs Rs 914 a year ago (d). (b) Leverage: Rs 23,536 cr net debt and 1.29x (d); watch net debt at Dec-26. (c) Weather and East demand: East utilisation about 60%. (d) Ultravolt execution: production lagging distribution, stock-outs, no cost-contract disclosure (Neg bullet). (e) Regulatory: UltraTech moved the Supreme Court in the CCI cartel probe (news 2026-11-17), no penalty so far.
4. **QS vs marks.** QS 7.3 (previous 7.5, 2026-12-01): MGS 8 (8), RSS 7 (6), BOS 8 (8), BRS 7 (8), NPS 8 (8), NNS 6 (7). QS is more positive than the A marks on EBITDA/t and net debt: it weighs the volume beat, pricing turn and capacity delivery, which the G marks also show. The QS risk score fell on BRS (brokers now flag pricing pass-through and leverage); that agrees with the A marks. The marks stay rule-based.
5. **Bear case not in the marks.** The Q2 profit miss (12.4% below estimates, d); Ultravolt return unquantified (brokers, QS BRS); the CCI probe; the managing director steps to non-executive vice chairman on 1-Jan-2027 (news 2026-10-19); a corporate guarantee of up to USD 55 million for UHG Holdings (news 2026-10-19); promoter holding down 0.83 pp (workbook, 2026-08-31 to 2026-11-20) with no cause in the pack; tax demand of Rs 230.1 million cut to Rs 77.1 million plus interest and penalty (news 2026-12-09), small.

**Profile may be stale (Ultravolt).** It does not change the thesis. It adds a new business: Rs 1,800 cr plan, about Rs 1,100 cr spent or committed (deck p.16), no board approval beyond Rs 1,800 cr, no revenue or EBITDA yet, brokers see 3% to 7% of FY30 revenue/EBITDA (news 2026-09-03). It widens the execution risk list and the profile's `template_fit` stays "partly fits".

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA (TTM) and P/E on 5-year average EPS; cross-check EV per tonne (not computed: capacity not in valuation inputs). Not used: LTM P/E alone, group multiple on Ultravolt.

| metric | value | date / basis |
|---|---|---|
| Market cap | Rs 376,903 cr | 2026-12-02 workbook |
| Net debt used by code | Rs 17,442 cr | 31-Mar-26 FY-end |
| TTM EBITDA | Rs 18,244 cr | Dec-25 to Sep-26, screener |
| EV / EBITDA (TTM) | 21.62x | code, FY-end net debt |
| EV / EBITDA with Sep-26 net debt (d) | 21.95x | (376,902.6 + 23,536) / 18,244, the deck figure being later |
| P/E LTM | 42.8x | 2026-12-02 |
| P/E on 5y average EPS | 55.5x | mean EPS FY22-26 Rs 231.06 |
| LTM EPS / 5y average EPS | 1.30x | |
| P/B | 4.92x | 31-Mar-26 equity |
| Dividend yield | 1.96% | screener, 2026-12-09 |
| GICS industry-group median P/E | 19.67x | peer-group median, not the stock's own history |

Questions the numbers raise: LTM EPS is already 1.30x the five-year average and the multiple on the average is 55.5x, so does the price need EBITDA/t to reach the Rs 1,400 target (+43.7% from Rs 974, d: 1,400 / 974) in the margin cycle upswing? With net debt up Rs 6,916 cr in six months (d: 23,536 - 16,620), how much of the 240 mtpa spend is already in the price? Street targets against the workbook close Rs 12,817: PL Rs 14,623 is +14.1% (d), InCred Rs 13,600 +6.1% (d), Axis Rs 13,250 +3.4% (d); these were set when brokers quoted CMP Rs 10,650, so the price has risen 20.3% (d) since. Price: 1m +16.0%, 3m +12.4%, 1y +10.5%, 2.2% below 52-week high (workbook). Shareholding 2026-11-20 vs 2026-08-31: promoter 58.60% (-0.83 pp), MF 16.44% (+0.43 pp), FII 12.22% (-0.16 pp). Quant percentiles: quality 56.5, value 57.5, momentum 78.3; no bottom-quintile.

### Data gaps
- `code_pledged_pct` not_found (blank in stock_master.csv).
- Numeric cut-offs for the hard checks not in the pack, only pass flags.
- EV per tonne cross-check not computed (capacity not in valuation inputs); Ultravolt revenue and EBITDA not reported; share count not in the documents read.
- RMC volume has no prior-period comparator; green power mix base not confirmed.
- Q1FY27 EBITDA/t ("above INR 1,200") and utilisation (81%) are from the Q1 call summary with no page and no stated base; the Q1 fuel cost YoY and earlier-quarter guidance history are not in the pack.
- Net debt: deck Mar-26 Rs 16,620 cr vs workbook FY-end Rs 17,442 cr (shown, deck used). Net debt / EBITDA: 1.29x (d) vs brokers 1.24x-1.26x vs Fitch 1.5x-1.7x (shown, not resolved). Volume growth 13.8% described as consolidated in the call summary vs deck consolidated +12.9% and grey domestic +13.8% (deck used).
- Receivables and working-capital days not in the pack.
- Cause of the promoter holding fall and of the stock-specific return not found.
- Only two broker reports in the pack (PL, Axis); InCred TP is from news only.
- Date of the Q3FY27 results is not in the pack.

## Lens: infra
**Role:** held (start weight 8.92%). **Sub-sector:** cement (review group cement).
**Theme fit:** passes. ULTRACEMCO is a listed seed member of the cement sub-sector (config/sectors/infra.yaml); grey cement domestic is 80.8% of Q2FY27 consolidated revenue (d: 18,603 / 23,024, deck p.20). Ultravolt (wires and cables, no revenue yet) is the only new business and is small against that.
**Rule result:** HOLD because no core KPI is R (core marks G 2, A 4, R 0), no hard check fails, no governance event of the EXIT type is in the pack, and no watch item exists in the setup quarter. **Call: HOLD**
**Why:** volume ahead of the industry, capacity delivered on plan, guidance kept, and no core mark is red. **Main worry:** EBITDA per tonne of Rs 974 is far below the Rs 1,400 target while fuel cost and net debt (Rs 23,536 cr, 1.29x, d) both rose; the call depends on Q3 price pass-through.
**Next-quarter triggers (from break_signals):**
1. Q3FY27 EBITDA per tonne not higher than Rs 914 a year ago (d), or the Rs 1,400 exit-March 2028 target cut: `ebitda_per_tonne`, shared yes, Q3FY27 results (date not in pack) -> REVIEW.
2. Consolidated net debt at 31-Dec-26 above Rs 23,536 cr, or net debt/EBITDA not below 1x at 31-Mar-27 results: `net_debt`, shared yes -> REVIEW.
3. Grey fuel cost above Rs 1,030/t again in Q3FY27 with grey realisation not above Rs 5,176/t: `realisation_cost_per_tonne`, shared yes, Q3FY27 results -> REVIEW.
No EXIT trigger rests on a shared KPI, so no D-item arises from these three.
**Thesis:** proposed. Drivers: (1) volume growth ahead of industry (`sales_volume`: +12.9% vs about 10%); (2) EBITDA per tonne rebuild (`ebitda_per_tonne`: Rs 974 toward Rs 1,400); (3) capacity to 240 mtpa on schedule (`capacity_additions`: 4.6 mtpa done, FY27 plan 16.3); (4) leverage down with EBITDA (`net_debt`: Rs 23,536 cr). Kill criteria: EBITDA/t not above the year-ago level for two quarters running; the 240 mtpa or Rs 1,400 targets withdrawn; net debt/EBITDA guidance of below 1x withdrawn; Ultravolt capex above the Rs 1,800 cr plan. Proposed new thesis: not needed.
