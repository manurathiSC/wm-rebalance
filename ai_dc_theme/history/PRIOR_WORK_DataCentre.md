# AI & Data Centre theme (SCNM_0027): what we did before (May-26 launch, Sep-26 rebalance)

Written 2026-12-08 from the files in `May26_launch/` and `Sep26_rebalance/` (copied from Drive `Manu/Rebalance/May26/Data Centre/` and `SEP26/DataCentre/` + `SEP26/Close/`). Weights are from Redash 1235. Nothing on Drive was changed. Read section 1 first; it covers what carries forward into the new quarterly process.

## 1. What carries forward

| Keep | Change |
|---|---|
| **The evidence idea.** Grade each company on whether its DC exposure is *quantified* (MW, DC revenue, DC orders, % share), *named without numbers*, *inferred*, or *not found*, per source (concall, PPT, news, broker). | **Grading by regex/keyword is unreliable.** "A — Quantified" fired on any number near a keyword, even in non-DC passages: Airtel's from Airtel Africa, L&T's from L&T Finance, Reliance's from Reliance Retail. The keyword `dc` also matched solar "GW DC" (direct current), so the solar and wind names got A, while Netweb, an AI-server maker, got only B. New rule: every grade needs a **quoted DC passage with source and page**, checked by the agent. |
| **The 47-name checked universe and its labels** (DC Fit, exposure category, group). This is the starting seed for `config/sectors/ai_dc.yaml`. | **DC Fit labels were assigned "from universe classification", not from evidence.** They are re-based on evidence each quarter. |
| **Hard checks** (ASM/GSM, pledge, liquidity) as gates. | **Two launch names broke the stated hard rules:** TD Power (ASM I) and KRN (intraday liquidity minimum 2.1% vs 20%). Black Box was added in Sep with no recorded reason. From now on an override is allowed only as a **logged manager decision** with a reason (`decision_log.csv`). |
| **The dated watch items** (section 6). They become last-quarter watch items for the Dec-26 review. | **Several facts conflict across the May documents** (section 7). Re-verify from Q2 FY27 sources before using any number. |
| **Value-chain thinking**: owners/operators, build (EPC/MEP), power, cooling, cables, compute, connectivity, green power. | **Four different taxonomies were used** (the value-chain SVG, the factsheet's 5 layers, the report's hierarchy, the per-stock categories). One is now fixed in `ai_dc.yaml`. |

**For the Dec-26 review of the 14 holdings:**
1. Re-check Black Box, TD Power and KRN against the current workbook hard checks.
2. Netweb now fails the liquidity check.
3. Test each holding's DC evidence against Q2 FY27 sources: S3 `aiConcall_output/{T}/Q2FY27/`, `aiBrokerReport_output/`, `aiPPT_output/`.

## 2. Timeline and baskets

| Date | Event | Names |
|---|---|---|
| 26-May-26 | Discovery: concall-embedding screen ("DC EPC" and "DC Equipment" sub-sector definitions; a company advanced if any chunk scored ≥ 0.80 similarity in more than 10% of chunks, or ≥ 0.85 on its best chunk), then an LLM sanity check | 92 candidates (`NewStocks.xlsx` → `LLM Comments`: 4 Pure Play, 11 High, 41 Medium, 36 Low) |
| 27-May-26 | Checked universe: rank ≤ ~1000 (inferred: the 9 Medium/High names dropped all have rank > 1000), Low-fit names dropped | 47 (+ CG Power added later = 48) |
| 26/27-May | Scoring report (`dc_theme_portfolio_report.md`, rules in `SCORING_RULES.md`) | 10 Tier 1, 18 Tier 2, 14 Watch, 5 Exclude (ASM) |
| 1–3-Jun | Manager write-ups (`india_dc_portfolio_report.html`, `DC_Portfolio_Research*.html`, 4 SVGs) and the factsheet (`India_Data_Centre_Smallcase.pdf`) | 21–22 name deep-dive basket |
| 3-Jun | Draft 13 had RailTel; the final 13 swapped in TD Power | 13 |
| 8-Jun-26 | **Launch** (Redash 1235; the xlsm weight sheet says rebalance date 4-Jun) | 13 |
| 17-Sep-26 | **Rebalance**: Black Box added, nothing removed. The Sep universe file kept 46 of the 48 (dropped TIIL and Oswal Pumps: "No DC Business"). No Sep scoring, rationale or decision record exists in these folders. | 14 |

