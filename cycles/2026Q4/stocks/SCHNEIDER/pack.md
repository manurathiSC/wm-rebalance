# SCHNEIDER: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Schneider Electric Infrastructure Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SCHNEIDER/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 7.18%; sub-sector **electrical_infra** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 26,024 cr; rank (trading universe) 315; GICS Electrical Components & Equipment; last results 2026-11-05.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,530 cr | 77 cr | 5.0 | 28 cr | 1.16 | 139.3 | 14.01 | 120 cr | 95 cr |
| 2023 | 1,777 cr | 174 cr | 9.8 | 124 cr | 4.54 | 132.1 | 3.15 | 88 cr | 50 cr |
| 2024 | 2,207 cr | 275 cr | 12.5 | 172 cr | 7.33 | 76.9 | 1.85 | 192 cr | 134 cr |
| 2025 | 2,637 cr | 389 cr | 14.7 | 268 cr | 10.66 | 62.4 | 0.93 | 308 cr | 245 cr |
| 2026 | 2,891 cr | 325 cr | 11.2 | 213 cr | 9.33 | 31.8 | 0.71 | 224 cr | 120 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 161 cr; 1y / 3y TTM NI CAGR -37.731 / -1.024; quality comment: valid data
- Net debt Rs 178 cr at 31-Mar-26 (total debt 548 - cash 371, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 262 cr at 30-Sep-26; gross debt FY21 544, FY22 506, FY23 476, FY24 547, FY25 522, FY26 548. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 33.60; P/E 161.6 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 117.6 / 65.8
- Estimates: FY1 revenue growth 23.015; FY1 / FY2 EPS growth 12.839 / 101.871
- Price: close 1,088.40; change 1m / 3m / 6m / 1y -0.2% / -8.4% / -3.0% / 51.9%; distance from 52-week high -29.7%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 3.83% (0.02 pp), FII 3.42% (-0.00 pp), pledged n/a%
- Street: 3 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 67.254, STG 9.4249, LTG 64.4874, value 6.0117, RS 1y 86.875, momentum 51.7804; bottom-quintile: stg [cutoff: 1.1653, got: 0.6119], value [cutoff: 0.49325, got: 0.3051], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):     net_income_1y_cagr [cutoff: -28.9608, got: -37.731],  fwd_pe_1y [cutoff: 74.0258, got: 88.2725], fwd_pe_1y_smart_est [cutoff: 73.0106, got: 117.629], fwd_pe_2y_smart_est [cutoff: 52.8981, got: 65.7506], pe [cutoff: 92.6869, got: 161.55], pe_dist_median [cutoff: 2.80839, got: 5.21057],  stg_score [cutoff: 1.1653, got: 0.6119], value_score [cutoff: 0.49325, got: 0.3051], .
Liquidity: avg Rs 27.1236 cr/day; % days 96.6102; one-mil % 0.3687; max 1.4354.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SCHNEIDER/quarterly.csv` <- https://www.screener.in/company/SCHNEIDER/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 600.0 | 21.0 | 74.0 | 12.0 | 9.0 | 65.0 | 54.0 | 2.27 |
| Dec 2024 | 857.0 | 15.0 | 140.0 | 16.0 | 25.0 | 147.0 | 111.0 | 4.62 |
| Mar 2025 | 587.0 | 24.0 | 87.0 | 15.0 | 6.0 | 73.0 | 55.0 | 2.28 |
| Jun 2025 | 622.0 | 5.0 | 69.0 | 11.0 | 4.0 | 56.0 | 41.0 | 1.72 |
| Sep 2025 | 650.0 | 8.0 | 84.0 | 13.0 | 4.0 | 70.0 | 52.0 | 2.19 |
| Dec 2025 | 1029.0 | 20.0 | 173.0 | 17.0 | -20.0 | 130.0 | 97.0 | 4.06 |
| Mar 2026 | 590.0 | 0.0 | 45.0 | 8.0 | 15.0 | 35.0 | 22.0 | 0.92 |
| Jun 2026 | 651.0 | 5.0 | 34.0 | 5.0 | 7.0 | 17.0 | 12.0 | 0.52 |
| Sep 2026 | 779.0 | 20.0 | 60.0 | 8.0 | 5.0 | 41.0 | 30.0 | 1.24 |

## 3. Return since the last rebalance

- infra: -6.0% (2026-09-16 -> 2026-12-03); vs benchmark -12.7 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -6.2% (2026-09-17 -> 2026-12-03); vs benchmark -12.4 pp; contribution -0.45 pp; peers (8) -0.4%; sub-sector -6.6 pp; stock-specific -5.8 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SCHNEIDER/Q2FY27/`)

