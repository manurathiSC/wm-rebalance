# NTPC: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**NTPC Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NTPC/`.

- **infra** (SCTR_0005): held, start weight 7.00%; sub-sector **power_generation** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 325,178 cr; rank (trading universe) 29; GICS Independent Power Producers & Energy Traders; last results 2026-10-31.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 132,669 cr | 25,978 cr | 19.6 | 16,676 cr | 17.28 | 12.8 | 1.62 | 41,788 cr | 17,344 cr |
| 2023 | 176,207 cr | 33,854 cr | 19.2 | 16,913 cr | 17.54 | 12.0 | 1.52 | 47,152 cr | 22,333 cr |
| 2024 | 178,501 cr | 34,155 cr | 19.1 | 20,812 cr | 21.57 | 13.5 | 1.48 | 40,099 cr | 9,283 cr |
| 2025 | 188,138 cr | 37,919 cr | 20.2 | 23,422 cr | 24.26 | 13.6 | 1.36 | 50,488 cr | 9,153 cr |
| 2026 | 187,385 cr | 39,295 cr | 21.0 | 27,053 cr | 28.04 | 14.0 | 1.33 | 50,902 cr | 6,852 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 29,726 cr; 1y / 3y TTM NI CAGR 25.155 / 15.836; quality comment: valid data
- Net debt Rs 243,120 cr at 31-Mar-26 (total debt 271,005 - cash 27,885, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 29,833 cr at 30-Sep-26; gross debt FY21 210,208, FY22 219,056, FY23 222,913, FY24 237,131, FY25 250,096, FY26 271,005. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 1.60; P/E 10.9 vs GICS industry-group (Utilities) median 18.3: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 12.2 / 11.6
- Estimates: FY1 revenue growth 10.381; FY1 / FY2 EPS growth -10.656 / -5.785
- Price: close 335.35; change 1m / 3m / 6m / 1y 6.0% / 2.4% / -8.6% / 2.7%; distance from 52-week high -19.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.10% (0.00 pp), MF 16.95% (-0.44 pp), FII 15.79% (-0.51 pp), pledged n/a%
- Street: 29 recommendations, buy ratio 0.96551724137931 (3m ago 0.923076923076923)
- Quant percentiles: quality 16.4464, STG 45.0479, LTG 26.1516, value 91.2023, RS 1y 51.0938, momentum 41.2463; bottom-quintile: quality [cutoff: 0.98185, got: 0.8541], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

Fail comment:     . All checks failing (incl. soft):     fy2_eps_growth_smart_est [cutoff: 2.37227, got: -5.78502],   in_psu, quality_score [cutoff: 0.98185, got: 0.8541], .
Liquidity: avg Rs 284.212 cr/day; % days 98.3051; one-mil % 0.0352; max 0.0643.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NTPC/quarterly.csv` <- https://www.screener.in/company/NTPC/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 5 of 8** Dec 2024: screener 5170 vs workbook 5062.51; Mar 2025: screener 7897 vs workbook 7611.22; Sep 2025: screener 5225 vs workbook 5066.78; Jun 2026: screener 6896 vs workbook 6721.05 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 44706.0 | -1.0 | 11665.0 | 26.0 | 3218.0 | 7046.0 | 5380.0 | 5.44 |
| Dec 2024 | 45069.0 | 5.0 | 13341.0 | 30.0 | 986.0 | 7245.0 | 5170.0 | 5.22 |
| Mar 2025 | 49834.0 | 5.0 | 14754.0 | 30.0 | 4180.0 | 10623.0 | 7897.0 | 7.85 |
| Jun 2025 | 47064.0 | -3.0 | 12579.0 | 27.0 | 3241.0 | 7765.0 | 6108.0 | 6.2 |
| Sep 2025 | 44784.0 | 0.0 | 12814.0 | 29.0 | 2735.0 | 7301.0 | 5225.0 | 5.23 |
| Dec 2025 | 45846.0 | 2.0 | 14570.0 | 32.0 | 1738.0 | 8050.0 | 5597.0 | 5.66 |
| Mar 2026 | 49686.0 | -0.0 | 8505.0 | 17.0 | 1918.0 | 1553.0 | 10615.0 | 10.81 |
| Jun 2026 | 50741.0 | 8.0 | 16231.0 | 32.0 | 1549.0 | 9160.0 | 6896.0 | 6.93 |
| Sep 2026 | 54270.0 | 21.0 | 15627.0 | 29.0 | 3007.0 | 9218.0 | 7351.0 | 7.25 |

## 3. Return since the last rebalance

- infra: -0.8% (2026-09-16 -> 2026-12-03); vs benchmark -7.5 pp; contribution -0.06 pp; peers (10) -6.7%; sub-sector -13.5 pp; stock-specific 6.0 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NTPC/Q2FY27/`)

Call: 2026-11-06; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88988.pdf

**Summary**

Management described a period of strong demand growth and expanding earnings, while also acknowledging supply and execution constraints that are pushing some growth into later periods. In India, FY27 first-half generation and electricity demand rose sharply, with October trends even stronger, reinforcing the need for reliable baseload capacity. On the financial side, consolidated adjusted PAT reached INR 7,152 crore in Q2 and INR 13,917 crore in H1, while the renewable business delivered particularly strong momentum with operating EBITDA margins of 89%. At the same time, coal supply remained tight, with national plant load factors at 70.37% and NTPC holding 5.2 MMT of inventory, prompting tenders for 13 MMT of additional domestic coal. Management also lifted its thermal buildout, with 17.32 GW under construction, even as FY27 group capacity additions were cut to around 8 GW from 9.5 GW because renewable CODs have been delayed by transmission bottlenecks. Looking ahead, management expects thermal projects to contribute more in the next year, battery execution to gather pace over 17 to 18 months, and the business mix to broaden through nuclear and commercial-and-industrial opportunities.

