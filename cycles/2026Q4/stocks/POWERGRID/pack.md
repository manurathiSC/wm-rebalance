# POWERGRID: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Power Grid Corporation of India Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POWERGRID/`.

- **infra** (SCTR_0005): held, start weight 11.55%; sub-sector **transmission** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 260,184 cr; rank (trading universe) 35; GICS Electric Utilities; last results 2026-11-01.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 41,616 cr | 27,124 cr | 65.2 | 16,824 cr | 15.04 | 23.0 | 1.82 | 26,124 cr | 18,157 cr |
| 2023 | 45,581 cr | 26,812 cr | 58.8 | 15,417 cr | 16.60 | 19.4 | 1.55 | 40,203 cr | 31,960 cr |
| 2024 | 45,843 cr | 27,063 cr | 59.0 | 15,573 cr | 16.77 | 18.3 | 1.42 | 37,290 cr | 25,886 cr |
| 2025 | 45,792 cr | 26,696 cr | 58.3 | 15,521 cr | 16.69 | 17.3 | 1.41 | 36,223 cr | 12,089 cr |
| 2026 | 46,733 cr | 26,363 cr | 56.4 | 15,928 cr | 17.14 | 16.5 | 1.47 | 40,800 cr | 3,521 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 16,196 cr; 1y / 3y TTM NI CAGR 6.544 / 1.817; quality comment: valid data
- Net debt Rs 131,937 cr at 31-Mar-26 (total debt 148,071 - cash 16,133, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 14,206 cr at 30-Sep-26; gross debt FY21 143,232, FY22 138,876, FY23 128,584, FY24 123,516, FY25 131,030, FY26 148,071. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.59; P/E 16.1 vs GICS industry-group (Utilities) median 18.3: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 15.5 / 14.5
- Estimates: FY1 revenue growth 7.728; FY1 / FY2 EPS growth 5.091 / 12.194
- Price: close 279.75; change 1m / 3m / 6m / 1y 5.6% / 5.8% / -1.9% / 3.6%; distance from 52-week high -13.9%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.34% (0.00 pp), MF 12.76% (-0.86 pp), FII 24.03% (-0.30 pp), pledged n/a%
- Street: 26 recommendations, buy ratio 0.692307692307692 (3m ago 0.608695652173913)
- Quant percentiles: quality 16.7401, STG 28.754, LTG 6.9837, value 79.1789, RS 1y 52.6563, momentum 58.1602; bottom-quintile: quality [cutoff: 0.98185, got: 0.8592], ltg [cutoff: 0.638753, got: 0.55131], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

Fail comment:     . All checks failing (incl. soft):       in_psu, quality_score [cutoff: 0.98185, got: 0.8592], ltg_score [cutoff: 0.638753, got: 0.55131], .
Liquidity: avg Rs 263.8718 cr/day; % days 100; one-mil % 0.0379; max 0.0906.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POWERGRID/quarterly.csv` <- https://www.screener.in/company/POWERGRID/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 11278.0 | 0.0 | 9597.0 | 85.0 | 814.0 | 4678.0 | 3793.0 | 4.08 |
| Dec 2024 | 11233.0 | -3.0 | 9533.0 | 85.0 | 552.0 | 4952.0 | 3862.0 | 4.15 |
| Mar 2025 | 12275.0 | 2.0 | 10194.0 | 83.0 | 366.0 | 5062.0 | 4143.0 | 4.45 |
| Jun 2025 | 11196.0 | 2.0 | 9102.0 | 81.0 | 461.0 | 4499.0 | 3631.0 | 3.9 |
| Sep 2025 | 11476.0 | 2.0 | 9055.0 | 79.0 | 712.0 | 4395.0 | 3566.0 | 3.83 |
| Dec 2025 | 12395.0 | 10.0 | 10607.0 | 86.0 | 463.0 | 5497.0 | 4185.0 | 4.5 |
| Mar 2026 | 11666.0 | -5.0 | 5303.0 | 45.0 | 322.0 | 155.0 | 4546.0 | 4.89 |
| Jun 2026 | 11497.0 | 3.0 | 9430.0 | 82.0 | 202.0 | 4481.0 | 3598.0 | 3.87 |
| Sep 2026 | 11816.0 | 3.0 | 9716.0 | 82.0 | 333.0 | 4663.0 | 3866.0 | 4.16 |

## 3. Return since the last rebalance

- infra: 0.5% (2026-09-16 -> 2026-12-03); vs benchmark -6.2 pp; contribution 0.06 pp; peers (3) -4.7%; sub-sector -11.4 pp; stock-specific 5.1 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POWERGRID/Q2FY27/`)

Call: 2026-11-10; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89288.pdf

**Summary**

