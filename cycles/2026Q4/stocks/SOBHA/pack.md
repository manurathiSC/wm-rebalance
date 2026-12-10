# SOBHA: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted)

**Sobha Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SOBHA/`.

- **realty** (SCTR_0010): held, start weight 10.84%; sub-sector **Real Estate** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 14,511 cr; rank (trading universe) 479; GICS Real Estate Development; last results 2026-10-19.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 2,561 cr | 461 cr | 18.0 | 173 cr | 15.35 | 7.4 | 1.16 | 826 cr | 806 cr |
| 2023 | 3,310 cr | 302 cr | 9.1 | 104 cr | 11.12 | 4.2 | 0.87 | 1,150 cr | 1,027 cr |
| 2024 | 3,035 cr | 199 cr | 6.6 | 49 cr | 5.22 | 2.0 | 0.79 | 647 cr | 523 cr |
| 2025 | 3,976 cr | 205 cr | 5.1 | 95 cr | 9.30 | 2.7 | 0.26 | 200 cr | 69 cr |
| 2026 | 5,125 cr | 204 cr | 4.0 | 193 cr | 17.95 | 4.2 | 0.23 | 430 cr | 221 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 191 cr; 1y / 3y TTM NI CAGR 28.504 / 21.168; quality comment: valid data
- Net debt Rs 946 cr at 31-Mar-26 (total debt 1,069 - cash 123, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,564 cr at 30-Sep-26; gross debt FY21 3,060, FY22 2,799, FY23 2,162, FY24 1,992, FY25 1,192, FY26 1,069. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.07; P/E 75.9 vs GICS industry-group (Real Estate Management & Development) median 23.6: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 44.8 / 22.7
- Estimates: FY1 revenue growth 13.758; FY1 / FY2 EPS growth 69.641 / 234.544
- Price: close 1,357.00; change 1m / 3m / 6m / 1y 20.6% / 9.0% / -1.8% / -11.7%; distance from 52-week high -15.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 52.88% (0.00 pp), MF 24.14% (-0.28 pp), FII 6.34% (0.22 pp), pledged n/a%
- Street: 16 recommendations, buy ratio 0.9375 (3m ago 0.875)
- Quant percentiles: quality 42.5844, STG 12.9393, LTG 60.9212, value 56.0117, RS 1y 31.25, momentum 50.5935; bottom-quintile: stg [cutoff: 1.1653, got: 0.7432], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       stg_score [cutoff: 1.1653, got: 0.7432], .
Liquidity: avg Rs 20.0019 cr/day; % days 100; one-mil % 0.5; max 2.412.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SOBHA/quarterly.csv` <- https://www.screener.in/company/SOBHA/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 934.0 | 26.0 | 77.0 | 8.0 | 32.0 | 36.0 | 26.0 | 2.68 |
| Dec 2024 | 1224.0 | 79.0 | 67.0 | 5.0 | 33.0 | 29.0 | 22.0 | 2.23 |
| Mar 2025 | 1241.0 | 63.0 | 94.0 | 8.0 | 30.0 | 56.0 | 41.0 | 3.82 |
| Jun 2025 | 852.0 | 33.0 | 24.0 | 2.8 | 49.0 | 19.0 | 14.0 | 1.27 |
| Sep 2025 | 1408.0 | 51.0 | 96.0 | 7.0 | 62.0 | 99.0 | 73.0 | 6.78 |
| Dec 2025 | 943.0 | -23.0 | 39.0 | 4.1 | 40.0 | 21.0 | 15.0 | 1.44 |
| Mar 2026 | 1988.0 | 60.0 | 152.0 | 8.0 | 42.0 | 122.0 | 92.0 | 8.59 |
| Jun 2026 | 1278.0 | 50.0 | 78.0 | 6.0 | 52.0 | 69.0 | 51.0 | 4.76 |
| Sep 2026 | 967.0 | -31.0 | 69.0 | 7.0 | 50.0 | 47.0 | 33.0 | 3.08 |

## 3. Return since the last rebalance

- realty: 13.0% (2026-09-16 -> 2026-12-03); vs benchmark -2.9 pp; contribution 1.41 pp; peers (5) 15.7%; sub-sector -0.3 pp; stock-specific -2.7 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SOBHA/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident tone after a record quarter, with Q1 FY27 real estate sales reaching INR3,656 crores, up 76% year on year, driven by strong launch performance in Bangalore and NCR and healthy realizations. Total income rose nearly 48% to INR1,330 crores, while real estate revenue increased about 60%, but collections were softer than presales because sales closed late in the quarter and labor shortages in April and May delayed milestone billing. Management highlighted a broad launch pipeline of 20.77 million square feet across 17 projects, including about 8.2 million square feet planned over the remaining nine months of FY27, and said this underpins visibility for future sales. They reiterated at least 30% presales growth for FY27, with upside if launches are executed on time. On profitability, they said margins should improve in the second half, potentially moving from about 9.7% now toward 17% to 20% by Q4 as higher-margin handovers increase. The company ended with INR659 crores of net cash and said net debt should remain around zero for the year.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.0** (previous 8.0 at 2026-09-07); NA: mgs, rss; caps: Excluded from composite (NA — source absent): MGS, RSS — qs_weighted averaged over 4 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous 9)
- no concall score for SOBHA in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous 7)
- no concall score for SOBHA in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): 8** (previous 8)
- Both Emkay (TP Rs1,900) and Nuvama (TP Rs1,680) reiterate Buy with substantial implied upside versus CMP ~Rs1,178 (+61% Emkay; +38% in earlier Nuvama note), signalling strong conviction
- Named, dated catalyst corroborated across brokers: execution of a large H2FY27 launch pipeline of ~11–12 msf with GDV ~Rs180bn expected to lift pre-sales and revenue recognition (Emkay and Nuvama)
- Delivery-linked margin inflection explicitly flagged: Emkay cites EBITDA margin >15% in 2H FY27 and >20% from FY28 as deliveries commence (~6 msf FY27E deliveries)
- Multi-year revenue visibility from sizeable backlog conversion: Nuvama cites revenue yet-to-be-recognised of ~Rs220.4bn to be converted via completions/handovers
- Collections and balance sheet support the scale-up: Nuvama highlights net-debt-to-equity of -0.07x (net cash ~Rs3.2bn) with H1FY27 collections ~Rs40bn underpinning funding for launches
- Specific SOTP/NAV-led valuation frameworks (EV/embedded EBITDA at Emkay; NAV-based TP at Nuvama) tie upside to identifiable drivers — backlog monetisation, deliveries, and rental/contracting add-ons

