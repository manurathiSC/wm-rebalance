# JINDALSTEL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Jindal Steel Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/JINDALSTEL/`.

- **metal** (SCTR_0008): held, start weight 7.93%; sub-sector **Iron and Steel** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 116,558 cr; rank (trading universe) 99; GICS Steel; last results 2026-10-23.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 51,086 cr | 12,822 cr | 25.1 | 8,255 cr | 84.20 | 24.5 | 0.38 | 16,048 cr | 13,103 cr |
| 2023 | 52,711 cr | 5,728 cr | 10.9 | 3,151 cr | 40.53 | 8.5 | 0.34 | 7,276 cr | 827 cr |
| 2024 | 50,027 cr | 7,334 cr | 14.7 | 5,938 cr | 58.61 | 14.3 | 0.37 | 6,008 cr | -2,509 cr |
| 2025 | 49,765 cr | 5,334 cr | 10.7 | 2,812 cr | 35.64 | 6.1 | 0.40 | 10,824 cr | 217 cr |
| 2026 | 53,225 cr | 5,098 cr | 9.6 | 3,367 cr | 39.97 | 6.9 | 0.44 | 7,204 cr | -2,370 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 2,854 cr; 1y / 3y TTM NI CAGR 4.051 / -11.052; quality comment: valid data
- Net debt Rs 15,519 cr at 31-Mar-26 (total debt 22,610 - cash 7,090, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 7,831 cr at 30-Sep-26; gross debt FY21 30,019, FY22 13,502, FY23 13,046, FY24 16,478, FY25 18,705, FY26 22,610. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.29; P/E 40.8 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 20.7 / 13.6
- Estimates: FY1 revenue growth 33.261; FY1 / FY2 EPS growth 50.361 / 128.577
- Price: close 1,145.00; change 1m / 3m / 6m / 1y 7.9% / -1.3% / -5.5% / 9.6%; distance from 52-week high -12.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 62.82% (-0.01 pp), MF 15.60% (0.40 pp), FII 8.77% (-0.09 pp), pledged 6.35%
- Street: 32 recommendations, buy ratio 0.75 (3m ago 0.71875)
- Quant percentiles: quality 28.3407, STG 26.5176, LTG 3.5661, value 83.7243, RS 1y 58.9063, momentum 48.8131; bottom-quintile: ltg [cutoff: 0.638753, got: 0.509417], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: -11.0515],   ltg_score [cutoff: 0.638753, got: 0.509417], .
Liquidity: avg Rs 115.0568 cr/day; % days 98.3051; one-mil % 0.0869; max 0.2858.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/JINDALSTEL/quarterly.csv` <- https://www.screener.in/company/JINDALSTEL/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 1 of 8** Mar 2025: screener -304 vs workbook -339.4

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 11213.0 | -8.0 | 2200.0 | 20.0 | 35.0 | 1213.0 | 860.0 | 8.44 |
| Dec 2024 | 11751.0 | 0.0 | 2184.0 | 19.0 | 26.0 | 1199.0 | 951.0 | 9.32 |
| Mar 2025 | 13183.0 | -2.0 | 2262.0 | 17.0 | -1158.0 | 72.0 | -304.0 | -3.33 |
| Jun 2025 | 12294.0 | -10.0 | 3006.0 | 24.0 | 30.0 | 2018.0 | 1496.0 | 14.65 |
| Sep 2025 | 11686.0 | 4.0 | 2081.0 | 18.0 | 22.0 | 982.0 | 635.0 | 6.26 |
| Dec 2025 | 13027.0 | 11.0 | 1629.0 | 13.0 | -45.0 | 339.0 | 189.0 | 1.87 |
| Mar 2026 | 16218.0 | 23.0 | 2929.0 | 18.0 | -550.0 | 1074.0 | 1041.0 | 10.24 |
| Jun 2026 | 15482.0 | 26.0 | 2660.0 | 17.0 | 19.0 | 1205.0 | 844.0 | 8.28 |
| Sep 2026 | 16679.0 | 43.0 | 2571.0 | 15.0 | 25.0 | 1084.0 | 771.0 | 7.59 |

## 3. Return since the last rebalance

- metal: 1.3% (2026-09-16 -> 2026-12-03); vs benchmark 8.5 pp; contribution 0.1 pp; peers (6) -0.9%; sub-sector 6.3 pp; stock-specific 2.2 pp  [source: metal_tracker\rebalance_2026Q4\data\returns_SCTR_0008.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/JINDALSTEL/Q2FY27/`)

Call: 2026-10-30; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87518.pdf

**Summary**

Management struck a confident tone on a quarter marked by record performance, while also outlining a clear step-up in production and margins into the second half. Q2 FY27 gross revenue hit a record INR 19,448 crores, net revenue was INR 16,704 crores, and sales volume reached 2.38 million tons, helped by stronger realizations and a 27% year-on-year increase in steel sales; EBITDA rose 34% year on year. The company said it remains on track toward an annual sales run-rate of INR 1 lakh crores. Operationally, management reiterated its roughly 11 million-ton full-year production goal, with about 6 million tons expected in H2 and confidence in at least the lower end of guidance as plants ramp and monsoon disruption fades. It highlighted improving conditions at Angul and Raigarh, the commissioning of the 192-kilometer slurry pipeline, and structural cost support from fuel switching and a richer product mix. Management also noted better balance-sheet strength, with net debt down by INR 1,141 crores and net debt-to-EBITDA at 1.5x, and said Q3 and Q4 realizations should be materially better than Q2.

**Positives**

