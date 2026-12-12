# IndiGrid Infrastructure Trust (INDIGRID): infra HOLD

**Thesis (one line):** Proposed (setup quarter): a listed transmission-led InvIT held for contracted, fixed-tariff cash flow paid out as DPU (FY27 guide Rs 16.48), with growth from the EnerGrid acquisition pipeline.
**Quarter in one line:** DPU stayed on guidance (Rs 4.12, +3.0% YoY, FY27 guide Rs 16.48 kept) while the trust paid out more than it generated (Rs 392 cr vs NDCF Rs 380 cr), NAV per unit fell 6.7% YoY on non-cash valuation inputs, and a substation fire at GPTL pulled transmission availability just under the 99.5% target.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All hard checks pass (pack s.1); no dedicated review. Value vs cut-off:
- trading on price date 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1.
- Liquidity: % of days Rs 10 lakh < 25% of traded value 98.3051 vs >= 90; Rs 10 lakh as % of average daily traded value 0.7713 vs < 20; as % of least-traded day 1.9102 vs < 50; overall 1 vs 1; average Rs 12.965 cr/day.
- Pledge: promoter pledge n/a vs < 39.4469; total pledged n/a vs < 17.1442; flag 1 (blank = none reported); B `code_pledged_pct` not_found; promoter holding 1.1133% (B `code_promoter_holding_pct`, 2026-11-20).
- MF holding 4.2723% vs >= 2.5 (2026-11-20). Default probability (SDP) n/a vs < 0.2: the fail comment shows "sdp_gt100 got: nan", a missing value for a trust, not a fail; flag column reads 1.
- PSU flag 1 (not PSU). The soft-check list in the fail comment is all "got: nan" (workbook has no score data for the trust); not a trigger.

