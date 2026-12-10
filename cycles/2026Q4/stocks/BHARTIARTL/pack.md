# BHARTIARTL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**Bharti Airtel Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BHARTIARTL/`.

- **ai_dc** (SCNM_0027): held, start weight 10.00%; sub-sector **connectivity** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 0 cr cr; rank (trading universe) 4; GICS Wireless Telecommunication Services; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 116,547 cr | 25,312 cr | 21.7 | 4,255 cr | 5.50 | 6.8 | 2.55 | 55,017 cr | 10,168 cr |
| 2023 | 139,145 cr | 34,172 cr | 24.6 | 8,346 cr | 15.34 | 11.6 | 2.91 | 65,325 cr | 26,418 cr |
| 2024 | 149,982 cr | 36,966 cr | 24.6 | 7,467 cr | 14.79 | 9.4 | 2.63 | 78,898 cr | 26,692 cr |
| 2025 | 172,985 cr | 54,956 cr | 31.8 | 33,556 cr | 43.83 | 34.3 | 1.88 | 98,332 cr | 37,304 cr |
| 2026 | 210,973 cr | 63,675 cr | 30.2 | 26,695 cr | 47.99 | 20.3 | 1.31 | 122,230 cr | 74,661 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 31,010 cr; 1y / 3y TTM NI CAGR -19.542 / 60.169; quality comment: valid data
- Net debt Rs 126,908 cr at 31-Mar-26 (total debt 195,412 - cash 68,504, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 74,297 cr at 30-Sep-26; gross debt FY21 162,785, FY22 169,678, FY23 226,020, FY24 215,592, FY25 213,642, FY26 195,412. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 8.98; P/E 43.2 vs GICS industry-group (Telecommunication Services) median 21.1: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 34.1 / 24.8
- Estimates: FY1 revenue growth 15.987; FY1 / FY2 EPS growth 10.167 / 51.354
- Price: close 2,146.30; change 1m / 3m / 6m / 1y 8.8% / 14.3% / 17.7% / 2.1%; distance from 52-week high -1.2%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 50.09% (-0.01 pp), MF 12.29% (0.44 pp), FII 25.45% (-1.04 pp), pledged n/a%
- Street: 32 recommendations, buy ratio 0.90625 (3m ago 0.903225806451613)
- Quant percentiles: quality 31.1307, STG 62.1406, LTG 84.2496, value 82.4047, RS 1y 50.1562, momentum 81.6024; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 1482.8983 cr/day; % days 93.2203; one-mil % 0.0067; max 0.0187.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BHARTIARTL/quarterly.csv` <- https://www.screener.in/company/BHARTIARTL/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 16135 vs workbook 14781.2; Mar 2025: screener 12476 vs workbook 11021.8; Jun 2025: screener 7422 vs workbook 5947.9; Sep 2025: screener 8651 vs workbook 6791.7 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 41473.0 | 12.0 | 21846.0 | 53.0 | 475.0 | 5897.0 | 4153.0 | 6.31 |
| Dec 2024 | 45129.0 | 19.0 | 24597.0 | 54.0 | 9675.0 | 16892.0 | 16135.0 | 25.95 |
| Mar 2025 | 47876.0 | 27.0 | 27009.0 | 56.0 | 403.0 | 9584.0 | 12476.0 | 19.33 |
| Jun 2025 | 49463.0 | 28.0 | 27839.0 | 56.0 | 592.0 | 10504.0 | 7422.0 | 10.43 |
| Sep 2025 | 52145.0 | 26.0 | 29561.0 | 57.0 | 809.0 | 12322.0 | 8651.0 | 11.91 |
| Dec 2025 | 53982.0 | 20.0 | 30783.0 | 57.0 | 562.0 | 12301.0 | 8503.0 | 11.63 |
| Mar 2026 | 55383.0 | 16.0 | 31492.0 | 57.0 | -2198.0 | 10045.0 | 9247.0 | 12.02 |
| Jun 2026 | 58539.0 | 18.0 | 33303.0 | 57.0 | 661.0 | 13773.0 | 10012.0 | 13.09 |
| Sep 2026 | 60878.0 | 17.0 | 34946.0 | 57.0 | 806.0 | 15428.0 | 10710.0 | 14.24 |

## 3. Return since the last rebalance

- ai_dc: 11.6% (2026-09-17 -> 2026-12-03); vs benchmark 5.4 pp; contribution 1.16 pp; peers (5) -12.4%; sub-sector -18.5 pp; stock-specific 24.0 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BHARTIARTL/Q2FY27/`)

Call: 2026-11-12; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89453.pdf

**Summary**

Management described a quarter of broad-based sequential improvement, with revenue, EBITDAaL and operating cash flow all rising as execution discipline, cost efficiencies and healthy margin performance outweighed meaningful capex. India EBITDAaL increased 4% to over Rs.20,400 crores with margin up 40 bps to 52.7%, while consolidated leverage improved to 0.70x net debt to EBITDAaL and India excluding passive infrastructure fell below 1x at 0.96x, supported by strong cash generation. The company emphasized premiumization in mobile, with the 5G user base crossing 200 million and ARPU momentum still benefiting from upgrades, postpaid growth, international roaming and top-ups after the Q2 prepaid pricing intervention largely played out. Management also pointed to expansion in enterprise digital services, early scale-up in payments and lending, and continued investment in fiber, data centers and cloud, while acknowledging near-term pressure from fiber home-pass spending, lumpy data-center capex and slower Hexacom additions tied to weather and pricing. Near term, management expects tariff-related churn at Hexacom to normalize, Q3 to improve, and further ARPU upside to come from commercial execution and a broader pricing reset for heavier data users.

