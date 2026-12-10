# SCTR_0010 Realty Tracker: operating-company candidates, Dec-26 rebalance (Q2 FY27)

> **Read [candidates_decisions_Q2FY27.md](candidates_decisions_Q2FY27.md) first.** That page has the shortlist and the decisions. This file is the evidence: the gate, a comparison table, and one card per shortlisted name.

**Suggestions only. The manager decides. Add / hold / remove only; no weights are suggested.**

- **Scope:** HORIZONIND (industrial parks), WEWORK, SMARTWORKS and INDIQUBE (coworking), ELEVATE (student housing and K-12 campuses), NIRLON and NESCO (annuity), and ABREL (judged as a developer).
- **Comparison point:** Brigade, the weakest developer holding (HOLD-REVIEW, five 🔴 marks; see [developer_scorecards_Q2FY27.md](developer_scorecards_Q2FY27.md)).
- **Rules:** the gate and the mark rules are in `realty_tracker/CLAUDE.md`. Data problems are in [data_qa_Q2FY27.md](data_qa_Q2FY27.md) (DQ-70 onwards).
- **Units:** Rs crore, Q2 FY27 (quarter to 30-Sep-2026), unless stated.

## Inputs

| Block | Source | As of |
|---|---|---|
| Mcap rank, mcap | `data/candidate_universe_2026-12-02.csv`; matches finlens for all 8 | 2026-12-02 |
| Surveillance, pledge, liquidity, factors | finlens (`get_surveillance_status`, `get_shareholding_data`, `get_liquidity_profile`, `get_factor_scores`) | 2026-12-03; pledge at 30-Sep-2026 |
| HORIZONIND, WEWORK, ABREL: deep data | Results filings, decks, transcripts and the offer document, frozen in `data/filings/<TICKER>/` (15 PDFs); extracted values with source: `candidates_opco_deep_2026-12-04.csv` | to 30-Sep-2026 |
| Other 5 names | Frozen Q2 decks in `data/ppt/`, finlens concalls, brokers and news | Q2 FY27; **NESCO is Q1 FY27** |

**Gaps:**
- **No news indexed** in finlens for 6 of the 8 names, so "no negative news" means "none indexed" (DQ-89).
- **Brokers:** none for HORIZONIND, NIRLON or ELEVATE. ABREL's post-Q2 target cuts are known from news only.
- **QS** has not been pulled for any candidate. Pull it for the shortlisted names before the manager decides.
- **ADTV column** in the universe CSV is blank; finlens `avg_liq_in_cr` is shown (DQ-70).

## 1. Gate

All 8 pass the hard cut (mcap rank ≤ 1000) and are clean on ASM / GSM. **The model's own eligibility checks are in the table after this section: 5 of 8 pass** (ABREL, HORIZONIND, WEWORK, NESCO, SMARTWORKS); NIRLON, ELEVATE and INDIQUBE fail. The flags below are our own extra checks.

| Ticker | Rank / mcap | Pledge (of promoter holding) | ADTV (finlens) | Evidence | Gate |
|---|---|---|---|---|---|
| ABREL | 464 / 14,502 | 0% | 29.7 cr, high | Q2 deck, Q2 call | **PASS** |
| HORIZONIND | 486 / 13,789 | 0% | 21.0 cr, high | **Real Q2 results filing now frozen** (the earlier deck was investor-day) | **FLAG**: CWC litigation covers 13 of 14 in-city sites (below) |
| WEWORK | 586 / 9,866 | **34.97%** (16.85% of all shares) | 11.9 cr, high | Q2 deck, Q2 call | **FLAG**: promoter pledge. **A real pledge against promoter debt, and the release plan has slipped** (below) |
| NESCO | 654 / 7,925 | 0% | 4.8 cr, medium | **Q1 deck only; no Q2** | **FLAG**: stale; real estate is ~39% of income |
| NIRLON | 775 / 5,768 | 0% | 0.39 cr, **low** (28% of days) | Q2 deck, Q2 call | **FLAG**: illiquid |
| SMARTWORKS | 788 / 5,618 | 0% | 7.2 cr, medium | Q2 deck, Q2 call | **PASS** |
| ELEVATE | 802 / 5,399 | 0% | 88.1 cr (52% of days; includes listing days) | Q2 deck; **no concall** | **FLAG**: default probability 0.2013 (≥ 0.20) |
| INDIQUBE | 937 / 3,941 | 0% | 0.99 cr, **low** | Q2 deck, Q2 call | **FLAG**: low liquidity; rank near the cut |

