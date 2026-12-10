# NATIONALUM: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**National Aluminium Co Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NATIONALUM/`.

- **metal** (SCTR_0008): held, start weight 6.33%; sub-sector **Aluminium** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 57,532 cr; rank (trading universe) 196; GICS Aluminum; last results 2026-11-02.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 14,181 cr | 3,680 cr | 26.0 | 2,951 cr | 17.07 | 25.4 | 0.01 | 3,958 cr | 2,675 cr |
| 2023 | 14,255 cr | 1,740 cr | 12.2 | 1,435 cr | 8.29 | 11.2 | 0.01 | 908 cr | -626 cr |
| 2024 | 13,149 cr | 2,562 cr | 19.5 | 1,988 cr | 9.16 | 14.5 | 0.01 | 2,727 cr | 1,071 cr |
| 2025 | 16,788 cr | 6,845 cr | 40.8 | 5,268 cr | 28.85 | 32.7 | 0.02 | 5,806 cr | 4,605 cr |
| 2026 | 17,843 cr | 7,216 cr | 40.4 | 5,797 cr | 31.61 | 29.4 | 0.01 | 6,438 cr | 4,400 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 7,156 cr; 1y / 3y TTM NI CAGR 17.059 / 77.831; quality comment: valid data
- Net cash Rs 8,543 cr at 31-Mar-26 (total debt 202 - cash 8,745, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 12,369 cr at 30-Sep-26; gross debt FY21 102, FY22 77, FY23 105, FY24 96, FY25 311, FY26 202. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.66; P/E 8.0 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 8.0 / 8.0
- Estimates: FY1 revenue growth 18.380; FY1 / FY2 EPS growth 0.589 / 1.037
- Price: close 313.25; change 1m / 3m / 6m / 1y -0.4% / -15.8% / -28.3% / 20.5%; distance from 52-week high -29.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.28% (0.00 pp), MF 6.64% (-0.04 pp), FII 21.97% (-0.02 pp), pledged n/a%
- Street: 14 recommendations, buy ratio 0.642857142857143 (3m ago 0.642857142857143)
- Quant percentiles: quality 88.8399, STG 62.9393, LTG 77.7117, value 89.8827, RS 1y 70.1562, momentum 20.3264; bottom-quintile: momentum [cutoff: 0.70165, got: 0.6467], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

Fail comment:     . All checks failing (incl. soft):     fy2_eps_growth_smart_est [cutoff: 2.37227, got: 1.03657],   change_6m [cutoff: -0.21094, got: -0.283], in_psu, momentum_score [cutoff: 0.70165, got: 0.6467], .
Liquidity: avg Rs 189.531 cr/day; % days 98.3051; one-mil % 0.0528; max 0.1489.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NATIONALUM/quarterly.csv` <- https://www.screener.in/company/NATIONALUM/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 4001.0 | 31.0 | 1533.0 | 38.0 | 72.0 | 1420.0 | 1046.0 | 5.7 |
| Dec 2024 | 4662.0 | 39.0 | 2311.0 | 50.0 | 99.0 | 2105.0 | 1566.0 | 8.53 |
| Mar 2025 | 5268.0 | 47.0 | 2743.0 | 52.0 | 126.0 | 2748.0 | 2067.0 | 11.26 |
| Jun 2025 | 3807.0 | 33.0 | 1478.0 | 39.0 | 124.0 | 1415.0 | 1049.0 | 5.71 |
| Sep 2025 | 4292.0 | 7.0 | 1923.0 | 45.0 | 151.0 | 1892.0 | 1430.0 | 7.79 |
| Dec 2025 | 4731.0 | 1.0 | 2173.0 | 46.0 | 194.0 | 2126.0 | 1595.0 | 8.69 |
| Mar 2026 | 5013.0 | -5.0 | 2349.0 | 47.0 | 202.0 | 2316.0 | 1722.0 | 9.38 |
| Jun 2026 | 5302.0 | 39.0 | 2708.0 | 51.0 | 174.0 | 2690.0 | 2003.0 | 10.91 |
| Sep 2026 | 5419.0 | 26.0 | 2411.0 | 44.0 | 248.0 | 2471.0 | 1835.0 | 9.99 |

## 3. Return since the last rebalance

- metal: -15.4% (2026-09-16 -> 2026-12-03); vs benchmark -8.2 pp; contribution -0.97 pp; peers (1) -6.4%; sub-sector 0.9 pp; stock-specific -9.0 pp  [source: metal_tracker\rebalance_2026Q4\data\returns_SCTR_0008.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NATIONALUM/Q2FY27/`)

Call: 2026-11-09; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89194.pdf

**Summary**

NALCO said it delivered its strongest half-year performance ever while continuing to invest in the next phase of growth. Q2 net profit rose 28% year on year to INR1,835 crore, and H1 revenue, EBITDA, PBT and PAT all reached record levels, with H1 net profit up 54% year on year to INR3,837 crore. Management’s tone was constructive but practical: it highlighted progress on the 5th Stream refinery, now in the final stage of mechanical completion with startup trials expected in late December or early January, while also noting that Pottangi mine access remains delayed by local resistance and could take two to three months to resolve. Operationally, improved Utkal coal output is helping reduce reliance on e-auction coal and normalize power costs, even as H1 power, fuel and other input costs were pressured by coal shortages, moisture and higher prices for caustic soda and coke. Looking ahead, management expects these cost pressures to ease in H2, alumina realizations to improve to around INR35,000, margins to stay broadly near Q2 levels, and capex to exceed INR1,800 crore for the full year, with about INR12,000 crore in cash expected at year-end.

**Positives**

