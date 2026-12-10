# RITES: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**RITES Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/RITES/`.

- **infra** (SCTR_0005): universe; sub-sector **rail_govt** (from universe.csv)
- **infra candidate status: override.** ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.34 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 8,945 cr; rank (trading universe) 635; GICS Research & Consulting Services; last results 2026-11-04.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 2,662 cr | 658 cr | 24.7 | 516 cr | 10.77 | 21.2 | 0.01 | 310 cr | 168 cr |
| 2023 | 2,628 cr | 678 cr | 25.8 | 542 cr | 11.63 | 21.3 | 0.00 | 735 cr | 599 cr |
| 2024 | 2,453 cr | 583 cr | 23.8 | 455 cr | 9.56 | 17.5 | 0.00 | 106 cr | -32 cr |
| 2025 | 2,196 cr | 453 cr | 20.6 | 385 cr | 8.00 | 14.7 | 0.00 | 651 cr | 519 cr |
| 2026 | 2,415 cr | 500 cr | 20.7 | 410 cr | 8.54 | 15.4 | 0.00 | 166 cr | 104 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 405 cr; 1y / 3y TTM NI CAGR -1.401 / -5.561; quality comment: valid data
- Net cash Rs 3,301 cr at 31-Mar-26 (total debt 7 - cash 3,308, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 3,429 cr at 30-Sep-26; gross debt FY21 37, FY22 28, FY23 5, FY24 8, FY25 9, FY26 7. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.34; P/E 22.1 vs GICS industry-group (Commercial  & Professional Services) median 20.6: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 20.6 / 18.0
- Estimates: FY1 revenue growth 10.638; FY1 / FY2 EPS growth 7.267 / 22.737
- Price: close 186.12; change 1m / 3m / 6m / 1y -1.1% / -14.0% / -6.8% / -21.5%; distance from 52-week high -27.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 72.20% (0.00 pp), MF 2.34% (0.02 pp), FII 3.38% (-0.05 pp), pledged n/a%
- Street: 3 recommendations, buy ratio 1 (3m ago 0.75)
- Quant percentiles: quality 79.442, STG 23.4824, LTG 2.6746, value 74.7801, RS 1y 18.2812, momentum 20.7715; bottom-quintile: stg [cutoff: 1.1653, got: 1.1405], ltg [cutoff: 0.638753, got: 0.500211], rs1yr [cutoff: 0.7344, got: 0.667], momentum [cutoff: 0.70165, got: 0.6528], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 2.3401],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 2.3401],       in_psu, stg_score [cutoff: 1.1653, got: 1.1405], ltg_score [cutoff: 0.638753, got: 0.500211], rs1yr_score [cutoff: 0.7344, got: 0.667], momentum_score [cutoff: 0.70165, got: 0.6528], .
Liquidity: avg Rs 43.5101 cr/day; % days 100; one-mil % 0.2298; max 2.7261.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/RITES/quarterly.csv` <- https://www.screener.in/company/RITES/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 109 vs workbook 100.09; Mar 2025: screener 141 vs workbook 132.71; Jun 2025: screener 91 vs workbook 80.1; Sep 2025: screener 109 vs workbook 98.21 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 541.0 | -7.0 | 106.0 | 20.0 | 22.0 | 111.0 | 82.0 | 1.52 |
| Dec 2024 | 576.0 | -16.0 | 117.0 | 20.0 | 44.0 | 144.0 | 109.0 | 2.08 |
| Mar 2025 | 602.0 | -6.0 | 186.0 | 31.0 | 27.0 | 195.0 | 141.0 | 2.76 |
| Jun 2025 | 490.0 | 1.0 | 114.0 | 23.0 | 24.0 | 122.0 | 91.0 | 1.67 |
| Sep 2025 | 549.0 | 1.0 | 130.0 | 24.0 | 35.0 | 146.0 | 109.0 | 2.04 |
| Dec 2025 | 609.0 | 6.0 | 142.0 | 23.0 | 30.0 | 154.0 | 115.0 | 2.12 |
| Mar 2026 | 768.0 | 28.0 | 168.0 | 22.0 | 35.0 | 186.0 | 139.0 | 2.7 |
| Jun 2026 | 532.0 | 9.0 | 115.0 | 22.0 | 33.0 | 131.0 | 98.0 | 1.81 |
| Sep 2026 | 557.0 | 1.0 | 122.0 | 22.0 | 27.0 | 131.0 | 97.0 | 1.79 |

## 3. Return since the last rebalance

- infra: -9.6% (2026-09-16 -> 2026-12-03); vs benchmark -16.4 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/RITES/Q2FY27/`)

