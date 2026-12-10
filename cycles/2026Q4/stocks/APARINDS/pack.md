# APARINDS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**APAR Industries Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/APARINDS/`.

- **infra** (SCTR_0005): held, start weight 9.50%; sub-sector **cables_wires** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **cables** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 58,629 cr; rank (trading universe) 172; GICS Industrial Conglomerates; last results 2026-10-29.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 9,320 cr | 454 cr | 4.9 | 257 cr | 67.04 | 16.5 | 0.19 | 244 cr | 113 cr |
| 2023 | 14,352 cr | 1,158 cr | 8.1 | 638 cr | 166.94 | 32.3 | 0.17 | 698 cr | 451 cr |
| 2024 | 16,153 cr | 1,426 cr | 8.8 | 825 cr | 212.20 | 27.0 | 0.12 | -283 cr | -614 cr |
| 2025 | 18,581 cr | 1,450 cr | 7.8 | 821 cr | 204.42 | 19.6 | 0.13 | 1,291 cr | 781 cr |
| 2026 | 22,902 cr | 1,715 cr | 7.5 | 977 cr | 250.45 | 19.7 | 0.18 | 968 cr | 231 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,377 cr; 1y / 3y TTM NI CAGR 46.580 / 20.659; quality comment: valid data
- Net debt Rs 87 cr at 31-Mar-26 (total debt 956 - cash 868, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,665 cr at 30-Sep-26; gross debt FY21 325, FY22 320, FY23 376, FY24 476, FY25 585, FY26 956. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 10.87; P/E 42.6 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 33.8 / 34.1
- Estimates: FY1 revenue growth 27.059; FY1 / FY2 EPS growth 18.826 / 17.576
- Price: close 14,001.00; change 1m / 3m / 6m / 1y -10.7% / -19.5% / 3.4% / 52.9%; distance from 52-week high -27.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 55.42% (-2.34 pp), MF 20.98% (-0.39 pp), FII 12.55% (1.80 pp), pledged n/a%
- Street: 8 recommendations, buy ratio 0.75 (3m ago 0.625)
- Quant percentiles: quality 72.0999, STG 80.8307, LTG 57.9495, value 46.6276, RS 1y 87.6562, momentum 52.2255; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.107], change_3m [cutoff: -0.17797, got: -0.1953], .
Liquidity: avg Rs 236.5572 cr/day; % days 93.2203; one-mil % 0.0423; max 0.1292.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/APARINDS/quarterly.csv` <- https://www.screener.in/company/APARINDS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 4645.0 | 18.0 | 357.0 | 8.0 | 33.0 | 257.0 | 194.0 | 48.27 |
| Dec 2024 | 4716.0 | 18.0 | 356.0 | 8.0 | 34.0 | 238.0 | 175.0 | 43.55 |
| Mar 2025 | 5210.0 | 17.0 | 455.0 | 9.0 | 20.0 | 340.0 | 250.0 | 62.24 |
| Jun 2025 | 5104.0 | 27.0 | 452.0 | 9.0 | 25.0 | 353.0 | 263.0 | 65.45 |
| Sep 2025 | 5715.0 | 23.0 | 465.0 | 8.0 | 23.0 | 341.0 | 252.0 | 62.66 |
| Dec 2025 | 5480.0 | 16.0 | 452.0 | 8.0 | -17.0 | 288.0 | 209.0 | 52.01 |
| Mar 2026 | 6603.0 | 27.0 | 496.0 | 8.0 | 12.0 | 329.0 | 253.0 | 63.09 |
| Jun 2026 | 6591.0 | 29.0 | 758.0 | 11.0 | 34.0 | 623.0 | 467.0 | 116.36 |
| Sep 2026 | 6931.0 | 21.0 | 721.0 | 10.0 | 61.0 | 597.0 | 447.0 | 106.83 |

## 3. Return since the last rebalance

- infra: -8.2% (2026-09-16 -> 2026-12-03); vs benchmark -14.9 pp; contribution -0.78 pp; peers (7) -15.3%; sub-sector -22.0 pp; stock-specific 7.1 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -11.8% (2026-09-17 -> 2026-12-03); vs benchmark -17.9 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/APARINDS/Q2FY27/`)

