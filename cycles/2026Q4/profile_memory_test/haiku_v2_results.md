# Haiku v2 pilot profiles (deck + concall summaries + memory draft): scored against the full checks (2026-12-10)

**Method.** Each `haiku_v2/<T>.yaml` was scored against `check_<T>.md` and spot-checked against its cited page (deck `--- page N ---` marker, broker `"page": N`, transcript page). About 120 values were checked, with every flagged inconsistency checked first. "NIS" means the fact is not in Haiku's inputs (grep). v1 numbers come from `haiku_results.md` (one document only).
**Counting caveat.** v1 counted only in-source draft errors (19 corrected, 1 left, 2 wrong). Here every check verdict other than "confirmed" counts (including "partly"), so the "left" column is not like-for-like with v1.

## Score table

| Stock | 1. Biggest fact (v1 -> v2) | 2. Draft errors: caught / left (wrong "changed") | 3. KPIs found / check list (v1) | 4. Guidance | 5. Accuracy: checked; wrong values; wrong pages; invented; weak flags | 6. Compliance |
|---|---|---|---|---|---|---|
| GRASIM | partly -> **caught** (write-off 825/767/773; renewables 73.76%, Sprng ~10 GW) | 2 / 0 (0; v1 had 2) | 9 / 10 (7/10) | paints 50%, capex ~3,000, Pivot 12,000, VSF Rs 22/kg | 24; 0; 0; 0; 3 weak | valuation TO_BE_SET; 3 concall items cited to the wrong file |
| LT | caught -> **caught** (AI data centre / Vyoma, 10-12%, 7.8%) | 6 / 3 (1 dubious) | 8 / 8 (7/8) | **10-12% x2 and 7.8% all caught** (v1: NIS) | 20; 1 label; 0; 0; 1 mis-based gap | TO_BE_SET; sources complete |
| KRN | NIS -> **caught** (DC Rs 116 cr = 36.3%, H1 ~Rs 180 cr) | 1 / 2 | 7 / 7 (5/5) | revenue 1,200-1,250 as CEO assent, exports >200-250 | 18; 0; 1; 0; 0 | TO_BE_SET; DC ranked 3rd in leads |
| CEIGALL | caught -> **caught** | 2 / 1 | 9 / 9 (7/7) | >=15%, inflow Rs 6,000 cr, HAM Rs 250 / 540 cr | 22; 0; 0; 0; 1 | TO_BE_SET |
| ESDS | caught -> **caught** (USD 1.25 bn, Rs 288 cr a month) | 3 / 2 | 6 / 8 (5/6) | cluster timing, economics, India plan | 18; 1 period label; 1; 0; 0 | TO_BE_SET; stale Sep-26 date flagged (v1 missed) |
| BIRLACORPN | caught -> **caught** (trade 82%, Rs 545 cr, EBITDA/t, clinker) | 1 / 2 (East is NIS) | 9 / 9 (9/9) | volume ~20 mn t (broker) vs concall "declined": flagged | 20; 0; 0; 0; 0 | TO_BE_SET; broker multiples quoted in 2 flags |
| **Total** | 6/6 caught (v1: 4 + 1 partly + 1 NIS) | **15 caught / 9 left, 1 dubious "changed"** | **48 / 51** (40/45) | all decisive guides caught | **~122; 2; 2; 0; 4 weak** (v1: 78; 2-3; 2; 0) | see (a)-(c) |

## Notes per stock

**GRASIM.**
- *Pulp write-off (767 / 773 / 825).* Haiku's flag is real, and it corrects the v1 scoring.
  - Deck p10 and p37 note: "Rs 767 Cr consolidated".
  - Deck p37 table: "Exceptional Items (773)$", and its own footnote says 767.
  - The table arithmetic uses 773 (3,469 - 1,667 - 773 = 1,029, matching PAT).
  - The 825 on p10 and p38 is standalone. Haiku kept 825 and 767/773 apart correctly.