Call: 2026-11-13; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89593.pdf

**Summary**

Management described a muted second quarter, with a few revenue milestones slipping by 10–15 days into Q3 and weighing on both revenue and earnings, but it said execution remained on plan and the underlying full-year trajectory was unchanged. The company reaffirmed its FY27 outlook for double-digit consolidated top-line growth and said it still expects to exceed last year’s profits, despite the softer quarter and a planned Q4 pay commission provision. Margin performance stayed within comfort ranges, with consolidated EBITDA margin at 22% and PAT margin at 17% for Q2/H1, although management noted that mix effects, especially between turnkey and export work, were pressuring quarterly profitability and that margins should improve as export deliveries pick up in the second half. The first Bangladesh coach rake was delayed by 10–12 days, pushing revenue recognition later, while Mozambique locomotives are being advanced ahead of schedule and the Sri Lanka order is progressing. Management also highlighted a stronger quality assurance business and early traction in renewable consultancy, while acknowledging that the order book is now more than 60% competitive, making 25%+ EBITDA margins no longer feasible.

**Positives**

- **Full-Year Growth and Execution Momentum Remain Intact**: Despite a muted Q2 caused by revenue milestones slipping by roughly 10 to 15 days into Q3, management repeatedly said the underlying execution plan remains intact and the company is still on track for the full-year guidance reiterated after Q1. The business expects H2 to be materially stronger than H1, supported by faster execution across export rolling stock and turnkey work, and management continues to guide for double-digit top-line growth on a consolidated basis. The company also highlighted sustained order-winning momentum at roughly one order per day, reinforcing confidence in the current-year growth trajectory.
- **Margins Are Holding Above Internal Guardrails**: Consolidated EBITDA margin of 22% and PAT margin of 17% for Q2/H1 remained above the company’s stated red-line thresholds of 18% to 20% for EBITDA and 15% to 16% for PAT. Management said these levels are not expected to be breached on a quarterly, half-yearly, or annual basis, indicating that profitability remains protected even amid temporary mix pressure from higher turnkey contribution and lower export bookings. As export deliveries pick up in the second half, management expects the margin profile to improve further.
- **Export Rolling Stock Execution Is Accelerating**: The company’s export locomotive business is showing strong operational progress, with the first Bangladesh rake delivered after a short delay and expected to enter service shortly. Management said the initial delivery should help streamline design, manufacturing, and acceptance for subsequent rakes, which should speed up future deliveries. In Mozambique, the five-locomotive order valued at about INR 150 crores is being stepped up for earlier completion, with the first unit targeted for Q4 and the full order expected by H1 of the next fiscal year at the latest, well ahead of the contractual timeline. The broader African developmental program of around 20 locomotives is also expected to convert into a steadier delivery pipeline and future order flow.
- **Turnkey and Consultancy Growth Pipeline Is Strengthening**: Turnkey and consultancy activity remains a strong source of future growth, with management expecting both segments to contribute more meaningfully in H2. Turnkey revenue was already more than INR 100 crores higher year over year in H1, while the turnkey order book was described as young, with most orders only 12 to 18 months old, suggesting further execution acceleration as projects mature. In consultancy, fresh order inflow is now more than 70% competitive across segments, and management believes this market-based mix supports at least double-digit consultancy revenue growth in the near future.
- **Quality Assurance Vertical Has Recovered and Expanded**: The quality assurance business has undergone a meaningful turnaround after shifting from nomination-based work to a competitive model, with management saying both revenue and profitability have improved significantly over the last two years. Revenue contribution from the vertical rose by more than 15% year over year in the quarter, reflecting strong recovery momentum. The business is also broadening its client base beyond Indian Railways into non-railway areas such as renewable energy items, PCs and tablets, and safety-critical railway components, while recent AI-based inspection tool orders add a new growth vector and support the expectation that the revival trend will continue.
- **Renewables and International Consultancy Open a New Growth Avenue**: The company is actively diversifying into renewable energy and net-zero consultancy through REMCL, supported by a recent MOU with the International Solar Alliance that could create international consultancy opportunities. Over the last six months, the business has won around 7 to 8 orders and built an order book of roughly INR 10 crores, with some revenue already recognized in Q2. Management expects this new platform to become a meaningful contributor to both revenue and profitability by the end of the current fiscal year and into next year, adding an additional growth channel beyond the core rail business.
- **Core Rail Order Intake Remains Healthy**: The company continues to win a large number of orders across its core railway consultancy and rail infrastructure verticals, including alignment studies, bridge and tunnel design, quality assurance, and related services. Fresh rail infrastructure orders were received during the quarter and even in the latest month, showing sustained momentum in the rail segment. Management said there is no slowdown in tendering or award activity and emphasized that all verticals are still receiving orders from the rail sector, supporting a strong medium-term revenue base.
- **Order Book and Institutional Scale Support Visibility**: Management reiterated its goal of reaching a INR 10,000 crore order book while continuing to win business at a pace of about one order per day. The company said the guidance issued at the start of the fiscal year and reaffirmed after Q1 remains unchanged, and it expects faster execution in H2 to stay on track. It also noted that its only subsidiary and one JV are performing extremely well, adding further confidence in the stability and quality of the business structure.

