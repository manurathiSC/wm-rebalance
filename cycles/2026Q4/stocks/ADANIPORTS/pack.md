# ADANIPORTS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**Adani Ports and Special Economic Zone Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ADANIPORTS/`.

- **infra** (SCTR_0005): held, start weight 6.61%; sub-sector **ports** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 427,154 cr; rank (trading universe) 16; GICS Marine Ports & Services; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 17,119 cr | 6,955 cr | 40.6 | 4,886 cr | 24.03 | 13.5 | 1.14 | 10,209 cr | 6,395 cr |
| 2023 | 20,852 cr | 8,139 cr | 39.0 | 5,310 cr | 30.51 | 12.1 | 1.17 | 14,744 cr | 5,603 cr |
| 2024 | 26,711 cr | 11,602 cr | 43.4 | 8,566 cr | 41.16 | 17.4 | 0.93 | 15,197 cr | 7,780 cr |
| 2025 | 30,475 cr | 14,396 cr | 47.2 | 11,092 cr | 49.96 | 19.2 | 0.82 | 18,533 cr | 10,484 cr |
| 2026 | 38,736 cr | 17,143 cr | 44.3 | 12,806 cr | 59.11 | 16.2 | 0.66 | 20,429 cr | 5,109 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 13,625 cr; 1y / 3y TTM NI CAGR 13.939 / 26.117; quality comment: valid data
- Net debt Rs 51,495 cr at 31-Mar-26 (total debt 63,399 - cash 11,904, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 10,927 cr at 30-Sep-26; gross debt FY21 35,689, FY22 47,768, FY23 53,268, FY24 49,304, FY25 51,454, FY26 63,399. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.44; P/E 31.4 vs GICS industry-group (Transportation) median 21.1: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 28.6 / 23.5
- Estimates: FY1 revenue growth 17.531; FY1 / FY2 EPS growth 6.437 / 29.269
- Price: close 1,854.00; change 1m / 3m / 6m / 1y 0.2% / 12.5% / 2.8% / 22.2%; distance from 52-week high -6.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 66.03% (0.00 pp), MF 4.95% (-0.29 pp), FII 15.95% (0.37 pp), pledged n/a%
- Street: 24 recommendations, buy ratio 1 (3m ago 0.958333333333333)
- Quant percentiles: quality 35.0954, STG 68.6901, LTG 61.5156, value 41.4956, RS 1y 72.0312, momentum 70.0297; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 516.2082 cr/day; % days 91.5254; one-mil % 0.0194; max 0.0638.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ADANIPORTS/quarterly.csv` <- https://www.screener.in/company/ADANIPORTS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 7067.0 | 6.0 | 4367.0 | 62.0 | 254.0 | 2885.0 | 2413.0 | 11.32 |
| Dec 2024 | 7964.0 | 15.0 | 4802.0 | 60.0 | 247.0 | 3020.0 | 2518.0 | 11.67 |
| Mar 2025 | 8488.0 | 23.0 | 5006.0 | 59.0 | 426.0 | 3532.0 | 3023.0 | 13.95 |
| Jun 2025 | 9126.0 | 21.0 | 5495.0 | 60.0 | 453.0 | 3848.0 | 3311.0 | 15.34 |
| Sep 2025 | 9167.0 | 30.0 | 5340.0 | 58.0 | 837.0 | 3690.0 | 3120.0 | 14.39 |
| Dec 2025 | 9705.0 | 22.0 | 5786.0 | 60.0 | 189.0 | 3611.0 | 3043.0 | 13.25 |
| Mar 2026 | 10738.0 | 26.0 | 6020.0 | 56.0 | 900.0 | 3700.0 | 3308.0 | 14.45 |
| Jun 2026 | 10821.0 | 19.0 | 6253.0 | 58.0 | 853.0 | 4307.0 | 3650.0 | 15.71 |
| Sep 2026 | 11340.0 | 24.0 | 6807.0 | 60.0 | 378.0 | 4466.0 | 3682.0 | 15.72 |

## 3. Return since the last rebalance

- infra: 10.9% (2026-09-16 -> 2026-12-03); vs benchmark 4.2 pp; contribution 0.72 pp; peers (2) 6.7%; sub-sector 0.0 pp; stock-specific 4.2 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ADANIPORTS/Q2FY27/`)

Call: 2026-11-02; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87886.pdf

**Summary**

Management’s message was that the Evos acquisition gives APSEZ a strategically important, highly profitable European storage platform while keeping capital allocation disciplined. The company agreed to buy 100% of Evos BV for an enterprise value of EUR 2.56 billion, based on CY25 revenue of EUR 392 million and a 56% EBITDA margin, or 11.7x CY25 EV/EBITDA. Evos brings eight port-based terminals across five countries, strong links to major pipeline networks, and a contracted customer base with take-or-pay, CPI-linked agreements serving Tier-1 blue-chip clients, which management said supports stable cash flows. The growth case is centered less on new capacity and more on lifting utilisation, improving turnaround ratios, and expanding into higher-value services such as blending and distribution, with upside from transition fuels like SAF, biofuels, methanol and bioethanol. Management also pointed to a current ROCE of about 7% and said it could move into double digits over the next few years without incremental capex. Near term, the deal will push pro forma net debt/EBITDA to about 2.76x, before leverage trends back toward the 2.5x target over time.

**Positives**

