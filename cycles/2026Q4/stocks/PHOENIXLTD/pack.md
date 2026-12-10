# PHOENIXLTD: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**The Phoenix Mills Limited**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/PHOENIXLTD/`.

- **realty** (SCTR_0010): held, start weight 11.78%; sub-sector **Real Estate** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 83,402 cr; rank (trading universe) 141; GICS Diversified Real Estate Activities; last results 2026-10-30.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 1,483 cr | 551 cr | 37.1 | 237 cr | 6.66 | 4.1 | 0.60 | 781 cr | -479 cr |
| 2023 | 2,638 cr | 1,905 cr | 72.2 | 1,335 cr | 22.42 | 17.8 | 0.51 | 1,364 cr | -462 cr |
| 2024 | 3,978 cr | 1,922 cr | 48.3 | 1,099 cr | 30.98 | 12.3 | 0.49 | 2,161 cr | 487 cr |
| 2025 | 3,814 cr | 1,859 cr | 48.7 | 984 cr | 27.24 | 9.9 | 0.45 | 2,084 cr | -534 cr |
| 2026 | 4,423 cr | 2,266 cr | 51.2 | 1,224 cr | 34.86 | 11.4 | 0.48 | 2,426 cr | 1,029 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,302 cr; 1y / 3y TTM NI CAGR 20.723 / 12.120; quality comment: valid data
- Net debt Rs 3,378 cr at 31-Mar-26 (total debt 5,323 - cash 1,945, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,454 cr at 30-Sep-26; gross debt FY21 4,063, FY22 3,982, FY23 4,259, FY24 4,639, FY25 4,687, FY26 5,323. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 7.59; P/E 64.1 vs GICS industry-group (Real Estate Management & Development) median 23.6: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 57.6 / 45.6
- Estimates: FY1 revenue growth 10.299; FY1 / FY2 EPS growth 8.776 / 37.403
- Price: close 2,331.60; change 1m / 3m / 6m / 1y 19.1% / 23.2% / 36.3% / 34.2%; distance from 52-week high -9.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 47.24% (-0.01 pp), MF 14.91% (-0.57 pp), FII 31.62% (-0.11 pp), pledged n/a%
- Street: 20 recommendations, buy ratio 0.85 (3m ago 0.85)
- Quant percentiles: quality 44.7871, STG 43.77, LTG 66.1218, value 19.6481, RS 1y 79.2188, momentum 91.0979; bottom-quintile: value [cutoff: 0.49325, got: 0.4415], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       value_score [cutoff: 0.49325, got: 0.4415], .
Liquidity: avg Rs 99.4614 cr/day; % days 100; one-mil % 0.1005; max 0.3394.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/PHOENIXLTD/quarterly.csv` <- https://www.screener.in/company/PHOENIXLTD/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 8 of 8** Dec 2024: screener 353 vs workbook 264.76; Mar 2025: screener 348 vs workbook 268.82; Jun 2025: screener 321 vs workbook 240.69; Sep 2025: screener 384 vs workbook 303.99 | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 918.0 | 5.0 | 518.0 | 56.0 | 37.0 | 374.0 | 292.0 | 6.1 |
| Dec 2024 | 975.0 | -1.0 | 553.0 | 57.0 | 46.0 | 415.0 | 353.0 | 7.41 |
| Mar 2025 | 1016.0 | -22.0 | 560.0 | 55.0 | 42.0 | 418.0 | 348.0 | 7.52 |
| Jun 2025 | 953.0 | 5.0 | 564.0 | 59.0 | 32.0 | 407.0 | 321.0 | 6.73 |
| Sep 2025 | 1115.0 | 22.0 | 667.0 | 60.0 | 31.0 | 515.0 | 384.0 | 8.5 |
| Dec 2025 | 1121.0 | 15.0 | 656.0 | 59.0 | 22.0 | 490.0 | 366.0 | 7.71 |
| Mar 2026 | 1233.0 | 21.0 | 750.0 | 61.0 | 57.0 | 620.0 | 485.0 | 11.28 |
| Jun 2026 | 1075.0 | 13.0 | 642.0 | 60.0 | 40.0 | 492.0 | 394.0 | 8.3 |
| Sep 2026 | 1153.0 | 3.0 | 710.0 | 62.0 | 36.0 | 550.0 | 427.0 | 9.11 |

## 3. Return since the last rebalance

- realty: 19.1% (2026-09-16 -> 2026-12-03); vs benchmark 3.2 pp; contribution 2.25 pp; peers (5) 14.5%; sub-sector -1.5 pp; stock-specific 4.7 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/PHOENIXLTD/Q2FY27/`)

Call: 2026-11-04; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88281.pdf

**Summary**

Management described a strong quarter in which annuity businesses, retail, office and asset management all contributed to higher earnings, while disciplined capital allocation and a sizeable development pipeline supported the longer-term story. Revenue from the annuity businesses rose 16% year on year, EBITDA increased 21%, and quarterly operating EBITDA reached INR 710 crore on revenue of INR 1,153 crore, with margin improving to 62%. Retail was broad-based, with consumption up 25% year on year to INR 4,685 crore and every mall posting double-digit growth, while office occupancy improved sharply as more tenants completed fit-outs and began operations. Management emphasised portfolio execution, active asset enhancement and leasing momentum, noting more than 675 leasing deals in the first half and a large renewal pipeline that should help refresh tenant mix and support repricing. At the same time, it acknowledged elevated first-half capex tied to land, FSI and construction. Near term, management pointed to Diwali-led activations, resilient July-August sales and expected further acceleration as festive initiatives flow through and additional office occupancy converts into earnings.

**Positives**

