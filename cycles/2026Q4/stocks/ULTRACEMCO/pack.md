# ULTRACEMCO: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**UltraTech Cement Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ULTRACEMCO/`.

- **infra** (SCTR_0005): held, start weight 8.92%; sub-sector **cement** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 376,903 cr; rank (trading universe) 24; GICS Construction Materials; last results 2026-10-19.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 52,599 cr | 8,867 cr | 16.9 | 7,184 cr | 248.89 | 15.2 | 0.24 | 9,283 cr | 3,670 cr |
| 2023 | 63,239 cr | 7,732 cr | 12.2 | 5,064 cr | 175.53 | 9.7 | 0.20 | 9,069 cr | 2,868 cr |
| 2024 | 70,908 cr | 9,750 cr | 13.8 | 7,005 cr | 244.71 | 12.2 | 0.19 | 10,898 cr | 1,892 cr |
| 2025 | 75,955 cr | 8,458 cr | 11.1 | 6,039 cr | 206.25 | 9.2 | 0.34 | 11,339 cr | 2,209 cr |
| 2026 | 88,512 cr | 12,226 cr | 13.8 | 8,166 cr | 279.93 | 11.1 | 0.31 | 15,316 cr | 5,638 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 8,801 cr; 1y / 3y TTM NI CAGR 28.113 / 15.622; quality comment: valid data
- Net debt Rs 17,442 cr at 31-Mar-26 (total debt 23,755 - cash 6,313, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 5,389 cr at 30-Sep-26; gross debt FY21 21,719, FY22 11,927, FY23 11,058, FY24 11,403, FY25 24,102, FY26 23,755. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 4.92; P/E 42.8 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 40.4 / 32.6
- P/E on 5y avg EPS 55.5x vs trailing P/E 42.8x; LTM EPS / 5y avg 1.30 (EPS FY22-26 [248.89, 175.53, 244.71, 206.25, 279.93]; LTM 299.7; rebal_data_bank 04-Dec-26). Sub-sector opt-in metric; context, not a mark.
- Estimates: FY1 revenue growth 15.784; FY1 / FY2 EPS growth 5.935 / 31.067
- Price: close 12,817.00; change 1m / 3m / 6m / 1y 16.0% / 12.4% / 15.5% / 10.5%; distance from 52-week high -2.2%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 58.60% (-0.83 pp), MF 16.44% (0.43 pp), FII 12.22% (-0.16 pp), pledged n/a%
- Street: 36 recommendations, buy ratio 0.861111111111111 (3m ago 0.864864864864865)
- Quant percentiles: quality 56.5345, STG 58.147, LTG 30.4606, value 57.478, RS 1y 60.4688, momentum 78.3383; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       .
Liquidity: avg Rs 316.7582 cr/day; % days 98.3051; one-mil % 0.0316; max 0.0645.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ULTRACEMCO/quarterly.csv` <- https://www.screener.in/company/ULTRACEMCO/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 1 of 8** Mar 2025: screener 2475 vs workbook 2052.97

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 16294.0 | 2.0 | 2026.0 | 12.0 | 226.0 | 879.0 | 708.0 | 24.34 |
| Dec 2024 | 17779.0 | 6.0 | 2893.0 | 16.0 | 247.0 | 1691.0 | 1363.0 | 47.09 |
| Mar 2025 | 23063.0 | 13.0 | 4608.0 | 20.0 | 93.0 | 3101.0 | 2475.0 | 84.23 |
| Jun 2025 | 21275.0 | 13.0 | 4406.0 | 21.0 | 142.0 | 3008.0 | 2221.0 | 75.54 |
| Sep 2025 | 19607.0 | 20.0 | 3089.0 | 16.0 | 174.0 | 1656.0 | 1238.0 | 41.79 |
| Dec 2025 | 21830.0 | 23.0 | 3911.0 | 18.0 | 46.0 | 2283.0 | 1729.0 | 58.55 |
| Mar 2026 | 25799.0 | 12.0 | 5599.0 | 22.0 | 77.0 | 3981.0 | 3000.0 | 101.22 |
| Jun 2026 | 24648.0 | 16.0 | 5015.0 | 20.0 | 118.0 | 3480.0 | 2604.0 | 88.21 |
| Sep 2026 | 23295.0 | 19.0 | 3719.0 | 16.0 | 105.0 | 2059.0 | 1501.0 | 50.69 |

## 3. Return since the last rebalance

- infra: 13.4% (2026-09-16 -> 2026-12-03); vs benchmark 6.7 pp; contribution 1.19 pp; peers (13) 0.4%; sub-sector -6.3 pp; stock-specific 13.0 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ULTRACEMCO/Q2FY27/`)

Call: 2026-10-27; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87124.pdf

**Summary**

