# IndiGrid Infrastructure Trust (INDIGRID): infra HOLD

**Thesis (one line):** Proposed (setup quarter): a listed transmission-led InvIT held for contracted, fixed-tariff cash flow paid out as DPU (FY27 guide Rs 16.48), with growth from the EnerGrid acquisition pipeline.
**Quarter in one line:** Distribution held on guidance (DPU Rs 4.12, +3.0% YoY, FY27 guide Rs 16.48 kept) while the trust paid out more than it generated (Rs 392 cr vs NDCF Rs 380 cr), NAV per unit fell 6.7% YoY on non-cash valuation inputs, and a substation fire at GPTL pulled availability just under the 99.5% target.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All seven hard checks pass (pack s.1); no dedicated review. Values vs cut-off:
- Liquidity (pack s.1): % days 98.3051 vs >= 90; Rs 10 lakh as % of average daily value 0.7713 vs < 20; least-traded day 1.9102 vs < 50 (cut-offs from `config/review_triggers.yaml`); average Rs 12.965 cr/day.
- MF-SDP: MF shareholding 4.27% (pack s.1, 2026-11-20) vs cut-off 2.5% (mf_2_5 run). The pack's fail comment lists "sdp_gt100 [cutoff: 0.2, got: nan]" with no value: a missing value, not a fail; the flag column reads 1.
- Pledge: flag 1; pledge value not_found (B `code_pledged_pct`); promoter holding 1.1133% (B `code_promoter_holding_pct`, workbook 2026-11-20).
- PSU check (context): 1 (not PSU). The soft-check list in the fail comment is all "got: nan" (workbook has no score data for the trust); not a trigger.

### KPI marks (transmission / InvIT; against the company's own guidance and trend)
Marks use `mark_rule_default` (infra). Peer comparison is left to the sub-sector agent. "Not in pack" means the comparator is not in B or the pack tables.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| DPU (`dpu`) | yes | G | Rs 4.12 per unit | Year ago Rs 4.00, +3.0%; FY27 guide Rs 16.48, "in-line with the annual DPU guidance" (kept). Last quarter not in pack. Mix: no dividend part this quarter (Q2 FY26 Rs 0.0907) | B `dpu` Q2 FY27, deck p.13, p.14; `guidance_dpu_fy27` deck p.18 |
| Capex and capitalisation (`capex_capitalisation`) | yes | n/d | not disclosed | Company gives no amount for augmentation / greenfield capex (`guidance_capex_plan_augmentation_and_greenfield`, deck p.18) | B `capex_capitalisation` Q2 FY27 (not_disclosed) |
| Project wins, TBCB (`project_wins_tbcb`) | yes | A | Active bids Rs 1,24,644 cr (pipeline, not wins in the quarter) | Row is a pipeline, so no win count or cost for the quarter; no prior value in pack. Acquisition guide: add about Rs 2,000 cr of EnerGrid assets in FY27 (deck p.18); Shongtong and Luhri signed (deck p.6). Mark is a judgement: pipeline large, wins not stated | B `project_wins_tbcb` Q2 FY27, deck p.10; `guidance_acquisitions_fy27` |
| System availability (`availability`) | yes | A | 99.37% (transmission, revenue-weighted) | Company target "sustain 99.5%+" (deck p.18): 0.13 pp below (d 99.5 - 99.37). Cause: GPTL fire on 8-Aug-26, full operations by May 2027 (deck p.11). Last quarter and year ago not in pack | B `availability` Q2 FY27, deck p.11; `guidance_availability_target` |
| Leverage (`leverage`) | yes | G | Net debt/AUM 60.4% | Inside the 70% cap (deck p.3); mgmt raises capital at 64-65% and has no plan now (call p.8). Last quarter and year ago not in pack, so direction unknown | B `leverage` Q2 FY27, deck p.6; `guidance_leverage_ceiling_and_capital_raising` |
| Reported revenue (`reported_revenue`) | no | A | Rs 1,315 cr | Year ago Rs 827 cr, +59.0%; last quarter Rs 1,087 cr (screener Jun 2026). Rs 443 cr is service concession accounting contribution (34% of the total, deck p.13); growth is from acquisitions (mgmt, call p.5-6). Helped by the accounting line, so A | B `reported_revenue` Q2 FY27, deck p.13; pack s.2 |
| Operational revenue (`operational_revenue`) | no | G | Rs 872 cr | Year ago +8.4% (deck p.6, p.13). Last quarter not in pack. No guidance | B `operational_revenue` Q2 FY27, deck p.6 |
| Operational EBITDA margin (`operational_ebitda_margin`) | no | A | 85.4% | Operational EBITDA Rs 782 cr (deck p.13). Year-ago margin not in pack. 782 / 872 = 89.7% (d), which does not match the printed 85.4%: see Data gaps | B `operational_ebitda_margin` Q2 FY27, deck p.6 |
| NDCF generated (`ndcf_generated`) | no | A | Rs 380 cr | Year ago Rs 363 cr, +4.7% (deck p.13). Per unit: 380 / 95.26 = Rs 3.99 vs 363 / 83.45 = Rs 4.35 (d), -8.3% on 14.2% more units (d 95.26 / 83.45). Total up, per unit down | B `ndcf_generated` Q2 FY27, deck p.13, p.14 |
| Net debt / AUM (`net_debt_to_aum`) | no | G | 60.4% | Same row as `leverage` | B `net_debt_to_aum` 30-Sep-26, deck p.6, p.16 |
| Average cost of debt (`avg_cost_of_debt`) | no | A | 7.46% | No guidance or comparator in pack; 86% of Rs 215 bn gross borrowing is fixed-rate (deck p.16) | B `avg_cost_of_debt` 30-Sep-26, deck p.16 |
| EBITDA / interest (`ebitda_to_interest`) | no | A | 1.99x | No guidance or comparator in pack | B `ebitda_to_interest` Q2 FY27, deck p.16 |
| NAV per unit (`nav_per_unit`) | no | A | Rs 138.5 | Year ago Rs 148.4, -6.7% (d 138.5 / 148.4 - 1). Mgmt: about 50% of the fall is the risk-free rate, 25-30% the SPV tax rate, "all of these are non-cash items" (call p.8). Last quarter not in pack | B `nav_per_unit` 30-Sep-26, deck p.14 |
| Units outstanding (`units_outstanding`) | no | A | 95.26 cr | Year ago 83.45 cr: +14.2% (d), after a fundraise this year (mgmt, call p.6). Dilution flag, not a performance mark | B `units_outstanding` Q2 FY27, deck p.14 |
| Transmission availability (`transmission_availability`) | no | A | 99.37% | Same figure as `availability`; p.6 prints 99.4% (rounded) | B `transmission_availability` Q2 FY27, deck p.11 |
| Solar CUF (`solar_cuf`) | no | G | 22% | Year ago 20.9% (deck p.11); generation 562.3 MU vs 533.3 MU | B `solar_cuf` Q2 FY27, deck p.11 |
| BESS round-trip efficiency (`bess_rte`) | no | G | 88.56% | Contractual requirement 85% (deck p.11) | B `bess_rte` Q2 FY27, deck p.11 |
| Collections, transmission (`collections_transmission`) | no | A | 103% | Year ago 108%; last quarter 95% (deck p.13 chart). DSO 37 days vs 35 days Sep-25. Above 100%, below the year-ago level | B `collections_transmission` Q2 FY27, deck p.13 |

