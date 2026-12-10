# INDIGRID: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**IndiGrid Infrastructure Trust**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/INDIGRID/`.

- **infra** (SCTR_0005): held, start weight 5.32%; sub-sector **transmission** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 448; GICS ; last results .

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
- Shareholding 2026-11-20 vs 2026-08-31: promoter 1.11% (0.00 pp), MF 4.27% (-0.23 pp), FII 23.92% (-2.69 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG , value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],     . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],  sdp_smlcap [cutoff: 0.2, got: nan],   roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 12.965 cr/day; % days 98.3051; one-mil % 0.7713; max 1.9102.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/INDIGRID/quarterly.csv` <- https://www.screener.in/company/INDIGRID/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 836.0 | 17.0 | 759.0 | 91.0 | 4.0 | 103.0 | 99.0 | 1.22 |
| Dec 2024 | 772.0 | -1.0 | 692.0 | 90.0 | 32.0 | 75.0 | 58.0 | 0.66 |
| Mar 2025 | 874.0 | 8.0 | 710.0 | 81.0 | 46.0 | 120.0 | 117.0 | 1.36 |
| Jun 2025 | 840.0 | 1.0 | 696.0 | 83.0 | 33.0 | 74.0 | 75.0 | 0.87 |
| Sep 2025 | 827.0 | -1.0 | 714.0 | 86.0 | 37.0 | 35.0 | 39.0 | 0.52 |
| Dec 2025 | 862.0 | 12.0 | 763.0 | 88.0 | 46.0 | 110.0 | 100.0 | 1.12 |
| Mar 2026 | 2240.0 | 156.0 | 889.0 | 40.0 | 67.0 | 230.0 | 185.0 | 1.91 |
| Jun 2026 | 1087.0 | 29.0 | 870.0 | 80.0 | 64.0 | 238.0 | 246.0 | 2.55 |
| Sep 2026 | 1315.0 | 59.0 | 814.0 | 62.0 | 70.0 | 146.0 | 79.0 | 0.79 |

## 3. Return since the last rebalance

- infra: -6.1% (2026-09-16 -> 2026-12-03); vs benchmark -12.8 pp; contribution -0.32 pp; peers (3) -2.5%; sub-sector -9.2 pp; stock-specific -3.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/INDIGRID/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/INDIGRID/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: Q2 FY27 x7, second quarter x2). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 8.0** (previous 8.5 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for INDIGRID in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for INDIGRID in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for INDIGRID

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for INDIGRID

**NPS (news positives): 8** (previous 7)
- Acquisition: IndiGrid agreed to acquire 100% of Shongtong Power Transmission Ltd from Enerica ReGrid Infra for an enterprise value up to USD 562.41 million (news dated 2026-09-10); company-specific, sizeable inorganic expansion aligned with its transmission InvIT model (margin ≈ +0.7).
- Operational milestone: Rajasthan BESS project achieved COD on 2026-10-27 (articles dated 2026-10-28); now operational and expected to contribute to asset base and revenue streams (margins ≈ +0.85 and +0.8; duplicate reports of the same event).

**NNS (news negatives): 8** (previous 10)
- Administrative setback: Withdrawal of the proposed amalgamation scheme among SPVs reported on 2026-10-29; one article carries a negative margin of −0.20 and cites no reasons, indicating a minor, company-specific negative without operational impact.
- No enforcement action, fraud/accounting allegation, or default/bankruptcy reported in the window; another version of the withdrawal item is neutral and reflects the same underlying event, reinforcing that the negative is limited and non-recurring (no auto-caps triggered).

## 6. Broker reports (S3 `aiBrokerReport_output/INDIGRID/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-29 [Withdrawal of SPV Amalgamation Scheme; +0.1/-0.1]: IndiGrid Infrastructure Trust has officially withdrawn its previously proposed scheme of amalgamation among its Special Purpose Vehicles (SPVs). The announcement is a brief factual update regarding this corporate action.
- 2026-10-28 [Rajasthan BESS Project COD; +0.9/-0.05]: IndiGrid Infrastructure Trust's Battery Energy Storage System (BESS) project in Rajasthan has successfully achieved its Commercial Operation Date (COD) on October 27, 2026. This milestone indicates the project's readiness to commence operations and contribute to the trust's asset base and future revenue streams.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Capex and capitalisation** (infra / transmission): capex spent and assets capitalised vs the FY guide. Source: PPT
- **Project wins (TBCB)** (infra / transmission): projects won in the quarter (cost, count); bid pipeline. Source: PPT, concall, news
- **System availability** (infra / transmission): availability % vs the incentive threshold. Source: PPT
- **DPU (InvIT)** (infra / transmission): distribution per unit vs guidance. Source: trust IR
- **Leverage** (infra / transmission): net debt / EBITDA (LTV for InvIT). Source: PPT, trust IR

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