Call: 2026-11-12; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89475.pdf

**Summary**

Management’s message was one of clear demand recovery, tempered by ongoing cost pressure and a cautious view on margins. Order inflows accelerated sharply, with H1 inflows up 25% and Q2 intake rising more than 50% year on year on a like-to-like basis, while quarterly bookings of INR 1,265 crore reflected broad-based momentum rather than a single large order. Sales also improved, rising close to 20% in the quarter to about INR 780 crore, and EBIT margin rebounded to 7.2% from roughly 4% in Q1. At the same time, management said gross margins remain under strain from commodity inflation, especially copper, transformer oil and steel, and PAT fell to INR 30 crore from INR 52 crore because of input costs. They stressed limited protection from pass-through clauses, though they continue to seek escalation mechanisms where possible. Against a constructive India capex backdrop, management approved capacity expansion at KMVC and continued scaling Kolkata. For the near term, they expect higher revenue to provide some operating leverage in H2, even as inflationary pressure and timing-related lumpiness persist.

**Positives**

- **External Recognition in Governance, Sustainability, and ESG**: The company received multiple forms of external validation during the period, including recognition for excellence in corporate governance, sustainability manufacturing, and ESG performance. It was awarded the Golden Peacock Award for governance, recognized by the Indian Chamber of Commerce for sustainable manufacturing, and reassessed by CRISIL as a strong ESG player. Additional awards at major industry forums further reinforced the company’s credibility and visible standing with external stakeholders.
- **Strong India Demand Backdrop and Structural Capex Tailwinds**: Management described the India environment as constructive, with sustained demand despite headwinds and support from recent GDP growth of 7.8% and expected growth of 6.5% to 7%. Private capex of about INR1 trillion was highlighted as especially favorable because roughly three-fourths is concentrated in manufacturing and electricity, which are core exposure areas for the company. Rising electricity consumption and broader infrastructure investment were presented as structural tailwinds that should support future orders and execution.
- **Multiple Long-Term Growth Themes Supporting Future Demand**: The company sees several secular India growth drivers aligning in its favor, including energy transition, AI and digitalization, urbanization, and Make in India. Management pointed to expanding non-fossil capacity, government-backed storage and grid programs, and strong digital infrastructure buildout, including data centers expected to grow from about 1.5-1.6 GW to 7-8 GW over the next few years. It also cited urbanization, rail expansion, EV adoption, and manufacturing expansion as multi-year catalysts that should broaden demand across its portfolio.
- **Participation in High-Opportunity End Markets and Project Wins**: The company is already converting strategic growth themes into execution through project wins in semiconductors, data centers, renewables, and industrial infrastructure. It supplied a full powertrain for a semiconductor application, delivered a skid-mounted station for a data center in West India, and contributed equipment for a renewables project, while also serving multiple industrial and infrastructure customers through India-made solutions. These wins indicate traction in emerging, higher-value segments and support the company’s positioning as a preferred technology and solutions partner.
- **Technology Leadership and Product Innovation**: The company strengthened its product leadership with the launch and production start of one of its most advanced breakers at the Kolkata plant. Management described the product as fully digitalized and sensorized, with twice the life of comparable industry offerings, twice the number of operations, and 40% lower maintenance costs. This innovation should enhance competitiveness, support premium positioning, and potentially create a new market benchmark over time.
- **Renewable Operations and Social Progress**: The company’s sustainability profile remains strong, with all sites already powered by 100% renewable energy. It also showed progress on inclusion, with gender diversity rising to nearly 20%, and continued investment in community and skill-development initiatives. These developments reinforce its responsible-business positioning and strengthen its ESG narrative with customers, investors, and other stakeholders.
- **Improving Order Momentum and Revenue Recovery**: Quarterly operating momentum improved meaningfully, with H1 order inflows up 25% and Q2 orders rebounding strongly, including more than 50% year-on-year growth on a like-for-like basis. Revenue also recovered after a Q1 execution lag, rising nearly 20% year on year in the quarter and 12.5% in the first half. This indicates better conversion of demand into sales and supports a healthier growth trajectory heading into the second half.
- **Margin Recovery and H2 Operating Leverage Potential**: Operating performance improved sequentially, with EBIT margin rising to 7.2% in Q2 from about 4% in Q1, signaling better execution and operating leverage. Management expects H2 to benefit from stronger revenue and leverage across the cost base, which should help absorb earlier commodity and inflationary pressure. While cost headwinds remain, the improved run-rate suggests a more favorable earnings setup ahead.
- **Large Data Center Opportunity with Visible Pipeline**: Management remains highly constructive on India’s data center market, viewing it as a structurally strong long-term opportunity supported by rising data usage, limited current AI penetration, and policy support under the DPDP framework and MeitY guidelines. It cited a potential expansion from about 1.6-1.7 GW today to roughly 6.5-8 GW by 2030, with about 2.5-3 GW already at or beyond financial closure and under execution. This provides both near-term visibility and a substantial multi-year growth runway.
- **Export Capability and Capacity Expansion to Meet Demand**: The company said its export-oriented infrastructure and capex programs are on track and that export business should come through as planned, with exports already contributing around 12% to 13% of revenue. It also kept expanding its Kolkata medium-voltage components facility in response to stronger-than-expected demand, increasing capacity multiple times up to 3.75 lakh units per year. This shows both a scalable manufacturing base and management’s willingness to invest ahead of demand, which should support future growth and operating leverage.
- **RDSS and Policy-Driven Power Infrastructure Opportunity**: Management sees continued opportunity in the RDSS scheme and broader policy-backed power infrastructure spending, estimating that only about INR 18,000 crore of the annual RDSS outlay will be consumed this year. Combined with grid modernization and energy-storage initiatives, this suggests a sizeable addressable market remains ahead. The company appears well positioned to benefit as these programs move from policy support into actual execution and order conversion.

