# GRASIM: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Grasim Industries Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/GRASIM/`.

- **infra** (SCTR_0005): universe; sub-sector **cement** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 219,710 cr; rank (trading universe) 44; GICS Construction Materials; last results 2026-11-13.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 95,701 cr | 16,331 cr | 17.1 | 7,034 cr | 107.43 | 10.0 | 0.99 | 8,676 cr | 89 cr |
| 2023 | 117,627 cr | 16,949 cr | 14.4 | 6,827 cr | 104.47 | 8.8 | 1.31 | -12,710 cr | -24,746 cr |
| 2024 | 130,978 cr | 21,632 cr | 16.5 | 5,624 cr | 91.35 | 6.7 | 1.55 | -10,719 cr | -30,204 cr |
| 2025 | 148,478 cr | 21,594 cr | 14.5 | 3,706 cr | 57.67 | 4.0 | 1.91 | -16,505 cr | -33,686 cr |
| 2026 | 175,431 cr | 28,274 cr | 16.1 | 4,966 cr | 94.01 | 4.9 | 2.20 | -17,810 cr | -33,436 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 4,906 cr; 1y / 3y TTM NI CAGR 19.051 / -9.527; quality comment: valid data
- Net debt Rs 202,135 cr at 31-Mar-26 (total debt 227,853 - cash 25,718, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 30,795 cr at 30-Sep-26; gross debt FY21 79,078, FY22 74,744, FY23 103,039, FY24 137,155, FY25 186,326, FY26 227,853. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.12; P/E 44.8 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 33.1 / 26.8
- P/E on 5y avg EPS 35.6x vs trailing P/E 44.8x; LTM EPS / 5y avg 0.79 (earnings below normal) (EPS FY22-26 [107.43, 104.47, 91.35, 57.67, 94.01]; LTM 72.3; rebal_data_bank 04-Dec-26). Sub-sector opt-in metric; context, not a mark.
- Estimates: FY1 revenue growth 11.814; FY1 / FY2 EPS growth 35.320 / 67.439
- Price: close 3,239.00; change 1m / 3m / 6m / 1y 8.6% / -2.0% / 4.4% / 18.2%; distance from 52-week high -5.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 45.35% (1.47 pp), MF 5.52% (-0.88 pp), FII 14.55% (-0.13 pp), pledged n/a%
- Street: 9 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 5.8737, STG 74.9201, LTG 25.26, value 84.4575, RS 1y 68.125, momentum 60.8309; bottom-quintile: quality [cutoff: 0.98185, got: 0.5986], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):      fwd_pe_1y [cutoff: 74.0258, got: 74.0684],  quality_score [cutoff: 0.98185, got: 0.5986], .
Liquidity: avg Rs 220.2988 cr/day; % days 100; one-mil % 0.0454; max 0.2964.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/GRASIM/quarterly.csv` <- https://www.screener.in/company/GRASIM/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 1734 vs workbook 898.97; Mar 2025: screener 2973 vs workbook 1208.88; Jun 2025: screener 2771 vs workbook 1418.68; Sep 2025: screener 1498 vs workbook 594.52 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 34223.0 | 13.0 | 6026.0 | 18.0 | 403.0 | 1830.0 | 983.0 | 4.78 |
| Dec 2024 | 35378.0 | 11.0 | 6804.0 | 19.0 | 382.0 | 2308.0 | 1734.0 | 12.45 |
| Mar 2025 | 44267.0 | 17.0 | 8750.0 | 20.0 | 485.0 | 3996.0 | 2973.0 | 21.98 |
| Jun 2025 | 40118.0 | 16.0 | 8822.0 | 22.0 | 376.0 | 3837.0 | 2771.0 | 20.87 |
| Sep 2025 | 39900.0 | 17.0 | 7671.0 | 19.0 | 406.0 | 2510.0 | 1498.0 | 8.13 |
| Dec 2025 | 44312.0 | 25.0 | 8870.0 | 20.0 | 65.0 | 3051.0 | 2233.0 | 15.23 |
| Mar 2026 | 51101.0 | 15.0 | 10874.0 | 21.0 | 143.0 | 4960.0 | 3684.0 | 27.86 |
| Jun 2026 | 48716.0 | 21.0 | 11152.0 | 23.0 | 318.0 | 5183.0 | 3846.0 | 31.53 |
| Sep 2026 | 50105.0 | 26.0 | 9722.0 | 19.0 | -372.0 | 2696.0 | 1029.0 | -3.44 |

## 3. Return since the last rebalance

- infra: -4.3% (2026-09-16 -> 2026-12-03); vs benchmark -11.0 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/GRASIM/Q2FY27/`)

Call: 2026-11-17; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/90073.pdf

**Summary**