**Negatives**

- **Execution Delays and Deferred Revenue Recognition**: Quarterly performance was muted because several key revenue milestones slipped by 10 to 15 days into the next quarter, which reduced both topline and profit in Q2 and weighed on year-on-year comparisons for both Q2 and the half year. The delay also affected export-related recognition, including the first Bangladesh coach rake, which was delivered about 10 to 12 days later than planned due to final checks and third-party inspection. Although management expects the timing impact to unwind in later quarters, the immediate effect was weaker reported revenue and margins, with some revenue and profit pushed out of the current period.
- **Margin Compression from Competitive Order Mix**: Margins are under structural pressure as the order book and fresh inflows have shifted decisively toward competitive bidding rather than nomination-based work. Management said the book is now more than 60% competitive and new inflows are roughly 70% plus competitive, making a return to the 25% plus EBITDA margins seen several years ago no longer feasible. The quarter also saw an adverse mix from higher turnkey contribution and the absence of export bookings, with turnkey revenue rising by about INR 70 crores year over year while export revenue fell by about INR 60 crores, reducing profitability. The company now appears focused on defending an EBITDA floor of around 20% and PAT around 15% rather than restoring earlier margin levels.
- **Near-Term Cost Headwinds from Pay Commission Provisioning**: The company expects a substantial provisioning burden to begin in Q4 for the 8th Pay Commission impact, with the charge effective from 1 January 2027 and recognized quarterly until final recommendations are approved. Management indicated that calculations are already underway and that the expense will be material, creating a near-term earnings headwind. This adds a new recurring cost burden at a time when margins are already under pressure from a more competitive business mix, increasing the risk of further profit dilution in upcoming quarters.
- **Weakness and Uncertainty in Certain Export and JV Opportunities**: Not all growth initiatives are progressing smoothly. The proposed JV with NICC has stalled and is not materializing after advanced-stage discussions, leaving that opportunity on hold. In addition, the earlier Africa JV is being closed because no fresh projects have been inducted for some time, indicating limited progress in that channel. While some export orders remain active, the delayed Bangladesh delivery and the fact that other projects such as Sri Lanka are still at the L1 stage show that execution and conversion risk remain present in the overseas pipeline.
- **Potential Macro and Budget Execution Risk**: There is an external risk that elevated crude prices and broader macro conditions could slow rail tender awards or constrain full deployment of the railway budget. Although this was raised as a question rather than confirmed deterioration, it represents a credible downside risk for future order inflow and project execution. If tendering activity slows or budget utilization weakens, it could further pressure growth and delay revenue conversion in an already competitive environment.

**Plans / guidance**