**Weights (Redash 1235, %).** Recorded as found; we never suggest weights.

| Ticker | 8-Jun-26 | 17-Sep-26 | May DC Fit / DC score / tier | Launch segment |
|---|---|---|---|---|
| BHARTIARTL | 8.00 (capped from 17.3) | 10.00 | High / 7 / T2 | DC Developers & Operators |
| KEI | 9.10 | 8.12 | Med / 7 / T1 | Electrical & Grid |
| TECHNOE | 7.10 | 8.07 | Med / 7 / T1 | DC Developers & Operators |
| BBOX | – | 7.49 | High / 4 / **Excluded (ASM I in May)** | – |
| CGPOWER | 7.97 | 7.44 | **not scored** | Electrical & Grid |
| CUMMINSIND | 9.30 | 7.30 | Med / 7 / Watch | Power Infrastructure |
| SCHNEIDER | 7.00 | 7.18 | High / 7 / T1 | Electrical & Grid |
| SIEMENS | 8.77 | 7.00 | Med / 6 / Watch (WB 36) | Electrical & Grid |
| NETWEB | 6.89 | 6.89 | Pure Play / 8 / T1 | AI Infrastructure & Servers |
| ANANTRAJ | 6.35 | 6.41 | High / 8 / T2 | DC Developers & Operators |
| KRN | 5.85 | 6.09 | Med / 4 / T2 (**liquidity hard fail**) | Cooling & Thermal |
| TDPOWERSYS | 7.20 | 6.01 | High / 4 / **Excluded (ASM I)** | Power Infrastructure |
| BLUESTARCO | 9.68 | 6.00 | Med / 7 / T2 | Cooling & Thermal |
| GVT&D | 6.79 | 6.00 | Med / 2 / Watch (WB 15, no data) | Electrical & Grid |

- The factsheet says "equal weighted". The launch weights were not equal: the method behind the xlsm "Recommended Weight" is not stated, and Bharti was capped at 8%. Separately, `india_dc_portfolio_report.html` proposed bucket weights. These three contradict each other.
- **T1 names not selected:** Power India (Hitachi), Reliance, APAR, Marine, Power Mech. Watch-tier names selected: Cummins, Siemens, GE Vernova T&D. **The selection followed the manager's judgement more than the score**, and the manager's comments (section 5) show why.

## 3. How it was scored (`SCORING_RULES.md`, kept for reference, not reused as is)

- **WB score (0–100)** = Quant (max 45: momentum 15, STG 12, quality 10, value 8, by percentile) + News (10) + Broker (buy ratio × 25) + MF accumulation (20) − penalty (10, if D/E > 2 and ROCE < 10%). Bands: 70+ strong, 55–70 positive, 40–55 mixed, < 40 weak.
- **DC Conviction (0–10)** = fit score (Pure Play 4, High 3, Medium 2, Low 1) + best evidence grade (A 3, B 2, C 1, D 0) + breadth bonus (+2 if 3 sources are A/B, +1 if 2), capped at 10.
- **Tiers:** ASM/GSM → Exclude; WB ≥ 65 and DC ≥ 5 → T1; WB ≥ 50 and DC ≥ 3 → T2; otherwise Watch. The downgrade rule (T1 with WB < 45) can never fire, and Watch has no floor (E2E 37 and GVT&D 15 were "Watch").
- **DC Fit definitions** (DC_Portfolio_Research footer): "Pure Play: primary business is DC hardware/services. High: substantial and growing direct DC revenue. Medium: DC is a meaningful but indirect or emerging vertical within a larger business."
- **Data vintage:** fundamentals 30-Apr-26, factors 22-May-26, concalls Q3/Q4 FY26, surveillance list 30-Apr-26.

## 4. DC evidence found in May (a starting point; re-verify against Q2 FY27)

