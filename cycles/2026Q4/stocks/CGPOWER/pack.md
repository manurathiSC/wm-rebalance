# CGPOWER: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt (not posted)

**CG Power and Industrial Solutions Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/CGPOWER/`.

- **infra** (SCTR_0005): held, start weight 5.65%; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.44%; sub-sector **electrical_infra** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 128,403 cr; rank (trading universe) 81; GICS Electrical Components & Equipment; last results 2026-10-23.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 5,484 cr | 659 cr | 12.0 | 629 cr | 2.93 | 137.0 | 0.37 | 485 cr | 411 cr |
| 2023 | 6,973 cr | 951 cr | 13.6 | 796 cr | 4.93 | 57.0 | 0.01 | 947 cr | 861 cr |
| 2024 | 8,046 cr | 1,055 cr | 13.1 | 871 cr | 5.56 | 36.2 | 0.01 | 397 cr | 163 cr |
| 2025 | 9,909 cr | 1,193 cr | 12.0 | 975 cr | 6.37 | 28.4 | 0.01 | 944 cr | 517 cr |
| 2026 | 12,418 cr | 1,400 cr | 11.3 | 1,204 cr | 7.88 | 20.4 | 0.01 | 702 cr | -75 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,373 cr; 1y / 3y TTM NI CAGR 28.543 / 13.871; quality comment: valid data
- Net cash Rs 3,101 cr at 31-Mar-26 (total debt 119 - cash 3,220, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 3,245 cr at 30-Sep-26; gross debt FY21 1,484, FY22 367, FY23 17, FY24 18, FY25 41, FY26 119. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 16.11; P/E 93.5 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 77.6 / 58.9
- Estimates: FY1 revenue growth 24.854; FY1 / FY2 EPS growth 20.264 / 58.542
- Price: close 815.00; change 1m / 3m / 6m / 1y 1.4% / -8.0% / -10.1% / 21.1%; distance from 52-week high -16.9%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 56.34% (-0.02 pp), MF 9.44% (-0.49 pp), FII 11.08% (-0.88 pp), pledged n/a%
- Street: 18 recommendations, buy ratio 0.777777777777778 (3m ago 0.666666666666667)
- Quant percentiles: quality 62.1145, STG 57.6677, LTG 59.7325, value 2.9326, RS 1y 70.9375, momentum 44.362; bottom-quintile: value [cutoff: 0.49325, got: 0.2784], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):      fwd_pe_1y [cutoff: 74.0258, got: 77.4053], fwd_pe_1y_smart_est [cutoff: 73.0106, got: 77.6258], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 58.8843], pe [cutoff: 92.6869, got: 93.4911],  value_score [cutoff: 0.49325, got: 0.2784], .
Liquidity: avg Rs 250.5088 cr/day; % days 94.9153; one-mil % 0.0399; max 0.1171.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/CGPOWER/quarterly.csv` <- https://www.screener.in/company/CGPOWER/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2413.0 | 21.0 | 295.0 | 12.0 | 29.0 | 294.0 | 220.0 | 1.45 |
| Dec 2024 | 2516.0 | 27.0 | 331.0 | 13.0 | 34.0 | 335.0 | 238.0 | 1.57 |
| Mar 2025 | 2753.0 | 26.0 | 347.0 | 13.0 | 71.0 | 384.0 | 274.0 | 1.78 |
| Jun 2025 | 2878.0 | 29.0 | 381.0 | 13.0 | 28.0 | 364.0 | 267.0 | 1.76 |
| Sep 2025 | 2923.0 | 21.0 | 377.0 | 13.0 | 66.0 | 388.0 | 284.0 | 1.82 |
| Dec 2025 | 3175.0 | 26.0 | 397.0 | 13.0 | 41.0 | 384.0 | 284.0 | 1.81 |
| Mar 2026 | 3442.0 | 25.0 | 466.0 | 14.0 | 79.0 | 492.0 | 363.0 | 2.32 |
| Jun 2026 | 3281.0 | 14.0 | 397.0 | 12.0 | 84.0 | 423.0 | 308.0 | 1.99 |
| Sep 2026 | 3802.0 | 30.0 | 540.0 | 14.0 | 82.0 | 559.0 | 409.0 | 2.62 |