- **Strong operating momentum and annuity business outperformance**: The company’s core businesses continued to show strong operating momentum in Q2 FY27, with annuity operations delivering broad-based improvement across retail, office, hotel and asset management. Revenue from these businesses rose 16% year on year to Rs. 1,055 crore, annuity EBITDA increased 21% to Rs. 669 crore, and profit after tax before minority interest grew 31% to Rs. 391 crore, while first-half annuity EBITDA increased 20% to Rs. 1,318 crore. The growth was driven by better monetization of the existing operating portfolio rather than new mall additions, highlighting the underlying strength of the company’s asset base and setting up a constructive runway for future contribution from ongoing development and operational ramp-up.
- **Retail portfolio productivity, leasing strength, and rental growth**: The retail business delivered a very strong quarter, supported by healthy consumer demand, improved retailer productivity, and rental expansion without any increase in operational retail area. Consumption increased 25% year on year to Rs. 4,685 crore in Q2 and 28% to Rs. 9,415 crore in H1, with every mall in the portfolio posting double-digit growth and broad-based gains across fashion, food and beverage, and entertainment. Rental income rose 15% to Rs. 605 crore in the quarter and 16% to Rs. 1,200 crore in the first half, supported by minimum guarantee rentals and revenue-share income, while more than 675 leasing deals covering about 1.8 million square feet underscore strong tenant demand. Management also sees a long runway for continued improvement as the renewal cycle, brand additions, and festive-season demand should further support consumption, rentals, and EBITDA.
- **Flagship retail assets and asset enhancement initiatives driving upside**: Flagship centers continue to outperform and validate the company’s active asset management strategy. Phoenix Mall of Asia scaled rapidly with consumption up 68%, rental income up 44%, and trading occupancy improving to 96%, while Phoenix MarketCity Bangalore and Phoenix Avenue of Stars, Pune also posted strong consumption, rental growth, and occupancy gains. Management emphasized that these outcomes reflect the benefits of repositioning, premiumization, and tenant-mix optimization, with similar initiatives underway across select assets. The strategy is expected to support further growth through higher-quality occupancy, better pricing, and new brand introductions, including a larger pipeline of redevelopment and densification projects.
- **Office portfolio occupancy and earnings ramp-up**: The office portfolio strengthened materially during the quarter, with occupancy rising to about 79% in September 2026 from 70% in March and 72% in June, and billing occupancy also improving. Office income increased 64% year on year to Rs. 89 crore in Q2, while EBITDA rose to Rs. 56 crore, reflecting better monetization as tenants complete fit-outs and begin operations. Management expects the portfolio to contribute progressively more to income and earnings as the ramp-up continues, providing an additional source of visibility and upside to the annuity business.
- **Hospitality resilience and development pipeline visibility**: Hospitality remained resilient, led by strong performance at The St. Regis, Mumbai, where income and EBITDA each rose 13% and average room rates increased 20% with healthy EBITDA margins of 44%. Beyond the current performance, the company has a visible development pipeline with projects advancing across Thane, Coimbatore, Chandigarh, Lower Parel, and Whitefield, Bengaluru, with completions expected from 2027 onward. This gives the company a clearer medium-term growth path as current assets continue to perform and new projects move toward commissioning.
- **Robust cash generation and conservative balance sheet**: Cash flow generation remained strong, with net cash from operations rising 20% year on year to Rs. 711 crore and operating free cash flow after tax and net interest increasing 22% to Rs. 631 crore. The annuity businesses were especially important, generating about Rs. 570 crore of operating free cash flow in Q2 and Rs. 1,137 crore in H1, both up sharply from the prior year. Despite elevated capex, leverage stayed comfortable at 1.2x net debt-to-EBITDA and the average cost of debt declined to 7.66%, supporting funding flexibility for the committed development pipeline and reinforcing the company’s financial resilience.
- **Healthy development pipeline and expansion optionality**: The company has a well-sequenced pipeline of upcoming retail, office, hotel, and mixed-use projects, which should broaden growth beyond the existing portfolio over the next several years. The Rise mall is expected to become operational in 2027, the office portion in 2028, and several other assets including Kolkata, Surat, Lower Parel, Bengaluru, Thane, Chandigarh, and Coimbatore are slated for later phases. Leasing momentum is already encouraging across these projects, with Kolkata around 90% leased, Bengaluru expansion about 70% leased, Palladium about 60% leased, and Surat about 50% leased, giving the company good visibility on future revenue conversion.
- **Long-term rental growth visibility from repricing, occupancy ramp, and portfolio scale-up**: Management remains confident in sustained double-digit rental growth, supported by trading occupancy ramp-up, lease expiry repricing, and incremental contribution from new assets. The company reaffirmed its two-year rental growth guidance of 14% to 15% for FY27 and FY28, noting that first-half performance has already run ahead of expectations and that the FY27 target may prove conservative. Rent growth is currently outpacing consumption, the rent-to-consumption ratio has improved to 13% from 12% in Q4, and management expects further normalization toward the historical range of 13.5% to 14% as new expiries and operational areas come through.
- **Premiumization and larger-scale mall expansion opportunity**: The company is expanding its mall strategy materially, with several existing assets being enlarged well beyond the prior 1 million square feet annual addition benchmark. Palladium and Phoenix MarketCity Bangalore are being scaled toward about 2 million square feet, Thane and Chandigarh are moving to 1.6 to 1.8 million square feet, and Lucknow is expanding to 1.1 million square feet, lifting the effective annual retail addition benchmark to around 1.3 to 1.4 million square feet per new location. Management also highlighted densification opportunities such as additional retail space and potential hotel integration, which should improve earning capacity, tenant mix, and long-term productivity of the portfolio.
- **Supportive near-term consumption and festive-season tailwinds**: Consumer demand has remained strong into the key festive period, with July and August consumption tracking well and normalized October consumption expected to be at least 20% year on year and potentially in the 20% to 25% range after adjusting for Diwali timing. Festive activations across the mall portfolio are supporting footfall, engagement, and dining activity, and management expects the season to sustain recent momentum and potentially lift growth further. This provides a favorable near-term backdrop for retail consumption and rental performance as the year progresses.
- **Deferred residential revenue and future recognition upside**: Consolidated Q2 growth was tempered by the timing of residential unit handovers, but the company has already sold units worth Rs. 120 crore that have not yet been recognized. This deferred revenue should flow through in the second half of the year, creating a positive earnings contribution ahead. Combined with the stronger annuity businesses and improving operating leverage, this offers additional support to full-year financial performance.

**Negatives**

- **Operational disruption from mall renovations and fit-outs**: Trading performance at key malls was temporarily weighed down by ongoing store moves, renovations, and fit-outs, particularly at Phoenix Palladium and Phoenix Palassio in Lucknow. Management estimated that these transitions reduced quarterly consumption by about 2% to 3%, reflecting lower trading occupancy and weaker contribution from affected stores. The issue is partly portfolio optimization rather than a structural demand problem, but it still creates near-term pressure on mall productivity and occupancy utilization, with around 5% of leasable area across the portfolio currently under active fit-outs.
- **Delay in the Kolkata residential project launch**: The Kolkata residential project has been pushed back because the development plan was changed to pure residential and approvals took longer than expected, with elections and other factors also contributing to the delay. As a result, construction is now expected to begin only in about two quarters rather than immediately. This postponement delays the start of execution and likely defers related project timelines and potential future revenue recognition from the asset.

**Plans / guidance**

