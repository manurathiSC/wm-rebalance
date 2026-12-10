# TDPOWERSYS: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter); ppt_s3 (filled from screener.in PDF (raw text))

**TD Power Systems Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/TDPOWERSYS/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 6.01%; sub-sector **electrical_infra** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 20,950 cr; rank (trading universe) 364; GICS Heavy Electrical Equipment; last results 2026-11-12.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 797 cr | 77 cr | 9.7 | 70 cr | 2.09 | 14.1 | 0.13 | 11 cr | -4 cr |
| 2023 | 872 cr | 110 cr | 12.6 | 97 cr | 3.08 | 17.1 | 0.00 | 89 cr | 68 cr |
| 2024 | 1,001 cr | 146 cr | 14.6 | 118 cr | 3.79 | 18.1 | 0.00 | 84 cr | 39 cr |
| 2025 | 1,279 cr | 211 cr | 16.5 | 175 cr | 5.59 | 22.3 | 0.01 | 40 cr | -16 cr |
| 2026 | 1,856 cr | 307 cr | 16.5 | 239 cr | 7.64 | 24.7 | 0.02 | 129 cr | 18 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 339 cr; 1y / 3y TTM NI CAGR 62.592 / 43.383; quality comment: valid data
- Net cash Rs 126 cr at 31-Mar-26 (total debt 18 - cash 144, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 498 cr at 30-Sep-26; gross debt FY21 52, FY22 71, FY25 12, FY26 18. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 19.55; P/E 61.9 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 48.6 / 41.4
- Estimates: FY1 revenue growth 59.056; FY1 / FY2 EPS growth 23.770 / 45.483
- Price: close 651.75; change 1m / 3m / 6m / 1y -8.7% / -14.0% / 1.3% / 67.8%; distance from 52-week high -23.9%
- Shareholding 2026-11-20 vs 2026-11-30: promoter 26.51% (-0.65 pp), MF 27.00% (1.34 pp), FII 22.66% (-0.19 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 72.9809, STG 100, LTG 77.1174, value 7.9179, RS 1y 91.0938, momentum 61.276; bottom-quintile: value [cutoff: 0.49325, got: 0.3266], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       change_1m [cutoff: -0.03469, got: -0.0871], value_score [cutoff: 0.49325, got: 0.3266], .
Liquidity: avg Rs 329.3745 cr/day; % days 94.9153; one-mil % 0.0304; max 0.1462.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/TDPOWERSYS/quarterly.csv` <- https://www.screener.in/company/TDPOWERSYS/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 306.0 | 12.0 | 56.0 | 18.0 | 6.0 | 56.0 | 41.0 | 1.32 |
| Dec 2024 | 350.0 | 44.0 | 61.0 | 17.0 | 4.0 | 60.0 | 45.0 | 1.44 |
| Mar 2025 | 348.0 | 32.0 | 65.0 | 19.0 | 11.0 | 70.0 | 53.0 | 1.7 |
| Jun 2025 | 372.0 | 36.0 | 69.0 | 19.0 | 4.0 | 67.0 | 50.0 | 1.6 |
| Sep 2025 | 452.0 | 48.0 | 83.0 | 18.0 | 5.0 | 82.0 | 60.0 | 1.93 |
| Dec 2025 | 443.0 | 26.0 | 80.0 | 18.0 | 4.0 | 78.0 | 56.0 | 1.8 |
| Mar 2026 | 589.0 | 69.0 | 98.0 | 17.0 | 8.0 | 99.0 | 72.0 | 2.31 |
| Jun 2026 | 640.0 | 72.0 | 122.0 | 19.0 | 3.0 | 117.0 | 86.0 | 2.76 |
| Sep 2026 | 841.0 | 86.0 | 174.0 | 21.0 | 2.0 | 168.0 | 124.0 | 3.94 |

## 3. Return since the last rebalance

- infra: -2.7% (2026-09-16 -> 2026-12-03); vs benchmark -9.4 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: -6.1% (2026-09-17 -> 2026-12-03); vs benchmark -12.2 pp; contribution -0.37 pp; peers (8) -0.5%; sub-sector -6.6 pp; stock-specific -5.6 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/TDPOWERSYS/Q2FY27/`)

Not in S3. Transcript from screener.in (Nov 2026): `stocks/TDPOWERSYS/screener/Q2FY27/transcript_Nov_2026.txt` (read it in full; quarter check: ok: H1 FY27 x2, SEPTEMBER 30, 2026 x1). 

**Previous quarter (Q1FY27) summary, for comparison**

Management struck an upbeat tone, saying the quarter delivered strong performance across both standalone and consolidated results as profit and revenue rose sharply, supported by powerful order momentum and a buoyant end-market backdrop. Standalone total income increased 74% year over year and PAT rose 81%, while quarterly order inflow jumped 87% sequentially to INR7.34 billion and the manufacturing order book reached INR22.08 billion. Demand remained heavily export-led, with direct and deemed exports contributing 93% of inflows, and management said AI data centres, grid stabilization and the broader renewable power push were reinforcing exceptionally strong equipment demand. Against that strength, the company also noted disciplined execution priorities: maintaining margins through pricing actions, cost reductions, product mix and exchange-rate gains, while investing in debottlenecking and capacity expansion. Management raised FY27 revenue guidance to INR2,600 crores, said there is a small chance of exceeding it, and kept EBITDA margin guidance at 18% to 19%. It also said working capital should stay broadly in line, though receivables and funding needs may rise as the business scales.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 8.0 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous 8)
- no concall score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous 6)
- no concall score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 8)
- no broker score for TDPOWERSYS in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- US order win and new segment entry: TDPS USA secured ~INR 1.92 billion (~$20m) two‑pole generator order for gas turbine applications in the US, which the company calls its entry into the global two‑pole generator market; deliveries slated Aug 2027–Jan 2028; shares rose ~2.4% on the news (2026-10-01).
- Upgraded guidance on strong quarter: Q2 FY27 revenue ₹841.31 cr (+85.94% YoY), EBITDA ₹174 cr (+110.11% YoY) with 20.63% margin, and net profit ₹123.74 cr (+105.58% YoY); management upgraded FY27 revenue guidance to ₹2,900–3,000 cr and indicated order inflows > ₹750–800 cr per quarter; interim dividend ₹0.65/share; stock up >9% (2026-11-13).
- Sustained demand commentary: Citi and management highlighted robust demand across data centers, grid stabilization, basic power generation and renewables with no slowdown in data‑centre‑linked orders, supporting earnings outlook (2026-12-01).
- Capital raise to support growth: Company launched a ₹6 bn QIP (floor price ₹775.35; ~5.6% discount) with subsequent approval for allocation of ~7.74 million shares around ₹775, strengthening the balance sheet for expansion (2026-10-08 and 2026-10-12).

