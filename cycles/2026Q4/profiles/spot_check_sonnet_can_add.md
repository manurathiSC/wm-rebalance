# Spot check of six Haiku stock profiles: ACC, INDIACEM, WELENT, STLTECH, BHEL, VOLTAMP (Sonnet read, 2026-12-10)

Method: each profile in `config/stock_profiles/<T>.yaml` was read against its pack in `cycles/2026Q4/profiles/packs/<T>.txt`.
About 15-22 numbers per stock were taken from `kpis`, `company_leads_with`, `guidance` and `valuation_inputs`, grepped in the pack and read
around the cited page. Page numbers are the pack's `--- page N ---` markers. Flags were not checked (another agent is editing them).
No profile was edited. No DB, no web.

## Summary table

| Stock | Numbers checked | Right | Wrong, by type | Perimeter errors | Verdict |
|---|---|---|---|---|---|
| ACC | 20 | 18 | 2 wrong_page (NSP; EBITDA per tonne) | **18 parent rows shown as ACC's own** (13 kpis, 1 valuation_input, 4 break_signals), plus 10 correctly labelled "Ambuja" | **Rebuild** |
| INDIACEM | 18 | 18 | 0 (one citation slip: file name "Overall_INDIACEM..." does not exist) | 0 firm; 4 rows with uncertain perimeter, hedged in the text | Usable after small fixes |
| WELENT | 16 | 16 | 0 | 0 | Usable after fixes (misses, no errors) |
| STLTECH | 22 | 20 | 1 wrong_base (PBT effect written as PAT), 1 misread (net cash footnote) | 0 | Usable after fixes |
| BHEL | 15 | 14 | 1 wrong_period (R&D % given a year the deck does not state) | 0 | Usable as is (lead order to fix) |
| VOLTAMP | 17 | 17 | 0 | 0 | Usable as is |

Invented numbers (not in the pack at all): **0 in all six.** Every number traced.
Q-vs-H1 swaps and broker year-column offsets: none found (VOLTAMP FY26 / FY27E columns read correctly on the balance sheet and cash flow).

---

## ACC (rebuild)

**The pack is not ACC's.** The deck's p.1 is ACC's cover letter, but p.2 onwards is titled "AMBUJA CEMENTS" and the disclaimer (p.39) speaks for Ambuja.
The four concall files are Ambuja's call too (Pos: "The proposed mergers with ACC and Orient Cement ..."). ACC's own P&L, balance sheet, EBITDA, margins,
guidance and capacity are not in the pack. Only three ACC figures exist: CLC volume 9.9 MnT (p.26), and scope-1 CO2 541 and green power 34.4% in the ACC column of p.30.

What the profile did well: it saw the problem, titled the file "deck is titled AMBUJA CEMENTS", labelled the leads "consolidated, Ambuja group incl ACC",
named Ambuja in the cash, NCI and goodwill lines, wrote `ACC standalone targets: not_in_this_document`, and put a `perimeter_mismatch` flag first.

Why it still cannot be used:
1. **18 rows present Ambuja figures as ACC's own** with `kind: own` and `base: consolidated` and no Ambuja label:
   - kpis (13): cement_volume 16.5, ebitda_pmt 770, ebitda_margin 13.8, cement_cost_pmt 4,410, kiln_fuel_cost 1.87, trade_share 74, blended_share 82,
     clinker_factor 66.3, normalised_pat 300, cash 1,070, capex 2,963, cement_capacity 113.5, utilisation 61.
   - valuation_inputs (1): "H1 FY27 normalised PAT Rs 895 cr vs reported Rs 896 cr ... base: consolidated".
   - break_signals (4): EBITDA per tonne 770 vs 1,061; H1 capex vs OCF and cash 1,770 to 1,070; kiln fuel; utilisation 61% and Penna/Sanghi 50%.
   - A reader of an ACC profile reads "consolidated" as ACC consolidated. It is Ambuja consolidated (Ambuja owns 50.05% of ACC, p.5).
   - Correctly labelled parent rows: 7 leads, NCI, cash and borrowings, goodwill (10 in all).
