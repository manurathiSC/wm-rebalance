# SCTR_0010 Realty Tracker: developer candidates, Dec-26 rebalance (Q2 FY27)

> **Read [candidates_decisions_Q2FY27.md](candidates_decisions_Q2FY27.md) first.** That page has the shortlist and the decisions. This file is the evidence: the model's eligibility checks, a comparison with Brigade, and one card per name examined in depth.

**Suggestions only. The manager decides. Add / hold / remove only; no weights are suggested.**

- **Scope:** 21 residential and commercial developers in the candidate universe. The 5 strongest on first screen were examined in depth: LODHA, OBEROIRLTY, MAHLIFE, SUNTECK, MAXESTATES.
- **Comparison point:** Brigade, the weakest developer holding (HOLD-REVIEW, five 🔴 marks; see [developer_scorecards_Q2FY27.md](developer_scorecards_Q2FY27.md)).
- **Rules:** marks follow `realty_tracker/CLAUDE.md` § "Developer mark rules", with the **proposed D4 rules shown alongside** where they differ. Data problems are in [data_qa_Q2FY27.md](data_qa_Q2FY27.md) (DQ-70 onwards).
- **Units:** Rs crore, Q2 FY27 (quarter to 30-Sep-2026), unless stated.

## Inputs

| Block | Source | As of |
|---|---|---|
| Model eligibility checks | Model workbook `summary_data_…_model_final.xlsx`, sheet `model_values`; frozen as `data/model_eligibility_2026-12-02_run-2026-12-05.csv` | model date 2026-12-02 |
| Deep data for the 5 names | Company decks, results, transcripts and filings (52 PDFs frozen in `data/filings/<TICKER>/`); extracted values with source: `candidates_dev_deep_2026-12-04.csv` | to 30-Sep-2026 |
| Other 16 names | Frozen Q2 decks in `data/ppt/`, finlens concalls, brokers and news (pulled 2026-12-03) | Q2 FY27 |

**Gaps:**
- **finlens was unreachable on 7-Dec,** so the deep data comes from company filings and decks, plus a few web sources marked secondary. About a quarter of the CSV's rows have no value (confidence NONE).
- **No QS for any candidate.** Pull it for the names the manager shortlists.
- **ADTV** in the universe CSV is blank (DQ-70); the model's `avg_liq_in_cr` is used.
- **Collections-lag test** and cash flow after land are shown for the 5 deep names only.

## 1. Gate: the model's eligibility checks

The model's hard checks are the manager's own screen. A fail is a decision input, not a footnote.

Source: the model workbook `summary_data_2026-12-05-16-15-54_model_final.xlsx`, sheet `model_values`, model date 2026-12-02 (frozen as `data/model_eligibility_2026-12-02_run-2026-12-05.csv`). ✓ = 1 (pass), ✗ = 0 (fail). **Eligible** = every hard check passed. PTT is read as "permitted to trade". **8 of 21 pass.**

