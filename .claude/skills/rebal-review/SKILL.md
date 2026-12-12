---
name: rebal-review
description: Run stages 6-9 of an India rebalance cycle in wm-rebalance (stock cards with a checker, sub-sector agent per review group, candidate shortlist and cards, decision-first reports) by starting the saved rebal-review workflow. Use when the user says "/rebal-review <portfolio>", "run the cards", "do the holdings review", or "trial the stock cards on 3 holdings".
---

# /rebal-review <portfolio[,portfolio]> [cycle] [trial: T1,T2,T3]

Prerequisites (check `cycles/<c>/status.yaml`): G1 signed, and `packs`, `returns`, `review-plan`, `funnel` done
(else run `/rebal-cycle` first). The action rules for the portfolio must be confirmed in `config/action_rules.yaml`;
if its status says DRAFT, tell the manager and ask whether to run on the draft (say which lines are draft).

The workflow spawns many agents (full Infra + AI & DC: ~25 cards, checkers on the flagged cards, 13 sub-sector agents, briefs: about 50 agents).
Tell the manager the count before starting a full run; a trial (3 stocks) is about 10-15 agents.

## Wave 1: holding cards, checks, then one sub-sector agent per review group (no global barrier)
0. Before wave 1 the card packs and `kpi_values.csv` must exist: `rebal.py card-pack --tickers ...` (or `packs`) after `kpi-fetch`.
1. `python -I rebal.py review-plan --cycle <c> --portfolio <p,...>` (add `--tickers T1,T2,T3` for a trial).
2. Read `cycles/<c>/review/plan.json` and start the saved workflow:
   `Workflow({name: "rebal-review", args: {plan: <that JSON object>, mode: "wave1", portfolios: [...], tickers: [...] (trial only)}})`.
   Pass `plan` as a JSON object, not a string. Use `card_model: "inherit"` if the manager asks for the stronger model on cards.
   Optional args: `reuse_cards: [tickers]` (no card agent for these; the card on disk counts as done), `skip_checks: true`
   (no checker / fix agents), `check_note: "<text>"` (added to every checker prompt).
   **Before passing `reuse_cards`, check both files exist for every ticker** (the workflow cannot read files); stop and tell the
   manager if any is missing: `python -I -c "import sys,pathlib; m=[t for t in sys.argv[2:] for e in ('md','json') if not pathlib.Path(f'cycles/{sys.argv[1]}/cards/{t}.{e}').exists()]; print('MISSING', m) if m else print('ok')" <c> T1 T2 ...`
3. When it returns: report calls per stock, checker results (any `failed_checks` still failing after one fix),
   and the shortlist per group. **Gate G2:** the manager reads the holding cards first
   (`python -I rebal.py assemble --cycle <c> --portfolio <p>` writes the scorecards file) and signs G2.

## Wave 2: candidates and reports
4. For the shortlisted tickers (union of `stage6/<p>/<g>_shortlist.json`, after any changes the manager made):
   `pull --tickers <list>`, `gapfill --tickers <list>`, `quarterly --tickers <list>`, `packs --tickers <list>` (candidate profiles and `kpi-fetch` rows must exist first).
5. Start the workflow again: `args: {plan, mode: "wave2", portfolios: [...], shortlist: [{ticker, portfolio, subsector,
   review_group, vs_weakest}, ...]}`. It writes the candidate cards, checks them, then runs one portfolio agent per
   portfolio (`agents/portfolio_brief.md`), which writes the report set in `<folder>/rebalance_<c>/report/`.
6. Report: the decisions page path per portfolio, its D1..Dn list, and the overridden names (their banner). Then
   `/rebal-log` once the manager has decided and signed G3.

If a run stops halfway, re-run with `resumeFromRunId` (finished cards come back from cache) or with
`skip_subsector: true` when only the cards need redoing. Never edit a card yourself; re-run its agent.
