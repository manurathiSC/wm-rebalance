# POLYCAB: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Polycab India Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/POLYCAB/`.

- **infra** (SCTR_0005): held, start weight 6.46%; sub-sector **cables_wires** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **cables** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 114,404 cr; rank (trading universe) 101; GICS Electrical Components & Equipment; last results 2026-10-15.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 12,204 cr | 1,074 cr | 8.8 | 837 cr | 55.83 | 16.2 | 0.02 | 512 cr | -15 cr |
| 2023 | 14,108 cr | 1,643 cr | 11.6 | 1,271 cr | 84.16 | 20.9 | 0.20 | 1,428 cr | 948 cr |
| 2024 | 18,039 cr | 2,261 cr | 12.5 | 1,784 cr | 118.47 | 24.1 | 0.25 | 1,296 cr | 438 cr |
| 2025 | 22,408 cr | 2,668 cr | 11.9 | 2,020 cr | 134.19 | 22.4 | 0.15 | 1,809 cr | 839 cr |
| 2026 | 28,884 cr | 3,722 cr | 12.9 | 2,672 cr | 177.30 | 24.5 | 0.37 | 3,811 cr | 2,330 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 3,156 cr; 1y / 3y TTM NI CAGR 28.206 / 25.195; quality comment: valid data
- Net cash Rs 49 cr at 31-Mar-26 (total debt 4,501 - cash 4,551, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 4,852 cr at 30-Sep-26; gross debt FY21 283, FY22 118, FY23 1,335, FY24 2,023, FY25 1,509, FY26 4,501. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 9.53; P/E 36.2 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 32.4 / 28.5
- Estimates: FY1 revenue growth 31.160; FY1 / FY2 EPS growth 11.657 / 26.887
- Price: close 7,591.00; change 1m / 3m / 6m / 1y -2.5% / -14.7% / -20.7% / 1.6%; distance from 52-week high -25.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 61.44% (-0.03 pp), MF 5.21% (0.44 pp), FII 18.06% (-0.94 pp), pledged n/a%
- Street: 30 recommendations, buy ratio 0.866666666666667 (3m ago 0.71875)
- Quant percentiles: quality 80.3231, STG 90.7348, LTG 71.1738, value 50.1466, RS 1y 50, momentum 17.0623; bottom-quintile: momentum [cutoff: 0.70165, got: 0.6136], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       momentum_score [cutoff: 0.70165, got: 0.6136], .
Liquidity: avg Rs 369.3153 cr/day; % days 100; one-mil % 0.0271; max 0.0895.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/POLYCAB/quarterly.csv` <- https://www.screener.in/company/POLYCAB/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 5498.0 | 30.0 | 632.0 | 11.0 | 76.0 | 590.0 | 445.0 | 29.24 |
| Dec 2024 | 5226.0 | 20.0 | 720.0 | 14.0 | 25.0 | 617.0 | 464.0 | 30.42 |
| Mar 2025 | 6986.0 | 25.0 | 1025.0 | 15.0 | 48.0 | 961.0 | 734.0 | 48.31 |
| Jun 2025 | 5906.0 | 26.0 | 858.0 | 15.0 | 80.0 | 801.0 | 600.0 | 39.34 |
| Sep 2025 | 6477.0 | 18.0 | 1021.0 | 16.0 | 45.0 | 921.0 | 693.0 | 45.54 |
| Dec 2025 | 7636.0 | 46.0 | 966.0 | 13.0 | 50.0 | 842.0 | 630.0 | 41.3 |
| Mar 2026 | 8864.0 | 27.0 | 1161.0 | 13.0 | 60.0 | 1049.0 | 786.0 | 51.33 |
| Jun 2026 | 8210.0 | 39.0 | 1136.0 | 14.0 | 105.0 | 1058.0 | 797.0 | 52.07 |
| Sep 2026 | 9899.0 | 53.0 | 1422.0 | 14.0 | 88.0 | 1306.0 | 990.0 | 64.86 |

## 3. Return since the last rebalance

- infra: -8.3% (2026-09-16 -> 2026-12-03); vs benchmark -15.0 pp; contribution -0.53 pp; peers (7) -15.3%; sub-sector -22.0 pp; stock-specific 7.0 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -9.3% (2026-09-17 -> 2026-12-03); vs benchmark -15.5 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/POLYCAB/Q2FY27/`)

Call: 2026-10-19; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/86758.pdf

**Summary**

