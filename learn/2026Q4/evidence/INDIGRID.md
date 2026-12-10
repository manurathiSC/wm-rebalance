# INDIGRID IndiGrid Infrastructure Trust: valuation evidence, Q2 FY27
Business type: Regulated or contracted asset owner (earns a regulated or contracted return on assets it owns); sub-sector: power transmission InvIT (TBCB transmission + solar + BESS annuities)
Sources used:
- [D] Q2 FY27 results investor presentation (cover: "Investor Presentation Q2 FY27 Results"; balance-sheet and DPU slides dated 30-Sep-2026; checked, results deck). Text: `cycles/2026Q4/stocks/INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt`. "s" = printed slide number.
- [C] Q2 FY27 earnings call transcript, 6-Nov-2026 (screener.in PDF, `transcript_Nov_2026.txt`; quarter checked). "p" = transcript page of 14.
- [SCR] screener.in consolidated quarterly P&L, pulled 9-Dec-2026 (`quarterly.csv`).
- [NEWS] finlens `get_news_data` (DB `news_themes`), Aug-Oct 2026.
- No broker report for IndiGrid in S3 or finlens (finlens broker index returned an API-key error on 9-Dec-2026; pack lists broker = none). No QS concall or broker score (pack section 5).

## 1. How it makes money
- An InvIT (infrastructure investment trust) that owns long-term contracted power assets and must pay out at least 90% of net distributable cash flow (NDCF) [D s3].
- AUM Rs 33,667 cr per the independent valuation report at 30-Sep-2026 [D s4]. Operational AUM: transmission + BESS Rs 2,59,353 mn (23 projects, ~8,965 ckm, 25,050 MVA, 450 MW / 900 MWh BESS) and solar Rs 65,606 mn (1,150 MWac, 19 projects) [D s21-22].
- Revenue is mostly availability-based: TBCB transmission tariffs (fixed, paid if the line is available, incentive up to 3.5% above 98% availability), 25-year solar PPAs with SECI/NVVN/state utilities, and take-or-pay BESS contracts [D s21-22, s27]; [C p10].
- Average residual contract life: transmission ~26.2 years, solar ~18.8 years, BESS ~11.5 years [D s4].
- Growth comes from buying assets: from EnerGrid (its development platform) and from third parties. ~Rs 12,000 cr of EnerGrid projects are under signed agreements to be bought over 3-4 years [C p11].

## 2. Sub-sector KPIs
| KPI | Q2 FY27 | Q1 FY27 or prior | YoY / vs guidance | Source |
|---|---|---|---|---|
| DPU (distribution per unit) | Rs 4.12 (interest 3.1878 + capital repayment 0.9322) | Q2 FY26 Rs 4.00 | +3% YoY; in line with FY27 guide Rs 16.48 (= 4 x 4.12) | [D s14]; [C p6] |
| Annual DPU trend | FY27 guide 16.48 | FY23 13.35, FY24 14.10, FY25 15.35, FY26 16.00 | ~5.4% CAGR over 5 years | [D s14]; [C p6] |
| NDCF generated | Rs 380 cr | Q2 FY26 Rs 363 cr | +4.7% YoY; distribution Rs 392 cr, Rs 12 cr drawn from reserves | [D s13, s15] |
| NDCF reserve | ~Rs 510 cr | | ~1.5 quarters of distribution | [D s15]; [C p6] |
| Operational revenue | Rs 872 cr | Q2 FY26 Rs 805 cr | +8.4% | [D s6, s13] |
| Operational EBITDA | Rs 782 cr (85.4% margin) | Q2 FY26 Rs 724 cr | +7.9% | [D s6, s13] |
| NAV per unit | ~Rs 138.5 | Q2 FY26 ~Rs 148.4 | down; risk-free rate up 6.8% -> 7.2% and SPV tax rate change | [D s14]; [C p8] |
| Net debt / AUM (LTV) | 60.4% | | cap 70%; equity raised historically at 64-65% | [D s3, s16]; [C p8] |
| Transmission availability (revenue-weighted) | ~99.37% | | GPTL 95.32% after 8-Aug-2026 fire | [D s11, s21] |
| Solar CUF / plant availability | 22% / 96.7% (generation 562.3 MU) | Q2 FY26 20.9% / 96.9% (533.3 MU) | Note: highlights slide says "20.9%" for Q2 FY27 | [D s11]; [D s6] |
| BESS availability / RTE | 97.71% / 88.56% | | contract minimums 95% / 85% | [D s11] |
| Collections: transmission / solar | 103% / 94% | Q2 FY26 108% / 89% | | [D s13] |
| DSO days: transmission / solar | 37 / 35 | Sep-25: 35 / 51 | excl. unbilled revenue | [D s13] |

