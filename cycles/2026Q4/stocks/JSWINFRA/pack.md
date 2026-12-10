# JSWINFRA: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**JSW Infrastructure Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/JSWINFRA/`.

- **infra** (SCTR_0005): held, start weight 6.93%; sub-sector **ports** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 82,926 cr; rank (trading universe) 142; GICS Marine Ports & Services; last results 2026-10-27.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 2,273 cr | 740 cr | 32.6 | 328 cr | 1.94 | 10.6 | 1.45 | 1,176 cr | 667 cr |
| 2023 | 3,195 cr | 1,244 cr | 38.9 | 740 cr | 4.03 | 20.4 | 1.14 | 1,797 cr | 1,518 cr |
| 2024 | 3,763 cr | 1,536 cr | 40.8 | 1,156 cr | 5.89 | 19.2 | 0.59 | 1,806 cr | 1,557 cr |
| 2025 | 4,476 cr | 1,716 cr | 38.3 | 1,503 cr | 7.19 | 17.0 | 0.52 | 2,106 cr | 31 cr |
| 2026 | 5,361 cr | 1,912 cr | 35.7 | 1,523 cr | 7.59 | 14.8 | 0.63 | 2,022 cr | -470 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,442 cr; 1y / 3y TTM NI CAGR -9.029 / 8.066; quality comment: valid data
- Net debt Rs 4,406 cr at 31-Mar-26 (total debt 6,899 - cash 2,493, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 7,673 cr at 30-Sep-26; gross debt FY21 4,194, FY22 4,740, FY23 4,568, FY24 4,758, FY25 5,042, FY26 6,899. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 7.62; P/E 57.5 vs GICS industry-group (Transportation) median 21.1: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 49.6 / 31.9
- Estimates: FY1 revenue growth 19.509; FY1 / FY2 EPS growth 6.945 / 66.201
- Price: close 356.50; change 1m / 3m / 6m / 1y 12.8% / 6.5% / 31.9% / 31.9%; distance from 52-week high -5.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 74.06% (-0.08 pp), MF 8.04% (-0.69 pp), FII 12.50% (1.26 pp), pledged n/a%
- Street: 18 recommendations, buy ratio 0.833333333333333 (3m ago 0.833333333333333)
- Quant percentiles: quality 28.4875, STG 55.4313, LTG 69.0936, value 27.7126, RS 1y 78.2812, momentum 79.0801; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 110.0722 cr/day; % days 96.6102; one-mil % 0.0908; max 0.4016.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/JSWINFRA/quarterly.csv` <- https://www.screener.in/company/JSWINFRA/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 3 of 8** Sep 2025: screener 369 vs workbook 361.24; Jun 2026: screener 358 vs workbook 346.63; Sep 2026: screener 328 vs workbook 317.92 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1001.0 | 18.0 | 521.0 | 52.0 | 87.0 | 554.0 | 374.0 | 1.77 |
| Dec 2024 | 1182.0 | 26.0 | 586.0 | 50.0 | 83.0 | 276.0 | 336.0 | 1.57 |
| Mar 2025 | 1283.0 | 17.0 | 641.0 | 50.0 | 89.0 | 581.0 | 516.0 | 2.43 |
| Jun 2025 | 1224.0 | 21.0 | 581.0 | 47.0 | 90.0 | 473.0 | 390.0 | 1.83 |
| Sep 2025 | 1266.0 | 26.0 | 610.0 | 48.0 | 107.0 | 463.0 | 369.0 | 1.72 |
| Dec 2025 | 1350.0 | 14.0 | 644.0 | 48.0 | 52.0 | 439.0 | 365.0 | 1.71 |
| Mar 2026 | 1522.0 | 19.0 | 769.0 | 51.0 | 17.0 | 498.0 | 424.0 | 1.99 |
| Jun 2026 | 1445.0 | 18.0 | 674.0 | 47.0 | 57.0 | 463.0 | 358.0 | 1.49 |
| Sep 2026 | 1481.0 | 17.0 | 674.0 | 46.0 | 189.0 | 431.0 | 328.0 | 1.36 |

## 3. Return since the last rebalance

- infra: 7.6% (2026-09-16 -> 2026-12-03); vs benchmark 0.9 pp; contribution 0.53 pp; peers (2) 8.4%; sub-sector 1.7 pp; stock-specific -0.8 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/JSWINFRA/Q2FY27/`)

