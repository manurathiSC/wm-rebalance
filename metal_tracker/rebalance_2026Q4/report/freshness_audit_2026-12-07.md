# Metal Tracker, Dec-26: freshness audit (Gate 1)

Run 2026-12-07 for the 12 holdings and the 14 candidates that pass the `mf_2_5_non_model` model checks (see `metal_eligible_list_2026-12-07.md`). Results quarter: **Q2 FY27** (to 30-Sep-2026); results cut-off for "STALE" = 2026-10-15. Data files are in `../data/` (`freshness_SCTR_0008_2026-12-07.csv`, `qs_custom_2026-12-07.csv`, `ppt_inventory_2026-12-07.csv`, `ppt/`).

## 1. Bottom line
- **Ready:** fundamentals (data bank 2026-12-04), QS dated 2026-12-01 in S3 for 18 of 26 names (11 of 12 holdings), Q2 FY27 PPTs for 24 of 26 names, Q2 FY27 concalls for 18 of 26.
- **Not ready, holdings:**
  - **4 of the 12 holding decks are not results decks:** APLAPOLLO, TATASTEEL, WELCORP, MOIL. Real Q2 FY27 results decks are needed.
  - **NMDC and MOIL have no Q2 FY27 concall** (latest Q4 FY26), and MOIL has no Q2 QS (S3 QS is 2026-09-07, Q1 FY27).
  - **Broker coverage is missing for SHYAMMETL and thin for JSL** (latest report Aug, none for Q2).