- **Record Sales and Earnings Growth**: The company delivered a record quarterly sales performance of INR 19,448 crores and also posted strong year-on-year operating improvement, with steel sales up 27% and EBITDA up 34%. Management indicated this strength was achieved despite severe weather disruption in Odisha, underscoring resilient execution. The quarter also positioned the business on a path toward an annual sales run-rate of INR 1 lakh crores, supported by record quarterly revenue and record sales volume of 2.38 million tons.
- **Production Ramp-Up and Operational Resilience**: Operations are scaling steadily toward an annual production target of about 11 million tons, with 4.79 million tons already produced in H1 and around 6 million tons targeted for H2. Management also pointed to record production expectations in Q3 and an even stronger Q4, suggesting momentum should build through the rest of the year. This outlook is reinforced by strong operating performance across blast furnaces, the DRI plant, pellet facilities, and other core assets despite earlier monsoon-related disruption.
- **Raw Material Security and Backward Integration**: The company’s raw material position has improved meaningfully, with iron ore, coking coal, pellets, and mine logistics described as largely normalized or favorable. Captive mining and internal sourcing helped sustain production through adverse weather, while Kasia output is ramping and captive coal contribution is expected to rise from roughly half of requirements toward 65% to 70% and eventually full coverage next year. This backward integration improves supply security, reduces exposure to external disruption, and supports both higher output and better cost control.
- **Cost Savings from Fuel and Logistics Optimization**: A major positive development is the successful shift from propane and other higher-cost fuels to coal gasification-based syngas, which management said has been achieved without any hit to productivity, production, or profitability. The company also commissioned its 192-kilometer slurry pipeline, which is expected to eliminate hundreds of truck movements per day and generate freight savings of about INR 700 per ton with no incremental ramp-up cost. Together, these initiatives create a durable operating cost advantage, improve logistics efficiency, and reduce accidents, diesel use, and pollution.
- **Improving Product Mix and Pricing Realization**: The company is deliberately shifting toward a richer product mix, targeting about 65% flat products and 35% long products, with emphasis on plates and higher-value hot-rolled coil grades rather than commodity output. Plates are performing strongly, supported by demand from defence, shipbuilding, merchant vessels, and windmill applications, while TMT volumes have been reduced and redirected mainly to major projects. Pricing also improved late in the quarter, with HRC and TMT spot realizations recovering toward around INR 60,000 per ton and management expecting Q3 and Q4 realizations to improve further as seasonal demand normalizes.
- **Strong Demand and Export Opportunity**: Domestic steel demand remains favorable, with industry growth cited at around 10% year over year and the company’s own production growth outperforming that level. Export momentum is also improving, with monthly shipments of about 100,000 tons led by HRC and plates. Management sees additional upside from international trade developments, including potential EU quota relaxation, improved supplier status, and FTA-related market access, while Europe’s estimated 28 million ton steel deficit provides a supportive medium-term export backdrop.
- **Balance Sheet Strength and Financial Discipline**: The company strengthened its financial position further, with consolidated net debt falling by INR 1,141 crores and net debt-to-EBITDA improving to 1.51x, later described as around 1.5x and among the best in the industry. Liquidity remains robust with INR 7,237 crores in cash and equivalents, and management described the company as cash surplus with no liquidity concerns. Capital allocation remains disciplined, with spending paced to internal accruals and growth investment tied to utilization and operational readiness rather than aggressive expansion.
- **Project Execution and Future Growth Optionality**: Several large projects are advancing and should support future growth, including the new pellet plant, which is progressing toward trials and commercial production next year, and the additional gasifiers, which will add 105,000 Nm3/hour of largely indigenous coal gasification capacity with commissioning expected by June. Management also expects the slurry pipeline to begin continuous commercial operation immediately, while the ramp-up of JSOL projects is already lifting consolidated turnover and EBITDA. These initiatives provide future volume, cost, and margin upside while strengthening the company’s strategic positioning.
- **Stable Organization and Positive Internal Culture**: The workforce remains stable, with no meaningful churn, no manpower shortage, and no recent employee exodus, supporting operating continuity. Management also highlighted internal promotions across middle and upper-middle management, indicating healthy succession depth and leadership development. The overall organizational atmosphere was described as positive, reinforcing execution capability as the business scales.

**Negatives**

- **Rising Input and Freight Cost Pressure**: The company is facing sustained cost inflation across key operating inputs, especially coking coal, power, fuel and freight. Management indicated coking coal costs are expected to rise by about $20 to $25 per ton in Q3, describing this as an uncontrollable headwind that will weigh on profitability. At the same time, higher diesel-related expenses, ocean freight, and Middle East-linked logistics costs have already pushed other expenditure higher quarter on quarter, while the possibility of additional fuel-cost pressure remains if geopolitical tensions persist.
- **Project and Operational Disruption at Roida**: One of the company’s mining operations remains offline because a right-of-way approval from the Forest Department is still pending. Management expects the approval and related land and tree formalities to take a couple of months, meaning the asset will remain out of operation in the near term. This creates a temporary production and utilization setback until regulatory clearance is obtained.
- **Weakness in TMT Demand and Realizations**: TMT bar performance has been pressured by seasonal and demand-related weakness, particularly during the monsoon quarter when construction activity softened. This led to lower TMT realizations and a mix shift away from TMT toward hot-rolled coil and project-oriented sales. Although management expects some recovery later, the recent softness highlights exposure to cyclical construction demand and weaker retail traction in the TMT segment.
- **Quarterly Profit and Margin Pressure**: Despite some support from better realizations and mix, profitability weakened sequentially as cost pressure outpaced the offset from pricing. Consolidated profit after tax fell to INR 771 crores from INR 844 crores in the prior quarter, reflecting the impact of higher raw material, power, fuel and freight expenses. This indicates that near-term margins remain vulnerable to external input-cost inflation even when sales pricing improves.

**Plans / guidance**

- Management reiterated its production plan of about 11 million tons in the current financial year, with 4.79 million tons produced in H1 and around 6 million tons targeted for H2.
- The company said it is aiming to reach an annual sales level of INR 1 lakh crores as soon as possible, versus an implied annualized run-rate of about INR 80,000 crores from the latest quarter.
- Management expects record production in Q3 ending December 2026 and believes Q4 will exceed Q3, supported by strong steel-market conditions and the ability to fully recover higher input costs.
- The new Angul blast furnace is operating at about 10,000 tons per day and is targeted to ramp to 10,500 tons within 7 days, 11,000 tons in November, and 12,000 tons in December.
- Management expects company production to continue at about 20% growth, outperforming the broader industry, through Q3 and Q4.
- The company expects EU trade developments, including possible quota relaxation and progress on FTAs and supplier status, to create additional steel export opportunities to Europe, supported by a cited 28 million-ton European deficit.
- Management is targeting a higher product mix of roughly 65% flat products and 35% long products, rather than a 60/40 split today or a return to 70/30, with emphasis on plates and higher-value hot-rolled coil grades.
- The company expects second-half production to run at about 3 million tons per quarter, or roughly 0.96 million tons per month, implying a monthly saleable run rate of about 900,000 to 950,000 tons to reach the lower end of annual guidance.
- Annual growth capex is expected to remain in the INR 7,500–10,000 crores range, funded mainly through internal accruals, while the company targets net debt/EBITDA below 1.5x across the cycle.
- Second-half priorities include stabilizing and ramping the expanded facilities, improving the product mix and cost competitiveness, managing working capital, and maintaining balance-sheet discipline.
- The slurry pipeline is expected to reduce iron ore truck traffic from more than 700 trucks per day to about 200, cut freight costs by about INR 700 per ton, and begin commercial operation immediately without incremental ramp-up cost.
- Captive coal mines currently cover about 50% to 55% of coal needs, and management expects that share to rise to 65% to 70% and ultimately cover the full requirement next year, while still allowing opportunistic external purchases when economics justify it.
- Kasia iron ore output is running at 22,000 tons per day and is planned to increase to 30,000 tons per day, with management saying it could reach 50,000 tons per day if required.
- Roida remains offline because the right-of-way from the Forest Department is still pending, but management expects approvals and related formalities to be completed by December end or January so the mine can return to full operation.
- Angul water use is currently 31 MLD versus a sanctioned 59 MLD, and management expects next year’s water requirement to decline by at least 15% because water is being pumped from Barbil.
- Management said coking coal costs are expected to increase by about $20 to $25 per ton in Q3, while the West Asia conflict-related fuel impact remains modest at about $4 to $5 per ton; if geopolitical tensions ease, oil and gas costs could improve.
- The company expects the Mozambique coking coal mine to continue supplying two vessels per month reliably, while potential resumption of Russian Black Sea coal flows could ease industry coking coal constraints and reduce prices in the coming months.
- Management said the slurry pipeline should deliver about INR 700 per ton of benefit on 20,000 tons per day, generating a direct profit uplift with a quick payback and removing about 2,000 trucks from the road.
- The company does not plan to revert to propane because it has already modified burner and automation systems to use coal gas/syngas, and switching back would require shutdowns and higher fuel expense.
- Management expects Q3 and Q4 realizations to improve sequentially as monsoon weakness fades, construction activity and festival-season demand recover, and HRC and TMT prices, which are now around INR 60,000 per ton, flow through more clearly.

