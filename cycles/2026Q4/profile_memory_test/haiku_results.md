# Haiku single-document profiles: scored against the full checks (2026-12-10)

**Test.** Haiku wrote six profiles (`haiku/<T>.yaml`), each from one document plus `memory_drafts.yaml`. Each one is scored against `check_<T>.md`, which used the deck, the concall and the screener page.
**Sources.** "p N" is the `--- page N ---` marker in `stocks/<T>/screener/Q2FY27/ppt_*.txt`. For BIRLACORPN, "p N" is the `"page": N` entry in the Axis broker JSON (`stocks/BIRLACORPN/broker/Q2FY27/Main_..._d205ef3c....json`).
**Fairness rule.** If a fact in the check is absent from Haiku's document (checked by grep), it is scored "not in source" (NIS), not as a Haiku miss.

## Score table

| Stock | 1. Biggest current fact | 2. Segments as reported | 3. Draft errors: corrected / left standing (+ new errors added) | 4. KPIs found / in source | 5. Template; valuation vs check | 6. Guidance | 7. Spot-check: values checked; wrong value; wrong page; invented |
|---|---|---|---|---|---|---|---|
| GRASIM | caught (write-off); partly (renewables, Pivot) | yes | 2 + 1 partly / 0 (**+2 wrong "changed"**) | 7 / 10 | agree; **partly** | in-PPT guides caught | 11; 0; 1; 0 (+1 misused number) |
| LT | caught (in-source part); Vyoma NIS | yes (new structure) | 5 / 0 (3 guide numbers NIS) | 7 / 8 | agree; agree | correct: none in PPT | 13; 0; 1; 0 |
| KRN | NIS (DC 36% is concall Q&A only) | yes (6 segments + tubes) | 2 / 0 | 5 / 5 | agree; agree | correct: none in PPT | 13; 0; 0; 0 |
| CEIGALL | caught | yes | 3 / 0 | 7 / 7 | **partly_fits** agree; mostly | correct: none in PPT | 16; 0; 0; 0 |
| ESDS | caught (USD 1.25 bn deal); "6x revenue" NIS | yes (IaaS / MS / SaaS) | 6 / 1 | 5 / 6 | agree; **partly** | correct: none in PPT | 11; 1 (period label); 0; 0 |
| BIRLACORPN | caught (27.5 by FY29, trade 82%, Rs 545 cr); "East small" NIS | yes (cement, jute) | 1 / 0 ("East" NIS) | 9 / 9 | agree; mostly | broker guides caught | 14; 1 (suspect table row) + 1 misattribution; 0; 0 |
| **Total** | 4 caught or mostly, 1 partly, 1 NIS | 6 / 6 | 19 corrected, 1 left, 2 new errors | **40 / 45** | 6 / 6 templates; 2 valuations partly | 0 false guides | **78; 2-3; 2; 0** |

## Per stock