Full table with sources: `data/candidate_gate_operating_cos_2026-12-03.csv`.

## Model eligibility checks (reported for every stock)

Source: the model workbook `summary_data_2026-12-05-16-15-54_model_final.xlsx`, sheet `model_values`, model date 2026-12-02 (frozen as `data/model_eligibility_2026-12-02_run-2026-12-05.csv`). ✓ = 1 (pass), ✗ = 0 (fail). **Eligible** = every hard check passed. PTT is read as "permitted to trade". **5 of 8 pass.**

| Stock | Trading | PTT | ASM | GSM | Liquidity | Pledge | MF / SDP | **Eligible** | Hard-check fail reason (value vs cut-off) | All issues: count and items with data |
|---|---|---|---|---|---|---|---|---|---|---|
| ABREL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 11: roe -12.7 vs 5.53, net_income_3y_cagr -191 vs -9.79, fy1_eps_growth_smart_est -108 vs -10.6, fy2_eps_growth_smart_est -22.7 vs 2.53 +4 more; 3 "nan" |
| HORIZONIND | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 15: roe -5.91 vs 5.53, quality_score 0.635 vs 0.975, momentum_score 0.596 vs 0.686; 12 "nan" |
| WEWORK | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 4: pe 100 vs 93.2, pe_dist_median 3.22 vs 2.94, quality_score 0.958 vs 0.975; 1 "nan" |
| NESCO | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 5: stg_score 0.658 vs 1.17; 4 "nan" |
| NIRLON | ✓ | ✗ | ✓ | ✓ | ✗ | ✓ | ✗ | **✗** | mf_shareholding_gt100 0.0001 vs 2; liq_perc_days 23.3333, r: liq_perc_days vs 90; liq_one_mil 30.6823, r: liq_one_mil vs 20; liq_max 328.319, r: liq_max vs 50 | 11: mf_shareholding_gt100 0.0001 vs 2, mf_shareholding_smlcap 0.0001 vs 0.5, liq_perc_days 23.3333, r: liq_perc_days vs 90, liq_one_mil 30.6823, r: liq_one_mil vs 20 +1 more; 6 "nan" |
| SMARTWORKS | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** | – | 5: roe 4.34 vs 5.53, pe 99.2 vs 93.2, pe_dist_median 3.17 vs 2.94, quality_score 0.725 vs 0.975; 1 "nan" |
| ELEVATE | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | **✗** | sdp_gt100 0.201 vs 0.2; liq_perc_days 73.3333, r: liq_perc_days vs 90 | 18: sdp_gt100 0.201 vs 0.2, sdp_smlcap 0.201 vs 0.2, sdp 0.201 vs 0.2, liq_perc_days 73.3333, r: liq_perc_days vs 90 +1 more; 13 "nan" |
| INDIQUBE | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | **✗** | liq_perc_days 68.3333, r: liq_perc_days vs 90; liq_max 82.0313, r: liq_max vs 50 | 11: roe -53 vs 5.53, fy1_eps_growth_smart_est -17.1 vs -10.6, fy2_eps_growth_smart_est -166 vs 2.53, fwd_pe_2y_smart_est 85.5 vs 52.8 +3 more; 4 "nan" |

"All issues" also counts soft score items (quality, STG, value, growth against cut-offs), which do not change **Eligible**. The count is the model's own; the items listed are those with data. Full comment text is in the CSV.
- **WEWORK passes the model's pledge check** (34.97% of promoter holding and 16.85% of shares are both under the cut-offs of 39.4% and 17.1%), although our own proposed 10% flag fires. NIRLON is the only name the model flags on the PTT list (`in_ptt`).

## 2. Comparison with Brigade: the three shortlisted names

The three are different businesses, so each cell holds the closest like-for-like measure.

