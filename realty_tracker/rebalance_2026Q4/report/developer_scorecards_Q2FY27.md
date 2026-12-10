# SCTR_0010 Realty Tracker: developer scorecards, Dec-26 rebalance (Q2 FY27)

> **Read [developer_decisions_Q2FY27.md](developer_decisions_Q2FY27.md) first.** That page has the calls and the decisions. This file is the evidence behind them: one card per stock, all in the same layout.

**Suggestions only. The manager decides. No weights are suggested.**

- **Scope:** the 6 developers, 58.8% of the basket at the 16-Sep-2026 rebalance. The REITs are in [reit_scorecards_Q2FY27.md](reit_scorecards_Q2FY27.md).
- **Units and periods:** Rs crore, Q2 FY27 (quarter to 30-Sep-2026) unless stated. Prices run from 16-Sep to 1-Dec-2026.
- **Marks:** 🟢 good, 🟡 watch, 🔴 problem. The rules are in `realty_tracker/CLAUDE.md` § "Developer mark rules". Each stock is marked against its own guidance and trend, not against peers.
- **Source problems** (conflicts, mis-tags, unsourced figures) are in [data_qa_Q2FY27.md](data_qa_Q2FY27.md). The cards cite them as `DQ-n`.
- **† in a Source cell:** the figure comes from the concall, broker or news items in the card's Sources line, but is not pinned to one page. It is not in the company presentation.

## Inputs

| Block | Source (frozen in `data/`) | As of |
|---|---|---|
| Prices | Tickertape daily closes, cross-checked against the cockpit DB (`prices_key_points.csv`, `price_block_2026-12-01.csv`) | 16-Sep → 1-Dec-2026 |
| Investor presentations (all 6) | `data/ppt/` JSON; doc_ids in `ppt_index.csv`. Page numbers are PDF pages. | 30-Sep-2026 |
| Concalls, brokers, news | Cockpit DB text (`data/text/<TICKER>.md`) | Quarter to 30-Sep; news to 30-Nov |
| Sobha filings | NSE operational update (2-Oct) and BSE presentation (19-Oct), in `data/filings/`; the same document as its PPT | 30-Sep-2026 |
| QS | S3 `aiQSPanel_output/<T>/combined/score_2026-12-01.json` (`qs_SCTR_0010_2026-12-02.csv`) | 2026-12-01 |
| Broker consensus | `rebal_data_bank` (buy ratio now vs 3 months ago) and `broker_report_documents` | 2026-11-30 |
| WB | Not used this cycle (could not be calculated; manager, 2-Dec) | n/a |
| Collections, land and cash-flow history (FY24-26 pre-sales and collections, sold-unit receivables, BD deals, land spend) | Company decks, earlier decks and broker notes via finlens: `lagtest_bd_cash_A_2026-12-04.csv` (DLF, Prestige, Godrej), `lagtest_bd_cash_B_2026-12-04.csv` (Sobha, Brigade); one row per figure with its source | FY24 → 30-Sep-2026 |

**Gaps:**
- Prestige and Sobha have no Q2 concall (DQ-3). Sobha's own filings and Prestige's presentation cover most of the gap.
- Some FY24-FY26 annual series are missing, so the collections-lag test could only be run for Sobha.

## Side-by-side comparison (Q2 FY27)

Each cell shows the mark and the one number it rests on: Q2 FY27 YoY unless stated. Detail and sources are in each stock's card below.