Management framed the quarter as one of strong volume-led momentum tempered by cost pressure, with the company outgrowing the market while absorbing higher fuel expenses. Consolidated volumes rose 13.8%, ahead of estimated industry growth of around 10%, and capacity utilization improved to 71% from 66% a year earlier, with the South leading on pricing, volumes, and utilization. Net profit increased 21% despite elevated input costs, helped by lower fixed costs per ton and better operating leverage. At the same time, management pointed to a meaningful margin headwind from fuel inflation, citing pet coke at about $180 and fuel cost rising from INR 45 to INR 51.5 per bag, though they said energy costs near INR 2.2 per kcal should hold if conditions stay unchanged. Pricing strengthened late in the quarter, with October increases continuing and most benefits expected to flow into Q3. Management also highlighted ongoing capacity additions, green power availability, and an accelerating Ultravolt launch, while saying demand should strengthen from mid-November and remain supported by housing, infrastructure, and private capex.

**Positives**

- **Pricing improvement and margin recovery**: UltraTech saw cement prices stabilize through the quarter and then improve sharply in the second half of September, with trade prices up 7% to 10% per bag month on month in some periods and exit pricing about 3% above the Q1 average. Spot realizations were later described as roughly 5% above the Q2 average, suggesting a firmer pricing backdrop going into Q3 and beyond. Management indicated that the benefit from these price increases should flow more fully into Q3 and help protect or improve EBITDA per ton over the next two quarters, supporting margin expansion even as input costs remain elevated.
- **Strong operating leverage and volume outperformance**: The company delivered improved operating performance despite higher fuel and raw material costs, supported by higher capacity utilization on a larger base, stable or better realizations, and efficiency gains. Demand growth of 13.8% exceeded estimated industry growth of around 10%, indicating share gains and stronger market presence, while fixed costs per ton fell 6% year on year as absolute fixed costs rose only 4% versus volume growth of 13.8%. Capacity utilization improved to 71% from 66% last year, and management noted that volumes could have been even higher if additional capacity had been available, underscoring operating leverage and room for further earnings improvement as scale builds.
- **Regional strength led by the South and improving broad-based demand**: The South emerged as the strongest market, with management describing the region as transforming and highlighting strong momentum in prices, volumes, and capacity utilization. South India capacity was described as fully sold out, with volume growth of 15% to 20% on a large capacity base, improving pricing, and declining costs supporting profitability. More broadly, demand held up across regions despite monsoon disruption, with the North growing more than 20%, the West improving meaningfully, and retail housing demand remaining resilient, reinforcing a constructive demand mix across the business.
- **Industry demand resilience and favorable medium-term outlook**: Management remained constructive on cement demand despite a weak monsoon and localized disruptions, pointing to industry growth of about 8% in the first half and expectations for stronger performance from November onward. The company believes demand should remain robust through March 2029, supported by urban housing, infrastructure spending, private-sector capex, semiconductor investment, and data center buildouts. A large national project pipeline of around 100 announcements worth roughly INR 13.4 lakh crores by early September, including highways, metros, industrial parks, power projects, and data centers, provides a strong medium-term demand backdrop.
- **Capacity expansion and sustainability-led strengthening of the core business**: UltraTech continued to expand its cement platform, commissioning 4.6 million tons of capacity in September and lifting domestic capacity to 204.7 million tons, including greenfield and debottlenecking additions. The company also added 116 MW of renewable power and 10 MW of waste heat recovery capacity, with 47% of power needs met from non-fossil sources and thermal substitution rising to about 7.2%. Management reiterated confidence in reaching 240 million tons of capacity as planned, while also signaling an organic growth phase beyond that milestone, supported by disciplined execution and ongoing modernization of the core business.
- **Cement channel expansion and retail franchise strength**: The UBS retail network continues to be a meaningful competitive advantage, contributing more than 25% of trade sales and expanding from about 6,500 stores toward a target of 10,000 stores over the next three years. Management highlighted that the network is already a major sales channel and still has room to grow, which should support distribution reach and future volume growth. The broader trade mix has remained stable, indicating that housing-linked retail demand is still holding its share even as industrial volumes grow faster.
- **Ultravolt launch and accelerated scale-up in wires and cables**: UltraTech’s new Ultravolt business has moved quickly from launch to commercial operations, with production and sales already underway for house wire, panel wire, and multicore cable. Customer response has been described as phenomenal, prompting management to accelerate the rollout faster than initially planned. Channel traction has been strong, with more than 1,500 dealers signed up and retail reach exceeding 80,000 points, while distribution coverage has expanded to around 15,000 pin codes, positioning the business for faster growth from its early-stage base.
- **Differentiated product positioning in wires and cables**: The wires business is being positioned around product differentiation rather than discounting, with Class 5 insulation and e-beam technology cited as unique offerings that are not widely available in the market. Management said pricing is broadly at market parity, which suggests the business is building scale without sacrificing pricing discipline. This premium positioning should help support brand strength, customer adoption, and future margin potential as the category matures.
- **Disciplined capital deployment and future profitability catalysts**: Management emphasized a structured approach to growth, with the wires and cables business already ranking number two in installed capacity without requiring further investment beyond the current INR 1,800 crore plan. About INR 1,100 crore has already been spent or committed, and the company expects operating leverage to improve as fixed costs reverse and the business scales. In cement, management also pointed to major kiln shutdowns, WHRS cooler additions, preheater upgrades, and India Cements refurbishment as catalysts that should lift cost efficiency and support a stronger January-March 2028 quarter, while reaffirming the INR 1,400 EBITDA per ton exit-March 2028 target.