- **Record Half-Year Financial Performance**: NALCO delivered its best-ever half-yearly performance since inception, with record revenue, EBITDA, PBT and PAT in H1 FY27. H1 revenue reached INR11,143 crore, EBITDA INR5,539 crore, PBT INR5,160 crore and PAT INR3,837 crore, while net profit rose 54% year on year. Q2 also remained strong, with net profit up 28% year on year to INR1,835 crore, underscoring broad-based operating and earnings momentum.
- **Near-Term Refinery and Mining Expansion On Track**: The company’s key growth projects are progressing positively, supporting future capacity and supply security. The 5th Stream refinery is in an advanced stage of mechanical completion, with most packages completed, no-load trials underway, and integrated trials and production targeted for late December or early January. Utkal coal output is tracking toward 4.8 million tons for the year, and the company expects environmental clearance to support that target, while the brownfield smelter expansion at Angul remains close to the previously communicated schedule with only a limited delay.
- **Strategic Power and Cost-Saving Initiatives**: NALCO is advancing structural measures to improve long-term cost competitiveness. The planned 50:50 power plant joint venture with Neyveli Lignite Corporation has already secured key approvals and is designed to source coal from nearby mines at production cost, improving supply security and reducing power costs. Management also expects second-half cost relief from better techno-economic performance, lower caustic soda and coke consumption, improved slag-pond recovery after the rainy season, and other corrective actions already taken.
- **Improving Alumina Pricing and Margin Outlook**: Alumina realizations strengthened through the first half and are expected to improve further in the second half, with H2 average realization guided around INR35,000 per tonne versus H1’s INR33,200. Management sees support from tighter global supply, refinery disruptions in key markets, and improving demand as more smelters start up in the Middle East and Indonesia. Second-half margins are expected to remain stable at Q2 levels, helped by the new refinery ramp-up, techno-economic benefits, and the non-recurrence of the first-half royalty impact, creating a constructive near-term earnings backdrop.
- **Operational Recovery in Shipping and Dispatches**: Alumina logistics are improving after temporary disruption, with vessel availability recovering from the October setback. Management said six vessels are planned for November, with two already loaded and three paid for, and expects dispatches to normalize to around four vessels per month going forward. This recovery should support smoother sales execution and help realization trends remain constructive.
- **Strengthened Balance Sheet and Other Income**: The company’s cash generation remains strong, with management expecting to close the fiscal year with a cash balance of about INR12,000 crores. Other income also improved materially, supported by higher interest income from a larger fund base, better deposit rates after empaneling more banks, and contribution from wind power income. These trends indicate strong liquidity and better returns on surplus funds.
- **Long-Term Resource Visibility and Mine Renewal Support**: NALCO has strong visibility on captive mineral resources and mine continuity. Management reaffirmed a reserve base of about 250 million tonnes across South Block, Central Block and Pottangi, supporting roughly 15 years of mine life. The Panchpatmali lease renewal is expected to be automatic for the public sector company, and the renewal process has already begun with consultant appointment and due diligence, supporting long-term operating continuity.
- **Medium-Term Operating Efficiency and Revenue Support**: The company expects efficiency gains from the new refinery and better ore economics to support margins over the medium term. The modern refinery should improve process efficiency and reduce caustic conversion at older plants, while better-quality Pottangi ore is expected to lower silica-related consumption and improve refinery performance once logistics normalize. Management also expects alumina and aluminium prices to trend higher over the next few years, which should help preserve margins until the new smelter is commissioned.

**Negatives**

- **Pottangi Project Delays and Execution Bottlenecks**: The Pottangi mine and associated bauxite conveyor remain materially delayed by land acquisition, public hearing, tree-clearing, and access-road issues, with local resistance continuing to block progress despite engagement with government and community stakeholders. Management expects the issues may be resolved over the next two to three months, but the project still faces a lengthy build-out, with the conveyor now targeted for completion in roughly 2 to 2.5 years and bauxite continuing to move by road in the meantime. This delay also keeps near-term delivered bauxite costs elevated, with road transport adding roughly INR400 to INR500 per ton, reducing the economic benefit of the new mine until the infrastructure is completed.
- **Rising Input, Fuel, and Power Cost Pressure**: The company is experiencing significant operating cost inflation from higher caustic soda, CP coke, fuel oil, HFO and LDO prices, with management citing roughly a 15% increase in input costs and a year-on-year H1 power and fuel cost increase of about INR317 crore. Caustic soda and CP coke prices have risen sharply and are expected to remain elevated in the near term, while coal shortages, low inventory levels, monsoon-related moisture, and CPP breakdowns forced higher boiler fuel usage and external power purchases. Although management expects some normalization in the second half, these conditions have already materially pressured EBITDA-level expenses and remain an ongoing risk to margins.
- **Alumina Market Oversupply and Price Compression**: The outlook for alumina pricing is negative due to expected industry oversupply, with management pointing to around 1.6 million tons of excess supply this year and additional volumes from the company’s own capacity expansion and other new refineries coming online. This is expected to cap export realizations, with management indicating prices are unlikely to move much above USD 350 per ton. While demand from new smelters should provide some support, the broader market balance remains pressured, creating a headwind for future alumina realizations and profitability.
- **Supply Chain and Geopolitical Disruptions in Middle East Alumina Flows**: Geopolitical restrictions around the Strait of Hormuz are disrupting alumina shipments to Middle East smelters, forcing cargoes to be rerouted through alternative ports and overland transport. This raises logistics costs and keeps smelters operating below full capacity, limiting near-term alumina consumption and adding uncertainty to regional supply chains. The issue is not company-specific, but it can affect market pricing, shipment timing, and utilization across the industry until regional conditions normalize.
- **Long-Term Cost Inflation from New Capacity and Compensation Revisions**: Even as new refinery and smelter investments are expected to improve efficiency over time, they also bring higher depreciation and additional non-cash cost burden, while employee costs are set to rise from FY27/FY28 onward due to pay revisions of about 15%. Management also expects market-linked input cost inflation to continue at roughly 2% to 3% annually, which means the company will still face persistent cost pressure even after project commissioning. These factors suggest that future margin expansion may be limited and dependent on offsetting efficiency gains rather than organic cost relief.

**Plans / guidance**