**Positives**

- **Broad-Based Revenue, Margin, and Cash Flow Strength**: Bharti Airtel delivered a broadly strong quarter across India and Africa, with consolidated revenue rising to about Rs.60,900 crores, EBITDAaL increasing to about Rs.31,500 crores, and operating free cash flow remaining robust at over Rs.19,000 crores despite elevated capex. India excluding passive infrastructure also grew solidly, with EBITDAaL above Rs.20,400 crores and margin expanding to 52.7%, while Africa posted 6.7% constant-currency revenue growth. The combination of sequential growth, healthy profitability, and strong cash generation shows resilient operating momentum and effective execution across the portfolio.
- **India Core Business Premiumization and Subscriber Momentum**: India’s mobile and fixed-line businesses continued to show healthy underlying momentum, supported by premiumization, convergence, and stronger customer mix. Mobile added 0.7 million revenue-earning customers and 2.9 million smartphone data customers, postpaid delivered record net additions of 1.2 million, and ARPU rose to Rs.271. Homes contributed 670,000 net additions, Airtel Business grew to about Rs.5,800 crores, and the digital portfolio kept expanding at a double-digit pace, indicating that the core India franchise is still gaining quality and breadth.
- **Strong Balance Sheet and Improving Capital Efficiency**: Leverage continued to improve, with consolidated net debt to EBITDAaL falling to about 0.70x and India excluding passive infrastructure dropping below 1x to 0.96x. This improvement was supported by disciplined capital allocation, cost efficiencies, and robust cash generation even after meaningful quarterly investment. The balance sheet strength provides flexibility to keep funding growth initiatives while preserving financial resilience.
- **Financial Services Platform Gaining Early Scale**: Airtel’s financial services business is emerging as a meaningful growth avenue, with lending services launched in Q2 already gaining traction and monthly loan disbursements running at about Rs.770 crores. Airtel Payments Bank also continued to scale well, with more than 125 million monthly transacting users, annualized revenue run rate above Rs.3,500 crores, and deposits above Rs.4,400 crores, all growing year on year. These trends suggest the platform is building usage, monetization, and reach in a large addressable market.
- **Data Center and Cloud Expansion Opportunity**: The company is positioning itself for a major long-term expansion in data centers and cloud, supported by strategic land acquisition and rising customer demand. Nxtra delivered strong revenue growth from capacity additions and new contract wins, while Airtel Cloud is nearing full service availability, has added customer logos, and broadened its service portfolio. Management also signaled willingness to invest toward a much larger capacity target over time, reinforcing a sizable multi-year growth opportunity.
- **Digital, AI, and Network Innovation Driving Future Growth**: Airtel is increasingly using digital platforms and AI to enhance customer experience, improve operating efficiency, and create new monetization opportunities. AI is already being used at scale for customer decisioning, spam protection, energy optimization, and internal automation, while the unified customer data platform and Converge Data Engine are enabling more personalized engagement. The company also sees meaningful upside from future ARPU growth, 5G monetization, and differentiated offerings such as Fast Lane and premium postpaid products.
- **Home, Fiber, and Convergence Strategy Creating Stickier Growth**: The company is leaning into fiber-led home expansion and convergence as a long-term value-creation strategy. Management believes fiber offers the best customer experience and stickiest relationships, and is prioritizing aggressive fiberization while using FWA only selectively at the fringes. The One Airtel convergence plan is already improving portfolio quality, customer durability, and lifetime value, while rising smart TV adoption and in-home data usage are supporting higher broadband demand.
- **Enterprise and B2B Growth Trajectory Improving**: The enterprise business is showing a healthier growth trajectory, with B2B growth improving to 11.5% from about 7% a couple of quarters earlier. Performance is being supported by stronger digital momentum in cloud, cybersecurity, IoT, and CPaaS, as well as better account management and large deal wins across core connectivity and the digital portfolio. Management expects this improving mix to continue supporting growth over the coming years.
- **Sustainability and Operational Excellence Supporting Long-Term Efficiency**: Airtel is making visible progress on sustainability and operational efficiency, with about 50,000 sites now running on solar power and diesel consumption declining across the network. Group-wide initiatives are improving execution rigor and creating savings across capex and opex, while AI-led energy optimization is reducing fuel and power wastage. These actions support both cost reduction and a more future-ready operating model.
- **Bharti Hexacom Delivering Strong Growth and Profitability**: Bharti Hexacom reported a strong quarter with revenue above Rs.2,580 crores, EBITDAaL above Rs.1,250 crores, and a 48.6% margin, while operating free cash flow remained healthy at about Rs.920 crores. The mobile base reached 29 million customers, smartphone additions remained strong, and homes, offices, and other businesses added 71,000 customers with about 3.7% sequential revenue growth. Low net debt excluding leases and continued investment in 5G and network modernization indicate a well-balanced growth and financial profile.
- **Improving Postpaid and ARPU Monetization Outlook**: Management remains confident in future monetization from plan upgrades, postpaid growth, international roaming, and top-ups, with the recent prepaid pricing intervention largely having played out. Postpaid is being positioned as a premium, differentiated offering, and recent enhancements such as Fast Lane and added value for overseas travelers are helping deepen the value proposition. The company also sees substantial room to convert more customers into postpaid, which should support further ARPU expansion over time.

