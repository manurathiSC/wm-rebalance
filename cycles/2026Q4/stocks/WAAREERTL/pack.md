# WAAREERTL: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Waaree Renewable Technologies Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/WAAREERTL/`.

- **infra** (SCTR_0005): universe; sub-sector **epc** (from universe.csv)
- **ai_dc** (SCNM_0027): universe; sub-sector **renewable_power_for_dc** (from universe.csv)
- **infra candidate status: blocked.** BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)
- **ai_dc candidate status: blocked.** BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 8,291 cr; rank (trading universe) 669; GICS Construction & Engineering; last results 2026-10-19.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 161 cr | 20 cr | 12.3 | 9 cr | 0.83 | 33.0 | 1.40 | 43 cr | 36 cr |
| 2023 | 351 cr | 81 cr | 23.0 | 55 cr | 5.29 | 96.4 | 0.46 | 65 cr | -21 cr |
| 2024 | 876 cr | 202 cr | 23.0 | 148 cr | 14.22 | 93.3 | 0.18 | 127 cr | 116 cr |
| 2025 | 1,598 cr | 301 cr | 18.8 | 229 cr | 22.24 | 66.6 | 0.06 | 303 cr | 201 cr |
| 2026 | 3,331 cr | 632 cr | 19.0 | 479 cr | 45.86 | 68.9 | 0.16 | 287 cr | 164 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 466 cr; 1y / 3y TTM NI CAGR 33.048 / 91.046; quality comment: valid data
- Net cash Rs 243 cr at 31-Mar-26 (total debt 146 - cash 388, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 417 cr at 30-Sep-26; gross debt FY21 117, FY22 42, FY23 39, FY24 41, FY25 27, FY26 146. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 8.87; P/E 17.8 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close 794.35; change 1m / 3m / 6m / 1y 14.4% / -8.0% / -18.7% / -25.2%; distance from 52-week high -33.9%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 74.30% (-0.02 pp), MF 0.07% (-0.00 pp), FII 2.02% (0.05 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality 82.5257, STG 79.2332, LTG 98.8113, value 40.0293, RS 1y 12.6562, momentum 26.7062; bottom-quintile: rs1yr [cutoff: 0.7344, got: 0.6265], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 0.0705], sdp_gt100 [cutoff: 0.2, got: nan],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 0.0705], sdp_gt100 [cutoff: 0.2, got: nan],  mf_shareholding_smlcap [cutoff: 0.5, got: 0.0705], sdp_smlcap [cutoff: 0.2, got: nan],   sdp [cutoff: 0.2, got: nan],  fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  rs1yr_score [cutoff: 0.7344, got: 0.6265], .
Liquidity: avg Rs 13.0128 cr/day; % days 98.3051; one-mil % 0.7685; max 1.91.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/WAAREERTL/quarterly.csv` <- https://www.screener.in/company/WAAREERTL/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 2 of 8** Jun 2026: screener 119 vs workbook 115.9; Sep 2026: screener 81 vs workbook 73.89

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 524.0 | 250.0 | 72.0 | 14.0 | 3.0 | 69.0 | 54.0 | 5.14 |
| Dec 2024 | 360.0 | 11.0 | 72.0 | 20.0 | 4.0 | 71.0 | 53.0 | 5.13 |
| Mar 2025 | 477.0 | 74.0 | 126.0 | 27.0 | 1.0 | 121.0 | 94.0 | 9.0 |
| Jun 2025 | 603.0 | 155.0 | 118.0 | 19.0 | 5.0 | 117.0 | 86.0 | 8.29 |
| Sep 2025 | 775.0 | 48.0 | 158.0 | 20.0 | 4.0 | 157.0 | 116.0 | 11.16 |
| Dec 2025 | 851.0 | 136.0 | 159.0 | 19.0 | 5.0 | 158.0 | 120.0 | 11.52 |
| Mar 2026 | 1102.0 | 131.0 | 207.0 | 19.0 | 6.0 | 208.0 | 156.0 | 14.93 |
| Jun 2026 | 924.0 | 53.0 | 173.0 | 19.0 | 5.0 | 163.0 | 119.0 | 11.11 |
| Sep 2026 | 1058.0 | 37.0 | 160.0 | 15.0 | 9.0 | 105.0 | 81.0 | 7.08 |

## 3. Return since the last rebalance

- infra: -7.2% (2026-09-16 -> 2026-12-03); vs benchmark -13.9 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -8.2% (2026-09-17 -> 2026-12-03); vs benchmark -14.3 pp  [source: ai_dc_theme\rebalance_2026Q4\data\universe_returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/WAAREERTL/Q2FY27/`)