Call: 2026-10-30; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87525.pdf

**Summary**

Management described a quarter and half-year of healthy operating progress against a volatile global backdrop, with India-led demand and infrastructure spending helping offset external uncertainty. Consolidated revenue rose 17% year over year to INR1,481 crores in the quarter, while H1 operating revenue increased 18% to INR2,926 crores, supported by resilient port and logistics activity. Port cargo volumes grew 2% year over year, with India operations up 8%, and the logistics platform continued to scale quickly as the network expanded from 3 to 8 locations and the rail fleet climbed from 42 rakes at the start of the quarter to 78 by quarter-end. Management also lifted FY27 logistics EBITDA margin guidance to 28% from 24% on the back of specialized rake economics, while keeping the overall logistics EBITDA target at INR400 crores. At the same time, it acknowledged pressure from mix effects, forex losses, higher depreciation, and a weak interim performance at Fujairah. Near term, management expects the remaining rakes to come online over the next two months, with the fleet targeted at 110 by March 2027, while Fujairah’s contribution depends on commissioning progress and regional demand.

**Positives**

- **Strong Operating Performance and Growth in Core Ports**: The company delivered healthy operating results in the first half of FY27, with consolidated revenue rising 18% year on year to INR 2,926 crores, operating EBITDA increasing 13% to INR 1,348 crores, and net profit reaching INR 686 crores. Cargo handling remained resilient at 60.5 million tonnes in H1 and 29.4 million tonnes in Q2, with India operations growing faster than the broader market and outperforming industry growth. Performance was supported by higher utilization at key terminals, a diversified cargo mix, stronger third-party cargo volumes, and disciplined execution across the port portfolio, indicating that the core ports business continues to generate healthy operating momentum despite a mixed external environment.
- **Rapid Logistics Scale-Up and Margin Expansion**: The logistics platform emerged as a major growth driver, with Navkar posting strong volume gains and the rail rake fleet expanding sharply from 42 rakes at the start of Q2 to 78 by quarter-end, with further fleet growth expected to 110 by March 2027. Domestic and EXIM cargo volumes both increased, while logistics EBITDA improved materially and margins expanded, reflecting stronger rail contribution and better utilization. Management also lifted logistics margin expectations for FY27, signaling confidence in the segment’s economics and its ability to contribute more meaningfully in the second half as additional rakes are deployed for the full period.
- **Visible Project Pipeline and Capacity Expansion**: The company has a substantial and advancing pipeline of growth projects across ports and logistics, supporting future capacity additions and operational efficiency gains. The slurry pipeline is nearly complete and remains on track for commissioning by March 2027, while construction at Jatadhar, Dharamtar, and Jaigarh is progressing steadily, with berth-side work largely complete in key locations and mechanization timelines visible. Management reiterated a long-term capacity roadmap to expand port capacity from 186 million tonnes per annum to 300 million by FY28 and 400 million by FY30, indicating a clear path for scale-up backed by ongoing execution.
- **Expansion into New Container and Logistics Assets**: The company continues to broaden its integrated logistics footprint through new concessions, acquisitions, and approvals that strengthen its multimodal network. It secured a 30-year concession for the Outer Container Terminal project in Kolkata and has already commenced interim operations at the Kolkata container terminal to build customer relationships and ramp volumes ahead of full commissioning. In parallel, the acquisition of NCR Rail Infrastructure Limited, approval for an inland container depot at Kudathini, and the award of a Gati Shakti Cargo Terminal in Tamil Nadu further extend the rail-linked logistics platform and support an end-to-end supply chain offering.
- **Strong Balance Sheet and Funding Flexibility**: The company’s liquidity position remains robust, with cash and cash equivalents of INR 1,693 crores as of September 2026, reinforcing a strong balance sheet. This financial strength provides flexibility to support the ongoing capex program, which is already substantially committed across port and logistics projects. Management’s ability to maintain a solid cash position while executing a large investment pipeline supports the company’s growth strategy and provides comfort around funding capacity for upcoming expansion initiatives.
- **Long-Term Strategic Optionality and Diversification**: Management continues to emphasize a favorable long-term opportunity set anchored by India’s infrastructure investment cycle, domestic demand strength, and the shift toward integrated ports and logistics. The company is strategically diversifying into containers and liquids, with two Kolkata terminals already in place and additional southern India opportunities under evaluation, while also identifying upside from Paradip, a possible second phase in Oman, and further container terminal bids. Projects such as Jatadhar and Fujairah also carry meaningful long-term optionality, with improved connectivity, waterfront capacity, and phased expansion potential supporting future growth beyond the currently disclosed plan.

