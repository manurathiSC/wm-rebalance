# Metal Tracker, Dec-26: data QA (source conflicts and gaps)

Prepared 2026-12-07. Items the decisions page and scorecards cite. Rule: flag conflicts, never silently pick one. The full per-stock lists (about 8-12 items each) are in the `DQ` section of each `../data/evidence/<TICKER>_evidence_Q2FY27.md`; this file keeps the ones that touch a call, plus the cross-stock items.

**ID scheme:** `DQ-<code>-<n>` = item `n` in that stock's evidence file. Codes: APL = APLAPOLLO, WEL = WELCORP, JSL = JSL (Jindal Stainless), JST = JINDALSTEL, JSW = JSWSTEEL, SAIL, SHY = SHYAMMETL, HIN = HINDALCO (file ids `DQ-H<n>`), NAL = NATIONALUM (`DQ-N<n>`), NMD = NMDC (`DQ-M<n>`), MOI = MOIL (`DQ-O<n>`), TAT = TATASTEEL. `DQ-X<n>` = cross-stock items below.

## A. Cross-stock and process items
| ID | Item | Sources | Effect |
|---|---|---|---|
| DQ-X1 | **Model run and date.** `mf_2_5_non_model` carries `date` 2026-11-20 with `trading_on_2026-12-02`; `model_final` carries `date` 2026-12-02 (file stamped 5-Dec 16:15). Neither is the 4-Dec cut-off. MF cut-off is 2.5 in one and 2 in the other. | the two workbooks in the Dec 2026 Drive folder | Flips MOIL (fails at 2.5 only) and VSSL. Which applies to trackers is decision D4. |
| DQ-X2 | **ASM check semantics.** The model's ASM column counts only some stages ('Select only LT Stage 3 and 4 and ST Stage 1 and 2'), so Welspun's LTASM-I passes it; APL Apollo's STASM-I fails it. The meaning of `ptt_fail`, `asm_flag`, `gsm_flag` (1 = pass) is assumed from the 'passing cases' row, not confirmed. | `ASM stocks.xlsm`, model sheet header | Why model and exchange list disagree. |
| DQ-X3 | **Eligibility columns read 1 = pass.** JSW's file notes the header `ptt_fail` suggests the opposite; I read 1 as pass because Shyam's failing MF-SDP shows 0. | `metal_eligibility_2026-12-07.csv` | Confirm with the model owner. |
| DQ-X4 | **Deck labels.** S3 `aiPPT_output` tags four decks `Q2FY27` that are not results decks (APLAPOLLO and TATASTEEL: the 23-Nov transaction decks; WELCORP: Investor Day; MOIL: Investors and Analysts Meet). Real results documents were fetched from company IR pages and frozen in `data/filings/`. | `ppt_inventory_2026-12-07.csv`, `data/filings/` | The processed-JSON pipeline should not be used for these four. |
| DQ-X5 | **No daily price series frozen.** Price causes for single days are 'not found in sources' except the APL Apollo and Tata Steel transaction days. Shyam's +28.7% has no stated driver. | `return_attribution` CSV | Attribution is period-level only. |
| DQ-X6 | **Cockpit performance series ends 19-Oct** and the Redash index ends 3-Dec (lags a day). The return window ends 3-Dec for every stock. | DB `smallcase_series`, Redash 2396 | Final window moves once the cut-off is fixed. |
| DQ-X7 | **Contribution sum vs index.** Start-weight x return sums to -4.26 pp; the index fell 3.84%. | `return_attribution` CSV | Treat contributions as ±0.5 pp. |
| DQ-X8 | **No commodity price source** for the context table. | - | Commodity share of each return is estimated from Nifty Metal and peers only. |
| DQ-X9 | **Fetching.** NSE and BSE search pages and APIs return 403 to scripts. Documents came from company IR pages and direct NSE archive links. For NMDC the agent read the company site's public feeds, which use an API key embedded in the site's own page code (the manager has not been asked about this route). | agent reports | No effect on numbers; flagged for transparency. |

