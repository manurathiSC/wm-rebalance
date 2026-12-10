# Spot check of Haiku stock profiles (Sonnet read, 2026-12-10)

Method: for each stock the profile YAML was read against its pack. Page numbers below are the pack's `--- page N ---` markers.
Facts were checked for value, period (Q vs H1 vs FY), base and page. `(d)` sums were recomputed. Flags were tested against the pack.

## Summary table

| Stock | Facts checked | Correct | Wrong (by type) | Flags tested: real / misread / unclear | First lead is biggest? | Verdict |
|---|---|---|---|---|---|---|
| POWERGRID | 11 | 10 | 1 wrong_base (bridge labelled PBT, is operating income) | 2 / 2 / 0 | Defensible (capex raise or Rs 8,107 cr wins are bigger changes) | Usable after fixes |
| ULTRACEMCO | 12 | 11 | 1 wrong_page (logistics) | 2 / 0 / 1 | Arguable (EBITDA +20.3%, Ultravolt are bigger than volume +12.9%) | Usable after fixes |
| NETWEB | 12 | 12 | 0 (two footnote page refs off) | 2 / 1 / 0 | Yes | Usable as is |
| CGPOWER | 12 | 9 | 3 wrong_period (net worth, minority interest: FY27E/FY28E columns labelled FY26/FY27E) | 3 / 1 / 0 | Arguable (order inflow +78%, power inflow +137% bigger than revenue +30%) | Usable after fixes |
| DLF | 12 | 11 | 1 wrong_base (rental run-rate guidance is DLF parent ex-Atrium, not "group rental") | 2 / 2 / 0 (+1 unclear) | Arguable (other income +495% QoQ is the larger swing) | Usable after fixes |
| LT | 12 | 12 values | 3 wrong_page (slide number used, not page marker) | 1 / 2 / 0 | Yes for record inflow, but the driver (Energy-Conventional inflow >100%) is missing | Usable after fixes |
| HINDALCO | 12 | 12 | 0 (one number sourced only from a machine summary line) | 3 / 1 / 0 | Yes | Usable as is |
| SOBHA | 12 | 12 | 0 | 2 / 2 / 0 (+1 half-real) | Arguable (deck leads with record sales; first item is the Q2 decline) | Usable after fixes |

No stock needs a rebuild. No invented facts were found in any of the eight (every number traced to the pack). The errors are
mislabelled periods or pages, over-flagging, and a few missed real inconsistencies.

---

## POWERGRID

Non-correct findings:

1. **wrong_base / label: "PBT bridge" is the operating-income bridge.**
   - Profile: `company_leads_with` item 7, `break_signals` line 6 ("Rs 354 cr regulatory impact and Rs 193 cr non-recurring in the Q2 PBT bridge"), and flag `bridge_not_reconciled` ("PBT bridge: 887 - 354 - 193 = 340 ... vs PBT moved 326").
   - Pack p.17: `887 -354 -193 340` sits under "Increase in Op. Income / Regulatory Impact / Impact of non-recurring items / Net Increase in Op. Income" with `7.7% -3.1% -1.7% 2.9%` (887 / about 11,520 = 7.7%). The PAT bridge is the other group: `322 60 -82 300` with `9.0% 1.7% -2.3% 8.4%` (322 / 3,566 = 9.0%) and ties to PAT +301 (3,867 - 3,566).
   - Fix: say "operating income bridge" in the lead and break signal. Delete the flag (nothing to reconcile). The "Rs 994 cr transmission income" footnote is a separate figure on the same slide.
2. **Flag `pang_in_total` is a misread.** p.13: TBCB 1.95 + RTM 0.25 = 2.20 lakh cr exactly, and the bracket says "excludes Pang - Kaithal HVDC and Offshore"; Pang evacuation Rs 0.31 lakh cr is listed beside it, not inside it. Fix: drop the flag, or replace by "Pang Rs 0.31 lakh cr is outside the Rs 2.20 lakh cr (p.13)".
3. Flag `two_bases_same_line` (telecom 229 vs 283): real difference but the slide explains it. p.21: "# On consolidated basis before elimination of inter-segment revenue". Fix: record as explained, not "not reconciled".

