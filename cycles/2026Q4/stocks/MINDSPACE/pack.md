# MINDSPACE: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not on screener); broker (none this quarter); ppt (not on screener)

**Mindspace Business Parks REIT**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/MINDSPACE/`.

- **realty** (SCTR_0010): held, start weight 6.87%; sub-sector **Office REITs** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 273; GICS Office REITs; last results .

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 |  |  |  |  |  |  |  |  |  |
| 2023 |  |  |  |  |  |  |  |  |  |
| 2024 |  |  |  |  |  |  |  |  |  |
| 2025 |  |  |  |  |  |  |  |  |  |
| 2026 |  |  |  |  |  |  |  |  |  |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income ; 1y / 3y TTM NI CAGR  / ; quality comment: none
- Net debt: blank: not in rebal_data_bank (trusts are not covered). Trust: IR numbers: use the IR databook's net debt / LTV with its date.
- P/B ; P/E  vs GICS industry-group (group n/a) median : a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close ; change 1m / 3m / 6m / 1y % / % / % / %; distance from 52-week high %
- Shareholding 2026-11-20 vs 2026-08-31: promoter 65.79% (-1.50 pp), MF 4.06% (-0.53 pp), FII 12.32% (-0.12 pp), pledged 20.60%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG , value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],     . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],  sdp_smlcap [cutoff: 0.2, got: nan],   roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 14.9038 cr/day; % days 94.9153; one-mil % 0.671; max 2.7679.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/MINDSPACE/quarterly.csv` <- https://www.screener.in/company/MINDSPACE/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 649.0 | 2.0 | 468.0 | 72.0 | 3.0 | 242.0 | 135.0 | 2.12 |
| Dec 2024 | 649.0 | 7.0 | 470.0 | 72.0 | 23.0 | 242.0 | 145.0 | 2.29 |
| Mar 2025 | 681.0 | 10.0 | 484.0 | 71.0 | 26.0 | 249.0 | 96.0 | 1.43 |
| Jun 2025 | 740.0 | 18.0 | 550.0 | 74.0 | 27.0 | 259.0 | 167.0 | 2.57 |
| Sep 2025 | 772.0 | 19.0 | 575.0 | 74.0 | -20.0 | 233.0 | 127.0 | 1.91 |
| Dec 2025 | 814.0 | 25.0 | 626.0 | 77.0 | 21.0 | 316.0 | 192.0 | 2.96 |
| Mar 2026 | 890.0 | 31.0 | 683.0 | 77.0 | 25.0 | 364.0 | 209.0 | 3.06 |
| Jun 2026 | 946.0 | 28.0 | 714.0 | 75.0 | 28.0 | 366.0 | 272.0 | 3.96 |
| Sep 2026 | 1006.0 | 30.0 | 768.0 | 76.0 | 27.0 | 351.0 | 479.0 | 7.04 |

## 3. Return since the last rebalance

- realty: -0.0% (2026-09-16 -> 2026-12-03); vs benchmark -16.0 pp; contribution -0.0 pp; peers (4) -4.6%; sub-sector -20.6 pp; stock-specific 4.6 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/MINDSPACE/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not on screener). no call listed in the window; latest listed: Aug 2026

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 9.0 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for MINDSPACE

**RSS (risks from the call): NA** (previous NA)
- no concall score found for MINDSPACE

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for MINDSPACE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for MINDSPACE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Q1 FY27 acquisitions of Commerzone Pallikaranai and One Radial in Chennai added 5.2 million sq ft, making Mindspace one of the city's top two office asset owners (article dated 2026-10-12)
- Post-acquisition scale in Chennai: 6.3 million sq ft leasable area (5.1 million completed, 1.2 million under construction), a material expansion that is company-specific and already consummated
- Secured a 10-year lease with BNP Paribas for ~500,000 sq ft across four floors at One Radial, providing long-term income visibility and evidencing GCC/MNC demand (2026-10-12)
- Exploring up to Rs 8.5 billion in 2–3 year bonds (quarterly coupons) for debt repayment, acquisitions, SPV funding and general purposes; follows Rs 5 billion raised on Aug 27 at 7.6335%, indicating active, supportive capital management (2026-09-29)

**NNS (news negatives): 10** (previous 10)
- No articles within the window report company-specific disputes, missed milestones, defaults, investigations, or executive exits
- No enforcement or fraud cues (CBI/SEBI/ED/IT, accounting irregularities) present in any theme_name or theme_details; no bankruptcy/default mentions
- Debt issuance coverage (2026-09-29) frames funding as strategic and routine (tenor 2–3 years, prior raise at 7.6335%), not distress-related
- All retrieved items are positively skewed (margins ≥ +0.5) and describe specific positives (major acquisitions, a 10-year BNP Paribas lease), with no offsetting negative developments in the same period

## 6. Broker reports (S3 `aiBrokerReport_output/MINDSPACE/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-02 [Issuance of 7-Year Floating-Rate Bonds; +0.7/-0.1]: Mindspace Business Parks REIT plans to raise up to 5 billion rupees (approximately $53.77 million) through the issuance of 7-year floating-rate bonds. The bonds will have a coupon linked to the three-month MIBOR overnight index swap (OIS) rate plus a spread of 160 basis points. The issue has received a AAA (Crisil) rating, indicating high credit quality. The company invited commitment bids for the
- 2026-10-12 [Significant Long-Term Lease Agreement with BNP Paribas; +0.9/-0.0]: Mindspace Business Parks REIT has secured a major 10-year lease agreement with global banking firm BNP Paribas for approximately 500,000 sq ft of office space across four floors at its One Radial commercial complex in Chennai. This significant deal underscores the strong demand for large office spaces from multinational companies, particularly Global Capability Centres (GCCs), and provides stable,
- 2026-10-12 [Strategic Expansion and Market Leadership in Chennai; +0.9/-0.0]: Mindspace Business Parks REIT has significantly strengthened its presence in Chennai, becoming one of the city's top two office asset owners. This was achieved through strategic acquisitions in Q1 FY27, including Commerzone Pallikaranai and One Radial, adding 5.2 million sq ft to its portfolio. The REIT now boasts a total leasable area of 6.3 million sq ft in Chennai, with 5.1 million sq ft comple
- 2026-10-12 [Favorable Chennai Office Market Dynamics; +0.8/-0.0]: The Chennai office market is experiencing robust growth, characterized by strong demand, particularly from GCCs (accounting for 43% of transactions), low vacancy rates (8.1% – the lowest among major Indian markets), and a significant 7% year-on-year increase in average rents. The city recorded 5.9 million sq ft of office transactions in 9M CY2026, with limited availability of quality space further
- 2026-09-29 [Debt Issuance for Funding and Growth; +0.6/-0.1]: Mindspace Business Parks REIT is exploring raising up to Rs 8.5 billion (US$89 million) through short-tenor bonds, with maturities ranging from two to three years and quarterly coupon payments. The capital raised will be utilized for a variety of purposes including debt repayment, acquiring new commercial properties, fulfilling funding requirements at the SPV (Special Purpose Vehicle) level, and f

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