**Positives**

- **Robust Power Demand Growth Underpins a Strong Operating Backdrop**: India’s electricity market is showing broad-based and accelerating strength, creating a favorable demand environment for NTPC. Generation and power demand both rose sharply in FY27 H1, with demand up about 15% year on year and generation up about 11%, while October demand increased 21% versus the prior year. Peak and non-peak consumption both strengthened materially, reflecting support from digital services, urban transport, industry, weather effects, and data centers. This demand momentum reinforces the need for reliable baseload power and supports NTPC’s conventional and renewable platforms over the medium term.
- **Strong Operational Momentum Across Core and Adjacent Businesses**: NTPC delivered solid operating growth across its portfolio, indicating healthy execution in both legacy and newer businesses. Group generation rose to 236 billion units in H1 FY27 from 214 billion units a year earlier, while NTPC reached the 200-billion-unit milestone in just 156 days, its fastest ever. Coal stations ran above the national average PLF at 75.11% versus 68.35%, captive mine dispatches increased 21% year on year, and trading volumes also rose meaningfully. The renewable and adjacent businesses are scaling as well, with NGEL generation up 60%, traded volumes up 25%, and biomass co-firing rising 65%, showing that operational growth is becoming broader and more diversified.
- **Renewables, Storage, and Grid Infrastructure Create a Large Future Growth Runway**: NTPC is positioning itself to benefit from India’s energy transition through renewables, storage, and supporting grid infrastructure. The company highlighted a large battery energy storage opportunity of roughly 47 GWh overall, including thermal co-location and other deployment routes, and is already moving ahead with commissioning and procurement actions. It has secured permission for direct battery procurement and is proceeding with a 40 GWh tender through international competitive bidding, which should improve sourcing flexibility and execution speed. Separately, government approval for Green Energy Corridor Phase 3 is a major positive for evacuation infrastructure, with the scheme designed to enable up to 135 GW of renewable evacuation and add 50 GWh of battery storage by FY32-33.
- **Thermal Expansion Pipeline Remains Large and Visible**: NTPC has a substantial thermal growth pipeline that supports medium-term capacity expansion and earnings visibility. Thermal capacity under construction stands at 17.32 GW, and the company plans to tender nearly 4.8 GW more, including projects such as Jhabua Stage 2, Talcher Stage 4, Talcher Kaniha Stage 3, Bhilai, and BRBCL Stage 2. Management also outlined strong forward addition targets, with FY28 capacity additions of about 9.6 GW and FY29 additions of about 10.9 GW, supported by a mix of thermal, hydro, and renewables. This pipeline underscores the scale of future growth while maintaining a balanced portfolio approach.
- **Renewable and Storage Execution Should Improve as Transmission Bottlenecks Ease**: Although transmission constraints have delayed some renewable commissioning, the underlying project pipeline remains intact and management expects a better conversion of capacity into generation once grid readiness improves. The company remains confident that transmission issues will be largely resolved next year and reiterated the ability to deliver roughly 8 GW annually across FY27-FY29, with more additions weighted toward the second half of the year. Delayed renewable projects are still moving forward, battery storage execution is on track with contractor issues being addressed, and all battery units are expected to be commissioned by April. This creates a constructive setup for a step-up in renewable execution once connectivity improves.
- **New Growth Platforms in Nuclear, C&I Supply, and Data Centers**: NTPC is actively broadening its long-term growth base beyond traditional generation. In nuclear, land acquisition has begun and the project team has been expanded to more than 100 members, signaling tangible momentum. The company has also issued an expression of interest to offer 26% equity to commercial and industrial consumers under the group captive route, creating a potential new growth pillar, and it has decided to establish an initial 100 MW data center while exploring further opportunities. These initiatives suggest NTPC is building optionality in higher-growth adjacencies that can complement its core power business.
- **Renewable Subsidiary Growth Remains Exceptionally Strong**: The renewable platform continues to scale rapidly and remains a major contributor to future value creation. NTPC Green Energy delivered H1 FY27 revenue growth of 58% and operating EBITDA growth of 60%, while maintaining an exceptionally high 89% EBITDA margin. Quarterly performance also improved sharply year on year, confirming that the business is expanding efficiently rather than just growing in size. This combination of rapid top-line growth, high profitability, and margin resilience makes the renewable subsidiary a key positive driver for the broader group.
- **Earnings Growth Is Outpacing Equity Growth on Better Efficiency**: NTPC is demonstrating improving profitability that is being driven by operating efficiency rather than only by balance-sheet expansion. Consolidated adjusted PAT rose to INR 7,152 crore in Q2 and INR 13,917 crore in H1, well above the prior-year base, while management attributed the stronger trend to O&M gains and broader operational improvements. Fixed-cost under-recovery improved materially, with disincentives falling to INR 332 crore from INR 625 crore a year earlier, and management expects profit growth to continue exceeding regulated equity growth in coming quarters. This points to a durable margin and earnings improvement trend.
- **Lower Borrowing Costs and Stronger Financing Support Returns**: The company has improved its funding profile through proactive refinancing and loan restructuring, which should support profitability and capital deployment. The weighted average interest rate declined to 5.72% in H1 FY27 from 5.98% in FY26, reflecting lower borrowing costs and better debt management. NTPC also executed a USD 750 million loan at GIFT City and used a concessional swap facility for part of the amount, showing access to efficient financing channels. These actions strengthen financial flexibility and help preserve returns as the company continues to invest heavily in growth.
- **Strategic Diversification and ESG Positioning Are Advancing**: NTPC is making visible progress in adjacent businesses and sustainability-linked initiatives that can expand the earnings base over time. The company is pursuing opportunities in synthetic natural gas, methanol, dimethyl ether, and urea, while also advancing biomass co-firing and coal gasification-related efforts. It received a CRISIL ESG score of 62, categorized as Strong, which supports its environmental and governance profile. Together, these steps suggest the group is building a more diversified and transition-aligned platform for future growth.

