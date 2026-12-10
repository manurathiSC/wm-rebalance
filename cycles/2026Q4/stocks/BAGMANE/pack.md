# BAGMANE: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); broker (none this quarter); ppt (not posted)

**Bagmane Prime Office REIT**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BAGMANE/`.

- **realty** (SCTR_0010): held, start weight 6.87%; sub-sector **Office REITs** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 254; GICS Office REITs; last results .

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
- Shareholding 2026-11-20 vs 2026-08-31: promoter 82.81% (0.00 pp), MF 2.03% (0.49 pp), FII 0.22% (-3.33 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG , value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

Fail comment: mf_shareholding_gt100 [cutoff: 2.5, got: 2.0333], sdp_gt100 [cutoff: 0.2, got: nan],     . All checks failing (incl. soft): mf_shareholding_gt100 [cutoff: 2.5, got: 2.0333], sdp_gt100 [cutoff: 0.2, got: nan],  sdp_smlcap [cutoff: 0.2, got: nan],   roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 9.2184 cr/day; % days 94.9153; one-mil % 1.0848; max 7.3019.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BAGMANE/quarterly.csv` <- https://www.screener.in/company/BAGMANE/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Mar 2026 | 0.0 |  | -0.0 |  | 0.0 | -0.0 | -0.0 |  |
| Jun 2026 | 437.0 | -30.0 | 364.0 | 83.0 | 14.0 | 153.0 | 59.0 | 0.17 |
| Sep 2026 | 765.0 |  | 646.0 | 84.0 | 14.0 | 292.0 | 400.0 | 1.17 |

## 3. Return since the last rebalance

- realty: -4.0% (2026-09-16 -> 2026-12-03); vs benchmark -20.0 pp; contribution -0.28 pp; peers (4) -3.6%; sub-sector -19.6 pp; stock-specific -0.4 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BAGMANE/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS NA** (previous NA at 2026-09-07); NA: mgs, rss, bos, brs, nps, nns; caps: No data available in any source (concall, broker, news) — all six dimensions NA; composite score cannot be computed.; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for BAGMANE

**RSS (risks from the call): NA** (previous NA)
- no concall score found for BAGMANE

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for BAGMANE

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for BAGMANE

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/BAGMANE/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

No Q2FY27 PPT in S3 or on screener.in.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

