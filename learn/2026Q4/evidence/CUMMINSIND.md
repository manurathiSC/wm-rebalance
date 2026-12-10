# CUMMINSIND Cummins India Ltd: valuation evidence, Q2 FY27
Business type: Equipment maker in a long upcycle; sub-sector: capital goods (infra, SCTR_0005) / power backup (AI-DC, SCNM_0027), per pack.md
Sources used:
- [CALL] Q2 FY27 earnings call transcript, call held 16-Nov-2026, filed 20-Nov-2026 (`cycles/2026Q4/stocks/CUMMINSIND/screener/Q2FY27/transcript_Nov_2026.txt`, page = transcript "Page x of 16"). Figures in the opening remarks are standalone.
- [MO] Motilal Oswal, 16-Nov-2026, doc b305de23ca4788a4911bcb2b. [PL1] PL Capital, 05-Nov-2026, doc 7b6962eb6183756e7fc88c60. [PL2] PL Capital, 16-Nov-2026, doc c35b394ab8af96365f4182a0. [MIR] Mirae Asset Sharekhan, 17-Nov-2026, doc 2e88e181aea9dddb798b307a. All are in `broker/Q2FY27/Main_*.json`.
- Q1 FY27 broker reports for method history: Motilal 06-Aug-2026, PL 07-Aug-2026, Mirae 06-Aug-2026 (`broker/Q1FY27/`).
- [Q1CALL] Q1 FY27 concall chunks, call 06-Aug-2026 (`concall/Q1FY27/Main_*.json`, page per chunk).
- [QCSV] screener.in consolidated quarterly P&L, pulled 09-Dec-2026 (`quarterly.csv`). [WB] model workbook via pack.md section 1 (price date 02-Dec-2026). [NEWS] `news_since_2026-09-17.json`.
- No Q2 FY27 investor presentation (pack: "No Q2FY27 PPT in S3 or on screener.in").

## 1. How it makes money
Q2 FY27 standalone sales were Rs 3,247 cr, +4% YoY [CALL p2]. The split:
- Domestic Rs 2,692 cr (+5%):
  - Power generation Rs 1,308 cr (-2% YoY): LHP Rs 98 cr, mid-range Rs 236 cr, heavy duty Rs 142 cr, "the remaining is all the data center business, including the high horsepower" [CALL p2-3, p7]. PL puts that remainder at INR 8.3 bn [PL2 p3].
  - Distribution Rs 900 cr (+13%).
  - Industrial Rs 406 cr (+5%): construction Rs 131 cr, rail Rs 117 cr, compressor Rs 54 cr, mining Rs 49 cr, marine Rs 27 cr [CALL p9].
- Exports Rs 555 cr (+2%): HHP Rs 268 cr (-4%), LHP Rs 226 cr (+3%) [CALL p2-3]. By region: Europe 29%, LAU 28%, Asia-Pacific 22%, Middle East 15% [CALL p8].
- Data centres in management's words: "our data center continues to be about between 30% and 40% of our power gen sales" [CALL p7]. In Q1 FY27 they were "40% of overall power generation revenue" [Q1CALL p10]. On Rs 1,308 cr of power gen, 30-40% is about Rs 390-525 cr, or 12-16% of total sales (derived).

## 2. Sub-sector KPIs
| KPI | Q2 FY27 | Q1 FY27 or prior | YoY / vs guidance | source |
|---|---|---|---|---|
| Sales (standalone) | Rs 3,247 cr | Rs 3,375 cr | +4% YoY, -4% QoQ; no formal guidance | CALL p2 |
| Domestic power gen | Rs 1,308 cr | Rs 1,424 cr (+35% YoY) | -2% YoY on a high base "which had project revenues" | CALL p2; Q1CALL; MO p1 |
| DC share of power gen | 30-40% | 40% | stated as a range "every quarter it changes" | CALL p7, p10; Q1CALL p10 |
| Distribution | Rs 900 cr | Rs 886 cr | +13% YoY; ~20% growth guided per pack Q1 summary | CALL p2; Q1CALL |
| Industrial (domestic) | Rs 406 cr | Rs 458 cr | +5% YoY | CALL p3; Q1CALL |
| Exports | Rs 555 cr | Rs 521 cr | +2% YoY; H1 +0.7% | CALL p2; PL1 p3 |
| Gross margin | 32.1% | 33.5% | -441 bp YoY (36.5% Q2 FY26) | MIR p2; PL1 p2; MO p6 |
| EBITDA margin | 15.3% | 18.0% | -658 bp YoY (21.9%); PL est. was 18.9% | PL1 p1-2; MIR p2 |
| PBT (standalone) | Rs 601 cr | Rs 721 cr (pre-exceptional) | -28.4% YoY, -16.6% QoQ | CALL p2; Q1CALL |
| Plant utilisation | not given | 70-75%, "increasing steadily" | n/a | Q1CALL p9 |