- The 5th Stream refinery is nearing completion, with about 34–35 of roughly 50 packages done, 3–4 critical packages around 90%–92% complete, no-load trials underway, and integrated trials and production targeted for the last week of December or early January; if startup occurs in January, management expects a three to five month ramp-up to 100% of rated capacity, with full utilization mostly from next year onward.
- Pottangi mine start-up remains delayed by resistance to tree clearing for the road from NH to the mine, but management is engaging with the state government, locals, the ministry, and the MDO, expects the issue to be resolved in two to three months, and is pursuing a conveyor project of about 18 km that is targeted for completion in about 2 to 2.5 years, with bauxite transported by road until then.
- Utkal coal mine is planned to produce 4.8 million tons this year, matching last year’s 4.8 million tons, with environmental clearance for the expanded 4.8 million ton level still under process and expected within two to three months.
- For the Angul brownfield smelter expansion, management expects about INR17,000 crore to INR18,000 crore of investment, with land acquisition in an advanced phase, land expected to be available by February or March next year, groundwork planned for around January or February 2028, mechanical completion targeted for December 2030, and commissioning expected in the first quarter of 2031.
- The associated power plant is being advanced through a 50:50 JV with Neyveli Lignite Corporation, with coal expected from nearby Neyveli mines at production cost and no premium to improve supply security and reduce overall power cost, while capex is expected to start becoming material only from FY28-29; near-term spending is limited to about INR200 crore to INR300 crore for technology-license-related outlays.
- The combined smelter and power plant package is expected to cost around INR25,000 crores, with capex of roughly INR5,000 crore to INR8,000 crores likely to be incurred across FY27-FY31 as major execution progresses, and management still expects the project to stay on schedule despite a one- to three-month delay versus the timeline shared with the Ministry of Mines.
- Caustic soda prices are expected to rise from an average of about INR42,000 in FY25-26 to INR46,900 in H1 and around INR49,000 in Q3, while CP coke is expected to increase from INR44,600 to INR63,700 in H1 and about INR70,600 in Q3; management expects no major further input-cost increase in H2 and plans to offset pressure through better techno-economic efficiency, including reducing alumina cost by a little above INR500 to INR1,000 and lowering caustic soda consumption by about 6 kg to 7 kg.
- Management expects second-half operating conditions to improve as the dry season begins, with better techno-economic performance, improved caustic soda recovery from the slag pond after rain-related disruption, and lower HFO/LDO usage helping to ease cost pressure versus the first half.
- Alumina spot realizations are expected to improve to about INR35,000 in H2 versus INR33,200 in H1, and management expects realized prices around $370 to $380 per tonne, with any move toward $400 depending on tighter supply-demand conditions and geopolitical improvements.
- Second-half alumina margins are expected to remain broadly stable at Q2 levels, supported by the new refinery, techno-economic benefits, and the non-recurrence of the first-half Odisha royalty impact; management quantified the new refinery’s contribution at about INR150 crore of additional PBT margin and techno-economic benefits at at least INR100 crore, with an incremental benefit of roughly INR300 crore to INR350 crore also referenced.
- Full-year alumina production guidance has been set at about 2.45 million tons, with the current four-stream setup running at about 2.3 million tons and the fifth stream expected to contribute partially if it starts in January.
- NALCO is not hedging aluminium volumes at present because pricing is directly linked to LME and reset every three days, and management said hedging may be revisited after the fifth-stream refinery is commissioned.
- Management expects Middle East smelters to ramp up production if the geopolitical situation improves, with H2 metal output likely to exceed H1 levels as alumina availability normalizes and previously disrupted capacity returns.
- Alumina exports were disrupted in October by Strait of Hormuz-related restrictions, reducing dispatches to one vessel from the normal run-rate of about four vessels per month, but management expects six vessel dispatches in November and a return to roughly four vessels per month thereafter.
- Caustic soda prices remain elevated, rising from around INR25,000 to INR26,000 per tonne historically to about INR47,000 in H1 and an expected INR49,000 in Q3, with management expecting additional upside as smelter production rises and demand strengthens.
- Management is pursuing long-term alumina offtake tie-ups with smelters in the Middle East and other regions through 2- to 3-year agreements to improve realizations and secure demand visibility while brownfield expansion volumes ramp over the next decade, and it is also exploring bulk domestic alumina sales using an import-parity pricing mechanism.
- The company expects an alumina surplus of about 2 million tonnes until the planned brownfield smelter expansion fully ramps up in FY31 or FY32, and management does not expect export alumina prices to move much above USD 350 per tonne.
- Coal inventory has improved from about one to two days to around four to five days, and management expects further rebuilding of stock to lower power costs in H2 as coal availability improves.
- Management expects the elevated power cost burden to moderate in subsequent periods as coal stock and availability improve, with the extra H1 power cost of about INR317 crore, including INR256 crore of fuel oil costs, expected to be offset over time.
- Full-year capex is expected to exceed INR1,800 crore, with about INR800 crore already spent in the first half and heavier second-half spending driven by payments for the smelter expansion and technology licensor EGA, while management also expects to end the fiscal year with a cash balance of about INR12,000 crore.

**Delivered this quarter (executed actions)**