Management framed the quarter as one of broad-based growth, even as some businesses faced seasonal and competitive pressure. Consolidated revenue reached a record ₹50,105 crores in Q2FY27, up 26% year on year, while trailing 12-month revenue rose to ₹194,234 crores, leaving the business close to the ₹2 lakh crores mark. The tone was confident about India’s structural demand backdrop, supported by domestic activity, infrastructure spending and policy support, even against a challenging global environment. Within the portfolio, the paints business continued to scale rapidly, with Birla Opus revenue up 35% in the quarter to ₹1,337 crores and the dealer network expanding beyond 61,000 outlets across more than 12,600 towns, alongside stronger contractor-led secondary demand. Management also acknowledged that Q2 is typically softer for decorative paints, with flat realizations, lower volumes and higher trade discounts weighing on sequential performance. Despite that, it reiterated its 50% revenue growth target for paints, said October trends were better, and expects a significantly stronger second half. The ₹10,000 crore paints capex plan remains unchanged.

**Positives**

- **Macro Tailwinds Supporting Long-Term Growth**: Management highlighted a constructive structural backdrop despite global uncertainty, with artificial intelligence, digital infrastructure, and technology-led productivity gains seen as important growth supports. India was described as one of the fastest-growing major economies, with resilient domestic demand, services activity, infrastructure spending, and government support for manufacturing and capital expenditure underpinning the outlook. The IMF’s FY27 GDP growth forecast for India was raised to 7%, and management also reiterated that the country’s structural growth opportunity remains intact through priorities such as Viksit Bharat, urbanization, rising consumption, and continued policy support.
- **Record Financial Performance and Strong Core Operating Momentum**: The company delivered an all-time high quarterly performance, with consolidated Q2 FY27 revenue reaching ₹50,105 crore, up 26% year on year, and standalone revenue rising 33% to ₹12,747 crore. Trailing 12-month consolidated revenue climbed to ₹194,234 crore, approaching the ₹2 lakh crore milestone. Core businesses including cellulosic fibers, chemicals, and textiles contributed strongly, while cash profit and standalone EBITDA were also robust, supported by operating strength and dividend income. These results demonstrate broad-based momentum across the portfolio and reinforce the company’s ability to scale profitably.
- **Diversified Portfolio Strengthening Resilience and Growth**: Management repeatedly positioned the company’s diversified mix across cellulosic fibers, chemicals, building materials, paints, B2B e-commerce, and renewables as a key source of competitive strength and long-term growth. The balanced structure is expected to provide resilience through core cash-generating businesses while growth businesses create scale and future earnings potential. This portfolio breadth is already supporting strong operating momentum and should continue to help the company capture opportunities across multiple end markets.
- **Birla Opus Scaling Rapidly Through Distribution, Brand Building, and Product Expansion**: Birla Opus is progressing from market entry to meaningful scale-up, with H1 FY27 revenue of ₹3,000 crore, up 50% year on year, and Q2 revenue of ₹1,337 crore, up 35%. Volume growth remained strong, with H1 volumes up 33% and Q2 volumes up 20%, while the retail footprint expanded to more than 61,000 dealers across over 12,600 towns and more than 44,000 dealers billing in the quarter. The business also built the largest exclusive franchise network in decorative paints in India, expanded its product portfolio with 11 new products and over 360 SKUs in the quarter, and maintained premium and luxury products at about 63% of sales value, all of which support a stronger long-term competitive position.
- **Strengthening Brand Equity and Consumer Pull in Decorative Paints**: Brand-building efforts in Birla Opus are showing clear progress, with aided awareness reaching 92% and unaided awareness at 59% after two years of campaigns. Internal studies suggested the brand has quickly become the second most loved in decorative paints, and management is now shifting toward a more targeted mix of brand-led and product-led communication. Regional cultural activations, contractor engagement, and sustained promotion such as the 10% free paint offer are helping deepen consumer resonance, improve top-of-mind recall, and convert awareness into preference.
- **Institutional and Trade Network Expansion Driving Near-Term Momentum**: The company has built a broad execution platform to support sales conversion, including nearly 150 depots, a rapidly expanding retail base, and strong contractor-painter engagement. PaintCraft has extended across more than 7,700 PIN codes and nearly 12,000 sites have been executed, while the institutional channel grew 59% year on year with nearly 10,000 project sites added in the quarter and more than 60,000 in the pipeline. Management expects institutional volumes to accelerate in the second half, and the expanding distribution and logistics network is intended to improve service levels, consumer pull, and profitable growth.
- **Birla Pivot Emerging as a Scaled and Profitable Digital B2B Platform**: Birla Pivot is gaining traction as a large B2B e-commerce platform, with Q2 FY27 revenue up 66% year on year to ₹2,785 crore and the annualized run rate crossing ₹11,000 crore. The retail business is already EBITDA-profitable, validating the platform model, and management is now focused on improving economics through deeper customer engagement, a broader supplier ecosystem, better margins, tighter working capital, and operating leverage. Integrated financing solutions through Pivot Vault and bank/NBFC partnerships should improve purchasing capacity, customer retention, and transaction sizes, while management remains on track to reach break-even in H2 FY27 and has targeted ₹12,000 crore of revenue in FY27.
- **Cellulosic Fibers and Chemicals Benefiting from Capacity Additions and Favorable Pricing**: The cellulosic fibers business delivered 29% revenue growth to ₹5,344 crore, supported by volume growth, favorable product mix, and stable realizations, while management continues to view the segment as a sustainable growth opportunity. Specialty fiber expansion is underway in two phases, with Phase I nearing completion and Phase II progressing through advanced environmental clearance stages. In chemicals, revenue rose 15% to ₹2,759 crore, and recently commissioned chlorine derivative projects at Vilayat, including CPVC and epichlorohydrin, are expected to lift chlorine integration to 67%. These capacity additions, combined with stronger demand conditions and improved integration, support the outlook for future growth.
- **Renewables and Sustainability Creating Long-Term Value**: The company’s renewable platform continued to expand, with capacity rising 269 MW year on year to 2.2 GWp, and CCI approval received for the Sprng acquisition, which management expects to close within the current calendar year. Following the acquisition, total operational and under-construction capacity is expected to reach about 10 GW, supporting a long-term ambition of 20 GW. Sustainability metrics are also improving, with renewable power usage rising from 11% in FY25 to 26% in H1 FY27 and recycled or reused water remaining above 50% of freshwater withdrawal, strengthening the company’s environmental profile and strategic positioning.
- **Operational Recovery and Improved Execution Across Businesses**: Management reported meaningful operational normalization, particularly at the Vilayat power plant, where reliability improvements, OEM support, a new boiler, and grid connectivity have materially reduced disruptions and are expected to limit future production impact. In paints, October trends were stronger than earlier in the year, with consumer and contractor activity improving and management remaining confident in achieving full-year growth targets. The company also noted that secondary sell-out growth, contractor advocacy, and higher throughput from existing dealers are supporting momentum, suggesting that execution improvements are beginning to translate into better commercial outcomes.

