# NMDC: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted)

**NMDC Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NMDC/`.

- **metal** (SCTR_0008): held, start weight 8.14%; sub-sector **Iron and Steel** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 61,173 cr; rank (trading universe) 180; GICS Steel; last results 2026-11-12.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 25,965 cr | 12,339 cr | 47.5 | 9,429 cr | 10.73 | 39.4 | 0.17 | 6,942 cr | 5,743 cr |
| 2023 | 17,667 cr | 6,955 cr | 39.4 | 5,602 cr | 5.35 | 27.6 | 0.09 | 1,838 cr | 590 cr |
| 2024 | 21,308 cr | 6,661 cr | 31.3 | 5,576 cr | 6.57 | 23.1 | 0.13 | 7,395 cr | 5,548 cr |
| 2025 | 23,906 cr | 7,730 cr | 32.3 | 6,543 cr | 7.44 | 23.6 | 0.14 | 1,894 cr | -1,336 cr |
| 2026 | 32,071 cr | 8,782 cr | 27.4 | 7,451 cr | 8.48 | 23.4 | 0.19 | 4,996 cr | 1,826 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 7,429 cr; 1y / 3y TTM NI CAGR 5.722 / 8.212; quality comment: valid data
- Net cash Rs 7,196 cr at 31-Mar-26 (total debt 6,407 - cash 13,603, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 16,775 cr at 30-Sep-26; gross debt FY21 2,000, FY22 3,036, FY23 2,128, FY24 3,359, FY25 4,276, FY26 6,407. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 1.80; P/E 8.2 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 7.5 / 7.2
- Estimates: FY1 revenue growth -0.219; FY1 / FY2 EPS growth 9.438 / 13.567
- Price: close 69.58; change 1m / 3m / 6m / 1y 3.3% / -18.8% / -27.6% / -5.9%; distance from 52-week high -28.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 60.79% (0.00 pp), MF 6.65% (-0.26 pp), FII 14.91% (1.32 pp), pledged n/a%
- Street: 23 recommendations, buy ratio 0.391304347826087 (3m ago 0.391304347826087)
- Quant percentiles: quality 66.9604, STG 23.0032, LTG 37.7415, value 92.522, RS 1y 41.875, momentum 6.2315; bottom-quintile: stg [cutoff: 1.1653, got: 1.1141], momentum [cutoff: 0.70165, got: 0.5121], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

Fail comment:     . All checks failing (incl. soft):       change_3m [cutoff: -0.17797, got: -0.188], change_6m [cutoff: -0.21094, got: -0.2755], in_psu, stg_score [cutoff: 1.1653, got: 1.1141], momentum_score [cutoff: 0.70165, got: 0.5121], .
Liquidity: avg Rs 111.5495 cr/day; % days 100; one-mil % 0.0896; max 0.2816.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NMDC/quarterly.csv` <- https://www.screener.in/company/NMDC/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 4919.0 | 23.0 | 1386.0 | 28.0 | 361.0 | 1614.0 | 1205.0 | 1.38 |
| Dec 2024 | 6568.0 | 21.0 | 2372.0 | 36.0 | 375.0 | 2584.0 | 1880.0 | 2.14 |
| Mar 2025 | 7005.0 | 8.0 | 2051.0 | 29.0 | 492.0 | 2338.0 | 1477.0 | 1.68 |
| Jun 2025 | 6739.0 | 24.0 | 2478.0 | 37.0 | 300.0 | 2643.0 | 1968.0 | 2.24 |
| Sep 2025 | 6378.0 | 30.0 | 1993.0 | 31.0 | 383.0 | 2259.0 | 1698.0 | 1.93 |
| Dec 2025 | 7611.0 | 16.0 | 2144.0 | 28.0 | 372.0 | 2375.0 | 1757.0 | 2.0 |
| Mar 2026 | 11343.0 | 62.0 | 2644.0 | 23.0 | 432.0 | 2873.0 | 2027.0 | 2.31 |
| Jun 2026 | 6795.0 | 1.0 | 2468.0 | 36.0 | 347.0 | 2691.0 | 1976.0 | 2.25 |
| Sep 2026 | 6638.0 | 4.0 | 1940.0 | 29.0 | 494.0 | 2258.0 | 1668.0 | 1.9 |

## 3. Return since the last rebalance