**Negatives**

- **Transmission Bottlenecks Delaying Renewable Monetization**: The company’s renewable expansion is being hampered by persistent grid evacuation and transmission constraints, which are delaying commercial operation dates and reducing near-term capacity additions. Management indicated that connectivity availability was only 44% of planned FY27 capacity, that the full renewable connectivity timeline has slipped from October 2026 to November 2027, and that transmission delays in the Khavda region have exceeded a year, causing repeated slippage between erected capacity and actual COD. These bottlenecks have also forced the company at times to slow project spending to avoid carrying construction interest, and they have directly contributed to missed renewable addition targets and a downward revision in expected near-term capacity buildout.
- **Weak Execution Pace in Renewable Additions**: Renewable capacity growth has fallen short of expectations, with management repeatedly lowering near-term guidance because projects are not converting into COD on schedule. The FY27 group capacity addition target was cut from 9.5 GW to about 8 GW, and management said the revised plan is entirely renewable, underscoring that the shortfall is concentrated in this segment. Although projects remain under construction, a meaningful portion of capacity expected to be erected during the year is now likely to slip into later periods, with management pointing to about 6.35 GW erected on the ground versus an initial target of 8,061 MW. This indicates a slower-than-planned ramp-up in the renewable portfolio and delayed realization of growth benefits.
- **Tight Coal Inventory and Sector Supply Stress**: Coal operations are facing supply pressure as higher plant utilization across the sector has lifted consumption above available supply, tightening inventories and requiring closer stock management. NTPC’s own coal stock stood at 5.2 MMT, equal to roughly seven days of requirement, which reflects a thin buffer amid elevated demand. The company has had to increase captive mine dispatches and tender for 13 MMT of alternative domestic coal in H2 FY27 to bridge the gap, highlighting ongoing dependence on external sourcing and the risk of operational disruption if supply conditions worsen.
- **Coal and Regulated Earnings Headwinds**: Certain parts of the reported financial base have weakened, with regulated equity falling after the transfer of mines and other income declining due to lower dividend income from joint ventures and subsidiaries. Management also noted a 28% decline in late payment surcharge income, which improved collections but reduced reported other income. These developments do not indicate a broad operating collapse, but they do reflect pressure on the earnings base and on the regulatory equity platform that supports future returns.
- **Delayed Capacity Buildout and Lower FY27 Expansion Visibility**: The company’s broader capacity expansion outlook has weakened in the near term, with FY27 group additions revised down from 9.5 GW to about 8 GW. Management also said some thermal projects under construction are expected to miss the FY32 commercial operation horizon, creating a mismatch between the large pipeline and the capacity expected to be online within the stated timeframe. This points to slower visible capacity conversion, more timing risk in the project pipeline, and reduced short-term contribution from both thermal and renewable additions.
- **Imported LNG Cost Volatility at Ratnagiri**: Ratnagiri is currently reliant on imported LNG, exposing the plant to significant fuel-cost volatility and potentially weaker economics. Management indicated that LNG procurement costs fluctuate between $16 and $32 depending on spot and long-term sourcing, with an average purchase cost below $28–$29 and an estimated fuel cost of about INR 26 per kWh. This wide cost range suggests uncertain margin performance and continued sensitivity to global gas market conditions.

**Plans / guidance**

