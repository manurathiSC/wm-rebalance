# RUNBOOK LOG: cycle 2026Q4

Append-only. One entry per session, newest at the bottom. Read only the entries of the steps your step needs.

Template:
```
## <step id> | <date time> | <done / blocked / waiting for manager>
- Did: <what ran; agent count and models; run id if a workflow>
- Found: <results the next step must know>
- Open: <issues left, questions for the manager>
- Files: <main files written>
```

---

## R0 (state before the runbook) | 2026-12-12 | done
- **Committed and pushed:** `1183f31` on `main`:
  - the holding profiles (approved);
  - valuation metrics;
  - sub-sector notes;
  - can-add profiles (`draft_haiku`);
  - KPI fetch;
  - the 24 sub-sector workbooks;
  - the S2 trial.
- **Not committed since `1183f31`:**
  - year-end comparators;
  - brief changes after the trial;
  - `review/trial/decisions_S2.md`;
  - 19 new cards;
  - S1 decisions;
  - the valuation flip;
  - rule 18;
  - `.claude/settings.json`;
  - this runbook.
- **Manager decisions on file:**
  - S2: `cycles/2026Q4/review/trial/decisions_S2.md`. Go; the checker runs on every card; ULTRACEMCO HOLD-REVIEW; CGPOWER ai_dc HOLD-REVIEW with "rule: EXIT" on its title line; macro rows "not available" with no web fetch; D-items only for sector-wide labels.
  - S1: `cycles/2026Q4/profiles/s1_decisions_2026-12-12.md`. P1-P27 are settled except P12, which is left open (the manager has no reason for the TDPOWERSYS, KRN and BBOX banners). P3 = (a); P17 = yes; P18 = all accepted; P25 = keep P/E primary with outlier marking on the ranges.
  - The 49 holding valuation blocks are `approved` (2026-12-12, manager via S1 sheet).
  - ACC is treated as an Ambuja proxy.
  - Profile-brief rule 18 was added (manager OK at S4).
- **Wave 1 so far:** run `wf_6de1d33d-42c`.
  - Two attempts, both stopped by the manager's 5-hour spend limit.
  - 19 holding cards were written on 2026-12-11. These are ADANIPORTS, ANANTRAJ, APARINDS, BBOX, BHARTIARTL, CGPOWER, CUMMINSIND, ENRIN, GVT&D, INDIGRID, JSWINFRA, KRN, LT, NCC, NETWEB, NTPC, POLYCAB, POWERGRID, ULTRACEMCO.
  - No checks and no sub-sector agents ran.
  - About 4.7M Sonnet tokens were spent over 55 agent starts.
  - That run can only be resumed from cache in the session that started it, so use R2-R4 instead.
- **Calls seen so far:**

  | Stock | Portfolio | Call |
  |---|---|---|
  | ADANIPORTS | infra | HOLD |
  | APARINDS | infra | HOLD-REVIEW (core KPI: sales volume down YoY two quarters running) |
  | ENRIN | infra | HOLD |
  | CGPOWER | infra | HOLD |
  | CGPOWER | ai_dc | HOLD-REVIEW (rule: EXIT) |
  | ANANTRAJ | ai_dc | HOLD |
  | BBOX | ai_dc | HOLD |
  | BHARTIARTL | ai_dc | HOLD |
  | CUMMINSIND | ai_dc | HOLD-REVIEW (EBITDA margin R) |

- **Flags from those cards for G2:**
  - BBOX:
    - the gross-margin grade A is a judgement call;
    - the theme-fit tier "high" is at the 20% edge.
  - BHARTIARTL: the tier "medium" is proposed. If Nxtra is under 5% of revenue, the rule reads EXIT, so the call becomes HOLD-REVIEW.
  - CGPOWER: the DC quote page was fixed, but not re-checked.
  - ANANTRAJ: the demerger into Ashok Cloud needs a tier re-test later.
  - ADANIPORTS: Q2 deck not posted; net debt DB vs broker unresolved.
- **Cost guide from the trial:**
  - about 217k tokens per stock for card + check;
  - the round-2 trial used about 1.31M tokens for 6 stocks.
- **Environment:**
  - Windows with Git Bash.
  - Use `sys.stdout.reconfigure(encoding="utf-8")` in Python prints.
  - The Drive `G:` share is absent on this machine.
  - DB creds are in the repo `.env` and AWS creds in `~/.aws`. These are short-lived, and the manager refreshes them. Never open or print either.

