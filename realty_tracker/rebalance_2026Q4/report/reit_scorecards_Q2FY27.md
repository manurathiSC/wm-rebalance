# SCTR_0010 Realty Tracker: REIT scorecards, Dec-26 rebalance (Q2 FY27)

> **Read [reit_decisions_Q2FY27.md](reit_decisions_Q2FY27.md) first.** That page has the calls and the decisions. This file is the evidence behind them: one card per REIT, all in the same layout.

**Suggestions only. The manager decides. No weights are suggested.**

- **Scope:** the 6 REITs, 41.2% of the basket at the 16-Sep-2026 rebalance (6.87% each). The developers are in [developer_scorecards_Q2FY27.md](developer_scorecards_Q2FY27.md).
- **Units and periods:** Rs crore; Q2 FY27 is the quarter to 30-Sep-2026. Prices run from 16-Sep to 1-Dec-2026.
- **Marks:** 🟢 / 🟡 / 🔴 per `realty_tracker/CLAUDE.md` § "REIT mark rules". "Fundamental" rows are NOI, DPU, occupancy, leasing, balance sheet, growth and guidance. Price, yield, news, liquidity and QS are context.
- **Source problems** are in [data_qa_Q2FY27.md](data_qa_Q2FY27.md) (DQ-40 onwards).

## Inputs

| Block | Source (frozen in `data/`) | As of |
|---|---|---|
| Q2 FY27 results, all 6 REITs | Earnings decks, press releases, databooks and call transcripts from company IR pages and NSE, frozen in `data/filings/<TICKER>/` (41 PDFs for NXST, EMBASSY and BIRET; 36 for MINDSPACE, BAGMANE and KRT). Extracted values with file, page and date: `reit_q2_trend_guidance_A_2026-12-04.csv` (MINDSPACE, BAGMANE, KRT) and `…_B_…` (NXST, EMBASSY, BIRET). | 30-Sep-2026; calls 28-Oct to 3-Nov |
| Earlier decks | `data/ppt/` (Embassy and BIRET Q2 earnings decks; KRT and NXST investor-day decks; Mindspace and Bagmane Q1) | as tagged (DQ-40) |
| Prices | Tickertape daily closes, cross-checked with `sc_holdings_drifted_weight` (`prices_reits_key_points.csv`) | 16-Sep → 1-Dec-2026 |
| News and brokers | finlens and DB `news_themes` / `broker_report_documents` | news to 2-Dec. **Brokers are stale:** only Q4 FY26 notes, plus BOB on KRT (25-Sep). The Morgan Stanley BIRET downgrade is known from news. |
| Liquidity | `liquidity_check.avg_liq_in_cr` (31-Aug → 30-Nov-2026) | 30-Nov-2026 |
| QS | S3 `score_2026-12-01` | 2026-12-01; news-only (2 of 6 dimensions) or NA for every REIT, so **not comparable** with developer QS (DQ-50) |

**Gaps:**
- **No Sep-26 watch items exist for any REIT.** The Sep-26 rationale rows are blank, so delivery against watch items can't be scored this cycle. The "Next quarter" blocks below become the Mar-27 watch items.
- **`rebal_data_bank` still has no REIT rows**, so the market-cap-rank rule can't be applied to REITs.
- **Same-store NOI** is not disclosed for NXST, KRT, Embassy or Bagmane.
- **Bagmane** listed in May-26, so it has no YoY comparison yet.

## Side-by-side comparison (Q2 FY27)

Cards are ordered weakest first.