**Negatives**

- **Fuel and input cost inflation from geopolitical and supply-side pressures**: The quarter was negatively affected by abnormal weather patterns, including a weak monsoon in some regions and torrential rains or flooding in the East, which disrupted construction activity and reduced volumes and prices there. East-region capacity utilization was left around 60%, showing that local weather disruption materially impaired operations. Management also noted that an unusually weak monsoon created drought pockets in parts of the country, which could weaken rural demand with a lag, especially through farm-income pressure and softer rural housing activity. Although broader demand remained resilient, weather-related volatility remains a recurring downside risk to regional volume growth and price realization.
- **Persistent demand disruption from monsoon variability and regional weather shocks**: The quarter was negatively affected by abnormal weather patterns, including a weak monsoon in some regions and torrential rains or flooding in the East, which disrupted construction activity and reduced volumes and prices there. East-region capacity utilization was left around 60%, showing that local weather disruption materially impaired operations. Management also noted that an unusually weak monsoon created drought pockets in parts of the country, which could weaken rural demand with a lag, especially through farm-income pressure and softer rural housing activity. Although broader demand remained resilient, weather-related volatility remains a clear downside risk to regional volume growth and price realization.
- **Operational bottlenecks and visibility limits in growth initiatives**: A separate negative theme is that execution is not fully keeping pace with growth ambitions. Management said production is not ramping up quickly enough to match the expanded distribution footprint in the new business, and this has already caused stock-out situations. In addition, the company declined to disclose whether it has low-cost fuel or polymer contracts, which limits visibility into near-term cost positioning versus peers. While the business is scaling rapidly and broader capacity additions continue, these comments point to execution constraints, limited transparency on cost advantage, and a risk that near-term demand cannot be fully monetized.

**Plans / guidance**

- {'planned_action': 'Management expects the run rate entering Q3 to be materially better and sees further cement price improvement over the next couple of months as the industry passes through cost increases; October price increases are expected to flow through more fully in Q3 because festive weeks may slow near-term absorption.'}
- {'planned_action': 'Management expects September volumes and continuing price increases to support improving near-term performance into the next quarter, while strong central government capex and improving project awards should support demand in coming quarters.'}
- {'planned_action': 'Additional capacity is expected to come on stream soon, and management sees room to capture further demand once that capacity becomes available.'}
- {'planned_action': 'The company views the current project pipeline as a future demand driver, with around 100 announcements totaling roughly INR 13.4 lakh crores by early September, and expects multiple projects to lift capacity utilization in the Eastern corridor, including in Bihar and West Bengal.'}
- {'planned_action': 'Management expects industry demand to remain strong and believes UltraTech can outgrow the market, supported by capacity additions and a wider market reach.'}
- {'planned_action': 'Rural demand is expected to soften in some areas, while urban housing, infrastructure and private-sector capex should continue growing strongly, supported by non-crop rural activity and prior years of good monsoons as a cushion.'}
- {'planned_action': 'The company said it is on track to reach 240 million tons of capacity as planned and also reiterated confidence in moving beyond that level in the next phase of growth.'}
- {'planned_action': 'On Ultravolt, about INR 1,100 crore of the planned INR 1,800 crore investment has already been spent, with the remaining spend expected over the next two quarters, and management plans to stabilize the network through better fill rates, replenishment, credit discipline and tracking of secondary sales as the dealer base expands.'}
- {'planned_action': 'Management plans to scale Ultravolt faster than originally planned in response to phenomenal market traction, while keeping the business focused on wire-related products and immediate adjacent development of PVC conduit rather than entering fans, tube lights, bulbs or other appliances.'}
- {'planned_action': 'The wires and cables business remains in a build-out phase, with management targeting eventual ramp-up to double output, no board approval beyond INR 1,800 crores of capex, and mature performance expected in fiscal 2028.'}
- {'planned_action': 'Management expects the second half to benefit from a better price run rate, additional capacity and an improving cost structure as scale increases, and believes UltraTech can manage cost pressures better than peers.'}
- {'planned_action': 'The company expects recent September and October price increases to help absorb costs so that EBITDA per ton remains higher year over year in the next two quarters.'}
- {'planned_action': 'Fuel cost is expected to remain around INR 2.2 per kCal through 3Q and 4Q, while management also expects spot realizations to stay about 5% above the Q2 average.'}
- {'planned_action': 'The company plans to keep leverage on a downward path, with net debt to EBITDA expected to fall below 1x by the end of March.'}
- {'planned_action': 'Management expects operating leverage to improve next quarter as fixed-cost absorption reverses.'}
- {'planned_action': 'The company expects trade ratios to remain in the 65% to 67% range even as volumes rise, reflecting sustained retail and housing demand.'}
- {'planned_action': 'Management expects cement demand to remain very strong through March 2029, supported by data center buildouts, private sector capex, industry capacity expansion, semiconductor investments and continued urban housing growth.'}
- {'planned_action': 'Urban real estate and infrastructure demand are expected to remain strong, with land buying by developers in 2025 about 1.5x 2024 levels, around eight announced metro extensions, and particularly robust cement consumption in Mumbai.'}
- {'planned_action': 'Rural demand faces pressure from a weaker monsoon and inflation, but management said about 40% of rural markets are no longer dependent on agriculture and that potential MGNREGA programs could improve rural cash flows.'}
- {'planned_action': 'The cement industry is expected to deliver around 8% first-half growth, with first-quarter growth at 6.5% and second-quarter growth around 9%, and management expects the industry to perform even better from November onward.'}

