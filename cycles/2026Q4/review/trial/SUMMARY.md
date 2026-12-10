# Trial of the new judging order: summary for stop point S2

Cycle 2026Q4 · 10-Dec-2026 · 13 Sonnet agents: 6 stock cards, 6 checks, 1 sub-sector agent (cement).
Stocks: POWERGRID, CGPOWER, ULTRACEMCO, INDIGRID, NETWEB, ANANTRAJ. Inputs were the new card packs (profile + `kpi_values.csv` rows + valuation block) and the cement sub-sector pack.
Outputs: `cycles/2026Q4/cards/`, `cycles/2026Q4/checks/`, and `cycles/2026Q4/stage6/infra/cement_view.md`, `cement_rank.md`, `cement_shortlist.json`.

**Verdict: tune, then go.** The numbers are sound: about 240 were checked and none was wrong or invented. All six checks failed, on three repeating faults. Two of the faults are cheap fixes; one needs a small build (below).

## 1. What worked
- **No extraction on the cards.** Every card marked from the pack's KPI rows. The checker found no number that was wrong or invented (POWERGRID 48 checked, ULTRACEMCO 46, NETWEB about 46, CGPOWER 40, INDIGRID 34, ANANTRAJ 26).
- **Valuation was shown as "proposed"** on all six, and every section-C number matched the computed metrics.
- **Banners and hard checks:** NETWEB printed its HOLD-REVIEW banner (liquidity 88.14 vs a cut-off of 90) and wrote the dedicated-review section.
- **Triggers came from `break_signals`,** each with a KPI id and a shared flag.
- **The checker earns its cost.** It caught two calls that needed changing (section 5), a broker misquote (CGPOWER: the card claimed both brokers said the guide was revised "lower"), and a comparison on two different bases (NETWEB net cash, deck Sep-26 against the DB's Mar-26 figure).
- **The cement sub-sector agent:**
  - It labelled UltraTech's marks. Net debt is **sector-wide**: every peer with a March figure rose (+11% to +60%). EBITDA per tonne is **mixed**: UltraTech is up Rs 60/t while four peers fell 15-30%.
  - Its cycle call: volumes up, margins down (peer median EBITDA margin 13.8% vs 16.6% a year ago).
  - It dropped GRASIM from the shortlist, because its cement figures are UltraTech's, and it kept STARCEMENT's override banner on every line.

## 2. What broke, by how often
| Fault | Cards | Example | Fix |
|---|---|---|---|
| **No comparator.** Year-ago or prior-quarter values that are printed in the deck or broker report were treated as "not in the pack", so marks became A or n/d | 6 of 6 | POWERGRID net worth (year-ago on deck p.19); ANANTRAJ ROCE FY25 8.8% (deck p.7); NETWEB ROCE and ROE (deck p.12); CGPOWER segment figures (broker p.4) | **Build:** the KPI fetch also extracts the year-ago and prior-quarter value for each line (two more columns on the form). About the same agent cost as today's fetch. |
| **Peer comparison on the card,** usually P/E against the industry-group median, which the brief forbids | 6 of 6 (flags) | "P/E vs GICS median 26.01x" (CGPOWER) | **Brief and pack:** take the GICS median out of the card pack, and state in the brief that peers belong to the sub-sector agent only. |
| **Undated triggers** ("Q3 FY27 results, date not in pack") | 4 of 6 | POWERGRID, ULTRACEMCO, ANANTRAJ | **Brief:** use the expected results month (e.g. "by 15-Feb-2027"), or the next earnings date from the calendar. |
| The pack lacks the liquidity and pledge cut-offs | 1 | ANANTRAJ | **Pack:** add the thresholds from `config/review_triggers.yaml`. |
| Analyst wording quoted as management's | 1 | INDIGRID risk-free rate "6.8-7.2%" | **Brief:** one line on speaker attribution. |
| A settled conflict shown as still open | 1 | ANANTRAJ H1 revenue (you settled it at 1,293 on 10-Dec) | **Pack:** carry the profile's resolution, not the raw conflict. |
| Shortlist kept the funnel default against the agent's own ranking | 1 | cement: NUVOCO kept at fundamentals rank 6, with EBITDA/t not disclosed | **Brief:** the default may be kept only if it ranks in the top half on fundamentals. |

**Checker results.** All six failed. The issues (check number): POWERGRID 5 (1,1,2,2,8); CGPOWER 4 (1,2,3,8); ULTRACEMCO 3 (2,3,8); NETWEB 3 (1,2,6); ANANTRAJ 3 (2,4,8); INDIGRID 2 (1,2). Valuation flags: 2-5 per card, none a failure. **There were no checker false alarms** that I could find.

## 3. Token cost
| Stock | Card | Check | Total |
|---|---|---|---|
| POWERGRID | 101k | 117k | 218k |
| CGPOWER (two lenses) | 117k | 131k | 248k |
| ULTRACEMCO | 116k | 103k | 219k |
| INDIGRID | 98k | 96k | 194k |
| NETWEB | 111k | 101k | 212k |
| ANANTRAJ | 96k | 113k | 209k |
| **Mean** | **106k** | **110k** | **217k** |

The cement sub-sector agent used 94k. The trial in total used about 1.39M Sonnet tokens.

**Estimate for the full wave 1** (Infra + AI & DC: 25 holding cards and about 13 sub-sector agents): **about 4.0M** with checks only on flagged cards (about 10), or **about 5.5M** with every card checked. Trimming the card pack (it keeps the old deck and concall sections, about 9-20k tokens) could save roughly 10-15%.

## 4. Mechanical rule check (`config/action_rules.yaml`)
| Stock | Card call | Rule result | Agrees? |
|---|---|---|---|
| POWERGRID | infra HOLD | HOLD | yes |
| INDIGRID | infra HOLD | HOLD | yes |
| ANANTRAJ | ai_dc HOLD | HOLD | yes |
| NETWEB | ai_dc HOLD-REVIEW | HOLD-REVIEW (liquidity) | yes |
| ULTRACEMCO | infra HOLD | **HOLD-REVIEW**: EBITDA/t Rs 974 missed the company's own guide (Q1 above Rs 1,200 less Rs 130-140 implies at least Rs 1,060), which is an R on a core KPI | **no.** The card marked it A. Caught by the checker. |
| CGPOWER | infra HOLD; ai_dc HOLD-REVIEW | infra HOLD; ai_dc **EXIT** (tier low; the only dated DC order is Jan-26, outside the Q1-Q2 FY27 window) | **no.** The card departed with a one-line reason resting on a single broker figure (YES Securities p.1), and its title line doesn't say "rule: EXIT". |

## 5. Decisions for you
1. **Go or tune.** My recommendation is to make the four cheap fixes (pack: drop the GICS median, add the cut-offs, carry settled conflicts; brief: dated triggers and the shortlist rule), build the comparator columns into the KPI fetch, re-run these six cards, and then run wave 1.
2. **ULTRACEMCO:** accept the checker's reading (EBITDA/t R, so HOLD-REVIEW) for the real run?
3. **CGPOWER ai_dc:** the rule says EXIT. Do you want the DC-order window read strictly (two quarters), or shall the card keep HOLD-REVIEW with "rule: EXIT" printed on the title line for you to decide at G2?
4. **Checker scope in the real run:** every card (about +1.5M tokens), or flagged cards only? The trial found a wrong call on a card that would *not* have been flagged (ULTRACEMCO was HOLD). That argues for checking every card.
5. **Macro rows:** the workbook's macro indicators are empty. Fill them by a small web step with URL and date (web facts never become KPI values), or leave them "not available" this quarter?
6. **D-items from "mixed" or "cannot label":** list them for you, or only the sector-wide ones?

No weights are suggested anywhere in the trial outputs.