- NTPC and NGEL are being positioned as complementary platforms to capture India’s rising power demand, with management combining conventional generation and renewables and pursuing disciplined, value-accretive investment to support long-term shareholder value.
- To address renewable curtailment and grid-balancing needs, NGEL plans to implement 40 gigawatt-hours of battery storage, while the broader group is also pursuing additional long-duration storage opportunities and battery energy storage at thermal stations.
- The government-approved Green Energy Corridor Phase 3 will strengthen intrastate transmission, enable evacuation of up to 135 GW of renewable power, and add 50 GWh of battery storage, with total project outlay of INR 1,86,405 crores, central support of INR 54,082 crores, and completion targeted by FY32-33.
- NTPC has issued tenders to procure 13 MMT of coal for H2 FY27 from alternative domestic sources and is in the process of awarding an additional 4 million metric tons through domestic procurement while coordinating with ministries, railways, and captive mine operations.
- The company has published draft rules under the SHANTI Act to enable wider participation in nuclear power projects and is advancing its nuclear strategy through the Mahi Banswara project, additional site identification, and technical and quality capability building.
- NTPC has issued an expression of interest to offer 26% equity to commercial and industrial consumers under the group captive route, creating a potential additional growth pillar, and is also seeking partners for C&I opportunities in both power generation and heat, with the EOI closing at the end of November before next steps are decided.
- The company decided to establish an initial 100-megawatt data center at a couple of locations and is exploring additional opportunities in that business.
- NTPC entered the Ministry of Coal’s coal gasification incentive scheme with a proposal to produce 5 lakh tonnes per annum of synthetic natural gas at Talaipalli and plans to participate in round 2 for methanol, dimethyl ether, and urea-related projects.
- Management said more than 37 GW of capacity is under construction, including 17 GW of coal-based projects, about 3.6 GW of hydro, and around 16 GW of renewables, and it is focused on timely execution and maximizing plant availability.
- Fuel security will continue to be strengthened through higher captive mine output, diversified coal sourcing, and closer coordination with suppliers and transport agencies.
- Energy storage will be scaled up as renewable capacity grows, with NTPC outlining an overall battery energy storage target of about 47 GWh, including 5 GWh from thermal co-location and roughly 41-42 GWh through standalone, co-located, night-time connectivity, non-solar connectivity, and grid-scale arrangements; NGEL is initially targeting 2,024 MWh on a standalone and co-located basis plus 39,240 MWh through other configurations, and management said these projects typically take 12 to 18 months, so visible progress should emerge over the next 17 to 18 months.
- After the relaxation of procurement restrictions, the company plans to launch a 40 GWh international competitive bidding tender for direct battery sourcing, including from Chinese and other eligible suppliers, to accelerate battery availability and bridge supply shortages more quickly.
- NTPC plans to tender about 4.8 GW of additional thermal capacity in Q1 and Q2 of the next year, including Jhabua Stage 2, Talcher Stage 4, Talcher Kaniha Stage 3, Bhilai, and BRBCL Stage 2, with the pipeline split evenly between standalone projects and JV subsidiaries, 2.4 GW from pithead and 2.4 GW from non-pithead stations, and estimated capex of INR 67,000 crore.
- Beyond the near-term thermal pipeline, management continues to explore another 3–4 GW of projects on a broad feasibility basis.
- The NTPC Group’s FY27 capacity-addition target has been revised down from 9.5 GW to about 8 GW because of changes in renewable dispensation, and management said the revised estimate is entirely renewable with no thermal addition.
- For FY28, NTPC Group is targeting 9,639 MW of additions, comprising 1,460 MW thermal, 444 MW hydro, and 7,735 MW renewable, with 726 MW from standalone operations and 8,913 MW from JV/subsidiary entities.
- For FY29, management expects 10,877 MW of additions, including 3,070 MW thermal and 7,807 MW renewable capacity, with 8,617 MW from JVs and subsidiaries and 2,260 MW from standalone thermal units.
- Management remains confident that transmission issues will be largely resolved next year and expects renewable capacity additions to run at about 8 GW annually in FY27-FY29, with FY27 connectivity only 44% of planned capacity and much of the buildout back-ended into the third and fourth quarters.
- The main reason for the renewable COD slippage is delayed transmission in the Khavda region, where full connectivity was moved from October 2026 to November 2027, and management expects the delayed projects to convert into operating capacity once transmission constraints ease.
- NTPC Green’s connectivity and curtailment constraints are expected to be largely resolved by mid-July next year, with temporary GNA used in the interim to optimize operations.

**Delivered this quarter (executed actions)**