**Delivered this quarter (executed actions)**

- Jindal Steel Limited submitted the Q2 FY27 earnings conference call transcript to BSE and NSE, uploaded it on its website, and filed it under Regulation 30 and Schedule III of SEBI listing requirements.
- The company delivered record quarterly sales of INR 19,448 crores and reported record Q2 FY27 gross revenue of INR 19,448 crores, up 44% year over year, and net revenue of INR 16,704 crores, up 43% year over year.
- Steel sales increased 27% year over year and EBITDA rose 34% year over year, despite severe rains and flooding in Odisha that disrupted iron ore mines.
- The company maintained operations through raw material disruptions by switching reheating furnaces, galvanizing lines, color-coating lines, and DRI operations to coal gasification-based syngas, avoiding shortages of natural gas and propane without any impact on productivity, production, or profitability.
- Iron ore supply from OMC and NMDC normalized after earlier disruption, with the NMDC-Angul landslide issue resolved, mine water receded, all eight OMC mines operating well, Kasia being ramped up, and pellet plants in Barbil and Angul running well.
- The 192-kilometer slurry pipeline has been commissioned, trials were completed, and commercial supplies from Barbil to Angul began within 2-3 days, with the system expected to run continuously afterward.
- The slurry pipeline was commissioned without incremental ramp-up cost because the grinding and pumping stations, water arrangement, and related infrastructure were already in place, and it is expected to materially reduce logistics costs by shifting more than 700 truckloads of iron ore per day to the pipeline and eliminating at least 500 truck movements.
- The slurry pipeline is expected to generate freight savings of INR 700 per ton and also supports water recovery and recycling at Angul under the company's zero liquid discharge policy, reducing water consumption and plant discharge.
- Captive coal mines were supplying about 50% to 55% of total coal requirements after weather-related disruption, with operations improving since October 10, and the company expects captive sourcing to rise to 65% to 70% and eventually cover full annual requirements next year.
- Kasia iron ore output was around 22,000 tons per day and is being ramped toward 30,000 tons per day, while remaining iron ore needs were met through OMC and NMDC support.
- The company said its Mozambique coking coal mine is performing well and consistently supplies two vessels per month without fail, supporting coal availability.
- Indian steelmakers have reduced Australia exposure from 75%-78% to about 50% and diversified sourcing toward Mozambique, South Africa, Colombia, Venezuela, the Americas, Canada, and potentially Russia.
- Monthly exports were running at about 100,000 tons, led by hot-rolled coils and plates, with additional volumes in rails and structures.
- The company sold surplus power from its steel operations into the market, but management characterized this as a very small contributor relative to total revenue.
- Gross debt and leverage strengthened materially as consolidated net debt fell by INR 1,141 crores to INR 14,786 crores at September end and net debt-to-EBITDA improved from 1.71x to 1.51x, with cash and cash equivalents at INR 7,237 crores.
- Capex was INR 1,228 crores in Q2 FY27 and INR 3,187 crores in H1, with H1 spending also described as approximately INR 3,200 crores and investment directed toward steel and supporting infrastructure businesses.
- Plates remained a strong business, with management calling the company the undisputed leader in plates and producing more than 220,000 tons per month across both locations.
- TMT production was reduced to about 120,000 tons per month from 220,000 tons earlier, with TMT sales now focused mainly on major projects rather than the retail market and the displaced volume redirected into plates and hot-rolled coils.
- The company said rebar and hot-rolled coil prices converged to about INR 1,000 apart, with spot prices for both HRC and TMT around INR 60,000 per ton and HRC slightly above that level.
- Quarterly pricing improved materially, with TMT moving from INR 52,000 to INR 59,000 and HRC rising from INR 51,000 to INR 60,000 during Q2; management also noted TMT had fallen from around INR 56,000 at the start of Q1 to about INR 45,000 before rebounding to roughly INR 60,000, while HRC improved from roughly INR 53,000-54,000 in Q1 to about INR 59,000 by September.
- ... more in `stocks/JINDALSTEL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a cautiously constructive tone, emphasizing that execution and capacity ramp-up are taking priority amid a softer macro backdrop. Leadership changes were presented as strengthening the organization, while the operational message centered on shifting further toward higher-value specialty steel and improving utilization of the installed 15.6 million tonnes of crude steel capacity. In Q1FY27, revenue fell about 8% sequentially as maintenance shutdowns reduced volumes by roughly 15%, even though average realizations improved by around INR 7,500 per ton and adjusted EBITDA stayed resilient at INR 2,667 crores, with EBITDA per ton rising to INR 11,937. Management highlighted that the value-added mix improved to 66% from 61%, helping offset volume pressure, though pricing remained uneven, with HRC firm and TMT softer as monsoon-related construction demand slowed. On balance sheet and growth, net debt was INR 15,927 crores and capex was running to plan, while management said leverage should fall below 1.5x by Q2FY27. Near term, the company expects production of about 11.0 to 11.5 million tonnes this year as the Angul blast furnace and slurry pipeline ramp up and begin delivering benefits.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.0** (previous 7.5 at 2026-09-07); NA: nps, nns; caps: Excluded from composite (NA — source absent): NPS, NNS — qs_weighted averaged over 4 of 6 dimensions; sector label: Metals & Mining — Steel

**MGS (management narrative): 8** (previous 7)
- Record Q2 FY27 gross revenue of INR 19,448 crores and record sales volume of 2.38 million tons; steel sales up 27% YoY and EBITDA up 34% YoY
- Commissioned 192-km slurry pipeline with immediate commercial supplies; expected freight savings of ~INR 700/ton and elimination of ~500+ truck movements
- Successful fuel switch to coal gasification syngas across lines with no hit to productivity, production, or profitability (executed de-risking of fuel costs)
- H2 production targeted at ~6 million tons (Q3 record, Q4 stronger), underpinning ~11 million-ton full-year production guidance
- Angul BF ramp path specified to 12,000 tons/day by December, supporting near-term volume uplift
- Management stated the business is on track toward an annual sales run-rate of ~INR 1 lakh crores, aided by improved realizations expected in Q3/Q4
- Balance sheet support to growth: net debt reduced by INR 1,141 crores; net debt/EBITDA at ~1.5x with INR 7,237 crores cash and equivalents

**RSS (risks from the call): 8** (previous 7)
- Uncontrollable input headwind: coking coal costs expected to rise by ~$20–$25/ton in Q3; higher diesel/ocean freight and power/fuel costs
- Roida mining operation offline pending Forest Department right-of-way; management expects approvals by Dec–Jan (temporary utilization setback)
- Sequential profitability pressure: consolidated PAT declined to INR 771 crores vs INR 844 crores QoQ as input cost inflation outpaced price gains
- Mitigations in place and working: 192-km slurry pipeline commissioned delivering ~INR 700/ton logistics savings; syngas fuel switch executed with stable operations
- Backward integration improving supply security: captive coal currently ~50–55% of needs, guided to 65–70% near term and toward full coverage next year; Kasia iron ore ramp underway
- Product mix shift toward higher-value flats/plates (target ~65% flats) and improving realizations expected in Q3/Q4 as seasonality fades
- No legal, regulatory enforcement, or governance issues acknowledged; leverage comfortable with net debt/EBITDA ~1.5x and robust liquidity

**BOS (brokers' opinion): 9** (previous 9)
- Specific, dated capacity catalysts across brokers: Angul BF ramp with explicit daily hot-metal targets (10,500/11,000/12,000 tpd in Oct/Nov/Dec per Systematix) and FY27 production guidance of ~11mt with ~6mt in 2H (Motilal, ICICI)
- Logistics-cost catalyst corroborated by all: 192km Barbil–Angul slurry pipeline at ~20ktpd throughput with ~INR700/t freight savings; commissioning/commercial start referenced by Systematix, Motilal, and ICICI
- Execution milestones with real timelines: second 2mt DRI plant and three coal gasifiers targeted by Jun'27 (ICICI) and staged commissioning through H2/early next year (Motilal)
- Mix-driven realization thesis is company-specific and reinforced: shift to 65:35 flats/longs and higher VAP share (VAP 57% in 2QFY27) as a margin lever noted by Motilal and ICICI and embedded in Systematix’s thesis
- Capacity headroom supports structural earnings: crude steel capacity at 15.6mtpa (Motilal) with internal-accrual-funded capex keeping leverage near threshold, anchoring upside
- All three brokers carry Buy with 21–27% implied upside and EV/EBITDA-based targets (Systematix 9.0x to Sep’28; Motilal 8.0x on FY28E; ICICI 7.0x on FY28E), underscoring conviction tied to the operational catalysts

**BRS (brokers' risks): 7** (previous 7)
- Most material broker-flagged risk: Roida mine suspension pending right-of-way clearance (Motilal), and broader statutory/ROW approvals needed for mine restarts (Systematix) — could constrain captive feed and raise input costs
- Execution slippage on critical projects (DRI/gasifiers, pellet plant, slurry pipeline) due to equipment/shipping or clearances is repeatedly cited (all three brokers), directly risking the cost-savings and volume thesis
- Input-cost volatility, especially coking coal and freight, is highlighted as a key margin headwind (Systematix, Motilal, ICICI), with recent coal cost uptick noted (ICICI: +USD20–25/t in Q3FY27)
- Exposure to external policy/market risks: EU quotas/CBAM potentially limiting exports and realizations (Motilal), adding uncertainty to pricing/mix assumptions
- Balance sheet and funding sensitivity acknowledged: elevated capex with net debt around INR147–187b and targets reliant on internal accruals (Motilal/Systematix), implying leverage/multiple risk if EBITDA underdelivers
- Estimate/target trims by Systematix and ICICI indicate brokers are assigning real weight to these risks even while retaining Buy ratings, keeping risk assessment in the moderate band rather than low

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/JINDALSTEL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal Financial Services, 2026-10-24** (Q2FY27): Buy; TP 1270 (previous None); CMP 1012  [`Main_JINDALSTEL_Q2FY27_1643ec4a938c4827933b6302.json`]

Thesis: The Buy rating is anchored to a target price of INR1,270 which is derived from an EV/EBITDA multiple applied to FY28E consolidated EBITDA; the roll-forward assumes the enlarged crude steel capacity of 15.6mtpa will provide structural headroom for earnings growth. Management expects most capex to be funded from internal accruals, keeping net-debt/EBITDA near the stated threshold and preserving balance-sheet flexibility. The company is shifting product mix toward higher-value flats and VAP, which is expected to drive realizations and margin expansion. The thesis depends on sustaining VAP share and controlling input-cost inflation; failure on either would require downward estimate revisions.

Catalysts: Ramp-up of crude steel capacity to 15.6mtpa and related utilisation gains; Commissioning and ramp-up of Angul BF-II to targeted hot metal levels; Progress on captive mining (coal and Kasia iron ore) raising captive feed and lowering input costs; Commercial commissioning of the Angul slurry pipeline and pellet plant which will cut logistics costs; Higher VAP (value-added product) mix and reallocation from TMT to flats improving realizations; Improved export access to European markets lifting volumes and pricing

Risks: Escalation in raw material, power & fuel and freight costs that could offset realization gains; EU quota restrictions and CBAM that could limit export opportunities and realizations; Volatility in coking coal prices and possible global supply shifts (eg. resumption of Russian supplies) impacting margins; Roida mine suspension pending right-of-way clearance which could constrain feedstock availability; Equipment- and shipping-related constraints that could delay commissioning of DRI and other projects; Delay in slurry pipeline or pellet plant commissioning which would defer expected logistics savings and capacity benefits

**ICICI Securities, 2026-10-24** (Q2FY27): Buy; TP 1225 (previous 1254); CMP 1016  [`Main_JINDALSTEL_Q2FY27_63bc35f588c12a9a4730330d.json`]

Thesis: The buy recommendation is anchored on a near-term volume uptick and margin improvement driven by higher sales volumes, a favourable product mix shift and infrastructure-led cost savings (including the Barbil–Angul slurry pipeline and coal gasification). Management has retained FY27 sales guidance of 10.5–11mnt and is targeting production of ~11mnt, with the second half ramp-up expected to lift EBITDA/t and overall profitability. The commissioning of the new DRI plant and additional coal gasifiers (targeted by Jun'27) and continued shift towards higher-value flat products underpin the earnings recovery and the revised target price of INR 1,225. The thesis depends on timely execution of the capacity additions and sustained realisation improvements; any meaningful slippage would undermine expected cash flow and valuation upside.

Catalysts: Commissioning and ramp-up of the second 2mnt DRI plant and three coal gasifiers (targeted by Jun'27).; Commercial operation of the 192km Barbil–Angul slurry pipeline and realisation of freight savings.; Shift in product mix towards a targeted 65:35 flat-to-long mix and increased sales of plates/HRC.; Ramp-up to management's FY27 production target (~11mnt) and stronger H2 volumes.; Increased captive coal and iron ore availability (Kasia/Roida mines) improving raw-material security and costs.

Risks: Sharp jump in raw material prices (coking coal and iron ore) as flagged by management.; Any delay in the ongoing 6mtpa ramp-up and commissioning of the second DRI plant and additional coal gasifiers (subject to equipment delivery and project execution).; Higher-than-expected decline in steel prices (weaker realisations).; Execution risk on pipeline, pellet plant and mine clearances (Roida/Utkal B2) impacting ramp-up timing.; Volatility in coking coal costs and freight which can erode EBITDA/t and margins.; Dependence on achieving targeted product-mix shift towards higher-value flat products.

**Systematix Shares and Stocks (India) Limited, 2026-10-25** (Q2FY27): Buy; TP 1286 (previous 1338); CMP 1016  [`Main_JINDALSTEL_Q2FY27_72b72c074b6379c0fb564fdd.json`]

Thesis: The buy recommendation rests on a near-term volume-led earnings recovery driven by commissioned capacity and operational levers, with the Angul blast furnace ramp and slurry pipeline expected to lift sales volumes and improve logistics. Management guidance and internal funding of an elevated capex programme underpin the capacity-led growth path, while a higher share of flat and value-added products should support realizations over the medium term. The call explicitly assumes that coking coal cost pressure is temporary and will be partly offset by pipeline savings and captive-mining ramp-up; the target price and valuation are therefore a bet on successful execution of these projects and sustained higher value-added mix.

Catalysts: Ramp-up of the Angul blast furnace to higher daily throughput and consequent volume recognition; Commercial operations of the 192 km Barbil–Angul slurry pipeline lowering logistics costs and truck requirements; Increase in value‑added product mix (management targeting higher share of plates and HRC); Progress on captive mining (ramp-up of coal and iron ore supply improving feedstock security); Commissioning of DRI, pellet plant and additional coal gasifiers supporting utilisation

Risks: Slower than expected capacity ramp-up; Sustained input cost inflation (notably coking coal and fuel); Delays in captive mining and downstream project approvals or execution; Delays in imported equipment and commissioning of DRI/DRI related projects; Suspension or delayed reopening of mines due to right-of-way or statutory issues; Weakness in value‑added product mix recovery versus management targets

**Motilal Oswal, 2026-05-13** (UNKNOWN): Buy; TP 1450 (previous None); CMP 1243  [`Main_JINDALSTEL_UNKNOWN_92878e9c4f3628a8c607a46f.json`]

Thesis: Jindal Steel's recent capacity expansion positions the company to materially lift volumes and revenue, with management and the analyst team projecting sustained volume growth driven by the Angul expansion and downstream throughput. The company is shifting product mix toward higher-value flats while commissioning CRM and VAP enhancement projects to defend realizations, and this mix change underpins projected NSR and EBITDA/t improvement. Deleveraging to a lower net-debt position and expected strong operating cash flow across the outer years are central to the thesis because they enable the company to fund ongoing and proposed capex without stretching leverage. The call therefore rests on successful ramp-up of the new capacity and delivery of cost and captive-sourcing measures to translate volume growth into margin recovery and cash generation.

Catalysts: Commissioning and ramp-up of the Angul expansion (incremental steel capacity); Commissioning of the CRM complex and VAP enhancement projects to improve product mix; Captive sourcing initiatives (slurry pipeline, increased captive iron ore and power) to lower costs; Ramp-up of captive coal mines and Utkal block and ACPPII commissioning to reduce feedstock costs; Deleveraging and strong operating cash flow that can fund ongoing and proposed capex without raising leverage; Firm domestic steel realizations supported by safeguard duty implementation

Risks: Near-term decline in VAP share due to new capacity (VAP share may moderate from its recent high); Execution risk on downstream CRM complex and VAP enhancement projects that are needed to restore product mix; Ongoing large capex deployment — remaining capex execution and timing risk; Dependence on sustained realizations/NSR and cost-control measures to achieve targeted EBITDA/t

Q1FY27 reports (for TP changes): PL Capital: Buy TP 1298; Anand Rathi Research: Buy TP 1410

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/JINDALSTEL/Q2FY27/PPT_JINDALSTEL_Q2FY27_7f50db146f2964adc3f9e6f1.json` (26 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=6ce61bed-41d3-4a43-9962-b16563fbbe12.pdf). Check the deck type on the cover before citing it as results.
- p4 [strategic_overview]: Jindal Steel's balance-sheet strength — evidenced by strong liquidity of INR 7,237 cr and modest leverage (Net Debt/EBITDA at 1.5x) — provides clear financial headroom to fund both capacity expansion and sustainability projects such as the coal gasification plant and the 192 km slurry pipeline. That same cash-generative profile (industry-leading EBITDA per tonne and an exchequer contribution of over 3x PAT) underpins a simultaneous push into higher‑value products and enterprise AI, meaning management can pursue productivity and margin uplifts without adding meaningful financial stress. The com
  - table 'Growth Focussed' (): Highlights :: Scaling up world-class, integrated steel production capacity; Innovative, value-added products to support our dream of Viksit Bharat; High performance, people and customer-centric culture
  - table 'Strong Financials' (): Highlights :: Best in class balance sheet; Most diversified product portfolio; Industry leading EBITDA per tonne; Strong liquidity of INR 7,237 cr; Net Debt/EBITDA at 1.5x; Exchequer contribution at over 3x PAT