**Negatives**

- **Commodity Inflation and Limited Cost Pass-Through**: A central negative theme is sustained margin pressure from rising input costs, especially copper, transformer oil, aluminum, and steel, with some commentary also citing silver as only a partial offset. Management repeatedly noted that commodity inflation has persisted quarter to quarter and even exceeded the assumptions built into backlog and tender pricing, creating a lag between booking and execution that can last several months. Although the company is trying to protect margins through customer price increases, contingency buffers, and escalation clauses, many project and PSU-linked contracts are firm-priced and do not allow full variation protection, leaving pass-through only partly effective and exposing profitability to further cost spikes.
- **Profitability Decline from Higher Operating and Financing Costs**: Another negative theme is the deterioration in earnings despite revenue growth, driven by a combination of input-cost inflation, higher other expenses, rising depreciation, and increased finance costs. Profit after tax fell to INR 30 crore from INR 52 crore, a decline of about 43%, mainly because material and operating costs outpaced the company’s ability to recover them through pricing. Other expenses increased due to inflation, foreign exchange impacts, and temporary accounting provisions, while depreciation rose as the KMVC capacity expansion began partial capitalization and finance costs increased with a higher RBI-linked borrowing rate, even though there was no incremental borrowing.
- **Exposure to Firm-Price Contracting and Weak Pricing Flexibility**: The company remains structurally exposed to pricing risk because a large share of its projects and ETO business is tender-based and often awarded on fixed-price terms, particularly in PSU and other large contracts. Management said only about 20% to 25% of the project business can be protected, which limits the ability to offset commodity volatility across the broader order book. The need to bid on rigid terms forces a trade-off between winning work and securing price variation protection, and management acknowledged that success in obtaining such clauses has been limited, leaving margins vulnerable whenever input costs rise after contract award.
- **Residual Operational and Cost Headwinds Despite Improvement in Business Momentum**: Although orders and sales improved, the business still faces meaningful headwinds that could continue to weigh on performance. Management cited a weaker rupee, higher commodity prices, and a less favorable rate environment as ongoing pressures, while also noting that margin recovery is constrained by delayed cost pass-through and volatility in raw materials. A minor operational accident was also mentioned, suggesting an isolated safety incident, and the company continues to face inflation-related pressure in employee costs and other expenses. Overall, the outlook remains challenged by external cost and macro factors even as demand stays supportive.