Confirmed correct: PAT 3,867 (+8%), transmission charges 11,191 (+4% YoY, +3% QoQ), H1 PAT 7,465, standalone PAT 3,819, capex Rs 37,000-40,000 cr and capitalisation Rs 25,000-30,000 cr (p.7, consolidated), works in hand Rs 2.20 lakh cr, pipeline 63,086 + 4,147 = 67,233, TBCB wins 8,107 (7,664 + 443), commissioning 981 ckm / 14,600 MVA (Q2) and 2,616 / 25,100 (H1), realisation 102.1%, shares (d) 11,191 / 12,055 = 92.8%, 396 / 12,055 = 3.3%, 229 / 12,055 = 1.9%, 202 / 12,055 = 1.7%. Debt (d) +11.2%, other income 18% of standalone EBITDA: all correct.
Real flags confirmed: `debt_identical` (p.19, 1,51,207 for standalone and consolidated), `period_basis` (p.12 header "H1FY2027" vs footer "till 31 Oct 2026").
Minor: the first lead is PAT +8%; the concall's own headline is the capex raise (37,000 toward 40,000), which is item 2.

## ULTRACEMCO

Non-correct findings:

1. **wrong_page:** `grey_logistics_cost_per_t` cites "deck p.23 (Q2FY26 1,134; Q1FY27 1,151)". p.23 has only the 1,136 / 0.1% / 1% cost-indicator tile; the 1,134 and 1,151 values are on p.24 ("Logistics cost (Rs./t) 1,134 1,151 1,136"). Fix: cite p.23 and p.24.
2. **Missed real inconsistencies (not flagged):**
   - Concall OverallSummary: "Consolidated volumes rose 13.8%". Deck p.10: consolidated 38.22 MnT is +12.9%; 13.8% is grey domestic only.
   - Industry growth "around 10%" (OverallSummary, Pos) vs "second-quarter growth around 9%" (Plan). The profile's lead uses ~10% and its guidance row uses ~9% without a flag.
   - Segment revenues on p.20 sum to 23,675 (18,603 + 693 + 2,338 + 421 + 1,302 + 318) against total 23,024 (footnote: "after eliminating inter-company sales"). The profile's shares sum to 102.8%. Rule 3 asks for a flag; a one-line note would do.
3. Flag `fuel_rate_mismatch` is unclear rather than wrong. p.25 shows five values (1.80, 1.80, 1.77, 1.90, 2.09) against three labels, so Q2FY27 is probably the last (2.09). The concall says "INR 2.2 per kCal" (the deck unit is Rs per '000 kcal). A cleaner flag would give both numbers and the unit difference.
4. Unclear: `green_power_mix` base "excl. ICL (footnote)". On p.36 the "^Excluding ICL" marker sits on Climate, Circular and Environment, not visibly on the Green Power Mix line.

Confirmed correct: volume 38.22 (+12.9%) and grey domestic 35.94 (+13.8%); operating EBITDA 3,721 vs 3,094 (+20.3%, consolidated, p.31); PAT 1,501 vs 1,238 (d +21.2%, p.3 prints 21.3%); capacity utilisation 71% (+500 bps); fuel cost 1,030 vs 901 (+14%) and 918 (+12%); 1,030 / 20 = 51.5 per bag; realisation 5,176 vs 5,218 (d -0.8%); net debt 23,536 = 28,411 - 4,875, Mar-26 16,620 (d +41.6%); Ultravolt Rs 1,100 cr of 1,800 cr; capacity table sums (16.3 and 29.8); segment shares (d) all correct.

## NETWEB

No wrong values. Notes:

1. Page nits (value pages are right): `pat_margin` cites "deck p.11 (footnote 3)" and `net_cash_debt` cites "deck p.12 (definition footnote 5)"; the footnotes are on p.22.
2. **Segments lump three lines that the pack splits.** p.10 gives H1 shares 2.65% (Software services, spares and others = Rs 568 mn, 568 / 21,430 = 2.65%), 1.0% and 1.3% (HPS and Data centre servers, Rs 204 mn and Rs 285 mn). The profile gives one "about 5.0% (d)" line. The 2.65% is safely mapped; the 1.0% / 1.3% order is not. Fix: split out software/spares at 2.65%.
3. Flags: `total_mismatch` (H1 EBITDA 3,230 vs 3,178 and other income 161 vs 214) is real. I confirmed it: Q1 and Q2 EBITDA tie to their own PBT lines, H1 does not (p.11). `count_mismatch` 449 vs 49 is real (the series 171 + 147 + 131 + 49 = 498 supports 49). `total_mismatch` order book + L1 = 3,282 vs "3,100-3,200" is real (OverallSummary).
4. Misread: `text_vs_table`. The p.13 sentence "25 customers featured in the top 10 pool across FY24-H1FY27, reflecting limited customer concentration" is about repeat names, not a number that conflicts. The concentration rise (top 10 76.4% to 85.2%) is already a good `break_signals` entry; drop the flag.
5. Unflagged: Neg file says the cash conversion cycle rose to 94 days "from 84 days a year earlier"; deck p.20 has 84 at Mar'26 (Sep'25 is not given). The profile correctly uses Mar-26.