| | Brigade (holding) | [HORIZONIND](#horizonind) | [WEWORK](#wework) | [ABREL](#abrel) |
|---|---|---|---|---|
| **Business** | Residential developer | Industrial / logistics rental | Coworking | Residential developer |
| **Gate** | holding | FLAG (CWC litigation) | FLAG (pledge, slipping release) | PASS |
| **Verdict vs Brigade** | – | **Clearly better** | **Better, conditional on the pledge** | **Not better today** |
| Growth, Q2 YoY | 🔴 pre-sales −10% | 🟢 revenue +30%; EBITDA +34% | 🟢 revenue +31.6%; desks +26.9% | 🔴 pre-sales **−66%** (298 vs 890) |
| Cash in / occupancy | 🔴 collections −18.5% | 🟢 stabilised occupancy 94%; re-leasing spread +12% | 🟡 occupancy 83.7% (mature 87.7%) | 🟢 collections +47% |
| Margin / profit | 🟢 PAT +29% | 🟢 EBITDA margin 81%; first reported profit (PAT 13.9 cr) | 🟢 IGAAP EBITDA margin 21.2% | 🟡 continuing PAT 143 cr; one-off gains elsewhere |
| Balance sheet | 🔴 net debt 2,765 (+25% QoQ); 0.31x equity | 🟡 net debt 2,765 after the IPO; **~4.0x** annualised EBITDA; cost 8.2% | 🟢 net cash 23 cr; lock-in cover ~2.7x | 🟢 net debt 284, from 3,438: the pulp-and-paper sale proceeds |
| Cash flow | 🔴 −195 after land (Q2); operating cash before land −43% YoY | – (no cash-flow split in the filing) | 🟢 FCFF +61.9 (Q2); H1 +15.8 | 🟡 +122 after land (Q2), **−118 in H1**; before land +72 |
| FY27 guide | sales guide softened; **launches cut** 11.6 → 9.4 msf | leasing 6.5 msf and development 6.0 msf **maintained**; in-city delivery **softened** | desks softened to 150-155k; margin 20-23% "next year" | **no pre-sales guide given**; **launches cut by half** (9,596 → 4,728) |
| 🔴 count | **5** | 0 | 0 | 2 |
| ADTV | ≈ 28 cr | 21.0 cr | 11.9 cr | 29.7 cr |
| Adds diversification? | – | **Yes**: no industrial in the basket | Partly: GCC demand overlaps the office REITs | **No**: a seventh residential developer |
| Main caveat | – | 13 of 14 in-city sites are in a court case; ~4x leverage; no brokers | 34.97% promoter pledge; occupancy slipping | pre-sales collapse; launches deferred |

---

## HORIZONIND
**In one line:** the only candidate that clearly beats Brigade and adds a segment the basket lacks. Revenue is up 30% at an 81% margin and debt has been cut by 44%. The exposure to watch is the CWC court case, which covers most of the future in-city pipeline.

**Q2 FY27 numbers now come from the company's actual results filing** (29-Oct), which settles the revenue and EBITDA figures the concall had given two ways.

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Area / pipeline | 🟢 | ~32 msf operational (of 58.6 msf network); FY27 development target 6.0 msf, **2.7 done in H1 (45%)**; first in-city delivery (Pimpri) due Q4 FY27 | Q2 deck; concall `6ae4119f` |
| Occupancy | 🟢 | Stabilised **94%** (96% at Q1), excluding 1.3 msf of recent completions. Committed occupancy was 89.9% at FY26. | Q2 filing; offer document |
| Rental growth | 🟢 | Revenue **215.0, +30%** (165.5); EBITDA **173.5, +34%** (129.6), 81% margin. Leasing 2.5 msf in Q2, **4.4 msf in H1 = 68% of the 6.5 msf target**; re-leasing spread +12% (1.2 msf re-let). | Q2 filing |
| Leverage | 🟡 | Net debt **2,765** (4,967 at 30-Jun, cut by the IPO) = **3.98x** annualised EBITDA, a hair under the 4x red line. Average cost 8.2%. | Q2 filing |
| Profit | – | Reported PAT **+13.9 cr**, the first profit since listing (Q2 FY26: −76.1). Contracted revenue run-rate 1,004.6 cr, rising to ~2,700 when fully built. | Q2 filing |

**Quarterly trend (since listing)**

| | Q1 FY26 | Q2 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|
| Revenue | 162.9 | 165.5 | 200.5 | 215.0 |
| EBITDA / margin | 118.8 / 73% | 129.6 / 78% | 161.0 / 80% | 173.5 / 81% |
| Stabilised occupancy | – | – | 96% | 94% |
| Operational area (msf) | – | – | ~30 | ~32 |
| Net debt | – | – | 4,967 | 2,765 |

Full years from the offer document, restated: revenue 228.9 / 390.3 / 691.4 cr for FY24 / FY25 / FY26. The Q3 and Q4 FY26 quarters are not disclosed.

**FY27 guidance (IPO → Q1 → Q2):**

| Guide | IPO | Q1 | Q2 | Status |
|---|---|---|---|---|
| Leasing 6.5 msf | not given | set | held; not raised when asked | Maintained (H1 = 68%) |
| Development 6.0 msf | not given | set | held | Maintained (H1 = 45%) |
| Operational area ~35 msf by year-end | – | set | held | Maintained |
| In-city delivery | 14 centres in 2-3 years | 24-36 months | "~6 msf over the next 3 to 4 years" | **Softened** |
| Capex 1,500-2,000 cr over 3 years | – | set | not restated | Not restated |
| Revenue / EBITDA | not given | not given | not given | Not given |

**CWC litigation, the main flag.**
- **What it is:** a writ petition in the Delhi High Court (C.W.P. 16416/2025) by the CWC employees' unions federation. It says the Blackstone bidding entity was ineligible (it lacked 5 years' experience) and that the sites were undervalued. It asks the court to quash all award letters and stop CWC handing over the **13 named in-city sites**.
- **Status:** no adverse order. A 14-Jan-2026 order said the pending case is no impediment to the monetisation scheme. No hearing since January; construction continues.
- **Dependence:** the 14 in-city assets still to be built are the 13 CWC sites plus Thane. So **13 of 14 by count, and 5.18 of 6.12 msf (84.6%) by area**. All 3 operating in-city assets are on non-CWC land, and CWC land is only 8.8% of the 58.58 msf network. Four CWC sites (1.24 msf) still await CWC's conditions precedent.
- **Why it matters:** the whole in-city growth story, and the first delivery, depend on it. Under the 45-year concession Horizon keeps ~85-87% of revenue.