- **Broad-Based Earnings Growth and Upward Guidance Revisions**: The company delivered a strong quarter with consolidated revenue up 24% year on year to INR11,340 crore and EBITDA up 23% to INR6,807 crore, supported by broad-based momentum across domestic ports, international ports, logistics and marine. Management increased FY27 revenue and EBITDA guidance by INR1,000 crore each and also lifted capex guidance, reflecting improved visibility and confidence that the growth trajectory is sustainable.
- **Domestic Port Network Expansion and High-Quality Asset Performance**: Domestic ports continued to generate industry-leading performance, with revenue up 13% while EBITDA margins held at 72.5%. The network is being expanded toward 1 billion metric tons across key assets including Mundra, Vizhinjam, Dhamra, Kattupalli and Ennore, and the completed 18 million metric ton expansion at Paradip strengthens the East Coast franchise and improves access to mineral and industrial demand in Eastern and Central India.
- **International Ports Becoming a Major Earnings Driver**: International ports posted their best-ever quarter, with revenue up 71% to INR1,839 crore and EBITDA more than tripling to INR878 crore, while margins expanded to 47.7% from 24.2% a year ago. The performance was led by Colombo, where the fully automated terminal delivered stronger-than-expected volumes and realizations, and further upside is expected as capacity is doubled from 1.6 million to 3.2 million TEUs and Phase 2 ramps up.
- **Logistics and Marine Businesses Scaling Rapidly**: The logistics segment grew 21% year on year, with recovery in container volumes and strong traction in asset-light and asset-zero businesses such as trucking and integrated freight forwarding. Marine also delivered standout growth, with revenue up 57% and EBITDA up 32%, supported by fleet additions, geographic expansion and entry into subsea solutions, while the fleet expanded to 138 vessels, reinforcing scale and diversification.
- **Visible Second-Half Growth Catalysts Across New Assets and Projects**: Management has clear visibility on multiple second-half contributors, including CT5, Colombo and Vizhinjam, with volumes, revenue and cost assumptions already largely in hand. Additional upside is expected from new businesses launched in September, EXIM yards moving into peak contribution, and the integration of the empty yard with warehouse operations, all of which should add incremental revenue and EBITDA.
- **Strong Balance Sheet and Disciplined Capital Deployment**: The company is expanding aggressively while maintaining financial discipline, having deployed more than INR30,000 crore of capex over the past two years with net debt to EBITDA at 1.8x. Management emphasized a strong balance sheet, careful capital allocation and a long-term investment horizon, which supports continued investment in capacity and growth without sacrificing financial flexibility.
- **Constructive Logistics Platform with Sustainable Economics**: Management views the logistics business as a durable growth pillar, with sustainable improvement expected as the integrated multimodal strategy is executed. The platform is scaling through trucking, international freight forwarding and ICD ramp-up, and its zero-capex, manpower-led structure supports margins that management says are better than competitors and likely to remain stable over time.
- **Strategic Capacity Investment Ahead of Demand**: Capex is being accelerated primarily in India to prepare for visible demand potential at key assets such as Mundra, Dhamra, Hazira and Vizhinjam. Management sees this as a proactive move to relieve capacity constraints, capture anticipated trade growth and potentially reach the 1 billion capacity target slightly ahead of 2031 if execution remains on track.
- **Improving Asset Mix and Commercial Monetization Opportunities**: The company is actively monetizing land and industrial opportunities within its port ecosystem, particularly at Mundra, Krishnapatnam and Dhamra, through warehousing and industrial-zone development. The empty-yard issue at Mundra was resolved constructively, and the new 120-acre facility is already full with plans for another 200 acres, creating a profitable end-to-end service offering that should improve productivity, turnaround time and cargo capture.
- **Positive Momentum in Commodity and Cargo Trends**: Underlying cargo trends are improving, with container operations normalizing after temporary disruptions, domestic volumes running at double-digit growth and coking coal supported by customer contracts and higher steel consumption. Coastal coal is emerging as a key growth opportunity, and the company believes its presence at both loading and discharge ports gives it a structural advantage in capturing this demand.
- **Disciplined International Expansion and Long-Term Strategic Advantage**: The company is actively evaluating international opportunities while applying strict return discipline, with any acquisition required to be accretive to both top-line and bottom-line growth. Management sees its long-term strategic horizon, automation capabilities and experience in building container terminals as a competitive advantage in developed markets, while liquid terminals are also viewed as attractive due to their role in the energy transition.

**Negatives**

- **Selective International M&A and Disciplined Capital Deployment**: The company is highly selective on overseas acquisitions and has already walked away from a potential transaction because it did not meet its required return-on-capital and shareholder return thresholds. This indicates a constrained M&A posture rather than aggressive expansion, with management unwilling to deploy capital unless the asset is expected to deliver returns comparable to the current business profile. The negative angle is not operational weakness but the failure to find overseas opportunities that clear the company’s investment hurdles.
- **Temporary Container Throughput Disruption**: Container volumes were negatively affected in the first quarter by manual storage operations used to support the maritime industry and congestion at Indian and overseas ports, which reduced productivity at Mundra and weighed on results. Management said the situation has since improved materially, with transshipment recovering and volumes rebounding above 800,000 in August, but the key downside theme is that network performance was vulnerable to operational bottlenecks and external congestion, creating a short-term hit to throughput and earnings.
- **Dry Bulk and Coastal Coal Structural Constraints**: The dry bulk and coastal coal businesses face structural challenges rather than purely temporary weakness. Iron ore exports at Dhamra were hurt after a vessel-related incident led to an export ban, creating a lasting volume setback. In coastal coal, the company captures materially better share at loading ports than at discharge ports, reflecting a fundamental mismatch caused by the location of power plants outside the catchment area. This creates a persistent gap in value-chain capture, even though management is trying to improve it through a rail-sea-rail strategy.
- **Marine Margin Pressure from Strait of Hormuz Disruption**: Marine EBITDA margins deteriorated in July and August because vessels could not transit the Strait of Hormuz, leaving multiple ships stranded and unable to reach contracted jobs while fixed costs and war insurance continued to be incurred. Around 7–8 vessels were affected, creating a direct hit to utilization and margins. Although conditions began to improve from September as transit resumed, the negative theme is the earnings sensitivity of the marine business to geopolitical route disruptions and the resulting inability to absorb fixed costs.
- **Persistent Haifa War-Related Operating Drag**: Haifa remains constrained by war-related or broader disturbance-related conditions, and management does not expect meaningful improvement from current levels. The issue is not a new deterioration but an ongoing adverse operating environment that limits the asset’s margin potential and creates a persistent drag on the international portfolio. Management’s view suggests stability at a depressed level rather than recovery, leaving this geography as a continuing source of weakness.