**NNS (news negatives): 10** (previous 10)
- No articles in the window met the negative-margin filter (margin ≤ −0.2); coverage was positive or neutral across items dated 2026-10-01 to 2026-12-01.
- No enforcement actions, fraud/accounting allegations, or default/bankruptcy reports appeared in theme_details, so no auto-caps were triggered.
- Operational/financial notes framed as context (e.g., higher expenses within a strong Q2 FY27 print; QIP priced at a market discount) were not presented as company‑specific adverse developments.
- Neutral items (e.g., Sept‑quarter result summaries, duplicated reports) were informational and did not indicate negative events.

## 6. Broker reports (S3 `aiBrokerReport_output/TDPOWERSYS/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): Anand Rathi: Buy TP 1751

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-12-01 [Strong Generator Demand & Diversified Growth; +0.98/-0.0]: Citi has noted robust demand for TD Power Systems' AC generators and electric motors across both export and domestic markets. The company's management confirms no slowdown in data-centre-linked orders, which is expected to significantly boost earnings. TDPS is highlighted as being more diversified than in previous years, with consistent demand observed in key segments such as data centers, grid st
- 2026-11-14 [Strong Financial Performance and Growth Outlook; +0.9/-0.0]: TD Power Systems reported strong Q2FY27 results, characterized by margin expansion, a robust order book, and upgraded guidance. The company's share price has seen significant growth, rallying 369% in three years and 89.42% in 2026. Management confirmed that the order inflow is demand-driven, with the majority scheduled for execution within the next 12 months. Key growth drivers include increasing 
- 2026-11-14 [Analyst Buy Recommendation and Price Target; +0.8/-0.0]: SBI Securities has issued a 'Buy' recommendation for TD Power Systems stock, setting a target price of Rs. 732 per share. This suggests a potential upside of 14.8% from the current market price, reinforcing a positive outlook for the company's stock performance.
- 2026-11-14 [Dividend Declaration; +0.7/-0.0]: TD Power Systems' board of directors has approved a dividend of Rs. 0.65 per equity share (face value Re 1 each). The company has set Wednesday, November 18, as the record date to determine shareholder eligibility for this dividend.
- 2026-11-13 [Strong Quarterly Financial Performance & Dividend Declaration; +0.9/-0.0]: TD Power Systems Ltd reported a significant improvement in its quarterly financial results, with profit more than doubling. This positive performance led to a surge in the company's share price, which soared over 9%, and the declaration of a dividend.
- 2026-11-12 [Sept-Quarter Financial Results; +0.0/-0.0]: TD Power Systems Ltd reported its consolidated financial results for the Sept-Quarter. The company achieved a consolidated revenue from operations of 8.41 billion rupees and a consolidated profit of 1.24 billion rupees.
- 2026-11-11 [TD Power Stock Performance & Upcoming Results; +0.8/-0.0]: TD Power Systems Ltd. shares have demonstrated strong performance, with a 350% increase over the past three years. The stock recently jumped over 5.90% in a single trading session, reaching an intraday high of Rs.604. This rally occurred in anticipation of the company's second-quarter results announcement for financial year 2026-27, scheduled for November 13. The broader market's positive trend al
- 2026-10-12 [Share Allocation Approval; +0.2/-0.0]: TD Power Systems Ltd has approved the allocation of 7.74 million shares. The shares were issued at a price of 775 rupees per share, which represents a minor discount of 0.05% to the floor price.
- 2026-10-08 [Qualified Institutional Placement (QIP) Launch; +0.7/-0.1]: TD Power Systems has initiated a Qualified Institutional Placement (QIP) to raise Rs6bn (US$62m) by offering up to 7.7 million new shares. The floor price for the offering is set at Rs775.35, representing a 5.6% discount to the previous day's closing price. The company will observe a 30-day lockup period. Motilal Oswal is serving as the lead manager for this placement. This move comes as the compa
- 2026-10-01 [US Unit Secures Major Generator Order & Global Market Entry; +0.9/-0.05]: TD Power Systems' US unit, TDPS USA, has secured a significant order worth approximately 1.92 billion Indian rupees ($20 million) for the supply and installation of two-pole generators for gas turbine applications in the United States. This order, scheduled for delivery between August 2027 and January 2028, is strategically important as the company considers it its entry into the global two-pole g

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / heavy_electrical): YoY growth; large orders; export share. Source: PPT, concall
- **Order book and book-to-bill** (infra / heavy_electrical): order book / TTM revenue; growth. Source: PPT
- **Revenue execution** (infra / heavy_electrical): revenue growth vs the order book and guidance. Source: quarterly_pnl, PPT
- **EBITDA margin** (infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. Source: quarterly_pnl
- **Capacity expansion** (infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). Source: PPT, concall
- **Working capital** (infra / heavy_electrical): net working capital days; advances. Source: annual/half-year balance sheet
- **DC orders** (ai_dc / electrical_infra): DC share of order inflow or named DC orders. Source: concall, PPT
- **Order inflow and book** (ai_dc / electrical_infra): total; YoY. Source: PPT
- **EBITDA margin** (ai_dc / electrical_infra): vs guidance. Source: quarterly_pnl
- **Capacity** (ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