**Delivered this quarter (executed actions)**

- UltraTech reported improved operating performance despite higher costs, supported by higher capacity utilization on a stronger base, stable or better realizations, efficiency gains, and a 21% increase in net profit.
- Prices turned firmly higher in the second half of September, with trade prices up 7 to 10 per bag month-on-month, non-trade prices increasing even more, and September exiting about 3% above the Q1 average; trade prices rose sharply in the second half of September while the quarter average was held back by a weak August.
- Fuel and raw material costs increased quarter-on-quarter, with fuel expense rising from INR 45 to INR 51.5 per bag and fuel rates reaching about INR 2.09 per kcal, reflecting West Asia-related cost pressure.
- Other fixed costs per ton were 6% lower year on year despite new capacity, as absolute fixed costs rose only 4% versus volume growth of 13.8%, demonstrating operating leverage.
- Demand growth remained strong at 13.8%, above the estimated industry growth of about 10%, with regional growth led by the North and solid contributions from the South, West, Central, and East; industry cement demand is estimated to grow close to 10% year on year, while company volume growth of 13.8% outpaced the market, with North growing more than 20%, South 15% to 20%, East around 5%, West close to 10%, and Central about 10%.
- Capacity utilization reached 71% versus 66% last year, with North and South above 70%, West near 70%, and Central and East around 60% due to prolonged monsoons; management said additional capacity would have enabled more sales.
- A new greenfield cement capacity was commissioned in the Southern markets, where demand and prices are improving.
- UltraTech has reduced its dependence on pet coke to about 25% of its overall fuel mix as part of its response to the elevated fuel-cost environment.
- The company commissioned 4.6 million tons of capacity in September, increasing domestic cement capacity to 204.7 million tons, including 3.6 million tons of greenfield capacity at Petnikota and 1 million ton from debottlenecking at three units.
- The quarter included 116 MW of renewable power and 10 MW of waste heat recovery additions, with the green power index rising further as 47% of power needs were met from non-fossil fuel sources, and AFR systems were commissioned at two plants, taking the thermal substitution rate to about 7.2%.
- UltraTech said it has achieved 2 gigawatts of green power for captive consumption and commissioned AFR systems at two plants, increasing its thermal substitution rate to about 7.2%.
- Ultravolt, the company's wires and cables business, was launched on 3 September and is already in commercial operations, with production and sales underway for house wire, panel wire and multicore cable.
- Ultravolt has rapidly built channel traction, with more than 1,500 UltraTech UBS partners signed up as dealers and retail reach exceeding 80,000 points.
- The company has put in place the core supply chain for the new business, including a mother plant at Jhagadia, one main warehouse, five regional distribution centres and about 16 branch warehouses.
- The wires business is being positioned around differentiated products rather than price cuts, with Class 5 insulation material and e-beam technology seen as premium offerings that are not widely available in the market, while pricing remains at market parity overall.
- The Tamil Nadu levy has already been recognized in the accounts, with management stating there will be no reversal and no further incremental cost from the effective date onward.
- Higher interest costs were linked to INR 5,000 crore of NCDs raised at 7.25% for two months, with management saying the borrowing decision was advantageous in hindsight.
- The company has spent and committed INR 1,100 crores so far in the wires and cables division, within the planned INR 1,800 crore capex, and the business remains in build mode with capacity already sufficient to make it number two in the market on installed capacity.
- Cables and wires will be reported in standalone financials from the next quarter, with management clarifying that the business is a division and remains part of the company’s financials.
- Capex in the wires and cables division has reached INR 1,100 crores to date, including commitments, and machinery is still being delivered to support ramp-up.
- ... more in `stocks/ULTRACEMCO/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management struck a confident but pragmatic tone, saying Q1 FY27 was its strongest first quarter ever across volumes, revenue, EBITDA and profit, even after a sharp imported fuel shock. Domestic grey cement volumes rose 13.1% year over year, capacity utilisation improved to 81%, and operating EBITDA per ton stayed above INR1,200, helped by structural buffers such as renewable power, efficiency gains and better logistics. Brand conversion from Kesoram and India Cements was highlighted as supporting premium realisation, higher-priced trade mix and market share gains, while demand was described as healthy across infrastructure, housing and urban real estate. Pricing also remained constructive, with all-India exit prices improving through June and management seeking further improvement, though without firm guidance. At the same time, it flagged that Q2 FY27 could look softer because of monsoon slowdown, maintenance and war-related fuel costs, with sequential pressure of INR130 to INR140 per ton expected. Management said it remains focused on aggressive capacity expansion, India Cements turnaround efforts and the scheduled wires-and-cables launch in Q3 FY27.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.3** (previous 7.5 at 2026-09-07); NA: none; caps: none; sector label: Cement and building materials

**MGS (management narrative): 8** (previous 8)
- Volumes grew 13.8% YoY vs estimated industry ~10%, indicating share gains and outperformance
- Capacity utilization improved to 71% (from 66% YoY) with South fully sold out, highlighting operating leverage and demand depth
- Commissioned 4.6 MT in September (3.6 MT greenfield + 1 MT debottlenecking), taking domestic capacity to 204.7 MT — a delivered step in the expansion plan
- Pricing turned up sharply late-September: trade prices up 7–10 per bag MoM; exit pricing ~3% above Q1 average and spot realizations ~5% above Q2 average, with October hikes expected to flow through in Q3
- Strengthened cost/energy platform: added 116 MW renewable + 10 MW WHRS; 47% of power from non‑fossil and TSR ~7.2%, supporting margins as volumes scale
- New Ultravolt wires & cables business launched and already commercial with >1,500 dealers, >80,000 retail points and ~15,000 pin codes covered; rollout being accelerated
- Medium-term growth reiterated: on track to 240 MT capacity and INR 1,400 EBITDA/ton exit-March 2028 target; leverage expected to fall below 1x by March

**RSS (risks from the call): 7** (previous 6)
- Input/fuel inflation acknowledged: fuel cost rose from INR 45 to INR 51.5 per bag; pet coke around $180/ton; energy cost ~INR 2.09 per kcal, creating margin headwinds
- Weather-driven disruption: weak monsoon and flooding in the East left regional utilization ~60%, and management cautioned drought pockets could pressure rural demand
- Execution bottlenecks in new business: production ramp not matching distribution footprint, causing stock-outs; limited disclosure on low-cost fuel/polymer contracts reduces near-term cost visibility
- Mitigations articulated: pet coke dependence reduced to ~25%; 116 MW renewable + 10 MW WHRS added; 47% power from non‑fossil and AFR TSR ~7.2%; management expects ~INR 2.2 per kcal energy cost to hold in H2
- Pricing actions underway (late-September and October) expected to offset costs and keep EBITDA/ton higher YoY over the next two quarters
- No legal/regulatory enforcement or governance issues acknowledged; Tamil Nadu levy already recognized with no further incremental cost; leverage targeted <1x by March

**BOS (brokers' opinion): 8** (previous 8)
- Both brokers reiterate Buy with specific upside: Axis TP Rs 13,250 (+24% vs CMP Rs 10,650) and PL TP Rs 14,623 (vs CMP Rs 10,650), anchoring conviction to outer-year EBITDA and expansion plans
- Named, time-bound capacity catalysts corroborated across brokers: 4.6mt commissioned in September; domestic capacity at ~204.7mt en route to 240mt with further additions through FY27–FY28
- Explicit margin/cost levers: premiumisation (premium cement ~37% of sales), higher blending, green energy/AFR and targeted per‑tonne cost‑reduction; Axis cites an EBITDA/tonne target by Mar’28
- ICEM (India Cements) turnaround cited as company-specific driver with unit metrics (ICEM EBITDA/t ~INR511; volume +16% YoY), supporting consolidated earnings recovery
- Balance-sheet catalyst articulated: guidance to delever to sub‑1x net debt/EBITDA over the coming year if cash generation tracks, reinforcing thesis beyond generic sector optimism

**BRS (brokers' risks): 7** (previous 8)
- Worst risk flagged is pricing pass-through under elevated costs: brokers warn that if cement price recovery/hikes do not sustain, margins and cash flow will remain pressured despite volume growth
- Input cost inflation is quantified and persistent: fuel cost per bag up from INR45 to INR51.5; petcoke at USD170–180/t; P&F and freight inflation compressing EBITDA/t to ~INR974
- Execution risk on capacity commissioning/debottlenecking could delay capacity-led earnings benefits (explicitly flagged by Axis and PL)
- Leverage/interest cost pressure near term: ~INR5,000cr NCD issuance and net debt/EBITDA ~1.24–1.26x, with brokers noting higher finance costs until deleveraging
- Supply/fuel availability and macro-cost risks flagged (coal linkage constraints; West Asia-linked fuel/logistics escalation), which could exacerbate margin pressure
- New business execution risk: UltravoLt wires & cables profitability and returns remain unquantified, adding uncertainty to the consolidated return profile

**NPS (news positives): 8** (previous 8)
- 2026-10-07: UltraTech became the first Indian cement company to surpass 2 GW of captive green energy (2,024 MW), now meeting ~48% of its power needs — a consummated, company-specific milestone that strengthens cost stability and ESG positioning
- 2026-09-03 to 2026-09-04: Launched 'Ultravolt' wires & cables business with Rs 18 billion investment; brokers (Morgan Stanley, Jefferies, Motilal Oswal) see potential 3%–7% FY30 revenue/EBITDA contribution; stock reaction positive
- 2026-11-17: Fitch affirmed IDRs at 'BBB-' Stable, citing ~10% FY27–FY29 volume CAGR, ~18% EBITDA margin, and capacity expansion to ~243 MTPA by FYE28 with manageable leverage (~1.5x–1.7x)
- 2026-10-21 to 2026-10-22: Q2 FY27 reported strong operational prints — revenue up 18.8% YoY to Rs 232.95 bn, profit up ~21% YoY to ~Rs 14.9–15.0 bn, domestic grey cement volumes +13.8%; multiple brokerages maintained Buy/raised targets
- 2026-11-13: Paid Rs 39.68 bn dividend to parent Grasim, evidencing robust cash generation and balance sheet strength

**NNS (news negatives): 6** (previous 7)
- 2026-10-19: Q2 net profit (Rs 14.94 bn) missed analyst estimates (Rs 17.05 bn) despite a revenue beat; shares fell ~2.1%–2.4% on the day, reflecting a real, company-specific negative surprise
- 2026-10-19: Management commentary highlighted persistent raw material, power & fuel, and freight cost pressures (CFO cited West Asia crisis/fuel volatility), implying margin headwinds and need for further price hikes
- 2026-11-17: UltraTech moved the Supreme Court amid ongoing CCI cartelisation probe proceedings (Delhi HC allowed BAI participation) — continued antitrust scrutiny raises regulatory overhang (no penalty/action yet)
- 2026-10-27: Sector reports reiterated UltraTech’s profit shortfall versus estimates due to higher input costs, reinforcing the operational headwind theme
- 2026-10-19: Approval of a corporate guarantee up to USD 55 million for UHG Holdings introduces modest contingent exposure, noted in coverage

## 6. Broker reports (S3 `aiBrokerReport_output/ULTRACEMCO/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-19** (Q2FY27): Buy; TP 14623 (previous 14691); CMP 10650  [`Main_ULTRACEMCO_Q2FY27_3875dc8b37a3138a7f760589.json`]