**Plans / guidance**

- ['Management expects rising electricity consumption, from about 950 kilowatt hour in 2014 to roughly 1,460 now and approaching 2 megawatt hour per capita by 2030, to expand the market for power generation, transmission, and distribution investment.']
- ['India’s energy transition is expected to continue being supported by rising non-fossil fuel capacity and a push toward 90 GWh of energy storage, alongside policy measures including Pradhan Mantri Surya Sarovar Yojana, RDSS, Energy Stack, Green Energy Corridors, viability gap funding, and interstate transmission waivers, which should drive broader infrastructure and equipment demand.', 'AI and digitalization are expected to become a major demand driver, with existing data-center capacity of about 1.5-1.6 GW and a planned expansion to 7-8 GW over the next three to four years, supported by DPDP-related regulation and tax incentives.']
- ['India’s push toward roughly 90 GWh of energy storage systems is expected to accelerate sector growth, supported by schemes including Pradhan Mantri Surya Sarovar Yojana, RDSS, the Energy Stack, Green Energy Corridors, viability gap funding, and interstate transmission waivers.']
- ['Existing data-center capacity of about 1.5-1.6 GW is already operating in India, and management expects the market to expand to roughly 7-8 GW over the next three to four years, supporting demand tied to AI and digitalization.', 'The data-center opportunity is expected to be reinforced by regulatory and fiscal measures, including DPDP-related actions, a draft national data-center policy, and tax incentives or holidays for developers.']
- ['Urbanization and smart-city development are expected to increase demand for electricity-intensive products and infrastructure, including air conditioners, hotels, residences, offices, and other urban assets.', 'Rail infrastructure investment is expected to drive growth, with Vande Bharat trains rising from 82 to 400 and creating additional infrastructure needs.', 'EV penetration is expected to reach 30%, supported by FAME I, FAME II, and PM E-DRIVE schemes.']
- ['India’s manufacturing sector is expected to expand from roughly 15% of GDP to about 25% over the next four years, supported by government programs aimed at self-reliance and export growth.', 'Cost competitiveness is expected to improve through greater localization, more activities done inside India, and a more efficient supply chain.', 'Data centers, semiconductors, and renewables are being positioned as the next waves of growth and priority emerging segments for the business.']
- ['The company plans to leverage the Make in India initiative by supplying products manufactured in India to manufacturing plants and industrial setups across the country.']
- ['Management is seeking pilots with DISCOMs for SF6-free equipment, positioning it as a lower-emissions alternative with a smaller greenhouse-gas footprint.']
- ['Management expects H2 to improve through operational leverage and stronger revenue, which should help absorb the cost pressure seen in the first half.', 'Management expects to leverage trading costs in H2 through higher revenue and operating benefits, implying some margin relief if execution improves.']
- ['Management sees sustained demand ahead, but also notes headwinds and uncertainties in the market.']
- ['Data-center demand in India is expected to trend upward, with management citing strong underlying data growth and limited current AI penetration as supportive factors, and believes the country needs additional data center capacity.', 'Policy support is expected to reinforce the data-center opportunity, with the DPDP Act and MeitY guidelines requiring data to be stored in Indian sovereign land, which management believes could translate into meaningful additional demand over time.', 'Management expects the India data-center market to grow from around 1.7 today to between 6.5 and 8 by 2030, describing the segment as offering a very solid upside despite uncertainty around the exact endpoint.']
- ['Management sees strong structural upside in India’s data-center market, driven by rising data consumption, limited current AI adoption, and regulatory support for keeping data on Indian soil under the DPDP framework and MeitY guidelines, with the market expected to expand materially by 2030 though the exact size remains uncertain.']
- ['Management remains hopeful of continuing the current growth trajectory in India, though it would not quantify the extent of improvement and described the outlook as dependent on time and market momentum.', 'The data-center opportunity remains supportive, with about 1.6 GW already operational, estimated capacity potential of roughly 8 GW, and 2.5 GW to 3 GW of projects at or past financial closure with work underway.']
- ['Management said it has export plans and is building infrastructure and capex programs with exports in mind, expecting the export contribution to materialize as planned.', 'The company said its export-related infrastructure and capex programs are on track, with planned export business expected to come through as intended.', 'The company has plans for exports and is building infrastructure with exports in mind, while management said the associated capex programs remain on track and the export piece will materialize as planned.']
- ['The export mix is currently around 12%-13% of revenue, and management expects it to remain broadly stable as both export and domestic markets expand.', 'The extended RDSS scheme still provides meaningful addressable opportunity, with management indicating that about INR 18,000 crore of the current-year outlay is expected to be consumed from the larger scheme pool, leaving room to bid for and win additional orders.', 'Management said infrastructure and capex being built for exports are on track and the export piece will come in as planned.', 'The RDSS scheme still offers significant near-term opportunity, with management estimating about INR 18,000 crore of the annual outlay will be consumed this year.']
- ['The company expects to shift the VI operation from the Salt Lake facility to the new site in coming quarters, but wants to time the move carefully to avoid disrupting customer commitments.', 'The company wants to be future-ready, expecting global demand for the Kolkata-made elements to materialize by the time the facilities are operational.', 'The VI capacity is expected to be shifted from the Salt Lake facility to the new Kolkata site in the coming quarters, with timing managed to avoid disruption to customer commitments.', 'Management said the relocation will be executed at the right moment to preserve service continuity and avoid disrupting deliveries to customers.', 'Kolkata still has available space for additional expansion, and management said further capacity additions can also be pursued elsewhere in the city if needed.', 'The company indicated that Kolkata still has available 
- ['Current tender pricing uses the latest price index plus a contingency buffer, but execution costs can still rise further between booking and implementation, creating residual margin risk.']

**Delivered this quarter (executed actions)**

- Schneider Electric Infrastructure disclosed and filed the transcript of its Q2 and H1 FY27 earnings conference call for the quarter and half year ended September 30, 2026, and noted that the investor call was held on November 6, 2026.
- The company received the Golden Peacock Award for excellence in corporate governance, recognition from the Indian Chamber of Commerce for excellence in sustainability manufacturing, a strong ESG reassessment from CRISIL, and two awards at the Bharat Electricity Summit / POWERGEN India & Indian Utility Week, including Digital Transformation Partner in distribution and Energy Technology Partner of the Year.
- Management said it won awards tied to digital transformation in distribution and energy technology work in Gujarat and cited a large project being executed in Gujarat for a semiconductor customer.
- The company adopted three strategic pillars: technology leadership, customer differentiation, and cost competitiveness, while emphasizing customer-centric execution and greater localization.
- Schneider Electric Infrastructure supplied a full powertrain for a semiconductor project, delivered a skid-mounted plug-and-play station for a data center in West India that reduces commissioning time, and supplied inverter-duty transformers and related distribution solutions to a government-run renewable energy plant.
- The company expanded its reach across multiple end markets, including metals, glass, automotive, defense, and batteries, and deployed India-manufactured solutions such as AIS panels for a northern plant, an e-house for a glass facility in the south, a compact station near Bombay, and solutions for an EV battery manufacturer.
- The company supplied India-manufactured electrical solutions to glass manufacturing in South India, a compact station near Mumbai, defense equipment supply chains, and an EV battery manufacturer, while also supporting a thermal power plant, a metro project in Bombay, and water infrastructure upgrades in Madhya Pradesh.
- The installed and supplied product mix for these projects included panels, relays, SCADA, automation controls for mass rapid transport, and highly technical breakers for metals and water applications.
- The company launched one of its most advanced breakers globally and started production at the Kolkata plant; management described it as fully digitalized and sensorized, with twice the life of available industry breakers, 2x more operations, and 40% lower maintenance cost.
- All sites are already powered by 100% renewable energy, and management noted one minor accident in the previous month.
- Gender diversity improved to nearly 20%, the company trained close to 1,900 youth in Gujarat over the last two years through 16 skill centers, and approximately 320,000 people benefited from programs supporting community centers, PHCs, and Anganwadis over the past two and three years.
- Order inflows strengthened materially in the quarter, with Q2 order booking up more than 50% year on year on a like-to-like basis, quarterly orders at INR 1,265 crore, and H1 orders growing 25% to INR 2,180 crore, supported by contributions from emerging segments and backlog.
- Sales recovered after the Q1 execution lag, with quarterly revenue rising close to 20% year on year to around INR 780 crore and H1 revenue increasing 12.5% to about INR 1,400 crore.
- EBIT improved sequentially as operating leverage recovered, with Q2 EBIT margin at 7.2% versus about 4% in Q1 and H1 EBIT margin at 6.2%; the company also started partial capitalization for the KMVC capacity expansion approved by the Board.
- The KMVC capacity expansion was approved by the board, capitalization has started partially, depreciation is rising, and finance costs increased because the applicable borrowing rate moved from 6.1% to 6.7% despite no incremental borrowing.
- First-half sales increased 12.5%, indicating continued top-line growth despite a challenging cost environment.
- Price increases have been implemented on standard products and customer pricing is being updated over time as the market absorbs the higher prices and works through existing inventory.
- A large share of project and ETO business is executed through tender-based contracts, and many orders are awarded on an L1 basis with firm pricing and no variation clause, particularly in PSU-linked contracts.
- The company manufactures three-pole medium-voltage VCB breakers in Kolkata and has significant supply into locomotive applications.
- The Kolkata capacity buildout is being executed in phases, with phase I approved earlier and phase II recently approved, supporting progressive expansion of the business base.
- ... more in `stocks/SCHNEIDER/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Record quarterly orders of INR 915 crore and a backlog swollen to just over INR 2,100 crore framed the call as one of strong demand and near‑term revenue visibility, even as margin pressure tempered results. Reported sales rose about 5% year‑on‑year for Q1 but EBIT fell to INR 32 crore, with management attributing the squeeze to rising commodity costs (copper, transformer wire, aluminum, steel), roughly ~8% rupee depreciation year‑to‑date and legacy fixed‑price contracts concentrated in Power & Grid that limit passthrough. Tone was constructive and strategic: the company positioned itself as an energy‑technology partner focused on electrification, automation and digitalization, three technology‑led growth pillars, selective pursuit of large government programs like RDSS, and expansion into data‑center and semiconductor end markets (over one‑fifth of incoming orders). Management outlined mitigation measures—item‑specific price increases, monthly tender re‑costing and contractual pricing actions—while noting passthrough limits, described capex of ~INR 500 crore across three plants and a new export facility, and said board‑approved capacity ramps through 2027–28 are on track, underpinning their near‑term outlook.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.8** (previous 8.5 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Capital goods / electrical equipment (power T&D)

**MGS (management narrative): 8** (previous NA)
- Q2 order intake up >50% YoY on like-to-like basis with quarterly bookings of INR 1,265 crore; H1 inflows up 25%, indicating a materially stronger order book build
- Quarterly sales recovered ~20% YoY to ~INR 780 crore, supporting conversion of demand into revenue
- EBIT margin rebounded to 7.2% in Q2 from ~4% in Q1, signaling improving execution and operating leverage
- Board-approved capacity expansion at KMVC and continued scale-up at Kolkata; MV components capacity lifted to 3.75 lakh units/year, evidencing investment ahead of demand
- Commercial traction in higher-value segments (semiconductors, data centers, renewables) with executed project wins, plus export contribution already at ~12–13%
- Launch and start of production of an advanced, fully digitalized breaker at Kolkata, enhancing product competitiveness and supporting premium positioning

**RSS (risks from the call): 5** (previous NA)
- Sustained commodity inflation (copper, transformer oil, aluminum, steel) exceeding assumptions built into backlog/tenders; gross margins under strain
- Structural exposure to firm-price/tender-based PSU contracts with limited variation clauses; only ~20–25% of project business protected, constraining pass-through
- PAT declined to INR 30 crore from INR 52 crore (~43%) despite revenue growth, as material and operating costs outpaced price recovery
- Other expenses elevated by inflation and FX; depreciation rising with partial capitalization of KMVC capex; finance costs higher as borrowing rate moved from 6.1% to 6.7%
- Management mitigation (price increases on standard products, escalation clauses, contingency buffers) is only partially effective and still developing
- Management guides to H2 operating leverage, but also flags timing-related lumpiness and residual macro/cost headwinds, keeping margin recovery uncertain

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for SCHNEIDER in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for SCHNEIDER in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 7)
- Manufacturing expansion approved at the Kolkata facility (2026-10-29): vacuum interrupter capacity to rise from 250,000 to 375,000 units per annum and a new breaker capacity of 18,000 units per annum, indicating a material scale-up in core products
- Rs 2.11 billion investment committed for the above capacity addition, a concrete, company-specific capex plan (two reports on the same underlying event cleared the +0.2 margin filter)
- Contract award for POH replacement kits for Single Bottle VCB Type-22cb (2026-11-16): 7 items referencing SEIL part no. 55 10760, 30-month warranty, standard terms (5% quantity tolerance, PO value variation up to 8 lakhs), evidencing ongoing order flow

**NNS (news negatives): 6** (previous 10)
- September-quarter earnings pressure (2026-11-06): shares fell 9.1% as net profit declined 43% YoY; management faced commodity cost volatility and inability to pass through input costs on legacy orders, despite 19.8% revenue growth (articles cleared the −0.2 margin filter)
- Tax demand and penalty received (2026-11-20): Rs 13.6 million tax demand plus Rs 1.4 million penalty, creating a cash outflow obligation (strongly negative tone)
- Earlier tax demand (2026-09-09): Rs 38.7 million from the Chennai Tax Authority, adding to regulatory financial liabilities during the period
- No reports of CBI/IT/SEBI/ED enforcement actions, fraud, or bankruptcy in this window; negatives are operational/financial and tax-related rather than enforcement-triggering

## 6. Broker reports (S3 `aiBrokerReport_output/SCHNEIDER/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/SCHNEIDER/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-03 [Contract Award for POH Replacement Kit for Single Interrupter VCB Type 22CB; +0.7/-0.0]: Schneider Electric Infrastructure Ltd has been awarded a contract for the supply of a POH (Periodic Overhaul) replacement kit for the single interrupter VCB (Vacuum Circuit Breaker) type 22CB. The kit includes 32 items as specified in the annexure, with an item code MFR38248. The contract includes a warranty period of 30 months from the date of delivery, indicating ongoing service and maintenance 
- 2026-11-20 [Tax Demand and Penalty; +0.0/-0.9]: Schneider Electric Infrastructure Ltd. has received a tax demand amounting to 13.6 million Rupees, along with an additional penalty of 1.4 million Rupees. This represents a financial liability for the company.
- 2026-11-19 [Tax Penalty Revision; +0.0/-0.05]: Schneider Electric Infrastructure Ltd reported a minor revision in its tax penalty. The penalty amount has been updated from 3.52 million Rupees to 3.54 million Rupees, representing a slight increase of 0.02 million Rupees.
- 2026-11-19 [Tax Penalty Revision; +0.0/-0.0]: Schneider Electric Infrastructure Ltd announced a minor revision in its tax penalty. The penalty amount was updated from 3.52 million Rupees to 3.54 million Rupees.
- 2026-11-16 [Contract Award for VCB Replacement Kits; +0.7/-0.0]: Schneider Electric Infrastructure Ltd. has secured a contract award for supplying POH (Periodic Overhaul) Replacement Kits for Single Bottle VCB (Vacuum Circuit Breaker) Type-22cb. The contract specifies 7 items, referencing SEIL's part number 55 10760, and includes a 30-month warranty. Standard contractual terms such as a 5% quantity tolerance and a maximum PO value variation of 8 lacs are also m
- 2026-11-06 [Q2 Profit Decline Due to Higher Costs; +0.0/-0.9]: Schneider Electric Infrastructure Ltd experienced a decline in its Q2 profit, which led to a slide in its stock price. This underperformance was primarily attributed to higher operational costs weighing on the company's financial results for the quarter.
- 2026-11-05 [September Quarter Financial Results; +0.0/-0.0]: Schneider Electric Infrastructure Ltd reported its financial performance for the September quarter. The company recorded a net profit of 296.5 million rupees and its revenue from operations reached 7.79 billion rupees for the period.
- 2026-10-29 [Manufacturing Capacity Expansion and Investment; +0.95/-0.0]: Schneider Electric Infrastructure Ltd has approved plans to significantly enhance its manufacturing capabilities at the Kolkata facility. The company will increase its vacuum interrupter capacity from 250,000 to 375,000 units per annum and introduce a new breaker capacity of 18,000 units per annum. This expansion project involves a planned investment of 2.11 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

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