| KPI | [NXST](#nxst-hold) | [BIRET](#biret-hold) | [EMBASSY](#embassy-hold) | [BAGMANE](#bagmane-hold) | [KRT](#krt-hold) | [MINDSPACE](#mindspace-hold) |
|---|---|---|---|---|---|---|
| **Call** | HOLD (weakest on growth) | HOLD (weakest on market signals) | HOLD | HOLD | HOLD | HOLD |
| NOI YoY | 🟡 +7.8% (same-store n/d) | 🟢 +50.6%; same-store +7.8% | 🟢 +15.3% | – no YoY yet; H1 = 50% of IPO projection | 🟢 +15.4% | 🟢 +31.9%; same-store +16.8% |
| DPU YoY (Q2 DPU, Rs) | 🟡 +7.7% (2.367) | 🟢 +8.6% (5.70) | 🟢 +8.6% (7.07) | – 1.55 (maiden 1.50) | 🟢 +10.4% (1.723) | 🟢 +14.4% (6.67, flat QoQ) |
| Occupancy | 🟢 97% leased (trading 94%, −1.3 pp) | 🟢 93% committed (+3 pp) | 🟡 90% by area, flat (93% by value) | 🟢 99.0% committed | 🟢 94% by value (+2 pp) | 🟢 96.1% excl. acquisitions; 93.8% incl. |
| Leasing & spread | 🟢 tenant sales +13%; 25% spread | 🟢 1.6 msf at 16% | 🟡 1.5 msf; **spread 5%** (27% a year ago) | 🟡 1.2 msf; MTM 9% | 🟢 0.8 msf; 24% spread¹ | 🟢 1.6 msf; 24% spread |
| LTV / cost of debt | 🟢 18% / 7.2% | 🟢 28.7% / 7.3% (87% floating) | 🟢 30% / 7.33% | 🟢 4% / 7.4% (100% floating) | 🟢 18% / 7.2% | 🟢 29.1% / 7.43% (guided +25 bp) |
| Growth | 🟢 ⚠ Diamond Plaza 355 cr² | 🟡 Delphi units; sponsor pipeline | 🟢 Chennai block delivered, 100% let | 🟡 Cosmos due Q3-Q4; solar slipped | 🟡 2 deliveries due H2; no deal | 🟢 Madhapur 1.5 msf delivered, 100% pre-let |
| FY27 guide · status | 🟢 DPU 9.8-10.0 · maintained (H1 49%) | 🟡 no DPU guide; **target LTV cut** 35 → 32.5% | 🟢 DPU 27.0-28.6 · maintained (H1 48%) | 🟡 IPO projection ≈ 6.16/unit · not restated (H1 50%) | 🟡 IPO projection ≈ 7.04/unit · not restated (H1 49%); exit occupancy softened | 🟡 no number ("north of 10%" kept); cost-of-debt guide +25 bp |
| **Fundamental 🔴 / 🟡** | 0 / 2 | 0 / 2 | 0 / 2 | 0 / 3 | 0 / 2 | 0 / 1 |
| Yield at 1-Dec (low weight) | 🟡 6.00% | 🟢 7.19% | 🟢 6.71% | 🟡 5.88% | 🟡 6.20% | 🔴 5.39% |
| Price vs REIT sleeve | 🟡 −1.4 pp | 🔴 −3.1 pp | 🟡 −0.4 pp | 🟡 −0.2 pp | 🟢 +2.0 pp | 🟢 +3.1 pp |
| Total return incl. Q2 DPU | −3.8% | −5.2% | −2.5% | −2.6% | −0.2% | +0.7% |
| News & brokers | 🟡 CEO change; ICICI Accumulate (May, stale) | 🔴 Morgan Stanley to Underweight (12-Oct) | 🟡 SEBI advisory (closed) | 🟡 no coverage | 🟡 BOB Hold, TP 122 | 🟡 no negatives; coverage stale |
| Liquidity (ADTV) | 🟡 8.4 cr | 🟢 15.8 cr | 🟢 32.3 cr | 🟡 9.2 cr | 🟢 36.6 cr | 🟡 14.9 cr |
| QS (dimensions) | 9.0 (2/6) | 7.5 (2/6) | 9.0 (2/6) | NA | NA | 9.0 (2/6) |

1. **KRT spreads** are on gross rents including fit-out and car park (DQ-49).
2. **Diamond Plaza:** "expected to close soon" on 3-Nov; the 24-Nov closing is known from news only.

- **Yield** = Q2 DPU × 4 ÷ 1-Dec close.
- **Total return** adds back the Q2 DPU, whose record date (31-Oct to 6-Nov) falls in the window.
- **Not like-for-like:** occupancy bases differ between REITs (DQ-43).

## Model eligibility checks (reported for every stock)

Source: the model workbook `summary_data_2026-12-05-16-15-54_model_final.xlsx`, sheet `model_values`, model date 2026-12-02 (frozen as `data/model_eligibility_2026-12-02_run-2026-12-05.csv`). ✓ = 1 (pass), ✗ = 0 (fail). **Eligible** = every hard check passed. PTT is read as "permitted to trade". **4 of 6 pass.**

| Stock | Trading | PTT | ASM | GSM | Liquidity | Pledge | MF / SDP | **Eligible** | Hard-check fail reason (value vs cut-off) | All issues: count and items with data |
|---|---|---|---|---|---|---|---|---|---|---|
| EMBASSY | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | sdp_gt100 nan vs 0.2 | 18 (all "nan": missing data) |
| MINDSPACE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | sdp_gt100 nan vs 0.2 | 19 (all "nan": missing data) |
| BIRET | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | **✗** | sdp_gt100 nan vs 0.2; promoter_pledged 90 vs 39.4; pledged_shareholding 17.4 vs 17.1 | 21: promoter_pledged 90 vs 39.4, pledged_shareholding 17.4 vs 17.1; 19 "nan" |
| KRT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | sdp_gt100 nan vs 0.2 | 17 (all "nan": missing data) |
| NXST | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | **✗** | sdp_gt100 nan vs 0.2; promoter_pledged 99.9 vs 39.4; pledged_shareholding 21.6 vs 17.1 | 21: promoter_pledged 99.9 vs 39.4, pledged_shareholding 21.6 vs 17.1, ltg_score 0.608 vs 0.639; 18 "nan" |
| BAGMANE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | sdp_gt100 nan vs 0.2 | 19 (all "nan": missing data) |

"All issues" also counts soft score items (quality, STG, value, growth against cut-offs), which do not change **Eligible**. The count is the model's own; the items listed are those with data. Full comment text is in the CSV.
- **REITs:** "nan" means the model cannot compute the measure (no EPS, ROE or forward PE for a trust); it is missing data, not a failed test. **BIRET and NXST fail the pledge check** (sponsor units shown as pledged: BIRET 90.0% of sponsor holding / 17.4% of units; NXST 99.9% / 21.6%; cut-offs 39.4% / 17.1%). See DQ-96.

## Price since the last rebalance (16-Sep → 1-Dec-2026)

| REIT | Close 16-Sep | Close 1-Dec | Price return | vs Nifty Realty | vs REIT sleeve | Contribution | Max drawdown | Total return incl. Q2 DPU |
|---|---|---|---|---|---|---|---|---|
| NXST | 166.46 | 157.79 | −5.21% | −23.0 pp | −1.4 pp | −0.36 pp | −7.2% (1-Oct → 29-Oct) | −3.79% (DPU 2.367, record 6-Nov) |
| BIRET | 340.28 | 316.95 | **−6.86%** | −24.7 pp | **−3.1 pp** | −0.47 pp | **−10.5%** (16-Sep → 23-Oct) | −5.18% (5.70, 5-Nov) |
| EMBASSY | 439.58 | 421.43 | −4.13% | −21.9 pp | −0.4 pp | −0.28 pp | −7.3% (18-Sep → 3-Nov) | −2.52% (7.07, 31-Oct) |
| BAGMANE | 109.90 | 105.50 | −4.00% | −21.8 pp | −0.2 pp | −0.27 pp | −6.3% (25-Sep → 27-Oct) | −2.59% (1.55, 5-Nov) |
| KRT | 113.17 | 111.22 | −1.72% | −19.5 pp | +2.0 pp | −0.12 pp | −4.2% (22-Sep → 28-Oct) | −0.20% (1.723, 6-Nov) |
| MINDSPACE | 498.78 | 495.42 | −0.67% | −18.5 pp | +3.1 pp | −0.05 pp | −6.3% (25-Sep → 29-Oct) | +0.66% (6.67, 5-Nov) |

- **Sleeve vs index:** the sleeve averaged −3.77% on price and −2.27% including the Q2 distribution, against Nifty Realty's +17.79%. On 41.2% weight it contributed −1.55 pp, against +10.6 pp from the developers.
- **Why the whole sleeve lagged:** every REIT trails the index by 18-25 pp, while the spread inside the sleeve is only ±3 pp. REITs are low-beta yield instruments and Nifty Realty is a developer-heavy price index, so compare REITs with each other.
- **Sleeve size** is set by the weighting model; this note does not suggest one.

---

## NXST: HOLD
**In one line:** the slowest grower in the sleeve. NOI and DPU are both up ~8% while the office REITs grow 9-32%, and tenant-sales growth has slowed for three quarters (19% → 17% → 13%). The balance sheet and the FY27 DPU guide are intact.

**Price:** −5.2% (−1.4 pp vs the sleeve). It fell from 164.0 to 155.8 between 19 and 29-Oct, before results, with no dated news. It recovered to 162.8 on the Diamond Plaza news and the bond raise in late November, then gave back 3%.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| NOI | 🟡 | 504 cr, +7.8% YoY (467.5); retail NOI 459 (+8%). Same-store not disclosed. Q1 was 510 (+10.8%). | Q2 deck and PR (NSE, 3-Nov) |
| DPU | 🟡 | 2.367, +7.7% YoY computed (the deck prints +8%); 359 cr = 100% of NDCF; record date 6-Nov | Q2 deck |
| Occupancy | 🟢 | Leased 97% (96.9%); **trading 94% (95.3%)** | Q2 deck |
| Consumption & spread | 🟢 | Tenant sales 3,909 cr, +13% like-for-like (H1 +15%); 0.5 msf re-leased at a 25% spread; trading density +14%; rent-to-sales 11.2% | Q2 deck |
| Balance sheet | 🟢 | LTV 18% of GAV (20% SEBI basis); cost 7.2%, down 30 bp YoY; 58% floating; Rs 6 bn 3-year bond at ~7.66% (30-Nov) | Q2 deck; news 115782 |
| Growth | 🟢 ⚠ | Diamond Plaza, Kolkata, 355 cr, fully let; "expected to close soon" on 3-Nov, closing known from news (24-Nov). Guwahati mall-and-hotel forward purchase; 2 of 6 pipeline assets in due diligence. | Q2 deck; news 115955 |
| FY27 guidance | 🟢 | DPU 9.8-10.0 maintained; H1 = 48.6% of the midpoint | Q2 call |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| NOI | 460 | 468 | 503 | 499 | 510 | 504 |
| DPU | 2.230 | 2.198 | 2.367 | 2.286 | 2.442 | 2.367 |
| Leased occupancy | 97.2% | 96.9% | 97% | 97% | 96% | 97% |
| Tenant-sales growth | 11% | 16% | 16% | 19% | 17% | **13%** |

NOI has been flat at ~500 for four quarters. DPU has risen and fallen in alternate quarters.

**FY27 guidance:**

| Guide | Set (May) | Q1 | Q2 | Status |
|---|---|---|---|---|
| DPU 9.8-10.0 | given | "That guidance holds" | holds; absorbs "at least one more rate hike" | Maintained |
| NOI 2,050-2,070 (~7%) | given | "tracking ahead… wait for another quarter" | no upgrade | Not restated (H1 49%) |
| Retail leased occupancy 98%+ | given | – (actual 96%) | – (actual 97%) | Not restated |
| Re-leasing spread 20%+ | given | – | – (H1 actual 22%) | Not restated |

**Brokers and QS:** ICICI Accumulate, TP cut 172 → 168 (May; it listed a consumption slowdown and falling occupancy as risks). QS 9.0 on news only.

**Open flags:**
- **CEO change:** new MD & CEO-designate, Siddharth Nawal (12-Oct).
- **Growth leans on acquisitions:** the Vision-2030 NOI target relies more on acquisitions (+1,125 cr) than on organic growth (+745 cr).
- **Thinnest liquidity** in the sleeve: 8.4 cr ADTV.
- **Data issues:** portfolio count (DQ-46) and a mislabelled news item (DQ-47).

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** if Q3 NOI or DPU growth is below +5% YoY, tenant-sales growth falls below +10%, or trading occupancy falls below 93%.
- **Also watch:** whether Diamond Plaza closes, and the effect of the CEO handover.

**Sources:** NXST Q2 and Q1 FY27 PR and deck (NSE), Q2 call transcript, in `data/filings/NXST/`; investor-day deck `957725ac…`. Per-row pages are in CSV B.

---

## BIRET: HOLD
**In one line:** operating delivery is green on every row: DPU up five quarters running, occupancy +4 pp in a year, a 16% spread. It is the weakest REIT on **market signals**: worst price, the only downgrade, 87% floating-rate debt.

**Price:** −6.9% (−3.1 pp vs the sleeve; max drawdown −10.5%). It fell 7% from 6-Oct to 23-Oct; Morgan Stanley downgraded it to Underweight on 12-Oct (TP 340 → 330), citing "weak acquisition-led growth and leverage risks" (news 104761). The timing matches; causation is not proven.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| NOI | 🟢 | 767.2 cr, +50.6% headline; **same-store +7.8%**. The rest is Ecoworld and GBKC Floors. Excludes the equity-accounted North Commercial Portfolio (DQ-42). | PPT `a7e65833…` p18-19 |
| DPU | 🟢 | 5.70, +8.6% YoY (5.25); 470 cr; record date 5-Nov; 30% of DPU paid as dividend | p8, p21; PR |
| Occupancy | 🟢 | Committed 93% (+3 pp YoY). N2 fell from 96% to 92%; Pavilion Mall is at 70%. | p4, p28 |
| Leasing & spread | 🟢 | 1.60 msf (1.08 new + 0.53 renewals) + 0.6 msf of early commitments, at a **16% spread**. Expiries of 1.44 msf exceeded new leasing, but leased area rose 168 ksf QoQ. ~40% of FY28 expiries are already committed. | p4-5, p28, p31; call |
| Balance sheet | 🟢 | LTV 28.7% consolidated (26.7% excl. shareholder instruments; DQ-41); cost 7.3%; **87% floating**, with a 25 bp repo increase "expected" to hit after Q2 | p23, p34 |
| Growth | 🟡 | 4 Delphi (Powai) units, 75.2 cr, completing Q3; the Godrej BKC floors JV closed 29-Sep. Sponsor pipeline: Bluegrass Pune 2.0 msf, Waterstones Mumbai 1.4 msf, North Commercial consolidation 3.3 msf. | p4, p10; news 101600 |
| FY27 guidance | 🟡 | No FY27 DPU or NOI guide. **Target LTV cut from 35% to 32.5%** at Q2 (tighter, which is good for risk). Exit occupancy "~96%", worded more softly. | calls |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| NOI | 498.6 | 509.4 | 540.4 | 742.9 | 756.6 | 767.2 |
| DPU | 5.25 | 5.25 | 5.40 | 5.50 | 5.60 | 5.70 |
| Committed occupancy | 89% | 90% | 92% | 93% | 93% | 93% |
| Leasing (msf) | 0.65 | 0.59 | 1.2 | 1.6 | 1.1 | 1.6 |

The NOI step in Q4 FY26 is the Ecoworld acquisition.

**FY27 guidance:**

| Guide | Set (Q4) | Q1 | Q2 | Status |
|---|---|---|---|---|
| DPU | "not giving any guidance per se" | 15% embedded growth; 7-8% framework | 15% line dropped from the deck | Not given / not restated |
| Exit occupancy | ~96% | "96%, 97%" | "hopeful… ZIP code of about 96%" | Maintained, softer wording |
| Dividend share of DPU | 25% | "early 20s" | ~40% within 2-3 quarters | Raised |
| Target LTV | 35% | 35% | **32.5%** (spare borrowing capacity 50 → 43 → 34 bn) | Cut (more conservative) |

**Brokers and QS:** Morgan Stanley Underweight (12-Oct; news only). QS fell from 9.0 to 7.5 (news only).

**Open flags:**
- **Floating-rate debt:** 87% floating, with a rate rise flagged in the deck itself.
- **Three LTVs** are shown in the deck (DQ-41).
- **Weak spots:** Pavilion Mall at 70%; N2 down 4 pp QoQ.

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** on any of these:
  - Q3 DPU below 5.70, or same-store NOI growth below +5%
  - committed occupancy below 92%
  - consolidated LTV above 32.5%, its own new cap
  - a second broker downgrade

**Sources:** Q2 earnings deck `a7e65833…`; Q4 FY26 to Q2 FY27 PRs, decks and transcripts in `data/filings/BIRET/` (CSV B).

---

## EMBASSY: HOLD
**In one line:** the cleanest P&L in the sleeve (record DPU, NOI +15%, guide on track). But its **re-leasing spread has collapsed** (27% → 11% → 5% over the last year), and occupancy has been stuck at 90% for five quarters against a 92-93% guide.

**Price:** −4.1% (−0.4 pp vs the sleeve). It fell 2.8% on 21-Oct with no dated news. Part of the 28-Oct → 3-Nov dip is the 7.07 distribution going ex-dividend (record date 31-Oct).

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| NOI | 🟢 | 1,069 cr, +15.3% YoY (927); same-store n/d | PPT `bb6d9d24…` p3, p7, p31 |
| DPU | 🟢 | 7.07, +8.6% YoY computed (6.51; the deck prints +9%); 670 cr; record date 31-Oct | p7, p32 |
| Occupancy | 🟡 | **90% by area, flat YoY**; 93% by value (94% in March). Pune 62%, Bengaluru 94%. | p19; databook |
| Leasing & spread | 🟡 (was 🟢) | 1.5 msf, 17 deals, 85% GCC; new leases 9% above market. **Re-leasing spread 5% on 847k sf** (Q2 FY26 27%, Q1 FY27 11%); H1 6% vs 31%; renewal spread 7%. The earnings deck shows only the 9% premium; the spread is in the databook. Rule: spread < 10% → 🟡. | p6, p11, p17; databook p6 |
| Balance sheet | 🟢 | LTV 30% (net debt / GAV); cost 7.33%; raised 2,050 cr at 7.14%, including the first trust-level bank NCD at 6.97% | p7, p33-34 |
| Growth | 🟢 | 0.6 msf Chennai block delivered, 100% let; 0.5 msf TechVillage block pre-leased at 15% above market; FIFC retail units 48.3 cr; 5.6 msf pipeline ~67% pre-leased | p9, p11, p24-27 |
| FY27 guidance | 🟢 | DPU 27.00-28.60 and NOI 4,150-4,350 maintained (H1: 48% / 49% of the midpoint); occupancy by area 92-93% maintained, including Pune | p10; Q2 call |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| NOI | 872 | 927 | 985 | 976 | 1,020 | 1,069 |
| DPU | 5.80 | 6.51 | 6.47 | 6.50 | 6.31 | 7.07 |
| Occupancy by area / by value | 88% / 91%* | 90 / 93 | 90 / 94 | 90 / 94 | 90 / 93 | 90 / 93 |
| Leasing (msf) | 2.0 | 1.5 | 1.1 | 1.8 | 1.3 | 1.5 |
| Re-leasing spread | – | 27% | – | – | 11% | **5%** |

\* Q1 FY26 by-value occupancy is read from a chart (medium confidence).

**FY27 guidance:**

| Guide | Set (Q4) | Q1 | Q2 | Status |
|---|---|---|---|---|
| DPU 27.00-28.60 | given | maintained | maintained (H1 48%) | Maintained |
| NOI 4,150-4,350 | given | maintained | maintained (H1 49%) | Maintained |
| Occupancy by area 92-93% | given | maintained | maintained (actual 90%) | Maintained, but H2 needs +2-3 pp |
| Occupancy by value 95-96% | given (press release) | – | – | Not restated (actual 93%) |

The old review wrote the occupancy guide as "90% → 92%"; the PDF says 92-93% by area.

**Brokers and QS:** Q4 FY26 notes only (Buy / Buy / Accumulate, Apr-26, stale). QS 9.0 on news only.

**Open flags:**
- **Spread collapse:** the falling re-leasing spread contradicts "MTM potential 14%" on expiries to FY30. Ask whether Q2's re-leased space was concentrated in weaker micro-markets (Pune).
- **Governance:** SEBI found no disqualification in the sponsors' "fit and proper" complaints. It issued advisory letters to the Manager and the Trustee over an undisclosed EOW chargesheet, since corrected (news 102587/102858, 30-Sep). This is closed but governance-sensitive.
- **Concentration:** Bengaluru is 75% of GAV; Embassy Business Hub Phase 2 is only 23% pre-leased.

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** if the re-leasing spread stays below 10% **and** occupancy by area is still 90%, or if the H2 DPU pace falls below the 27.00 low end of the guide (H2 needs ≥ 13.62), or if LTV rises above 32%.

**Sources:** Q2 earnings deck `bb6d9d24…`, Q2 databook and transcript, and Q4 FY26 to Q1 FY27 filings in `data/filings/EMBASSY/` (CSV B).

---

## BAGMANE: HOLD
**In one line:** the best-quality numbers on paper (99% occupancy, LTV 4%, H1 on track with the IPO projections). But it has only two quarters of history: no YoY figures, no broker coverage, and a falling re-leasing spread (16% → 9%).

**Price:** −4.0% (−0.2 pp vs the sleeve).

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| NOI | – (YoY not possible yet) | 684.4 cr at an 89% margin, including a one-off 16.8 cr (667.6 without it). Q1 was 660.5 (an unaudited full-quarter estimate). **H1 = 50.3% of the FY27 IPO projection** (26,758 mn). | Q2 PR, deck, databook (2-Nov) |
| DPU | – (no YoY) | 1.55 (Q1 maiden 1.50); 527 cr; record date 5-Nov. **H1 distributions = 49.5% of the IPO projection** (≈ 6.16 per unit for FY27). | Q2 deck; IPO offer document |
| Occupancy | 🟢 | Committed 99.0% (98.7% Jun-26; 97.9% Jun-25); WALE 6.1 years (6.8) | Q2 deck |
| Leasing & spread | 🟡 (was 🟢) | 1.2 msf (0.6 pre-leasing); **MTM 9% on 0.5 msf** (Q1: 16%). Spread < 10% → 🟡. | Q2 databook |
| Balance sheet | 🟢 | LTV 4% (net debt / GAV); cost 7.4%; **100% floating** | Q2 deck |
| Growth | 🟡 | Cosmos-Ceres due Q3, Cosmos-Aurora Q4 (60% pre-let). The 72.5 MW solar plant **slipped from Q2 to Q3**; balance cost Rs 0.7 bn (settles DQ-45). 607 hotel keys by FY29; ROFO 47.2 msf. | Q2 deck |
| FY27 guidance | 🟡 | IPO projections: "intent is to track" (Q1), not restated at Q2; H1 is on pace (~50%). New at Q2: NOI margin 88-90% and FY27 tax 16-17% of NOI. | Q1 and Q2 calls |

**Trend:** NOI 660.5 → 684.4; DPU 1.50 → 1.55; leasing 0.26 → 1.2 msf. Committed occupancy: Jun-25 97.9%, Dec-25 98.8%, Jun-26 98.7%, Sep-26 99.0%. Nothing else exists before listing.

**Brokers and QS:** no broker coverage; QS NA.

**Open flags:**
- **Thin free float:** 17.19% (the sponsor holds 82.81%); liquidity 9.2 cr ADTV; an OFS could pressure the price.
- **Concentration and rates:** 100% Bengaluru; 100% floating-rate debt.
- **Q1 base:** Q1 NOI is an unaudited estimate; the statutory Q1 covers only 8-May to 30-Jun (DQ-44).
- **Rationale still unapproved:** the draft below is updated with Q2.

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** on any of these:
  - Q3 DPU below 1.50
  - committed occupancy below 97%
  - Cosmos-Ceres slipping past Q3
  - H2 distributions running more than 5% below the IPO projection
  - a sponsor OFS

**Sources:** Q1 and Q2 FY27 PR, deck, databook and transcripts, the IPO offer document, in `data/filings/BAGMANE/` (CSV A).

---

## KRT: HOLD
**In one line:** steady compounding: NOI +15%, DPU up every quarter since listing, occupancy rising, LTV 18%. The soft spots: the Q2 call no longer referred to the IPO projections, and the exit-occupancy guide was trimmed.

**Price:** −1.7% (+2.0 pp vs the sleeve, second best).

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| NOI | 🟢 | 1,140.4 cr, +15.4% YoY (988.1); same-store n/d | Q2 deck, PR (3-Nov) |
| DPU | 🟢 | 1.723, +10.4% YoY computed (1.56; the company says +11%); 764 cr; record date 6-Nov | Q2 deck |
| Occupancy | 🟢 | Committed 94% by value (+2 pp YoY); 93% by area | Q2 deck |
| Leasing & spread | 🟢 | 0.8 msf (0.5 new, 0.1 renewals, 0.2 pre-leasing); re-leasing spread 25% on 0.4 msf, renewals 18%, average 24%. Spreads are on gross rents (DQ-49). | Q2 deck |
| Balance sheet | 🟢 | LTV 18% (net debt / GAV); cost 7.2%; 29% fixed | Q2 deck |
| Growth | 🟡 | Sattva Endeavour (0.7 msf, 25% pre-let) due Q3; Sattva Spectrum (0.5 msf) Q4; the CFO describes a "potential transaction" in advanced stages. No deal closed in the quarter. | Q2 deck and call |
| FY27 guidance | 🟡 | IPO projection: FY27 NDCF ≈ 7.04 per unit. "On track" at Q1; not restated at Q2. H1 = 48.6% of projected distributions. Exit occupancy 94-95% **softened** ("maybe 1% lower" after the new Bengaluru assets). | Q1 and Q2 calls; IPO extract |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| NOI | 966.3 | 988.1 | 1,040.7 | 1,053.3 | 1,111.7 | 1,140.4 |
| DPU | – (pre-listing) | 1.56 | 1.57 | 1.62 | 1.70 | 1.72 |
| Committed occupancy | – | 92% | 92% | 92% | 93% | 94% |
| Leasing (msf) | 0.9* | 0.9* | 0.6 | 1.1 | 1.4 | 0.8 |

\* Computed, low confidence.

**Brokers and QS:** BOB Capital Hold, TP 122 (25-Sep); it expects below-peer DPU growth from a limited ROFO pipeline (DQ-48). QS NA.

**Open flags:**
- **Cash tax:** it ran at ~13-13.5% of EBITDA in Q2 (a one-time tax), against a 10-12% guide.
- **NAV:** +7% YoY per the press release; the "+16-17%" figure is measured since listing.

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** if:
  - DPU falls QoQ
  - committed occupancy drops below 92%
  - H2 distributions run more than 5% below the IPO projection
  - LTV rises above 25% without an NOI-accretive acquisition

**Sources:** Q2 FY26 to Q2 FY27 decks, PRs and transcripts, and the IPO projections extract, in `data/filings/KRT/` (CSV A); investor-day deck `1c266201…`.

---

## MINDSPACE: HOLD
**In one line:** the strongest operator in the sleeve: NOI +32% (same-store +17%), DPU +14%, a 24% spread, 1.5 msf delivered 100% pre-let. The catches are valuation (the lowest yield, 5.4%), a DPU flat for two quarters, and debt costs set to rise.

**Price:** −0.7%, the best in the sleeve (+3.1 pp).

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| NOI | 🟢 | 836.1 cr, +31.9% YoY (633.9); **same-store +16.8%** | Q2 deck, PR (2-Nov) |
| DPU | 🟢 | 6.67, +14.4% YoY (5.83); **flat QoQ** (Q1 6.67); 441.5 cr; record date 5-Nov | Q2 deck |
| Occupancy | 🟢 | Committed 96.1% excluding H1 acquisitions, 93.8% including them; 94.6% like-for-like a year ago (basis conflict, DQ-54) | Q2 PR and call |
| Leasing & spread | 🟢 | 1.6 msf (0.4 re-let, 0.8 new/vacant, 0.5 pre-lease); re-leasing spread 24% on 0.5 msf; MTM potential 22.8%. After the quarter: BNP Paribas took ~0.5 msf at One Radial, Chennai. | Q2 deck; news 104873 |
| Balance sheet | 🟢 | LTV 29.1% (24.2% a year ago); cost 7.43%; 58% fixed. Cost of debt guided **up ~25 bp by FY-end**, which would take it to ~7.7% (🟡 territory). | Q2 deck and call |
| Growth | 🟢 | Madhapur B1 (1.5 msf) delivered, 100% pre-let, rent from Jan-27; 3.2 msf due by Mar-27; 0.15 msf strata bought | Q2 deck |
| FY27 guidance | 🟡 | No DPU number ("we do not give guidance, but that is what we have maintained", in reply to "north of 10%"). Exit occupancy ~97% maintained; Chennai lease-up softened to "March-April". | Q2 call |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| NOI | 616.4 | 633.9 | 671.4 | 741.9 | 788.0 | 836.1 |
| DPU | 5.79 | 5.83 | 5.83 | 6.64 | 6.67 | 6.67 |
| Committed occupancy* | 93.7% | 93.8% | 94.5% | 95.7% | 95.8% | 96.1% |
| Leasing (msf) | 1.7 | 0.8 | 1.1 | 3.5 | 0.9 | 1.6 |

\* The basis changes between quarters (DQ-54).

**FY27 guidance:**

| Guide | Set (Q4) | Q1 | Q2 | Status |
|---|---|---|---|---|
| DPU | not given | not restated | "north of 10%" maintained, qualitatively | Maintained (no number) |
| Exit occupancy, like-for-like | early-to-mid 97% | ~97% | "around the 97%-mark" | Maintained |
| Chennai lease-up | 12-month focus | ~100% by 31-Mar | "around March-April" | Softened |
| Organic NOI addition | – | Rs 17-18 bn over 3 years | maintained | Maintained |
| Cost of debt | "around these levels or marginally rise" | – | "+~25 bp by end of this financial year" | Raised (bad for DPU) |

**Brokers and QS:** Ambit Buy (Apr-26, stale). QS 9.0 on news only.

**Open flags:**
- **Valuation:** the lowest yield in the sleeve (5.39%), 🔴 on the low-weight valuation row.
- **Rising leverage:** three bond issues since 27-Aug; LTV up 5 pp in a year.

**Next quarter (Mar-27):**
- **→ HOLD-REVIEW** on any of these:
  - Q3 DPU at or below 6.67 again (a third flat quarter), or same-store NOI growth below +10%
  - committed occupancy including acquisitions below 92%
  - LTV above 32%

**Sources:** Q1 FY26 to Q2 FY27 decks, PRs and transcripts in `data/filings/MINDSPACE/` (CSV A). Corporate presentation `f31b7637…` (DQ-40).

---

## Bagmane Prime Office REIT: rationale (DRAFT for the manager; not approved; updated with Q2 FY27)

> **Draft rationale (holding added 2026-09-16).** Bagmane Prime Office REIT (NSE: BAGMANE, listed 14-May-2026 at Rs 100) adds a pure-play Bengaluru Grade A+ office portfolio to the REIT sleeve:
> - 6 parks, 19.6 msf leasable (16.6 msf completed), mainly on the Outer Ring Road and in the SBD
> - **99.0% committed occupancy** (Sep-26) and a 6.1-year WALE
> - 90% GCC, 99% foreign-MNC and 64% Fortune-500 tenants
>
> In its first full quarter (Q2 FY27) NOI was Rs 684 cr at an 89% margin (Rs 668 cr excluding a one-off), and DPU was Rs 1.55 (Q1 maiden 1.50). H1 NOI and distributions are both at ~50% of the FY27 IPO projections. Leasing of 1.2 msf re-priced 9% above expiring rents (16% in Q1). In-place rent (Rs 111 psf) is ~11% below market (Rs 124 psf).
>
> It has the lowest leverage among Indian office REITs (LTV 4%, cost of debt 7.4%, AAA-rated), and its 47.2 msf sponsor ROFO pipeline gives it the longest acquisition runway in the sleeve. It fits the theme as a listed office REIT and adds a low-leverage, high-occupancy GCC landlord to the sleeve.
>
> **What to watch:**
> 1. Distributions against the IPO projection (≈ Rs 6.16 per unit for FY27; H1 49.5%).
> 2. Delivery and leasing of Cosmos-Ceres (Q3 FY27) and Cosmos-Aurora (Q4 FY27, 60% pre-let), 1.0 msf.
> 3. Commissioning of the 72.5 MW Chitradurga solar plant (slipped from Q2 to Q3 FY27).
> 4. How the first ROFO acquisition is funded, and its effect on LTV and DPU.
> 5. Sponsor holding (82.81%) and any OFS; free float and ADTV (9.2 cr) limit liquidity.
> 6. Concentration: 100% Bengaluru, and 100% floating-rate debt.
> 7. Hotel capex (607 keys, Rs 8.4 bn balance to FY29), which is not office income.
>
> Sources: Q1 and Q2 FY27 earnings filings and transcripts, and the IPO offer document, in `data/filings/BAGMANE/` (as of 30-Sep-2026); price Tickertape 1-Dec-2026; liquidity `liquidity_check` 31-Aug → 30-Nov-2026.

---

## Changes
- **2026-12-04 (first version):** built from the Embassy and BIRET Q2 decks, KRT and NXST investor-day decks, and Q1 decks for Mindspace and Bagmane. Four REITs were "HOLD (provisional)".
- **2026-12-04 (rebuild):** Q2 FY27 earnings filings for all six REITs were frozen in `data/filings/` (77 PDFs), and the report was rebuilt in the decision-first layout: comparison table, one card per REIT, 6-quarter trends and FY27 guidance history.
  - **All provisional labels removed.**
  - **Embassy leasing 🟢 → 🟡:** the Q2 re-leasing spread is 5%, from the databook.
  - **Bagmane leasing 🟢 → 🟡:** MTM 9%.
  - **NXST NOI and DPU are now 🟡** (+7.8% / +7.7%; previously n/d).
  - **Embassy occupancy guide corrected** to 92-93%.
  - **Rules and data issues moved:** the mark rules are now in `CLAUDE.md`, and the data issues in `data_qa_Q2FY27.md` (DQ-40 onwards).
