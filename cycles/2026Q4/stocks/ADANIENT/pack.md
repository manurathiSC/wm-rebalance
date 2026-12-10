# ADANIENT: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt (not posted)

**Adani Enterprises Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ADANIENT/`.

- **ai_dc** (SCNM_0027): universe; sub-sector **dc_platforms** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 357,234 cr; rank (trading universe) 25; GICS Trading Companies & Distributors; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 69,420 cr | 2,752 cr | 4.0 | 777 cr | 6.84 | 3.9 | 1.89 | 1,385 cr | -10,262 cr |
| 2023 | 127,540 cr | 6,672 cr | 5.2 | 2,464 cr | 23.18 | 8.9 | 1.61 | 17,626 cr | 2,902 cr |
| 2024 | 96,421 cr | 8,120 cr | 8.4 | 3,240 cr | 30.93 | 9.0 | 1.67 | 10,264 cr | -12,102 cr |
| 2025 | 97,895 cr | 10,411 cr | 10.6 | 7,112 cr | 59.15 | 15.9 | 1.82 | 4,561 cr | -24,610 cr |
| 2026 | 100,469 cr | 8,832 cr | 8.8 | 9,339 cr | 70.95 | 14.2 | 1.32 | 2,357 cr | -31,012 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 5,738 cr; 1y / 3y TTM NI CAGR -29.118 / 33.047; quality comment: valid data
- Net debt Rs 87,057 cr at 31-Mar-26 (total debt 106,622 - cash 19,565, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 25,615 cr at 30-Sep-26; gross debt FY21 16,177, FY22 42,121, FY23 53,200, FY24 65,310, FY25 91,819, FY26 106,622. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.41; P/E 62.3 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 68.7 / 49.2
- Estimates: FY1 revenue growth 48.695; FY1 / FY2 EPS growth 85.743 / 159.095
- Price: close 2,639.10; change 1m / 3m / 6m / 1y 2.3% / -7.8% / -9.8% / 15.7%; distance from 52-week high -18.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 71.97% (-2.88 pp), MF 6.62% (1.22 pp), FII 10.66% (1.89 pp), pledged 0.57%
- Street: 3 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 7.0485, STG 82.2684, LTG 80.0892, value 27.1261, RS 1y 66.0938, momentum 33.5312; bottom-quintile: quality [cutoff: 0.98185, got: 0.6324], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):     net_income_1y_cagr [cutoff: -28.9608, got: -29.1183],   quality_score [cutoff: 0.98185, got: 0.6324], .
Liquidity: avg Rs 481.14 cr/day; % days 96.6102; one-mil % 0.0208; max 0.06.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ADANIENT/quarterly.csv` <- https://www.screener.in/company/ADANIENT/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 7 of 8** Dec 2024: screener 229 vs workbook 61.49; Mar 2025: screener 4015 vs workbook 3844.92; Jun 2025: screener 976 vs workbook 885.23; Sep 2025: screener 3414 vs workbook 3303.71

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 22608.0 | 16.0 | 3766.0 | 17.0 | 583.0 | 2403.0 | 1989.0 | 14.81 |
| Dec 2024 | 22848.0 | -9.0 | 3070.0 | 13.0 | 648.0 | 572.0 | 229.0 | 0.49 |
| Mar 2025 | 26966.0 | -8.0 | 3710.0 | 14.0 | 4582.0 | 5259.0 | 4015.0 | 32.3 |
| Jun 2025 | 21961.0 | -14.0 | 3310.0 | 15.0 | 475.0 | 1466.0 | 976.0 | 7.44 |
| Sep 2025 | 21249.0 | -6.0 | 3307.0 | 16.0 | 4179.0 | 4398.0 | 3414.0 | 27.75 |
| Dec 2025 | 24820.0 | 9.0 | 3642.0 | 15.0 | 6288.0 | 6932.0 | 5727.0 | 47.27 |
| Mar 2026 | 32439.0 | 20.0 | 3731.0 | 12.0 | 748.0 | 729.0 | -167.0 | -0.81 |
| Jun 2026 | 32924.0 | 50.0 | 5019.0 | 15.0 | -2022.0 | -1349.0 | -1462.0 | -8.92 |
| Sep 2026 | 37216.0 | 75.0 | 5509.0 | 15.0 | 807.0 | 2002.0 | 1221.0 | 11.02 |

## 3. Return since the last rebalance