**BRS (brokers' risks): 7** (previous 7)
- Structural concentration and land-bank risk flagged: Nuvama highlights a large, concentrated land bank with depressed return ratios and uncertain near-term monetisation (e.g., Hoskote), elevating execution/returns risk
- Geographic concentration material: ~60% of sales from Bengaluru (Nuvama), increasing sensitivity to a single market’s demand and approvals
- Cash flow strain potential from land capex: Nuvama notes elevated land payments (~Rs6.2bn in Q2) creating episodic net cash outflows despite net-cash status; sustainability depends on robust collections
- Revenue recognition timing risk: Emkay and Nuvama note recognition tied to customer handovers, causing quarterly volatility (Q2FY27 revenue fell QoQ even as margins improved)
- Inventory monetisation sensitivity: Emkay flags high unsold inventory (unsold inventory ~Rs185bn; unsold area ~14.5 msf per Nuvama) which could weigh on monetisation if sales slow
- Despite these risks, broker sentiment is aligned on Buy with maintained targets and no governance/legal issues raised, indicating risks are real but seen as manageable (no enforcement/fraud flags)

**NPS (news positives): 8** (previous 8)
- Record H1FY27 pre-sales of Rs 5,862 crore (+47% YoY) and Q2FY27 pre-sales of Rs 2,206 crore (+16% YoY), with 3.76 msf sold — company-specific sales outperformance; items clear the +0.2 margin filter (positive 0.9–1.0, negative ~0.0)
- Articles explicitly cite Sobha’s “highest-ever sale value” of Rs 5,862 crore, reinforcing record momentum with strong positive margins (+0.85 to +1.0)
- Guidance/pipeline within the window: met 59% of FY27 guidance in H1 and HDFC Securities expects Sobha to beat its Rs 10,000 crore FY27 target; planned launches of 21 msf with GDV of Rs 29,600 crore — concrete company-named catalysts
- Small strategic move: acquisition of the Fire & Safety division for Rs 127 million (margin +0.2) adds capability, albeit modest in scale

**NNS (news negatives): 5** (previous 9)
- Quarterly print reported net profit down 54.6% YoY and revenue down 31.3% YoY, with the stock falling 4.3% to its lowest since Apr-2025 and shares -23.7% YTD — clear company-specific negative; items carry margin ≈ −0.3
- Persistent margin pressure highlighted: reported margins in single digits (9.3% in FY26) and stock underperformance vs Nifty Realty — article margin at the −0.2 threshold qualifies for NNS pool
- Demand risk flagged in core market: monitoring potential AI-led second-order effects on Bengaluru real estate demand and affordability concerns — margin ≈ −0.6
- No mentions of enforcement action, fraud, or default in any article; thus no automatic caps apply; negatives are operational/financial rather than regulatory

## 6. Broker reports (S3 `aiBrokerReport_output/SOBHA/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Nuvama Institutional Equities, 2026-10-05** (Q2FY27): Buy; TP 1680 (previous 1764); CMP 1213  [`Main_SOBHA_Q2FY27_063ce0e25cf99a653dcdd8e1.json`]

Thesis: Sobha is showing improving pre-sales and realizations supported by steady new project launches and strong demand in its core geography, which enhances near-term revenue visibility. The company’s better geographical diversification and higher realizations should support margin recovery and earnings growth. Management’s guided launch cadence and execution of launched projects underpin the thesis and justify maintaining a positive rating. Continued delivery of launched inventory and sustained customer uptake are key to realizing the target valuation.

Catalysts: Steady new project launches and launch cadence; Sustained pre-sales growth trajectory; Improving realizations; Geographical diversification outside core markets; Completion and handover of projects driving collections

Risks: Geopolitical issues affecting demand; Weak customer response to new project launches; High concentration of pre-sales in Bengaluru; Quarter-to-quarter volatility from timing of large launches

**Nuvama Institutional Equities, 2026-10-19** (Q2FY27): Buy; TP 1680 (previous None); CMP 1178  [`Main_SOBHA_Q2FY27_113b5097a4927b88c4ef7e06.json`]

Thesis: Sobha is rated 'Buy' on the back of sustained pre-sales and collections momentum, where Q2 pre-sales and collections were strong and H1 pre-sales/collections provided material revenue visibility; the firm is executing a sizeable launch plan and aims to launch ~11 msf in H2FY27 with a GDV of INR180bn, which underpins the growth outlook and the retained target price of INR1,680. The company continues to exhibit a net cash/negative net-debt stance (net-debt-to-equity at negative 0.07x) despite elevated land capex, supporting balance-sheet strength and enabling further launches. The contracting business and backlog monetisation provide recurring cash-flow support while new launches drive near-term volume growth, making the call dependent on launch execution and sustained collections converting into revenue.

Catalysts: Execution of planned launches, notably the target to launch ~11 msf in H2FY27 (GDV ~INR180bn) which should lift pre-sales and provide revenue recognition runway.; Conversion of the large backlog (company has material revenue yet to be recognised) into recognised revenue over the next few years.; Sustained high collections and operating cash flow from both the real estate and contractual businesses that support net cash/low leverage status.; Geographic diversification of upcoming launches across Bengaluru, Hyderabad, Chennai, Greater Noida, Gurugram and Thrissur which can broaden demand sources.; Strong demand in the luxury segment and higher realizations that underpin margin expansion and profitability.

Risks: Concentrated large land bank with depressed return ratios and uncertain near-term monetisation prospects from large parcels (e.g., Hoskote).; Significant dependence on the Bengaluru market (around 60% of sales), creating geographic concentration risk.; Approval delays or regulatory issues that can slow new launches and postpone revenue recognition.; Adverse macroeconomic environment: higher interest rates, inflation and slower growth could weaken demand.; Elevated land-related capital expenditure which, if sustained without corresponding monetisation, can strain cash flows.

**Emkay Global Financial Services Ltd., 2026-10-20** (Q2FY27): Buy; TP 1900 (previous None); CMP 1178  [`Main_SOBHA_Q2FY27_c2babee7aa8178fa3958bad3.json`]

Thesis: We maintain Buy on Sobha with an unchanged target of Rs1,900 anchored to an SOTP/EV approach and a residential-embedded EBITDA multiple. The company delivered its strongest quarterly pre-sales and a robust half-year pre-sales performance, supported by a deep launch pipeline and sustained sustenance sales, which underpins near-term revenue visibility. Margin recovery is central to the thesis: reported margins are muted now but are expected to improve materially once scheduled project handovers and key launches occur. The call is therefore a play on execution — successful launch absorption and timely deliveries are required to validate the valuation and forecasts.

Catalysts: Execution of the 2H launch pipeline and the rate of launch absorption.; Commencement of deliveries from key projects that drive margin expansion.; Acceleration in pre-sales run-rate aligned with company guidance and internal targets.; Improvement in reported EBITDA margins from the mid-cycle levels currently seen.; Recovery in operating cash flow as backlog monetisation and collections progress.

Risks: Reported margins are the key monitorable and currently remain muted.; Launch-pipeline execution risk: if the planned launches do not materialize or are absorbed slowly, pre-sales and revenue forecasts will be missed.; Margin-recovery dependency on commencement of specific project deliveries (e.g., large owned projects).; Timing risk from revenue recognition being linked to customer handovers rather than project registration, creating recognition timing uncertainty.; High unsold inventory levels that could weigh on monetisation if sales slow.; Cash-outflow risk from land acquisition and settlement of dues, which has driven recent land-related cash flows.; Geographic concentration risk as a large share of pre-sales is linked to a few core markets.; Integration/execution risk from recent acquisitions or new business additions that are intended to improve project execution.

**Emkay Global Financial Services Ltd., 2026-05-24** (UNKNOWN): Buy; TP 1900 (previous None); CMP 1377  [`Main_SOBHA_UNKNOWN_507b73c8e80f64c51aa2f7cd.json`]

Thesis: Emkay initiates coverage on Sobha with a Buy and a TP of Rs1,900, valuing the residential segment using an 8x EV/embedded EBITDA multiple and assuming an embedded EBITDA margin of 21%. The call rests on a recent rebound in operating performance — including best-ever pre-sales and strong operating cash flow — and a near-term launch pipeline that provides multi-year revenue visibility. A strengthened balance sheet that turned net cash and a large developable land bank are cited as enablers for aggressive expansion into new metros such as Mumbai, Greater Noida and Hyderabad and for sustaining premiumization-led realization growth.

Catalysts: Near-term launch pipeline of 20.7msf (forthcoming projects) that could drive pre-sales in the next 12-18 months; Best-ever pre-sales performance in FY26 (supporting momentum) and operating cash flow strength; Monetization of unsold inventory (10.53msf valued in company estimates) that can convert to near-term cash; Net-cash balance sheet (company turned net cash) enabling acquisitive or aggressive market expansion; Realisation uplift from premiumization and shift toward higher-ticket inventory supporting margin expansion

Risks: Approval-related issues and launch delays (documented as a cause of past launch challenges); Revenue-recognition timing that suppresses reported margins and can delay earnings conversion; Low-margin civil contract segment which carries higher execution and margin risk; Geographic concentration with Bengaluru still a dominant market share, exposing performance to regional demand shifts; Absorption risk on unsold inventory and forthcoming launches if sales velocity weakens; Execution risk in entering and scaling in new markets (Mumbai, Greater Noida, Hyderabad)

Q1FY27 reports (for TP changes): Motilal Oswal: Buy TP 1820; Nuvama Institutional Equities: Buy TP 1702; Choice Institutional Equities: Buy TP 1840

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/SOBHA/Q2FY27/PPT_SOBHA_Q2FY27_2d7eca2c698d3ba33986450b.json` (34 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=f16b0817-a9cb-4dcb-aa99-bc9c20398369.pdf). Check the deck type on the cover before citing it as results.
- p3 [strategic_overview]: SOBHA's long track record (founded 1995) and scale — 156 mn sft completed alongside 30+ years of operations — underpin a nationwide footprint (14 states, 28 cities) that supports its diversified portfolio across Real Estate, Contractual, Manufacturing and Retail. Headquartered in Bangalore with a stated residential focus, the firm's ISO certifications and 273 awards signal quality and operational discipline that reinforce premium positioning and project execution capability. The company’s capital markets history (IPO 2006, QIP 2009) and a Rights Issue in August 2024 highlight ongoing access to
  - table 'Key corporate metrics' (): Metric | Detail :: 1995 | Founding Year; Visionary Leadership | Founded by Mr. PNC Menon with a vision to redefine quality and excellence; 30+ | Years of delivering international quality real estate; 156 mn sft | Completed development area; 14 | States
Pan-India presence; 28 | Cities; Bangalore | Headquartered with a strong focus on residential real estate; Certified | ISO 9001:2015
ISO 14001:2015
ISO 45001:2018
  - table 'SOBHA PORTFOLIO' (): Segment | Sub-segments :: Real Estate | Residential
Commercial; Contractual | Institutional
Commercial; Manufacturing | Glazing & Metal Works
Interiors
Concrete Products; Retail | Mattresses
metercube
- p4 [pipeline_launches]: Sobha's pipeline pairs near-term monetizable inventory (14.47 Mn sft valued at ₹ 228.72 Bn) with 20.42 Mn sft of forthcoming launches (₹ 313.53 Bn sale potential), creating a combined revenue visibility that supports ₹ 220.41 Bn of revenue recognition and an expected ₹ 197.48 Bn of marginal cashflow as projects convert. The 35.97 Mn sft of land development potential across 347 Acres in 8 cities, together with a 30%+ projected project-level EBITDA margin, implies meaningful operating leverage as launches are executed. Operational scale — 156.45 Mn sft completed, 51.75 Mn sft across 50 projects 
  - table 'Excellence at Scale - Key operating metrics' (): Metric | Value :: Completed | 156.45 Mn sft; Developments | 599 Nos; Annual delivery rate* | 7 Mn sft; Projects under development | 51.75 Mn sft (50 projects under development); Cities | 28 Cities & 14 states across India; Manufacturing facilities | 45+ acres; Employees | 4,500+; Technicians | 12,700+
  - table 'Future Value Drivers - Pipeline & outlook' (): Item | Detail :: Inventory (Q2 FY27) | 14.47 Mn sft with a sale value of ₹ 228.72 Bn; Forthcoming launches | 20.42 Mn sft with a sale potential of ₹ 313.53 Bn; Total land development potential | 35.97 Mn sft - 347 Acres in 8 Cities (including forthcoming launches); Revenue to be recognized from sold units | ₹220.41 Bn; Projected project level EBITDA margin | 30%+; Marginal cashflow from current & forthcoming projects | ₹197.48 Bn
- p6 [financial_data]: SOBHA's H1 FY27 shows strong real-estate sales of ₹58.62 Bn alongside substantial operating cash receipts (Total Operational Cash Inflow ₹40.09 Bn) but a reported negative net cashflow of (₹4.86) Bn, indicating robust collections offset by material cash deployment during the period. The balance sheet is liquidity-positive on reported metrics: gross debt of ₹15.05 Bn is paired with a cash balance of ₹18.27 Bn and a reported net debt of ₹ (3.22) Bn, underpinning the AA- credit ratings. Operational execution is visible — completions of 2.56 Mn sft (1,391 homes) and 7.92 Mn Sft of new launches, wi
  - table 'Performance Highlights H1 FY27' (): Metric | Value | Notes :: RE Sales | ₹58.62 Bn | Saleable Area: 3.76 Mn Sft; Units: 2,260; SOBHA Share | ₹48.74 Bn | 83.1% of total sales; New Launches | 7.92 Mn Sft | Saleable Area; 5 Projects across 3 Cities; Completions | 2.56 Mn sft | 1,391 homes; 17 Wings / Towers; Total Revenue | ₹23.47 Bn | EBITDA: ₹2.48 Bn; PAT: ₹0.84 Bn (Before OCI); Total Operational Cash Inflow | ₹40.09 Bn | Net Op. Cashflow: ₹7.55 Bn; Net Cashflow: (₹4.86) Bn; Gross Debt (30th Sept '26) | ₹15.05 Bn | Cash Balance: ₹ 18.27 Bn; Avg. Interest Cost: 7.75%; Net Debt: ₹ (3.22) Bn; Credit Rating | AA- | Ind-RA AA- (Positive); ICRA AA- (Stable)
- p7 [pipeline_launches]: Sobha's H1 FY27 launch program totals 7.92 Mn Sft across five projects, but the slate is heavily concentrated in OMR, East Bangalore where SOBHA ONEWORLD alone represents 5,393,060 sft and the largest sale value at ₹ 7,500 Cr, indicating a single-project skew in the company's H1 supply and revenue potential. Two of the five launches (SOBHA BOULEVARD in Mysuru and SACRED GROVE in Chikka Tirupati) are plotted schemes while the others are housing projects, a mix that suggests the developer is targeting both land-sale and built-product demand across geographies. Notably, smaller land parcels such 
  - table 'Launched projects H1 FY27' (SBA in sft; Land in acres; Sale Value in ₹ Cr): Project | Location | SBA | Land | Units | Sale Value | Price Band | Quarter :: SOBHA BOULEVARD | Mysuru | 198,536 sft | 10 acres | 126 Plots | ₹ 120 Cr | ₹0.50 – 2 Cr | Q2 FY27; bellevue by SOBHA | Calicut | 829,400 sft | 4.3 acres | 298 Homes | ₹ 1,150 Cr | ₹3 – 5 Cr | Q2 FY27; SOBHA ONEWORLD | OMR, East Bangalore | 5,393,060 sft | 47.4 acres | 3,484 Homes | ₹ 7,500 Cr | ₹1 – 3.5 Cr | Q1 FY27; SOBHA CRESCENT | Sector 63A, Gurgaon | 869,578 sft | 6.2 acres | 336 Homes | ₹ 2,200 Cr | ₹4.5 – 8 Cr | Q1 FY27; SACRED GROVE BY THE LAKE | Chikka Tirupati, Bangalore | 625,172 sft | 26.1 acres | 388 Plots | ₹ 250 Cr | ₹0.75 – 2.1 Cr | Q1 FY27
- p8 [strategic_overview]: SOBHA's H1 FY27 recognitions cluster around safety, quality and large-scale project execution, implying the company's operational controls and project delivery credentials are being externally validated. The mix of awards — from Health, Safety & Environment and Fire & Life Safety to Quality and large-scale community development — suggests these strengths reduce execution and regulatory risk while supporting marketing credibility and premium positioning. Taken together, the accolades reinforce a strategic narrative that can help conversion and pricing, even though they do not directly quantify 
- p10 [financial_data]: Sobha's half-year RE sales reached Rs.58.62 Bn with Sobha's attributable share at Rs.48.74 Bn, signaling the company retained the majority of booked value and converted area sales into high attributable revenue. Bangalore is the clear driver — contributing Rs.33.85 Bn in H1 with Sobha capture of Rs.32.12 Bn — while NCR shows a larger spread between total (Rs.19.74 Bn) and Sobha share (Rs.12.40 Bn), implying more joint-development or partner exposure in that geography. Operationally the business sold 3,756,940 sft in H1 at a realization broadly stable with Q2 (₹15,604 H1 vs ₹15,522 Q2), support
  - table 'RE sales summary' ():  | Q2 FY27 | H1 FY27 :: Total (sft) | 1,421,454 | 3,756,940; Sales Value (₹ Bn) | 22.06 | 58.62; Sobha’s Share (₹ Bn) | 18.82 | 48.74; Realization (₹ / sft) | 15,522 | 15,604
  - table 'New Sales Area (sft) by Region' (): Regions | Q2 FY27 | H1 FY27 :: Bangalore | 964,700 | 2,582,412; NCR* | 239,905 | 801,030; Kerala* | 167,884 | 272,161; Tamil Nadu* | 16,356 | 35,187; Other Regions* | 32,609 | 66,149
- p11 [financial_data]: Sobha's H1 FY27 sales mix materially rotated to the luxury band: >₹5 Cr. sales jumped to ₹21.16 Bn from ₹5.60 Bn (+278.1% YoY), lifting that band's contribution from 14.1% to 36.1% and supporting a ₹22.06 Bn total sales value. That premium skew more than offset softness in the core ₹2-3 Cr. band (H1 FY27 down slightly to ₹16.18 Bn, -2.4% YoY), while mid-market and upper-mid segments still account for meaningful share in Q2 (₹2-3 Cr. 29.5% in Q2). For investors, the concentration in high-ticket luxury sales implies upside to average selling price and potential margin tailwinds, albeit with grea
  - table 'H1 FY26 vs H1 FY27 Sales value by Price Segment (₹ Bn)' (₹ Bn): Price Segment | H1 FY26 | H1 FY27 | YoY% | % Contribution (H1 FY26 | H1 FY27) | Key Projects :: < ₹2 Cr. | 10.21 | 11.48 | +12.4% | 25.6% | 19.6% | SOBHA One World; SOBHA Boulevard; SOBHA Madisson Heights; ₹2 - ₹3 Cr. | 16.58 | 16.18 | -2.4% | 41.6% | 27.6% | SOBHA One World; SOBHA Ayana; SOBHA Inizio; SOBHA Metropolis; > ₹3 - ₹5 Cr. | 7.43 | 9.80 | +31.9% | 18.7% | 16.7% | SOBHA One World; SOBHA Neopolis; SOBHA Magnus; SOBHA Rivana; SOBHA Atlantis; >₹5 Cr. | 5.60 | 21.16 | +278.1% | 14.1% | 36.1% | SOBHA Crescent; SOBHA Aranya; SOBHA Altus; SOBHA Inizio; SOBHA Infinia
- p12 [operating_metrics]: Sobha's H1 project completions (1,391 units; 2,562,218 sft) materially exceed the standalone Q2 completions (720 units; 1,486,238 sft), indicating the majority of deliveries occurred earlier in the half and temporarily reduced near-term conversion pressure. The completion mix is concentrated in Bangalore and Kochi — Bangalore alone delivered 859 units (1,444,829 sft) in H1 while Kochi contributed 348 units (662,385 sft) — implying geography-driven cashflow timing and inventory release. Notably, Trivandrum and Chennai show H1 completions (48 and 20 units respectively) with no Q2 activity, and m
  - table 'Q2 & H1 Real Estate project completion' (SBA (sft)): City / Region | Projects | Q2 FY27 - No. of Units | Q2 FY27 - SBA (sft) | H1 FY27 - No. of Units | H1 FY27 - SBA (sft) :: Bangalore | SOBHA Dream Garden (W-10), SOBHA Neopolis (W-18), SOBHA Oakshire, SOBHA Victoria Park (W3 & W5), SOBHA Royal Crest (W1& W3), SOBHA Brooklyn Towers (W-3), SOBHA Galera, SOBHA Insignia, Sterling Infinia (W-3) | 354 | 730,287 | 859 | 1,444,829; Gurgaon | Sobha City – Gurgaon (T – D2 & Z1), SOBHA International City (Villa E-21) | 114 | 316,399 | 116 | 322,983; Kochi | Marina One (W-E5), SOBHA Atlantis (B3 & B4) | 252 | 439,552 | 348 | 662,385; Trivandrum | SOBHA Meadows Whispering Hills (W-1) | - | - | 48 | 95,993; Chennai | SOBHA Arbor (W-6) | - | - | 20 | 36,028; Total |  | 720 | 1,486,238 | 1,391 | 2,562,218
- p13 [operating_metrics]: Sobha's development portfolio is heavily weighted toward completed inventory — 69.58 Mn sft completed vs 33.12 Mn sft ongoing and 20.42 Mn sft forthcoming — implying a large near-term revenue and cash-generation base from deliveries. Bangalore dominates the footprint, accounting for 52.62 Mn sft of completed SBA (more than 75% of total completed), with the largest ongoing pipeline (17.94 Mn sft) and a meaningful forthcoming pipeline (10.91 Mn sft), concentrating execution and launch risk in one geography. By contrast, Tamil Nadu shows no ongoing SBA recorded (dash) but a forthcoming 1.66 Mn sf
  - table 'Development portfolio by region' (Mn sft): Region | Completed - Developed Area^ | Completed - SBA | Ongoing - Developable Area^ | Ongoing - SBA * | Forthcoming - SBA :: Bangalore* | 72.58 | 52.62 | 27.46 | 17.94 | 10.91; NCR* | 6.33 | 4.15 | 10.74 | 7.90 | 3.99; Kerala* | 6.68 | 4.81 | 6.91 | 4.62 | 0.75; Tamil Nadu* | 8.18 | 6.25 | - | - | 1.66; Other Regions* | 2.54 | 1.75 | 3.40 | 2.66 | 3.11; Total | 96.31 | 69.58 | 48.51 | 33.12 | 20.42
- p14 [financial_data]: SOBHA's completed & ongoing receivables of ₹318.14 Bn substantially exceed the balance cost to be incurred of ₹192.97 Bn, producing a completed & ongoing marginal cashflow of ₹125.17 Bn and leaving scope for an incremental ₹72.31 Bn from forthcoming projects to lift total projected marginal cashflow to ₹197.48 Bn. The receivable stock is heavily concentrated in Ongoing–Released projects (₹267.72 Bn) versus only ₹5.57 Bn in Completed Projects, signaling that most cash is tied up in launched inventory rather than already completed deliveries. With 14.47 mn sft unsold (C) against a SOBHA share of
  - table 'Projected RE Project Level Marginal Cashflow - Area Statement and Cashflow Build' (): Particulars | Unit | Completed Projects | Ongoing – Released | Ongoing – Unreleased | Total :: Total Saleable area | mn sft | 22.09 | 29.04 | 3.70 | 54.83; SOBHA share of Saleable area (A) | mn sft | 20.87 | 28.36 | 3.69 | 52.93; Total area sold till 30 Sept 2026 (B) | mn sft | 20.57 | 17.89 | - | 38.46; Unsold area as on 30 Sept 2026 (C=A-B) | mn sft | 0.31 | 10.47 | 3.69 | 14.47; RECEIVABLE FROM SOLD AND UNSOLD STOCK (D) | ₹ Bn | 5.57 | 267.72 | 44.85 | 318.14; Outstanding receivables + Balance to be billed & collected on sold units* + Refundable deposit (E) | ₹ Bn | 2.71 | 130.24 | - | 132.95; Sobha Share’s Sales value of unsold stock ^ (F) | ₹ Bn | 2.86 | 137.48 | 44.85 | 185.19; Balance cost to incur as on 30 Sept 2026 (G) | ₹ Bn | 3.93 | 159.66 | 29.38 | 192.97
- p15 [operating_metrics]: SOBHA's inventory visibility shows total inventory of 34.89 Mn sft linked to a Total Sales Value of ₹542.25 Bn, with forthcoming residential projects (20.42 Mn sft; ₹313.53 Bn) exceeding completed & ongoing inventory (14.47 Mn sft; ₹228.72 Bn), shifting the bulk of realizable value into the pipeline. The concentration is pronounced in Bangalore — 8 forthcoming projects totaling 10.91 Mn sft — which means successful execution and pre-sales in that market will disproportionately drive revenue conversion. With completed projects negligible (0.31 Mn sft; ₹2.99 Bn), near-term cash generation depend
  - table 'Inventory by status' (SBA (Mn sft); Total Sales Value (₹ Bn)): Status | SBA (Mn sft) | Total Sales Value (₹ Bn) :: Completed projects | 0.31 | 2.99; Ongoing projects – Released | 10.47 | 173.16; Ongoing projects – Unreleased | 3.69 | 52.57; Completed & Ongoing Subtotal (A) | 14.47 | 228.72; Forthcoming projects – Residential (B) | 20.42 | 313.53; Total inventory visibility (C=A+B) | 34.89 | 542.25
  - table 'Forthcoming projects by region' (SBA (Mn sft)): City / Region | Projects | SBA (Mn sft) :: Bangalore | 8 | 10.91; Gurgaon | 2 | 2.85; Greater Noida | 1 | 1.14; Mumbai | 3 | 0.42; Chennai | 1 | 1.66; Thrissur | 1 | 0.75; Pune | 1 | 0.97; Hyderabad | 1 | 1.73
- p16 [operating_metrics]: SOBHA's developable land bank totals 347 acres (forthcoming + subsequent) and underpins 35.97 Mn sft of SBA, showing a heavily concentrated footprint with Bangalore alone representing 172 acres (50% of the total). The blended SOBHA share of 78.8% masks material variation between pools — 73.9% for forthcoming vs 85.3% for subsequent lands — which implies higher ownership and potential margin capture in the subsequent pipeline. Geographic concentration (half the acreage in Bangalore and 22% in Tamil Nadu) increases execution and market risk in those metros but also focuses near-term monetization
  - table 'City / Region*' (Acres): City / Region* | Forthcoming Projects Land | Subsequent Projects Land | Total :: Bangalore | 102 | 70 | 172; Gurgaon | 21 | 29 | 50; Greater Noida | 5 | - | 5; Kerala* | 4 | - | 4; Tamil Nadu* | 10 | 66 | 75; Pune | 8 | 27 | 34; Hyderabad | 5 | - | 5; Mumbai | 1 | - | 1
  - table 'Summary metrics' (): Metric | Forthcoming | Subsequent | Total :: Developable Land Bank (Acres) | 156 | 191 | 347; Development Potential (SBA in Mn sft) | 20.42 | 15.55 | 35.97; SOBHA share (%) | 73.9% | 85.3% | 78.8%
- p18 [financial_data]: Sobha's H1 FY27 shows higher total operational inflows (₹40.09 Bn, +4.8% YoY) but a material deterioration in net cash, which swung from a positive ₹1.20 Bn in H1-26 to a negative (₹4.86) Bn in H1-27 — indicating that stronger collections did not translate into net liquidity. Real estate collections (₹36.78 Bn) and contracts & manufacturing (₹3.31 Bn) supported top-line cash, yet rising project outflows (₹16.51 Bn), increased land investment (₹9.87 Bn) and elevated sales & marketing spend (₹1.91 Bn, +76% YoY) together compressed net operational cashflow to ₹7.55 Bn (-19.1% YoY). The combinatio
  - table 'Key Highlights' (₹ Bn): Highlight | Value / Notes :: Highest ever half yearly Operational inflows during H1 FY27 | ₹40.09 Bn, up by 4.8% YoY; Real estate collections | ₹36.78 Bn; Contracts & Manufacturing | ₹3.31 Bn; Project outflow | ₹16.51 Bn (+13.4%) YoY; Sales & marketing spend | ₹1.91 Bn (+76%) YoY; Net operational cashflow | ₹7.55 Bn (-19.1%) YoY; Land investment | ₹9.87 Bn (+56.2%) YoY; Net Cashflow after Land and Financial outflow | (₹4.86) Bn
- p19 [financial_data]: Sobha's Q2 FY27 collections show that Total Operational Inflow reached ₹20.84 Bn while RE Cash Inflow rose to ₹19.22 Bn, yet a faster rise in Construction Outflow (₹8.26 Bn, +11.7% YoY) compressed Net Operational Cashflow to ₹4.42 Bn (−13.9% YoY). The data indicate inflows were stable to slightly higher QoQ — total inflow recovered to 20.84 from 19.24 in Q1 FY27 and RE inflow ticked up to 19.22 — but higher construction spend outpaced those gains and reversed operating cash conversion. Put differently, revenue-side collection strength (RE inflow +4.1% YoY) has not yet translated into higher ne
  - table 'Q2 FY27 operational cash metrics' (₹ Bn): Metric | Value | Change vs Q2 FY26 :: Total Operational Inflow (Q2 FY27) | ₹20.84 Bn | 1.9% vs Q2 FY26; RE Cash Inflow (Q2 FY27) | ₹19.22 Bn | 4.1% vs Q2 FY26; Construction Outflow (Q2 FY27) | ₹8.26 Bn | 11.7% vs Q2 FY26; Net Operational Cashflow (Q2 FY27) | ₹4.42 Bn | (13.9)% vs Q2 FY26
- p20 [financial_data]: Sobha's operating cash generation stayed positive in Q2-FY27: net operational cashflow was ₹4,422 Mn as operational inflows of ₹20,842 Mn modestly exceeded outflows of ₹16,420 Mn, demonstrating continued cash conversion from core real-estate activity. On an H1 basis inflows increased to ₹40,086 Mn but outflows rose faster to ₹32,541 Mn, compressing H1 net cashflow to ₹7,545 Mn versus ₹9,085 Mn in H1-26 and indicating that working-capital and payment timing absorbed much of the incremental revenue. The lift in outflows is concentrated in higher "Real Estate project related outflow" (₹16,509 Mn 
  - table 'Consolidated Cashflow Statement' (


























₹ Mn): Particulars | Q2-27 | Q1-27 | Q2-26 | H1-27 | H1-26 | FY-26 :: Operational Cash Inflow |  |  |  |  |  | ; Real Estate Operations | 19,215 | 17,561 | 18,459 | 36,777 | 34,445 | 70,668; Contractual & Manufacturing | 1,627 | 1,683 | 1,999 | 3,310 | 3,798 | 7,317; Total Operational Cash Inflow (A) | 20,842 | 19,244 | 20,458 | 40,086 | 38,243 | 77,985; Operational Cash Outflow |  |  |  |  |  | ; Real Estate project related outflow | 8,263 | 8,246 | 7,398 | 16,509 | 14,564 | 30,828; Joint Development Partner payments | 2,894 | 3,143 | 2,759 | 6,037 | 5,223 | 11,903; Contracts and Manufacturing | 1,462 | 1,441 | 1,725 | 2,903 | 3,173 | 5,854
- ... 12 more slides not shown (budget 18 KB); read `stocks/SOBHA/ppt/Q2FY27/PPT_SOBHA_Q2FY27_2d7eca2c698d3ba33986450b.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-21 [Quarterly Financial Performance & Stock Decline; +0.3/-0.6]: Sobha Ltd's stock experienced a 4.3% decline, reaching its lowest level since April 11, 2025, following a significant 54.6% year-over-year fall in quarterly net profit and a 31.3% year-over-year fall in revenue. This marked the stock's biggest percentage fall in nearly seven months. Despite these declines, the company reported a 16% year-over-year increase in quarterly sales value, surpassing esti
- 2026-10-19 [Q3 Financial Performance and Strategic Acquisition; +0.2/-0.0]: Sobha Ltd reported its September quarter (Q3) consolidated net profit of 329.6 million rupees and consolidated revenue from operations of 9.67 billion rupees. Additionally, the company announced the acquisition of the Fire and Safety Division of Sobha Projects and Trade on a slump sale basis for 127 million rupees.
- 2026-10-19 [Record Sales Value Achievement; +1.0/-0.0]: Sobha Limited has recorded its highest-ever sale value, reaching Rs 5,862 Crore. This represents a substantial year-over-year increase of 47.2%, indicating strong sales performance and market demand.
- 2026-10-05 [Sobha's Record Sales and FY27 Guidance Outlook; +0.9/-0.0]: Sobha Ltd reported record H1FY27 pre-sales of Rs. 5,862 crore (up 47% YoY) and Q2FY27 pre-sales of Rs. 2,206 crore (up 16% YoY), selling 3.76 million sq ft. Key projects in Bengaluru and Gurugram, along with new launches in Mysuru and Kozhikode, drove sales. The company has met 59% of its FY27 guidance in H1, with HDFC Securities expecting Sobha to beat its Rs. 10,000 crore FY27 guidance. Sobha pl
- 2026-10-05 [Margin Pressures and Stock Underperformance; +0.3/-0.5]: Despite strong sales, Sobha's stock has declined 18% in 2026, underperforming the Nifty Realty index. Reported margins remain a key pain point, hovering in single digits (9.3% in FY26). However, the company expects an uptick in margins from Q3, driven by a higher mix of high-margin projects coming up for recognition from H2.
- 2026-10-05 [Bengaluru Market Demand Monitoring; +0.0/-0.6]: The company is monitoring potential second-order effects of AI-led impact on real estate demand in the Bengaluru market, coupled with existing affordability concerns.
- 2026-10-02 [Q2 FY27 Sales Performance; +0.9/-0.0]: Sobha Ltd reported a significant increase in sales value for Q2 FY27, rising 16% compared to Q2 FY26. The company achieved a total sales value of 22.06 billion rupees, having sold 1.42 million square feet during the quarter.
- 2026-10-02 [Q2 FY27 Sales Performance; +0.9/-0.05]: Sobha Ltd. reported a strong sales performance for Q2 FY27, with the sales value increasing by 16% compared to Q2 FY26. The company achieved a total sales value of 22.06 billion rupees, having sold 1.42 million square feet during the quarter.

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-14 (SCTR_0010, Manu)**

Sobha delivered a record Q1 FY27, and the debate has shifted from whether it can sell to whether it can convert those sales into cash and margin. Real estate sales hit Rs 3,656 cr, up 76% YoY, on 2.34 msf across 1,432 homes at an average realisation of Rs 15,655/sq ft, with Bangalore and NCR both posting best-ever quarters and launches converting immediately - 40% of released area sold at SOBHA One World, 60% at SOBHA Crescent. Total income rose 48% YoY to Rs 1,330 cr, real estate revenue climbed to Rs 1,107 cr from Rs 690 cr, and PAT improved to Rs 50.7 cr from Rs 13.5 cr as 677 homes across 1.08 msf were handed over. The runway is deep: three launches added 6.89 msf worth about Rs 10,000 cr, unsold inventory is 14.94 msf, and management guided 8.2 msf across nine projects for the rest of FY27 against a 20.77 msf pipeline, reiterating at least 30% pre-sales growth. Embedded visibility is the strongest element - Rs 20,553 cr of revenue yet to be recognised on sales already made, with projected receivables of Rs 31,000 cr against Rs 19,000 cr of remaining cost, implying roughly Rs 12,000 cr of margin cash flow still to come. The balance sheet holds: net cash of Rs 659 cr, gross debt Rs 1,110 cr against Rs 1,769 cr of cash, borrowing cost 7.62%, and net debt guided near zero despite land buys in Mumbai and Greater Noida. The strain is entirely on conversion. Collections lagged sales because bookings landed late in the quarter and April-May labour shortages delayed milestone billing, so operating cash inflow rose just 8.2% YoY to Rs 1,924 cr against that 76% sales jump. Profitability is thin - EBITDA margin about 9.7%, with management promising 17-20% only by Q4 FY27 on higher-margin handovers, against FY26 operating margin of 4.0% and ROE of 2.7%. More structurally, management itself flagged that forthcoming project margins will be lower as the mix shifts to joint development from the older land-owned model, with nothing replacing high-contribution projects like Hoskote - so the recovery rests on a promise about H2 and a mix that is getting harder, not easier. Brokers covering the quarter are unanimous: Choice (TP Rs 1,840), Motilal Oswal (Rs 1,820) and Nuvama (Rs 1,702) all rate it Buy against a CMP near Rs 1,456, and their shared worry is precisely the cash cycle - delayed milestone collections, back-ended launches, land payments rising toward Rs 15-16 bn, and heavy concentration in Bengaluru and the above-Rs-5-cr luxury segment. News flow is clean and largely promotional, with no legal or governance issues raised on the call or in coverage. The market has not paid for any of it: the stock is down 17.8% over a year and 10.0% YTD at 56.4x trailing earnings versus a 24.1x sector median, though that falls to about 25.9x forward as the completed-sales pool starts recognising. Net read: demand execution is not the question and the order book is real - the thesis turns entirely on whether H2 FY27 delivers the guided margin step-up and whether collections catch up to bookings.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