**Negatives**

- **Global operating volatility and trade disruption**: The company faces a broadly unstable external environment shaped by geopolitical uncertainty, shifting trade flows and periodic supply chain disruptions. This creates an adverse backdrop for volumes, planning and execution, particularly for internationally exposed assets and cross-border logistics, and increases the risk that near-term operating conditions remain uneven even if domestic demand stays supportive.
- **International terminal underperformance and weak utilization at Fujairah**: Fujairah is a major negative driver, with the terminal contributing virtually no EBITDA in H1 and recording an EBITDA loss of about INR16 crores due to fixed overheads. Volumes and contribution were also hampered by a lack of ship traffic and sharply weaker storage demand in the region, leaving near-term utilization uncertain despite commissioning progress. The asset had generated strong EBITDA in the prior year, so the current deterioration represents a meaningful reversal and continues to pressure consolidated profitability.
- **Margin and profit pressure from cost inflation and business mix**: Profitability weakened as higher depreciation, finance costs and a higher tax rate offset operating gains. Consolidated depreciation rose to INR175 crores from INR149 crores and finance cost increased to INR108 crores from INR99 crores, while PBT fell to INR431 crores from INR463 crores and PAT declined to INR328 crores from INR369 crores. EBITDA margins also softened because of a richer mix toward lower-margin terminal volumes and lower Jaigarh volumes, showing that earnings growth is still being diluted by cost and mix pressures.
- **Project delays and execution slippage in growth pipeline**: Several growth projects remain exposed to regulatory and execution delays. Keni is specifically delayed by environmental clearance and is still expected to take another 3 to 4 months before approval can allow construction to begin, while other projects remain dependent on permitting and milestone completion. These delays defer capacity creation and push back the expected volume and earnings ramp from the broader expansion pipeline.
- **Operational disruptions at Paradip from regulatory and weather issues**: Paradip suffered a sharp temporary decline in iron ore volumes after an August 22 ship sinking near the port triggered moisture-limit constraints and clearance delays during the rainy season. Stock built up to nearly 8 lakh tonnes by the end of September, forcing the company to refuse traffic until conditions normalized. Although the issue is described as temporary, it caused a material near-term setback in cargo handling and demonstrated the sensitivity of the terminal to external disruptions.
- **Insurance recovery and loss-of-profit uncertainty**: Insurance claims related to the disrupted storage stack remain under assessment, with forensic review and a state decision on whether the event is classified as war still pending. Until that classification and claim structure are finalized, recovery timing remains uncertain, and the company is prioritizing reimbursement of reconstruction capex over loss-of-profit compensation. This leaves a financial uncertainty around how much and when losses will be recovered.
- **Slower third-party cargo growth and dependence on future captive ramp-up**: Third-party cargo growth has softened, and the next meaningful increase in volumes is expected only when the Dolvi steel plant moves into its next expansion phase. This indicates that current growth is partly dependent on future captive demand rather than broad-based external momentum, which limits near-term upside and makes the cargo profile more vulnerable to timing slippage in customer expansion plans.

**Plans / guidance**