- p5 [operating_metrics]: Jindal Steel's integrated capacity profile shows upstream iron-making and liquid steel expansions (iron making 17.02 MTPA; liquid steel 15.60 MTPA) while finished steel stands at 13.75 MTPA, indicating upstream conversion capability exceeds current downstream finishing headroom. The company is explicitly ramping conversion capacity (DRI 3.12 1 5.12 MTPA; SMS 9.60 1 15.60 MTPA#) which, if absorbed by flats and longs additions (plate 2.5 1 3.0 MTPA; Hot Strip 6.0 MTPA#; Cold Roll 1.2 MTPA#), should lift integrated utilisation and margin capture. Multiple assets are marked as commissioned or u
  - table 'Iron Ore' (MTPA): Item | Capacity :: Top capacity | 13.61 MTPA; Base | 10.61 MTPA; Iron-ore^ - Tensa | 3.11 MTPA; Iron-ore^ - Kasia | 7.5 MTPA; Iron-ore^ - Roida - I | 53 MTPA#; Coal* - Gare Palma IV/6 | 54 MTPA#; Coal* - Utkal C | 53.37 MTPA#; Coal* - Utkal B1 & B2 | 58 MTPA@
  - table 'Iron Making' (MTPA): Item | Capacity :: Top capacity | 17.02 MTPA; Base | 10.42 MTPA; Displayed intermediate value | 15.02 7; Direct Reduce Iron (DRI) - current | 3.12 MTPA; Direct Reduce Iron (DRI) - post-expansion | 5.12 MTPA; Blast Furnace (BF) - current | 7.30 MTPA; Blast Furnace (BF) - post-expansion | 11.90 MTPA#