**Brokers and factors:** no broker coverage. Factors (Q / M / RS / V): 1 / 1 (one metric) / – / 2; newly listed.

**Open flags:**
- **Leverage:** ~4x, higher than the REITs' 18-30%.
- **No sell-side coverage;** QS not pulled.
- **Revenue sign errors in the press:** Kotak's "net loss 13.94" has the wrong sign, and PTI's "252 cr, +44%" is total income (DQ-87).

**Before deciding:**
- Ask Horizon how much of the FY28-FY30 development plan is non-CWC.
- Pull QS from S3.
- Decide whether ~85% in-city dependence on one litigated concession is acceptable.

**Next quarter (if added):**
- **→ review** if the court issues any adverse order, leasing falls behind the 6.5 msf target (68% by H1), or net debt / EBITDA rises above 4x.

**Sources:** Q2 FY27 results filing, press release and deck, Q1 FY27 filings, and an offer-document extract in `data/filings/HORIZONIND/`; concall `6ae4119f`; investor-day deck `b6ffe610…`.

---

## WEWORK
**In one line:** the best coworking name on scale, cash and lock-in cover. Revenue is up 32% with net cash. But its promoter pledge is real, and management has pushed the release timeline out to "three years".

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Capacity | 🟢 | **145.3k desks, +26.9% YoY** (+11.7k QoQ); operational 9.8 msf, ~47k desks committed | Q2 deck p12, p18 |
| Occupancy | 🟡 | Portfolio **83.7%, down 120 bp QoQ** (84.9%); mature 87.7% (+355 bp YoY) | p12 |
| Revenue growth | 🟢 | IGAAP revenue 768.7, **+31.6%** | p13 |
| Cash EBITDA | 🟢 | IGAAP EBITDA 162.9 (+37.6%), margin **21.2%** (+92 bp) | p13, p31 |
| Net debt (ex leases) | 🟢 | **Net cash 23.1** (net debt 310.5 a year ago); lease liabilities 5,233; cost 8.5% | p29, p37 |
| Lock-in cover | 🟢 | Locked-in contract value 3,843 vs locked-in rent ~1,421 = **~2.7x** (derived); average commitment 28 months | p20 |
| Free cash flow | 🟢 | FCFF **+61.9** (−14.1 a year ago); H1 +15.8 after a −46.1 first quarter; FCFO 237.7 | p14 |

**Quarterly trend**

| | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|
| Desks (k) | 114.5 | 121.6 | 126.9 | 133.6 | 145.3 |
| Occupancy, portfolio / mature | 80.2 / 84.2 | 83.9 / 86.6 | 86.9 / 88.9 | 84.9 / 87.5 | 83.7 / 87.7 |
| Revenue, IGAAP | 584.0 | 640.3 | 709.9 | 698.0 | 768.7 |
| EBITDA / margin | 118.4 / 20.3% | 134.6 / 21.0% | 164.7 / 23.2% | 138.3 / 19.8% | 162.9 / 21.2% |
| FCFF | −14.1 | 62.7 | 126.5* | −46.1 | 61.9 |
| Net debt ex-leases | 310.5 | 110.4 | −11.7 | 31.6 | −23.1 |

\* computed. Portfolio occupancy peaked in Q4 FY26 (86.9%) and has slipped for two quarters as new desks were added.

**FY27 guidance (Q4 FY26 → Q1 → Q2):**

| Guide | Q4 FY26 | Q1 | Q2 | Status |
|---|---|---|---|---|
| Desks ~155k by Mar-27 | set | maintained | **150-155k** | Softened |
| Capex 500-600 cr | set | maintained | held at the ~500 end | Maintained |
| Revenue growth > 20% | set (soft) | maintained | not restated | Not restated |
| Margin | similar or higher | 19-20% holds, expanding | no FY27 number; **20-23% "for next year"** | Maintained |

Management **did** give a margin range on the Q2 call (20-23% for next year). It declined only to guide how much the margin would expand, which corrects the earlier note.

**The promoter pledge, the gate flag.**
- **Size:** 34.97% of promoter holding (16.85% of all shares) at 30-Sep.
- **Who and why:** Embassy Buildcon LLP pledged shares to Catalyst Trusteeship, as debenture trustee, securing up to ₹577.5 cr of unlisted NCDs (issuer Serenesummit Realty, named in one secondary source only). The debt is the ~₹570 cr left of promoter borrowing after the IPO cut it from ~₹4,000 cr to ~₹3,000 cr. Confidence is **MEDIUM**: it rests on secondary reports of the SAST filings, the lenders are not named anywhere, and the primary filings were not downloaded.
- **History:** pledged 26-Feb-2026, with a second pledge 10-Mar; 43 lakh shares were released on 12-Jun.
- **The release plan has softened.** At Q1 the plan was to release ~30 lakh shares the next quarter and clear the rest within FY27. At Q2: "We are in no hurry … we have three years", no block sale at current prices, "stay status quo".
- **Unlike Oberoi's, this is a genuine margin-style pledge against promoter debt,** not a lender's non-disposal undertaking.

**Brokers and factors:** Systematix Buy, TP 856 (27-Oct); ICICI Buy, TP 937 (30-Jun). Factors (Q / M / RS / V): 1 / 4 / 4 / 3.

**Open flags:**
- **Pledge:** see above; "weighing on valuation" per the concall.
- **Group overlap (unverified):** the pledgor is an Embassy-named promoter entity, and Embassy REIT is already in the basket. Check whether they share a sponsor group before treating them as independent exposures.
- **Costs:** management withheld margin guidance on minimum-wage and backdated Karnataka power-tariff increases.
- **Tenant concentration:** a large Manyata tenant is leaving for its own campus.

**Next quarter (if added):**
- **→ review** if the pledge rises above 35% of promoter holding, or portfolio occupancy falls below 82%, or FCFF turns negative, or the desk guide is cut below 150k.

**Pick one coworking name, not two.** SMARTWORKS is the alternate (below).

**Sources:** Q2 FY27 deck `74434d31…`; Q3 FY26 to Q1 FY27 decks and letters, in `data/filings/WEWORK/`; Q2 call `6ae5631b…`. Per-row sources in `candidates_opco_deep_2026-12-04.csv`.

---

## ABREL
**In one line:** the manager flagged this as a good addition, and the balance sheet has transformed (net debt 284 cr from 3,438). But Q2 pre-sales fell 66% and FY27 launches were cut by half, so it does **not** beat Brigade today. It is a swap test for Mar-27, not an addition.

**Judged as a developer (same mark rules).**

