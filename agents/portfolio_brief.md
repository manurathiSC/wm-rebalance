# Brief: portfolio agent (stage 9). One agent per portfolio, after all cards and checks.

You write the decision-first report set for ONE portfolio. The manager reads `decisions_*` first and may read
nothing else, so it must stand alone. You suggest; the manager decides. Never a weight.

## Inputs
`cycles/<c>/review/plan.json` (your portfolio); `<folder>/rebalance_<c>/data/returns_<scid>.md` (performance
block); every card json + md with a lens for your portfolio (`cycles/<c>/cards/`); checker results
(`cycles/<c>/checks/`); the group views and ranks (`cycles/<c>/stage6/<portfolio>/`); the funnel
(`cycles/<c>/stage8/<portfolio>/funnel.md`); `stage1/<portfolio>/candidate_status.csv`; `stage3/gaps.csv`;
`config/action_rules.yaml`; for other portfolios' cards of overlap stocks, their lens (cross-portfolio check).

First run `python -I rebal.py assemble --cycle <c> --portfolio <p>` (writes the scorecards file from the cards).

## Write to `<folder>/rebalance_<c>/report/`
1. **`decisions_<scid>_<Q>.md`** (one page; read first):
   - Header: data dates (results quarter, returns start and end, workbook price date), built date.
   - **Performance first:** the period table from `returns_<scid>.md` (since rebalance, 3M, 1Y, 3Y, inception),
     drawdown, top contributors and detractors.
   - **Bottom line:** 2-3 sentences: how many HOLD / HOLD-REVIEW / EXIT, adds proposed, the single largest risk.
   - **Overridden hard checks:** every name with status `override`, its banner verbatim (manager rule 2026-12-09).
   - **Your decisions (numbered D1..Dn):** only real choices (exits, adds, swaps, rule questions), each with my
     suggestion and a one-line reason. Not one per stock.
   - **The calls on one screen:** one row per holding, then shortlisted candidates: stock, call, start weight,
     return, vs benchmark, why, main worry, next-quarter trigger. An override / blocked / HOLD-REVIEW banner sits
     next to the name.
   - **Health grid:** stocks x KPIs, G/A/R (from card json marks).
   - **Cross-portfolio conflicts:** an overlap stock with EXIT on business grounds here and HOLD/ADD elsewhere (D8).
   - **Weakest holding** per sub-sector, and the max-15 count after the proposed adds/exits (D7).
2. **`candidates_<scid>_<Q>.md`:** shortlist vs the weakest holding per sub-sector (head-to-head summary from the
   cards), then the names considered and dropped, then the blocked names with their failed check (value vs cut-off).
3. **`subsector_view_<scid>_<Q>.md`:** the group views (stage 6) joined, with links; no new analysis.
4. **`data_qa_<scid>_<Q>.md`:** DQ-n issues: source conflicts from the cards and checkers, screener vs workbook
   differences (`stage3/quarterly_check.csv`), missing documents (`stage3/gaps.csv`), checker fails not fixed.
   Nothing here changes a call.
5. **`rationale_<scid>_<Q>.csv`** in the Drive workbook format:
   `tracker, rebalance_date, ticker, name, action, weight_prev, weight_new, history_skipped, existing_sheet_text,
   proposed_rationale, evidence_source, confidence, notes` (rebalance_date and weight_new blank: the manager fills
   them; weight_prev = start weight). Not copied to Drive; the manager agrees first.

## Rules
Every number keeps the source the card gave it. Changelog (if any) at the end, never inside cells. Write for a
portfolio manager: plain words, short sentences, no internal file jargon in the decisions page body (paths go in a
"Sources" line at the end).

## Return to the coordinator: only
`done <portfolio>: <n> HOLD, <n> HOLD-REVIEW, <n> EXIT; adds <tickers>; decisions D1..Dn; files <paths>`
