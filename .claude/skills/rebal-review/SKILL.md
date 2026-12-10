---
name: rebal-review
description: Run stages 6-9 of an India rebalance cycle in wm-rebalance (sub-sector views, stock cards with a checker, candidate shortlist and cards, decision-first reports) by starting the saved rebal-review workflow. Use when the user says "/rebal-review <portfolio>", "run the cards", "do the holdings review", or "trial the stock cards on 3 holdings".
---

# /rebal-review <portfolio[,portfolio]> [cycle] [trial: T1,T2,T3]

Prerequisites (check `cycles/<c>/status.yaml`): G1 signed, and `packs`, `returns`, `review-plan`, `funnel` done
(else run `/rebal-cycle` first). The action rules for the portfolio must be confirmed in `config/action_rules.yaml`;
if its status says DRAFT, tell the manager and ask whether to run on the draft (say which lines are draft).

The workflow spawns many agents (full Infra + AI & DC: ~25 cards, 13 groups x 2, checkers, briefs: about 70 agents).
Tell the manager the count before starting a full run; a trial (3 stocks) is about 10-15 agents.

## Wave 1: views, holding cards, checks, rank + shortlist
1. `python -I rebal.py review-plan --cycle <c> --portfolio <p,...>` (add `--tickers T1,T2,T3` for a trial).
2. Read `cycles/<c>/review/plan.json` and start the saved workflow:
   `Workflow({name: "rebal-review", args: {plan: <that JSON object>, mode: "wave1", portfolios: [...], tickers: [...] (trial only)}})`.
   Pass `plan` as a JSON object, not a string. Use `card_model: "inherit"` if the manager asks for the stronger model on cards.
3. When it returns: report calls per stock, checker results (any `failed_checks` still failing after one fix),
   and the shortlist per group. **Gate G2:** the manager reads the holding cards first
   (`python -I rebal.py assemble --cycle <c> --portfolio <p>` writes the scorecards file) and signs G2.

## Wave 2: candidates and reports
4. For the shortlisted tickers (union of `stage6/<p>/<g>_shortlist.json`, after any changes the manager made):
   `pull --tickers <list>`, `gapfill --tickers <list>`, `quarterly --tickers <list>`, `packs --tickers <list>`.
5. Start the workflow again: `args: {plan, mode: "wave2", portfolios: [...], shortlist: [{ticker, portfolio, subsector,
   review_group, vs_weakest}, ...]}`. It writes the candidate cards, checks them, then runs one portfolio agent per
   portfolio (`agents/portfolio_brief.md`), which writes the report set in `<folder>/rebalance_<c>/report/`.
6. Report: the decisions page path per portfolio, its D1..Dn list, and the overridden names (their banner). Then
   `/rebal-log` once the manager has decided and signed G3.

If a run stops halfway, re-run with `resumeFromRunId` (finished cards come back from cache) or with
`skip_views: true` when only the cards need redoing. Never edit a card yourself; re-run its agent.
