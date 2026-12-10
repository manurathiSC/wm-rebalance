# SIEMENS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); ppt_s3 (filled from screener.in PDF (raw text))

**Siemens Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SIEMENS/`.

- **infra** (SCTR_0005): held, start weight 3.00%; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.00%; sub-sector **electrical_infra** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 132,833 cr; rank (trading universe) 78; GICS Industrial Conglomerates; last results 2026-11-06.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 16,138 cr | 1,594 cr | 9.9 | 1,262 cr | 35.43 | 11.5 | 0.02 | 978 cr | 822 cr |
| 2023 | 19,554 cr | 2,145 cr | 11.0 | 1,961 cr | 55.06 | 15.9 | 0.01 | 1,400 cr | 1,198 cr |
| 2024 | 15,146 cr | 1,790 cr | 11.8 | 1,960 cr | 55.05 | 13.8 | 0.02 | 1,670 cr | 1,327 cr |
| 2025 |  |  |  |  |  |  |  |  |  |
| 2026 | 24,846 cr | 2,231 cr | 9.0 | 2,281 cr | 65.55 |  | 0.02 | -535 cr |  |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,470 cr; 1y / 3y TTM NI CAGR  / ; quality comment: valid data
- Net cash Rs 5,750 cr at 31-Mar-26 (total debt 307 - cash 6,057, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 8,892 cr at 30-Sep-26; gross debt FY21 222, FY22 182, FY23 175, FY24 279, FY26 307. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 9.60; P/E 90.4 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 75.4 / 57.0
- Estimates: FY1 revenue growth -17.332; FY1 / FY2 EPS growth 11.664 / 47.593
- Price: close 3,730.00; change 1m / 3m / 6m / 1y 12.9% / -7.4% / 0.5% / 13.1%; distance from 52-week high -10.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 3.58% (-0.33 pp), FII 6.76% (0.29 pp), pledged n/a%
- Street: 26 recommendations, buy ratio 0.461538461538462 (3m ago 0.36)
- Quant percentiles: quality 90.3084, STG , LTG 45.3195, value 12.4633, RS 1y 63.5938, momentum 44.2136; bottom-quintile: stg [cutoff: 1.1653, got: nan], value [cutoff: 0.49325, got: 0.3824], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):    roe [cutoff: 5.52644, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: 75.3865], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 57.035],  stg_score [cutoff: 1.1653, got: nan], value_score [cutoff: 0.49325, got: 0.3824], .
Liquidity: avg Rs 93.3502 cr/day; % days 100; one-mil % 0.1071; max 0.3228.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SIEMENS/quarterly.csv` <- https://www.screener.in/company/SIEMENS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 3 of 8** Dec 2025: screener 278 vs workbook 268.3; Mar 2026: screener 370 vs workbook 354.9; Jun 2026: screener 2143 vs workbook 343.3

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 4457.0 | -23.0 | 545.0 | 12.0 | 544.0 | 1009.0 | 831.0 | 23.33 |
| Dec 2024 | 3360.0 | -9.0 | 387.0 | 12.0 | 423.0 | 740.0 | 615.0 | 17.25 |
| Mar 2025 | 4029.0 | -3.0 | 445.0 | 11.0 | 341.0 | 718.0 | 582.0 | 16.34 |
| Jun 2025 | 4108.0 | 9.0 | 517.0 | 13.0 | 125.0 | 569.0 | 423.0 | 11.88 |
| Sep 2025 | 4900.0 | 10.0 | 609.0 | 12.0 | 126.0 | 662.0 | 485.0 | 13.62 |
| Dec 2025 | 3831.0 | 14.0 | 422.0 | 11.0 | 19.0 | 364.0 | 278.0 | 7.79 |
| Mar 2026 | 4618.0 | 15.0 | 444.0 | 10.0 | 116.0 | 472.0 | 370.0 | 10.39 |
| Jun 2026 | 4714.0 | 15.0 | 431.0 | 9.0 | 1917.0 | 2262.0 | 2143.0 | 60.18 |
| Sep 2026 | 5734.0 | 17.0 | 626.0 | 11.0 | 152.0 | 676.0 | 504.0 | 14.14 |

## 3. Return since the last rebalance