- ai_dc: -11.3% (2026-09-17 -> 2026-12-03); vs benchmark -17.5 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ADANIENT/Q2FY27/`)

Call: 2026-11-03; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88113.pdf

**Summary**

Management framed the half as one of strong operational momentum and validation of its long-term build-out strategy, highlighted by a credit rating upgrade to AA/stable and record half-year EBITDA of INR 11,958 crores. The company said performance reflected improving asset maturity, the ramp-up of newly commissioned solar module capacity, and solid contributions from airports, data centers, renewables and resources. Airports were a major bright spot, with Adani Airport Holdings delivering record first-half EBITDA of INR 3,275 crores despite elevated fuel prices and airspace disturbances, while passenger traffic, revenue and EBITDA rose sharply in the quarter and Navi Mumbai began international operations. Management also pointed to growing non-aero monetization, with nearly 25% of transactions digital. At the same time, it stressed that airport expansion will stay capital intensive through 2029-30, with large projects underway across several cities. In data centers, the company reiterated 120 to 150 MW by FY27 and close to 500 MW thereafter, saying economics remain broadly stable despite capex inflation. Solar, wind and mining businesses were described as fully booked or supported by strong profitability, and management expects continued execution on capacity additions.

**Positives**

- **Credit Upgrade and Earnings Milestone**: Adani Enterprises received a credit rating upgrade to AA/stable, the highest long-term rating in its history, which management linked to disciplined capital allocation and fiscal prudence. The company also reported an all-time high half-year EBITDA of INR 11,958 crores, reinforcing that the business is increasingly realizing value from investments made over recent years as it moves from build-out toward value realization. The results suggest stronger financial credibility and improving profitability momentum across the platform.
- **Broad-Based Portfolio Growth and Asset Maturity**: The company delivered sharp year-over-year growth in consolidated performance, with total income rising 62% to INR 71,569 crores, EBITDA increasing 56% to INR 11,958 crores, and continuing profit before tax growing 45% to INR 3,297 crores. Management attributed this to higher asset maturity, stronger operating fundamentals, and ramp-up of newly commissioned capacities across the portfolio. The performance indicates that multiple businesses are scaling successfully and contributing more meaningfully to earnings.
- **Airport Platform Expansion and Monetization**: The airport business showed strong operational and financial momentum, with H1 EBITDA reaching a record INR 3,275 crores and Q2 traffic reaching 21.3 million passengers. Revenue and EBITDA rose sharply as aero and non-aero streams both expanded, supported by network additions, new routes, and new airlines. Navi Mumbai International Airport began commercial international operations and is already building a meaningful route pipeline, while management expects continued ramp-up toward full capacity over the next few years, supporting further growth in the aviation platform.
- **Data Center Scale-Up with Execution Readiness**: The data center platform is positioned for substantial expansion, with a new 240 MW hyperscale contract lifting cumulative contracted capacity above 1.2 GW and current operational capacity already at 94.6 MW. Management expects the business to scale to 120-150 MW by exit FY27 and then toward nearly 500 MW over the following 12 to 18 months, at which point customer billing is expected to begin on a much larger base. Confidence in execution is supported by the fact that most required land has already been secured or is near completion, and a large portion of capacity is already tied up through implementation stages.
- **Solar and Wind Manufacturing Capacity Buildout**: The new energy manufacturing platform continues to strengthen, with Adani Solar completing its module expansion to 10 GW and remaining on track to add 6 GW of solar cell capacity by year-end. Domestic module sales rose 35% year over year, showing strong local demand absorption, while wind turbine sales increased 25% year over year, confirming improving momentum in the wind business. Management also noted that the solar and wind order books are fully booked, providing strong visibility for near-term utilization and growth.
- **Copper Ramp-Up and Supply Chain Resilience**: The copper business showed clear operational improvement, with sales volume rising to 80.6 KT, utilization increasing to 64%, and revenue and EBITDA both improving materially. Management expects utilization to rise further to 80% to 85% by year-end, which should lift volumes and profitability. Importantly, raw material procurement has remained uninterrupted because long-term contracts cover a substantial portion of requirements, giving the business resilience against market tightness and supporting continued ramp-up.
- **Roads and Mining Contribution Strengthening**: The roads portfolio is increasingly showing up in reported results through both annuity and toll income, indicating the business is moving into a more mature earnings phase. EBITDA improved sequentially in the first half, and traffic-driven toll income is expected to strengthen further as newer assets such as Ganga Expressway ramp up. In mining services, volumes are expected to improve over the remaining quarters, with full-year volumes guided to be at least 10% to 15% above last year, pointing to a favorable second-half outlook.
- **Airport Non-Aero and Ancillary Revenue Growth**: Non-aeronautical revenue is benefiting from a stronger commercial strategy that combines digital engagement, premium retail, lounge expansion, and the early contribution from Navi Mumbai and ground handling. Digital penetration has risen to nearly 25% of non-aero transactions, helping improve average spend per passenger and overall monetization. The addition of newer recurring revenue streams should continue to support growth as the airport platform matures.
- **Long-Duration Project Pipeline Across Infrastructure and Industry**: The company has a substantial pipeline of projects under active development, including airport city-side assets, Phase 2 of Navi Mumbai airport, and large-scale data center and manufacturing projects. Construction planning is already underway for several initiatives, with design work, contractor onboarding, and land readiness in place for key developments. This strong pipeline supports visibility for multi-year growth as projects move from planning to commissioning and eventual monetization.
- **Large-Scale PVC Project Progress**: The Mundra PVC project is a major long-term industrial opportunity, with a 1 MMTPA plant under construction and approximately INR 26,000 crore of capex. About 60% of the project spend and construction work has already been completed, indicating strong execution progress. The project is expected to begin commissioning in the next fiscal year, which should add another meaningful growth platform once stabilization is achieved.

**Negatives**

- **Coal Trading Visibility Remains Weak**: Coal trading remains a key area of uncertainty because management describes it as largely market-driven and explicitly says it is difficult to forecast the outlook amid the coal shortage situation in India. This indicates limited visibility over near-term performance and a dependence on external market conditions rather than controllable demand drivers.

**Plans / guidance**

- Adani New Energy Ecosystem is being developed as an end-to-end integrated platform for manufacturing solar modules and wind equipment, with Adani Solar and Adani Wind positioned among global industry leaders.
- Navi Mumbai International Airport is expected to exit the next financial year at full capacity of 20 million passengers, including 5 million international and 15 million domestic passengers, and to reach a 5 million-per-quarter run rate by Q1 2028, supported by 19 international routes announced in total including one already existing route.
- The data center business is expected to reach 120 to 150 MW of operational capacity by the end of FY27 and nearly 500 MW over the following 12 to 18 months, with billing to customers beginning as the remaining projects come online and capex expected to be funded through a roughly 20/80 to 30/70 equity-debt structure.
- Going forward, toll income should rise as traffic increases and roads reach optimal utilization, particularly across newly commissioned toll roads such as Ganga Expressway, although revenue may remain variable under Ind AS service concession accounting.
- Management will include operational EBITDA disclosure for the roads business in future presentations and will also share the figures on calls.
- Phase 2 of Navi Mumbai airport is underway, with the international consultant already onboarded, design work in progress, a DC contractor being finalized, and actual construction set to start in November.
- Basic engineering work has begun on the balance ingot-wafer capacity, with the remaining capacity expected to be added by 2028 in line with ALMM policy.
- Phase 1 of the city-side development is targeted to go live at Ahmedabad by October 2029 and at Mumbai and Navi Mumbai by March 2030.
- The proposed Jabil partnership is intended to be a new and separate business from AdaniConneX, centered on manufacturing AI racks and related equipment in an Indian facility, and management expects to finalize definitive agreements over the next few months.
- Major aeronautical capex is underway, including a new Terminal 2 at Navi Mumbai, redevelopment of Terminal 1 at MIAL starting from Q1 next year, an integrated terminal at Ahmedabad, minor capacity additions at Terminal 2 in MIAL, additional capacity at Trivandrum, and a new terminal at Jaipur, with these heavy capex items expected to remain work in progress through 2029-30 and Ahmedabad’s terminal planned for completion by October 2030.
- Management expects its data center projects to be completed as planned and as envisaged, indicating confidence in the timing and delivery of the buildout.
- Data center capacity is expected to increase from the current 95 MW to 125-150 MW by FY27 and reach 500 MW over the next 18 months, while the company expects toll project ramp-up to catch up over the next two quarters after being slightly behind plan due to the rainy season and floods in northern India.
- ANIL’s newly commissioned module capacity is expected to support roughly 2 GW of volumes in the next quarter, with that level serving as the going-forward run rate as new capacity comes online.
- As cell capacity is commissioned toward the back end of the financial year, DCR content should rise, boosting rooftop sales, while OCR capacity is expected to be used meaningfully for captive demand over the next two quarters.
- Mining Services and IRM are expected to improve over the remaining two quarters, with Mining Services projected to finish at least 10% to 15% above last year.
- Management reiterated a capex run rate of around INR 35,000 crore to INR 40,000 crore over the next couple of years, with airports, data centers and PVC expected to account for most of the investment.
- Plant utilization in copper is expected to increase from 64% in Q2 to about 80% to 85% by the end of the current financial year, which should increase absolute output and slightly improve operating margins, while the long-term margin expectation remains around 4% to 6%.
- The redevelopment or demolition of Terminal 1 at Mumbai airport is still scheduled to begin in April 2027, and final airline transition talks are expected to be concluded within about a month, with any temporary non-participation by a small number of airlines expected to have almost no effect on total passenger volumes.
- Higher capex per MW is being reflected in pricing for new project sign-ups to protect ROCE, while rates remain broadly stable versus earlier quarters.
- Management has not yet publicly disclosed data center financials, but plans to provide disclosure later in the year, including the managed services and O&M breakup, with most revenue and EBITDA expected to come from a lease-rental structure backed by hyperscaler off-take.

**Delivered this quarter (executed actions)**

- CARE upgraded Adani Enterprises to AA/stable in early October 2026, the highest long-term rating in the company’s credit history, and management linked the upgrade to disciplined capital management and fiscal prudence; half-year EBITDA reached an all-time high of INR 11,958 crores.
- Consolidated total income increased 62% year over year to INR 71,569 crores, EBITDA rose 56% to INR 11,958 crores, and continuing profit before tax grew 45% to INR 3,297 crores; Adani Airport Holdings EBITDA increased 52% year over year to INR 3,275 crores.
- Kutch Copper generated INR 2,033 crores of EBITDA, AdaniConneX signed a new 240 MW hyperscale contract taking cumulative contracted capacity to more than 1.2 GW, and the company handed over 29.2 MW of data center capacity during the quarter to bring operational capacity to 94.6 MW.
- Adani Airport posted its highest ever half-yearly EBITDA of INR 3,275 crores despite elevated fuel prices and airspace disruptions, and Navi Mumbai International Airport began international operations on 15 July 2026.
- Airport operations handled 21.3 million passengers in the quarter, with total income up 20% year over year to INR 3,786 crores and EBITDA up 55% to INR 1,641 crores; aero revenue grew 9%, non-aero revenue rose 57%, and the business added 8 new routes and 4 new airlines.
- Mining Services recorded dispatch volume of 10.7 MMT for the quarter, with revenue of INR 998 crores and EBITDA of INR 407 crores.
- Integrated resource management delivered trading volume of 7.4 MMT, with revenue of INR 7,169 crores and EBITDA of INR 654 crores; copper operations showed ramp-up progress with sales volume of 80.6 KT, capacity utilization of 64%, revenue of INR 14,843 crores, and EBITDA of INR 1,283 crores.
- Adani Solar completed the remaining 4.3 GW module line expansion on August 31, 2026, bringing total module line capacity to 10 GW, and the company remains on schedule to add 6 GW of solar cell lines by year-end.
- Domestic module sales increased 35% year over year to 1,478 MW, fully absorbing export intake, and wind turbine sales rose 25% year over year to 35 sets.
- Navi Mumbai International Airport commenced commercial international operations on July 15, and the company announced 19 new international routes plus one existing route from the airport, including plans by IndiGo, Air India Group and Akasa to expand service.
- Reported results have started to capture both annuity income and ongoing toll income from the roads portfolio; roads business EBITDA increased to INR 354 crores in Q2 from INR 288 crores in Q1, bringing H1 EBITDA to about INR 642 crores.
- Phase 2 of Navi Mumbai airport has begun, with an international consultant onboarded, design work underway, and the DC contractor being finalized ahead of actual work starting in November.
- Ground handling operations at Mumbai, Ahmedabad, and Navi Mumbai through AGH Port generated about INR 339 crores of revenue in H1.
- In solar, 56% of sales were into the rooftop segment, and the company already has 2.2 GW of ingot-wafer capacity with the remaining capacity targeted to come online by 2028.
- For data centers, the company is constructing 1.4 GW of capacity across various stages, with 1.2 GW already tied up and under different levels of implementation and project construction.
- The solar and wind order book is fully booked, while the data center presentation confirms that 1.4 GW is under construction and 1.2 GW is already tied up; the remaining capacity is still open for customers.
- City-side development is underway across five hotel assets, with contracts and hotel management agreements signed for Mumbai, Navi Mumbai, Ahmedabad, Lucknow and Guwahati, and Jaipur expected to start soon.
- The airport business has several major aeronautical capex projects in progress, including a new Terminal 2 at Navi Mumbai, redevelopment of Terminal 1 at MIAL starting from Q1 next year, a new integrated terminal at Ahmedabad, and additional capacity additions at MIAL, Trivandrum and Jaipur, with work expected to continue through 2029-30.
- For the planned data center locations, the company said it has access to the majority of the required land, with parcels already acquired or in an advanced stage of acquisition.
- Non-aeronautical revenue growth was driven by increased digitization through the AdaniOne airport-focused app, premiumization of airport shops and lounges, the initial ramp-up at Navi Mumbai, and newly included ground handling revenue; nearly 25% of non-aero transactions were digital this quarter.
- ... more in `stocks/ADANIENT/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described Q1 FY27 as an inflection point, with the portfolio moving from heavy build-out toward value realization across its core infrastructure businesses. Reported earnings improved sharply, helped by new assets coming onstream, including the copper smelter, while continuing profit before tax stayed positive despite the group’s high capex phase. The company reiterated that it remains in one of its most capital-intensive years, with the FY27/FY28 spending plan unchanged and a Rs 15,000 crore QIP completed without altering the investment roadmap. Airports were presented as a regulated asset base business, with the regulatory base expected to rise from about INR 37,000 crores to close to INR 70,000 crores, even as depreciation will remain heavy in the near term; management said clearer cash-earnings reporting should emerge over the next 12 months. In airports, traffic, tariff gains and non-aero revenue drove strong growth, while Navi Mumbai and the Ganga Expressway are still early in their ramp. Near term, management expects accelerated value creation to become clearer over the next few quarters.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 5.9** (previous 5.9 at 2026-09-07); NA: bos, brs; caps: NNS capped at 3: SEBI enforcement action reported in news — monetary settlements paid by Adani Enterprises and other Adani entities (Sep 22–28, 2026); Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; Composite ceiling: worst dimension NNS=3 capped QS at 5.9 (uncapped would be 6.8); sector label: Diversified infrastructure / industrial conglomerate

