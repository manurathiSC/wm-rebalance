# CUMMINSIND: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); ppt (not posted)

**Cummins India Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/CUMMINSIND/`.

- **infra** (SCTR_0005): universe; sub-sector **capital_goods** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.30%; sub-sector **power_backup** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 118,747 cr; rank (trading universe) 93; GICS Construction Machinery & Heavy Transportation Equipment; last results 2026-11-04.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 6,171 cr | 885 cr | 14.3 | 934 cr | 29.82 | 19.1 | 0.08 | 712 cr | 560 cr |
| 2023 | 7,772 cr | 1,243 cr | 16.0 | 1,228 cr | 44.63 | 22.5 | 0.07 | 820 cr | 658 cr |
| 2024 | 9,000 cr | 1,780 cr | 19.8 | 1,721 cr | 62.07 | 27.8 | 0.02 | 1,285 cr | 999 cr |
| 2025 | 10,391 cr | 2,071 cr | 19.9 | 2,000 cr | 71.98 | 28.2 | 0.00 | 1,685 cr | 1,447 cr |
| 2026 | 12,143 cr | 2,502 cr | 20.6 | 2,362 cr | 87.46 | 29.5 | 0.00 | 1,734 cr | 1,483 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 2,252 cr; 1y / 3y TTM NI CAGR -2.688 / 15.926; quality comment: valid data
- Net cash Rs 3,937 cr at 31-Mar-26 (total debt 37 - cash 3,974, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 3,838 cr at 30-Sep-26; gross debt FY21 40, FY22 418, FY23 376, FY24 127, FY25 30, FY26 37. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 14.01; P/E 52.7 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 52.1 / 42.1
- Estimates: FY1 revenue growth 14.429; FY1 / FY2 EPS growth -2.898 / 20.098
- Price: close 4,283.80; change 1m / 3m / 6m / 1y -3.8% / -16.1% / -24.8% / -4.4%; distance from 52-week high -29.8%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.00% (0.00 pp), MF 14.33% (1.78 pp), FII 19.48% (-1.71 pp), pledged n/a%
- Street: 21 recommendations, buy ratio 0.714285714285714 (3m ago 0.523809523809524)
- Quant percentiles: quality 89.2805, STG 13.8978, LTG 57.0579, value 12.61, RS 1y 44.2188, momentum 15.4303; bottom-quintile: stg [cutoff: 1.1653, got: 0.7707], value [cutoff: 0.49325, got: 0.3851], momentum [cutoff: 0.70165, got: 0.6007], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.0379], change_6m [cutoff: -0.21094, got: -0.2475], stg_score [cutoff: 1.1653, got: 0.7707], value_score [cutoff: 0.49325, got: 0.3851], momentum_score [cutoff: 0.70165, got: 0.6007], .
Liquidity: avg Rs 294.2118 cr/day; % days 100; one-mil % 0.034; max 0.1221.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/CUMMINSIND/quarterly.csv` <- https://www.screener.in/company/CUMMINSIND/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 2509.0 | 31.0 | 484.0 | 19.0 | 157.0 | 594.0 | 449.0 | 16.21 |
| Dec 2024 | 3096.0 | 22.0 | 598.0 | 19.0 | 168.0 | 714.0 | 558.0 | 20.15 |
| Mar 2025 | 2470.0 | 7.0 | 525.0 | 21.0 | 217.0 | 690.0 | 530.0 | 19.1 |
| Jun 2025 | 2907.0 | 26.0 | 624.0 | 21.0 | 212.0 | 785.0 | 604.0 | 21.79 |
| Sep 2025 | 3170.0 | 26.0 | 695.0 | 22.0 | 181.0 | 824.0 | 622.0 | 22.45 |
| Dec 2025 | 3055.0 | -1.0 | 634.0 | 21.0 | 46.0 | 626.0 | 486.0 | 17.53 |
| Mar 2026 | 3011.0 | 22.0 | 642.0 | 21.0 | 263.0 | 852.0 | 649.0 | 23.43 |
| Jun 2026 | 3426.0 | 18.0 | 616.0 | 18.0 | 227.0 | 787.0 | 609.0 | 21.98 |
| Sep 2026 | 3301.0 | 4.0 | 506.0 | 15.0 | 192.0 | 641.0 | 507.0 | 18.3 |