Call: 2026-11-04; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88273.pdf

**Summary**

Management described a quarter of strong growth and record profitability, tempered by timing delays in exports and conductor volumes. Consolidated revenue for Q2 FY27 rose 21.3% year over year to INR 6,931 crores, while half-year revenue reached its highest level, alongside H1 EBITDA of INR 1,602 crores and PAT of INR 915 crores. Margins improved across businesses despite weaker export recognition and input-cost inflation, helped by all segments and especially the oil division, while EBITDA margin for the half year expanded to 10.8%. The order book also set a record at INR 12,025 crores, supported by INR 4,725 crores of new orders in the quarter, including meaningful wins from utility customers in the U.K. and U.S. Management emphasized transmission policy tailwinds in India and the U.S. as longer-term demand drivers, and highlighted data center-led demand in cables. At the same time, roughly INR 800 crores of DDP shipments remained in transit and conductor volumes were hit by clearance and award delays. Near term, management expects a clearer export picture in Q3 and said conductor volumes should bottom out next quarter before improving in Q3 and Q4.

**Positives**

- **Record Revenue Growth and Half-Year Performance**: The company delivered strong top-line expansion in Q2 FY27, with consolidated revenue reaching INR 6,931 crores, up 21.3% year over year and 5.2% sequentially. Domestic revenue was especially strong, growing 34.3% to 35.5% year over year across the inputs, and half-year revenue reached INR 13,522 crores, which management described as the highest-ever half-year revenue performance. The results indicate broad-based business momentum and a strong operating base heading into the second half.
- **Margin Expansion and Strong Profitability Improvement**: Profitability improved significantly across the business, supported by better operating leverage, richer mix, and stronger execution. EBITDA after open-period forex adjustments rose 57.8% year over year to INR 787 crores, with margin improving to 11.4% from 8.7%, while net profit increased 77.8% to INR 447 crores and PAT margin expanded to 6.5%. On a half-year basis, EBITDA increased 60.2% to INR 1,602 crores and PAT rose 77.7% to INR 915 crores, underscoring a clear earnings-upgrade trend.
- **Strong Order Book and Execution Visibility**: The company ended the quarter with a record order book of INR 12,025 crores, and new orders in Q2 FY27 rose 82% year over year to INR 4,725 crores. Management said a large portion of the backlog will execute over the next 18 months, with about 25% staggered over the next 2 to 3 months, which provides strong near-term visibility and supports expectations for a stronger second half. Execution of older transmission contracts also reached an all-time high, reinforcing the quality and convertibility of the backlog.
- **Premiumization and Higher-Value Product Mix**: The business is steadily moving toward more premium and specialized products, which should support better margins over time. Management highlighted a high premium mix in both quarters, specialized conductor wins such as Z-shaped products, and turnkey OPGW projects that use advanced technology. This shift toward higher-specification offerings is helping protect profitability and differentiate the company in more demanding applications and markets.
- **Data Center-Led Growth Opportunity**: Data centers have emerged as a major growth engine for the cable business, with nearly INR 1,000 crores of orders tied to Google and Amazon-related projects and a broader pipeline still developing. The cable business is on track for about 25% year-on-year growth, and management expects U.S. data center work to provide a better margin profile than comparable Indian business because of higher specifications and greater complexity. This creates a meaningful medium-term opportunity as AI and GPU-driven infrastructure demand expands.
- **Transmission Market Tailwinds in India and the U.S.**: The external demand environment is becoming more supportive for transmission-related products, particularly reconductoring and grid upgrades. India added 8,775 circuit kilometers of transmission lines and 671,815 MVA of transformation capacity, while policy measures such as new intrastate transmission approvals and CEA reliability rules are expected to accelerate future investment. In the U.S., the DOE’s PAT program with about USD 1.9 billion of funding and 31 projects across 26 states should also support long-term demand for reconductoring, rebuilding, and grid-enhancing technologies.
- **Balanced Growth Outlook in HTLS and CTC**: The HTLS and CTC businesses both have constructive medium-term demand outlooks, supported by regulatory changes, broader applications, and expanding use cases. Management said HTLS demand remains strong and that the addressable market is growing despite competition, while CTC demand is rising due to its performance advantages and possible expansion into more transformer applications. The company’s position as a leading global HTLS player and its early export traction in CTC support further growth potential.
- **Financial Strength and Improved Balance Sheet Flexibility**: The successful INR 2,500 crores QIP strengthened the balance sheet and provides flexibility to fund working capital, support growth initiatives, and lower borrowing costs. The capital raise also triggered a one-notch credit rating upgrade from AA negative to AA, which should improve access to larger finance limits and enhance financial resilience. This adds a positive financing backdrop to the company’s operating growth.
- **Strong Near-Term Outlook and Confidence in FY27**: Management expressed confidence that business trends remain strong and that the remainder of FY27 looks bullish, supported by strong order books across the conductor, cable, and oil divisions. The company expects delayed DDP shipments and other in-transit products to be recognized in Q3, which should improve the reported revenue picture, while conductor volumes are also expected to strengthen in the second half. The overall tone points to continued momentum, improving realization timing, and a supportive medium-term demand backdrop.