- Management expects India’s strong domestic demand, infrastructure investment, manufacturing-led growth, and supportive policy initiatives to continue underpinning long-term opportunities for integrated ports and logistics infrastructure.
- The company plans to continue scaling its logistics platform, with the rail rake fleet expected to rise from 42 at the start of the quarter to 78 by quarter-end, 72 operational from October, the remaining 6 deployed in November and December, an additional 32 in H2, and a total of 110 by March 2027.
- The slurry pipeline project is scheduled for commissioning by March 2027, with about 257 kilometers of lowering completed and 10 kilometers of HDD pipelines still in progress, representing nearly 88% of the total scope.
- Management reaffirmed its long-term port expansion roadmap, targeting capacity growth from 186 million tonnes per annum to 300 million tonnes by FY28 and 400 million tonnes by FY30, alongside a nationwide logistics network to deepen customer relationships and support sustainable growth.
- The company intends to keep rapidly scaling the logistics business while executing port expansion projects, supported by a strengthened balance sheet, a visible growth pipeline, and tighter integration between ports and logistics.
- FY27 logistics EBITDA margin guidance was revised upward to 28% from 24% due to the accounting treatment of specialized rakes, while the overall logistics EBITDA target remains INR400 crores.
- Rail rake economics are expected to remain volume-driven for container rakes, while LSFTO rakes should scale more linearly as the number of rakes increases.
- FY27 capex is expected to be roughly INR5,000 crores to INR6,000 crores, with H1 capex at INR2,100 crores and cumulative committed expenditure since the start of the program at about INR14,250 crores, including machinery orders and contracts already placed.
- Terminal EBITDA margins are expected to remain in the 30% to 35% range, and management expects Jaigarh volumes to improve in H2, supporting a recovery in overall port margins.
- At Fujairah, 8 tanks are under commissioning testing, final permission is expected around the 29th, and operations are targeted to start in the first week of November.
- For the FY28 to FY30 volume bridge, Oman tenders have been floated with bids due in mid-November, PMC appointment is in progress with the MDO partner, and work is expected to begin in Q4 FY27.
- Murbe is progressing through land acquisition and tendering, with work also expected to start in Q4 FY27.
- Keni remains delayed by environmental clearance, though the proposal has been recommended to the central government and approval is still expected to take another 3 to 4 months before construction can begin.
- At Jatadhar, berth works are substantially complete, mechanization is in progress, and the berth is expected to be ready to handle cargo by March 2027, supporting future steel-related capacity additions.
- Management believes Jatadhar’s waterfront design can ultimately be expanded to 100–120 million tonnes depending on machinery configuration, with another 700 meters of waterfront potentially adding 30–35 million tonnes and the expansion process taking roughly 36 months as demand rises.
- The common corridor linking the steel plant and the port is underway, including land acquisition and in-principle approvals, and is expected to take at least two years to complete.
- A slurry pipeline is also being developed as part of the broader logistics solution to move iron ore.
- Jatadhar is expected to complete mechanical and berth works, including dredging to Panamax capacity, by March 2027, with cargo handling starting around end-March or April 2027 and cape handling phased in by Q3 2028.
- Additional growth upside sits outside the original INR30,000 crore capex plan, including potential expansion at Paradip/Jatadhar beyond 30 million tonnes, a possible Phase 2 in Oman, the recently won Kolkata Phase 2 container terminal, and possible wins in southern India container terminal bids.
- The company expects the Jaigarh and Dharamtar combination to handle about 46 million tonnes in FY27, with volumes shifting between the two ports as the Dolvi plant adjusts sourcing.

**Delivered this quarter (executed actions)**