**Negatives**

- **Global macro uncertainty and inflationary pressure**: The external environment remains a clear headwind, with growth still positive but weighed down by geopolitical tensions, energy market disruptions, trade uncertainty, supply chain risks, tighter financial conditions, and elevated inflation. Management highlighted that global GDP growth is only expected to be around 3.1% in 2026 while inflation stays high at about 4.7%, and risks from West Asia tensions, sovereign debt concerns, and energy volatility continue to cloud the outlook. In India, inflation pressure from energy and food costs has also intensified, prompting a 25 bps repo rate increase to 5.5%, which reinforces the risk of a less supportive rate environment for demand and margins.
- **Weakness in caustic soda and epoxy market conditions**: The chemicals portfolio is facing pressure from softer global pricing and sluggish demand in key value chains. Caustic soda prices remain weak, with CFR Southeast Asia at a five-year low of USD 390 per ton, driven by reduced demand from Middle East alumina outages and higher Chinese supply after turnarounds. The epoxy value chain is also under margin pressure as BPA and ECH prices rise while demand stays soft, creating an unfavorable price-volume tradeoff and limiting the ability to fully pass through higher input costs without sacrificing volumes.
- **VSF margin compression from input-cost inflation**: Viscose staple fiber profitability declined sequentially because of a sharp rise in sulfur prices and higher pulp costs, with only partial pass-through possible due to the limits of the textile value chain. Management described the resulting margin pressure as near-term but meaningful, and the business remains exposed to further cost volatility if sulfur or pulp inputs stay elevated. Lower crude could also pressure polyester fiber pricing and freight next quarter, adding to the broader fiber margin uncertainty.
- **Paints growth disruption from weak demand and competitive discounting**: The paints business had a weak quarter due to soft consumer demand, seasonality, and a more promotional industry backdrop that raised trade discounts and weighed on secondary sales. Revenue fell 20% quarter on quarter, with flat net realizations despite higher dealer price lists, showing that lower volumes rather than pricing were the main driver of weakness. The company also did not gain revenue market share in the quarter because certain competitors posted stronger-than-expected primary sales, while institutional sales declined sequentially as monsoon-related exterior painting activity and builder demand softened.
- **Profitability pressure from raw-material inflation in paints**: Paint profitability remains materially constrained by crude-linked raw material inflation, with input costs still far above original assumptions and contributing to margin pressure. Management noted that crude-linked costs rose from pre-war levels of roughly 65%–70% to as high as 110% and have remained elevated, meaning the business is still operating with a cost base that is unfavorable relative to earlier expectations. Although pricing and operational initiatives are underway, the margin recovery path remains uncertain until scale and pricing power improve further.
- **AV Nackawic pulp joint venture deterioration and closure-related losses**: The AV Group NB pulp joint venture has become a material negative overhang after worsening economics, reliability issues, higher maintenance costs, and negative cash flow led to the decision to idle the Nackawic pulp mill. A substantial exceptional charge was booked in the quarter, including ₹825 crore on a standalone basis and ₹767 crore consolidated, which weighed on reported PAT. The company is also required to contribute its share of a capital infusion to cover closing liabilities and past losses, underscoring that the asset had turned uneconomic and was actively dragging on profitability.

**Plans / guidance**