## 3. Return since the last rebalance

- infra: -3.5% (2026-09-16 -> 2026-12-03); vs benchmark -10.2 pp; contribution -0.2 pp; peers (15) 3.1%; sub-sector -3.6 pp; stock-specific -6.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -6.3% (2026-09-17 -> 2026-12-03); vs benchmark -12.5 pp; contribution -0.47 pp; peers (8) -0.4%; sub-sector -6.6 pp; stock-specific -5.9 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/CGPOWER/Q2FY27/`)

Call: 2026-10-29; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87329.pdf

**Summary**

Management struck an upbeat but disciplined tone, highlighting record growth alongside continued investment in capacity and capabilities. Standalone sales rose 32% year over year to INR 3,505 crores, while profit before tax increased 47% to INR 602 crores and the margin expanded 180 basis points to 17.2%, supported by operational excellence and a better mix. Demand visibility also strengthened, with standalone order intake of INR 8,016 crores and an unexecuted order book of INR 21,820 crores, which management said provides multi-quarter visibility. Across businesses, power systems saw strong growth, export inflows rose about 200%, and motor margins improved through pricing discipline and operational efficiency, even as no further price increases are expected near term. At the same time, management acknowledged pressure from talent investments in subsidiaries, and said the railway business will likely stay flat to slightly lower for about a year as it prioritizes capability building. Near term, management expects the backlog and broad-based demand to support execution, while new capacity additions in transformers and switchgear, along with semiconductor and consumer scale-up, continue to be rolled out.

**Positives**

- **Record Operating Performance and Profitability Expansion**: The company delivered a very strong quarter marked by record or near-record revenue momentum, with standalone sales up 32% year over year to INR 3,505 crores and consolidated sales up 30% to INR 3,802 crores. Profitability improved sharply as PBT rose 47% to INR 602 crores on a standalone basis and 44% to INR 559 crores on a consolidated basis, while margins expanded by 180 basis points to 17.2% standalone and improved to 14.7% consolidated. Return on capital employed remained strong at 25% to 27%, underscoring efficient capital deployment and reinforcing the quality of earnings growth.
- **Exceptional Order Momentum and Multi-Quarter Visibility**: Order inflows accelerated meaningfully across the business, with quarterly intake rising about 78% to 90% year over year depending on the reporting basis and reaching INR 8,016 crores standalone and INR 8,485 crores consolidated. The backlog strengthened to INR 21,820 crores standalone and INR 23,646 crores consolidated, representing substantial year-over-year growth and providing multi-quarter revenue visibility. Management also described the order mix as diversified across utilities, domestic customers, exports, AI-related demand and data centers, which supports a more resilient demand profile and a favorable near-term outlook.
- **Power Systems Segment Strength**: Power Systems remained the primary growth engine, delivering 41% year-over-year sales growth to INR 1,769 crores and PBIT of INR 443 crores, with margins expanding to 25% from 20.7% a year earlier. The segment benefited from strong price realization, operating leverage and resilient demand, while order intake surged 137% year over year to INR 6,258 crores and backlog increased to INR 18,964 crores. Management also indicated that margins at this level should be sustainable or improvable through efficiency gains, pointing to continued strength in the segment.
- **Industrial Segment Profit Recovery and Portfolio Upgrade**: The Industrial business showed solid improvement, with sales rising 25% year over year to INR 1,738 crores and PBIT increasing to INR 164 crores, supported by a 60 basis point sequential margin improvement. Motors have already moved into double-digit margins, and management attributed the improvement to operational excellence, portfolio optimization, waste reduction and the CG EDGE initiative rather than pricing alone. The segment is also being upgraded through phased launches of IE3 and IE4 motors, with additional frame launches every 45 days over the next 9 to 12 months, alongside development of permanent magnet motors and IE5-plus motors to expand the offering and support export opportunities.
- **Capacity Expansion Supporting Future Growth**: The company is executing a substantial capacity expansion program across transformers, switchgear and related power equipment, which should support future growth and market share gains. New facilities and approved expansions include the Sehore transformer plant, the Bhopal transformer buildout toward 75,000 MVA, additional capacity at Nashik for OIP bushings, instrument transformers and EHV circuit breakers, and switchgear capacity expansion from 228 to 468 equivalent bays. Management said these investments are designed to support the business plan over the next one to two years and could broadly support about 2x revenue over that period, highlighting meaningful medium-term upside.
- **Transformer Manufacturing Scale-Up and Execution Readiness**: The new Sehore transformer facility was commissioned within 13 months and has already rolled out its first transformer, demonstrating fast execution on a major greenfield project. The plant spans more than 50 acres, is designed for 220 kV to 1,200 kV transformers and has a peak capacity of 35 transformers per month, underscoring a significant increase in manufacturing scale. Management also emphasized that hiring and training were completed well in advance, avoiding labor or skilled-worker issues at commissioning, and said the current order book does not create a bottleneck for ramp-up.
- **Strategic Expansion into Semiconductors and Embedded Engineering**: The company strengthened its technology footprint through Axiro Semiconductor’s acquisition of TOSIL Systems for INR 16.44 crores, bringing semiconductor and embedded engineering capabilities into the group. TOSIL adds expertise in silicon design, verification, physical implementation, embedded software, Linux BSP development and edge AI engineering services for global OEMs. Management framed the deal as a strategic step toward building semiconductor design competence, supporting a broader long-term technology strategy beyond the core power equipment business.
- **Broader Technology and Solutions Expansion**: Management reiterated a strategic push beyond conventional transformers and switchgear into power electronics and a broader holistic solutions offering. This expansion is expected to deepen over the next few quarters and years and may be pursued through both organic development and inorganic opportunities. The company is also addressing product gaps and building new capabilities across industrial and power solutions, which should enlarge the addressable market and enhance long-term growth prospects.

**Negatives**

- **Railway Segment Weakness and Delayed Improvement**: The railway business is expected to remain flat or even decline slightly for about a year, reflecting a deliberate shift away from near-term growth in favor of bottom-line protection, technology upgrades, and capability building. Management is essentially accepting subdued performance in the segment while it works on market-required upgrades, which means limited operational improvement and weak top-line momentum in the near term. This creates a clear negative outlook for the railway business despite the broader effort to strengthen its long-term competitiveness.
- **Certification Delay Risk for Kavach Orders**: There is a timing risk around Kavach approvals, and any delay could cause some orders to lapse by the next quarter-end. Although management expects those orders to be retendered rather than permanently lost, the immediate implication is a risk of deferred execution and near-term order softness if approvals do not arrive on schedule. The issue is therefore not a demand collapse, but a real short-term disruption risk tied to certification timing.

**Plans / guidance**

- Management plans to invest INR300 crores in the S1 unit at Ambad, Nashik to expand OIP bushings and instrument transformer capacity up to 800 kV by 4,236 equivalent units per year, increasing total S1 capacity to 11,436 equivalent units per year, with manufacturing, assembly, testing, and related infrastructure upgrades and production tentatively expected within 30 to 36 months.
- The Board approved an additional INR15.31 crores for the S3 Unit 2 facility in Nashik to add 3,600 EHV circuit breaker units of annual capacity, lifting total capacity there to 10,800 units per annum, with completion expected within 6 to 9 months.
- The GIS brownfield project at Vilholi, Nashik was increased from INR35.17 crores to INR44.62 crores, an incremental INR9.45 crores, primarily to fund an 800 kV high-voltage testing system with contingency capability for 245 kV and 400 kV gas-insulated switchgear testing, and roughly 90% of the project assets are expected to be transferred to the future greenfield facility after full commissioning.
- Greenfield switchgear investments are expected to expand annual capacity from 228 equivalent bays to 468 equivalent bays as the project matures.
- Management plans to add 10,000 MVA of capacity at the existing T3 power transformer site under the CG EDGE lean manufacturing initiative, taking total T3 capacity to 75,000 MVA, with a net project investment of INR68 crores and expected completion in 12 to 15 months.
- Management expects the expansion program to materially boost plant capacity, support rising market demand, strengthen the division’s competitive position, and, including the planned greenfield facility, eventually raise total power transformer capacity to around 120,000 MVA, with the Bhopal facility moving from 65,000 MVA to 75,000 MVA.
- The company said recent capacity additions in transformers and switchgear are intended to support the business plan over the next one to two years and sustain high double-digit growth, though it did not provide formal forward-looking revenue guidance.
- Management plans to maintain strong order momentum by leveraging a diversified pipeline across domestic and export demand, while acknowledging that external global conditions could affect outcomes.
- In the Industrial segment, Kavach execution has not yet begun because final approval is still pending, but management expects approval this quarter so that production, installation, and commissioning can start soon thereafter; if approval slips, some orders may lapse next quarter-end but are expected to be retendered rather than permanently lost.
- Core business capex is expected to remain elevated at about INR1,000 crores this year after roughly INR550–600 crores spent in the first half and another INR300–400 crores planned for the next six months, with next year’s spend guided at INR700–800 crores, excluding OSAT capex.
- Management expects the railway business to remain flat or decline slightly for about a year as it prioritizes bottom-line protection, technology upgradation, and capability building over top-line growth.
- The company is upgrading the motors portfolio over the next 9 to 12 months through phased launches, starting with the 280 frame on 3 August and introducing additional frames every 45 days, while also developing permanent magnet motors and IE5-plus motors to broaden the offering, open export markets, and reinforce technology leadership.
- Qualification efforts for U.S. utilities are progressing in parallel, but management emphasized that the process is lengthy and customer-by-customer, and that the American business is not dependent solely on this route.
- CG Semi’s G2 facility is progressing, with qualification targeted to begin in mid-next year and commercial production expected only after a 2 to 3 quarter qualification cycle, implying first output toward late 2028 or 2029.
- Management said the company is expanding its power-side portfolio into power electronics and a broader holistic solutions offering beyond transformers and switchgear over the next few quarters and years, and that this expansion strategy could be pursued through either organic initiatives or inorganic acquisitions.
- The company said it can offer priority delivery when customer requirements are shared, and that a 765 kV transformer would typically require 18 to 24 months for delivery.

**Delivered this quarter (executed actions)**

- CG Power delivered a record quarter with standalone sales of INR 3,505 crores, up 32% year over year; profit before tax rose 47% to INR 602 crores; and PBT margin expanded to 17.2% from 15.4%, while order intake increased 90% year over year to INR 8,016 crores and the unexecuted order backlog rose to INR 21,820 crores, up 61% year over year.
- At the consolidated level, sales increased 30% year over year to INR 3,802 crores and profit before tax rose 44% to INR 559 crores, lifting PBT margin to 14.7% from 13.3%, while return on capital employed was 25%, order intake grew 78% year over year to INR 8,485 crores, and backlog expanded 58% year over year to INR 23,646 crores.
- The Industrial segment generated sales of INR 1,738 crores, up 25% year over year, with PBIT rising to INR 164 crores or 9.4% of sales and improving 60 basis points sequentially, while order intake reached INR 1,758 crores, up 12% year over year, and backlog stood at INR 2,856 crores.
- The Power Systems segment posted sales of INR 1,769 crores, up 41% year over year, with PBIT increasing to INR 443 crores and margin expanding to 25% from 20.7% a year earlier, supported by a 430 basis point margin improvement, while order intake surged 137% year over year to INR 6,258 crores and backlog reached INR 18,964 crores, up 81%.
- The company rolled out the first transformer from its new Sehore facility in Madhya Pradesh, which was commissioned in 13 months, spans over 50 acres, is designed for 220 kV to 1,200 kV power transformers, and has a peak capacity of 35 transformers per month.
- Management said the Madhya Pradesh transformer plant reached peak output capacity, with the 35-unit monthly figure representing an average across the 220 kV to 1,200 kV product mix and roughly 70,000 MVA of output direction, and noted that staffing was arranged well in advance so the plant had no labor or skilled-worker issues at commissioning after 6 to 12 months of on-the-job training at the existing facility.
- The existing Bhopal transformer plant has about 65,000 MVA of capacity, the new MP plant is expected to add a little over 10,000 MVA, distribution transformer capacity is around 12,000 MVA, and the company said the long-term transformer capacity base could ultimately reach about 120,000 MVA.
- Board approval was received for the T3 capacity enhancement, adding 10,000 MVA and taking total installed capacity to 75,000 MVA, with an estimated net project investment of INR 68 crores and a completion timeline of 12 to 15 months.
- Axiro Semiconductor acquired 100% of TOSIL Systems Private Limited for INR 16.44 crores on 20 August, making TOSIL a wholly owned subsidiary and adding semiconductor and embedded engineering capabilities including silicon design, verification, physical implementation, embedded software, Linux BSP development, and edge AI engineering services.
- The company also completed a strategic semiconductor investment program in which CG has invested about INR 1,000 crores so far, total project spending is roughly INR 2,000 crores including nearly INR 1,000 crores of central government capital support, and management said there has been no delay in either spending or receiving government money.
- Government capital support for the semiconductor project is being netted against assets on the balance sheet and reported as net numbers.
- Export order inflows in Power Systems increased about 200% year over year during the quarter, and order booking increased by about 200%, reflecting a sharp pickup in demand; management said the order mix was broad-based across utilities, AI-related demand, data centers, and domestic and export markets, but did not disclose the export share of backlog or intake.
- The company said some orders were larger in size but not material enough to warrant stock exchange disclosure.
- Motor prices were increased by more than 30% over the last 12 months to offset commodity inflation, while margin improvement in the motors business has been driven primarily by CG EDGE-led operational excellence, portfolio optimization, and waste reduction rather than pricing alone.
- Industrial margins are improving steadily by about 50 to 60 basis points sequentially each quarter, and the motors business has already reached double-digit margins.
- Management said Power Systems margins have reached 25% and that the business can maintain or modestly improve profitability through continued efficiency gains rather than pricing alone.
- The industrial motor portfolio upgrade has begun with IE3 and IE4 launches starting from the 280 frame on August 3, and additional frames are being rolled out every 45 days over the next 9 to 12 months.
- The company appointed a new Chief Technology Officer to strengthen technology leadership and support innovation capabilities.
- The GIS brownfield project will primarily add an 800 kV high-voltage testing system, with contingency included to support testing of 245 kV and 400 kV gas-insulated switchgears.
- Management said the ramp-up plan for the new facility is not facing any bottleneck from the current order book, and short-circuit testing approvals are being handled case by case depending on customer and country requirements.

**Previous quarter (Q1FY27) summary, for comparison**

Management described a record quarter marked by strong growth, expanding backlog, and continued investment across the portfolio. Standalone revenue rose 16% year over year to INR3,061 crore, PAT increased to INR364 crore, and the order book climbed 45% to INR17,333 crore, giving the company multi-quarter visibility. Tone on the call was constructive, with emphasis on execution, capacity expansion, and broadening customer reach across industrial, power, and export markets. Power Systems remained resilient despite industry additions, with no meaningful pricing stress and margins around 23%, while motors delivered high-teens growth and further price increases to offset commodity inflation. At the same time, management acknowledged pressure from one-offs in Industrial, including a Railway provision and ramp-up delays, and said semiconductor losses will persist during the Sanand OSAT ramp as costs rise and earnings are reinvested. Near term, the company expects approvals for the railway solution in roughly 4 to 6 weeks, rapid production readiness thereafter, and continued benefit from new transformer and switchgear capacity as delivery constraints ease.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Capital goods / electrical equipment

**MGS (management narrative): 8** (previous 9)
- Record execution delivered: standalone sales up 32% YoY to INR 3,505 crores; PBT up 47% to INR 602 crores; margin expanded 180 bps to 17.2%
- Order intake surged ~90% YoY to INR 8,016 crores with an unexecuted order book of INR 21,820 crores, providing multi-quarter visibility
- Power Systems momentum: order intake up 137% YoY to INR 6,258 crores; backlog INR 18,964 crores; PBIT margin expanded to 25% and described as sustainable
- Sehore transformer plant commissioned in 13 months and already rolled out first transformer; peak capacity 35 units/month with no ramp-up bottleneck from orders
- Capacity scale-up underway (e.g., T3 +10,000 MVA to 75,000 MVA; switchgear capacity to 468 equivalent bays) with management stating additions can support roughly 2x revenue over 1–2 years

**RSS (risks from the call): 8** (previous 7)
- Railway business expected to be flat to slightly down for ~1 year as management prioritizes bottom-line protection and capability upgrades — a contained segment risk
- Kavach certification timing risk: some orders could lapse next quarter-end if approvals slip, though management expects retendering rather than permanent loss
- No legal, regulatory, or governance issues acknowledged; semiconductor project funding and government support reported as on track with no delays
- Broad, diversified order mix and large backlog cited as providing ongoing execution support, mitigating near-term softness in the railway segment

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers rate Buy with explicit upside: Motilal Oswal TP INR1,140 (+40% vs CMP 815) and YES Securities TP INR985 (+21.1% vs CMP 813)
- Named, specific catalysts: conversion of a materially larger order book (INR236b; Power Systems INR190b, +81% YoY) and strong 2QFY27 inflows (INR84.9b) driving near-term revenue
- Capacity-ramp triggers with dated/verified milestones: Sehore facility commenced Sep’26; Bhopal transformer capacity add (+10,000 MVA; INR680m) and a roadmap toward 120,000 MVA installed transformer capacity
- Export traction as a concrete catalyst: single largest US order of INR9bn and ~200% sequential increase in export inflows; certifications/FTAs called out as enablers
- Semiconductor/OSAT optionality with a real timeline: G2 qualification and targeted commercial production mid-to-end CY27
- Estimates and framework upgrades signal conviction: MOFSL raises FY27–29 estimates by 5%/9%/10% with SoTP-based TP; YES Sec initiation at 60x Sep-28E EPS with PS-led mix-driven margin expansion

**BRS (brokers' risks): 8** (previous 7)
- Execution risk on large capacity additions and timely commissioning/order conversion flagged as central—brokers note the investment case weakens if milestones slip
- Near-term cash-flow strain: high capex leads to negative FCF and working-capital stretch until ramps materialize (YES Sec)
- Semiconductor/OSAT is nascent with lengthy customer qualification cycles; delays could weigh on consolidated profitability and push out the CY27 ramp
- Competitive/pricing risks in Industrial: aggressive LT motors pricing and tender-based Rail margins; inability to pass through input inflation could compress margins
- Macro exposure: slowdown in T&D capex would directly impact order inflows and the PS-led earnings path
- Broker sentiment aligned on Buy with no governance/regulatory flags—risks are operational/manageable rather than structural or credibility-related

**NPS (news positives): 8** (previous 9)
- Unit Secures Significant Kavach Order: CG Power’s unit won a quantified Rs 4.33 billion order from Chittaranjan Locomotive Works for ‘Kavach’ (anti-collision system), a clear, company-specific commercial win (2026-10-26).
- Power Transformer Facility Capacity Enhancement: approval to add 10,000 MVA capacity with Rs 680 million capex, targeted completion in 12–15 months, signaling growth investment (2026-10-23).
- Ambad S1 Unit Expansion Project: Rs 3 billion capex approved, indicating expansion of manufacturing footprint (2026-10-23).
- GIS Brownfield Project Capex Enhancement: increased investment to Rs 446.2 million at Vilholi, reinforcing ongoing capacity upgrades (2026-10-23).
- Strategic Investment by Axiro Semiconductor in Thinsic: company-specific move to strengthen semiconductor capabilities (2026-10-29).
- September quarter PAT reported at Rs 4.12 billion, adding supportive context to positive coverage (2026-10-23).

**NNS (news negatives): 4** (previous 8)
- MPCB issued a formal directive to close all manufacturing operations at the Chhatrapati Sambhajinagar plant due to alleged air and water law violations, indicating a regulatory action affecting operations (2026-11-05).
- Management indicated the financial impact cannot be determined at this point, elevating uncertainty around the operational disruption (2026-11-05).
- The news flow records an immediate market reaction with shares down about 4–4.3%, underscoring materiality (2026-11-05).
- A second report the same day reiterates the regulatory closure order and compliance issues; while duplicative in event terms, it confirms the severity and company-specific nature of the action (2026-11-05).

## 6. Broker reports (S3 `aiBrokerReport_output/CGPOWER/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal Financial Services, 2026-10-25** (Q2FY27): Buy; TP 1140 (previous 1020); CMP 815  [`Main_CGPOWER_Q2FY27_1c5d7044912b708ee7546870.json`]

