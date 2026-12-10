# SCTR_0010 developer scorecards: cross-check against Q2 FY27 investor presentations

Prepared 2026-12-04. Read-only review of `developer_scorecards_Q2FY27.md` (dated 2026-12-02). That file has **not** been edited. Every proposed change is listed in section 5 for the manager to approve.
**Suggestions only. No weights.**

## 0. Evidence and conventions

| Ticker | PPT doc_id (frozen JSON in `data/ppt/`) | Pages | Data as of | Released |
|---|---|---|---|---|
| PRESTIGE | `0ba84d338119704461731960` | 56 | 30-Sep-2026 | Nov-2026 (company site, cloudfront URL in `ppt_index.csv`) |
| DLF | `d13ef129720705c854611517` | 34 | 30-Sep-2026 | 16-Oct-2026 (call 17-Oct) |
| PHOENIXLTD | `460f12c5afe9b5ae5a7e2d15` | 76 | 30-Sep-2026 | Nov-2026 |
| GODREJPROP | `70366727d56c6bf136002358` | 39 | 30-Sep-2026 | Oct-2026 |
| SOBHA | `2d7eca2c698d3ba33986450b` | 34 | 30-Sep-2026 | 19-Oct-2026 |
| BRIGADE | `51c66a6c504404ddc6bcf64a` | 41 | 30-Sep-2026 | Nov-2026 |

- **Page numbers** are the JSON `page N` keys, which are the PDF page numbers. Some decks print a different number on the slide (Phoenix and Brigade are off by one).
- **Units:** Prestige reports in Rs mn and Sobha in Rs mn or bn. This file converts everything to **Rs crore** (1 cr = 10 mn).
- **"computed"** means arithmetic on figures from the cited pages. The arithmetic is shown.
- **finlens** (healthy on 2026-12-04):
  - Its PPT index holds the *same* documents (same doc_ids), so it is not an independent check on PPT numbers.
  - `discover_data` confirms that **Prestige and Sobha still have no Q2 FY27 concall** in finlens (latest: Q1 FY27 for both).
  - finlens was used for Prestige guidance and the Jun-26 net debt (cited in place).
- **Prestige p11 (debt slide):** in the JSON, the net-debt numbers sit only in the generated `slide_summary`, not in a table. I checked them against the text layer of the source PDF (downloaded from the `ppt_index.csv` URL to scratch, read-only). Page 11 reads "AVG COST OF DEBT 9.09% / DEBT EQUITY RATIO 0.70 / NET DEBT 1,21,223 mn". Confidence: HIGH.

---

## 1. Prestige: Q2 FY27 KPI table

Doc `0ba84d338119704461731960`, as of 30-Sep-2026 unless stated.