- p6 [financial_data]: Jindal Steel's Q2FY27 shows operating scale: gross revenue of INR 19,448 cr alongside adjusted EBITDA of 2,504 cr, implying meaningful operating cash generation relative to top-line. Production (2.40 MT) slightly exceeds sales (2.38 MT), indicating tight conversion of output to sales while profit after tax of INR 771 cr demonstrates positive bottom-line conversion; meanwhile net debt to EBITDA at 1.51x points to a moderate leverage position that supports ongoing investment. Management milestones—an 18 MTPA slurry pipeline commissioning, an IIT Hyderabad partnership and industry awards—reinforc
  - table 'Consolidated performance highlights – Q2FY27 (key metrics)' (): Metric | Value :: Gross Revenue | INR 19,448 cr; Adjusted EBITDA | 2,504 cr; Profit after Tax | INR 771 cr; Production | 2.40 MT; Sales | 2.38 MT; Net Debt to EBITDA | 1.51x
  - table 'Other key highlights' (): Highlight :: 18 MTPA Iron ore Slurry pipeline commissioned; Guinness World Record for the world’s longest 1.85 km steel slag road; Strategic partnership with IIT Hyderabad to establish Centre of Excellence; World Steel Association’s 2026 Steelie Award for “Excellence in People” for the Dakshata safety initiative
