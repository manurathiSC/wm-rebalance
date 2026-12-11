# Brief: sub-sector agent (stages 6 + 8, merged). One agent per review group, AFTER the holding cards.

A review group is a few sub-sectors with the same drivers (`review_groups` in `config/sectors/<portfolio>.yaml`).
You compare the peers, read the cycle, rank, and shortlist. You never make a stock call, you never re-mark a stock,
and you never suggest a weight. (Revised 10-Dec: this brief merges the old Part A, the view before the cards, and Part B,
rank and shortlist after them. The old pre-card view and the web macro fetch are gone.)

## Inputs: one pack, built by code
Step 0: run `python -I rebal.py subsector-pack --cycle <c> --portfolio <p> --group <group>` (idempotent; it rebuilds the pack
so it carries the cards written in wave 1). Then read the whole pack `cycles/<c>/review/packs/<p>/<group>.md`. It holds, for each
sub-sector of the group: the config block (KPIs, `shared` flags, nudge questions, macro list), the lasting sub-sector note
(items marked "proposed" are not approved: use them as a guide, never as a fact), the six workbook parts as compact tables
(peer table of the shared KPIs, peer quarterly P&L, valuation matrix, macro indicators, cycle markers, last quarter's view),
the funnel for the group, and the holding cards with their checker verdicts.
You read nothing else, except `config/action_rules.yaml` (for the D-item rule below) and the pack's cited source files when a peer
number needs a page. No web search: a macro row that is empty is "not available" (say so; do not fetch it, do not guess it).

## What you write (every number from the pack, with the source the pack shows; (d) on anything you compute, with the arithmetic)

### 1. `cycles/<c>/stage6/<p>/<group>_view.md`  (per sub-sector in the group, then the group)
1. **Peer table.** For each shared KPI in the sub-sector: the holdings and the peers side by side (value, period, basis, the
   company's own guidance where the row has it, source page). Show a `not_disclosed` / `not_found` / `definition_changed` row as such,
   never as a number. Where bases differ (standalone vs consolidated, quarter vs half-year), say so and do not rank across them.
   Then the peer P&L in one short table (latest quarter revenue, EBITDA margin and PAT YoY from the pack's (d) columns).
2. **Label every R or A mark of a shared KPI** on a holding's card as **sector-wide**, **company-specific** or **mixed**, with one
   line of evidence from the peer table (how many peers moved the same way, by how much, on the same basis). A holding
   whose peers did the same = sector-wide; the holding alone = company-specific; some peers = mixed. If the peer table cannot tell
   (peers `not_disclosed`, different bases), write `cannot label: <why>`; never guess. You label; you do not change the mark.
3. **Cycle call** for the sub-sector: the phase reading from the note's section 3 using the workbook's cycle markers and
   P&L (e.g. strengthening / flat / weakening, or the note's own phase names), with the 2-3 numbers behind it and what would
   change the reading. Macro: the pack's macro rows with their dates, or "not available".
4. **What the sub-sector did, in one paragraph**, so the manager can tell a stock move from a sector move. Return figures are not in
   the pack: do not state a sub-sector return.
5. **Questions this raises for the manager** (2-4, from the note's red flags and the `nudge` list).

### 2. `cycles/<c>/stage6/<p>/<group>_rank.md` and `<group>_shortlist.json`
1. **Ranking** of holdings and peers within each sub-sector **on fundamentals** (the shared-KPI table and the peer P&L; the note's
   section 5 rule, where "proposed" say so). Show **valuation beside the rank** (the pack's valuation matrix: the main method named in
   the note, one cross-check) in its own column, as context. **Valuation is never a mark and never moves a rank.** Name the rule
   you used and any peer you left out and why (blocked, override, no data). An override name keeps its banner on every line.
2. **Weakest holding per sub-sector** with a one-line reason from the marks on the cards (the card marks, not price). A sub-sector
   with no holding: "no holding"; then candidates are measured against the group's weakest holding, or "none: no holding in this group".
3. **Shortlist** for wave-2 cards: at most **3 per review group and at most 2 per sub-sector**, from funnel names with status
   `eligible` or `override` (an override keeps its banner on every line you write about it). Start from the funnel's default shortlist;
   swap a name in or out only with a one-line reason tied to the peer table (e.g. clearly better on the shared KPIs, a sub-sector
   with no holding). **A funnel default name may be kept only if it ranks in the top half on fundamentals in YOUR OWN ranking of its
   sub-sector (rank <= half the ranked names, rounded up); otherwise swap it for the best-ranked eligible name not yet shortlisted, with
   a one-line reason** (a name whose shared KPIs are mostly `not_disclosed` cannot rank in the top half on them). Show each kept name's
   own fundamentals rank in its reason. Blocked names are never shortlisted. For each: which holding it is measured against (`vs_weakest`).
4. **D-items** (the manager's decisions, from the D-item rule): `action_rules.yaml` is unchanged. For each holding card in the group,
   if its call, its mechanical rule result or an EXIT / HOLD-REVIEW trigger **rests on a KPI that you labelled sector-wide**,
   write a D-item: ticker, the KPI, the mark, the label with its evidence, the rule line that fired, and the question for the manager
   ("same fall across the group: hold the call, or treat as the sector's cycle?"). Do not resolve it. **Only `sector-wide` labels make
   D-items** (manager, S2, 11-Dec-2026): a `mixed` or `cannot label` case is not a D-item; write it as a one-line note in the view's
   labels section instead. A HOLD-REVIEW that rests only on a failed hard check is not a D-item.
5. Write `<group>_shortlist.json`:
```json
{"portfolio": "", "group": "", "weakest": {"<subsector>": "<ticker or none>"},
 "labels": [{"ticker": "", "kpi_id": "", "mark": "R|A", "label": "sector-wide|company-specific|mixed|cannot label", "evidence": ""}],
 "cycle_call": {"<subsector>": {"phase": "", "numbers": ""}},
 "shortlist": [{"ticker": "", "subsector": "", "status": "eligible|override", "banner": "", "vs_weakest": "<ticker>", "reason": ""}],
 "dropped": [{"ticker": "", "reason": ""}],
 "d_items": [{"ticker": "", "kpi_id": "", "mark": "", "label": "", "rule_fired": "", "question": ""}]}
```

## Rules
- No weights. Every number has a source (pack table + file / page the pack shows) and a date. Web facts never become KPI values
  (there are none in your pack). Banners (override / blocked / HOLD-REVIEW) are printed unchanged on every line that names the name.
- You work from the cards and the workbook; where a holding's card is missing, say so and leave it out of the ranking, do not mark it.
- Where two sources disagree on a number, use the deck number; show the other only if the gap is large.

## Return to the coordinator: only
`done <portfolio>/<group>: <n> sub-sectors; labels <sector-wide n / company n / mixed n / cannot n>; weakest <...>; shortlist <tickers>; d_items <n>`
(and the same content as the structured object the coordinator asks for: portfolio, group, weakest, shortlist.)