- {'executed_actions': ['']}
- ... more in `stocks/NTPC/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident but disciplined tone, saying demand and operating momentum remained strong even as the company prepared for a heavy new investment cycle. All-India energy demand rose 9.28% year to date and NTPC’s own generation increased about 8%, while utilization stayed near 77%, helped by a thermal fleet that continued to perform well despite curtailments. Profitability also stayed strong, with FY26 standalone profit reaching a record INR23,162 crores and receivable days improving to 15 from 31, alongside a lower weighted average borrowing cost of 5.98% from 6.61%. At the same time, management emphasized that protecting market share and adding capacity will require substantial capex, pointing to a 37 GW pipeline under construction, a revised 149 GW addition target by 2032, and a broader shift toward renewables, storage, nuclear and green molecules. It also highlighted stronger fuel security through expanded captive mining and said there were no coal imports in FY26. Near term, management expects continued growth in renewables and ongoing capital deployment, while maintaining a dividend payout ratio of 36% to 40% and preserving returns.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.7** (previous 7.2 at 2026-09-07); NA: none; caps: none; sector label: Utilities — power generation (thermal, hydro, renewables)

**MGS (management narrative): 7** (previous NA)
- Thermal capacity under construction at 17.32 GW, with an additional ~4.8 GW of tenders planned — a visible, committed expansion pipeline
- Forward addition targets articulated: ~9.6 GW in FY28 and ~10.9 GW in FY29 across thermal, hydro, and renewables
- H1 FY27 operating delivery: group generation up to 236 BU (from 214 BU), coal PLF at 75.11% vs national 68.35%, indicating strong volume momentum
- NTPC Green Energy H1 FY27 revenue up 58% and operating EBITDA up 60% with 89% margin — delivered, high-quality growth in the renewables subsidiary
- Financing momentum executed: weighted average interest rate reduced to 5.72% in H1 FY27 (from 5.98% in FY26) and USD 750m loan raised at GIFT City using a concessional swap
- Large storage opportunity being actioned: permission for direct battery procurement and a 40 GWh international competitive bidding tender underway, supporting execution speed
- Management guidance to sustain ~8 GW annual additions over FY27–FY29 and expectation that profit growth will continue to exceed regulated equity growth, reinforcing forward momentum

**RSS (risks from the call): 6** (previous NA)
- Renewable execution risk is material: FY27 group capacity-addition target cut from 9.5 GW to ~8 GW due to transmission bottlenecks; only 44% of planned FY27 connectivity available
- Grid evacuation timelines slipped: full renewable connectivity moved from Oct-2026 to Nov-2027; Khavda delays >1 year causing COD slippages and pushing erected capacity into later periods
- Evidence of impact: ~6.35 GW erected on ground vs an initial target of 8,061 MW with monetization slipping, indicating delayed realization of growth benefits
- Fuel security tight: coal inventory at 5.2 MMT (~7 days), necessitating tenders for 13 MMT in H2 FY27 and heavier reliance on captive mine dispatches; risk if sector supply stress worsens
- Earnings base mixed: regulated equity declined post mine transfers and other income softer (late payment surcharge income down 28%), introducing some pressure to reported earnings drivers
- Mitigations articulated but still developing: reliance on GEC Phase 3 to ease evacuation (enabling up to 135 GW renewables, 50 GWh storage), use of temporary GNA, contractor replacement, and expectations that transmission issues largely resolve next year; not yet proven in results
- Additional pocket of volatility: Ratnagiri exposed to imported LNG with wide cost range ($16–$32), implying uncertain margins

**BOS (brokers' opinion): 8** (previous 8)
- Cross-broker Buy stance with specific upside: TPs of INR 370 (Axis Direct), INR 400 (Mirae Asset Sharekhan, Nuvama) and INR 421 (PL Capital) vs CMP ~INR 316–323, implying mid‑teens to 30% upside
- Execution-linked catalysts with real timelines: resolution of transmission/Khavda connectivity expected mid‑CY27 (Axis Direct) and full connectivity pushed to Nov’27 from Oct’26 (PL Capital), directly enabling RE CODs and revenue recognition
- Large, visible execution pipeline corroborated across brokers: ~36.9–37 GW under construction and FY27E/FY28E/FY29E additions of ~8.0/9.6/10.9 GW (PL Capital, Nuvama, Axis Direct) supporting multi‑year earnings growth
- Additional dated triggers: planned thermal tendering of ~4.8 GW in H1FY28 with estimated capex of ~INR 67,000 Cr (Axis Direct) and progress on the Mahi‑Banswara nuclear project (Mirae Asset Sharekhan)
- Storage and NGEL growth as differentiated levers: BESS targets of ~47 GWh (PL Capital), NGEL pipeline ~40 GWh and 5 GWh thermal‑linked BESS plus PSP optionality ~16 GW (Axis Direct), cited as catalysts to mitigate curtailment and lift value
- SOTP‑anchored thesis tied to regulated equity multiples (1.8x P/BV Axis; 2.3x on FY29E regulated equity Nuvama) and recognition of NGEL/JV value, providing a structured rerating pathway beyond generic sector growth

**BRS (brokers' risks): 7** (previous 7)
- Most material broker‑flagged risk: transmission/connectivity delays causing RE curtailment and deferred CODs (Axis Direct, Nuvama, PL Capital) — Khavda connectivity specifically cited with resolution expected mid‑CY27 (Axis) and full connectivity pushed to Nov’27 from Oct’26 (PL), leaving interest/depreciation costs uncovered during delays (PL)
- Execution slippage risk on commissioning across thermal/RE explicitly called out by multiple brokers; Axis revised FY27E/FY28E estimates lower and cut TP to INR 370 from INR 420 due to slower RE commissioning and transmission delays
- Receivables/SEB collection risk flagged (Axis Direct; Nuvama cites SEB delays and surcharge/collection risks), which can pressure cash flows in a capex‑heavy phase
- Leverage/capex intensity elevates financial sensitivity: total debt projected to rise to ~INR 2,69,738 Cr in FY27E (Axis Direct) with higher CWIP, increasing exposure if timelines slip
- Operational variability risks remain (lower PLF/PAF, fuel supply disruptions) that could reverse recent efficiency‑driven gains (Axis Direct, Nuvama, PL Capital)
- Despite these risks, broker sentiment remains aligned on Buy with SOTP frameworks, indicating risks are material but viewed as manageable rather than structural/governance in nature

**NPS (news positives): 8** (previous 8)
- NVVN/NTPC’s 250 MW / 500 MWh BESS declared commercial (2026-10-29) — a credible, operational milestone in grid-scale storage with direct revenue contribution
- 50:50 JV signed with EDF Power Solutions India to develop pumped storage, hydro and other renewables across India and neighbors (2026-10-01) — strategic partnership with a top-tier low‑carbon player
- Commercial operation of 95.6 MW Kalasar Solar project, lifting group installed capacity to 91,668 MW and commercial capacity to 90,588 MW (2026-10-30)
- Strong Q2 FY27 print and shareholder return: consolidated PAT up 38.7% YoY to Rs 7,029.56 crore; revenue up 21.2% to Rs 54,269.95 crore; interim dividend Rs 3/share; stock up post results (2026-10-31)
- Multiple hybrid/RE offtake agreements: 25‑year PPA for 150 MW hybrid with ACME at Rs 3.21/kWh (2026-11-18) and separate 150 MW hybrid PPA with Juniper Green (2026-11-26)
- Waste‑to‑hydrogen 1 tpd pilot with Pyro Green‑Gas/NETRA announced (2026-11-18) — first-of-its-kind in India, signaling technology diversification
- State-level growth pipeline: MoU with Keralam including 2000 MWh BESS at Kayamkulam and additional power supply arrangements (2026-10-08)

**NNS (news negatives): 4** (previous 6)
- Fatal workplace accident at North Karanpura (Tandwa, Jharkhand) with collapse of an under-construction conveyor belt structure — 3 deaths and 2 injuries; inquiry initiated (2026-11-18 to 2026-11-20)
- Reports cite suspected design flaw and protests/compensation demands from families and local residents (2026-11-18)
- Immediate market impact noted: NTPC shares fell ~1.1% following the incident (2026-11-18)
- Broader operational headwind also reported in the window: critically low coal stocks (most plants ~7 days vs 25 in April), some pithead plants in maintenance, risk of shortages flagged to ministries (2026-10-06) — sectoral stress but company‑specific exposure described
- No enforcement action (CBI/SEBI/ED/IT), fraud, default or bankruptcy reported in the news set — hence no auto-cap applies

## 6. Broker reports (S3 `aiBrokerReport_output/NTPC/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Mirae Asset Sharekhan, 2026-11-03** (Q2FY27): Buy; TP 400 (previous None); CMP 323  [`Main_NTPC_Q2FY27_578dc96b08855395d952f51c.json`]