## B. APL Apollo and Tata Steel transaction
| ID | Item | Sources | Effect |
|---|---|---|---|
| DQ-APL-9 | **ASM status:** model 'in_asm' (also on the 27-Nov NSE list as STASM-I); finlens 6-Dec says clean. | model CSV, NSE list, finlens | Decides D2 for APL Apollo. Check NSE live. |
| DQ-APL-7 | **Deal numbers.** 26.6% (decks) vs 26.38% (brokers/news); 16.47% (Axis, news) vs 16.61% (Centrum), same 46.1 mn shares on different share bases (d); '9.91%' means two things (already bought by Tata on 23-Nov; and retained by S Gupta) and the text cannot say whether it is the same shares; completion March 2027 (Tata) vs Mar-28 (JM). | Tata and APL decks; brokers; news | Do not quote a single stake figure without the filing. |
| DQ-TAT-10 | **No company or exchange filing** for the 1-Dec revision is in the pack. Reported by news ids 117298 and 117255 (1-Dec) and four brokers dated 1-2 Dec (Centrum, two Axis Direct, PL Capital). | `APLAPOLLO.md`, `TATASTEEL.md` | Treat as reported, not confirmed. |
| DQ-APL-2 | Management said brand-plus-roofing grew 20% 'in the first half' (call p.2); the deck gives H1 +5.3% (d) and only Q2 at +19.9% (d). | call, deck | APL volume mark rests on the deck. |
| DQ-APL-1 | Deck slide 18 prints H1 EBITDA/t as 11,521; management agreed it was a typo (call p.10); correct figure Rs 5,791. | deck, call | None. |
| DQ-APL-8 | News shows ICICI Sec and Axis Capital at Sell on 25-Nov; documents show Axis Direct at Buy TP 1,835 the same day. Different Axis entities, not reconciled. | news 116251, broker docs | Broker mix shown with both. |
| DQ-TAT-6 | Tata Steel Q1 FY27 net debt and Q1/Q2 FY26 net debt are not in any source; Q1 FY27 call text is not in the pack. | - | Prior-quarter comparisons rely on the Sep-26 rationale text. |