- NALCO reported its best-ever half-yearly performance since inception across revenue, profit before tax, profit after tax, and EBITDA, with H1 FY27 revenue of INR11,143 crore, EBITDA of INR5,539 crore, PBT of INR5,160 crore, and PAT of INR3,837 crore; H1 net profit rose 54% year on year and Q2 net profit increased 28% year on year to INR1,835 crore.
- The company submitted the transcript of its Q2 FY27 earnings conference call to the exchanges after the 3 November 2026 call and stated that no unpublished price sensitive information was shared.
- Management said the brownfield smelter expansion at Angul is progressing with only a one- to three-month delay versus the timeline previously shared with the Ministry of Mines, the technology license agreement with EGA in Dubai has been signed, and the DPR is expected by January or February before board approval and package ordering.
- A 50:50 joint venture with Neyveli Lignite Corporation for the associated smelter power plant has already received DIPAM approval, the DPR has been completed, and the project is moving toward board approval and package ordering to secure coal at production cost and lower power costs.
- Management said the Angul smelter expansion involves an investment of roughly INR17,000 crore to INR18,000 crore, with land acquisition in an advanced stage and groundwork expected to begin around January or February 2028.
- Management noted that the company’s project schedule remains on track for mechanical completion in December 2030 and commissioning in the first quarter of 2031.
- Raw material and fuel costs increased materially in H1, driven by higher caustic soda, CP coke, HFO and LDO prices; management said HFO and LDO prices contributed to roughly a 15% increase in input prices overall.
- Other income increased on higher interest income from a growing fund base, better deposit yields after empaneling additional banks, incremental wind power income, and an additional INR10 crore benefit recognized in H1.
- The company said other income rose about 43% quarter on quarter, reflecting higher interest income as the fund base expanded and deposit rates improved after adding more banks.
- Alumina export shipments were heavily disrupted in October due to Strait of Hormuz restrictions, cutting dispatches to one vessel versus the normal four shipments, or about 120,000 tonnes, per month; management said six vessel dispatches are planned in November and a return to the usual run rate thereafter.
- Alumina dispatches are recovering, with six vessels planned for November, two already loaded and three paid for, after only one vessel was dispatched in October because of restrictions.
- Management finalized domestic bulk alumina pricing on an import-parity basis, with local sales intended to be priced at the same level as export realizations.
- External power purchases rose to about INR123 crore from INR50 crore last year, with management citing CPP breakdowns and coal-related issues as the main drivers.
- The company appointed consultants and implemented measures to manage rates and rebuild coal stocks, lifting inventory from roughly one to two days to around four to five days.
- H1 power and fuel costs increased by about INR317 crore, including INR256 crore from fuel oil use in the refinery and higher grid purchase power linked to CPP breakdowns and low coal availability.
- Captive coal costs are being reclassified from manufacturing or other expenses into power and fuel to better reflect the economics of aluminium production, with corresponding disclosure changes but no intended impact on EBITDA.
- Management said captive coal production from the Utkal Coal Block totaled about 2.1 million tons in H1 and is tracking to an annualized 4.8 million tons for the year.
- Employee costs in H1 averaged around INR32 lakh versus INR36 lakh in FY25-26, supported by an overall reduction of about 80 employees and a shift toward lower-paid new hires.
- The company said employee costs are trending lower year over year despite a pending pay revision, helped by fewer employees and a shift in the employee mix.
- Pottangi mine economics will initially be elevated because the MDO will supply ore at INR422 per ton and road transport will add about INR490 per ton during the first two to three years before the long-distance conveyor is commissioned.
- ... more in `stocks/NATIONALUM/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management said the company delivered its strongest-ever quarter, with Q1 FY27 total income up 39% year over year to INR 5,400 crores and profitability surging as PBT rose 88% and EBITDA 78%. The tone was confident, with management stressing that the improvement was broad-based and driven by higher operating output rather than any one-off benefit, as bauxite, hydrate and wind power all reached best-ever Q1 levels and refinery and metal volumes were near peak. At the same time, the call acknowledged some near-term tension: the 5th Stream refinery commissioning has slipped by about 2 to 3 months, raw material inflation in caustic soda, CP coke and HFO is pressuring costs, and Q2 costs may edge up further. Management said stronger alumina prices, now around $370 to $380 per ton, should partly offset that pressure, while lower employee costs are improving the run rate. Looking ahead, it expects about 200,000 tons of alumina from the new refinery this fiscal year, alumina sales of 16 lakh tons, and FY27 capex of INR 1,500 crores to INR 1,800 crores, funded largely through internal accruals.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.8** (previous 7.7 at 2026-09-07); NA: none; caps: none; sector label: Metals & Mining — Aluminium

**MGS (management narrative): 8** (previous 8)
- Best-ever H1 since inception delivered: revenue INR11,143 cr, EBITDA INR5,539 cr, PBT INR5,160 cr, PAT INR3,837 cr; Q2 PAT up 28% YoY to INR1,835 cr — evidence of strong operating momentum already delivered
- 5th Stream refinery in final stage of mechanical completion with no-load trials underway; integrated trials and production targeted for late Dec/early Jan and a 3–5 month ramp, implying near-term capacity/efficiency uplift
- Management quantified earnings uplift: new refinery to add ~INR150 cr PBT, techno-economic benefits at least ~INR100 cr, with H2 alumina realizations guided around INR35,000/t vs INR33,200/t in H1
- Utkal captive coal output tracking ~4.8 MT for the year, reducing reliance on high-cost e-auction coal and aiding power-cost normalization
- Power-cost de-risking: 50:50 JV with Neyveli Lignite has DIPAM approval and DPR completed, structured to source coal at production cost for the smelter expansion
- Strong liquidity to fund growth: FY capex >INR1,800 cr planned and year-end cash expected around INR12,000 cr

**RSS (risks from the call): 6** (previous 6)
- Pottangi mine access and conveyor materially delayed by local resistance and approvals; bauxite moved by road adds ~INR400–500/t to delivered cost until conveyor completes in ~2–2.5 years
- Significant input and power cost inflation: management cites ~15% input-price increase; H1 power & fuel costs +INR317 cr YoY with higher HFO/LDO usage and CPP breakdowns; external power purchases rose to ~INR123 cr
- Alumina market oversupply flagged by management (surplus ~1.6–2.0 MT) with export prices unlikely to move much above ~$350/t, capping realizations near term
- Geopolitical disruption: Strait of Hormuz issues cut October alumina exports to one vessel vs normal ~four, adding shipment/pricing uncertainty (management plans six vessels in November to normalize)
- Mitigations are articulated but still developing: expected H2 cost easing as coal inventory improves (to ~4–5 days) and Utkal output replaces e-auction coal; pursuit of 2–3 year alumina offtake tie-ups; logistics expected to normalize

**BOS (brokers' opinion): 9** (previous 8)
- Both brokers maintain Buy with explicit upside: Axis TP Rs 355 (+12%) at 6.0x FY28E EV/EBITDA; Systematix TP Rs 385 (+21%) at 6.5x Sep'28 EV/EBITDA versus CMP Rs 318
- Named, dated catalyst: 5th-stream alumina refinery trials targeted late Dec'26/early Jan'27 with 3–5 months to stabilise; Axis quantifies new stream potential at ~0.75–0.8 Mt in FY28
- Cross-broker corroboration that near-term earnings recovery is anchored to the refinery ramp-up and supportive alumina/aluminium realisations
- Additional concrete catalysts: higher captive coal from Utkal-D to cut fuel costs; normalisation of alumina exports (plan to dispatch six vessels in Nov; target ~4/month); execution of cost‑saving measures
- Longer-term integration optionality cited by both: Angul brownfield smelter expansion and Andhra greenfield smelter & power project pending approvals

**BRS (brokers' risks): 7** (previous 7)
- Execution/commissioning risk on the 5th-stream refinery and smelter expansions flagged by both; Axis says medium-term outlook is highly dependent on on-time execution and permitting
- Regulatory/environmental clearance and land acquisition risks (e.g., Potangi bauxite, Utkal‑D approvals) highlighted as potential bottlenecks to captive raw material and project timelines
- Commodity and input-cost volatility (alumina/aluminium prices, caustic soda, CPC/coke, HFO/LDO, power & fuel) and logistics/shipping disruptions explicitly cited as risks to margins and alumina sales
- Valuation sensitivity acknowledged: Systematix notes TP is multiple-driven and deviations in EBITDA/cash path would alter valuation; Axis reduced TP and multiple (7.0x to 6.0x) amid cost pressure and execution dependence
- Broker sentiment remains aligned on Buy with no governance/enforcement or fraud flags raised, implying risks are operational/manageable rather than structural

**NPS (news positives): 9** (previous 9)
- Transformative capacity expansion: NALCO selected Emirates Global Aluminium’s DX+ Ultra technology for a 500,000 tpa brownfield smelter expansion at Anugul/Anugola, Odisha, expected to more than double current aluminium output with first metal targeted by end-2030 (items dated 2026-09-07/08 and reiterated 2026-11-13/11-04).
- Large, committed capex and power security: ~₹300 billion (₹30,000 crore) approved investment with a 50:50 JV with NLC India to build a 1,080 MW captive thermal power plant (NLC board approval 2026-09-30; JV incorporation noted 2026-11-23), de-risking energy for the expansion.
- Execution visibility: land acquisition advanced (only ~80 acres private land pending) and DPR approval targeted early next year; construction planned for Jan 2028 (2026-11-13 report), supporting credibility of the multi-year plan.
- Near-term operational upside in critical minerals: imminent commissioning of India’s first gallium recovery plant (pilot with BARC/Heavy Water Board) and ~₹2,000 crore plan to commercialize extraction from red mud/fly ash (2026-11-13), expanding value addition beyond base aluminium.
- Strong current performance reinforces strategy: H1 FY27 record results with net profit ₹3,837 crore (+54% YoY), total income ₹11,143 crore (+33%), and record production/sales (2026-11-03), aligning near-term fundamentals with long-term expansion.

**NNS (news negatives): 8** (previous 8)
- Corporate governance penalties: NSE and BSE imposed fines totaling ~₹28.62 lakh (₹14.31 lakh each) for LODR non-compliance relating to board composition in Q1 FY27 (2026-09-02) — a real but limited, administrative negative.
- Price-led negatives are not thesis-level: a 2% pre-open share decline (2026-11-18) and a broader market-driven drop on 2026-09-28 (Nifty Metal plunge cited) are market/sector moves rather than company-specific operational issues.
- No severe enforcement/fraud/default: across the window there is no report of CBI/IT/SEBI/ED raids or actions, fraud/accounting allegations, or any default/bankruptcy that would trigger automatic caps.
- Non-relevant cross-entity item excluded: a resignation pertains to “National Aluminium Industrial Company PSC” (2026-11-30/10-29), a different entity, and does not bear on India-listed NALCO’s fundamentals.

## 6. Broker reports (S3 `aiBrokerReport_output/NATIONALUM/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Axis Direct, 2026-11-04** (Q2FY27): Buy; TP 355 (previous 420); CMP 318  [`Main_NATIONALUM_Q2FY27_0b3263dace81009d768b196e.json`]