Confirmed correct: revenue 13,233 (+335.7% YoY, +61.4% QoQ), H1 21,430 (+254.2%), AI Systems 7,731 (58.4%, +1,068.1%), H1 12,836 (59.9%), order book 26,290, L1 6,525, pipeline 111,518, QIP 12,000 / 7,744 / 4,256, EBITDA 1,973 (14.9%), PAT 1,367 (10.2%), H1 PAT 2,220 vs FY26 2,058, net debt (d) 3,213 + 115 - 3,464 = -136, CCC (d) 62 + 117 - 85 = 94, H2 needs 4,000 - 2,143 = 1,857 cr.

## CGPOWER

Non-correct findings:

1. **wrong_period (broker p.12 balance sheet, columns FY21..FY29E):**
   - Profile `valuation_inputs`: "Consolidated FY26 balance sheet: ... net worth Rs 93,410 m; minority interest Rs 2,164 m". Pack: Net Worth `-843, 10,030, 17,905, 30,174, 38,440, 79,705, 93,410, 1,12,501, 1,36,971`, so FY26 = 79,705, FY27E = 93,410, FY28E = 1,12,501. Minority Interest FY26 = 2,278; 2,164 is FY27E.
   - Profile: "Broker FY27E balance sheet: cash 6,470, net worth Rs 112,501 m". Cash FY27E 6,470 is right; 112,501 is FY28E (FY27E is 93,410).
   - Fix: FY26 net worth 79,705, minority 2,278, loans 3, cash 10,276; FY27E net worth 93,410, cash 6,470; FY28E net worth 112,501, cash 13,558. (Cash and loans for FY26 were right.)
2. **Missed real inconsistency:** p.8 Exhibit 10 title "Industrial systems' revenue grew 6% YoY, while margin contracted 30bp YoY" vs p.2 text "+22% YoY" and p.4 table (18,686 vs 15,333 = +21.9%, YoY% column 21.9). The 30bp is right (8.6 vs 8.9); the 6% is stale. Flag it.
3. **Segment missing:** OverallSummary says "semiconductor and consumer scale-up" as a roll-out in progress; no consumer line exists in `segments` (rule 7). One line with `not_in_this_document` share would do.
4. Flag `internal_conflict` (85% / INR78b vs 78% / INR85b) is real, and it is resolvable inside the pack. Exhibit order inflow (p.7): 2QFY27 84,850 vs 2QFY26 47,720 = +77.8%. So INR85b / +78% is right and the first-page sentence has the two numbers swapped. The concall's Rs 8,485 cr agrees. The profile writes "not reconciled"; it could state the answer.
5. Flag `total_mismatch` (industrial order book INR29b / 11b on p.2 vs 28.5b / 10.7b on p.5) is rounding, not an inconsistency. Drop it.
6. Trivial: semiconductor margin printed -21.1 (p.4), profile (d) -21.2%.