**Balance sheet:** net debt/AUM 60.4% (30-Sep-26); gross borrowing about Rs 215 bn, cash Rs 15.68 bn (deck p.16). FY27 refinancing Rs 8.5 bn (deck p.16). Direction vs last quarter not in pack.
**Cash flow:** operating cash flow not in pack (workbook CFO blank; trusts are not covered). NDCF is the cash measure: row above.
**Profit (low weight):** A. Net profit Rs 79 cr (B `code_net_profit`, screener 2026-12-09) vs Rs 39 cr year ago (+Rs 40 cr, d) and Rs 246 cr last quarter (pack s.2). EPS Rs 0.79. Mgmt: "We do not track PAT as a number" (call p.12). Interest Rs 431 cr and depreciation Rs 306 cr in the quarter (B).

### Guidance and earnings quality
- **DPU guidance: kept.** Rs 16.48 for FY27 ("in line with the annual DPU guidance", deck p.14). FY28: "Yes, most likely it will remain at least INR16.48. Will it go up or not? That decision will come in the quarter four results" (call p.12). Misses or cuts in the last four quarters: none found in the pack; earlier-quarter guidance is not in the pack, so the count is not verified.
- **Other guidance:** acquisitions of about Rs 2,000 cr in FY27 (deck p.18); about Rs 12,000 cr of EnerGrid projects under agreement over 3-4 years (call p.11); GPTL full operations by May 2027 (deck p.11). No amount is guided for capex.
- **Payout vs generation:** distribution about Rs 392 cr vs NDCF generated Rs 380 cr, so about Rs 12 cr came from reserves, leaving about Rs 510 cr (deck p.15; call p.6, via profile). The distribution table prints about Rs 396 cr (deck p.14): two deck numbers, shown not resolved. Reserve of Rs 510 cr / 392 = 1.3 quarters of distribution (d); the profile says about 1.5 quarters on its own base.
- **DPU make-up:** interest Rs 3.1878 and capital repayment Rs 0.9322; dividend nil vs Rs 0.0907 and other income Rs 0.0644 a year ago (deck p.14). Mgmt says the split follows the tax law (call p.8).
- **Revenue and one-offs:** Rs 443 cr of reported revenue is service concession accounting contribution, which the deck does not explain (deck p.13). Other income Rs 70 cr (B `code_other_income`). Screener operating profit Rs 814 cr (B `code_operating_profit`) vs deck reported EBITDA Rs 858 cr (deck p.13): two sources, deck used.
- **Profit vs cash:** PAT fell sequentially while NDCF rose year on year: mgmt says acquisition interest comes before acquired EBITDA (call p.12-13). Tax: PBT Rs 146 cr less net profit Rs 79 cr = Rs 67 cr (d).
- **Net debt direction and working capital:** net debt/AUM 60.4%; prior value not in pack. Transmission DSO 37 days (35 a year ago); solar DSO 35 days (51 a year ago); government receivable detail not in pack (deck p.13).