EBITDA margin history.

(a) Motilal chart, standalone, % [MO p6]:

| Q | GM | EBITDA | Q | GM | EBITDA | Q | GM | EBITDA |
|---|---|---|---|---|---|---|---|---|
| 2QFY22 | 33.0 | 15.0 | 1QFY24 | 32.5 | 15.4 | 4QFY25 | 37.2 | 21.2 |
| 3QFY22 | 33.3 | 15.6 | 2QFY24 | 36.7 | 17.8 | 1QFY26 | 37.0 | 21.4 |
| 4QFY22 | 32.0 | 13.8 | 3QFY24 | 37.0 | 21.2 | 2QFY26 | 36.5 | 21.9 |
| 1QFY23 | 31.1 | 12.7 | 4QFY24 | 36.0 | 23.5 | 3QFY26 | 37.9 | 20.8 |
| 2QFY23 | 31.8 | 14.9 | 1QFY25 | 37.8 | 20.3 | 4QFY26 | 36.0 | 21.3 |
| 3QFY23 | 33.8 | 18.9 | 2QFY25 | 35.8 | 19.3 | 1QFY27 | 33.5 | 18.0 |
| 4QFY23 | 32.7 | 16.9 | 3QFY25 | 34.8 | 19.4 | 2QFY27 | 32.1 | 15.3 |

(b) Screener consolidated OPM %, rounded [QCSV]. Sep-23 18, Dec-23 21, Mar-24 23, Jun-24 20, Sep-24 19, Dec-24 19, Mar-25 21, Jun-25 21, Sep-25 22, Dec-25 21, Mar-26 21, Jun-26 18, Sep-26 15.

(c) Annual, Motilal [MO p8], FY19 to FY26:
- EBITDA margin 15.3, 11.4, 13.4, 14.4, 16.0, 19.7, 20.0, 21.4.
- Gross margin 36.1, 34.7, 36.2, 33.1, 32.5, 35.6, 36.2, 36.8.
- Estimates FY27E/28E/29E: EBITDA 17.1/19.7/20.4; gross margin 32.5/34.2/34.6.

Teaching point (derived from (c)): FY19 and FY26 had about the same gross margin (36.1% vs 36.8%), but EBITDA margin rose from 15.3% to 21.4%. The upcycle margin gain was mostly operating leverage. The Q2 FY27 fall is a gross-margin event (cost inflation on fixed-price orders).

## 3. Visibility
- Cummins does not report an order book. "Order visibility is typically built only two to three months in advance amid geopolitical uncertainty" [Q1CALL p4].
- Data centre: "The data center boom hasn't slowed down meaningfully, so we're happy where the pipeline is" [CALL p4]. "In the short to medium term, the order books are fixed and projects are being executed. In the medium to long term, there may be, there may not be any impact" [CALL p8].
- Q1 view: "demand visibility to extend into next year and the year after" [Q1CALL p8].
- Supply side: "demand is moving, is much more robust given the AI boom than anybody would have expected. We're working very hard to ramp up with our suppliers" (QSK60) [CALL p3]. In Q1, demand was "outpacing supply across the high-horsepower space" [Q1CALL p3].
- CPCB IV+: launched a "CPCB IV+ compliant 125 kVA generator set" [CALL p2]. In Q1, "demand remains strong across both CPCB IV+ and higher-end segments" [Q1CALL p3]. See Gaps for transition effects.
- Broker segment CAGRs FY26-29 [MO p1, p8]: Powergen 19%, Industrial 12%, Distribution 17%, Exports 16%. Mirae: revenue/PAT CAGR 16%/14% FY26-29E [MIR p1].

