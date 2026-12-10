# MOIL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); qs (target_period Q1FY27 (not Q2FY27)); qs_as_of (as_of 2026-09-07 before results_cutoff)

**Moil Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/MOIL/`.

- **metal** (SCTR_0008): held, start weight 6.70%; sub-sector **Manganese** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 4,483 cr; rank (trading universe) 887; GICS Steel; last results 2026-11-02.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,436 cr | 445 cr | 31.0 | 377 cr | 16.02 | 15.2 | 0.00 | 360 cr | 130 cr |
| 2023 | 1,342 cr | 258 cr | 19.2 | 251 cr | 12.31 | 11.4 | 0.00 | 212 cr | -33 cr |
| 2024 | 1,449 cr | 293 cr | 20.2 | 293 cr | 14.43 | 12.5 | 0.00 | 253 cr | -52 cr |
| 2025 | 1,585 cr | 375 cr | 23.7 | 382 cr | 18.77 | 15.0 | 0.00 | 434 cr | 137 cr |
| 2026 | 1,473 cr | 248 cr | 16.8 | 267 cr | 13.15 | 10.0 | 0.00 | 157 cr | -140 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 295 cr; 1y / 3y TTM NI CAGR -2.106 / 3.171; quality comment: valid data
- Net cash Rs 756 cr at 31-Mar-26 (total debt 0 - cash 756, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 786 cr at 30-Sep-26. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 1.65; P/E 15.2 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 12.0 / 9.5
- Estimates: FY1 revenue growth 17.895; FY1 / FY2 EPS growth 27.100 / 60.007
- Price: close 220.31; change 1m / 3m / 6m / 1y 2.9% / -12.0% / -25.5% / -34.9%; distance from 52-week high -43.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 64.68% (0.00 pp), MF 2.36% (-0.07 pp), FII 1.52% (-2.21 pp), pledged n/a%
- Street: 3 recommendations, buy ratio 0.666666666666667 (3m ago 0.666666666666667)
- Quant percentiles: quality 42.6579, STG 37.3609, LTG 13.6983, value 85.4487, RS 1y 3.5978, momentum 4.9951; bottom-quintile: ltg [cutoff: 0.638753, got: 0.591249], rs1yr [cutoff: 0.7344, got: 0.5397], momentum [cutoff: 0.70165, got: 0.5], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 2.3646],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 2.3646],       change_6m [cutoff: -0.21094, got: -0.2548], change_12m [cutoff: -0.26923, got: -0.3493], 52wk_dist [cutoff: -0.3603, got: -0.4342], in_psu, ltg_score [cutoff: 0.638753, got: 0.591249], rs1yr_score [cutoff: 0.7344, got: 0.5397], momentum_score [cutoff: 0.70165, got: 0.5], .
Liquidity: avg Rs 12.7461 cr/day; % days 100; one-mil % 0.7846; max 2.2201.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/MOIL/quarterly.csv` <- https://www.screener.in/company/MOIL/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 292.0 | -16.0 | 79.0 | 27.0 | 27.0 | 68.0 | 50.0 | 2.46 |
| Dec 2024 | 367.0 | 20.0 | 95.0 | 26.0 | 33.0 | 89.0 | 64.0 | 3.13 |
| Mar 2025 | 433.0 | 4.0 | 140.0 | 32.0 | 25.0 | 125.0 | 116.0 | 5.68 |
| Jun 2025 | 348.0 | -29.0 | 79.0 | 23.0 | 22.0 | 64.0 | 52.0 | 2.53 |
| Sep 2025 | 333.0 | 14.0 | 100.0 | 30.0 | 30.0 | 90.0 | 70.0 | 3.46 |
| Dec 2025 | 348.0 | -5.0 | 97.0 | 28.0 | 17.0 | 70.0 | 53.0 | 2.6 |
| Mar 2026 | 444.0 | 3.0 | 139.0 | 31.0 | 23.0 | 114.0 | 93.0 | 4.55 |
| Jun 2026 | 371.0 | 7.0 | 136.0 | 37.0 | 20.0 | 112.0 | 88.0 | 4.31 |
| Sep 2026 | 369.0 | 11.0 | 110.0 | 30.0 | 16.0 | 77.0 | 62.0 | 3.04 |