- Management expects FY27 consolidated operating revenue to grow in double digits, with H2 execution and revenue recognition to accelerate after a 10–15 day slip of some milestones into Q3.
- The company expects exports and turnkey work to contribute more strongly in H2 than in H1, supported by zero export booking in Q2/H1, more than INR 100 crores of year-over-year turnkey growth in H1, and a young turnkey order book of about INR 4,500 crores placed 12 to 18 months ago.
- Management expects export deliveries to pick up in H2 and said margins should improve modestly as the mix shifts away from turnkey work and toward higher-profitability exports, while still staying within the disclosed EBITDA and PAT guardrails.
- The company expects consolidated EBITDA margins to remain within 18–20% and PAT margins within 15–16% on quarterly, half-yearly, and annual bases, despite mix-related volatility and a substantial Q4 pay commission provision.
- Management expects provisioning for the 8th Pay Commission impact to begin in Q4, be recognized quarterly until final recommendations are approved, and take effect from 1 January 2027.
- For the Bangladesh coach order, management expects the first rake to enter service shortly, at least two more rakes to be delivered across Q3 and Q4, and the remaining seven rakes to move faster after the second rake and be completed in the next financial year (FY28).
- Management expects the pace of execution on the Bangladesh order to improve after the second rake as design, manufacturing, and acceptance processes become streamlined.
- The Mozambique export order for five locomotives, worth about INR 150 crores, is being accelerated, with the first locomotive targeted for Q4 readiness and the full order expected to be completed by H1 of the coming fiscal year at the latest, ahead of the contractual timeline.
- Management expects around 20 locomotives across multiple African geographies to be treated as developmental orders, with two units already ready to ship in the coming months and the program expected to lead to a steadier pipeline of future deliveries and new orders next year once prototypes stabilize.
- The Sri Lanka export order is at L1 for about $41 million, or roughly INR 400 crore, and management expects it to convert into a formal LOA soon, with delivery targeted within 12 months of LC opening for five PMU sets of seven coaches each.
- Management expects consultancy revenue to move toward at least double-digit growth in the near future, although it said upper double-digit growth is difficult in the immediate term.
- The company expects the quality assurance vertical’s revival trend to continue after completing its business reengineering, with the segment expanding across railway and non-railway clients.
- Management expects renewable energy and international consultancy at REMCL to become a substantial contributor to both the top line and bottom line by the end of this fiscal year and into next year, supported by an order book of roughly INR 10 crore and 7–8 orders won over the last six months.
- The company expects to continue winning business at roughly one order per day and is targeting an order book of INR 10,000 crore.
- Management reiterated that full-year guidance remains unchanged, including double-digit revenue growth, 18–20% consolidated EBITDA margins, 15–16% PAT margins, and an expectation to exceed last year’s profits despite the Q4 pay commission provision.

**Delivered this quarter (executed actions)**

- Management reported that Q2 performance was muted because 2 to 3 revenue milestones slipped by 10 to 15 days into Q3, which weighed on both topline and bottom line, while EBITDA margin was 22% and PAT margin was 17% on a consolidated basis, above the company’s stated red-line ranges of 18% to 20% for EBITDA and 15% to 16% for PAT.
- A higher turnkey contribution and no export bookings in the quarter reduced margins, with turnkey revenue up about INR 70 crores year over year and export revenue down about INR 60 crores.
- The first Bangladesh coach rake was delivered after a 10 to 12 day slip from the original Q2 target due to final checks and third-party inspection, and the company said this delayed both Q2 revenue and profit recognition; the rake has now been completed and is being put into service.
- The Bangladesh export order remains partially outstanding, with 9 rakes, or roughly 182 coaches, still to be delivered after 18 coaches were delivered in the first rake.
- Management said the remaining Bangladesh rakes should be delivered faster after the first unit, while export revenue will continue to be recognized only upon final dispatch.
- The company said the Mozambique export order comprises 5 locomotives valued at about INR 150 crores, with the first locomotive targeted for Q4 and the full order expected to be completed by H1 of the coming fiscal year, ahead of the contractual schedule.
- Two developmental locomotives for Africa, converted from broad gauge to Cape gauge, are ready and will be shipped in the coming months as first trial units.
- Management said consultancy revenue has grown at a single-digit pace over the last 2 to 3 years, but fresh order inflow is now more than 70% competitive across quality assurance, project consultancy, and international consultancy, indicating a more market-based order intake mix.
- The company said regular employee strength has remained broadly stable because nearly 100 new hires offset a heavy wave of superannuation, while contract staff increased to support project deployment amid an all-time-high order book and fresh order inflow of more than one order per day.
- The quality assurance vertical delivered more than 15% year-over-year growth in revenue contribution this quarter and has improved profitability over the last 2 years after shifting from nomination-based work to a competitive model.
- Quality assurance expanded across Indian Railways and non-Railway clients, including inspections for renewable energy items, PCs and tablets, safety-critical railway components such as axles and rails, and AI-based rail inspection tools.
- REMCL signed an MOU with the International Solar Alliance, began pursuing renewable energy and net-zero consultancy opportunities through EOIs, won around 7 to 8 orders over the last 6 months, built an order book of roughly INR 10 crores, and started recognizing some revenue in Q2.
- RITES continued to win a large number of orders across railway consultancy verticals, including alignment studies for fresh corridors, passenger and freight projects, bridge and tunnel design, quality assurance, and rail infrastructure work, with fresh rail infra orders received during the quarter and in the latest month.
- Management said the company has only one subsidiary, REMCL, and one JV with SAIL Kulti, both performing well, while the RITES Africa JV is being closed because no fresh projects have been inducted for some time.