**Negatives**

- **Digital TV Subscriber Losses**: The digital TV business experienced a material customer decline, losing over 400,000 subscribers in the quarter. The weakness was driven primarily by the DTH segment, indicating continued pressure in the legacy pay-TV base even as IPTV adoption remained supportive of the broader convergence strategy. This suggests that the company is still facing structural erosion in parts of its video business, with growth in newer products not fully offsetting losses in the legacy platform.
- **Handset Affordability Is Slowing Upgrade Momentum**: Customer handset upgrades have softened as entry-level smartphone prices rose sharply and shipment volumes slowed. The pressure is most visible in lower-end devices, where affordability is constraining replacement demand and making the upgrade cycle less robust in the near term. Although refurbished phones are helping offset some of the weakness, the broader theme remains that device pricing and weaker shipment trends are creating a headwind for customer upgrades.
- **Data Center GPU Leasing Carries Execution and Counterparty Risk**: Management signaled caution around bare-metal GPU leasing because of froth in the market and elevated counterparty risk, especially with smaller customers. This indicates that the company sees the segment as vulnerable to commoditization and potentially unattractive on a pure capex-to-opex basis. While the company remains interested in higher-value AI-related offerings, the near-term risk is that aggressive expansion into GPU infrastructure could expose it to weak returns, customer quality issues, and lumpy capex before the business model is proven.
- **Home Broadband Investment Is Pressuring Profitability**: The home broadband business is still in an investment-heavy growth phase, and heavy spending on fiber and customer premises equipment is softening EBIT in the near term. Profitability has also been pressured by prior acquisition-quality issues at low ARPUs, which management is now trying to correct. In addition, fiber availability remains constrained in some Northeast locations, which could limit rollout speed and delay the segment’s ability to scale efficiently.
- **Mobile Continuity Was Hurt by Tariff Changes and Severe Weather**: Mobile customer continuity weakened after tariff intervention, and the quarter was further disrupted by severe weather in the Northeast, which materially hurt recharge behavior and retention. Management described the pricing impact as typically temporary, but the weather-related disruption was significant enough to make performance worse than peers and weigh on subscriber continuity more sharply than usual. The issue appears partly transitory, but it still reflects a meaningful near-term operating headwind for mobile additions and recharge activity.
- **Northeast Disruption Weakened Hexacom’s Relative Performance**: Bharti Hexacom underperformed Airtel on ARPU, revenue growth, net additions, and recharge continuity, largely because adverse weather in the Northeast disrupted customer behavior. Management said some users could not recharge during the period, hurting both existing customer performance and new additions. The gap appears region-specific rather than structural, but it still shows that geography and weather-related disruption can materially impair growth and monetization in the short term.

**Plans / guidance**