| KPI | Value | YoY | Source |
|---|---|---|---|
| **Pre-sales Q2** | **7,225 cr** (PG share 6,669) | **+20%** (PG +31%) | p15 |
| Pre-sales H1 | 13,804 cr (PG share 12,795) | **−24%** (PG −19%) | p16 |
| Pre-sales Q1 (computed) | 13,804 − 7,225 = 6,579 cr | | p15-16; matches the Q1 call (6,579) |
| Area sold Q2 / H1 | 5.84 msf / 11.88 msf | +32% / −15% | p15-16 |
| **FY27 pre-sales guidance** | **36,000 cr**, "reiterated", RERA-dependent. Not in the PPT. | | Axis Direct `9164c8628e082f8edfa3c110` p2 (9-Nov-2026); news 114698/114958 (17-Nov). FY26 base 30,024 cr (news 106672), so +20%. |
| H1 against guide (computed) | 13,804 / 36,000 = **38%**; H2 needs 22,196 cr | | |
| **Collections Q2** | **5,294 cr** (PG share 4,738) | **+26%** (PG +22%) | p15 |
| Collections H1 | 10,096 cr (PG share 9,130) | +16% (PG +12%) | p16 |
| Collections guidance | 24,000-25,000 cr gross (Axis Direct 9-Nov). The Q1 call said ~25,000 cr gross, of which 21,000-22,000 cr residential. | | Axis Direct p2; Q1 concall ann_id `6a7402174e7abff3c63b0b34` (5-Aug-2026) |
| H1 collections against guide (computed) | 10,096 / 24,000-25,000 = **40-42%** | | |
| **Realisation Q2**, apartments and villas | **Rs 12,529 /sft** | **−16%** | p15 (also in the PDF text) |
| Realisation Q2, plots | Rs 8,490 /sft | −11% | p15 |
| Realisation H1, apartments / plots | Rs 11,870 / Rs 8,166 /sft | −14% / −3% | p16 |
| Realisation Q2, blended (computed) | 72,250 mn / 5.84 msf = **Rs 12,372 /sft** | **≈ −9%** (computed: Q2 FY26 = 7,225/1.20 cr over 5.84/1.32 msf ≈ Rs 13,609, so −9.1%) | p15 |
| Realisation, blended QoQ (computed) | Q1 = 6,579 cr / (11.88 − 5.84) msf = Rs 10,892, so Q2 is **+13.6% QoQ** | | p15-16 |
| **Launches Q2**, residential | 3 projects: Palm Court (Chennai), Garden Breeze @ TPC and Parklane (Bengaluru). 5.91 msf, GDV **4,180 cr** | | p20 |
| Launches H1, residential | 23.14 msf, GDV **16,371 cr** (Q1: 12,191 cr). Sales from new launches: Q2 2,123 cr, H1 6,621 cr. | | p20, p24 |
| Launches / commencements, all segments | Q2: 9 projects, 10.09 msf. H1: 30.25 msf. | | p6 |
| **Planned launches**, "upcoming quarters" | 21 projects, 40.39 msf, GDV **46,585 cr** (Falcon City Reserve 8,500 cr; Chambers 51 commercial 7,700 cr; Chennai Falcon City and Clover Dale 5,000 cr each; NCR Meadows 4,200 cr and Bougainvillea 3,840 cr, among others) | | p24 |
| **Q3 launches so far** | **Prestige Avon**, North Bengaluru, launched about 20-Nov-2026, GDV ~550 cr (in the p24 plan at 558 cr) | | news 115632 / 115479 (20-Nov-2026) |
| **Land added / BD** | Q2: Sector 109 Gurugram, 17 acres (57% economic interest), tentative GDV **5,600 cr**. Q1: Versova, Borivali and Thane (Mumbai), 32 acres, 17,800 cr. H1 total **23,400 cr** GDV, 49 acres. | | p26, p46 |
| BD cash spend | Land/TDR/refundable deposit/buyback of stakes: Q2 1,679 cr, H1 2,866 cr | | p12 |
| BD spend guidance | 4,500-5,000 cr (Axis Direct, 9-Nov) **vs** 4,000 cr (Axis Securities `18d287e708a8f254471d55e5`, 31-Jul). **Sources disagree.** | | |
| Post-quarter acquisition | Retail asset in South Bengaluru, ~9.36 lakh sft, rental potential >135 cr a year, operational FY28. **Price not given.** | | p6 |
| **Net debt, 30-Sep-2026** | **12,122 cr** (Rs 1,21,223 mn) | | p11 (PDF text layer confirmed) |
| Net debt, 30-Jun-2026 | ~11,900 cr (call summary) | Q2 change ≈ **+220 cr** | Q1 concall `6a7402174e7abff3c63b0b34` (5-Aug) |
| Net debt, 31-Mar-2026 | 11,614 cr (broker) | H1 change ≈ +510 cr | Axis Securities `18d287e7…` (31-Jul) |
| **Debt/equity, stated** | **0.70** (the slide does not say whether this is gross or net) | | p11 |
| Average cost of debt | 9.09% | | p11 |
| **Net debt / equity (computed)** | 12,122 / 16,647 = **0.73x**. Equity is the "Equity (A)" line, Rs 1,66,468 mn, in the segment capital-employed table. | | p10 + p11 |
| Gross debt / equity (computed) | 16,104 / 16,647 = 0.97x. Gross debt is "Debt (including ongoing capex)", Rs 1,61,039 mn. | | p10 |
| **Note on the 0.70** | 0.70 matches neither ratio from p10. Net debt / 0.70 implies equity of ~17,318 cr, perhaps including NCI. **Basis unconfirmed; flag.** | | |
| **OCF Q2 / H1** | **2,680 cr / 4,169 cr** ("Net Cashflow from Operating Activities") | YoY not in PPT | p12 |
| OCF guidance | "Free operating cash flow ~9,000 cr" (Axis Direct). The Q1 call said "FCF 8,500-9,000 cr". | | Axis Direct p2; Q1 concall |
| H1 OCF against guide (computed) | 4,169 / 9,000 = **46%** | | |
| After investing (computed) | H1: 4,169 − 4,836 = **−667 cr**. Net debt drawn in H1: 2,013 cr. | | p12 |
| Revenue Q2 / H1 | 2,222 cr / 5,058 cr | −17.6% / −2.1% | p7, p8 |
| **EBITDA margin Q2** | **48.96%** (EBITDA 1,088 cr, −7.5% YoY) | | p7 |
| EBITDA margin H1 | 41.68% (2,108 cr). H1 segment EBITDA *excluding other income*: 36%; residential 25%, office 84%. | | p8, p9 |
| PAT Q2 / H1 | **256 cr (−44.0%)** / 528 cr (−31.5%) | | p7, p8 |
| **Rental / annuity: commercial** | Exit rental FY27 **885 cr** (8,630 + 218 mn), rising to 4,892 cr in FY31 (53% CAGR per the slide) | | p32, p53-54 |
| Rental / annuity: retail | Exit rental FY27 **370 cr**, rising to 1,179 cr from FY30. Occupancy 99%. GTO Q2 721 cr (+10%), H1 1,458 cr (+20%). Footfall Q2 5.2 mn. | | p35, p38, p55 |
| Rental / annuity: hospitality | Q2 ARR Rs 15,801, occupancy 71%, RevPAR Rs 11,251. 9 operating hotels with 1,477 keys. CPP: 3,000 cr for ~27% of PHVL (950 cr secondary to PEPL, 2,050 cr primary); 1,500 cr received in Oct-26. | | p40-42 |
| Cash runway (computed) | Balance to collect on sold units 38,400 + unsold stock 21,343 + refundable deposits 472 − balance cost to spend 36,141 = **24,074 cr**, equal to the slide's FCF figure | | p25, p56 |
| Unrecognised revenue | 75,585 cr | | p27 |

### Prestige verdict on the two unverified web figures
- **Net debt ~12,122 cr: CONFIRMED.**
  - p11 shows Rs 1,21,223 mn, in both the JSON and the PDF text layer.
  - Jun-26 was ~11,900 cr (Q1 call), so net debt rose ~220 cr in the quarter.
  - The web figure of 11,915 for Jun-26 is consistent with the call's "11,900", which is rounded.
- **Realisation −9% YoY: CONFIRMED only on the blended measure.**
  - Blended (total sales / total area) works out to about −9% (computed).
  - The company's own category figures are **worse**: apartments and villas **−16% YoY**, plots −11% (p15).
  - The +14% QoQ in the scorecard is correct on the blended measure (computed +13.6%).
  - The scorecard's Rs 12,372 is the *blended* figure. The company prints Rs 12,529 for apartments and villas.
  - The scorecard should state that realisation is **down YoY**, not "unconfirmed".