- p7 [strategic_overview]: Jindal Steel's Guinness World Record — a certified 1.85 km road built exclusively from processed steel slag — demonstrates that the company has operationalised circularity by converting a by‑product into a measurable, infrastructure-grade material. The CSIR–CRRI collaboration and Raigarh execution provide third‑party technical validation that de‑risks adoption and can accelerate market acceptance across public works, linking sustainability credentials to potential cost‑avoidance or new revenue streams. Certification at kilometre scale creates a tangible precedent to monetise slag as an aggrega
  - table 'Operational highlights' (): Metric | Value :: Road length | 1.85 km; Recognition | Guinness World Record; Collaboration | CSIR–CRRI; Location | Raigarh
- p8 [operating_metrics]: India's steel market is the clear outperformer: demand rises from 160 MT in CY25 to 186 MT in CY27 while holding an 8% YoY growth rate, materially outpacing other major regions. By contrast, China shows a shrinking demand base (796 MT → 772 MT) with negative YoY growth easing from -7% to -1%, which helps explain why world demand is only modestly higher despite India’s surge. Advanced economies show stagnation to mild recovery — USA growth steady at 2% and EU & UK moving from 5% to 3% — implying most near-term upside to global volumes will be concentrated in India. For Jindal Steel, this geogra
- p9 [operating_metrics]: India's steel sector showed consumption outpacing production in Q2FY27 — finished steel consumption was 43.4 MT versus finished production of 41.2 MT — forcing a ~2 MT inventory drawdown and a small net import position (~0.1 MT). The gap is consistent across the half-year cadence (H1FY27 consumption 84.9 MT vs production 81.8 MT), indicating demand running ahead of domestic finished output. Exports rose to 2.0 MT in Q2FY27 while imports remained at 2.1 MT, so the net importer status reflects modest import dependence even as exports increased.
- p10 [operating_metrics]: Jindal Steel: domestic HRC strengthened into Q2FY27 (Dom MUM up to 59,669 INR/t from 58,627 QoQ) even as downstream TMT softened (Dom MUM TMT 53,594 INR/t), implying realizations favored HRC while rebar demand/timing weakened. At the same time imported coking coal rose materially (PHCC Australia Q2FY26 200 USD/t to Q2FY27 269 USD/t, chart annotated 296), increasing feedstock costs and exerting margin pressure despite stronger HRC pricing. Domestic iron ore eased QoQ (Fines 5,042 INR/t; Lumps 7,138 INR/t), which muted some cost inflation but was insufficient to offset coal-driven cost increases
  - table 'HRC: India domestic and Export FOB' (INR/t): HRC (INR/t) | Q2FY26 | Q1FY27 | Q2FY27 | Abs YoY | Abs QoQ :: Dom Mum | 49,525 | 58,627 | 59,669 | 10,144 | 1,042; Export FOB | 45,734 | 55,213 | 51,542 | 5,808 | -3,671
  - table 'Coking Coal: Premium HCC (CNF Australia origin)' (USD/t): HCC (USD/t) | Q2FY26 | Q1FY27 | Q2FY27 | Abs YoY | Abs QoQ :: PHCC Australia | 200 | 261 | 269 | 69 | 8