**MGS (management narrative): 9** (previous 9)
- CARE upgraded Adani Enterprises to AA/stable (highest in its history), alongside record H1 EBITDA of ₹11,958 crore — evidencing step-up in financial strength and delivery
- AdaniConneX signed a new 240 MW hyperscale deal, taking cumulative contracted DC capacity above 1.2 GW; 94.6 MW already operational and 29.2 MW handed over in the quarter
- Adani Solar completed expansion to 10 GW module capacity with order book fully booked; domestic module sales up 35% YoY and wind turbine sales up 25% YoY
- Airports delivered record H1 EBITDA of ₹3,275 crore; Navi Mumbai International Airport commenced international operations and is expanding routes
- Large-scale PVC project (1 MMTPA) ~60% complete on spend and construction, pointing to another imminent earnings platform

**RSS (risks from the call): 6** (previous 7)
- Management flagged weak visibility in coal trading, calling it largely market-driven and difficult to forecast amid India’s coal shortage — a real, unmitigated uncertainty for that segment
- Airport expansion will remain capital intensive through 2029–30 with multiple large projects underway, implying sustained capex and execution risk
- Data center capex inflation acknowledged; mitigation relies on reflecting higher capex per MW in pricing to protect ROCE (response articulated but still being executed)
- Toll project ramp-up was slightly behind plan due to rains/floods, with catch-up expected over the next two quarters — timing risk acknowledged
- No legal/regulatory or governance issues acknowledged; credit rating upgrade to AA/stable supports overall credit profile despite investment intensity

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for ADANIENT

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for ADANIENT