Confirmed correct: revenue 38,015 (+30%), EBITDA 5,396 (+43%, 14.2%), PAT 4,120 (+44%), order book 236b (+58%: 236,460 vs 149,530), power systems 17,668 (+41%, 25.1%, inflow 63b +137%, book 190b +81%), industrial 18,686 (+22%, 8.6%), semiconductor EBIT -342, capex plan 4,279 and core capex 10b / 7-8b, standalone Rs 3,505 cr = 92% of consolidated 3,802 (d), PBT margin 559 / 3,802 = 14.7%, FY26 and FY27E P&L, SoTP segment PAT, share count 1,575 m.
G2 timing flag (mid-FY28 p.2 vs mid-FY27 p.6 vs "mid-next year" concall) and the Kavach stale-deadline flag are both real.

## DLF

Non-correct findings:

1. **wrong_base:** `company_leads_with` item 7: "management guides rental exit run-rate Rs 175 to 180 cr a quarter (about Rs 750 cr a year) excluding Atrium", base "group rental". Plan bullet 8: "Management guided DLF's rental portfolio, excluding Atrium, to exit at a quarterly run rate of INR 175-180 crore". It is DLF Limited's own rental (deck p.20: DLF rental H1 Rs 223 cr), not the group (DCCDL alone is Rs 1,482 cr in Q2). Same wording in `guidance`. Also (d) 4 x 175-180 = 700-720, not "about 750"; OverallSummary uses "about INR 750 crore". Fix: base "DLF Limited parent, ex-Atrium"; note the 700-720 vs 750 gap.
2. **Flag `arithmetic_mismatch` is a misread.** p.26 prints "Finance Cost (net) (203)" and "Tax (net) (55)" and then 1,858. Adding them ties exactly: 1,600 + 203 + 55 = 1,858; Q1 933 + 231 + 154 = 1,318 (printed 1,317); Q2FY26 1,237 + 115 + 3 = 1,355 (printed 1,354). The downstream line also ties (1,858 - 61 - 353 = 1,444, printed 1,443). So the table's totals are internally consistent; the bracket sign is the oddity. The profile's "do not use 1,858 as OCF until reconciled" is over-cautious. Fix: rewrite as "bracketed items are added, not subtracted, in the p.26 subtotal; totals tie".
3. `naming_conflict` ("not yet named" vs "unnamed Hamilton project"): not a conflict; Plan bullet 16 says "unnamed". Drop.
4. `sources_used` dates: profile gives the concall files `doc_date: 2026-10-17`; the pack header says 2026-10-22 (17 Oct is the call date on deck p.1).
5. `implausible_value` (Pos "South apartment pricing around INR 100 crore per unit" vs OverallSummary "average realizations above INR 1,00,000 per sq ft"): reasonable catch, unclear which is the summary's error. Keep as unclear.
6. Minor omission: deck p.7 lists "Other Subsidiaries [100%]" twice (development and annuity); no segment line for it.

Confirmed correct: revenue 1,261 (-23% YoY from 1,643, -1% QoQ), gross margin 47% vs 51%, other income 881 vs 148 (+495%), PAT after JV 1,301 (+31% from 995), bookings 3,800, cash 15,084 (RERA 12,270), sold 87,471 / recognised 27,337 / balance 60,134 / margin 28,700 (and 27,010 + 2,002 - 312 = 28,700), DCCDL Q2 revenue 2,014 / EBITDA 1,537 / PAT 752, DCCDL net debt 18,420 and 3.06x (d), rental H1 3,334 = 223 + 2,926 + 185, DLF share of DCCDL dividend (d) 629 x 66.67% = 420, land bank 188 / 137 msf, Rs 75,000 cr over 2-5 years.
Real flags confirmed: EBITDA margin base (Q2 includes other income: 1,060 / 2,298 = 46.1%; Q1 33% = 476 / 1,457 excludes it, 29.7% on the Q2 base), p.9 "Revenue" Rs 3,902 cr is total income (1,280 + 1,261 + 177 + 156 + 148 + 881 = 3,903), chart 3.0 vs header 3.1.
Note: p.5 labels cash as "Net Cash Position"; the profile correctly says borrowings are not in the pack.

## LT

Non-correct findings:

