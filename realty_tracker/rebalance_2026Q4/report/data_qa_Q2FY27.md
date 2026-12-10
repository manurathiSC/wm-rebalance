# Data QA: Dec-26 rebalance (Q2 FY27)

Source conflicts and data errors found while building the developer scorecards. They are **flagged, not fixed**. Each item has an ID; [developer_scorecards_Q2FY27.md](developer_scorecards_Q2FY27.md) cites these as `DQ-n`. Last updated 2026-12-04.

**Action** says what should happen next. "None" means it is for the record only.

## Pipeline / DB issues (fix upstream)

| ID | Issue | Detail | Action |
|---|---|---|---|
| DQ-1 | Mis-tagged broker report | The DLF MOSL report dated 18-Oct (`e26021e22ffbc081de4cb98e`) is tagged `Q2FY26` in `broker_report_documents`; its content is Q2 FY27. | Ask for the tag to be corrected |
| DQ-2 | Concall dates are filing dates | `concall_data.broadcast_time` is when the transcript was filed, not the call date. DLF: call 17-Oct, filed 22-Oct. Godrej: 23 vs 27-Oct. Brigade: 30-Oct vs 2-Nov. Phoenix: 31-Oct vs 4-Nov. | Use call dates for results-reaction analysis |
| DQ-3 | Missing concalls | Prestige and Sobha have no Q2 FY27 concall in `concall_data` or finlens (checked 4-Dec). Sobha's results came out on 19-Oct and Prestige's around 5-Nov. | Check again before the review is final |
| DQ-9 | QS built on thin inputs | The QS for Sobha and Prestige covers only 4 of 6 dimensions because there is no concall. | Re-score once concalls are loaded |

## Our own documents

| ID | Issue | Detail | Action |
|---|---|---|---|
| DQ-4 | Wrong returns in the teaching guide | `LEARN_realty_analysis.md` gives these 16-Sep → 30-Nov returns: DLF +28.9, Prestige +27.6, Phoenix +21.6, Godrej +17.5, Sobha +15.3, Brigade −0.6, Nifty Realty +19.7. Tickertape and the DB agree on +30.1 / +32.9 / +25.7 / +15.8 / +14.8 / −0.03 / +19.8. The guide's figures came from finlens and look like a different end date. | Correct the guide |
| DQ-16 | **Now sourced (4-Dec)** | Brigade launches "FY ~9.4 vs 12.4 msf plan": not in the PPT, but it is in the calls. The FY27 launch guide was 11.6 msf in May and 9.36 msf at Q1 (Morgan Heights dropped); at Q2 it is ~9.4 msf (2.4 in Q2 + 7 in H2). The "12.4" was Q1's next-four-quarters plan (12.36 msf), not the FY27 plan. | Re-instated as a **launch-guide cut** |
| DQ-17 | **Now sourced (4-Dec)** | Sobha "18,000 cr H2 launch slate": not in the PPT or the operational update, but it is in Nuvama's Q2 note (`113b5097…` p1, p6): H2 11 msf / ~18,000 cr GDV. | Re-instated, cited to Nuvama |

## Source conflicts (company vs broker vs news)