Polycab said it delivered its strongest first half ever, with record quarterly and half-year revenue and profitability, underpinned by a resilient operating model and disciplined execution across the business. Revenue crossed INR 180 billion in H1 FY27, while consolidated revenue rose 53% year on year in the quarter, with all segments contributing meaningfully. The core wires and cables franchise remained the main growth engine, supported by healthy demand, stronger channel sales and broad geographic momentum, while exports also accelerated sharply, rising 85% quarter over quarter as demand broadened across multiple regions despite shipping delays of 10 to 12 days. Management also highlighted a sustained turnaround in FMEG, which delivered a seventh consecutive profitable quarter and crossed a 10.1% EBIT margin for the first time. Margins expanded by about 90 basis points sequentially to 14.4%, helped by mix, operating leverage and export growth, even as management continued to invest through Project Spring, which it said was on track and keeping FY30 guidance intact despite near-term variability.

**Positives**

- **Record Financial Performance and Strong Operating Execution**: Polycab delivered its highest-ever quarterly and half-yearly revenue and profitability in FY27, reflecting the strength and resilience of its operating model and disciplined execution. The company reported record H1 revenue above INR 180 billion, with H1 revenue up 46% year on year, EBITDA up 36% with a 14.1% margin, and PAT up 38% with a 9.9% margin. In Q2 alone, EBITDA rose 39% year on year and PAT reached a record INR 9.9 billion, up 43%, while margins improved sequentially, underscoring consistent operating momentum and efficient capital allocation.
- **Wires and Cables Growth, Margin Expansion, and Market Share Gains**: The Wires and Cables business remained the core growth engine, supported by healthy demand, strong market positioning, and consistent execution. Revenue grew 47% year on year in the quarter, domestic revenue rose 50%, and volumes expanded in the mid- to high-single digits despite a tough base, with wires outperforming cables. Margin performance was also strong, with Wires and Cables EBIT margin at 14.2% and first-half EBITDA margin around 15%, supported by favorable mix, operating leverage, channel strength, and export contribution. Management also highlighted continued market share gains over time, reinforcing that the business is executing well in a large and still-underserved market.
- **FMEG Turnaround and Broad-Based Growth Momentum**: FMEG has emerged as a major positive development, delivering its 11th consecutive quarter of industry-leading growth and a breakthrough quarter with 124% year-on-year expansion. The segment achieved a key profitability milestone as EBIT margin crossed double digits for the first time at 10.1%, showing that scale, operating leverage, premium mix, and regional execution improvements are translating into materially better earnings. Growth was broad-based across all six categories, with solar products acting as a key engine and the broader portfolio supported by real estate, construction, distribution expansion, and product innovation. Management remains confident that FMEG can continue to outgrow the industry while steadily improving profitability.
- **Strategic Initiatives Are Already Delivering Results and Supporting Long-Term Growth**: Project Spring and other strategic initiatives are progressing as planned and beginning to generate meaningful results, reinforcing confidence in management’s execution capabilities. The company said long-term investments in innovation, talent, distribution, product development, and operational excellence are already improving growth and profitability across the portfolio. Management also reiterated an ambition to sustain strong growth momentum, deepen competitive advantages, and expand the FMEG contribution over time, indicating that the benefits of these initiatives should continue to accrue in future periods.
- **Strong Financial Position and Improved Cash Generation**: The company ended the quarter with a materially stronger financial position, supported by a net cash balance of INR 45.2 billion versus INR 29.4 billion a year earlier. Working capital efficiency improved sharply, with the average cycle falling to about 11 days, reflecting tighter cash management and better operational discipline. The business also generated strong profitability alongside continued capex investment of INR 6.1 billion in the first half, suggesting that Polycab is funding growth while maintaining balance sheet strength.
- **India Demand Tailwinds and Structural Market Opportunity**: The domestic operating environment remains constructive, with India benefiting from strong domestic demand, healthy GST collections, robust bank credit growth, elevated government capex, and strong power demand. Government infrastructure spending stayed high, including INR 5.10 lakh crore of capex in April to August 2026, up 18% year on year, while the approval of INR 1.9 lakh crore for Green Corridor Phase 3 further supports medium-term demand. Management also pointed to rising GDP momentum and upward revisions to India’s growth outlook, reinforcing a favorable backdrop for Polycab’s core businesses and long-term growth plans.
- **Exports and International Reach Are Scaling Well**: Exports remain an important and increasingly diversified growth driver, with performance improving sharply despite geopolitical and shipping headwinds. Quarter-over-quarter export growth improved by about 85%, supported by a strong order book across the U.S., Europe, LATAM, Asia, and the Middle East. The company now operates across 94 countries, indicating a wider global footprint and a more resilient export base. Management remains confident that export demand will continue to accelerate as supply-chain disruptions ease and the order pipeline converts.
- **Attractive Emerging Opportunities in Data Centers and Energy Transition**: Management sees meaningful future upside from emerging high-growth areas such as data centers, AI-related infrastructure, and energy transition demand. The company is already developing products for the data center segment and believes its capabilities, distribution network, and product portfolio position it well to capture demand sooner. Broader investments linked to infrastructure, manufacturing, urbanization, and exports also support a favorable long-term opportunity set, creating additional avenues for growth beyond the core wires and FMEG businesses.