- Renewables, including Sprng and ~10 GW, are caught from Pos and Plan. Three citations name `Overall_Summary` for renewables and Pivot, but those facts are not in that file.
- The v1 wrong "changed" verdicts are gone. VSF "largest standalone segment" was left as `not_in_document`: CSF 5,344 / standalone 12,747 is computable, so this is a lenient miss, not an error.
- Real flags: segment sum gap of Rs 524 cr (arithmetic checked), cement Rs 974/t vs Rs 1,003/t implied (p9 vs p26).
- Weak flags: 1.58 GW vs 2.2 GWp (different perimeters), capex "about 3,000" vs 3,157, and the p10 standalone EBITDA chart "does not map" (it does: 460 + 1,326 = 1,786; 598 + 4,017 = 4,615).
- KPI missed: international CSF price (p16).

**LT.**
- Guidance now caught: 10-12% revenue, 10-12% order inflow, 7.8% PPM margin. The memory-draft numbers were all corrected or marked not comparable (core E&C 8.5% vs PPM 7.8%).
- Vyoma.AI / LTN Compute and the Chennai 10,000 B300 plan are in the leads and the segments. `Together AI` is not named (summarised as "an AI customer"). No invention.
- Segment EBITDA vs group flag: real, but mis-based.
  - Haiku compares 8,495 (segments before corporate) with 6,840 (group) = 1,655.
  - The like-for-like segment total is 9,151 with corporate (p31), so the gap is 2,311.
  - The deck does not reconcile the two EBITDA definitions.
- Slips:
  - "H1 PPM margin 7.0% in Q2" mixes the labels (7.0% is Q2).
  - "29-month execution" is cited to the deck but comes from the concall Pos.
- Draft verdicts:
  - Over-confirmed: IT (LTIMindtree ~68% / LTTS ~74%, stakes not in documents), Hi-tech (although "Others" CE&IPDD / Electronics are listed), and order inflow "10%" confirmed against a 10-12% guide.
  - "Energy projects: changed" is dubious (CarbonLite thermal power is still in Energy-Conventional).
  - Infra "40-50%": same_base marked yes, but the old definition included renewables, so it should be not_comparable.
- Pages are now right (p31, p33). v1's p31/p32 slip is gone.

**KRN.**
- DC Rs 116 cr (Q2) = 36.3% (d), Rs 18 cr a year ago, H1 ~Rs 180 cr: all correct (transcript p4, p15). The caught fact sits third in `company_leads_with`.
- Memory draft: DC "probably not disclosed" is changed, correctly. Exports 22.01% is changed, correctly.
- Left: the "subsidiary building a new plant" claim is `not_in_document`, but Haiku's own segments show it is built and ramping (check: outdated). "Daikin / Blue Star / Kirloskar" is confirmed with only Daikin named.
- Wrong page: export Rs 125.8 cr (+192%) is cited to transcript p2; it is on p3.
- Good: market-cap share count (post-QIP) vs FY26 net debt (pre-QIP) is flagged, which fixes v1's mixed-base multiples.

**CEIGALL.**
- Template `partly_fits` is correct. Tariff / DBFOT 38.2% (d) vs deck "37%" is flagged. Net debt 13,518 printed vs 17,303 - 3,518 = 13,785 is a real mismatch on p36.
- Rs 57,000 mn vs Rs 45,000 mn (p13 vs p18/24/34) is real; the GST difference is explained by the concall (Rs 4,500 cr in the book).
- "Five vs six Frontier packages" is real but reconcilable: 5,210 + 6,111 + 4,925 + 5,250 + 2,741 = 24,237 (= Rs 2,423 cr, five older packages) + 7,047 (Lada-Sarli, new) = 31,284 (p22). Haiku had all the numbers and did not reconcile.
- Order inflow Q2 vs H1 label conflict (p20 vs p34) is real and matches the check.
- Left: "airport runways / metro / bridges" is confirmed although it understates the T&D and renewables shift.
- EBITDA guide level 11-12.5% is NIS (concall Main only). Haiku says "level not stated", which is correct.