## 3. Visibility
- Contracted life: transmission ~26.2 years, solar ~18.8 years, BESS ~11.5 years residual [D s4].
- Under-construction pipeline at EnerGrid (proposed acquisition EV): 9 projects, ~1,225 ckm, ~9,180 MVA, ~1.25 GWh, EV ~Rs 1,23,100 mn; transmission ~Rs 1,06,500 mn, BESS ~Rs 16,600 mn [D s23].
- New in Q2: definitive agreements for Shongtong (EV up to ~Rs 5,300 cr, COD Q4 FY29) and Luhri (EV up to ~Rs 1,350 cr, COD Q3 FY30) [D s6]. News states Shongtong EV "not exceeding USD 562.41 million" [NEWS 10-Sep-2026].
- Commissioned in Q2: Rajasthan BESS 250 MW / 500 MWh (COD 27-Oct-2026) and Ishanagar (IPTL) 4,000 MVA substation [D s6]; [NEWS 28-Oct-2026].
- FY27 plan: add assets worth ~Rs 2,000 cr from EnerGrid [D s18]; [C p7].
- Sector bid pipeline (company view): ~Rs 92,594 cr transmission + ~Rs 32,050 cr BESS = ~Rs 1,24,644 cr active bids [D s10].
- Return hurdle: management targets 12-13% IRR on BESS as on transmission, "more than 13%" if under construction [C p10].

## 4. Cash and balance sheet
- Company-stated at 30-Sep-2026: gross borrowing ~Rs 215bn (69% NCDs, 31% term loans and ECB), cash Rs 15.68bn (incl. Rs 3.92bn held for distribution and ~Rs 4.07bn DSRA/lien), net debt/AUM ~60.4%, average cost of debt ~7.46%, ~86% fixed rate, EBITDA/interest 1.99x, AAA (CRISIL, ICRA, India Ratings) [D s16].
- Refinancing due FY27 Rs 8.5bn; FY28 Rs 22.2bn; FY30 Rs 23.6bn; FY31 Rs 25.8bn [D s16].
- Latest bond: Rs 11bn in Aug-2026 (Rs 3.5bn 5-year + Rs 7.5bn 10-year) at 7.44% fixed coupon; 50 bp step-up per notch below AA+ [NEWS 20-Aug-2026].
- EBITDA -> NDCF waterfall, Q2 FY27 (Rs cr): EBITDA at SPV 880 -> NDCF at SPV 810 (after SPV working capital, capex and tax; the slide text does not map each small bar to its label cleanly) -> finance cost at trust -423 -> NDCF 380 vs distribution 392 [D s15]. The cash that reaches unitholders is about 45% of SPV EBITDA (d: 392 / 880 on slide values); interest is the main deduction.
- Units outstanding 95.26 cr vs 83.45 cr a year earlier, after the FY27 fund raise [D s14]; [C p6].
- Unit-holder base: retail 32%, FII ~25.2% (incl. KKR sponsor and GIC), insurance + pension ~17% [D s20].

## 5. How the street values it
| Broker | Date | Rating | Method | Estimate behind it | TP |
|---|---|---|---|---|---|
| none held | - | - | - | - | - |

What the sources do give on valuation method:
- **NAV (independent valuer):** a DCF of each asset's contracted cash flows; NAV per unit ~Rs 138.5 at 30-Sep-2026 [D s14]. About 50% of the NAV fall came from the risk-free rate rising (6.8% -> 7.2%) and 25-30% from the SPV tax-rate change; the rest from distributions paid [C p8]. The NAV counts only current assets, not the ~Rs 12,000 cr signed pipeline [C p11].
- **Yield:** management frames the trust as a "yield vehicle" and compares total return (203% since listing, 13% annualised) and beta 0.09 vs NSE 500 with 10Y and 30Y G-secs [D s17]; [C p7].
- **Cost of capital anchors:** average cost of debt 7.46% [D s16]; 7.44% AAA bond coupon [NEWS 20-Aug-2026]; 12-13% target project IRR [C p10].