- Management plans to build a future-ready Airtel by deepening digital network capabilities, strengthening the core portfolio, and scaling digital growth engines.
- Airtel Finance is being built around customer-first journeys, global best practices, and a seamless digital lending experience, supported by digital platforms, advanced analytics, and a disciplined operating model; monthly loan disbursement is running at about Rs.770 crores as the business expands into newer geographies.
- Nxtra is moving toward one gigawatt of capacity over the next few years, with growth supported by capacity expansion, new contract wins, and broader cloud/data center momentum.
- Indus Towers in India is pursuing digital operations transformation through Airtel’s telco-grade platforms and energy optimization aimed at eliminating diesel from sites via solarization and battery-bank deployment, with further room to scale these efforts.
- A key ESG priority is increasing the share of energy from alternate and renewable sources, supported by solar-powered deployment and lower diesel consumption across network infrastructure.
- Demand is concentrated in the top 1,000 cities, and the company will sharpen acquisition efforts in these towns while targeting customer cohorts with stronger engagement and retention to build a higher-quality customer base.
- Fiber home-pass expansion will be accelerated, while FWA-led expansion will be reduced and used only as an interim solution until areas can be fiberized; the One Airtel convergence strategy is intended to deliver a unified customer experience and deepen customer relationships as adoption grows.
- Mobile strategy remains centered on ARPU growth through premiumization, with healthy customer acquisition supported by more precise personalization and customer insights, and management believes long-term ARPU improvement depends on a more rational industry pricing structure that better monetizes data usage growth.
- Long-term mobile ARPU growth is expected to rely on industry pricing becoming more rational so data consumption can be monetized more effectively.
- Execution on B2B is focused on strengthening the infrastructure backbone for enterprise customers through sustained investment in network quality, reliability, and resilience, while sharpening offerings around cloud, cybersecurity, and IoT and strengthening account management to deepen relationships and increase share of wallet.
- Delivery and service assurance will be strengthened through digital platforms and AI, with automated root-cause analysis and proactive fault resolution used to improve customer experience.
- AI is being scaled across customer, network, and internal operations, with management shifting from experimentation to use cases already generating measurable value and embedding AI into workflows to redesign operating models.
- The company is extending its efficiency efforts beyond operational savings into structural cost innovation, including initiatives in energy and virtualizing set-top boxes for IPTV.
- Capital and operational investments will continue to be directed toward future-proofing Airtel, indicating a sustained focus on strengthening the long-term business model.
- Future ARPU improvement is expected to come from plan upgrades, postpaid, international roaming, and top-ups, with management saying there is still significant room to expand ARPU on the base and that the Q2 prepaid pricing intervention has largely run its course.
- AI-related network traffic is currently very small but expected to increase, with Airtel building the capabilities and investment needed to support higher uplink demand; the near-term investment required is not expected to be substantial at present, though spending will be made as required if demand grows.
- The Rs 299 pack is characterized as an internal experiment on the company’s base to move ARPU higher, rather than a complete fix to pricing architecture, and management says a meaningful pricing-architecture correction requires the industry to move more decisively toward charging for data.
- Core business capex is expected to remain aligned with existing guidance, while the company plans to increase investment in cloud capabilities and data centers as it scales from a 200-250 megawatt setup toward a gigawatt.
- Incremental capital spending is being directed toward data centers and cloud capabilities rather than wireless or home broadband, and management links these investments to a broader build-out strategy.
- The company sees substantial headroom to upgrade customers into postpaid, citing a current base of 30–31 million postpaid customers and a market of postpaid look-alike users, and it intends to further accelerate conversion rates.

**Delivered this quarter (executed actions)**