**Negatives**

- **Shipment Timing Delays and Revenue Recognition Slippage**: The quarter was negatively affected by large volumes of conductors and cables that remained in transit under DDP arrangements, delaying revenue recognition and distorting reported export performance. This issue was substantial, with roughly INR800 crores of product in transit and another large amount of cable inventory still unrecognized, which lowered reported U.S. sales by as much as 29.7% in one period and 50% in another comparison. The same timing problem also reduced the export contribution mix and made reported growth look weaker than underlying dispatch activity, creating near-term volatility in top-line recognition and a risk that reported results remain uneven until the delayed shipments are booked in later periods.
- **Input Cost Inflation and Margin Pressure**: The business continued to face severe inflation in key inputs, including copper, aluminum, steel, base oils, and freight, with the pressure persisting across multiple quarters. Management cited aluminum premiums at a four-year high, copper and aluminum price spikes, steel cost inflation in tower manufacturing, and freight rates in some regions rising two to three times, all of which can quickly erode profitability, especially on lower-margin work. Although the company has tried to protect margins through selective business choices and pricing discipline, the environment still creates a direct risk to margins, customer affordability, and operating leverage.
- **Volume Weakness from Delays, Constraints, and Selective Sales**: Underlying volumes were under pressure despite stronger revenue and profitability, reflecting both operational delays and deliberate restraint in sales. The half-year showed an approximately 8% decline in overall volume, blamed on delayed manufacturing clearances, postponed conductor order awards, and logistics or plant-related constraints, while the oil business also saw a roughly 20% drop in quarterly volumes as the company limited sales exposure and managed working capital tightly. This indicates that growth is not purely demand-driven and that near-term throughput may remain constrained by execution timing, customer cash flow, and a cautious approach to selling into volatile markets.
- **Execution Disruptions and Project Timing Risk**: Operational execution was disrupted by external and customer-related delays, reducing the company’s ability to convert demand into shipments on schedule. Heavy rains in Silvassa cut effective capacity in the CTC complex by about 20 days in the quarter, limiting dispatches, while transformer customer expansions were delayed and pushed out the expected volume ramp from recent capex. In addition, TBCB projects face a finite 36-month execution window and strict delay penalties, which means any slippage in project award or implementation timing can quickly become a financial and operational burden.
- **Competitive Pressure and Margin Erosion Risk**: Competition is intensifying in both conventional and premium conductor and cable markets, reducing the company’s ability to rely on pricing power in all segments. Chinese exporters retain a cost advantage in standard products because of the Shanghai Metal Exchange-LME arbitrage, while new entrants with EPC or downstream integration are making parts of the domestic market less accessible. Even in premium HTLS and specialized products, the company must depend on superior engineering, quality, and execution to defend share, and domestic margins may soften as added capacity improves supply and reduces scarcity-driven leverage.
- **Oil Segment Volatility and Conservative Operating Discipline**: The oil business remains highly volatile, with profitability and volumes being shaped by rapidly changing base oil prices, refinery feedstock changes, and customer credit constraints. Management has tightened exposure limits, restricted sales to customers with weaker payment capacity, and prioritized higher-quality business over volume, which supports risk control but also caps throughput and can leave volumes below potential. The segment’s results are therefore exposed to abrupt market swings, and the company itself indicated that current profitability should not be treated as a stable new normal because contract-versus-spot dynamics and input volatility can quickly reverse gains.