**Plans / guidance**

- Management raised FY27 revenue and EBITDA guidance by INR1,000 crore each, now targeting revenue of INR44,000 crore to INR46,000 crore and EBITDA of INR26,000 crore to INR26,500 crore, and also increased FY27 capex guidance by INR3,000 crore.
- Management said the FY27 capex increase will be focused primarily on India, with accelerated spending at Mundra, Dhamra, Hazira and Vizhinjam to capture anticipated demand growth and add capacity, while excluding international capex and any inorganic acquisition spend.
- The company expects the CT5 terminal to start operations in the coming weeks, which should add needed capacity after periods of congestion and high utilization, and management said continued execution could help reach the 1 billion capacity target slightly ahead of 2031.
- Vizhinjam Phase 2 remains scheduled for delivery by December 2028, and management said the project is still on track with no change to the timeline.
- Management expects Colombo’s CWIT Phase 2 to lift Colombo’s share of aggregate revenue at a higher margin as volumes rise toward 3.2 million, with further margin upside possible as economies of scale increase.
- Management said the international portfolio should not be assessed on a single EBITDA margin template; it wants one to two more quarters, including after Colombo reaches 3.2 million, before giving a more precise entity-by-entity view, while Australia is expected to remain broadly stable within a 1%–2% margin band and Tanzania should stay broadly constant aside from temporary volume variability from the planned 100-meter berth extension.
- The second half of FY27 is expected to be supported by Colombo, CT5 and Vizhinjam, with management saying volume, revenue and cost visibility is already strong and that CT5 is starting with secured volume, revenue and cost assumptions.
- Management expects new businesses launched in September, including EXIM yards at peak utilization and the integration of the empty yard with the warehouse, to contribute incremental revenue and EBITDA in the second half.
- Management said logistics growth is expected to remain sustainable and improve as it executes its integrated multimodal strategy, using trucking and international freight forwarding to capture Indian trade growth and cargo from neighboring ICDs, including ramp-up at Virochan Nagar and Malur.
- Management said full-year EBITDA margin guidance is assumption-based rather than formulaic, warned against extrapolating quarterly results mechanically, and indicated it will maintain strict operating cost discipline while maximizing revenue opportunities.
- Capex is being stepped up at Mundra, Dhamra, Hazira and Vizhinjam because management sees clear domestic demand potential, wants to anticipate future growth, and expects the higher spending to be driven by accelerated Indian projects rather than international expansion or inorganic acquisitions.
- The company is evaluating more than 20 international acquisition opportunities and will proceed only if a target improves both top-line and bottom-line growth at or above APSEZ’s own growth rate while also clearing filters on geopolitics, macroeconomics, financing conditions and local leadership quality.
- Management said overseas expansion will be more selective than its India playbook, with a primary focus on developed markets and a commodity-first, value-driven framework.
- Container terminals remain the primary international focus because management expects global container trade to keep growing through commoditization and industrialization, and it believes its automation capabilities provide an edge in developed markets.
- Liquid terminals are also under consideration as management expects ports to become gateways to the global energy transition.
- The improved realization and cost efficiency at CWIT are expected to remain sustainable, with further upside as volumes scale toward 3.2 million and revenue mix becomes more favorable.
- SEZ and land monetization remain part of the strategy, with continued warehousing and development efforts at Mundra and industrial-zone opportunities being explored at Krishnapatnam and Dhamra to attract industries and generate more cargo.
- Management said the company is planning to continue capitalizing Mundra land through warehousing and related infrastructure, including an integrated warehouse to support devanning and end-to-end services for customers.
- Coastal coal is being positioned as a key future growth area and the company is working on a rail-sea-rail strategy to improve end-to-end capture across the logistics chain.
- The company expects market share to improve in Q3 and Q4, though management cautioned that some recent cargo flows linked to the Middle East crisis may not repeat.

**Delivered this quarter (executed actions)**