**Negatives**

- **Geopolitical and Trade Policy Uncertainty**: Near-term operating visibility is being pressured by external macro and policy uncertainty, even though the domestic economy remains resilient. Geopolitical tensions, higher energy prices, elevated bond yields, and shipping-route disruptions are already creating market uncertainty, and management also flagged potential U.S. policy changes as a specific risk to the export outlook. This combination could disrupt bookings, delay shipments, and weaken export momentum, particularly because the business relies on demand across multiple overseas regions.
- **Tight Monetary Conditions and Higher Financing Costs**: The monetary environment remains restrictive, creating a clear headwind for demand and financial conditions. The central bank increased the repo rate by 25 basis points to 5.5% and shifted to a calibrated tightening stance, which signals that near-term rate cuts are unlikely. This keeps borrowing costs elevated and adds pressure to investment and consumption, while broader global monetary tightening and inflationary pressures continue to weigh on the operating backdrop.

**Plans / guidance**

- Project Spring is expected to continue progressing in line with plan and management intends to maintain disciplined execution of the program through FY30, using a CAGR-based framework rather than a linear year-by-year path, with margins potentially fluctuating from high single digits to high double digits while remaining within the guided range.
- Management plans to sustain growth momentum by further strengthening competitive advantages through continued investment in innovation, talent, capabilities, and the innovation and talent ecosystem, with the aim of creating long-term stakeholder value and supporting the next phase of expansion.
- The company plans to accelerate growth initiatives, strengthen brands, deepen distribution, and build out its innovation and talent ecosystem, while also investing behind long-term opportunities in infrastructure, energy transition, manufacturing, urbanization, and exports.
- Management expects the broader market to expand to around INR 40,000 to INR 50,000 crore over the next 2 to 3 years, and intends to compete through execution rather than pricing action while closely monitoring the competitive landscape.
- Exports are expected to remain a major untapped growth driver, with management forecasting further pickup from the current level on the back of a strong order book and diversified demand across the U.S., Europe, LATAM, Asia, and the Middle East, despite geopolitical uncertainty, global shipping delays of 10 to 12 days, and a risk element linked to Mr. Trump.
- The company is actively developing products for the data center segment and expects its capabilities, distribution network, and product portfolio to help it capture demand sooner, while also supplying conventional requirements in this market.
- Management reiterated a long-term benchmark of growing wires and cables at 1.5x market growth, implying roughly 12% to 13% growth if the market continues around 7.8%, and said volume growth should be evaluated over a 10- to 12-month horizon rather than quarter to quarter.
- Management highlighted additional demand tailwinds from government initiatives in manufacturing, a still-healthy real estate backdrop with launches up 4% year over year and 3.8 lakh units sold/launched, and the eventual impact of the 8th Pay Commission, which could further support affordable housing demand.
- The company expects the second half to remain strong, supported by healthy demand and category-level initiatives, and would be comfortable operating toward the higher end of its long-term margin guidance despite normal seasonal fluctuations.
- Management expects cable and wire margins to normalize over the longer term within an 11% to 13% range, even though current operating leverage, premiumisation, improved business mix, stronger channel performance, and favorable export mix can keep margins above the run rate in the near term.
- The EHV plant is now expected to be commissioned in FY28, with management indicating the start could slip between April and May of that fiscal year.
- FMEG remains a key strategic priority, with management expecting the segment to continue growing at 1.5x to 2x industry growth while steadily improving profitability and increasing its contribution to the portfolio, supported by distribution reach, product innovation, category expansion, and brand equity.
- Under Project Spring, management reaffirmed a longer-term EBITDA margin aspiration of 8% to 10% by FY30 for FMEG, while current EBIT margin has already reached 10.1% and the business is expected to keep improving profitability over time.
- Management expects working capital benefits to normalize over time, with the cycle trending back toward the long-term operating range of 45 to 50 days after improving to about 11 days in the quarter.
- The company expects the EPC business to remain disciplined and milestone-based, with margins staying in the high single-digit range over the medium to long term and execution continuing to depend on the Bharat Net and RDSS projects, with the EPC order book still around INR9,000 crore to INR10,000 crore.
- Management intends to continue monitoring the Asier Metals and IBC matters and follow the legal process to resolve them as quickly as possible, while not providing any timing commitment for the final order.
- Management will not guide specifically on revenue growth because quarterly revenue run rates can be affected by copper-price movements and base effects, and it continues to operate on a cost-plus model without taking a view on copper prices.
- The company expects its current copper import strategy to remain beneficial under prevailing market dynamics, but management acknowledged that sourcing patterns could change over time and that it will adapt if shipping or supply conditions change.