Call: 2026-10-28; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87228.pdf

**Summary**

Management struck a generally constructive tone, saying profitability improved sharply even as project execution slowed in the quarter. Revenue, EBITDA and profit after tax all rose year on year, with EBITDA margin staying just over 15% in Q2 and nearly 17% in H1 FY2027, reflecting disciplined execution and a focus on responsible growth. The main operational tension was that solar project execution fell to about 456 MW from 922 MW a year earlier, but management said the delay was driven by developer-side land handover and connectivity issues rather than any internal supply or staffing problem. Order intake remained strong, with roughly 1.7 GW added in the quarter and an unexecuted EPC plus BESS order book of about INR 3,300 crores. Management reiterated that solar EPC is the core growth engine, supported by large domestic and international pipelines, while T&D is a complementary opportunity. It also highlighted BESS as a new avenue and said near-term leverage and finance costs are elevated because of the APSPL acquisition, with debt reduction expected over the coming quarters.

**Positives**


**Negatives**

- **Project execution delays at customer end**: The quarter saw a meaningful slowdown in solar EPC execution, with delivered volume falling to about 456 MW versus 922 MW a year earlier and 889 MW in the prior quarter. The weakness was driven mainly by developer-side delays in land handover and connectivity readiness, which prevented some previously booked projects from starting on time. Management characterized the issue as project-specific rather than a structural demand problem, but it still delayed revenue conversion and created short-term softness in performance.
- **Acquisition-related cost inflation and higher financing burden**: Costs rose materially following the APSPL acquisition, with depreciation increasing because of the acquired asset base and finance costs rising due to debt funding used for the deal. The acquisition also contributed to higher other expenses and employee benefit costs through consolidation of the acquired business and budgeted operating expenses. Although management expects future earnings from APSPL to offset part of the burden over time, near-term profitability is being pressured by elevated depreciation, interest expense, and integration-related cost absorption.
- **Lower-margin business mix weighing on profitability**: The T&D business carries lower margins than the core solar EPC segment, creating a drag on consolidated profitability even as the company continues to grow. Management indicated that overall margins can still stay above 15% based on the current order book and expected execution, but the mix shift toward T&D introduces ongoing margin pressure. Improvement is expected only gradually as scale, efficiency, and operational synergies begin to flow through, making this a continuing profitability risk in the near term.

**Plans / guidance**

- Management expects renewable energy, battery energy storage systems (BESS), and transmission and distribution (T&D) to remain attractive growth areas, supported by policy tailwinds, rising clean energy demand, and the long-term energy transition, and intends to capture this opportunity through EPC execution and adjacent businesses.
- The company is expanding its T&D capabilities through an additional Azamnagar manufacturing facility with a capacity of 1 lakh metric tons, reinforcing its broader energy-transition platform.
- The government-approved PM Surya Sarovar Yojana targets 5 GW of floating solar with at least 2 hours of co-located energy storage, and the CEA estimates India will need about 208 GWh of battery storage by 2030, supporting future demand for BESS and solar-plus-storage solutions.
- India’s BESS pipeline is expanding rapidly, with projects above 1 MWh totaling about 144 GWh as of May 2026, including 7.5 GWh commissioned, 42 GWh under construction, 39 GWh awarded, and 55 GW at tender stage, and management expects this to create meaningful EPC opportunities.
- The Union Cabinet’s approval of Green Energy Corridor Phase 3, with an outlay of roughly INR1.86 lakh crore, is expected to accelerate intrastate transmission expansion and enable 50 GWh of battery storage by FY2032-33, supporting demand for T&D work.
- Management expects the newly won projects to be executed over the next three to four quarters, with more order bookings anticipated in Q3 and Q4 and converted into revenue during the fiscal year.
- Management expects the secured projects to be executed over the next three to four quarters, with additional Q3 and Q4 order inflows also likely to convert into revenue during the financial year.
- T&D margins were described as lower than EPC margins, but management expects margin improvement in the coming quarter as scale, efficiency, and operational synergies with Waaree Renewables and Associated Power flow through; the T&D margin profile is currently around 9% to 10%.
- Revenue visibility is expected to remain strong, supported by an order book and order pipeline of more than 30-35 GW domestically and internationally, with management expecting these orders and future wins to convert into revenue over the coming quarters.
- The company indicated that the T&D business continues to track within internal budget or guidance, supported by a pipeline of more than INR20,000 crores, and intends to capture as much of that pipeline as possible through competitive bidding.
- Management expects current and prospective orders to translate into revenue in coming quarters, supported by the existing order book and additional awards likely over the next quarter.
- Interest and depreciation are expected to stabilize over time, with management aiming to reduce interest costs as much as possible in coming quarters as acquisition financing is optimized.
- The T&D business has an order book of about INR2,200 crores as of Q2 and is expected to start contributing to revenue in coming quarters, with a broader pipeline of around INR20,000 crores.
- Solar EPC is expected to remain the larger revenue contributor for the year, supported by an order book of about INR3,300 crores that should convert into revenue over the next two quarters, while the company also expects the same unexecuted order book to be executed over the next 3 to 4 quarters.
- Management expects consolidated EBITDA margins to remain above 15% based on the current order mix and the higher-margin solar EPC business.
- Solar EPC will remain the company’s key growth driver, while T&D acts as a complementary business, and the business is actively expanding its EPC scope into BESS and other adjacent verticals.
- The company is expanding its solar EPC focus into BESS and other EPC verticals, supported by a domestic pipeline of about 25 GW and an international pipeline of about 9 GW.
- The company is targeting opportunities from an approximately INR20,000 crore transmission infrastructure bid pipeline and intends to capture as much business as possible.
- Around 1.3 GW of orders were executed in H1, and management expects execution to ramp up in the coming quarters as the order book and newly won orders begin contributing to solar EPC and T&D.
- Management expects APSPL to make a meaningful earnings contribution going forward, helping absorb the loan and integration-related costs from the debt-funded acquisition over time.