- metal: -16.0% (2026-09-16 -> 2026-12-03); vs benchmark -8.8 pp; contribution -1.3 pp; peers (6) 1.9%; sub-sector 9.2 pp; stock-specific -17.9 pp  [source: metal_tracker\rebalance_2026Q4\data\returns_SCTR_0008.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NMDC/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.2** (previous 7.8 at 2026-09-07); NA: mgs, rss; caps: Excluded from composite (NA — source absent): MGS, RSS — qs_weighted averaged over 4 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for NMDC in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for NMDC in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): 8** (previous 8)
- Three brokers reiterate/upgrade Buy with explicit upside: ICICI TP INR91 (+30%), Systematix TP INR96 (+37%), Motilal Oswal TP INR85 (+20%)
- Company‑specific, near-term catalyst corroborated across brokers: normalization of railway evacuation/dispatches in 2HFY27 (Systematix flags stronger 4QFY27) converting production to sales
- Commissioned 15mntpa slurry pipeline is a named, tangible lever; ramp‑up/utilisation expected to lift evacuation capacity and volumes (ICICI), with potential doubling discussed
- Capacity roadmap with concrete targets anchors medium term: phase 1 to 60mt and phase 2 to 100mt by CY30; Motilal highlights EC limit increase toward ~100mtpa as a key trigger
- Value‑addition projects (beneficiation and Nagarnar pellet plant commissioning) cited to improve realizations/EBITDA per tonne, reinforcing a volume‑led earnings recovery thesis tied to execution