## 4. Cash and balance sheet
- H1 FY27 OCF was INR 10.2 bn, +37% YoY, "aided by better control over trade receivables and payables" [PL1 p2]. News adds FCF ~Rs 930 cr, +48% [NEWS 2026-11-18].
- FY26 CFO Rs 1,734 cr vs operating profit Rs 2,502 cr; FCF Rs 1,483 cr [WB]. FY25 CFO Rs 1,685 cr vs Rs 2,071 cr [WB].
- Net working capital days: 68 / 77 / 76 / 74 for FY26 / FY27E / FY28E / FY29E (PL estimates) [PL1 p5].
- Net cash: the company did not state a figure on the call. An analyst said "we are sitting at a INR38 billion-INR40 billion cash" [CALL p13]. Same-date DB figure: net cash Rs 3,937 cr at 31-Mar-26 [DB rebal_data_bank 4-Dec-26]. PL shows net debt/equity as nil [PL1 p5].
- Capex: "not major changes ... We continue to invest in sustenance ... in growth, in our facilities, in safety" [CALL p13]. PL capex is Rs 794 cr in FY26 and Rs 395 / 683 / 753 cr in FY27E / 28E / 29E [PL1 p5].

## 5. How the street values it
| Broker | Date | Rating | Method | Estimate behind it | TP |
|---|---|---|---|---|---|
| Motilal Oswal | 16-Nov-2026 | Buy | "45x P/E for Dec'28 estimates" | EPS FY28E Rs 107.7, FY29E Rs 129.0, cut 9%/8%. EBITDA margin 17.1/19.7/20.4% FY27-29E | Rs 5,600 (from 6,200); CMP Rs 4,228 |
| Motilal Oswal | 06-Aug-2026 (Q1) | Buy | "average of 45x P/E and DCF on two-year forward estimates" | n/a | Rs 6,500; CMP Rs 5,402 |
| PL Capital | 16-Nov-2026 | Buy | "PE of 43x Sep'28E (same earlier)" | EPS FY28E Rs 111.4, FY29E Rs 132.2 (from 113.7/134.4) | Rs 5,236 (from 5,334); CMP Rs 4,233 |
| PL Capital | 05-Nov-2026 | Buy | "PE of 43x Sep'28E" | EPS FY28E Rs 113.7, FY29E Rs 134.4 (from 118.3/139.5); FY27E cut 15% | Rs 5,334 (from 5,414); CMP Rs 4,059 |
| PL Capital | 07-Aug-2026 (Q1) | Hold (from Reduce) | "PE of 45x Mar'28E (same earlier)" | n/a | Rs 5,323; CMP Rs 5,402 |
| Mirae Asset Sharekhan | 17-Nov-2026 | Buy | multiple not stated. "As the stock has corrected ~35% from its peak we see a limited downside" | Revenue FY27E/28E/29E Rs 14,153/16,550/19,101 cr; OPM 18.0/20.0/21.0%; PAT Rs 2,343/2,953/3,499 cr | Rs 5,200 (6,300 on 06-Aug-2026); CMP Rs 4,052 |

Notes on the table:
- PL moved the rating from Hold to Buy between Aug and Nov while its TP stayed ~Rs 5,236-5,334. The multiple went from 45x to 43x and the base rolled from Mar'28E to Sep'28E [PL 07-Aug p1; PL2 p1].
- PL valuation band, 1-yr forward P/E since Jun-2015: Peak 68.0x, Average 33.5x, Median 32.0x, Min 12.8x. The stock was then "at 1-yr fwd trading at 41.1x on Sep'27E" [PL1 p3, Exhibit 4]. The 2-yr forward band in the same exhibit is garbled in the extract and is not used.

## 6. What the price seems to assume
- Target multiples of 43-45x on earnings two years out [PL2, MO] sit about 10 turns above PL's own 10-year average 1-yr forward P/E of 33.5x [PL1 p3]. The street pays a premium for the data-centre-led growth phase.
- Margin recovery is built into the targets. MO expects margin "to improve subsequently as projects taken at lower commodity prices get completed over time" (EBITDA 17.1% to 19.7% to 20.4%) [MO p1-2]. Mirae: "once prices gets fully passed on, margins could normalise" [MIR p1]. News: "Ebitda margins are projected to recover to nearly 20% over the next three financial years" [NEWS 2026-11-18].
- Management will not commit:
  - "I can't provide any forward-looking statements in terms of where margins will go" [CALL p3].
  - In Q1, management "did not commit to a return to historic gross margin levels" of "36%, 37%" [Q1CALL p4].
- Pricing power, the cyclical test. An analyst said gensets got dearer mainly through alternator makers, "While engines have seen a very small, maybe single-digit price hike" [CALL p9].
- Kotak asked whether Cummins must give up "a pricing premium of 10%-15% that it enjoys in the power gen segment". Management did not confirm the numbers [CALL p11].
- Lag mechanism: "we have orders in hand that we are executing at contracted prices" [CALL p10]. Also: "even when you change pricing, we are just seeing higher-than-expected cost increase come" [CALL p14].
- PL's catalyst: price hike in Q2 FY27, "benefit expected by Q3 FY27" [PL1 p1].
- Cause of the gross margin fall: "most of it is inflationary pressures. There's only a relatively small portion of it ... that is the mix" [CALL p4].