- JSW Infrastructure filed and published the transcript of its Q2 FY27 earnings conference call with BSE and NSE under Regulation 30(6), Schedule III and Regulation 46, and hosted it on the company website for investor access.
- The company reported healthy operational performance and strategic progress in H1 FY27, handling 60.5 million tonnes of cargo in H1 FY27, including 29.4 million tonnes in Q2, while India operations grew 10% year on year versus industry growth of 5%.
- Third-party volumes in India reached 28.1 million tonnes, up 11% year on year, with third-party cargo accounting for 45% of total volumes and Indian third-party volumes rising 13% year on year despite no contribution from Fujairah.
- Navkar Corporation delivered strong H1 FY27 performance, with domestic cargo volumes up 26% year on year and EXIM cargo volumes up 7%, supporting logistics growth.
- On a consolidated basis, operating revenue reached INR 2,926 crores in H1 FY27, up 18% year on year, while operating EBITDA increased 13% to INR1,348 crores and net profit reached INR686 crores.
- Construction at Jatadhar Port advanced at a healthy pace, brownfield expansion work at Dharamtar and Jaigarh progressed steadily, and berth-side works were substantially complete at both ports, with mechanization expected in Q1 FY28 at Jaigarh and by Q4 FY27 at Dharamtar.
- The company secured a 30-year concession agreement for the 13 million tonne per annum Outer Container Terminal project at NSD Dock, Kolkata, and commenced interim operations at the 6.3 million tonne per annum Kolkata container terminal to build customer relationships and volumes ahead of full-scale operations.
- The logistics network expanded through the acquisition of NCR Rail Infrastructure Limited, approval for an inland container depot at Kudathini, Ballari, and the award of the Gati Shakti Cargo Terminal at Kulipalaiyam, Tamil Nadu.
- Port cargo volumes increased to 29.4 million tonnes in Q2 FY27 from 28.9 million tonnes a year earlier, with India operations up 8% year on year, supported by higher capacity utilization at Paradip Coal Terminal, Ennore Bulk and Mangalore Coal terminals, plus interim operations at Tuticorin Port and the Kolkata container terminal.
- The logistics segment posted strong operating performance, with domestic cargo volumes up 16% year on year to 459,000 metric tonnes and EXIM volumes up 12% year on year to 88,000 TEUs, while operating EBITDA rose to INR81 crores from INR25 crores and EBITDA margin expanded to 29% from 15%.
- The rail rake fleet expanded rapidly from 42 rakes at the start of the quarter to 78 by quarter-end, with 72 operational since October, and 8 of the 36 added rakes deployed in September 2026.
- Total consolidated operating revenue reached INR1,481 crores and operating EBITDA stood at INR674 crores, representing year-over-year growth of 17% and 11%, respectively.
- Consolidated depreciation was INR175 crores and finance cost was INR108 crores, versus INR149 crores and INR99 crores in the previous quarter, and profit before tax declined to INR431 crores from INR463 crores in the corresponding period last year mainly due to unrealized forex losses from rupee depreciation, a higher yield curve, and increased depreciation tied to commissioning of growth projects and logistics scale-up.
- Cash and cash equivalents stood at INR1,693 crores as of September 2026, underscoring a strong balance sheet position.
- Cumulative capex reached approximately INR8,250 crores by September 2026, including INR1,500 crores spent during the quarter, with an additional INR6,000 crores already committed through orders for machinery, long-lead items and civil work, and nearly INR950 crores of capex creditors outstanding.
- H1 capex was INR2,100 crores, FY27 capex was expected at INR5,000–6,000 crores, and cumulative committed expenditure since the start of the capex program stood near INR14,250 crores, including INR8,250 crores already spent and about INR6,000 crores of machinery and contract orders placed.
- Rake business margins were described as approximately 90%, while overall logistics EBITDA margin was around 28%, supported by the accounting treatment where premium and rebate are recognized in revenue and haulage charges are netted off.
- Other income rose mainly because the company earned interest on QIP proceeds, and the INR 6,400 crore of net fundraise proceeds was placed in mutual funds and fixed deposits until drawn down for capex.
- Eight tanks at Fujairah were under commissioning tests, final approval was expected around month-end, and operations were targeted to start in the first week of November, although storage demand weakened as ships were not coming into the area.
- At Jatadhar, berth works were substantially complete, mechanization was underway, cargo handling readiness was targeted for March 2027, and cape-size facilities were expected to follow in Q3 2028.
- ... more in `stocks/JSWINFRA/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident but measured tone, saying the business continued to grow ahead of industry trends even as Fujairah weighed on quarterly results. Cargo volumes rose 6% year on year to 31 million tonnes, while port operating revenue increased 11% and port EBITDA advanced 7%, though the latter was reduced by roughly INR65–70 crores from the Middle East disruption and FX movements. They emphasized that underlying performance remained slightly ahead of guidance, supported by stronger India volumes, improved commodity flows, and a sharp step-up at the logistics platform, where Navkar delivered operating EBITDA of INR33 crores, up 62%. Management also highlighted the rapid expansion of the integrated rail fleet and a completed INR7,503 crore capital raise that left the company with a net cash position of INR2,769 crores, reinforcing disciplined growth and balance-sheet strength. At the same time, they acknowledged near-term tension from Fujairah recovery, insurance claims, and pending approvals on some projects. Looking ahead, they reaffirmed FY27 operating EBITDA guidance of about INR3,000 crores and FY28 guidance of about INR5,000 crores, while expecting execution to continue steadily across the capacity expansion pipeline.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Ports and logistics — port operator and integrated logistics

**MGS (management narrative): 8** (previous 8)
- Secured a 30-year concession for the 13 MTPA Outer Container Terminal at Kolkata and commenced interim operations at the 6.3 MTPA Kolkata container terminal — a concrete, long-duration asset win already in early operation
- Logistics rail rake fleet expanded sharply from 42 to 78 rakes during Q2, with 72 operational since October and a clear path to 110 by March 2027, underpinning near-term H2 volume and EBITDA ramp
- Logistics EBITDA margin guidance for FY27 raised to 28% (from 24%), and segment EBITDA/ margin already improved to ~INR 81 crores and 29% versus INR 25 crores and 15%, reflecting stronger rail economics and utilization
- H1 FY27 operating revenue up 18% YoY to INR 2,926 crores and operating EBITDA up 13% to INR 1,348 crores; India cargo volumes grew ~10% YoY vs industry ~5%, and third-party cargo rose to 45% of total (28.1 MT), indicating share gains
- Execution progress on capacity additions: slurry pipeline ~88% complete with commissioning targeted by March 2027, berth-side works substantially complete at Jatadhar/Dharamtar/Jaigarh, and a reiterated capacity roadmap to 300 MTPA by FY28 and 400 MTPA by FY30

**RSS (risks from the call): 5** (previous 7)
- Fujairah underperformed materially: virtually no EBITDA in H1 and ~INR 16 crores EBITDA loss due to fixed overheads amid weak ship traffic/storage demand, versus ~INR 250 crores EBITDA in FY26 — a significant reversal with near-term utilization uncertain
- Operational disruption at Paradip after an Aug 22 ship sinking-triggered moisture restriction during monsoon led to stockpiles nearing 8 lakh tonnes and the company refusing traffic until conditions normalized
- Execution slippage: Keni project delayed pending environmental clearance, with management guiding another 3–4 months before approval and construction can begin, pushing back capacity timing
- Margin and profit pressure: higher depreciation (INR 175 crores vs 149 crores) and finance costs (INR 108 crores vs 99 crores) drove PBT down to INR 431 crores (from INR 463 crores) and PAT to INR 328 crores (from INR 369 crores); EBITDA margin softened on mix
- Insurance recovery uncertainty on a disrupted storage stack: forensic review and a state decision on war classification are pending; management prioritizes reconstruction capex reimbursement over loss-of-profit, leaving timing/quantum of recovery unclear

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers reiterate Buy with specific upside framing: PL Capital TP INR380 (20x Sep'28E EV/EBITDA) and Motilal Oswal TP INR400 (19x FY28E EV/EBITDA) vs CMP INR317, anchoring conviction to outer‑year EBITDA delivery
- Core named catalyst with a real trigger: rail‑rake fleet expansion to 110 by Mar'27 (from ~78) to drive logistics‑led growth and terminal utilization — highlighted as the key operational lever by both brokers
- Near‑dated operational catalyst corroborated across brokers: Fujairah eight tanks under commissioning with operations expected to commence in the first week of Nov'26, posited as a margin/throughput recovery driver
- Project commissioning ramp (Tuticorin bulk, Kolkata container, Jaigarh LPG; plus Oman greenfield bulk port SPV with USD419m capex, 36‑month timeline) provides tangible, time‑bound triggers tied to capacity adds
- Logistics scale‑up thesis is differentiated vs generic sector calls — Navkar integration, rake additions, >INR4b FY27 logistics EBITDA guidance and FY30 logistics revenue/margin targets (INR80b at 25%) underpin the upside case

**BRS (brokers' risks): 7** (previous 7)
- Most material broker‑flagged risk: very large near‑term capex and execution/funding dependency (capex of INR165b across FY27–28; Keni INR41.2b, Jatadhar INR30b, slurry pipeline INR40b) with negative FCF modeled (FY27E -INR35,499m; FY28E -INR45,631m), making earnings/leverage improvement contingent on timely commissioning
- Operational vulnerability at Fujairah (weak demand; EBITDA loss ~INR160m in H1FY27) is pressuring consolidated margins and creates reliance on a timely Nov'26 resumption to normalize profitability
- Accounting/recognition risk: haulage accounting change inflates reported rail margins and reduces reported revenue guidance — if treatment reverses or scale‑up underdelivers, reported metrics and guidance could disappoint
- Concentration and project‑specific risks flagged: dependence on volumes at key terminals (Jaigarh, Paradip), and on scaling logistics/Navkar; any slippage in Tuticorin/Kolkata or international clearances would delay modeled EBITDA
- Despite these real execution and mix risks, broker sentiment is aligned on Buy with no governance/regulatory enforcement flags, indicating brokers view risks as manageable rather than thesis‑breaking

**NPS (news positives): 7** (previous 9)
- Nov 13, 2026: DFCCIL letter of allotment for a new cargo terminal (~₹600 million) — a concrete, company-specific order win adding new business
- Oct 14, 2026: Separate Letter of Award (~₹480 million) to a JSW Infrastructure unit, reinforcing credible order intake though smaller than the DFCCIL allotment
- Sep 11, 2026: Letter of Intent to establish an Inland Container Depot at Kudathini, Ballari (strategic footprint expansion, albeit less binding than an LOA and with no value disclosed)
- Oct 27, 2026: Reported consolidated net profit of ₹3.18 billion for the September quarter — supportive of operating momentum, though no beat vs guidance/consensus is cited
- Duplicated articles (the DFCCIL allotment and the ₹480m LOA each appear twice) were treated as a single underlying event and did not inflate the score

**NNS (news negatives): 10** (previous 9)
- No articles in the window have margin ≤ −0.2; coverage skews positive with order wins, an LoI, and quarterly profit
- No enforcement action keywords (CBI, IT, SEBI, ED), fraud/accounting allegations, or default/bankruptcy are present in any theme_details
- The share price move (+5.14%) and profit print are not negative developments; no customer disputes, regulatory penalties, or executive exits are reported
- Duplicated positive items were deduplicated; no separate, company-specific negative situation emerges in the set

## 6. Broker reports (S3 `aiBrokerReport_output/JSWINFRA/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital, 2026-10-28** (Q2FY27): Buy; TP 380 (previous 384); CMP 317  [`Main_JSWINFRA_Q2FY27_a01e984758d7ebd88ceb6d8c.json`]