- India’s structural growth opportunity remains intact, supported by government priorities around Viksit Bharat, manufacturing, urbanization, and rising consumption, which management believes should continue to create broad-based opportunities across the company’s businesses.
- Birla Opus is moving from market-entry mode to a phase focused on gaining market share, accelerating growth, and building a profitable, sustainable platform through stronger distribution, brand investment, product quality, exclusive franchise coverage, and deeper customer and influencer engagement.
- The company said it will compete more aggressively through its ongoing distribution buildout, brand strength, product quality, exclusive franchise network, and broader engagement with customers and influencers, while phasing down prices versus the market leader only gradually and staying close to the monopoly player after adjusting for the 10% impact referenced by management.
- Management is targeting double-digit revenue market share in H2 FY27 for Birla Opus, with the execution already underway to reach that goal through town-by-town and dealer-by-dealer expansion; retail coverage has exceeded 61,000 dealers across more than 12,600 towns, and more than 44,000 dealers billed products in Q2.
- Management expects institutional volumes to accelerate in the second half as the project pipeline progresses, supported by nearly 10,000 project sites added in the quarter and more than 60,000 project sites now at various stages of work.
- The company is focusing on improving productivity across its expanding distribution network so that greater reach converts into stronger sales, better consumer pull, and profitable growth rather than just numerical expansion.
- Birla Opus’s product pipeline will continue to emphasize differentiated offerings, superior performance, and premiumization, with the portfolio already at 239 products and over 2,300 SKUs after 11 new products and more than 360 SKUs were added.
- Management is expanding the portfolio to address a broader range of consumer needs, applications, and price points, while aiming to move Birla Opus from shelf presence to dealer and consumer preference; premium and luxury products still contribute about 63% of sales value.
- Birla Opus is transitioning from brand-awareness campaigns to more product-led sub-brand advertising in the second half, with management expecting additional sub-brand promotions and positioning the business as a full waterproofing solutions company.
- Management wants Birla Opus to become a brand that painters recommend with confidence, using its contractor and painter base of nearly 1 million users since launch, including over 3 lakh users who applied Opus paint in the second quarter.
- Management expects to sustain current momentum through the quarter and deliver a strong Q3 in both volume and value terms, using execution, dealer and contractor activation, and consumer engagement to convert the festival season into stronger business performance.
- Management framed the next stage for Birla Opus as converting existing capabilities into economic value by turning reach into productivity, awareness into preference, and scale into profitable growth, with market-share gains expected to support sustainable profitability.
- The decorative paints strategy is centered on expanding distribution, strengthening brand recognition, deepening customer relationships, and improving execution to convert capability-building into profitable growth; management reiterated its ambition to become India’s second-largest decorative paints company and build a ₹10,000 crore brand by FY28.
- Management expects India’s online B2B share to rise from about 2% in FY26 to 5% by 2030, implying a roughly USD 200 billion B2B e-commerce market, and sees Birla Pivot as a scaled digital commerce platform that will benefit from this shift.
- Birla Pivot is being developed into a scaled digital B2B commerce platform that connects businesses with suppliers through a more organized, technology-led procurement experience, with the growth focus shifting from customer acquisition to engagement, repeat transactions, higher active buyer counts, and a broader product mix among existing customers.
- Deeper brand and seller partnerships are expected to improve product availability, pricing competitiveness, fulfillment capabilities, OTIF delivery, supply chain reliability, and customer experience, supporting retention and higher transaction volumes.
- An integrated financing ecosystem is being built through Pivot Vault and bank/NBFC partnerships to address working capital constraints for dealers, contractors, and MSME customers, with management expecting these financing solutions to improve purchasing capacity, enable larger transactions, enhance retention, and unlock incremental business opportunities.
- Management aims to cross ₹12,000 crores of revenue in FY27 for Birla Pivot, implying nearly 50% year-on-year growth on a large base, and said the platform remains on track to reach break-even in H2 FY27.
- Birla Pivot is entering a new phase in which the focus will shift toward stronger economics through deeper customer engagement, a larger supplier ecosystem, improved margins, tighter working capital management, and greater operating leverage; gross margin has continued to improve, though Q2 FY27 EBITDA was impacted by one-time employee-related expenses.
- Cellulosic fibers are positioned as a key growth area because of cotton supply constraints, sustainability advantages, and a structural gap in textiles, and management is expanding specialty fiber capacity in two phases to 165,000 tons per annum, with Phase I of 55,000 tons per annum nearly through procurement deliveries and Phase II of 110,000 tons per annum awaiting advanced-stage environmental clearance submission.

**Delivered this quarter (executed actions)**

