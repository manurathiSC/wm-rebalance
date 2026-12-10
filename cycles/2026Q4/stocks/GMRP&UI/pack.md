# GMRP&UI: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); qs (target_period Q1FY27 (not Q2FY27)); qs_as_of (as_of 2026-09-07 before results_cutoff); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**GMR Power and Urban Infra Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/GMRP&UI/`.


## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 6,862 cr; rank (trading universe) 719; GICS Construction & Engineering; last results 2026-10-30.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 4,102 cr | 469 cr | 11.4 | -648 cr | -10.73 |  | -4.81 | 1,215 cr | 1,063 cr |
| 2023 | 5,516 cr | 1,592 cr | 28.9 | 1,215 cr | 1.23 |  | -3.13 | 1,230 cr | 1,206 cr |
| 2024 | 4,489 cr | 1,277 cr | 28.4 | -58 cr | -5.86 |  | -4.76 | 1,690 cr | 1,592 cr |
| 2025 | 6,344 cr | 2,992 cr | 47.2 | 1,603 cr | 5.39 |  | 17.48 | 2,833 cr | 2,562 cr |
| 2026 | 7,332 cr | 1,919 cr | 26.2 | 573 cr | -0.61 | 46.0 | 6.09 | 1,260 cr | 1,022 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income -167 cr; 1y / 3y TTM NI CAGR -117.119 / 15.857; quality comment: ttm sum is negative -- cannot calculate pe
- Net debt Rs 7,975 cr at 31-Mar-26 (total debt 11,594 - cash 3,618, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 3,350 cr at 30-Sep-26; gross debt FY21 11,653, FY22 10,413, FY23 8,216, FY24 13,876, FY25 10,259, FY26 11,594. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 3.60; P/E  vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close 87.86; change 1m / 3m / 6m / 1y -4.8% / -2.3% / -19.6% / -26.4%; distance from 52-week high -28.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 46.53% (0.26 pp), MF 0.10% (-0.00 pp), FII 16.35% (0.34 pp), pledged 27.75%
- Street: 1 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 3.4519, STG 14.4791, LTG 61.5077, value 84.4078, RS 1y 10.7401, momentum 18.4698; bottom-quintile: quality [cutoff: 0.98185, got: 0.5465], stg [cutoff: 1.1653, got: 0.7868], rs1yr [cutoff: 0.7344, got: 0.6139], momentum [cutoff: 0.70165, got: 0.6262], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 0.1014], sdp_gt100 [cutoff: 0.2, got: 0.2392],  promoter_pledged [cutoff: 39.4469, got: 59.6306], pledged_shareholding [cutoff: 17.1442, got: 27.7476],    . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 0.1014], sdp_gt100 [cutoff: 0.2, got: 0.2392],  mf_shareholding_smlcap [cutoff: 0.5, got: 0.1014], sdp_smlcap [cutoff: 0.2, got: 0.2392],  promoter_pledged [cutoff: 39.4469, got: 59.6306], pledged_shareholding [cutoff: 17.1442, got: 27.7476],  sdp [cutoff: 0.2, got: 0.2392],  net_income_1y_cagr [cutoff: -28.9608, got: -117.119], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  change_1m [cutoff: -0.03469, got: -0.0482], quality_score [cutoff: 0.98185, got: 0.5465], stg_score [cutoff: 1.1653, got: 0.7868], rs1yr_score [cutoff: 0.7344, got: 0.6139], momentum_score [cutoff: 0.70165, got: 0.6262], .
Liquidity: avg Rs 13.7628 cr/day; % days 96.6102; one-mil % 0.7266; max 3.3732.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/GMRP&UI/quarterly.csv` <- https://www.screener.in/company/GMRP%26UI/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 5 of 8** Mar 2025: screener 49 vs workbook 229.27; Jun 2025: screener -7 vs workbook -35.63; Dec 2025: screener -160 vs workbook -168.16; Mar 2026: screener -114 vs workbook -111.67

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1384.0 | 121.0 | 416.0 | 30.0 | 328.0 | 239.0 | 250.0 | 3.57 |
| Dec 2024 | 1611.0 | 46.0 | 275.0 | 17.0 | 135.0 | -94.0 | -108.0 | -1.49 |
| Mar 2025 | 1737.0 | 6.0 | 290.0 | 17.0 | 291.0 | 38.0 | 49.0 | 0.61 |
| Jun 2025 | 1648.0 | 2.0 | 401.0 | 24.0 | 213.0 | 13.0 | -7.0 | -0.11 |
| Sep 2025 | 1810.0 | 31.0 | 341.0 | 19.0 | 1134.0 | 865.0 | 895.0 | 12.43 |
| Dec 2025 | 1869.0 | 16.0 | 369.0 | 20.0 | 104.0 | -72.0 | -160.0 | -2.36 |
| Mar 2026 | 2004.0 | 15.0 | 459.0 | 23.0 | 112.0 | 2.0 | -114.0 | -1.43 |
| Jun 2026 | 1705.0 | 3.0 | 446.0 | 26.0 | 44.0 | 9.0 | -35.0 | -0.53 |
| Sep 2026 | 1527.0 | -16.0 | 348.0 | 23.0 | 289.0 | 176.0 | 154.0 | 1.97 |

## 3. Return since the last rebalance

Not computed (run `rebal.py returns`, or no price).

## 4. Concall Q2FY27 (S3 `aiConcall_output/GMRP&UI/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-09-07 (target Q1FY27); **QS 6.0**; no previous file; NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA**
- no concall score found for GMRP&UI

**RSS (risks from the call): NA**
- no concall score found for GMRP&UI

**BOS (brokers' opinion): NA**
- no broker score found for GMRP&UI

**BRS (brokers' risks): NA**
- no broker score found for GMRP&UI

**NPS (news positives): 6**
- Board-approved fundraising of up to INR 30 billion via securities (Aug 14) — a company-specific capital action enabling growth/deleveraging; clears the +0.2 margin filter (positive 0.5, negative 0.0)
- External investment by GeeCee Ventures of INR 9.9 million (Jun 19) — small but company-specific inflow; clears the +0.2 margin filter (positive up to 0.7, negative 0.0)
- No evidence of thesis-changing positives like large order wins or commissioning in this window; positives are capital-market actions rather than operating milestones

**NNS (news negatives): 6**
- June-quarter consolidated net loss of INR 414.8 million reported (Aug 14) — a clear, company-specific negative outcome; two articles reflect the same event with strong negative margins (e.g., positive 0.0/negative 0.7)
- Loss occurs despite INR 17.05 billion in consolidated operating income, indicating profitability pressure but not an acute crisis
- No reports of enforcement actions, fraud, or defaults in this window — supports treating the negative as moderate rather than severe

## 6. Broker reports (S3 `aiBrokerReport_output/GMRP&UI/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/GMRP&UI/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-30 [Q2 FY24 Financial Results; +0.0/-0.0]: GMR Power and Urban Infra Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 15.27 billion rupees and a consolidated net profit of 1.54 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

