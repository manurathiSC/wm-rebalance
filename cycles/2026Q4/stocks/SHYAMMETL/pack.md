# SHYAMMETL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter)

**Shyam Metalics and Energy Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/SHYAMMETL/`.

- **metal** (SCTR_0008): held, start weight 10.59%; sub-sector **Iron and Steel** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 36,719 cr; rank (trading universe) 248; GICS Steel; last results 2026-10-31.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 10,394 cr | 2,296 cr | 22.1 | 1,725 cr | 68.90 | 36.4 | 0.09 | 1,561 cr | 621 cr |
| 2023 | 12,610 cr | 1,107 cr | 8.8 | 858 cr | 33.55 | 13.1 | 0.16 | 1,518 cr | -386 cr |
| 2024 | 13,195 cr | 925 cr | 7.0 | 1,035 cr | 39.68 | 12.2 | 0.06 | 1,794 cr | -93 cr |
| 2025 | 15,138 cr | 1,162 cr | 7.7 | 908 cr | 32.60 | 9.0 | 0.07 | 1,713 cr | -435 cr |
| 2026 | 18,552 cr | 1,670 cr | 9.0 | 1,070 cr | 38.34 | 9.7 | 0.09 | 2,024 cr | -614 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,355 cr; 1y / 3y TTM NI CAGR 39.612 / 10.044; quality comment: valid data
- Net debt Rs 482 cr at 31-Mar-26 (total debt 1,005 - cash 523, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 99 cr at 30-Sep-26; gross debt FY21 796, FY22 543, FY23 1,172, FY24 597, FY25 789, FY26 1,005. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.19; P/E 27.1 vs GICS industry-group (Materials) median 19.7: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 19.6 / 16.3
- Estimates: FY1 revenue growth 28.778; FY1 / FY2 EPS growth 37.427 / 65.036
- Price: close 1,319.00; change 1m / 3m / 6m / 1y 13.4% / 22.4% / 34.6% / 62.1%; distance from 52-week high -7.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 74.79% (-0.00 pp), MF 1.76% (0.01 pp), FII 5.30% (2.32 pp), pledged n/a%
- Street: 8 recommendations, buy ratio 0.875 (3m ago 0.875)
- Quant percentiles: quality 43.906, STG 83.0671, LTG 27.9346, value 81.085, RS 1y 89.6875, momentum 96.5875; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 1.7642],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 1.7642],       .
Liquidity: avg Rs 52.5746 cr/day; % days 100; one-mil % 0.1902; max 1.8255.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/SHYAMMETL/quarterly.csv` <- https://www.screener.in/company/SHYAMMETL/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 2 of 8** Mar 2026: screener 312 vs workbook 319.09; Sep 2026: screener 511 vs workbook 493.35

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 3634.0 | 24.0 | 409.0 | 11.0 | 72.0 | 307.0 | 216.0 | 7.72 |
| Dec 2024 | 3756.0 | 13.0 | 456.0 | 12.0 | 51.0 | 263.0 | 197.0 | 7.08 |
| Mar 2025 | 4139.0 | 15.0 | 515.0 | 12.0 | 54.0 | 297.0 | 220.0 | 7.84 |
| Jun 2025 | 4419.0 | 22.0 | 580.0 | 13.0 | 54.0 | 389.0 | 291.0 | 10.47 |
| Sep 2025 | 4467.0 | 23.0 | 539.0 | 12.0 | 69.0 | 347.0 | 260.0 | 9.38 |
| Dec 2025 | 4421.0 | 18.0 | 487.0 | 11.0 | 52.0 | 270.0 | 198.0 | 7.07 |
| Mar 2026 | 5240.0 | 27.0 | 727.0 | 14.0 | 29.0 | 456.0 | 312.0 | 11.43 |
| Jun 2026 | 5455.0 | 23.0 | 765.0 | 14.0 | 47.0 | 469.0 | 351.0 | 12.36 |
| Sep 2026 | 5960.0 | 33.0 | 823.0 | 14.0 | 34.0 | 658.0 | 511.0 | 17.67 |

## 3. Return since the last rebalance