POWERGRID said it is entering the next phase of expansion with strong commissioning momentum, a deeper project pipeline, and a still-solid balance sheet, while execution challenges remain centered on clearances rather than equipment supply. In Q2 FY27, the company commissioned 981 circuit kilometres of transmission lines and 14,600 MVA of transformation capacity, lifting H1 commissioning to 2,616 circuit kilometres and 25,100 MVA, and it raised capex guidance from ₹37,000 crore toward ₹40,000 crore. Management highlighted network availability above 99%, including 99.81%, and pointed to rapid restoration of the Srinagar-to-Dras line as evidence of operational resilience. The orderbook also strengthened, with nine ISTS projects and two intrastate projects won in H1 FY27, carrying annual tariff of about ₹8,107 crore, while works in hand stand near ₹2.20 lakh crore. Management said reported growth was tempered by tariff timing differences and regulatory assets, even though transmission operating income rose 7.7% and consolidated PAT about 8%. Near term, the company expects most planned projects to stay on schedule if right-of-way and state clearances improve, and it signaled continued focus on monitoring, simplification, and disciplined expansion.

**Positives**

- **Scale, Reliability and Execution Strength**: POWERGRID highlighted its position as a high-quality infrastructure company entering a new growth phase, supported by its large transmission footprint and long operating track record. The company reported fixed assets of about ₹3.29 lakh crore, 1.87 lakh circuit kilometres of transmission lines, and nearly 6.5 lakh MVA of transformation capacity, while maintaining system availability above 99% and a very strong credit profile. Management also emphasized proven execution in difficult high-voltage projects, including 765 kV and HVDC works, and cited completion of major projects such as Koppal, Gadag, Kurnool, Anantapuram, and Bidar, reinforcing the company’s operational reliability and delivery capability.
- **Strong Project Commissioning and Order Momentum**: The company delivered substantial commissioning progress in Q2 and H1 FY27, including 981 circuit kilometres and 14,600 MVA in Q2, and 2,616 circuit kilometres and 25,100 MVA in H1, with major assets commissioned across Karnataka, Rajasthan, and renewable evacuation corridors. It also fully commissioned complete TBCB SPV projects such as Ramgarh-II and Bidar, demonstrating end-to-end delivery rather than partial completion. On the growth side, POWERGRID won nine ISTS projects and two intrastate projects in the half year for total annual tariff of about ₹8,107 crore, while also expanding future visibility through a works-in-hand position of about ₹2.20 lakh crore and a sizeable bidding pipeline.
- **Renewable Integration and Future Transmission Pipeline**: Management described a very large medium- to long-term opportunity set driven by renewable energy integration, electrification, and grid modernization. The company cited about ₹67,233 crore of bidding opportunities already visible, Green Energy Corridor III of about ₹1.36 lakh crore, and BESS opportunities of about ₹50,000 crore, much of which is expected to come through the TBCB route. It also noted around 22 envisaged HVDC projects totaling roughly 127 GW of connectivity needs, indicating that transmission demand should remain structurally strong as India adds more renewable capacity and requires evacuation, balancing, and storage infrastructure.
- **Healthy Financial Performance and Cash Collection**: POWERGRID reported solid quarterly financial performance, with consolidated PAT up 8%, PBT up 6%, and transmission operating income up 7.7%, showing resilience in the core franchise despite regulatory timing effects. Management also highlighted strong collections, with receivables improving to 10.54 days and overdue dues above 45 days falling significantly, which supports cash conversion and working capital discipline. The company further pointed to a strong balance sheet, including a debt-equity ratio of 59.41 and large fixed-asset base, leaving room to fund the ongoing project pipeline.
- **Execution Readiness and Cost-Supply Comfort**: Management said the key execution bottleneck has shifted away from equipment supply toward right-of-way and local clearances, which is a favorable change because transformer shortages have largely been resolved through bulk procurement. The company stated that it is comfortably placed on ordering, tendering, and receiving transformers on time, and that the revised capex and capitalization targets of roughly ₹37,000 crore to ₹40,000 crore and ₹25,000 crore to ₹30,000 crore remain achievable. It also expects market-based land compensation guidelines to gradually ease routing constraints, which should help improve project execution visibility.
- **Technology, Digitalization and Operational Innovation**: POWERGRID continued to advance operational efficiency and technology localization through several completed initiatives. The National Transmission Asset Management Centre has been fully upgraded, cybersecurity has been strengthened through the operationalization of the I3SOC Security Operations Centre, and a 220 kV mobile GIS has already been developed with an OEM partner and deployed. The company also reported progress on indigenous development efforts, including a silicon carbide MOSFET program for HVDC applications and a 100 kg payload-capacity drone for remote tower construction, showing a broader push toward domestic capability and practical field innovation.
- **Adjacencies in Data Centres, Telecom and Storage**: Beyond core transmission, POWERGRID is building adjacent growth options that could expand future earnings. The pilot data centre at Manesar is fully ready, has in-house development pedigree, and is being prepared for market launch, while a second data centre in southern India already has secured land and additional locations are under evaluation. The company also sees meaningful opportunity in telecom, where it already provides bandwidth services, and in regulated storage, where recent framework changes now allow integrated storage systems under the Section 62/RTM route. Management has secured regional clearances and filed petitions for storage projects, suggesting an early but credible platform for diversification.
- **Sustainability Progress and External Recognition**: POWERGRID reported strong ESG progress, with its 50% renewable energy target already achieved, zero waste to landfill above 90%, and net water positivity above 50%, while remaining on track toward net zero. The company’s ESG score improved materially, with CRISIL rising from 58 to 66 and NSE sustainability standing at 70, indicating better external assessment of its sustainability profile. It also earned broader recognition through finalist positions at the S&P Global Energy Awards and the TERI UNDP Water Sustainability Award, reinforcing its credibility on environmental and governance performance.