- Consolidated Q2 revenue increased 24% year on year to INR11,340 crore and EBITDA rose 23% to INR6,807 crore, with growth broad-based across domestic ports, international ports, logistics and marine.
- Domestic ports revenue grew 13% while maintaining an industry-leading EBITDA margin of 72.5%, supported by capacity expansion efforts across Mundra, Vizhinjam, Dhamra, Kattupalli and Ennore toward 1 billion metric tons.
- The 18 million metric ton expansion at Paradip was completed, strengthening the East Coast franchise and improving access to mineral and industrial demand in Eastern and Central India.
- International ports delivered record performance, with revenue up 71% to INR1,839 crore and EBITDA more than tripling to INR878 crore, while EBITDA margin expanded to 47.7% from 24.2% a year ago.
- CWIT Colombo handled 2 million TEUs within 18 months of operations, and terminal capacity is being doubled from 1.6 million to 3.2 million TEUs to strengthen its transshipment hub position.
- Logistics revenue rose 21% year on year in Q2 FY27, container volumes rebounded 15% sequentially after the prior-quarter slowdown, truck revenue increased 28%, and integrated freight network revenues more than doubled.
- Marine revenue grew 57% and EBITDA increased 32%, supported by fleet additions, geographic expansion and entry into subsea solutions, while the fleet expanded to 138 vessels.
- More than INR30,000 crore of capex has been deployed over the past two years while net debt to EBITDA remained at 1.8x, indicating disciplined capital deployment alongside expansion.
- Mundra has been operating at about 90% to 92% average utilization in recent quarters, with some terminals above 100%, and Vizhinjam’s EXIM business has shown very good traction after launch.
- The company completed the 18 million metric ton Paradip expansion and continued advancing capacity and infrastructure build-out across key domestic ports including Mundra, Dhamra, Hazira and Vizhinjam.
- International EBITDA margin improved to 47.7% in the quarter, driven mainly by Colombo and also supported by Australia; Colombo’s fully automated terminal exceeded expectations on both revenue and volumes.
- Australia consolidation and stronger Tanzania throughput added to international performance, with Tanzania delivering its highest-ever container volume in 2Q.
- Container operations were temporarily hurt in Q1 by manual handling of stored boxes and congestion across Indian and overseas ports, but conditions improved from July, with more than 800,000 containers handled in August and similar run-rate performance in the current month.
- Liquid cargo continued to gain market share significantly, reinforcing the company’s strength in this commodity category.
- Coking coal performed well, supported by customer contracts and stronger steel consumption, and domestic volume growth was running in double digits by October 28.
- The Mundra empty-container yard dispute was resolved through a transparent, collaborative agreement that moved the activity inside the port premises, improving safety, security, cost efficiency, productivity and end-to-end turnaround time.
- The company has already opened a 120-acre empty yard that is full and is planning an additional 200 acres, alongside an integrated warehouse to provide end-to-end services and capture more cargo.
- Contract renegotiation on the Australian asset is underway, and one contract has already been reset to improve realizations.
- Colombo began operations on October 1, and management said shipping line contracts were already signed, providing direct visibility on revenue and volume for the port.
- EXIM yards are entering their peak phase, the empty yard business has begun, and warehouse integration is expected to add incremental revenue and EBITDA in the back half.
- ... more in `stocks/ADANIPORTS/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a constructive tone, saying the quarter showed resilience and the durability of the business model despite a challenging macro backdrop. Revenue and EBITDA each rose 19% year on year in Q1 FY27, to INR 10,821 crores and INR 6,541 crores, with domestic ports continuing to anchor performance and preserve an industry-leading 74% EBITDA margin. Growth in the core port business outpaced volume because of a better cargo mix, fuel surcharge pass-through, and higher associated services, while temporary disruptions at Krishnapatnam and softer Mundra container levels weighed on volumes. International ports were a standout, with record revenue, sharply higher EBITDA, and nearly tripled cargo volumes as Australian operations and Colombo ramped up. Logistics and marine also expanded, while management emphasized returns discipline, noting logistics RoCE improved to 10% and the balance sheet remained strong at 1.9x net debt-to-EBITDA. The company reiterated its push toward 1 billion metric tons of domestic capacity, with capex slightly ahead of guidance, and said it will continue to pursue selective acquisitions only if they meet strict return hurdles.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 5.9** (previous 7.7 at 2026-09-07); NA: none; caps: NNS capped at 3: SEBI enforcement/adjudication action settled with monetary payment by APSEZ MD and CFO reported in news theme_details; Composite ceiling: worst dimension NNS=3 capped QS at 5.9 (uncapped would be 7.3); sector label: Ports and logistics infrastructure

**MGS (management narrative): 8** (previous 8)
- Signed agreement to acquire 100% of Evos BV for EUR 2.56 billion at 11.7x CY25 EV/EBITDA, with disclosed CY25 revenue of EUR 392 million and 56% EBITDA margin
- Management states the deal is immediately accretive to top line and bottom line without diluting the group’s EBITDA profile
- Liquids handling capacity increases from ~5.5m cbm to ~11.5m cbm (~37 MMT), a step-change expansion of the liquids platform
- Contracted, CPI-linked take-or-pay agreements with Tier-1 customers support high visibility and hard-currency cash flows
- ROCE currently ~7% with management guiding to double-digit ROCE over the next few years without incremental capex, driven by utilization, mix, and efficiency gains
- Positioned to benefit from energy-transition products (SAF, biofuels, methanol/bio-methanol, bioethanol), adding higher-value services (blending, distribution) for incremental EBITDA

**RSS (risks from the call): 8** (previous 6)
- Near-term leverage rises to ~2.76x net debt/EBITDA post-transaction versus the 2.5x target, with a guided path back toward 2.5x by end-FY27
- Acquisition funded with euro-denominated debt at an approximate 4.5% cost of capital, aligning funding currency with hard-currency revenues to reduce currency mismatch risk
- Cash flow stability supported by mostly take-or-pay, CPI-linked mid- to long-term contracts with Tier-1 blue-chip clients
- Management does not flag regulatory, legal, or governance issues; leaseholds are long duration (some to 2070–2092) supporting operational continuity
- Mitigation plan articulated: deleveraging via operating cash generation, efficiency-led ROCE improvement without incremental capex, and balance sheet reorganization over time

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers are positive: PL Capital Buy (TP INR2,248 vs CMP INR1,761) and Motilal Oswal Buy (TP INR2,130; +25% vs CMP INR1,703)
- Upside thesis anchored to raised FY27 guidance (revenue INR440–460bn, EBITDA INR260–270bn, capex INR150–170bn) driven by higher-margin international ports and container terminal ramp-ups (CWIT/NQXT; international EBITDA margin 47.7%)
- Named capacity catalysts with identifiable triggers: CT-5 at Mundra to commence operations shortly with volumes secured; Letter of Award for two dry-bulk berths at Paradip; commissioning of Haldia bulk terminal
- Cross-broker corroboration on network expansion: Colombo transshipment capacity addition and rollout of integrated logistics and marine services to improve mix and margin visibility
- Further upside/valuation levers cited by PL Capital include asset monetisation (Vizhinjam 49% stake sale in process) and sustained international-terminal scale-up

**BRS (brokers' risks): 8** (previous 7)
- Worst broker-flagged risk: geopolitical disruptions at international ports (explicitly Haifa/Middle East) that could depress container/transshipment demand and impact volumes/margins
- Execution risk on named projects (CT-5, Colombo Phase II, Vizhinjam ramp-ups) is a stated condition for the Buy case; delays would affect volume and earnings progression
- Asset-specific operational constraint noted: temporary impact in Tanzania due to a 100m berth extension
- Financial sensitivity highlighted to capex phasing, cash generation and leverage; valuation depends on delivering port EBITDA and assigned multiples
- Despite these risks, broker sentiment is aligned (both Buy) and no governance/regulatory enforcement or fraud flags are raised

**NPS (news positives): 9** (previous 9)
- APSEZ to acquire 100% of Evos B.V. at €2.56bn EV (equity €1.18bn), adding 6.3m cbm across 8 European terminals with 56% EBITDA margin and long-term take-or-pay/CPI-linked contracts — a thesis-changing, company-specific expansion into Europe (items dated 2026-11-05/06)
- Acquisition financing of €2.775bn underwritten by MUFG (five-year term loan + two bridge facilities) at pricing 'well inside' prior group levels; investment-grade ratings (Baa3/BBB/BBB–) cited — evidences credible funding for the deal (2026-11-26/27)
- Strong operating and market validation alongside the deal: record 50 MMT cargo in Aug-2026 (+19% YoY) and raised FY27 guidance to ₹440–460bn revenue and ₹260–270bn EBITDA after Q2 (₹11,340cr revenue, PAT +16.5–17% YoY); Fitch affirmed BBB– Stable (2026-10-28/29 and 2026-09-02/03)

**NNS (news negatives): 3** (previous 8)
- SEBI settlement of disclosure violations involving APSEZ MD Karan Adani and CFO B. Ravi; both paid ~₹1.37m each to dispose adjudication proceedings tied to PMC Projects transactions — a formal regulatory action with monetary consequence (2026-09-10)
- Political/reputational risk: AAP’s Arvind Kejriwal alleged drugs are entering India via APSEZ’s Mundra Port, potentially inviting scrutiny of operations (2026-09-21/22)
- Operational/geopolitical headwinds reported: Haifa port volumes down 24% due to West Asia war and rail container volume declines (–11% in Q2FY27, –19% in Q1) flagged as risks (2026-09-04)

## 6. Broker reports (S3 `aiBrokerReport_output/ADANIPORTS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-28** (Q2FY27): Buy; TP 2248 (previous 2243); CMP 1761  [`Main_ADANIPORTS_Q2FY27_07b790d67f041c7f50fe690f.json`]