## 6. What the price seems to assume
- No broker text. Management: DPU "most likely it will remain at least INR16.48"; any rise is decided only at the Q4 board meeting, and once raised they expect to hold it "for a few years" [C p12].
- Management: true NAV growth comes only from adding projects at returns above the cost of capital; NAV moves with the risk-free rate [C p11].
- The pricing anchor is therefore distribution yield vs G-sec yield and NAV vs unit price (not computed here; lead builds central multiples).

## 7. Traps in this stock's numbers
- **Service concession accounting inflates revenue.** Reported revenue Rs 1,315 cr (+59%) includes Rs 443 cr of service-concession revenue (construction of BESS/transmission booked as revenue); operational revenue is Rs 872 cr (+8.4%). EBITDA Rs 858 cr includes Rs 76 cr of it; operational EBITDA is Rs 782 cr [D s13]. Screener shows Mar-2026 sales Rs 2,240 cr and OPM 40% [SCR] - same effect.
- **PAT is not the payout measure.** Q2 net profit Rs 79 cr vs Rs 246 cr in Q1 [SCR]; management: "We do not track PAT"; interest on acquisition debt lowers PAT while NDCF rises [C p13]. Use NDCF and DPU.
- **DPU character.** Of Rs 4.12, Rs 0.93 is capital repayment (return of capital), not income [D s14].
- **Workbook blank.** The model workbook has no fundamentals for INDIGRID (pack section 1 empty; eligibility fail comments show "got: nan"). Do not read quant scores for it.
- **NAV falls with rates, not operations.** The Q2 NAV drop is a valuation-input change (risk-free rate, tax) [C p8].
- **One-off availability hit.** GPTL Sohna ICT fire (8-Aug-2026); full operations expected by May 2027; insurance claim filed; impact "factored into the latest valuation" [D s11].
- **Two CUF numbers in the same deck.** Highlights slide: solar CUF 20.9% [D s6]; operations slide: 22% for Q2 FY27 and 20.9% for Q2 FY26 [D s11]. The s6 figure looks like the prior-year number.
- **Unit count jump.** Per-unit figures (DPU, NAV) are on 95.26 cr units vs 83.45 cr a year ago [D s14].

## 8. Hypothesis: thesis / catalysts / risks
Thesis
- Long contracted cash flows (26-year transmission residual life) with AAA balance sheet support a stable, slowly rising DPU (5.4% CAGR) [D s4, s14, s16].
- A visible acquisition pipeline (~Rs 12,000 cr signed with EnerGrid) can grow NAV and DPU if bought above the cost of capital [C p11]; [D s23].
Catalysts
- Q4 FY27 board decision on FY28 DPU guidance [C p12].
- Acquisition of the commissioned Rajasthan BESS and IPTL from EnerGrid in "the coming few weeks and months"; ~Rs 2,000 cr of FY27 additions [C p3]; [D s18].
- Lower G-sec yields would lift NAV (reverse of the Q2 effect) [C p8, p11].
Risks
- Rising risk-free rate cuts NAV and raises refinancing cost [C p8]; [D s16].
- Leverage at 60.4% of AUM vs 70% cap; growth may need new equity (raised before at 64-65%) [C p8].
- NDCF covered distribution only with Rs 12 cr from reserves in Q2 [D s15].
- BESS has shorter contracts (~11.5 years) and limited residual value [D s4]; [C p10].

## 9. Gaps
- No broker report (Q1 or Q2 FY27) and no broker TP, yield target or DCF assumptions.
- Independent valuer's discount rate (WACC / cost of equity) and terminal assumptions: not in the deck; management points to the published valuation report (not held) [C p8].
- Q1 FY27 NAV, LTV and DPU split for a QoQ column: no Q1 deck in the pack.
- No QS concall/broker dimensions (NA in QS).
- Net debt in rupees is not stated directly; only gross borrowing, cash and the 60.4% ratio.