- Management expects the office portfolio to contribute progressively more to income and earnings as tenants complete fit-outs and commence operations.
- The development pipeline is progressing with projects scheduled for completion and commencement of operations from 2027 onwards, while excavation and construction are advancing at Thane, Coimbatore, and Chandigarh, and expansion and densification projects at Lower Parel and Whitefield, Bengaluru are also moving forward.
- Management said active asset enhancement remains a key strategy across select retail assets, and at Phoenix Palassio in Lucknow it is converting non-F&B space into an enhanced F&B offering and adding another floor, which will add approximately 100 additional stores.
- The redevelopment work has temporarily affected trading occupancy at some assets, but management expects occupancy to improve across the portfolio as the new stores and upgraded formats begin operations.
- Occupancy is expected to improve across the portfolio as new stores and upgraded formats begin operations.
- Management sees a long runway for sustainable growth in consumption, rentals, and EBITDA, supported by resilient customer demand, asset enhancement initiatives, an upcoming renewal cycle, strong leasing progress, and increasing demand from new brands entering India.
- The company has already sold units worth INR 120 crore that are yet to be booked, indicating deferred residential revenue that should be recognized in H2 of the current financial year.
- Management expects credit rating upgrades in the next one or two weeks, which would be a further financing positive if realized.
- Management said the uplift in food and beverage and hypermarket mix reflects the rollout of new experiential fine-dining and gourmet formats across malls, including Gourmet Village at Phoenix Palladium and a new concept at Phoenix Palassio, with these formats still in the early stages of optimization.
- Phoenix Palassio is being optimized by reallocating some anchor and hypermarket space, with the planned additions expected to increase mall area by at least about 100,000 square feet.
- Phoenix Palassio is expected to add at least 100,000 sq ft, supported by optimization of existing anchor and hypermarket areas and the addition of new planned space.
- At Phoenix Palassio, management is optimizing existing anchor and hypermarket areas and expects to add at least 100,000 sq ft to the mall through planned new area.
- The incremental land in Kolkata is intended to improve frontage and the arrival experience, and management said it will not affect the commissioning timeline.
- Management expressed confidence in the festive season, citing Diwali initiatives across the malls and expecting the current growth trend to continue and improve further during the season.
- For Rise 1, the next phase of retail expansion will add about 150 stores through a mix of relocations and new brands, with roughly 50% of the brands expected to be new, about 60% of the leasing has been completed, and management expects rentals above INR 500 pspm, higher than the existing rent for the Palladium complex overall.
- Festive season demand appears strong, with Diwali initiatives across the malls expected to support continued consumption growth and potentially improve the growth rate further.
- Rise 1 will add about 150 stores, with roughly 50% of the brands being new; the company has completed about 60% of leasing and expects rentals above INR 500 pspm, above the existing Palladium complex average.
- The Kolkata residential project launch has been delayed because the original plan was changed to pure residential and approvals took longer than expected, but management expects work to start in about two quarters.
- Upcoming assets expected to come into operations in FY28-FY29 include the Kolkata and Surat malls, the Lower Parel expansion, and additional Bengaluru area of around 1 lakh-1.5 lakh sq ft, with residential possibly launching in the same period.
- The Kolkata residential project has been delayed because the original plan was changed to pure residential and approvals took longer than expected due to election-related and other issues; management expects construction to begin in about two quarters.

**Delivered this quarter (executed actions)**