## C. Stock-level conflicts that touch a mark or a call
| ID | Item | Effect |
|---|---|---|
| DQ-WEL-8 | Welspun ASM: model clear, finlens Stage I from 4-Dec, NSE list LTASM-I on 27-Nov. | D2. |
| DQ-WEL-9 | Welspun working-capital days -49 (Investor Day deck, definition unstated) vs positive net trade working capital Rs 3,714 cr (d) in the statements; H1 OCF of Rs 3,108 cr leans on +Rs 2,708 cr from other current liabilities (nature not stated; customer advances is a guess). | Cash flow mark carries `!`. |
| DQ-WEL-4 | Welspun H1 capex Rs 1,616 cr (deck, press release) vs Rs 1,485 cr (cash flow) vs about Rs 1,500 cr (call). | Cash flow figure uses 1,485. |
| DQ-WEL-1 | Welspun deck volume slides lose series labels in extraction; volumes were read from rendered chart images. | Volume mark carries `!`. |
| DQ-JSL-3 | JSL net debt guidance Rs 2,500-2,800 cr (call) vs Sep-26 actual Rs 3,121 cr (deck); unclear if the guide is year-end, a different definition, or a change. | Balance-sheet mark uses the ratio (0.55x). |
| DQ-JSL-1 | JSL realisation: deck -0.2% QoQ; an analyst on the call says -6.5% and management did not correct it. | EBITDA/t mark uses the deck. |
| DQ-JSL-7 | No Q2 FY27 broker report and no official PDFs for JSL. | Broker view n/d. |
| DQ-JST-3 | Jindal Steel Angul BF ~11,000 tpd (Sep-26 text, from Q1) vs ~10,000 tpd (Oct-26 call). | Capex mark. |
| DQ-JST-2 | Jindal Steel value-added mix 57% (one executive) vs 'more than 65%' (another, same answer) vs 66% in the Sep-26 row. | Watch item recorded NOT DELIVERED on 57%. |
| DQ-JSW-2 | JSW EBITDA/t Rs 13,326 (MOSL and my derivation) vs Rs 13,920 (Systematix). | Mark uses 13,326. |
| DQ-JSW-5 | Eligibility header `ptt_fail` reads opposite to the values (see DQ-X3). | - |
| DQ-SAIL-1 | SAIL FY27 sales guide prior value: Sep-26 row says ~22.5 mt; Axis and PL say 22 mt; the CFO's remarks on the call mix 22 mt crude and 21 mt saleable. | Cut is certain; its size is 0.5-1.5 mt. |
| DQ-SAIL-5 | SAIL EBITDA Rs 4,561 cr (company) vs Rs 4,216-4,220 cr (brokers); EBITDA/t Rs 8,771 (d) vs Rs 8,170-8,178 (analyst, PL). | EBITDA/t mark rests on (d). |
| DQ-SAIL-4 | 'Ore auction', 'Krakatau JV' and 'sub-grade stock' appear in no Q2 source, so those Sep-26 conditions cannot be tested. | NO EVIDENCE. |
| DQ-SHY-2 | Shyam changed depreciation from written-down value to straight-line this quarter; Q1 and Q2 FY26 are not restated, so YoY and QoQ PAT, ROE and ROCE are not like-for-like. Depreciation Rs 110 cr vs 265 cr explains Rs 155 cr of the Rs 189 cr QoQ rise in PBT. | Profit mark 🟡. |
| DQ-SHY-3 | Shyam cash Rs 1,115 cr (deck p.47) vs Rs 22.1 cr (balance sheet) vs net debt Rs 192 cr (after liquid investments). | Balance-sheet mark uses the stated net debt. |
| DQ-SHY-4 | Shyam Sep-26 text 'free cash flow negative every year since FY23, ROE 9%' vs deck FY24 capex 88% of OCF and ROE 14%. | Watch item PARTIAL. |
| DQ-HIN-1 | Hindalco headline EBITDA Rs 13,757 cr (+42%) vs segment EBITDA Rs 13,869 cr (+52%) in the same deck; Q1 reported EBITDA includes +Rs 2,287 cr of unallocable items. | Profit mark 🟡. |
| DQ-HIN-2 | Absolute aluminium cost per tonne and its split not disclosed. | Spread mark rests on EBITDA/t and +5% cost. |
| DQ-NAL-1 | Nalco EBITDA Rs 2,659 cr (deck, includes other income) vs Rs 2,411 cr (Axis; excludes it): margin 49% vs 44%. | Spread mark uses 44.5%. |
| DQ-NAL-5 | Nalco aluminium cost per tonne, OCF, cash and debt not disclosed; power and fuel reclassified (captive coal moved), so line items are not like-for-like. | Cost-trigger untestable. |
| DQ-NMD-1 | NMDC EBITDA Rs 2,436 cr (company, includes Rs 494 cr other income) vs Rs 1,940 cr (all three brokers, excludes it): YoY +2% vs -3%. | Profit mark 🟡. |
| DQ-NMD-2 | NMDC Karnataka claim Rs 15,786 cr (Sep-26 text) vs Rs 16,188.56 cr (filing). | Watch item PARTIAL / CONFLICT. |
| DQ-NMD-3 | NMDC press release says the pellet plant is 'commissioned'; the filing says maiden production only and Rs 3,571.51 cr still in CWIP. | Capex mark 🟡. |
| DQ-NMD-6 | No Q2 concall, no guidance, no monthly price changes for Oct-Nov. The results filing is a scan (OCR noisy); balance-sheet and cash-flow figures were not cross-checked to a second source. | Balance-sheet and cash-flow marks. |
| DQ-MOI-1 | MOIL results filing is a scan with unusable OCR; numbers come from page images and agree with the press release. Consolidated pages were not read. | Standalone only. |
| DQ-MOI-2 | MOIL 'NSR Rs 9,754' (Sep-26 text, Q1) vs 'blended realisation Rs 9,025' (Systematix, Q2): may not be the same measure. Like-for-like from filings, Q1 is Rs 10,050 or Rs 9,757, so the fall is -9% to -10%. | Spread mark 🔴 either way. |
| DQ-MOI-3 | Only the September monthly update is on file; Oct and Nov volumes are n/d. | Q3-to-date unknown. |
| DQ-MOI-5 | Systematix FY27E production 2.2 Mt and sales 1.9 Mt vs management target 2.585 Mt. | Target treated as the company's. |
| DQ-QS-1 | **QS coverage.** MOIL QS is Q1-era (7-Sep); MAHSEAMLES, KSL, MIDHANI, SBCL, BANSALWIRE too; VENUSPIPES and VSSL have none in S3. NMDC, Shyam, Jindal Steel, MOIL, GPIL, JAINREC, PTCIL, RATNAMANI QS rest on 2-4 of 6 dimensions. | Not comparable with a full 6-dimension QS. |