Thesis: NTPC's investment case rests on a large execution pipeline and diversification into renewables, pumped storage and nuclear which should drive long-term earnings and RoE improvement. The company has substantial capacity under construction and has recently added incremental renewable capacity, supporting revenue growth while its regulated business provides earnings visibility. Management plans material renewable and storage capex over the medium term and is executing a nuclear programme, which together underpin the SOTP-based target. The Buy call is therefore a bet on continued on-time capacity additions and successful execution of the non-thermal projects to sustain dividends and valuation.

Catalysts: Execution of under-construction capacity and incremental renewable additions.; Progress on the Mahi-Banswara nuclear project and wider nuclear programme.; Advancement of pumped storage projects and awarded BESS capacity.; Continued strong regulated cashflow supporting SOTP valuation and dividend.

Risks: Lower-than-expected commercial capacity additions.; Any write-off related to dues from discoms could affect valuations.

**PL Capital, 2026-11-01** (Q2FY27): Buy; TP 421 (previous 421); CMP 316  [`Main_NTPC_Q2FY27_5eca818c46afd534f3f416bc.json`]

Thesis: NTPC's near-term earnings strength is underpinned by higher generation and improved plant availability (PAF), which has reduced disincentives and lifted adjusted PAT performance. Growth is driven by an aggressive, renewable-led capacity addition program—NTPC commissioned incremental capacity in H1 and is targeting multi-year GW additions—while NTPC Green is expected to be the primary growth engine. The firm's SOTP-based valuation (1HFY29E TP of INR 421/share) and dividend support underpin the Buy call, but the investment case is conditional on timely commissioning and resolution of transmission curtailment issues.

Catalysts: Commissioning of planned capacity additions and achievement of management's FY27E capacity targets.; Sustained improvement in PAF and higher generation lifting EBITDA and adjusted PAT.; Progress on resolving transmission bottlenecks and reduced renewable curtailment, enabling fuller utilisation of green capacity.; Delivery of battery energy storage capacity and successful integration of BESS to mitigate curtailment.; Realisation of NTPC Green value and consolidation of subsidiary/JV contributions that drive SOTP upside.; Operational improvements at thermal stations and better coal dispatch that support margins.

Risks: Transmission constraints and renewable evacuation bottlenecks causing renewable curtailment and lost near-term generation.; Commissioning delays and potential COD slippage for some projects (management flagged parts of the pipeline may face delays).; Interest and depreciation costs remaining uncovered during connectivity delays, pressuring near-term cash generation.; Curtailment risk impacting NTPC Green economics and NGEL EBITDA exposure as highlighted by management.; Execution risk on large-scale battery energy storage deployment and other new-technology projects.; Large capex pipeline may strain cash flows and working capital if project timelines slip.; Dependence on easing of transmission connectivity (eg. Khavda region) to realise renewable output and revenue recognition.; Coal supply and plant-operational variability that could swing generation and profitability.

**Axis Direct, 2026-11-02** (Q2FY27): Buy; TP 370 (previous 420); CMP 316  [`Main_NTPC_Q2FY27_936ccfecefa0506703763431.json`]

Thesis: NTPC's thesis rests on a large under-construction pipeline and regulated cash flows that should underpin medium-term earnings visibility; the firm cites a 36.9 GW pipeline and ongoing capacity additions that support multi-year growth. Strong thermal PLF/PAF trends and the expansion of regulated equity, NGEL and storage initiatives (including BESS and PSP optionality) are presented as the operational drivers behind margin and cash-flow improvement. The valuation uses a SoTP with the thermal business at 1.8x P/BV and a TP of Rs 370, implying the call is a bet on timely commissioning and resolution of transmission/curtailment issues; if execution or connectivity does not materialise, the earnings and valuation upside would be at risk.

Catalysts: Commissioning of under-construction capacity (36.9 GW pipeline); Tendering and execution of planned thermal tendering (~4.8 GW thermal tenders); Resolution of transmission constraints / Khavda connectivity (expected mid-CY27); NGEL growth and storage initiatives (5 GWh thermal-linked BESS, ~40 GWh NGEL pipeline) and PSP optionality (16 GW); Government approval and roll-out of Green Energy Corridor Phase III

Risks: Delays in commissioning of Thermal and RE capacity; Financial position of state Discoms leading to trade receivable risk; Lower Thermal Power Plant PLF and PAF; Transmission constraints and RE curtailment (connectivity issues); NGEL connectivity and curtailment risks that defer revenue; Cost/tax normalisation affecting near-term profitability

**Nuvama Institutional Equities, 2026-10-31** (Q2FY27): Buy; TP 400 (previous None); CMP 316  [`Main_NTPC_Q2FY27_b57c4c50612d6da9e4363d9a.json`]

Thesis: Reiterate BUY based on a steady core RoE band and an expected mid-single-digit adjusted consolidated EPS CAGR over the FY27–29E period, driven by operational efficiency gains and a large regulated equity base. The stock’s valuation is anchored to an SOTP where regulated equity is being valued at a P/B multiple (the report uses a 2.3x multiple on FY29E regulated equity), and the introduced INR400 12-month TP reflects that SOTP. The thesis relies on execution of capacity additions (thermal + RE) and monetisation/value recognition from NGEL/JV assets; thermal capex being back-ended and delays to some RE CODs are flagged as execution risks. If efficiency gains, subsidiary/JV contributions or transmission/connectivity improvements do not materialise as expected, the earnings and valuation upside embedded in the TP would be at risk.