| Stock | Trading | PTT | ASM | GSM | Liquidity | Pledge | MF / SDP | **Eligible** | Hard-check fail reason (value vs cut-off) | All issues: count and items with data |
|---|---|---|---|---|---|---|---|---|---|---|
| LODHA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_top100 0.732 vs 2 | 1: mf_shareholding_top100 0.732 vs 2 |
| OBEROIRLTY | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | **✗** | promoter_pledged 75.3 vs 39.4; pledged_shareholding 51 vs 17.1 | 3: promoter_pledged 75.3 vs 39.4, pledged_shareholding 51 vs 17.1, stg_score 1.06 vs 1.17 |
| SIGNATURE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 6: fy1_eps_growth_smart_est -63.8 vs -10.6, fy2_eps_growth_smart_est -59.2 vs 2.53, quality_score 0.654 vs 0.975, stg_score 0.447 vs 1.17 +2 more |
| ANANTRAJ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 4: change_3m -0.282 vs -0.186, quality_score 0.972 vs 0.975, rs1yr_score 0.69 vs 0.728, momentum_score 0.538 vs 0.686 |
| LOTUSDEV | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0.221 vs 2 | 6: mf_shareholding_gt100 0.221 vs 2, mf_shareholding_smlcap 0.221 vs 0.5, change_1m -0.077 vs -0.0542, quality_score 0.901 vs 0.975 +1 more; 1 "nan" |
| MAXESTATES | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 10: roe 0.99 vs 5.53, net_income_1y_cagr -89.8 vs -29, fy1_eps_growth_smart_est -376 vs -10.6, pe 1,734 vs 93.2 +4 more; 2 "nan" |
| EMBDL | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | **✗** | sdp_gt100 0.457 vs 0.2; promoter_pledged 54.5 vs 39.4; pledged_shareholding 24 vs 17.1 | 20: sdp_gt100 0.457 vs 0.2, sdp_smlcap 0.457 vs 0.2, promoter_pledged 54.5 vs 39.4, pledged_shareholding 24 vs 17.1 +9 more; 7 "nan" |
| MAHLIFE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 4: fy1_eps_growth_smart_est -13.6 vs -10.6, change_12m -0.276 vs -0.271, rs1yr_score 0.596 vs 0.728, momentum_score 0.553 vs 0.686 |
| GANESHHOU | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0.0001 vs 2 | 12: mf_shareholding_gt100 0.0001 vs 2, mf_shareholding_smlcap 0.0001 vs 0.5, net_income_1y_cagr -57.5 vs -29, net_income_3y_cagr -10.7 vs -9.79 +3 more; 5 "nan" |
| RUNWALENTR | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | **✗** | mf_shareholding_gt100 1.08 vs 2; sdp_gt100 0.332 vs 0.2; liq_perc_days 70, r: liq_perc_days vs 90 | 19: mf_shareholding_gt100 1.08 vs 2, sdp_gt100 0.332 vs 0.2, sdp_smlcap 0.332 vs 0.2, sdp 0.332 vs 0.2 +2 more; 13 "nan" |
| HUBTOWN | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0 vs 2; sdp_gt100 0.206 vs 0.2 | 13: mf_shareholding_gt100 0 vs 2, sdp_gt100 0.206 vs 0.2, mf_shareholding_smlcap 0 vs 0.5, sdp_smlcap 0.206 vs 0.2 +4 more; 5 "nan" |
| RUSTOMJEE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 4: roe 3.92 vs 5.53, change_12m -0.277 vs -0.271, quality_score 0.868 vs 0.975, rs1yr_score 0.595 vs 0.728 |
| KALPATARU | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | **✗** | liq_perc_days 80, r: liq_perc_days vs 90 | 17: roe 2.9 vs 5.53, pe 107 vs 93.2, pe_dist_median 3.5 vs 2.94, change_6m -0.235 vs -0.219 +6 more; 7 "nan" |
| SUNTECK | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 1.24 vs 2 | 3: mf_shareholding_gt100 1.24 vs 2, quality_score 0.935 vs 0.975, rs1yr_score 0.679 vs 0.728 |
| PURVA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0.0681 vs 2; sdp_gt100 0.214 vs 0.2 | 12: mf_shareholding_gt100 0.0681 vs 2, sdp_gt100 0.214 vs 0.2, mf_shareholding_smlcap 0.0681 vs 0.5, sdp_smlcap 0.214 vs 0.2 +4 more; 4 "nan" |
| RAYMONDREL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0.0004 vs 2 | 6: mf_shareholding_gt100 0.0004 vs 2, mf_shareholding_smlcap 0.0004 vs 0.5, quality_score 0.882 vs 0.975; 3 "nan" |
| DBREALTY | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0.125 vs 2 | 18: mf_shareholding_gt100 0.125 vs 2, mf_shareholding_smlcap 0.125 vs 0.5, roe 1.18 vs 5.53, net_income_3y_cagr -62.4 vs -9.79 +9 more; 5 "nan" |
| AGIIL | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0 vs 2 | 9: mf_shareholding_gt100 0 vs 2, mf_shareholding_smlcap 0 vs 0.5, value_score 0.448 vs 0.493; 5 "nan" |
| TARC | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 8: roe 1.41 vs 5.53, net_income_3y_cagr -11.5 vs -9.79, fy1_eps_growth_smart_est -1,193 vs -10.6, pe 517 vs 93.2 +3 more; 1 "nan" |
| KOLTEPATIL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 3: roe -2.75 vs 5.53, quality_score 0.741 vs 0.975, ltg_score 0.548 vs 0.639 |
| ASHIANA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 6: stg_score 0.808 vs 1.17; 5 "nan" |

"All issues" also counts soft score items (quality, STG, value, growth against cut-offs), which do not change **Eligible**. The count is the model's own; the items listed are those with data. Full comment text is in the CSV.
- **Fails on institutional holding, not quality:** LODHA (mutual funds hold 0.73% against a 2% cut-off for top-100 stocks) and SUNTECK (1.24% vs 2%).
- **OBEROIRLTY fails on a vendor "pledge" that is a contractual lock-in:** see the card.

**Our own extra flags (not in the model):**