**Delivered this quarter (executed actions)**

- Polycab delivered its highest-ever quarterly and half-yearly revenue and profitability in H1 FY27, with management crediting the results to a resilient operating model and disciplined execution across the organization.
- The company said Q2 FY27 results were approved by the board earlier the same day and referenced the published earnings presentation, financial results, and statements in the call.
- Wires and Cables maintained robust growth on healthy demand, strong market positioning, and consistent execution, while FMEG sustained its growth trajectory and delivered a seventh consecutive profitable quarter.
- Project Spring initiatives were reported as progressing to plan and beginning to generate meaningful results, supporting management’s confidence in the company’s strategy and execution capabilities.
- GST collections grew 15% year on year, bank credit growth remained near 15% to 20%, and power demand stayed robust across industrial, infrastructure, and commercial sectors.
- Government capex reached INR 5.10 lakh crore during April to August 2026, up 18% year on year, and the government approved INR 1.9 lakh crore of capital outlay for Green Corridor Phase 3 to cover evacuation of 135 gigawatts of renewable energy and deployment of battery energy storage systems.
- The company reported another strong quarter with healthy revenue growth and profitability, reflecting continued operating momentum.
- Wires and Cables sustained positive momentum from market leadership and execution strength, while FMEG outperformed the market across categories on the back of a broader product portfolio and wider customer reach.
- Management attributed progress to strong execution on strategic priorities and continued investment in growth platforms, while emphasizing operational excellence, disciplined capital deployment, and value creation for stakeholders and customers.
- NCLAT stayed the NCLT admission order in the Asier Metals matter, including the finding that it was a commercial dispute of INR 2.79 crores and the initiation of CIRP against the company, and an early hearing was held on October 15.
- The company reported exceptional quarterly performance supported by a diversified business portfolio, disciplined execution, and sustained demand across end markets, with consolidated revenue up 53% year on year.
- EBITDA rose 39% year over year and margins expanded by more than 50 basis points sequentially to 14.4%, supported by a favorable business mix and continued operational efficiencies.
- Profit after tax reached a record INR 9,900 million, up 43% year over year, with PAT margin at 10.0%, while net cash improved to INR 45.2 billion as of September 30, 2026, versus INR 29.4 billion a year earlier.
- The average working capital cycle shortened to approximately 11 days in Q2 FY27, reflecting improved working capital efficiency.
- Capital expenditures of INR 6.1 billion were incurred in H1 FY27 toward capacity expansion, supply chain capabilities, and future growth platforms, and H1 FY27 was the strongest first half in company history with revenue growing 46% year on year and crossing INR 180 billion.
- H1 FY27 was the strongest first half in company history, with revenue up 46% year on year to above INR 180 billion, EBITDA up 36% with a 14.1% margin, and PAT up 38% with a 9.9% margin.
- The Wires and Cables segment posted 47% year-on-year revenue growth in the quarter, with domestic revenue rising 50% on healthy demand, strong channel execution, and favorable commodity-linked realizations.
- Volume growth in Wires and Cables was in the mid- to high-single-digit range despite a strong base, with wires growing faster than cables and channel sales outperforming institutional sales.
- The FMEG business delivered 124% year-on-year growth across major product categories, marking the 11th consecutive quarter of industry-leading growth.
- Wires and Cables volumes rose in the mid- to high-single-digit range, with channel sales outpacing institutional sales, and exports strengthened sharply despite the challenging geopolitical environment, with sales up 17% year on year and 85% quarter on quarter.
- ... more in `stocks/POLYCAB/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck an upbeat tone, saying the quarter extended last year’s momentum as demand remained strong across the portfolio. Consolidated revenue rose 39% year on year, EBITDA increased 32% with margin expanding to 13.8%, and profit after tax hit a quarterly record of INR 7,967 million. The balance sheet also strengthened, with the company ending the quarter in a net cash position of INR 39.9 billion and working capital improving to 15 days, though management said that level was helped by temporary payable days from letters of credit and should normalize toward the long-term 45 to 50 day range. In wires and cables, domestic revenue climbed 43%, but volume growth was only low to mid-single digits because of a tough base and June destocking as copper and aluminium prices fell. FMEG was a major growth engine, with revenue up 71% and premium mix rising, while EPC was softer on timing but still delivered an 11% margin. Management said near-term copper price moves would be passed through and expects healthy execution from Bharat Net, RDSS and exports.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: Electrical equipment — Wires & Cables and FMEG (consumer electricals)

**MGS (management narrative): 8** (previous 8)
- Record H1 FY27 performance: revenue > INR 180 billion (+46% YoY), EBITDA +36% with 14.1% margin, PAT +38% with 9.9% margin
- Q2 FY27 delivery: consolidated revenue +53% YoY; EBITDA +39% YoY; PAT at a record INR 9.9 billion; overall margin expanded ~90 bps sequentially to 14.4%
- Core Wires & Cables grew 47% YoY (domestic +50%); volumes mid-to-high single digit with wires outperforming; W&C EBIT margin at 14.2%
- Sustained share gains: management cites c.30–31% organized market share and 3–4% gain last year, reinforcing competitive momentum
- FMEG breakthrough: 124% YoY growth with EBIT margin crossing double digits (10.1%) for the first time, indicating structural profitability improvement
- Exports scaling: ~85% QoQ growth with strong order book across US/Europe/LATAM/Asia; footprint expanded to 94 countries, supporting diversified growth
- Strengthened balance sheet and execution capacity: net cash INR 45.2 billion; WC cycle improved to ~11 days; capex of INR 6.1 billion in H1 to fund growth; Project Spring on track with FY30 ambitions intact

**RSS (risks from the call): 8** (previous 7)
- Geopolitical and shipping-route disruptions causing 10–12 day delays; potential US policy changes flagged as an export risk by management
- Tight monetary conditions: repo rate hike to 5.5% and calibrated tightening stance seen as a demand headwind
- IBC/legal matter (Asier Metals): NCLT admission and CIRP initiation stayed by NCLAT; small disputed amount (INR 2.79 crore); hearing completed and order reserved — indicates bounded, monitored legal risk
- Project timing risk: EHV plant commissioning expected in FY28 with start potentially slipping to Apr–May, a contained execution timing issue
- Mitigations evidenced: exports still grew ~85% QoQ despite headwinds; diversified export base across 94 countries with a strong order book
- Commodity risk management via cost-plus model with regular pass-through (monthly for cables, fortnightly for wires) limits margin exposure to copper price moves
- Financial resilience: net cash position (INR 45.2 billion) and very short WC cycle (~11 days) provide cushion against macro/operational shocks

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers reiterate Buy with high-conviction targets (MO: INR10,000–10,600; Centrum: INR9,990), implying +22–33% upside; valuation anchored at 40x FY28E EPS (MO) and 35x H1FY29E EPS (Centrum)
- Specific capacity catalyst with a real timeline: EHV plant commissioning expected in 1QFY28/early FY28 to add capacity and improve mix
- FMEG scale-up under Project Spring is the core thesis; FMEG EBIT margin crossed double digits in 2QFY27 and management/brokers point to FY30 FMEG EBITDA margin target of 8–10%
- Cross-broker corroboration on FMEG momentum and premiumisation (premium products: 33% fans, 38% lighting) and strong H1FY27 FMEG sales up 93% YoY to Rs17.5bn
- Leadership in organized C&W (~30–31% share) and pan-India distribution cited as structural drivers of sustained volume growth and potential market-share gains
- Export ramp and data-centre opportunity called out as incremental upsides (US export acceleration; monetisation of hyperscaler capex as a demand lever)
- Strong balance sheet and funding for growth (net cash Rs45.2b as of Sep'26; committed capex Rs12–16b till FY30; WC cycle compressed to 11 days) supporting execution

**BRS (brokers' risks): 7** (previous 7)
- Legal overhang flagged: ongoing NCLT insolvency proceedings with an appeal filed and NCLAT stay noted by MO, introducing case-related uncertainty
- High sensitivity to copper/aluminium price moves leading to inventory losses/de-stocking and margin volatility; brokers explicitly factor modest EBITDA estimate cuts on commodity swings
- Rising competitive intensity/new entrants (UTCEM/Ultravolt) and price-war risk in wires could pressure pricing and market share
- Execution risks on FMEG scale-up and export expansion; milestone-based EPC recognition and EHV plant commissioning timelines add delivery risk
- Export logistics/geopolitical risks including longer transit times and geographic concentration across USA/Europe/LATAM/Asia may weigh on growth and margins
- Working-capital normalization and higher use of letters of credit could lengthen cash-conversion days and strain free-cash-flow assumptions
- Despite these, broker sentiment remains aligned on Buy with no enforcement-action/fraud flags, indicating risks are viewed as manageable rather than thesis-breaking

**NPS (news positives): 8** (previous 8)
- Robust Q2FY27 results: consolidated revenue surged ~53% YoY to nearly Rs 10,000 crore, with Wires & Cables +47%, FMEG >120% (now ~10% of revenue), EPC +53%, and international business +17%; sequential EBITDA margin improved despite higher raw material costs (article dated 2026-10-16).
- Sept-quarter print detailed: revenue from operations Rs 98.99 billion and net profit Rs 9.77 billion (2026-10-15), reinforcing the strength of the quarter.
- International expansion signal: Polycab USA showcased specialized cable solutions at RE+ 2026 with UL/ANSI-compliant portfolio targeting renewables, data centers, oil & gas, power T&D, and e-mobility; company highlighted 23% YoY consolidated revenue growth and 12% export growth in FY26 and presence across 94 countries (2026-11-20).
- Showcase of advanced cable solutions at RE+ 2026 underscores product innovation and strategic push to deepen global energy-infrastructure presence (2026-11-20).

**NNS (news negatives): 4** (previous 7)
- Formal exchange action: NSE to exclude Polycab from the F&O segment effective 2026-12-30 after NCLT admitted an insolvency petition over a small operational debt; although NCLAT stayed the NCLT order, the F&O ban remains for at least 12 months and restricts trading to existing contracts, driving >5% share drop (2026-10-13).
- Competitive and margin headwinds: entry of Aditya Birla Group’s ‘Ultravolt’ heightens price competition; sector capacity additions risk pricing discipline; stock down ~20% from 52-week high; copper up ~60% YoY led to ~140 bps EBITDA margin contraction (2026-10-16).
- Operating pressure evidence: C&W operating margin down 139 bps YoY in Q2FY27; inventory losses from sharp corrections in copper (~11–12%) and aluminum (~9%); channel de-stocking amid easing commodity prices (2026-11-20).
- Broker caution: JM Financial downgraded the stock from ‘buy’ to ‘add’ citing muted 12‑month volume/revenue outlook amid elevated copper prices and sector valuations near 5–25% above 5‑year averages (2026-09-02).

## 6. Broker reports (S3 `aiBrokerReport_output/POLYCAB/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Motilal Oswal, 2026-11-19** (Q2FY27): Buy; TP 10000 (previous None); CMP 7542  [`Main_POLYCAB_Q2FY27_5692b79862aaaf778497c0c6.json`]

