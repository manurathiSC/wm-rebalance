# TDPOWERSYS TD Power Systems Ltd: valuation evidence, Q2 FY27
Business type: Equipment maker in a long upcycle; sub-sector: heavy electrical (infra, SCTR_0005) / electrical infra (AI-DC, SCNM_0027), per pack.md
Sources used:
- [PPT] Q2 FY27 investor presentation, filed 12-Nov-2026 (`cycles/2026Q4/stocks/TDPOWERSYS/screener/Q2FY27/ppt_Nov_2026.txt`, page numbers as in the file). Cover says "period ended September 30, 2026": a results deck, not an investor-day deck.
- [CALL] Q2 FY27 earnings call transcript, call held 13-Nov-2026, filed 19-Nov-2026 (`screener/Q2FY27/transcript_Nov_2026.txt`, page = transcript "Page x of 16").
- [AR] Anand Rathi result update, 12-Aug-2026 (Q1 FY27), doc 9144bf87014bb0e73cc9e72a (`broker/Q1FY27/Main_*.json`). No Q2 FY27 broker report in S3 or finlens (finlens get_source_data: "No BROKER found for TDPOWERSYS Q2FY27", checked 09-Dec-2026).
- [QCSV] screener.in consolidated quarterly P&L, pulled 09-Dec-2026 (`quarterly.csv`).
- [WB] model workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx` via pack.md section 1.
- [PACK-Q1] pack.md section 4, Q1 FY27 concall summary (S3).
- [NEWS] `news_since_2026-09-17.json` (dates per item).
- [TT] Tickertape corporate actions, read 09-Dec-2026 (share split check only).

## 1. How it makes money
- Makes AC generators for steam, gas, hydro turbines and gas/diesel engines (up to 250 MVA), plus induction/synchronous and traction motors [PPT p7].
- Sells mostly to global turbine and engine OEMs, who then sell to data centres, grid stabilisation, industry and renewables [CALL p3]. "Our customers are extremely careful not to put all their eggs into one single basket" [CALL p3].
- Order book Rs 23,187 mn at 30-Sep-2026: exports incl. deemed exports Rs 17,208 mn (74.2%), domestic Rs 3,673 mn (15.8%), domestic railways (e-loco) Rs 1,378 mn (5.9%), Turkey Rs 449 mn (1.9%), railways exports Rs 318 mn (1.4%), spares/aftermarket Rs 161 mn (0.7%) [PPT p29].
- By product (standalone order book): generators Rs 20.88 bn, railway Rs 1.7 bn, spares Rs 0.16 bn, Turkey Rs 0.45 bn [CALL p2].
- Exports were 88% of Q2 FY27 order inflow and 90% of H1 FY27 inflow [PPT p26]. The CFO said 92% of H1 inflow was exports [CALL p2]. See section 7.

## 2. Sub-sector KPIs
| KPI | Q2 FY27 | Q1 FY27 or prior | YoY / vs guidance | source |
|---|---|---|---|---|
| Order inflow | Rs 8,244 mn | Rs 7,340 mn (Q1 FY27) | +57% YoY (Q2 FY26 Rs 5,241 mn); H1 Rs 15,585 mn, +70% YoY | PPT p26, p28; Q1: AR p1, PACK-Q1 |
| Export share of inflow | 88% | 93% (Q1, direct + deemed) | H1 90% | PPT p26; PACK-Q1 |
| Order book | Rs 23,187 mn | Rs 22,070-22,080 mn | Q1 OB was +50% YoY | PPT p26; AR p1; PACK-Q1 |
| Export share of order book | 74.2% | 69.5% (Q1 FY27); 43.4% (Q1 FY26) | rising | PPT p29; AR p1 |
| Total revenue | Rs 8,414 mn | Rs 6,400 mn (Q1) | +85% YoY; H1 Rs 14,815 mn +79% | PPT p28, p30; AR p3 |
| Gross margin | 33.5% | 34.7% (Q1) | Q2 FY26 33.4% | PPT p30; AR p3 |
| EBITDA margin | 20.64% | 19.0% (Q1) | Q2 FY26 18.83%; mgmt band 18-19% (Q1), "around 19% sustainable" (Q2) | PPT p30; AR p1; CALL p12 |
| PAT | Rs 1,237 mn | Rs 863 mn | +106% YoY | PPT p30; AR p1 |
| FY27 revenue guidance | Rs 2,900-3,000 cr | Rs 2,600 cr (Aug-26); Rs 2,400 cr earlier | raised twice | PPT p38; CALL p3; AR p1 |
| FY28 revenue guidance | Rs 3,400-3,500 cr, "initial conservative" | none | n/a | CALL p3 |
| Units shipped | ~400 (Q2) | ~320 (Q1) | analyst figures, not denied by mgmt | CALL p13; AR p1 (320) |

EBITDA margin history (screener consolidated OPM %, rounded; [QCSV] pulled 09-Dec-2026):

| Quarter | Sales Rs cr | OPM % | Other income Rs cr |
|---|---|---|---|
| Sep 2023 | 274 | 17 | 3 |
| Dec 2023 | 243 | 16 | 5 |
| Mar 2024 | 264 | 16 | 5 |
| Jun 2024 | 274 | 18 | 3 |
| Sep 2024 | 306 | 18 | 6 |
| Dec 2024 | 350 | 17 | 4 |
| Mar 2025 | 348 | 19 | 11 |
| Jun 2025 | 372 | 19 | 4 |
| Sep 2025 | 452 | 18 | 5 |
| Dec 2025 | 443 | 18 | 4 |
| Mar 2026 | 589 | 17 | 8 |
| Jun 2026 | 640 | 19 | 3 |
| Sep 2026 | 841 | 21 | 2 |

Annual, company deck [PPT p34], FY21 to FY26: EBITDA margin 11.3%, 12.5%, 16.0%, 17.1%, 18.8%, 18.3%. Gross margin 33.4%, 29.3%, 33.2%, 34.8%, 35.6%, 33.6%. Total income Rs 5,948 mn to Rs 18,695 mn, a 26% CAGR. EBITDA CAGR 39%.

Teaching point (derived from the PPT p34 and p30 lines): gross margin has stayed in a 33-36% band since FY23 (33.5% in Q2 FY27), while EBITDA margin rose from 11.3% to 20.6%. Employee cost fell from 13.3% of total income in FY21 (794/5,948) to 7.3% in Q2 FY27 (617/8,414). So the margin gain shows up as operating leverage, not as a wider gross spread.

## 3. Visibility
- Order book of Rs 23,187 mn is about 0.92x TTM sales. That is derived from screener sales of Rs 2,513 cr for the four quarters to Sep-2026 [QCSV]. Book-to-bill was 0.98x in Q2 (8,244/8,414) and 1.05x in H1 (15,585/14,815), both derived from PPT p28.
- "Most of the order book is executable over the next 12 months" [CALL p3, MD]. On the FY28 guide of ~Rs 3,435 cr: "we will have more than INR1,200 crores of book and bill within the year" [CALL p4].
- Visibility comes from OEM forecasts more than from the backlog. "They tell us exactly what they expect from us in '27, '28, '29 ... They will start releasing the orders closer to the execution cycle" [CALL p9]. Orders for 2029-30 are "discussing ... We are not yet booked that" [CALL p9].
- Run-rate: "order-inflow run-rate ... has exceeded ~Rs. 750-800 crores per quarter" [PPT p38]. H2 FY27 sales are guided at Rs 725-750 cr per quarter, below Q2's Rs 841 cr. "We had more customer delivery scheduled in Q2" [CALL p3, p16].
- Data-centre demand, verbatim: "We see clear visibility on real projects and real demand up to around 2030, and we also see that there is no slowing down for production slots and bookings beyond 2030" [CALL p3]. Gas engine segment: "Secured large-volume serial-production orders from leading global OEMs for data-centre applications & distributed power applications, 13.8 kV" [PPT p27]. The share of data centres in orders is not disclosed.
- New business: a ~Rs 1.92 bn (~$20 m) US two-pole generator order for gas turbines, delivering Aug-2027 to Jan-2028 [NEWS 2026-10-01]. Siemens Energy build-to-print two-pole orders have started booking ("Yes, we have") and are "All from gas turbines" [CALL p4].

## 4. Cash and balance sheet
- CFO vs EBITDA: FY26 CFO Rs 129 cr and FCF Rs 18 cr [WB], against FY26 EBITDA of Rs 3,429 mn [PPT p34]. FY25 CFO was Rs 40 cr and FCF Rs -16 cr [WB]. Cash conversion is weak while the company grows.
- Working capital, Sep-26 vs Mar-26 [PPT p31]: trade receivables Rs 9,529 mn vs Rs 7,421 mn; inventories Rs 5,993 mn vs Rs 5,031 mn; trade payables Rs 4,566 mn vs Rs 4,117 mn; other current liabilities Rs 4,303 mn vs Rs 1,903 mn.
- Receivable days are ~117, derived as 9,529 / (H1 revenue 14,815 x 2) x 365.
- AR forecasts net working capital of Rs 5,745 mn in FY26 rising to Rs 10,346 mn in FY27e [AR p2]. AR lists "WC stretch" as a key risk [AR p1].
- Net cash: borrowings nil at Sep-26 (Rs 181 mn at Mar-26); cash Rs 2,889 mn plus other bank balances Rs 1,296 mn [PPT p31].
- In company words: "strong cash position of INR4.19 billion, including customer advances and the preferential share issue money" [CALL p2]. Same-date DB figure: net cash Rs 126 cr at 31-Mar-26 [DB rebal_data_bank 4-Dec-26]; latest cash Rs 498 cr at 30-Sep-26 (after the preferential issue).
- Equity raised: a Rs 6 bn QIP was launched at a floor of Rs 775.35, with ~7.74 mn shares allotted at ~Rs 775 [NEWS 2026-10-08, 2026-10-12]. This came after the quarter end, so it is not in the Sep-26 balance sheet.
- Capex plan:
  - FY27 capex ~Rs 500 mn of debottlenecking, aimed at ~Rs 32 bn of annual revenue capacity for FY28 [AR p1].
  - A fourth plant for Siemens Energy two-pole generators: bhoomi puja 19-Nov-2026, target ready "calendar Q1 of 2028"; "absolute outer limit" is June 2028; "By FY30, we should be around 70%-80% utilization" [CALL p4, p8].
  - New capacity for machines under 50-60 MW is possibly needed in 2029 [CALL p8].

## 5. How the street values it
| Broker | Date | Rating | Method | Estimate behind it | TP |
|---|---|---|---|---|---|
| Anand Rathi | 12-Aug-2026 (Q1 FY27) | Buy (upgrade) | DCF, FY28 as first discounted year. WACC 11.0%, Rf 6.7%, equity weight 98%. PV of terminal value Rs 233,071 mn out of total PV Rs 273,028 mn (85% of value, derived). No separate value for the >100 MW programme. At CMP: "~62.3/50.2x FY27/28e EPS" | FY27e/FY28e revenue Rs 25,799/30,773 mn; EBITDA margin 19.9%/20.7%; PAT Rs 3,702/4,595 mn; FDEPS Rs 23.7/29.4 on 156 mn shares (pre-split) | Rs 1,751 pre-split, from Rs 1,324; CMP Rs 1,478. About Rs 875 after the 1:2 split, derived |
| SBI Securities | ~14-Nov-2026 (news) | Buy | not stated in source | not stated | Rs 732 (post-split), "14.8% upside" [NEWS 2026-11-14] |
| Citi | ~01-Dec-2026 (news) | not stated | not stated | n/a | not stated [NEWS 2026-12-01] |

Terminal growth rate and the SBI/Citi methods: see Gaps.

## 6. What the price seems to assume
- AR [p1, p5-6]: "Notwithstanding demanding valuation, we upgrade". Also: "we retain FY28 revenue below the disclosed Rs32bn capacity and normalise margin instead of extrapolating Q1 performance". Also: "our BUY thesis is based on demonstrated execution and a durable demand environment, not aggressive extrapolation". With 85% of DCF value in the terminal value (derived above), the price rests on the upcycle lasting past FY28.
- AR [p5]: "The key debate now shifts from demand availability to execution quality, TDPS's ability to add fungible capacity, protect gross contribution, manage receivables".
- Management on long-run size: "I definitely feel that a $1 billion top line is possible" (no timeline). On base growth: "20%-25% ... Conservatively" [CALL p5, p9].
- Margin ceiling, MD [CALL p12]: "the margin range to look at would be around 19% sustainable. Once ... we get 50%, 60% utilization, then there is an upside potential from there to go past 20%. So, short term, next few quarters, yes, between 19%, 20%, and then there could be a small drop". The drop is from pre-operating costs of the Siemens plant. So management does not treat Q2's 20.6% as a new base.
- Cyclical vs structural, in management's words:
  - Pricing: "The pricing is stable at the moment ... Pricing is not going to go up drastically. Pricing will go up to the extent of the as per the price variation formulas ... So, our margins will be protected" [CALL p6].
  - Demand: "It's demand-driven" [CALL p13].
  - Tightness: "waiting period has not come down"; OEM capacity comes "in '28 onwards" [CALL p7].
  - Long effort: "The demand for power equipment has gone up through the roof, and we are at the right place at the right time" [CALL p10]. Also: "It has been a decade-long journey" [CALL p10].
- AR Q1 view [p1]: revenue rose "led by strong execution, and some impact of price hikes implemented during the quarter". The S3 Q1 summary also lists "pricing actions, cost reductions, product mix and exchange-rate gains" [PACK-Q1]. So some price help was present in Q1 even though management calls pricing formula-based.

## 7. Traps in this stock's numbers
- Share split: the face value changed from Rs 2 to Rs 1 (1:2), ex-date 24-Aug-2026 [TT]. AR (12-Aug) per-share figures use 156 mn shares and CMP Rs 1,478. Post-split figures (screener EPS Rs 3.94 for Q2, SBI TP Rs 732, QIP price Rs 775) use ~313 mn shares. Do not compare old and new TPs or EPS without adjusting.
- Order inflow label: the CFO said "Order inflow for the quarter is INR8.24 billion, an increase of 57% on a Q-o-Q basis. An increase from the previous year is about 70%" [CALL p2]. The deck shows +57% is Q2 YoY and +70% is H1 YoY [PPT p26, p28]. Q2 vs Q1 is about +12% (8,244 vs 7,340, derived).
- Internal mismatch: Q2 inflow is Rs 8,224 mn on PPT p26 and Rs 8,244 mn on PPT p28 and in the call.
- Export share of H1 inflow: 90% [PPT p26] vs 92% [CALL p2]. The call figure is standalone (Rs 14.06 bn exports of the H1 inflow).
- Standalone vs consolidated: the opening remarks give standalone H1 total income Rs 14.55 bn and EBITDA 20.02% "including other income, excluding exceptional and treasury income" [CALL p2]. The deck P&L is consolidated [PPT p30]. Screener "Sales" Rs 841 cr matches consolidated revenue from operations of Rs 8,413 mn.
- Lumpy quarter: Q2 revenue was helped by delivery timing. H2 is guided at Rs 725-750 cr per quarter vs Q2's Rs 841 cr [CALL p3, p16]. Annualising Q2 overstates FY27.
- Other income is small (Rs 2 cr in Q2 [QCSV]; interest Rs 21 mn [PPT p30]), so PAT growth is operating. After the Rs 6 bn QIP, treasury income will rise from Q3.
- QIP dilution: ~7.74 mn new shares from Oct-2026 [NEWS]. FY27 EPS growth will trail PAT growth.

## 8. Hypothesis: thesis / catalysts / risks
Thesis
- An export-led generator supplier to global turbine and engine OEMs. Inflow up 70% YoY in H1 and 88-90% export [PPT p26]. Diversified across data centres, grid stabilisation, steel and hydro [CALL p3, p5].
- Margin expansion has been operating leverage on a flat gross margin (FY21 11.3% to Q2 FY27 20.6% EBITDA) [PPT p30, p34]. Price-variation clauses limit both upside and downside [CALL p6, p12].
Catalysts
- Q3/Q4 FY27 delivery against the Rs 2,900-3,000 cr guide, and any upgrade to the FY28 Rs 3,400-3,500 cr "initial conservative" guide ("very, very high likelihood of upward revision") [CALL p3].
- Fourth plant ready in CQ1 2028 and the Siemens Energy two-pole ramp; 70-80% utilisation by FY30 [CALL p8].
- Entry into the global two-pole generator market (US Rs 1.92 bn order) [NEWS 2026-10-01].
Risks
- Data-centre and gas-turbine cycle: an analyst cited SoftBank "canceling excess reservations for gas turbines, primarily with GE Vernova". The MD replied: "That doesn't change the underlying dynamics" [CALL p14].
- Receivables and working-capital stretch; FY26 CFO only Rs 129 cr [WB]; "WC stretch" risk [AR p1].
- Pre-operating costs of the new plant cause a "small drop" in margin [CALL p12]. Commodity volatility and execution delay [AR p1].
- Customer and model concentration: the work is "Primarily ... legacy models" of OEM customers. Other gas-turbine OEMs will not come because TDPS is "tied up with one of their competitors" [CALL p11, p15].

## 9. Gaps
- No Q2 FY27 broker report anywhere (S3 pack, finlens get_source_data). The finlens get_broker_data vector search returned an API-key error on 09-Dec-2026. SBI Securities and Citi methods, multiples and estimates are not available.
- AR DCF terminal growth rate is not in the extracted text (only WACC and PV figures).
- Data-centre share of order inflow or order book is not disclosed (management declined segment shares) [CALL p16].
- Siemens Energy plant capex amount and the split of QIP use are not stated in the Q2 sources.
- Price vs volume split of revenue growth: the MD declined to answer [CALL p14].
- No Q2 FY27 S3 concall summary or QS concall score (pack gaps).