**Plans / guidance**

- Management expects the order book to remain at a very strong level at quarter-end and the revenue picture to improve in Q3 as roughly INR800 crores of delayed DDP conductor and cable sales are recognized.
- The government approved intrastate transmission systems to evacuate up to 135 GW of renewable energy by FY33, implying about 51,126 circuit kilometers of new lines, 228,903 MVA of capacity, and estimated investment of about INR1.86 trillion.
- CEA regulations introducing a 10% to 15% thermal margin limit and mandatory N-1 reliability are expected to accelerate reconductoring activity in areas with rising electricity demand.
- The U.S. Department of Energy’s PAT program, announced in September 2026, includes about USD 1.9 billion of federal funding across 31 projects in 26 states and is expected to unlock 23 GW of transmission capacity for reconductoring, rebuilding, and grid-enhancing technologies.
- Management expects export freight rates to keep easing in Q3, improving conditions in the current quarter and supporting export feasibility, especially to Europe and Latin America.
- A large portion of the INR12,025 crore order book is expected to execute over the next 18 months, with about 25% staggered over 2 to 3 months, and management expects much stronger transmission-line execution in the second half.
- The company plans to deploy its INR2,500 crores QIP proceeds into working capital, strengthen the balance sheet, and fund future growth.
- Management continues to guide cable EBITDA margins toward 11% to 12% and says the segment remains on track for about 25% year-on-year growth, with more than INR440 crores of cables already in transit expected to be booked in Q3.
- The company believes AI and GPU-based data centers will require higher-spec cable solutions over time, and it expects the U.S. market to remain a higher-margin opportunity than India because of greater technical complexity.
- Data centers are expected to remain one of the largest growth segments, with the company increasing its presence as the market develops and India eventually adopting higher-spec AI and GPU requirements.
- Management expects conductor volumes to reverse from the recent decline, with Q3 and Q4 stronger than Q1 and Q2 as project completions accelerate and customers move ahead to avoid liquidated damages.
- The company expects the conductor industry to grow about 10% on a reported basis, or around 15% on a constant metal price basis, with stronger brands and better distribution expected to outperform commoditized players.
- Transformer oil is expected to grow in the 5% to 7% range and other oil and lubricants products in the 2% to 3% range, supporting the company’s overall 5% to 7% growth guidance for the segment.
- Management is prioritizing export opportunities in the US, Europe, and Latin America where customer requirements and transaction structures are less suitable for Chinese suppliers.
- The company is concentrating on higher-quality ingredients, higher-quality customers, and avoiding lower-end business with weaker pricing and payment terms, while continuing to limit spot exposure in the oil business.
- Management expects the current margin level not to represent a new normal and believes volatility will ease over time, reducing the need for built-in cushions and improving operating visibility.
- The company expects its overseas premium conductor pipeline to expand as it adds product lines and deepens its presence in developed markets, supported by reconductoring and capacity-upgrade projects such as the US park program.
- The US park program is expected to support demand by driving reconductoring activity and upgrades to current-carrying capacity with lower losses.
- Management expects domestic capex of about INR1,500 crores over 12 to 15 months, with roughly INR500 crores already spent and the balance to be deployed over the remaining period, although timing may slip by a quarter.
- Once the current expansion phase is complete, annual capex is expected to moderate to around INR300 crores to INR400 crores, excluding any potential overseas expansion still under review.