## R1 | 2026-12-12 | done
- Did: code only, no agents.
  - **Outlier rule, manager answer (2026-12-12): "OK as written".** Values more than 1.5 x IQR beyond the quartiles (inclusive
    quartiles) are marked; median, trimmed min-max, full min-max and the outlier tickers are shown; nothing is deleted; under 5 peers
    the range is not trimmed and is labelled "too few peers"; context only, never a mark.
  - `lib/rebal/subsector.py`: `_outliers()` + constants `OUTLIER_K`, `OUTLIER_MIN_N`; `valuation.csv` gets an `outlier` column and the
    summary rows `median`, `min`, `max`, `trimmed_min`, `trimmed_max`, `outliers`. P3a: the fixed `HOLDING_EXTRA = {"GRASIM"}` is
    removed; holding companies now come only from `holding_company: true` in the profiles (GRASIM's profile already has it).
  - `lib/rebal/subsector_pack.py`: valuation matrix marks `OUTLIER` per cell, prints the six summary rows and names the holding
    companies kept out of every range.
  - `.claude/workflows/rebal-review.js` (wave 1): new optional args `reuse_cards`, `skip_checks`, plus `check_note` (text added to
    every checker prompt; R3 can use it for the "valuation method proposed" line). Header comment updated. A `reuse_cards` ticker not
    among the run's stocks throws; the checker prompt now returns fail "CARD MISSING" if a card file is absent.
    **Workflow scripts have no file access**, so the existence check of reused cards is done by the caller:
    `.claude/skills/rebal-review/SKILL.md` step 2 now has the one-line `python -I` check to run before passing `reuse_cards`.
  - P18: 11 macro lines changed `(proposed)` -> `(accepted by manager 2026-12-12)`, all in section "8. Macro to watch":
    ai_dc/connectivity (1), metal x 6 section headers (aluminium, integrated_steel, mining_iron_ore_manganese, multi_metal_steel,
    pipes_tubes, stainless_steel), realty/office_reits (1), residential_developers (1), retail_malls (2). No note has a
    "where to find" line. Other `(proposed)` tags untouched (e.g. infra/roads "Phase read", ai_dc/electrical_infra status line).
  - Rebuilt: `python -I rebal.py subsector-workbook --cycle 2026Q4` -> 24 sub-sectors (infra + ai_dc).
- Found:
  - 247 ranges with values: 126 "too few peers", 75 with at least one outlier (e.g. ai_dc/electrical_infra pe_ltm: SCHNEIDER,
    SHILCTECH; infra/cement mcap, pb, net debt: ULTRACEMCO).
  - **Spot check ai_dc/compute_it P/E on 5-year average EPS: NOT trimmed.** n=5 (BBOX 88.45, E2E 574.12, ESDS 3.43, LTTS 39.37,
    NETWEB 254.03); Q1 39.37, Q3 254.03, upper fence 576.02, so E2E's 574x sits just inside. The approved rule works as written; with
    5 peers the IQR is too wide to catch it. Range stays 3.4x-574x (median 88.45). For the manager, no change made.
  - Holding companies: 33 member rows (BHARTIARTL in ai_dc/connectivity, GRASIM in infra/cement, NTPC in infra/power_generation),
    all `in_range = no`, shown as "valued in parts". DLF is in no infra / ai_dc sub-sector; the realty workbooks are not built by this
    command (PORTFOLIOS = infra, ai_dc), so "realty developers without DLF" could not be spot-checked; it applies when Realty is
    ported (backlog L4). Other `holding_company: true` names also kept out where they appear (CAPINVIT, CUBEINVIT, GMRAIRPORT, IRB, PGINVIT).
  - `node` is not installed on this machine: the workflow file was checked by reading the edited parts back, not by `node --check`.
    The first real run (R2) is the parse test.
  - Test build: `subsector-pack --portfolio infra --group cement` rendered the new matrix correctly (rebuilt again by R4's agents).
- Open:
  - Manager: is the untrimmed compute_it P/E range (E2E 574x inside the fence at n=5) acceptable, or wants a tighter rule? (No action unless asked.)
  - `cycles/2026Q4/profiles/s1_decisions_2026-12-12.md` row P18 still reads "pending" (the R0 entry says all accepted); not edited.
- Files: lib/rebal/subsector.py, lib/rebal/subsector_pack.py, .claude/workflows/rebal-review.js, .claude/skills/rebal-review/SKILL.md,
  config/subsector_notes/{ai_dc,metal,realty}/*.md (10 files), cycles/2026Q4/subsectors/** (rebuilt), cycles/2026Q4/review/packs/infra/cement.md.

## R2 | 2026-12-12 18:10 | done
- Did: workflow `rebal-review` wave 1, run `wf_d98a3a90-121`, tickers BLUESTARCO, SIEMENS, KEI, TDPOWERSYS, SCHNEIDER, TECHNOE,
  `skip_subsector: true`, `reuse_cards: ["BLUESTARCO"]`, `check_note` (the "valuation method proposed" line is not an issue).
  19 Sonnet agents (5 cards + 6 checks + fix/recheck rounds), 0 errors, about 1.94M tokens, about 10 min.
  - **Deviation, manager OK (2026-12-12):** BLUESTARCO already had a complete card (md + json, 2026-12-11 17:01, written by
    `wf_6de1d33d-42c` after the R0 list of 19 was made), so it was reused and only checked. 20 of 25 cards predate today, not 19.
  - Tried to rebuild the 5 packs first (`card-pack --tickers`) so the new cards would read the valuation as approved: **DB
    connection timed out**, nothing written (packs byte-identical). So all 6 cards print "valuation method proposed", like the
    other 19 (backlog L5 covers re-running them once packs are rebuilt with DB access).
  - The workflow file parsed and ran: the R1 `reuse_cards` / `check_note` args work.
- Found (calls; check verdict after the fix round):

  | Stock | Portfolio | Call | Check |
  |---|---|---|---|
  | BLUESTARCO | ai_dc | HOLD | pass |
  | KEI | infra | HOLD | pass |
  | KEI | ai_dc | HOLD-REVIEW (rule: EXIT; tier low, no dated DC order) | pass |
  | SCHNEIDER | ai_dc | HOLD-REVIEW (core KPI ebitda_margin R) | **fail** |
  | SIEMENS | infra | HOLD-REVIEW (core KPI ebitda_margin R; = rule) | pass |
  | SIEMENS | ai_dc | HOLD-REVIEW (same; tier medium proposed, DC 8-10% of SI orders, about 5% of group) | pass |
  | TDPOWERSYS | ai_dc | HOLD (tier medium on B-grade evidence only) | pass |
  | TECHNOE | infra | HOLD | pass |
  | TECHNOE | ai_dc | HOLD-REVIEW (rule: EXIT; tier low, no dated DC order) | pass |

  - **SCHNEIDER still failing (1 issue):** the EBITDA-margin row quotes "Margins are improving sequentially from Q1 FY27" as deck
    p.16; it is on deck p.17 (the pack's guidance row printed p.16). Plus one flag: forward P/E 117.6x / 65.8x not labelled
    "smart estimate". Not fixed by hand (rule: re-run the agent). Goes to the G2 open items (R5).
  - SCHNEIDER and TECHNOE: the card agents kept the md written on 2026-12-11 17:02 (same stopped run, not older trial files) after
    checking it, and wrote the missing json from it. Both md files carry today's time stamp.
  - BLUESTARCO.md was touched by the fix round (17:58 today); its json is still the 2026-12-11 one.
  - For G2: KEI ai_dc and TECHNOE ai_dc join CGPOWER ai_dc as HOLD-REVIEW with "rule: EXIT" (theme-fit tier is the question);
    SIEMENS and TDPOWERSYS ai_dc tiers are "medium, proposed" on thin evidence; SIEMENS price -7.0% vs the 16-Sep comment but
    -0.4%/-0.6% in the returns files (unexplained); SIEMENS concall/PPT came from screener.in text (no S3 copy);
    TECHNOE has no concall (SSL error) and no broker report; KEI: MOFS previous target conflicts (5,670 vs 6,630).
- Open:
  - Manager: re-run SCHNEIDER's fix agent for the page cite, or leave it as a known nit for G2?
  - DB access timed out from this machine at 17:5x; R8 (`pull`, `card-pack`) needs it.
- Files: cycles/2026Q4/cards/{BLUESTARCO,SIEMENS,KEI,TDPOWERSYS,SCHNEIDER,TECHNOE}.{md,json},
  cycles/2026Q4/checks/{same 6}.json. Old packs backed up (unchanged) in the session scratchpad only.