### Return since the last rebalance
-6.1% (2026-09-16 to 2026-12-03), -12.8 pp vs benchmark (pack s.3, `returns_SCTR_0005.csv`). Contribution to the portfolio -0.32 pp. Split: sub-sector -9.2 pp, stock-specific -3.6 pp; the three sub-sector peers returned -2.5%. Dated cause of the stock-specific part: no cause found. The two news items in the window are positive or neutral (Rajasthan BESS COD 2026-10-27; SPV amalgamation withdrawn 2026-10-29), and the Q2 results and NAV fall came on the 2026-11-06 call; none can be tied to the move from the pack.

### The story
1. **Investment hypothesis.** Management (call p.12): "once we have increased the DPU, we have a fairly good confidence that we will be able to maintain it for a few years". Street: no broker report this quarter (pack s.6). What has to be true: NDCF per unit supports Rs 16.48 without reserve drawdown; acquisitions are financed without leverage past the 64-65% zone; availability returns to 99.5% as GPTL is restored.
2. **Catalysts.** DPU decision for FY28 at the Q4 FY27 board meeting (call p.12). GPTL full operations by May 2027 (deck p.11). About Rs 2,000 cr of EnerGrid assets in FY27 (deck p.18). Shongtong COD Q4 FY29 and Luhri COD Q3 FY30 (deck p.6). The Rajasthan BESS (250 MW / 500 MWh) is commissioned (COD 2026-10-27, news pack s.8).
3. **Risks, ranked.** (a) Distribution cover: NDCF Rs 380 cr vs distribution Rs 392 cr; watch NDCF per unit (Rs 3.99 now, d). (b) Leverage into acquisitions: net debt/AUM 60.4% vs the 64-65% raise zone; EBITDA/interest 1.99x. (c) NAV: Rs 138.5, sensitive to the risk-free rate (mgmt cites 6.8 to 7.2%). (d) GPTL availability: 99.37% vs 99.5% target until May 2027. (e) Collections: transmission 103% vs 108% a year ago. (f) BESS competition: mgmt has stopped bidding on aggressive utility-scale BESS (call p.9, p.14).
4. **QS vs marks.** QS 8.0 (previous 8.5, as of 2026-12-01), built on 2 of 6 dimensions (MGS, RSS, BOS, BRS are NA); news positive 8 (previous 7), news negative 8 (previous 10). Where QS and marks agree: no news-driven concern and no red mark. The QS says nothing on distribution cover or the NAV fall, since concall and broker scores are absent, so QS does not test the points in risks (a) and (c).
5. **Bear case not captured by marks.** Units rose 14.2% and NDCF per unit fell 8.3% (d) while DPU rose 3.0%: the payout is being held by drawing reserves, not by per-unit cash growth. Rs 443 cr of revenue (34%) is an accounting line without a deck explanation. Not in any source: the unit price on the date of the deck (needed for yield), the investment-manager fee terms, and the capex amount.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: distribution yield on DPU and price vs NAV per unit; cross-check: EV/EBITDA (TTM) and remaining concession life. Not used: P/E and P/B on workbook equity (profile).
- Market cap Rs 18,663 cr (screener, 2026-12-09, pack C). Implied unit price Rs 195.9 (d 18,663 / 95.26 units; unit price itself is not in the pack).
- Price vs NAV: 195.9 / 138.5 = 1.41x (d); NAV is dated 30-Sep-26, price 2026-12-09.
- Yield on the FY27 DPU guide: 16.48 / 195.9 = 8.4% (d). Screener dividend yield 6.85% (pack C) counts only the dividend part of the distribution; the two figures differ and are not reconciled. The 10-year G-sec reference yield is not in the pack, so no spread is shown.
- EV/EBITDA: not_found (no net debt in the DB for trusts). EBITDA TTM Rs 3,336 cr (screener, to 2026-09-30). P/E 31.2x and P/B 2.78x are screener figures, not used by the method. `pe_median`: not_found. Concession life: not in pack.
- What the numbers ask: at about 1.4x NAV, the price assumes the NAV falls no further and that DPU keeps rising with acquisitions. Is the FY28 DPU decision likely to be above Rs 16.48 when NDCF per unit fell in the quarter?
- Shareholding (2026-11-20 vs 2026-08-31, pack s.1): promoter 1.11% (0.00 pp), MF 4.27% (-0.23 pp), FII 23.92% (-2.69 pp). Street counts: none (no broker report).