## 3. Return since the last rebalance

- infra: -12.1% (2026-09-16 -> 2026-12-03); vs benchmark -18.8 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -13.4% (2026-09-17 -> 2026-12-03); vs benchmark -19.5 pp; contribution -0.97 pp; peers (3) -12.5%; sub-sector -18.7 pp; stock-specific -0.8 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/CUMMINSIND/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/CUMMINSIND/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: September 30th, 2026 x3, Q2 FY27 x2). 

**Previous quarter (Q1FY27) summary, for comparison**

Management described a quarter of strong growth tempered by sharp inflation-driven margin pressure, with sales up 18% year over year to INR 3,375 crores even as profit before tax before exceptional items slipped slightly and fell 12% sequentially. Domestic demand led the expansion, while exports remained flat and were complicated by geopolitical disruption in the Middle East. Across the business, management emphasized that order execution and underlying demand remained healthy in power generation, data centers and rail, with capacity additions under way in select areas and a data center pipeline extending into next year and beyond. At the same time, they stressed that commodity inflation in steel, pig iron, aluminum and copper was unusually severe, alongside freight and supply-chain pressures, and that price realization continues to lag raw-material costs by at least a quarter. Management said pricing actions, value engineering and cost control are being used to bridge that gap, while distribution remains on a growth path with around 20% DBU growth still expected over this year and the next few years.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.5** (previous 6.7 at 2026-09-07); NA: mgs, rss; caps: Excluded from composite (NA — source absent): MGS, RSS — qs_weighted averaged over 4 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous 7)
- no concall score for CUMMINSIND in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous 5)
- no concall score for CUMMINSIND in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): 7** (previous 8)
- All brokers maintain Buy: Mirae TP Rs5,200 vs CMP Rs4,052; Motilal Oswal TP Rs5,600 (+32% upside) vs CMP Rs4,228; PL TPs Rs5,236/Rs5,334 vs CMP ~Rs4,233/4,059 — signaling upside conviction
- Specific near-term catalyst with trigger: price hikes implemented in Q2FY27 with benefit expected by Q3 FY27 (PL 05-Nov-26) to drive margin recovery
- Cross-broker thesis alignment on data-centre demand as a structural driver; PL cites data centres contributing 30–40% of Power Generation sales and AI-led infra supporting enquiry pipelines
- Optionality from BESS: early customer traction and commercialization potential flagged by Mirae and Motilal Oswal as incremental growth driver if enquiry pipeline converts
- Execution catalyst: PL highlights ramp-up of QSK60 production to ease supply constraints and enable higher sales
- Model-backed growth underpinning targets: Mirae models FY26–29 revenue/PAT CAGRs of 16%/14%; Motilal Oswal forecasts segment CAGRs (Powergen 19%, Distribution 17%, Exports 16%) with margin improvement