| KPI | Mark | Q2 FY27 | Source |
|---|---|---|---|
| Pre-sales | 🔴 | Q2 **298 cr, −66% YoY** (889.5); H1 627 (−52%). **No FY27 pre-sales guide was ever given by management** (see below). | Deck p9-10; calls |
| Collections | 🟢 on the current rule (🟡 under D4) | Q2 752 (**+47%**); H1 1,465 (+39%), including the Birla Evara JV. **Against the last 3 years' pre-sales:** H1 × 2 ÷ average FY24-26 (6,736) = **43.5%** (41.0% excluding the JV), against 49.6% in FY26: weaker than its own last year. | p8-10; CSV |
| Realisation | 🟡 | No YoY realisation disclosed; project rates range from Rs 4,000 to Rs 87,668 /sq ft | p14 |
| Launches | 🔴 | **FY27 launch guide cut 9,596 → 4,728 cr GDV**: Niyaara Tower C (redesigned, +1,900 cr net GDV) and Vashi moved to FY28. Khar due Jan-Feb. | Q2 call; p19 |
| BD / land | 🟢 | ~6,200 cr GDV added year to date (management) = 62% of the 10,000 guide. **Strictly April-September it is ~4,500; only Vashi (~2,600 cr, 90:10 revenue share) is new land.** Niyaara Tower C added 1,900 cr with no land paid for. Hinjewadi JDA (~1,650 cr, 75:25) signed in October. | Q2 call |
| Balance sheet | 🟢 | Net debt **284** at Sep-26 (3,438 at Jun-26; 4,226 at Sep-25). The step-change is the ~3,498 cr sale of the pulp-and-paper business to ITC. | p27 |
| Operating cash flow | 🟡 on the current rule (🔴 under D4) | **Before land +72 (Q2), +123 (H1). Land and deposits: +52 net inflow in Q2, −230 in H1. After land: +122 in Q2 and −118 in H1.** No prior-year split exists (the FY26 decks lump land into one line). Negative after land while pre-sales fall is the red-flag combination. | p30 |
| P&L (low weight) | 🟡 | Continuing PAT 143 (Q2 FY26 −73). Total PAT 919 includes 775 from discontinued pulp-and-paper. | p29 |
| Cash runway | – | Pending collections 15,742 + unsold 6,619 − cost to complete 12,963 = est. surplus **9,397**; total portfolio GDV 77,718 | p28, p20 |

**Quarterly trend**

| | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| Pre-sales | 422.5 | 889.5 | 2,536.1 | 4,288.2 | 329 | 298 |
| Collections | 545.3 | 512.0 | 1,289.9 | 993.7 | 713 | 752 |
| Operating cash before land | – | – | – | – | 52 | 72 |
| Land / BD spend | – | – | – | – | −282 | +52 (net inflow) |

Pre-sales are **very lumpy** (FY26 was back-ended: Q3 and Q4 were 84% of the year), and the last two quarters are the lowest in the series, down 22% and 66% YoY. FY26 totalled 8,136 cr.

**FY27 guidance (Q4 FY26 → Q1 → Q2):**

| Guide | Q4 FY26 | Q1 | Q2 | Status |
|---|---|---|---|---|
| FY27 pre-sales | not given | not given | not given; "it is not INR 8,000 crores for sure" | **Never guided by management** |
| 15,000 cr long-term pre-sales | slipped (FY28 may become FY29) | maintained | maintained "by FY29" | Softened |
| BD 10,000-15,000 cr GDV | not given | set | maintained | Maintained |
| FY27 launches | 9,596 | 9,596 | **4,728** | **Cut by half** |

**The 8,000 cr "guide" and the "50-60 bn" range.** The earlier review treated 8,000 cr as a guide that was abandoned. In the transcripts management never gave one. The "INR 50-60 billion" figure was an analyst's (Nomura) and "6,000-7,000 crores" another's (Emkay); management gave no range (DQ-85).

**Residual non-realty assets are confirmed, and small.** Continuing operations keep an "Others" segment: viscose filament and tyre yarn (rayon), salt works and chemicals. It booked revenue of 14.5 cr in Q2 (1.8% of sales), a segment result of 10.8 cr, and holds 201 cr of assets. Textiles are discontinued, and the factory building is leased to a group company. There is no demerger.

**Brokers and factors:** all 11 analysts Buy, median TP 1,800 (news). Emkay cut to 1,400 and Jefferies to 1,600 after Q2 (news 108262). Only pre-Q2 reports are in finlens. Factors: quality 1, momentum 2, RS 1, value 3.

**Open flags:**
- **Pre-sales collapse:** the two lowest quarters in the series, back to back.
- **Launch deferral:** Tower C and Vashi slip into FY28, so H2 FY27 has little to sell.
- **Diversification:** none; it overlaps Godrej, Prestige, Sobha and Brigade in the same cities.

**Suggested test at Q3 (Mar-27 rebalance):** Khar launched and Q3 pre-sales of at least ~1,500 cr, with cash after land turning positive. If it passes **and** Brigade hits its own exit trigger, consider the swap.