| Company | Evidence as recorded (source tag in the May docs) |
|---|---|
| NETWEB | AI systems 43.4% of FY26 revenue (+460%); FY26 revenue ₹2,184 Cr; order book ~₹2,100 Cr + ₹4,400 Cr pipeline; IndiaAI order ₹559 Cr; "not targeting hyperscalers" |
| ANANTRAJ | 28 MW (Manesar 21 + Panchkula 7) at Q3 FY26; **63 MW by Dec-26**, 117 MW by FY28, 357 MW by FY32 (₹10,000 Cr capex); DC = 75% of EBITDA in H1 FY26. Conflict: another doc says "3 MW operational" |
| TECHNOE | Chennai 24 MW (6 MW live), Noida 18 MW, Kolkata 8/15/16 MW (docs disagree); 250 MW by 2030 on ₹8,000 Cr; negative OCF and ICRA concern on debt-funded capex |
| BHARTIARTL (Nxtra) | 300 MW (one doc says 120 MW) → 1 GW; $1 Bn raise at $3.1 Bn valuation (another doc says EV $2.4 Bn); Google Vizag partnership; possible Nxtra IPO |
| CUMMINSIND | DC ≈ 40% of power-gen revenue in a quarter, expected to fall to 25–30%; management warned H2 FY26 DC revenue would be below H1 |
| SCHNEIDER | DC = 12–15% of backlog; backlog ₹1,700 Cr |
| POWERINDIA (not held) | target 30% of India DC spend; "1 in 3 DCs" |
| ABB (not held) | DC = 12–13% of backlog |
| KEI | domestic institutional EHV sales +64% in Q4 FY26, DC "a key driver"; no DC revenue share |
| BLUESTARCO | DC MEP market ₹30–40 Bn; "not quantified in financials" |
| KRN | management targets up to 50% share of DC heat exchangers; CDU in development; **no DC revenue yet** ("aspirational") |
| TDPOWERSYS | 80% exports; supplies US hyperscale OEMs; TDPS USA ₹48 Cr US DC order |
| SIEMENS, GVT&D, CGPOWER | no India DC figure in any doc (Siemens: "signature opportunity"; CG Power not scored) |
| BBOX | "long-term DC project mix"; no number |
| Not held, evidenced | RailTel (DC revenue ₹202 Cr FY26, about 5% of income); Aurionpro (₹350 Cr order for a 30 MW AI DC, due mid-FY27); E2E (GPU cloud, 100%; promoter pledge ~56–60%); AdaniConneX (1 GW plan, Chennai 33 MW live); L&T Vyoma/Cloudfiniti (32 MW; name and MW conflict); Lodha (Palava DC park MoU); Sterling & Wilson (27 DCs built) |

**Narrative-heavy, per the May write-ups:** KRN, Hitachi (DC target not yet in reported numbers), Blue Star, ABB, Siemens, Apar ("doesn't sell to DCs directly"), Tata Power ("most indirect"), Voltas, Marine (single-source), TIIL. **Conglomerate dilution:** Reliance, L&T and Bharti, where "DC is a statistically negligible fraction of SOTP". Of these, Bharti was still selected.

## 5. Manager comments recorded at launch (checks workbook, Sheet1, verbatim)
- NETWEB: "Can be selectd. Moat . Pure play ai server manufacturer. Valuation is the only conern"
- BHARTIARTL: "can be included. Though the exposure is very small"
- ANANTRAJ: "DC exposure. Concall mentioning about the guidance. Real estate correlation. Can be included"
- LT: "can be included large eps player"; ABB: "can be included"; LODHA: "small business as of now."
- E2E: "hard exclusion. Valuation failed"; TIIL: "data center racks and cabinets manufacturer. not considering for now"

## 6. Watch items set in May that are due or checkable at the Dec-26 review
- **Anant Raj:**
  - 63 MW by Dec-26
  - demerger of the real-estate and DC businesses
  - ED probe (May-26)
  - leasing velocity
- **Techno Electric:**
  - Chennai and Kolkata go-live
  - operating cash flow
  - debt-funded capex