Thesis: CG Power's outperformance is driven by a broad-based surge in order inflows and execution in its power systems business, a materially larger closing order book that underpins near-term revenue visibility, and improving margins in industrial systems supported by price increases and operating leverage. The firm is expanding manufacturing capacity across transformers, switchgear and circuit breakers and is investing in its semiconductor/OSAT businesses with a phased scale-up plan tied to G2 commissioning and customer qualification. Analysts have raised estimates to bake in higher power-systems growth while moderating industrial margin assumptions and derive a revised SoTP-based two-year forward TP of INR1,140. The call is therefore predicated on sustained order conversion, timely capacity commissioning and semiconductor qualification; any slippage in these execution points would undermine the earnings and valuation trajectory.

Catalysts: Conversion of a materially larger order book into revenue through steady execution; Commissioning and ramp-up of new facilities (eg: Sehore/Bhopal capacity additions); Successful G2 semiconductor unit qualification and commercial production; Sustained export traction and customer qualification in international utilities; Price realisation and margin retention from product mix optimisation

Risks: Slowdown in T&D capex; Increase in commodity input prices; Weak motor demand impacting industrial systems; Limited OSAT/semiconductor experience and lengthy qualification cycles; Delays or cost overruns in capacity expansion projects

**YES Securities, 2026-10-24** (Q2FY27): Buy; TP 985 (previous None); CMP 813  [`Main_CGPOWER_Q2FY27_3ca37bb0d923fd38e99b19ae.json`]

