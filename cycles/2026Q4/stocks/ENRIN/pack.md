# ENRIN: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Siemens Energy India Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ENRIN/`.

- **infra** (SCTR_0005): held, start weight 3.00%; sub-sector **heavy_electrical** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 118,663 cr; rank (trading universe) 95; GICS Heavy Electrical Equipment; last results 2026-11-25.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 |  |  |  |  |  |  |  |  |  |
| 2023 |  |  |  |  |  |  |  |  |  |
| 2024 | 4,760 cr | 829 cr | 17.4 | 600 cr | 16.86 |  | 0.04 | 147 cr | 19 cr |
| 2025 | 7,827 cr | 1,434 cr | 18.3 | 1,100 cr | 31.05 | 29.0 | 0.03 | 3,670 cr | 3,454 cr |
| 2026 | 10,243 cr | 2,166 cr | 21.2 | 1,781 cr | 51.10 | 34.4 | 0.05 | 1,420 cr | 1,150 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,781 cr; 1y / 3y TTM NI CAGR 61.885 / ; quality comment: valid data
- Net cash Rs 4,459 cr at 30-Sep-26 (total debt 276 - cash 4,735, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 4,735 cr at 30-Sep-26; gross debt FY24 124, FY25 148, FY26 276. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 19.87; P/E 66.6 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 55.0 / 45.1
- Estimates: FY1 revenue growth 22.637; FY1 / FY2 EPS growth 17.695 / 43.549
- Price: close 3,332.10; change 1m / 3m / 6m / 1y 18.9% / 5.0% / -9.6% / 5.5%; distance from 52-week high -16.0%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 75.00% (0.00 pp), MF 3.56% (-0.21 pp), FII 7.60% (-0.12 pp), pledged n/a%
- Street: 16 recommendations, buy ratio 0.8125 (3m ago 0.5625)
- Quant percentiles: quality 98.3847, STG 91.0543, LTG 95.0966, value 9.6774, RS 1y 54.8438, momentum 45.9941; bottom-quintile: value [cutoff: 0.49325, got: 0.3466], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan],   value_score [cutoff: 0.49325, got: 0.3466], .
Liquidity: avg Rs 166.2012 cr/day; % days 100; one-mil % 0.0602; max 0.1855.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ENRIN/quarterly.csv` <- https://www.screener.in/company/ENRIN/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Dec 2024 | 1517.0 |  | 335.0 | 22.0 | 2.0 | 312.0 | 232.0 |  |
| Mar 2025 | 1880.0 |  | 358.0 | 19.0 | 14.0 | 345.0 | 246.0 |  |
| Jun 2025 | 1785.0 | 20.0 | 340.0 | 19.0 | 52.0 | 352.0 | 263.0 | 7.38 |
| Sep 2025 | 2646.0 |  | 479.0 | 18.0 | 37.0 | 478.0 | 360.0 | 10.1 |
| Dec 2025 | 1911.0 | 26.0 | 461.0 | 24.0 | -3.0 | 418.0 | 313.0 | 8.79 |
| Mar 2026 | 2394.0 | 27.0 | 498.0 | 21.0 | 46.0 | 502.0 | 375.0 | 10.52 |
| Jun 2026 | 2486.0 | 39.0 | 586.0 | 24.0 | 57.0 | 593.0 | 441.0 | 12.38 |
| Sep 2026 | 3453.0 | 30.0 | 822.0 | 24.0 | 101.0 | 874.0 | 652.0 | 18.32 |

## 3. Return since the last rebalance

- infra: 13.1% (2026-09-16 -> 2026-12-03); vs benchmark 6.4 pp; contribution 0.39 pp; peers (15) 2.0%; sub-sector -4.7 pp; stock-specific 11.1 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ENRIN/Q2FY27/`)

Not in S3. Transcript from screener.in (Dec 2026): `stocks/ENRIN/screener/Q2FY27/transcript_Dec_2026.txt` (read it in full; quarter check: CHECK: 1 mention(s) of Q2FY27). Oct-Sep financial year: its Q4 FY26 (Jul-Sep 2026, call Dec 2026) = our Q2FY27. Checked by hand 2026-12-09.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS NA** (previous 7.5 at 2026-09-07); NA: mgs, rss, bos, brs, nps, nns; caps: No data available in any source (concall, broker, news) — all six dimensions NA; composite score cannot be computed.; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for ENRIN

**RSS (risks from the call): NA** (previous NA)
- no concall score found for ENRIN

**BOS (brokers' opinion): NA** (previous 7)
- no broker score for ENRIN in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 8)
- no broker score for ENRIN in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/ENRIN/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): PL Capital (Prabhudas Lilladher): Accumulate TP 3434

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ENRIN/screener/Q2FY27/ppt_Dec_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / heavy_electrical): YoY growth; large orders; export share. Source: PPT, concall
- **Order book and book-to-bill** (infra / heavy_electrical): order book / TTM revenue; growth. Source: PPT
- **Revenue execution** (infra / heavy_electrical): revenue growth vs the order book and guidance. Source: quarterly_pnl, PPT
- **EBITDA margin** (infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. Source: quarterly_pnl
- **Capacity expansion** (infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). Source: PPT, concall
- **Working capital** (infra / heavy_electrical): net working capital days; advances. Source: annual/half-year balance sheet

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