- Consolidated Q2FY27 revenue reached a record ₹50,105 crore, up 26% year on year, while trailing 12-month revenue rose to ₹194,234 crore, up 7% versus FY26 and nearing the ₹2 lakh crore milestone; standalone revenue also hit an all-time high of ₹12,747 crore in Q2, up 33% year on year.
- Birla Opus was scaled up over the past two years through manufacturing capacity, pan-India distribution, brand investment, portfolio expansion, and deeper engagement with dealers, contractors, painters, architects, builders, and engineers, which translated into broader market reach, stronger brand salience, and a larger distribution footprint.
- Birla Opus delivered H1 FY27 revenue of ₹3,000 crore, up 50% year on year, and Q2 revenue of ₹1,337 crore, up 35%, while volume growth remained strong at 33% in H1 and 20% in Q2.
- Birla Opus reduced prices versus the market leader in a phased manner as brand confidence improved, and by September its pricing gap was within 2%–4% of the monopoly player excluding the stated 10% impact.
- Birla Opus expanded its retail distribution base to more than 61,000 dealers across over 12,600 towns, with over 44,000 dealers billing in Q2, and increased its exclusive franchise network by about 300 stores to 1,760+ operational outlets.
- The company built a distribution and logistics backbone of nearly 150 depots and expanded the institutional channel, which grew 59% year on year with nearly 10,000 project sites added in the quarter and more than 60,000 sites now in the pipeline or at various stages of work.
- In Q2, the company added 11 new products and more than 360 SKUs, taking the portfolio to 239 products and over 2,300 SKUs across trade and institutional categories.
- The waterproofing portfolio delivered 2x revenue growth year to date, becoming a standout category within the broader product mix.
- Birla Opus maintained uninterrupted daily advertising and achieved aided brand awareness of 92% and unaided awareness of 59% in Q2; internal studies also showed it had quickly become the second most loved decorative paints brand.
- PaintCraft expanded to more than 7,700 PIN codes, revenues grew 1.5x versus the prior quarter, and nearly 12,000 sites were executed across metros, larger towns, and smaller towns.
- Nearly 1 million contractors and painters have applied Birla Opus products at least once since launch, including over 3 lakh in Q2, while secondary volume through contractor-painter scans grew 34% year on year versus 20% growth in primary sales volume.
- Birla Pivot generated strong traction across customers and suppliers, with meaningful transaction activity across project and retail channels, month-on-month order growth, and a retail business that is already EBITDA-profitable.
- Birla Pivot’s Q2 FY27 revenue increased 66% year on year to ₹2,785 crore, taking the annualized revenue run rate above ₹11,000 crore.
- Grasim booked an exceptional charge of ₹825 crore standalone and ₹767 crore consolidated in Q2 FY27 after the AV Group NB joint venture decided to idle the Nackawic pulp mill, which affected reported PAT; excluding this charge, consolidated PAT was ₹536 crore and standalone PAT was ₹3,132 crore, while consolidated PBT still grew 34% year on year and adjusted PAT declined 10%.
- The AV Nackawic pulp mill was taken idle from October 2026 because post-COVID reliability issues, higher maintenance costs, and negative cash flow had made the operation uneconomic, and Grasim is providing its 45% share of a ₹625 crore one-time capital contribution over four years to cover liabilities and close out the asset.
- Standalone EBITDA rose 2.6x to ₹4,615 crore, driven by dividend income from UltraTech, and cash profit for the quarter reached ₹3,968 crore, up 2.5x year on year.
- Cellulosic fiber revenue increased 29% year on year to ₹5,344 crore, supported by volume growth, favorable product mix, and stable domestic realizations despite geopolitical issues and higher input and logistics costs.
- Chemicals revenue increased 15% year on year to ₹2,759 crore, with broad-based growth across caustic soda, chlorine derivatives, and specialty chemicals; the company also remained India’s leading pan-India chlor-alkali player with nearly 2.6 million tons per annum of capacity.
- At Vilayat, two chlorine derivative projects were commissioned: a 50,000-ton CPVC plant in August 2026 and a 50,000-ton epichlorohydrin plant in October 2026, and chlorine integration is expected to improve to 67% as these projects ramp up.
- UltraTech posted total sales volume of 38.2 million tons, up nearly 13% year on year, and delivered EBITDA growth of 17% year on year despite elevated fuel and raw material costs, aided by stable pricing, efficiency gains on power, improved capacity utilization, and operating efficiencies.
- ... more in `stocks/GRASIM/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a quarter of broad-based growth, with record consolidated revenue of INR48,716 crores, up 21% year over year, extending a 24-quarter streak, while the standalone businesses became a more material driver of both growth and profitability. Standalone revenue rose 28% to INR11,795 crores and EBITDA more than doubled to INR1,094 crores, underscoring stronger operating leverage, while Birla Opus itself grew 64% year over year to INR1,661 crores and gained further share in decorative paints, with management saying it is now India’s third-largest brand by revenue. The call also emphasized rapid distribution expansion, premiumisation, and brand building, alongside service and platform initiatives such as PaintCraft and the broader B2B marketplace. At the same time, management acknowledged a sharp raw-material cost shock in paints, offset through phased price increases, and noted that Q1 revenue benefited from dealer stocking ahead of those hikes. They also pointed to seasonal softness in Q2 due to monsoons and lower inventory support, while reaffirming leverage discipline, a full-year net debt target below 2x EBITDA, and continued capex focused partly on growth projects.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.2** (previous 8.2 at 2026-09-07); NA: none; caps: none; sector label: Diversified materials and building products conglomerate (fibers, chemicals, paints, B2B commerce)

**MGS (management narrative): 8** (previous 8)
- Record consolidated revenue delivered at ₹50,105 crore in Q2FY27 (+26% YoY), with TTM revenue at ₹194,234 crore — approaching ₹2 lakh crore
- Most material operating delivery: commissioning of CPVC (50,000 tpa) and epichlorohydrin (50,000 tpa) projects at Vilayat, taking chlorine integration toward 67%, supporting structural margin and growth
- Birla Opus scaling: H1FY27 revenue ₹3,000 crore (+50% YoY) and Q2 ₹1,337 crore (+35% YoY), dealer network >61,000 and 1,760+ exclusive franchises; 50% FY27 paints revenue growth guidance reiterated with stronger H2 expected
- Birla Pivot B2B platform scaling with Q2 revenue ₹2,785 crore (+66% YoY), annualized run-rate >₹11,000 crore; retail business already EBITDA-profitable and targeting H2FY27 break-even
- Operational normalization at Vilayat power plant (new boiler, OEM support, grid line) reducing disruption risk for H2; FY27 capex plan (~₹3,000 crore) on track and paints capex plan (~₹10,000 crore) unchanged

**RSS (risks from the call): 4** (previous 7)
- Severe, crystallized loss acknowledged: AV Group NB (Nackawic) pulp JV idled with exceptional charge of ₹825 crore standalone and ₹767 crore consolidated in Q2FY27; Grasim to fund 45% of ₹625 crore closure-related capital infusion
- Decorative paints softness in Q2: revenue down ~20% QoQ due to weak demand/seasonality and competitive discounting; flat realizations and higher trade discounts
- VSF margin compression from sharp sulfur price rise and higher pulp costs — only partial pass-through feasible; Q3 margins guided to be range-bound near Q2
- Chemicals market pressure: caustic soda CFR SE Asia at five-year low (~USD 390/t) and epoxy value chain margin squeeze as BPA/ECH rise amid soft demand
- Macro headwinds flagged: global uncertainty and elevated inflation; in India, energy/food-led inflation and a 25 bps repo hike to 5.5% posing demand/margin risks

**BOS (brokers' opinion): 9** (previous 8)
- Cross-broker, time-bound catalyst: Birla Pivot targeted to achieve EBITDA breakeven in H2FY27 (explicit in Mirae, Choice, and ICICI), making execution in the next 1–2 quarters a clear trigger
- Paints scale-up with quantified milestones: management target of 50% YoY revenue growth in H2FY27 (ICICI) and INR 100 Bn revenue by FY28 (Choice), corroborated by distribution metrics of 61,000+ dealers with 44,000 dealers billed in Q2FY27
- Commissioning and integration catalysts: CPVC (Aug’26) and epichlorohydrin (Oct’26) plants commissioned with chlorine integration guided to 67% by end-FY27 to improve chemical margins (ICICI; echoed by Mirae on integration benefits)
- Supported by Buy ratings and meaningful upside targets: TPs of INR 3,681 (Mirae), INR 3,740 with an upgrade to BUY (Choice), and INR 4,000 (ICICI) versus CMP ~INR 3,020–3,075, reinforcing upside conviction
- Additional corroborating drivers: specialty/cellulosic fibre expansion phases underway (Mirae) and explicit SoTP frameworks valuing paints and B2B scale-up as core to re-rating (Choice, ICICI)

**BRS (brokers' risks): 7** (previous 7)
- Most material broker-flagged risk: AVNB/JV exceptional loss of INR 8.25bn with Board-approved further investment of CAD 91.8mn (ICICI), heightening earnings volatility and risk of additional impairments
- Sensitivity to investment holdings: brokers warn that reductions in target prices or dividend inflows from UltraTech/AB Capital can directly impact Grasim’s TP and reported earnings volatility (ICICI)
- Execution risk on new businesses: slower-than-expected market-share gains or larger EBITDA losses in paints and B2B e-commerce would undermine the thesis (Choice; ICICI)
- Commodity/input cost risk: pulp/caustic/crude price volatility could compress VSF and chemicals margins, delaying expected recovery (Mirae; Choice; ICICI)
- Funding/capex and cash flow profile: group-level funding requirements, environmental/commissioning execution, and projected negative FCF with elevated borrowings add to balance-sheet execution risk (Mirae; ICICI)
- Despite these, broker sentiment remains aligned on BUY across all three reports with only a modest TP trim at ICICI, indicating risks are viewed as real but manageable

**NPS (news positives): 8** (previous 9)
- Commencement of commercial production at the Epichlorohydrin (ECH) plant in Vilayat, Gujarat (Oct 21, 2026) — a clear, company-specific commissioning milestone that expands the chemicals business and adds a new revenue stream
- Aditya Birla Capital (majority-owned by Grasim) reported strong Q2FY27 results: consolidated PAT up 38% YoY to ₹1,288 crore; segment revenue up 31% YoY to ₹16,545 crore; NBFC AUM at ₹1.77 trillion (+26.5% YoY) — supportive to Grasim’s consolidated value
- Stake consolidation in Aditya Birla Capital via acquisition of 19.4 million shares for ₹7.99 billion, raising holding from 52.96% to 53.67% (Nov 30, 2026) — signals strategic commitment
- Group commentary highlights Grasim’s paints venture (Birla Opus) as having ‘disrupted’ the market and gained substantial share since 2024 — reinforces growth trajectory even if not quantified in this piece
- Duplicate articles on ECH commissioning and AB Capital stake increase reflect the same underlying events and were treated as single catalysts per the rubric

**NNS (news negatives): 7** (previous 10)
- Customs search at Grasim’s Ujjain facility related to import–export transactions led to a 2.6% share decline; company guided to no material financial impact and normal operations (Sep 15, 2026) — a real but bounded regulatory negative
- Temporary idling of pulp operations at AV Group NB’s Nackawic facility (Grasim JV) around end-October (Sep 18, 2026) — operationally negative but limited to a JV and framed as temporary
- No news in the window reports ED/CBI/SEBI/IT enforcement, fraud/accounting issues, or defaults/bankruptcy — therefore no auto-cap triggers apply
- Negative items are specific but appear non-severe and contained (no penalties or operational restrictions disclosed), supporting a moderate NNS score

## 6. Broker reports (S3 `aiBrokerReport_output/GRASIM/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Mirae Asset Sharekhan, 2026-11-16** (Q2FY27): Buy; TP 3681 (previous None); CMP 3075  [`Main_GRASIM_Q2FY27_36b0f94d4fa39e2f83d28054.json`]

