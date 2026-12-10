# Trial of the new judging order (map step 13, stop point S2)

Cycle 2026Q4, results quarter Q2FY27. Run with **plain subagents** (not the workflow). 13 agents, all `model: sonnet`:
6 cards, 6 checks, 1 cement sub-sector agent. Tell the manager "13 Sonnet agents" before starting. No Haiku, no Opus.

Built already (re-run only if a pack looks stale):
- card packs (profile + this stock's `kpi_values.csv` rows + valuation block + the old evidence sections):
  `python -I rebal.py card-pack --cycle 2026Q4 --tickers POWERGRID,CGPOWER,ULTRACEMCO,INDIGRID,NETWEB,ANANTRAJ`
- cement sub-sector pack (built now with the ULTRACEMCO card missing; **the agent rebuilds it as its step 0**):
  `python -I rebal.py subsector-pack --cycle 2026Q4 --portfolio infra --group cement`

## Order
1. **Step 1, cards:** 6 card agents in parallel. They need nothing from each other.
2. **Step 2, checks:** a check agent per card, started as its card finishes. In the trial, check **all six** (the real workflow only
   checks HOLD-REVIEW / EXIT / ADD / override / failed-check cards), so the checker's cost and hit rate are measured on every card.
   No fix round: if a check fails, record the issues in the summary and do not re-run the card.
3. **Step 3, cement sub-sector agent:** starts when the **ULTRACEMCO card and its check** are done (it needs only that one;
   it does not wait for the other five). Its input is the cement pack plus that card.

## Common prefix (put at the start of every prompt below)
```
Working directory: c:/Users/Sarthak Garg/wm-rebalance. Cycle 2026Q4, results quarter Q2FY27. Read your brief first and follow it
exactly; it defines your inputs, rules and output files. Every number needs a source and date. Never suggest a weight. The DB is
read-only; never print credentials. Run Python as `python -I`.
```

## Step 1: six card agents (brief `agents/stock_card.md`)
Prompt = prefix + the lines below. Each writes `cycles/2026Q4/cards/<T>.md` and `<T>.json`. Final message: the `done <T>: ...` line.

| Agent | Stock | Pack | Lenses, in this order |
|---|---|---|---|
| card:POWERGRID | POWERGRID | `cycles/2026Q4/stocks/POWERGRID/pack.md` | infra: held, sub-sector transmission, review group networks |
| card:CGPOWER | CGPOWER | `cycles/2026Q4/stocks/CGPOWER/pack.md` | infra: held, heavy_electrical, electrical_equipment \| ai_dc: held, electrical_infra, electrical_dc (two lenses: tests the shared section + 2 lenses) |
| card:ULTRACEMCO | ULTRACEMCO | `cycles/2026Q4/stocks/ULTRACEMCO/pack.md` | infra: held, cement, review group cement |
| card:INDIGRID | INDIGRID | `cycles/2026Q4/stocks/INDIGRID/pack.md` | infra: held, transmission, networks (an InvIT: tests trust-type KPIs, e.g. distribution per unit) |
| card:NETWEB | NETWEB | `cycles/2026Q4/stocks/NETWEB/pack.md` | ai_dc: held, compute_it, inside_dc (HOLD-REVIEW banner: fails liquidity; tests banner + dedicated review) |
| card:ANANTRAJ | ANANTRAJ | `cycles/2026Q4/stocks/ANANTRAJ/pack.md` | ai_dc: held, dc_platforms, build_dc (no Q2 concall; its profile was fixed after review) |

Prompt template (fill the stock, pack, lenses):
```
<prefix>
Brief: agents/stock_card.md.
Stock: <T>. Evidence pack: <pack path> (it holds the stock profile, the fetched KPI values and the valuation block; do not extract or fetch numbers).
Lenses, in this order: <lens text>.
Write cycles/2026Q4/cards/<T>.md and cycles/2026Q4/cards/<T>.json. Return the summary line from the brief.
```
Lens text format (as the workflow writes it): `infra: held, sub-sector transmission, review group networks`.
No sub-sector view exists and none is needed: the card does not read one.

## Step 2: six check agents (brief `agents/checker.md`)
One per card, started when the card finishes. Writes `cycles/2026Q4/checks/<T>.json`. Final message: `<pass|fail> <T>: <n> issues (...), <n> flags`.
```
<prefix>
Brief: agents/checker.md.
Card: cycles/2026Q4/cards/<T>.md and .json; pack cycles/2026Q4/stocks/<T>/pack.md. (The pack's section B holds the stock's kpi_values.csv rows.)
Write cycles/2026Q4/checks/<T>.json. Trial: check this card even if its call would not normally trigger a check. Return verdict, issue count and a one-line summary (valuation points are flags, never a fail).
```

## Step 3: the cement sub-sector agent (brief `agents/subsector_view.md`)
Start after `cards/ULTRACEMCO.md` and `checks/ULTRACEMCO.json` exist. Writes
`cycles/2026Q4/stage6/infra/cement_view.md`, `cement_rank.md`, `cement_shortlist.json`. Final message: the `done infra/cement: ...` line.
```
<prefix>
Brief: agents/subsector_view.md.
Portfolio infra (SCTR_0005), review group cement: sub-sectors cement; holdings ULTRACEMCO (its card is in cycles/2026Q4/cards/ and is done and checked; a holding with no card is left out of the ranking).
Step 0: run `python -I rebal.py subsector-pack --cycle 2026Q4 --portfolio infra --group cement` and read the pack cycles/2026Q4/review/packs/infra/cement.md (workbook + note + cards; read nothing else). Funnel: cycles/2026Q4/stage8/infra/funnel.csv.
Write cycles/2026Q4/stage6/infra/cement_view.md, cement_rank.md and cement_shortlist.json. Return the shortlist object.
```
Known limits of this step, so they are not counted as faults:
- Only one cement holding exists, so "weakest holding" and "compare holdings" are trivial; the peer table, labels, ranking, shortlist and D-item logic are what is tested.
- The funnel (`cycles/2026Q4/stage8/infra/funnel.csv`) exists; the pack carries the cement rows. Default shortlist is the funnel's top 2 per sub-sector; the agent confirms or swaps with a reason.
- Macro rows in the workbook are empty ("to fetch"); the agent must write "not available", not search the web.
- STARCEMENT is an override name: its banner must appear on every line that names it.

## Where outputs go
| What | Path |
|---|---|
| Cards | `cycles/2026Q4/cards/<T>.md`, `<T>.json` |
| Checks | `cycles/2026Q4/checks/<T>.json` |
| Cement view / rank / shortlist | `cycles/2026Q4/stage6/infra/cement_view.md`, `cement_rank.md`, `cement_shortlist.json` |
| Cement pack (rebuilt by the agent) | `cycles/2026Q4/review/packs/infra/cement.md` |
| One-page trial summary (you write it) | `cycles/2026Q4/review/trial/SUMMARY.md` |

Do not edit a card yourself; if one is wrong, note it in the summary.

## Token cost: how to measure
Record, for every agent, the token total the subagent report gives (and its tool-call count / duration if shown):
- per card: pack size + brief + files opened + output. The packs are about 9k (INDIGRID) to 20k (ULTRACEMCO) tokens before the agent opens anything
  (`rebal.py card-pack` prints them: ANANTRAJ ~16.2k, CGPOWER ~18.7k, INDIGRID ~9.1k, NETWEB ~16.2k, POWERGRID ~18.4k, ULTRACEMCO ~19.6k);
- per check, and the cement agent (pack ~8.8k tokens before the ULTRACEMCO card is added).
Then: token cost per card = card agent + its check; the mean and the largest. Scale to the real run: about 25 holding cards + checks
on flagged cards + 13 sub-sector agents (Infra and AI & DC).

## What the one-page trial summary for the manager (S2) contains
1. **Header:** date, 13 agents, models, packs used, files written.
2. **What worked** (a few lines each, with an example): the card marks against the company's own guidance from the pack rows (no extraction);
   every number traceable to a `kpi_values.csv` row or a cited source; valuation shown as "proposed"; banners (NETWEB HOLD-REVIEW) printed;
   triggers taken from `break_signals` with a KPI id and `shared` flag; the sub-sector agent's peer table, labels
   (sector-wide / company-specific / mixed), cycle call, ranking with valuation beside it, shortlist (max 3 per group, 2 per sub-sector), D-items.
3. **What broke:** per agent, any wrong number, missing row, a card that extracted a number itself or compared peers, a label with no evidence,
   a checker false alarm or miss, a pack that was too big or missing something, an instruction the agent could not follow. List each with the file and line.
   Include the checker results: pass / fail, issues by check number, flags (valuation).
4. **Token cost per card:** table of the six cards (card agent tokens, check agent tokens, total, pack tokens), the cement agent, the mean per card, and the
   estimate for the full run (about 25 cards + checks + 13 sub-sector agents).
5. **Mechanical-rule check:** did each card's call equal the rule result from `config/action_rules.yaml`? Any deviation reason.
6. **Decisions needed from the manager:** go / tune; things the trial showed that need a design choice (e.g. who fills the macro rows; whether the checker runs on every card).
   Never a weight.