**Negatives**

- **Regulatory and tariff timing are suppressing reported growth**: Reported performance is being held back by regulatory-related timing effects rather than core operating weakness, but this still reduces near-term earnings visibility. Transmission operating income growth was tempered by tariff movement, delayed regulator orders, and timing differences, with a ₹354 crore impact from regulatory tariff changes and a further ₹193 crore impact from order timing and differential tariff recognition. As a result, effective growth was reduced to around 3% in one period despite stronger underlying operating income expansion, showing that regulatory pass-through and recognition lags can materially distort reported results.
- **Transmission project costs may rise due to land and right-of-way complications**: Project execution costs face an adverse risk from rising land-related compensation requirements and a more complex right-of-way framework. Management flagged that market-rate land compensation could increase project costs further, although the eventual quantum remains uncertain. The compensation regime now extends beyond crop or physical damage to include land-value diminution across tower footprints and transmission corridors, which broadens payout obligations and makes project economics less predictable. This adds pressure to capex and could gradually erode margin visibility if compensation norms continue to move higher.
- **Right-of-way implementation remains operationally difficult and state-dependent**: Right-of-way execution continues to be a practical bottleneck because compensation claims require identification of exact landowners and depend on each state adopting and notifying central guidelines. The process is more cumbersome than before because corridor compensation must now be handled alongside land-value loss claims, and states are adjusting at different speeds to the new market-rate framework. Although some progress is visible, the lack of uniform state-level implementation means delays, administrative friction, and uneven execution remain ongoing risks for project rollout.

**Plans / guidance**

- ['POWERGRID plans to continue positioning itself as a high-quality infrastructure company in a new growth phase, with a substantial investment pipeline driven by the energy transition, renewable energy integration, and rising electricity-intensive demand across industry, agriculture, transport, and digitalization.']
- ['Management plans to support sustained earnings, expansion, and long-term shareholder value through execution, operations, sector competition, order pipeline, outlook, financial performance, sustainability, and recognitions.']
- ['The company plans to maintain growth momentum from the energy transition, renewable integration, and broad-based electricity-intensive demand across multiple sectors, while continuing to view transmission as the common enabler of power movement.']
- ['Management said it would present a broad update covering highlights and overview, execution and operations, competition, sector dynamics, order pipeline and outlook, financial performance, sustainability, and recognitions.']
- ['Capex guidance has been raised from ₹37,000 crore to ₹40,000 crore, while capitalization guidance is set at ₹25,000 crore to ₹30,000 crore.']
- ['Management raised its project execution outlook, with capex guidance increasing from ₹37,000 crore to ₹40,000 crore and capitalization guidance set at ₹25,000 crore to ₹30,000 crore.']
- ['The company is working with the Ministry of Power and MeitY to indigenously design and develop a silicon carbide MOSFET for HVDC applications, and expects about 13,000 SiC power modules to be developed for deployment in a POWERGRID substation, supporting domestic capability in VSC-based power modules.']
- ['POWERGRID plans to continue developing indigenous technology, with substantial progress already made on the silicon carbide MOSFET program and strong participation interest supporting the effort.']
- ['POWERGRID’s future pipeline includes about ₹63,086 crore already under bidding and a total bidding pipeline of about ₹67,233 crore when including ₹4,147 crore of interstate projects still to be floated, alongside Green Energy Corridor III of about ₹1.36 lakh crore and BESS opportunities of about ₹50,000 crore, much of which is expected to come through the TBCB route and support about 135 GW of renewable energy integration.']
- ['The Pang evacuation scheme has been revised from an HVDC route to an AC solution due to high-altitude technical challenges, with the project estimated at about ₹31,000 crore.']
- ['POWERGRID’s total works in hand stand at about ₹2.20 lakh crore, comprising TBCB and RTM projects, and the company expects a large future opportunity pipeline including ₹63,086 crore already under bidding and a total bidding pipeline of ₹67,233 crore when interstate projects are isolated.']
- ['The bidding pipeline totals about ₹67,233 crore, including ₹63,086 crore already under bidding and ₹4,147 crore of interstate projects to be floated, with Green Energy Corridor III adding about ₹1.36 lakh crore of intrastate opportunity and BESS adding ₹50,000 crore, much of it expected through the TBCB route.']
- ['The announced pipeline is positioned to facilitate about 135 GW of renewable energy across states, which management sees as a significant opportunity for transmission companies.']
- ['Management expects market-based land compensation guidelines adopted by states to ease right-of-way constraints, improve availability of routes for transmission-line construction, and reduce local execution friction.']
- ['The company expects most planned projects to remain on schedule if state and local administration issues continue to improve, with delays now driven mainly by clearances rather than equipment supply.']
- ['The ₹25,000 crore to ₹30,000 crore capitalization target remains intact, with most equipment supplies not a challenge and transformer availability normalized after bulk procurement initiatives.']
- ['Execution risk is now centered on state and local administration clearances, especially right-of-way and land access, although market-based compensation guidelines are expected to ease the situation and improve transmission-line buildout.']
- ['Future capex is expected to stay well above ₹40,000 crore, supported by recent project wins and a pipeline that includes a major HVDC project, synchronous condensers, and intrastate projects.']
- ['Market-rate compensation for landowners is expected to increase capex further by improving land acquisition and right-of-way economics, although the final quantum remains unclear.']
- ['Management expects the company’s order book and capex to continue expanding as recently secured projects and a strong pipeline support stronger future commissioning, with spend remaining materially above ₹40,000 crore.']