- Revenue from retail, offices, hotel and asset management rose 16% year on year to Rs. 1,055 crores in Q2, annuity EBITDA increased 21% to Rs. 669 crores, profit after tax before minority interest grew 31% to Rs. 391 crores, and H1 FY27 annuity EBITDA increased 20% to Rs. 1,318 crores.
- Office occupancy increased to about 79% in September 2026 from 70% in March 2026 and 72% in June 2026, billing occupancy also improved, and office income rose 64% year on year to Rs. 89 crores in Q2 while EBITDA increased to Rs. 56 crores.
- The St. Regis, Mumbai delivered a resilient hospitality quarter, with second-quarter income and EBITDA each rising 13%, average room rates increasing 20%, and EBITDA margins remaining healthy at 44%.
- Retail consumption increased 25% year on year to INR 4,685 crore in Q2 and 28% to INR 9,415 crore in H1, with every mall in the portfolio posting double-digit consumption growth and no addition to operational retail area.
- Excluding jewelry and electronics, retail consumption still grew 22%, with fashion and accessories up 22%, food and beverages up 21%, and entertainment up 16%, while incremental consumption was supported by brands added over the past year net of planned store closures.
- Rental income in the retail portfolio rose 15% to INR 605 crore in Q2 and 16% to INR 1,200 crore in H1, supported by higher minimum guarantee rentals and stronger revenue-share income.
- Phoenix Mall of Asia continued to scale rapidly, with consumption increasing 68%, rental income rising 44%, and trading occupancy improving to 96% from 84% a year earlier.
- Trading density at the center crossed Rs. 3,300 per sq. ft. per month, reflecting stronger retailer sales productivity.
- Phoenix MarketCity Bangalore posted 19% consumption growth and 25% rental income growth in Q2, with trading occupancy improving to 93% from 82% a year ago, while Phoenix Avenue of Stars, Pune delivered 21% consumption growth and 16% rental income growth, with trading occupancy rising to 90% from 82% a year ago and both centers more than 97% leased.
- Phoenix Palassio in Lucknow is being expanded through conversion of non-F&B space into an enhanced food-and-beverage offering and the addition of another floor, which will create about 100 additional stores.
- Phoenix Palladium is undergoing tenant mix refreshes and space reconfiguration ahead of a larger retail expansion that will add 150 stores in the next phase and introduce several new brands, including first-time brands for the portfolio and India.
- More than 675 leasing deals were completed in the first half, covering around 1.8 million square feet across the operational and under-construction portfolio.
- Retail EBITDA rose 18% year over year to INR 639 crore in Q2 and 17% to INR 1,264 crore in H1, supported by rental growth, operating leverage, and cost discipline.
- Consolidated revenue for Q2 reached INR 1,153 crore, operating EBITDA was INR 710 crore, EBITDA margin improved to 62%, and PAT after minority interest was INR 326 crore.
- Net cash from operations rose 20% year over year to INR 711 crore, and operating free cash flow after tax and net interest increased 22% to INR 631 crore, indicating robust quarterly cash generation.
- Annuity businesses contributed about INR 570 crore of operating free cash flow in Q2, up 28%, and generated INR 1,137 crore in the first half, up 30%, underscoring their growing role in overall cash flow.
- Total Q2 capex outflow was INR 389 crore, with INR 349 crore spent on construction and the balance on FSI and land cost, reflecting continued investment in the development pipeline.
- Net debt-to-EBITDA remained comfortable at 1.2x and the average cost of debt declined to 7.66%, indicating a conservative leverage profile and lower financing cost.
- In the ISMDPL acquisition, Tranche 1 was completed, the NCLT approved the Selective Capital Reduction scheme for Tranche 2 in October 2026, and completion is expected in November 2026, after which PML’s stake would increase from 58.33% to 68.1%.
- The capital reduction consideration for the ISMDPL transaction was stated at INR 1,350 crore.
- ... more in `stocks/PHOENIXLTD/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management described a strong start to FY27, with broad-based momentum across the portfolio and resilient operating performance. Consolidated revenue rose 13% year on year to Rs. 1,075 crore in Q1 FY27, EBITDA increased 14% to Rs. 642 crore with a 60% margin, and net profit advanced 23% to Rs. 297 crore. Cash generation remained healthy, with operating free cash flow up 20% to Rs. 602 crore, while leverage stayed conservative at 1.3x net debt-to-EBITDA despite ongoing capex and the Chandigarh land payment. Retail was the main profit engine, as EBITDA grew 17% on the back of cost discipline, higher recoveries and strong consumption, rental and occupancy trends. Management highlighted encouraging results from asset repositioning in Pune and Bengaluru, as well as stronger leasing traction across the portfolio, supported by leading brands and rising minimum guarantee rentals and revenue share income. Office leasing also improved, and residential activity remained selective but cash-generative. Near term, management pointed to continued development work, a stronger leasing pipeline and expectations for Phoenix Asia Towers and One National Park to move toward 90% leased occupancy by FY27.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.3** (previous 7.3 at 2026-09-07); NA: none; caps: none; sector label: Real estate — retail malls and commercial (annuity-led developer/operator)

**MGS (management narrative): 8** (previous 8)
- Annuity revenue up 16% YoY to Rs 1,055 crore and annuity EBITDA up 21% to Rs 669 crore; quarterly operating EBITDA Rs 710 crore on Rs 1,153 crore revenue with 62% margin — delivered, not just planned
- Retail consumption up 25% YoY to Rs 4,685 crore in Q2 (28% in H1) with rental income up 15% in Q2 (16% in H1), despite no increase in operational retail area
- Leasing momentum evidenced by >675 deals in H1 covering ~1.8 msf and a large renewal pipeline enabling tenant-mix refresh and repricing
- Office portfolio occupancy ramp to ~79% in Sep 2026 (from 70% in Mar and 72% in Jun) with office income up 64% YoY and EBITDA improving — supports incremental annuity earnings
- Management reiterated 14%–15% rental growth guidance for FY27–FY28 and indicated H1 outperformance may allow upside to FY27 targets
- Forward visibility from development pipeline: Kolkata ~90% leased, Bengaluru expansion ~70%, Palladium ~60%, Surat ~50%; Rise mall targeted operational in 2027, Rise offices in 2028
- Balance sheet supportive of growth: net debt-to-EBITDA at 1.2x and average cost of debt reduced to 7.66%; operating free cash flow after tax and interest up 22% to Rs 631 crore

**RSS (risks from the call): 8** (previous 8)
- Operational disruption from renovations/fit-outs reduced quarterly consumption by ~2%–3%; ~5% of leasable area under active fit-outs, temporarily weighing trading occupancy
- Delay in Kolkata residential launch due to plan change and longer approvals; construction now expected to begin in about two quarters, deferring execution and revenue recognition
- Elevated H1 capex tied to land, FSI and construction (Q2 capex outflow Rs 389 crore; H1 ~Rs 1,500 crore) increases near-term cash outlay
- Mitigations articulated: trading occupancy expected to improve as new stores/format upgrades open; office tenants completing fit-outs to progressively convert to earnings
- Financial risk appears contained: leverage comfortable at 1.2x net debt-to-EBITDA and average cost of debt down to 7.66%, supporting funding of the pipeline
- No legal, regulatory, or governance issues acknowledged on the call

**BOS (brokers' opinion): 9** (previous 8)
- Both brokers maintain Buy ratings with explicit SOTP-led targets: Motilal Oswal TP INR2,280 vs CMP INR1,957 (+17%); Nuvama TP INR2,517 vs CMP INR1,943, signalling clear upside conviction
- Named, dated catalyst corroborated across brokers: re-leasing opportunity on ~50–58% of GLA over FY27–30 to reset rents/tenant mix and lift NAV/rentals
- Specific project triggers with execution status: Phoenix Marketcity Bengaluru expansion (~100–150k sqft, ~70% pre-leased) and Palassio Lucknow (~100k sqft, ~100 stores) with CY27–CY28 staging and contribution by FY29
- Office ramp provides an additional, quantified catalyst: occupancy in newer ~2.9 msf office assets rose to 77% (Sep-26), with H1FY27 office rentals INR1.6bn and Q2FY27 INR890mn supporting mix and earnings
- Operational momentum and guidance support the thesis: Q2FY27 consumption +25% YoY to ~INR46.9bn; retail rentals +17% YoY; management expects to exceed 15% rental growth in FY27 and guide 14–15% for FY28
- Upward estimate revisions anchor the upside: MOSL raises FY28E revenue/EBITDA to INR59b/INR36b; Nuvama’s SOTP (NAV per share INR1,678 with a 50% premium) frames a differentiated NAV-accretion thesis tied to execution

**BRS (brokers' risks): 8** (previous 7)
- Most severe broker-flagged risk: funding/leverage from aggressive capex and land/working-capital outflows — Nuvama warns debt likely to rise; MOSL highlights cash outflows that could strain near-term cash flow (FY27E FCF -INR5.6bn)
- Execution/leasing timing risk: delays in approvals (e.g., Kolkata) and pre-leasing/fit-outs could push back revenue recognition and monetisation of new assets
- Renewal risk on a large lease roll-over: ~50–58% of GLA due for re-leasing over FY27–30 — weak re-leasing spreads or adverse market at renewal would cap rental growth/NAV upside
- Valuation sensitivity: SOTP/NAV depends on Mar'28E EBITDA delivery and cap-rate/multiple assumptions; wider cap rates or EBITDA shortfalls would compress the implied upside
- Operational disruption risk acknowledged as transitory: renovations/fit-outs across ~5% of leasing area temporarily depressed consumption
- Broker sentiment remains aligned (both Buy; no governance/legal flags), indicating brokers view these as real but manageable operational/financial risks rather than structural issues

**NPS (news positives): 7** (previous 8)
- Ownership consolidation: Phoenix Mills increased its stake in Island Star Mall Developers from 68.10% to 71.23% (Nov 18), a company-specific corporate action enhancing control and future cash-flow participation; margin filter cleared (+0.85 and +0.70 on related items)
- Further evidence of consolidation: earlier step-up to 68.10% with CPP Investments’ stake reduced to 31.90% (Oct 28), reinforcing the control theme (company-specific, not sector-generic)
- Q2 performance-led rally: consolidated net sales Rs 11.53 bn vs Rs 11.15 bn YoY and net profit Rs 3.26 bn vs Rs 3.04 bn YoY, with shares up 4.1% to Rs 2,038.30 and consensus Buy/median PT Rs 2,150 (Nov 2); strong positive margins (+0.85 to +0.95)
- Broker coverage resumed by Antique with Hold and PT Rs 2,273 (Nov 19) citing 21% revenue CAGR FY26–FY29 to Rs 79.2 bn and adj. profit CAGR 30% to Rs 27.6 bn, plus deleveraging to 0.11x net debt/equity; supportive but not thesis-changing
- Deduplication applied: multiple near-identical articles on the Q2 results and stake changes treated as one underlying event each; strongest single positive judged as the ownership consolidation plus clean quarterly momentum

**NNS (news negatives): 10** (previous 5)
- No articles within the window report enforcement actions (CBI/IT/SEBI/ED), fraud/accounting issues, defaults, or bankruptcies — auto-cap triggers not met
- Coverage is predominantly positive or neutral: items with negative tone are minimal and relate to none of the standard company-specific negative signals (no customer disputes, missed guidance, executive exits, or regulatory penalties)
- Neutral items on Sep-quarter results simply state figures (Rs 11.53 bn sales, Rs 3.26 bn profit) without negative framing; the results-related pieces skew positive with a share-price uptick
- Stake increases (to 68.10% and then 71.23% in ISMDPL) are constructive developments, not risk events; no adverse implications cited
- Deduplication confirms repeated stories are reprints of the same positive/neutral developments, with no independent negative incident emerging

## 6. Broker reports (S3 `aiBrokerReport_output/PHOENIXLTD/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**Nuvama Institutional Equities, 2026-10-31** (Q2FY27): Buy; TP 2517 (previous 2495); CMP 1943  [`Main_PHOENIXLTD_Q2FY27_40bb25deef1e057418c4f9b0.json`]