Thesis: PL Capital's Buy call is anchored on a raised FY27 guidance that lifts revenue, EBITDA and capex assumptions, driven chiefly by an international-ports led margin expansion and ramp-up of high-margin container terminals such as CWIT/NQXT. The firm highlights accelerating contributions from international ports, marine fleet growth and logistics scale-up alongside capacity additions at domestic ports and new ICDs as the engine for sustainable EBITDA growth. Management's targets — including ambitious domestic port capacity and asset monetisation plans — underpin the valuation and justify the maintained target price. The recommendation is therefore conditional on timely execution of CT-5/Colombo Phase II/Vizhinjam ramp-ups and successful monetisation or acquisitions that sustain the higher-margin mix.

Catalysts: 

Risks: 

**Motilal Oswal, 2026-10-23** (Q2FY27): Buy; TP 2130 (previous None); CMP 1703  [`Main_ADANIPORTS_Q2FY27_16fe5e72ae892936cd137f75.json`]

Thesis: Adani Ports & SEZ is benefiting from a recovery in container and dry bulk volumes and is expanding terminal capacity to capture rising transshipment and cargo demand, which should support volume growth and stronger throughput. The company’s recent project awards and capacity additions (domestic and at Colombo) enhance its network footprint and position it to convert traffic growth into earnings. Integrated marine services and end-to-end logistics initiatives should improve revenue mix and margin visibility over time. The investment case relies on sustained cargo demand recovery and successful ramp-up of new capacity.

Catalysts: Recovery in container and dry bulk volumes; Letter of Award for two dry bulk berths at Paradip (new capacity and long-term concession); Expansion of Colombo Port capacity increasing transshipment handling potential; Commissioning of new terminals (e.g., Haldia bulk terminal) and other capacity additions; Continued roll-out of integrated logistics and marine services improving service offering and cross-sell