### KPI marks (transmission / InvIT; against the company's own guidance and trend)
Marks use `mark_rule_default` (infra). Peer comparison is left to the sub-sector agent. py = year ago (Q2 FY26), pq = prior quarter (Q1 FY27), both from section B; "not disclosed" means the company does not print it.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| DPU (`dpu`) | yes | G | Rs 4.12 per unit | py Rs 4.00 (Q2 FY26), +3.0% (d 4.12 / 4.00 - 1); pq not disclosed. FY27 guide Rs 16.48 kept. Mix: no dividend part this quarter (Q2 FY26 Rs 0.0907) | B `dpu` Q2 FY27, deck p.13, p.14; `guidance_dpu_fy27` deck p.18 |
| Capex and capitalisation (`capex_capitalisation`) | yes | n/d | not disclosed | Row status not_disclosed (searched deck and concall); no capex amount guided (`guidance_capex_plan_augmentation_and_greenfield`, deck p.18) | B `capex_capitalisation` Q2 FY27 |
| Project wins, TBCB (`project_wins_tbcb`) | yes | n/d | Active bids Rs 1,24,644 cr (pipeline, not wins in the quarter) | py and pq not disclosed (active bids shown for Q2 FY27 only); no guidance on TBCB wins. No basis, no grade. Context only: the EnerGrid acquisition guide (about Rs 2,000 cr in FY27, `guidance_acquisitions_fy27`, deck p.18) and the signed Shongtong and Luhri deals (deck p.6) are acquisitions, not TBCB wins | B `project_wins_tbcb` Q2 FY27, deck p.10 |
| System availability (`availability`) | yes | A | 99.37% (transmission, revenue basis) | Company target "Sustain 99.5%+ availability across the operational portfolio" (deck p.18): 0.13 pp below (d 99.5 - 99.37). Cause: GPTL fire 8-Aug-26, full operations by May 2027 (deck p.11). py and pq not disclosed | B `availability` Q2 FY27, deck p.11 |
| Leverage (`leverage`) | yes | G | Net debt/AUM 60.4% (30-Sep-26) | Inside the 70% cap (deck p.3); mgmt raises capital at 64-65% and has no plan now (call p.8). py and pq not disclosed (only 30-Sep-26 printed) | B `leverage` Q2 FY27, deck p.6 |
| Reported revenue (`reported_revenue`) | no | A | Rs 1,315 cr | py Rs 827 cr (Q2 FY26), +59.0% (d); pq Rs 1,087 cr (Q1 FY27, B `code_sales`), +21.0% (d 1,315 / 1,087 - 1). Rs 443 cr is service concession accounting contribution (33.7% of total, d 443 / 1,315; deck p.13); growth from acquisitions (mgmt, call p.5-6). Helped by the accounting line | B `reported_revenue` Q2 FY27, deck p.13; `code_sales` |
| Operational revenue (`operational_revenue`) | no | G | Rs 872 cr | py Rs 805 cr (Q2 FY26), +8.4% (deck p.6, p.13); pq not disclosed. No guidance | B `operational_revenue` Q2 FY27, deck p.6 |
| Operational EBITDA margin (`operational_ebitda_margin`) | no | n/d | 85.4% | Operational EBITDA Rs 782 cr (deck p.13). No guidance; py and pq not disclosed, so no basis. 782 / 872 = 89.7% (d) does not match the printed 85.4%: see Data gaps | B `operational_ebitda_margin` Q2 FY27, deck p.6 |
| NDCF generated (`ndcf_generated`) | no | A | Rs 380 cr | py Rs 363 cr (Q2 FY26), +4.7% (deck p.13); pq not disclosed. Per unit (d): 380 / 95.26 = Rs 3.99 vs 363 / 83.45 = Rs 4.35, -8.3% on 14.2% more units. Total up, per unit down | B `ndcf_generated` Q2 FY27, deck p.13, p.14 |
| Net debt / AUM (`net_debt_to_aum`) | no | G | 60.4% | Same figure as `leverage`; py and pq not disclosed | B `net_debt_to_aum` 30-Sep-26, deck p.6, p.16 |
| Average cost of debt (`avg_cost_of_debt`) | no | n/d | 7.46% | No guidance; py, pq and pye not disclosed, so no basis. 86% of Rs 215 bn gross borrowing fixed-rate (deck p.16) | B `avg_cost_of_debt` 30-Sep-26, deck p.16 |
| EBITDA / interest (`ebitda_to_interest`) | no | n/d | 1.99x | No guidance; py and pq not disclosed, so no basis | B `ebitda_to_interest` Q2 FY27, deck p.16 |
| NAV per unit (`nav_per_unit`) | no | A | Rs 138.5 (30-Sep-26) | py about Rs 148.4 (Q2 FY26), -6.7% (d); pq not disclosed. Mgmt: about 50% of the fall is the risk-free rate, 25-30% the SPV tax rate, "all of these are non-cash items" (call p.8) | B `nav_per_unit` 30-Sep-26, deck p.14 |
| Units outstanding (`units_outstanding`) | no | n/d | 95.26 cr | py 83.45 cr (Q2 FY26), +14.2% (d), after a fundraise this year (mgmt, call p.6); pq not disclosed. Dilution flag, not graded (no guidance; unit count is not a performance KPI) | B `units_outstanding` Q2 FY27, deck p.14 |
| Transmission availability (`transmission_availability`) | no | A | 99.37% | Same figure as `availability`; p.6 prints 99.4% (rounded). py and pq not disclosed | B `transmission_availability` Q2 FY27, deck p.11 |
| Solar CUF (`solar_cuf`) | no | G | 22% | py 20.9% (Q2 FY26, deck p.11); pq not disclosed. Generation 562.3 MU vs 533.3 MU (deck p.11) | B `solar_cuf` Q2 FY27, deck p.11 |
| BESS round-trip efficiency (`bess_rte`) | no | n/d | 88.56% | No basis: no guidance, py, pq and pye all not disclosed. Context only: deck p.11 prints a contractual RTE requirement of 85% (a contract minimum, not guidance or trend) | B `bess_rte` Q2 FY27, deck p.11 |
| Collections, transmission (`collections_transmission`) | no | A | 103% | py 108% (Q2 FY26), pq 95% (Q1 FY27), both deck p.13. Above 100% and up on last quarter, below the year-ago level. DSO 37 days vs 35 (Sep-25) | B `collections_transmission` Q2 FY27, deck p.13 |