1. **wrong_page x3 (slide numbers used instead of page markers, rule 2).**
   - "deck p.11 (held for sale, footnote #)" and "deck p.11 footnote *" (Nabha Power): the footnotes are on pack p.12 ("*Divested w.e.f 25-Jun-2026", "# Held for Sale"). Pack p.11 is the section divider. Used in `segments` (Hyderabad Metro, Nabha), `valuation_inputs`, and the stale-date flag.
   - "deck p.9 (non-consolidation)": the sentence "Reduction primarily due to non-consolidation of Hyderabad Metro" is on pack p.10 (slide number 9 is printed there). Pack p.9 is the revenue-to-EBITDA slide.
   - Most other cites (p.5, 6, 9, 16, 18, 21, 22, 27, 28, 30, 31, 34) match the pack markers, so this is a lapse, not a systematic habit.
2. **Flag `two_figures_one_item` (EBITDA 68.4 bn vs 84.95 bn) is reconcilable inside the pack.** p.31 "EBITDA to PAT" total = 9,151 cr = 68.4 + 23.1 other income (Corporate +656 is the balancing item); the 8,495 in the segment table excludes Corporate. Fix: state the bridge instead of "not reconciled".
3. **Flag on operating cash is a misread.** p.29 "Net Cash from Operations (A)" 57.5 bn is after "Loan towards financing activities (158.6)"; p.30 is headed "Memorandum ... Excluding Financial Services" (179.9). Different bases, both labelled. 216.1 - 158.6 = 57.5 ties.
4. **Flag `stale_date`:** the Hyderabad Metro date slip (30-Sep to 31-Dec-2026) is real (Plan bullet 5). The extra sentence "deck p.9 says not consolidated while p.11 shows held for sale" is not an inconsistency; held-for-sale assets are not consolidated.
5. **Segment missing:** p.12 composition lists Green Assets (Hydrogen / Ammonia, Electrolyser) as part of Energy and the guidance has a green-hydrogen item, but there is no segment line for it. Also "New business" bucket on p.12.
6. **Driver of the record missing from leads:** p.33/p.34 Energy-Conventional order inflow Rs 78,413 cr (783.9 bn; >100% vs 383.5 bn; 73% international), about half of the group's Rs 147,665 cr. p.8 says the record is "led by Ultra Mega and Mega orders in Energy-Conventional". Add as a lead item.

Confirmed correct: inflow 1,477 bn (+28%), order book 8,535 (+28%), 54% international, revenue 787.5 (+16%), H1 1,466.9 (+11%), PP&M +20% to 584 (d: 58,391 / 48,562), EBITDA 68.4 (+1%), margin 8.7% vs 10.0%, PAT 52.0 (+33%), H1 93.2 (+24%), other income 23.1 (+67%), Energy-Green revenue 114.9 (+43%) and inflow 6,558 cr vs 11,932 (d -45%), Infra margin 5.7% vs 6.2%, NWC 1.7% vs 10.2%, working-capital inflow 82.9, all segment shares (d), balance sheet and cash items, Financial Services and Realty figures.

## HINDALCO

No wrong values; this was the cleanest profile.

1. Sourcing nit: `ocf_h1` Rs 23,319 cr is cited to "deck p.25" but appears on p.25 only in the machine-written slide summary (the waterfall shows net inflow 10,231); the concall OverallSummary and Pos also give it. Profile already says "period not labelled". Rule: do not cite machine-written summary text for a number.
2. `net_debt_ebitda` base "LTM": the pack does not say LTM. Drop the word.
3. Flags: `ebitda_label_mismatch` (concall "consolidated EBITDA +52% to 13,869" vs deck 13,757 +42%; 13,869 is Business Segment EBITDA) real. `capex_scope` (consolidated H1 capex 20,719 vs concall "about INR 12,000 crore this year", India 12,000-13,000 after 6,000 in H1) real. `renewable_q2_label` (p.3 "173 MW in Q2" vs p.14 470 to 643 across Mar-26 to Sep-26) real and a good catch. `copper_run_rate` is not a conflict (1,200 normalised, 1,200-1,300 range); drop. `novelis_currency_basis` is explained by Ind AS vs US GAAP and period rates; low value.
4. Net debt guidance "around 2x (Plan) / below 2x (Plan)" is shown in `guidance` but is a small real wording conflict between two Plan bullets; no flag.