- infra: -0.4% (2026-09-16 -> 2026-12-03); vs benchmark -7.1 pp; contribution -0.01 pp; peers (15) 2.9%; sub-sector -3.8 pp; stock-specific -3.2 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -0.6% (2026-09-17 -> 2026-12-03); vs benchmark -6.7 pp; contribution -0.04 pp; peers (8) -1.2%; sub-sector -7.3 pp; stock-specific 0.6 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SIEMENS/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/SIEMENS/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: 30th September 2026 x1, Q2 FY 2027 x1). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.5** (previous 7.0 at 2026-09-07); NA: mgs, rss; caps: Excluded from composite (NA — source absent): MGS, RSS — qs_weighted averaged over 4 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for SIEMENS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for SIEMENS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): 7** (previous 4)
- Emkay retains BUY with TP Rs4,300 (valued at 60x 1HFY29E EPS) vs CMP ~Rs3,578, indicating ~20% upside contingent on backlog conversion and localization execution
- PL Capital rates Accumulate with TP INR3,821 (50x Sep’28E), hinging on Smart Infrastructure momentum, pricing/localisation and Mobility execution (80 locomotive deliveries targeted)
- Cross-broker corroboration of specific catalysts: localization/capacity additions at Goa GIS and Aurangabad bogie facilities, and data‑centre demand contributing ~8–10% of SI order inflows
- Named execution catalyst: 9K HP locomotive program with targeted 80 deliveries in FY27 underpinning near-term revenue and backlog conversion
- Order-book visibility supports the thesis: order backlog cited at ~Rs470.3bn (Q2FY27) and Mobility book‑to‑bill at 1.65x providing execution runway