Thesis: Polycab is the undisputed leader in the domestic Cables & Wires industry with ~30-31% share of the organized market and the widest product portfolio (~10k+ SKUs) and pan-India distribution, supporting sustained medium‑term volume growth. The broker values the stock at 40x FY28E EPS to arrive at a TP of INR10,000 and retains a Buy on the back of the strong demand outlook for cables and wires and the scaling FMEG business. Management is scaling FMEG under Project Spring while aiming for margin expansion in that segment, and the firm has strong liquidity and committed capex to support growth. The call assumes commodity prices stabilise and execution on FMEG and export expansion continues; the firm has also factored a modest cut to EBITDA estimates for near-term raw material volatility.

Catalysts: Stabilisation and recovery in copper/aluminium prices; Improved monetisation of AI/data-centre and hyperscaler capex; Successful scale-up and premiumisation under Project Spring in FMEG; Faster-than-expected recovery in domestic demand and market share gains; Acceleration of cable exports (notably to the US market)

Risks: Persistent commodity price volatility for a longer period; Price-war in wires for market share; Domestic demand slowdown; Rising competitive intensity (new entrants such as UTCEM/Ultravolt entering segment); Inventory losses and channel de-stocking due to sharp raw-material corrections; Raw-material price volatility may impact near-term margin and revenue; Uncertainty around AI/data-center capex monetisation affecting specialised cable demand; Execution risk on FMEG scale-up and export expansion