**GRASIM.**
- *Write-off (767 vs 825).* Both figures are correct and both are in Haiku's profile ("Rs 767 Cr consolidated (Rs 825 Cr standalone)", haiku p10/37/38). The PPT shows Rs 767 cr in the consolidated P&L (p37) and Rs 825 cr in the standalone P&L (p38); the footnote on p10 gives both. The PPT does not say why they differ. The likely reason, our inference: standalone holds the JV at cost, while consolidated holds it at equity-accounted value, which is already reduced by Grasim's share of past losses. So the charge is smaller in consolidated. The check also has both figures (check_GRASIM Missed #1).
- *Renewables.* The 73.76% stake (p42), 2.2 GWp and Rs 250 cr revenue (p35) are caught, but only as a "confirmed" stake, not as a separate SOTP line. "~10 GW / Sprng" is not in the PPT (grep: no hits): NIS.
- *Pivot vs Chemicals.* Both revenues are listed (Rs 2,785 cr, p30; Rs 2,759 cr, p23), but Haiku never says that Pivot is now the larger one: partly.
- *Wrong corrections.*
  - Haiku marked "VSF = largest standalone segment" as changed, but the claim is right: CSF Rs 5,344 cr is 42% of standalone revenue of Rs 12,747 cr (p18, p38). Haiku compared CSF with consolidated cement.
  - It also marked "aim to be No. 2 in paints" as changed to "#3" (p28). #3 is today's rank; the aim is only in the concall.
- *Valuation errors.*
  - SOTP deducts Rs 45,756 cr as "holdco net debt". That is consolidated net debt excluding financial services (p12), so it includes UltraTech's debt. Standalone net debt is Rs 7,316 cr (p41).
  - Paints is valued "at invested capital" using one year's capex of Rs 411 cr (p39).
- *Wrong page.* Caustic ECU is cited at p21; it is on p22.
- *KPIs missed (all in the PPT).* Caustic volume (p22), the international CSF price trend (p16) and standalone net debt (p41).

**LT.**
- Haiku used the new segments: I&U 31.9% (p31), EC, EG, M&P, TPS, FS, Realty. It caught international at 54% (p8) and the Nabha and Hyderabad Metro changes (p12). All five in-source draft errors were corrected.
- *Item 6.* The 10-12% guide does not appear in the PPT. The "7.8%" figures are historical PP&M EBITDA margins: FY25 and FY26 on p36, and the "Corresponding EBITDA Margin" on p23. They are not a guide. The guidance is only in the concall (check_LT KPIs: tx [96], [99], [100]), so Haiku's "none in document" is correct.
- Vyoma.AI and Together AI are not in the PPT (grep: no hits): NIS.
- *Wrong page.* The H1 segment EBITDA figures (Rs 7,315 / 5,694 / 2,690 cr) are cited at p31; they are on p32. Haiku used the slide number printed on the page, not the page marker.

**KRN.**
- *Multiples are not invented.* The PPT gives market cap Rs 7,904.11 cr at Rs 1,207.50 and 6,54,58,486 shares (p33). Recomputed:
  - 7,904 / (2 × 69.01) = 57x (p28);
  - 7,904 / 76.47 = 103x (p30-31);
  - (7,904 + 187.10 + 0.21 − 46.44) / 112.48 = 72x (p31-32).

  One flaw: market cap uses the post-QIP share count, but net debt is from the pre-QIP FY26 balance sheet. So EV is overstated. Haiku only notes that "Sep-26 BS not in document".
- Six segments, the Bus AC acquisition (p9) and CFO of −Rs 113.80 cr (p31) are all caught.
- DC revenue (Rs 116 cr, about 36%) and utilisation come only from the transcript (check_KRN KPIs: TR p4, p7): NIS. Haiku correctly says "no DC revenue figure" (p25).

**CEIGALL.**
- Haiku has the right picture: roads 55%, T&D 21%, renewables 16% (p35); order book Rs 22,681 cr (p20); HAM sales (p25); tariff of Rs 6,087 mn a year (p13); template changed to partly_fits.
- Tariff-based is 37% on p35. The check's 38% is computed.
- Haiku flagged two conflicts in the deck:
  - Rs 57,000 mn (p13) vs Rs 45,000 mn (p18, p24);
  - 5 vs 6 Frontier Highway packages (p22, p34).
- *Valuation gap.* P/E is on consolidated EPS. The check wants standalone EPC EPS (check_CEIGALL §4).

**ESDS.**
- Haiku caught the USD 1,250 mn contract and 8,208 B300 GPUs (p12), the SPOCHUB advance of Rs 11,766 mn (p11), the listing on 4-Sep-2026 (p8) and SWARAJ (p7).
- *Wrong period label.* Enterprise 50.1%, Government 26.5% and BFSI 23.4% are Q2 figures (p21), but Haiku labels them H1. The H1 figures are 46.4%, 26.0% and 27.6% (p20, p27).
- *Draft error left standing.* Haiku says "colocation in own DCs", but the PPT describes STPI-partnered sites (p7, p28).
- *Missed in source.* Customers fell from 2,216 to 1,709 QoQ (p21, p27).
- *Valuation.* EV/EBITDA is primary, with the contract only "flagged" (it compares EV with gross contract value). This is not the contracted-cash-flow valuation the check requires (check_ESDS §4). Customer advances are not netted from cash.
- *Stale date.* Haiku repeats "delivery Sep 2026" from a November deck (p12) without noting that the date had already passed.

**BIRLACORPN** (broker note only; no deck).
- *27.5 vs 27.6.* Haiku's 27.5 is faithful to broker p1 ("27.5 mtpa from 21.5 mtpa by 2028-29"). The same note's p2 gives 21.4 Mt installed + 6.2 Mt = 27.6, which matches the check's concall figure. So the broker rounds inconsistently. Haiku reported all three numbers without reconciling them.
- Haiku caught trade 82%, premium 64%, blended 86% (p2), Rs 545 cr incentives and net debt of Rs 2,432 cr (p3).
- It correctly used volume 4.54 Mt (p2, p4) and ignored the broker's own "5.54" typo (p1).
- *Suspect number.* "Net debt/EBITDA 3.5x FY27E (p7)": the p7 table is shifted by one row, and that row repeats Interest Coverage (3.9 / 3.5 / 2.9). Net debt of Rs 2,432 cr against EBITDA of about Rs 1,400 cr is about 1.7x.
- *Misattribution.* Haiku writes "Bikram … 13% of fuel mix". p2 says captive coal overall was 13%.
- "Rs 4,800 cr capex" and "East very small" are not in the note (p3: annual capex "not itemised"): NIS.

## Verdict

- **Accuracy is good.**
  - 78 cited values were checked against the source page: 0 invented, 2-3 wrong values or labels, 2 wrong pages.
  - KPI coverage was 40 of 45 in-source KPIs.
  - Every template_fit matches the check, including CEIGALL partly_fits.
  - No memory number was wrongly confirmed, and 19 of 20 in-source draft errors were fixed.
- **The single document is the binding limit, not Haiku.** The biggest current fact was wholly or partly outside the one document for KRN (DC share), LT (Vyoma, guidance), ESDS (billing scale) and GRASIM (~10 GW). Each of these came from the concall (check files, Missed tables).
- **~83 non-held names: yes, as first drafts.** Use Haiku on the deck plus the concall (two documents), not one. Mark valuation_basis as "draft". Re-fetch guidance from the concall every quarter.
- **25 holdings: yes for the facts section, with manager approval. No for the valuation section without review.** Valuation reasoning is where Haiku went wrong: GRASIM net debt, GRASIM paints capital, ESDS contract, KRN EV basis. A stronger model or the manager must sign off the valuation lines before the profile is used in a rebalance.

## Failure types to guard against

1. **A wrong "changed" verdict on a correct memory claim**, caused by comparing on the wrong base (consolidated vs standalone; current rank vs stated aim). Rule: when Haiku marks a claim "changed", it must quote the exact sentence or figure that contradicts it.
2. **Wrong aggregate in valuation.** Consolidated net debt was used as holdco net debt, and one year's capex as invested capital. Rule: every SOTP deduction must name its perimeter (standalone or consolidated) and its page.
3. **Wrong period label** on tables that show both quarter and H1 figures (ESDS p21 vs p27). Rule: carry Q or H1 into each KPI value.
4. **Page convention drift**: the printed slide number used instead of the `--- page N ---` marker (LT p31/p32). Rule: cite the marker only, and check by grepping the page.
5. **Mis-parsed broker tables**: rows shifted by one (BIRLACORPN p7). Rule: when a ratio row is identical to its neighbour, mark it "suspect" and recompute from the P&L and balance sheet.
6. **Multiples on mixed bases** (KRN): a post-QIP market cap with pre-QIP net debt. Rule: say which share count and which balance-sheet date are used.
7. **Inconsistent source numbers passed on without comment** (BIRLACORPN 21.5→27.5 vs 21.4+6.2). Rule: when two figures in one document do not add up, flag the conflict, as Haiku did well for CEIGALL (p13 vs p18).
8. **A finding listed but not acted on.** Renewables at 73.76% and Pivot > Chemicals were both in the profile but never became separate SOTP lines. Rule: any subsidiary or segment above ~5% of revenue, or with its own capex plan, gets its own valuation line.
9. **"Not in document" read as "does not exist"** (LT and KRN guidance). Rule: an NIS guidance item triggers a concall fetch; it never becomes a "no guidance" fact in the profile.