Thesis: The report retains a Buy with a SOTP-based price target of Rs. 3,681, driven by sustained momentum in the paints business and improving operating leverage. Birla Opus is scaling up (reported revenue rose to Rs. 1,337 crore) and management expects it to break even at a specified revenue milestone, supporting medium-term growth. Birla Pivot is on track with revenue seen above Rs. 12,000 crore and is expected to reach EBITDA breakeven in H2FY27, adding to consolidated recovery. Expansion in cellulosic fibre and chemicals (including chlorine integration) should further de-risk the cycle if commodity-related input costs moderate and planned projects complete on schedule.

Catalysts: Sustained volume and price/mix momentum in the paints business; Birla Opus scaling up towards reported revenue milestones and market share gains; Birla Pivot hitting EBITDA breakeven in H2FY27; Completion of cellulosic fibre specialty expansion (Phase 1 procurement nearly complete and Phase 2 clearance filings); Higher chlorine integration from new chemical plants improving downstream margins; One-time Canada JV contribution (as disclosed) and other non-operational inflows

Risks: Funding requirement of group companies; Weak standalone business performance; Idle Nackawic pulp mill led to a one-time charge (operational/asset risk); Crude-linked input costs staying high (pressure on paints margins); Execution risk on phased capacity expansions and environmental clearances