**Motilal Oswal, 2026-10-15** (Q2FY27): Buy; TP 10600 (previous None); CMP 8207  [`Main_POLYCAB_Q2FY27_9ac18716337a4eee4dddfc0c.json`]

Thesis: Polycab reported a significant beat driven by robust domestic C&W demand and strong FMEG growth, with consolidated revenue and EBITDA expansion that was led by higher volumes in wires and outperformance in solar inverters. Margins compressed in the quarter as C&W mix weakened versus expectations even as FMEG delivered double-digit profitability for the first time, and the quarter benefitted from higher-than-estimated other income that aided adjusted PAT. Management’s Project Spring targets and an expanding FMEG business underpin the forecasted earnings upgrades and the broker’s decision to value the company at 40x FY28E EPS to arrive at the stated target. The investment case is therefore a combination of continued domestic infrastructure-led demand, execution of FMEG scaling initiatives, and sustained margin expansion in non-C&W segments.

Catalysts: Continued strong domestic C&W demand supported by infrastructure, real estate and industrial activity.; FMEG revenue acceleration and margin expansion driven by solar inverters and premiumisation (FMEG reported 2.2x YoY growth in the quarter).; Project Spring initiatives aiming to grow FMEG at 1.5x-2x industry growth and a FY30 EBITDA margin target of 8-10%.; Export growth picking up further as order pipeline remains strong and international demand sustains.; EHV plant commissioning and capacity expansion (EHV expected to be commissioned in 1QFY28) improving supply capabilities.; Large EPC order book (stated at INR90-100b) providing revenue visibility if milestones are executed.