Thesis: The stock thesis rests on resilient volume growth and improving realizations which together support revenue momentum, while management's disciplined capacity additions and cost-efficiency measures underpin the expectation of margin recovery. The ICEM business has turned around operationally and is materially improving unit economics after acquisition, supporting consolidated earnings recovery conditional on further pricing. Near-term profitability is being squeezed by higher fuel, petcoke and freight costs, but management is pushing through price hikes and expects full benefit of recent increases to flow into subsequent quarters. The Buy call and target price are anchored to outer-year EBITDA and capacity expansion assumptions rather than to the current quarter's earnings, making the call dependent on sustained pricing and execution on the expansion plan.

Catalysts: Further price hikes and spot realization improvements that would restore unit margins; Successful ramp-up of recent capacity additions and the next organic expansion toward 240mt that improves utilisation and spreads fixed costs; Continued ICEM operational improvement translating into sustained positive EBITDA/t; Renewable capacity additions and AFR/efficiency gains that lower fuel intensity and reduce unit cost; Management guidance and execution that demonstrates net-debt/EBITDA reduction as projected

Risks: Elevated fuel costs and volatile petcoke prices that directly compress EBITDA/t; Rising freight costs driven by higher diesel and longer lead distances that reduce margin per tonne; West Asia-led cost inflation or an escalation of the conflict that could raise fuel and logistics costs further; Weak monsoon or regional demand shocks that could dent rural and construction demand; Execution risk on organic expansion plans (delays or cost overruns) that would postpone capacity-led earnings benefits; Coal/coal-linkage or domestic coal availability constraints that force higher-cost fuel mixes; Temporary leverage pressure from capex, dividends or NCD issuances increasing interest costs until deleveraging occurs; If pricing momentum stalls, the ability to pass through elevated input costs is limited and margins would remain depressed