### Prestige trigger: "net debt above 0.7x equity with no launches in Q3 → HOLD-REVIEW"
1. **Leverage condition: borderline met.**
   - Stated D/E is exactly 0.70 (not "above").
   - Computed net debt / equity is 0.73x, which is above.
   - The stated ratio's basis is unclear (see the note in the table).
2. **"No launches in Q3": NOT met.**
   - Prestige Avon (GDV ~550 cr) launched about 20-Nov-2026 (news 115632 / 115479).
   - Q3 ends 31-Dec, and the p24 plan has 21 more projects queued.
   - The launch is small against the 46,585 cr plan; only 5 approved projects were awaiting RERA on 17-Nov (news 114697).
3. **Result: the trigger does not fire. Prestige stays HOLD.**
   - The leverage half of the trigger is now effectively hit.
   - The rest of the case therefore rests on H2 launch delivery.
   - CPP's 1,500 cr (received in Oct) should lower Q3 net debt. How much reaches PEPL directly (the 950 cr secondary) is not disclosed per tranche.

---

## 2. Per-stock match / mismatch table (scorecard against PPT)

Legend:
- **MATCH:** same figure, rounding allowed.
- **MISMATCH:** the PPT figure differs.
- **BASIS:** same source data, different definition.
- **NOT IN PPT:** cannot be checked from the PPT. This is not a contradiction.