## 7. Traps in this stock's numbers
- Standalone vs consolidated: the call's standalone sales are Rs 3,247 cr. Screener and Mirae "Sales" are Rs 3,301 cr, which includes other operating income (PL: sales INR 32,475 mn plus other operating income INR 537 mn) [CALL p2; MIR p2; PL1 p2]. Segment numbers are standalone.
- Other income is large. It was Rs 192 cr of Rs 641 cr PBT in Q2 FY27 (consolidated) [QCSV]. PL says PBT fell partly on "lower other income (-22.9% YoY to INR1.5bn)" [PL1 p2]. Screener shows an unexplained dip to Rs 46 cr in Dec-2025 [QCSV].
- Exceptional items: reported PAT Rs 507 cr includes a Rs 55 cr exceptional gain; adjusted PAT is Rs 453 cr [MIR p2]. Screener net profit is the reported figure.
- One-off cost: "one major one-off on the corporate cost allocations, the management cross charges ... there has been a true-up". It sits "only in the other expenses" and is not quantified [CALL p6; MO p2].
- Base effect: power gen fell 2% YoY "due to high base of last year, which had project revenues" [MO p1]. Data-centre mix is lumpy quarter to quarter [CALL p10].
- DC share is a range, not a number. Macquarie on the call: at 30% DC, power gen ex-DC grows mid-teens; at 40%, "the situation drastically changes to negative growth in ex-data center" [CALL p10]. Management declined to narrow it.
- Broker text errors:
  - PL1's summary says EBITDA margin "contracted sharply by 658bps YoY to 18%". Its own table shows 15.3% [PL1 p1 vs p1-2 table].
  - Mirae's "% y-o-y growth" and EPS rows in the valuation box are garbled [MIR p1].
- New MD from 01-Nov-2026 (Gbile Adewunmi), and the company gives no formal guidance [CALL p2; MIR p1].

## 8. Hypothesis: thesis / catalysts / risks
Thesis
- The market leader in Indian gensets, with data centres at 30-40% of power gen [CALL p7] and distribution growing 13% [CALL p2]. Brokers carry 17% revenue / 15% PAT CAGR FY26-29 [MO p2].
- The upcycle took EBITDA margin from 11.4% (FY20) to 21.4% (FY26) at a broadly flat gross margin [MO p8]. The question is whether Q2's 15.3% is a lag or a loss of pricing power.
Catalysts
- Price hikes from Q2 flowing through by Q3 FY27 [PL1 p1]. Gross margin moving off 32.1% [MO p1].
- QSK60 supply ramp easing constraints [PL2 p1; CALL p3].
- BESS: "We are not there in any numbers at this point" [CALL p15]. Any order conversion would be new.
Risks
- Margin pressure lasts longer: "continued margin compression for the next couple of quarters" [NEWS 2026-11-18]. MO cut FY27/28/29 EPS 13%/9%/8% [MO p1].
- Competition in HHP. "Rising competitive intensity" and "better availability of powergen nodes from peers" [MIR p1].
- Data-centre cycle: "it is way too early to be able to see what happens ... from an AI and data center perspective" [CALL p8]. Exports depend on geopolitics [CALL p13].
- Rating sensitivity: the stock fell ~14.7% after results to a nine-month low [NEWS 2026-11-05]. Kotak, BofA, PhillipCapital and Nomura cut estimates or ratings [NEWS 2026-11-17].

## 9. Gaps
- No Q2 FY27 investor presentation exists (S3 or screener), so there is no company-stated segment margin, order inflow or order book. Cummins does not disclose an order book.
- CPCB-IV/IV+ transition effects (pre-buy base, price step-up, margin effect) are not discussed in any Q2 FY27 source. Only the CPCB IV+ product launch and Q1 "demand remains strong" comments were found.
- Data-centre share as a single number for Q2 (only "30-40%") and DC orders are not disclosed. India DC market share: "lacks syndicated market research" [Q1CALL p12].
- Lead times and the share of orders booked before the price hike: management declined both [CALL p6, p10].
- Mirae target multiple is not stated. Motilal's Q2 note no longer mentions the DCF leg, so its WACC is not available.
- Company-stated cash or net cash figure for Sep-2026 (only an analyst's INR 38-40 bn on the call).
- Size of the one-off corporate cost true-up.
- No Q2 FY27 S3 concall summary or QS concall score (pack gaps).