**Delivered this quarter (executed actions)**

- POWERGRID submitted the transcript of its analysts’ and institutional investors’ meet held on 3 November 2026 in Mumbai for Q2 and H1 FY2026-27 under Regulation 30 of SEBI LODR requirements.
- Management emphasized financial discipline, a highly competent workforce, and strong execution capability in challenging transmission projects, including 765 kV and HVDC works.
- As part of governance simplification, 28 SPVs were merged into two SPVs to better consolidate TBCB project structures and improve oversight.
- The company reported a large operating base with fixed assets of about ₹3.29 lakh crore, 1.87 lakh circuit kilometres of transmission lines, nearly 6.5 lakh MVA of transformation capacity, and system availability above 99%.
- During Q2 FY27, POWERGRID commissioned 981 circuit kilometres of transmission lines and 14,600 MVA of transformation capacity, including major 765 kV links such as Koppal-II PS–Raichur, Bidar PS–Maheshwaram, and Sikar-II–Khetri, along with new substations at Koppal-II and Bidar and the 400 kV Bikaner II–Bikaner-III line.
- In H1 FY26-27, commissioning reached 2,616 circuit kilometres and 25,100 MVA, and the Ramgarh-II Transmission System and the Bidar transmission system were fully commissioned as complete TBCB SPV projects.
- Management stressed that the full scope of each entrusted TBCB project was completed end-to-end, not just select line or substation elements.
- After September 2026, the company commissioned the 765 kV Koppal-II PS–Narendra (New) line, the 400 kV Koppal-II PS–Gadag-II PS line linking two RE pooling stations, and the Gadag-II PS 400 kV substation.
- POWERGRID restored the Srinagar–Dras transmission line to Leh in record time after a trip on 29 October, despite extreme conditions at about 11,800 feet and minus 10 degrees Celsius.
- The National Transmission Asset Management Centre was fully upgraded, and cybersecurity was strengthened through operationalization of the I3SOC Security Operations Centre.
- A 220 kV mobile GIS developed with an OEM partner was deployed in one of the company’s substations.
- POWERGRID advanced indigenous technology work on a silicon carbide MOSFET for HVDC applications with the Ministry of Power and MeitY, and deployed an insulated aerial work platform to improve operational ease and reduce outage requirements.
- The company also successfully developed and began deploying a 100 kg payload-capacity drone to transport materials to remote tower-construction sites.
- In the FY27 half-yearly TBCB outcome, POWERGRID secured nine ISTS projects and two intrastate projects, representing about ₹7,664 crore of annual tariff from inter-state projects and ₹443 crore from intrastate projects, or roughly ₹8,107 crore in total.
- Management noted the Barmer HVDC project and the first deployment of about eight synchronous condensers.
- Billing and realization remained strong, with receivable dues improving to 10.54 days and overdue balances above 45 days declining significantly.
- For the quarter, consolidated PAT increased 8%, PBT rose 6%, and transmission operating income grew 7.7% to ₹887 crore.
- Income from subsidiaries rose from ₹794 crore to ₹1,201 crore, dividends from joint ventures increased from ₹24 crore to ₹60 crore, and dividend income from subsidiaries rose to ₹345 crore, while incentive income declined to ₹98 crore.
- The company secured a financing mix including a JBIC green loan of Japanese yen 80 billion, an SBI term loan of ₹10,000 crore, UBI funding of ₹5,000 crore, and bonds of about ₹2,000 crore.
- Telecom and consultancy contributed about ₹283 crore and close to ₹400 crore, respectively.
- ... more in `stocks/POWERGRID/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a quarter of strong operating execution and expanding growth visibility, even as reported profit was held back by regulatory timing effects. The transmission network remained highly reliable, with gross fixed assets above Rs. 3.25 lakh crore, system availability at 99.8%, and a footprint spanning 1,86,000 circuit kilometers and 291 substations. Capitalization accelerated to Rs. 5,277 crore, well ahead of the prior quarter’s Rs. 1,683 crore, supported by commissioning activity and a pipeline of upcoming projects. At the same time, management said Q1 profit was diluted by about Rs. 560 crore from regulatory mechanics, rather than operational weakness, while collections stayed strong with realization at 104% and receivable days improving to 12. The company also broadened its portfolio by winning 6 of 19 bid projects and securing its first synchronous condenser asset. Looking ahead, management said capitalization should remain on a steadier path despite quarterly lumpiness, with a large order book, a robust bid pipeline, and a multi-year transmission capex cycle underpinning continued growth.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.7** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Power transmission utility / capital goods-infrastructure

**MGS (management narrative): 8** (previous 8)
- Raised capex guidance from ₹37,000 crore toward ₹40,000 crore with capitalization guidance of ₹25,000–₹30,000 crore, signaling a higher execution run-rate
- Won nine ISTS and two intrastate projects in H1 FY27 with ~₹8,107 crore of annual tariff — a concrete, material addition to future revenues
- Works in hand around ₹2.20 lakh crore and visible bidding pipeline of ~₹67,233 crore, with additional tailwinds from Green Energy Corridor-III (~₹1.36 lakh crore) and BESS (~₹50,000 crore)
- Delivered commissioning of 981 circuit km and 14,600 MVA in Q2, taking H1 to 2,616 circuit km and 25,100 MVA; fully commissioned TBCB SPV projects (Ramgarh-II, Bidar) demonstrating end-to-end delivery
- System availability above 99% (e.g., 99.81%) and rapid restoration of the Srinagar–Dras line, underscoring reliable operations that support growth execution

**RSS (risks from the call): 7** (previous 8)
- Regulatory/tariff timing effects explicitly quantified: ~₹354 crore impact from tariff changes and ~₹193 crore from order timing/differential recognition, dampening reported growth near-term
- Land/right-of-way compensation broadening to include corridor value diminution; market-rate model could increase project costs with impact quantum uncertain
- ROW implementation remains state-dependent and administratively intensive (owner identification, uneven guideline adoption), posing schedule and execution friction
- Mitigations articulated but still developing: expectation of easing via market-based compensation guidelines and state adoption; regulator-recognized delays under TSA; bulk procurement has normalized transformer supply; commodity exposure managed via fixed-price and price-variation clauses
- No legal/regulatory enforcement or governance issues acknowledged; collections strong with receivables at 10.54 days, containing counterparty risk

**BOS (brokers' opinion): 8** (previous 7)
- Both covering brokers maintain Buy; ICICI Sec TP INR 350 vs CMP INR 260 (~35% upside), PL Capital TP INR 321, signalling conviction
- Specific, corroborated execution catalysts: FY27 commissioning target INR 250–300bn and raised FY27 capex guidance INR 370–400bn (both brokers reference these)
- Record transmission award environment cited: TBCB awards >INR 3.4trn over 30 months; H1FY27 ~INR 1.4trn bid awards; work-in-hand up 45% YoY to ~INR 2.2trn supporting multi-year visibility
- Named pipeline drivers: HVDC awards (incl. Barmer HVDC; ~22 HVDC projects planned) and new regulated adjacencies (storage, data centres) as incremental upside avenues
- Valuation frameworks tied to execution: ICICI at 16x FY29E EPS; PL at 2.5x 1HFY29 BV with ~4% dividend yield, reinforcing a clear pathway to rerating if milestones are delivered

**BRS (brokers' risks): 8** (previous 6)
- Material but manageable execution/regulatory risks flagged by both brokers: RoW and state adoption of market-rate land compensation can delay projects and raise costs
- Timing risk explicitly highlighted: revised (lower) FY27 capitalisation guidance; delays in awards/commissioning would push out earnings and cash flows
- Competitive and input-cost risks noted: new entrants in intra-state bids could compress returns; commodity/supply price variation clauses add margin sensitivity
- Pipeline-dependence risk: need for fresh HVDC awards to refill the bidding pipeline; failure would hurt forward visibility
- Financial leverage sensitivity acknowledged: large capex funded by borrowings makes net debt and FCF dependent on timely conversion/collections, yet no governance or enforcement red flags raised and sentiment remains aligned on Buy

**NPS (news positives): 8** (previous 8)
- Six new transmission projects won in Q2FY27, including a ±800 kV Barmer-II–South Kalamb HVDC project, signaling substantial, company-specific order intake (2026-11-02)
- Declared successful bidder under TBCB with annual transmission charges of ₹32.44 billion for an interstate project (2026-09-02)
- Awarded an inter-state transmission project in Gujarat on BOOT basis with annual transmission charges of ₹11.52 billion (2026-09-03)
- Commissioned a Renewable Energy Zone transmission scheme in Karnataka, effective October 23, 2026, indicating execution progress (2026-10-23)
- Reported strong Q2FY27 financials with PAT up ~8% YoY to ₹3,866 crore and declared an interim dividend of ₹3/share, reinforcing operational strength (2026-11-02 to 2026-11-03)

**NNS (news negatives): 7** (previous 6)
- Coverage highlights company-specific execution risks: high competition in TBCB and land acquisition/ROW issues that can delay projects (2026-11-05)
- A technical analyst issued a short-term 'Sell' call on PowerGrid futures based on chart patterns, a company-specific but non-fundamental negative (2026-10-01)
- No news items reported enforcement actions, fraud/accounting irregularities, or major defaults in the window — hence no automatic caps triggered

## 6. Broker reports (S3 `aiBrokerReport_output/POWERGRID/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**ICICI Securities, 2026-11-04** (Q2FY27): Buy; TP 350 (previous 360); CMP 260  [`Main_POWERGRID_Q2FY27_190900000cea6019199b5f8e.json`]