| KPI | [Brigade](#brigade-hold-review) | [Sobha](#sobha-hold-review) | [Prestige](#prestige-hold) | [Godrej](#godrej-properties-hold) | [DLF](#dlf-hold) | [Phoenix](#phoenix-mills-hold)¹ |
|---|---|---|---|---|---|---|
| **Call** | **HOLD-REVIEW** (weakest) | **HOLD-REVIEW** | HOLD | HOLD | HOLD | HOLD |
| Pre-sales, Q2 YoY | 🔴 −10% | 🟢 +16% | 🟡 +20% (H1 −24%) | 🟡 −6% | 🔴 −12% | 🟢 +25% consumption |
| H1 pre-sales, % of FY guide | 32% | 55% | 38% | 43% | 22% | – |
| **FY27 sales guide:** value · change since May¹⁰ | 9,000 · **softened** ("for now, we reiterate") | ~30% growth (≈10,577) · maintained | 36,000 · maintained | 39,000 · maintained; the H2 range implies 39,200-41,700 | ~20,000 · **not restated** on the Q2 call | rental growth 14-15% · **raised informally** ("1-2 pp higher") |
| Other FY27 guides that moved | launches **cut** 11.6 → ~9.4 msf; cash-flow guide softened | launches **raised** 10 → ~19 msf; margin **softened** (20% pushed to FY28) | land spend raised to 4,500-5,000 | none | none | – |
| **Collections**: Q2 YoY | 🔴 −18.5% (real estate −27%) | 🟡 +1.9% (real estate +4.1%) | 🟢 +26% | 🟢 +31% | 🟡 +4% | 🟢 +15% rental |
| … vs the last 3 years' pre-sales⁴ (FY26 level) | 69% ↓ (77%) | 105% ↑ (101%) | 89% ↑ (82%) | 67% → (70%) | 53% ↓ (70%) | – |
| … collection rate⁵ | 10.4% | 14.8% ↓ | 12.3% | not disclosed | 7.9% (6.8% a year ago) | – |
| Realisation, YoY | 🟢 +11.5% like-for-like | 🟢 +13.7% | 🟡 −16% | 🟢 +8% | 🟢 > Rs 1 lakh/sq ft² | 🟢 ~20% renewal uplift |
| Launches | 🔴 FY27 plan cut 11.6 → ~9.4 msf | 🟢 ~11,000 cr in H1 | 🟡 4,180 cr in Q2 | 🟡 33% of guide in H1 | 🟡 only Aureva in H1 | 🟡 new malls mixed |
| **BD / land**: GDV added in H1 | 🟢 ~13,000 cr | 🟡 ≥ 2,700-3,000 cr⁶ | 🟢 23,400 cr | 🟢 15,500 cr (78% of guide) | 🟢 not disclosed (Sector 61; IREO JV) | – |
| … GDV added ÷ H1 pre-sales | ~4.5x | ≥ 0.5x | 1.7x | 0.9x | n/a | – |
| … how added | not disclosed; land cash = 5% of GDV, so mostly JDA or deferred | Mumbai bought outright, Greater Noida JDA, rest not disclosed | 38% JDA, 62% not disclosed | 45% outright, 39% revenue share, 16% not disclosed | outright + a collaboration | – |
| … land cash spent, H1 | 689 (2,348 still payable) | 987 | 2,866⁷ | 2,712⁷ | 563 | – |
| Net debt | 🔴 0.31x equity, +25% QoQ | 🟡 net cash 322 cr (Q1 659) | 🔴 0.70x equity | 🟡 0.41x equity | 🟢 net cash 15,084 cr | 🟢 ⚠ 1.2x EBITDA |
| **Cash flow, Q2**: before land, as reported⁸ | 246 (−43%) | 442 (−14%) | 2,680³ | 1,584 (+33%) | 1,858 (+37%) | 631 operating FCF (+22%) |
| … land spend | 441 | 617 | 1,679⁷ | 1,501⁷ | 353 | – |
| … **after land** (a year ago) | 🔴 −195 (−241) | 🔴 −175 (+163); 🟡 proposed⁹ | 🟢 +1,001 (n/a) | 🟢 +83 (n/a); 🟡 proposed⁹ | 🟢 +1,505 (+1,262) | 🟢 |
| … after land, H1 (a year ago) | −89 (−1,250) | −233 (+277) | +1,303 (n/a) | −729 (n/a) | +2,612 (n/a) | – |
| PAT, Q2 YoY (low weight) | 🟢 +29% | 🔴 −54% | 🔴 −44% | 🔴 −62% | 🟡 +11% (with one-off gain) | 🟢 +7% |
| **🔴 count** | **5** | 2 | 2 | 1 | 1 | 0 |
| QS (dimensions scored) | 7.5 (6/6) | 7.0 (4/6) | 8.2 (4/6) | 6.5 (manager override) | 8.2 (6/6) | 8.3 (6/6) |
| Broker buy ratio (3 months ago) | 0.93 (0.93) | 0.94 (0.88) | 0.90 (0.86) | 0.81 (0.64) | 0.90 (0.91) | 0.85 (0.85) |

1. **Phoenix** is a mall operator, so its rows are measured differently:
   - pre-sales → consumption
   - collections → retail rental
   - realisation → renewal spreads
   - launches → new-mall leasing
   - ⚠ the direction of its net debt is disputed (DQ-15)
2. **DLF** does not publish a YoY realisation figure. Dahlias was +10% QoQ.
3. **Prestige's** presentation gives no YoY for operating cash flow.
4. **Collections vs the last 3 years' pre-sales** = H1 FY27 collections × 2 ÷ average annual pre-sales for FY24-26. The bracket uses the same average with FY26 collections. Read it against each company's own FY26 level, because payment plans differ between companies.
   - Halving the year understates companies that collect more in H2: Godrej guides 15,000 cr for H2 against 9,666 in H1.
   - **Brigade** uses real-estate collections only (its total includes ~1,030 cr of rent and hotel cash in H1), and its FY24 pre-sales are a rounded chart figure.
   - **Sobha** uses real estate only (114% on its total).
   - **DLF** uses collections from sales.
   - **Prestige and Godrej** FY24-25 history is broker data rounded to Rs bn.
5. **Collection rate** = Q2 collections ÷ the balance still to collect on sold units at 30-Sep-26. Only Sobha publishes the 30-Jun balance. On that opening-balance basis Sobha's rate is 15.2%, against 16.1% in Q1 and 18.4% in Q2 FY26; large new launches add receivables before they can be billed.
6. **Sobha GDV** is a lower bound: its Q2 parcels (3 in Bengaluru, 1 in Gurugram) have no disclosed GDV.
7. **Not pure land:** Prestige's line includes refundable deposits and stake buybacks, and Godrej's includes approvals and capex. "After land" is understated for both.
8. **"Before land" is defined differently.** DLF's figure is already after interest and tax. Prestige's is before finance cost (after it, Q2 is +523). Godrej's is before interest and tax (after it, Q2 is −563).
9. **Proposed cash-flow rule** (decision D4), marked on the H1 after-land figure: negative after land while pre-sales are *growing* is land investment (🟡); negative after land while pre-sales are *falling* is a problem (🔴).
   - Godrej and Sobha would move to 🟡.
   - Brigade stays 🔴.

10. **Guidance status** compares the FY27 guide set at the Q4 FY26 call (Apr-May 2026) with the Q1 and Q2 FY27 calls:
    - raised / cut: the number changed
    - softened: the number was kept but hedged
    - not restated: management was silent at Q2

    Prestige and Sobha have no Q2 call, so their Q2 status comes from broker notes and news. Each stock's full history is in its card, and in `data/guidance_history_FY27_2026-12-04.csv` with exact words and sources.

Annual history, receivables and land figures, with sources, are in `data/lagtest_bd_cash_A_2026-12-04.csv` (DLF, Prestige, Godrej) and `…_B_…` (Sobha, Brigade).

## Model eligibility checks (reported for every stock)

Source: the model workbook `summary_data_2026-12-05-16-15-54_model_final.xlsx`, sheet `model_values`, model date 2026-12-02 (frozen as `data/model_eligibility_2026-12-02_run-2026-12-05.csv`). ✓ = 1 (pass), ✗ = 0 (fail). **Eligible** = every hard check passed. PTT is read as "permitted to trade". **6 of 6 pass.**

| Stock | Trading | PTT | ASM | GSM | Liquidity | Pledge | MF / SDP | **Eligible** | Hard-check fail reason (value vs cut-off) | All issues: count and items with data |
|---|---|---|---|---|---|---|---|---|---|---|
| DLF | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 2: stg_score 0.316 vs 1.17, value_score 0.401 vs 0.493 |
| PRESTIGE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 3: net_income_3y_cagr -18.4 vs -9.79, quality_score 0.834 vs 0.975, stg_score 1.04 vs 1.17 |
| PHOENIXLTD | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 1: value_score 0.442 vs 0.493 |
| GODREJPROP | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 2: quality_score 0.936 vs 0.975, stg_score 0.782 vs 1.17 |
| SOBHA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 1: stg_score 0.743 vs 1.17 |
| BRIGADE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 2: quality_score 0.799 vs 0.975, stg_score 0.613 vs 1.17 |

"All issues" also counts soft score items (quality, STG, value, growth against cut-offs), which do not change **Eligible**. The count is the model's own; the items listed are those with data. Full comment text is in the CSV.
- All six developer holdings pass every hard check.

## Price since the last rebalance (16-Sep → 1-Dec-2026)

| Stock | Weight at rebal | Return | vs Nifty Realty | Contribution | Max drawdown |
|---|---|---|---|---|---|
| Brigade | 8.96% | −1.2% | **−19.0 pp** | −0.11 pp | −16.0% |
| Sobha | 10.84% | +15.5% | −2.3 pp | +1.68 pp | −9.5% |
| Prestige | 8.43% | +27.4% | +9.6 pp | +2.31 pp | −6.7% |
| Godrej | 9.50% | +15.9% | −1.9 pp | +1.51 pp | −12.4% |
| DLF | 9.27% | +29.3% | +11.5 pp | +2.71 pp | −6.7% |
| Phoenix | 11.78% | +21.2% | +3.4 pp | +2.49 pp | −11.1% |

- **Nifty Realty** returned +17.8% (+19.8% to 30-Nov), with a −9.9% drawdown from 23-Sep to 23-Oct.
- **The six developers** averaged +18.0% equal-weighted, so the sleeve moved with the sector. The differences between them are stock-specific.
- **Contribution** is the weight at rebalance times the return, for information only.
- **Card order:** the review names come first, then the rest by number of 🔴 marks.

---

## Brigade: HOLD-REVIEW
**In one line:** operating cash flow has been falling for a year (down 35-43% YoY in 4 of the last 5 quarters). Bookings are lumpy and down in 3 of the last 4 quarters. Collections held flat for a year and fell for the first time in Q2. It stays only because the FY27 guide has not been cut. It is the weakest holding, so new candidates are compared against it.

**Price:** −1.2%, which is −19.0 pp against Nifty Realty, with a max drawdown of −16.0%.
- **Before results:** almost the whole gap opened between 16-Sep and 3-Nov, when the stock fell 16% while the index rose 2%.
  - On 24-Sep news broke of a GST show-cause notice. The sharpest fall came that week; the timing matches, but causation is not proven.
  - Then came weak Q2 results, and PL Capital cut its target price from 785 to 700.
- **After 3-Nov:** to 30-Nov the stock kept pace with the index (+18.9% vs +17.1%), helped by the 19-Nov Autograph launch (Rs 1,600 cr in its first weekend).

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🔴 | 1,827 cr, −10.2% YoY (meets the ≤ −10% test). H1 2,888 (−8%) = 32% of the 9,000 guide. Q1 was −5%; H1 volume −28%. | PPT p12 |
| Collections | 🔴 | 1,633 cr, −18.5% YoY. Real-estate collections 1,115, −27%. A 250-260 cr milestone payment is still uncollected. **Against the last 3 years' pre-sales:** real-estate collections are 69% (H1 2,461 × 2 ÷ average FY24-26 pre-sales of 7,090), down from 77% in FY26. **Collection rate:** 10.4% of the 10,673 cr still to collect on sold units at 30-Sep. | PPT p7, p14, p24; RE split and milestone †; history in CSV B (DQ-19) |
| Realisation | 🟢 | Rs 13,841/sq ft, +29% YoY, −3% QoQ. **+11.5% like-for-like** (Q2 FY26 included low-priced plots). | PPT p12 |
| Launches | 🔴 (was 🟡; new evidence 4-Dec, rule as written) | **The FY27 launch guide was cut** from 11.6 msf (GDV 11,900 cr, May) to 9.36 msf at Q1, after Morgan Heights lost its environmental clearance. At Q2 it is ~9.4 msf (2.4 in Q2 + 7 in H2). One Chennai project may slip to FY28. 2.4 msf launched in Q2; H1 6.43 msf including commercial; 16.83 msf planned over the next 12 months. | PPT p7, p32-33; guide: calls `6a02a117` p3, `6a87c894` p5, `6aea2379` p3 |
| BD / land | 🟢 | ~13,000 cr GDV added in H1, ~4.5x H1 pre-sales; it is unclear whether that covers H1 or only Q2 (DQ-20). The deal type is not disclosed. Land cash in H1 was only 689 cr (5% of the GDV), so most deals are probably JDAs or deferred payments; 2,348 cr of land cost is still payable. Secunderabad (1,000 cr GDV) came after the quarter. | PPT p24, p29; GDV † |
| Balance sheet | 🔴 | Consolidated net debt 2,765 cr (Jun 2,218; Sep-25 1,717), +25% QoQ; 0.31x equity (Jun 0.26x). BEL's own share 2,088 (Jun 1,541). Guided to 0.4-0.5x. | PPT p26; guide † |
| Operating cash flow | 🔴 | **Before land:** 246 cr, −43% YoY (433); H1 600, −20%. **Land/JD/JV/TDR spend:** 441 (H1 689). **After land:** −195 (Q2 FY26 −241); H1 −89 (H1 FY26 −1,250). After-land cash improved YoY only because land spend fell. Core operating cash fell 43%, and Q2 was flattered by ~90 cr of payments reclassified to creditors (DQ-22). Negative cash after land combined with falling pre-sales is the method's red-flag combination. | PPT p24 |
| P&L (low weight) | 🟢 | PAT 219 cr, +29%. RE EBITDA margin 22% for H1 (the Q2 figure of 24% is in the transcript only). | PPT p22-23 |

**FY27 guidance, set in May → Q1 (14-Aug) → Q2 (30-Oct):**

| Guide | Set | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales | 9,000 cr ("aiming for", at least +20%) | 9,000 ("on track") | 9,000 ("**for now**, we reiterate") | **Softened**: number kept, hedged. H2 needs ~6,112 cr. |
| Launches | 11.6 msf / 11,900 cr GDV | 9.36 msf (Morgan Heights dropped) | ~9.4 msf | **Cut** at Q1 |
| Operating cash flow | "grow close to sales growth" | not restated | "higher than FY26" | **Softened** |
| Net debt / equity | "well under 1x" | "well under 1x" | "comfortably under 0.5x" | Tightened |
| Land additions, collections | not given | – | – | – |

Sources: calls `6a02a117` (7-May), `6a87c894` (14-Aug), `6aea2379` (30-Oct); detail in `data/guidance_history_FY27_2026-12-04.csv`.

**Quarterly trend: is it down every quarter?** (Rs cr, YoY in brackets)

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Down YoY in |
|---|---|---|---|---|---|---|---|
| Pre-sales | 1,118 (+3%) | 2,034 (+12%) | 1,750 (**−30%**) | 2,521 (+3%) | 1,061 (**−5%**) | 1,827 (**−10%**) | 3 of the last 4 quarters |
| Collections (total) | 1,728 (n/a) | 2,003 (+3%) | 1,760 (−1%) | 1,985 (+3%) | 1,856 (+7%) | 1,633 (**−18.5%**) | only Q2 FY27 |
| Operating cash flow, before land | 322 (n/a) | 433 (**−35%**) | 278 (**−38%**) | 379 (**−35%**) | 354 (+10%) | 246 (**−43%**) | 4 of the last 5 quarters |
| Construction spend | 686 | 851 (+46%) | 762 (+15%) | 931 (+31%) | n/a | n/a | up YoY in every quarter with data |

What the series shows:
- **Pre-sales are lumpy and follow launches.** They are down in 3 of the last 4 quarters, but not in a straight line: Q4 FY26 was up on new launches. FY26 as a whole was −5%.
  - In Q2 FY27, residential alone was −5% (1,704 vs 1,795). Most of the −10% came from commercial sales (−49%).
- **Collections held flat for a year, between +7% and −1%.** Q2 FY27 is the first real drop. About 250-260 cr of it is one milestone payment that slipped past 30-Sep; with that collected, the drop would have been ~−6%.
- **The consistent decline is operating cash.** Construction spend rose 15-46% YoY through FY26 while collections stayed flat, so cash before land fell by about a third, quarter after quarter. This is the strongest part of the case against Brigade. The spend builds future deliveries, so it should reverse only if collections rise as those projects reach their milestones.

Sources:
- FY25-FY26 quarters: Elara Q4 FY26 note `302bb028e3cdc4e1e9f918bf`, exhibits 2-3 (company data); PL Q4 FY26 `45313e7d…` agrees on pre-sales and collections.
- Q1 FY25 pre-sales are computed from the FY25 total.
- FY27 quarters: PPT p12 and p24. Q1 FY27 OCF is computed as H1 600 − Q2 246.
- Frozen as `data/brigade_quarterly_trend_2026-12-04.csv`.

**Brokers and QS:** buy ratio 0.93 (0.93 three months ago); PL Capital cut its TP from 785 to 700. QS 7.5 on all 6 dimensions.

**Last quarter's watch items (Sep-26):**
- (a) H2 launches: **partly**
- (b) the 9,000 cr guide: **reiterated "for now", but at risk**
- (c) Morgan Heights environmental clearance: **no evidence** (not mentioned anywhere)
- (d) net debt: **missed**

**Why not exit yet:**
- The exit rule needs two missed quarters **plus** a cut to guidance. The two misses have happened; the guide has not been cut.
- Realisation is up 11.5% like-for-like. Pricing power is intact, which points away from a demand problem.
- Autograph has already sold about a quarter of the H2 requirement, and PL expects Q3 pre-sales of 3,000-3,500 cr.

**Open flags:**
- The GST show-cause notice (24-Sep).
- Q2 sales are given as 1,827 in the presentation but "1,700" in the Q&A (DQ-18).

**Next quarter (Mar-27):**
- **→ EXIT** if Q3 pre-sales are below ~3,000 cr, the FY27 guide is cut, or collections fall again.
- **→ HOLD** if Q3 pre-sales are 3,000 cr or more and collections recover.
- **Also watch:** the Morgan Heights clearance, and net debt against the 0.4-0.5x guide.

**Sources:**
- PPT `51c66a6c504404ddc6bcf64a`
- concall ann_id `6aea2379bf0d3c9c423adf8f` (call 30-Oct) p2-p13
- PL Capital `2ec3523f10071c53dd51b911`
- news 101732 / 115871 / 116053 / 116054

---

## Sobha: HOLD-REVIEW
**In one line:** bookings are well ahead of guide, but the Sep-26 thesis (better margins and cash in H2) missed in Q2.

**Price:** +15.5%, which is −2.3 pp against Nifty Realty, with a max drawdown of −9.5%. The stock fell 4% on results (19-Oct) and made it back after 4-Nov.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟢 | 2,206 cr, +16% YoY. H1 5,862 (+47%) = 55% of the guide. The guide is ~30% growth on FY26's 8,136, ≈ 10,577; the "10,000" figure is HDFC Securities', not management's (DQ-6). | PPT p10; op update p2 |
| Collections | 🟡 | 2,084 cr in total, +1.9% YoY; real estate 1,922, +4.1%. **Against the last 3 years' pre-sales:** H1 real-estate collections (3,678 × 2) are 105% of average FY24-26 pre-sales (7,019), up from 101% in FY26; 114% on the total. **Collection rate** (Q2 real estate ÷ the 12,650 cr still to collect on sold units at 30-Jun): 15.2%, down from 16.1% in Q1 and 18.4% in Q2 FY26. The lag test passes; the falling collection rate is why this is 🟡. | PPT p14, p18-20; 30-Jun balance: Nuvama `113b5097…`; history in CSV B |
| Realisation | 🟢 | Rs 15,522/sq ft, +13.7% YoY (−0.8% QoQ) | PPT p10; op update p2 |
| Launches | 🟢 | 5 projects, ~11,000 cr GDV in H1. FY27 launch guide raised to ~19 msf: H2 11 msf / ~18,000 cr GDV (Nuvama). The presentation shows 31,353 cr of forthcoming launches, with no timing. | PPT p4, p7, p15; H2 plan: Nuvama `113b5097…` p1, p6 |
| BD / land | 🟡 | H1 GDV of at least 2,700-3,000 cr, ≥ 0.5x H1 pre-sales. This is a lower bound, because Q2's parcels (3 in Bengaluru, 1 in Gurugram) have no GDV. Mumbai was bought outright (180 cr) and Greater Noida is a JDA (DQ-24). Net land payments were 617 cr in Q2 and 987 cr in H1 (+56%). Sobha gives no GDV guide; its land-spend guide is 1,100-1,200 cr. | PPT p18, p21; deals: Q1 call, Nuvama, Emkay |
| Balance sheet | 🟡 | Net cash 322 cr (Q1: 659); gross debt 1,505; cost of debt 7.75% | PPT p6, p21-22 |
| Operating cash flow | 🔴 (🟡 proposed, D4) | **Before land** ("net operational cash flow"): 442 cr, −13.9% YoY (513); H1 755 (909). **Land payments:** 617 (H1 987). **After land:** −175 (Q2 FY26 +163); H1 −233 (H1 FY26 +277). Under the proposed rule this is 🟡: it is negative after land, but pre-sales are growing (+47% in H1), so the cash went into land, not into a hole. | PPT p19-21 |
| P&L (low weight) | 🔴 | PAT 33 cr, −54%. EBITDA margin 11.7% (Q1 9.7%; Q2 FY26 10.7%). | PPT p24 |

**FY27 guidance, set 5-May → Q1 (21-Jul) → Q2 (Oct).** There was no Q2 call, so the Q2 column comes from the operational update, Nuvama and Emkay.

| Guide | Set | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales | "about 30%" growth (≈ 10,577) | "at least 30%" | 30% kept (Emkay: 10,400-10,600) | Maintained |
| Launches | ~10 msf | ~15.1 msf | ~19 msf (H2 11 msf / ~18,000 GDV) | **Raised** |
| EBITDA margin | "better in Q3-Q4" | Q4 exit rate 17-20% | > 15% in H2; 20% only from FY28 | **Softened** |
| Operating cash flow | ~2,000 cr | recast as "average for the next few years" | not restated | **Softened** |
| Net debt | – | ~0 at FY27 end | 0 at FY27 end | Maintained |

Sources: calls `6a021b79` (5-May), `6a682494` (21-Jul); Nuvama `113b5097…`; Emkay `c2babee7…`.

**What still supports it:**
- **Partner dilution has eased:** Sobha's own share of sales rose to 85.3% from 80.8% (op update p2).
- **Revenue still to come:** 22,041 cr is unrecognised (PPT p23). Receivables plus the balance to be billed on sold units, including refundable deposits, come to 13,295 cr (PPT p14).
- **Market view:** all brokers are Buy and the stock trails the sector by only 2 pp.

**Brokers and QS:**
- Buy ratio 0.94 (0.88 three months ago).
- Nuvama cut its TP from 1,764 to 1,680; Emkay's is 1,900.
- QS 7.0, scored on 4 of 6 dimensions because there is no concall.

**Last quarter's watch items (Sep-26):**
- (a) margin: **missed**. The margin was 11.7%. The promise of 17-20% by Q4 FY27 was softened to "above 15% in H2 FY27 and 20% from FY28" (Emkay).
- (b) cash conversion: **missed**. Collections +1.9%, operating cash flow −13.9%. Net cash fell from 659 to 322 cr after 620 cr of land payments.
- (c) pre-sales guide: **delivered**
- (d) share of joint-development sales: **delivered**

**Open flags:**
- A 12.7 cr slump-sale purchase from "Sobha Projects and Trade", probably a related party.
- 60% of sales are in Bengaluru (PPT p10).

**Next quarter (Mar-27):**
- **→ EXIT** if the Q3 EBITDA margin is below 15%, or collections fall YoY.
- **→ HOLD** if the Q3 margin is at least 15% and collections grow.

**Sources:**
- company filings `data/filings/SOBHA_Q2FY27_*`, the same document as PPT `2d7eca2c698d3ba33986450b`
- Nuvama `113b5097a4927b88c4ef7e06`
- Emkay `c2babee7aa8178fa3958bad3` (mislabels a quarter; DQ-5)
- news 103624 / 106510 / 106703

---

## Prestige: HOLD
**In one line:** bookings and collections recovered in Q2, but debt is now above our 0.5x line and H2 depends on a large launch slate.

**Price:** +27.4%, which is +9.6 pp against Nifty Realty, with a max drawdown of −6.7%.
- **26-Nov jump:** the stock rose 8.7% on very heavy volume (5.5 mn shares against about 0.5 mn usually). The DB has no news that day. The only event dated 26-Nov is an Axis Securities note (Buy, TP raised from 1,900 to 1,950).
- **End-date spike:** 30-Nov was a spike day. The stock closed at 1,892 on 30-Nov and 1,814 on 1-Dec.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟡 | Q2 7,225 cr, +20% YoY. H1 13,804, **−24% YoY**, = 38% of the 36,000 guide (reiterated). H2 needs ~22,200. H1 governs the mark (default, 4-Dec); the rule as written would give 🟢 on Q2. | PPT p15-16; guide: Axis Direct p2, news 114698 |
| Collections | 🟢 | Q2 5,294 (+26%). H1 10,096 (+16%) = 40-42% of the 24,000-25,000 guide. **Against the last 3 years' pre-sales:** 89% (20,193 annualised ÷ average FY24-26 of 22,673), up from 82% in FY26. **Collection rate:** 12.3% of the 38,400 cr (PG share) still to collect on sold units at 30-Sep. | PPT p15-16, p25; history: Antique, PL (rounded) in CSV A |
| Realisation | 🟡 | Apartments and villas Rs 12,529/sq ft, **−16% YoY** (plots −11%). Blended Rs 12,372: ≈ −9% YoY, +14% QoQ. | PPT p15 |
| Launches | 🟡 | 3 launches in Q2 (4,180 cr GDV); H1 16,371. 46,585 cr planned for the coming quarters. So far in Q3: Prestige Avon (~550 cr, ~20-Nov). In mid-Nov, 5 approved projects were still waiting for RERA registration. | PPT p20, p24; news 115632, 114697 |
| BD / land | 🟢 | H1 23,400 cr GDV (Q1 Mumbai 17,800; Q2 Sector 109 Gurugram 5,600) = 1.7x H1 pre-sales. **How added:** Borivali (2,800) and Thane (6,000; DQ-25) through JDAs, 38%; Versova (9,000) and Sector 109 not disclosed. **Land, TDR, deposits and stake buybacks:** 1,679 cr in Q2, 2,866 in H1. | PPT p12, p26; deal types: Q1 call `6a7402…` |
| Balance sheet | 🔴 | Net debt 12,122 cr (Jun ~11,900; Mar 11,614). D/E 0.70 stated, 0.73 computed (DQ-10). Cost of debt 9.09%. Above the 0.5x rule. | PPT p10-11 |
| Operating cash flow | 🟢 | **Before land and before finance cost:** Q2 2,680; H1 4,169 = 46% of the ~9,000 guide. **Land etc.:** 1,679 (H1 2,866). **After land:** +1,001 (H1 +1,303). After finance cost as well: +523 (H1 +341). The PPT gives no YoY. | PPT p12 |
| P&L (low weight) | 🔴 (🟡 defensible) | Revenue 2,222 (−18%), EBITDA 1,088 (49% margin, −7.5%), PAT 256 (−44%). Marked the same way as Godrej and Sobha. | PPT p7 |

**Other:** CPP's first 1,500 cr tranche for the hotels business arrived in October (PPT p41).

**FY27 guidance, set ~22-May → Q1 (30-Jul) → Q2 (9-17 Nov).** There is no Q4 or Q2 call in finlens, so "set" and Q2 come from broker notes and news.

| Guide | Set | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales | 15-20% growth (34,500-36,000) | 15-20% ("that is given") | 36,000 "reiterated" | Maintained (top of the range) |
| Collections | +15-20% | gross ~25,000 | gross 24,000-25,000 | Maintained (lower end slightly softer) |
| Operating / free cash flow | 8,500-9,000 | 8,500-9,000 | ~9,000 | Maintained |
| Land-buying spend | ~4,500 | ~4,500 | 4,500-5,000 | Raised (more spend) |
| Launches | ~57,800 GDV | ~45,000 pending + ~12,000 done | ~46,585 planned + 16,371 done | Maintained (approximate) |
| EBITDA margin | ~25% near term | – | – | Not restated |

Sources: MOSL `d94ac894…`, Ambit `4b755fa5…`, PL `e1fb2f61…`; Q1 call `6a740217…`; Axis Direct `9164c862…`; news 114698. Brokers disagree on the launch pipeline and land spend (DQ-25).

**Brokers and QS:**
- Buy ratio 0.90 (0.86 three months ago).
- Every post-results broker stayed Buy, and 3 of 4 raised their TP (range 1,864-2,058).
- QS 8.2, scored on 4 of 6 dimensions because there is no concall.

**Last quarter's watch items (Sep-26):**
- (a) approvals and launches: **partly**
- (b) realisation: **missed on YoY**, though up 14% QoQ
- (c) net debt: **12,122 cr confirmed**, up from ~11,900 at Jun-26. The Q1 call guided to a "modest" rise of ~1,000-1,500 cr at peak.
- (d) margin: **delivered**

**Open flags:**
- **Allure Developers:** bought outright for 523.8 cr, with no stated purpose. Is it a related party?
- **Launch timing:** on 17-Nov the launch pipeline was described as running "over the next two years". The timeline may be stretching.
- **Company vs broker figures:** they differ on revenue, EBITDA and PAT (DQ-13).
- **Data gaps:** no Q2 concall (DQ-3).

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** if Q3 net debt rises further without the 46,585 cr launch slate starting, or if Q3 pre-sales leave H2 short of the ~22,200 cr needed for the guide. This wording replaced the old trigger as a default on 4-Dec.
- **Why the old trigger was replaced:** it read "net debt above 0.7x with no Q3 launch". The leverage half is met; the launch half is not, because Avon launched.

**Sources:**
- PPT `0ba84d338119704461731960` p7-p16, p20-27, p41
- Q1 concall `6a7402174e7abff3c63b0b34`
- Axis Direct `9164c8628e082f8edfa3c110`
- ICICI `98af89a4ea4e905470516ad2`
- Axis Securities `b3d1ece273f707220b4f4709`
- news 104909 / 105527 / 106672 / 112876 / 114697 / 114698 / 115632

---

## Godrej Properties: HOLD
**In one line:** the best cash quarter in the group, which answers the long-running collections worry. Bookings and launches are pushed into H2, and there is a cluster of small regulatory issues.

**Price:** +15.9%, which is −1.9 pp against Nifty Realty, with a max drawdown of −12.4%.
- The stock fell 12% from 23-Sep to 23-Oct. That period included the revocation of the Eternia environmental clearance (2-Oct) and a soft Q2 (23-Oct). The timing matches; causation is not proven.
- It recovered in the November sector rally.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟡 | Q2 8,008 cr, −6% YoY (two launches slipped to Q3). H1 16,659 = 43% of the 39,000 guide. H2 bookings guided at 22,500-25,000; management talks of beating the guide. | PPT p12-14 |
| Collections | 🟢 | 5,318 cr, +31%, a record. H1 9,666 (+25%). **Against the last 3 years' bookings:** 67% (19,332 annualised ÷ average FY24-26 of 28,690), against 70% in FY26. Doubling H1 understates this, because Godrej guides 15,000 cr of collections for H2. Godrej does not disclose what remains to collect on sold units. | PPT p13, p19, p24; history in CSV A |
| Realisation | 🟢 | ~Rs 12,900/sq ft, +8% YoY (computed) | PPT p13 |
| Launches | 🟡 | H1 = 33% of the 48,000 guide, so H2 carries ~32,000. Bandra Bay and Verano slipped to Q3. | PPT p13-14, p24; Verano † |
| BD / land | 🟢 | H1 15,500 cr = 78% of the 20,000 guide, 0.9x H1 bookings. **How added:** ~45% outright (Noida auction ~7,000), ~39% revenue share (Marine Lines 6,000; 86.4% to Godrej), ~16% not disclosed (DQ-26). | PPT p20, p24; Noida: Q1 call `6aaadb78…` |
| Balance sheet | 🟡 | Net debt 7,908 cr, 0.41x (Jun 7,637, 0.39x; Mar 6,414): up 271 cr QoQ and 1,494 cr in H1 | PPT p32 |
| Operating cash flow | 🟢 (🟡 proposed, D4) | **Before land and before interest and tax:** 1,584 cr, +33%; H1 1,983. **Land, approvals and capital:** 1,501 (H1 2,712). **After land:** +83 in Q2, −729 in H1. After interest and tax as well: −563 (H1 −1,622). H2 targets: 15,000 cr collections, 7,000 cr OCF, positive FCF. The proposed rule gives 🟡: negative after land in H1, but bookings are growing (+7% in H1). | PPT p19, p30 |
| P&L (low weight) | 🔴 | PAT 154 cr, −62%, from delivery timing and one-offs on exiting JVs; 5-6 more JV exits are to come | PPT p29; JV exits † |

**FY27 guidance, set 4-May → Q1 (4-Aug) → Q2 (23-Oct).** Every guide was maintained:
- **Bookings:** over 39,000 → 39,000 → 39,000. At Q2, management added H2 22,500-25,000 and "15-20% growth", which together imply 39,200-41,700. That is upside, but the guide was not formally raised (DQ-30).
- **Collections:** 24,000 throughout; H2 ~15,000 "to surpass".
- **Operating cash flow:** no number at set; ~9,000 from Q1; H2 ~7,000 at Q2.
- **Free cash flow:** positive (if land additions stay ~20,000) → ~breakeven for the rest of the year → positive in H2.
- **Launches:** 48,000 → not restated → 48,000.
- **Land additions:** 20,000 GDV throughout (78% done by H1).

Sources: calls `69fc0997` (4-May), `6aaadb78` (4-Aug); PPT p14, p19, p24.

**Brokers and QS:**
- Buy ratio 0.81 (0.64 three months ago).
- ICICI cut its TP from 2,469 to 2,293; Systematix rates it HOLD at 1,645.
- QS **6.5 per the manager**: the scorer gave 3.9 after an Eternia cap, which was overridden on 2-Dec.

**Last quarter's watch items (Sep-26):**
- collections: **delivered**
- BD: **delivered**
- bookings vs guide: **partly**
- net debt: **partly**

**Open flags (regulatory cluster).** Each item is small, but there are several:
- **Eternia clearance revoked** (reported 2-Oct). The CBI FIR dates from Feb-25; this revocation is the only new enforcement action in 2026, and the exposure is not disclosed.
- **HARERA, Meridien:** HARERA rejected the force-majeure defence for delayed handover (28-Oct).
- **Gurugram closure order:** a Pollution Control Board closure order at a Gurugram project (17-Nov).
- **Splendour, Bengaluru:** a shareholder questioned the profit booking.

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** if any of these escalates (for example a CBI chargesheet or a demolition order), or if there is a second regulatory closure.
- **Also watch** whether launches and bookings catch up in H2.

**Sources:**
- PPT `70366727d56c6bf136002358`
- concall ann_id `6ae16e9a61c4c8ff4ba39fd4` (call 23-Oct) p3-p15
- ICICI `e7ab0d0998932d057e5862d8`
- Systematix `118e7451f3a2316308fbbb1c`
- MOSL `d205c4c2d3aa83ed3f15e917`
- news 103202 / 108825 / 114855

---

## DLF: HOLD
**In one line:** the best price performer, with net cash and intact luxury pricing. Bookings come in lumps, and H1 is far behind the full-year guide.

**Price:** +29.3%, which is +11.5 pp against Nifty Realty, with a max drawdown of −6.7%.
- **During the quarter:** Aureva sold out (Rs 1,985 cr, 172 units) and Dahlias raised prices 10%.
- **In November:** Westpark Phase 2 got its RERA registration and the Everstone/IREO JV was announced. The stock ran +15% from 28-Oct to 12-Nov (666 → 769).

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🔴 | 3,800 cr, −12% YoY. H1 4,457 = 22% of the 20,000 guide; H2 needs ~15,500. | PPT p5; YoY, H1, guide † |
| Collections | 🟡 | 2,780 cr, +4% YoY (2,672); from sales 2,622. **Against the last 3 years' pre-sales:** 53% (from-sales H1 4,914 × 2 ÷ average FY24-26 of 18,715), down from 70% in FY26. **Collection rate:** 7.9% of the 33,400 cr still to collect on sold units at 30-Sep (6.8% in Q2 FY26). Luxury payment plans back-load instalments, so DLF's level is low by design; the trend matters. | PPT p5, p13, p26; history: Q4FY25 deck `5eae0827…`, ICICI Sec in CSV A |
| Realisation | 🟢 | Average above Rs 1 lakh/sq ft; Dahlias +10% QoQ; South units at ~Rs 100 cr each | † |
| Launches | 🟡 | Only Aureva in H1. Westpark Ph-2 in Nov; a Gurugram project in Q4. | † |
| BD / land | 🟢 | Sector 61 Gurugram expanded to ~36 acres: 7.06 acres bought outright (fully paid in Q2) plus a 7.48-acre collaboration. Everstone/IREO JV (3,750 cr; see flags). DLF discloses no GDV and no BD guide, so replenishment can't be tested. Land spend 353 cr in Q2, 563 in H1. | PPT p26; deals: Q2 call (`text/DLF.md`) |
| Balance sheet | 🟢 | Net cash 15,084 cr after a 1,980 cr dividend | PPT p5, p26 |
| Operating cash flow | 🟢 | **Before land** (already after interest and tax): 1,858 cr, +37% YoY (1,354); H1 3,175. **Land:** 353 (H1 563). **After land:** +1,505 (Q2 FY26 +1,262); H1 +2,612. | PPT p26 |
| P&L (low weight) | 🟡 | PAT 1,301 (+11%) includes a one-time fair-value gain of ~738 cr; core EBITDA is weak | PPT p27; 738 † |

**FY27 guidance:** the sales guide of ~20,000 cr is **not restated**.
- **18-May (Q4 call, set):** "annual sales guidance around INR 20,000 crore", which "can increase if demand remains strong".
- **7-Aug (Q1 call):** "still expects to remain within broad annual sales guidance".
- **4-Oct:** maintained (news).
- **22-Oct (Q2 call):** no number restated.

DLF gives no launch, collections or land guide. Sources: calls `6a0b5607…` p6, `6a7771…` p12, `6adad714…`.

**Rental business:** DCCDL PAT +17% (752 cr). Occupancy 96-97%. Summit Plaza and Midtown Plaza commissioned. (PPT p21, p30; commissioning †)

**Brokers and QS:**
- Buy ratio 0.90 (0.91 three months ago); TPs 943 and 780.
- Motilal Oswal cut FY27E EBITDA by 28%.
- QS 8.2 on all 6 dimensions.

**Last quarter's watch items (Sep-26):**
- (a) pre-sales turnaround: **partly**. Q1 657 → Q2 3,800, but −12% YoY.
- (b) the 20,000 cr guide: **partly**. Maintained on 4-Oct but not repeated on the call.
- (c) ED cases (Shikohpur, Wazirabad) and the Goa PIL: **no evidence**. They are not mentioned in the concall, broker reports or 22 news items. That does not prove they are resolved.
- (d) DCCDL exit rental of 7,300-7,500 cr: **missed or redefined**. The CFO said "close to 6,800" (DQ-8).

**Open flags:**
- **IREO:** the JV puts 3,750 cr into a group with legacy issues, for ~40% economic interest. It closes in 2027.
- **Unconsolidated assets:** Cyber City and Atrium Place are not consolidated.
- **DCCDL exit rental:** check whether the lower figure is a change of definition before treating it as a cut (DQ-8).

**Next quarter (Mar-27):**
- ***(new, pending D3)* → HOLD-REVIEW** if the 20,000 guide is cut or Westpark Ph-2 sells poorly.
- **Also watch:**
  - whether the guide is restated
  - Dahlias sales once the Experience Centre opens
  - IREO closing
  - ED case status

**Sources:**
- PPT `d13ef129720705c854611517`
- concall ann_id `6adad7147338a8ce7d440569` (call 17-Oct, filed 22-Oct) p3-p12
- MOSL `e26021e22ffbc081de4cb98e` (mis-tagged Q2FY26; DQ-1)
- ICICI `edf22cab0d2b2497d71251f6`
- news 103544 / 103545 / 109805 / 111909

---

## Phoenix Mills: HOLD
**In one line:** the malls keep compounding (consumption +25%, rental +15%). Watch the Q3 cash calls and leasing at the new malls.

**Price:** +21.2%, which is +3.4 pp against Nifty Realty, with a max drawdown of −11.1%. The stock re-rated steadily into November.

The first rows are the mall-operator KPIs: consumption, rental, renewals and new-mall leasing.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Consumption | 🟢 | 4,685 cr, +25% (like-for-like +25%); every mall grew double digits. Slower than Q1's +32%; fit-outs took 2-3 pp. Mall of Asia +68%, trading occupancy 96%. | PPT p11-12; like-for-like † |
| Retail rental | 🟢 | 605 cr, +15%; retail EBITDA +18%. FY27 guide ~15%, with management hinting at 16-17%. | PPT p11, p52-53 |
| Renewals | 🟢 | Rent-to-consumption 13% (12%). ~20% uplift on renewals, the low end of the 20-30% target. | † |
| New malls / leasing | 🟡 | Kolkata ~90% leased (flat); Rise 60%; Surat 50%. Indore 89% leased (92% a year ago; DQ-14). Office occupancy 79%, up from 72%. | PPT p19, p64; others † |
| BD / land | – | n/a. H1 capex includes an advance for an acquisition that was not disclosed. | † |
| Balance sheet | 🟢 ⚠ | Net debt 3,479 cr; 1.2x EBITDA; cost of debt 7.66%. **Direction disputed (DQ-15):** the concall says −179 cr QoQ, but the PPT shows +319 vs Mar-26 and gross debt +459 cr QoQ. 🟡 if the PPT is right. | PPT p74 |
| Operating cash flow | 🟢 | Operating FCF 631 cr, +22% | PPT p29 |
| P&L (low weight) | 🟢 | PAT +7%; annuity EBITDA +21% | PPT p6, p26 |

**FY27 guidance, set 28-Apr → Q1 (29-Jul) → Q2 (31-Oct):**
- **Retail rental growth: raised informally.** The set wording was "strong double-digit", later recalled as 14-15%; Q1 said "mid-teens… continue to stay with that guidance". At Q2 the formal guide stayed 14-15%, but management said it "should be one or two percentage points higher". On the same call it also said "I do not think that changes" (p13 vs p17).
- **Consumption growth:** never guided; October alone was 20-25%.
- **Office occupancy:** toward 90% by end-FY27 (Q1); not restated at Q2.

Sources: calls `69f42098` p7-9, `6a715f16` p16, `6aecc67c` p13, p17.

**Brokers and QS:**
- Buy ratio 0.85 (0.85 three months ago).
- Nuvama TP 2,517 (raised); MOSL 2,280; Antique rates it Hold at 2,273.
- MOSL's FY27E FCF is −564 cr.
- QS 8.3 on all 6 dimensions.

**Last quarter's watch items (Sep-26):** all **partly**.
- Consumption is strong but slowing.
- Capex is contained, but cash calls are coming.
- New malls are mixed.
- Re-leasing spreads are ~20%.

**Open flags:**
- **Undisclosed acquisition:** H1 capex includes an advance for an acquisition management would not size.
- **Q3 cash calls:** 1,350 cr for ISMDPL plus a stake increase to 71.23%.

**Next quarter (Mar-27):**
- ***(new, pending D3)* → HOLD-REVIEW** if consumption growth falls below 15%.
- **Also watch:**
  - the ISMDPL payment and net-debt direction
  - Kolkata leasing
  - the size of the acquisition

**Sources:**
- PPT `460f12c5afe9b5ae5a7e2d15`
- concall ann_id `6aecc67cbf0d3c9c42452525` (call 31-Oct) tp1-tp17
- Nuvama `40bb25deef1e057418c4f9b0`
- MOSL `b8545f05ca25b2a3aa7e732c`
- news 110042 / 115223 / 115224

---

## Changes
- **2026-12-02:** first version. finlens was unreachable that day, so it was built from the cockpit DB, filings and Tickertape.
- **2026-12-04:** cross-checked against the Q2 investor presentations ([ppt_crosscheck_developers_Q2FY27.md](ppt_crosscheck_developers_Q2FY27.md)). Marks changed where a presentation figure gave a different result (list in §3 of that file).
  - Two unsourced figures were dropped: Brigade's "9.4 / 12.4 msf" and Sobha's "18,000 cr H2 slate" (DQ-16, DQ-17).
- **2026-12-04:** restructured into one card per stock. The mark rules moved to `CLAUDE.md`, and the data issues moved to `data_qa_Q2FY27.md`. No number or call changed. Defaults applied (see the decisions page): Prestige pre-sales 🟡, Sobha collections 🟡, the reworded Prestige trigger.
- **2026-12-04:** the collections, BD and cash-flow rows were rebuilt on the method in `LEARN_realty_analysis.md`:
  - collections against the last 3 years' pre-sales, plus the collection rate
  - GDV added ÷ pre-sales, deal type and land cash
  - cash flow before land, land spend and after land

  The data is in the `lagtest_bd_cash_*` CSVs. Proposed mark changes (D4: Godrej and Sobha cash flow → 🟡) are shown but not applied.
- **2026-12-04:** added the Brigade quarterly trend (`brigade_quarterly_trend_2026-12-04.csv`) and the FY27 guidance history for all six stocks (`guidance_history_FY27_2026-12-04.csv`).
  - **Brigade launches 🟡 → 🔴:** the calls show the FY27 launch guide was cut from 11.6 to ~9.4 msf. Under the rule as written ("guide-relevant launches pushed out of the year") that is 🔴, which takes Brigade's 🔴 count from 4 to 5.
  - **DQ-16 and DQ-17 re-instated** with sources.
  - **Sobha's guide corrected** to ~30% growth (≈ 10,577), so H1 is 55% of guide (was 59%); still 🟢.
