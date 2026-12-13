# RUNBOOK: cycle 2026Q4, Infra + AI & DC, from wave 1 to the decision log

One plan, worked by many chat sessions **one at a time, in order**. Each session takes ONE step, does it, logs it, and stops.
Written 2026-12-12. The log of what each session found is `cycles/2026Q4/RUNBOOK_LOG.md`.

## How a session uses this file (read this first, every time)

1. Read `CLAUDE.md` (rules). Then read the **status table** below.
2. Pick the **first** row whose status is `todo` and whose "needs" rows are all `done`.
   - If a row is `in_progress`, another session may be on it, or one stopped mid-way: **ask the manager** before touching it.
   - If a row is `waiting for manager`, ask the manager the question written in that step, and do nothing else.
   - If a row is `blocked`, read its log entry and ask the manager whether to retry.
3. **Claim it:** set its status to `in_progress (<date time>)` in the table before doing anything else.
4. Read the log entries of the steps it needs (only those, not the whole log). Then read the step's section below.
5. **Before starting any subagents or a workflow:** tell the manager the agent count and models, and wait for "go".
6. Do the step. Check its "done when". Then:
   - add a log entry (template at the top of the log);
   - set the row to `done`, `blocked` or `waiting for manager`, with the date.
7. Stop. Tell the manager in a few lines what was done and what the next step is. Do not start the next step in the same session
   unless the manager says so (keeps each session's context small).

**The session is the master.** It reads files, runs code commands, checks results, writes the log. The heavy reading is done by
subagents on cheaper models, started by the master:
- **Haiku:** profiles, KPI extraction (`Agent` tool, `model: "haiku"`).
- **Sonnet:** cards, checks, fixes, sub-sector agents (the `rebal-review` workflow uses Sonnet by default, `card_model: "sonnet"`), helpers.
- **No Opus subagents.** Portfolio-brief agents use the session's own model (workflow rule).
Keep the master's context small: read summaries and counts, not whole cards or packs.

**If the spend limit stops a run:** the agents refused produce no files. Set the row to `blocked`, log the run id and the reset time,
and stop. A workflow can be resumed from cache (`resumeFromRunId`) **only in the session that started it**; a new session re-runs
the step, and the `reuse_cards` / `skip_checks` options (step R1) keep finished cards from being redone.

## Status table

| Step | Title | Needs | Gate | Status | Updated |
|---|---|---|---|---|---|
| R1 | Code: workflow reuse options, peer-range outliers, P3a, macro notes; rebuild workbooks | - | - | done | 2026-12-12 |
| R2 | Wave 1a: the 6 missing holding cards + their checks | R1 | - | done | 2026-12-12 |
| R3 | Wave 1b: checks on the 19 finished cards | R2 | - | done | 2026-12-12 |
| R4 | Wave 1c: 11 sub-sector agents (views, ranks, shortlists) | R3 | - | done | 2026-12-12 |
| R5 | G2 page: one line per holding; `assemble` | R4 | **G2 (S3)** | done | 2026-12-13 |
| R6 | Funnel + shortlist review | R5 | **shortlist** | done | 2026-12-13 |
| R7 | S4: upgrade the shortlisted names' profiles | R6 | **S4** | done | 2026-12-13 |
| R8 | Wave 2 data: pull, gapfill, quarterly, packs for the shortlist | R7 | - | done | 2026-12-13 |
| R9 | Wave 2 agents: candidate cards + checks + portfolio briefs | R8 | **G3 (S5)** | in_progress (2026-12-13) | 2026-12-13 |
| R10 | `/rebal-log` per portfolio; Drive copy on OK | R9 | - | todo | |

Backlog (not in the sequence; do only when the manager asks): L1 SIEMENS year-end header in the KPI form (`FY_END_HINT` in
`lib/rebal/kpi.py`, Siemens FY ends 30-Sep); L2 shared KPI ids that are too broad (e.g. `order_inflow_book` in `config/sectors/*.yaml`);
L3 update `docs/system_map.html` and republish artifact `efeadc1a-6b6d-45d7-b455-ef3844c812b2` (may belong to the previous owner: check first);
L4 port Realty (on the manager's go) and Metal (after S6: rules M1-M7, D2; copper to be added as its own note); L5 re-run the 19
early cards so they read the valuation as approved (optional, about 19 Sonnet agents + checks).

---

## R1. Code changes before the rest of wave 1 (no agents)

**Why:** the sub-sector agents (R4) read the workbooks and packs, so the peer ranges must be final first. And a new session cannot
resume the old workflow run, so the workflow needs a way to skip cards that are already written.

**Do:**
1. **Ask the manager one question first:** "Peer-range outliers: mark values outside 1.5 x IQR from the quartiles; show median,
   trimmed min-max, full min-max and the outlier tickers; nothing deleted; ranges with fewer than 5 peers are not trimmed,
   only labelled 'too few peers'; still context only, never a mark. OK?" If the manager changes it, use their version. Log the answer.
2. `lib/rebal/subsector.py` (the `subsector-workbook` command) and `lib/rebal/subsector_pack.py`:
   - apply the outlier rule above to every peer range;
   - **P3a (decided 2026-12-12):** every `holding_company: true` name is shown but kept out of every range (adds DLF and BHARTIARTL
     to GRASIM and NTPC). Check `holding_company` in each profile rather than a fixed list.
3. `.claude/workflows/rebal-review.js`, wave 1, two new optional args (keep the old behaviour when absent):
   - `reuse_cards: [tickers]`: for these, do not start a card agent; treat the card on disk as done (fail loudly if the file is missing).
   - `skip_checks: true`: start no checker/fix agents (for a run that only needs the sub-sector agents).
   Update the header comment that lists the args.
4. **P18 (accepted 2026-12-12):** in `config/subsector_notes/*/*.md`, on the macro-series / "where to find" lines only, change
   `(proposed)` to `(accepted by manager 2026-12-12)`. Leave every other `(proposed)` alone. Count the lines changed.
5. Rebuild: `python -I rebal.py subsector-workbook --cycle 2026Q4` (24 sub-sectors). Spot-check one wide range (ai_dc compute_it
   P/E on 5-year average EPS, 3x-574x before) and one with a holding company (realty developers without DLF).

**Done when:** the workbooks are rebuilt with outlier marks; DLF/BHARTIARTL/GRASIM/NTPC are outside the ranges; the workflow file
parses (`node --check` on a copy, or read it back) and has the two args; the macro lines are changed.

**Agents:** none.

## R2. Wave 1a: the 6 missing holding cards (+ their checks)

**State on 2026-12-12:** 19 of 25 holding cards are written (run `wf_6de1d33d-42c`, stopped by the spend limit). Missing:
BLUESTARCO, SIEMENS, KEI, TDPOWERSYS, SCHNEIDER, TECHNOE. (SCHNEIDER.md and TECHNOE.md on disk are older trial files; overwrite.)

**Do:**
1. Check `cycles/2026Q4/review/plan.json` exists (25 stocks, infra + ai_dc). Do not rebuild it unless it is missing
   (`python -I rebal.py review-plan --cycle 2026Q4 --portfolio infra,ai_dc`).
2. Tell the manager: "6 cards + 6 checks + up to 6 fix/recheck pairs = 12-24 Sonnet agents, no sub-sector agents." Wait for go.
3. Start the saved workflow (via the `/rebal-review` skill instructions):
   `Workflow({name: "rebal-review", args: {plan: <plan.json as a JSON object>, mode: "wave1", portfolios: ["infra","ai_dc"],
   tickers: ["BLUESTARCO","SIEMENS","KEI","TDPOWERSYS","SCHNEIDER","TECHNOE"], skip_subsector: true}})`.
   Note: SIEMENS, KEI, TECHNOE carry two lenses (infra + ai_dc); one card holds both.
4. When it returns: list per stock the call(s), the check verdict, and any issue still failing after the fix round.

**Done when:** 6 new card files (md + json) dated today and 6 check files in `cycles/2026Q4/checks/`.

**Agents:** 12-24 Sonnet.

## R3. Wave 1b: checks on the 19 finished cards

**Do:**
1. Tell the manager: "19 checks + up to 19 fix/recheck pairs = 19-57 Sonnet agents." Wait for go.
2. Workflow as in R2 with `tickers: <the 19>`, `reuse_cards: <the same 19>`, `skip_subsector: true`. The 19:
   ADANIPORTS, ANANTRAJ, APARINDS, BBOX, BHARTIARTL, CGPOWER, CUMMINSIND, ENRIN, GVT&D, INDIGRID, JSWINFRA, KRN, LT, NCC,
   NETWEB, NTPC, POLYCAB, POWERGRID, ULTRACEMCO. (Confirm against the card files' dates; a card older than 2026-12-11 is a
   trial file and belongs in R2 instead.)
3. Note: the 19 cards say "valuation method proposed (awaiting manager approval)". The valuation blocks were approved on
   2026-12-12 after they were written. **That line alone is not an issue for the checker**; tell the checker so in the run args
   if the brief makes it fail, or log it. Re-running those cards is backlog L5.

**Done when:** 19 check files dated today; a list of any card still failing after its fix round.

**Agents:** 19-57 Sonnet. If the spend limit is near, split into two runs (e.g. infra-only names, then ai_dc-only names).

## R4. Wave 1c: the 11 sub-sector agents

**Do:**
1. Tell the manager: "11 Sonnet sub-sector agents (infra: generation, networks, electrical_equipment, cables_wires, epc,
   ports_airports, cement; ai_dc: build_dc, power_for_dc, electrical_dc, inside_dc)." Wait for go.
   renewable_equipment and transport_build have no holdings and get no agent in wave 1.
2. Workflow with all 25 tickers in `reuse_cards`, `skip_checks: true`, no `skip_subsector`.
3. When it returns: per group, the ranking headline, the shortlist (`stage6/<p>/<group>_shortlist.json`), and the D-items
   (only sector-wide labels become D-items, S2 decision 6).

**Done when:** `cycles/2026Q4/stage6/<p>/<group>_view.md`, `_rank.md`, `_shortlist.json` exist for all 11 groups.

**Agents:** 11 Sonnet.

## R5. G2 page (gate S3)

**Do (no agents):**
1. `python -I rebal.py assemble --cycle 2026Q4 --portfolio infra` and `--portfolio ai_dc` (scorecards file).
2. Write `cycles/2026Q4/review/G2_summary.md`: one line per holding per portfolio: call | rule result if different
   ("rule: X") | one-line reason | dated trigger | banner (from `stage1/<p>/candidate_status.csv`) | check verdict.
   Read the card JSONs, not the md files. Keep it to one page.
3. Put the open items at the bottom: BHARTIARTL theme-fit tier basis; BBOX gross-margin grade and tier; CGPOWER ai_dc
   (HOLD-REVIEW, rule EXIT, S2 decision 4); P12 (TDPOWERSYS, KRN, BBOX banners: manager has no reason, leave open);
   any card still failing its check.
4. Set the row to `waiting for manager` and ask the manager to sign G2. Record the signature (and any changed calls) in the log
   and in `cycles/2026Q4/approvals.yaml` if that file has a G2 slot. Then `done`.

## R6. Funnel + shortlist review (gate)

**Do:**
1. `python -I rebal.py funnel --cycle 2026Q4 --portfolio infra` and `ai_dc` (writes `stage8/<p>/funnel.md`).
2. Merge the 11 `_shortlist.json` files into one table: ticker, portfolio, sub-sector, review group, `vs_weakest`, profile status.
   Shortlist rule (brief): max 3 per group, 2 per sub-sector; a funnel default is kept only if it ranks in the top half on fundamentals.
3. Flag shortlisted names whose profile is wrong or thin. Known: **ACC = Ambuja proxy** (manager 2026-12-12: same company;
   no rebuild; its card must say so); INDIACEM's concall is UltraTech's; WELENT's deck is an investor-day deck.
4. `waiting for manager`: the manager edits or approves the shortlist. Save the final list as
   `cycles/2026Q4/review/shortlist_final.json` (the `shortlist` arg shape for wave 2). Then `done`.

## R7. S4: upgrade the shortlisted names' profiles (gate)

**Do:**
1. For each shortlisted name with `status: draft_haiku` (or `draft_haiku_web`):
   - check it against rule 18 of `agents/stock_profile.md` (entity check, same-page footnotes, sum test, subsidiary lines,
     rule-15 sort) and fix the draft where it breaks one;
   - write its valuation section (`agents/valuation_section.md`; today it says `TO_BE_SET`).
   Use Sonnet subagents, about 3 names per agent. Tell the manager the count first.
2. `python -I lib/rebal/profile_check.py .` must pass. Build the review sheet for these names
   (`python -I lib/rebal/profile_review.py --cycle 2026Q4`).
3. `waiting for manager`: the manager approves each profile (S4). Mark the approved ones `approved` with date. Then `done`.

## R8. Wave 2 data (no agents)

For the final shortlist tickers: `python -I rebal.py pull --cycle 2026Q4 --tickers <list>`, then `gapfill`, `quarterly`,
`packs` with the same `--tickers`. KPI rows for the can-add names already exist in `data/kpi/kpi_values.csv`; check each
shortlisted ticker has rows, and run `kpi-fetch` only for any that do not. Then `card-pack --tickers <list>`.
If `pull` fails on its stage-0 check because the Drive `G:` share is missing, do not let it rewrite `status.yaml`'s `inputs`
block (it did on 2026-12-11): call `pull.pull('2026Q4', extra=<list>)` from Python directly, as was done then.

**Done when:** every shortlisted ticker has a card pack.

## R9. Wave 2 agents (gate G3 / S5)

**Do:**
1. Tell the manager: "<n> candidate cards + checks (+ fix rounds) in Sonnet, then 2 portfolio-brief agents on the session's model."
   Wait for go.
2. `Workflow({name: "rebal-review", args: {plan, mode: "wave2", portfolios: ["infra","ai_dc"], shortlist: <shortlist_final.json>}})`.
3. Check the report set in `infra_tracker/rebalance_2026Q4/report/` and `ai_dc_theme/rebalance_2026Q4/report/`:
   decisions, candidates, subsector_view, scorecards, data_qa (md) and rationale (csv). Every report opens with portfolio vs
   benchmark; override and HOLD-REVIEW banners shown on every report that names the stock; eligibility checks shown; no weights.
4. `waiting for manager`: G3. The manager decides each name and gives the **rebalance date**. Log both. Then `done`.

## R10. Decision log

Run `/rebal-log infra` and `/rebal-log ai_dc` with the manager's decisions and date (writes `decision_log.csv`,
`thesis_register.csv`). Copy the rationale CSVs to Drive **only after the manager agrees**. Do not commit unless asked.
