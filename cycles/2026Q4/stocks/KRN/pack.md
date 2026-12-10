# KRN: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); qs (target_period Q1FY27 (not Q2FY27)); qs_as_of (as_of 2026-09-07 before results_cutoff); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**KRN Heat Exchanger and Refrigeration Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/KRN/`.

- **ai_dc** (SCNM_0027): held, start weight 6.09%; sub-sector **cooling** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 6,356 cr; rank (trading universe) 740; GICS Building Products; last results 2026-10-29.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 156 cr | 14 cr | 9.2 | 11 cr | 1.70 |  | 0.87 | 4 cr | 2 cr |
| 2023 | 247 cr | 46 cr | 18.7 | 32 cr | 5.20 | 75.9 | 0.62 | 5 cr | -9 cr |
| 2024 | 308 cr | 55 cr | 17.7 | 39 cr | 6.36 | 41.5 | 0.67 | 17 cr | -53 cr |
| 2025 | 430 cr | 66 cr | 15.3 | 53 cr | 8.51 | 16.8 | 0.07 | 21 cr | -130 cr |
| 2026 | 600 cr | 95 cr | 15.9 | 76 cr | 12.23 | 14.3 | 0.33 | -114 cr | -361 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 115 cr; 1y / 3y TTM NI CAGR 94.846 / ; quality comment: valid data
- Net debt Rs 177 cr at 31-Mar-26 (total debt 187 - cash 11, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 177 cr at 30-Sep-26; gross debt FY22 22, FY23 37, FY24 87, FY25 33, FY26 187. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 11.07; P/E 55.3 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth 90.023; FY1 / FY2 EPS growth  / 
- Price: close 971.00; change 1m / 3m / 6m / 1y -15.4% / -36.4% / -16.3% / 19.3%; distance from 52-week high -42.4%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 65.69% (0.00 pp), MF 3.35% (0.22 pp), FII 8.98% (0.12 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 0.5 (3m ago 0.5)
- Quant percentiles: quality 10.86, STG 100, LTG 79.8386, value 26.1818, RS 1y 69.0604, momentum 21.8602; bottom-quintile: quality [cutoff: 0.98185, got: 0.7325], momentum [cutoff: 0.70165, got: 0.67], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):     net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan],  change_1m [cutoff: -0.03469, got: -0.1536], change_3m [cutoff: -0.17797, got: -0.3643], 52wk_dist [cutoff: -0.3603, got: -0.4244], quality_score [cutoff: 0.98185, got: 0.7325], momentum_score [cutoff: 0.70165, got: 0.67], .
Liquidity: avg Rs 49.0103 cr/day; % days 96.6102; one-mil % 0.204; max 3.714.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/KRN/quarterly.csv` <- https://www.screener.in/company/KRN/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 91.0 | 28.0 | 18.0 | 20.0 | 1.0 | 17.0 | 12.0 | 1.98 |
| Dec 2024 | 111.0 | 70.0 | 16.0 | 14.0 | 5.0 | 19.0 | 14.0 | 2.21 |
| Mar 2025 | 132.0 | 60.0 | 19.0 | 14.0 | 4.0 | 21.0 | 15.0 | 2.39 |
| Jun 2025 | 115.0 | 20.0 | 18.0 | 15.0 | 4.0 | 18.0 | 12.0 | 2.0 |
| Sep 2025 | 152.0 | 67.0 | 30.0 | 20.0 | 2.0 | 27.0 | 18.0 | 2.9 |
| Dec 2025 | 153.0 | 37.0 | 31.0 | 20.0 | 2.0 | 26.0 | 23.0 | 3.65 |
| Mar 2026 | 179.0 | 36.0 | 34.0 | 19.0 | 2.0 | 27.0 | 23.0 | 3.76 |
| Jun 2026 | 252.0 | 119.0 | 49.0 | 19.0 | 3.0 | 42.0 | 33.0 | 5.03 |
| Sep 2026 | 319.0 | 110.0 | 49.0 | 15.0 | 7.0 | 46.0 | 36.0 | 5.52 |

## 3. Return since the last rebalance

- ai_dc: -24.6% (2026-09-17 -> 2026-12-03); vs benchmark -30.7 pp; contribution -1.5 pp; peers (2) 9.8%; sub-sector 3.7 pp; stock-specific -34.4 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/KRN/Q2FY27/`)

Not in S3. Transcript from screener.in (Oct 2026): `stocks/KRN/screener/Q2FY27/transcript_Oct_2026.txt` (read it in full; quarter check: ok: Q2 FY27 x3, second quarter x2). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-09-07 (target Q1FY27); **QS 9.0**; no previous file; NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA**
- no concall score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**RSS (risks from the call): NA**
- no concall score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**BOS (brokers' opinion): NA**
- no broker score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**BRS (brokers' risks): NA**
- no broker score for KRN in Q1FY27 anchored at or before 2026-09-07 (1 in another quarter)

**NPS (news positives): 8**
- Company approved a INR 2.35 billion capital infusion into wholly owned subsidiary KRN HVAC Products Pvt Ltd to fund working capital (2026-06-09/10) — a clear, company-specific expansion move
- Subsidiary reported turnover jump from INR 151.5 million in FY25 to INR 2.18 billion in FY26, evidencing a step-change in scale that the funding supports
- Market reaction: stock rose ~2% to a 4-week high on the announcement, with ~60% YTD gains cited alongside the news, indicating perceived positive impact
- June-quarter results reported consolidated revenue of INR 2.52 billion and net profit of INR 329 million (2026-08-12), providing supportive operating context; article cleared the +0.2 margin filter

**NNS (news negatives): 10**
- No articles entered the NNS candidate pool: all items showed negative = 0.0 and margin ≥ +0.2
- No enforcement, fraud, default, or bankruptcy terms (CBI/IT/SEBI/ED, fraud, default) appeared in theme_name or theme_details
- Coverage focused on growth funding and profitable quarterly results; no company-specific setbacks (missed guidance, disputes, executive exits, regulatory orders) were reported within the window
- The duplicated items relate to the same positive capital infusion; after deduplication, no independent negative development remains

## 6. Broker reports (S3 `aiBrokerReport_output/KRN/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/KRN/screener/Q2FY27/ppt_Oct_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-29 [Q3 Financial Results; +0.1/-0.0]: KRN Heat Exchanger and Refrigeration Ltd announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 3.19 billion rupees and a consolidated net profit of 361.1 million rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **DC / commercial cooling orders** (ai_dc / cooling): named DC projects; commercial projects order book. Source: concall, PPT
- **Segment growth and margin** (ai_dc / cooling): projects / commercial refrigeration segment. Source: PPT
- **Capacity** (ai_dc / cooling): heat exchanger / chiller capacity additions (KRN). Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