**Previous quarter (Q1FY27) summary, for comparison**

Management said the quarter was broadly in line with the company’s FY27 roadmap, with consolidated growth of roughly 9–10% at the top line and about 8% at the bottom line, supported by conversion of the prior year’s record order book. The tone was confident but measured: while order intake remained strong, with 128 orders worth INR 670 crore and the order book rising to INR 9,450 crore, management stressed that the balance of the year will depend on stronger sequential execution and continued progress toward the INR 10,000 crore target. A major focus was exports, where timing has shifted: the Bangladesh coach order will be recognized when full rakes are shipped, so the first dispatch is now expected in about 10 days and revenue is likely to move into Q2, while completion of the larger 10-rake, 200-coach order is now expected only in the next financial year. Management also noted limited visibility on Mozambique locomotive deliveries, though clearer timing should emerge by end-Q2. Margin resilience was another emphasis, with EBITDA margin at 22% and PAT margin near 17%, even as competitively bid work, travel costs and pay revision pressures weigh on costs.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 7.8 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Capital goods / EPC — rail engineering & consultancy

**MGS (management narrative): 7** (previous 7)
- FY27 outlook reaffirmed: management guided to double-digit consolidated revenue growth and to exceed last year’s profits despite a Q4 pay-commission provision
- Concrete execution progress in exports: first Bangladesh rake delivered (after a 10–12 day slip), with 9 rakes (~182 coaches) remaining and subsequent rakes expected to move faster
- Mozambique order (~INR 150 cr for 5 locomotives) being accelerated ahead of contractual schedule — first unit targeted for Q4 and full order by H1 next fiscal
- Sri Lanka export order at L1 of ~$41m (~INR 400 cr), with management expecting LOA conversion soon and 12‑month delivery post LC opening
- Margins remain within stated guardrails (Q2/H1 consolidated EBITDA 22%, PAT 17%), with management expecting H2 margin improvement as export deliveries pick up
- Order intake momentum sustained (management cites roughly one order per day) and an order-book aspiration of INR 10,000 cr providing visibility

**RSS (risks from the call): 6** (previous 7)
- Structural margin compression risk acknowledged: order book now >60% competitive and new inflows ~70%+ competitive; management says 25%+ EBITDA margins are no longer feasible
- Quarterly mix pressure: turnkey revenue up ~INR 70 cr YoY while export revenue down ~INR 60 cr, weighing on profitability
- Execution timing slippage: multiple revenue milestones slipped 10–15 days into Q3, deferring revenue/profit recognition
- Material cost headwind ahead: Q4 start of provisioning for the 8th Pay Commission, recognized quarterly until final recommendations, expected to be substantial
- Stalled/closed JV avenues (NICC JV not materializing; Africa JV being closed) signal uncertainty in parts of the overseas growth channel
- Mitigation/containment articulated but not fully proven: management targets EBITDA 18–20% and PAT 15–16% floors and expects H2 export pickup to support margins; still expects to exceed last year’s profits

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for RITES in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 7)
- no broker score for RITES in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 7** (previous 8)
- Project cost revision for a South Central Railway job increased from Rs 979.6 million to Rs 1.55 billion (2026-09-22) — a clear, quantified scope uplift on an existing RITES project that directly raises revenue potential and anchors the score
- MoU with National Mission for Clean Ganga (2026-11-17) for DPRs, tender documentation, and engineering services — company-specific partnership that expands pipeline, though MoU-stage (non-binding)
- MoU with NHIDCL for highway/infrastructure projects (2026-09-23) — credible collaboration avenue that reinforces business prospects but remains pre-order
- Submission of revised DPR for the Rs 12,000 crore Prayagraj Metro (2026-10-22) — company-specific milestone that could lead to downstream work, albeit awaiting approvals

**NNS (news negatives): 10** (previous 10)
- No articles met the negative-margin filter (margin ≤ −0.2) — the news window lacks company-specific negative developments of press-noted severity
- No enforcement action, fraud/accounting allegations, or default/bankruptcy reported in any item — no auto-cap triggers
- JV with NICC Infrastructure Construction will not materialize (2026-11-04), but it appeared within dividend announcements and reads as a minor, non-core setback rather than a severe issue
- Closure initiation of subsidiary RITES (Afrika) Proprietary (2026-09-25) appears administrative and bounded; no sanctions or operational restrictions indicated
- Share price uptrend clarification (2026-10-15) states movement was market-driven without a negative business event — not a company-specific risk