**NPS (news positives): 9** (previous 9)
- Adani Airport Holdings (AAHL) raised ~$1.03 billion in primary equity from Temasek, BlackRock-managed funds, Alpha Wave Global, and Premji Invest at a pre-money valuation of ~$18 billion; first external equity raise, creating a strong institutional benchmark (Sep 9–10, 2026).
- Additional ~$300 million primary equity from 360 ONE at the same ~$18 billion valuation, taking total AAHL equity raised to about $1.35 billion; proceeds earmarked to modernize airports, develop ‘airport cities,’ and scale capacity from ~96m to 200m passengers annually (Nov 23–25, 2026).
- Strategic raw-material security: Kutch Copper signed a 3-year ~$1 billion deal with Attero for 2,000 MT/month copper anode, complementing an MoU with Codelco, de-risking feedstock for the Mundra smelter and supporting expansion (Nov 24–25, 2026).
- Strong AEL operating print and third-party validation: Q2 FY27 revenue +74% YoY to ₹38,023 crore and EBITDA +62% YoY to ₹6,316 crore; Data Centres tied-up capacity >1.2 GW; Jefferies maintained ‘Buy’ with higher FY27 EBITDA estimates (Oct 29, 2026).

**NNS (news negatives): 3** (previous 3)
- Operational disruptions at Navi Mumbai International Airport (NMIA): cargo clearance delays of several days, IT system mismatches, manpower/equipment shortages; exporters’ logistics costs up ~20%; some international cargo operators suspended services or diverted flights (Nov 30, 2026).
- Escalating dispute over shifting international flights from Mumbai to NMIA: objections from Gulf carriers (threats of diplomatic escalation), IATA/airlines’ resistance, and intervention by Maharashtra leadership opposing a full shift; indicates material operational and stakeholder friction (Nov 11–13, 2026).
- Regulatory/legal setback at airports retail: court rejected Adani’s plea that duty-free sales are exempt from domestic laws amid a nicotine-pouch crackdown, setting a precedent that could affect airport retail operations (Sep 23–25, 2026).
- SEBI settlements: Adani Enterprises and other Adani entities paid monetary amounts to settle disclosure/governance proceedings (e.g., ~₹1.48 crore cumulative; ~₹1.51 crore across five entities) — formal regulatory action reported in news, which triggers the NNS enforcement cap (Sep 22–28, 2026).