**Delivered this quarter (executed actions)**

- APAR Industries reported Q2 FY27 consolidated revenue of INR 6,931 crores, up 21.3% year on year and 5.2% sequentially, with domestic revenue rising 34.3% while exports declined 3.3%.
- About INR 800 crores of conductors and cables sold on a DDP basis remained in transit, delaying recognition of some U.S.-market sales and contributing to a 29.7% decline in U.S. revenue versus the prior-year quarter.
- EBITDA after open-period forex adjustments increased 57.8% year on year to INR 787 crores, with margin expanding 270 basis points to 11.4%, primarily driven by the oil division.
- Net profit rose 77.8% year on year to INR 447 crores, with PAT margin improving to 6.5% from the prior year.
- First-half FY27 revenue reached INR 13,522 crores, up 25% year on year, and management described it as the company’s highest-ever half-year revenue and profit performance.
- First-half EBITDA increased 60.2% to INR 1,602 crores, with EBITDA margin improving to 11.8% from 9.2%, while profit after tax rose 77.7% to INR 915 crores and PAT margin improved by 200 basis points.
- India added 8,775 circuit kilometers of transmission lines, up 153% year on year, and 671,815 MVA of transformation capacity, up 52%, highlighting strong sector activity supporting the business.
- The U.S. Department of Energy announced the PAT program in September 2026, covering 31 projects across 26 states with about USD 1.9 billion of federal funding to unlock 23 GW of transmission capacity through line reconductoring, rebuilding, and grid-enhancing technologies; the initiative also covers about 1,500 miles of transmission line reconductoring/rebuilding and 21,000 miles of grid-enhancing technology.
- Conductor revenue for the quarter increased 21.1% to INR 3,753 crores, driven largely by higher commodity and metal prices, even as volumes fell 9.2% year on year.
- Domestic conductor revenue increased 22% year on year and 8% sequentially, while export revenue rose 18.3% year on year and 29.5% quarter on quarter, lifting exports to 23.6% of quarterly mix and 24.2% in the first half.
- U.S. conductor revenue grew 12.2% in the quarter, and EBITDA rose 11.3% to INR 276 crores, with EBITDA per metric ton increasing to INR 48,241 from INR 39,363 a year ago.
- Half-year conductor revenue increased 20.5% to INR 7,092 crores, with domestic revenue up 20.7% and export revenue up 20%, while EBITDA after forex gains rose about 12.6% and EBITDA per metric ton improved to INR 50,739 from INR 41,421.
- Execution of existing contracts was high during the quarter, and delivery of transmission lines from older contracts reached an all-time high, rising 153% versus the same period last year.
- The order book reached a record INR 12,025 crores as of September 30, and new orders in Q2 FY27 totaled INR 4,725 crores, up 82% year on year, including about INR 3,000 crores from utilities in the U.K. and the U.S.
- The company received overseas conductor and HTLS orders across Africa, South America, Europe, and Scandinavia, including its first red-shaped conductor order for offshore wind evacuation from Scandinavia.
- APAR secured a single largest and first-of-its-kind 48-fiber OPGW order from KPCL worth about INR 960 crores and also won its first 144-fiber OPGW order from Central America.
- Oil division revenue increased to INR 1,819 crores, up 35.6% year on year and 6.7% sequentially, while quarterly volumes declined about 20% to 128,590 KL as the company limited sales exposure in a volatile pricing environment.
- The company prioritized higher-margin, repeat customers and reduced spot buying of base oil, limiting sales to price-sensitive or cash-constrained customers to protect margins and working capital.
- Oil EBITDA after foreign exchange increased 185% to INR 299 crores, and half-year oil revenue reached INR 3,525 crores, up 35.3% year on year, while volumes declined 16.9% and export volumes rose 23.5% year on year.
- Cable division revenue reached INR 1,875 crores, up 22.1%, with copper contributing about 30% of revenue versus 20% a year ago and sales values lifted by roughly 35% to 40% from commodity inflation.
- ... more in `stocks/APARINDS/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

The call was anchored by record quarterly performance, with consolidated revenue rising 29.1% year on year to INR 6,591 crore and profit after tax climbing 77.7% to INR 467 crore, while EBITDA margin expanded to 12.4%. Management said the quarter delivered the highest sales and profit in company history, supported by stronger domestic demand than exports and by a continued shift toward higher-value products. In conductors, revenue grew despite lower volume as premium products rose to 50.3% of sales and EBITDA per metric ton improved materially, helped by HTLS reconductoring, though some conventional deliveries were delayed. A large backlog of about INR 10,190 crore, including two sizeable utility contracts, provided visibility. Oil and cable businesses also posted strong growth, with oil margins boosted by inventory monetization even as Hamriyah-related disruption hurt volumes, and cables benefiting from U.S. data center approvals and a stronger domestic pipeline. Management emphasized premium domestic growth, capacity debottlenecking, and distribution expansion, while noting that high utilization of roughly 80% to 90% is driving ongoing capex. Near term, execution is expected to continue against a challenging external environment, with much of the backlog deliverable within about a year excluding the large multi-year contracts.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / electrical equipment — power conductors, cables, specialty oils

**MGS (management narrative): 8** (previous 8)
- Record order book at INR 12,025 crores as of Sep 30 with clear execution visibility — large portion to execute over next 18 months and ~25% within 2–3 months
- Q2 FY27 new orders of INR 4,725 crores, up 82% YoY, including ~INR 3,000 crores from UK/US utilities; first Z-type conductor order for offshore wind and large OPGW wins (e.g., KPCL ~INR 960 crores)
- Cable order book above INR 30 billion, with nearly INR 1,000 crores tied to Google/Amazon data center projects; Google order >INR 500 crores targeted for execution by March
- Delivered H1 performance at record levels: revenue INR 13,522 crores and EBITDA INR 1,602 crores with margin expansion; Q2 EBITDA margin improved to 11.4%
- Financing tailwind: INR 2,500 crores QIP completed and credit rating upgraded to AA, supporting working-capital capacity and growth execution
- Execution traction cited: delivery of transmission lines from older contracts at an all-time high, reinforcing backlog convertibility

**RSS (risks from the call): 7** (previous 6)
- Shipment timing/revenue recognition risk: ~INR 800 crores of DDP shipments in transit delayed export recognition; management expects booking in Q3 (bounded but near-term volatility)
- Input-cost and freight inflation remain severe (aluminum premiums at 4-year high; copper/aluminum spikes; freight up 2–3x in some lanes), with mitigation via pricing selectivity and contracted buying but not fully de-risked
- Underlying volume softness: H1 overall volumes down ~8%; oil volumes down ~20% in the quarter due to selective sales and working-capital discipline, indicating throughput constraints
- Execution disruptions: heavy rains cut ~20 days at Silvassa CTC complex; TBCB projects carry strict timelines and delay penalties, heightening timing risk
- Competitive intensity from Chinese exporters in standard products and new domestic entrants raises margin erosion risk; reliance on premium mix/engineering to defend share
- Mitigations articulated but still developing: premiumization (HTLS/OPGW), focus on higher-quality customers, cable EBITDA margin delivery/guidance (11–12%), and balance-sheet strengthening via QIP

**BOS (brokers' opinion): 7** (previous 7)
- Record conductor order book of INR120.3bn provides multi-year execution visibility and underpins revenue outlook
- Named higher-margin demand drivers: premium conductors (AL-59, HTLS) and reconductoring tied to revised CEA norms
- Specific customer wins in data-centre cables (Google and Amazon) support premium-product mix and margin resilience
- Proposed overseas expansion via up to US$100mn investment in wholly owned PSPL plus capacity additions expand addressable market
- US SPARC programme (~US$1.9bn federal funding) cited as a policy tailwind for reconductoring demand
- QIP proceeds of INR25bn earmarked for working capital strengthen ability to execute larger orders; SoTP-based TP INR16,674 with Accumulate stance reflects measured but real upside catalysts

**BRS (brokers' risks): 6** (previous 8)
- Management caution that current elevated margins are not a normalised run-rate — a material risk to earnings sustainability and the SoTP-led thesis if premiumisation stalls
- Valuation sensitivity highlighted: Conductors/Cables valued at 43x and Specialty Oil at 18x; any PAT shortfall or multiple compression could materially weaken the TP (PER FY26 65.1x; FY27E 38.1x)
- Working-capital and cash-conversion risk: volatile OCF and forecast FY27E FCF negative at (INR) 8,553mn, exposing the stock to de-rating if cash flow lags earnings
- Execution/timing risks: delayed customer clearances and DDP shipment timing causing US sales volatility and divergence between revenue recognition and cash flows; large-order scheduling risk over 2–3 years
- Macro/competitive headwinds flagged: supply-chain disruptions from Middle East conflict and persistent Chinese competition in non-US markets
- Operational and expansion uncertainties: heavy rainfall disrupted CTC production (~20 days) and uncertainty over timing/scale/finalisation of the PSPL overseas investment

**NPS (news positives): 8** (previous 9)
- Approved further investment of up to USD 100 million in Petroleum Specialties Pte (2026-10-29) — a sizable, company-specific expansion plan that cleared the +0.2 margin filter
- Acquisition: subsidiary to buy 70% of Hebei Jinghuan Cable Co. for ~CNY 24.85–24.9 million (~USD 3.73m) to diversify manufacturing for aluminum overhead conductors across geographies (2026-10-30/11-04) — a concrete, named M&A step within the margin-positive pool
- September quarter results flagged as strong: consolidated PAT INR 4.47 billion and revenue INR 69.31 billion; share price up ~2.6% on the print (2026-10-29) — company-specific performance catalyst within the positive pool
- AI-infrastructure beneficiary coverage (2026-10-14) is largely thematic; noted but not the primary driver compared to the quantified expansion/M&A items

**NNS (news negatives): 9** (previous 10)
- No items met the NNS candidate threshold (margin ≤ −0.2); the tax department ‘investigation visit’ article (2026-11-26) carried margin ~−0.1 and the company stated no impact on financials/operations
- No reports in the window of raids, penalties, fraud/accounting allegations, major defaults, or bankruptcy — hence no auto-cap triggers
- Other company-specific coverage in the period was expansionary (USD 100m subsidiary investment approval) and M&A (70% stake in Hebei Jinghuan), with no offsetting adverse developments reported

## 6. Broker reports (S3 `aiBrokerReport_output/APARINDS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-30** (Q2FY27): Accumulate; TP 16674 (previous 14720); CMP 15846  [`Main_APARINDS_Q2FY27_eecbdfa7a1164b71cebf9146.json`]