**Axis Direct, 2026-10-21** (Q2FY27): Buy; TP 13250 (previous 14000); CMP 10650  [`Main_ULTRACEMCO_Q2FY27_3ebc4762dda7cab4677c0641.json`]

Thesis: UltraTech's recommended upside is driven by ongoing capacity additions and volume-led growth, anchored by recent commissioning that expands consolidated grey cement capacity and planned MT﻿PA additions in the next two years. Margin expansion is expected from operating leverage, higher blending ratio, premiumisation and targeted cost reduction (including a cumulative cost-reduction target cited by management and an EBITDA/tonne target by Mar'28). The valuation call rests on price recovery and efficient ramp-up of new capacity; sustained realisation improvements and successful commissioning are required for the earnings trajectory to validate the target price.

Catalysts: Commissioning of new capacity and debottlenecking that increases consolidated grey cement capacity (recent commissioning and planned MT﻿PA additions); Sustained cement price increases and favourable realisations across regions; Higher share of premium products and rising blending ratio supporting margin expansion; Cost-reduction initiatives including green energy adoption and targeted cost savings per tonne; Ramp-up of the UltravoLt wires & cables business and its distribution network expansion; Continued strong volume demand from housing, infrastructure and private-sector capex

Risks: Lower realisation and demand in its key market, and a delay in capacity expansion; Higher input costs (pet coke, constrained coal availability and higher industrial diesel) may impact margins; Rising finance costs following debenture issuance and higher net debt levels; Execution risk on capacity commissioning and debottlenecking; Wires and cables business profitability and returns remain unquantified; If cement price recovery does not materialise, margins and cash flow will be pressured; Front‑loaded collections or monetisation timing changes could alter cash flow assumptions; Regional demand weakness could negate fixed-cost absorption benefits