Risks: Port disruptions related to geopolitical events (e.g., Middle East crisis) impacting volumes; Ongoing geopolitical uncertainties that could depress container and transshipment demand; Weakness in specific cargo segments (for example coal) which can reduce volumes at some terminals

**Emkay Global Financial Services Ltd., 2026-12-06** (Q2FY27): Buy; TP 2300 (previous 2200); CMP 1917  [`Main_ADANIPORTS_Q2FY27_bf9559d46a90626aceec3a8d.json`]

Thesis: APSEZ's acquisition of Karanja Terminal (KTLPL) gives the company a strategic foothold adjacent to JNPT and expands its domestic footprint, adding the asset as the 17th domestic port in APSEZ's portfolio. The deal is expected to diversify revenue streams into dry bulk, multipurpose and offshore logistics and to be monetised through a planned modernization and capacity expansion to 10mntpa at KTLPL. Management plans to invest in the asset and the firm retains a BUY stance and has rolled forward its SOTP-based target price to factor in the acquisition. The thesis depends on successful commissioning and utilization of the acquired terminal in the near term to support forecasted margin and return improvement.

Catalysts: Completion of the Karanja (KTLPL) acquisition and its brownfield expansion plan (initial investment Rs6.82bn).; Commissioning and ramp-up of KTLPL to targeted capacity (planned doubling to 10mntpa) with commissioning expected within 12 months.; APSEZ's planned portfolio capacity expansion to 1bn tpa by FY31 via domestic and international port additions and efficiency gains.; Efficiency gains at existing ports and congestion at JNPT driving incremental volumes to adjoining ports like Karanja.; Execution of Ambition 2031 investments and internal accrual generation supporting capex and improving return ratios.; Progress on Vizhinjam (AVVPL) and other international port projects that feed into the SOTP valuation.

Risks: Karanja terminal currently lacks rail connectivity, constraining hinterland linkages and throughput potential.; Concession extension is contingent on fulfilment of conditions (extension 15-40 years), creating regulatory/execution risk.; Near-term capex requirements for modernization and capacity doubling are elevated versus historical capex intensity, pressuring free cash flow if execution slips.; ROCE and valuation upside for KTLPL assume high utilization (assumption: 80% utilization); utilization shortfalls would depress returns.; Realization trajectory for KTLPL relies on a 5% realization CAGR assumption; weaker realizations would reduce revenue and EBITDA versus forecasts.; Valuation is dependent on SOTP multiples and EV/EBITDA assumptions for domestic ports; multiple compression would undermine the target price.

**Motilal Oswal Financial Services, 2026-05-29** (UNKNOWN): Buy; TP 2050 (previous None); CMP 1805  [`Main_ADANIPORTS_UNKNOWN_7dd6f669c1ca9b346f29abc4.json`]

Thesis: APSEZ's thesis rests on diversified, multi‑modal growth where container momentum and targeted capacity expansions underpin durable volume growth — the integration of NQXT drove a volume uptick (~15% YoY in Apr'26 vs. ~13% in FY26) that management expects to sustain. The company is expanding logistics and marine capabilities to capture higher wallet share (including plans to grow its MMLP network from 12 to 16 and develop acquired land), while acquisitions (Jaypee land access of ~243 acres and a stake in Meridian) broaden its asset base. Management's guidance and our valuation rely on continued market share gains in containers (domestic share noted at 26% as of Mar'26 and container market share expanding to 45.5% from 36% during Mar'20–Mar'26) and healthy marine growth. The Buy call is predicated on the successful execution of these expansions and integrations and on valuation premised on 16x FY28E EV/EBITDA.