Confirmed correct: revenue 91,708 (+39%), EBITDA 13,757 (+42%), PAT 7,533 (+59%), Business Segment EBITDA 13,869, non-LME 6,860 (+50%, +13% QoQ; Q2FY26 (d) 3,685 + 634 + 261 = 4,580), upstream 7,009 (+55%, $2,125, 52% vs 45%), copper 1,673 (+164%), Novelis $5,942m / $508m, net debt 80,435 vs 64,841 (bridge 64,841 - 10,231 + 2,015 + 20,719 + 3,091 = 80,435), 1.80x vs 1.23x, ROCE 24%, H1 figures (176,533; 28,746; 22,002; 14,546; EPS 65.51), segment EBITDA shares (d), share count (d) 7,533 / 33.93 = 222.0 cr, Novelis H1 (d) 516 + 508 = 1,024 (+22% on 838).

## SOBHA

No wrong values (deck only; concall correctly shown as MISSING).

1. **Flag `total_mismatch` on project area is a partial misread.** p.4 "Projects under development 51.75 Mn sft" vs p.13 ongoing developable 48.51: 48.51 + 3.24 (contractual BUA, p.26) = 51.75 exactly. The completed-area gap (156.45 on p.4 vs 96.31 developed / 69.58 SBA on p.13) is a real scope difference not explained in the pack; keep that part.
2. **Flag on launch count is a misread.** p.6 "5 Projects across 3 Cities" vs four place names on p.7: p.13's footnote says "Bangalore includes Mysore", so Mysuru + Bangalore, Calicut, Gurgaon = 3 regions. Drop.
3. **Flag on contracts growth is half real.** Contracts +4.5% (p.26) vs (d) 1.87 / 1.77 = +5.6%: outside rounding (range 5.1% to 6.2%), real. Manufacturing +7.2% vs (d) +7.7%: inside rounding (2.085 / 1.945 = +7.2%), not a conflict.
4. Real flags confirmed: net operating cash flow (19.1)% on p.18 vs (d) -16.9% (7.55 / 9.09 on the same page); RE revenue 18.59 bn (p.23) vs 18,558 mn (p.24) with 18,558 + 3,962 + 953 = 23,473; "Total Revenue" 23.47 includes other income Rs 953 mn.
5. Possible unflagged oddity: p.30 footer reads "PURAVANKARA - SOBHA" (template leftover or mislabel). No numbers depend on it.
6. Duplicate segment lines: "Contractual and manufacturing" and "Manufacturing and retail" overlap (Rs 3,962 mn includes the Rs 2.09 bn). Merge or note the nesting.
7. Lead ordering: the deck leads with record H1 sales (p.10 "New record in half yearly RE sales") and the >Rs 5 cr band +278% (21.16 vs 5.60 bn). The profile's first lead is the Q2 decline. The Q2 real-estate revenue fall (7,490 vs 11,990, -37.5%; p.24) is bigger than the -30.8% total income decline and is not stated.

Confirmed correct: total income 10,172 (-30.8% vs 14,693), EBITDA 1,189 (-24.5%), PAT 331 vs 725 (-54%), H1 sales 58.62 bn / SOBHA share 48.74 (83.1%) / 3.76 mn sft / Rs 15,604, price-band table (21.16 vs 5.60; 36.1% vs 14.1%), launches 7.92 mn sft (sum of five = 7.916), completions 1,391 homes / 2.56 mn sft, cash flow items (7,545 vs 9,085; (4,861) vs +1,203; land 9,870 +56.2%), net cash 3.22 = 18.27 - 15.05, balance sheet, receivables 318.14 and cost to complete 192.97, share (d) 267.72 / 318.14 = 84%, (d) 14.47 / 3.76 = 3.8 half-years.

---

## Patterns across stocks