**Choice Institutional Equities, 2026-11-16** (Q2FY27): Buy; TP 3740 (previous 3500); CMP 3020  [`Main_GRASIM_Q2FY27_4aa2a999c2d2c83603f03de0.json`]

Thesis: Choice Institutional Equities upgraded Grasim Industries to BUY and revised the target price to INR 3,740 based on an FY28E SoTP that values core standalone businesses at 7x FY28E EBITDA, Paints at 2.5x FY28E EV/Sales and Birla Pivot at 1.5x FY28E revenue, after applying a 25% holding-company discount. The thesis rests on improving scale and operating leverage in Paints and B2B E‑commerce and sustainable recovery in Cellulosic Fibres, which together are expected to drive medium-term earnings growth. Management targets underpin the growth story: Birla Opus is being positioned to reach INR 100 Bn revenue by FY28 while Birla Pivot is being scaled toward INR 120 Bn revenue in FY27 with management guidance for breakeven in H2FY27. The upgrade and valuation therefore represent a bet on execution of distribution expansion, capacity commissioning and margin recovery across core segments.

Catalysts: Birla Pivot achieving EBITDA breakeven in H2FY27; Sustained market-share gains and distribution expansion in Birla Opus; Improving scale and operating leverage in Paints and B2B E-commerce; Commissioning of CPVC and Epichlorohydrin capacities; Sustained improvement in global Cellulosic Fibre (CSF) prices and realizations; Delivery of management revenue targets for Birla Opus and Birla Pivot

Risks: Slower-than-expected market-share gains and profitability ramp-up in Paints and Birla Pivot; Elevated input costs; Weaker-than-expected pricing across core businesses; Volatility in crude, polyester and pulp prices that could pressure CSF realisations; Delays in capacity commissioning or execution slippage at Birla Pivot

**ICICI Securities, 2026-11-16** (Q2FY27): Buy; TP 4000 (previous 4175); CMP 3034  [`Main_GRASIM_Q2FY27_c89f33978aba2cb29fdc3460.json`]

Thesis: The report retains a BUY with a revised target price of INR 4,000, a change driven by adjustments to the valuation of its key holding. Reported earnings were distorted in the quarter by a large dividend inflow from UltraTech and an exceptional impairment related to a JV, leaving adjusted PAT materially higher than reported PAT. The firm’s medium-term growth case rests on two operational levers: rapid scale-up of the paints business (management targets strong H2 growth and aims for a large revenue milestone by end-FY28) and achieving EBITDA breakeven in the B2B e-commerce unit. The investment case therefore depends on management converting scale into sustainable margins and on continued value from investment holdings to underpin valuation.