## 3. Return since the last rebalance

- metal: -5.9% (2026-09-16 -> 2026-12-03); vs benchmark 1.3 pp; contribution -0.4 pp; peers (0) %; sub-sector  pp; stock-specific  pp  [source: metal_tracker\rebalance_2026Q4\data\returns_SCTR_0008.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/MOIL/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/MOIL/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: CHECK: analyst/investor meet, not a results call; 0 mention(s) of Q2FY27). Investors and analysts meet on 26-Nov-2026 (filed 30-Nov), not a results call; covers H1 FY27 production. Use, labelled as a meet.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-09-07 (target Q1FY27); **QS 8.2**; no previous file; NA: mgs, rss; caps: Excluded from composite (NA — source absent): MGS, RSS — qs_weighted averaged over 4 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA**
- no concall score found for MOIL

**RSS (risks from the call): NA**
- no concall score found for MOIL

**BOS (brokers' opinion): 7**
- Broker reiterates Buy with a specific PT of Rs. 360 vs CMP Rs. 282, anchored to EV/EBITDA multiples of 6.7x/5.4x for FY27E/FY28E
- Named capacity catalysts: high-speed shaft capex at Gumgaon and Balaghat underway to support ramp-up
- Clear medium-term production target to lift manganese ore output toward ~3.5 mt by 2030 from ~2 mt currently, backed by a 92.6 mt resource base
- Balance sheet supports execution — net-debt-free with ~Rs. 726.7 crore cash-in-hand to fund capex
- Near-term operating evidence aligns with the thesis: Q1FY27 blended realization Rs. 9,754/tonne and EBITDA/tonne Rs. 3,679 with margin recovery, though the primary trigger is medium-term execution rather than a dated near-term event

**BRS (brokers' risks): 8**
- Most material risk flagged is execution and sales conversion: Q1FY27 production 0.51 mt vs sales 0.37 mt, indicating potential conversion constraints even as production rises
- Commodity price exposure (“limited price control”) makes earnings sensitive to sustaining blended realizations and ASP recovery
- Financing and balance-sheet risks are low — broker highlights net-debt-free status and ~Rs. 726.7 crore cash, mitigating expansion risk
- No governance, fraud, or regulator enforcement actions flagged by the broker; sentiment remains aligned on Buy with no rating divergence
- Policy/wage/geopolitical risks are noted (“adverse government regulations”, “wage revision”, “geopolitical volatility”) but treated as generic background rather than thesis-breaking

**NPS (news positives): 8**
- Q1 FY27 results article (margin +0.9) reports PAT up 70% YoY to ₹87.62 crore, PBT up 75%, revenue from operations up 7% to ₹370.88 crore, and NSR up 10%, beating market expectations on higher realizations and inventory gains
- Share price jumped 11.07% to ₹304.5 in the most active session in over two years, indicating strong market validation of the results
- Systematix Institutional Equities reiterated a 'buy' rating alongside the results, reinforcing the positive read-through
- Duplicate reports of the same Q1 FY27 beat were treated as one underlying event (deduplicated) per the rubric

**NNS (news negatives): 10**
- No articles met the negative-margin filter (margin ≤ −0.2) — the NNS candidate pool is empty for this window
- No enforcement actions (CBI/IT/SEBI/ED), fraud/accounting allegations, or default/bankruptcy references appear in any theme_details
- Neutral items on price continuation for September 2026 are administrative and do not indicate any adverse development
- Production update (508,000 MT in Apr–Jun 2026) and neutral-tone June quarter result snippets do not report misses, disputes, or guidance cuts

## 6. Broker reports (S3 `aiBrokerReport_output/MOIL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Systematix Shares and Stocks (India) Limited, 2026-11-03** (Q2FY27): Buy; TP 307 (previous 341); CMP 222  [`Main_MOIL_Q2FY27_30643c73c55a787b854a4921.json`]

Thesis: MOIL's near-term recovery is driven by a visible sales rebound and higher blended realisations, with 2QFY27 revenue of Rs 3.69bn and blended realisation of Rs 9,025/t supporting the uptick. Reported EBITDA for the quarter was Rs 1.10bn, and management's mine expansion plans plus a strong balance sheet underpin the medium-term growth case. The analyst valuation uses an 8x September'28 EV/EBITDA to arrive at a revised TP of Rs 307/share, after cutting FY27E/FY28E EBITDA estimates by 5%/4%. Maintain Buy as the call is conditional on successful execution of ramp-ups and cost control rather than on an already-proven structural earnings inflection.

Catalysts: Successful execution of ongoing mine expansions; Ramp-up in production toward management's FY27 target; Sustained improvement in MnO realisations; Higher sales volumes and better product mix; Operating-cost control that restores EBITDA margins

Risks: Project delays; Weaker MnO prices; Elevated operating costs; Failure to achieve production ramp-up to management's FY27 target

Q1FY27 reports (for TP changes): Mirae Asset Sharekhan: Buy TP 360

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/MOIL/Q2FY27/PPT_MOIL_Q2FY27_f78642dd247736352e7b69ac.json` (31 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=937c2ea9-bd76-4325-afc7-b2d761251463.pdf). Check the deck type on the cover before citing it as results.
- p4 [strategic_overview]: MOIL's historical timeline links early exploration in 1899 and progressive industrial investments (EMD plant 1991; ferro-manganese plant 1998) with a highest-ever output of 1.9 million tonnes in 2026, showing a long-term capacity build-out. The sequence of ownership and status changes — balance stake acquisition making MOIL fully state-owned in 1977, Miniratna Category-I in 2008, Schedule 'A' in 2014, and a public listing in 2010 — indicates a shift from state consolidation toward greater operational autonomy and market exposure that precedes the production peak. Together, the timeline suggest
  - table 'A HISTORY OF GROWTH' (): Year | Event :: 1899 | Central Prospecting Syndicate explores manganese at Munsar; 1908 | CPMO formed; mines in Nagpur, Bhandara, Balaghat; 1962 | Manganese Ore (India) Limited incorporated on 22 June 1962; 1977 | Balance stake acquired; MOIL fully state-owned; 1991 | India's only EMD plant commissioned; 1998 | Ferro manganese plant set up at Balaghat; 2008 | Miniratna Category-I status conferred; 2010 | Renamed MOIL Limited; listed on NSE and BSE
- p6 [operating_metrics]: MOIL operates 10 manganese mines (6 in Maharashtra, 4 in Madhya Pradesh) and the portfolio is skewed toward underground extraction (7 underground vs 3 opencast), implying a heavier reliance on deeper, higher‑intensity mining which typically drives different cost and capex profiles than opencast operations. The head office in MOIL Bhawan, Nagpur sits adjacent to the Maharashtra cluster (Nagpur and Bhandara districts), concentrating management and logistical oversight near the larger state cluster and likely simplifying coordination for six local mines. The slide’s map is indicative and not to s
  - table 'Mine locations and mining method' (): Mine | Method :: Ukwa | UNDERGROUND; Balaghat | UNDERGROUND; Sitapatore | OPENCAST; Tirodi | OPENCAST; Chikla | UNDERGROUND; Dongri Buzurg | OPENCAST; Kandri | UNDERGROUND; Munsar | UNDERGROUND
  - table 'Summary' (): Metric | Value | Notes :: Operating manganese mines | 10 | ; Mines in Maharashtra | 6 | Nagpur and Bhandara districts; Mines in Madhya Pradesh | 4 | Balaghat district; Head office | MOIL Bhawan, Nagpur | ; underground | 7 | ; opencast | 3 | 
- p7 [financial_data]: MOIL's majority government ownership (Government of India 53.35%) sits alongside a substantial balance sheet — total assets of ₹3,206 cr and net worth of ₹2,709 cr — indicating state control with a solid capital base that supports operations. The company’s 32.42% EBITDA margin, coupled with an average annual return to shareholders of ₹342 cr over the last 10 years, suggests strong cash-generative performance relative to its asset base despite majority public ownership.
  - table 'Key Financials' (): Metric | Value :: Total assets | ₹3,206 cr; Net worth | ₹2,709 cr; EBITDA margin on total income | 32.42%; Average Annual Return to the shareholders in last 10 years | ₹342 cr
- p8 [corporate_structure]: Board of Directors shows a leadership mix where Shri V Suresh's sector depth in steel and mines is complemented by Shri Rakesh Tumane's finance and strategy expertise and Smt. Rashmi Singh's commercial and go-to-market experience, implying comprehensive coverage across operations, finance and sales. That distribution suggests management can simultaneously pursue production/technical execution and commercial optimisation without an obvious single-point capability gap. The combination reduces execution risk for capex or market-facing initiatives by pairing sector knowledge with financial control
- p9 [corporate_structure]: MOIL's Board of Directors blends government nominees and independent directors, implying policy-aligned oversight alongside commercial expertise that should shape strategic choices between public objectives and market execution. Two of the four visible members are nominee directors (Govt. of India and Govt. of Maharashtra) with IES/IAS backgrounds—bringing macro-policy and administrative strength—while the independent directors supply marketing, commercial and legal experience, a complementary mix for regulatory navigation and operational scaling. The visible composition suggests a board likel
- p10 [other]: Manganese ore's demand is overwhelmingly metallurgical — 95-96% versus just 4-5% non‑metallurgical — indicating steelmaking and alloys dominate consumption. Within the metallurgical bucket, manganese alloys (90-91%) drive most use and are skewed toward silico manganese (60-65%) over ferro manganese (25-30%), implying alloy production is weighted to silicon-bearing grades. Non‑metallurgical applications (dry cell, chemicals, others) remain a small but distinct demand pool that could provide limited diversification away from steel-related cycles.
- p11 [operating_metrics]: Global manganese market is tightly polarized: African supply (led by South Africa's 7.6 Mt, 38% of world output) sits separately from Asian demand (China receives ~29 Mt of ore imports, ~70% of imports), creating a clear supply–demand geography. The projection of 20 Mt world mine output in 2025e alongside South Africa's dominant production (7,600 thousand tonnes) and large export role (~23. in exporters) implies seaborne flows are concentrated through a few African suppliers. India’s 6.9 Mt of ore imports in 2024 (the world’s #2 importer) underscores how a small set of importers in Asia drive 
  - table 'Key facts' (): Value | Text :: 20 Mt | World mine output in 2025e (Mn content); 38% | South Africa's share of world output (7.6 Mt); ~70% | Of world ore imports go to China (~29 Mt, 2024); 6.9 Mt | India's ore imports in 2024, the world's #2 importer
  - table 'Top producers, 2025e' (Thousand tonnes, Mn content): Country | Thousand tonnes, Mn content :: South Africa | 7,600; Gabon | 5,000; Ghana | 2,000; Australia | 1,600; Brazil | 800; India | 790; China | 700; Côte d’Ivoire | 350
- p12 [operating_metrics]: India's manganese market remains import-dependent: domestic production of 3.9 Mt covers only a third of FY25-26 consumption (10.8 Mt), leaving 6.9 Mt (about 64% of consumption) to imports — a shortfall that contributed to a 40% jump in H1 FY27 imports (4.05 vs 2.89 Mt). MOIL, supplying 1.91 Mt (~47% of national output) and growing from 1.80 Mt in FY24-25, is the primary domestic lever reducing reliance on imports while Sandur's smaller base (0.59 Mt) also expanded; aggregate domestic production has risen from 2.83 Mt in FY22-23 to 3.90 Mt in FY25-26, showing meaningful supply-side ramp but not
  - table 'Key metrics — FY 2025-26' (Mt): Domestic Mn ore production | Mn ore consumed in FY 2025-26 | Imported (share of consumption) | Imports in H1 FY27 | World rank :: 3.9 Mt domestic Mn ore production, FY 2025-26 | 10.8 Mt Mn ore consumed in FY 2025-26 | 6.9 Mt imported, about 64% of consumption | +40% imports in H1 FY27: 4.05 vs 2.89 Mt | 6th India's rank in world output, 2025e
  - table 'Who mines India’s manganese, FY 2025-26' (Mt): Miner | Output | Notes :: MOIL | 1.91 Mt | Maharashtra & MP; +5.8% vs FY25; MOIL ≈ 47% of India’s output; Sandur Manganese | 0.59 Mt | Karnataka (Ballari); +16% vs FY25; Others | ~1.4 Mt | Tata Steel · RBSSD & FN Das
- p13 [operating_metrics]: MOIL's production ramp materially outpaced sales growth — production rose +55% from 1.23 Mt in FY22 to 1.91 Mt in FY26 while sales rose +31% from 1.21 Mt to 1.59 Mt, creating a meaningful divergence by FY26. The widening absolute gap (0.32 Mt in FY26) coupled with a sales dip in FY23 (1.18 Mt) despite rising production points to inventory build or timing differences in off-take, which could pressure working capital if not converted to sales. Continued production increases through FY24–FY26 (1.76 → 1.80 → 1.91 Mt) suggest an operational ramp or higher utilization that will need matching sales a
- p14 [financial_data]: MOIL's net worth increased 26.5% since 2021-22 while FY2025-26 total income (₹1,566 Cr) slightly exceeded revenue (₹1,473 Cr), indicating balance-sheet growth accompanied by sustained top-line scale. FY2025-26 EBITDA of ₹508 Cr, in conjunction with the proximity of total income and revenue, points to meaningful operating profitability that likely supported the equity build-up. The net worth progression from ₹2,142 Cr in 2021-22 to ₹2,709 Cr in 2025-26 demonstrates consistent capital accumulation across the period, strengthening capacity for reinvestment or balance-sheet deleveraging going forw
  - table 'Key metrics FY 2025-26' (₹ Cr): Metric | Period | Value :: Total income | FY 2025-26 | ₹1,566 Cr; Revenue | FY 2025-26 | ₹1,473 Cr; EBITDA | FY 2025-26 | ₹508 Cr
- p15 [financial_data]: MOIL's FY26-27 expected capex of ₹400 Cr is 22.8% higher YoY than FY25-26's ₹325 Cr and represents a 51.1% increase since 2021-22, indicating management is accelerating investment beyond the prior trend. The historical actual capex rose from ₹215.58 Cr in 2021-22 to ₹325.79 Cr in 2025-26 before the planned step-up to ₹400 Cr, implying a deliberate front‑loading of spend rather than steady annual growth. Given the displayed CAGR of 10.9% for 2021-22 to 2025-26, the 2026-27 projection is a clear inflection versus the prior mid-single-digit annual rises and will be the primary driver of capital i
  - table 'Key capex metrics' (₹ Cr): Metric | Value :: Capex | FY 2025-26 | ₹325 Cr; Capex | FY 2026-27 (Expected) | ₹400 Cr; YoY (FY 2026-27 expected vs FY 2025-26) | ▲ 22.8% YoY; Growth | FY 2021-22 to 2025-26 | +51.1%; CAGR | 10.9%
- p16 [financial_data]: MOIL's H1 (Apr–Sep'26) results show sales and revenue growth materially outpacing production — sales rose to 7.78 Lakh MT (+9.61% vs CPLY) and revenue to ₹740 Cr (+9.00%) while production increased only 1.77% to 9.61 Lakh MT, implying improved offtake or inventory drawdown that funded top-line expansion. That stronger demand conversion coincided with meaningful margin expansion: EBITDA margin reached 36.27% (+15.14% vs CPLY) and total income grew to ₹776 Cr (+6.00%), signalling operating leverage or a favorable mix/realisation environment. The gap between modest production growth and much stro
  - table 'Production of Mn Ore' (Lakh MT): Value | Unit | Change vs CPLY :: 9.61 | Lakh MT | 1.77% vs CPLY
  - table 'Sale of Mn Ore' (Lakh MT): Value | Unit | Change vs CPLY :: 7.78 | Lakh MT | 9.61% vs CPLY
- p17 [operating_metrics]: India's steel sector shows manganese ore demand rising from 11 MT in 2025-26 to 15 MT by 2030 and 34 MT by 2047, implying roughly a three-fold expansion in ore needs by 2047 that will materially increase raw-material requirements. Finished steel consumption and capacity are expanding in parallel — finished consumption reaches 237 MT in 2030 and 505 MT by 2047 while crude capacity grows from 220 MT (2025-26) to 294 MT in 2030 and 604 MT in 2047 — creating clear supply-side pressure on manganese given FY2025-26 usage was only 10.8 MT (3.9 MT domestic, 6.9 MT imported). With consumption per perso
  - table 'Manganese ore demand' (million tonnes per year): Year | Manganese ore demand :: 2025-26 | 11; 2030 | 15; 2035 | 22; 2040 | 28; 2047 | 34
  - table 'Key steel metrics (2025-26 → 2030 → 2047)' (): Metric | 2030 | 2025-26 | 2047 :: Crude steel capacity | 294 MT | 2025-26: 220 | 2047: 604 MT; Crude steel production | 250 MT | 2025-26: 170 | 2047: 531 MT; Finished steel consumption | 237 MT | 2025-26: 164 | 2047: 505 MT; Consumption per person | 158 kg | 2025-26: 116 | 2047: 302 kg
- p18 [operating_metrics]: MOIL plans to lift production from 25.85 lakh tonnes in 2026-27 to 35 lakh tonnes by 2029-30, a +9.15 lakh tonne (+35%) increase that reaches its stated 3.5 Mt target as domestic manganese demand expands. The ramp is back-end weighted — interim increases of +3.15 (12.2%), +2.00 (6.9%) and then +4.00 (12.9%) indicate most incremental output is scheduled in the final year rather than a steady annual cadence, implying execution risk is concentrated toward 2029-30. Against India’s demand rising from 10.8 MT to 15 MT by 2030, MOIL’s 3.5 MT target would lift its market share from 17% to 23%, improvi
  - table 'Key production callouts' (): Value | Note :: +9.15 | lakh tonnes more by 2029-30; +35% | growth over 2026-27 production; 3.5 Mt | 35 lakh tonnes: our production goal
- p19 [strategic_overview]: MOIL's six strategic focus areas — Production & Depth, Smart Mining, Quality & Value, Diversification, Global Presence and Green Mining — signal a coordinated push to convert its ore base into higher-value, lower-carbon and exportable products that should bolster margins and resilience. Prioritising deeper exploration and beneficiation alongside digitalisation implies management is targeting both volume capture and unit-cost reduction, which together support margin expansion and improved cash generation potential. At the same time, diversification into copper/nickel and overseas battery-grade 
- p20 [strategic_overview]: MOIL's 'Mining deeper, safer and smarter' agenda links mechanised development, new shaft-sinking contracts and a transition from Cut-and-Fill to Long Hole Open Stope methods, indicating management is prioritising access to deeper ore and mechanisation to generate operational leverage. Coupling method change with a push to 'Mining 5.0' via digitalisation and mechanisation should improve safety, increase recoverable reserves accessibility and create potential unit-cost tailwinds as deeper resources are brought online. The near-term value will depend on execution — shaft-sinking timelines and the
- p21 [strategic_overview]: MOIL's ‘Creating value beyond the mine’ program signals a clear strategic pivot toward downstream processing and resource optimisation, implying a move from raw ore sales to higher-value, potentially higher-margin products. Converting low-grade dumps and building beneficiation for manganese directly increase saleable output while overseas asset acquisitions target steel-making and battery-grade inputs, together broadening the company’s product mix and reducing single-commodity exposure. The 100% renewable energy commitment ties the initiative set to lower operating cost volatility and improved
  - table 'Key Initiatives (cards)' (): No. | Initiative | Description :: 5 | Low-grade to Value | Converting low-grade dumps into saleable products; 6 | Value addition to Manganese | Downstream Processing and Beneficiation Facilities for Higher-Grade Manganese Products.; 7 | Overseas Asset Acquisition | Acquiring overseas assets in steel-making, battery-grade and other minerals; 8 | 100% Renewable Energy | Moving towards 100% renewable energy usage
- p22 [strategic_overview]: MOIL's 'Strengthening foundations' agenda pairs administrative expansion (establishing a presence in GIFT City, Gujarat) with operational controls, indicating management is prioritizing governance and market-facing infrastructure ahead of any scale-up. Upgrading quality assessment systems and appointing best-in-market companies should tighten product/operations consistency and lower quality-related costs, while simultaneous focus on better working conditions and a start-up policy targets productivity and innovation that can support smoother operations and potential cost efficiencies. The four 
- p23 [operating_metrics]: MOIL's total reserves and resources reached 127 Mt as at 1 April 2026, 41% above the 90 Mt reported on 1 April 2020, with both reserves and resources rising materially (reserves: 32.81 Mt → 53.25 Mt; resources: 57.19 Mt → 73.75 Mt). The company reports 16.07 Mt added in FY 2024-25—the highest-ever year for exploratory core drilling—which directly supports the reported stock build and reduces near-term reserve-replacement risk. The balanced uplift across reserves and resources implies exploration success that should provide optionality for mine plans and near-term production growth rather than 
- p24 [operating_metrics]: MOIL's Environmental Clearance (EC) capacity will expand to 49.79 lakh tonnes, combining the 33.29 lakh t current base with 13.65 lakh t of expansions in process and 2.85 lakh t of additional EC applications, representing roughly a 50% increase over the current EC. The bulk of the in-process expansion is concentrated (13.65 lakh t / 13,65,304 tonnes) with Balaghat (+7,98,304 t) and Dongri Buz (+3,80,000 t) as the largest contributors, while the +2.85 lakh t of additional applications are driven primarily by Chikla (+2,00,000 t) and Tirodi (+85,000 t). If approvals progress as outlined for 26-2
  - table 'EC capacity components' (lakh t): Current EC capacity | Expansion under process | Additional EC to be applied | Total projected EC capacity :: 33.29 lakh t
EC capacity as on 01.10.2026 | 13.65 lakh t
Expansion under process in 26-27 | 2.85 lakh t
Additional EC to be applied in 26-27 | 49.79 lakh t
Total projected EC capacity
  - table 'Expansion under process in 26-27 (details)' (tonnes): Location | Addition :: Total | +13,65,304 tonnes a year; Balaghat | +7,98,304 t; Dongri Buz | +3,80,000 t; Ukwa | +96,000 t; Tirodi | +91,000 t
- p25 [pipeline_launches]: MOIL's shaft-sinking program centers on two near-complete high-speed shafts (Gumgaon 350 m; Balaghat 660 m) that together expand access to deeper reserves and materially support the company’s stated path to 3.5 Mt of output. At the same time, three ongoing projects — ventilation and sinking works at Dongri Buzurg (250 m / 260 m; 505 m) and Kandri (425 m) — address capacity, ventilation and safety, which should reduce operational constraints and sustain production life. Balaghat's 660 m depth is the standout metric, directly increasing reachable ore horizons and implying potential reserve addit
  - table 'NEARING COMPLETION — 2 shafts' (m): Project | Description | Depth :: Gumgaon Mine | High-speed vertical shaft | 350 m deep; Balaghat Mine | High-speed vertical shaft | 660 m deep
  - table 'ONGOING PROJECTS — 3 shafts' (m): Project | Description | Depth :: Dongri Buzurg | East & West ventilation shafts | 250 m / 260 m deep; Dongri Buzurg Mine | Shaft sinking | 505 m deep; Kandri Mine | Shaft sinking | 425 m deep
- ... 5 more slides not shown (budget 18 KB); read `stocks/MOIL/ppt/Q2FY27/PPT_MOIL_Q2FY27_f78642dd247736352e7b69ac.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-03 [Capacity-Led Growth and Upgraded Outlook; +0.85/-0.05]: Anand Rathi upgraded Moil Ltd from 'hold' to 'buy' and raised the price target from 270 to 280 rupees, citing capacity-led volume growth supported by enhanced environmental clearance. The brokerage also increased operating profit estimates by approximately 5.2%-5.3% for FY 2028/2029, highlighting factors such as the commissioning of a high-speed shaft and improving ore grade as key growth drivers.
- 2026-12-01 [Manganese Ore Price Revisions; +0.1/-0.6]: Moil Ltd. has announced price adjustments for its manganese ore products, effective December 1st. The company has decreased prices for ferro grades, SMGR grades, and fines by approximately 5%. However, prices for chemical grades, EMD (Electrolytic Manganese Dioxide), and EMD flakes will remain unchanged at their prevailing levels.
- 2026-11-02 [Q3 Financial Results and Dividend Announcement; +0.4/-0.0]: Moil Ltd announced its consolidated financial results for the September quarter, reporting a net profit of 617.7 million rupees and revenue from operations of 3.69 billion rupees. Concurrently, the company approved a dividend of 2.2 rupees per share.
- 2026-10-01 [Manganese Ore Price Increase; +0.85/-0.05]: Moil Ltd announced a 5% increase in the prices of all ferro grades of manganese ore with a manganese content of 44% and above. This price adjustment was effective as of October 1st.
- 2026-10-01 [Manganese Ore Price Increase; +0.85/-0.05]: Moil Ltd announced a 5% increase in the prices of all ferro grades of manganese ore with a manganese content of 44% and above. This price adjustment was effective as of October 1st.

## 9. Manager comments (DB `company_comment`, read only)

**2026-12-08 (SCTR_0008, Manu)**

Debt-free manganese miner on a low multiple, but Q2 realisation and EBITDA per tonne fell; inventory is still building

**2026-09-16 (SCTR_0008, Manu)**

PAT rose 70% to Rs 88 cr and PBT 75% on revenue up 7% to Rs 371 cr, NSR up 10%, blended realization Rs 9,754/tonne and EBITDA/tonne Rs 3,679, the beat driven by higher realizations and inventory gains. Production was 507,605 MT against sales of 369,049 MT - about 138,000 MT to stock - and that conversion gap is the most material risk the broker itself flags, alongside limited price control over a commodity. Forward, high-speed shaft capex at Gumgaon and Balaghat targets roughly 3.5 mt of ore by 2030 from about 2 mt now off a 92.6 mt resource base, funded from Rs 726.7 cr cash against no debt. The tape is clean - not one article cleared the negative filter in the 90-day window and there is no enforcement, fraud or default in it - but the 1 September notification held ferro grades Mn-44% and EMD flat at Rs 1,80,000/PMT rather than raising them, which sits against a thesis built on realization recovery. Systematix reiterated Buy at a Rs 360 target on 6.7x/5.4x FY27E/FY28E EV/EBITDA against Rs 282 at the 3 August anchor, though the stock had already jumped 11.07% to Rs 304.5 on 30 July in its most active session in over two years, and coverage is three analysts with no new rating in five months. At 16.4x against a 21.6x own-history median and 10.9x forward it is cheap, but FY26 was the weakest year in five - operating margin 16.8% from 23.7%, EPS Rs 13.15 from Rs 18.77, free cash flow minus Rs 140 cr - and the FY27 recovery the forward multiple assumes is contested, consensus EPS growth of 75% against a smart estimate of 51%. Hold; buy on a Q2 print that clears the inventory build into sales with the Rs 9,754/tonne realization intact

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- metal: sector config not ported yet; use the KPI table in `metal_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