- **Not ready, candidates:** KSL and MIDHANI have no Q2 deck; KSL, PTCIL, MAHSEAMLES, GPIL, USHAMART, MIDHANI have no Q2 concall; QS is Q1-era for MAHSEAMLES, KSL, MIDHANI, SBCL, BANSALWIRE and missing for VENUSPIPES and VSSL.
- **Smallcase series:** the cockpit performance series ends **2026-10-19** -> STALE. Use Redash 2396 (not yet pulled).
- **One event to know before scoring:** on 2026-11-23 Tata Steel and the promoters of APL Apollo announced a comprehensive agreement to build a steel tubes and coated-products business of 15.5 mtpa capacity (Tata Steel press release and deck; APL Apollo's own 23-Nov deck is titled "Sampoorna: covering the whole steel chain"). Both are held. Read both decks before marking either.

## 2. Smallcase-level sections
| Section | As of | Flag |
|---|---|---|
| `rebal_data_bank` (fundamentals) | 2026-12-04 (balance sheet to 30-Sep-26, annual P&L to FY26) | ok |
| Drifted weights | 2026-12-03 | ok |
| Performance series (`smallcase_series`) | 2026-10-19 | **STALE** |
| Manager comments (`company_comment`) | 2026-09-16, 12 comments | last rebalance; read for last quarter's rationale |
| Negative list | 2026-12-04 | ok |
| WB | 2026-09-09 | not used in Dec26 |
| Model eligibility | mf_2_5: model date 2026-11-20, trading flag 2026-12-02; model_final: 2026-12-02 | cut-off 4-Dec not carried by either |

## 3. Holdings (12)
| Ticker | Q2 deck (S3) | Deck type | Concall | QS S3 (1-Dec) | Broker (latest; Q2 reports) | Note |
|---|---|---|---|---|---|---|
| JSWSTEEL | yes | results | Q2, 29-Oct | 6.8 (all 6 dims) | 25-Oct; 2 | |
| TATASTEEL | yes | **not results** (APL Apollo deal) | Q2, 12-Nov | 6.7 | 2-Dec; 8 | need Q2 results deck |
| JINDALSTEL | yes | results | Q2, 30-Oct | 8.0 (4 of 6; no news dims) | 25-Oct; 3 | |
| SAIL | yes | results | Q2, 31-Oct | 6.5 | 29-Oct; 3 | |
| SHYAMMETL | yes | results | Q2, 7-Nov | 8.5 (4 of 6; no broker) | **none** | |
| JSL | yes | results | Q2, 28-Oct | 6.7 | DB: 5-Aug; **0 for Q2**. S3 QS lists three Q2 notes (24-Oct, Buy) | DB broker STALE; DB vs S3 conflict |
| APLAPOLLO | yes | **not results** (alliance deck) | Q2, 29-Oct | 5.8 (up from 3.9) | 2-Dec; 9 | need Q2 results deck |
| WELCORP | yes | **investor day** (23-Nov; partial H1 FY27) | Q2, 4-Nov | 8.2 | 1-Nov; 1 | need Q2 results deck |
| HINDALCO | yes | results | Q2, 12-Nov | 7.3 | 11-Nov; 4 | |
| NATIONALUM | yes | results | Q2, 9-Nov | 7.8 | 4-Nov; 2 | |
| NMDC | yes | results | **Q4 FY26 (3-Jun) -> STALE** | 6.2 (4 of 6; no concall) | 14-Nov; 3 | |
| MOIL | yes | **analyst meet** (26-Nov; some H1 sales and revenue) | **Q4 FY26 (20-Mar) -> STALE** | **8.2 as of 7-Sep, Q1 FY27** (4 of 6) | 3-Nov; 1 | need results deck and fresh QS |

QS moves since 7-Sep among holdings: NMDC -1.6, JSWSTEEL -1.0, SAIL -1.0, JSL -0.8; APLAPOLLO +1.9 (a cap artifact: September's 3.9 was capped, uncapped 6.3, so like for like -0.5), TATASTEEL +0.8, WELCORP +0.7, JINDALSTEL +0.5. Where QS is built on 4 of 6 dimensions it is not comparable with a full one.

## 4. Candidates passing the model (14)
| Ticker | Q2 deck | Concall | QS S3 | Broker | Gap |
|---|---|---|---|---|---|
| RATNAMANI | yes, results | Q2 | 7.2 (4 of 6; down 2.3) | latest 19-May; none for Q2 | broker stale |
| JINDALSAW | yes, results | Q2 | 5.8 | 1 Q2 | |
| GPIL | yes, results | **Q1 (13-Aug)** | 9.0 (2 of 6) | **none** | concall, broker; QS thin |
| MAHSEAMLES | yes, results | **Q3 FY26** | **Q1 FY27 (7-Sep)**, 2 of 6 | none | concall, QS, broker |
| VENUSPIPES | yes, results | Q2 | **none in S3** | 6-Nov; 2 | QS |
| KSL | **no deck** | **none** | **Q1 FY27**, 2.5 (2 of 6) | none | deck, concall, QS, broker |
| PTCIL | yes, results | **none** | 8.5 (4 of 6) | stale (2-Jun) | concall |
| USHAMART | yes, results | **Q1 (3-Aug)** | 3.9, capped (ED/CBI action in news) | stale (30-Jul) | concall, broker; governance flag |
| GRAVITA | yes | Q2 | 7.7 | 29-Oct; 2 | |
| JAINREC | yes | Q2 | 7.0 (2 of 6) | stale (4-Aug) | broker |
| MIDHANI | **no deck** | **Q1** | **Q1 FY27** | 19-Nov; 1 | deck, concall, QS |
| SBCL | yes (Investor Briefing) | Q2 | **Q1 FY27** | none | QS, broker; **ASM Stage I** |
| BANSALWIRE | yes | Q2 | **Q1 FY27** | none | QS, broker |
| VSSL | yes | Q2 | **none in S3** | none | QS, broker; fails model at MF 2.5 |

## 5. What is needed to close the gaps (owner: manager unless noted)
1. **Q2 FY27 results decks:** APLAPOLLO, TATASTEEL, WELCORP, MOIL (holdings, high priority); KSL, MIDHANI (candidates).
2. **Q2 FY27 concalls into the DB / S3:** NMDC, MOIL (holdings); GPIL, MAHSEAMLES, USHAMART, PTCIL, KSL, MIDHANI (candidates). S3 `aiConcall_output` was checked and has no Q2 FY27 for these. If transcripts are not out or not loaded, I use the company's IR page and the BSE / NSE filings, as for Realty REITs.
3. **QS re-run for Q2:** MOIL (holdings); MAHSEAMLES, KSL, MIDHANI, SBCL, BANSALWIRE, VENUSPIPES, VSSL (candidates).
4. **Broker reports:** SHYAMMETL and JSL (holdings) have no Q2 coverage in the DB; treat as "no broker view" unless loaded.
5. **Surveillance:** confirm APL Apollo (STASM-I on the NSE list of 27-Nov; clean in finlens on 6-Dec), Welspun (ASM Stage I from 4-Dec) and SBCL (Stage I from 4-Dec) on NSE live.

## 6. Source conflicts logged
- DQ-1: APL Apollo ASM: model and NSE list (27-Nov) say listed; finlens (6-Dec) says clean.
- DQ-2: Welspun ASM: model passes it (its ASM check counts only some stages); NSE list says LTASM-I; finlens says Stage I from 4-Dec.
- DQ-3: model date: `mf_2_5_non_model` says 2026-11-20, `model_final` says 2026-12-02; neither is the 4-Dec cut-off. MF cut-off differs (2.5 vs 2), flipping MOIL and VSSL.
- DQ-4: Deck labels: APLAPOLLO, TATASTEEL, WELCORP and MOIL are tagged `Q2FY27` in S3 but are not results decks.