**Balance sheet:** net debt/AUM 60.4% (30-Sep-26); gross borrowing about Rs 215 bn, cash Rs 15.68 bn; FY27 refinancing Rs 8.5 bn (deck p.16). Prior values not disclosed, so direction is not known. Interest Rs 431 cr vs Rs 425 cr py and Rs 396 cr pq (B `code_interest`, screener 2026-12-09).
**Cash flow:** operating cash flow not in pack (workbook CFO blank; trusts are not covered). NDCF is the cash measure (row above).
**Profit (low weight):** A. Net profit Rs 79 cr (B `code_net_profit`, screener 2026-12-09) vs py Rs 39 cr and pq Rs 246 cr: up on the year, down 68% on the quarter (d 79 / 246 - 1). PBT Rs 146 cr vs py 35, pq 238 (B `code_pbt`). EPS Rs 0.79 vs py 0.52, pq 2.55. Mgmt: "We do not track PAT as a number" (call p.12). Screener operating profit Rs 814 cr vs py 714, pq 870 (B `code_operating_profit`); screener OPM 62% vs py 86%, pq 80% counts the Rs 443 cr accounting line in sales.

### Guidance and earnings quality
- **DPU guidance: kept.** Rs 16.48 for FY27 ("in-line with the annual DPU guidance of ₹16.48 for FY27", deck p.14). FY28: "Yes, most likely it will remain at least INR16.48. Will it go up or not? That decision will come in the quarter four results" (call p.12). Misses or cuts in the last four quarters: none found; earlier-quarter guidance is not in the pack, so the count is not verified.
- **Other guidance:** acquisitions of about Rs 2,000 cr in FY27 (deck p.18); about Rs 12,000 cr of EnerGrid projects under agreement over 3-4 years (call p.11); GPTL full operations by May 2027 (deck p.11). No amount is guided for capex.
- **Payout vs generation:** distribution about Rs 392 cr vs NDCF generated Rs 380 cr, so about Rs 12 cr came from reserves, leaving about Rs 510 cr (deck p.15; call p.6). The distribution table prints about Rs 396 cr (deck p.14): two deck numbers, shown not resolved. Reserve 510 / 392 = 1.3 quarters of distribution (d); the profile says about 1.5.
- **DPU make-up:** interest Rs 3.1878 and capital repayment Rs 0.9322; dividend nil vs Rs 0.0907 a year ago (deck p.14). Mgmt says the split follows the tax law (call p.8).
- **Revenue and one-offs:** Rs 443 cr of reported revenue is service concession accounting contribution, not explained in the deck (deck p.13). Other income Rs 70 cr vs py 37, pq 64 (B `code_other_income`). Screener operating profit Rs 814 cr vs deck reported EBITDA Rs 858 cr (deck p.13): two sources, deck used.
- **Profit vs cash:** PAT fell sequentially while NDCF rose on the year: mgmt says acquisition interest comes before acquired EBITDA (call p.12-13). PBT Rs 146 cr less net profit Rs 79 cr = Rs 67 cr tax (d).
- **Net debt direction and working capital:** net debt/AUM 60.4%, prior not disclosed. Transmission DSO 37 days (35 a year ago); solar DSO 35 days (51 a year ago); solar collections 94% vs 89% (deck p.13). Government receivable detail not in pack.

### Return since the last rebalance
-6.1% (2026-09-16 to 2026-12-03), -12.8 pp vs benchmark (pack s.3, `returns_SCTR_0005.csv`). Contribution to the portfolio -0.32 pp. Split: sub-sector -9.2 pp, stock-specific -3.6 pp. Dated cause of the stock-specific part: no cause found. The two news items in the window are positive or neutral (Rajasthan BESS COD 2026-10-27; SPV amalgamation withdrawn 2026-10-29); the Q2 results and NAV fall came on the 2026-11-06 call, but the pack does not tie them to the move.