| Name | Flag |
|---|---|
| ANANTRAJ | Scope pending (data-centre business, being demerged); no Q2 call; pre-sales, collections and net debt not disclosed |
| DBREALTY | Latest deck is Q1 FY26 (stale); no Q2 data in any source |
| KOLTEPATIL | The deck is a 24-Nov investor-meet deck, not a results deck; no Q2 concall |
| RUNWALENTR | finlens shareholding is the pre-IPO pattern (DQ-72); Tickertape at 31-Oct shows post-IPO, with no pledge |
| OBEROIRLTY | The model's pledge fail is a lock-in (below); the Sep-26 SHP page could not be opened to confirm |

**Result:** 8 of 21 pass: SIGNATURE, ANANTRAJ, MAXESTATES, MAHLIFE, RUSTOMJEE, TARC, KOLTEPATIL, ASHIANA. Of the 13 that fail, most fail on **low institutional holding**, not on quality: the model wants mutual funds to hold at least 2% (0.5% for small caps).

## 2. Comparison with Brigade: the five names examined in depth

| | Brigade (holding) | [LODHA](#lodha) | [OBEROIRLTY](#oberoirlty) | [MAHLIFE](#mahlife) | [SUNTECK](#sunteck) | [MAXESTATES](#maxestates) |
|---|---|---|---|---|---|---|
| **Model eligible** | ✓ (soft fails: quality 0.80, STG 0.61) | **✗** MF holding 0.73% vs ≥ 2% | **✗** "pledge" 75.3% / 51%: a lock-in | ✓ | **✗** MF holding 1.24% vs ≥ 2% | ✓ |
| **Better than Brigade?** | – | **Yes** | **Yes** (conditional) | **Yes** | **Yes**, smaller | **Yes on numbers; one flag** |
| Pre-sales, Q2 YoY | 🔴 −10% | 🟡 +10% | 🟢 7x (86% is one project) | 🟢 +41% | 🟢 +17% | 🟢 13x (one quarter) |
| H1 pre-sales, % of FY guide | 32% | 40% of 24,000 | no guide | 42% of 4,500-5,000 | 41% (guide +25%) | no guide |
| Collections, Q2 YoY | 🔴 −18.5% | 🟡 flat | 🟢 +40% (−21% ex one project) | 🟡 +10% | 🟡 +12% | 🟢 +95% |
| … vs last 3 years' pre-sales¹ (FY26 level) | 69% (77%) | 87% (86%) | 105% (79%)² | 81% (74%) | 62% (57%) | 51% (38%)³ |
| … collection rate (Q2 ÷ opening receivables) | 10.4% | 14.0% (Q1 18.1%) | n/d | 12.1% | n/d | 5.6%³ |
| Cash after land, Q2 (H1) | 🔴 −195 (−89) | 🟢 +320 (+1,050) | 🟢 +1,445 (+1,418) | 🟡 −19 (+9) | 🟡 −67 (−44) | n/d; accounting H1 +73⁴ |
| BD: H1 GDV ÷ H1 pre-sales · how added | ~4.5x · mostly JDA or deferred | 0.7x · not disclosed; "muted for 2 years" | none added in H1 | 3.6x · 79% outright, 21% redevelopment | 1.9x · outright | 3.9-4.7x · **Delhi 10-12k is a promoter-land share swap**; ex-Delhi 0.8-0.9x |
| Balance sheet | 🔴 0.31x equity, +25% QoQ | 🟡 0.21x | 🟢 net cash | 🟢 net cash (−0.28x) | 🟡 0.09x | 🟢 0.07x |
| FY27 guide · status | sales **softened**; launches **cut** | 24,000 maintained; launches softened | no numeric guide | 4,500-5,000 maintained | 25% **softened** (30% top end dropped) | no pre-sales guide; collections guide softened |
| 🔴 count (current rule / D4) | **5** | 0 / 0 | 1⁵ / 1 | 2 / 1 | 0 / 0 | 2⁶ / 2 |
| ADTV (model) | 27.5 cr | 195.7 cr | 80.7 cr | 7.7 cr | 15.7 cr | 7.2 cr |

1. **Lag test** = H1 collections × 2 ÷ average annual pre-sales FY24-26; the bracket is FY26 collections ÷ the same average. Compare each with its own FY26 level, because payment plans differ.
2. **Oberoi** uses a two-year average (FY24 not found); 74% excluding Three Sixty North.
3. **Max Estates** sells on 20:80 plans, so a low ratio is expected.
4. **Max Estates** reports cash only yearly (FY26: 450-500). The figure shown is accounting operating cash flow after land (H1 FY26: −305).
5. **Oberoi BD** is 🔴 by the rule as written (no new project in H1), though its pipeline is already large.
6. **Max Estates** BD is 🔴 because the Delhi addition is a related-party deal.

---

## LODHA
**In one line:** the largest and most liquid candidate, and clearly better than Brigade on bookings, cash and leverage. It **fails the model's hard check** only because mutual funds hold 0.73% against the 2% the model requires of a top-100 stock.

**Model:** ✗ `mf_shareholding_top100` 0.73% vs 2%. All other hard checks pass; ADTV 195.7 cr.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟡 | 5,040, +10% YoY. H1 9,670 (+7%) = **40% of the 24,000 guide** (reiterated, ~20,000 cr of named H2 launches). | Deck p10; call |
| Collections | 🟡 | 3,450, flat (Q1 +46% included a land sale). **Lag test 87%** (FY26 86%). **Collection rate 14.0%**, down from 18.1% in Q1. | Deck p10-11 |
| Realisation | 🟢 | +4% YTD; Q2 MMR 22,130/sq ft | p10, p13 |
| Launches | 🟡 | FY27 launch guide softened ~25,000 → ~23,150 GDV (set 21,800). H1 only 4,080; ~19,070 still to come in H2. | calls |
| BD / land | 🟡 | 7,100 cr GDV in H1 = **0.73x** H1 pre-sales (Pune 2,300; MMR 4,800). Management: new land buying "muted over the next 2 years". | p17; call |
| Balance sheet | 🟡 | Net debt 5,280 = 0.21x equity, +350 QoQ | p10 |
| Cash flow | 🟢 | **Before land 880 (Q2); land 560; after land +320.** H1: 2,760 / 1,710 / **+1,050** (H1 FY26 −270). Operating cash flow guide ~8,500 maintained. | p11; calls |
| P&L (low weight) | 🟢 | Revenue 4,470 (+18%); PAT 1,010 (+28%) | p9 |

**Quarterly trend** (Q1 and Q2 FY26 decks not found; H1 FY26 computed)

| | H1 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|
| Pre-sales | 9,020 | 5,620 (+25%) | 5,890 (+23%) | 4,630 (+4%) | 5,040 (+10%) |
| Collections | 6,370 | 3,560 (−17%) | 5,230 (+18%) | 4,210 (+46%) | 3,450 (flat) |
| Cash before land | 2,400 | 1,550 | 2,960 | 1,890 | 880 |
| Land spend | 2,670 | 2,180 | 1,950 | 1,150 | 560 |

Growth in pre-sales has slowed from +25% to +10%, and cash before land fell sharply in Q2 (880 vs 1,890), partly because land spending has been cut by two thirds.

**FY27 guidance (Q4 FY26 → Q1 → Q2):**

| Guide | Q4 FY26 | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales 24,000 | set | "reaffirm" | 24,000 | Maintained |
| Launches (GDV) | 21,800 | ~25,000 | ~23,150 | **Raised, then softened** |
| Operating cash flow | "grow ~20%" from 7,100 | not restated | ~8,500 | Maintained |
| Collections | not given | not given | not given | – |
| Profit | +20% | +20% | "easily beat" | Maintained |

**Brokers:** ICICI Securities Buy, TP 1,388 (2-Nov).

**Open flags:**
- **Model fail:** low mutual-fund holding (promoter-heavy register). Manager call whether to override.
- **Data-centre land sale:** the guide includes a ~1,500 cr data-centre land sale.
- **Conflicts:** net debt direction and FY26 collections differ between slides (DQ-73, DQ-97).

**Sources:** Q2 FY27 deck `b4dfca85…`, concall `6aecc67a…`, and 8 filings in `data/filings/LODHA/`; per-row sources in `candidates_dev_deep_2026-12-04.csv`.

---

## OBEROIRLTY
**In one line:** record bookings and net cash, but 86% of the Q2 bookings come from one project, and the model fails it on a "pledge" that I found to be a contractual lock-in for an investor, not security for a loan.

**Model:** ✗ `promoter_pledged` 75.3% vs 39.4% and `pledged_shareholding` 51% vs 17.1%. **Resolved: it is not a pledge** (below).

**The 51% encumbrance:**
- **It is neither a pledge nor a non-disposal undertaking.** The promoter's SAST Regulation 31(1) disclosure of 9-May-2025 (pages 2-4) strikes out "pledge / lien / non disposal undertaking" and keeps "Others".
- **Size:** 18,54,37,141 shares, 51.00% of share capital. Vikas Oberoi held 58.55% and RS Estate Developers 9.16%, so 51 ÷ 67.7 gives the 75.33% of promoter holding that vendors show.
- **In whose favour:** Alpha Wave Ventures II, LP, under a shareholders' agreement of 20-Mar-2025 (Oberoi Realty, Vikas Oberoi, Alpha Wave and I-Ven Realty). He must keep at least 51% and stay the promoter until Alpha Wave holds under 50% of I-Ven Realty.
- **What the filing says:** Alpha Wave has no right to the shares or their votes, and the restriction was "not … created to secure any borrowing". So there is no lender and no margin-call risk.
- **Since then:** the FY26 Regulation 31(4) declaration (7-Apr-2026) reports no new encumbrance (via a news summary).
- **Not checked:** the Sep-26 BSE shareholding pattern could not be opened (the page loads only in a browser). Vendors file this item under "pledged"; Upstox shows no pledge.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟢 ⚠ | **9,150, 7x YoY** (1,299), but Three Sixty North is 7,891 of it; excluding it Q2 was ~1,259 (−3%). Q1 was −36%. FY26 5,447. No numeric guide. | Deck p20; deep CSV |
| Collections | 🟡 | 1,900, +40% (**−21% excluding Three Sixty North**; like-for-like at six projects −11%). Lag test 105% on a two-year average, **74% excluding Three Sixty North**. | p20, p23-35 |
| Realisation | 🟢 | Elysian +14%, Eternia +22%, Jardin −5% | p23, p26, p31 |
| Launches | 🟡 | Peddar Road, Thane, Forestville, Alibaug and Mulund may slip a quarter; Adarsh Nagar unlikely this year | call |
| BD / land | 🔴 (rule as written) | No new project added in H1, though 1,152 went to "upcoming Development Properties". The pipeline is already large. | deck |
| Balance sheet | 🟢 | Net cash (net debt / equity −0.02); gross D/E 0.14 | p8 |
| Cash flow | 🟢 | **Before land 1,810 (Q2); land 365; after land +1,445.** H1: 2,570 / 1,152 / +1,418; capex a further −698. Reported on this basis only from Q1 FY27, so no prior year. | p4 |
| P&L (low weight) | 🟡 | PAT 761.7 vs 760.3, flat; revenue −6.1% | p7 |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| Pre-sales | 1,639 | 1,299 | 836 | 1,673 (+96%) | 1,050 (−36%) | 9,150 (7x) |
| Collections | 997 | 1,353 | 975 | 925 (+21%) | 921 (−8%) | 1,900 (+40%) |
| Cash before land | – | – | – | – | 759 | 1,810 |

**Guidance:** no numeric guide in any transcript we could retrieve (the Q4 FY26 and Q2 transcripts could not be fetched). Axis says the guide is "maintained".

**Brokers:** three Buys (Axis 2,200; PL 2,100, upgraded; ICICI 2,151; 21-22 Oct), from news.

**Open flags:**
- **Concentration:** one launch is 86% of the quarter's bookings, and like-for-like collections are falling.
- **Litigation:** Gurugram / Three Sixty North legal uncertainty (21-Oct).
- **Model fail:** it stays in force unless the model owner overrides the flag.

**Sources:** Q2 FY27 deck `a64f4a6c…`; Vikas Oberoi's SAST disclosure of 9-May-2025 and the other filings in `data/filings/OBEROIRLTY/`.

---

## MAHLIFE
**In one line:** the best-balanced name that also passes the model. Bookings are growing on every line, with net cash and a 79% outright land mix. The weak points are cash after land (around zero) and a 66% fall in quarterly profit.

**Model:** ✓ all hard checks pass. Soft fails: momentum 0.55 vs 0.69, FY1 EPS growth −13.6 vs −10.6. ADTV 7.7 cr.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟢 | 1,063, **+41%** (752). H1 1,988 (+66%) = **42% of the 4,500-5,000 guide**, reaffirmed. | Deck p13; Q2 call |
| Collections | 🟡 | 625, +10% (568); H1 1,152 (+6%). **Lag test 81%** (FY26 74%, improving). **Collection rate 12.1%** of receivables on ongoing projects (MEDIUM). | p13; deep CSV |
| Realisation | 🟢 (derived) | ~15,400/sq ft vs ~6,430 a year ago, mostly a mix shift to Mumbai; no stated figure | p29 |
| Launches | 🟢 | "In line with the plan" | Q2 call |
| BD / land | 🟢 | 7,100 cr GDV in H1 = **3.6x** H1 pre-sales; 79% outright (Kandivali 5,600), 21% society redevelopment (1,500). Guide 10,000-20,000 "on the higher side". Land cash H1 332, with ~400 more for Kandivali in Q3. | p8, p13; call |
| Balance sheet | 🟢 | Net cash: net debt / equity −0.28 (−0.17 a year ago); cost 7.55% | p13 |
| Cash flow | 🔴 (🟡 under D4) | **Before land 207 (Q2), 341 (H1, −20% YoY); land 226 / 332; after land −19 / +9** (H1 FY26 +50). Positive but lower YoY. | p15; deep CSV |
| P&L (low weight) | 🔴 | Q2 PAT 16 vs 48, **−66%** | p14 |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| Pre-sales | 449 (−56%) | 752 (+89%) | 572 (+71%) | 1,633 (+55%) | 925 (+106%) | 1,063 (+41%) |
| Collections | 518 (−4%) | 568 (+24%) | 386 (+5%) | 635 (+36%) | 527 (+2%) | 625 (+10%) |
| Cash before land | 196 | 229 | 133 | 282 | 134 | 207 (−10%) |
| Land spend | 249 | 126 | 427 | 101 | 106 | 226 |

Pre-sales have grown year on year for five quarters running. Most quarterly cash figures are derived from cumulative totals (MEDIUM).

**FY27 guidance (Q4 FY26 → Q1 → Q2):**

| Guide | Q4 FY26 | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales | > +25% growth (LOW) | 4,500-5,000 (MEDIUM; one summary calls it the first numeric guide, a broker says "retained") | "4,500 to 5,000 … maybe 4,750" | **Maintained** (the sources disagree on whether Q1 raised it) |
| Launches | – | "in line with the plan" | "in line with the plan" | Maintained |
| BD GDV | – | 10,000-20,000 | 10,000-20,000 | Maintained |
| Collections, OCF | not given | not given | not given | – |

**Brokers:** 4 of 4 Buy, TP 450-500 (Emkay, MOSL, ICICI Securities, Sharekhan; Oct).

**Open flags:**
- **Profit and cash:** PAT −66% and H1 operating cash −20%.
- **Smaller scale:** H1 pre-sales 1,988 vs Brigade's 2,888; ADTV 7.7 cr is the thinnest of the five.
- **Geography:** MMR-heavy (Kandivali), unlike Brigade's Bengaluru base.

**Sources:** Q2 FY27 deck `5c0b7fa2…`, concall `6ae2c018…`, and 9 filings in `data/filings/MAHLIFE/`.

---

## SUNTECK
**In one line:** the cleanest growth and cash profile among the small caps, but smaller than Brigade (about 45% of its scale), and it **fails the model's check** on mutual-fund holding (1.24% vs 2%).

**Model:** ✗ `mf_shareholding_gt100` 1.24% vs 2%. Soft fails: quality 0.94 vs 0.97, one-year RS 0.68 vs 0.73. ADTV 15.7 cr.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟢 | 824, **+17%** (702). H1 1,611 (+19%) = **41% of the guide** (+25% on FY26's 3,157). | Deck p5-6, p26 |
| Collections | 🟡 | 371, +12%; H1 780 (+14%). **Lag test 62%** (FY26 57%, improving). Receivables on sold units not disclosed. Milestone-linked plans. | p26 |
| Launches | 🟡 | ~7,000 GDV guide maintained. **Jefferies says two luxury projects start only in FY28; the concall targets a Nepean Sea launch before end-FY27** (DQ-83). | call; news 108609 |
| BD / land | 🟢 | Borivali West, 3,000 GDV, bought outright = **1.9x** H1 pre-sales. Trailing-12-month adds 7,950. Guide: spend more on land than FY26's 813. | p10, p15 |
| Balance sheet | 🟡 | Net debt 421 = 0.09x (net cash 125 at FY25) | p17 |
| Cash flow | 🟢 (🟡 under D4) | **Before land: net cash surplus 154 (Q2, −7%), 347 (H1, +27%). Land and BD: 221 / 391. After land: −67 / −44** (H1 FY26 −169). | p5; deep CSV |
| P&L (low weight) | 🟢 | Revenue 321 (+27%); PAT 57 (+17%) | p5 |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| Pre-sales | 657 (+31%) | 702 (+34%) | 734 (+16%) | 1,064 (+22%) | 787 (+20%) | 824 (+17%) |
| Collections | 351 (+3%) | 331 (+24%) | 319 (−5%) | 432 (+39%) | 409 (+17%) | 371 (+12%) |
| Net cash surplus | 108 | 166* | 91 | 203 | 193 (+79%) | 154 (−7%) |
| Land / BD spend | 307 | 136* | 258 | 128 | 170 | 221 |

\* Restated (150 / 120 as first reported). Pre-sales have grown year on year in all six quarters, though the rate is easing from +34% to +17%.

**FY27 guidance (Q4 FY26 → Q1 → Q2):**

| Guide | Q4 FY26 | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales | "similar growth" (~25%) | 25-30% | 25% | **Softened** (the 30% top end was dropped) |
| Launches | ~7,000 | ~7,000 | ~7,000 | Maintained |
| Collections, operating cash flow | not given | not given | not given | – |

**Brokers:** MOSL Buy, TP 415 (27-Oct); PL Buy, TP 450, cut from 520 (28-Oct).

**Open flags:**
- **Model fail:** mutual-fund holding below the cut-off.
- **Scale:** about 45% of Brigade's.
- **Tax:** a Rs 59.4 cr show-cause notice (25-Sep); minor.
- **Geography:** MMR-heavy.

**Sources:** Q2 FY27 deck `c42e5a8a…`, concall `6ae5631b…`, and 10 filings in `data/filings/SUNTECK/`.

---

## MAXESTATES
**In one line:** Q2 pre-sales of 2,092 beat Brigade's 1,827, collections doubled, and leverage is minimal. But the quarter is a single spike, there was no launch in H1, and most of the "land added" is a related-party deal still awaiting shareholder approval.

**Model:** ✓ all hard checks pass. Soft fails are large (ROE 0.99 vs 5.5, FY1 EPS growth −376, PE 1,734) because profit is negligible. ADTV 7.2 cr, the thinnest here.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🟢 ⚠ | 2,092, **13x YoY** (156); H1 3,184. All sustenance sales, no H1 launch. **No numeric FY27 guide.** FY26 missed: 5,305 vs 6,000-6,500. | Deck p11, p17, p45 |
| Collections | 🟢 | 560, **+95%**; H1 1,051 (+62% vs 647). **Lag test 51%** (FY26 38%); 20:80 plans are back-ended. Collection rate **5.6%** of the 10,057 still to collect at 30-Jun (11,588 at 30-Sep). | p12, p45; deep CSV |
| Realisation | 🟡 | 24,704/sq ft vs the FY26 average of 23,789 (not a YoY figure) | p11 |
| Launches | 🟡 | None in H1. Sector 59 Bungalows (4,000 GDV) launched 15-Nov, with phase 1 sold out at 2,319 (news 114429). | news |
| BD / land | 🔴 ⚠ (🟡 excluding Delhi) | H1 adds 12,500-15,000 GDV = **3.9-4.7x** H1 pre-sales. **But Delhi (10,000-12,000) is promoter-owned land bought by a share swap: a related-party deal that still needs shareholder approval.** Ghaziabad (2,500-3,000) is only a JDA memorandum of understanding. Excluding Delhi the adds are 0.8-0.9x pre-sales. | p31-32; deep CSV |
| Balance sheet | 🟢 | Net debt 219 = 0.07x of equity 3,210; cash 1,898 | p45 |
| Cash flow | 🟢 | Management reports cash before land only yearly (FY26 450-500; FY27 guide 750-1,000, "on track"). **Accounting operating cash flow, which is after land: +72.6 in H1 vs −304.5 a year ago.** | p45; deep CSV |
| P&L (low weight) | 🔴 | Revenue 52.8; PAT 4.7 vs 7.8 | p47 |

**Quarterly trend** (FY26 pre-sales by quarter are not disclosed)

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| Pre-sales | – | 156 | – | – | 1,093 (5x) | 2,092 (13x) |
| Collections | 360 | 287 | 281 | 650 | 491 (+36%) | 560 (+95%) |

**FY27 guidance (Q4 FY26 → Q1 → Q2):**

| Guide | Q4 FY26 | Q1 | Q2 | Status |
|---|---|---|---|---|
| Pre-sales | not given | not given | not given | – |
| Collections | 2,500-3,000 | 2,500-2,700 | not restated | **Softened**, then dropped |
| Operating cash flow | "positive" | 750-1,000 | "on track" | Maintained |
| Land additions | 3 msf a year | 3 msf a year | 3 msf a year | Maintained |

**Brokers:** ICICI Direct Buy, TP 680 (9-Nov).

**Open flags:**
- **Related-party Delhi deal** (above): needs shareholder approval; governance-sensitive.
- **One quarter does not make a trend:** FY26 missed its own guide, and there was no H1 launch.
- **Thin trading:** ADTV 7.2 cr; profit negligible.
- **Geography:** NCR, a new region for the basket.

**Sources:** Q2 FY27 deck `bea386dc…`, concall `6af68694…`, and 15 filings in `data/filings/MAXESTATES/`.

---

## The other 16 candidates

Model eligibility is the first column; the full checks are in section 1.

| Name | Model | Key numbers (Q2 FY27) | Verdict vs Brigade | Why not examined further |
|---|---|---|---|---|
| **KOLTEPATIL** | ✓ | Pre-sales 1,019 (+52%); collections +33%, H1 110% of the 3-year run-rate; net cash 466; PAT 5.25 vs a loss | Yes, thin evidence | No Q2 concall or deck (24-Nov investor-meet deck); Q2 figures from news only. **Next in line.** |
| **ASHIANA** | ✓ | Pre-sales 834 (+175%, one project); collections +19.7%; realisation +20%; net cash | Yes, small | One-project spike; ADTV 2.3 cr; no brokers; rank 999 (near the cut). **Next in line.** |
| **RUSTOMJEE** | ✓ | Pre-sales 1,423 (+84%) but **collections −19%**; H1 41% of 5,000; ND/E 0.04x; **OCF guide cut to 700-800** | Mixed | Collections fall as fast as Brigade's |
| **SIGNATURE** | ✓ | H1 pre-sales 3,800 (−18%) = 38% of 10,000; collections −10%; net debt 450 (from 200); 96.5% Gurugram | Mixed | Bookings fall faster than Brigade's |
| **TARC** | ✓ | H1 pre-sales 955 (+69%); collections +27%; net debt and OCF not disclosed; Q2 PBT −13.1 | Mixed | No concall; key balance-sheet data missing |
| **ANANTRAJ** | ✓ | Data centre 17.4% of Q2 revenue; pre-sales, collections and net debt not disclosed; PAT +13% | Cannot tell | Scope (below); no Q2 concall or brokers |
| **LOTUSDEV** | ✗ (MF 0.22%) | Pre-sales +83%; **collections −44%**; H1 OCF −201 | Mixed | Fails the model; cash falling |
| **RAYMONDREL** | ✗ (MF 0.0004%) | Pre-sales +98%; collections +67%; **H1 OCF −205**; ND/E ~0.56x; may need 500-600 cr of equity | Mixed | Fails the model; equity raise likely |
| **PURVA** | ✗ (SDP 0.214; MF 0.07%) | Pre-sales +62%; ND/E **1.26x**; cost 10.94% | Mixed | Fails the model; leverage |
| **KALPATARU** | ✗ (liquidity) | ND/E **2.1x**; Q2 PAT −71; realisation −12% (derived) | No | Fails the model; leverage |
| **GANESHHOU** | ✗ (MF 0.0001%) | Pre-sales and collections not reported; revenue −30%, PAT −38% | No | Fails the model |
| **RUNWALENTR** | ✗ (liquidity, SDP 0.33) | ND/E 1.51x; Q2 PAT −94%; pre-sales 609 | No | Fails the model; recent IPO |
| **HUBTOWN** | ✗ (SDP 0.206; MF 0) | Q2 revenue 473 (+127%); three merger schemes pending | – | Fails the model |
| **EMBDL** | ✗ (pledge 54.5%, SDP 0.457) | Q2 pre-sales 3,225 (+689%); **Q2 loss 271**; CEO exit | – | Fails the model on several checks |
| **DBREALTY** | ✗ (MF 0.13%) | Only deck is Q1 FY26 (stale); income-tax demand 66.5 cr | – | Fails the model; stale |
| **AGIIL** | ✗ (ASM Stage I, 2-Dec; MF 0) | Q2 total income 102.8, PAT 30.7; QIP up to 275 cr | – | Fails the model; surveillance |

**Anant Raj, scope.** The model passes it, but the developer KPIs are missing. Data centres are 17.4% of Q2 revenue (115.4 of 661.5) and 7.0% of FY26, but carry most of the forward capex: 1,100 cr in FY27 and a 25,000 cr plan to 357 MW. The board has approved a demerger of all data-centre and cloud business into Ashok Cloud Ltd (1 for 1; NOCs awaited). **Suggestion:** keep it off the list this cycle and revisit after the demerger, once the residential business reports pre-sales, collections and net debt. The manager decides scope.

**Geography note.** Lodha, Oberoi, Sunteck and Mahindra Lifespace are MMR-heavy and Max Estates is NCR. Brigade is the basket's second Bengaluru-led developer, alongside Sobha. Replacing it with an MMR name shifts the basket's geography, for the manager's judgement.

---

## Changes
- **2026-12-03/04 (first version):** gate, scorecards and shortlist for 21 developers; the five strongest were scored with partial data.
- **2026-12-07 (rebuild):** restructured into the decision-first layout, and re-based on the model's eligibility checks.
  - **The model's hard checks are now the gate** (pending the manager's confirmation, decision C1). **13 of 21 fail**, including three names the earlier shortlist ranked first (LODHA, OBEROIRLTY, SUNTECK).
  - **Oberoi's "pledge" resolved:** a contractual lock-in for Alpha Wave, not security for a loan.
  - **Five names deepened from their own filings:** a 6-quarter trend, the collections lag test, cash flow before and after land, how land was added, and FY27 guidance history.
  - **Max Estates:** the Delhi land addition is a related-party deal, so its BD mark is 🔴.
  - **Brigade baseline refreshed** to the current five-red scorecard.
  - Rules moved to `CLAUDE.md` and data issues to `data_qa_Q2FY27.md`.