Catalysts: Record sales momentum in Oct'26 and management target of 50% YoY revenue growth for paints in H2FY27.; Progress toward breakeven in the B2B e-commerce business (Birla Pivot) as management targets EBITDA breakeven in H2FY27.; Franchise and distribution expansion for Birla Opus (scale-up in SKUs, stores, depots) supporting faster revenue conversion.; Commissioning of downstream chemical plants (CPVC and epichlorohydrin) and rising chlorine integration to improve chemical margins.; Monetisation or continued dividend inflows from key investment holdings (notably UltraTech Cement) supporting reported earnings and valuation.; Value creation and valuation realisation in Aditya Birla Renewables as capacity expands and approvals/transactions progress.

Risks: Sharp fall in cellulosic fibres or chemical prices.; Material reduction in target prices of key holdings (mainly UltraTech Cement and AB Capital) may impact Grasim's target price.; Delay in ramp-up of sales from new businesses (paints + B2B e-commerce) and/or huge EBITDA losses may impact the target price for Grasim.; Underperformance or further impairments at the AVNB/JV leading to additional provisions.; Sustained pressure in caustic/chemical prices and higher crude-linked input costs compressing segment margins.; Volatility or reduction in dividend income from UltraTech Cement would make reported earnings more volatile and weaken consolidated cash generation.

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 3770; Motilal Oswal: Buy TP 3800

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/GRASIM/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-07 [Incorporation of Aditya Birla Insulators as Wholly Owned Subsidiary; +0.75/-0.05]: Grasim Industries Limited has incorporated Aditya Birla Insulators as its wholly owned subsidiary. This new entity will operate in the insulators and electrical insulating products industry. The move signifies Grasim's strategic expansion or consolidation in the electrical insulators sector, potentially enhancing its product portfolio and market presence in this industry segment.
- 2026-12-02 [Nomura's Bullish Outlook on Aditya Birla Capital; +1.0/-0.0]: Nomura initiated coverage on Aditya Birla Capital (ADTB.NS) with a 'buy' rating, citing the strong position of India's non-bank lenders. The firm projects a 16% CAGR in retail and MSME credit for FY2025-2030, driven by rising MSME units, income levels, and higher credit penetration. Nomura believes Aditya Birla Capital is building a robust franchise across segments and is resilient to near-term is
- 2026-12-01 [Grasim Increases Stake in Aditya Birla Capital; +0.8/-0.1]: Grasim Industries Ltd has acquired an additional 0.71% stake in its listed subsidiary, Aditya Birla Capital Ltd, for INR 7,990.74 million (USD 85.9 million). This transaction involved purchasing 1,93,95,000 shares at INR 412.00 per share, increasing Grasim's total shareholding in Aditya Birla Capital from 52.96% to 53.67%. This move represents a minority acquisition by Grasim in the non-banking fi
- 2026-11-30 [Grasim Increases Stake in Aditya Birla Capital; +0.8/-0.1]: Grasim Industries Ltd. has acquired an additional 19.4 million shares of Aditya Birla Capital for 7.99 billion rupees. This transaction was executed through a block deal, consequently increasing Grasim's shareholding in Aditya Birla Capital from 52.96% to 53.67%.
- 2026-10-30 [CCI Approval for Abren Acquisition of Solenergi Power; +0.7/-0.0]: Grasim Industries Ltd. announced that the Competition Commission of India (CCI) has approved the acquisition of Solenergi Power by Abren. This signifies the clearance of a regulatory hurdle for a strategic acquisition, allowing the transaction to proceed.
- 2026-10-26 [Clarification by Third Parties on Grasim News; +0.0/-0.0]: The article reports a clarification issued by Eventions Limited and Kolte-Patil Developers Limited regarding news pertaining to Grasim Industries Limited. The specific content of the original news or the details of the clarification are not provided in this text.
- 2026-10-21 [Commencement of ECH Plant Commercial Production; +0.8/-0.0]: Grasim Industries Ltd. has announced the commencement of commercial production at its Epichlorohydrin (ECH) plant located in Vilayat, Gujarat. This signifies the operationalization of a new manufacturing facility, indicating business expansion and potential for new revenue streams in the chemicals segment.
- 2026-09-30 [Grasim Sustainability ESG Data Book Publication; +0.3/-0.0]: Grasim Industries Limited announced the publication of its Sustainability ESG Data book for the fiscal years 2025-2026. The article confirms the release of this document by Grasim, indicating a commitment to ESG reporting and transparency, although the specific contents of the data book are not detailed in the provided text.
- 2026-09-24 [Grasim's Investment in Aditya Birla Renewables; +0.4/-0.1]: Grasim Industries Ltd is identified as the acquirer in a private placement deal for Aditya Birla Renewables Ltd. Aditya Birla Renewables, an India-based clean energy solutions provider, is set to raise INR 2,349.99 million (USD 24.56 million) by issuing 231,527,093 shares at INR 10.15 each. This deal, announced for September 23, 2026, signifies Grasim's strategic investment in the renewable energy
- 2026-09-18 [Temporary Idling of Nackawic Facility by JV; +0.0/-0.7]: Grasim Industries Ltd.'s joint venture, AV Group NB, is undertaking a temporary idling of its pulp operations facility located at Nackawic. This operational pause is expected to occur around the end of October.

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