## 6. Broker reports (S3 `aiBrokerReport_output/ADANIENT/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-07 [Acquisition and Expansion of Karanja Terminal by Adani Ports; +0.85/-0.05]: Adani Ports and Special Economic Zone (APSEZ), part of the Adani Group, acquired Karanja Terminal in Raigad district for Rs.682.01 crore. The acquisition was approved under the Corporate Insolvency Resolution Process. APSEZ plans to invest over Rs.2,000 crore in the next 10 years to double the terminal's cargo-handling capacity from 5 MMTPA to 10 MMTPA through modernization and expansion. This mov
- 2026-12-07 [Adani Enterprises' Public Bond Issuance and Debt Management; +0.8/-0.05]: Adani Enterprises Ltd announced its fourth public issue of non-convertible debentures (NCDs) targeting Rs.10 billion (₹1,000 crore) with a base size of Rs.5 billion and an option to retain an additional Rs.5 billion through oversubscription. The bonds offer annual coupons ranging from 8.72% to 9.25% for tenors of three and five years, with flexible interest payment options. The NCDs are rated 'AA'
- 2026-12-07 [Adani Group's Major Investment in Data Centre Business in Telangana; +0.9/-0.03]: The Adani Group plans to invest approximately Rs.1 trillion ($10.75 billion) over five years in its data centre business in Telangana through AdaniConneX, a 50:50 joint venture with Sweden's EQT-owned EdgeConneX. The target is to develop around 1.5 gigawatts of installed data centre capacity powered by renewable energy, aligning with the group's commitment to green energy. This investment is part 
- 2026-12-06 [Acquisition and Expansion of Karanja Terminal by APSEZ; +0.85/-0.05]: Adani Ports and Special Economic Zone Limited (APSEZ), a subsidiary of Adani Enterprises Ltd., acquired the 5 million metric tonnes per annum (MMTPA) capacity Karanja Terminal for ₹682.01 crore through a resolution plan approved by the National Company Law Tribunal. APSEZ plans to invest over ₹2,000 crore in the next 10 years to modernize and expand the terminal, aiming to double its capacity to 1
- 2026-12-05 [Supreme Court Upholds Adani's Dharavi Contract; +0.6/-0.1]: The Supreme Court has upheld Adani's contract related to the Dharavi redevelopment project, affirming the company's legal and contractual position in this significant urban development initiative.
- 2026-12-05 [Mumbai Airport Terminal 1 Development Timeline; +0.3/-0.3]: Adani Airports CEO announced that the new Terminal 1 at Mumbai airport will only be fully completed and operational by 2031-32. This indicates a long-term infrastructure development plan under Adani's management of the airport.
- 2026-12-04 [Supreme Court Upholds Adani's Dharavi Redevelopment Project; +0.75/-0.05]: India's Supreme Court has rejected challenges and appeals against Adani Group's award to redevelop the Dharavi slum in Mumbai, one of Asia's largest slums. The court's decision clears legal hurdles, confirming Adani Enterprises Ltd's position as the project developer. This endorsement supports the company's expansion into large-scale urban redevelopment, potentially enhancing its infrastructure po
- 2026-12-04 [Adani Group Targets Broader Investor Base; +0.6/-0.1]: Adani Group is actively seeking to expand its investor base, indicating strategic efforts to diversify funding sources and increase capital inflows. While the headline is brief and lacks detailed specifics, this move suggests a focus on strengthening financial stability and supporting growth initiatives across its subsidiaries, including Adani Enterprises Ltd.
- 2026-12-02 [Stake Reduction by US-based FPI GQG Partners; +0.25/-0.35]: GQG Partners, a US-based foreign institutional investor, reduced its stake in Adani Enterprises Ltd from 3.54% to 3.35% by selling 2,674,700 shares through open market transactions. The divestment was executed by multiple funds managed or advised by GQG Partners, with the Goldman Sachs Trust II - Goldman Sachs GQG Partners International Opportunities Fund and the GQG Partners Emerging Markets Equi
- 2026-12-01 [Adani Group's Involvement in India-UAE Military Drone Export Talks; +0.6/-0.0]: The United Arab Emirates (UAE) is in advanced discussions with Indian companies, including major players like Adani Group, for the purchase of military drones. This initiative is part of the UAE's strategy to diversify its defense suppliers, driven by concerns over US defense supply reliability and the increasing prominence of drone warfare. India's military drone industry is experiencing rapid gr
- 2026-11-30 [Operational Challenges at Navi Mumbai International Airport (NMIA); +0.0/-0.9]: The newly opened Navi Mumbai International Airport (NMIA), an Adani Group asset, is facing significant operational disruptions impacting air cargo shipments. Key issues include delays in flight clearances, mismatches between airport and Customs systems, poor warehouse management, and shortages of manpower and equipment. These problems have led to cargo clearance delays of several days, increased l
- 2026-11-29 [Bond Offering for Funding Diversification; +0.3/-0.1]: Adani Enterprises Ltd, in conjunction with Adani Power Ltd, is reportedly planning to raise up to USD 216.4 million (20 billion) through a public offering of bonds. This strategic move aims to secure additional funding and diversify the companies' existing funding sources. The deal is currently categorized as a rumor, with a potential target date in late 2026.
- 2026-11-28 [Adani Group's Airline Investment Plans; +0.6/-0.1]: Adani Group is actively seeking government approval to invest in the airline sector. This move signifies a potential strategic expansion and diversification into a new industry for the conglomerate.
- 2026-11-27 [Adani Group's Ambitious Capex and Data Center Investments; +0.8/-0.0]: The Adani Group plans significant capital expenditure, targeting approximately $24 billion (or 2.2 trillion rupees) in FY27. A substantial portion of this, up to $10 billion, is earmarked for investment in data centers over the next four years, highlighting a strategic focus on digital infrastructure and future growth areas.
- 2026-11-27 [Adani Group's Diversified Debt and Borrowing Strategy; +0.4/-0.1]: The Adani Group's CFO detailed a comprehensive borrowing strategy aiming for 1.3-1.4 trillion rupees annually in FY27 and FY28. This strategy involves a mix of 80% local rupee debt and 20% global market funding. Adani Power is expected to be a major local rupee debt issuer, while Adani Ports and other group companies plan to tap the public dollar bond market in FY28, with Adani Ports considering l
- 2026-11-27 [Adani Group Seeks Entry into Airline Sector; +0.7/-0.0]: The Adani Group has requested government approval to invest in the airline sector, signaling a potential new business vertical and further diversification of its extensive portfolio as its expansion gathers pace.
- 2026-11-26 [Navi Mumbai Airport Operational Milestone; +0.9/-0.0]: Navi Mumbai International Airport (NMIA), a key infrastructure project, has achieved a significant milestone by handling over 4 million passengers (4,101,409) in less than 11 months since commencing commercial operations. The airport recorded 4.08 million domestic and 12,569 international passengers, along with 31,043 aircraft movements. NMIA is also expanding its cargo network, connecting 24 glob
- 2026-11-26 [Public Bond Offering; +0.7/-0.0]: Adani Enterprises is preparing to launch its fourth public bond offering in early December, aiming to raise between 10 billion to 20 billion rupees ($108.5 million-$217 million). The company is considering maturities of two to five years, with potential for longer-dated bonds. This move follows recent rating upgrades to AA by CARE Ratings and ICRA, indicating improved creditworthiness and market c
- 2026-11-25 [Adani Airport Holdings Capital Raise & Expansion; +0.9/-0.0]: Adani Airport Holdings Ltd (AAHL), a subsidiary of Adani Enterprises Ltd, is raising USD 300.2 million (INR 27.9 billion) through a private placement of shares. 360 ONE Asset is subscribing to new equity shares, joining existing investors like Alpha Wave Global, Premji Invest, Temasek, and BlackRock managed funds, at a pre-money equity valuation of USD 18 billion. This capital injection will fund 
- 2026-11-24 [AECOM Partnership for Infrastructure Expansion; +0.8/-0.0]: Adani Group has appointed AECOM to provide program management services for three major multi-year energy and aviation infrastructure programs, representing a combined capital investment of approximately $15 billion. This partnership will support the development of the 30-gigawatt Khavda Renewable Energy Plant in Gujarat, integrate renewable energy through four transmission and substation projects 
- 2026-11-24 [Copper Sourcing Deal with Attero; +0.8/-0.0]: Adani Group's Kutch Copper facility has signed a three-year, $1 billion deal with Indian recycler Attero to source 2,000 metric tons of copper anode per month. This agreement aims to reduce the smelter's reliance on imports by approximately 5% and supports Adani's goal to double the plant's capacity, making it the world's largest single-location copper smelter. Attero will produce the copper anode
- 2026-11-24 [Tarali Hydropower Project Regulatory Scrutiny; +0.0/-0.8]: Adani Green's 1,500 MW Tarali hydropower project in Maharashtra is facing significant scrutiny and has had its excavation and construction work halted by the Maharashtra Pollution Control Board (MPCB) due to lack of permissions and environmental clearance. The controversy stems from Adani Green's affidavit revising the project cost from Rs 5,675 crore to Rs 56.75 crore, which proportionally reduce
- 2026-11-23 [SEBI Proposes Easing FPI Disclosure Rules Post-Hindenburg Controversy; +0.2/-0.5]: India's market regulator, SEBI, is proposing to scrap the Additional Disclosure Framework (ADF) for Foreign Portfolio Investors (FPIs). This framework was initially introduced in August 2023 following the Hindenburg-Adani controversy, specifically to address concerns regarding the identification of ultimate beneficial owners of FPIs with concentrated holdings in single corporate groups (like Adani
- 2026-11-23 [Adani Airport Holdings Secures $300M Equity, Totaling $1.35B for Expansion; +0.9/-0.0]: Adani Airport Holdings Limited (AAHL), a subsidiary of Adani Enterprises, has successfully raised approximately $300 million in primary equity from 360 ONE Alternates Asset Management, involving the sale of up to a 1.55% stake. This latest funding round brings AAHL's total equity raise to about $1.35 billion, building on an earlier $1 billion investment from a consortium including Alpha Wave Globa
- 2026-11-22 [Adani Defence Missile System Test; +0.9/-0.0]: Adani Defence and Aerospace successfully test-fired four anti-tank guided missiles at the Pokhran Field Firing Range. The demonstration showcased the capabilities of its newly developed Bagheera AT1 vehicle-mounted missile system, including engaging armoured targets day and night, firing two missiles at a single target, and engaging aerial targets at long range. The trials were conducted under a N
- ... 65 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **DC capacity** (ai_dc / dc_platforms): MW operational / under construction / planned; additions vs the stated plan. Source: PPT, concall
- **Contracted / pre-leased capacity** (ai_dc / dc_platforms): MW contracted or leased; named hyperscaler or enterprise customers. Source: PPT, concall, news
- **DC revenue / EBITDA** (ai_dc / dc_platforms): DC segment revenue and EBITDA where disclosed; rent per MW. Source: PPT
- **Capex and funding** (ai_dc / dc_platforms): capex per MW; funding (equity, JV, debt). Source: PPT, concall

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