- **Netweb:**
  - order book and AI-systems revenue share
  - promoter holding down 4% or more
  - IndiaAI / NVIDIA allocation delays
  - P/E of 105–132x
- **Cummins:** DC share of power-gen revenue falling toward 25–30%.
- **KRN:** CDU launch and first DC customer by mid-FY27.
- **Blue Star:** DC order wins in H1 FY27.
- **Bharti:**
  - Nxtra IPO
  - AGR
- **TD Power:**
  - ASM status (clean in the Sep checks)
  - a 1:2 split/bonus between Jun and Sep (prices halved in the close file)
- **Not held:**
  - Aurionpro: 30 MW project due mid-FY27
  - RailTel: 5 MW by May-27
  - AdaniConneX: separation
  - Voltas: margin recovery

## 7. Known errors and conflicts in the old files (do not copy numbers without checking)
- **Inflated evidence grades** (section 1).
- **Conflicting facts:**
  - L&T's DC business is called Vyoma in one doc and Cloudfiniti in another.
  - Nxtra MW and valuation.
  - Anant Raj's operational MW.
  - Techno's Kolkata MW.
  - The "TDPS USA" order is credited to Kirloskar Oil in one doc.
  - A ₹100 Cr cooling plant is credited to both Schneider and Blue Star.
  - News themes carry unit errors.
- **Misnamed files:**
  - The launch price file is named `SCNM_0007_close.xlsx`, which is Brand Value's scid; copied here as `launch_prices_MISNAMED_…`.
  - The Sep price file is named `SCTR_0027_close.xlsx`; the real scid is SCNM_0027.
  - `Data Centre_N.xlsm` is a copy of the Realty Tracker model; only its `smallcase` sheet is DC work (extracted to `launch_weights_from_Data_Centre_N_smallcase_sheet.csv`).
- **Siemens is analysed with an energy segment**, although Siemens Energy India was demerged in 2025. That is the reviewer's recollection, not from the files; verify.

## 8. The "close" file each rebalance needs (`Sep26_rebalance/SCTR_0027_close.xlsx`)
- One sheet. **A1** = as-of date; **row 2** = "Date" followed by the basket's RICs (up to 21).
- **A3** holds an Eikon `RHistory` formula that returns 1 year of daily closes, ascending, with gaps filled from the previous close.
- Files are named `<scid>_close.xlsx` under `Rebalance/<MonYY>/Close/`.
- The new pipeline can generate the same layout from DB prices, so Eikon isn't needed. Use the correct scid in the name.

## 9. Files in this folder

**`May26_launch/`:**
- `SCORING_RULES.md` (rules)
- `dc_theme_portfolio_report.md` (47-stock scored report; the HTML twin was not copied)
- `india_dc_portfolio_report.html` (PM write-up, bucket view)
- `DC_Portfolio_Research.html` and `_Part2.html` (deep dives on 22 names)
- 4 SVGs (value chain, colo vs hyperscale, EPC/MEP, reality vs narrative)
- `India_Data_Centre_Smallcase.pdf` (factsheet)
- `Data centre stocks_checks.xlsx` (screen + manager comments + selection)
- `NewStocks.xlsx` (92-candidate discovery)
- `combined_signal_panel.xlsx` (scores + legend)
- `Data centre Constituents_Updated.csv` (launch basket, weights, rationale text)
- `launch_weights_from_Data_Centre_N_smallcase_sheet.csv`
- `launch_prices_MISNAMED_SCNM_0007_close.xlsx`
- `broker_reports_list.txt` (the 42 broker PDFs stay on Drive; their text is in S3/DB)

**`Sep26_rebalance/`:**
- `datacentre.xlsx` (46-name universe; cached Sep checks from `summary_data_2026-09-02_non_model.xlsx`)
- `SCTR_0027_close.xlsx` (price file, 14 names)

**Not copied:**
- `IPO smallcase.*` and `ipo.xlsx` (unrelated)
- the first draft basket and the second draft `Constituents.csv` (superseded)
- `Data Centre.pdf` (duplicate of the factsheet)
- the `.html` twin of the scoring report: it is a duplicate, except for 14 "verdict" blocks, which are summarised in sections 4 and 5
