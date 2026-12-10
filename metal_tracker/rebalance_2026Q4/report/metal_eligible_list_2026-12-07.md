# Metal Tracker: eligible stocks, Dec-26 (for PPT download)

Prepared 2026-12-07. Universe: DB `rebal_data_bank` 2026-12-04, Metals & Mining, mcap_rank <= 1000 (55 names). Eligibility: model workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx` (model `date` column 2026-11-20; `trading_on_2026-12-02`; MF cut-off 2.5), with `model_final` (date 2026-12-02, MF cut-off 2) alongside. Full flags and fail comments for all 55: `../data/metal_eligibility_2026-12-07.csv`.

**Cut-off check:** neither model file is dated Friday 4-Dec (mf_2_5: 20-Nov with prices to 2-Dec; model_final: 2-Dec). The DB data bank is 4-Dec. Confirm which run the manager treats as the cut-off.

**PPT status:** no Q2 FY27 presentation exists for any of the 55 in the PPT pipeline or in S3 `aiPPT_output` (only Q3 FY26 for TATASTEEL, JINDALSTEL, SAIL, NMDC, SHYAMMETL; Q4 FY26 for AEROFLEX). All need a download. Inventory: `../data/ppt_inventory_2026-12-07.csv`.

## A. Current holdings (12) - download all, whatever the flags
| Ticker | Model (mf_2.5) | Note |
|---|---|---|
| JSWSTEEL, HINDALCO, TATASTEEL, JINDALSTEL, SAIL, NMDC, NATIONALUM, JSL | PASS | |
| WELCORP | PASS | **ASM Stage I** (NSE list 27-Nov: LTASM-I; finlens 6-Dec: Stage I from 4-Dec). The model passes it because its ASM check counts only some stages. FLAG. |
| APLAPOLLO | **FAIL** (in ASM) | NSE list 27-Nov: STASM-I. finlens 6-Dec: **clean**. Sources disagree; confirm current NSE status. |
| SHYAMMETL | **FAIL** (MF holding 1.76 vs cut-off 2.5, also fails at 2) | |
| MOIL | **FAIL at 2.5** (MF 2.36); passes at 2 | Depends on the MF cut-off. |

## B. Candidates that pass, scope clear (6) - download
| Ticker | Name | mcap_rank (DB) | ADTV cr | Group |
|---|---|---|---|---|
| RATNAMANI | Ratnamani Metals & Tubes | 438 | 9.5 | pipes |
| JINDALSAW | Jindal SAW | 453 | 47.0 | pipes |
| GPIL | Godawari Power & Ispat | 466 | 31.0 | steel |
| MAHSEAMLES | Maharashtra Seamless | 740 | 26.8 | pipes |
| VENUSPIPES | Venus Pipes & Tubes | 927 | 46.4 | pipes (stainless) |
| KSL | Kalyani Steels | 962 | 9.8 | steel |

Pipes are in only if the manager keeps the pipes sub-industry (held today). VSSL (Vardhman Special Steels) passes at MF cut-off 2 but fails at 2.5 (MF 2.46); treat as a borderline add.

## C. Candidates that pass, scope pending (7) - download if you want to keep options open
| Ticker | Name | mcap_rank | ADTV cr | Scope question |
|---|---|---|---|---|
| PTCIL | PTC Industries | 223 | 62.3 | precision castings |
| USHAMART | Usha Martin | 491 | 37.7 | wire ropes |
| GRAVITA | Gravita India | 560 | 30.9 | recycler |
| JAINREC | Jain Resource Recycling | 603 | 33.8 | recycler |
| MIDHANI | Mishra Dhatu Nigam | 684 | 73.6 | defence alloys |
| SBCL | Shivalik Bimetal | 711 | 29.4 | bimetal; **ASM Stage I per finlens (4-Dec)** |
| BANSALWIRE | Bansal Wire | 908 | 4.1 | wires |

## D. Fail the model checks (30 candidates) - not recommended for download
Reasons are in the CSV. Main groups:
- **MF holding below cut-off (26 names; 19 fail only on this):** HINDZINC, LLOYDSME, HINDCOPPER, KIOCL, SARDAEN, RKFORGE, BHARATCOAL, GALLANTT, NSLNISP, VISL, JAYNECOIND, SANDUMA, SUNFLAG, AEROFLEX, JAIBALAJI, IMFA, MANINDS, SAMBHV, GOODLUCK, SURYAROSNI, AONESTEELS, RATNAVEER, ASHAPURMIN, VSSL, STEELCAS, KIRLOSIND. Several also fail a second check (HINDZINC and JAYNECOIND on pledge; LLOYDSME and VISL on SDP; GOODLUCK, AONESTEELS and RATNAVEER on liquidity).
- **Promoter pledge (Vedanta group):** VEDL and VAML, 99.995% pledged.
- **Other (2):** KIRLFER (PTT), CMRGREEN (SDP 0.209 vs 0.2, and liquidity).
- RKFORGE, BHARATCOAL, IMFA and ASHAPURMIN are on the manager's "scope pending" list but fail the checks anyway.

## Open items
1. Which run is the cut-off (see top)? Which MF cut-off applies to trackers (2.5 or 2)? It flips MOIL and VSSL.
2. APL Apollo and Welspun ASM status differ between the NSE list, the model and finlens; check NSE live before the rebalance.
3. Theme scope (PLAN decision M2) for section C.
4. DECNGOLD (Deccan Gold) is not in the DB's 55 and fails PTT in the model.