Thesis: The investment case rests on sustained transmission tailwinds and a large secured work-in-hand, which the analyst highlights as providing multi-year revenue visibility and underpinning near-term commissioning and capex. Management's commissioning guidance was widened while capex guidance was raised, signalling continued investment to capture renewable connectivity opportunities. The company’s market position and scale in competitive bidding are cited as a structural advantage to win high-value transmission projects. The Buy rating is a bet on execution of the pipeline and timely commissioning to convert backlog into cash flow and earnings.

Catalysts: Higher-than-expected commissioning; Higher-than-expected margins; Sustained transmission tailwinds from renewable capacity additions and government-preferred transmission projects

Risks: Delays in project execution; Delays in awarding new projects; Uncertainty from revised land compensation guidelines causing project delays or timing shifts

**PL Capital (Prabhudas Lilladher), 2026-11-03** (Q2FY27): Buy; TP 321 (previous 317); CMP 260  [`Main_POWERGRID_Q2FY27_b53981960f8551e63e7e5a9d.json`]

Thesis: The stock's thesis rests on strong order inflows and a large works-in-hand position that provide multi-year revenue visibility, evidenced by the reported order inflow and higher works-in-hand. Management has raised FY27 capex guidance, and the company expects sustained annual capex which underpins future regulated asset growth and capitalisation. The firm retains a favourable payout and valuation framework in the note (TP INR 321, valuation at 2.5x 1HFY29 BV and a stated dividend yield of ~4%), making this a Buy on execution of the capex and project pipeline. The call is therefore a bet on timely project awards and conversion of works-in-hand into capitalisation; if those do not materialise, the valuation and yield thesis weakens.