Thesis: The Accumulate recommendation rests on a SoTP-derived target price of INR16,674 that values Conductors/Cables/Speciality Oil segments at 43x/43x/18x and assumes continued premiumisation and order execution. The company’s revenue and margin mix improvements are driven by higher realisations, a shift to premium conductor products and strategic wins in data-centre and renewable-linked orders, while a record order book underpins medium-term revenue visibility. Management’s proposed overseas expansion via a potential investment in wholly owned PSPL (up to US$100mn) and the QIP proceeds earmarked for working capital are intended to support growth and capacity expansion. The call is therefore a play on product-mix improvement and execution of the order backlog; if premiumisation or execution on large orders stalls, the valuation multiple and target price become vulnerable.

Catalysts: Record conductor order book of INR120.3bn providing multi-year revenue visibility; ~INR30bn of international utility orders within the order book; Proposed investment of up to US$100mn in wholly owned Singapore subsidiary PSPL to facilitate overseas expansion; Stronger premium-product adoption (AL-59, HTLS) and reconductoring opportunities driven by revised CEA norms; Data-centre related cable orders (cited wins from Google and Amazon) supporting higher-margin growth; Capacity expansion and commissioning of new equipment that enable higher-specification orders; QIP proceeds (INR25bn) deployed to working capital and balance-sheet strengthening; US SPARC programme and related federal funding as a demand catalyst for reconductoring