### Prestige (`0ba84d…`)
| Scorecard claim | PPT | Page | Status |
|---|---|---|---|
| Q2 pre-sales 7,225 (+20%) | 72,250 mn, +20% | p15 | MATCH |
| H1 13,804 = 38% of 36,000 | 1,38,043 mn (−24% YoY). Guide not in PPT. | p16 | MATCH. Add H1 −24% YoY. |
| Collections Q2 5,294; H1 10,096; "YoY not confirmed" | 52,941 mn **+26%**; 1,00,963 mn **+16%** | p15-16 | MATCH on values. **YoY now confirmed.** |
| Realisation Rs 12,372, +14% QoQ, "YoY unconfirmed" | Apartments and villas Rs 12,529 **−16% YoY**; plots −11%. Blended 12,372 (computed). | p15 | **BASIS / MISMATCH.** 12,372 is blended; YoY is negative. |
| 3 launches in Q2 | 3 residential launches, GDV 4,180 cr (9 projects across all segments) | p20, p6 | MATCH |
| H2 plan > 40,000 cr | Planned 46,585 cr GDV, 40.39 msf | p24 | MATCH (more precise) |
| 5 approved projects awaiting RERA | not in PPT | – | NOT IN PPT (news 114697) |
| BD: Sector 109 Gurugram, Thane | Sector 109 added in Q2 (5,600 cr). **Thane was a Q1 addition.** | p26 | PARTIAL. Thane is Q1, not Q2. |
| Forum South 2 mall (519 cr) | Post-quarter retail asset in South Bengaluru, 9.36 lakh sft, rental >135 cr a year. **No price given.** | p6 | NOT IN PPT (price) |
| Net debt "trending higher"; ~12,100 unverified | 12,122 cr; D/E 0.70 | p11 | **CONFIRMED** |
| OCF H1 4,168 = 46% of 9,000 | 41,686 mn = 4,169 cr | p12 | MATCH |
| EBITDA ~926 cr, ~45% margin; PAT 224-256 | EBITDA 1,088 cr, **48.96%**; revenue 2,222; **PAT 256 (−44% YoY)** | p7 | **MISMATCH / BASIS.** The company reports 1,088 cr / 49% / 256 cr. The ~926 / 45% / 2,060 set probably excludes other income (not confirmed: other income for Q2 is not split out). |
| Revenue conflict 2,060 vs 2,222; PAT 256 vs 224 | Company: revenue 2,222, PAT 256 | p7 | Resolve the flag in favour of 2,222 / 256 as the company-reported figures. 224 is unexplained (possibly after minority interest). |
| Allure Developers 523.8 cr | not in PPT | – | NOT IN PPT. Possibly the same deal as the post-quarter South Bengaluru retail asset (scorecard's "519 cr"); **unconfirmed**. |
| CPP 1,500 cr first tranche in Oct | "Investment of ₹15,000 mn has been received in Oct'26" | p41 | MATCH |

### DLF (`d13ef1…`)
| Scorecard claim | PPT | Page | Status |
|---|---|---|---|
| Q2 pre-sales 3,800 | 3,800 cr | p5 | MATCH |
| −12% YoY; H1 4,457 = 22% of 20,000; H2 ~15,500 | YoY, H1 and guide not shown | – | NOT IN PPT |
| Collections 2,780, "broadly flat" YoY | 2,780 against Q2 FY26 2,672 = **+4.0%** (computed). Collections from sales 2,622 against 2,545 = +3.0%. | p5, p26 | MATCH. Quantify as +4%. |
| Realisation > Rs 1 lakh/sft; Dahlias +10% QoQ | not shown (Dahlias: 20,887 cr booked, 14,410 cr margin to come) | p15 | NOT IN PPT |
| Aureva only in H1; Westpark Ph-2 (Nov); Gurugram project in Q4 | Launched to date 56,270 cr; medium-term pipeline 58,230 cr; no FY27 launch schedule. Westpark JV 2,313 cr booked. | p12, p15 | NOT IN PPT (timing) |
| Sector 61; Everstone/IREO JV 3,750 cr | not in PPT (post-quarter). Q2 land payments 353 cr. | p26 | NOT IN PPT |
| Net cash 15,100 after a 1,980 dividend | **15,084 cr** (12,270 of it in RERA 70% accounts); dividend 1,980; Q2 net surplus −117 | p5, p13, p26 | MATCH. Note that 81% of the cash sits in RERA-restricted accounts. |
| OCF 1,858 | 1,858 against Q2 FY26 1,354 = **+37% YoY** (computed) | p26 | MATCH (G confirmed) |
| PAT 1,301 (+11%) incl. a 738 cr one-time gain; core EBITDA weak | PAT 1,301, +11% (after exceptional items). Other income 881 cr (+91%) "includes fair valuation gain on Atrium Place CCDs" (amount not given). EBITDA excluding other income (computed): 1,060 − 881 = **179** against 902 − 460 = 442 a year ago. | p27 | MATCH (738 not in PPT; the direction is confirmed) |
| DCCDL PAT +17%; occupancy 96-97% | DCCDL PAT 752 (+17%); occupancy 96% by area, 97% by value | p30, p21 | MATCH |
| Summit Plaza / Midtown Plaza commissioned | Midtown Plaza GAV is noted; commissioning not stated | p21 | NOT IN PPT |
| DCCDL exit rental "close to 6,800" vs 7,300-7,500 | Not in PPT. Group rental income H1 = **3,334 cr** (DLF 223 + DCCDL 2,926 + Atrium 185), so ~6,670 cr annualised (computed). DCCDL Q2 office + retail rental 1,481 × 4 ≈ 5,924. Medium-term target ~10,000 cr. | p20, p22, p30 | NOT IN PPT. The arithmetic suggests "6,800" may be the **group** run-rate, not DCCDL alone (**hypothesis**). |
| Cyber City / Atrium not consolidated | "DCCDL/Other JVs are not consolidated line-by-line" | p9, p27 | MATCH |

### Phoenix Mills (`460f12…`)
| Scorecard claim | PPT | Page | Status |
|---|---|---|---|
| Consumption 4,685, +25% (LFL +25%) | 4,685 cr, +25%; LFL not shown | p11-12 | MATCH (LFL NOT IN PPT) |
| Retail rental 605, +15%; retail EBITDA +18% | 605 cr +15%; asset EBITDA 639 cr +18% | p11, p52-53 | MATCH |
| Rent-to-consumption 13% (12%); ~20% renewal uplift | not shown | – | NOT IN PPT |
| Mall of Asia: consumption +68%, trading occupancy 96% | 777 cr +68%; trading occupancy 96%, leased 99% | p12, p67 | MATCH |
| Kolkata ~90% leased (flat); Rise 60%; Surat 50% | Leasing % not shown. Kolkata completion 2027; Surat "targeted by end of 2027"; Rise Offices 2028. | p33 | NOT IN PPT |
| **Net debt 3,479, −179 QoQ**; 1.2x EBITDA; cost 7.66% | 3,479 ✓; **+319 vs Mar-26** (3,160); Jun-26 net debt not shown; **gross debt +459 QoQ** (5,658 to 6,117); 1.2x ✓; 7.66% ✓ | p8, p31, p32, p74 | MATCH on level. "**−179 QoQ**" is **NOT IN PPT**: the PPT compares against Mar-26, where net debt is **up** 319. Flag. |
| Operating FCF 631, +22% | 631 against 516 (+22%); H1 1,215 cr (+22%) | p29, p8 | MATCH |
| PAT +7%; annuity EBITDA +21% | PAT after minority interest 326 (+7%); consolidated PAT 424 (+11%); annuity EBITDA 669 (+21%) | p26, p6 | MATCH |
| Office occupancy 79% (from 72%) | 79% at Sep-26 (4.77 msf portfolio); operational offices 83% (77% a year ago). "72%" not shown. | p19, p68 | MATCH on 79%; 72% NOT IN PPT |
| **Indore: 96% leased (management) vs ~89% (analyst)** | **Leased occupancy 89%** (92% a year ago); trading 89% | p64 | **MISMATCH with the "96% (management)" figure.** The company's own PPT says 89%. |
| Consumption slowed from +32% in Q1 | Q1 implied ≈ +31% (computed from H1 +28% and Q2 +25%) | p11 | MATCH (within rounding) |
| ISMDPL 1,350 cr in Q3; stake to 71.23% | ISMDPL buyout ~5,449 cr in 4 tranches over 36 months; tranche 2 "on track for Nov-26". 1,350 and 71.23% not shown. | p46 | NOT IN PPT (tranche size) |

### Godrej Properties (`703667…`)
| Scorecard claim | PPT | Page | Status |
|---|---|---|---|
| Q2 8,008 (−6%) | 8,008 cr, −6% YoY, −7% QoQ | p13 | MATCH |
| **H1 16,669** = 43% of 39,000 | **16,659** cr (+7% YoY) = 43% | p12-13, p24 | **MISMATCH (typo): 16,669 should read 16,659.** |
| Management talks of beating the guide | H2 bookings expected 22,500-25,000; FY growth 15-20% (on FY26 34,171, that is 39,300-41,000) | p14 | MATCH |
| Collections 5,318 (+31%); H1 9,666 (+25%); record | Same; "highest ever" | p13, p19 | MATCH |
| Realisation ~Rs 12,900, +8% YoY | Computed: 8,008 cr / 6.2 msf = Rs 12,916, against 8,505 / 7.1 = Rs 11,979, so **+7.8%** | p13 | MATCH (computed) |
| H1 launches 33% of 48,000; Bandra Bay and Verano slipped to Q3 | 16,000 = 33% ✓; "some launches moving to Q3"; Bandra in the H2 list. Verano not named. H2 launches ~32,000. | p13-14, p24 | MATCH (Verano NOT IN PPT) |
| BD 15,500 = 78% of 20,000 | Same; Q2 added Marine Lines, 6,000 cr | p20, p24 | MATCH |
| Net debt ~7,900, 0.4x; "June figure not available" | 7,908; 0.41x. **Jun-26: 7,637 (0.39x); Mar-26: 6,414 (0.33x).** Cost 7.25%. | p32 | MATCH. **The June figure is now available: net debt rose 271 cr QoQ and 1,494 cr in H1.** |
| OCF 1,584 (+33%); H2 guide 7,000; FCF positive in H2 | Same; H1 OCF 1,983 | p19, p30 | MATCH |
| PAT 154 (−62%); JV-exit one-offs | PAT 154, −62% YoY, −56% QoQ; EBITDA margin 6.6%. JV-exit detail not in PPT. | p29, p32 | MATCH |
| H2 targets: 15,000 collections, 7,000 OCF | ~15,000 / ~7,000 | p19 | MATCH |

### Sobha (`2d7eca…`): PPT JSON against the BSE filing used in the scorecard
The PPT JSON and `data/filings/SOBHA_Q2FY27_investor_presentation_2026-10-19.txt` are the **same 34-page document with the same page numbers**. Spot checks agree:
- Rs 15,522 (p10)
- 132.95 bn (p14)
- 20.84 bn (p19)
- (3.22) bn (p22)
- 11.7% (p24)

The scorecard's page citations are valid for both files.

| Scorecard claim | PPT / filing | Page | Status |
|---|---|---|---|
| Q2 2,206 (+16%); H1 5,862 (+47%) = 59% of 10,000 | 22.06 bn; 58.62 bn. Growth from the operational update: +16% and +47.2%. | PPT p10; op-update p2 | MATCH |
| Collections 2,084 (+1.9%) | Total operational inflow 20.84 bn, +1.9%. **Real-estate inflow 19.22 bn, +4.1%.** | p19 | MATCH (the RE-only figure is +4.1%) |
| RE collections H1 3,678 ≈ 105% of 3-year average pre-sales | 36.78 bn ✓; the FY24-26 pre-sales series is not in the PPT | p18, p20 | MATCH on value; 105% NOT IN PPT |
| Realisation Rs 15,522, +13.7% YoY | 15,522 against 13,648 = +13.7% (QoQ −0.8% from 15,655) | p10; op-update p2 | MATCH |
| 5 projects, 11,000 cr GDV in H1 | Sum of p7 sale values: 120 + 1,150 + 7,500 + 2,200 + 250 = **11,220 cr** (op update: "₹112 bn") | p7 | MATCH |
| **18,000 cr H2 slate** | Not in PPT. The PPT shows forthcoming launches of 20.42 msf / **31,353 cr** sale potential, with **no timing**. | p4, p15 | **NOT IN PPT.** Source unknown; cite it or drop it. |
| 620 cr land payments in Q2; no new deals | Net land payments Q2 617 cr (H1 987 cr, +56%) | p21, p18 | MATCH |
| Net cash 322 (Q1: 659); gross debt 1,505; cost 7.75% | Net debt (3.22) bn; gross 15.05 bn; 7.75%. Q1 659 (computed): 322 + Q2 net outflow 337 = 659. | p6, p21-22 | MATCH |
| Net operational cash flow 442, −13.9% | 4,422 mn, −13.9% | p19-20 | MATCH |
| **PAT 33 (−55%)**; margin 11.7% (9.7%, 10.7%) | PAT 331 mn against 725 = **−54.3%**; margins ✓ | p24 | MATCH. −55% is a rounding of −54.3%; suggest "−54%". |
| Sobha share 85.3% from 80.8% | 85.3% against 80.8% (Q2 FY26) | op-update p2 | MATCH |
| Unrecognised 22,041; receivables + to-be-billed 13,295 | 220.41 bn; 132.95 bn | p23, p14 | MATCH |
| 60% of sales in Bengaluru | Q2: 13.18 / 22.06 = 59.7% (computed); H1 57.7% | p10 | MATCH |
| Minor | SOBHA Boulevard land: 10 acres (PPT p7) vs 10.6 acres (op update) | p7 | Immaterial; noted |

### Brigade (`51c66a…`)
| Scorecard claim | PPT | Page | Status |
|---|---|---|---|
| Q2 1,827 (−10%); H1 2,888 (−8%) | 1,827, (−10%) [computed −10.2%]; 2,888, (−8%) | p12 | MATCH |
| Q1 −5%; H1 volume −28% | Q1 1,061 against 3,152 − 2,034 = 1,118, so −5.1% (computed); volume −28% | p12 | MATCH |
| Collections 1,633 (−18.5%) | 1,633 against 2,003 = −18.5% (computed) | p7, p24 | MATCH |
| RE collections −27%; 250-260 cr milestone uncollected | Only total collections shown | – | NOT IN PPT |
| Realisation Rs 13,841, +29% YoY (−3% QoQ) | Same. Footnote: Q2 FY26 included 0.41 msf of plots at Rs 5,285. **Excluding plots, Q2 FY26 was Rs 12,412, so like-for-like +11.5%** (computed). | p12 | MATCH, with a **BASIS** caveat. The +29% is flattered by mix. |
| 2.4 msf launched in Q2; H2 7 msf (FY ~9.4 vs 12.4 plan); a Chennai project may slip | 2.4 msf ✓ (p7). H1 launched **6.43 msf** total (residential 2.13, commercial 4.30). Next 4 quarters ~13 msf (p11); next 12 months 16.83 msf (p33). | p7, p11, p32-33 | MATCH on Q2. **The 9.4 / 12.4 msf basis cannot be reproduced from the PPT**: H1 alone is 6.43 msf including commercial. Flag. |
| ~13,000 cr GDV BD in H1 | Not shown. Land bank 602 acres; balance land payable 2,348 cr; land/JD/JV/TDR investment H1 689 cr. | p29, p24 | NOT IN PPT |
| **Net debt 2,765 cr (from 1,541 in Q1)**, 0.31x | **Consolidated net debt: Sep 2,765 / Jun 2,218 / Sep-25 1,717. BEL's share (after SPV partners): Sep 2,088 / Jun 1,541.** ND/E 0.31 (Jun 0.26). Cost 7.61%. | p26 | **MISMATCH (basis).** The scorecard compares consolidated September with BEL-share June. Like-for-like it is **+547 cr (+25% QoQ)**, not +1,224. |
| Net-debt conflict 2,765 (transcript) vs 2,088 (news) | Both are on p26: 2,765 consolidated, 2,088 BEL share | p26 | **RESOLVED.** Different bases, not a conflict. |
| Guided to 0.4-0.5x | not shown | – | NOT IN PPT |
| OCF 246 cr in Q2 | 246 cr against **433 in Q2 FY26 (−43% YoY)**; H1 600 against 754 (−20%) | p24 | MATCH on value; **YoY is falling** (see marks) |
| PAT 219 (+29%); RE margin 24% | PAT 219, +29% ✓. RE EBITDA / total income **22% for H1**; Q2 RE margin not shown. | p22, p23 | PAT MATCH; 24% NOT IN PPT (H1 is 22%) |

---

## 3. Marks re-applied (rules as written in the scorecard)

Marks change only where a PPT-verified number, or the rule as written, gives a different result.

| Stock | KPI | Current | Proposed | Why |
|---|---|---|---|---|
| **Prestige** | Pre-sales | A | **G (per rule)** | The rule says G for "Q2 YoY ≥ +15%". Q2 is +20% (p15). Caveat: H1 is −24% YoY and 38% of guide. If the manager means H1 to govern, A stays, but then the rule text needs changing. |
| **Prestige** | Collections | A | **G** | Q2 +26% and H1 +16% YoY (p15-16) are both ≥ 15%. PG-share H1 is +12%, which alone would be A. |
| Prestige | Realisation | A | A (no change) | Down YoY (−16% apartments, ≈ −9% blended) and up QoQ (+13.6% blended). That is exactly the A definition. Text changes. |
| Prestige | Launches | A | A | 3 launches in Q2; the 46,585 cr plan is back-ended; one Q3 launch (Avon). |
| Prestige | BD | G | G | 23,400 cr GDV added in H1 (p26). |
| **Prestige** | **Balance sheet** | A | **R** | Net debt / equity 0.70 stated and 0.73 computed, both above the rule's 0.5x. |
| Prestige | OCF | G | G | H1 4,169 cr = 46% of the ~9,000 guide. YoY not available. |
| **Prestige** | P&L (low weight) | G | **R** (A defensible) | PAT −44% and revenue −18% YoY (p7) is "falling sharply". This matches how Godrej (−62%) and Sobha (−54%) were marked. EBITDA (−7.5%, 49% margin) argues for A at most. |
| DLF | all | – | no change | Collections +4% gives A ✓; OCF +37% gives G ✓; net cash gives G ✓. |
| Phoenix | Balance sheet | G | G, **flagged** | The PPT shows net debt +319 vs Mar-26 and gross debt +459 QoQ. G holds only if the "−179 QoQ" (concall) is confirmed. On the PPT alone this is A (net debt up, 1.2x EBITDA). |
| Godrej | all | – | no change | Net debt rising (6,414 → 7,637 → 7,908) at 0.41x ≤ 0.5x gives A ✓. |
| Sobha | Collections | A | A, **flagged** | The rule gives G for "≥ 100% of the 3-year average pre-sales run-rate". The scorecard itself reports 105%. Either mark it G or say why A. The 105% input is not in the PPT, so it is unverified here. |
| **Brigade** | **Pre-sales** | A/R | **R** | Q2 −10.2% YoY (p12) meets the R test "Q2 YoY ≤ −10%". |
| Brigade | Balance sheet | R | R, text corrected | The rise is +547 cr (+25% QoQ, +61% YoY on a consolidated basis) at 0.31x. It still qualifies as "rising fast", but the scorecard overstates it (it implied +79%). A is arguable if "fast" means more than +25% QoQ. |
| **Brigade** | **OCF** | A | **R** | Q2 246 against 433 (−43% YoY) and H1 −20% (p24). The rule gives R for "Falling YoY". |

### Do any HOLD / HOLD-REVIEW suggestions change?
**No.**
- **Prestige: HOLD stays.**
  - Marks move both ways: up on pre-sales and collections, down on balance sheet and P&L.
  - The explicit trigger does not fire, because there was a Q3 launch (Avon, about 20-Nov).
  - The leverage half of the trigger is now met (≥ 0.70x), so the call rests on H2 launches. The "better than in Sep-26" wording should be softened (see edits).
- **Brigade: HOLD-REVIEW stays.**
  - The PPT adds two reds (pre-sales by rule; OCF −43%).
  - The exit rule ("guidance cut together with two missed quarters") is still not met: no guidance cut is visible in the PPT.
- **Sobha: HOLD-REVIEW stays.** Every PPT number matches the scorecard.
- **DLF, Phoenix, Godrej: HOLD stays.** No mark changes; Phoenix's balance-sheet mark is flagged.

---

## 4. New disagreements between sources (flagged, not fixed)
1. **Prestige D/E 0.70 basis:**
   - The slide prints 0.70 (p11).
   - Computed net debt / equity is 0.73 and gross is 0.97 (p10 equity).
   - Ambit (Q4 FY26) shows net debt / equity of 0.7 for FY26.
2. **Prestige BD spend guide:** 4,500-5,000 cr (Axis Direct, 9-Nov) vs 4,000 cr (Axis Securities, 31-Jul).
3. **Prestige realisation basis:** blended Rs 12,372 (≈ −9% YoY) vs company apartments-and-villas Rs 12,529 (−16% YoY).
4. **Prestige EBITDA:** company 1,088 cr / 48.96% (p7) vs broker or news ~926 cr / ~45%. Revenue 2,222 (company) vs 2,060.
5. **Phoenix Indore occupancy:** 89% leased per company PPT p64 vs "96%" attributed to management in the scorecard.
6. **Phoenix net-debt direction:** "−179 QoQ" (concall, per scorecard) vs PPT +319 vs Mar-26. Jun-26 is not in the PPT; gross debt rose 459 QoQ (p74).
7. **Brigade net debt:**
   - 2,765 is consolidated and 2,088 is BEL's share (p26). The old flag is resolved.
   - The scorecard's "1,541 → 2,765" mixes the two bases.
8. **Brigade realisation:** +29% headline vs +11.5% like-for-like excluding Q2 FY26 plots (p12 footnote).
9. **Brigade launches basis:** the scorecard's FY ~9.4 vs 12.4 msf plan cannot be reproduced. The PPT shows 6.43 msf launched in H1 (p32).
10. **Godrej H1 bookings typo:** 16,669 (scorecard) vs 16,659 (PPT p12/13/24).
11. **Sobha "18,000 cr H2 slate":** not in the company PPT or operational update. Source unknown.
12. **DLF "6,800" exit rental:** consistent with the *group* H1 rental run-rate (3,334 × 2 ≈ 6,670), not DCCDL alone (≈ 5,900). This is a hypothesis to check against the transcript.

---

## 5. Proposed text edits for `developer_scorecards_Q2FY27.md` (for manager approval)

**Evidence table / gaps (top of file)**
- Add a row: "Q2 FY27 investor presentations (all 6), frozen JSON in `data/ppt/` (doc_ids in `ppt_index.csv`), as of 30-Sep-2026."
- Replace "No developer's Q2 investor presentation is in the DB except Sobha's" with: "All six Q2 presentations are now frozen in `data/ppt/` and cross-checked in `ppt_crosscheck_developers_Q2FY27.md`. Prestige and Sobha still have no Q2 concall (finlens and DB, 4-Dec)."
- Replace "Prestige rests on 3 post-results broker notes plus news, so its Sep-26 net debt and YoY realisation are not confirmed" with: "Prestige's Sep-26 net debt (12,122 cr, D/E 0.70) and realisation (−16% YoY on apartments and villas) are now confirmed from its presentation."

**Matrix: Prestige column**
- Pre-sales: "**G** Q2 7,225 (+20%); H1 13,804 (−24% YoY) = 38% of 36,000 (reiterated)". If the manager prefers A, edit the rule text instead.
- Collections: "**G** Q2 5,294 (+26%), H1 10,096 (+16%) = 40-42% of the 24-25k guide".
- Realisation: "**A** apartments and villas Rs 12,529/sft, **−16% YoY** (plots −11%); blended Rs 12,372, +14% QoQ, ≈ −9% YoY".
- Launches: "**A** 3 residential launches in Q2 (4,180 cr GDV; H1 16,371 cr); plan 46,585 cr in upcoming quarters; Q3 to date: Prestige Avon (~550 cr, 20-Nov)".
- BD: "**G** H1 23,400 cr GDV (Q1 Mumbai 17,800; Q2 Sector 109 Gurugram 5,600)". Drop "Thane" from Q2. Drop "Forum South 2 mall (519 cr)" or mark it "price not disclosed".
- Balance sheet: "**R** net debt 12,122 cr (Jun ~11,900; Mar 11,614); D/E 0.70 stated, 0.73 net debt / equity computed; cost 9.09%".
- OCF: "**G** Q2 2,680, H1 4,169 = 46% of ~9,000 guide; after investing H1 −667".
- P&L: "**R** (low weight) revenue 2,222 (−18%), EBITDA 1,088 (49% margin, −7.5%), PAT 256 (−44%)".

**Matrix: other columns**
- Godrej pre-sales: change "H1 16,669" to "**H1 16,659**".
- Godrej balance sheet: "**A** net debt 7,908 cr, 0.41x (Jun 7,637, 0.39x; Mar 6,414, 0.33x)".
- Phoenix balance sheet: "net debt 3,479 cr (+319 vs Mar-26; gross debt +459 QoQ); 1.2x EBITDA; cost 7.66%". Keep "−179 QoQ" only with its concall citation and a note that the PPT does not show it.
- Sobha P&L: "PAT 33 cr (**−54%**)".
- Brigade pre-sales: "**R** Q2 1,827 (−10.2%) …".
- Brigade realisation: add "(+11.5% like-for-like excluding Q2 FY26 plots)".
- Brigade balance sheet: "**R** consolidated net debt 2,765 cr (Jun 2,218; Sep-25 1,717), 0.31x (Jun 0.26). BEL share 2,088 (Jun 1,541)".
- Brigade OCF: "**R** 246 cr in Q2 (−43% YoY; H1 −20%)".

**Per-stock notes**
- **Prestige heading:** "HOLD (better than in Sep-26)" becomes "**HOLD** (sales and cash better than in Sep-26; leverage worse)".
- **Prestige Why:** replace "EBITDA ~45% on 2,060 cr revenue" with "EBITDA 1,088 cr, 49% margin on 2,222 cr revenue (company; brokers quote ~45% on 2,060)".
- **Prestige Against:**
  - Add: "Net debt 12,122 cr at 0.70x D/E (0.73x computed), above the 0.5x rule; PAT −44% YoY; realisation −16% YoY (apartments and villas)."
  - Add: "H1 pre-sales −24% YoY."
- **Prestige watch items:**
  - (b) Realisation: **missed on YoY** (−16% apartments and villas; ≈ −9% blended), up 14% QoQ.
  - (c) Net debt: **confirmed 12,122 cr** (from ~11,900 at Jun-26; Q1 call guided a "modest" rise of ~1,000-1,500 cr at peak). Delete "it is not in our evidence".
- **Prestige flags:**
  - Delete "No Q2 concall or presentation in the DB" and replace with "No Q2 concall (finlens and DB, 4-Dec)".
  - Replace the headline-number mismatch flag with: "Company: revenue 2,222, PAT 256; the 2,060 / 224 broker figures are unexplained."
  - Add: "D/E 0.70 basis unclear (computed net debt / equity 0.73x)."
- **Prestige sources:** add PPT `0ba84d338119704461731960` p7-p16, p20, p24-27, p32, p35, p38, p41-42; Q1 concall `6a7402174e7abff3c63b0b34`; news 115632.
- **Phoenix flags:** change the Indore line to "**Indore occupancy: company PPT p64 says 89% leased (92% a year ago); the 96% figure is not supported by the company's own deck.**"
- **Godrej watch items:** net debt "**partly** (7,908 cr, 0.41x; up 271 cr QoQ from 7,637 and 1,494 cr in H1)". Delete "the June figure is not available".
- **Sobha:**
  - Keep all numbers.
  - Change the PAT figure to −54%.
  - Source the "18,000 cr H2 slate" or remove it. The PPT shows a forthcoming 31,353 cr with no timing.
  - Add a note: "PPT JSON `2d7eca2c698d3ba33986450b` = BSE filing; page numbers identical."
- **Brigade Why review:**
  - Replace "Net debt up from 1,541 to 2,765 cr" with "Consolidated net debt up from 2,218 to 2,765 cr (+25% QoQ; BEL share 1,541 → 2,088)".
  - Add "OCF 246 cr, −43% YoY".
  - Replace the "FY27 launches tracking ~9.4 msf against a 12.4 msf plan" text with "H1 launched 6.43 msf including commercial (PPT p32); 16.83 msf planned over the next 12 months (p33)". Alternatively, cite the source and basis of the 9.4 / 12.4 figures.
- **Brigade Why not exit:**
  - Change "Realisation +29% YoY" to "Realisation +29% YoY (+11.5% like-for-like)".
  - Change "real-estate margin at 24%" to "RE EBITDA margin 22% in H1 (PPT p23)". The Q2 24% is from the transcript only.
- **Brigade data conflicts:** replace "Net debt: 2,765 (transcript) vs 2,088 (news)" with "Resolved: 2,765 is consolidated and 2,088 is BEL's share (PPT p26)."
- **DLF:**
  - Collections "broadly flat" becomes "+4% YoY (2,780 vs 2,672, PPT p26)".
  - Add "81% of net cash (12,270 of 15,084) is in RERA 70% accounts (p13)".
  - Add to the DCCDL flag: "the PPT's group rental run-rate (H1 3,334 cr, about 6,670 annualised) is close to the 6,800 quoted; check whether the CFO meant group rental rather than DCCDL."

**Discrepancies section**
- Item 2: Prestige results are dated by its presentation (Nov-2026). Sobha's and Prestige's concalls are still missing on 4-Dec.
- Item 5: delete "Brigade net debt 2,765 vs 2,088" (resolved, basis difference).
- Add new items 1-12 from section 4 above.

**"What would change these calls" (Prestige)**
- Reword as: "Prestige: the leverage half of the trigger is met (D/E 0.70; 0.73x computed). A Q3 launch has happened (Avon, ~550 cr, 20-Nov), so the trigger has not fired.
  - Move to **HOLD-REVIEW** if Q3 net debt rises further without the H2 launch slate (46,585 cr planned) starting.
  - Also move to HOLD-REVIEW if Q3 pre-sales leave H2 short of the ~22,200 cr needed for the 36,000 guide.
  - CPP's 1,500 cr tranche (Oct) should show up as lower Q3 net debt."
- Note: this rewording changes a trigger. It is a judgement call for the manager.

---

## 6. Remaining gaps
- **No Q2 FY27 concall for Prestige or Sobha** (finlens `discover_data` and DB, 4-Dec).
  - Prestige guidance rests on Axis Direct (9-Nov) and news (17-Nov).
  - Prestige's Jun-26 net debt comes from the Q1 call summary (~11,900, rounded).
- **Prestige D/E basis:** the 0.70 cannot be reproduced from p10. Prestige's IR team or the results filing (balance sheet) would settle it.
- **YoY figures missing from PPTs:**
  - Prestige: no YoY for OCF or BD.
  - DLF: no YoY, H1 or guidance for pre-sales; no realisation.
- **Concall-only figures:** these need their transcript citations kept, since the PPT cannot confirm them.
  - Phoenix: rent-to-consumption, renewal spreads, LFL, Kolkata / Rise / Surat leasing %, ISMDPL tranche size and stake %.
  - Brigade: RE collections, milestone, 0.4-0.5x guide, Q2 RE margin 24%.
- **Collections-lag test** (against the 3-year average pre-sales) still runs only for Sobha. FY24-FY26 pre-sales series are not in these PPTs, except Godrej's quarterly chart (p18, Q2 FY25 onwards) and DLF's 5-year PAT and cash only.
- **Prestige Allure Developers (523.8 cr) and the post-quarter South Bengaluru retail asset:** whether these are the same deal is not established.