## E. Narrative-source conflicts (added 2026-12-08; from the concall summaries, QS evidence and broker text)
| ID | Item | Effect |
|---|---|---|
| DQ-QS-2 | **APL Apollo QS is not a like-for-like rise.** September's 3.9 was a cap (news-positives dimension 2; uncapped 6.3). Now 5.8 uncapped, so like for like -0.5, not +1.9. The deal dimensions (brokers' opinion 8, brokers' risk 5, news +7 / -3) describe the original 23-Nov deal; QS broker input stops at 25-Nov. | Earlier statements of "+1.9" are withdrawn. |
| DQ-QS-3 | **QS changes are often basis changes.** Many September scores were capped or had NA dimensions (JSW, SAIL: management and risk dimensions NA in Sep; Godawari: call dimensions dropped, news-negatives 5 -> 10; Ratnamani: previous score news-only). | Compare QS only on the same dimensions. |
| DQ-JSL-9 | **JSL Q2 broker notes:** DB has 0; S3 QS source lists three (doc ids b5cd5423, c084c584, c1404078; anchor 24-Oct), all Buy, ICICI Rs 835, Systematix Rs 849, Motilal Rs 910 (from QS text). Notes not in the DB. | Freshness audit and card corrected. |
| DQ-JSW-9 | **JSW net debt:** Systematix about Rs 514bn (rising vs end-FY26) vs deck Rs 44,482 cr (down Rs 1,675 cr QoQ). Not reconciled. | Mark uses the deck. |
| DQ-JST-9 | **Jindal Steel:** QS brokers'-risk range for net debt (Rs 147-187bn) includes the Systematix Rs 187bn that the evidence file had discarded as out of line. | Treat QS risk score with care. |
| DQ-APL-12 | **APL Apollo DB call negatives** state a Rs '6,000 crore' EBITDA target falling to Rs '5,500-5,600 crore': a per-tonne figure, not crore. QS management score 8 repeats the '+20% H1' claim the deck contradicts. | Do not quote the DB negatives for APL's EBITDA. |
| DQ-SAIL-9 | **SAIL DB call negatives** quote '38-39 mt', '56 mt target', '48-50 mt' and '100 mt' figures that conflict with the deck; they look like a summary error. | Not used. |
| DQ-SHY-9 | **Shyam evidence file** said H2 volume needs 'about 25% above Q2 run-rate'; it is about +4% on Q2 x 2 and +10% on H1. Corrected in the file. | Card was already right (+10% vs H1). |
| DQ-KSL-7 | **Kalyani Koppal order** (14-Jul, CPCB closure) is inside the quarter, yet Q2 revenue rose 6.4% QoQ; plant status and Koppal's share of output are in no file. QS 2.5 is built on it. | Condition C1 for the shortlist. |
| DQ-JSA-13 | **Jindal SAW broker net debt path** (Systematix: Rs 37.1bn rising to Rs 72.8bn by FY29E) conflicts with the company's Rs 21.7bn consolidated and with 'debt falling'. | Card keeps the company figure. |
| DQ-WB-1 | **WB is not used.** DB WB is 2026-09-09 for all 26 names; S3 `aiWBAnchor_output` not checked (AWS login expired). Whether WB was run for Metal this cycle is not confirmed. | Open question for the manager. |

## D. Gaps (n/d in every source)
- Coking-coal and iron-ore cost per tonne: JSW, Jindal Steel, SAIL, Shyam, Tata Steel.
- Operating cash flow for Q2 alone: n/d for most names (half-year only). Not disclosed at all as a figure: JSL, SAIL, JSW, Jindal Steel, Nalco.
- Capacity utilisation percentage: Jindal Steel, Shyam (group), SAIL, JSL (analyst's figure only).
- Net debt and net debt/EBITDA: SAIL (gross borrowings only).
- Q1 FY27 filings and transcripts for Tata Steel and several others: Q1 comparisons rest on the Sep-26 rationale text.
- Broker reports since 16-Sep: none for JSL and Shyam; one for Welspun.

---
Changelog: 2026-12-07 first version.