Thesis: NALCO's near-term performance is driven by stronger alumina realisations and the imminent commissioning of a refinery stream which should unlock incremental alumina volumes and improve operating efficiency. The company is pursuing vertical integration via captive coal and brownfield/greenfield smelter expansions to shield margins from external fuel and metal cycles and to secure feedstock. A sizeable capex programme and elevated CWIP underpin long-term volume and margin upside but make the investment thesis contingent on timely project execution and regulatory clearances. The Buy call is therefore a play on successful commissioning, captive fuel ramp-up and sustained alumina realisations rather than on near-term cyclical aluminium prices.

Catalysts: Integrated trials and commissioning of the 5th-stream alumina refinery; Ramp-up of incremental alumina volumes from the new refinery stream; Higher captive coal production from Utkal-D reducing external fuel dependence; Progress on Angul brownfield smelter expansion and Andhra greenfield smelter & power approvals; Execution of Potangi bauxite mine development improving captive bauxite availability

Risks: Capex overruns or delays at the 5th-stream alumina refinery; Aluminium and alumina realisations tracking below broker assumptions; Higher-than-expected power and fuel costs; Environmental or clearance delays for mines and expansions (e.g., Potangi bauxite, Utkal-D approvals); Execution delays at brownfield/greenfield smelter projects leading to higher CWIP and capital intensity; Commodity price cyclicality that weakens revenue per tonne assumptions; Local resistance or land acquisition issues for mine or plant projects

**Systematix Shares and Stocks (India) Limited, 2026-11-03** (Q2FY27): Buy; TP 385 (previous None); CMP 318  [`Main_NATIONALUM_Q2FY27_738ce0ed8446633501097edd.json`]