Catalysts: Sustained operational efficiency gains and O&M savings; Strong power demand supporting higher PLFs; Resolution of transmission constraints enabling NGEL and RE CODs; Delivery of capacity additions (thermal, RE and hydro) under construction; Battery storage (BESS) allocations, PSP and nuclear project progress

Risks: Delay in project execution; SEB delays and related surcharge/collection risks; Fuel supplies / coal availability disruptions; Transmission/connectivity delays affecting renewable CODs; Underperformance of subsidiaries/JVs or lower subsidiary contributions

Q1FY27 reports (for TP changes): Axis Securities: Buy TP 420; Geojit Investments Ltd.: Buy TP 419; PL Capital (Prabhudas Lilladher): Buy TP 450

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/NTPC/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-05 [Wildlife Sighting Near NTPC Dadri Township; +0.0/-0.0]: A leopard was spotted near the NTPC Dadri township, prompting a search operation. The news is a factual report about a wildlife sighting in the vicinity of NTPC's residential area, with no direct implications on the company's operations or financial performance.
- 2026-12-03 [NTPC-Eskom Technical Services Partnership; +0.85/-0.05]: NTPC Limited and Eskom Holdings SOC Ltd have signed a three-year technical services contract aimed at enhancing Eskom's power generation reliability, efficiency, flexibility, environmental compliance, renewable energy integration, skills development, and long-term energy security. The partnership leverages NTPC's extensive engineering expertise and operational experience to support Eskom's operati
- 2026-12-02 [International Collaboration with Eskom for Energy Transition and Technical Services; +0.75/-0.05]: NTPC Ltd has signed a technical services agreement with South Africa's Eskom Holdings SOC Ltd to provide advisory and support services aimed at improving the efficiency, reliability, and performance of Eskom's ageing coal-based power plants. The collaboration focuses on energy transition, plant development, maintenance, and flexibilization of coal-based stations to integrate renewable energy. This
- 2026-11-29 [NTPC Awards Contracts for Expert Supervision and Deputation Services; +0.1/-0.1]: NTPC has awarded two contracts for specialized services. The first contract is for supervision work by ex-BHEL or ex-NTPC experts during boiler overhauling, awarded to PERFECT BOILER SERVICES and Hitek Ndt Services. The second contract is for the deputation of personnel with experience from BHEL, NTPC, or other reputable organizations, awarded to Singh Enterprises and PERFECT BOILER SERVICES. Thes
- 2026-11-26 [NTPC Secures 150 MW Hybrid Power Purchase Agreement; +0.7/-0.0]: NTPC Ltd has entered into a 25-year Power Purchase Agreement (PPA) with Juniper Green Energy Ltd (through its subsidiary Juniper Green Gem Private Ltd) for a 150-MW wind-solar hybrid project in India. The agreement signifies NTPC's continued expansion in renewable energy procurement. The project is slated to commence electricity supply and the PPA term on June 30, 2028. While the location details 
- 2026-11-23 [NTPC Barh Stage-II FGD Project Procurement; +0.0/-0.0]: NTPC has awarded a contract for the supply of 52 temporary transmitter junction boxes for its Barh Stage-II 2x660MW Flue Gas Desulfurization (FGD) project. This procurement is essential for the ongoing development and environmental compliance of the power plant.
- 2026-11-23 [NTPC Cooling Tower Maintenance Contract; +0.0/-0.0]: NTPC has awarded a contract for the replacement of header pipes in a Stage-3 cooling tower. This maintenance activity is crucial for ensuring the continued efficient and safe operation of the power plant's cooling infrastructure.
- 2026-11-23 [NTPC-Supported Karthikapally Road Renovation; +0.0/-0.0]: A contract has been awarded for the renovation of roads in Ward 11 and 12 of Karthikapally GP, as part of the 2026-27 annual plan. This project involves NTPC, likely as part of its community development or local infrastructure support initiatives.
- 2026-11-20 [Jharkhand Site Accident; +0.0/-0.9]: NTPC Ltd. reported an accident at one of its sites in Jharkhand on November 18, which resulted in three fatalities and two injuries.
- 2026-11-19 [NTPC's Procurement for Battery Energy Storage System (BESS) Project; +0.7/-0.0]: NTPC Ltd has placed an order valued at over 1 billion Indian rupees (approximately $10.70 million) with Waaree Transpower, a subsidiary of Waaree Energies. This order is for the supply of inverter duty transformers, which are essential components for NTPC's battery energy storage system (BESS) project. This procurement highlights NTPC's continued investment in renewable energy infrastructure and i
- 2026-11-18 [NTPC Share Price Decline Post-Accident; +0.0/-1.0]: Following the fatal accident at its Jharkhand project site, NTPC's shares experienced a decline of 1.1%, indicating an immediate negative market reaction to the operational incident.
- 2026-11-18 [Fatal Accident at NTPC's Jharkhand Project; +0.0/-0.95]: An accident occurred at NTPC's North Karanpura project in Tandwa, Chatra district, Jharkhand, where a conveyor belt structure collapsed. The incident resulted in the deaths of three workers, employed by contractors Simplex Infrastructures and Thyssenkrupp, and injuries to two others. The Chief Minister of Jharkhand expressed condolences, and NTPC has initiated a detailed investigation into the cau
- 2026-11-18 [NTPC Initiates Waste-to-Hydrogen Project; +0.95/-0.0]: NTPC, through its research and development arm NETRA, has launched a pilot waste-to-hydrogen project. PyroGenesis' subsidiary, Pyro Green-Gas, has been awarded a contract to supply syngas cleaning and hydrogen separation technology for this plant. The facility, expected to be a first of its kind in India, aims to convert municipal solid waste into high-purity hydrogen (99.99% purity, 90% recovery)
- 2026-11-17 [Power Plant Maintenance & Overhauls; +0.3/-0.0]: NTPC Ltd has awarded multiple contracts for essential maintenance, overhauling, and replacement of critical components across several of its power generation units. These include the replacement of exciter rotors and exciter overhauling at Talcher STPS (Unit-4, 500MW) and Rihand Project (Unit 5, 500MW). Capital overhauls of generators and auxiliaries are planned for Ramagundam STPS (Units 5 & 7, 5
- 2026-11-16 [NTPC Operational Tenders and Contract Awards; +0.05/-0.05]: NTPC Ltd. has initiated and awarded contracts for several key operational activities. These include tenders for facility management services and fly ash brick manufacturing work, indicating ongoing maintenance and a focus on sustainable waste utilization. Additionally, contracts have been awarded for the procurement of limestone and associated freight charges, which are essential for the company's
- 2026-11-15 [Operational Efficiency & Energy Audit; +0.7/-0.1]: NTPC Singrauli has initiated an energy audit for its ash handling system. Tenders were invited and contracts awarded to multiple firms, including Quality Vista (Opc) Private Limited, Eco Energy Solution, and CARBONEDGE ENERGY SOLUTIONS, to conduct this audit. This indicates a focus on assessing and improving operational efficiency and potentially optimizing energy consumption within the plant's as
- 2026-11-14 [CCTV System Maintenance Tender; +0.0/-0.0]: NTPC-SI (likely a subsidiary or plant of NTPC Ltd) has invited a tender for a bi-ennial maintenance contract for its CHP CCTV system. This indicates routine operational maintenance activities for the company's infrastructure.
- 2026-11-11 [NTPC's Participation in Coal/Lignite Gasification Scheme; +0.4/-0.0]: NTPC Limited has submitted two applications under Round 2 of the Ministry of Coal's ₹37,500 Crore scheme, which aims to promote surface coal/lignite gasification projects. This indicates NTPC's proactive engagement in strategic energy initiatives and potential future investments in this sector. Round 2 of the scheme has concluded, and Round 3 is now open for further applications.
- 2026-11-09 [NTPC Stock Recommendation and Technical Outlook; +0.85/-0.05]: NTPC is recommended by market experts as a 'buy' for long-term investors, particularly those seeking a safer option with additional income through dividends, due to its strong fundamentals. It is often compared favorably with Power Grid Corporation for secondary investors. Technically, NTPC shares have support at Rs.310 and Rs.300, face resistance at Rs.330, and could potentially reach Rs.350 in t
- 2026-11-02 [Q2 Financial Performance and Analyst Outlook; +0.85/-0.05]: NTPC Ltd reported a robust Q2 performance, with standalone profit increasing by 14.3% to 53.2 billion rupees and revenue rising by 16.8%. This positive financial update led to a 3.7% surge in its stock price. Citi Research attributed the strong results to leverage to demand, higher utilization, better fixed-cost recovery, and selective merchant generation, consequently raising its earnings estimat
- 2026-10-31 [NTPC Q2 FY27 Financial Performance and Interim Dividend; +0.85/-0.05]: NTPC Ltd reported robust financial results for Q2 FY27, with a significant 38.7% year-on-year increase in consolidated net profit, reaching Rs. 7,029.56 crore. The company's consolidated revenue from operations also saw a substantial rise of 21.2% to Rs. 54,269.95 crore, and EBITDA grew to Rs. 15,627 crore. In conjunction with these strong results, NTPC announced its first interim dividend for FY2
- 2026-10-30 [Capacity Expansion and Renewable Energy Development; +0.8/-0.0]: NTPC's unit has declared the commercial operation of a 95.6 MW solar project at Kalasar, marking an expansion in its renewable energy portfolio. This new addition contributes to the NTPC Group's updated total installed capacity of 91,668 MW, with its commercial capacity now standing at 90,588 MW. This signifies continued operational growth and a focus on increasing renewable energy generation.
- 2026-10-30 [NTPC Group Capacity Expansion and Solar Project Commissioning; +0.8/-0.0]: NTPC Ltd. has announced the commercial operation of a 95.6 MW unit at its Kalasar Solar Project, signifying an expansion in its renewable energy portfolio. This development contributes to the NTPC Group's overall operational scale, with its total installed capacity now standing at 91,668 MW and commercial capacity at 90,588 MW. This indicates continued growth and the successful commissioning of ne
- 2026-10-29 [BESS Project Commercial Operation; +0.8/-0.1]: NTPC Vidyut Vypar Nigam's Battery Energy Storage System (BESS) project, with a capacity of 250 MW / 500 MWh, has been officially declared commercial. This signifies the project is now operational and contributing to the company's business portfolio.
- 2026-10-22 [NTPC Stock Hits 52-Week Low; +0.0/-0.9]: NTPC Ltd's stock, along with 73 other companies from the BSE 500 index, reached a 52-week low on Thursday, indicating a significant decline in its market valuation.
- ... 23 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Capacity commissioned and pipeline** (infra / power_generation): GW operational; additions in the quarter vs the FY target; under construction. Source: PPT, concall
- **Plant availability / PLF** (infra / power_generation): PAF and PLF for thermal; above or below normative availability. Source: PPT
- **Regulated equity / RoE base** (infra / power_generation): growth in regulated equity (for regulated utilities). Source: PPT, annual report
- **Fuel and cost pass-through** (infra / power_generation): under-recoveries, fuel cost trend, merchant realisation. Source: concall
- **Receivables** (infra / power_generation): discom dues and days; LPS scheme status. Source: PPT, concall
- **Profit (low weight)** (infra / power_generation): adjusted PAT YoY. Source: quarterly_pnl

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