2. Five `segments` lines are Ambuja group businesses (grey cement 113.5 MTPA, clinker, ready-mix 125 plants, 973 MW green power, fly ash 20 mn t). The Orient (72.66%),
   Adani Enterprises (0.35%) and Cemindia / PSP lines are Ambuja or Adani holdings, not ACC's.
3. Nine of ten `guidance` rows say "perimeter not stated"; all nine are Ambuja management's guidance. Allowed by rule 17, but the agent knew the perimeter.
4. `valuation_inputs` (NCI Rs 12,566 cr, goodwill 13,546, cash 1,070, borrowings 55) are Ambuja's balance sheet. A valuation of ACC built on these would be wrong.
5. The one real ACC business fact is the merger: ACC amalgamates into Ambuja (shareholders approved 29-Sep-26, NCLT pending, completion by Jan-27 deck p.13, "within FY27" concall).
   The profile has it as lead 3. It should be lead 1 for ACC.

Sample (20): all values trace to the pack. Two wrong pages:
- NSP Rs 255/bag, -1%: cited "p.23; p.19". p.19 has no NSP and p.23 has no NSP row. It is on p.20 (also p.17).
- EBITDA per tonne 770 vs 1,061 (-27%): cited "deck p.19" in break_signals and in the kpi `where`. It is on p.17, p.20 and p.23.
- Minor: kiln fuel unit. The deck (p.21) says "Rs/kcal"; "per 1,000 kcal" is from the Neg file. The profile cites p.21 for the latter.
Confirmed right: 29.7 / 113.5 = 26% (p.11); EBITDA 1,271 vs 1,762 (-28%) and Rs 376 cr of Rs 490 cr (p.25); PAT 236 (-90%), normalised 300 (-54%), Rs 1,697 cr reversal (p.23, p.24);
power and fuel Rs 1,463/t +13% (p.21); trade 74%, blended 82%, premium 37% (p.18, p.19); volume 16.5 / H1 33.6 (p.23); ACC CLC 9.9 vs 10.2 (p.26); green power 61% (p.21);
973 MW and 125 RMC plants (p.9); cash 1,070, borrowings 55, NCI 12,566, goodwill 13,546 (p.37); capex 2,963 and OCF 2,916 (p.27); FY27 capex Rs 6,500-7,000 cr (Plan); ACC scope-1 541 and 34.4% (p.30).

Missed: ACC's own results. Ambuja standalone (p.38: revenue 6,121, EBITDA 746, PAT 114) is also not used, but it is Ambuja's anyway.
Fix is a new pack, not a rewrite: the coordinator needs ACC's own investor deck or results filing and ACC's own concall (or none, and then say so).
ACC is being merged into Ambuja, so the manager may also want to treat it as "Ambuja proxy, merger pending" instead of a standalone name.

## INDIACEM

Perimeter handling is the best of the six. The profile named the parent concall in `sources_used`, wrote a `perimeter` flag with the evidence (13.8% vs 16.2%; 204.7 Mt vs 14.45 Mtpa),
and gave UltraTech and Ultravolt their own "not India Cements" line. No parent figure is in `kpis`, `company_leads_with` or `valuation_inputs`.

