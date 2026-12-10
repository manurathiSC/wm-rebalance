# BBOX: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Black Box Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BBOX/`.

- **ai_dc** (SCNM_0027): held, start weight 7.49%; sub-sector **compute_it** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 15,607 cr; rank (trading universe) 431; GICS IT Consulting & Other Services; last results 2026-11-13.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 5,370 cr | 151 cr | 2.8 | 73 cr | 4.79 | 31.1 | 1.85 | 95 cr | 44 cr |
| 2023 | 6,288 cr | 103 cr | 1.6 | 24 cr | 3.03 | 8.5 | 2.12 | 18 cr | -81 cr |
| 2024 | 6,282 cr | 272 cr | 4.3 | 138 cr | 9.99 | 35.4 | 1.48 | 140 cr | 89 cr |
| 2025 | 5,967 cr | 359 cr | 6.0 | 205 cr | 15.90 | 33.0 | 1.24 | -88 cr | -132 cr |
| 2026 | 6,322 cr | 378 cr | 6.0 | 218 cr | 15.97 | 21.3 | 0.90 | 84 cr | 12 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 243 cr; 1y / 3y TTM NI CAGR 10.659 / 40.951; quality comment: valid data
- Net debt Rs 70 cr at 31-Mar-26 (total debt 1,153 - cash 1,083, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 1,266 cr at 30-Sep-26; gross debt FY21 328, FY22 481, FY23 628, FY24 712, FY25 942, FY26 1,153. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 12.13; P/E 64.2 vs GICS industry-group (Software & Services) median 20.4: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 50.5 / 29.1
- Estimates: FY1 revenue growth 23.621; FY1 / FY2 EPS growth 25.408 / 117.494
- Price: close 878.80; change 1m / 3m / 6m / 1y 10.3% / 22.1% / -16.8% / 64.6%; distance from 52-week high -20.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 69.95% (0.00 pp), MF 3.32% (-0.08 pp), FII 3.78% (-0.90 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 29.0749, STG 66.7732, LTG 63.5958, value 14.5161, RS 1y 90.3125, momentum 73.1454; bottom-quintile: value [cutoff: 0.49325, got: 0.3969], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       value_score [cutoff: 0.49325, got: 0.3969], .
Liquidity: avg Rs 83.9705 cr/day; % days 100; one-mil % 0.1191; max 0.7037.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BBOX/quarterly.csv` <- https://www.screener.in/company/BBOX/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1497.0 | -5.0 | 133.0 | 9.0 | -17.0 | 55.0 | 51.0 | 3.04 |
| Dec 2024 | 1502.0 | -9.0 | 134.0 | 9.0 | -12.0 | 59.0 | 56.0 | 3.31 |
| Mar 2025 | 1545.0 | 4.0 | 143.0 | 9.0 | -10.0 | 58.0 | 60.0 | 3.57 |
| Jun 2025 | 1387.0 | -3.0 | 116.0 | 8.0 | -11.0 | 45.0 | 47.0 | 2.79 |
| Sep 2025 | 1585.0 | 6.0 | 143.0 | 9.0 | -13.0 | 61.0 | 56.0 | 3.27 |
| Dec 2025 | 1660.0 | 11.0 | 147.0 | 9.0 | -21.0 | 57.0 | 50.0 | 2.92 |
| Mar 2026 | 1691.0 | 9.0 | 164.0 | 10.0 | -12.0 | 76.0 | 65.0 | 3.65 |
| Jun 2026 | 1718.0 | 24.0 | 149.0 | 9.0 | -4.0 | 61.0 | 56.0 | 3.15 |
| Sep 2026 | 1936.0 | 22.0 | 175.0 | 9.0 | -9.0 | 81.0 | 73.0 | 4.09 |

## 3. Return since the last rebalance

- ai_dc: 23.7% (2026-09-17 -> 2026-12-03); vs benchmark 17.6 pp; contribution 1.78 pp; peers (4) -4.4%; sub-sector -10.6 pp; stock-specific 28.1 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BBOX/Q2FY27/`)

Call: 2026-11-19; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/90326.pdf

**Summary**

Management struck an upbeat tone, saying the quarter extended a strong growth run driven by backlog execution, project progress and new wins. Revenue reached INR1,936 crores in Q2 FY27, a record quarter, while H1 FY27 revenue of INR3,655 crores was also a record, and bookings of $298 million in the quarter helped lift backlog to a record $1.04 billion, up 88% year on year. A major focus was the expanding data center opportunity, which contributed 20% of Q2 revenue and is expected to rise to about 30% in FY27, supported by AI, cloud and hyperscale infrastructure demand. Management also emphasized broader diversification across enterprise solutions and technology products, while noting that the current hiring surge, including about 300 employees added recently and plans for 700 to 800 more, is intended to support delivery scale. At the same time, they acknowledged temporary cash collection pressure from large projects and said cash conversion should improve as the investment phase tapers off. For the near term, they guided to materially stronger second-half bookings, FY27 bookings of $1.31 billion to $1.5 billion, and an exit backlog of $1.3 billion to $1.4 billion.

**Positives**

- **Record Revenue and Earnings Growth**: The company delivered its highest-ever quarterly and half-yearly revenue, with Q2 FY27 revenue reaching INR1,936 crores, up 22% year on year and 13% sequentially, and H1 FY27 revenue rising 23% year on year to INR3,655 crores. Profitability also improved, with Q2 EBITDA increasing 23% year on year to INR175 crores and H1 profit after tax rising 16% year on year to INR129 crores. The performance was supported by strong execution across segments, healthy order momentum, and a growing contribution from enterprise and data center activities, indicating that growth is translating into stronger operating results.
- **Strong Order Inflow and Expanding Backlog Visibility**: Order intake remained robust across the core business, with Q2 FY27 bookings of $298 million and H1 bookings of $637 million, while backlog climbed to a record $1.04 billion, up 88% year on year. The backlog now includes a larger share of multi-year, project-led engagements, which extends revenue visibility over the next 24 to 36 months and supports a more durable growth profile. Management also expects the backlog tenure to lengthen further as larger data center projects are added, reinforcing confidence in continued execution and stronger revenue conversion ahead.
- **Hyperscale Data Center Opportunity and Market Tailwinds**: Data centers have become a major growth driver, with bookings crossing $250 million in H1 FY27 and management expecting this business to expand further as AI infrastructure, cloud computing, and hyperscale spending accelerate. Data center revenue contribution rose to 20% of Q2 revenue from about 17% in FY26, and management expects it to increase to around 30% in FY27. The company highlighted a substantial pipeline of large hyperscale opportunities, a favorable U.S. market buildout, and broad industry investment trends that should continue to support demand for connectivity, network infrastructure, and mission-critical project delivery.
- **Enterprise Diversification and Broader Customer Wins**: Beyond hyperscale, the company is broadening its revenue base through enterprise solutions and technology products, with Q2 engagements spanning technology, healthcare, financial services, industrial, and retail customers. Several notable customer wins in data center and enterprise businesses demonstrate expanding participation across larger infrastructure projects and a wider customer set. Management also sees momentum in the technology products business as customers modernize critical operations, which adds a second growth engine alongside hyperscale data center demand.
- **Strong Future Revenue Visibility and Guidance Confidence**: Management expressed confidence in meeting FY27 guidance and believes the second half will be materially stronger, supported by backlog conversion, improving project execution, and a robust pipeline. It expects second-half organic bookings to be significantly higher than the first half, which could lift the exit backlog to about $1.3 billion to $1.4 billion and support organic growth of roughly 15% to 20% or more. The company is also targeting the upper end of its revenue guidance and has already begun FY28 booking discussions, suggesting sustained momentum into the next fiscal year.
- **Margin Expansion and Cash Flow Improvement Potential**: Management expects revenue from hyperscaler projects to ramp in the second half, improving cost absorption and operating leverage and helping margins move toward a 10% EBITDA target in Q4 FY27. Over the medium term, the company sees the potential to sustain 10% or higher EBITDA margins, with further upside at scale as operating leverage increases. Cash conversion is also expected to improve materially as heavy upfront investments taper off and project mobilization normalizes, allowing a larger share of profitability to flow through to cash and supporting stronger returns on equity and capital employed.
- **Structural AI Infrastructure Growth Tailwind**: The company views AI infrastructure spending as a long-duration structural opportunity, with no expected rollback in demand in the U.S. or globally. Management cited major industry announcements, continued customer engagement, and ongoing investment in land, power, core, and shell capacity as evidence that the cycle remains strong. The favorable backdrop is reinforced by expectations for massive hyperscaler capex and large increases in data center capacity, creating a multi-year opportunity set for the company.
- **Global Footprint and International Expansion**: The company’s presence across 35 countries and its global-local operating model are key competitive advantages that are helping it win more business outside the U.S. Europe is showing continued growth across hyperscalers, enterprise customers, and American clients operating in the region, while India remains a strategically important center of excellence and development hub. Recent expansion into LATAM and expectations for further wins in Europe, Asia Pacific, and India suggest that the international platform can continue to diversify and enlarge the growth base.
- **Acquisition Strategy as a Growth Accelerator**: Management continues to actively pursue accretive, capital-efficient acquisitions as a complement to organic growth, with a three-year ambition to acquire $600 million to $700 million of assets. The company believes acquired businesses can be improved over time and eventually lift margins as scale and stability increase. This creates an additional pathway to accelerate revenue growth toward the long-term $2 billion target while preserving discipline around returns and shareholder value.
- **Operational Scale-Up Supporting Longer-Term Profitability**: The company is investing in leadership, engineering, sales, and delivery capabilities to support larger and more complex projects, especially in the U.S. hyperscale market. Hiring is already underway, with roughly 300 employees added recently and further expansion planned to support major data center execution. Management believes the business is asset-light, with depreciation and interest costs remaining broadly contained even as revenue grows, which should help convert operating gains into stronger net margins over time.

**Negatives**

- **Working Capital Drag from Large Project Ramp-Up Delays**: The company is experiencing a temporary but meaningful cash conversion setback because large projects are taking longer to cycle into normal billing and collection patterns. Customer payment terms are 60 days, but initial receipts are only arriving after 90 to 105 days due to setup, mobilization, and reconciliation frictions. This has kept the operating cash-to-EBITDA ratio suppressed at about 35% to 36%, creating a working capital drag despite underlying profitability. Management expects the issue to ease as the heavy investment phase fades and projects normalize, but near-term cash generation remains adversely affected.

**Plans / guidance**

- Management plans to deepen strategic customer relationships and broaden the mix of technology solutions offered, while continuing to position data centers as a major growth driver supported by AI, cloud computing, and hyperscale infrastructure investment.
- Data center order bookings are expected to keep building on the more than $250 million booked in H1 FY27, with a sizable hyperscale pipeline expected to convert into additional wins over the coming quarters and data centers’ revenue mix projected to rise from 20% of Q2 FY27 revenue to roughly 30% in FY27.
- The company intends to expand its hyperscale participation by leveraging established relationships, technical expertise, and gigawatt-scale project delivery capabilities, while strengthening engineering and delivery capacity, particularly in the United States, to support expected U.S. capacity additions of more than 100 gigawatts over the next few years.
- Management sees a strong multi-year AI infrastructure opportunity, citing expected spending of about $725 billion to $750 billion by the four largest hyperscalers in 2026 and trillions more over the next few years, and expects demand for data center capacity, connectivity, and related infrastructure to remain sustained.
- The company plans to extend its enterprise solutions and technology products businesses alongside the hyperscale opportunity, supported by stronger leadership, engineering, sales, and delivery capabilities, and is progressing toward recruiting nearly 3,000 professionals by FY30, primarily in the United States, with hiring already underway for major data center projects.
- Management expects a growing backlog and deeper participation in large-scale data center programs to help convert demand into sustainable revenue growth, and said second-half order-booking and execution momentum should support the next fiscal year.
- To support hyperscaler delivery, the company front-loaded hiring, having added approximately 300 employees recently and planning to add 700 to 800 more over the next six to nine months; revenue from these projects is expected to ramp in the second half, supporting cost absorption, operating leverage, and a move toward a 10% EBITDA margin in Q4 FY27.
- Management targets sustained EBITDA margins of 10% or higher over the medium term while maintaining healthy returns on capital, with near-term margins expected to remain within guidance due to disciplined cost control and improving operating efficiency.
- The company expects to accelerate conversion of its order backlog into revenue in H2, remain confident in meeting FY27 guidance, and focus on disciplined project execution, working capital management, and capital allocation to support higher-quality earnings and long-term growth.
- Management believes there is no sign of slowdown in backlog, pipeline, or customer demand, and expects current AI infrastructure spending and commercial engagement to continue supporting goals over the coming years without any rollback this year or over the next several years.
- For the broader business, the company expects second-half organic order bookings to be materially stronger than the first half and close to $1 billion, with full-year bookings guided at $1.31 billion to $1.5 billion; this should support an exit backlog of about $1.3 billion to $1.4 billion for the next fiscal year and organic growth of about 15% to 20% or higher, helping the company aim for the upper end of INR7,800 crores to INR8,000 crores revenue guidance.
- Management reiterated plans to pursue accretive, capital-efficient acquisitions, targeting growth acceleration toward 25% to 30% and a combined organic-inorganic revenue objective of $2 billion by FY30, while keeping acquisition decisions disciplined and shareholder-value focused.
- The company remains focused on order backlog and bookings as the core near-term priority, and said it will continue evaluating inorganic opportunities only if they are accretive, capital-efficient, and supportive of return on capital and equity returns.
- Management expects strong cash generation and an asset-light model to keep depreciation and interest expense broadly contained even as revenue grows toward $2 billion, with operating profitability expected to flow through to net margins of roughly 6% to 6.5% over the next two to three years and return on equity and capital employed improving over time.
- Revenue is expected to grow around 20% to 23%, while depreciation and interest costs are expected to stay broadly flat over the next two to two and a half years, and incremental debt from selective inorganic opportunities is expected to have only a limited impact on profitability.
- The company expects backlog tenure to lengthen as larger data center orders with 18- to 36-month terms are added, rising from about 18 months to roughly 20 to 22 months and potentially 24 months over the next year, while FY28 order-booking discussions are already underway and are expected to be stronger than FY27.
- Management expects enterprise demand to ramp through airports, banking centers, and healthcare customers, alongside continued hyperscaler demand, and sees the resulting demand spillover broadening the order pipeline in FY28.
- The company is targeting the higher end of full-year guidance, and cash conversion is expected to improve as profitability scales, most investment spending has already been absorbed, and project setup, mobilization, and reconciliation delays normalize; management also expects the current 35% to 36% operating cash-to-EBITDA ratio to rise substantially by the exit of Q4.
- In data centers, management is intentionally shifting toward larger, more complex projects and deeper, wider customer engagement across more sites and geographies, including newer hyperscalers, co-location providers, and additional regions, with a recently won $131 million hyperscaler account being mobilized into revenue generation.
- The company plans to continue expanding internationally, with Europe expected to keep growing through work for hyperscalers, enterprise customers, and American clients in the region, and management expects further wins in Europe followed by Asia Pacific and India.

**Delivered this quarter (executed actions)**

- {'text': 'Black Box Limited submitted the transcript of its Q2 and H1 FY27 earnings conference call held on November 14, 2026 to the Bombay Stock Exchange and National Stock Exchange under Regulation 30(6) of the SEBI Listing Obligations and Disclosure Requirements Regulations, 2015.'}
- {'text': 'The company reported record quarterly revenue of INR1,936 crores in Q2 FY27, up 22% year on year and 13% sequentially, and record H1 FY27 revenue of INR3,655 crores, up 23% year on year, driven by execution of order backlog, progress on ongoing projects, and new customer wins.'}
- {'text': 'Order bookings were $298 million in Q2 FY27 and $637 million in H1 FY27, while backlog increased to approximately $1.04 billion as of September 2026 from $555 million a year earlier, representing 88% year-on-year growth and a record level.'}
- {'text': 'Management highlighted that the backlog now includes a larger mix of multi-year, project-led wins, improving revenue visibility over the next 24 to 36 months, and that several notable customer wins were secured in data center and enterprise businesses across a broader customer base.'}
- {'text': 'Data center order bookings crossed $250 million in H1 FY27, data centers contributed 20% of Q2 FY27 revenue versus about 17% in FY26, and the company mobilized a recently won $131 million hyperscaler account into the revenue cycle.'}
- {'text': 'Q2 FY27 EBITDA increased 23% year on year to INR175 crores and 10% quarter on quarter, with EBITDA margin at 9%.'}
- {'text': 'Quarterly profit after tax increased 31% year on year to INR73 crores, H1 FY27 EBITDA rose 29% to INR335 crores with margin at 9.2%, H1 FY27 profit after tax increased 16% year on year to INR129 crores, and operating cash flow was INR115 crores.'}
- {'text': 'Enterprise relationships broadened across technology, healthcare, financial services, industrial, and retail customers, with Q2 FY27 engagements spanning network infrastructure, connectivity, data center integration, and digital workplace solutions, while the technology products business gained momentum as customers modernized critical operations and invested in secure, resilient control room platforms.'}
- {'text': 'Management said large hyperscaler and enterprise contracts are predominantly services-led, with equipment and most materials generally outside scope, while any included materials typically represent only about 2% to 3% of order value; when customer breakups are provided, material margins are typically 12% to 18% and services margins are 22% to 30%.'}
- {'text': 'The company stated that it is not seeing any slowdown in its current order backlog despite U.S. political concerns, is observing faster uptake and increased mobilization needs in some locations, and has already added roughly 300 employees since the last update while targeting about 700 employees by fiscal year-end.'}
- {'text': 'Management highlighted increasing announcements and investments across land, power, core, and shell, said customer conversations remain very positive, and noted that prior investments already made in land, power, core, and shell position the company to deliver on its goals.'}
- {'text': 'The company emphasized that execution is occurring on both prior backlog and current-quarter bookings, that bookings are exceeding burn, and that order inflows are growing the order book even as revenue is recognized.'}
- {'text': 'Black Box said its global footprint across 35 countries remains a key advantage, and that a recent acquisition expanded its LATAM footprint, strengthening the overall platform.'}
- ... more in `stocks/BBOX/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Black Box described a strong start to FY27, with record quarterly revenue, a backlog of about US$950 million, and a major US hyperscaler order of US$131 million underscoring momentum in digital infrastructure. Management framed the backdrop as a large AI-led investment cycle, with demand supported by cloud, cybersecurity and next-generation networking, and said the business has been reshaped toward roughly 300 strategic accounts rather than a fragmented long tail. The emphasis was on improving revenue quality, visibility and profitability through larger enterprise and hyperscaler relationships, backed by centralized delivery, AI-led productivity, procurement discipline and tighter project controls. Management also highlighted that the Brazil acquisition broadens capabilities in networking, cybersecurity and managed services, while adding to the Latin American platform. At the same time, they noted that large hyperscaler programs convert over a longer period, often spilling into FY28, and that Q1 is typically softer. For FY27, they reiterated revenue guidance of INR7,800 crore to INR8,000 crore, with EBITDA and PAT expected to improve and operating cash flow conversion set to rise meaningfully versus FY26.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 8.0 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: IT services / systems integration (data center and enterprise infrastructure)

**MGS (management narrative): 8** (previous 8)
- Record Q2 FY27 revenue of INR 1,936 crores (up 22% YoY, 13% QoQ) and record H1 FY27 revenue of INR 3,655 crores, evidencing strong execution momentum
- Q2 bookings of $298 million and H1 bookings of $637 million drove backlog to a record $1.04 billion, up 88% YoY, with a larger mix of multi‑year project-led engagements extending 24–36 months visibility
- Data center bookings crossed $250 million in H1; data center revenue mix rose to 20% in Q2 (from ~17% in FY26) with management expecting ~30% in FY27
- A recently won $131 million hyperscaler account has been mobilized into the revenue cycle, indicating tangible conversion of large deals
- Management guided materially stronger H2 bookings with FY27 bookings of $1.31–$1.5 billion and exit backlog of $1.3–$1.4 billion, and is targeting the upper end of INR 7,800–8,000 crores revenue guidance
- Operational scale-up underway with ~300 hires already added and plans for 700–800 more to support delivery on backlog and hyperscale programs

**RSS (risks from the call): 6** (previous 6)
- Working capital drag from large project ramp-up: initial collections at 90–105 days versus 60-day terms due to setup/mobilization/reconciliation
- Operating cash-to-EBITDA ratio suppressed at ~35%–36%, evidencing near-term cash conversion pressure despite profitability
- Management expects improvement as heavy upfront investments taper and projects normalize, with stronger H2 execution and cost absorption targeted (10% EBITDA in Q4)
- Guidance indicates cash conversion should improve materially by Q4 exit as mobilization phases roll off
- No legal, regulatory, governance, or enforcement issues acknowledged on the call

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for BBOX

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for BBOX

**NPS (news positives): 8** (previous 8)
- Black Box secured a major $131 million data-center infrastructure order from a US-based hyperscaler (2026-10-14), a large, named contract win in its core market
- Record order backlog of US$1.044 billion, up 88% YoY, providing 24–36 months of revenue visibility (2026-11-13)
- Strong Q2 FY27 results: record revenue ₹19,363 million, PAT ₹726.8 million (+31% YoY), EBITDA ₹175 crore (+23% YoY), driven by hyperscale data-center infrastructure and enterprise solutions, with momentum in Technology Products and the consolidation of 2S Inovações (2026-11-13)
- Ambitious outlook: FY27 guidance for revenue growth 23–27%, EBITDA 27–32%, PAT 38–50%, and exit backlog target US$1.3–1.4 billion; bookings target US$1.3–1.5 billion; hiring plan toward US$2 billion revenue by FY30 (2026-11-13)

**NNS (news negatives): 7** (previous 10)
- RBI imposed a monetary penalty of ₹12.6 million on Black Box Ltd for regulatory non-compliance (reported 2026-11-23), a company-specific formal penalty
- The penalty size is modest versus the quarterly revenue base (₹19,363 million in Q2 FY27) and there is no indication of operational restrictions, fraud, or default, suggesting a bounded, non-severe issue
- Two separate articles on 2026-11-23 report the same RBI penalty event; treated as one underlying incident rather than multiple negatives
- No news in the window reports CBI/IT/SEBI/ED actions, fraud/accounting irregularities, or bankruptcy/default, and the remainder of coverage is operationally positive

## 6. Broker reports (S3 `aiBrokerReport_output/BBOX/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/BBOX/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-23 [RBI Monetary Penalty; +0.0/-0.9]: The Reserve Bank of India (RBI) has imposed a monetary penalty of 12.6 million Indian Rupees on Black Box Ltd. This indicates a regulatory action against the company, likely due to non-compliance with certain regulations.
- 2026-11-13 [Q2 FY27 Financial Results; +0.85/-0.0]: Black Box Ltd. reported its Q2 FY27 consolidated financial results, achieving a revenue from operations of INR 19,363 million. The company's consolidated net profit for the quarter was INR 726.8 million. The increase in revenue was driven by strong momentum in technology products.
- 2026-10-14 [Black Box Secures Major Data Center Order; +0.9/-0.05]: Black Box Ltd. secured a significant data-center order valued at $131 million from a US-based hyperscaler. This contract win positions Black Box as a key participant in providing physical infrastructure for the global artificial intelligence boom, contributing to the growing demand for data centers and related services, amidst a broader market trend of increased investment in AI-related infrastruc

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **AI systems / GPU revenue** (ai_dc / compute_it): AI/HPC systems revenue; GPU capacity (E2E). Source: PPT, concall
- **Order book** (ai_dc / compute_it): order book incl. government AI mission orders. Source: PPT
- **Gross / EBITDA margin** (ai_dc / compute_it): hardware pass-through lowers margins; track the trend. Source: quarterly_pnl
- **Receivables and concentration** (ai_dc / compute_it): debtor days; top-customer share. Source: balance sheet, concall

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