Thesis: The BUY stance is anchored on a strong consumption recovery at Phoenix Mills’ malls, with retail consumption momentum and improving trading densities underpinning rental growth. Management highlights that consumption expanded materially in the quarter and retail rentals rose materially year-on-year, while occupancy in the new ~2.9msf office assets rose to 77%, supporting near-term revenue mix improvements. A large re-leasing opportunity (about 50% of the overall retail space coming up for re‑lease over FY27–29E) provides scope to reset rents and tenant mix, which underwrites NAV expansion. The call is therefore a bet on continued execution of re‑leasing, asset repositioning and pre‑leasing of under‑construction assets to convert consumption momentum into durable cash flows and NAV accretion.

Catalysts: Execution and operationalisation of under‑construction/planned assets and entry into new cities (pre‑leasing and launches).; Re‑leasing of retail leases coming up for expiry over FY27–29E, allowing higher re‑leasing spreads and improved rental income.; Asset repositioning and trading density gains in legacy malls driving higher rental yields and tenant productivity.; Improvement in office occupancy and monetisation of the ~2.9msf office portfolio as it becomes rent generating.; Progress on hospitality projects (e.g., Grand Hyatt Bengaluru) and residential project launches that unlock cash flows.

Risks: Aggressive capex plans: PML intends to significantly expand its retail and commercial asset portfolio which is likely to lead to elevated levels of debt going ahead.; Slowdown in economic growth: The consumption trajectory in retail assets and occupancy in office and hotel assets are intrinsically linked to economic growth; a slowdown can adversely impact performance.; Execution and leasing risk: The investment case depends on re‑leasing expiries and pre‑leasing under‑construction assets; delays or weaker leasing would pressure revenue and cash flow.

**Motilal Oswal, 2026-11-01** (Q2FY27): Buy; TP 2280 (previous None); CMP 1957  [`Main_PHOENIXLTD_Q2FY27_b8545f05ca25b2a3aa7e732c.json`]

Thesis: The call is built on a multi-segment recovery where retail scale-up and asset optimization drive earnings and NAV upside: Motilal Oswal values Phoenix Mills at a SoTP-based TP of INR2,280 versus a CMP of INR1,957 and expects retail rental income and margins to lead the improvement. The analysts forecast retail rental/EBITDA expansion that supports revenue of INR59b and an EBITDA of INR36b in the outer years and see retail EBITDA reaching ~INR29b by FY28E, underpinned by new asset additions and trading-occupancy gains. The investment thesis is therefore a play on mall ramp-ups, office leasing momentum and hospitality expansion — the stock is being re-rated on execution of those openings and renewals rather than on a purely cyclical consumption bounce.

Catalysts: Ramp-up and monetisation of new retail assets and expansions (e.g., Phoenix Palladium, Bengaluru expansions).; Improving trading occupancy and tenant premiumization initiatives across mature malls.; Office leasing traction and commencement of new office GLA to drive higher office rental income.; Renewals and rental escalations across a large quantum of GLA due over FY27-30.; Hospitality portfolio expansion to increase keys and RevPAR momentum at St. Regis and Courtyard properties.; Positive revisions to revenue/EBITDA estimates from asset additions and better-than-expected consumption traction.