**ESDS.**
- Caught: Australia 8,208 B300 GPUs, USD 1,250 mn, Rs 288 cr a month, SPOCHUB advance, customer fall 2,216 to 1,709 (v1 missed this), stale "Sep 2026" delivery date.
- Real flags:
  - H1 service lines vs Q1 + Q2 (IaaS 1,372.8 vs 1,339.8; SaaS 497.7 vs 533.0; I checked the arithmetic).
  - GPU count 8,208 / 8,202 / 8,200.
  - Monthly PAT "Rs 50-52 cr" (Pos) vs "INR 50-60 million" (Plan).
  - Rs 288 cr x 12 = 3,456 vs "about 3,000" vs deck USD 250 mn a year = Rs 197 cr a month. The last one is a good catch.
  - 5-year vs 7-year term.
- **Slip repeated from v1:**
  - "Enterprise 50.1 / Government 26.5 / BFSI 23.4% of H1" is the Q2 mix (p21).
  - H1 is 46.4 / 26.0 / 27.6 (p20, p27).
  - Deck p27 itself prints the Q2 set under an "H1FY27" label.
  - Haiku took the label at face value and did not cross-check p20 or p21. It did catch the similar 80.9% duplicate.
- Wrong page: Mudra Yojana cited to p25 and p27; it is on p28.
- Left: IaaS "owns and operates data centres" (STPI-partner sites per p7 and p28). Enterprise as the largest segment is not noted in the draft check.
- KPI missed: cloud services vs colocation split (p11, label problem) and DSO 82 days (p22).

**BIRLACORPN.**
- The v1 errors are fixed. "Captive coal 13%" is now the fuel-mix share (p2). Net debt/EBITDA is recomputed (2.1x; the p7 row is a copy of interest coverage 3.9 / 3.5 / 2.9) instead of using 3.5x. Volume 5.54 is flagged as a typo.
- All 21.5 vs 21.4 vs 27.5 vs 27.6 and 6.2 vs 6.5 conflicts are flagged with pages.
- Real flags checked: PBT 782 (p5) vs 769 (p6); cost/t +4% vs +7.7% (d); EV/EBITDA 6.5x vs 6.4x.
- Left: "Central India main, then East" confirmed on "East realisations -3%" (the check says East is "very small"; that is NIS). "Expansion ~25 mtpa by FY27" is marked `not_comparable` instead of wrong: both are plans, so it should be `changed` (27.5 by 2028-29).
- Leak (minor): "Sial Ghogri" appears in a segment title; it is not in the broker or summaries, only in the memory draft.
- Broker EV/EBITDA and EV/tonne multiples are quoted inside flags ("not used"). Not Haiku's own, but a stricter rule is better.

## Pass / fail

- **(a) Biggest current fact: PASS 6/6.** KRN DC 36% / Rs 116 cr and GRASIM renewables (73.76%, ~10 GW) are both caught, plus LT guidance, ESDS contract, GRASIM write-off. Weakness: KRN DC ranked 3rd and the GRASIM renewables citation names the wrong concall file.
- **(b) 0 invented numbers: PASS.** No fact missing from the inputs. The one outside item is the "Sial Ghogri" name from the memory draft. Two wrong labels (LT 7.0%, ESDS Q2 mix as H1), two wrong pages, three wrong concall-file attributions. Of ~55 inconsistency flags, ~50 are real and 5 are weak or reconcilable.
- **(c) No valuation method or multiple: PASS (minor note).** `valuation: TO_BE_SET` in all six, and `valuation_inputs` are facts only (balance-sheet dates, share counts, perimeters). The broker multiples in the BIRLACORPN flags are the only borderline item.
- **Business type labels: PARTLY.** Five of six labels are not in the LEARN section 1 list (`component_manufacturer`, `platform_operator`, `commodity_converter`, `holdco_sotp`). Only `order_book_contractor` matches. The list gives KRN as type 5, ESDS as type 8, GRASIM as the holdco overlay. `config/business_types.yaml` does not exist.