Thesis: The call is anchored on logistics-led growth and an expanding rail-rake franchise, with the rail rake fleet planned to expand to 110 by Mar'27 which should drive higher logistics contribution. Management has retained FY27 EBITDA guidance of INR29.5-30bn and the report expects JSWINFRA to deliver a strong 28% EBITDA CAGR over FY26-29E, underpinning the valuation. The target price is derived from a 20x EV/EBITDA multiple on the Sep'28E earnings and assumes net-debt and project commissioning plans are executed. The upgrade to Buy reflects a combination of the earnings trajectory and a recent stock correction that improved the risk-reward relative to prior recommendations.

Catalysts: Expansion of rail-rake fleet to 110 by Mar'27 and continued additions planned in H2FY27; Resumption/normalisation of Fujairah operations (management expects operations to resume by Nov'26); Ramp-up and commissioning of major projects (Jaigarh LPG terminal, Tuticorin, Jatadhar Port) which support capacity targets; Ramp-up of JSW Steel BF#3 improving captive cargo throughput to ports; Scaling of Navkar logistics business and improvement in ancillary services which lift Ports NSR and blended EBITDA/t; Achievement of FY28E EBITDA assumptions used in the 20x EV/EBITDA valuation

Risks: Operational disruptions at Fujairah that reduce volumes and port margins; Lower volumes at Jaigarh and Paradip Iron Ore Terminal driven by regulatory issues or shipping incidents; Delay or underperformance in ramp-up of JSW Steel BF#3 and Fujairah resumption which underpin volume recovery; Change in haulage accounting that materially reduces reported revenue recognition and guidance; Execution risk and delays on key projects (Jaigarh, Jatadhar, Tuticorin, Kolkata Outer Container Terminal) that are needed to meet capacity targets; Large near-term capex and deployment risk which could pressure cash flow and net debt if projects slip; Higher depreciation and unrealised foreign exchange losses that can weaken PAT if sustained; Dependence on Navkar and rail-rake scaling to deliver logistics EBITDA; underperformance would compress consolidated margins