Risks: Commodity-price movements remain a key monitorable and can compress gross margins if raw-material trends turn adverse.; Export logistics and geopolitical uncertainties (including transit-time increases) could weaken export growth and affect volumes and margins.; Execution risk in EPC business as revenues are milestone-based and depend on timely project delivery.; Ongoing NCLT insolvency proceedings (appeal filed; NCLAT has stayed the order) pose legal uncertainty.; Working-capital normalisation risk as the WC cycle has been affected by higher use of letters of credit and could increase cash conversion days.; Competition risk from new entrants into the wire business (e.g., UTCEM) which may pressure market share or pricing.; Margin sensitivity to higher ad spend or other operating costs which have the potential to reduce OPM if sustained.

**Centrum Broking, 2026-10-15** (Q2FY27): Buy; TP 9990 (previous None); CMP 8207  [`Main_POLYCAB_Q2FY27_bc9bd7779f04e48e923886d7.json`]

Thesis: Polycab reported robust Q2FY27 operating performance driven by strong Wires & Cables momentum and an accelerated FMEG scale-up, with revenue and profitability beats that the analyst attributes to healthy demand trends, market positioning and superior execution. The firm’s FMEG business has materially scaled in H1FY27 and management targets growth ahead of industry in both Wires & Cables and FMEG, which supports upward estimate revisions. Valuation is explicitly anchored to a 35x multiple on H1FY29E EPS and the revised target price reflects that multiple; the call therefore rests on continued margin expansion from mix and operating leverage as FMEG scales. If margin recovery or FMEG scale-up does not materialise as assumed, the multiple-based valuation will be at risk and estimates would need downward revision.

Catalysts: Strong Wires & Cables demand and market positioning driving revenue momentum.; Rapid FMEG scale-up (reported strong YoY FMEG sales growth and rising EBIT margin) supporting earnings re-rating.; EHV plant commissioning (likely in early FY28) expected to add capacity and mix benefits.; Data centre capacity expansion in India creating a structural opportunity for high-margin LV/MV/HV cable sales.; Export market scale-up and large export order book across USA, Europe, LATAM & Asia.

Risks: Polycab's 100% copper requirement is imported.; Competition risk from new entrants — report notes UltraTech entry will be felt more by wires-heavy players.; Execution risk on capacity expansion and new plant commissioning (e.g. EHV plant timeline).; Geographic/export concentration risk in existing order book across specific regions (USA, Europe, LATAM & Asia).