**BRS (brokers' risks): 6** (previous 6)
- Broker divergence present: YES Securities re-initiates with REDUCE (TP INR3,400) citing limited valuation comfort and execution/margin risks versus Emkay BUY and PL Accumulate
- Execution risk on the mega 1,200 x 9,000 HP locomotive order; slippage would delay revenue recognition and weigh on margins and cash flows (explicitly flagged by multiple brokers)
- Digital Industries import dependence and FX sensitivity with DI margins guided at 5–7% and pricing pass‑through lag creating risk of margin slippage
- Commodity inflation (copper/silver/aluminium) and higher freight costs pressuring margins; Q2FY27 gross margin contracted ~200bps YoY and material costs ~73% of revenue cited
- Localization/capacity ramp‑up risks (Goa GIS, Aurangabad bogie) and sub‑80% capacity utilization constrain conversion; lumpy, concentrated orders add timing volatility
- Working‑capital and capex build can pressure cash conversion; brokers flag FCF sensitivity to WC normalization and capex timing, making valuation dependent on execution

**NPS (news positives): 8** (previous 8)
- H1FY27 new orders up 26% YoY to Rs 12,560 crore; order backlog up 12% to Rs 47,030 crore — concrete, company-specific growth indicators
- Q2 FY2027 performance: revenue +17% YoY to Rs 5,734 crore; PAT Rs 504 crore; new orders +37.8% to Rs 6,228 crore — evidences strong demand and execution
- Strategic expansion/localization in India (Goa facilities; gas-insulated switchgear and vacuum interrupters) and focus on high-growth verticals (data centers, railways including electrification/signaling/Kavach) — credible growth initiatives
- Smart Infrastructure momentum: orders +30.4% with the division contributing 56% of overall revenue — reinforces breadth of demand
- Management commentary/news signal continued ordering momentum supported by rising private capex and steady government infrastructure spend

**NNS (news negatives): 5** (previous 10)
- Material profitability compression: H1FY27 EBITDA margin contracted to 10.2% from 12.8% YoY; Smart Infrastructure margin fell to 12.1% from 15.5%
- Quarterly pressure quantified: Q2FY27 gross margin down 260 bps; EBITDA margin down 150 bps; H1FY27 EBITDA and net profit declined 6% despite revenue growth
- Identified drivers: elevated commodity prices, rupee depreciation/FX volatility, higher material costs, and ongoing R&D/localization investments
- Forward-looking tone remains cautious: multiple items flag continued near-term margin pressure and macro/supply-chain headwinds
- Valuation/margin concerns in coverage: broker/press summaries cite rich valuation (e.g., P/E ~53x), a 'Reduce' rating/trimmed target, and margin profile vs peers, adding to downside risk context

## 6. Broker reports (S3 `aiBrokerReport_output/SIEMENS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Emkay Global Financial Services Ltd., 2026-11-25** (Q2FY27): Buy; TP 4300 (previous 4300); CMP 3578  [`Main_SIEMENS_Q2FY27_77e23aba84254dd90b4b1e9d.json`]

Thesis: Siemens is positioned to benefit from an ongoing domestic capex upcycle and a healthy order backlog, and Emkay retains a BUY with an unchanged target price of Rs4,300. The target is underpinned by a valuation multiple of 60x 1HFY29E EPS and the company’s wide product portfolio and digitalization solutions across data centers, railways, industrial, and power T&D. Execution of announced capacity additions and localization (GIS factory in Goa, bogie factory in Aurangabad and MV GIS panel additions) is central to converting backlog into revenue and sustaining margin recovery.

Catalysts: Sustained public and private capex driving order inflows; Conversion of a record order backlog into revenue; Price increases and corrective pricing measures taking effect; Localization and capacity additions (Goa GIS, Aurangabad bogie/transformer capacity); Data‑centre/hyperscaler expansion increasing demand for SI products; Large electrification and Kavach-related orders turning into execution momentum

Risks: Commodity-cost inflation pressuring margins (raw-material cost increases); Adverse FX movements that reduce reported margins and profits; Delay or poor execution of large/long-cycle projects (e.g., locomotive contract); Pass-through lag in pricing leading to temporary margin compression; Concentration risk from large single orders that may not be repeatable; Localized manufacturing ramp-up delays that impede capacity availability

**PL Capital (Prabhudas Lilladher), 2026-11-26** (Q2FY27): Accumulate; TP 3821 (previous 3850); CMP 3581  [`Main_SIEMENS_Q2FY27_a97085ea97902f70b7d97138.json`]

Thesis: Siemens India’s near-term thesis rests on Smart Infrastructure remaining the primary growth engine supported by strong demand from data centres, power utilities and commercial buildings, with data centres contributing around 8–10% of SI order inflows. Digital Industries is expected to operate with lower margins than historically as management guides DI margins in the 5–7% range, making margin recovery dependent on pricing and localisation. Mobility growth is driven by execution of the large 9K HP locomotive order with management targeting delivery of 80 locomotives, which underpins near-term revenue and backlog conversion. The firm’s valuation-based upside is tied to execution: the stock is being valued against a target of INR 3,821 and a stated PE multiple (50x Sep'28E) that assumes these segmental drivers and margin recovery materialise.

Catalysts: Pricing actions and localisation to drive margin revival across DI and Electrification segments.; Sustained strong order inflows from data centres and hyperscalers boosting Smart Infrastructure.; Recovery in private capex supporting Digital Industries ordering momentum.; Execution and timely delivery of the 9K HP locomotive order and targeted delivery of 80 locomotives.; Capacity expansion and localisation (Nashik, Aurangabad and Goa works) to improve gross margins and reduce import exposure.; Value unlocking via demerger initiatives for Energy and Low Voltage Motors businesses (management-led strategic actions).

Risks: High import dependence in Digital Industries leaves margins susceptible to adverse FX movements.; Commodity price volatility, particularly in copper, silver and aluminium, can compress margins and delay profit recovery.; Customer acceptance of price increases may lag, causing delayed pass-through and margin slippage.; Near-term mark-to-market (MTM) gains/losses and currency swings could dent quarterly profitability.; Lumpy nature and longer execution cycles of large orders (eg, mobility projects) can cause margin and working-capital volatility.; Significant capex and inventory build for capacity expansion could pressure cash conversion until order visibility converts to revenue.

**YES Securities (India) Ltd., 2026-11-22** (Q2FY27): Reduce; TP 3400 (previous None); CMP 3583  [`Main_SIEMENS_Q2FY27_ab9db710f39ff9d11223342e.json`]

Thesis: YES Securities re-initiates coverage with a REDUCE rating and a target price of INR3,400, arguing that Siemens is exposed to both government and private sector capex cycles but currently lacks valuation comfort. The firm highlights Siemens' structural exposure to electrification, railways and energy-efficiency themes and notes a PAT CAGR expectation of 29% over FY27E-29E, but assigns a conservative multiple (they state a 48x multiple on Sep'28E EPS in the write-up) which underpins the reduced rating. The call is therefore a cautious view: growth is present in the order book and segments, but the stock is judged richly valued versus near-term margin and execution risks. The recommendation is contingent on execution and margin recovery; if those do not materialise, the valuation basis will need downward revision.

Catalysts: Smooth execution of the 1,200 x 9,000 HP locomotive order and related deliveries; Localization and manufacturing ramp-ups (Goa expansion and Chhatrapati Sambhajinagar facility); Sustained government capex in T&D, renewables and rail projects; Conversion of a large order book into revenue (order book growth and inflows); Recovery in Digital Industries margins through software-hardware integration

Risks: Margin pressure from commodity inflation; Currency (INR) depreciation impacting costs; Higher freight costs compressing gross margins; Execution risk on large mobility (locomotive) contracts; Supply-chain disruptions and dependency on imported components; Project-mix shift toward lower-margin work in the near term; Concentrated order inflows (lumpy bookings) creating timing risk; Selective private-sector investments limiting broad-based demand recovery

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Neutral TP 3600; PL Capital (Prabhudas Lilladher): Hold TP 3831

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/SIEMENS/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-27 [Order Book & Revenue Growth; +0.9/-0.0]: Siemens Ltd reported healthy financial performance in H1FY27, with new orders increasing 26% year-on-year to Rs.12,560 crore, pushing the backlog up 12% to Rs.47,030 crore. Consolidated revenue from continuing operations grew 16% year-on-year to Rs.10,450 crore, driven by strong performance in smart infrastructure, mobility, and digital industries. The smart infrastructure business was a major con
- 2026-11-27 [Profitability & Margin Contraction; +0.0/-0.9]: Despite robust order and revenue growth, Siemens' overall Ebitda margin contracted to 10.2% in H1FY27 from 12.8% a year ago. The smart infrastructure segment also saw its Ebitda margin decline to 12.1% from 15.5%. This profitability pressure is primarily attributed to elevated commodity prices, inflation, foreign exchange movements (rupee depreciation), higher material costs, and ongoing investmen
- 2026-11-27 [Strategic Investments & Future Market Opportunities; +0.8/-0.0]: Siemens is undertaking strategic initiatives to bolster future growth, including expanding capacity and localizing manufacturing at its Goa facilities and for specific products like gas-insulated switchgear and vacuum interrupters. The company is actively pursuing opportunities in high-growth sectors such as data centers (building/chiller plant management, power distribution) and railways (electri
- 2026-11-27 [Analyst Ratings & Valuation Assessment; +0.1/-0.4]: Analyst sentiment regarding Siemens Ltd is mixed. Nomura Research maintained a 'Neutral' rating with a target price of Rs.3,944, noting the stock's valuation (P/E multiple of 53) is largely consistent with its five-year average. Conversely, Yes Securities issued a 'Reduce' rating and a lower target price of Rs.3,400, arguing the stock is 'richly valued' and highlighting concerns about Siemens' mar
- 2026-11-27 [Order Book Growth and Profitability Challenges; +0.3/-0.5]: Siemens Ltd. is experiencing an expansion in its order book, indicating strong demand and potential for future revenue. However, this growth is tempered by significant concerns regarding potential pressure on profit margins and challenges related to its current market valuation, suggesting that converting the order book into profitable revenue might face headwinds.
- 2026-11-26 [Development of New Smart, Sustainable Factory in Sibiu; +0.9/-0.0]: Siemens is investing approximately 14 million euros in a new 15,000 m² smart factory in WDP Park Sibiu, Romania, under a 15-year lease agreement. This facility will be a data-driven production environment, utilizing Siemens Digital Twin technology for virtual design, simulation, and optimization of layouts and workflows before construction, aiming for enhanced efficiency and faster operational rea
- 2026-11-20 [Near-Term Margin Pressure; +0.0/-0.9]: Siemens Ltd is expected to face continued pressure on its profit margins in the near future, indicating potential challenges to profitability.
- 2026-11-11 [Siemens Expands Manufacturing with New Romanian Factory; +0.9/-0.05]: Siemens has commenced construction of a new 15,000 sq m factory in Sibiu, Romania, in collaboration with logistics developer WDP. This 14 million euro investment is part of Siemens' strategy to strengthen its global manufacturing network, focusing on sustainability, digitalization, and flexibility. The facility, leased for 15 years, will enable data-driven production using Siemens' own technologie
- 2026-11-06 [Q2 FY2027 Financial Results; +0.8/-0.0]: Siemens Ltd. reported its financial results for the September quarter (Q2 FY2027). The company's consolidated revenue from operations reached 57.34 billion rupees, representing a 17.0% increase. The consolidated net profit (or Profit After Tax - PAT) for the quarter stood at 5.04 billion rupees (INR 504 crore).
- 2026-10-05 [Siemens Energy's Potential Deal with Ukraine's Naftogaz; +0.6/-0.0]: Ukraine's state oil and gas company Naftogaz is considering purchasing five gas-turbine compressor units from Siemens Energy. This potential deal is part of a broader cooperation agreement signed during a visit by German Chancellor Friedrich Merz, focusing on energy security, infrastructure protection, modernization of underground gas storage facilities, and power generation. The discussions also 

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-16 (SCNM_0027, Manu)**

Siemens grew orders and revenue at mid-teens in Q1 FY27 while margin and multiple moved the
other way, and with no Q1 concall scored there is no management framing of that gap on record.
Revenue rose 14.8% to Rs 4,714 cr, new orders 16.5% to Rs 6,328 cr and backlog 9.6% to
Rs 46,670 cr, but EBITDA margin fell 430 bps to 8.4% and adjusted EBITDA fell 24.2% YoY;
reported net profit of Rs 2,143 cr is almost entirely a one-time Rs 2,099 cr gain on the LVM
sale. Forward support is thin - the Mobility catalyst is a "progressive ramp-up of locomotive
deliveries" with no dates, and Digital Industries recovery depends on better localisation and
easing input costs. Company developments are the best part of the file: the Supreme Court
dismissed the Tax Department's SLP on 20 August, closing that liability, and the quarter
carried a named win for propulsion and TCMS on 12 Pune Metro trainsets via Titagarh (15 June).
The tape is clean - no enforcement, fraud or default in the 90-day window - which is the
contradiction, since the damage sits entirely in the P&L and not the headlines. Both covering
brokers are below the market: PL Hold at Rs 3,831 and Motilal Oswal Neutral at Rs 3,600 against
CMP Rs 4,011, MOFS cutting FY27/FY28 estimates 8%/2% for commodity and currency while still
valuing at 45x Sep'28E, and flagging related-party dealings with the parent at below-market
valuations as a governance overhang; PL adds working-capital and cash-flow volatility. The
stock trades at 97x trailing against a 30x median and 77x forward after falling 39% over twelve
months and 39% YTD. Avoid until EBITDA margin recovers toward the 10.4% three-year median in a
quarter carrying no one-off gains.

**2026-09-16 (SCNM_0027, Manu)**

Kirloskar Oil Engines has bought a genuine structural growth option with its 192 MW hyperscale data centre order, and the market paid for it in a quarter where earnings went backwards. Standalone revenue rose 16% YoY to Rs 1,461 cr and consolidated 13% to about Rs 2,000 cr - power generation up 18%, industrial 19%, distribution and aftermarket 20% - but standalone EBITDA margin fell to 11.2% from 13.5% and consolidated PAT dropped 17% to Rs 111 cr, with B2B PBIT -18%, B2C -7% and Financial Services PBT -31%. The forward book carries the case: the HyperNext order brings 5-6 years of O&M income, alongside a landmark oil and gas order for gas gensets up to 500 kVA, marine up 125%, railways up 62% and share gains in sub-750 kVA, all funded off borrowings of Rs 77 cr, net cash of Rs 485 cr and an upgrade to AA; capex of Rs 700 cr in FY25 and Rs 1,400 cr in FY26 backs the capacity, and a co-operation agreement with DEUTZ on a 1.6-litre engine platform followed on 2 September. Against that, exports fell 11% on Middle East logistics bottlenecks management expects to clear only in 3-6 months, with price pass-through lagging cost inflation. The sole broker report in the quarter holds a buy with a Rs 2,800 target against a Rs 2,162 price, valuing the core at 35x two-year forward EPS, while flagging HyperNext execution risk and cutting FY27/FY28/FY29 estimates 7%/4%/2%; Axis Capital downgraded to add from buy on 30 June purely on valuation - forward PE near 62 against an industry 34 - and the shares fell 3.6%. Shares hit the 20% upper circuit on the June win, yet the stock is down 34% over twelve months, 13.9% YTD and flat over three months, and still trades at 57.8x against a 30.2 median and 45.4x forward. Hold - the data centre entry is real but unrecognised while the multiple already assumes it; move to add when standalone EBITDA margin recovers toward 13.5% and HyperNext revenue actually lands.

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