- Bharti Airtel submitted its earnings call transcript for the quarter and six months ended September 30, 2026 under Regulation 30 to the NSE and BSE, and the audited Q2 and first-half FY2026 transcript was also uploaded to the company website.
- Bharti Airtel delivered another strong quarter, with consolidated revenue rising 4% sequentially to about Rs.60,900 crores, Africa constant-currency revenue up 6.7%, India excluding passive infrastructure up 3.2%, consolidated EBITDAaL up 5.5% to about Rs.31,500 crores, EBITDAaL margin at 51.7%, and operating free cash flow above Rs.19,000 crores after capex of about Rs.12,500 crores.
- India excluding passive infrastructure generated EBITDAaL of over Rs.20,400 crores, up 4%, with margin expanding to 52.7% and operating free cash flow close to Rs.13,000 crores despite quarterly capex of Rs.7,430 crores.
- Bharti Airtel invested about Rs.2,900 crores in a strategic land parcel to support its one-gigawatt data center capacity ambition and improved consolidated net debt to EBITDAaL to about 0.70, while India excluding passive infrastructure fell below 1x to 0.96x.
- The India business showed broad-based momentum, led by mobile portfolio premiumization, steady homes growth through convergence, strong Airtel Business performance, and double-digit digital portfolio growth.
- Airtel Money lending services launched in Q2 and gained momentum as the company expanded into newer geographies, while Airtel Finance’s monthly loan disbursement run rate reached about Rs.770 crores.
- Airtel Payments Bank ended Q2 with more than 125 million monthly transacting users, an annualized revenue run rate above Rs.3,500 crores, and deposits above Rs.4,400 crores, with both revenue and deposits growing year on year.
- Airtel Cloud gained momentum as more critical services went live, new customer logos were added, and the services portfolio expanded, while the company also expanded its data center and cloud growth pipeline through a strategic land investment.
- Group synergies across technology, network, operations, supply chain, and talent produced realized benefits in growth and cost savings, including homes and B2B growth in Africa and lower capex and opex.
- Indus Towers India advanced a digital operations transformation that improved workflow rigor, field productivity, and execution visibility, while also pursuing energy optimization through solarization and battery-bank deployment to reduce diesel use.
- Airtel Money Africa was listed on the London Stock Exchange in October at an implied valuation of about $7 billion, marking one of London’s largest IPOs and bringing the number of London-listed subsidiaries to two.
- Solarization expanded across the network over the last two years, with about 50,000 sites now operating on solar power to reduce diesel consumption and increase the share of alternate and renewable energy.
- In mobile, Bharti Airtel added 0.7 million revenue-earning customers and 2.9 million smartphone data customers in the quarter, while post-paid delivered record net additions of 1.2 million, rose to 8.3% of the base, and contributed nearly 30% of customer net adds over the last four quarters.
- ARPU increased to Rs.271 from Rs.264, helped by one extra day in the quarter, while management said the Q2 prepaid pricing intervention had largely worked through the base.
- Homes delivered net additions of 670,000, with momentum building from the prior quarter, and Digital TV lost over 4 lakh customers, largely due to the DTH business, although IPTV adoption remained strong.
- Airtel Business revenue increased to about Rs.5,800 crores, up 3.8% sequentially and 11.4% year over year, supported by large deal wins across core connectivity and the digital portfolio and a strong funnel and order book.
- The digital portfolio posted about 4% sequential revenue growth, supported by traction in cloud, cybersecurity, IoT, digital platforms, and CPaaS, along with notable deal wins.
- The company said its network and acquisition actions are already improving portfolio quality and customer durability, while the shift toward fiber is strengthening quality and retention and the One Airtel convergence plan is deepening engagement and customer lifetime value.
- Airtel strengthened customer experience through upgrades to the transport layer beneath the 5G network, construction of edge data centers, AI-led workmanship tools for homes installation and service quality, and a unified customer data platform with the Converge Data Engine for more personalized engagement.
- Over the past two quarters, Bharti Airtel built a homegrown Agent Bridge platform and added GPU capacity across data centers to accelerate AI deployment across customer-facing and internal journeys.
- ... more in `stocks/BHARTIARTL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a quarter of broad-based growth, disciplined cash generation and a steadily strengthening strategic position, while acknowledging that heavy investment would continue to weigh on near-term spending. Consolidated revenue, EBITDA and operating cash flow all rose, and leverage improved further, even as elevated capex kept operating free cash flow under scrutiny; management also pointed to recent rating upgrades as validation of capital discipline. Africa was framed as the group’s central growth engine, with the region continuing to outperform, annualized EBITDA above Rs.35,000 crores, and the Airtel Money business scaling quickly with quarterly revenue above $400 million and 26% constant-currency growth. In India, mobile momentum remained strong, supported by record postpaid additions and better smartphone data mix, while management said there was still substantial room for ARPU expansion without an immediate tariff increase. At the same time, home growth was being redirected toward fiber after early FWA economics proved weaker, and B2B was shifting toward a higher digital mix. Management guided to continued heavy investment in data centers, AI and cloud, with annual capex around the $4 billion level, while near-term growth remained tied to execution across these priorities.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Telecom services

**MGS (management narrative): 8** (previous 8)
- Consolidated revenue rose ~4% QoQ to ~Rs.60,900 crores and EBITDAaL rose ~5.5% QoQ to ~Rs.31,500 crores, with operating free cash flow >Rs.19,000 crores despite ~Rs.12,500 crores capex
- India EBITDAaL >Rs.20,400 crores (+4% QoQ) with margin expanding 40 bps to 52.7%; consolidated net debt/EBITDAaL improved to ~0.70x and India ex-passive to 0.96x
- ARPU increased to Rs.271 (from Rs.264), postpaid delivered record net adds of 1.2 million, and the 5G user base crossed 200 million
- Homes added 670,000 net subs; Airtel Business revenue reached ~Rs.5,800 crores with 11.4% YoY growth and cited large deal wins and a strong funnel/order book
- Financial services scaling: lending disbursements at ~Rs.770 crores/month; Airtel Payments Bank >125 million MTUs, ARR >Rs.3,500 crores, deposits >Rs.4,400 crores
- Data center and cloud momentum: Rs.2,900 crores land acquisition toward a 1 GW capacity ambition; Nxtra revenue growth from capacity additions and new contracts; Airtel Cloud added logos

**RSS (risks from the call): 8** (previous 5)
- Digital TV lost >400,000 subscribers in the quarter, indicating continued pressure in legacy DTH
- Handset affordability headwinds are slowing low-end smartphone upgrades, softening the near-term upgrade cycle
- Mobile continuity was hurt by tariff changes and severe Northeast weather, weighing on recharges and net adds; Hexacom underperformed due to this region-specific disruption
- Home broadband profitability under pressure given heavy fiber/CPE investment and prior low-ARPU acquisition quality issues; some fiber availability constraints in parts of the Northeast
- Management expects normalization: tariff-related churn to ease and Q3 to improve, with a tailwind as Northeast recharge patterns normalize
- Risk approach articulated: selective use of FWA in favor of fiber-led strategy, focus on higher-quality customer cohorts and convergence to improve durability/ARPU
- Caution on bare-metal GPU leasing due to counterparty/return risk suggests disciplined avoidance of higher-risk DC exposure; leverage improved to ~0.70x, providing financial resilience

**BOS (brokers' opinion): 8** (previous 8)
- ICICI Direct rates the stock Buy with a ₹2,400 SOTP-based TP vs CMP ₹2,055 (+17%), anchored on India wireless ARPU uplift and subscriber momentum (ARPU ₹271 in Q2FY27 after pricing action)
- Named catalysts: tariff hikes/ARPU improvement, upgrades and postpaid adoption, continued 4G/5G net adds, Airtel Money Africa listing/monetisation, and Nxtra/data-centre expansion with GPU/AgentBridge monetisation
- Q2FY27 operating momentum cited as underpinning upside: consolidated revenue ₹60,878 crore, India wireless revenue ₹30,943 crore, adjusted PAT ₹9,015 crore, 4G/5G data sub-base 304.6 mn, supporting sustained FCF and premium valuation
- Thesis includes differentiated adjacencies beyond core wireless (Africa monetisation; AI-enabled DC/AgentBridge) and disciplined capex reallocation to fibre/transport/data centres

**BRS (brokers' risks): 7** (previous 8)
- Worst broker-flagged risk: delay in tariff hikes could derail ARPU progression, with the recommendation explicitly contingent on sustained ARPU/subscriber momentum and warning of valuation pressure if levers don’t sustain
- Operational competitive risk flagged: potential market-share losses in the wireless business
- Execution/financial sensitivity: if FCF weakens or capex ramps above guidance, leverage/return ratios could deteriorate; broker highlights net debt (ex-lease) of ₹88,277 crore as context
- No governance, regulatory enforcement, or fraud issues flagged; sentiment remains aligned on Buy, suggesting risks are viewed as manageable rather than thesis-breaking

**NPS (news positives): 8** (previous 8)
- Anchor positive: Strong Q2 FY27 delivery — consolidated revenue Rs 60,878 crore (+16.7% YoY) with ARPU at Rs 271 and YoY net profit growth reported at ~24–31%; shares rose >3% on the print (items dated Nov 5–6, 2026)
- Company-specific expansion: MoU with Assam govt to build three data centers (Jorhat 10MW Rs 2bn; Silchar 15MW Rs 2.55bn; Guwahati 15MW Rs 2.5bn) — total 40MW, first-phase spend Rs 7.05bn; alongside an additional Rs 15bn plan for 4G/5G in the state (Nov 25–26, 2026)
- Brokerage-backed outlook naming Airtel as top pick and issuing Buy ratings with TP ~₹2,380–₹2,395, citing Q2FY27 outperformance (10% YoY revenue vs sector 8.5%), ARPU +7%, subscriber growth, RMS ~41%, and FY26–29 revenue/EBITDA CAGR of ~14–15% with >₹2.3T cumulative FCF (Nov 19 & Nov 27, 2026)
- Subsidiary capital action: Airtel Africa launched a buyback (up to 1% of issued share capital; Barclays to purchase $60–$70m by Mar 30, 2027), a shareholder-return supportive step (Nov 27, 2026)
- Listed-sub exposure momentum: Airtel Money flagged as likely FTSE 100 inclusion; shares up ~1.7% to 215.5p on the update (Nov 26, 2026)

**NNS (news negatives): 6** (previous 6)
- Anchor negative: Airtel was forced to reintroduce the ₹299 entry-level prepaid plan after withdrawal triggered churn, highlighting limits to ARPU-led pricing without subscriber losses (Nov 6 & Nov 11, 2026)
- Operational softness: Net mobile subscriber additions dropped to 0.7m in Q2FY27 from 3.3m in Q1FY27, with press noting churn risks around tariff actions while Jio’s adds rose (Nov 4 & Nov 9, 2026)
- Regulatory headwind: TRAI’s directive to prioritize low-priced packs on digital storefronts raises downtrading concerns; operators flagged revenue risk though analysts gauge <1% mobile revenue/ARPU impact for Airtel (Nov 27, 2026)
- Product/service issue: 5G ‘Fast Lane’ slicing compatibility gaps on several handset brands (Pixel/Motorola/Nothing) causing user frustration with no clear fix timeline (Oct 22, 2026)
- Capital-markets sentiment at subsidiary: Airtel Money traded below its 196p IPO issue price post-stabilization, with the stabilization manager deploying most of the greenshoe — indicating softer-than-expected demand (Nov 2 & Nov 6, 2026)

## 6. Broker reports (S3 `aiBrokerReport_output/BHARTIARTL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Direct, 2026-11-09** (Q2FY27): Buy; TP 2400 (previous None); CMP 2055  [`Main_BHARTIARTL_Q2FY27_cc86c3530e6b94c10d24a389.json`]