Catalysts: Sustained container momentum and the integration benefit from NQXT (volume growth cited in Apr'26 and FY26).; Planned capacity additions at key ports (Mundra, Vizhinjam, Dhamra) that are expected to raise container handling and throughput.; Acquisition of Jaypee Fertilizers & Industries (provides access to ~243 acres in Kanpur) to develop MMLPs and warehousing.; Acquisition of a 51% stake in Meridian Transportes Marítimos S.A. plus Meridian’s 10‑year contract for deployment of vessels.; Expansion of marine and offshore services via Astro Offshore and partnerships (e.g., with Oceaneering) to capture higher‑margin international work.; Regulatory/legal positive: the US Department of Justice permanently dropping the criminal case against Adani Group (explicitly called a rerating catalyst).

Risks: Subdued dry‑bulk volumes at certain domestic terminals that have impacted volumes and margins (explicitly noted).; Execution and integration risk from recent acquisitions and expansions (examples cited: NQXT integration, Jaypee land development, Meridian stake).; Dependence on external demand drivers and government directives for coal‑based power plants to run at higher utilization, which influences cargo flows.; Ongoing geopolitical tensions that may disrupt international operations and trade flows (document references these tensions).; Large capex and delivery risk tied to the planned capacity additions (explicit multi‑year capex programmes were noted).; Concentration of near‑term growth on container throughput and the ramp‑up of specific terminals (delays or underperformance would hit volumes and margins).

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 2130; Nuvama Institutional Equities: Buy TP 2000; PL Capital: Buy TP 2113

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-07 [Strategic Acquisitions and Expansion; +0.85/-0.05]: Adani Ports and Special Economic Zone Ltd (APSEZ) has secured approval from the National Company Law Tribunal to acquire Karanja Terminal & Logistics through the corporate insolvency resolution process for Rs6.82bn. The acquisition includes plans to invest over Rs20bn in the next decade to upgrade and expand Karanja Terminal's cargo-handling capacity from 5 million tonnes to 10 million tonnes per 
- 2026-12-06 [Planned Investment and Expansion of Karanja Terminal; +0.8/-0.05]: APSEZ plans to invest over Rs.2,000 crore over the next 10 years to modernize and expand Karanja Terminal, aiming to double its cargo handling capacity from 5 MMTPA to 10 MMTPA. The expansion includes development of 1,000 metres of waterfront and reclamation of 200 acres of land, providing significant scope for growth. The terminal's strategic location near Mumbai harbour and the Nhava Sheva port 
- 2026-12-06 [Acquisition of Karanja Terminal by Adani Ports; +0.7/-0.1]: Adani Ports and Special Economic Zone Ltd (APSEZ) completed the acquisition of Karanja Terminal & Logistics Private Limited (KTLPL) for Rs.682.01 crore through the Corporate Insolvency Resolution Process (CIRP), following approval by the National Company Law Tribunal (NCLT) Mumbai Bench. The acquisition involved a resolution plan comprising equity infusion and payments to financial creditors, oper
- 2026-12-04 [Mechanisation of Berths at Paradip Port; +0.8/-0.05]: Adani Ports plans to mechanise two berths at Paradip Port, aiming to improve operational efficiency and throughput capacity. This initiative is expected to modernize port operations, reduce turnaround times, and support increased cargo handling capabilities.
- 2026-12-04 [Resolution Plan Approval for KTLPL; +0.85/-0.05]: The National Company Law Tribunal (NCLT) Mumbai has approved Adani Ports and Special Economic Zone Ltd's resolution plan for KTLPL as of December 4, 2026. This approval signifies a successful restructuring or acquisition effort by Adani Ports, potentially enhancing its asset base and operational footprint.
- 2026-12-03 [Technical Outlook and Buying Interest in Adani Ports; +0.85/-0.05]: The article highlights a positive technical outlook for Adani Ports and Special Economic Zone Ltd, noting renewed buying interest around the ₹1,860 – ₹1,870 support zone, which aligns with the 40-day exponential moving average and the daily lower Bollinger band. Momentum indicators suggest that the stock's consolidation phase has matured, indicating the potential start of a new upward cycle. The r
- 2026-12-02 [Moody's Periodic Rating Review; +0.1/-0.1]: Moody's Ratings completed a periodic review of Adani Ports and Special Economic Zone Ltd's credit ratings. The announcement did not provide specific details on rating changes or outlook adjustments within the provided text, indicating a routine review without immediate impact disclosed.
- 2026-12-02 [Strong Cargo Volume Growth and Earnings Outlook; +0.85/-0.05]: Adani Ports and Special Economic Zone Ltd reported a significant increase in cargo volume, handling 50 million metric tonnes in November 2026, representing a 22% year-on-year growth. Year-to-date cargo volume reached 381 million metric tonnes, up 17% compared to the previous year. This robust cargo throughput is expected to positively impact near-term revenue and earnings through higher port handl
- 2026-12-01 [Executive Appointment - CEO International Ports; +0.2/-0.0]: Adani Ports and Special Economic Zone Ltd has announced the appointment of Shahzad Athar as the new CEO for its International Ports division.
- 2026-12-01 [Stock Recommendation and Valuation; +0.6/-0.2]: Financial experts recommend Adani Ports shares as a good option for investors looking at Adani Group stocks, highlighting its reflection of the group's core business. The stock is currently trading at a PE multiple of 40. Technical analysis suggests buying or holding Adani Ports with a stop-loss at Rs.1,800 for potential upside targets of Rs.2,000 and Rs.2,100. However, it's noted that Adani Group
- 2026-11-30 [APSEZ Dollar Bond Issuance for Refinancing; +0.7/-0.0]: Adani Ports and Special Economic Zone (APSEZ) plans to issue dollar bonds to refinance approximately US$600 million of upcoming maturities. The company aims to replace this debt with longer-term paper, targeting maturities of at least 20 years. This move is part of the broader Adani Group's strategy to tap the dollar bond market post-April, leveraging its investment-grade status to diversify fundi
- 2026-11-27 [Adani Unit Prepares Evos M&A Loan; +0.7/-0.1]: An Adani unit is preparing a loan for a potential merger and acquisition (M&A) related to Evos, a European liquid bulk storage company. This indicates a strategic move by an Adani entity to potentially expand its footprint in the liquid bulk storage sector, which aligns with broader logistics and port infrastructure capabilities.
- 2026-11-26 [Acquisition of Evos and Financing; +0.9/-0.05]: Adani Ports and Special Economic Zone (APSEZ), through its overseas holding company, is acquiring Evos, a Netherlands-headquartered liquid bulk storage provider, for €2.775bn (US$3.05bn). This strategic acquisition is being financed via a syndicated loan facility underwritten by MUFG, consisting of a €750m five-year term loan and two 18-month bridge facilities totaling €2.025bn. The favorable pric
- 2026-11-20 [Jefferies' Positive Outlook on Adani Ports' Growth and Expansion; +0.95/-0.0]: Jefferies has reiterated a 'Buy' rating and a price target of 2,180 rupees for Adani Ports. The brokerage highlights the company's confidence in achieving 1 billion tons of cargo by 2030, driven by organic domestic growth focused on profitability and strategic overseas acquisitions of margin-accretive brownfield assets in stable markets. Jefferies forecasts a consolidated volume Compound Annual Gr
- 2026-11-07 [Adani Ports Stock Recommendation & Bullish Technical Outlook; +0.98/-0.0]: Adani Ports has been identified as a top stock pick for Muhurat trading 2026 by Sumeet Bagadia of Choice Broking. The recommendation is underpinned by a strong technical analysis, indicating an impulsive breakout from a multi-month symmetrical triangle pattern. The stock achieved a new lifetime high of Rs.1,948.90 and closed with solid strength at Rs.1,936.60. Furthermore, it exhibits clear bullis
- 2026-11-06 [Adani Ports' Proposed Acquisition of Evos B.V.; +0.8/-0.1]: Adani Ports and Special Economic Zone Ltd (APSEZ) is reportedly planning a significant acquisition of Evos B.V., a European liquid storage operator. The proposed deal is valued at approximately €2.8 billion, equivalent to about Rs 27,200 crore. In a preparatory step for this acquisition, Adani Ports has incorporated a new unit in the Netherlands. This move indicates APSEZ's strategic intent to exp
- 2026-11-05 [Adani Ports' Strategic Acquisition of Evos B.V.; +0.95/-0.0]: Adani Ports and Special Economic Zone Ltd (APSEZ) is acquiring a 100% stake in Netherlands-based liquid storage operator Evos B.V. from Igneo Infrastructure Partners. The transaction is valued at an enterprise value of €2.56 billion ($2.88 billion), with an equity consideration of €1.18 billion. This acquisition marks APSEZ's entry into the European market and represents its largest transaction by
- 2026-11-04 [APSEZ Stock Performance and Growth Outlook; +0.95/-0.0]: Adani Ports and Special Economic Zone (APSEZ) hit an all-time high of ₹1,921, gaining 3% intraday and outperforming the market with a 31% year-to-date surge. Analysts at Motilal Oswal noted steady performance in Q2FY27, driven by strong international port operations (Colombo) and consolidation of NQXT. The company is well-positioned for broader industry growth due to ongoing capacity additions and
- 2026-11-04 [Rumored Acquisition of Evos Terminals; +0.8/-0.1]: Adani Ports and Special Economic Zone Ltd (APSEZ) is rumored to be acquiring Evos Management BV (Evos Terminals), a Netherlands-based operator of fuel and chemical storage terminals, from Igneo Infrastructure Partners for USD3.3 billion (EUR3 billion). This strategic acquisition would expand APSEZ into Europe's liquid storage market, providing access to terminals serving fuel, chemical, and growin
- 2026-11-02 [Adani Ports Cargo Volume Growth; +0.95/-0.0]: Adani Ports and Special Economic Zone Ltd reported handling a cargo volume of 51 million metric tons (Mmt) in October 2026. This represents a substantial year-over-year (YoY) growth of 27%, indicating strong operational performance.
- 2026-10-30 [Adani Ports Identified as a Breakout Stock; +0.8/-0.1]: An analyst has identified Adani Ports as a 'breakout stock,' placing it on their radar alongside other companies like Nykaa and Saregama. This classification suggests that the stock is showing strong technical indicators and is potentially poised for significant upward price movement or has demonstrated a strong performance trend, according to the analyst's assessment.
- 2026-10-29 [Improved ESG Profile; +0.9/-0.0]: Fitch Ratings revised Adani Ports' ESG Relevance Scores for Group Structure and Governance Structure to '3' from '4'. This improvement is due to the expectation that funding and liquidity risks will substantially ease following the US Department of Justice's decision to drop criminal charges against certain Adani group board members.
- 2026-10-29 [Strategic Growth Initiatives & Capex Plans; +0.9/-0.05]: Adani Ports is aggressively pursuing its FY31 ambition of ₹91,500 crore revenue and ₹52,000 crore EBITDA. To support this, the FY27 capex guidance was raised by ₹3,000 crore to ₹15,000–₹17,000 crore, reflecting increased investments in capacity enhancements at key domestic ports (Mundra, Dhamra, Hazira, Vizhinjam) and expansion into value-added logistics segments. The company is also evaluating ne
- 2026-10-29 [Credit Rating Affirmation & Stable Outlook by Fitch; +0.8/-0.0]: Fitch Ratings affirmed Adani Ports' Long-Term Foreign-Currency Issuer Default Rating (IDR) and unsecured notes rating at 'BBB-', maintaining a Stable Outlook. This affirmation is based on APSEZ's robust portfolio of seaports, a financial profile stronger than its 'BBB-' rating despite larger capex plans, and expected healthy medium-term throughput growth driven by India's economic expansion. Fitch
- 2026-10-29 [Brokerage Confidence & Positive Outlook; +0.95/-0.0]: Following the strong Q2 results and upgraded guidance, multiple brokerages (including Emkay, Jefferies, ICICI Securities, Motilal Oswal, and JM Financial) expressed high confidence, reiterating 'Buy' ratings and raising target prices. They highlighted Adani Ports' sustained ramp-up in international operations, sequential improvement in logistics, and accelerating brownfield projects. Analysts view
- ... 11 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Cargo volume** (infra / ports): MMT; YoY vs the FY guide; market share. Source: PPT, monthly updates
- **Capacity additions** (infra / ports): MTPA added; acquisitions. Source: PPT
- **EBITDA margin / per tonne** (infra / ports): port EBITDA margin; logistics and marine mix. Source: PPT
- **Leverage** (infra / ports): net debt / EBITDA. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