Perimeter rows to watch (0 firm errors, 4 uncertain, all hedged in the text):
- guidance "Net debt / EBITDA below 1x by March": perimeter says "not stated; concall is the parent call". It is almost surely UltraTech's. Better as `kind: parent` or dropped from guidance.
- guidance "EBITDA/t higher YoY in next two quarters" and "fuel Rs 2.2 per kcal": perimeter not stated (the deck's own fuel rate is 2.15, p.12, so the fuel line may be India Cements).
- break_signals "East utilisation about 60%": India Cements is a South-based company; this is probably UltraTech's East. Hedged correctly.
- guidance "Capex FY27 about Rs 10,000 cr" is labelled parent correctly.
- Only the Rs 1,400/t exit-March-2028 EBITDA target and the kiln-shutdown quarter are named for India Cements in the concall.

Sample (18, all right): operating EBITDA 144 vs 81 (+78%), 510/t (+177), EBITDA 148 (+34.3%); fuel 1,143 (+14% YoY, +9% QoQ); other costs 582 (-17%), packing 241 (+37%);
power 527 vs 615 and mix (p.13); volume 2.83 (+16.2%), realisation 3,798; net debt 1,591 vs 1,271; capacity table 14.45 + 3.10 = 17.55 (p.7); Rs 2,000 cr / 1,728 cr (p.6);
raw material 890; PAT 39 / 15 / 52; P&L (p.17, p.18); balance sheet (p.19); logistics 198 to 40; green power 6% to 80% by FY29 (p.22). All page markers match.
Nits: the profile cites a file "Overall_INDIACEM_..." that does not exist (it is OverallSummary); RE capacity "263 MW" (p.6) vs 283 MW on the p.22 roadmap is not flagged;
the power flag (75.76 x 5.98 = 453 vs 527) did not try swapping the kWh/t columns (87.05 x 5.98 = 521, close to 527); `base: "standalone-style consolidated"` is an odd label.
Segments and business_type (commodity_converter, fits) are right. Nothing above 5% was missed; the logistics-line drop (Rs 198 cr to 40 cr) was caught.

## WELENT

The deck is an Investor Day deck (p.2 "INVESTOR DAY 2026"; p.1 letter dated 23-Nov-26), and the profile says so in `sources_used` ("no Q2 P&L in deck"). It took Q2 and H1 numbers from the concall
summaries and labelled them as such. Good handling.

Sample (16, all right): order book 18,708 / 19,739 (p.5); Q2 revenue 1,035 (+32%), EBITDA 425 (+122%), Rs 194 cr MCP gain, ex-gain about 231 / 22% (d); H1 1,808, EBITDA 610;
FY26 margin 22.8% (p.16); 5-year RoCE 18% (p.17); CCC 80 (p.17, last of 24, -6, 57, 79, 80); cash returned Rs 601 cr (p.18); SmartOps 126.4 + 20.4 = 146.8 (p.29);
AWEL 65:35, GIIP 1.1 TCF, FY29 (p.4, p.10, p.13); 6 roads to Actis Rs 9,000 cr (p.3); Pune-Shirur Rs 6,334 cr; Michigan Rs 2,279 cr; medium-term outlook (p.21).
Perimeter: clean (Michigan, AWEL and Pune-Shirur rows name their entity).

Missed from the pack (these are gaps, not errors):
1. **Order-book split is in the pack.** p.5 "FY26 Order Book Mix": Water Rs 10,644 cr (54%), Tunnels Rs 5,878 cr (30%), Transport Rs 3,217 cr (16%); 10,644 + 5,878 + 3,217 = 19,739, which ties to the total.
   The profile says "not legible in extraction; not used" and sets every segment share to not_in_document. Water 54% is also on p.6. The Tunnels / Transport mapping is the only uncertain part
   (the legend order is Water, Tunnels, Transport). EPC 14,339 and O&M 5,400 also sum to 19,739 (p.5).
2. **Guidance from the Investor Day deck missing:** order book growth of about 20% CAGR (p.21), "20-25% annual growth" guided (p.6), 3-year order-book addition target about Rs 30,000 cr (p.20),
   TAMs Rs 4.3 / 2.9 / 5.9 lakh cr (p.20). The profile's medium-term row has revenue, margin and RoCE only.
3. FY26 revenue Rs 3,615 cr (-2% YoY from 3,695) and EBITDA Rs 845 cr (p.16, p.6 "Down 2% YoY"); debt-to-equity 0.60 at Mar-26 (p.17). Only the margin was taken.
4. Concall and deck outlooks differ (revenue 15-20% vs about 15%; margin above 20% vs 18%+): the profile caught it.
Business type order_book_contractor / partly_fits, with AWEL outside any label: right.

## STLTECH (largest pack, 65 deck pages)

Sample (22): 20 right. Order book 35,274 and 7,687 (p.28), intake 32,026 (p.19, and the identity 7,687 + 32,026 - 4,439 = 35,274 holds); three hyperscaler awards (p.3); DC 33% (Overall);
Q2 revenue 2,529 (+145%, +32% QoQ); EBITDA 846 / operational 685 (27.1%) (p.26, p.29); FY29 targets (p.30, p.11); capex Rs 1,000 cr a year (p.11); attach rate 24%, ex-China share 9% (p.20);
segment revenue 4,302 / 159 / (22) = 4,439 (p.36); QIP 25,728,500 at Rs 583.01 = Rs 1,500 cr, promoter 44.44% to 42.29%, 514,057,433 shares (p.40); balance sheet cash 528, bank 110, investments 534,
borrowings 547 + 317 (p.37); total equity 4,543, net worth 4,174 (p.37, p.41); OCF 692, PPE 257 (p.38, p.39); FY26 628 / 56 (p.35); Prysmian US$101.25 mn and US$41.53 mn bond (p.40).

Not right (2):
1. **misread / missed footnote on net cash Rs 703 cr.** Deck p.29 "Key Updates#" carries the footnote "#Includes restricted cash items: ~396 Crs for a legal matter related to the US entity".
   Net cash 703 therefore includes about Rs 396 cr that is deposited against the Prysmian case (the US$41.53 mn bond, p.40). Check: 1,172 (cash 528 + bank 110 + investments 534) - 864 (borrowings) = 308, and 308 + 396 = 704.
   The profile leads with "Net cash INR 703 cr" and its flag says no page explains the gap ("tried (a)-(d)"), but the footnote is on the same page as the 703. Ex-restricted net cash is about Rs 307 cr
   (d, 703 - 396) before leases of Rs 125 cr. This is the one number in the six that would mislead a valuation.
2. **wrong_base (small).** Lead 5 says "Q2 PAT INR 517 cr includes a one-time US tariff refund gain of INR 161 cr (net)". Note 11 (p.42) says profit **before tax** is higher by Rs 161 cr (net).
   The PAT effect is not stated (the profile does say this in break_signals, so the lead is the inconsistent part).

Misses and noise:
- Geography and customer mix, p.27: the text layer scrambles the labels, but the values are present: H1 FY27 columns sum to 100% as 61 / 18 / 21 (regions) and 53 / 14 / 33 (Telecom and citizen networks / Large enterprise / DC and cloud;
  the 33 is confirmed by the concall). If North America is the 61% (the labels' order suggests so, not certain), that is a large concentration fact that the profile does not mention. The profile said "values not readable".
- Order book schedule (p.28): Rs 3,021 cr in Q3 FY27 and Rs 32,253 cr in Q4 FY27 and beyond. Not used. Also the Rs 210 mn (US$) telecom LTSA and Rs 960 cr Indian telecom award (p.3, p.19) are not in the leads.
- Segment EBITDA (p.36): optical 851 in Q2 (includes the Rs 161 cr gain), digital 2. Not used.
- **Segments list is 25 lines of subsidiaries** taken from p.50 with "activity not described in pack". This follows rule 7 literally but buries the 8 real business lines. See brief change 4.
- Segment shares (97% optical, 3.6% digital, DC 33%) are right.
Business type equipment_upcycle / partly_fits: reasonable.

## BHEL (deck only)

Sample (15): 14 right. Order book 2,57,571 vs 2,19,641 (+17.27%, +37,930), seven non-thermal items sum to Rs 69,500 cr = 27% (p.7); H1 orders about Rs 30,000 cr, Q2 about Rs 4,000 cr (p.7);
standalone revenue 9,300 (+24%), 16,998 (+31%); EBITDA 1,286 (+69%), 2,020 vs 411 (+392%); PBT 1,591 vs (115); PAT 1,192 vs (87), Q2 810 vs 368; collections 24,183; receivables 9,718, 94 vs 120 days (all p.9);
capacity 2,260 of 4,790 MW and the itemised 660 + 199 + 40 = 899 MW (p.8); 55 SRGMs, 214+ GW (p.4, p.5).
Not right (1): **R&D "~2.4% of revenue" is given as "FY26"**. p.4 prints no period for it (the 428 patents line says FY 2025-26, the R&D line does not).
Other points:
- **Lead order breaks rule 15.** Lead 1 is the order book (+17.3%), while H1 EBITDA +392% and PAT from Rs (87) cr to Rs 1,192 cr are far larger changes. They are leads 3 and 4.
- The margin flag (stated 13.4% vs 13.8% computed, 11.6% vs 11.9%) is real: the deck's margin does not equal EBITDA / revenue and the denominator is not defined.
- `business_type: order_book_contractor`: judgement call. The deck frames itself as "Power upcycle", "inflection point", and BHEL makes equipment as well as turnkey packages. `equipment_upcycle` is at least as good. The profile named the alternative; the manager should pick.
- No segment revenue is in the deck; correctly `not_in_document` for every segment. Guidance rows correctly say not in the document.
- No concall: correct (pack says MISSING).

## VOLTAMP (broker only)

Sample (17, all right): net sales 6,842 (+41.8%), volume 4,733 MVA (+28%), revenue per MVA +11% (d: 6,842 / 4,733 vs 4,826 / 3,698); gross margin 23.9% (-540 bps); EBITDA 1,058, margin 15.5% vs 19.4% (-393 bps);
other income 79 vs 416 and 148; adjusted PAT 851 (+7.9%, -6.7%); Jarod 6,000 MVA a year (about 32% of annualised Q2 volume, d); TP Rs 10,501, CMP 9,644, market cap 97,572, 10.1 mn shares;
FY26 balance sheet column (cash 1,015, investments 9,675, shareholders' funds 17,918, total 20,180, the sum 2,254 + 9,675 + 158 + 8,093 ties); capex 1,249 / 550 / 800; receivable days 46 (FY26), 60 (FY27E); inventory days 66;
OCF 4,700 with Rs 2,697 mn "other operating activities"; dividend Rs 100; FY27E / FY28E forecasts.
Year columns were taken correctly (FY26 is the 4th column; no FY26 value equals the FY27E value of the same row except investments, which the profile notes).
Brief rule 14 was followed: only the TP is quoted; no rating, no multiple (the report's "29x FY28" was left out).
Missed (small, no errors): shareholding (promoters 30.0%, FII 20.5, DII 34.5, public 15.0); the report's own "v/s consensus" table shows IDBI FY27E / FY28E EPS 314 / 349 against 324 / 360 in its financial table (an internal broker inconsistency);
p.2 prints raw material "as % of sales -50%" for Q2 FY26 where 3,411 / 4,826 is 71%; the FY26 cash flow shows net change in cash +3,648 while the balance-sheet cash fell from 1,625 to 1,015 (cash may include liquid investments).
Flags are empty; I did not check them. The profile marks the broker-only status in guidance and does not call broker forecasts company guidance. Right call.
Limits are inherent to the pack: no company guidance, no segment split, no order book. Usable for what a broker report can give.

---

## Patterns

1. **Perimeter is the one serious failure, and it is a pack problem as much as a writer problem.** ACC's "deck" and "concall" are Ambuja's. The Haiku agent noticed but still wrote Ambuja's numbers in ACC's `kpis` with `kind: own`.
   INDIACEM's agent handled the same kind of pack well (parent figures kept off the numbers). The brief says how to flag a perimeter mismatch but does not say what to do with the figures.
2. **Numbers are right.** Across 108 sampled values, 0 invented, 0 Q-vs-H1 swaps, 0 broker column offsets, 2 wrong pages, 1 wrong period label, 1 wrong base, 1 misread footnote. This is a better rate than the first sample (spot_check_sonnet.md), and the rule 2, 3 and 9 additions seem to have worked.
3. **The remaining errors are omissions**, mostly "not legible" or "not in document" for data that was recoverable: WELENT order-book mix (sums tie), STLTECH geography and mix (columns sum to 100%) and the same-page `#` footnote on net cash.
4. **Rule 15 (rank by size of change) is still not followed** in BHEL (order book +17% above EBITDA +392%), as in four of the first eight.
5. **Rule 7 makes subsidiary lists long** (STLTECH 25 lines of "activity not described").

## Verdict

- **Usable as they are for the funnel and shortlist:** VOLTAMP, BHEL (put EBITDA and PAT first in the leads; manager to pick the business_type label).
- **Usable after small fixes (no rebuild):** INDIACEM (retag the three parent-perimeter guidance and break-signal rows as parent or drop them; fix the file name), WELENT (add the order-book mix and the Investor Day order-book targets),
  STLTECH (correct net cash to show the Rs 396 cr restricted cash; fix the PBT/PAT wording; collapse the subsidiary lines).
  None of these fixes changes a funnel metric (order book, revenue, margin, growth). They matter for the card and the valuation, not for the screen.
- **Must be rebuilt before the name can be shortlisted: ACC.** It has no ACC-level financials, margins, guidance or valuation inputs, and 18 rows show Ambuja's figures as ACC's. It needs a new pack
  (ACC's own results deck or filing, and ACC's own concall if one exists) and then a fresh profile. If the manager decides ACC will be treated as an Ambuja proxy until the amalgamation (expected Jan-27), the profile should be re-keyed as that and every row labelled Ambuja.
- Check the other 77 packs for the same problem: compare the deck's title and the cover letter with the ticker. Subsidiaries that use the parent's deck (ACC / Ambuja, India Cements / UltraTech) are the likely cases.

## Does the brief need another rule? Yes, five small additions (not edited)

1. **Entity check (new rule 18).** "Before extracting, read the title, cover letter and disclaimer of each source and write whose figures it reports. If a source reports another entity (parent, group, sister company),
   every figure from it gets `kind: parent` and `base: <that entity>`. Do not put it in `kpis` as `kind: own`, `company_leads_with` or `valuation_inputs`. Write the company's own item as `not_in_this_document`, and add a flag 'pack is the parent's' at the top
   so the coordinator can fetch the right source. Use `parent` for guidance rows too unless the source names the company." The current brief only has `kind: own` in its example.
2. **Same-page footnotes before a flag.** Add to rule 3(d): "grep the page for `#`, `*`, `^`, 'Includes', 'Excludes', 'restricted' before writing any gap on cash, net debt or margin". The STLTECH net cash flag failed on a footnote on the same page.
3. **"Not legible" test.** Add to rule 4: "If chart values are present but labels are scrambled, do not write 'not legible'. Try the sum test (parts sum to 100% or to a stated total) and give the numbers with the mapping marked uncertain." (WELENT order-book mix; STLTECH p.27.)
4. **Subsidiary lines (rule 7).** "Legal-entity subsidiaries from the notes with no described business go on ONE `segments` line (names only, no share). Only businesses with a described activity or a share get their own line."
5. **Rule 15 enforcement.** "Before writing `company_leads_with`, list each candidate with its % change (a swing from loss to profit counts as larger than any % growth), sort descending, and write the first 5-8 in that order."
   Two small additions: a tax-base line ("when a note says 'profit before tax higher by X', write PBT, not PAT"), and "do not add a period the document does not print" (BHEL R&D).