Risks: Delays in project approvals and launches (the Kolkata residential project has faced longer approval timelines).; Launch and ramp-up execution risk — new mall and office asset commencements must materialize on schedule to support revenue recognition.; Leasing and tenant-fitout disruption (ongoing renovation/fit-out across ~5% of leasing area impacted consumption growth).; Concentration risk in consumption mix (Fashion & Accessories contributed a large share of consumption and F&B contributes meaningful share), making results sensitive to category-specific demand shifts.; Renewal risk — a large portion of GLA is due for renewals over FY27-30 and weak renewals would limit rental growth.; Valuation sensitivity to cap rates and multiples used in the SoTP (assumptions such as cap rates and EV/EBITDA multiples underpin the TP).; Hospitality performance volatility — occupancy/ARR swings at flagship hotels could compress margins versus assumptions.; Land- and working-capital related cash outflows (noted land payments and acquisitions) that could strain near-term cash flow if sales/collections slip.

Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 2200

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/PHOENIXLTD/Q2FY27/PPT_PHOENIXLTD_Q2FY27_460f12c5afe9b5ae5a7e2d15.json` (76 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=2795d5cc-0dfa-4ea9-b9f9-fcf49d7f7d67.pdf). Check the deck type on the cover before citing it as results.
- p3 [operating_metrics]: A Diversified Real Estate Platform's retail target (>18 msft GLA by 2030) is already majority-operational (~11 msft), while the office (~9 msft target, ~5 msft operational) and residential (~7 msft target, ~2.8 msft launched) footprints show roughly half or less completed, implying retail will remain the near-term cash engine to fund the development pipeline. Hospitality is the smallest live contributor today — a ~2,188-key target by 2030 with only 2 hotels / ~588 keys operational — so hotel scale is largely prospective and will materially shift operating metrics only if execution accelerates.
  - table 'RETAIL' (msft): Headline | Note :: >18 msft | GLA by 2030; Operational: ~11 msft | ; Operational across: 12 malls | 8 Cities | 
  - table 'OFFICES' (msft): Headline | Note :: ~9 msft | GLA by 2030; Operational: ~5 msft | ; Grade-A, campus-integrated offices operational across Mumbai, Pune, Bengaluru, Chennai | 
- p4 [financial_data]: PML Group delivered a 26% EBITDA CAGR over 20 years, compounding consolidated EBITDA from Rs. 26 Cr in FY06 to Rs. 2,637 Cr in FY26 and demonstrating material scale expansion. The growth profile is nonlinear — EBITDA progressed to Rs. 263 in FY13 and Rs. 778 in FY18 before reaching Rs. 2,637 in FY26 — indicating accelerating value creation in the latter years and consistent compounding through cycles. That multi-decade acceleration signals persistent operating leverage and structural EBITDA generation capability within the PML Group.
- p5 [operating_metrics]: India's retail market projections show consumption growth materially outpacing rental in absolute terms: consumption is presented rising from Rs. 2,570 Cr in FY13 to Rs. 16,587 Cr in FY26 (CAGR 15%) while retail rental increases from Rs. 420 Cr to Rs. 2,157 Cr (CAGR 13%), indicating demand expansion is driving sales faster than leasing income. That divergence implies the developer/operator's upside depends on converting stronger consumer spending into higher occupancy, rental rates or retail mix improvements rather than relying on rental growth alone. Given the visible gap in scale between sal
- p6 [financial_data]: Annuity businesses delivered outsized profitability gains versus top-line growth — revenue rose 16% to Rs. 1,055 cr while PAT climbed 31% to Rs. 391 cr, indicating meaningful margin expansion and operating leverage as EBITDA increased 21% to Rs. 669 cr. At the consolidated group level the growth profile is more muted on revenue (Rs. 1,153 cr, +3%) but with stronger profit progression (EBITDA Rs. 710 cr, +7%; PAT Rs. 424 cr, +11%), suggesting group-wide margin improvement or other non-revenue drivers supporting the bottom line. The divergence between stronger PAT growth and modest revenue growt
  - table 'Annuity Businesses (Retail, Offices, Hotel and Asset Management)' (Rs. cr): Revenue | EBITDA | PAT :: Rs. 1,055 cr
↑ 16% vs Q2 FY26 | Rs. 669 cr
↑ 21% vs Q2 FY26 | Rs. 391 cr
↑ 31% vs Q2 FY26
  - table 'Consolidated Group Performance' (Rs. cr): Revenue | EBITDA | PAT :: Rs. 1,153 cr
↑ 3% vs Q2 FY26 | Rs. 710 cr
↑ 7% vs Q2 FY26 | Rs. 424 cr
↑ 11% vs Q2 FY26
- p7 [financial_data]: Annuity Businesses' PAT expanded 31% while revenue rose 16% in H1 FY27, indicating significant margin expansion and operating leverage within the annuity portfolio. EBITDA growth of 20% lagged PAT expansion but outpaced revenue growth, suggesting improvements at the operating level were complemented by additional non-operating or below-EBITDA items that boosted the bottom line. By contrast, the Consolidated Group delivered more modest growth (Revenue +8%, EBITDA +10%, PAT +16%), underlining that annuity assets are a stronger growth and margin driver relative to the broader group's mix in H1 FY
  - table 'Annuity Businesses (Retail, Offices, Hotel and Asset Management)' (Rs. cr): Revenue | EBITDA | PAT :: Rs. 2,089 cr
↑ 16% vs H1 FY26 | Rs. 1,318 cr
↑ 20% vs H1 FY26 | Rs. 793 cr
↑ 31% vs H1 FY26
  - table 'Consolidated Group Performance' (Rs. cr): Revenue | EBITDA | PAT :: Rs. 2,228 cr
↑ 8% vs H1 FY26 | Rs. 1,352 cr
↑ 10% vs H1 FY26 | Rs. 818 cr
↑ 16% vs H1 FY26
- p8 [financial_data]: PML's Rs. 1,215 cr operating free cash flow in H1 FY27 combined with Rs. 2,638 cr of liquidity sits against Rs. 6,117 cr of gross debt, resulting in a net debt position of Rs. 3,479 cr as of 30-Sep-26, highlighting the balance between cash generation and leverage. Liquidity increased by Rs. 634 cr vs March 2026 while gross debt rose by Rs. 953 cr and net debt rose by Rs. 319 cr, suggesting management has taken on additional debt while preserving cash buffers—consistent with financing growth or transactions rather than erosion of liquidity. With a cost of debt of 7.66% (spread of 241 bps) and n
  - table 'Key liquidity and debt metrics' (Rs. cr): Metric | Value | Change / Note :: Operating Free Cash Flow (H1 FY27)¹ | Rs. 1,215 cr | ↑ 22% YoY; Liquidity (as of 30-Sep-26)²,³ | Rs. 2,638 cr | ↑ Rs. 634 cr vs March 2026; Gross Debt (as of 30-Sep-26)³ | Rs. 6,117 cr | ↑ Rs. 953 cr vs March 2026; Net Debt (as of 30-Sep-26)³ | Rs. 3,479 cr | ↑ Rs. 319 cr vs March 2026; Cost of Debt | 7.66% (spread of 241 bps over Repo) | ; Net Debt/EBITDA⁴ | 1.2x as of Sep-26 vs. 1.2x as of Mar-26 | 
- p9 [strategic_overview]: The portfolio's growth levers combine rental uplift, lease expiries enabling repricing, densification and full ISMDPL ownership (4.4 msft retail, 2.2 msft office), which together point to both near-term cash-flow uplift and long-run development optionality. Lease expiries plus the addition of luxury and flagship brands should drive rental reversion while densification and new retail destinations (Kolkata, Surat, Thane, Chandigarh, Coimbatore) and office ramp-ups convert leased space into occupied, rent-paying premises, supporting occupancy and stabilizing cash flows. Finally, 100% ownership of
  - table 'Embedded Growth in Operating Retail Portfolio' (): Bullets :: Rental uplift on existing malls through strategic repositioning.; Contractual lease expiries unlock repricing spreads across the portfolio.; Addition of Luxury & Flagship Brands to drive further growth.
  - table 'Densification & Portfolio Expansion' (): Bullets :: Densification of existing destinations and creation of integrated mixed-use campuses in Mumbai and Bengaluru.; Development of New Retail Destinations Kolkata, Surat, Thane, Chandigarh and Coimbatore.; Office Portfolio Ramp-Up: Conversion of leased space into occupied, rent-paying premises.
- p11 [financial_data]: Retail's consumption growth outpaced rental income and asset EBITDA in Q2 FY27, with consumption up 25% YoY to Rs. 4,685 cr while rental income and asset EBITDA rose 15% (Rs. 605 cr) and 18% (Rs. 639 cr) respectively, indicating demand-driven topline strength that is also supporting operating income. The H1 FY27 pattern is consistent: consumption rose 28% to Rs. 9,415 cr versus rental income up 16% (Rs. 1,200 cr) and asset EBITDA up 17% (Rs. 1,264 cr), suggesting the bulk of growth is consumption-led with recurring rental and EBITDA gains trailing slightly. The modest gap between consumption a
  - table 'Retail: Q2 FY27 and H1 FY27 key metrics' (Rs. cr): Metric | Period | Value | Change :: Consumption | Q2 FY27 | Rs. 4,685 cr | ↑ 25% vs Q2 FY26; Retail Rental Income | Q2 FY27 | Rs. 605 cr | ↑ 15% vs Q2 FY26; Retail Asset EBITDA | Q2 FY27 | Rs. 639 cr | ↑ 18% vs Q2 FY26; Consumption | H1 FY27 | Rs. 9,415 cr | ↑ 28% vs H1 FY26; Retail Rental Income | H1 FY27 | Rs. 1,200 cr | ↑ 16% vs H1 FY26; Retail Asset EBITDA | H1 FY27 | Rs. 1,264 cr | ↑ 17% vs H1 FY26
- p12 [operating_metrics]: Phoenix Mills delivered Rs. 4,685 Cr of retail consumption in Q2 FY27, up 25% YoY, with the growth concentrated in its largest assets — Phoenix Mall of Asia (Rs. 777 Cr, +68% YoY) and Phoenix Palladium (Rs. 682 Cr, +17% YoY) — implying the YoY beat was driven more by a few high-performing malls than broad uniform increases in absolute contribution. While several core metros (PMC Bangalore, Pune, Chennai, Millennium, Mumbai) each contributed mid-single-to-low-hundreds of crores and posted healthy double-digit growth, smaller assets (PU Lucknow Rs. 69 Cr; PU Bareilly Rs. 63 Cr) remain immaterial
  - table 'Growth over Q2 FY26 (by mall)' (%): Mall | Growth over Q2 FY26 :: Phoenix Palladium | 17%; Phoenix Mall of Asia | 68%; PMC Bangalore | 19%; Phoenix Avenue of Stars, Pune | 21%; PMC & Palladium Chennai | 16%; Phoenix Mall of the Millennium | 22%; PMC Mumbai | 18%; Phoenix Palassio | 19%
- p13 [financial_data]: Phoenix's H1 FY27 retail portfolio delivered Rs. 9,415 Cr in consumption, a 28% YoY increase, but mall-level growth was uneven—ranging from +9% (PU Bareilly) to +81% (Phoenix Mall of Asia)—highlighting concentration of upside in a few assets. The two largest individual consumption contributors, Phoenix Mall of Asia (Rs.1,501 Cr, +81%) and Phoenix Palladium (Rs.1,393 Cr, +21%), suggest flagship locations are driving most of the portfolio's volume and therefore near-term cash flow improvement. Smaller assets (PU Lucknow Rs.136 Cr, PU Bareilly Rs.134 Cr) remain low-base contributors, so sustainin
- p14 [operating_metrics]: Q2 FY27 consumption mix shows Fashion & Accessories dominates spend (51% contribution and 61% trading area mix) while delivering a healthy 22% YoY growth, implying it remains the primary lever for portfolio revenue. Electronics and Jewellery, by contrast, generate disproportionately high YoY consumption growth (39% and 28% respectively) from very small trading area footprints (3% and 2%), indicating higher spend-per-area or improving productivity in those formats. FEC & Multiplex occupies a large share of trading area (15%) but contributes only 5% of consumption with modest 16% growth, suggest
  - table 'Consumption Contribution by Category' (%): Category | Consumption Contribution | Trading Area Mix | YoY Consumption Growth :: Fashion & Accessories | 51% | 61% | 22%; Jewellery | 15% | 2% | 28%; Electronics | 13% | 3% | 39%; Food & Beverages | 9% | 11% | 21%; Others | 5% | 4% | 34%; FEC & Multiplex | 5% | 15% | 16%; Gourmet & Hypermarket | 2% | 4% | 14%
  - table 'Overall Growth' (): Metric | Value :: Growth | 25%
- p15 [operating_metrics]: Phoenix Avenue of Stars, Pune delivered double-digit top-line and density gains — Q2 FY27 consumption rose 21% YoY to Rs. 509 cr while trading density increased 12%, which together translated into a 16% YoY rise in rental income, indicating the repositioning is converting footfall and spend into higher rent. Over H1 FY27 the effect is even clearer: consumption is up 25% to Rs. 1,045 cr and trading density is up 19%, yet rental income grew 14%, suggesting lease income is following spending growth but with some timing or contractual lag versus immediate consumption uplift. The slide-level mercha
  - table 'Phoenix Avenue of Stars, Pune – Performance (Q2 FY27)' (): Q2 FY27 | Value | YoY Growth :: Consumption | Rs. 509 cr | ↑ 21%; Trading Density | Rs. 2,328 pspm | ↑ 12%; Rental Income | Rs. 60 cr | ↑ 16%
  - table 'Phoenix Avenue of Stars, Pune – Performance (H1 FY27)' (): H1 FY27 | Value | YoY Growth :: Consumption | Rs. 1,045 cr | ↑ 25%; Trading Density | Rs. 2,397 pspm | ↑ 19%; Rental Income | Rs. 120 cr | ↑ 14%
- p16 [financial_data]: Phoenix MarketCity Bangalore saw consumption rise to Rs. 542 cr in Q2 FY27 (+19% YoY) while rental income increased 25% to Rs. 61 cr, indicating that higher shopper spending is being converted into stronger leasing cash flows. Trading density growth in Q2 was modest at 2% (Rs. 2,894 pspm) compared with an 8% rise in H1 (Rs. 2,978 pspm), implying that quarter-on-quarter sales gains were driven more by overall consumption/footfall or mix than by per-sqm productivity alone. Across H1 FY27 the pairing of Rs. 1,083 cr consumption (+20%) with Rs. 117 cr rental income (+21%), together with new brand 
  - table 'NEW BRANDS' (): Brand :: UNIQLO; AZORTE; NEXT; NYKAA; TIRA; LEVI'S; BUGATTI; FOOT LOCKER
  - table 'F&B BRANDS' (): Brand :: POPEYES; PAUL
- p17 [strategic_overview]: Phoenix Citadel, Indore's relaunch as "Phoenix Pride of India, Indore" signals a strategic repositioning toward a premium, experience-led mall format and implies management is targeting higher footfall and improved leasing economics from the asset. The prominent use of large-scale launch events and spectacle in the imagery suggests a focus on customer acquisition and brand premiumization that, if sustained, should support stronger rental reversion and occupancy stability versus a conventional mall. Monitor subsequent updates to occupancy, average rent and shopper spend as the primary indicator
- p18 [strategic_overview]: Phoenix's Diwali activations across marquee assets — Phoenix Palassio (Lucknow), Phoenix Pride of India, and Phoenix Palladium — use large-scale spectacles (drone show, fireworks, themed décor) to concentrate experiential marketing and likely lift short-term footfall and ancillary spend. The combination of regional (Palassio) and destination (Palladium, Pride of India) events suggests the company is leveraging both local engagement and portfolio-wide brand halo to support leasing appeal and consumer retention. The slide provides vivid event evidence but no visitation or revenue metrics, so inv
- p19 [operating_metrics]: The Offices portfolio doubled its leasable area and shows clear supply-led growth: leasable area rose from 2.0 msft in Mar-24 to 4.8 msft in Sep-26 while reported occupancy improved from 70% to 79%, indicating the 2025 completions increased scale without collapsing overall occupancy. New assets completed in 2025 (Millennium Towers 1.47 msft — 78% leased; One National Park 0.60 msft — 64% leased; Phoenix Asia Towers 0.81 msft — 84% leased) account for the bulk of the ~2.8 msft area addition, and their combined 77% occupancy trails Established Assets at 83%, signalling a typical leasing ramp. Th
  - table 'Leasable area & occupancy growth' (msft): Period | Leasable area | Occupancy :: Mar-24 | 2.0 | 70% Occupancy Mar-24; Mar-25 | 3.3 | ; Sep-26 | 4.8 | 79% Occupancy Sep-26
  - table 'Leased occupancy (September 2026) — Assets' (msft): Asset (Completion) | Area | Leased :: Millennium Towers, Pune (Completed Dec-25) | 1.47 msft | 78% leased; One National Park, Chennai (Completed Aug-25) | 0.60 msft | 64% leased; Phoenix Asia Towers, Bengaluru (Completed Jan-25) | 0.81 msft | 84% leased
- p20 [financial_data]: The Offices portfolio generated Rs. 89 cr of Q2 FY27 income and Rs. 56 cr of Q2 FY27 EBITDA, with income up 64% and EBITDA up 61% versus Q2 FY26, implying a strong occupancy-driven pickup delivering meaningful operating leverage. Year-to-date, H1 FY27 income of Rs. 163 cr (+55% vs H1 FY26) and H1 EBITDA of Rs. 98 cr (+47% vs H1 FY26) show the ramp is sustained, while the higher Q2 growth rates versus H1 indicate acceleration into the quarter rather than a one-off. Together these patterns point to occupancy gains across the offices portfolio (Mumbai, Pune, Chennai, Bengaluru) translating into b
  - table 'Offices: Income & EBITDA' (Rs. cr): Period/Metric | Amount | Change :: Q2 FY27 Income | Rs. 89 cr | ↑ 64% vs Q2 FY26; Q2 FY27 EBITDA | Rs. 56 cr | ↑ 61% vs Q2 FY26; H1 FY27 Income | Rs. 163 cr | ↑ 55% vs H1 FY26; H1 FY27 EBITDA | Rs. 98 cr | ↑ 47% vs H1 FY26
- p21 [financial_data]: Hotels segment delivered Q2 FY27 income of Rs. 137 cr alongside EBITDA of Rs. 56 cr, with revenue growth (↑13% YoY) roughly matched by EBITDA growth (↑12% YoY), implying modest operating leverage in the quarter. On an H1 basis, income of Rs. 282 cr (↑15% YoY) and EBITDA of Rs. 118 cr (↑16% YoY) show EBITDA growth slightly outpacing revenue, consistent with compression-easing and incremental margin expansion across the half. Occupancy is uneven across properties — The St. Regis at 82% vs CYMA at 76% for H1 FY27 — signalling a stronger recovery at premium assets that could drive pricing and mark
  - table 'Q2 FY27' (Rs. cr): Metric | Value | Change vs prior period :: Income | Rs. 137 cr | ↑ 13% vs Q2 FY26; EBITDA | Rs. 56 cr | ↑ 12% vs Q2 FY26
  - table 'H1 FY27' (Rs. cr): Metric | Value | Change vs prior period :: Income | Rs. 282 cr | ↑ 15% vs H1 FY26; EBITDA | Rs. 118 cr | ↑ 16% vs H1 FY26
- p22 [operating_metrics]: The St. Regis, Mumbai's recovery is clearly rate-led: ARR rose 20% YoY in Q2 while RevPAR increased 13%, implying that higher room rates outpaced realized per-available-room gains and contributed meaningfully to revenue. Occupancy remained strong at 80% in Q2 and 82% in H1, so the ARR/RevPAR gap points to successful yield management rather than a demand shortfall. Revenue mix is balanced between Rooms (~46%) and F&B (~50% in Q2, 51% in H1), supporting a larger absolute top-line (Rs. 128 crore in Q2; Rs. 261 crore in H1) that underpins margins. That top-line mix and rate gains translated into h
- p23 [operating_metrics]: Courtyard by Marriott, Agra's RevPAR growth materially outpaced ARR gains (35% vs 13% in Q2), indicating per-room revenue improvement driven by stronger occupancy and/or mix rather than rate alone. Occupancy rose to 72% in Q2 (up 12 pps) and 76% in H1 (up 10 pps), supporting revenue growth (Q2: Rs. 10 crores; H1: Rs. 21 crores) where rooms contribute the majority share but F&B remains a significant ~40% of mix. However, EBITDA performance lagged the top-line: Q2 margin was 3% (~Rs. 0.2 cr) and H1 margin 7% (~Rs. 1.5 cr) with EBITDA down 37% and 24% versus prior periods, implying cost pressures
- p24 [financial_data]: Residential Business's cash collection profile is tightly coupled with sales: Q2 FY27 collections (Rs. 85 cr) roughly matched/exceeded Q2 gross sales (Rs. 84 cr), indicating strong quarter-level cash conversion, while H1 collections (Rs. 136 cr) lag H1 gross sales (Rs. 147 cr), showing some front-loaded or timing differences across the half. Average sales price of ~37,300 psf combined with relatively low H1 revenue recognition (Rs. 62 cr versus Rs. 147 cr gross sales) implies a sizeable portion of activity is booked as sales/advances rather than recognized revenue, preserving cash but deferrin
  - table 'Key residential metrics' (): Metric | Value | Period :: Gross Sales | Rs. 84 cr | Q2 FY27; Collections | Rs. 85 cr | Q2 FY27; Average Sales Price (Rs.) | ~37,300 psf | H1 FY27; Gross Sales | Rs. 147 cr | H1 FY27; Collections | Rs. 136 cr | H1 FY27; Revenue recognized | Rs. 62 cr | H1 FY27
- ... 49 more slides not shown (budget 18 KB); read `stocks/PHOENIXLTD/ppt/Q2FY27/PPT_PHOENIXLTD_Q2FY27_460f12c5afe9b5ae5a7e2d15.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-19 [Analyst Coverage & Future Growth Outlook; +0.75/-0.0]: Antique Stock Broking has resumed coverage of Phoenix Mills with a 'Hold' rating and a price target of 2,273 rupees. While current valuations are believed to largely factor in the Phase I expansion, the brokerage highlights strong future growth prospects. Operating cash flows are expected to fund expansion, leading to a projected decline in net debt/equity to 0.11 times by FY29. Key longer-term gr
- 2026-11-18 [Increased Shareholding in Island Star Mall Developers; +0.8/-0.1]: Phoenix Mills Ltd. has increased its ownership stake in Island Star Mall Developers. The company's shareholding in Island Star Mall Developers has risen from 68.10% to 71.23%. This indicates a consolidation of ownership and potentially greater control or confidence in the subsidiary's future prospects.
- 2026-11-02 [Strong Q2 Financial Performance & Stock Rally; +0.9/-0.05]: Phoenix Mills Ltd reported robust financial results for Q2, with consolidated net sales increasing to 11.53 billion rupees from 11.15 billion rupees year-over-year, and net profit rising to 3.26 billion rupees from 3.04 billion rupees. This positive performance propelled the company's shares to a three-month high of 2,038.30 rupees, marking a 4.1% increase. The stock has also seen a 7.9% year-to-d
- 2026-10-30 [September Quarter Financial Performance; +0.0/-0.0]: Phoenix Mills Ltd announced its consolidated financial results for the September quarter, reporting net sales of 11.53 billion rupees and a net profit of 3.26 billion rupees.
- 2026-10-30 [September Quarter Financial Results; +0.0/-0.0]: Phoenix Mills Ltd announced its consolidated financial performance for the September quarter. The company reported consolidated net sales of 11.53 billion rupees and a consolidated net profit of 3.26 billion rupees for the period.
- 2026-10-28 [Increased Shareholding in ISMDPL; +0.7/-0.0]: Phoenix Mills Ltd. has increased its shareholding in ISMDPL to 68.10%. Concurrently, CPP Investments' stake in ISMDPL has decreased to 31.90%. This indicates Phoenix Mills has taken a larger controlling interest in ISMDPL.

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-14 (SCTR_0010, Manu)**

The Phoenix Mills Limited presents a strong operational growth story with an overall Qualitative Signal score of 7.3/10, driven by robust execution, high retail consumption growth (+32% YoY in Q1 FY27), and a bullish consensus price target of ₹2,200 (+15% upside). Key growth levers include an aggressive pipeline scaling its retail portfolio to 18 msf by 2030, high-performing upcoming assets (~90% leased at Phoenix Grand Victoria), and expected 20–30% rental uplifts on upcoming lease renewals. However high capex intensity leading to negative projected FY27E free cash flows (-₹5.2 billion) as reported by the MOSL

**2026-09-04 (SCTR_0010, manu)**

test for scid

**2026-09-04 (None, manu)**

test comment

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