### Data gaps
- Gaps this cycle (pack): S3 concall summary absent (screener transcript used); no broker report; S3 PPT absent (screener PPT text used).
- B: `capex_capitalisation` not_disclosed; `code_eps_ltm`, `code_net_income_ltm`, `code_pledged_pct` not_found.
- `project_wins_tbcb` holds the bid pipeline (Rs 1,24,644 cr), not wins in the quarter.
- Operational EBITDA margin 85.4% (deck p.6) does not equal 782 / 872 = 89.7% (d); printed number used, basis unclear.
- Solar CUF: B row is the Q2 FY27 column (22%); deck p.6 prints 20.9%, which is the Q2 FY26 column (B note).
- Prior-quarter values for DPU, availability, leverage, NAV, cost of debt and EBITDA/interest are not in the pack; trend marks rest on year-ago values and guidance.
- Net debt for EV/EBITDA, unit price, 10-year G-sec, concession life, investment-manager fees: not in pack.
- No `profile_may_be_stale` row in B.

## Lens: infra
**Role:** held (start weight 5.32%). **Sub-sector:** transmission (review group: networks).
**Theme fit:** Infra: passes the sub-sector inclusion test. Transmission is about 76% of operating AUM (d 245,635 / 324,959, Rs mn), solar about 20% and BESS about 4% (deck p.21, p.22; profile). Operating AUM is used as the share base because revenue is not split by segment in the deck.
**Rule result:** HOLD because none of the EXIT or HOLD-REVIEW lines fired: no red core KPI (DPU G, leverage G, availability A, project wins A, capex n/d), all hard checks pass, theme fit holds, no governance event in the pack, and this is the setup quarter with no last-quarter watch items. **Call: HOLD**
**Why:** DPU is on its FY27 guide with leverage inside its stated limits, and the assets are contracted.
**Main worry:** the Rs 392 cr payout above Rs 380 cr NDCF, with NDCF per unit down 8.3% (d) on 14.2% more units.
**Next-quarter triggers (from break_signals):**
1. Q3 FY27 NDCF generated below distribution again, reserve (about Rs 510 cr) falling further, or FY27 DPU below Rs 16.48: KPI `ndcf_generated` (shared: no) and `dpu` (shared: yes); Q3 FY27 results (date not in pack), and the Q4 FY27 board decision on FY28 DPU -> REVIEW.
2. Net debt/AUM at or above 64% (mgmt's raise zone, call p.8) or EBITDA/interest below 1.99x: KPI `leverage` (shared: yes), `ebitda_to_interest` (shared: no); Q3 FY27 results. Above the 70% cap (deck p.3) -> EXIT; the other two -> REVIEW. Because `leverage` is shared, an EXIT here would need a D-item at the portfolio stage.
3. Transmission availability below 99.5% at Q4 FY27 (GPTL full operations due May 2027), or transmission collections below 100%: KPI `availability` (shared: yes), `collections_transmission` (shared: no); Q4 FY27 results -> REVIEW.
**Thesis:** proposed. Drivers: (1) DPU held at or above Rs 16.48, KPI `dpu`; (2) NDCF covers distribution, KPI `ndcf_generated`; (3) leverage stays inside 64-65% with acquisitions added, KPI `leverage`; (4) availability back to 99.5% or more, KPI `availability`. Kill criteria: FY27 DPU cut below Rs 16.48; net debt/AUM above the 70% cap; transmission no longer the majority of operating AUM (76% now, d). Proposed new thesis: not needed.