| ID | Stock | Conflict | Which we use |
|---|---|---|---|
| DQ-5 | Sobha | Emkay (`c2babee7…`) labels Q1 pre-sales (Rs 36.6 bn) as Q2. | The company figure |
| DQ-6 | Sobha | FY27 guidance: Rs 10,000 cr (news) vs "≥ 30% growth" (Sep-26 note). **Resolved 4-Dec:** management only ever said "about 30%" (5-May) and "at least 30%" (21-Jul), ≈ 10,577 on FY26's 8,136. The 10,000 is HDFC Securities' figure (news 103624). Emkay quotes the guide as both 10,600 (p1) and 10,400 (p2). | ~30% growth (≈ 10,577) |
| DQ-7 | Sobha | Margin basis: 11.7% including other income (company) vs 7.1% excluding it (Nuvama). The Sep-26 note's 9.7% is on the company basis. | The company basis; compare like with like |
| DQ-8 | DLF | DCCDL exit rental: "close to 6,800" (CFO, Q2 call) vs 7,300-7,500 (Sep-26 note). The arithmetic suggests 6,800 is the **group** run-rate: H1 group rental 3,334 × 2 ≈ 6,670, while DCCDL Q2 × 4 ≈ 5,900 (PPT p20, p22, p30). This is a hypothesis. | Check the transcript before treating it as a cut |
| DQ-10 | Prestige | D/E 0.70 stated (PPT p11) vs 0.73 computed (net debt 12,122 / equity 16,647, p10). 0.70 matches neither ratio from p10; it may include NCI. | Both shown; above 0.5x either way |
| DQ-11 | Prestige | BD spend guide: 4,500-5,000 cr (Axis Direct, 9-Nov) vs 4,000 cr (Axis Securities, 31-Jul). | Not used in a mark |
| DQ-12 | Prestige | Realisation: blended Rs 12,372 (≈ −9% YoY, computed) vs the company's apartments and villas figure, Rs 12,529 (−16% YoY, p15). | Both shown; 🟡 either way |
| DQ-13 | Prestige | Company: revenue 2,222, EBITDA 1,088 (49%), PAT 256 (p7). Brokers: ~2,060, ~926 (~45%), 224. The broker set probably excludes other income (not confirmed); the 224 is unexplained. | The company figures |
| DQ-14 | Phoenix | Indore leased occupancy: 89% (company PPT p64; 92% a year ago) vs 96% (cited as management's figure). | 89% |
| DQ-15 | Phoenix | Net-debt direction: the concall says −179 cr QoQ. The PPT shows +319 vs Mar-26 and gross debt +459 QoQ (p74); Jun-26 net debt is not shown. | Mark 🟢 ⚠; 🟡 if the PPT is right. Check the Q2 balance sheet. |
| DQ-18 | Brigade | Q2 sales: 1,827 (opening remarks and PPT p12) vs "1,700" (Q&A). | 1,827 |
| DQ-19 | Brigade | FY26 real-estate collections: Elara's text says 5,480 cr (+1% YoY), but its own table gives 5,412, with FY25 at 5,915. FY24 pre-sales and collections exist only as rounded chart labels (~6,000 / ~5,800). | 5,480. The lag ratio is indicative. |
| DQ-20 | Brigade | "~13,000 cr GDV" of land added: unclear whether this is all of H1 or only Q2's ~10 msf. | Treated as H1 |
| DQ-21 | Sobha | 31-Mar-26 receivables on sold units: 11,010 (Emkay) vs 10,900 (Nuvama, launched projects only). Emkay probably includes completed projects. | Nuvama (same basis as 30-Jun) |
| DQ-22 | Brigade | Q2 operating cash flow is flattered: the CFO said ~90 cr of payments were moved back to creditors under an Ind AS 109 change. | Noted on the card |
| DQ-23 | Sobha, Brigade | Company "operating cash flow" (before land) is far above accounting CFO. FY26: Sobha 1,637 vs 430; Brigade 1,411 vs −137. H1 FY27 accounting CFO is not frozen for any developer. | We use before-land / land / after-land. Freeze the Sep-26 results filings to add accounting CFO. |
| DQ-24 | Sobha | Greater Noida deal: "JDA" on the call and in Motilal's note, "JV" in Choice's. Mumbai GDV: ~1,000 per brokers, but the call gives only 2,700-3,000 for Mumbai and Greater Noida together. | JDA; the combined GDV |
| DQ-25 | Prestige | Thane parcel: GDV 6,000 cr and 18 acres (PPT p26) vs "nearly 9,000" (concall) and 14.6 acres (MOSL). The BD spend guide also varies: ~2,500 (Axis, May), ~4,500 (Ambit), 4,500-5,000 (Axis Direct, Nov). Extends DQ-11. | PPT |
| DQ-26 | Godrej | Q1 land added: management says the Noida auction is ~7,000 cr GDV; MOSL lists 9,000 of NCR group housing plus 500 in Chennai. | Management |
| DQ-27 | Prestige, Godrej | The "land" cash line is not pure land. Prestige's includes refundable deposits and stake buybacks; Godrej's includes approvals and capex. | After-land cash is understated for both |
| DQ-28 | DLF | Cash-flow slide shows finance cost and tax in brackets but adds them (1,600 + 203 + 55 = 1,858). The bracket means net inflow; the same convention holds in every DLF deck. | As printed; not an extraction error |
| DQ-30 | Godrej | News 110306 says FY27 bookings of 41,500 cr, "surpassing guidance". The Q2 PPT still shows 39,000 with "on track to meet or exceed". | Guide 39,000, maintained (not raised) |
| DQ-31 | Brigade | Management says ~7,000 cr of pre-sales is left for H2, but 9,000 − 2,888 = 6,112 (PL Capital and news 115871 use ~6,100). | 6,112 (computed) |
| DQ-32 | Prestige | Axis Securities (26-Nov) uses 40,000 cr and "35% completion on guided pre-sales". This is a broker estimate; Axis Direct and news 114698 say 36,000, and news 106672 says 35,000-36,000. | 36,000 |
| DQ-33 | Phoenix | On the Q2 call management said of the rental guide both "I do not think that changes" (p13) and "should be one or two percentage points higher" (p17). The 14-15% two-year guide is not in the April transcript as a portfolio number. | 14-15%, raised informally |
| DQ-29 | All | Receivables still to collect on sold units at 30-Jun-26 are missing for everyone except Sobha. Godrej publishes none at all. | The collection rate uses the 30-Sep balance. Freeze the Q1 FY27 decks to fix. |

## REITs

IDs DQ-40 onwards. Moved here from `reit_scorecards_Q2FY27.md` on 4-Dec.

| ID | REIT | Issue | Detail | Action / which we use |
|---|---|---|---|---|
| DQ-40 | KRT, NXST, MINDSPACE | Mis-labelled decks | `PPT_KRT_Q2FY27_*` and `PPT_NXST_Q2FY27_*` are Blackstone Connect investor-day decks (24-Nov-2026), not Q2 earnings decks, but `ppt_index.csv` and finlens tag them Q2FY27. `PPT_MINDSPACE_Q1FY27_*` is a corporate presentation (21-Aug), not the earnings deck. | Ask the data team to re-tag; freeze the real Q2 decks |
| DQ-41 | BIRET | Three LTVs | 26.7% excluding shareholder instruments (p23); 28.7% consolidated, including partners' NCD/CCD share (p23 fn1); "dry powder Rs 34 bn at 32.5% LTV" (p4, a target, not a current figure). | 28.7% consolidated for the mark |
| DQ-42 | BIRET | NOI basis | Headline +50.6% vs same-store +7.8% (p18). NOI excludes the equity-accounted North Commercial Portfolio. | Same-store |
| DQ-43 | All office REITs | Occupancy definitions differ | Embassy: by area (90%) and by value (93%), not committed. Mindspace: 95.8% excludes the Q1 acquisitions (92.1% including them). KRT: by value. NXST: "leased occupancy". | Not strictly comparable; basis stated in every cell |
| DQ-44 | BAGMANE | Debt and NOI basis | "Raised 15 Bn via LRD" (p8) vs "Rs 10 Bn drawn against a sanctioned Rs 15 Bn" (p8 fn4). LTV divides Jun-26 net debt by Dec-25 GAV. Q1 NOI is an unaudited management estimate, compared with draft-offer-document figures. | Flagged on the card |
| DQ-45 | BAGMANE | Extraction error | Solar balance cost shows as "70.7 Bn" (p25), a glyph error. **Resolved 4-Dec:** the Q2 filing reads Rs 0.7 bn. | Rs 0.7 bn |
| DQ-46 | NXST | Portfolio count | "22 malls across 17 cities" (deck p4, including signed and development partnerships) vs "20 malls across 15 cities" after Diamond Plaza (news 115955). | 20 operating |
| DQ-47 | NXST | News mislabel | News id 111006 is titled "Q3 FY24 Financial Performance" but describes the Sep-2026 quarter. | Ask for a fix |
| DQ-48 | KRT | Pipeline | The deck shows a 32 msf acquisition pipeline (p17); BOB Capital (25-Sep) cites a "relatively small ROFO and development pipeline". The ROFO part is only 6.7 msf, so the two measure different things. | Both shown |
| DQ-49 | KRT | Spread basis | Spreads are on gross rents, including fit-out and car park (p19). | Not comparable with peers' spreads |
| DQ-50 | 4 REITs | QS on thin inputs | QS for EMBASSY, NXST, MINDSPACE (9.0) and BIRET (7.5) rests on news only (2 of 6 dimensions); KRT and BAGMANE are NA. | Re-score once concalls exist |
| DQ-51 | EMBASSY, BIRET | DB vs Tickertape intraday prices | Some intermediate dates differ (e.g. EMBASSY 5-Nov 416.99 vs 416.36). The 16-Sep, 2-Dec and 3-Dec closes match exactly. | Price block unaffected |
| DQ-52 | All REITs | finlens prices | `get_stock_prices` has no REIT rows. | Tickertape used |
| DQ-53 | EMBASSY | FY27 NOI guide | **Resolved 4-Dec from the PDF and transcript:** NOI 4,150-4,350, DPU 27.00-28.60, occupancy by area 92-93%. The old review's "90% → 92%" was wrong. | PDF figures |
| DQ-54 | MINDSPACE | Occupancy basis | The basis changes every quarter, so the trend is not like-for-like. On the Q2 call the CEO said 96.1% "including the acquisitions", but the press release footnote says 96.1% *excludes* them (93.8% including them). | Press release |
| DQ-55 | MINDSPACE | Distribution | 441.5 cr in the filings vs 445.15 cr on one secondary site. DPU (6.67) and the total distribution were identical in Q1 and Q2. | Filings |
| DQ-56 | KRT | DPU rounding and growth claim | Reported 1.70 / 1.72 are 1.695 / 1.723 unrounded. The company's "+11% YoY" computes to +10.4%. | 1.723; +10.4% |
| DQ-57 | KRT | NAV growth | +7% YoY (press release) vs "109 → 127, +16-17%" (deck and old review), which is measured since listing. | +7% YoY |
| DQ-58 | NXST | Q1 NOI growth | Printed as both 10% and 11% in the same deck; computes to 10.8%. | 10.8% |
| DQ-59 | NXST | Website labels | The company website files the Q2 FY27 deck as "Q3-FY27" (and similar). Each file was checked by content. | By content |
| DQ-60 | EMBASSY | FY26 re-leasing spread | "17%" in the press release vs "24%" on deck p20; the definitions probably differ. | Quarterly databook figures |
| DQ-61 | BIRET | Q2 FY26 lease rentals | 4,757 mn vs 4,747 mn in two press releases. | Immaterial |
| DQ-62 | MINDSPACE | Old deck | The "Q1" deck in `data/ppt/` is a corporate presentation. The Q1 earnings deck shows Q1 leasing of 0.9 msf and LTV of 29.7%, which the old review had as not disclosed. | Earnings deck |
| DQ-63 | NXST | Unverified items | Q2 profit (273 cr) and the Diamond Plaza closing rest on news only; no same-store NOI exists in any source. | Marked ⚠ |

## Candidates

IDs DQ-70 onwards. Moved here from the two candidate reports on 4-Dec.

| ID | Name | Issue | Detail | Which we use |
|---|---|---|---|---|
| DQ-70 | All candidates | ADTV blank | `avg_daily_value_cr_3m` in `candidate_universe_2026-12-02.csv` is blank for every developer and operating company; only REIT rows have it. finlens `avg_liq_in_cr` is used instead, and its windows differ by name (Ashiana ends 5-Nov; others 11-30 Nov). | finlens |
| DQ-71 | OBEROIRLTY | Encumbrance | **Explained 7-Dec.** finlens, Tickertape and the model all show 51.00% of shares (75.33% of promoter holding) as "pledged", unchanged Jun-25 → Sep-26. The promoter's SAST Reg 31(1) disclosure of 9-May-2025 (pp 2-4) strikes out "pledge / lien / non-disposal undertaking" and keeps "Others": a lock-in in favour of investor Alpha Wave Ventures II under a shareholders' agreement of 20-Mar-2025, "not … created to secure any borrowing". The Sep-26 BSE shareholding page could not be opened (browser-only), so this rests on the SAST filing and a news summary of the FY26 Reg 31(4) declaration. | Lock-in, not a pledge; the model flag still reads ✗ |
| DQ-96 | BIRET, NXST | Model pledge fail (holdings) | The model's `promoter_pledge_flag` is ✗ for BIRET (sponsor units 90.0% "pledged" of sponsor holding, 17.4% of units) and NXST (99.9%, 21.6%); cut-offs 39.4% and 17.1%. Embassy, Mindspace, KRT and Bagmane pass. These may be sponsor lock-in or other restrictions shown as pledged, as with Oberoi, but this is **unverified**. Both are basket holdings and both fail `summary_data_check_pass`. | Flagged on the REIT decision page; check the SHP and ask the model owner |
| DQ-97 | LODHA | Slide conflicts | FY26 collections 151.6 bn (operating slide) vs 149.6 bn (cash-flow slide); Q4 collections 52.3 vs 51.8 bn; FY26 operating cash flow 71.2 bn reported vs 69.1 bn from the quarters added up. | Operating slide |
| DQ-98 | SUNTECK, MAXESTATES, MAHLIFE | Restatements and guide wording | Sunteck H1 FY26 net cash surplus and land/BD spend were restated from 258 / 427 to 274 / 443. Max Estates FY24 pre-sales are 1,841 on one slide and 1,844 on another. Mahindra Lifespace: sources disagree on whether the Q1 call's 4,500-5,000 was a new guide or "retained". | Restated / later figure; both shown |
| DQ-99 | Several | finlens down on 7-Dec | The five deep-data names were extracted from company filings and decks, plus a few secondary web sources (marked in the CSV). Concall summaries and broker reports could not be pulled; the Oberoi Q4 FY26 and Q2 transcripts could not be retrieved. | Re-run the broker and news checks when finlens is back |
| DQ-101 | All | Negative list has no labels | `Negative list.xlsm` has no reason column. The `Dec2026` tab behaves as an MF ≥ 2.51% and default-probability ≤ 0.25 screen; removed names sit on a `Dump list` tab. "Dump" is read as "failed the MF screen" (inferred). Bagmane is on it (MF 2.03%) while the model passes it (cut-off 2). | Inferred; confirm with the manager |
| DQ-102 | RAYMONDREL | Name-search trap | Raymond Ltd is on ASM stage I; Raymond Realty (INE1SY401010) is a different company. A name-only search flags the wrong one. | Realty is clear |
| DQ-103 | 10 candidates | QS is from September | Mahindra Lifespace, Ganesh, Rustomjee, Sunteck, Raymond Realty, DB Realty, TARC, Kolte-Patil, Ashiana and SmartWorks have only 2026-09-07 QS files. Only Oberoi, Max Estates, Mahindra Lifespace and Sunteck have six dimensions. | Re-run QS for the shortlist |
| DQ-104 | PRESTIGE | Net income 224 vs company PAT 256 | The model workbook's Q2 net income (224) matches the broker figure; the company reports 256. Probably profit attributable to owners (unconfirmed). Narrows DQ-13. | Company 256 for PAT |
| DQ-105 | ABREL, SUNTECK, HORIZONIND | Model net income | ABREL's model figure (83) differs from the company's continuing PAT (143). Sunteck's four FY26 quarters do not tie to its FY26 total (204 vs 387). Horizon has missing cells. | Company figures |
| DQ-100 | All | Model rank is not the data-bank rank | `mcap_rank_trading_universe` in the model workbook is a different universe from `rebal_data_bank.mcap_rank` (e.g. Brigade 375 vs 366). | Do not mix; the data-bank rank governs the ≤ 1000 cut |
| DQ-72 | RUNWALENTR | Stale shareholding | finlens shows the pre-IPO pattern (promoter 95.16%, FII 0%) at 30-Sep. Tickertape at 31-Oct, after the IPO, shows promoter 84.6%, FII 1.4%, MF 1.1%, retail 5.3%, pledge 0. | Tickertape |
| DQ-73 | LODHA | Net debt direction; collections | The concall says net debt was "moderately reduced to ~52 bn"; PPT p10 says "+3.5 bn QoQ". H1 collections are 76.5 bn (p10) vs 76.6 bn (p11). | PPT |
| DQ-74 | ANANTRAJ | Revenue | H1 revenue 1,223.20 (p8 table) vs 1,293 (p6 chart). | p8 |
| DQ-75 | MAHLIFE | Pre-sales growth; labels | H1 pre-sales growth +60% (concall) vs +66% (PPT arithmetic). PPT p28 labels H1 FY27 figures as H1 FY26. | PPT arithmetic |
| DQ-76 | MAXESTATES | Rental | The concall extract says rental is "close to INR 700 cr annually"; PPT p16 shows 158 in FY26, and 700 is the peak target. | 158 |
| DQ-77 | GANESHHOU | PAT growth | PPT p5 says "PAT +59% YoY"; the p6 table shows −38% YoY (+59% is QoQ). | −38% YoY |
| DQ-78 | RUSTOMJEE | Collections chart; launch GDV | The p38 chart's quarterly collections (5.8 / 5.4 / 6.0 bn) do not match the p25 table (6.69 / 5.99 / 5.41). Q3 launch GDV is 886 (p41) vs 866 (concall). | p25 table |
| DQ-79 | KALPATARU | Cash | 856 (p15, debt slide) vs Cash & Bank 601 (p14). | Flagged |
| DQ-80 | PURVA | Pre-sales, margin, news labels | Q2 pre-sales 2,136 excluding Zentech (PPT) vs 2,762 including it vs "about 2,000" (concall). H1 EBITDA margin 26% (PPT) vs 15-16% (concall). News 110488 / 110053 label the quarter "Q2 FY24". | PPT, excluding Zentech |
| DQ-81 | TARC | PAT | Q2 PAT 4.05 (p6) vs 4.39 (p10). | Flagged |
| DQ-82 | EMBDL | Pipeline GDV | 19,400 (PPT) vs ~19,800 (news 99865). | PPT |
| DQ-83 | SUNTECK | Luxury launch timing | FY28 (Jefferies, news 108609) vs before end-FY27 (concall, Nepean Sea). | Both shown |
| DQ-84 | Several | Brokers missing from finlens | Reports cited in news but absent from the broker DB: Oberoi (Elara, JM), Rustomjee (4 street Buys), Sunteck (Jefferies); ABREL's post-Q2 TP cuts (Emkay, Jefferies). | News, flagged |
| DQ-85 | ABREL | Pre-sales guide | **Resolved 7-Dec from the transcripts:** management never gave an FY27 pre-sales guide. "INR 50-60 billion" was said by a Nomura analyst and "6,000-7,000 crores" by an Emkay analyst. At Q2 management said only "it is not INR 8,000 crores for sure". The earlier "8,000 cr guide, abandoned" wording was wrong. | No guide |
| DQ-86 | ABREL | H2 launches; collections basis | **Resolved:** the FY27 launch guide was 9,596 cr GDV at Q4 FY26 and Q1, and **cut to 4,728 at Q2** (the "₹9,600 crore" in news 99442 was the old plan). Q2 collections include the Birla Evara JV (752, p9); the cash-flow page excludes it (725, p30). | 4,728 |
| DQ-87 | HORIZONIND | Q2 numbers inside the concall | **Resolved 7-Dec from the real results filing (29-Oct):** revenue 215.0, EBITDA 173.5, PAT +13.9. Kotak's "net loss 13.94" has the sign wrong; PTI's "252 cr, +44%" is total income, not revenue. | Results filing |
| DQ-90 | ABREL | Q1 FY26 collections | The transcript says 445; the deck says 545. The stated +31% YoY for Q1 FY27 (713) fits 545. | 545 |
| DQ-91 | ABREL | BD total; sale value | Year-to-date additions: ~6,200 (MD) vs "almost 7,000" (CFO); strictly April-September ~4,500. Pulp-and-paper sale: 3,476 cr (results note) vs 3,498 (decks). | ~6,200 (MD); 3,498 |
| DQ-92 | ABREL | Analyst's land figure | An analyst cited "260 cr land this quarter"; the Q2 cash-flow page shows a +52 net inflow in Q2. The −282 outflow was in Q1. | PPT |
| DQ-93 | HORIZONIND | CWC filing date; Q1 figures | The CWC petition is dated 24-Sep-2025 in one source and 6-Oct-2025 in another. The Q1 deck says stabilised occupancy 96% but the Q2 call implies 95%. The Q1 net debt headline of "25 bn" is pro forma for the IPO paydown; the actual figure was 4,967 cr. | Actual filing figures |
| DQ-94 | WEWORK | Pledge level and source | ~15% (management), 17.29% (after the June release), 16.85% (30-Sep shareholding, share of all shares). The pledgee, debenture trustee and issuer come from secondary reports of the SAST filings (MEDIUM); the primary PDFs were not downloaded. | 16.85% (30-Sep) |
| DQ-95 | WEWORK | Margin guide; FCFF | Earlier note said no margin guide. Management gave 20-23% "for next year". Q2 FY26 FCFF is −14.1 or −14.2 in different decks. | 20-23%; −14.1 |
| DQ-88 | INDIQUBE | Occupancy | The concall summary's "occupancy improved to 91%" is the steady-state figure; overall is 86% (PPT). | Both shown |
| DQ-89 | NESCO, ELEVATE | Coverage | NESCO: no Q2 PPT or concall (STALE). ELEVATE: no concall. finlens has no news for 6 of the 8 operating companies. | Flagged |

## Resolved

| ID | Stock | Was | Resolution |
|---|---|---|---|
| DQ-R1 | Brigade | Net debt 2,765 (transcript) vs 2,088 (news) | Different bases, both on PPT p26: 2,765 is consolidated, 2,088 is BEL's share. Like-for-like QoQ is +547 cr (+25%). |
| DQ-R2 | Brigade / Horizon | Identical net debt of 2,765 cr | A genuine coincidence (Horizon concall `6ae4119f`, 29-Oct, p4; Brigade PPT p26). |
| DQ-R3 | Godrej | H1 pre-sales 16,669 | A typo; the PPT shows 16,659 (p12). |