Risks: Supply-chain disruptions from Middle East conflict and persistent Chinese competition in non-US markets; Delayed customer clearances and shipment timing leading to offtake volatility; Elevated input commodity costs that can pressure margins and customer purchasing power; Management warning that current elevated margins are not a normalised run rate; Uncertainty over scale, timing and finalisation of overseas expansion (PSPL investment); Operational disruptions (e.g., heavy rainfall affecting production at CTC complex); Concentration risk from large order execution schedules (timing risk across 2–3 years); Working-capital swings from inventory and in-transit shipments that can hurt cash flow; US sales volatility due to shipment timing under DDP terms

Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Accumulate TP 14720; Nuvama Institutional Equities: Hold TP 15800

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/APARINDS/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-26 [Tax Department Investigation Visit; +0.0/-0.1]: The tax department initiated an investigation visit at Apar Industries on November 26, 2026. The company has officially stated that this visit will have no impact on its financial performance or operational activities.
- 2026-11-04 [Strategic Acquisition for Global Diversification; +0.75/-0.05]: Apar Industries, through its subsidiary Petroleum Specialities Pte Ltd, is acquiring a 70% stake in Hebei Jinghuan Cable Co Ltd, a manufacturer of power transmission and distribution products, for USD 3.73 million (CNY 24.85 million) in cash. This strategic move aims to diversify Apar Industries' manufacturing presence for aluminum overhead conductors across various geographies, expanding its glob
- 2026-10-30 [Acquisition of Stake in Hebei Jinghuan Cable Co.; +0.75/-0.05]: A unit of Apar Industries Ltd. is set to acquire a 70% equity stake in Hebei Jinghuan Cable Co. The estimated purchase price for this acquisition is RMB 24.9 million.
- 2026-10-29 [September Quarter Financial Results; +0.9/-0.0]: Apar Industries reported strong financial performance for the September quarter, with a consolidated Profit After Tax (PAT) of 4.47 billion rupees and consolidated revenue from operations reaching 69.31 billion rupees. The positive quarterly profit rise led to a 2.6% increase in the company's share price.
- 2026-10-29 [Strategic Investment in Petroleum Specialties; +0.7/-0.0]: Apar Industries has approved a significant further investment of up to USD 100 million in Petroleum Specialties Pte. This strategic move indicates the company's intent to expand or strengthen its presence within the petroleum specialties sector.
- 2026-10-14 [Apar Industries Benefits from AI Infrastructure Demand; +0.85/-0.1]: Apar Industries, a manufacturer of cables and conductors, is identified as a key beneficiary of the global artificial intelligence (AI) boom. The company is positioned among those supplying essential physical infrastructure, such as electricity, transmission equipment, and fibre connectivity, which are crucial for supporting data centers and AI technology. It is noted that companies like Apar Indu

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **C&W volume growth** (infra / cables_wires): volume growth (not just value; copper inflates value). Source: PPT, concall
- **Mix** (infra / cables_wires): institutional vs B2C; export share. Source: PPT
- **EBITDA margin** (infra / cables_wires): vs guided band. Source: quarterly_pnl
- **Capacity and capex** (infra / cables_wires): capacity added on schedule; utilisation. Source: PPT
- **Working capital** (infra / cables_wires): debtor and inventory days. Source: balance sheet
- **DC orders / EHV and specialty cable demand** (ai_dc / cables): named DC orders; EHV share. Source: concall
- **C&W volume growth** (ai_dc / cables): as in Infra. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