Thesis: The BUY is predicated on a near-term recovery in earnings driven by operational ramp-up from the 1mtpa 5th-stream alumina refinery and supportive alumina/aluminium realisations; this underpins the revised TP of Rs 385 (at 6.5x Sep'28 EV/EBITDA). The company’s balance-sheet strength and planned capex phasing, together with expected normalisation of exports, are central to the thesis. The call assumes timely commissioning and successful cost savings initiatives; if those do not materialise the valuation upside would be at risk.

Catalysts: Commencement of trials and production at the 5th-stream alumina refinery (targeted by December/January); Ramp-up in utilisation through FY28 driven by the new refinery; Normalisation of alumina exports and resumption of regular vessel dispatches; Execution of techno-economic improvements and cost savings measures (targeted savings cited); Higher captive coal production reducing reliance on e-auction coal

Risks: Commodity price volatility (alumina, aluminium, caustic soda, coke, HFO/LDO) as stated; Delays in refinery commissioning and smelter expansion; Logistics and shipping disruptions affecting exports; Land acquisition delays (Pottangi bauxite) impacting raw-material supply; Higher-than-expected input and power costs limiting margin recovery; Dependence on timely regulatory/board approvals for brownfield projects

**Emkay Global Financial Services Ltd., 2026-04-23** (UNKNOWN): Reduce; TP 410 (previous None); CMP 439  [`Main_NATIONALUM_UNKNOWN_79e297022636e053c646f1e3.json`]

Thesis: Emkay's Reduce is rooted in a constructive near-to-medium outlook on aluminium driven by firm prices and NACL's low-cost integrated operations, yet they believe much of the upside is already reflected in the stock. The report highlights NACL's strong share-price performance (~2.2x in FY26) and a planned capacity/volume expansion that takes combined alumina/aluminium volumes materially higher by FY28E, supporting earnings visibility. Management's commissioning of the 1mt alumina refinery (targeted by Jun-26) and scaled bauxite capacity are expected to underpin volume growth, while operational efficiencies and pricing tailwinds sustain EBITDA/t at elevated levels. Given valuations (7.7x FY28E EV/EBITDA cited) and the current market price relative to the blended target, the call is driven more by valuation risk than by earnings weakness; the unchanged TP of Rs410 reflects a blended DCF and EV/EBITDA approach and caps upside in the near term.

Catalysts: Commissioning of the 1mt alumina refinery targeted by Jun-26 and expected stabilisation within 2-3 months; Further ramp-up in alumina volumes (management guidance and Emkay's projected incremental volumes) toward FY28E; Volume-led growth from the 1mt aluminium expansion that increases aluminium volumes to ~3.2mt by FY28E; Sustained strong aluminium price environment driven by a favourable supply-demand dynamic and an upward shift in the global cost curve; Scaling up bauxite capacity (by Jun-26) to enhance raw material security and sustain a low-cost position; Operational efficiencies supporting higher EBITDA per tonne

Risks: Valuation headwinds as the upside appears priced in; Normalization of aluminium prices as disrupted capacities gradually ramp up in FY28E; Limited further re‑rating potential due to valuations at ~7.7x FY28E EV/EBITDA (~30% premium to the average); Delay or slippage in commissioning/stabilisation of the 1mt alumina refinery targeted by Jun-26; If volume or price assumptions (aluminium realisations and alumina ramp-up) do not materialise, estimates will need downward revision

Q1FY27 reports (for TP changes): PL Capital: Accumulate TP 401; Axis Direct: Buy TP 420

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/NATIONALUM/Q2FY27/PPT_NATIONALUM_Q2FY27_5f685ec3bafb544224a13b07.json` (18 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=124310bd-7cf0-45ab-911e-d3bd7b3f83bc.pdf). Check the deck type on the cover before citing it as results.
- p5 [operating_metrics]: NALCO's integrated asset base pairs a large bauxite resource (6.825 mtpa) with much smaller in‑house conversion capacity (Refinery 2.1 mtpa; Smelter 0.46 mtpa), implying upstream surplus bauxite relative to downstream processing. That upstream position combined with 1200 MW captive power, 198 MW wind and 4.0 mtpa coal handling underpins a low‑cost production profile and provides optionality to monetise excess feedstock via dedicated port facilities. The capacity mismatch between bauxite and refinery/smelter suggests the company either sells/export excess bauxite or faces downstream throughput 
  - table 'Key assets & capacities' (): Asset | Capacity / Notes :: Bauxite | 6.825 mtpa; Refinery | 2.1 mtpa
Alumina Hydrate
Special Hydrates
Calcined Alumina; Smelter | 0.46 mtpa
Standard Ingots
T Ingots
Billets
Wire Rods
Rolled Products; CPP | 1200 MW; Coal | 4.0 mtpa; Port Facilities | Dedicated Facilities for Storage of Alumina, Caustic Soda, Ship Loading; Wind Power | 198 MW
- p6 [operating_metrics]: NALCO's Q2 physical performance shows a clear divergence in its production mix: bauxite fell 8.9% YoY to 1,622 ('000T) while coal rose 16.37% YoY to 1,095 ('000T), indicating shifting upstream output that will affect feedstock availability. Metal production was essentially stable (+0.8% YoY to 120 '000T) even as thermal power generation declined 6.3% YoY to 1,634 MU and alumina hydrate output eased 3.5% YoY to 556 ('000T), a combination that supports steady refined metal volumes despite weaker bauxite and power. On sales, alumina export volumes dropped 16.4% YoY (305 vs 365 '000T) while domest
  - table 'Production' (All figures in '000T except Power in MU): Production | Q2 / 26-27 | Q1 / 26-27 | Q2 / 25-26 | % change against CPLY | FY 25-26 :: Bauxite | 1622 | 1,829 | 1780 | -8.9% | 7,707; Alumina Hydrate | 556 | 578 | 576 | -3.5% | 2,300; Metal | 120 | 116 | 119 | 0.8% | 472; Coal | 1,095 | 1,009 | 941 | 16.37% | 4,000; Thermal Power | 1,634 | 1,725 | 1,743 | -6.3% | 6,953
  - table 'Sales' (All figures in '000T): Sales | Q2 / 26-27 | Q1 / 26-27 | Q2 / 25-26 | % change against CPLY | FY 25-26 :: Alumina – Export | 305 | 305 | 365 | -16.4% | 1308; Alumina – Domestic | 35 | 43 | 31 | 12.9% | 138; Metal – Export | 2 | 1 | - | ~ | 13; Metal - Domestic | 119 | 112 | 112 | 6.3% | 461
- p7 [financial_data]: NALCO's Q2 FY26-27 operating performance shows revenue from operations up 26.3% YoY to Rs 5,419 crore while EBITDA (excl. exceptional) rose 28.0% YoY to Rs 2,659 crore, producing a 30.4% YoY lift in PBT to Rs 2,471 crore. Despite operating expenses rising 27.1% YoY—slightly faster than revenue growth—the sharp 63.2% increase in other non-operating income and contained finance costs supported EBITDA expansion and translated into higher PAT (Rs 1,835 crore, +28.1% YoY). The FY25-26 base (Revenue from Operation Rs 17,843 crore; PAT Rs 5,816 crore) underlines that the quarterly outperformance is c
  - table 'Financial Performance' (Rs Crore): Particulars | Q2 / 26-27 | Q1 / 26-27 | Q2/ 25-26 | % change against CPLY | FY25-26 :: Net Sales | 5,380 | 5,269 | 4,262 | 26.2 | 17,729; Other Op Income | 39 | 33 | 30 | 30 | 114; Revenue from Operation | 5,419 | 5,302 | 4,292 | 26.3 | 17,843; Other Non-Op Income | 248 | 173 | 152 | 63.2 | 666; Total Income | 5,667 | 5,475 | 4,444 | 27.5 | 18,509; Operating Expenses | 3,008 | 2,594 | 2,367 | 27.1 | 9,896; EBIDTA (Excl. Exceptional Income | 2,659 | 2,881 | 2,077 | 28.0 | 8,613; Depreciation | 178 | 182 | 174 | 2.3 | 745
- p8 [operating_metrics]: LME Aluminium peaked at $3,670 in May'26 while prices moderated to $3,061 by Oct'26, signaling fading upside momentum into Q4 despite inventories at multi-decade lows (0.23 Mln. T). The company's Q4-2026 outlook (US$ ~2,950–3,150/t) aligns with the October level, implying a rangebound near-term market unless a large shock occurs. Low stocks and near-term physical tightness provide a structural floor that supports prices, but geopolitical disruptions (upside) versus Chinese production/Gulf restarts and tighter macro (stronger USD / Fed hikes) present offsetting forces that will determine whethe
- p9 [operating_metrics]: Global aluminium market: production and consumption are closely matched across fiscal years with production at 71.40/72.98/74.62 and consumption at 71.14/73.23/74.46 (FY 2023-24 to FY 2025-26), leaving only a modest surplus into FY2025-26 that suggests limited near-term inventory pressure. Projected global GDP growth (3.4% in 2025 and 2027) accompanies an alumina supply-side overshoot in 2026 (production 145.20 vs consumption 143.30), implying upstream feedstock availability to support further aluminium output. However, short-run quarterly data show tightness around the turn of the year (Q3'20
- p10 [operating_metrics]: India's aluminium consumption has outpaced domestic primary production since 2022-23 — consumption rose to 6.12 (2025-26) while production was 4.29, implying growing reliance on imports and scrap to meet demand. GDP growth projections remain robust (8.2% in 2023-24 to ~7% forecast for 2027-28), which, coupled with the end-use mix dominated by Electrical (48%) and material demand from Transportation & Automobile (15%) and Building & Construction (13%), supports continued aluminium demand growth. The divergence between modest production gains and stronger consumption expansion through 2025-26 hi
- p11 [strategic_overview]: NALCO's plan to expand refinery and smelter capacity while securing raw-material linkages is explicitly positioned to protect margins in the event of an LME downswing, indicating management is prioritising downside protection of the bottom line. Those capacity additions combined with stated reductions in specific consumptions and broader operational-efficiency measures imply a push for unit-cost improvement and higher productivity from installed assets rather than relying solely on market-driven price gains. Together, the emphasis on feedstock security and cost control should preserve competit
- p12 [pipeline_launches]: NALCO's project pipeline couples a large upstream resource base (Pottangi: 111 million tonne reserve with 3.5 MTPA mining capacity) directly with downstream capacity additions — a 1 MTPA alumina stream, a 0.5 MTPA smelter and 1,080 MW captive power — indicating a clear vertical-integration strategy that depends on coordinated delivery of mining, refining and power. The 5th stream alumina pre-commissioning has started (June'26) and the smelter has TLA/MSA signed with DUBAL (EGA), which reduces offtake/partnering risk, while the Pottangi approach road work remains pending and could be an executi
  - table 'Major Projects' (): Project | Details :: Bauxite Mines, Damanjodi | Pottangi Bauxite mines: (111 million tonne reserve) Capacity: 3.5 MTPA Approach Road work – Pending - MDO appointed; Alumina Refinery, Damanjodi | 5th Stream Alumina Refinery Capacity: 1 MTPA Pre-Commissioning started: June'26; Aluminium Smelter, Angul | Brownfield expansion of Aluminium Smelter Capacity: 0.5 MTPA TLA and MSA signed with DUBAL (EGA) Pre-Project activities under progress; Captive Power Plant, Angul | Captive Power Plant for new Smelter Capacity: 4X270 MW = 1080 MW Pre Project activities under progress JV with NLCIL
- p13 [strategic_overview]: NALCO is advancing a linked upstream-to-downstream expansion where a defined 1,080 MW captive power build (4 × 270 MW) and multiple value‑addition projects (AWRM: 60,000 EC / 40,000 TPA Alloy, ₹220 Cr) are in the pipeline while the 0.5 MTPA greenfield smelter remains explicitly conditional on land availability. The company has proactively sought bauxite block allocation from the Andhra Pradesh government (MMDR Amendment Act, 2015), which underscores that feedstock and permitting are the primary gating constraints to realizing the planned smelter and alloy output. In short, capital approvals an
  - table 'Major Projects' (): Project | Description :: Greenfield Smelter, Mulapeta (AP) | 0.5 MTPA Aluminium Smelter subject to availability of Land; Captive Power Plant, Mulapeta (AP) | 4 × 270 MW = 1,080 MW CPP; Bauxite Reserves, Andhra Pradesh | ❖ Request for Bauxite block Allocation put up to Chief Secretary, Govt. of AP (Section 17A, MMDR Amendment Act, 2015); Aluminium Value Addition | 1. AWRM: 60,000 EC / 40,000 TPA Alloy ₹220 Cr Investment Approval accorded. Tender floated
2. Foil Plant :20,000 T DPR under prep.
3. HS Alloy: along with smelter expansion
- p14 [strategic_overview]: NALCO is scaling its sustainability footprint by pairing large renewable capacity with land restoration: 198 MW wind (307 MU generated FY25-26, 15 MW in pipeline) plus 1,060 kWp rooftop solar sit alongside 1,87,969 trees planted ( +8% YoY) and 15.5 Ha rehabilitated, indicating the company is backing biodiversity and energy transition with tangible operational projects. The operational changes (14.6 km multi-curve belt conveyor and a further 7.9 km conveyor in the South Block) combined with 98% blast-free mining imply both lower emissions and reduced community/land impact, while the 5-star rati
  - table 'Key Initiatives & Focus' (): Initiatives :: Afforestation • Waste Utilisation & Reduction • Advanced Pollution Control Technologies • Water Pollution Management • Biodiversity Protection • Efficient Fuel Handling
  - table 'Key Achievements & Initiatives' (): Initiative | Detail 1 | Detail 2 :: Eco-friendly Bauxite Transport | 14.6 km Multi-curve belt conveyor | + 7.9 km 2nd Conveyor system Being installed (South Block); Blast-Free Mining | 98% | Of mining operations; 5-Star Rating | Both Blocks | C&N and South Block Bauxite Mines; Plantation FY25-26 | 1,87,969 | Trees planted (+8% YoY); Area Rehabilitated | 15.5 Ha | Mined-out areas restored with plantation; Water Positive | Certified | Bauxite Mine is water positive; Wind Power | 198 MW | 307 MU generated (FY 25-26) 15 MW in pipeline; Rooftop Solar | 1,060 kWp | 7 MW in pipeline
- p15 [strategic_overview]: NALCO's CSR portfolio allocates markedly larger scale to healthcare outreach than to direct education beneficiaries — about 09 MHUs covering ~250 villages and treating over 1,20,000 patients annually versus ~1,500 students benefitted and ~1,600 girls receiving financial assistance, indicating a programmatic emphasis on high-volume primary care. The mix of interventions (large patient reach, targeted scholarships, a 50-beneficiary SHG program and sanitation work covering 11 ODF villages with 1,500 household latrines) implies a dual strategy: breadth through health access and depth through educa
  - table 'CSR programs and visible operational metrics' (): Program | Details :: Education | Indradhanush: Sponsoring students to reputed residential schools, ~1,500 students benefited
NALCO Ki Ladli: Financial assistance to ~1,600 meritorious girl students of BPL families; Healthcare | Mobile Health Units: 09 MHUs covering ~250 peripheral villages, over 1,20,000 patients treated annually
OPD facility at Angul: ~18,000 patients annually; Women Empowerment | SHG Group – Sakha Foundation (50 Beneficiaries)
Jackfruit processing, Ragi cookies, Ginger products, Mushroom cultivation; Peripheral Development | Infrastructure support: Road, water facilities, school infrastructure, drainage systems; Puri Iconic Shrine | Sanitation, upgrade infrastructure, beautification, battery o
- p16 [financial_data]: NALCO's FY2025-26 CSR/expenditure program is heavily skewed toward Rural Development / Model Village (46%), more than double the next largest allocation to Healthcare (21%), indicating a clear strategic emphasis on village development over social services. The company recorded an obligation of ₹ 7,913.00 Lakh but actual expenditure rose to ₹ 8,076.65 Lakh in FY2025-26, meaning cash outflow exceeded the planned obligation for the year. Management is budgeting materially higher obligations in FY2026-27 (₹ 11,780.00 Lakh), signalling a deliberate step-up in program funding that will sustain the l
  - table 'FY 2025-26' (₹ Lakh): Obligation | Expenditure :: ₹ 7913.00 Lakh | ₹ 8076.65 Lakh
  - table 'FY 2026-27' (₹ Lakh): Obligation :: ₹ 11780.00 Lakh
- p17 [strategic_overview]: NALCO's governance presents a mixed signal: the company runs 10 board-level committees yet its Audit and Nomination & Remuneration Committees are not constituted because of an insufficient number of independent directors, highlighting a standing governance gap despite formal structures. That gap contrasts with management's assertion of 17 core policies and an "Excellent Rating in FY 2025-26" from self-appraisal to the DPE, implying strong compliance processes on paper but potential board independence shortfalls in practice. The emphasis on fair investor treatment, dividend policy transparency 

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-07 [Energy Usage and Sustainability Initiatives; +0.65/-0.1]: NALCO relies heavily on coal-fired power plants, which supply 95% of the captive power used for aluminium production. The company has set a target to increase the share of renewable energy in its power mix to 30% by 2030-31, reflecting a strategic move towards sustainability and potential long-term cost efficiencies.
- 2026-12-07 [Capacity Expansion and Production Strategy; +0.8/-0.05]: NALCO currently has an alumina production capacity of 2.1 million metric tons and aims to increase this to 3 million metric tons by next year. The company uses about 900,000 metric tons of alumina internally for its smelters, with the surplus available for export and domestic sales. For 2027/28, NALCO plans to sell 300,000-400,000 tons of alumina in the domestic market. This capacity expansion ali
- 2026-12-07 [Alumina Export Growth and Market Recovery; +0.85/-0.05]: National Aluminium Co Ltd (NALCO) is experiencing a revival in alumina exports, primarily driven by recovering demand from Middle East smelters as the impact of the Iran war eases. Approximately 60-70% of NALCO's alumina exports are destined for the Middle East, with the remainder going to China, Indonesia, and Europe. Alumina prices have risen significantly, with spot tenders fetching around $400
- 2026-11-30 [Senior Management Resignation; +0.0/-0.3]: Fares Mohammad Saleh, the Financial and Administrative Manager of NATIONAL ALUMINIUM INDUSTRIAL, has resigned from his position. The resignation was submitted on November 30, 2026, and became effective on December 1, 2026. The Chairman of the Board of Directors acknowledged the resignation and expressed thanks and appreciation.
- 2026-11-26 [Indian Metal Stocks Rebound Driven by Weaker Dollar; +0.9/-0.0]: National Aluminium Co Ltd (NALU.NS) experienced a significant stock gain of 3.8%, contributing to a 1.6% rise in the Indian metal index. This positive movement in metal stocks is primarily driven by a weakening US dollar, which makes metal commodities more affordable for international buyers, and a reduction in fears regarding potential US tariffs on metal imports. The broader metal index is also 
- 2026-11-23 [Joint Venture for Thermal Captive Power Plant; +0.7/-0.1]: National Aluminium Co Ltd (NALCO) has incorporated a Joint Venture (JV) named NLC NALCO Power. This JV is established for the development of a thermal captive power plant in Odisha, indicating a strategic move to secure power supply and potentially reduce operational costs.
- 2026-11-18 [NALCO-Rusal Collaboration for Scandium Recovery; +0.85/-0.0]: National Aluminium Company (NALCO) has signed a pact with Russian aluminium producer Rusal to collaborate on the recovery of scandium from red mud, a waste product from alumina refining. This initiative aims to enhance India's access to critical minerals vital for advanced industries and clean energy, such as aerospace, defence, and fuel cell applications. The collaboration will focus on knowledge
- 2026-11-17 [NALCO CPP Maintenance and Upgrades; +0.2/-0.1]: National Aluminium Co Ltd (NALCO) has awarded contracts for significant maintenance and upgrade works at its Captive Power Plant (CPP) in Angul (120MW). These include additional works for generator rotor replacement at Unit-8 and capital overhauling of HIP and LP Turbines for two units (KN Series Turbines). These activities are crucial for ensuring the operational efficiency, reliability, and long
- 2026-11-13 [Gallium Recovery Plant Commissioning; +0.8/-0.1]: National Aluminium Co Ltd (Nalco) is on the verge of commissioning India's first gallium recovery plant. This initiative marks a significant step in the company's operational diversification and potential for value addition from its bauxite refining process.
- 2026-11-04 [Anugola Project Expansion & Strategic Partnerships; +0.95/-0.0]: National Aluminium Co Ltd (NALCO) is proceeding with its Anugola Project, which has an approved investment of approximately 300 billion rupees. Key developments include an agreement with Emirates Global Aluminium (EGA) for licensing NALCO's proprietary smelting technology for the Anugola Smelter Plant. Furthermore, NALCO has formed a 50:50 joint venture with NLC India to establish a 1,080 MW capti
- 2026-11-03 [Record Financial and Operational Performance in H1 FY27; +0.95/-0.0]: National Aluminium Company (Nalco) reported its highest-ever half-yearly performance in H1 FY27, with net profit surging 54% year-on-year to ₹3,837 crore. This was driven by record production and sales, favorable market conditions, and strategic marketing initiatives. The company achieved all-time highs in total income (up 33% to ₹11,143 crore), EBITDA (up 50% to ₹5,539 crore), PBT (up 55% to ₹5,1
- 2026-10-29 [Quarterly Report Publication Announcement; +0.0/-0.0]: National Aluminium Industrial Company PSC (NALCO) announced the publication of its quarterly report on October 29, 2026. The provided document indicates that the text version of the report is not available, thus no specific financial details or performance metrics can be extracted or analyzed from this announcement.
- 2026-09-30 [Joint Venture for Captive Power Plant; +0.8/-0.05]: NLC India's board has approved the formation of a 50:50 joint venture with National Aluminium Company (NALCO) to develop a 1,080 MW thermal captive power plant in Angul, Odisha. Both companies will hold an equal stake in this proposed joint venture, indicating a strategic investment for power generation.
- 2026-09-28 [Nalco Share Price Decline Amidst Broader Market Fall; +0.0/-0.9]: National Aluminium Co (Nalco) experienced a significant share price decline of up to 3.89% on September 28, making it the biggest laggard among metal stocks like Vedanta, Hindustan Zinc, and Hindalco. This fall occurred during a broader stock market crash, with the Nifty Metal index also plunging. The overall market downturn was attributed to rising crude oil prices, a weakening rupee, and elevate
- 2026-09-21 [Nalco's Gallium Project Development; +0.5/-0.1]: National Aluminium Co Ltd (Nalco NALU.NS) is actively developing a gallium project in India. This initiative is part of a global effort to diversify the supply of critical niche metals like gallium, which are vital for chipmaking, clean energy, and defence sectors, in response to Chinese export curbs. The article notes that these projects, including Nalco's, are currently in their early stages and
- 2026-09-18 [Nalco's Gallium Project Development; +0.6/-0.1]: National Aluminium Co Ltd (Nalco NALU.NS) is actively developing a gallium project in India. This initiative is part of a broader global effort by Western countries and their allies to diversify the supply of critical niche metals like gallium, which are essential for chipmaking, clean energy, and defense sectors. The move comes in response to China's export curbs and its significant dominance in 

## 9. Manager comments (DB `company_comment`, read only)

**2026-12-08 (SCTR_0008, Manu)**

Aluminium prices fell sharply. Debt-free with ~Rs 12,000 cr cash; no red marks; cost rise was guided. Margin fell 6.6 pp QoQ, and the 5th-stream ramp is slower than last quarter's text implied. Watchful on successful commissioning, captive fuel ramp-up and sustained alumina realisations rather than on near-term cyclical aluminium prices

**2026-09-16 (SCTR_0008, Manu)**

NALCO printed its best-ever quarter on an alumina windfall while its own cost base inflated
faster than the offset - the question is whether the 5th-stream ramp lands before the spread
closes. Q1 FY27 total income Rs 5,400 cr, up 39% YoY, EBITDA up 78%, PBT up 88%; Axis puts
EBITDA at Rs 2,708 cr and PAT at Rs 2,003 cr, PL the margin near 51%, with best-ever Q1
bauxite, hydrate and wind output and almost all annual targets already met. The 5th stream
adds 1 mtpa to take rated alumina capacity to 3.1 mtpa, ~200 kt of it landing in FY27, with
mechanical completion end-September and commercial rollout from Dec'26; captive coal lands at
Rs 1,600/t against Rs 3,500-3,600/t auction coal and ramps to 4.8 mt this year; cash above
Rs 10,500 cr with zero debt funds the expansion internally against guided PAT above Rs 6,000 cr,
and board approval for the 0.5 mt smelter and 1,000 MW power is targeted Oct/Nov. Since
quarter-end: EGA finalised as DX+ Ultra technology supplier for Anugul (7 September), an equal
JV with NLC India for a 1.08 GW captive plant (11 July), and India's first red mud valorisation
pilot recovering ferro-titanium and rare earths (19 August). The problem is cost - aluminium
production at Rs 1.70 lakh/t versus Rs 1.56-1.57 lakh a year ago, caustic soda up to
Rs 49,000/t from Rs 42,000-45,000, Rs 230 cr added to Q1's raw-material burden, Q2 guided
higher at Rs 1.70-1.72 lakh/t, a Q4 pay revision worth ~15% on employee cost, refinery coal
stocks at 2-3 days against a preferred 10-15, and Pottangi's October start hostage to road
access and tree-felling permissions amid local resistance; management's offset is alumina at
$370-380/t, which holds only while prices do. News flow is otherwise clean: Rs 28.62 lakh of
exchange penalties for LODR board-composition non-compliance (2 September) are administrative,
and the 5.7% single-day fall on 14 August carried no cited trigger. Axis Direct is at Buy with
a Rs 420 target and PL Capital at Accumulate with Rs 401, both anchored to the same
commissioning timetable and both flagging the same risk - execution and phasing on a
Rs 25,000 cr programme peaking at Rs 5,000-10,000 cr a year in FY29-31, on top of LME and
input-cost sensitivity. At 9.8x trailing and 9.1x forward against a 21.6x peer median, on 39%
ROE, up 23% over a year but 1.3% YTD, the discount is pricing the execution risk, not the cost
base. Add, and cut if Q2 cost of production prints above Rs 1.72 lakh/t without alumina holding
$370/t.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- metal: sector config not ported yet; use the KPI table in `metal_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