Q1FY27 reports (for TP changes): Motilal Oswal: Buy TP 13800; Axis Direct: Buy TP 14000; Motilal Oswal Financial Services: Buy TP 13800

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ULTRACEMCO/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-17 [Credit Rating Affirmation and Stable Financial Outlook; +0.8/-0.1]: Fitch Ratings has affirmed UltraTech Cement's Long-Term Foreign- and Local-Currency Issuer Default Ratings (IDRs) at 'BBB-' with a Stable Outlook. This reflects the company's leading market position in India, cost-efficient operations, robust long-term demand growth potential, and a modest leverage profile. Key drivers include projected 10% CAGR in sales volume (FY27-FY29), healthy EBITDA margins 
- 2026-11-17 [Legal Challenge in Cartel Probe; +0.0/-0.8]: UltraTech Cement has moved the Supreme Court to challenge a Delhi High Court judgment. The judgment upheld the Competition Commission of India's (CCI) decision to allow the Builders Association of India (BAI) to participate in an investigation into alleged cartelisation and price manipulation by cement manufacturers. This indicates ongoing legal scrutiny regarding competition practices within the 
- 2026-11-13 [Dividend Contribution to Grasim's Profit; +0.95/-0.0]: Grasim Industries reported a significant surge in its profits, primarily attributed to the dividend income received from UltraTech Cement Ltd. This indicates UltraTech Cement Ltd's strong financial performance and profitability, enabling it to distribute dividends to its shareholders, including Grasim Industries.
- 2026-11-12 [Analyst Outlook & Earnings Recovery for Cement Sector; +0.85/-0.05]: Systematix brokerage projects a significant earnings recovery for Indian cement manufacturers, including UltraTech Cement, in H2FY27. This recovery is anticipated due to higher cement prices, recent price hikes in September-October, and a projected decline in energy costs (coal and petcoke) driven by falling oil prices. The brokerage also forecasts robust cement demand growth of 8-9%, supported by
- 2026-10-27 [UltraTech Cement's Q2 Performance and Cost Pressures; +0.3/-0.5]: UltraTech Cement Ltd reported a 21.3% rise in its quarterly profit. However, this result fell short of analysts' estimates, primarily due to the impact of higher input costs. This information is highlighted in the context of other cement companies (ACC and JSW Cement) also facing significant cost pressures and reporting lower profits or plunges in profitability during the same period.
- 2026-10-22 [UltraTech Cement: InCred Equities' 'Add' Rating and Bullish Outlook; +0.85/-0.0]: InCred Equities maintains an 'Add' rating on UltraTech Cement, setting a target price of Rs. 13,600, implying a 27.7% upside potential. The brokerage remains bullish due to visible volume growth and anticipated profitability improvement, despite the stock's recent underperformance (down 11% in a year). They expect a recovery ahead, driven by strong demand fundamentals.
- 2026-10-22 [Strong Volume Growth and Positive Demand Outlook; +0.9/-0.0]: UltraTech Cement reported robust sales volume growth of 12.9% YoY (38.2 mt) and domestic grey cement volume growth of 13.8%, outperforming the industry. Management projects India's cement demand to grow around 10% YoY in Q2FY27 and 7.5-8% for H1FY27, with further improvement expected post-monsoon and festive season from mid-November 2026. Key growth drivers include infrastructure development, hous
- 2026-10-22 [Improving Cement Pricing and Focus on Profitability; +0.8/-0.0]: Cement prices remained largely stable quarter-on-quarter, with weakness in August 2026 offset by improvements in September. Trade prices saw a month-on-month increase of Rs. 7-10 per bag in September, and October 2026 prices were approximately 5% higher than the Q2 average. Management anticipates further price improvements in the coming months, with the full impact of recent hikes expected in Q3FY
- 2026-10-22 [Mixed Share Performance and Identified Downside Risks; +0.25/-0.4]: UltraTech Cement's shares have shown mixed performance, declining 11.72% over the past year, 8.44% YTD, and 0.95% over the past month, though with a marginal uptick of 0.31% in the past week. Longer-term returns are positive (28.78% over 3 years, 52.40% over 5 years). InCred Equities identified key downside risks as weak demand and pricing, and a rise in input costs.
- 2026-10-21 [Cost Management & Pricing Strategy; +0.8/-0.1]: UltraTech Cement is implementing price hikes to offset rising raw material and fuel costs (petcoke, coal). Analysts from Nomura, Systematix, Emkay, and Jefferies view these price increases as sufficient to protect margins and maintain profitability, with some considering UltraTech a top pick. Management's focus has shifted to pricing recovery and margin protection amidst elevated costs, with expec
- 2026-10-21 [Leadership Transition; +0.3/-0.0]: Kailash Chandra Jhanwar, the current Managing Director of UltraTech Cement, will transition to the role of non-executive Vice Chairman from January 1, 2027, after completing his term as MD. KK Maheshwari will step down from the non-executive Vice Chairman role. Jhanwar brings extensive experience in finance, operations, M&A, capacity expansion, digital innovation, and green energy initiatives, hav
- 2026-10-21 [Strong Q2 FY27 Financial Performance; +0.9/-0.0]: UltraTech Cement reported a robust Q2 FY27, with consolidated profit increasing by 21.27% to Rs. 1,501.38 crore and revenue up 18.81% to Rs. 23,295.07 crore. This strong performance was driven by a 13.8% rise in domestic grey cement sales volumes, 2.6% increase in white cement sales, cost optimization, a wider market footprint, and a focus on premium products. The company also saw an increase in c
- 2026-10-19 [Q2 Financial Performance & Cost Headwinds; +0.4/-0.5]: UltraTech Cement reported a 21.3% year-on-year increase in Q2FY27 consolidated net profit to 14.94 billion rupees, but this fell short of analysts' estimates of 17.05 billion rupees. Consolidated revenue from operations grew 18.8% year-on-year to 232.95 billion rupees, surpassing street expectations. Domestic cement sales volumes climbed 13.8%. Operating EBITDA margin expanded by 19 bps year-on-ye
- 2026-10-19 [Market Reaction to Q2 Results; +0.0/-1.0]: Following the Q2 results, UltraTech Cement's shares experienced a negative reaction, falling between 2.11% and 2.36% and tumbling 5.3% from the day's high. This decline was primarily driven by the profit miss against analyst expectations and concerns over persistent cost pressures.
- 2026-10-19 [Strategic Growth & Sustainability Initiatives; +0.9/-0.0]: UltraTech Cement is progressing with its organic growth capex program, aiming to expand capacity to over 240 MTPA by March 2028. The company also achieved a significant milestone by commissioning 2 GW of captive green power capacity and a 10 MW Waste Heat Recovery System, which collectively meet approximately 48% of its current power requirements, demonstrating a commitment to sustainability and o
- 2026-10-19 [Leadership Transition; +0.0/-0.0]: The Board of UltraTech Cement approved the re-designation of Kailash Chandra Jhanwar as Non-Executive Vice Chairman, effective January 1, 2027, upon the completion of his term as Managing Director on December 31, 2026. Concurrently, K. K. Maheshwari will relinquish his role as Non-Executive Vice Chairman.
- 2026-10-19 [Corporate Guarantee & Group Diversification; +0.2/-0.1]: UltraTech Cement approved a corporate guarantee of up to USD 55 million for UHG Holdings. Separately, the broader Aditya Birla Group, to which UltraTech belongs, launched a new venture, UltraVolt, in the wires and cables segment with an Rs.1,800-crore investment, aiming to become a top two player in India within five years.
- 2026-10-07 [Expansion of Green Energy Capacity and Decarbonization Efforts; +0.95/-0.0]: UltraTech Cement has become the first Indian cement company to surpass 2 GW of captive green energy capacity, reaching 2,024 MW. This milestone was achieved by commissioning an additional 116.55 MW of wind capacity and 10 MW of waste heat recovery. The company's green energy portfolio, comprising 1,580 MW of renewable energy and 444 MW of Waste Heat Recovery Systems (WHRS), now meets approximately

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Volume growth** (infra / cement): MT sold YoY; vs industry growth. Source: PPT
- **Capacity utilisation** (infra / cement): %. Source: PPT, concall
- **EBITDA per tonne** (infra / cement): Rs/t vs the previous year and the company's target. Source: PPT
- **Realisation and cost per tonne** (infra / cement): price per tonne; power and fuel cost per tonne. Source: PPT
- **Capacity additions** (infra / cement): MTPA added vs plan; acquisitions integrated. Source: PPT
- **Net debt** (infra / cement): net debt trend through the capex cycle. Source: PPT (half-year balance sheet); DB net debt at FY-end (same date)

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