**BRS (brokers' risks): 8** (previous 8)
- Worst broker-flagged risk is margin pressure from input-cost inflation and adverse product mix; Q2FY27 EBITDA margin at ~15.3% with commentary of sharp compression (PL notes ~658bps contraction)
- Delayed pricing realization risk: brokers warn that benefits of price hikes lag due to execution of older contracted orders; failure to pass-through would necessitate estimate/TP cuts
- Operational/supply risks: supply-chain constraints and capacity bottlenecks (including QSK60 ramp) and execution timing in Power Generation could depress revenue recognition and margins (PL, Motilal Oswal)
- Estimate cuts reflect material near-term risk: Motilal Oswal trimmed FY27/FY28/FY29 estimates by 13%/9%/8% on lower gross margin assumptions
- Export/geopolitical sensitivity flagged (Motilal Oswal, PL) adds volatility but is treated as manageable rather than structural
- Broker sentiment remains aligned on Buy with no governance/regulatory flags — risks are operational/manageable rather than severe

**NPS (news positives): 7** (previous 7)
- 11/18: Company-specific cash flow strength — operating cash flow up ~37% YoY to ~₹1,020 crore and free cash flow up ~48% YoY to ~₹930 crore, driven by working-capital improvement (credible, realized positive)
- 11/27: Named order wins — supply contracts for Magnetic Switches (Part No. 3050692) for 1400 HP DEMU DPC and for Traction Engine Harnesses for SPARME/DDU (evidence of ongoing demand)
- 11/16: Additional contract award for Panel Air Filters (Part No. 4021086) with 30‑month warranty (incremental but company-specific)
- 11/18: Demand outlook highlights — data centers accounting for 30–40% of powergen sales with strong inquiry pipeline; management/coverage pointing to high-teen growth in powergen and double‑digit in industrial over 2–3 years (supports medium-term growth narrative, though largely forward-looking)

**NNS (news negatives): 4** (previous 5)
- 11/05: Q2 miss and market reaction — profit down 18.5% YoY with profit ~25% below estimates; stock plunged ~14.7% to a nine‑month low, citing gross margin contraction (a severe, realized setback)
- 11/17: Broker downgrades/estimate cuts — multiple houses (Kotak, BofA, PhillipCapital, Nomura) cited prolonged margin pressure; EBITDA margin contracted 658 bps to 15.3% (reinforces severity and persistence of margin issues)
- 11/18: Reported margin compression — gross margin down 440 bps to 32.1%; EBITDA down ~27% YoY to ~₹500 crore; H1FY27 EBITDA/PAT down ~15% YoY (company-specific deterioration in profitability)
- 11/18: Operational headwinds — continued margin pressure expected over next couple of quarters; soft execution in railway engine projects due to inventory issues; supply constraints hitting compressor deliveries (operational negatives likely to persist near term)
- 10/28: Tax demand and penalty totaling ₹51.9 million each (administrative hit; comparatively small vs company scale, but still a negative datapoint)

## 6. Broker reports (S3 `aiBrokerReport_output/CUMMINSIND/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Mirae Asset Sharekhan, 2026-11-17** (Q2FY27): Buy; TP 5200 (previous None); CMP 4052  [`Main_CUMMINSIND_Q2FY27_2e88e181aea9dddb798b307a.json`]

Thesis: The Buy call is driven by expected demand traction from data centres, healthcare, infrastructure, and real estate and a strategic push into the DC/BESS segment, which the report explicitly ties to a recovery in the capex cycle. The broker cites a target price of Rs. 5,200 versus a CMP of Rs. 4,052 and factors in an expected 16%/14% CAGR in revenue/PAT for FY26-29E as the basis for valuation. Management optimism on demand and the company's competitive positioning in data centre power solutions underpins the thesis, while early customer traction for BESS is presented as a potential incremental growth driver. The call therefore hinges on sustained demand recovery and successful conversion of the BESS enquiry pipeline into orders.

Catalysts: Recovery in the capex cycle supporting data centre demand.; Stronger demand traction and order conversion in the data centre (DC) business.; Successful commercialization and order inflow for the BESS product pipeline.; Management-led price hikes and ability to pass on raw material cost increases.; Government infrastructure spending and tender-based orders across rail, mining, and marine segments.

Risks: Rise in input costs could affect margins.; Intense competition across segments, especially in the powergen space, is a key concern.; Supply chain issues and commodity price volatility could hamper margin recovery and order conversion.; Slow conversion of BESS enquiries into order book could delay expected growth from the segment.; Adverse product mix and few low-margin orders could continue to pressure profitability.; Delay in project delivery cycles extending 6-8 months could hit near-term margins and revenue recognition.

**PL Capital (Prabhudas Lilladher), 2026-11-05** (Q2FY27): Buy; TP 5334 (previous 5414); CMP 4059  [`Main_CUMMINSIND_Q2FY27_7b6962eb6183756e7fc88c60.json`]

Thesis: Cummins India reported a muted quarter where EBITDA margins contracted by ~658bps as a result of elevated commodity and freight costs and an adverse product mix, while the company took a price hike in Q2FY27 intended to pass through commodity inflation with benefit expected by Q3 FY27. Revenue grew modestly supported by domestic demand and exports, with domestic sales and export trends cited as underlying demand drivers and distribution growth reinforcing sales. The analyst maintains a BUY rating and a revised target price of INR 5,334, but explicitly flags that margin recovery is contingent on pricing actions being realised and supply-chain normalisation.

Catalysts: Realisation of price hikes implemented in Q2FY27 (benefit expected by Q3 FY27); Gradual margin recovery over coming quarters; Sustained domestic demand from end-markets (data centres, manufacturing, real estate); Sequential improvement in exports; Continued growth in distribution business and operational efficiency

Risks: Elevated commodity costs; Higher freight costs; Supply-chain disruptions; Adverse product mix; Inflationary pressures and commodity price volatility; Geopolitical uncertainty; Delay in realisation of pricing actions

**Motilal Oswal Financial Services, 2026-11-16** (Q2FY27): Buy; TP 5600 (previous 6200); CMP 4228  [`Main_CUMMINSIND_Q2FY27_b305de23ca4788a4911bcb2b.json`]

Thesis: Motilal Oswal reiterates a Buy on Cummins India (KKC) with a revised target price of INR5,600 based on 45x P/E for Dec'28 estimates. The firm cut its estimates by 13%/9%/8% for FY27/FY28/FY29 to factor in lower gross margin for FY27 while expecting margins to improve subsequently as projects taken at lower commodity prices complete. The investment case rests on sustained demand across data centers and a recovery in industrial and export segments, combined with execution of price hikes and operational efficiencies to restore margins.

Catalysts: Full impact of price hikes being realised; Completion of older orders taken at earlier contracted prices; Operational efficiencies and supplier cost optimisation; Sequential recovery in industrial and export segments; Sustained strong demand from data center customers

Risks: Lower-than-expected demand in key segments; Higher commodity/raw material prices; Increased competitive intensity; Lower-than-expected recovery in exports; Adverse product mix from projects executed at earlier contracted prices; Supply chain constraints restricting deliveries; Geopolitical disruptions impacting export execution; Delays in passing through price hikes or in operational efficiency gains

**PL Capital (Prabhudas Lilladher), 2026-11-16** (Q2FY27): Buy; TP 5236 (previous 5334); CMP 4233  [`Main_CUMMINSIND_Q2FY27_c35b394ab8af96365f4182a0.json`]

Thesis: The investment case rests on sustained data-centre demand and a gradual margin recovery driven by pricing, supplier engagement and operational efficiencies; data centres contribute a substantial portion of Power Generation sales and management sees a healthy enquiry pipeline supported by AI-led infrastructure investment. The distribution business expansion and healthy growth in industrial segments underpin revenue diversification, with Distribution reported at INR9bn and Industrial revenue near INR4.1bn, supporting resilience while Power Generation faces execution timing effects. Margins have been under pressure from commodity and input cost inflation, resulting in a material gross margin decline, but the analyst team expects margin protection actions and phased price hikes to gradually restore profitability. The revised target of INR 5,236 incorporates these assumptions and the call is contingent on timely realization of pricing benefits and the ramp-up of QSK60 production to ease supply constraints.

Catalysts: Robust data-centre demand and AI-led infrastructure investment driving Power Generation enquiries; Realization of phased price increases and supplier-cost negotiations improving margins; Successful ramp-up of QSK60 production easing supply constraints and enabling higher sales; Continued expansion of Distribution business market reach (INR9bn reported); Stability or growth in export markets supporting incremental revenue

Risks: Sharp commodity and input-cost inflation that suppresses margins; Execution timing and project phasing in Power Generation that depress revenue recognition; Capacity and supplier constraints (including ramp-up of QSK60 production); Delay in realization of phased price hikes due to existing order book at contracted prices; Supply-chain related execution challenges in rail, marine and compressor businesses; Geopolitical volatility affecting export stability and regional demand; If pricing benefits do not flow through as expected, margins and earnings will miss forecasts

Q1FY27 reports (for TP changes): Mirae Asset Sharekhan: Buy TP 6300; Motilal Oswal: Buy TP 6500; PL Capital: Hold TP 5323

## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-04 [Tax Demand Verification and Re-computation; +0.1/-0.4]: Cummins India Ltd is facing a tax demand of 254.6 million rupees related to the fiscal year 2018-19. This demand has been remanded for verification and re-computation, indicating that the tax authorities are reviewing the assessment. Additionally, a separate tax demand of 76.7 million rupees related to interest has been deleted, reflecting a partial relief in the tax scrutiny process.
- 2026-11-27 [Product Supply Contracts Awarded; +0.8/-0.1]: Cummins India Ltd. has been awarded two significant supply contracts. The first contract is for the supply of Magnetic Switches (Part No. 3050692) suitable for 1400 HP DEMU DPC, including a 30-month warranty and specific quantity/value tolerances. The second contract involves the supply, installation, testing, and commissioning of Traction Engine Harnesses for SPARME/DDU units. These awards indica
- 2026-11-18 [Export Performance & Geopolitical Impact; +0.2/-0.2]: Exports grew modestly by 2% Y-o-Y, with high-horsepower exports declining and low-horsepower increasing. Europe is the largest export market. Future export growth is highly dependent on the easing of geopolitical tensions, though there is pent-up demand, especially in West Asia, offering potential upside. Slow export recovery is noted as a key risk.
- 2026-11-18 [Operational Challenges & Cost Pressures; +0.0/-0.9]: The company faces high cost pressures from steep raw material price hikes and the execution of older projects at pre-agreed, lower prices, which is expected to cause continued margin compression for the next couple of quarters. Challenges also include soft execution in railway engine projects due to inventory issues and supply chain constraints affecting compressor deliveries.
- 2026-11-18 [Q2FY27 Financial Performance & Margin Contraction; +0.0/-0.8]: Cummins India reported mixed Q2FY27 results with revenue in line (4% Y-o-Y growth to ~3,300 crore) but significant margin weakness. Gross margin contracted 440 basis points to 32.1%, leading to a 27% Y-o-Y decline in Ebitda (~500 crore) and Adjusted PAT (~470 crore). H1FY27 also saw Ebitda and PAT decline 15%. This underperformance was primarily driven by raw material inflation and legacy projects
- 2026-11-18 [Strong Demand & Future Growth Drivers; +0.8/-0.0]: Despite current challenges, demand remains robust, particularly from data centers (accounting for 30-40% of powergen sales with a strong inquiry pipeline), real estate, manufacturing, and residential projects. Opportunities exist in construction, rail, mining, marine, and government infrastructure. The company anticipates high-teen revenue growth for powergen and double-digit/low-teen growth for i
- 2026-11-18 [Outlook for Margin Recovery & Improved Cash Flow; +0.7/-0.1]: Margins are expected to improve gradually as legacy projects are completed, price hikes take full effect, and operational efficiencies are realized. Ebitda margins are projected to recover to nearly 20% over the next three financial years. A positive highlight was strong operating cash flow, which rose 37% Y-o-Y to ~1,020 crore, and free cash flow, up 48% Y-o-Y to ~930 crore, driven by improved wo
- 2026-11-18 [Stock Valuation & Analyst Sentiment; +0.3/-0.2]: Cummins India's stock is considered to have high valuations and fell nearly 16% after the Q2 results. However, analyst sentiment is predominantly bullish, with 17 out of 22 analysts recommending a buy, and an average one-year target price of ~5,066, suggesting confidence in future performance despite current challenges.
- 2026-11-17 [Margin Pressure and Rising Costs Impacting Earnings Outlook; +0.1/-0.7]: Brokerages express significant concerns over prolonged margin pressure at Cummins India, driven by rising raw material costs, limited pricing power, competitive pressures, and supply constraints. The company's Q2 EBITDA fell 27% year-over-year, with EBITDA margin contracting by 658 basis points to 15.3%. Several analysts (Kotak, BofA, PhillipCapital, Nomura) have downgraded ratings or cut earnings
- 2026-11-16 [Contract Award for Panel Air Filter; +0.4/-0.0]: Cummins India Ltd. has secured a contract for Panel Air Filters, specifically Part No. 4021086. The terms of the contract include a warranty period of 30 months from the date of delivery.
- 2026-11-10 [Cummins S29 Engine Launch for Mining; +0.8/-0.0]: Cummins Inc. has unveiled its new S29 mining engine, a 29-liter platform designed for heavy-duty mining equipment. This engine emphasizes fuel economy, reliability, and power density, offering up to 1300hp. A key feature is its fuel-agnostic capability, supporting diesel, HVO, biodiesel blends, and designed for future natural gas, hydrogen, or dual-fuel configurations. It is also built for extreme
- 2026-11-06 [Q3 Earnings: Power Demand Strength & Truck Segment Weakness; +0.4/-0.4]: Cummins' Q3 earnings call revealed a mixed operational environment, characterized by robust demand in the power sector, which was offset by a noticeable weakness within the truck segment.
- 2026-11-05 [Q2 Financial Performance and Stock Decline; +0.05/-0.85]: Cummins India's stock plunged by 14.7% to a nine-month low following its Q2 results. The company reported an 18.5% drop in Q2 profit, despite a 4% increase in revenue. This profit figure was 25% below analyst estimates, primarily due to a significant contraction in gross margins. The stock's decline was also influenced by a broader global selloff in AI data center-linked stocks. Despite the negati
- 2026-11-05 [Order Placement with Lokesh Machines; +0.1/-0.1]: Cummins India Ltd. has placed an order worth 198.9 million rupees with Lokesh Machines Ltd.
- 2026-10-29 [Irrelevant Article; +0.0/-0.0]: The provided article discusses the earnings expectations and stock analysis for 'Cummins Inc.' (CMI), the parent company, and not 'Cummins India Ltd.' as specified in the task. Therefore, it is not relevant to the analysis of Cummins India Ltd.
- 2026-10-28 [Tax Demand and Penalty; +0.0/-1.0]: Cummins India Ltd has received a tax demand of 51.9 million rupees, accompanied by an additional penalty of 51.9 million rupees.
- 2026-10-08 [Managing Director Appointment; +0.1/-0.1]: Cummins India Ltd has appointed Adegbile Adedapo Adewunmi as its new Managing Director.

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

Cummins India is posting its strongest data-centre-driven top line and its weakest profit conversion in years at the same time. Q1 FY27 sales rose 18% YoY to Rs 3,375 cr, domestic up 22% to Rs 2,854 cr and domestic power generation Rs 1,424 cr, up 35% YoY, yet gross margin contracted 350 bps to 33.5%, EBITDA fell 1.2% YoY and PAT grew 0.83% as expenses rose 22.8%, with PBT before exceptionals at Rs 721 cr, down 12% sequentially. Data centres are 40% of power-generation revenue, up 135% YoY and now 17% of the total, the pipeline runs into next year with customers pulling deliveries forward, plants are at 70-75% utilisation, distribution is guided to ~20% growth, and management guided in June to double-digit FY27 revenue on infra and PSU capex. The problem is price: steel, pig iron, aluminium and copper inflation leads realisation by at least a quarter, hikes went in only at the start of Q2 FY27, management would not commit to restoring historic gross margin, low-horsepower exports fell 20% YoY on Middle East disruption and order visibility is 2-3 months. Brokers carry the same worry, that the hikes may not be accepted and estimates get cut, plus data-centre concentration and the absence of formal guidance; Motilal (TP Rs 6,500) and Mirae (TP Rs 6,300) stay at buy against CMP ~Rs 5,400, while PL raised its target to Rs 5,323 and still holds. The news tape is the worst in its data-centre basket: KOEL reaching tech parity on hyperscaler gensets against Cummins' ~80% share (June), the tax department appealing the Rs 2.11 bn ITAT relief (July) and MD Shveta Arya resigning effective 31 August. The stock trades at 59x trailing against a 30x median and 53x forward on 38% ROE, having returned 2% over a year and 21% YTD. Hold - the buy case needs Q2-Q3 FY27 gross margin lifting off 33.5% to prove the hikes stuck, because 53x forward on ~6% FY27 EPS growth is not defensible without it.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow and book** (infra / capital_goods): as for heavy_electrical. Source: PPT
- **Power-gen / infra share of revenue** (infra / capital_goods): end-market share. Source: PPT
- **EBITDA margin** (infra / capital_goods): vs guidance. Source: quarterly_pnl
- **DC share of power-gen orders** (ai_dc / power_backup): DC orders / share of the power-gen segment; HHP gensets. Source: concall, PPT
- **Power-gen segment growth** (ai_dc / power_backup): segment revenue YoY. Source: PPT
- **EBITDA margin** (ai_dc / power_backup): vs guidance. Source: quarterly_pnl

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

