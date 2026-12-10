# TECHNOE: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (error SSLError: HTTPSConnectionPool(host='www.techno.co.in', port=443): Max retries exceeded wit); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**Techno Electric & Engineering Company Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/TECHNOE/`.

- **infra** (SCTR_0005): held, start weight 5.93%; sub-sector **epc** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 8.07%; sub-sector **construction_mep** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 10,409 cr; rank (trading universe) 557; GICS Construction & Engineering; last results 2026-11-12.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 999 cr | 154 cr | 15.4 | 243 cr | 22.10 | 14.1 | 0.00 | 258 cr | 225 cr |
| 2023 | 829 cr | 79 cr | 9.5 | 97 cr | 8.88 | 5.1 | 0.00 | 93 cr | 28 cr |
| 2024 | 1,502 cr | 202 cr | 13.4 | 271 cr | 25.18 | 13.2 | 0.00 | -198 cr | -379 cr |
| 2025 | 2,269 cr | 333 cr | 14.7 | 378 cr | 33.25 | 12.8 | 0.01 | 453 cr | 285 cr |
| 2026 | 3,252 cr | 445 cr | 13.7 | 449 cr | 38.58 | 11.4 | 0.02 | -590 cr | -657 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 486 cr; 1y / 3y TTM NI CAGR 8.962 / 51.989; quality comment: valid data
- Net cash Rs 2,289 cr at 31-Mar-26 (total debt 72 - cash 2,361, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,361 cr at 30-Sep-26; gross debt FY21 40, FY25 39, FY26 72. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.50; P/E 21.4 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 16.9 / 15.2
- Estimates: FY1 revenue growth 25.897; FY1 / FY2 EPS growth 18.558 / 31.557
- Price: close 895.05; change 1m / 3m / 6m / 1y 7.9% / -8.3% / -14.5% / -25.7%; distance from 52-week high -35.3%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 56.92% (0.00 pp), MF 19.80% (-0.18 pp), FII 8.09% (0.01 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 30.6902, STG 71.5655, LTG 85.8841, value 74.6334, RS 1y 11.875, momentum 17.2107; bottom-quintile: rs1yr [cutoff: 0.7344, got: 0.6206], momentum [cutoff: 0.70165, got: 0.6144], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       rs1yr_score [cutoff: 0.7344, got: 0.6206], momentum_score [cutoff: 0.70165, got: 0.6144], .
Liquidity: avg Rs 18.2497 cr/day; % days 100; one-mil % 0.548; max 2.1759.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/TECHNOE/quarterly.csv` <- https://www.screener.in/company/TECHNOE/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **differs on 1 of 8** Jun 2025: screener 136 vs workbook 110.95

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 441.0 | -5.0 | 70.0 | 16.0 | 39.0 | 105.0 | 94.0 | 8.1 |
| Dec 2024 | 636.0 | 95.0 | 90.0 | 14.0 | 44.0 | 129.0 | 96.0 | 8.25 |
| Mar 2025 | 816.0 | 86.0 | 127.0 | 16.0 | 53.0 | 174.0 | 135.0 | 11.58 |
| Jun 2025 | 526.0 | 40.0 | 92.0 | 18.0 | 73.0 | 161.0 | 136.0 | 11.7 |
| Sep 2025 | 843.0 | 91.0 | 111.0 | 13.0 | 38.0 | 140.0 | 104.0 | 8.94 |
| Dec 2025 | 872.0 | 37.0 | 126.0 | 14.0 | 32.0 | 144.0 | 119.0 | 10.25 |
| Mar 2026 | 1010.0 | 24.0 | 132.0 | 13.0 | 32.0 | 155.0 | 115.0 | 9.85 |
| Jun 2026 | 630.0 | 20.0 | 100.0 | 16.0 | 29.0 | 118.0 | 93.0 | 8.02 |
| Sep 2026 | 1108.0 | 31.0 | 181.0 | 16.0 | 29.0 | 198.0 | 158.0 | 13.62 |

## 3. Return since the last rebalance

- infra: 0.8% (2026-09-16 -> 2026-12-03); vs benchmark -5.9 pp; contribution 0.05 pp; peers (14) -2.7%; sub-sector -9.4 pp; stock-specific 3.6 pp  [source: infra_tracker\rebalance_2026Q4\data\returns_SCTR_0005.csv]
- ai_dc: -0.7% (2026-09-17 -> 2026-12-03); vs benchmark -6.8 pp; contribution -0.06 pp; peers (3) -4.5%; sub-sector -10.6 pp; stock-specific 3.8 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/TECHNOE/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (error SSLError: HTTPSConnectionPool(host='www.techno.co.in', port=443): Max retries exceeded wit). Transcript is hosted on techno.co.in, which failed the SSL check; not downloaded. Open by hand if needed.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 5.9 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for TECHNOE in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 5** (previous 3)
- Q2 consolidated results reported: net profit INR 1,584.1 million and revenue INR 11,078.7 million — company-specific but routine disclosure with no beat/miss context or new guidance
- Investor presentation release (Q2 FY26-27) is an administrative availability notice; no substantive catalysts or figures highlighted in the snippet
- Integrated Governance Report publication is a compliance/administrative update, not a growth driver
- All items carry neutral sentiment (positive=0.0, negative=0.0), and none describe orders, partnerships, commissioning, acquisitions, or policy tailwinds naming the company

**NNS (news negatives): 10** (previous 10)
- No news items report enforcement actions (CBI/SEBI/ED/IT), fraud/accounting issues, defaults, or bankruptcies — no auto-cap triggers
- The negative candidate pool is empty (all items margin = 0.0), indicating no company-specific adverse developments in the window
- Duplicative entries concern routine investor presentation and governance report announcements, which do not imply operational or financial stress
- Q2 results coverage lists figures without mention of misses, disputes, executive exits, or regulatory notices

## 6. Broker reports (S3 `aiBrokerReport_output/TECHNOE/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/TECHNOE/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-13 [Investor Presentation Release; +0.0/-0.0]: Techno Electric & Engineering Company Ltd. has released its investor presentation for the second quarter of the fiscal year 2026-27. This presentation typically provides stakeholders with updates on financial performance, operational highlights, strategic initiatives, and future outlook.
- 2026-11-12 [Q2 Consolidated Financial Results; +0.0/-0.0]: Techno Electric & Engineering Company Ltd announced its Q2 consolidated financial results, reporting a net profit of INR 1,584.1 million and revenue from operations of INR 11,078.7 million.
- 2026-10-15 [Integrated Governance Report Publication; +0.0/-0.0]: Techno Electric & Engineering Co. Ltd. announced the publication of its Integrated Governance Report on October 15, 2026, covering the period up to September 30, 2026. The detailed text content of this report is not available in the provided news snippet.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / epc): YoY; vs the FY inflow guide. Source: PPT, concall
- **Order book and book-to-bill** (infra / epc): order book / TTM revenue; share from government and from slow-moving projects. Source: PPT
- **Revenue growth vs guidance** (infra / epc): execution vs the FY guide. Source: quarterly_pnl, PPT
- **EBITDA margin vs guidance** (infra / epc): core EPC margin. Source: quarterly_pnl
- **Working capital** (infra / epc): NWC % of revenue; government receivables; arbitration claims. Source: PPT, balance sheet
- **Net debt** (infra / epc): standalone net debt trend. Source: PPT (half-year balance sheet); DB net debt at FY-end (same date)
- **DC order inflow and book** (ai_dc / construction_mep): DC-related orders (MEP, EPC, pre-engineered buildings). Source: PPT, concall
- **Own DC assets (Techno)** (ai_dc / construction_mep): MW built / operated in the DC platform. Source: PPT
- **Execution and margin** (ai_dc / construction_mep): as for Infra EPC. Source: quarterly_pnl, PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