Catalysts: Large TBCB wins and order inflows (including the Barmer HVDC) which boost the works-in-hand and revenue visibility.; Raised FY27 capex guidance and management's expectation of ~INR400bn pa capex in outer years which should expand regulated equity if executed.; Award and execution of planned HVDC projects (management cited ~22 HVDC projects planned) that would materially add to the bidding pipeline.; Successful conversion of works-in-hand into capitalisation (management revised FY27 capitalisation guidance) which drives earnings and regulated asset base.; Scale-up of TBCB equity and new avenues such as regulated battery storage and data-centre projects that can create new regulated revenue streams.; Continued commissioning momentum and high system availability that supports near-term operating income and margin stability.

Risks: Right-of-way (RoW) and market-rate land compensation — central guidelines must be adopted by states and this can raise project costs, as explicitly stated.; Execution delays — management notes that delays shift capitalisation into the next quarter and repeated delays could depress capitalisation and cashflow.; Competition from new entrants (e.g., road EPC companies) in intra-state bids that could compress returns, as flagged by management.; Commodity and supply-price risk — bids carry price-variation clauses and supply contracts are partly indexed, exposing returns to commodity moves.; Dependence on HVDC awards to refill the bidding pipeline — management expects new HVDCs to refill the pipeline and failure would hurt future visibility.; Regulatory / one-off items impacting reported PAT — regulatory adjustments and non-recurring items have materially affected underlying PAT in the period.

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Hold TP 283; PL Capital: Buy TP 331; ICICI Securities: Buy TP 360

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-07 [Power Grid Awards Major Transmission Projects to Tata Projects; +0.85/-0.05]: Power Grid Corporation of India Ltd has awarded Tata Projects Ltd contracts worth over ₹4,000 crore for the construction of an 800 kV High Voltage Direct Current (HVDC) transmission system and associated substation civil works. Additionally, Tata Projects secured the 400 kV Tumkur-II–Madhugiri transmission line package. These projects cover more than 600 kilometers of transmission lines across Guj
- 2026-12-02 [Commissioning of Fibre Optic Communication System in Southern Region; +0.8/-0.0]: Power Grid Corporation of India Ltd has commissioned a new fibre optic communication system in its Southern Region, effective October 1, 2026. This development enhances the company's communication infrastructure, potentially improving operational efficiency and network reliability in the region.
- 2026-12-01 [Funding Approvals and Borrowing Plans; +0.3/-0.0]: Power Grid Corporation's board has approved significant borrowing plans for FY27. This includes raising up to Rs. 45,000 crore through Non-Convertible Debentures (NCDs). Additionally, the company plans to secure external commercial borrowings (ECBs) totaling $800 million, comprising a $600 million facility from Export Development Canada and a $200 million facility from the Asian Development Bank. 
- 2026-11-30 [Borrowing and Loan Approvals for FY2026-27; +0.6/-0.1]: Power Grid Corporation of India Ltd has approved a significant borrowing plan of up to 450 billion Indian Rupees for the fiscal year 2026-27. As part of this financial strategy, the company is set to avail unsecured External Commercial Borrowing (ECB) term loans totaling USD 800 million. This includes a USD 600 million loan from EDC and an additional USD 200 million loan from ADB.
- 2026-11-19 [Share Purchase Agreement Execution; +0.0/-0.0]: Power Grid Corporation of India Ltd (PGRD.NS) has executed a Share Purchase Agreement along with GRID-INDIA and CTUIL. This indicates a corporate action involving these entities, though the specific details or financial implications of the agreement are not provided in this brief.
- 2026-11-17 [Power Grid's Battery Energy Storage System (BESS) Tender; +0.7/-0.1]: Power Grid Corporation of India has initiated a tender process, inviting bids for the development of a 100MW/400MWh battery energy storage system (BESS) at the Rayalaseema Thermal Power Plant in Andhra Pradesh. This project will be executed under a tariff-based competitive bidding process on a build-own-operate (BOO) basis, with a bid submission deadline of November 20. This BESS project is part o
- 2026-11-05 [Long-Term Growth & Diversification; +0.95/-0.0]: Power Grid Corporation of India Ltd (PGCIL) is positioned for substantial long-term growth, driven by India's energy transition towards renewables and expanding generation capacity. The company has a significant work-in-hand of ₹2.2 trillion and a robust bidding pipeline of ₹67,200 crore. Key growth avenues include major participation in the Green Energy Corridor Phase III (GEC III) with potential
- 2026-11-05 [Execution Challenges & Management Confidence; +0.4/-0.1]: PGCIL faces persistent operational challenges, primarily concerning land acquisition and right-of-way (ROW) issues, which are complex due to varying state regulations and potential disputes, posing risks to project timelines. The company also navigates high competition in tariff-based competitive bidding (TBCB) and identifies delays in grid capacity expansion as a significant risk to renewable ene
- 2026-11-05 [Q2FY27 Performance & Capitalisation Outlook; +0.4/-0.3]: PGCIL reported a mixed Q2FY27 performance with revenue up 3% YoY to ₹11,800 crore, EBITDA up 7% to ₹9,700 crore, and adjusted net profit up 24% to ₹3,800 crore, alongside margin expansion to 82%. Capex for H1FY27 increased 10% YoY to ₹16,860 crore, and capitalisation jumped 139% to ₹9,300 crore. However, these results were slightly below consensus. The company revised its FY27 capitalisation guida
- 2026-11-04 [Contract Award to GE Vernova T&D India; +0.2/-0.0]: Power Grid Corporation of India Ltd. issued a Letter of Award (LOA) to GE Vernova T&D India Ltd. on November 3, 2026. This indicates Power Grid is actively engaging in new projects or expanding its existing infrastructure by awarding contracts to external vendors.
- 2026-11-03 [Robust Q2FY27 Financial Performance and Interim Dividend; +0.9/-0.0]: Power Grid reported a strong financial performance for Q2FY27, with consolidated net profit rising over 8% year-on-year to Rs. 3,866.16 crore and total income increasing to Rs. 12,055.11 crore. The company's board also approved a first interim dividend of Rs. 3 per equity share for the financial year 2026-27, to be paid by November 30, 2026.
- 2026-11-03 [Significant Capital Expenditure and Transmission Asset Expansion; +0.8/-0.0]: The company incurred substantial capital expenditure of Rs. 16,864 crore and capitalized assets worth Rs. 9,300 crore till September 30, 2026. Its Gross Fixed Assets stood at Rs. 3,29,852 crore. By the end of Q2FY27, Power Grid's total transmission assets included 1,87,576 ckm of lines, 293 substations, and 6,49,116 MVA of transformation capacity, maintaining an average transmission system availab
- 2026-11-03 [New Director (Operations) Appointed; +0.2/-0.0]: Pankaj Pandey has been appointed as the new Director (Operations) for Power Grid Corporation of India Limited (PGCIL), effective December 1, 2026. He brings approximately three decades of experience in India's power transmission industry, having previously served as Executive Director (TBCB) and Chief General Manager. He will succeed Naveen Srivastava and his tenure is set until June 30, 2030.
- 2026-11-02 [Q2FY27 Financial Performance and Dividend; +1.0/-0.0]: Power Grid Corporation of India Ltd reported strong consolidated financial results for Q2FY27, with profit after tax (PAT) increasing by 8% year-on-year to Rs.3,866 crore, outpacing the 3% growth in total income to Rs.12,055 crore. The company also declared its first interim dividend of Rs.3 per equity share for FY27, equivalent to 30% of the face value.
- 2026-11-02 [New Project Acquisitions; +1.0/-0.0]: POWERGRID successfully secured six new transmission projects through competitive bidding in Q2FY27. These include five inter-state transmission system (ISTS) projects, such as the significant ±800kV Barmer-II-South Kalamb high-voltage direct current (HVDC) project, and one intra-state transmission system (InSTS) project, indicating continued growth and market leadership in transmission infrastruct
- 2026-11-02 [Capital Expenditure and Operational Expansion; +1.0/-0.0]: The company demonstrated significant investment in its infrastructure, incurring a consolidated capital expenditure of Rs.16,864 crore up to September 30, and capitalizing assets worth Rs.9,300 crore during the period. This expansion supports its vast operational network, which includes 1,87,576 circuit kilometers of transmission lines and 293 substations, maintaining a high system availability of
- 2026-10-29 [Power Grid Corp Share Price Increase; +0.9/-0.05]: Shares of Power Grid Corporation of India Ltd (PGRD.NS) have risen by 2%.
- 2026-10-26 [Power Grid Corporation Places Orders; +0.1/-0.1]: Power Grid Corporation of India Ltd. has awarded orders worth 9.49 billion rupees to Jyoti Structures Ltd. This signifies ongoing operational activities and investment in its infrastructure or projects, reflecting routine business expenditure for network expansion or maintenance.
- 2026-10-25 [PGCIL Awards Large Transmission Line Order; +0.8/-0.0]: Power Grid Corporation of India Ltd (PGCIL) has awarded significant turnkey orders worth Rs. 2,872 crore to KEC International. These orders are for the design, supply, and installation of 765 kV transmission lines, which are essential for evacuating 8.5 GW of renewable energy from Gujarat. This initiative underscores PGCIL's ongoing investment in strengthening India's power transmission infrastruc
- 2026-10-23 [Karnataka REZ Transmission Project Commissioned; +0.75/-0.0]: Power Grid Corporation of India Ltd. has commissioned a transmission scheme for a Renewable Energy Zone (REZ) in Karnataka. This project is effective as of October 23, 2026, indicating the completion of infrastructure development aimed at supporting renewable energy integration.
- 2026-10-23 [Power Grid Commissions RE Transmission Scheme in Karnataka; +0.7/-0.0]: Power Grid Corporation of India Ltd. has commissioned a transmission scheme specifically for a Renewable Energy Zone (REZ) located in Karnataka. This project is set to become effective on October 23, 2026, indicating the company's ongoing infrastructure development and support for renewable energy integration.
- 2026-10-16 [Successful Bidder for Intra-State Transmission Project in Maharashtra; +0.85/-0.05]: Power Grid Corporation of India Ltd has been declared as the successful bidder to establish an intra-state transmission system in Maharashtra. This project involves the establishment of a new 765/400 KV GIS Pune West Substation and the construction of associated 765KV and 400KV transmission lines within Maharashtra.
- 2026-10-16 [Successful Bidder for Intra-State Transmission Project in Maharashtra; +0.85/-0.05]: Power Grid Corporation of India Ltd has been declared as the successful bidder to establish an intra-state transmission system in Maharashtra. This project involves the establishment of a new 765/400 KV GIS Pune West Substation and the construction of associated 765KV and 400KV transmission lines within Maharashtra.
- 2026-10-14 [Acquisition of Transmission Assets; +0.7/-0.0]: Power Grid Corporation of India Ltd has completed the 100% acquisition of two power transmission companies: Jam Khambhaliya REZ Transmission Ltd for approximately USD 2 million and Lakadia C Power Transmission Limited for approximately USD 2.06 million. Both acquisitions were made after Power Grid emerged as the successful bidder under Tariff Based Competitive Bidding, expanding its extensive Extr
- 2026-10-12 [Acquisition of Lakadia II Power Transmission Limited; +0.6/-0.0]: Power Grid Corporation of India Limited has acquired Lakadia II Power Transmission Limited for an aggregate value of approximately 184.3 million rupees. This acquisition represents an expansion of the company's power transmission assets.
- ... 9 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Capex and capitalisation** (infra / transmission): capex spent and assets capitalised vs the FY guide. Source: PPT
- **Project wins (TBCB)** (infra / transmission): projects won in the quarter (cost, count); bid pipeline. Source: PPT, concall, news
- **System availability** (infra / transmission): availability % vs the incentive threshold. Source: PPT
- **DPU (InvIT)** (infra / transmission): distribution per unit vs guidance. Source: trust IR
- **Leverage** (infra / transmission): net debt / EBITDA (LTV for InvIT). Source: PPT, trust IR

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