- p11 [operating_metrics]: Jindal Steel's H1FY27 volumes show production and demand moving in tandem: crude steel production rose to 4.79 mt (+17% YoY) while sales increased to 4.61 mt (+22% YoY), implying the company translated higher output into market deliveries rather than building inventories. Despite Q1FY27 to Q2FY27 production being flat at 2.40 mt (0% QoQ), sales still rose QoQ (2.23 to 2.38 mt, +6%), suggesting drawdown of prior stocks or improved distribution. The product mix shifted toward flats (share of flats reached 61% in Q2FY27), supporting stronger domestic volumes (Q2FY27 domestic sales 2.19 mt versus 
- p12 [operating_metrics]: Jindal Steel's TMT volumes rose to 6,010 ('000 tonnes) in Q2FY27 while the mix shifted sharply toward retail (65% retail vs 35% project), a change accompanied by a fall in dealer count to 356 — signalling a material channel/mix shift even as absolute volumes increased. The company is simultaneously moving away from infrastructure and distribution weight (infrastructure 35% → 25%, distribution 32% → 27%) toward engineering & packaging (11% → 26%), indicating a pivot to more value‑added end‑use exposure. Together, higher TMT volume with a heavier retail mix and increased share of engineering & p
  - table 'Sector wise Sales distribution' (%): Category | Q2FY26 | Q1FY27 | Q2FY27 :: Infrastructure | 35% | 31% | 25%; Distribution | 32% | 29% | 27%; Engineering & Packaging | 11% | 19% | 26%; Building & Constr | 19% | 18% | 17%; Automotive | 3% | 3% | 4%
  - table 'TMT Sales Distribution, in `000 tonnes' (): Metric | Q2FY26 | Q1FY27 | Q2FY27 :: Total TMT Sales (in `000 tonnes) | 5,003 | 5,888 | 6,010; Project | 51% | 53% | 35%; Retail | 49% | 47% | 65%; Number of dealers | 451 | 528 | 356
- p13 [strategic_overview]: Jindal Steel's project showcase links a geographically diversified portfolio (Gujarat, Maharashtra, Andhra Pradesh, Uttar Pradesh) with a broad sector mix — transport, energy, public buildings and data centers — implying steady, multi-year steel demand across different infrastructure megatrends. The concentration of major projects in Gujarat and Maharashtra together with large transport and power assignments suggests the company can leverage coastal logistics and scale in fabrication to serve high-capacity, long-duration contracts, smoothing cyclical volatility in commodity steel markets. Incl
  - table 'Highlighted Projects' (): Project | Location :: Adani Connex Data Center | Gujarat; Versova Bandra Sea–Link Road | Maharashtra; Amaravati Secretariat | Andhra Pradesh; Project Varsha | Andhra Pradesh; Nuclear Power Plant – Gorakhpur | Uttar Pradesh; High Speed Rail | Gujarat & Maharashtra
- p14 [strategic_overview]: Jindal Steel's JARVIS platform explicitly links employee productivity, business execution and plant performance by using AI agents to both reduce manual effort and standardize decision-making, creating operational leverage without adding headcount. Function-specific agents (Sales, Procurement, HR, Finance, Leadership, Workforce) automate routine tasks and improve decision quality while industrial AI increases plant visibility and material-flow control, implying potential uptime and dispatch improvements. The combined emphasis on employee assistants and plant monitoring suggests the initiative 
  - table 'Employee productivity' (): Item :: More time for higher-value added work; AI assistants reduce manual effort across the shop floor and offices.; Jarvis “Employee Assistant” for all policy queries; AI for “Analytics On Demand” (Dashboard Builder Agent); AI for “Smart Presentation”; People
  - table 'Business execution' (): Item :: Faster, controlled processes; Function-specific agents automate routine work and improve decision quality.; Sales Advisor — Sales Agent; Procurement — One Procurement; HR Advisor — Smart Recruitment; Finance — Agentic Dashboard; Leadership — CEO Intelligent Agent; Workforce Advisor — Dakshata Agent
- p15 [strategic_overview]: Jindal Steel's FY27 digital priorities explicitly link production-side automation (lean planning, sales-order automation, Smart Mines) with logistics and commercial digitisation, implying management expects digital investments to drive higher throughput while compressing logistics and SG&A costs. By combining an Integrated Smart Port, GPS-enabled road & rail logistics and smart logistics planning with One Intelligent Procurement and simplified payroll, the company is positioning to convert volume gains into lower logistics cost and stronger cost control rather than just higher output. At the s
  - table 'Production performance' (): Initiatives / Benefits :: Lean production planning; Sales-order automation; Smart Mines; Higher throughput and improved yield
  - table 'Plant and logistics' (): Initiatives / Benefits :: Integrated Smart Port; Smart logistics planning; GPS-enabled road & rail logistics; Lower logistics cost and better service
- p16 [strategic_overview]: Jindal Steel is linking scale, circularity and workforce safety — the company highlights a recently commissioned 192 km Barbil–Angul slurry pipeline (18 MTPA capacity) alongside a Guinness World Record 1.85 km road built from processed steel slag, signalling that by-product valorisation is being deployed at infrastructure scale. Management pairs these large-asset initiatives with digital safety (Suraksha Kavach smartwatches providing SOS, danger-zone and fall alerts), which suggests operational readiness to protect a larger field workforce as logistics throughput increases. Early clean-energy 
  - table 'Operational highlights' (): Initiative | Detail | Metric :: Logistics Resilience | A landmark in iron ore logistics | Slurry pipeline; recently commissioned 192 km Barbil–Angul slurry pipeline, with a capacity of 18 MTPA.; Circularity at scale | A world record built from steel slag | Guinness World Records holder; A 1.85 km, four-lane road built exclusively with processed steel slag aggregates, built jointly with CSIR–CRRI*.; Proactive safety | Smartwatch for real-time safety | Suraksha Kavach; Continuous health monitoring with SOS, danger-zone and fall alerts.; Clean energy innovation | SmartFlower takes root at Angul | Intelligent solar tracking; 2.5 kWp output with dual-axis tracking and up to 40% higher yield than a comparable fixed-tilt system.
- p17 [operating_metrics]: Jindal Steel's CSR footprint is heavily weighted toward mass-impact basic services: drinking water & sanitation reaches ~1.2 million beneficiaries, substantially larger than the lacs-level outreach for community members ( ~5.5 lacs), rural infrastructure (~2.1 lacs) and health & nutrition (2 lacs+). That scale of basic-service delivery contrasts with much smaller, targeted interventions—students supported (~50k), skill development (500+), artists support (1,000+)—implying the programme prioritises breadth of reach over intensive capacity-building per beneficiary. The gap between mass-beneficia
  - table 'CSR Beneficiaries' (): Value | Beneficiary category :: ~1.2 million | Drinking Water & Sanitation Beneficiaries; ~ 5.5 lacs | No. of Community Members Benefited; ~2.1 lacs | Rural Infrastructure Beneficiaries; 2 lacs+ | Health & Nutrition Beneficiaries; ~50k | Students Supported through Education; 1,000+ | Artists & Community Members Supported; 900+ | Sports Players Served; 500+ | Students Enrolled in Skill Development
- p18 [strategic_overview]: Jindal Steel's external recognition has intensified from primarily national CSR awards (2019–2024) to multiple high-profile, sector-specific and global accolades in 2025–2026, indicating a shift from baseline CSR validation to internationally visible leadership in water stewardship and safety. The clustering of GEEF Global Water Tech awards, CSR Universe recognition and the World Steel Association’s Steelie in 2026 suggests the company’s recent programs (water stewardship, Dakshata safety initiative, stakeholder engagement) are translating into third-party credibility that can reduce operation
  - table 'Awards Timeline' (): Year | Awards :: 2019 | • Golden Peacock CSR Award; 2022 | • Golden Peacock CSR Award
• National CSR Award
• FICCI CSR Award; 2023 | • Best Women Empowerment Initiative
• CSR Journal Excellence Award; 2024 | • CSR Journal Excellence Award
• AIBCF CSR & Sustainability Award
• Global CSR Award
• CSR Times Award; 2025 | • 7th ICC CSR Impact Award
• 12th National CSR Sumit and CSR Times Award
• Bharat CSR & Sustainability Summit & Awards
• BCC&I Social Leadership Award
• Brand Honchos Indian Social Impact Award
• Rotary International (National and Eastern Region) CSR Award
• GEEF Global Water Tech Awards
• CSR Universe Award
• 21st FICCI CSR Award; 2026 YTD | • Bharat CSR & Sustainability  Summit & Awards
• Exce
- p19 [financial_data]: Jindal Steel's Q2FY27 results show higher top-line scale but compressed per-ton economics: gross revenue rose to ₹19,448 cr from Q1's ₹17,834 cr while Adjusted EBITDA per ton declined to ₹10,529 from ₹11,937 in Q1, signalling weaker unit margins despite volume strength. Production and sales remained strong at 2.40 MT and 2.38 MT respectively, supporting the revenue expansion, yet Adjusted EBITDA fell slightly to ₹2,504 cr (Q1: ₹2,667 cr) and PAT weakened to ₹771 cr (Q1: ₹844 cr), implying operating leverage was insufficient to offset margin pressure. On leverage, net debt reduced to ₹14,786 cr
  - table 'Q2FY27 Highlights – Consolidated (select financial & operating metrics)' (): Metric | Value | Previous quarter (Q1FY27) | Year-ago (Q2FY26) :: Gross revenue* | ₹ 19,448 cr | Q1FY27 – ₹ 17,834 cr | Q2FY26 – ₹ 13,505 cr; Adjusted EBITDA# | ₹ 2,504 cr | Q1FY27 – ₹ 2,667 cr | Q2FY26 – ₹ 1,875 cr; Adjusted EBITDA per ton | ₹ 10,529 | Q1FY27 – ₹ 11,937 | Q2FY26 – ₹ 10,010; PAT | ₹ 771 cr | Q1FY27 – ₹ 844 cr | Q2FY26 – ₹ 635 cr; Steel Production | 2.40 MT | Q1FY27 – 2.40 MT | Q2FY26 – 2.00 MT; Steel Sales | 2.38 MT | Q1FY27 – 2.23 MT | Q2FY26 – 1.87 MT; Net Debt | ₹ 14,786 cr | Q1FY27 – ₹ 15,927 cr | Q2FY26 – ₹ 14,156 cr; Net Debt to EBITDA(TTM) | 1.51x | Q1FY27 – 1.71x | Q2FY26 – 1.48x
- p20 [financial_data]: Jindal Steel's top-line expanded materially YoY — Q2FY27 gross revenue 19,448 vs Q2FY26 13,505 (H1FY27 37,282 vs H1FY26 27,841) — yet higher depreciation and finance costs largely offset operating gains, leaving H1 profit before tax down to 2,288 from 3,000. Sequentially, net revenue rose (Q2FY27 16,704 vs Q1FY27 15,501) while adjusted EBITDA and profit before tax declined (EBITDA 2,504 vs 2,667; PBT 1,084 vs 1,205), pointing to near-term margin pressure despite volume/price gains. Adjusted EBITDA improved YoY for both the quarter and half (Q2: 2,504 vs 1,875; H1: 5,171 vs 4,859), indicating o
  - table 'Quarterly and Half Yearly Performance' (INR cr): Particulars | Q2FY27 | Q1FY27 | Q2FY26 | H1FY27 | H1FY26 :: Gross Revenue* | 19,448 | 17,834 | 13,505 | 37,282 | 27,841; Net Revenue | 16,704 | 15,501 | 11,708 | 32,205 | 24,033; Adjusted EBITDA** | 2,504 | 2,667 | 1,875 | 5,171 | 4,859; Depreciation & Amortization | 947 | 926 | 750 | 1,873 | 1,471; Finance Cost (net) | 566 | 548 | 371 | 1,114 | 668; Profit before tax | 1,084 | 1,205 | 982 | 2,288 | 3,000; Profit after tax | 771 | 844 | 635 | 1,614 | 2,131
- p21 [strategic_overview]: Jindal Steel's Q2FY27 throughput and mix drove revenue growth: production volumes were stable sequentially while sales volumes rose QoQ due to inventory liquidation, and a higher share of flats plus lower TMT sales lifted ASPs, together supporting net revenue. However, the benefit from higher ASP and sales was at least partly offset by rising input costs — raw material costs climbed QoQ driven by higher coking coal, and other operating costs rose on higher power, fuel and freight — implying pressure on margins despite broadly steady finance and depreciation. The effective tax rate shift reflec
  - table 'Key factors' (INR Cr): All figures in INR Cr | Key factors :: Volumes | • Production volume was stable sequentially despite monsoon season
• Sales volume increased QoQ, supported by inventory liquidation; Revenue / ASP | • Net revenue increased QoQ, driven by higher sales volume and ASP
• ASP improved on a higher share of flats overall and lower sales of TMT within longs; RM and other operating costs | • Raw material costs increased QoQ on account of higher coking coal cost
• Other operating costs increased QoQ due to higher power & fuel cost and freight cost; Finance/ Depreciation cost | • Finance and depreciation costs are broadly in line with previous quarter; Tax expense | • ETR reflects changes in the profit mix across entities with different tax 
- ... 4 more slides not shown (budget 18 KB); read `stocks/JINDALSTEL/ppt/Q2FY27/PPT_JINDALSTEL_Q2FY27_7f50db146f2964adc3f9e6f1.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

**2026-12-08 (SCTR_0008, Manu)**

Volume, leverage, and profit increases on yoy basis are fine. Angul ramp is driving +27% volumes and deleveraging to the 1.5x target, but EBITDA/t is slipping.

**2026-09-16 (SCTR_0008, Manu)**

Jindal Steel is a capacity story where the plant is arriving faster than the returns. Angul's
new blast furnace, commissioned in 28-30 months, already runs at ~11,000 tpd against 13,000
design, yet Q1 FY27 volume fell 15% QoQ and revenue 8% on a BOF refractory shutdown management
frames as complete and non-recurring; value-added mix still rose to 66% from 61%, EBITDA/ton to
Rs 11,937 and adjusted EBITDA to Rs 2,667 cr, with net debt Rs 15,927 cr and leverage 1.71x
against a sub-1.5x target for Q2 FY27. Forward: FY27 production guided 11.0-11.5 mt off 15.6 mt
installed crude capacity, the 18 mtpa slurry pipeline commissioning for ~Rs 700/ton of savings
from September, plate capacity going 2 to 2.5 mtpa, captive iron ore rising from 16% to ~40% by
FY27-end, hot metal toward 30k t/day by December 2026. Against it, coking coal up $12-15/ton in
Q2 FY27, monsoon softness in TMT and longs with only HRC firm, and pipeline commissioning
already slipped to mid-to-late August. The sharper flag is one management did not raise - PL
Capital marks the Mauritius subsidiary at negative net worth under an auditor going-concern
emphasis, while the call acknowledged no legal, regulatory or governance issue whatsoever. Both
covering brokers are at Buy, PL at Rs 1,298 and Anand Rathi at Rs 1,410 against ~Rs 1,035-1,040
in late July, on 7-7.5x FY28e EV/EBITDA, sharing one worry: the targets need EBITDA/ton to
recover. No company news scored at all in the 90 days to 7 September - zero items - so there is
no independent tape to test management's framing against, which is an absence, not a clean bill.
It trades at 41.9x trailing against a 21.6x median and 19.3x forward, up 8.6% over a year and
10.1% YTD. Add, on the pipeline delivering its Rs 700/ton and Angul holding the ramp; drop it if
Q2 EBITDA/ton prints below Rs 11,937 with coking coal already in the base.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- metal: sector config not ported yet; use the KPI table in `metal_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