## 6. Broker reports (S3 `aiBrokerReport_output/RITES/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Buy TP 275; Axis Direct: Buy TP 250; PL Capital (Prabhudas Lilladher): Buy TP 267

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/RITES/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-17 [MoU with National Mission for Clean Ganga; +0.8/-0.1]: RITES Ltd has signed a Memorandum of Understanding (MoU) with the National Mission for Clean Ganga (NMCG). This collaboration involves RITES providing services related to Detailed Project Reports (DPRs), tender document preparation, and project engineering services for NMCG initiatives.
- 2026-11-04 [Q2 Financial Performance; +0.0/-0.0]: RITES Ltd reported its Q2 consolidated financial results, with a net profit of INR 861.8 million and revenue from operations of INR 5,568.3 million.
- 2026-11-04 [Interim Dividend Declaration and JV Status; +0.7/-0.0]: RITES Ltd declared a second interim dividend of 1.90 Rupee per share. Concurrently, a previously proposed joint venture with NICC Infrastructure Construction will not materialize.
- 2026-10-22 [Prayagraj Metro DPR Submission & Project Update; +0.6/-0.0]: RITES Limited, a PSU under the Ministry of Railways, has submitted a revised Detailed Project Report (DPR) for the Prayagraj metro rail network to the Uttar Pradesh Metro Rail Corporation (UPMRC). This estimated Rs. 12,000 crore project includes two corridors, with the second corridor extended to the airport to improve connectivity, and a proposed multimodal transport hub at Parade. RITES conducte
- 2026-10-15 [RITES Share Price Uptrend & Market-Driven Movement; +0.6/-0.0]: RITES shares have shown a significant uptrend, gaining 12% in five sessions and over 9% intraday, accompanied by a spurt in trading volume. The company clarified to the BSE that this movement is purely market-driven and not attributable to any specific company announcement, indicating the rise is more technical than fundamental.
- 2026-10-15 [Upcoming Board Meeting for Q2/H1 FY27 Results & Interim Dividend; +0.3/-0.0]: RITES Ltd's board is scheduled to convene on November 4th to consider and approve the unaudited standalone and consolidated financial results for the quarter and half-year ended September 30, 2026. Additionally, the board will deliberate on the declaration of the second interim dividend for the financial year 2026-27.
- 2026-09-30 [RITES' Engagement in Uruguay's Railway Network Development; +0.85/-0.05]: RITES Ltd. is in discussions with Uruguay's railway agency (AFE) to develop a long-term plan for rebuilding and expanding Uruguay's 500 km railway network. This initiative aims to reconnect industrial centers with ports and develop rail links across the country, driven by Uruguay's growing cellulose industry and the President's 2030 target for a functioning system. RITES has been requested to prov
- 2026-09-25 [Closure of RITES (Afrika) Proprietary; +0.05/-0.05]: RITES Ltd's board has approved the initiation of the closure process for its subsidiary, RITES (Afrika) Proprietary.
- 2026-09-23 [MoU with NHIDCL for Infrastructure Projects; +0.7/-0.1]: RITES Ltd has signed a Memorandum of Understanding (MoU) with the National Highways and Infrastructure Development Corporation Limited (NHIDCL) for highway and infrastructure projects. This agreement indicates potential new business and collaboration opportunities for RITES Ltd in the infrastructure sector.
- 2026-09-23 [MoU with NHIDCL for Infrastructure Projects; +0.7/-0.1]: RITES Ltd has signed a Memorandum of Understanding (MoU) with the National Highways and Infrastructure Development Corporation Limited (NHIDCL) for highway and infrastructure projects. This agreement indicates potential new business and collaboration opportunities for RITES Ltd in the infrastructure sector.
- 2026-09-22 [Project Cost Revision; +0.9/-0.05]: RITES Ltd has announced a significant upward revision in the cost of a project undertaken for the South Central Railway. The project's value has been increased from 979.6 million Rupees to 1.55 billion Rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order book** (infra / rail_govt): order book / TTM revenue; nomination vs competitive. Source: PPT
- **Execution** (infra / rail_govt): revenue vs guide; wagon/coach deliveries. Source: PPT, concall
- **Margin** (infra / rail_govt): EBITDA margin vs history. Source: quarterly_pnl

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

