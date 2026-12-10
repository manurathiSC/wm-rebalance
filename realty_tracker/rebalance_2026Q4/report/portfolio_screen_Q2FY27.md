# Portfolio screen: every holding and every potential addition (Dec-26 rebalance)

Prepared 7-Dec-2026. One table for the 12 current holdings and 20 potential additions, with the model's eligibility checks (**mutual-fund check relaxed**), the other screening data points from `DATA_SOURCES_Dec2026.md`, a one-line read of Q2 FY27, and a call with its reason. Suggestions only; no weights. Detail for each name is in the decision pages and scorecards: [developers](developer_decisions_Q2FY27.md), [REITs](reit_decisions_Q2FY27.md), [candidates](candidates_decisions_Q2FY27.md).

## How the quarter was (Q2 FY27, quarter to 30-Sep-2026)

**The 6 developer holdings: a split quarter, with cash better than bookings.**
- **Bookings:** three up (Phoenix consumption +25%, Prestige +20%, Sobha +16%) and three down (DLF −12%, Brigade −10%, Godrej −6%).
- **Collections:** five of six up (+1.9% to +31%). Only Brigade fell (−18.5%).
- **Profit:** three of six lower year on year (Prestige −48%, Sobha −55%, Godrej −62%), a revenue-recognition lag; DLF +10%, Phoenix +7%, Brigade +19%.
- **Price:** since the 16-Sep rebalance the six averaged +18.0% against Nifty Realty's +17.8%: DLF +29%, Prestige +27%, Phoenix +21%, Godrej +16%, Sobha +16%, **Brigade −1.2%**.
- **Guidance:** weakened only at Brigade (launches cut, sales guide held "for now") and Sobha (margin target softened). The rest were maintained, not restated (DLF) or nudged up informally (Phoenix).

**The 6 REITs: operations solid, prices flat.**
- **Operations:** NOI up at every REIT that has a year-ago figure (+8% Nexus to +32% Mindspace; BIRET +51% headline but +7.8% same-store; Bagmane is new) and DPU up at all of them (+7.7% to +14.4%). No distribution was cut.
- **Soft spots, one each:** Embassy's re-leasing spread fell to 5%; Nexus's tenant-sales growth slowed (19% → 13%); BIRET has 87% floating debt and the only downgrade; Mindspace's DPU was flat for two quarters.
- **Price:** the sleeve averaged −3.8% (−2.3% with the distribution) against the index's +17.8%.
- **Model:** BIRET and NXST fail the pledge check (unverified). KRT's sponsors sold 25 pp after the IPO, and Mindspace's sold 1.5 pp.

**The 15 candidate developers (incl. Oberoi): faster growth, weaker cash.**
- **Bookings:** 11 of the 12 that disclose them grew, on Q2 or H1 figures (several off low bases: Oberoi, Max Estates, Ashiana, Lotus). Only Signature fell (H1 −18%). Anant Raj, Ganesh and DB Realty disclose nothing.
- **Collections:** fell at Rustomjee (−19%), Lotus (−44%) and Signature (H1 −10%); flat at Lodha; +10% to +95% elsewhere.
- **Profit:** up at Lodha (+28%), Sunteck (+19%), Lotus, Ashiana and Anant Raj; down at Mahindra Lifespace (−66%), Max Estates (−40%), Ganesh (−38%), DB Realty and Raymond Realty.
- **Cash after land:** clearly positive only at Lodha and Oberoi; about zero at Mahindra Lifespace; negative at Sunteck. Lotus and Raymond Realty report negative operating cash (before / after land not split).
- **Price, 3 months to 2-Dec:** strongest Lotus +24%, Raymond Realty +22%, Max Estates +16%, Sunteck +13%; weakest Anant Raj −28%, DB Realty −22%, Ganesh −17%, Mahindra Lifespace −16%. For comparison, Brigade was −14%.

**The 5 operating companies and ABREL:** Horizon, WeWork and SmartWorks grew revenue +30% to +39%, and Horizon reported its first profit. Nesco's profit fell 11.5% and most of its income is not real estate. ABREL's pre-sales fell 66% and its launch plan was halved.