Thesis: Airtel's India wireless momentum is the core investment thesis: rising ARPU supported by pricing actions and sustained subscriber additions underpin revenue growth and margin expansion. The company is also scaling enterprise and international franchises while converting strong operating cash flows (driven by healthy wireless margins) into balance-sheet strength, which supports the SOTP-based target of ₹2,400/share. The call is conditional on continued ARPU improvement, subscriber growth, and the company converting tariff and product initiatives into sustained FCF generation.

Catalysts: Tariff hikes / ARPU improvement; Further upgrades and postpaid adoption driving ARPU; Continued 4G/5G net additions and subscriber base growth; Airtel Money Africa listing and monetisation; Nxtra/data-centre expansion and GPU/AgentBridge monetisation

Risks: Market share losses in wireless business; Delay in tariff hike

Q1FY27 reports (for TP changes): PL Capital: Buy TP 2275; Axis Direct: Buy TP 2530

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-07 [Macquarie's Inclusion of Bharti Airtel in Asia Strategy; +0.75/-0.05]: Macquarie has selected Bharti Airtel as part of its Asia Diviner strategy, highlighting the company's role in India's expected resumption of mid-teens earnings growth and returns after a recent lull. The brokerage notes that while India's traditional appeal faced challenges from surging earnings in South Korea and Taiwan, this trend is reversing, positioning Bharti Airtel favorably within India's 
- 2026-12-05 [Airtel Money's Emerging Market Appeal in London; +0.7/-0.0]: The article highlights Airtel Money's presence and appeal in London, emphasizing that the platform continues to attract interest from emerging markets. This suggests Bharti Airtel Ltd's financial services arm is maintaining or expanding its influence beyond domestic markets, potentially enhancing its international footprint and revenue streams.
- 2026-12-03 [Bharti Airtel's Postpaid International Roaming Plan Commitment and Penalty; +0.2/-0.6]: Bharti Airtel launched new postpaid plans bundling free international roaming packs for primary and family members. However, the plans include a 90-day 'Commitment Period' during which customers must remain on Airtel's postpaid plan with international roaming benefits. If customers disconnect, port out, or migrate to prepaid within this period, they face an exit penalty of Rs. 2,000 + GST per numb
- 2026-12-03 [Bharti Airtel's Subscriber Base Decline and Market Competition; +0.1/-0.75]: Bharti Airtel experienced a decline of 2.4 million active subscribers in October, marking its sharpest fall in 11 months, reducing its base to 489.09 million. The elevated churn was attributed to a mid-August tariff intervention, which Airtel rolled back in early November to aid recovery. In contrast, Vodafone Idea added 0.4 million subscribers, its first gain in 10 months, while Reliance Jio main
- 2026-11-27 [Anticipated Telecom Tariff Hike & Analyst Recommendation; +0.9/-0.0]: Jefferies anticipates a telecom tariff hike in April of next year, identifying Airtel as their top pick within the sector. This outlook suggests potential for increased average revenue per user (ARPU) and improved profitability for Bharti Airtel Ltd.
- 2026-11-26 [Bharti Airtel's Data Centre and Network Expansion in Assam; +0.95/-0.0]: Bharti Airtel has signed an MoU with the Assam state government to establish two new data centers in Jorhat (10MW, Rs2bn investment) and Silchar (15MW, Rs2.55bn investment). These are in addition to a 15MW data center already under construction in Guwahati (Rs2.5bn investment, scheduled for completion by March 2028). Upon completion of all three facilities, Bharti Airtel's total data center capaci
- 2026-11-26 [Airtel Money's Potential FTSE 100 Inclusion; +0.9/-0.0]: Airtel Money is likely to be included in the FTSE 100 index during the next quarterly review, according to indicative data from FTSE Russell. Following this news, Airtel Money's shares were up 1.7% to 215.5p, compared to its IPO pricing of 196p in early November.
- 2026-11-26 [Airtel Uganda Dividend Declaration; +0.8/-0.0]: Airtel Uganda Limited announced the closure of its books and declared an interim dividend. While the specific details of the dividend (amount, record date, payment date) are not available in the provided text, the declaration itself signifies financial health and a return to shareholders.
- 2026-11-25 [Bharti Airtel's Data Center Expansion in Assam; +0.9/-0.05]: Bharti Airtel Ltd is set to invest approximately 12 billion rupees (around $130 million or ~1,200 crore) in establishing three new data centers in the Indian state of Assam. These facilities will have a combined capacity of 40 MW. The investment includes a 15 MW data center in Guwahati (approx. 7 billion rupees), a 10 MW facility in Jorhat (approx. 2 billion rupees), and a 15 MW facility in Silcha
- 2026-11-23 [Bharti Airtel Foundation's Educational Scholarships & CSR Initiatives; +0.75/-0.0]: Bharti Airtel Foundation, the philanthropic arm of Bharti Enterprises, has granted 55 scholarships to engineering students at Chandigarh University. These scholarships, part of a program launched in 2024, are valued at over Rs 7 crore (cumulative Rs 7.7 crore over four years) and cover 100% of tuition, hostel, and mess fees. The initiative targets deserving students from diverse socio-economic bac
- 2026-11-19 [Airtel Achieves Top Brand Value in India; +0.9/-0.0]: Bharti Airtel has been recognized as India's most valuable brand in Kantar's 2026 BrandZ report, becoming the only brand to exceed a $40 billion valuation. This marks a significant improvement from its 2025 position within the top three. The report attributes this success to strong tailwinds in the telecom sector, driven by high data consumption, and highlights Airtel's strategic evolution into a 
- 2026-11-19 [Positive Analyst Coverage for Airtel's Mobile Commerce and Africa Operations; +0.8/-0.0]: Several financial institutions have initiated or resumed coverage on key subsidiaries of the Airtel group. Airtel Mobile Commerce NV received multiple positive ratings, including 'buy' from Citigroup and Jefferies, and 'overweight' from Barclays and JP Morgan, alongside a 'neutral' initiation from Goldman Sachs. Concurrently, BofA Global Research resumed coverage on Airtel Africa with a 'buy' rati
- 2026-11-15 [Stock Recommendation and Technical Outlook; +0.95/-0.0]: A market expert from Motilal Oswal Financial Services has recommended buying Bharti Airtel shares, setting a target price of Rs.2,230 and a stop loss of Rs.2,040. Technical analysis indicates strong bullish momentum, with the stock forming a bullish candle and nearing a pole-and-flag breakout. A decisive move above Rs.2,120 is expected to trigger a sharp upmove towards its all-time high of Rs.2,15
- 2026-11-14 [Road Infrastructure Restoration; +0.1/-0.0]: Bharti Airtel is undertaking road restoration work in various locations including Bharathi Salai, Quaid-e-milleth Rd, Kutchery Rd, R.a. Puram 2nd Main Rd, Thiru Vi. Ka. High Rd, Royapettah High Rd, Uthamar Gandhi Salai, Haddows Rd, and Sterling Rd (D-114, 116, 119, 121). This activity indicates ongoing infrastructure development and subsequent civic responsibility in restoring public property afte
- 2026-11-13 [Airtel Payments Bank IPO Consideration; +0.6/-0.1]: Bharti Airtel's payments business, Airtel Payments Bank, is reportedly exploring an Initial Public Offering (IPO) and is considering a debut on the stock market. This indicates a potential strategic move to unlock value and raise capital for the subsidiary.
- 2026-11-11 [Bharti Airtel's ARPU Strategy and Subscriber Retention Challenges; +0.2/-0.5]: Bharti Airtel faced a 'revenue conundrum' as it was forced to reintroduce an entry-level prepaid plan (₹299/month) after its withdrawal led to subscriber churn and a sharp dip in customer additions. This highlights the challenge in increasing Average Revenue Per User (ARPU) while retaining subscribers in a competitive market. Despite this setback, Airtel's monthly ARPU stood at ₹271 in Q2 2026-27,
- 2026-11-09 [Prepaid Recharge Promotional Offers; +0.7/-0.1]: Bharti Airtel has launched a 'Buy 1 Get 1 Free' promotional offer on its Rs.349 and Rs.399 prepaid recharge plans. This limited-period scheme, available to select subscribers via the Airtel Thanks app, effectively doubles the validity of these plans to 56 days and significantly reduces the effective monthly cost. The plans include benefits such as daily data (2GB/day for Rs.349, unlimited 4G/5G fo
- 2026-11-09 [Home Broadband Business Outlook; +0.3/-0.4]: Airtel's home broadband segment showed growth, with customer additions increasing by 4.7% QoQ to 15.36 million by the end of September. However, the management indicated a strategic shift, scaling back fixed wireless access (FWA)-led expansion. The deployment of fibre-to-the-home (FTTH) connections is expected to take longer, which could potentially impact the near-term growth trajectory of home b
- 2026-11-09 [Valuation and Market Perception; +0.1/-0.3]: Bharti Airtel's stock has remained flat in 2026. Its valuation, based on market capitalization to EBIT (excluding Africa telecom and Indus Towers), stands at approximately 24x, which is about a 10% discount compared to Jio. The market perceives Jio Platforms as a 'clean play' on Indian telecom services, whereas Bharti's diversified business interests, including passive infrastructure (Indus Towers
- 2026-11-09 [Airtel Money IPO Performance; +0.3/-0.3]: Airtel Money concluded its London IPO by exercising the remaining portion of its greenshoe option, adding a modest £237,360 and bringing the total deal size to £529.4 million. During the stabilization period, the stock largely traded below its 196p issue price, though it showed some recovery towards the end. Despite the initial trading performance, bankers involved in the IPO expressed satisfactio
- 2026-11-09 [Mobile Subscriber Performance & ARPU Strategy; +0.4/-0.5]: Bharti Airtel experienced a significant decline in net mobile subscriber additions, falling from 3.3 million in Q1FY27 to 0.7 million in Q2FY27, while rival Jio saw an increase. This divergence is partly attributed to Airtel's tariff adjustments, including the reintroduction of its Rs.299 prepaid plan. Despite the subscriber slowdown, Airtel's mobile Average Revenue Per User (ARPU) grew by 2.7% Qo
- 2026-11-06 [ARPU Growth Outlook; +0.8/-0.1]: An executive from Bharti Airtel Ltd. indicates that the company continues to see significant potential and 'headroom' for Average Revenue Per User (ARPU) growth.
- 2026-11-06 [Tariff Strategy & Churn Management; +0.2/-0.6]: Bharti Airtel has reintroduced its Rs.299 entry-level plan, which was previously withdrawn in August. This decision was made due to concerns over customer churn. Executives also stated that more tariff levers will be utilized in the future, indicating ongoing strategic adjustments to pricing.
- 2026-11-06 [Airtel Money Performance Trend; +0.1/-0.7]: Airtel Money's performance is noted to be 'just below' as a period of stabilization has ended. This suggests a potential decline or a shift from a stable state, possibly indicating a challenging phase for the service.
- 2026-11-05 [Stock Market Reaction; +0.2/-0.2]: Following the Q2 results announcement, Bharti Airtel's shares closed marginally lower (0.5% on NSE, 0.19% on BSE). However, the stock has shown strong performance over longer periods, rallying 4.46% in one week, 15.68% in one month, and an impressive 121.56% over three years.
- ... 48 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **DC / enterprise revenue** (ai_dc / connectivity): Nxtra MW and revenue (Bharti); data / enterprise segment (Tata Comm). Source: PPT
- **Order book (equipment makers)** (ai_dc / connectivity): order book; DC/optical share. Source: PPT
- **Margin** (ai_dc / connectivity): EBITDA margin trend. Source: quarterly_pnl

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