**BRS (brokers' risks): 5** (previous 8)
- High‑magnitude legal overhang: ICICI cites contingent liabilities of INR161.9bn tied to MMDR/Karnataka mineral tax; Chhattisgarh demand revised to INR16.23bn with INR6bn deposit — outcome dependent on legal/legislative processes and flagged as a core dependency
- Receivables concentration/recovery risk: NMDC Steel (NSL) outstanding ~INR15bn (after INR10.01bn repaid) with ECL of INR0.70bn; RINL trade receivables INR55.65bn — potential to materially weaken cash flows if recoveries lag
- Operational execution risk: brokers warn recovery hinges on evacuation/logistics; if slurry pipeline/rail dispatches underperform, volumes and EBITDA remain depressed (Systematix calls logistics the single point of failure; ICICI echoes evacuation risk)
- Commodity/realisation risk: sharp fall in iron ore prices or weaker offtake flagged by ICICI/Systematix; Motilal notes dependence on high prices to sustain realizations
- Broker sentiment remains aligned on Buy with no fraud/enforcement actions flagged, indicating risks materially temper but do not overturn the thesis

**NPS (news positives): 8** (previous 9)
- Commissioning of new Iron Ore Processing Plant, Slurry Pipeline and Pellet Plant in Bastar on 2026-09-28, a consummated project with ₹5,427 crore investment that expands processing capacity
- Pellet capacity expansion plan to 24 MTPA announced on 2026-11-17, a company-specific strategic growth initiative (plans reported in multiple items on the same day)
- Operational strength: November 2026 iron ore production at 6.01 MT vs 5.01 MT in November 2025 and sales at 4.52 MT (2026-12-01) indicating YoY volume growth
- Further operating momentum: August 2026 production up 21% YoY to 4.07 MT with record outputs across Kirandul, Bacheli, Donimalai projects (2026-09-02)
- Long-term demand visibility via MoU with Steel Exchange India for long-term iron ore procurement (2026-09-09)

**NNS (news negatives): 4** (previous 6)
- Landslide at NMDC mining waste dump in Dantewada, Chhattisgarh (2026-11-20) caused collapse and debris spread over forest land, disrupting the road to Lava village; alternative route exists and no fatalities reported
- Potential environmental and financial impact: concerns over drinking water contamination, cleanup/repairs and remediation costs; causes under investigation by IIT Roorkee and IIT Bombay with a detailed assessment being prepared (2026-11-20)
- Earnings soft patch: Q2 FY27 profit declined 1.1% with shares down 2.3% on results day (2026-11-13), indicating modest company-specific negative market reaction despite revenue up 4.1%
- Strategic pause: NMDC halted planned nickel mining and overseas acquisition forays due to global oversupply (2026-10-19), tempering diversification efforts

## 6. Broker reports (S3 `aiBrokerReport_output/NMDC/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal Financial Services, 2026-11-12** (Q2FY27): Buy; TP 85 (previous None); CMP 71  [`Main_NMDC_Q2FY27_4539f54b8f53a85ab1870b33.json`]

Thesis: NMDC's near-term earnings are underpinned by a volume recovery thesis supported by strong iron-ore prices and higher realizations, with the research house reiterating a Buy and a target price of INR85 based on a 5.5x EV/EBITDA on the FY28 estimate. The analyst view rests on an expected uptick in volumes in the second half driven by an increasing EC limit and a new mine under a JV, plus a planned capex pipeline and diversification into coking/non-coking coal and critical minerals to lift long-term EBITDA. The call therefore depends on execution of capacity expansion and the company sustaining favourable price realization dynamics; if either the EC expansion or the mine/JV execution slips, the earnings and valuation case would weaken materially.

Catalysts: Increase in EC limit toward the company target (~100mtpa); Ramp-up of new mine(s) under joint venture arrangements; Sustained high iron-ore prices supporting blended realisations; Delivery of the planned capex projects and capacity-enhancement initiatives; Progress on diversification into coking/non-coking coal and critical minerals

Risks: Monsoon-led evacuation or operational disruptions that mute quarterly volumes; Dependence on high iron-ore prices to sustain realizations and earnings; Execution risk on EC limit increases and new mine/JV ramp-up; Capex execution risk for planned capacity-enhancement projects; Diversification initiatives (coking/non-coking coal, critical minerals) may not deliver incremental revenue/EBITDA as expected

**Systematix, 2026-11-13** (Q2FY27): Buy; TP 96 (previous None); CMP 70  [`Main_NMDC_Q2FY27_6758926e191ae67fd6c1a569.json`]

Thesis: Systematix maintains a BUY on NMDC with a target price of Rs 96 based on 6x September'28 EV/EBITDA, implying 37% upside from the current market price. The call rests on an operating recovery in 2HFY27 as railway dispatches normalise and sales volumes recover, supported by higher realisations and elevated production recorded in 1H. The results showed weak dispatches and margin compression in the quarter, but management's guidance and the analyst view assume logistical normalisation will convert production into sales and cash flow. The recommendation is therefore conditional on evacuation and dispatch improvements translating into sustained volume and margin recovery.

Catalysts: Normalisation of railway evacuation and dispatches; Recovery in iron ore sales / offtake volumes; Cost and operating-expense normalisation; Stronger recovery in 4QFY27 as logistical bottlenecks ease; Sustained higher realisations per tonne

Risks: Weak global iron ore pricing; Lower offtake / weak sales volumes; Railway evacuation / logistical disruptions impacting dispatches; Elevated operating expenses driving margin pressure; Reversal of inventory-related stock credits offsetting benefits

**ICICI Securities, 2026-11-14** (Q2FY27): Buy; TP 91 (previous 95); CMP 70  [`Main_NMDC_Q2FY27_94d0b071841b8c67e405745a.json`]

Thesis: NMDC was upgraded to BUY with a revised target price of INR 91 reflecting confidence in a near-term recovery after monsoon-related dispatch disruptions and an improving evacuation capability from newly commissioned infrastructure. The company has commissioned a 15mntpa slurry pipeline and is pursuing capacity expansion to 60mnt in phase 1 and 100mnt by CY30, which underpins the volume-led earnings recovery forecast. Analysts build in conservative volume growth (a stated CAGR) to 60mntpa driven by domestic steel capacity additions and value‑addition initiatives (pellets, beneficiation) that should support EBITDA/t. The thesis depends on execution of evacuation projects and timely steel plant commissioning to convert capacity into realised sales and cash flow.

Catalysts: Full ramp-up and utilisation of the 15mntpa slurry pipeline and any doubling of evacuation pipeline capacity; Commissioning of beneficiation and Nagarnar pellet plant to lift realisations; Execution of capacity expansion plan towards 60mnt (phase 1) and onward to 100mnt by CY30; Recovery in steel plant commissioning and stronger merchant/captive steel demand from government-driven capacity additions; Favourable resolution or legislative outcome of the MMDR amendment / Karnataka mineral tax exposure reducing contingent liability; Recovery or repayment of receivables from NMDC Steel (NSL) and RINL

Risks: Monsoon-related evacuation disruptions (damaged railway) that reduced dispatches; Any additional tax/levy implemented by Chhattisgarh/Karnataka; Sharp fall in international iron ore prices; Delays in steel plant commissioning which would curb demand for ore offtake; Karnataka mineral tax exposure and related contingent liability (legal/legislative risk); Chhattisgarh mineral compensation and RPT penalty legal overhang; Large receivables/working capital exposure from NMDC Steel (NSL); Trade receivables and financial distress at RINL and related recovery risk; If evacuation infrastructure (pipeline/rail) underperforms, volumes and realisations will remain depressed

Q1FY27 reports (for TP changes): Systematix Shares and Stocks (India) Limited: Buy TP 112; Motilal Oswal Financial Services: Buy TP 98

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/NMDC/Q2FY27/PPT_NMDC_Q2FY27_ddd46c4d76d864d6e03fbe0a.json` (15 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=8bd8206f-96b1-4e0f-80c9-6b6f1e34b847.pdf). Check the deck type on the cover before citing it as results.
- p4 [operating_metrics]: The company recorded production of 121.55 LT (Best Ever) while sales were 104.83 LT (2nd best), with production's 19% increase materially outpacing sales' 2% rise. Production exceeded last year's previous-best CPLY production (102.08 LT) even as sales failed to top last year's best (CPLY: 107.16 LT), implying production is running ahead of off-take and raising the risk of inventory or channel stocking. This divergence — record production alongside only modest sales growth — should focus near-term attention on working-capital and distribution execution.
  - table 'Production (LT)' (LT): Metric | Value | Change | Context/Note :: Production (LT) | 121.55 | 19% | Best Ever; CPLY: 102.08 LT (Previous best)
  - table 'Sales (LT)' (LT): Metric | Value | Change | Context/Note :: Sales (LT) | 104.83 | 2% | 2nd best; CPLY: 107.16 LT (Best Ever)
- p5 [financial_data]: The company’s Q2 FY27 shows a 6% rise in revenue to INR 6,638 Cr while EBITDA grew only 2% to INR 2,436 Cr, implying limited operating leverage as top-line gains did not proportionally flow to operating profit. Average iron-ore realization was a material positive — up 10% to Rs 5,488/T versus CPLY — yet the stronger commodity pricing translated only into muted profit growth (PBT moved 0.4% to INR 2,260 and PAT moved 2% to INR 1,667), signalling margin pressure from costs or non-operating items. All reported metrics remain below their Q2 FY'22 peaks (revenue peak INR 6,794 Cr; EBITDA peak INR 3
  - table 'Q2 FY27 vs Q2 CPLY - Key financial metrics' (): Metric | Q2 FY27 | CPLY | Change | Best ever :: Revenue from operation (INR Cr) | 6,638 | CPLY:6,261 | 6% | Best ever: 6,794 INR Cr in Q2 FY'22; EBITDA (INR Cr) | 2,436 | CPLY:2,385 | 2% | Best Ever: 3,203 INR Cr in Q2 FY'22; Average Iron ore Sales Realization (Rs / T) | 5,488 | CPLY:4,973 | 10% | Best Ever: 7,443 INR/T in Q2 FY'22; PBT (INR Cr) | 2,260 | CPLY:2,270 | 0.4% | Best Ever: 3,142 INR Cr in Q2 FY'22; PAT (INR Cr) | 1,667 | CPLY:1,694 | 2% | Best ever: 2,341 INR Cr in Q2 FY'22
- p6 [financial_data]: Company's FY'27 performance materially outpaced FY'26 as production rose 23% to 272.72 LT versus 222.02 LT while sales were essentially flat at ~222 LT, implying production ran ahead of sales or inventory build. A 7% increase in average iron-ore realization to Rs 5,520/T combined with modest volume improvement lifted revenue ~4% to INR 13,433 Cr, but PBT and PAT expanded only marginally (+1% and +0.3%), suggesting cost or margin pressure offset most top-line gains. The near-term anomaly of large production growth without commensurate sales warrants scrutiny of inventory/dispatch timing, and FY
- p7 [financial_data]: The company recorded materially higher operating volume and top-line but only marginal PAT growth: H1 FY27 iron ore production rose 23% to 272.72 LT and Revenue from Operations increased 4% to 13,433, yet Profit After Tax was essentially flat, up 0.3% to 3,674. Stronger volumes combined with a 7% rise in average domestic realization and a 5% rise in Total Income were offset by sharp cost pressures — notably Operational Expenses (+41%) and higher royalty-related charges (Royalty & Other Levies +31% and Additional Amount +30%) — which compressed operating leverage. An extreme swing in Stock Adju
  - table 'Performance of FY27 (H1) v/s FY26 (H1)' (Rs. Crore): Particulars | 2026-27 (H1) | 2025-26 (H1) | Variance | (%) :: Iron Ore Production (LT) | 272.72 | 222.02 | 50.7 | 23%; Iron Ore Sales (LT) | 222.13 | 222.33 | (0.2) | (0.1)%; Ore transferred for Pellets - (LT) | 19.65 | 13.70 | 5.95 | 43%; Average Domestic Realization (Rs./T) | 5,520 | 5,170 | 350 | 7%; Iron ore Sales | 12,261 | 11,495 | 766 | 7%; Other Sales | 1,172 | 1,400 | (228) | (16)%; Revenue from Operations | 13,433 | 12,895 | 538 | 4%; Interest Income from Deposits with Banks | 466 | 360 | 106 | 29%
- p8 [financial_data]: The company reported production-led top-line growth: iron ore production rose 19% YoY to 121.55 LT while Revenue from Operations increased 6% to Rs. 6,638 crore, implying volume expansion was the primary driver of the revenue uplift rather than large price moves. Despite a small absolute EBITDA increase (Rs. 51 crore), margin contracted from 38% to 37%, reflecting sharply higher operating costs — notably Royalty & Other Levies (up Rs. 310 crore) and the Additional Amount (up Rs. 343 crore) — and elevated operational expenses. Anomalies in working capital and one-off items materially affected c
  - table 'Performance of FY27 (Q2) v/s FY26 (Q2)' (Rs. Crore): Particulars | 2026-27 (Q2) | 2025-26 (Q2) | Variance | (%) :: Iron Ore Production (LT) | 121.55 | 102.08 | 19.47 | 19%; Iron Ore Sales (LT) | 104.83 | 107.16 | (2.33) | (2%); Ore transferred for Pellets - (LT) | 11.47 | 8.10 | 3.37 | 42%; Average Domestic Realisation (Rs./T) | 5,488 | 4,973 | 515 | 10%; Iron ore Sales | 5,754 | 5,330 | 424 | 8%; Other Sales | 884 | 931 | (47) | (5%); Revenue from Operations | 6,638 | 6,261 | 377 | 6%; Interest Income | 254 | 177 | 77 | 44%
- p9 [financial_data]: The company’s Q2 FY27 results show near-flat top-line but material profit compression: Revenue from Operations declined 2% QoQ to Rs.6,638 Cr (Total Income Rs.7,132 Cr, -0.1%) while Total Expenses rose 9% to Rs.4,872 Cr, which pushed EBITDA down to Rs.2,436 Cr (37% margin) from Rs.2,817 Cr (41%) and PAT down 17% to Rs.1,667 Cr. Margin pressure is concentrated in operational and processing costs — Operational Expenses increased to Rs.1,948 Cr (+8%) and Pellets job-work expenses jumped to Rs.430 Cr (+73%) despite a decline in royalty-related outflows, indicating higher production/processing cost
  - table 'Performance of FY27 (Q2) v/s FY27 (Q1)' (Rs. Crore): Particulars | 2026-27 (Q2) | 2026-27 (Q1) | Variance | (%) :: Iron Ore Production (LT) | 121.55 | 151.17 | (29.62) | (20%); Iron Ore Sales (LT) | 104.83 | 117.30 | (12.47) | (11%); Ore transferred for Pellets - (LT) | 11.47 | 8.19 | 3.28 | 40%; Average Domestic Realisation (Rs./T) | 5,488 | 5,548 | (60) | (1%); Iron ore Sales | 5,754 | 6,508 | (754) | (12%); Other Sales | 884 | 287 | 597 | 208%; Revenue from Operations | 6,638 | 6,795 | (157) | (2%); Interest Income | 254 | 212 | 42 | 20%
- p10 [operating_metrics]: Quarterly iron ore production peaked at 162.72 LT in 2025-26 Q4, but totals declined to 151.17 LT in 2026-27 Q1 and further to 121.55 LT in Q2 as the two largest assets, KDL (64.71 → 40.95 LT) and BCH (57.48 → 35.80 LT), registered the biggest sequential drops. Smaller operations provided limited offset: KIOM rose from 20.97 to 26.38 LT while DIOM remained roughly flat (19.56 → 18.42 LT), leaving the aggregate contraction concentrated in KDL/BCH. The pattern reflects a pronounced Q4 peak in 2025-26 followed by a material pullback driven by the largest mines, implying near-term totals will depe
  - table 'Quarterly Iron Ore Production Trend' (Qty in LT): Asset | 2025-26 Q1 | 2025-26 Q2 | 2025-26 Q3 | 2025-26 Q4 | 2026-27 Q1 | 2026-27 Q2 :: KDL | 39.01 | 33.48 | 53.84 | 64.71 | 57.77 | 40.95; BCH | 42.86 | 32.42 | 51.44 | 57.48 | 54.69 | 35.80; DIOM | 17.28 | 15.46 | 17.77 | 19.56 | 17.14 | 18.42; KIOM | 20.79 | 20.72 | 23.79 | 20.97 | 21.57 | 26.38; Total | 119.94 | 102.08 | 146.84 | 162.72 | 151.17 | 121.55
- p11 [operating_metrics]: Quarterly iron ore sales peaked at 152.99 LT in Q4 2025-26 and then declined to 117.30 LT and 104.83 LT in Q1 and Q2 2026-27, a sharper post-peak fall than the earlier trough of 107.16 LT in Q2 2025-26. The Q4 2025-26 peak was concentrated in the two largest sources — KDL (52.46 LT) and BCH (52.68 LT) — which together accounted for the majority of the total, while AGPL contributed only 1.55 LT in that quarter. The drop into 2026-27 is broad-based: both KDL and BCH fell materially (to 36.57 LT and 34.74 LT in Q2 2026-27), indicating the volume contraction is driven by the largest suppliers rath
  - table 'Quarterly Iron Ore Sales Trend' (Qty in LT): Series | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 :: KDL | 40.71 | 37.66 | 46.31 | 52.46 | 44.53 | 36.57; BCH | 40.62 | 32.33 | 42.34 | 52.68 | 48.25 | 34.74; DIOM | 16.25 | 16.87 | 16.66 | 20.33 | 16.52 | 18.90; KIOM | 17.59 | 20.30 | 21.76 | 25.97 | 7.99 | 14.62; AGPL |  |  |  | 1.55 |  | ; Total | 115.17 | 107.16 | 127.07 | 152.99 | 117.30 | 104.83
- p12 [operating_metrics]: Average domestic iron ore prices show a trough in 2025-26 Q3 with the overall AVG at 4,681, after which prices recovered into 2026-27 driven primarily by a sharper rebound in LUMP (from 5,441 in Q3 2025-26 to 6,540 in Q1 2026-27) versus FINES (which rose more modestly to 4,991). The differential between LUMP and FINES widened materially in early 2026-27, lifting the AVG to 5,548 in Q1 2026-27 before a small decline to 5,488 in Q2 2026-27. This pattern implies the recovery in headline prices was concentrated in higher-quality (LUMP) product rather than across-the-board strength in fines.
  - table 'Average Domestic Price of Iron Ore (Overall)' (Rs. per Ton): Series | Q1 | Q2 | Q3 | Q4 | Q1 | Q2 :: LUMP | 6,424 | 5,695 | 5,441 | 5,610 | 6,540 | 6,255; FINES | 4,745 | 4,528 | 4,206 | 4,248 | 4,991 | 4,991; AVG | 5,353 | 4,973 | 4,681 | 4,759 | 5,548 | 5,488
- p13 [corporate_structure]: The company's top 25 shareholders controlled 75.14% of equity as of 30-09-2026, with the President of India alone holding 5344900713 shares (60.79%), indicating an extremely concentrated sovereign stake that materially limits free float. Outside the sovereign holding, large domestic institutions (LIC: 327495896 shares, 3.73%; SBI Life: 79852737 shares, 0.91%) and global/passive investors (multiple Vanguard mandates, Robeco, iShares, CPP) form a long tail of sub-1% positions, implying index-driven ownership dominates marginal liquidity. This ownership mix reduces takeover risk but concentrates 
  - table 'Details of Top 25 Shareholders as on 30-09-2026' (): Sl. No. | Shareholder | No. of Shares | % Holding :: 1 | PRESIDENT OF INDIA | 5344900713 | 60.79; 2 | LIFE INSURANCE CORPORATION OF INDIA - P & GS Fund | 327495896 | 3.73; 3 | SBI QUANT FUND | 111448795 | 1.27; 4 | SBI LIFE INSURANCE CO. LTD | 79852737 | 0.91; 5 | EDELWEISS TRUSTEESHIP CO LTD AC- EDELWEISS MF AC- EDELWEISS MID CAP FUND | 70768643 | 0.8; 6 | ADITYA BIRLA SUN LIFE MUTUAL FUND - APEX HYBRID LONG-SHORT FUND | 61491436 | 0.7; 7 | VANGUARD TOTAL INTERNATIONAL STOCK INDEX FUND | 50792460 | 0.58; 8 | VANGUARD EMERGING MARKETS STOCK INDEX FUND, A SERIES OF VANGUARD INTERNATIONAL EQUITY INDEX FUNDS | 48874786 | 0.56
- p14 [corporate_structure]: Total investments of the group are heavily concentrated in Legacy Iron Ore (92.84%, Rs. 443.34 cr) and ICVL (25.94%, Rs. 378.86 cr), which together account for a substantial portion of the disclosed Rs. 1,419.98 crore portfolio. The remainder is split between large JV stakes (NCL 51% at Rs. 402.99 cr; BRPL 52% at Rs. 152.67 cr), a fully-owned finance entity (NCF 100% at Rs. 2 cr) and several small/strategic holdings (Krishnapatnam Rly Co. Ltd 6.40% at Rs. 40 cr; KVSL 100% at Rs. 0.10 cr). Management flags JKMDC as "(*) Investment derated," indicating a valuation or recognition adjustment, whil
  - table 'Investments in Subsidiaries, JVs & Associates' (Rs. cr): Entity | Ownership | Investment (Rs. cr) :: JKMDC (*) | 95.86% | ; NCL | 51% | Rs. 402.99 cr; BRPL | 52% | Rs. 152.67 cr; NCF | 100% | Rs. 2 cr; KVSL | 100% | Rs. 0.10 cr; Krishnapatnam Rly Co. Ltd | 6.40% | Rs. 40 cr; ICVL | 25.94% | Rs. 378.86 cr; Legacy Iron Ore | 92.84% | Rs. 443.34 cr

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-01 [NMDC November 2026 Production and Sales Update; +0.7/-0.0]: NMDC Ltd announced its operational performance for November 2026. The company's iron ore production for November 2026 reached 6.01 million tonnes (MT), which is an increase compared to the 5.01 MT produced in November 2025. Total sales for November 2026 were reported at 4.52 MT.
- 2026-11-20 [Landslide at NMDC Mining Waste Dump; +0.0/-0.9]: A landslide in Chhattisgarh led to the collapse of an NMDC mining waste dump, causing disruption to the road leading to Lava village. This incident highlights operational risks and potential environmental or logistical challenges for the company.
- 2026-11-17 [Pellet Capacity Expansion; +0.85/-0.05]: NMDC Ltd has announced plans to significantly scale up its pellet production capacity to 24 million tonnes per annum. This indicates a strategic move towards expanding its manufacturing capabilities and potentially increasing its market share in the pellet segment.
- 2026-11-13 [Quarterly Financial Performance and Disclosure; +0.0/-0.9]: NMDC Ltd. has reported a decline in its quarterly profit for the period ending September 30, 2026, which has resulted in a fall in its stock price. The company has also made the required newspaper publication of these unaudited financial results for the quarter and half-year.
- 2026-11-12 [NMDC Q2 Financial Results (2026-27); +0.1/-0.1]: NMDC Ltd reported its consolidated financial results for the second quarter (Q2) of the 2026-27 fiscal year. The company's consolidated revenue from operations for Q2 was 66.38 billion rupees. The consolidated net profit after tax (PAT) for the same quarter stood at 16.69 billion rupees.
- 2026-11-10 [NMDC Explores Russian Lithium Investments and Global Critical Mineral Acquisitions; +0.45/-0.25]: NMDC Ltd. is engaged in preliminary talks with Russia's state nuclear firm Rosatom and other Russian companies to invest in Russian lithium projects. This initiative is part of India's broader strategy to secure critical mineral supplies for its burgeoning battery and electric vehicle industries. NMDC officials visited Russia for discussions, aiming to explore lithium mining and processing opportu
- 2026-11-02 [October 2026 Iron Ore Production and Sales Update; +0.0/-0.0]: NMDC reported its total iron ore production for October 2026 as 5.04 million tonnes (MT) and sales as 3.44 million tonnes (MT). This is a factual operational update.
- 2026-10-19 [NMDC Halts Nickel Mining and Acquisition Plans; +0.0/-0.4]: NMDC Ltd. has put its planned foray into nickel mining and overseas asset acquisitions on hold. This decision is primarily driven by global oversupply concerns, particularly from Indonesia, which accounts for over 60% of global nickel output. The International Nickel Study Group forecasts a market surplus by 2026, reversing earlier deficit predictions. NMDC also failed to secure meetings with Russ
- 2026-10-13 [Board of Directors Appointments; +0.1/-0.0]: NMDC Limited announced changes in its Directorate with the appointment of two new Government Directors. Shri Vinod Kumar Tripathi, Joint Secretary, Ministry of Steel, was appointed to the Board, replacing Shri Abhijit Narendra. Shri Tripathi, an IRSE (1995) officer and IIT Roorkee graduate, brings extensive experience in administration, management, and engineering from his roles in the Ministry of
- 2026-10-01 [NMDC Dividend Announcement & Stock Performance; +0.65/-0.15]: NMDC announced a final dividend of Re 1 per share for the financial year 2025-26, with October 5 set as the record date. This is in addition to an interim dividend of Rs 2.50 per share already paid for FY2025-26. The company has a history of paying dividends, with a yield of 3.27% for 2026. While the stock has experienced short-term declines (6.35% in one week, 6.70% in one month, 8% in 2026), it 
- 2026-10-01 [September Production and Sales Figures; +0.2/-0.0]: NMDC reported its operational performance for September, with total production reaching 4.04 million tonnes (MT) and sales amounting to 3.51 million tonnes (MT).
- 2026-10-01 [September Production and Sales Figures; +0.0/-0.0]: NMDC Ltd. reported its operational performance for September, with total production reaching 4.04 million tonnes (MT) and sales amounting to 3.51 million tonnes (MT).
- 2026-09-30 [68th Annual General Meeting Voting Results; +0.0/-0.0]: NMDC Limited announced the details of the voting results from its 68th Annual General Meeting (AGM) held on September 28, 2026. The announcement includes the Consolidated Scrutinizer's Report, with the full text document available via the original source.
- 2026-09-29 [Closure of Trading Window; +0.0/-0.0]: NMDC Limited has formally announced the closure of its trading window. This is a standard regulatory compliance procedure, typically enacted to prevent insider trading before the release of price-sensitive information, such as financial results. The provided text confirms the intimation was published by NMDC Limited, but the detailed content of the announcement is not available.
- 2026-09-28 [68th Annual General Meeting (AGM); +0.0/-0.0]: NMDC Limited held its 68th Annual General Meeting (AGM) on September 28, 2026. While the event and its proceedings were announced, the detailed text versions of the live updates and meeting minutes are not available in the provided snippets.
- 2026-09-28 [Commissioning of New Iron Ore Processing Facilities; +0.9/-0.0]: NMDC Limited has commissioned a significant new project in Bastar, Chhattisgarh, comprising an Iron Ore Processing Plant, a Slurry Pipeline, and a Pellet Plant. This strategic expansion involved a substantial investment of ₹5,427 crore and is expected to enhance the company's operational capabilities and processing capacity for iron ore.
- 2026-09-18 [NMDC Co-hosts CVC Vigilance Training Program; +0.1/-0.0]: NMDC Limited's Vigilance Department co-hosted a 'Training of Trainers Programme' with the Central Vigilance Commission (CVC) on September 17, 2026, in Hyderabad. The program focused on 'Master Circulars and Vigilance Manual 2026' for Vigilance Officers from South Zone organizations. NMDC's CVO, Shri C. Neelakanta Reddy, was present and emphasized the importance of the CVC Master Circulars and Vigi

## 9. Manager comments (DB `company_comment`, read only)

**2026-12-08 (SCTR_0008, Manu)**

Largest iron ore producer with net cash, but production (+19%) is outrunning sales (-2%); receivables are concentrated in RINL and NMDC Steel. Net cash and positive free cash flow; the realisation fall has stopped. Sales are not following production; inventory is +61% since March; receivables are concentrated in RINL and NMDC Steel. The reason, as per the management, is that railway rakes and dispatch capacity have periodically limited how much ore NMDC can move from mines to customers. Another reason is the increasing share of Captive mining by steelmakers, which reduces the dependency on NMDC

**2026-09-16 (SCTR_0008, Manu)**

NMDC is mining more ore than it can sell, and the tape is pricing the gap rather than the ramp. Q1 FY27 production was 15.1 mt against sales of 11.7 mt - output up 26 percent, offtake up 1.8 percent - leaving revenue up about 2 percent and EBITDA flat on higher royalty and costs, at an average realisation of Rs 5,548/t and lump at Rs 6,540/t. The volume story is real - August output 4.07 mt, up 21 percent, taking 5M FY27 to 23.23 mt with record months at Kirandul, Bacheli and Donimalai - and brokers underwrite roughly 60 mt by FY28 off Deposits 4 and 13, the Kirandul-Jagdalpur line doubling, an environmental clearance push toward 100 mtpa and a Rs 3,000 cr blending hub at Vizag on about 1,100 acres. Mix helps: pellets to 3-3.3 mt in FY27 from 2.4 mt at 42-43 percent EBITDA margins versus about 29 percent blended, plus Tokisud coal commissioning this quarter and Rohne coking coal at about 2 mt from FY28, roughly Rs 5,000 cr of revenue over three years. Parliament's MMDR amendment on 19 August extinguished the Rs 15,786 cr Karnataka retrospective tax claim outright. Against that, two price cuts totalling over 7 percent in July-August left ore below Q2 FY26 averages with more pressure expected from higher domestic supply and slower steel capacity additions, the shares sit about 14 percent off their 52-week high, ICICI Securities has cut its target, and capex of Rs 6,000 cr in FY27 stepping to Rs 7,000-10,000 cr a year through FY30 lands on an operating margin already down from 47.5 percent in FY22 to 27.4 percent. There is no Q1 FY27 concall on file, so management's own account of the offtake shortfall and its framing of risk are both absent - brokers and the tape are the only voices here. The two stored reports, Systematix at Rs 112 on 15 August and Motilal Oswal at Rs 98 on 7 August, are both Buy on 6.5-6.7x FY28 EV/EBITDA with net cash added back, and both name seaborne price weakness as the shared downside; the full street runs the other way, 10 of 23 recommendations at sell against 9 at buy, with sells rising over three months. At 9.7x trailing against a 21.6x median and 8.6x forward, up 8.8 percent over a year and 16.9 percent YTD, cheapness is the whole thesis. Hold - upgrade only when quarterly offtake catches production or iron ore prices stop falling.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- metal: sector config not ported yet; use the KPI table in `metal_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