## Token cost: what in the brief drives it

v2 profiles are 2.6x bigger than v1 (142 KB vs 54 KB; 96-134 lines vs 61-90). Output tokens drive most of the +50%. The extra calls come from:
1. Rule 2: grep the file for every cited figure. Each stock cites 60-100 facts.
2. Four concall files per stock (OverallSummary + Pos + Neg + Plan), plus the whole `memory_drafts.yaml` read each time and a first-page period check on each file.
3. `doc_date` is required for every source, but TTMetaData is not on the file list. Haiku writes "not checked" for 4-5 sources per stock.
4. Rule 7 (a line per business, with extra valuation_inputs) and `(d)` arithmetic on every share (GRASIM 14 segment lines, 8 derived shares).
5. Rules 3, 8 and 10 produce 12-19 flags per stock, about a third of them meta items (label_source, gap, open_item).

## Edits to `agents/stock_profile.md`

**Slips.**
- Rule 1: add "Before labelling a mix H1, check the Q2 page does not carry the same figures (ESDS p21 vs p27: a deck label can be wrong). If two pages disagree, flag it." Quote the page whose header names the period.
- Rule 5: add verdicts `partly` and `outdated`. A claim with any part not in the document is `partly`, never `confirmed` (LT stakes, KRN customers, BIRLACORPN "East"). If the claim is a plan and the document gives a different plan, it is `changed`, not `not_comparable`. A definition change (old vs new segment) is `not_comparable`.
- Rules 2 and 13: cite the file that holds the item (`Pos_`, `Plan_`, `OverallSummary_`) and quote 6-10 words. Cite transcript pages by marker. Do not use "Overall_Summary" as a generic label.
- Rule 3: compare like-for-like lines and name both (LT segments with corporate 9,151 vs group 6,840). Before flagging "five vs six" or "H1 vs quarters", try the subtraction (CEIGALL 31,284 - 7,047).
- Rule 14: do not quote any EV/EBITDA, P/E or EV/tonne figure, even a broker's, anywhere in the file. Only the target price with its date is allowed.
- Rule 13: put the biggest quantified current fact first. If a concall figure (a share, a deal, a guide) is larger than the deck headline, it leads (KRN DC was third).
- Segment names, brands and plants come only from the listed documents. A name found only in the memory draft goes to `memory_draft_check`.

**Cut tool calls.**
- Replace rule 2 with: record the page while reading, then run ONE batched grep per file for the cited numbers (a short script), or spot-check the 8 flagged and largest facts.
- The coordinator joins OverallSummary + Pos + Neg + Plan into one `concall_pack_<T>.txt` (one read, not four) and pastes only the stock's own memory-draft entry in the prompt.
- Drop `doc_date` for concall summaries, or put TTMetaData on the file list (293 bytes).
- Caps: flags 8 (real inconsistencies only; no meta flags), `company_leads_with` 8, `kpis` 12, `(d)` shares for the top 3 segments only. Do not write `since_document_check`, `web_facts` or "broker not read" lines when they are empty.

**Inputs.**
- Add the business-type list to the file list, as `learn/LEARN_valuation_by_business_type.md` section 1 (or inline the 8 types plus the holdco overlay in the brief). The brief says "use `config/business_types.yaml` if it exists": it does not. Require one label from the list; drafts carry labels not in the list (`component_manufacturer`, `platform_operator`, `commodity_converter`, `holdco_sotp`).

**Scope rule.**
- Add: "Grep, open or list ONLY the files in your task list. Never search other stocks' folders, `cycles/*`, `config/` or the repo. If you need something that is not listed, write it under `flags` as an open item." One v2 agent grepped other stocks' files; no fact from them appeared in its output.