Thesis: We initiate coverage with a BUY and a target price of INR985 versus a CMP of Rs813, arguing that CG Power is positioned to monetise the T&D supercycle and export opportunities. The thesis rests on capacity additions—including ramping transformer capacity towards an installed base of 120,000 MVA—and large pipeline opportunities such as the draft NEP/GEC-III investment potential and BESS spending cited in the report. The company also has tangible early wins, including a single largest US order of INR9bn and a sizeable order book, which support near-term revenue visibility while Power Systems (PS) is expected to drive margin expansion. The call is therefore a play on execution (capacity commissioning, export conversion and maintaining pricing) translating the backlog and investments into sustainable cash flows and higher profitability.

Catalysts: T&D supercycle and government-linked programmes (draft NEP / GEC-III) expanding opportunity pool; Capacity additions and commissioning toward 120,000 MVA installed transformer capacity; Large export wins including the INR9bn US order and management focus on exports; Price realisation in Power Systems and motors that supports margin expansion; Commercial ramp-up of OSAT/semiconductor operations (targeted commercial production mid-to-end CY27); Order inflow momentum and a larger opening order book (reported order book figure cited in results); Certifications and FTAs enabling access to export markets

Risks: Aggressive pricing competition in LT motors weighing on margins; Margin pressure in Railways due to tender-based contracts and stiff competition; Inability to pass on input inflation to customers, compressing margins; Execution risk on greenfield and brownfield capacity additions and commissioning delays; Semiconductor/OSAT business is nascent and may not contribute near-term; High capex leading to negative FCF in the short term and working-capital strain; Dependence on export certifications (e.g., American Association for Railroads) for international expansion; If order inflows slow or prices normalise, operating leverage and forecasted margins may not materialise

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Buy TP 1000

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-05 [Manufacturing Unit Closure due to Environmental Violations; +0.0/-0.95]: CG Power and Industrial Solutions Ltd received a directive from the Maharashtra Pollution Control Board (MPCB) to close down all manufacturing operations at its plant in Chhatrapati Sambhajinagar. This action was taken due to alleged violations of India's clean air and water laws. Following this news, the company's shares experienced a decline of approximately 4-4.3%. The company has stated that t
- 2026-10-29 [Strategic Investment by Axiro Semiconductor; +0.8/-0.1]: CG Power and Industrial Solutions Ltd's unit, Axiro Semiconductor, has made a strategic investment in Thinsic. This move indicates an expansion or strengthening of CG Power's presence and capabilities within the semiconductor sector, potentially through technology acquisition or market development.
- 2026-10-26 [Unit Secures Significant Kavach Order; +0.9/-0.0]: CG Power and Industrial Solutions' unit has received a substantial order worth approximately 4.33 billion rupees. This order is specifically for 'Kavach' and was awarded by Chittaranjan Locomotive Works.
- 2026-10-23 [Power Transformer Facility Capacity Enhancement; +0.95/-0.0]: CG Power and Industrial Solutions Ltd. has approved a significant capacity enhancement of its power transformer facility by 10,000 MVA. This expansion project is estimated to cost 680 million rupees and is expected to be completed within 12 to 15 months.
- 2026-10-23 [September Quarter Consolidated Net Profit; +0.7/-0.0]: CG Power and Industrial Solutions Ltd. reported a consolidated net profit after tax (PAT) of 4.12 billion rupees for the September quarter.
- 2026-10-23 [GIS Brownfield Project Capex Enhancement; +0.85/-0.0]: CG Power and Industrial Solutions Ltd. has approved an increase in the capital expenditure (CAPEX) for its GIS Brownfield project located at Vilholi, raising the investment to 446.2 million rupees.
- 2026-10-23 [Ambad S1 Unit Expansion Project Investment; +0.9/-0.0]: CG Power and Industrial Solutions Ltd. is undertaking an expansion project for its S1 Unit in Ambad, which entails a substantial investment of 3 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / heavy_electrical): YoY growth; large orders; export share. Source: PPT, concall
- **Order book and book-to-bill** (infra / heavy_electrical): order book / TTM revenue; growth. Source: PPT
- **Revenue execution** (infra / heavy_electrical): revenue growth vs the order book and guidance. Source: quarterly_pnl, PPT
- **EBITDA margin** (infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. Source: quarterly_pnl
- **Capacity expansion** (infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). Source: PPT, concall
- **Working capital** (infra / heavy_electrical): net working capital days; advances. Source: annual/half-year balance sheet
- **DC orders** (ai_dc / electrical_infra): DC share of order inflow or named DC orders. Source: concall, PPT
- **Order inflow and book** (ai_dc / electrical_infra): total; YoY. Source: PPT
- **EBITDA margin** (ai_dc / electrical_infra): vs guidance. Source: quarterly_pnl
- **Capacity** (ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