**Delivered this quarter (executed actions)**

- The company submitted the earnings conference call transcript for the Q2 and H1 FY2027 results to the stock exchanges, formally filed it for record, and confirmed it would be hosted on its website.
- Q2 FY2027 revenue from operations reached INR1,057.84 crores, up 36.53% year over year, with EBITDA of INR159.98 crores, EBITDA margin of 15.12%, and PAT of INR81.48 crores.
- H1 FY2027 revenue from operations was INR1,982.09 crores, up 43.84% versus H1 FY2026, with EBITDA of INR333.46 crores, EBITDA margin of 16.82%, and PAT of INR200.44 crores.
- The company executed 456 MWp of EPC projects in Q2 FY2027, bringing H1 FY2027 solar EPC execution to 1,345 MWp, or about 1.3 GW.
- Order intake remained strong, with 1.7 GWp of new orders added during the quarter, and the company reported around 1.7 GW of customer orders booked during the quarter from both existing and new customers.
- The company ended the quarter with an EPC plus BESS unexecuted order book of about INR3,300 crores, while consolidated revenue has already reached INR1,982 crores versus INR3,300 crores last year and management said the INR5,500 crores order book is expected to convert over the next 3 to 4 quarters.
- The T&D business reported an order book of about INR2,200 crores and an order pipeline of more than INR20,000 crores, with performance said to be in line with internal budget and guidance.
- The company is expanding manufacturing capacity through the new Azamnagar facility, which will add 1 lakh metric tons and support participation in growing transmission and distribution infrastructure requirements.
- The Union Cabinet approved Green Energy Corridor Phase 3 with an outlay of about INR1.86 lakh crore to strengthen intrastate transmission and support evacuation of up to 135 GW of renewable energy plus 50 GWh of battery storage by FY2032-33.
- Management said solar execution fell to around 456 MW in the quarter versus 922 MW a year ago and 889 MW in the prior quarter, with some projects delayed by customer-side issues such as land handover, but the related orders remain in hand and should convert in coming quarters.
- The company said it had executed about 1.3 GW of orders in the first half and reiterated that execution should rise progressively in the coming quarters.
- Repeat customers remain a meaningful source of orders, supported by long-standing relationships, bilateral discussions, quality of execution, and timely project completion.
- The company said it is not facing bank-related constraints and has available non-fund-based limits for new projects and bidding, while EPC working capital needs continue to be supported through bank limits.
- H1 FY2027 cash flow movement was mainly due to operational cash flow activity and bank-financed acquisition funding.
- Depreciation increased mainly because of the APSPL acquisition, while finance cost rose after the acquisition was funded with debt; management said APSPL’s future earnings contribution should help absorb the loan-related costs.
- Other expenses and employee benefit costs rose materially due to the consolidation of both companies, which management said was consistent with budget estimates and accompanied by ongoing cost-optimization efforts.
- Customer discussions are increasingly centered on integrated solutions, with more projects being offered with BESS alongside solar EPC, and the O&M business has started contributing meaningfully through a 1.5 GW portfolio that can generate recurring revenue from completed projects.
- The company said utility-scale EPC demand remains strong, with a growing order pipeline and most of the current business coming from utility-scale projects rather than C&I.
- ... more in `stocks/WAAREERTL/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management said the company made a strong start to FY27, with sharp year-on-year growth in revenue, EBITDA and PAT, supported by disciplined operations and solid project delivery. Execution remained robust at 888.81 MWp in the quarter, while the consolidated unexecuted order book stood at about ₹5,300 crore, giving visibility over the next 12 to 18 months, alongside around ₹925 crore already executed from the current backlog. Management described the order book as healthy across pure solar EPC and BESS, and said the business is actively pursuing a large pipeline of about 27 GW domestically and 10 GW overseas. At the same time, it acknowledged tougher competition and solar overcapacity, and said it will keep bidding only where profitability and risk-reward thresholds are met. A key strategic move was the acquisition of a 55% stake in Associated Power Structures, which management said broadens the platform into transmission and grid evacuation, adds manufacturing support, and creates cross-selling opportunities. Near term, management expects more order inflows during the year, with activity potentially accelerating ahead of regulatory deadlines.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 6.5** (previous 7.0 at 2026-09-07); NA: bos, brs, nps, nns; caps: Excluded from composite (NA — source absent): BOS, BRS, NPS, NNS — qs_weighted averaged over 2 of 6 dimensions; sector label: capital goods / EPC / renewables

**MGS (management narrative): 7** (previous 8)
- Q2 FY27 revenue ₹1,057.84 cr (+36.53% YoY) with EBITDA ₹159.98 cr and Q2 EBITDA margin 15.12%; H1 FY27 revenue ₹1,982.09 cr (+43.84% YoY) with H1 EBITDA margin 16.82% — delivered growth, not just outlook
- Order intake of ~1.7 GWp added during the quarter — concrete, quantified business wins
- Unexecuted EPC+BESS order book of about ₹3,300 cr with management stating conversion over the next 3–4 quarters — clear revenue visibility
- H1 FY27 solar EPC execution of ~1,345 MWp (~1.3 GW) indicates sustained delivery capability
- T&D order book of ~₹2,200 cr and pipeline >₹20,000 cr expands addressable opportunity alongside core solar EPC
- Capacity expansion underway via the new Azamnagar facility (1 lakh MT) to support larger T&D participation and growth adjacencies (BESS)

**RSS (risks from the call): 6** (previous 6)
- Solar EPC execution slowed to ~456 MWp in Q2 vs 922 MWp YoY and 889 MWp QoQ due to developer-side land/connectivity delays, deferring revenue conversion
- Debt-funded APSPL acquisition raised depreciation and finance costs, pressuring near-term profitability and elevating leverage
- Business-mix headwind from lower-margin T&D (currently ~9–10% margin) weighing on consolidated margins despite EPC strength
- Mitigations are articulated but not yet proven: orders ‘in hand’ expected to convert over 3–4 quarters; interest and depreciation to stabilize as acquisition financing is optimized; debt reduction targeted
- No legal, regulatory, or governance issues acknowledged; management notes adequate bank guarantee/performance security limits, framing risks as operational/financial rather than structural

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for WAAREERTL

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for WAAREERTL

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/WAAREERTL/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/WAAREERTL/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / epc): YoY; vs the FY inflow guide. Source: PPT, concall
- **Order book and book-to-bill** (infra / epc): order book / TTM revenue; share from government and from slow-moving projects. Source: PPT
- **Revenue growth vs guidance** (infra / epc): execution vs the FY guide. Source: quarterly_pnl, PPT
- **EBITDA margin vs guidance** (infra / epc): core EPC margin. Source: quarterly_pnl
- **Working capital** (infra / epc): NWC % of revenue; government receivables; arbitration claims. Source: PPT, balance sheet
- **Net debt** (infra / epc): standalone net debt trend. Source: PPT (half-year balance sheet); DB net debt at FY-end (same date)
- **DC / C&I green-power orders** (ai_dc / renewable_power_for_dc): named DC or C&I captive orders (MW). Source: PPT, news

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