Q1FY27 reports (for TP changes): SBICAP Securities Limited: Buy TP 9802.0; Motilal Oswal Financial Services: Buy TP 11900; Nuvama Institutional Equities: Buy TP 10510; PL Capital (Prabhudas Lilladher): Buy TP 10764

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-20 [Global Expansion & Innovation in Cable Solutions; +0.9/-0.0]: Polycab India Ltd. showcased advanced cable solutions at RE+ 2026, indicating a strategic focus on strengthening its global energy infrastructure ambitions. This highlights the company's commitment to product innovation and expanding its international market presence.
- 2026-11-20 [Near-term Margin Pressure & Potential Underperformance; +0.0/-0.9]: Polycab India Ltd. is anticipated to experience near-term margin pressure. This follows a period of strong growth over the past four years, but there is a concern that the company might underperform its peers in the near future.
- 2026-10-28 [MSCI Index Deletion Deferral; +0.1/-0.2]: MSCI has announced a deferral of the deletion of Polycab India from its indexes. This decision is pending further developments and clarifications from relevant authorities, indicating a temporary hold on a potentially negative event for the company.
- 2026-10-20 [IBC Proceedings Against Polycab for Small Dues; +0.4/-0.3]: An insolvency plea was admitted against Polycab India by the NCLT Ahmedabad bench over an alleged operational debt of Rs. 2.79 crore claimed by supplier Asier Metals. This raised concerns given Polycab's strong financial position (net cash balance of Rs. 4,194 crore and shareholders' net worth of Rs. 12,009 crore in FY26). The National Company Law Appellate Tribunal (NCLAT) subsequently stayed the
- 2026-10-16 [Robust Q2FY27 Performance Driven by Demand Across Segments; +0.9/-0.05]: Polycab India reported a strong Q2FY27 with consolidated revenue surging 53% year-on-year to nearly Rs.10,000 crore, fueled by robust demand across its business segments. The core Wires & Cables (W&C) business, which constitutes 84% of revenue, grew by 47%. The Fast-Moving Electrical Goods (FMEG) segment demonstrated exceptional growth of over 120%, doubling its contribution to 10% of consolidated
- 2026-10-16 [Intensifying Competition, Margin Pressures, and Cautious Outlook; +0.1/-0.7]: Despite strong operational performance, Polycab India faces significant headwinds from intensifying competition, notably with UltraTech Cement's entry into the wires segment with its 'Ultravolt' brand. Analysts highlight concerns over significant capacity additions by peers and the potential for disrupted pricing discipline, which could impact market share and profitability. Raw material costs, pa
- 2026-10-16 [Polycab India's Robust Performance Amidst Rising Market Caution; +0.65/-0.25]: Polycab India has shown strong financial performance, delivering on growth and reporting a robust Q2. Despite these positive results, there is a growing sense of caution in the market, and competition is intensifying, indicating potential future challenges for the company.
- 2026-10-15 [Sept-Quarter Financial Results; +0.4/-0.0]: Polycab India Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 98.99 billion rupees and a consolidated net profit of 9.77 billion rupees.
- 2026-10-13 [Polycab India's F&O Ban and Insolvency Dispute; +0.05/-0.85]: Polycab India's shares dropped over 5% following the National Stock Exchange's (NSE) announcement to exclude the company from the Futures & Options (F&O) segment, effective December 30, 2026. This decision stemmed from the National Company Law Tribunal (NCLT) admitting an insolvency petition against Polycab concerning an alleged operational debt of ₹2.79 crore. Although the National Company Law Ap
- 2026-10-13 [Intensified Competition in Cable & Wire Market; +0.15/-0.65]: Polycab India's stock, along with other cable and wire companies, saw declines of up to 5% due to heightened competition in the sector. The Aditya Birla Group's launch of 'Ultravolt,' a new wires and cables business with a ₹1,800 crore investment, is set to increase competitive pressure, particularly in house wires, flexible wires, and low-voltage segments. While new entrants will take time to est

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **C&W volume growth** (infra / cables_wires): volume growth (not just value; copper inflates value). Source: PPT, concall
- **Mix** (infra / cables_wires): institutional vs B2C; export share. Source: PPT
- **EBITDA margin** (infra / cables_wires): vs guided band. Source: quarterly_pnl
- **Capacity and capex** (infra / cables_wires): capacity added on schedule; utilisation. Source: PPT
- **Working capital** (infra / cables_wires): debtor and inventory days. Source: balance sheet
- **DC orders / EHV and specialty cable demand** (ai_dc / cables): named DC orders; EHV share. Source: concall
- **C&W volume growth** (ai_dc / cables): as in Infra. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