### The story
1. **Investment hypothesis.** Management (Harsh Shah, Managing Director, call p.12): "But once we have increased the DPU, we have a fairly good confidence that we will be able to maintain it for a few years, otherwise we do not increase". Street: no broker report this quarter (pack s.6). What has to be true: NDCF per unit supports Rs 16.48 without reserve drawdown; acquisitions are financed without leverage passing the 64-65% zone; availability returns to 99.5% as GPTL is restored.
2. **Catalysts.** FY28 DPU decision at the Q4 FY27 board meeting (call p.12; results by 30-May-2027, regulatory deadline). GPTL full operations by May 2027 (deck p.11). About Rs 2,000 cr of EnerGrid assets in FY27 (deck p.18). Shongtong COD Q4 FY29 and Luhri COD Q3 FY30 (deck p.6). Rajasthan BESS 250 MW / 500 MWh commissioned 2026-10-27 (news, pack s.8).
3. **Risks, ranked.** (a) Distribution cover: NDCF Rs 380 cr vs distribution Rs 392 cr; NDCF per unit Rs 3.99 (d). (b) Leverage into acquisitions: net debt/AUM 60.4% vs the 64-65% raise zone; EBITDA/interest 1.99x. (c) NAV Rs 138.5, sensitive to the risk-free rate (analyst cites 6.8 to 7.2%, call p.8). (d) Transmission availability 99.37% (portfolio, revenue basis) vs 99.5% target; GPTL itself 95.32% (deck p.21) until full operations by May 2027. (e) Collections: transmission 103% vs 108% py. (f) BESS competition: mgmt has stopped bidding on aggressive utility-scale BESS (call p.9, p.14).
4. **QS vs marks.** QS 8.0 (previous 8.5, as of 2026-12-01), on 2 of 6 dimensions (MGS, RSS, BOS, BRS NA); news positive 8 (previous 7), news negative 8 (previous 10). They agree there is no news-driven concern and no red mark. QS says nothing on distribution cover or the NAV fall since concall and broker scores are absent, so it does not test risks (a) and (c).
5. **Bear case not captured by marks.** Units rose 14.2% and NDCF per unit fell 8.3% (d) while DPU rose 3.0%: the payout is held by drawing reserves, not per-unit cash growth. Rs 443 cr (33.7%, d) of revenue is an accounting line without a deck explanation. In none of the sources: the unit price at the deck date, investment-manager fee terms, the capex amount.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: distribution yield on DPU and price vs NAV per unit; cross-check: EV/EBITDA (TTM) and remaining concession life. Not used: P/E, and P/B on workbook equity (profile).
- Market cap Rs 18,663 cr (screener, 2026-12-09, pack C). Implied unit price Rs 195.9 (d 18,663 / 95.26 units; unit price itself not in pack).
- Price vs NAV: 195.9 / 138.5 = 1.41x (d); NAV dated 30-Sep-26, price 2026-12-09.
- Yield on the FY27 DPU guide: 16.48 / 195.9 = 8.4% (d). Screener dividend yield 6.85% (pack C) counts only the dividend part of the distribution; the two differ and are not reconciled. 10-year G-sec yield is not in the pack, so no spread is shown.
- EV/EBITDA: not_found (no net debt in the DB for trusts). EBITDA TTM Rs 3,336 cr (screener, to 2026-09-30). Screener P/E 31.2x and P/B 2.78x are not used by the method. Concession life: not in pack.
- What the numbers ask: at about 1.4x NAV, does the price assume NAV falls no further and DPU keeps rising with acquisitions? Is a FY28 DPU above Rs 16.48 likely when NDCF per unit fell in the quarter?
- Shareholding (2026-11-20 vs 2026-08-31, pack s.1): promoter 1.11% (0.00 pp), MF 4.27% (-0.23 pp), FII 23.92% (-2.69 pp). Street counts: none (no broker report).