**Sources:** Q2 FY27 deck `dbac24f2…`; Q1 FY26 to Q1 FY27 decks and Q2 results, in `data/filings/ABREL/`; Q2 call `6ae56326…`. Per-row sources in the CSV.

---

## Not shortlisted

| Name | Key numbers | Why not |
|---|---|---|
| **SMARTWORKS** (coworking) | Revenue +39%, margin +340 bp to 19.8%, desks +20%; FY27 revenue guide raised to +33-35%; net debt 83 cr (net cash a year ago); **H1 FCF −104**; lock-in cover 1.95x | Alternate to WEWORK only. Negative free cash flow and net debt now positive. The cleaner gate (PASS), but pick one coworking name. |
| **INDIQUBE** (coworking) | Revenue +34%, cash EBIT +66%, steady-state occupancy 91% (overall 86%); net cash 15; FCF −81 | **ADTV 0.99 cr** is a practical barrier; rank 937, near the cut. |
| **ELEVATE** (student housing, K-12) | Revenue +28%; occupancy 95%; EBITDA margin **68.5% vs 75.3%**; PAT −24%; net debt / EBITDA 3.5x; +2,450 beds signed | Fails the default-probability check (0.2013); no concall to explain the margin drop; partly education infrastructure, not real estate. Revisit after its first concall. |
| **NIRLON** (Mumbai office park) | Occupancy 99.8%; license fees +2.4%; leverage ~1.5x; no pipeline; 1.5 msf renewal wall in FY28-30 | Illiquid (0.39 cr); no growth; duplicates the office REITs. |
| **NESCO** (IT park, exhibitions, foods) | IT park income FY26 397 cr (+8.7%), ~38.5% of total income; Q2 only from news | **Stale** (no Q2 deck or call) and mostly non-real-estate income. Ask the data team for the Q2 deck. |

**Coworking peers, side by side**

| | WEWORK | SMARTWORKS | INDIQUBE |
|---|---|---|---|
| Capacity growth | 🟢 +26.9% | 🟢 +20% | 🟢 +22% |
| Occupancy | 🟡 83.7% (mature 87.7%) | 🟡 mature 88%; committed 91% (−200 bp) | 🟢 steady-state 91% (overall 86%) |
| Revenue growth | 🟢 +31.6% | 🟢 +39% | 🟢 +34% |
| Cash / IGAAP EBITDA margin | 🟢 21.2% | 🟢 19.8% | 🟢 22% |
| Net debt (ex leases) | 🟢 net cash 23 | 🟢 0.18x EBITDA, rising | 🟢 net cash 15 |
| Lock-in cover | 🟢 ~2.7x | 🟡 1.95x | 🟡 2.27x (client lock-in 35 mo vs landlord 38) |
| Free cash flow | 🟢 positive | 🔴 H1 −104 | 🔴 H1 −81 |
| ADTV | 11.9 cr | 7.2 cr | 0.99 cr |
| Gate | FLAG (pledge) | PASS | FLAG (liquidity) |

---

## Changes
- **2026-12-03/04 (first version):** gate, scorecards and shortlist built from the Q2 decks and finlens. HORIZONIND, WEWORK and ABREL had partial data.
- **2026-12-07 (rebuild):** restructured into the decision-first layout, and the three shortlisted names were deepened from their actual filings (15 PDFs in `data/filings/`).
  - **HORIZONIND:** the real Q2 results replaced the investor-day deck: revenue 215.0, EBITDA 173.5, net debt 2,765, and the first reported profit. The CWC dependence is now quantified: 13 of 14 in-city sites, 84.6% of the in-city area still to be built. Its in-city delivery guide softened.
  - **WEWORK:** the pledge is now a named, real pledge against promoter debt, and its release timeline has slipped from "within FY27" to "three years". Management did give a margin range, which corrects the earlier note. The desk guide softened to 150-155k.
  - **ABREL:**
    - Management never gave an FY27 pre-sales guide; 8,000 cr was not a guide.
    - FY27 launches were cut by half (9,596 → 4,728).
    - Residual non-realty assets are confirmed and small (1.8% of Q2 sales).
    - OCF is now split before and after land.
    - On the lag test it is weaker than its own FY26.
  - Rules and data issues moved to `CLAUDE.md` and `data_qa_Q2FY27.md` (DQ-70 onwards).