1. **Period and base slips are rare.** Only CGPOWER (three column-offset values on a broker balance sheet) and DLF (one guidance perimeter) had them. No Q-vs-H1 swap was found in any of the eight. The H1 and Q2 columns were read correctly even in scrambled PDF tables (NETWEB p.10, POWERGRID p.16, LT p.9).
2. **Broker table column offset (CGPOWER).** The FY26 / FY27E / FY28E columns sit side by side; the writer took values one column to the right. The P&L rows were right, the balance sheet rows were not. This is the most dangerous kind of error because the label looks plausible.
3. **Slide number vs page marker (LT).** Three cites used the printed slide number (page marker minus one). NETWEB footnote cites point to the table page, not the annex page.
4. **Over-flagging by about 30-40%.** Flags that were not real inconsistencies: signs of bracketed items (DLF OCF), rounding (CGPOWER 29 vs 28.5, SOBHA +7.2%, HINDALCO copper range), labelled bases (LT cash flow incl. vs excl. FS, POWERGRID Pang bracket), scope that sums exactly (SOBHA 51.75 = 48.51 + 3.24; LT 9,151 = 68.4 + 23.1), a bridge mislabel (POWERGRID), a claim vs a number in prose (NETWEB), cities by region (SOBHA). Each was written as "not reconciled" when the pack reconciles it.
5. **Missed real inconsistencies** were all concall-summary vs deck, or a stale chart title: ULTRACEMCO 13.8% vs 12.9% volume; CGPOWER Exhibit 10 "+6%" vs +22%; ULTRACEMCO segments summing above the total. Rule 8 (deck vs concall) exists but was not applied to growth percentages.
6. **Leading fact.** In four profiles (CGPOWER, DLF, ULTRACEMCO, SOBHA) the first item is a headline P&L line while a larger change sits second or is absent (order inflow +78% / +137%; other income +495%; EBITDA +20%; sales +278% band). LT omits the driver of its record inflow.
7. **Segments.** Coverage was good (every JV, stake and divested asset in LT, DLF, HINDALCO had a line). Gaps: CGPOWER consumer, LT green hydrogen / electrolyser, NETWEB software and spares split, DLF "Other Subsidiaries".
8. **No invented facts.** Every number traced. The nearest case is HINDALCO `ocf_h1`, which exists only in a machine-written summary line, and "LTM" for net debt / EBITDA.
9. `sources_used` listed the pack file itself (NETWEB, LT) with doc_date 2026-12-10, which is not a source document. DLF concall dates differ from the pack header.

## Changes I would make to `agents/stock_profile.md` (not edited)

1. **Add to rule 1 or 2:** "For broker tables with year columns, write the column header sequence once in your notes and take a value by column index. After writing, check that each 'FY26' balance sheet value is not equal to the 'FY27E' value of the same row you cited elsewhere. Cite the page that holds the value; if the printed slide number is one lower than the marker, use the marker."
2. **Add a pre-flag test to rule 3 and rule 10:** "Before a flag, try four reconciliations and say which failed: (a) add the bracketed items instead of subtracting; (b) allow rounding of one unit in the last printed digit (a stated +7.2% from 2.09 / 1.94 is not a mismatch); (c) check whether the rows are labelled incl. / excl. a business, or on different bases; (d) look for a second page or footnote that adds the missing part. Flag only if all four fail, and say 'tried (a)-(d)'."
3. **Strengthen rule 8:** "For every growth percentage and every total in `company_leads_with`, compare the concall summary's figure to the deck's. Summary files often attach a segment figure to 'consolidated' (13.8% vs 12.9%). Also compare chart titles with the tables beside them (stale titles are common)."
4. **Change the `company_leads_with` rule:** "Rank by the size of the change in the same units where possible: order inflow, new-segment share, one-off swing in other income, guidance change. If the quarter is down, still lead with the largest change. If the company calls something a record, give its driver (segment and size) in the same item."
5. **Add to rule 4 or the input section:** "Lines starting '[slide summary, machine-written]' are not a source for a number. Use tables and charts. If a number appears only there, say so in the source."
6. **Add to guidance rows:** "Name the perimeter the manager gave (parent, group, India business, excl. a stake). A guidance number with the wrong perimeter is worse than none."
7. **`sources_used`:** "List only the underlying documents, not the pack file. Take `doc_date` from the pack header."
8. **Rule 7:** "Do not duplicate a business across two `segments` lines; nest sub-lines under one parent. Include named adjacent ventures even if they appear only in the concall summary (e.g. a 'consumer' business, green hydrogen)."