### Data gaps
- Pack gaps: S3 concall summary absent (screener transcript used); no broker report; S3 PPT absent (screener PPT text used).
- B: `capex_capitalisation` not_disclosed; `code_eps_ltm`, `code_net_income_ltm`, `code_pledged_pct` not_found.
- `project_wins_tbcb` holds the bid pipeline (Rs 1,24,644 cr), not wins in the quarter.
- py and pq not disclosed (company does not print them) for: DPU pq, operational EBITDA margin, net debt/AUM, cost of debt, EBITDA/interest, availability, BESS RTE, NAV pq, leverage. Where there is also no guidance, the KPI is n/d (no basis): project wins, operational EBITDA margin, cost of debt, EBITDA/interest; units outstanding is a dilution flag and not graded.
- Operational EBITDA margin 85.4% (deck p.6) does not equal 782 / 872 = 89.7% (d); printed number used, basis unclear.
- Solar CUF: B row is the Q2 FY27 column (22%); deck p.6 prints 20.9%, which is the Q2 FY26 column (B note).
- Net debt for EV/EBITDA, unit price, 10-year G-sec, concession life, investment-manager fees: not in pack.
- No `profile_may_be_stale` row in B.

## Lens: infra
**Role:** held (start weight 5.32%). **Sub-sector:** transmission (review group: networks).
**Theme fit:** Infra: passes the transmission inclusion test (power transmission utilities and InvITs). Transmission is about 76% of operating AUM (d 245,635 / 324,959, Rs mn); solar about 20%, BESS about 4% (deck p.21, p.22; profile). Operating AUM is the share base because revenue is not split by segment in the deck.
**Rule result:** HOLD because none of the EXIT or HOLD-REVIEW lines fired: no red core KPI (DPU G, leverage G, availability A, project wins n/d, capex n/d), all hard checks pass, theme fit holds, no governance event in the pack, and this is the setup quarter with no last-quarter watch items. **Call: HOLD**
**Why:** DPU is on its FY27 guide, leverage is inside its stated limits and the assets are contracted.
**Main worry:** the Rs 392 cr payout above Rs 380 cr NDCF, with NDCF per unit down 8.3% (d) on 14.2% more units.
**Next-quarter triggers (from break_signals):**
1. `ndcf_generated` (shared: no) and `dpu` (shared: yes): Q3 FY27 NDCF below distribution again with the reserve (about Rs 510 cr) falling, or FY27 DPU below Rs 16.48. Date 14-Feb-2027 (Q3 FY27 results, regulatory deadline) -> REVIEW. FY28 DPU decision at Q4 FY27 results, by 30-May-2027 (regulatory deadline).
2. `leverage` (shared: yes) and `ebitda_to_interest` (shared: no): net debt/AUM at or above 64% (mgmt's raise zone, call p.8) or EBITDA/interest below 1.99x. Date 14-Feb-2027 (regulatory deadline) -> REVIEW; net debt/AUM above the 70% cap (deck p.3) -> EXIT. Because `leverage` is shared, an EXIT here would need a D-item at the portfolio stage.
3. `availability` (shared: yes) and `collections_transmission` (shared: no): transmission availability below 99.5% after GPTL full operations are due (May 2027), or transmission collections below 100%. Date 14-Aug-2027 (Q1 FY28 results, regulatory deadline) -> REVIEW.
**Thesis:** proposed. Drivers: (1) DPU at or above Rs 16.48, KPI `dpu`; (2) NDCF covers distribution, KPI `ndcf_generated`; (3) leverage inside 64-65% with acquisitions added, KPI `leverage`; (4) availability back to 99.5% or more, KPI `availability`. Kill criteria: FY27 DPU cut below Rs 16.48; net debt/AUM above the 70% cap; transmission no longer the majority of operating AUM (76% now, d). Proposed new thesis: not needed.