**Motilal Oswal Financial Services, 2026-10-27** (Q2FY27): Buy; TP 400 (previous None); CMP 317  [`Main_JSWINFRA_Q2FY27_fa0060901d9ea36d88f181cc.json`]

Thesis: JSW Infrastructure's near-term performance reflects muted volume growth due to disruptions in Fujairah even as India operations strengthen; revenue and profitability were supported by ancillary services and rupee depreciation while APAT benefitted from higher other income. The firm's capex-led expansion (large port and logistics investments) underpins a multi-year growth trajectory and the analysts' valuation, which is anchored to a FY28 EV/EBITDA multiple. The investment case is therefore a play on successful project execution and commissioning across ports and logistics platforms, plus scaling of Navkar and acquired assets to deliver the projected revenue and EBITDA CAGR over FY26–28. If commissioning timelines or demand recovery (notably at Fujairah and third-party ports) slip, the growth and valuation assumptions would need downward revision.

Catalysts: Commissioning of eight tanks at Fujairah (operations expected to commence in the first week of Nov'26).; Ramp-up of interim operations at Tuticorin Bulk Terminal and Kolkata Container Terminal.; Completion and commissioning of capacity expansions at Paradip, Mangalore, Dharamtar, Jaigarh and Tuticorin.; Execution of Oman port partnership (51% stake in Port SPV) and commencement of its construction/commercial operations.; Scaling of logistics platform (Navkar) and rail-rake expansion to increase logistics revenue contribution.; Management targets: expand port capacity to 400 MTPA by FY30 and grow logistics revenue to INR80b with a 25% EBITDA margin.

Risks: Geopolitical disruptions and weak demand at Fujairah Liquid Terminal reducing volumes and margin contribution.; Project execution and commissioning delays for major capex projects (ports, terminals, logistics) that underpin guidance.; Concentration risk from lower volumes at key terminals such as Jaigarh and Paradip Iron Ore Terminal.; Dependence on successful scale-up of logistics platforms (including Navkar integration and rail/road assets).; Large near-term capex plan (FY27/FY28 capex earmarked) increasing execution and funding risk.; Subdued third-party port performance reducing overall throughput and revenue mix.; If interim operations (e.g., Tuticorin, Kolkata) underperform, expected volume offsets will not materialise.

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 400; PL Capital: Accumulate TP 361

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/JSWINFRA/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-13 [Cargo Terminal Project Allotment; +0.95/-0.0]: JSW Infrastructure Ltd.'s unit has received a letter of allotment from DFCCIL (Dedicated Freight Corridor Corporation of India Limited) for a new cargo terminal project. This order is valued at approximately 600 million rupees, signifying new business and potential revenue for the company.
- 2026-10-27 [Q2 FY24 Consolidated Net Profit; +0.9/-0.0]: JSW Infrastructure Ltd (JSWN.NS) reported a consolidated net profit of 3.18 billion rupees for the September quarter (Q2 FY24).
- 2026-10-27 [Q3 Consolidated Net Profit; +0.6/-0.0]: JSW Infrastructure Ltd announced a consolidated net profit of 3.18 billion rupees for the September quarter.
- 2026-10-14 [Unit Secures New Contract; +0.85/-0.05]: A unit of JSW Infrastructure Limited has received a Letter of Award (LoA) valued at approximately 480 million rupees. This signifies new business and potential revenue generation for the company's operations.
- 2026-09-22 [JSW Infrastructure Ltd Share Price Increase; +0.9/-0.05]: JSW Infrastructure Ltd's shares experienced a significant positive movement, rising by 5.14%.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Cargo volume** (infra / ports): MMT; YoY vs the FY guide; market share. Source: PPT, monthly updates
- **Capacity additions** (infra / ports): MTPA added; acquisitions. Source: PPT
- **EBITDA margin / per tonne** (infra / ports): port EBITDA margin; logistics and marine mix. Source: PPT
- **Leverage** (infra / ports): net debt / EBITDA. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