**Read-across.** The candidates grew faster than the holdings, but off smaller bases and with weaker cash conversion. The holdings' edge is scale and cash: DLF's net cash, and collections up at five of six developers. Against Brigade specifically, most candidates look better. The constraint is liquidity (ADTV 7-8 cr at Mahindra Lifespace and Max Estates against Brigade's 28 cr).

## The table

How to read it:
- **Model checks (MF relaxed):** ✓ means every hard check passes, with the mutual-fund holding test ignored. The ✗ names fail on pledge. Names that fail only on MF are marked "(MF fail only, relaxed)".
- **Other checks:** negative list (Dec26 tab), the model's QS in brackets as dimensions scored out of 6, how many of the 6 quant scores fall below their cut-off, other smallcases that hold the stock, and notable pledge or promoter moves.
- **Price:** 3 months to 2-Dec for stocks (model); for REITs, 16-Sep to 1-Dec price only.
- **Calls:** RETAIN, RETAIN – REVIEW, POTENTIAL EXCLUSION; ADD, CONSIDER, WAIT, WATCH, NOT NOW.

| Stock | Status | Model checks (MF relaxed) | Other checks | Q2 FY27 · 3-month price | Call | Reason |
|---|---|---|---|---|---|---|
| **DLF** | Holding | ✓ | Neg list clear · QS 8.2 (6/6) · 2/6 scores below cut-off · also in Bringing the Bling Theme +3 | Pre-sales −12% (H1 = 22% of guide); net cash 15,100; PAT +10% · **+17%** | **RETAIN** | Best price since the Sep rebalance (+29%), net cash, luxury pricing intact. Bookings are lumpy and the 20,000 cr guide was not restated: a cut would mean review. |
| **PRESTIGE** | Holding | ✓ | Neg list clear · QS 8.2 (4/6) · 2/6 scores below cut-off | Pre-sales +20% (H1 −24%); collections +26%; net debt 0.70x; PAT −48% · **+11%** | **RETAIN** | Bookings and collections recovered. Debt at 0.70x equity is the worry; H2 needs ~22,200 cr of pre-sales. |
| **PHOENIXLTD** | Holding | ✓ | Neg list clear · QS 8.3 (6/6) · 1/6 scores below cut-off · also in Bringing the Bling Theme | Consumption +25%; rental +15%; PAT +7% · **+15%** | **RETAIN** | Consumption +25% and rental +15% with no red marks. Watch the Q3 cash calls and net-debt direction. |
| **GODREJPROP** | Holding | ✓ | Neg list clear · QS 6.5 (manager override of 3.9) · 2/6 scores below cut-off | Pre-sales −6%; collections +31% (record); cash after land H1 −729; PAT −62% · **−6%** | **RETAIN** | Record collections and every guide maintained. H1 cash after land (−729) and profit (−62%) reflect land spend and timing; regulatory cluster to watch. |
| **SOBHA** | Holding | ✓ | Neg list clear · QS 7.0 (4/6) · 1/6 scores below cut-off | Pre-sales +16% (H1 55% of guide); collections +1.9%; cash after land −175; PAT −55% · **+7%** | **RETAIN – REVIEW** | Bookings well ahead of guide, but margin and cash missed. Exit if Q3 margin is below 15% or collections fall YoY. |
| **BRIGADE** | Holding | ✓ | Neg list clear · QS 7.5 (6/6) · 2/6 scores below cut-off | Pre-sales −10%; collections −18.5%; operating cash −43%; launch plan cut; PAT +19% · **−14%** | **POTENTIAL EXCLUSION** | Weakest holding: 5 red marks (pre-sales, collections, launches cut, debt +25% QoQ, cash after land −195); operating cash down 35-43% in 4 of 5 quarters. Only the "sales guide not cut" test keeps it. Replace with Lodha or Mahindra Lifespace. |
| **EMBASSY** | Holding | ✓ | Neg list clear · QS 9.0 (2/6) · scores n/a · also in Safe Haven Model · pledge 98.4% / 7.6% (passes) | NOI +15%; DPU +8.6%; re-leasing spread 5% (27% a year ago) · **−4.1%** | **RETAIN** | Record DPU and guide on track. Watch the 5% re-leasing spread and occupancy stuck at 90% against a 92-93% guide. |
| **MINDSPACE** | Holding | ✓ | Neg list clear · QS 9.0 (2/6) · scores n/a · also in Dividend Stars Model +1 · sponsor −1.5 pp; pledge 31.3% / 20.6% (passes) | NOI +32% (same-store +17%); DPU +14% but flat QoQ · **−0.7%** | **RETAIN** | Strongest REIT operator. Lowest yield (5.4%), DPU flat two quarters, cost of debt guided up; sponsor sold 1.5 pp of units. |
| **BIRET** | Holding | ✗ pledge (unverified; marginal for BIRET) | Neg list clear · QS 7.5 (2/6) · scores n/a · pledge 90.0% / 17.4% of units (cut-offs 39.4 / 17.1) | Same-store NOI +7.8%; DPU +8.6%; 87% floating debt · **−6.9%** | **RETAIN; check pledge flag** | Operations green on every row. Worst REIT price, the only downgrade, 87% floating debt. The model fail is marginal on one measure (17.4% vs 17.1%). |
| **KRT** | Holding | ✓ | Neg list clear (new vs Sep) · QS NA · scores n/a · sponsor −25 pp post-IPO; MF now 12% | NOI +15%; DPU +10% (up every quarter) · **−1.7%** | **RETAIN** | NOI +15%, DPU up every quarter, LTV 18%. Sponsor sold down 25 pp after the IPO, which is why MF holding rose to 12%. |
| **NXST** | Holding | ✗ pledge (unverified; marginal for BIRET) | Neg list clear · QS 9.0 (2/6) · scores n/a · pledge 99.9% / 21.6% | NOI +8%; DPU +7.7%; tenant-sales growth slowed 19% → 13% · **−5.2%** | **RETAIN (weakest REIT); check pledge flag** | Slowest growth (~8%) and slowing tenant sales. The model pledge fail (99.9% / 21.6%) is unverified; if real, it is the first REIT to exclude. |
| **BAGMANE** | Holding | ✓ | Neg list dump (MF) · QS NA · scores n/a · MF 2.03% vs 2.5% list cut-off | First full quarter: NOI 684, DPU 1.55; occupancy 99% · **−4.0%** | **RETAIN** | 99% occupancy, LTV 4%, on pace with IPO projections. Thin history. On the negative list's dump tab only because MF holding is 2.03% against its 2.5% cut-off. |
| **HORIZONIND** | Addition | ✓ | Neg list clear (new vs Sep) · QS 7.0 (2/6) · 2/3 scores below cut-off | Revenue +30%; EBITDA +34% (81% margin); first reported profit; net debt 4,967 → 2,765 · **−14%** | **ADD** | Clearly beats Brigade (revenue +30%, 81% margin, debt cut 44%) and adds industrial, which no holding has. Risk: the CWC court case covers 13 of 14 in-city sites; ~4.0x leverage. |
| **LODHA** | Addition | ✓ (MF fail only, relaxed) | Neg list dump (MF) · QS 7.8 (4/6) · 0/6 scores below cut-off · MF 0.73% | Pre-sales +10% (H1 40% of guide); collections flat; cash after land +320; PAT +28% · **+1%** | **ADD (preferred developer)** | Passes once MF is relaxed. Largest and most liquid (ADTV 196 cr), cash after land +1,050 in H1, net debt 0.21x, no score below cut-off. Slowing: pre-sales growth +25% → +10%, collections flat. |
| **MAHLIFE** | Addition | ✓ | Neg list clear · QS 8.0 (6/6, Sep: stale) · 2/6 scores below cut-off · also in House of Mahindra Tracker | Pre-sales +41%; collections +10%; net cash; cash after land −19; PAT −66% · **−16%** | **ADD (swap or alongside Brigade)** | Pre-sales up five straight quarters, net cash, 79% of land bought outright. Weak: profit −66%, cash after land ~0, ADTV 7.7 cr. QS is from September. |
| **WEWORK** | Addition | ✓ | Neg list clear · QS 7.5 (4/6) · 1/6 scores below cut-off · pledge 35.0% / 16.9% (passes) | Revenue +31.6%; EBITDA +37.6%; net cash 23; FCFF +62 · **+8%** | **ADD – conditional** | Revenue +32%, net cash, lock-in cover ~2.7x. The 35% promoter pledge is real and its release slipped to "three years"; occupancy slipping; Embassy-group overlap unchecked. |
| **OBEROIRLTY** | Addition | ✗ pledge (explained: lock-in) | Neg list clear · QS 7.5 (6/6) · 1/6 scores below cut-off · pledge 75.3% / 51% = lock-in | Bookings 9,150 (7x; 86% one project); collections +40% (−21% ex that project); net cash; PAT flat · **+3%** | **CONSIDER – conditional** | Net cash, cash after land +1,418. The "pledge" is a lock-in for investor Alpha Wave, not a loan, but it fails the model. 86% of Q2 bookings is one project; like-for-like collections −11%. |
| **SUNTECK** | Addition | ✓ (MF fail only, relaxed) | Neg list dump (MF) · QS 7.5 (6/6, Sep: stale) · 2/6 scores below cut-off · MF 1.24% | Pre-sales +17%; collections +12%; cash after land −67; PAT +17% · **+13%** | **CONSIDER (smaller)** | Pre-sales up in all six quarters, net debt 0.09x. About 45% of Brigade's scale, and cash after land is negative. |
| **MAXESTATES** | Addition | ✓ | Neg list clear · QS 8.0 (6/6) · 3/6 scores below cut-off | Pre-sales 2,092 (13x, one quarter); collections +95%; PAT 4.7 (−40%) · **+16%** | **WAIT** | Numbers beat Brigade, but 13x is a single quarter and the Delhi land (10-12k GDV) is a related-party deal awaiting shareholder approval. |
| **KOLTEPATIL** | Addition | ✓ | Neg list clear · QS 9.0 (2/6, Sep: stale) · 2/6 scores below cut-off | Pre-sales +52%; collections +33%; net cash 466 (news-based; no Q2 concall) · **−2%** | **WATCH** | Pre-sales +52% and net cash, but Q2 figures come from news (no concall) and QS is stale. |
| **ASHIANA** | Addition | ✓ | Neg list clear · QS 6.5 (4/6, Sep: stale) · 1/6 scores below cut-off | Pre-sales +175% (one project); collections +20%; net cash · **−5%** | **WATCH** | Pre-sales +175% is one project; ADTV 2.3 cr; rank 978, near the cut; QS stale. |
| **ABREL** | Addition | ✓ | Neg list clear · QS 3.9 capped, 6.5 uncapped (4/6) · 4/6 scores below cut-off | Pre-sales −66%; collections +47%; FY27 launches cut by half; net debt 284 (ITC sale) · **−5%** | **NOT NOW (swap test at Q3)** | Pre-sales −66% and launches halved; QS capped at 3.9 by a guidance score of 2. Revisit if Khar launches and Q3 pre-sales reach ~1,500 cr. |
| **RUSTOMJEE** | Addition | ✓ | Neg list clear · QS 6.8 (4/6, Sep: stale) · 2/6 scores below cut-off | Pre-sales +84%; collections −19%; operating-cash guide cut · **+3%** | **NOT NOW** | Bookings +84% but collections −19% and the operating-cash guide was cut. |
| **SIGNATURE** | Addition | ✓ | Neg list clear · QS 8.8 (4/6) · 4/6 scores below cut-off | H1 pre-sales −18%; collections −10%; net debt 450 · **+9%** | **NOT NOW** | H1 pre-sales −18%; 96.5% Gurugram; 4 of 6 scores below cut-off. |
| **TARC** | Addition | ✓ | Neg list clear (new vs Sep) · QS 8.5 (2/6, Sep: stale) · 2/6 scores below cut-off | H1 pre-sales +69%; collections +27%; no net debt or cash flow disclosed · **+8%** | **NOT NOW** | H1 pre-sales +69%, but no net debt or cash flow disclosed and no concall. |
| **ANANTRAJ** | Addition | ✓ | Neg list clear · QS 9.0 (2/6) · 3/6 scores below cut-off · also in AI & Data Center Value Chain Theme | Pre-sales, collections, net debt not disclosed; data centre 17% of revenue · **−28%** | **NOT NOW** | Scope unresolved (data-centre demerger); KPIs undisclosed; price −28% in 3 months. |
| **LOTUSDEV** | Addition | ✓ (MF fail only, relaxed) | Neg list dump (MF) · QS 7.0 (4/6) · 2/6 scores below cut-off · also in Post-IPO Quality Theme · promoter −2.0 pp | Pre-sales +83%; collections −44%; H1 operating cash −201 · **+24%** | **NOT NOW** | Pre-sales +83% but collections −44% and H1 operating cash −201; promoter sold 2 pp; very small. |
| **GANESHHOU** | Addition | ✓ (MF fail only, relaxed) | Neg list dump (MF) · QS 7.5 (2/6, Sep: stale) · 3/6 scores below cut-off | Pre-sales not reported; revenue −30%; PAT −38% · **−17%** | **NOT NOW** | Pre-sales not reported; revenue −30%, PAT −38%. |
| **RAYMONDREL** | Addition | ✓ (MF fail only, relaxed) | Neg list dump (MF) · QS 7.5 (2/6, Sep: stale) · 1/4 scores below cut-off · pledge 7.3% | Pre-sales +98%; collections +67%; H1 operating cash −205; may need 500-600 cr equity · **+22%** | **NOT NOW** | Pre-sales +98% and collections +67%, but H1 operating cash −205 and an equity raise of 500-600 cr is likely. |
| **DBREALTY** | Addition | ✓ (MF fail only, relaxed) | Neg list dump (MF) · QS 9.0 (2/6, Sep: stale) · 3/6 scores below cut-off · pledge 32.6% / 15.4% (passes) | Only a Q1 FY26 deck (stale); no Q2 data anywhere · **−22%** | **NOT NOW** | Only a Q1 FY26 deck (stale); promoter pledge 32.6%; ADTV 9.6 cr. |
| **NESCO** | Addition | ✓ | Neg list clear · QS 4.5 (2/6) · 1/6 scores below cut-off | Q2 from news only (revenue 228, PAT 105); real estate ~39% of income · **+8%** | **NOT NOW** | Q2 from news only; real estate is ~39% of income. |
| **SMARTWORKS** | Addition | ✓ | Neg list clear · QS 8.5 (2/6, Sep: stale) · 1/6 scores below cut-off | Revenue +39%; margin +340 bp; H1 FCF −104 · **−8%** | **NOT NOW (alternate to WeWork)** | Revenue +39%, but H1 free cash flow −104 and lock-in cover 1.95x; QS stale. |

**Basket arithmetic.** The basket holds 12 stocks and fewer than 15 is the ideal. Taking the three ADD calls (Horizon, Lodha, Mahindra Lifespace) and excluding Brigade gives 14. Adding WeWork, which is conditional, gives 15.

## Excluded even with the MF check relaxed (9 names)

| Name | Fails on |
|---|---|
| EMBDL | Pledge 54.5% of promoter holding, default probability 0.457; Q2 loss 271 cr; CEO exit |
| RUNWALENTR | Traded on only 70% of days (needs 90%); default probability 0.33 |
| HUBTOWN | Default probability 0.206 (limit 0.20); three merger schemes pending |
| PURVA | Default probability 0.214; net debt / equity 1.26x |
| KALPATARU | Traded on 80% of days; net debt / equity 2.1x; Q2 PAT −71 |
| AGIIL | ASM Stage I since 2-Dec |
| NIRLON | On the model's PTT list; liquidity (traded on 23% of days; ADTV 0.39 cr) |
| ELEVATE | Default probability 0.2013; traded on 73% of days |
| INDIQUBE | Traded on 68% of days; ADTV 0.99 cr |

## Net income, last four quarters (Rs cr; model workbook `data_dump_model`)

Oldest to newest: Q3 FY26, Q4 FY26, Q1 FY27, Q2 FY27, then Q2 against Q2 FY26. Decoding: the last value is Q2 FY27 (high confidence: the four preceding quarters reproduce each company's FY26 total for 24 of 26 names). REITs are not in this file.

| Stock | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q2 YoY |
|---|---|---|---|---|---|
| DLF | 1,203 | 1,269 | 794 | 1,301 | +10% |
| PRESTIGE | 223 | 250 | 236 | 224 | −48% |
| PHOENIXLTD | 276 | 403 | 297 | 326 | +7% |
| GODREJPROP | 195 | 650 | 350 | 154 | −62% |
| SOBHA | 15 | 92 | 51 | 33 | −55% |
| BRIGADE | 187 | 145 | 200 | 194 | +19% |
| LODHA | 957 | 1,008 | 1,372 | 1,013 | +28% |
| OBEROIRLTY | 623 | 703 | 544 | 762 | flat |
| SUNTECK* | 58 | 64 | 42 | 58 | +19% |
| MAHLIFE | 109 | 90 | 86 | 16 | −66% |
| MAXESTATES | 0.03 | −7.3 | 8.4 | 4.7 | −40% |
| LOTUSDEV | 70 | 96 | 45 | 82 | +78% |
| ASHIANA | 57 | 21 | 13 | 51 | +85% |
| ANANTRAJ | 144 | 149 | 150 | 157 | +14% |
| RUSTOMJEE | 3.4 | 52 | 53 | 100 | up (prior year 8.6) |
| KOLTEPATIL | 4.5 | −15.8 | 146 | 5.3 | up (prior year −10.4) |
| SIGNATURE | −45 | 1,152 | −17 | 67 | up (prior year −47) |
| TARC | −21 | 1.6 | 22.7 | 4.4 | up (prior year −15.8) |
| GANESHHOU | 54 | 61 | 42 | 67 | −38% |
| RAYMONDREL | 67 | 161 | 13 | 53 | −12% |
| DBREALTY | 62 | −59 | −1.3 | 8.5 | −16% |
| ABREL† | −105 | −105 | −71 | 83 | up (prior year −71) |
| WEWORK | 16.7 | 65.6 | −4.3 | 20.3 | +222% |
| HORIZONIND‡ | n/a | n/a | −10.3 | 15.3 | up (prior year −74) |
| NESCO | 105 | 93 | 100 | 105 | −11.5% |
| SMARTWORKS | 1.2 | 16.6 | 13.2 | 25.6 | up (prior year −3.1) |

\* Sunteck's quarters do not tie to its FY26 total (204 vs 387 cr); treat with care.
† ABREL is on the model's basis and differs from the company's continuing-operations PAT (143 in Q2).
‡ Horizon cannot be tested because of missing cells; its reported Q2 PAT is +13.9 cr.
Prestige's 224 is the model's figure and matches the broker figure; the company's own PAT is 256 (probably the owners' share after minorities; unconfirmed, DQ-13).

## Other data points checked

- **ASM, GSM and PTT:** no hits for any of the 32, in the lists and in the model. Do not search the ASM list by name alone: **Raymond Ltd is on ASM (stage I), but it is a different company from Raymond Realty.**
- **Negative list:** the file has no reason column and no label. The data show that the `Dec2026` tab lists stocks with mutual-fund holding of 2.51% or more and default probability of 0.25 or less, and removed names sit on a `Dump list` tab. So "dump (MF)" means removed for the MF screen (inferred). Seven of our names are on it: Bagmane (a holding, MF 2.03%), Lodha, Lotus, Ganesh, Sunteck, Raymond Realty and DB Realty. KRT, TARC and Horizon are newly clear since September.
- **Pledge:** the model passes a stock if either measure is under its cut-off (39.4% of promoter holding, 17.1% of shares). It fails BIRET (90.0% / 17.4%), NXST (99.9% / 21.6%) and Oberoi (75.3% / 51%). Embassy (98.4% / 7.6%), Mindspace (31.3% / 20.6%), WeWork (35.0% / 16.9%) and DB Realty (32.6% / 15.4%) pass.
- **Market-cap rank (data bank, the ≤ 1000 rule):** every non-REIT passes. Closest to the cut: Ashiana 978, TARC 948, Kolte-Patil 919.
- **Promoter holding, Sep-26 vs Jun-26:** only KRT (−25 pp, post-IPO), Lotus (−2.0 pp) and Mindspace (−1.5 pp) moved by more than 1 pp. Horizon's apparent −13 pp is a pre-IPO base and not real.
- **QS (S3):** only Oberoi, Max Estates, Mahindra Lifespace and Sunteck have all six dimensions; the other candidates rest on 4 or 2 and are not comparable with a full score. **Ten candidates have only September scores** (Mahindra Lifespace, Ganesh, Rustomjee, Sunteck, Raymond, DB Realty, TARC, Kolte-Patil, Ashiana, SmartWorks).
- **Not available:** REITs have no net income, data-bank rank or quant scores; finlens was down on 7-Dec; the Sep-26 BSE shareholding page could not be opened.

**Files:** `data/model_eligibility_2026-12-02_run-2026-12-05.csv`, `data/model_extra_columns_2026-12-02.csv`, `data/other_checks_2026-12-07.csv`, `data/qs_candidates_2026-12-07.csv`.
