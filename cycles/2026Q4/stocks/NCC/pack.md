# NCC: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**NCC Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NCC/`.

- **infra** (SCTR_0005): held, start weight 6.54%; sub-sector **epc** (from universe.csv)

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
- P/B 1.02; P/E 11.1 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth 12.584; FY1 / FY2 EPS growth  / 
- Price: close 128.45; change 1m / 3m / 6m / 1y 12.2% / -12.3% / -12.8% / -25.1%; distance from 52-week high -25.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 23.19% (0.10 pp), MF 14.38% (0.24 pp), FII 10.45% (-0.84 pp), pledged 0.88%
- Street: 10 recommendations, buy ratio 0.8 (3m ago 0.636363636363636)
- Quant percentiles: quality 29.6623, STG 27.476, LTG 42.9421, value 97.0674, RS 1y 12.8125, momentum 14.2433; bottom-quintile: rs1yr [cutoff: 0.7344, got: 0.6276], momentum [cutoff: 0.70165, got: 0.5877], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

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

- infra: -7.0% (2026-09-16 -> 2026-12-03); vs benchmark -13.7 pp; contribution -0.46 pp; peers (14) -2.2%; sub-sector -8.9 pp; stock-specific -4.8 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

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

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / epc): YoY; vs the FY inflow guide. Source: PPT, concall
- **Order book and book-to-bill** (infra / epc): order book / TTM revenue; share from government and from slow-moving projects. Source: PPT
- **Revenue growth vs guidance** (infra / epc): execution vs the FY guide. Source: quarterly_pnl, PPT
- **EBITDA margin vs guidance** (infra / epc): core EPC margin. Source: quarterly_pnl
- **Working capital** (infra / epc): NWC % of revenue; government receivables; arbitration claims. Source: PPT, balance sheet
- **Net debt** (infra / epc): standalone net debt trend. Source: PPT (half-year balance sheet); DB net debt at FY-end (same date)

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