- metal: 28.7% (2026-09-16 -> 2026-12-03); vs benchmark 35.9 pp; contribution 3.04 pp; peers (6) -5.5%; sub-sector 1.7 pp; stock-specific 34.2 pp  [source: metal_tracker\rebalance_2026Q4\data\returns_SCTR_0008.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/SHYAMMETL/Q2FY27/`)

Call: 2026-11-07; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/89157.pdf

**Summary**

Management framed the quarter as a period of sharp operating acceleration alongside disciplined funding of a large expansion cycle. Q2 FY27 revenue rose 33.4% year on year to INR5,960 crores, while sales volume increased 26% to 15.49 lakh tons, with revenue, EBITDA and PAT all improving both year on year and sequentially. The tone was constructive, with emphasis on building a more integrated, higher-value metal portfolio through backward integration and downstream processing. Management pointed to progress in aluminum, including commissioning an 18,000 tonnes per annum foil facility that lifted total foil capacity to about 42,000 tonnes per annum, and to a new 1.5 million ton beneficiation plant aimed at upgrading lower-grade ore. At the same time, it acknowledged that the margin uplift still depends on mix shift toward specialty and value-added products, even as current volumes are led by flat and stainless steel. Balance sheet discipline remained central, with first-half operating cash flow covering capex, working capital at negative 16 days and net debt at INR192 crores. Near term, management expects the remaining capex to be spent over the next 2–3 years and said the larger Maharashtra project remains early stage.

**Positives**

- **Strong Revenue, Volume, and Profit Growth**: The company delivered a very strong quarter and first half, with revenue from operations rising 33.4% year on year to INR5,960 crores in Q2 and first-half revenue increasing 28.4% to INR11,415 crores. Growth was supported by a 26% rise in quarterly sales volume to 15.49 lakh tons, while EBITDA, operating EBITDA, and PAT all improved sharply both year on year and sequentially. EBITDA margin held at 14.4% in Q2 and 14.6% in the first half, operating EBITDA margin expanded, and PAT growth was particularly strong, reflecting both operating momentum and better earnings quality.
- **Downstream Transformation and Product Mix Upgrade**: A central positive theme is the company’s ongoing shift toward a more integrated, higher-value product mix under Vision 2031. Management said downstream investments are beginning to translate into greater operating scale, and the mix contribution from flat steel and stainless steel is increasing meaningfully. This transformation is designed to expand value capture across the production chain, with more than 75% of business targeted from value-added categories over time and only about 20% from basic supplies, supporting stronger long-term profitability and resilience.
- **Visible Multi-Year Growth Pipeline**: The company has a clearly defined expansion pipeline that is already underway and expected to add more than 3 million tons of incremental capacity over the next two years across HR coil, auto steel, and stainless steel. Management said these projects are on the ground rather than at the MOU stage, which improves execution visibility. The planned facilities are expected to earn above INR10,000 per ton EBITDA, indicating that the next phase of volume growth is being paired with attractive unit economics.
- **Stainless Steel, HR, and Specialty Capacity Expansion**: Management outlined several major projects that deepen the company’s presence in higher-value segments, including a planned 1.6 million ton HR mill, a 0.8 million ton specialty bar and auto steel project at Kharagpur, and a large Odisha stainless steel expansion. The Odisha project includes integrated downstream processing and an SBQ plant, with commissioning targeted for March 2029 and meaningful EBITDA contribution expected by FY31. These additions should strengthen capability in demanding applications, broaden customer relationships, and increase value creation across the chain.
- **Improving Operating Efficiency and Asset Returns**: The company is showing better efficiency across the balance sheet and operating base. Working capital stood at negative 16 days and net debt was only INR192 crores, indicating strong liquidity management and flexibility to fund growth. Return metrics improved to 14% RoE and 20% RoCE, and management expects further uplift as roughly INR3,000 crores of CWIP is commissioned and begins contributing to earnings. The stated medium-term goal is to reach 16% RoE and 24% RoCE by 2031.
- **Disciplined Self-Funded Expansion and Balance Sheet Strength**: The growth program is being funded largely through internal accruals, supported by strong operating cash flow and a conservative capital allocation framework. First-half operating cash flow of INR1,544 crores exceeded capex of INR1,291 crores, showing that expansion is being financed without undue stress. Management also said the balance sheet has enough cushion to absorb a substantial capex shortfall and that there is no intent to raise debt unless necessary, reinforcing financial flexibility and prudent leverage.
- **Aluminum Integration and Cost Advantage Initiatives**: The aluminum business is being built into a more integrated downstream platform to improve feedstock control, quality, and cost efficiency. During the quarter, the company commissioned an 18,000 tons per annum foil facility at Sambalpur, lifting total foil capacity to about 42,000 tons per annum, and also commissioned a 1.5 million ton beneficiation plant to upgrade lower-grade ore into higher-quality feedstock. A planned FRP facility should deepen backward integration further and support margin improvement over time.
- **Renewable Energy and Sustainability Benefits**: The newly commissioned 9 MW solar plant in Jamuria is a positive development that should increase renewable energy usage, lower power costs, and reduce emissions. Management positioned the project as both an environmental initiative and a source of long-term cost advantage, which supports profitability while improving the company’s sustainability profile.
- **Strength in Specialized and Downstream Businesses**: The company is making steady progress in specialty and downstream segments, with stronger margins in stainless steel and aluminum supported by healthy demand, product-mix improvement, and plant stabilization. Stainless steel is moving further downstream into specialty wires and pipes, while aluminum benefits from both stronger domestic and export demand and favorable market disruptions abroad. Mittal Corp. is also performing well, running near 85% utilization and expanding into wire production and exports of wires and bright bars, which adds another profitable downstream growth avenue.
- **Supportive Industry and Demand Outlook**: The external demand backdrop is constructive, especially in India. Global steel demand is expected to be broadly flat in 2026 before modest recovery in 2027, while India is projected to grow strongly in both years, reinforcing the domestic market as the key growth engine. Management also described sufficient market space in coated steel and HR, with strengthening demand and export opportunities expected to support the company’s expansion without severe margin pressure from new entrants.

**Negatives**

- **Delayed Project Execution and Limited Near-Term Impact**: The Maharashtra HR flat strategy remains at a very early stage and is not expected to contribute meaningfully in the near term. Management indicated that the plan is still preliminary, that corrections may still be needed, and that progress depends on mining activity beginning first. This means the project will take time to advance and is unlikely to deliver immediate operating or financial benefits, creating execution and timing risk before any downstream value-added opportunities can materialize.

**Plans / guidance**

- Vision 2031 centers on building an integrated multi-metal platform with stronger capability, cost competitiveness, financial strength, raw material security, deeper downstream integration, and a larger presence in higher-value applications to grow through cycles.
- Management plans to invest in a 1.6 million ton HR mill and a INR900 crores, 0.8 million ton specialty bar and auto steel project at Kharagpur to expand into specialized steel grades and engineering applications, with the Kharagpur auto steel project intended to broaden reach into demanding engineering and manufacturing markets and deepen customer relationships.
- The company is investing INR2,700 crores in the Odisha stainless steel expansion, including complete downstream processing capability and an SBQ plant, with commissioning targeted by March 2029 and management expecting about INR1,100 crores of EBITDA from stainless steel and about INR1,000 crores from SBQ by FY31.
- Management plans to build a more integrated stainless steel complex with backward integration, with more than 75% to 80% of ingredients expected to be added through the complete supply chain management framework.
- Fin stock and battery foil will be developed in specialty applications based on customer requirements, with emphasis on product qualification, commercial viability, and profitable growth.
- The company proposed acquiring a 51% controlling stake in Alom Solar Private Limited, the successful bidder for the Phutamura coal block in Chhattisgarh, where reserves are estimated at 170 million tons and production is expected to begin by July 2027 to support captive coal needs and reduce external dependence.
- The Phutamura-linked project is estimated to require INR360 crore of capex, of which the company’s share is about INR185 crore, and is expected to contribute incremental EBITDA of roughly INR400 crore by FY31.
- The remaining planned capex of about INR8,864 crores is expected to be deployed over the next 2 to 3 years through internal accruals, aligned with project timelines and supported by operating cash generation.
- Management expects returns to improve as approximately INR3,000 crores of CWIP from the announced capex program is commissioned and begins contributing, while targeting 16% RoE and 24% RoCE by 2031 through higher utilization, deeper downstream integration, and disciplined capital allocation.
- Near-term priorities are to stabilize newly commissioned facilities, build profitability volumes across verticals, complete the existing investment program, and strengthen cash conversion, while the business mix is expected to shift over the next two years so that more than 75% of revenue comes from value-added businesses and about 20% from basic supplies.
- Upcoming plants and conversions, including HR, stainless steel, specialty alloy, ferroalloys, and the Ramsarup SBQ plant, are expected to consume pig iron and sponge iron internally and convert more output into higher value-added steel.
- Management does not expect a major change in the revenue-driving mechanism over the next 12 months, but expects the revenue mix to shift materially over the next two years toward higher value-added products.
- The Maharashtra Steel Complex MOU covers a planned 9 MTPA project with an investment of INR50,000 crores, but management said the business plan will unfold over 8 to 10 years, with land expected in 1 to 1.5 years, about six months needed for engineering, and no major execution decision likely in the next 1.5 to 2 years.
- Management said the Maharashtra expansion is positioned as the company’s next major growth phase after the current capex cycle and after 2029/30, with the first phase expected to be roughly 4.5 million to 5 million tons of crude steel capacity and include flats plus value-added steel such as brown steel and Corten steel.
- The MOU is intended to secure raw material and land access, and management said it must present a 10-year vision to the Government of Maharashtra.
- The HR expansion is aligned with strong current and future demand, with the Jamuria plant targeted for commissioning by 2028 and intended to help the company scale beyond a 1.5 million to 2 million ton profile; the HR platform is also expected to enable downstream value-added lines such as color-coated, corrugated, and white-goods products.
- Management is pursuing a diversified metals portfolio across auto steel, HR, stainless steel, specialty alloy, aluminum foil, and related businesses, while aiming to grow 20% to 25% annually and stay close to the market.
- The company plans to advance to the next plant only after the current business is underway and confidence in the market environment improves, reflecting a staged expansion strategy rather than simultaneous rollout across multiple projects.
- West Bengal expansion is on hold until current operations are fully stabilized, despite available land, and the company does not plan any major capacity addition there yet.
- The Maharashtra project remains at an initial stage, with no major cash outflow expected over the next few quarters, while the company continues growing the existing plant and downstream facilities through modification and expansion.

**Delivered this quarter (executed actions)**

- Shyam Metalics filed the transcript of its investor and analyst conference call covering unaudited standalone and consolidated Q2 and half-year FY2026-27 results for the period ended 30 September 2026 under Regulation 30 of SEBI (LODR) with the BSE and NSE.
- In the first half of FY27, management said downstream investments began translating into higher operating scale despite a mixed global steel backdrop.
- In Q2 FY27, revenue grew 33.4% year on year to INR5,960 crores, supported by a 26% increase in sales volume, with flat steel and stainless steel contributing more to the transformation mix.
- The company expanded its aluminum downstream platform by commissioning a foil facility and progressing a planned flat roll product facility to improve feedstock control, quality, cost efficiency, and in-house foil stock availability through backward integration.
- Management commissioned a newly built 9 MW solar plant in Jamuria, increasing renewable energy usage while lowering power costs and reducing emissions.
- Depreciation was changed from the written-down value method to the straight-line method, which management said better aligns with industry practice and provides a more representative true-and-fair view of performance.
- Revenue from operations increased to INR5,960 crores, up 33.4% year on year and 9.3% quarter on quarter, while EBITDA rose 40.9% year on year and 5.5% quarter on quarter to INR857 crores with a 14.4% margin.
- Operating EBITDA, excluding other income, climbed 52.6% year on year and 7.5% quarter on quarter to INR823 crores, with operating EBITDA margin expanding by 170 bps to 13.8%.
- Profit after tax increased 96.2% year on year and 45.7% quarter on quarter to INR511 crores, aided by stronger operating earnings and lower depreciation expense.
- First-half revenue reached INR11,415 crores, up 28.4% year on year, while EBITDA rose 34.4% to INR1,670 crores with a 14.6% margin, operating EBITDA increased 41.9% to INR1,588 crores with a 13.9% margin, and PAT grew 56.4% to INR862 crores with a 7.5% PAT margin.
- First-half operating cash flow of INR1,544 crores exceeded capex of INR1,291 crores, showing that the expansion program is being funded primarily through internal accruals.
- Since listing, cumulative capex reached INR9,921 crores, or about 53% of the planned INR18,785 crores, with INR6,671 crores already capitalized, and the company incurred INR716 crores of capex during the quarter.
- Total sales volume increased 26% year on year to 15.49 lakh tons in Q2, taking first-half volume to 29.32 lakh tons.
- Carbon steel flat product sales more than doubled year on year to about 81,500 tons, while stainless steel volume grew 20.7% to about 29,850 tons and stainless steel realizations rose 35.2%.
- Carbon steel long product volume increased modestly year on year and 6.8% quarter on quarter, specialty alloy volume grew 4.7% year on year with realizations up 18.4%, and aluminum volume rose 3% with realizations increasing 27.7% year on year.
- The company commissioned a 1.5 million ton beneficiation plant at Sambalpur with an INR150 crores investment to upgrade lower-grade ore into higher-quality feedstock, strengthening raw material integration and improving resource utilization and cost efficiency.
- The NCLT approved the amalgamation of Shree Venkateshwara Electro steel cast into Shyam Selimited, consolidating aluminum foil operations and expected to generate over INR15 crores of tax benefit from carryforward losses.
- Management said the Maharashtra MOU will be executed entirely by Shyam Metalics, not through a joint venture, and is intended to scale the company’s HR flat-product presence.
- Stainless steel margins improved as the company moved further into value-added downstream products such as specialty wires and pipes, while the plant continued to stabilize through ongoing product and process modifications.
- Capital allocation remained conservative, with growth funded through internal accruals and equity rather than debt, supported by a strong balance sheet and historical debt-free expansion.
- ... more in `stocks/SHYAMMETL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management opened the call with a confident but measured message: revenue rose 23% year over year to about INR5,500 crores in Q1 FY27, while EBITDA increased 28% and PAT grew 21%, supported by disciplined execution and a resilient integrated business model. Profitability improved as EBITDA margin expanded by 100 basis points, helped by cost optimization, a better product mix, stronger realizations and a greater emphasis on B2C and value-added products. Management used the quarter to reinforce its long-term transformation plan, outlining Vision 2031 as a shift toward a more diversified, downstream metal portfolio with deeper integration and higher value addition. Several growth projects were highlighted, including commissioning of the new color-coated plant, expansion of cold rolling capacity by 60%, and aluminum capacity additions that are progressing through commissioning and ramp-up. At the same time, the company stressed a conservative balance sheet, with INR575 crores of capex in the quarter and future funding expected mainly from internal accruals. Near term, management said global metals remain volatile, but medium- to long-term demand is constructive, while seasonal softness in some segments was described as temporary.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.5** (previous 8.5 at 2026-09-07); NA: bos, brs; caps: Excluded from composite (NA — source absent): BOS, BRS — qs_weighted averaged over 4 of 6 dimensions; sector label: Metals & mining — steel and aluminum producer

**MGS (management narrative): 8** (previous 8)
- Q2 FY27 revenue at INR5,960 crores (+33.4% YoY) with sales volume up 26% to 15.49 lakh tons; EBITDA up 40.9% YoY and PAT up 96.2% YoY, evidencing strong operating momentum
- Commissioned 18,000 tpa aluminum foil facility, lifting total foil capacity to ~42,000 tpa — a delivered capacity addition, not just planned
- Commissioned 1.5 MTPA beneficiation plant at Sambalpur to upgrade ore quality and reduce cost; also commissioned 9 MW solar plant to lower power cost
- Management outlined >3 MTPA incremental capacity over the next two years across HR, auto steel, and stainless steel, stating projects are already on the ground and expected to earn >INR10,000/ton EBITDA
- Balance sheet supports growth: H1 operating cash flow of INR1,544 crores exceeded capex of INR1,291 crores; working capital at negative 16 days; net debt only INR192 crores, indicating self-funded expansion capacity
- NCLT-approved amalgamation to consolidate foil operations with tax benefits (>INR15 crores), plus ongoing downstream mix shift into higher-value flat and stainless products under Vision 2031

**RSS (risks from the call): 8** (previous 8)
- Execution/timing risk acknowledged: Maharashtra HR flat strategy remains at a very early stage, dependent on mining activity, and not expected to contribute meaningfully near term
- Risk appears bounded to the Maharashtra project; management emphasized current expansion projects are already on the ground with clearer execution visibility
- Funding risk mitigated by strong cash generation and conservative leverage: H1 OCF (INR1,544 crores) > capex (INR1,291 crores), net debt at INR192 crores, and working capital at negative 16 days
- Staged expansion approach and deferral where prudent (West Bengal on hold; no major Maharashtra cash outflow over next few quarters) reduce execution strain
- No legal, regulatory, governance, or covenant issues were acknowledged on the call; management reiterated intent to avoid raising debt unless necessary

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for SHYAMMETL in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for SHYAMMETL in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Non-binding MoU with Government of Maharashtra (Oct 1–2, 2026) for INR 500 billion to set up a 9 MTPA greenfield integrated steel complex at Chandrapur, a company-specific expansion that would be scale-changing if executed (30,000 jobs cited)
- Group has secured mining rights for the Phutamura Coal Block via investment in Alom Solar, providing access to ~170 million tonnes of coal in Mand Raigarh; a consummated backward-integration step with mining targeted to start July 2027
- UBS reiterated Buy and raised PT to INR 1,550 (from 1,250), citing mix upgrade and capacity expansion; projects EBITDA/ton rising to INR 8,400 by FY31 (vs INR 4,700 FY26)
- Goldman Sachs reiterated Buy with INR 1,120 PT, referencing strong August operations and an estimated 37.7% YoY revenue to INR 20.2 billion on capacity ramp-up and pricing
- Operational datapoints show momentum in stainless steel: +35.06% YoY sales volume in September and +16.44% YoY in August (duplicates and repeat publications treated as one underlying event each)

**NNS (news negatives): 10** (previous 10)
- No articles met the negative-margin filter (margin ≤ -0.2) — the news set contained no company-specific adverse developments
- No enforcement action, fraud/accounting allegation, default, or bankruptcy mentioned (no CBI/SEBI/ED/IT keywords) — thus no auto-caps triggered
- Coverage in the window is dominated by company-specific positives: INR 500b 9 MTPA Maharashtra MoU and 170 MT Phutamura coal block rights, alongside broker upgrades
- Any minor negative tone shares (≤ 0.05) are incidental and not tied to a concrete company-specific risk

## 6. Broker reports (S3 `aiBrokerReport_output/SHYAMMETL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/SHYAMMETL/Q2FY27/PPT_SHYAMMETL_Q2FY27_744b00579faf9b44511631ba.json` (65 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=5cab1a40-fe25-4a93-a7d1-9fd192b3816d.pdf). Check the deck type on the cover before citing it as results.
- p6 [strategic_overview]: Shyam Metalics' 467 MW of total power generation (with ~80% captive in Q2 FY27) plus 18 MW of renewable capacity underpins its 18.49 MTPA combined production capacity, highlighting meaningful vertical integration that should lower energy-driven unit costs as volumes scale. That integration is reinforced by logistics assets (2 captive railway sidings and 19 dedicated rakes) and supports a strategic shift into higher-value downstream products (aluminium foils, stainless wires, SBQ, CR coils), which should be margin-accretive versus commodity sponge-iron. Near-term downside is the company's conti
  - table 'Key highlights' (): Highlight | Detail :: Among Top 5 | Coal based Sponge Iron Players; Among Top 10 | Steel Producers
Scaling Rapidly to Emerge as the Industry's Leading Player; Largest | Aluminium Foil Exporter from the country; 467 MW | Total power generation
~80% of Captive Power in Q2 FY27; 18 MW | Renewable Power; 18.49 MTPA | Combined Production Capacity
  - table 'CRISIL ratings' (): Category | Rating :: Long Term | AA+; Short Term | A1+; Outlook | Stable
- p7 [strategic_overview]: Shyam Metalics is targeting a material operating-scale-up — 2.3x revenue alongside 2.8x EBITDA by FY31 — and pairs that ambition with a self-funded growth model and negligible net debt, indicating management expects margin expansion to be driven by mix and internal cash generation rather than leverage. The company's 20+ years of execution and an explicit shift toward higher‑margin value‑added products together provide the operational basis for converting scale into higher EBITDA, while the ~210% return since IPO signals that prior execution has been rewarded by investors. Together, these point
- p8 [strategic_overview]: Shyam Metalics' shift from commodity products to higher-value downstream items is explicitly tied to an aggressive scale-up: management targets Revenue of ~Rs.42,500+ Cr and EBITDA of ~Rs.6,600+ Cr under Vision 2031 while expanding capacity to ~27 MTPA, signaling a deliberate push to translate mix shift into absolute profit growth. That strategic pivot is supported operationally by a large captive-power footprint (83% power met by captive generation) and ongoing capacity additions (total capacity noted earlier at 5.2 MTPA and metal capacity already surpassed 15 MTPA), which together should str
  - table 'Foundation' (): Details :: Incorporation of Shyam SEL and Power Ltd.; Incorporation of Shyam Metalics and Energy Limited; Mangalpur Plant – Sponge Iron commercial production
  - table 'Scale-Up' (): Details :: Sambalpur & Jamuria – Commercial production began; Complete integration of Sponge Iron, Billets, and Ferro Alloys; Captive Railway Siding & 2nd Captive Power; Commissioned first Ferro Alloy unit
- p9 [financial_data]: Shyam Metalics pairs a targeted revenue ramp to FY31 with a larger planned EBITDA expansion (~2.3x revenue versus ~2.8x EBITDA as shown), signaling management expects operating leverage and margin improvement as scale increases. That operating leverage is supported by a planned ~₹8,800 Cr of capex funded from internal accruals (management highlights negative net debt and a debt/equity cap of 0.5x), which reduces refinancing risk while enabling capacity-driven margin gains. Self-generation (780+ MW) and cheaper in‑house power (₹2.44/unit versus grid ₹5–7/unit) plus captive coal reserves (Phutam
- p10 [financial_data]: Shyam Metalics' share price appreciation (210% since IPO) has materially outperformed both the Nifty 50 (46%) and Nifty Metal (131%), indicating market recognition that has coincided with consistent cash returns to shareholders. Despite volatile reported PAT across FY21–FY26 (peak in FY22 and a recovery to Rs. 1,061 Cr in FY26), management has maintained dividend distributions (12% payout in FY26 and cumulative post-IPO dividends of Rs. 714 Cr = 11% of aggregate PAT), signalling a priority on returning cash even while investing in capex. The combination of sustained dividend policy and outsize
  - table 'Particulars (in Rs Cr)' (Rs Cr): Particulars (in Rs Cr) | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 :: Net Profit | 844 | 1,724 | 843 | 1,029 | 909 | 1,061; Dividend | 43 | 184 | 114 | 122 | 125 | 126
  - table 'Particulars (in Rs)' (Rs): Particulars (in Rs) | SHYAMMETL | NIFTY50 | NIFTY METAL :: Price on 24-Jun-21 (IPO) | 376.15 | 15,790.45 | 5090.90; Price on 30-Oct-26 | 1,165.00 | 23,053.10 | 11,784.90
- p11 [other]: Shyam Metalics displays concentrated ownership: promoters hold 74.59% while the company carries a Rs 29,578 Cr market cap and 27.91 Cr shares outstanding, compressing the public free-float to roughly the remaining quarter of shares and concentrating control. The non-promoter base is skewed toward long-duration institutional holders — Others (8.96%), Insurance Companies (5.42%) and Foreign Portfolio Investors (5.29%) together exceed mutual funds (1.76%) and AIFs (0.53%) — implying the free-float is weighted to stable holders rather than active retail or mutual-fund trading. Given this structure
  - table 'Stock Information (30 Sep'26)' (): Attribute | Value :: NSE Symbol | SHYAMMETL; BSE Ticker | 543299; Market Cap (Rs Cr) | 29,578; Shares Outstanding (Cr) | 27.91
  - table 'Key DII Holders' (): Rank | Holder :: 01 | LIC of India; 02 | Tata AIA Life; 03 | Invesco MF; 04 | PGIM; 05 | Groww MF; 06 | SBI MF; 07 | Capitalmind MF; 08 | JM MF
- p12 [strategic_overview]: Shyam Metalics' stated capital allocation (70:20:10) combined with a strict debt policy (Debt-to-Equity capped at 0.5x) and a rule that CAPEX is funded by accruals while debt is used only for working capital, indicates management is prioritizing low leverage and liquidity preservation even as it pursues growth. Phased capex, a "start small" approach and funding capex from internal cash together create optionality—management can scale projects only after industry validation, which should limit execution risk and protect cash flow. Combined with metallurgy expertise, sustainability focus and bes
  - table 'Numbered Tenets' (): No. | Tenet :: 01 | Capital allocation: 70:20:10 Growth, Liquidity, Dividend; 02 | CAPEX funded by accruals; Debt only for working capital; 03 | Capex phased to cash flows Ensuring financial discipline; 04 | Start small, gain Industry insights, then commit larger capital; 05 | Well insulated business model mitigates import risks from countries like China; 06 | Best-in-class technology and infrastructure drive efficiency & cost leadership; 07 | Custodians of investor trust and capital; 08 | Plan meticulously before significant moves
- p13 [strategic_overview]: Shyam Metalics' senior leadership is clearly promoter-led: the Agarwal family occupies the Chairman, CMD and Joint MD roles while professional executives run finance, strategy and operations, concentrating operational control but providing functional depth. The leadership team pairs long-tenured promoter experience (50+ years and 22+ years) with specialized skills — a Fellow Member Company Secretary as Group CFO and a Head of Strategy with a U.S. business administration background — which should support disciplined compliance, cost/production focus and strategic growth execution (including Sam
- p14 [strategic_overview]: Shyam Metalics' independent board combines deep technical and professional credentials — including a metallurgist with over 39 years' industry experience and a chartered-accountant fellow with 38 years of membership — while multiple independents have been appointed between 2018 and 2024, indicating a recent refresh of external oversight. The mix of legal (advocate since June 20, 1974), mining (B.Sc. (Hons) in Mining Engineering), finance and company-secretary credentials suggests the board is positioned to oversee regulatory, operational and financial governance as the business evolves. The cl
  - table 'Eminent Independent Board of Directors from Diversified Field' (): Name | Designation | Key points :: Chandra Shekar Verma | Ex-Chairman & MD, SAIL | He is a Fellow Member of the Institute of Company Secretaries of India, a Fellow Member of the Institute of Cost & Works Accountants of India; He also holds a Bachelor's degree in Law and Legislature and Master's degree in Commerce and Business Administration; Associated with the company since 2024; Nand Gopal Khaitan | Partner at Khaitan & Co | He is registered as an advocate with the bar council of West Bengal since June 20, 1974; Associated with the company since 2023; Shashi Kumar | Ex-Chairman, Coal India Ltd | Associated with the company since 2023; He holds a B.Sc. from Patna University and a B.Sc. (Hons) in Mining Engineering from the I
- p15 [strategic_overview]: Shyam Metalics' product portfolio spans the full metal value chain and is explicitly supported by 467 MW of captive power plus 18 MW of renewable capacity, indicating vertical integration that should underpin cost competitiveness across its downstream products. The slide shows broad coverage across carbon steel, flat steel, stainless steel, specialty alloys and aluminium, with multiple upcoming offerings flagged (e.g., SBQ Wires*, Railway Wagons*, HR Coils*, SS Hot Rolled Bar*, SS Wire*, Aluminium FRP*, EV Battery Foil*, Aluminium Fins*), suggesting management is targeting higher-value or expa
  - table 'Core Metal Products' (): Category | Products :: Carbon steel | TMT Bars, Wire Rods, Structural Steel, SBQ Wires*, Railway Wagons*, Crash Barrier; Flat Steel | HR Coils*, CR Coils, Galvalume, Roofing Sheets, Pipe; Specialty Alloys | Ferro Products, Low Carbon Ferro Chrome; Stainless Steel | SS Billets, SS Bright Bar, SS Rebar, SS Hot Rolled Bar*, SS Wire Rod, SS Wire*; Aluminium | Aluminium Foil, Aluminium FRP*, EV Battery Foil*, Aluminium Fins*
  - table 'Raw materials' (): Material :: Iron Ore Pellets; Ferro Alloys
- p16 [strategic_overview]: Shyam Metalics' corporate actions pair near-term operational de-risking (8.90 MWp captive solar and a 1.5 MTPA beneficiation plant) with large upstream capacity moves (9 MTPA steel complex MoU and a 51% coal block acquisition), indicating a coordinated push to secure energy and feedstock while scaling steel production. The disclosed capital scale is highly uneven — a ₹150 crore beneficiation spend and Rs. 360 Cr total coal capex (Company share ~Rs. 183.6 Cr) versus a ₹50,000 crore figure cited for the Maharashtra steel MoU — implying the business is layering smaller, de‑risking investments ahe
  - table 'Key Corporate Announcements' (): Announcement | Metric | Location | Details :: Captive solar project commissioned | 8.90 MWp | Jamuria, West Bengal | 4.60 MWp CAPEX + 4.30 MWp OPEX; Beneficiation plant commissioned | 1.5 MTPA | Sambalpur, Odisha | Capital investment: ₹150 crore; MoU for Maharashtra steel complex | 9 MTPA | Chandrapur, Maharashtra | Investment: ₹50,000 crore; Phutamura coal block acquisition | 51% control | Raigarh, Chhattisgarh | Proposed to acquire a 51% controlling stake in Alom Solar Private Limited; Total capex is Rs. 360 Cr, with the Company contributing approx. Rs. 183.6 Cr (51%). Expected incremental EBITDA: ~Rs. 400 Cr by FY31.; NCLT sanction for SVEPL merger into SSPL | Merger approved |  | Appointed date: 1 April 2024
- p17 [strategic_overview]: Shyam Metalics' seven state-of-the-art plants across four states sit on 1,827 acres, of which 1,338 acres are occupied and 489 acres remain available — a land buffer that the company cites as enabling a 3–5 year growth runway post current capex. That physical runway, combined with raw-material sources within 250 kms and the recent Phutamura coal-block acquisition, materially strengthens coal supply security and, together with strong logistics infrastructure and proximity to highways/ports, should lower logistics cost and support capacity ramps. Concentration of plants in West Bengal, Odisha, M
  - table 'Manufacturing plants' (): Plant :: Jamuria; Pakuria; Kharagpur; Mangalpur; Indore; Giridih; Sambalpur
  - table 'Land across 4 states' (acres): Total land (acres) | Occupied by plant operations (acres) | Available land (acres) | Growth runway :: 1,827 | 1,338 | 489 | 3-5 years
- p18 [strategic_overview]: Shyam Metalics' export contribution of 21% of revenue in FY26 contrasts with a product mix heavily weighted to carbon steel (66%) and a modest aluminum foil share (13%), implying exports are meaningful but company economics remain skewed to carbon-steel volumes. Ferro chrome/ferro manganese and silico-manganese products represent a material 17% while stainless steel is only 4%, which suggests the business is concentrated in bulk steel and alloy intermediates rather than a higher-margin stainless niche—yet the 'India's Leading Foil Exporter' positioning indicates a differentiated export foothol
  - table 'Global presence (countries shown on map)' (): Country :: USA; Mexico; Panama; Brazil; Ghana; Germany; Austria; Belgium
  - table 'Export contribution and product mix' (): Metric | Value :: Export Contribution to Revenue in FY26 | 21%; Aluminum Foil Products | 13%; Ferro Chrome Ferro Manganese and Silico Manganese Products | 17%; Carbon Steel | 66%; Stainless Steel | 4%
- p19 [operating_metrics]: Shyam Metalics' mix is shifting but remains carbon-steel‑heavy: carbon steel accounts for ~85% in FY23 and stabilises at 77% in FY26 and H1 FY27 while intermediates and finished steel split roughly 38%/39% of revenue in H1 FY27, indicating the company is balancing upstream intermediates and downstream steel within a still carbon-centric book. Volume dynamics show a FY26 peak in intermediates (28.9 lakh tonnes) and finished steel (17.2), with H1 FY27 volumes notably lower (19.1 intermediates; 8.4 finished), signalling a near-term moderation in shipments versus FY26. Speciality alloys remain a s
- p21 [strategic_overview]: Shyam Metals' stainless steel vertical combines an acquisition-led entry (Mittal Corp) and an asset build (2 manufacturing units at Pithampur with ~35 Acres; Danieli-developed rolling mill) with a clear change in product mix, where post-expansion mix shows SS Billet and Finished SS rising to 0.85 and 0.75 from current 0.12 and 0.15 respectively, indicating a material scale-up of downstream production. The company already reports a 0.15 MTPA installed capacity for finished stainless steel, but the post-expansion mix suggests capacity deployment will shift the business toward a much larger finis
  - table 'Stainless Steel Vertical Overview – On Track to become 2nd Largest Player' (): Highlights :: Leading Player in Stainless Steel Long Products in India; Forayed into Stainless steel through acquisition of Mittal Corp; 2 Manufacturing units at Pithampur, Madhya Pradesh with ~35 Acres of land; Rolling Mill is developed by Italian player Danieli in Madhya Pradesh; 0.15 MTPA Installed Capacity for finished stainless steel; Wide product range across series 200, 300, 400 and Duplex
  - table 'Business Areas' (): Series 200 Stainless Steel | Series 300 Stainless Steel | Series 400 Stainless Steel :: Kitchen Utensils | Automotive, White Goods, Decorative | Construction
- p22 [operating_metrics]: Shyam Metalics' Aluminium Division is executing a Rs.550 Cr capex program with the bulk of investment concentrated in flat rolled products (Rs.450 Cr), signaling a clear strategic emphasis on FRP as the primary production growth lever. The division has already commissioned an Aluminium Foil facility (0.018 MMTPA) in Jul'26 while reporting total capex incurred of Rs.515 Cr and Rs.35 Cr pending, indicating near-completion of the greenfield build-out. Operational details — plant spread over 5 acres, >60% production exported, rolling range 40–5 micron (majorly 6–10 micron) and installation by Ache
  - table 'Facilities and Capex' (): Facility (Capacity / Status) | Capex :: Mill with Caster (0.1 MMTPA) | Rs. 75 cr; Flat Rolled Products (0.06 MMTPA) | Rs. 450 cr; Aluminium Foil (0.018 MMTPA) (Commissioned) | Rs. 250 cr; Battery Foil plant (0.005 MMTPA) | Rs. 25 cr
  - table 'Capex Summary' (): Category | Amount :: Capex Incurred | Rs. 515 Cr; Capex Pending | Rs. 35 Cr; Total Capex | Rs. 550 Cr
- p23 [strategic_overview]: Shyam Metalics' foray into wagon manufacturing pairs a greenfield plant at Kharagpur with a phased capacity rollout (Phase I: 2,400 wagons; Phase II: 2,400 wagons) and a dedicated step-down vehicle, Ramsarup Industries Ltd., to operate Phase I. The project targets diverse wagon types (Flat, Open, Box, Hopper Covered, Tank and Specialised) using a Uni-Flow layout and is explicitly aligned with GoI's "Make in India" push, indicating strategic domestic content and policy alignment. Financially, only Rs. 88 Cr of the Rs. 200 Cr capex has been incurred versus Rs. 112 Cr pending, flagging that meani
  - table 'Project highlights' (): Feature | Detail :: Strategic entry into rolling stock segment | wagon manufacturing with state-of-the-art greenfield facility at Kharagpur, West Bengal; Manufacturing layout | The plant to incorporate world class "Uni-Flow" manufacturing layout; Structure / timeline | Developed under step-down subsidiary, Ramsarup Industries Ltd. Phase 1 operations expected to commence soon; Wagon types to be manufactured | Flat, Open, Box, Hopper Covered, Tank and Specialised Wagons; Project support | Project supports GoI's "Make in India" initiative and is part of company's five-year CAPEX roadmap
  - table 'Capex overview' (Rs. Cr): Metric | Value :: Capex Incurred | Rs. 88 Cr; Capex Pending | Rs. 112 Cr; Total Capex | Rs. 200 Cr
- p25 [operating_metrics]: Shyam Metalics is materially re-shaping its capacity mix toward integrated, value-added downstream products and self-supply: iron pellet capacity reaches 6.0 MTPA post-expansion while pig iron is planned at 1.53 MTPA and downstream lines (colour-coated sheets 0.4 MTPA; hot rolling mill 1.58 MTPA) are being added. That product-side expansion is paired with a meaningful power build-out — captive power to 677 MW and renewable to 87 MW — which, together with increased sponge iron (4.10 MTPA) and billets (2.41 MTPA), supports the management claim of tighter margin control via integration. Execution
  - table 'Capacity (MTPA)' (MTPA (Captive Power & Renewable Power in MW)): FY21 | FY22 | FY23 | FY24 | FY25 | FY26 | H1FY27 | Post Expansion :: Iron Pellet | 2.40 | 3.60 | 4.80 | 6.00 | 6.00 | 6.00 | 6.00 | 6.00; Sponge Iron | 1.39 | 2.11 | 2.54 | 2.90 | 3.05 | 3.05 | 3.05 | 4.10; Billets | 0.89 | 0.94 | 1.69 | 2.01 | 2.01 | 2.01 | 2.01 | 2.41; TMT, Structural Steel, Wire Rods & Pipes | 0.82 | 0.90 | 1.97 | 2.07 | 2.07 | 2.07 | 2.07 | 2.16; Speciality Alloys | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.24; Captive Power (MW) | 227 | 267 | 267 | 357 | 467 | 467 | 467 | 677; Renewable Power (MW) | 5 | 5 | 9 | 9 | 9 | 9 | 18 | 87; Stainless Steel Billet | - | - | - | 0.12 | 0.12 | 0.12 | 0.12 | 0.85
  - table 'Capacity (MTPA)' (MTPA (Railway Wagons in units)): FY25 | FY26 | H1 FY27 | Post Expansion :: Beneficiation | - | - | 1.5 | 3.0; Coke Oven | 0.45 | - | - | 0.7; Pig Iron* | 0.77 | 1.22 | 1.22 | 1.53; Parallel Flange Beam | - | - | - | 0.4; Colour Coated Sheets | 0.25 | - | 0.4 | 0.4; Hot Rolling Mill | - | - | - | 1.58; Aluminium Flat rolled Products | - | - | - | 0.06; Stainless Steel Wires | - | - | 0.018 | 0.018
- ... 36 more slides not shown (budget 18 KB); read `stocks/SHYAMMETL/ppt/Q2FY27/PPT_SHYAMMETL_Q2FY27_744b00579faf9b44511631ba.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-15 [Strategic Investment in Alom Solar for Coal Block Acquisition; +0.95/-0.0]: Shyam Metalics & Energy Group has made a strategic investment in Alom Solar Private Limited, which successfully secured the mining rights for the Phutamura Coal Block. This acquisition provides Shyam Metalics with access to an estimated 170 million tonnes of coal reserves, located in the Mand Raigarh coalfield. This move is a crucial backward integration initiative designed to ensure a stable, lon
- 2026-10-13 [Phutamura Coal Block Mining Rights Acquisition; +0.9/-0.05]: Shyam Metalics and Energy Ltd's group has successfully secured the mining rights for the Phutamura Coal Block. This acquisition was achieved through an investment in Alom Solar. The Phutamura Coal Block is estimated to hold significant coal reserves of 170 million tonnes, representing a strategic move for the company to secure its raw material supply.
- 2026-10-07 [UBS Price Target Increase and 'Buy' Rating Reiteration; +0.95/-0.0]: UBS has raised its price target for Shyam Metalics and Energy (SHYE.NS) from 1,250 rupees to 1,550 rupees and reiterated its "Buy" rating. This upgrade is driven by the company's increasing focus on higher-margin products, ongoing capacity expansion, and a robust earnings outlook. UBS forecasts a significant improvement in EBITDA, projecting it to reach 8,400 rupees/ton by FY31 from 4,700 rupees/t
- 2026-10-06 [September Stainless Steel Sales Volume Growth; +0.9/-0.0]: Shyam Metalics and Energy Ltd reported a significant year-over-year increase of 35.06% in its stainless steel sales volume for September.
- 2026-10-05 [MOU with Maharashtra Government; +0.9/-0.0]: Shyam Metalics and Energy Limited has signed a Memorandum of Understanding (MOU) with the Government of Maharashtra. This strategic agreement indicates potential future investments, projects, or collaborations within the state, signaling expansion opportunities and government support for the company's initiatives.
- 2026-10-02 [Greenfield Integrated Steel Complex Investment in Maharashtra; +0.85/-0.0]: Shyam Metalics and Energy Ltd has entered into a non-binding Memorandum of Understanding (MoU) with the Government of Maharashtra on October 1, 2026, for a proposed investment of 500 billion rupees (over $5 billion). This agreement aims to facilitate the establishment of a 9 MTPA (million tonnes per annum) greenfield integrated steel complex at Chandrapur, Maharashtra. This significant project is 

## 9. Manager comments (DB `company_comment`, read only)

**2026-12-08 (SCTR_0008, Manu)**

Volume growth, cash flow, and balance sheet all look good, and price performance has been exceptional compared to the metal index. MF criteria are failing (1.76 vs 2.5). Revenue growth guidance and Sambalpur foil line commissioning promise has been delivered

**2026-09-16 (SCTR_0008, Manu)**

Q1 FY27 delivered revenue of Rs 5,455 cr, up 23% YoY, EBITDA of Rs 812 cr, up 28%, and 100 bps of margin expansion to 14.9%, on Rs 575 cr of capex. The forward book is the story: the Sambalpur aluminium foil line commissioned with over 10 months of orders, the colour-coated plant lifting cold rolling capacity 60% to 0.4 mtpa, a 26% stake in Emerge Green Power to cut energy cost, and guidance of over 20% FY27 growth on a Q3-Q4 commissioning cluster. Management frames risk as metals volatility and seasonal softness, temporary; the balance sheet disagrees - free cash flow negative every year since FY23 and ROE down from 36.4% to 9.0% since FY23 while capex compounds, with Rs 9,580 cr guided over three to four years and Rs 16,100 cr to FY31 on a separate roadmap.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- metal: sector config not ported yet; use the KPI table in `metal_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

