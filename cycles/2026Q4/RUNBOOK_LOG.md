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

## R3 | 2026-12-12 21:50 | done
- Did: workflow `rebal-review` wave 1, run `wf_59188450-53b`, the 19 tickers in `tickers` and `reuse_cards`, `skip_subsector: true`,
  `check_note` (the "valuation method proposed" line is not an issue). One run, manager go ("continue").
  - Pass 1 (about 18:09): 47 agents started, 33 done, **14 refused by the 5-hour spend limit** (12 rechecks + LT and ULTRACEMCO
    fix agents), about 4.0M Sonnet tokens. Every card got its check file.
  - Resumed in the same session after the reset (21:43, `resumeFromRunId`): 19 results came from cache; the resume re-ran call 20
    onwards (28 agents, not just the 14 refused), 0 errors, about 2.06M tokens. **R3 total about 6.1M Sonnet tokens.**
  - All 19 cards dated 2026-12-11 (none a trial file). The 6 old S2-trial check files (12-11 12:4x) were replaced.
  - Fix agents rewrote parts of these cards today: ADANIPORTS, ANANTRAJ, APARINDS, BBOX (md), CGPOWER, ENRIN, INDIGRID, JSWINFRA (md),
    LT, NCC (md), NTPC, POLYCAB, POWERGRID, ULTRACEMCO.
- Found (calls from the card JSONs after the fix round; check verdict):

  | Stock | Portfolio | Call | Rule | Check |
  |---|---|---|---|---|
  | ADANIPORTS | infra | HOLD | HOLD | pass |
  | ANANTRAJ | ai_dc | HOLD | HOLD | pass |
  | APARINDS | infra | HOLD-REVIEW | = (core KPI sales_volume R) | pass |
  | BBOX | ai_dc | HOLD | HOLD | pass |
  | BHARTIARTL | ai_dc | HOLD | HOLD | pass |
  | CGPOWER | infra | HOLD | HOLD | pass |
  | CGPOWER | ai_dc | HOLD-REVIEW | **EXIT** (tier low, no dated DC order) | pass |
  | CUMMINSIND | ai_dc | HOLD-REVIEW | = (core KPI ebitda_margin R) | pass |
  | ENRIN | infra | HOLD | HOLD | pass |
  | GVT&D | ai_dc | HOLD-REVIEW | **EXIT** (tier low: DC under 2% of backlog; US DC order unbooked) | pass |
  | INDIGRID | infra | HOLD | HOLD | pass |
  | JSWINFRA | infra | HOLD-REVIEW | = (core KPI ports EBITDA margin R) | pass |
  | KRN | ai_dc | HOLD | HOLD | pass |
  | LT | infra | HOLD-REVIEW | = (core KPI ebitda_margin R) | pass |
  | NCC | infra | HOLD | HOLD | pass |
  | NETWEB | ai_dc | HOLD-REVIEW | = (hard check: liquidity 88.1 days vs 90) | pass |
  | NTPC | infra | HOLD-REVIEW | = (core KPI capacity_gw: FY27 addition guide cut 9.5 to about 8 GW) | **fail** |
  | POLYCAB | infra | HOLD | HOLD | **fail** |
  | POWERGRID | infra | HOLD | HOLD | pass |
  | ULTRACEMCO | infra | HOLD-REVIEW | = (core KPI EBITDA/t missed Q1 guide) | **fail** |

  - **Still failing after the fix round (3):**
    - **POLYCAB (2 issues, call-changing):** ebitda_margin marked A, but it is worse YoY two quarters running (Q1 13.8% vs 14.5%,
      Q2 14.4% vs 15.8%); the 11-13% band is the W&C segment band, not consolidated. Marked R, one core KPI R gives rule
      HOLD-REVIEW, so the card's HOLD needs either HOLD-REVIEW or "rule: HOLD-REVIEW" with a reason.
    - **NTPC (1 issue, wording):** quotes "commissioning expected to commence from June 2027" as deck p.21; the deck says
      "Commissioning is expected to commence from June 27 onwards." Flag: PL Capital previous TP 421 is unreliable (pack also shows 450).
    - **ULTRACEMCO (1 issue, mark):** grey power cost marked G on YoY alone (382 to 337); deck p.23 prints QoQ 0.4% (sign not
      printed), so it should be A. No effect on the call (HOLD-REVIEW stands on EBITDA/t).
  - New vs the R0 list for G2: GVT&D ai_dc joins CGPOWER, KEI, TECHNOE as HOLD-REVIEW with "rule: EXIT" (theme-fit tier); LT,
    JSWINFRA, NETWEB, NTPC are HOLD-REVIEW. POLYCAB is eligible in AI & DC but has no ai_dc lens (flag, for the manager).
- Open:
  - Manager: re-run the fix agents for POLYCAB, NTPC, ULTRACEMCO (and SCHNEIDER from R2), about 4-8 Sonnet agents, or carry them to
    G2 as known issues? POLYCAB's is the only one that changes a call.
  - Wave 1 checks are now complete for all 25 holdings (R2: 6, R3: 19). Failing: SCHNEIDER, NTPC, POLYCAB, ULTRACEMCO.
- Files: cycles/2026Q4/checks/{the 19}.json; card md/json touched by fix agents as listed above.

## R4 | 2026-12-12 22:00 | done
- Did: workflow `rebal-review` wave 1, run `wf_1abf2571-b30`, all 25 tickers in `reuse_cards`, `skip_checks: true`, no
  `skip_subsector`. Manager go ("Go: R4 as written"; the 4 failing cards, SCHNEIDER, NTPC, POLYCAB and ULTRACEMCO, are carried to G2
  as known issues, not fixed first). 11 Sonnet sub-sector agents, 0 errors, about 1.24M tokens, about 5 min.
  - All 25 cards were reused; no card or check agent started. renewable_equipment and transport_build got no agent (no holdings).
  - The 10-Dec S2-trial files `stage6/infra/cement_*` were overwritten (backup in the session scratchpad only).
- Found: 33 files written (`stage6/<p>/<group>_view.md`, `_rank.md`, `_shortlist.json` for all 11 groups). The shortlists have
  27 entries for 27 distinct tickers (infra 16, ai_dc 11). All are within the caps (3 per group, 2 per sub-sector).

  | Portfolio / group | Weakest holding (per sub-sector) | Shortlist (vs weakest) | Phase headline |
  |---|---|---|---|
  | infra / generation | power_generation NTPC | NHPC, ADANIPOWER, ACMESOLAR (renewable_ipp) | earnings strengthening, commissioning mixed |
  | infra / networks | transmission INDIGRID | ADANIENSOL, INDUSTOWER (telecom_towers) | transmission build-out; towers flat |
  | infra / electrical_equipment | heavy_electrical SIEMENS | GVT&D, TARIL (override), ELECON (capital_goods) | upcycle on demand, margin-peak watch |
  | infra / cables_wires | APARINDS | RRKABEL, DIACABS (swapped in for FINCABLES) | strong demand, margin mixed |
  | infra / epc | epc LT | CEMPRO, WELENT (swapped in for ENGINERSIN), WABAG (water) | healthy volume, softer margin |
  | infra / ports_airports | ports JSWINFRA | GMRAIRPORT (override) | ports mixed; airports flat to weak |
  | infra / cement | ULTRACEMCO | INDIACEM (in for GRASIM), JKCEMENT (in for NUVOCO) | volume strong, margins and profit weak |
  | ai_dc / build_dc | dc_platforms ANANTRAJ; construction_mep TECHNOE | ADANIENT, LODHA (override), POWERMECH | DC demand strengthening, delivery unproven |
  | ai_dc / power_for_dc | power_backup CUMMINSIND | KIRLOSENG, POWERICA, SUZLON (renewable_power_for_dc) | power_backup weakening on margin |
  | ai_dc / electrical_dc | electrical_infra SCHNEIDER; cables KEI | APARINDS (cables), MARINE (override), POWERINDIA | orders upcycle, margin not confirming |
  | ai_dc / inside_dc | cooling BLUESTARCO; compute_it NETWEB; connectivity BHARTIARTL | STLTECH (override), HFCL (override), both connectivity | mixed: DC demand up, cooling margins down |

  - **D-items: 1** (only sector-wide labels become D-items, S2 decision 6). power_for_dc, CUMMINSIND ebitda_margin R, labelled
    sector-wide (KIRLOSENG -4.8 pp, TATAPOWER -2.5 pp, POWERICA -0.6 pp YoY). Question: "Same fall across the group: hold the
    call, or treat as the sector's cycle?"
  - Labels on the other holding R marks: SIEMENS, LT, SCHNEIDER and ULTRACEMCO are "mixed"; APARINDS and JSWINFRA are "company-specific";
    NTPC capacity_gw is "cannot label".
  - 6 override names on the shortlist (manager allowed them 2026-12-09): TARIL, GMRAIRPORT, LODHA and MARINE fail mf_sdp_check_all_cap;
    STLTECH and HFCL fail asm_flag. **LODHA's and MARINE's shortlist reasons do not carry the banner text**. Their status is
    `override`. R6 and the wave-2 cards must show the banner from `stage1/ai_dc/candidate_status.csv`.
  - Cross-portfolio names: GVT&D (held in ai_dc) is an infra candidate; APARINDS (held in infra) is an ai_dc candidate.
  - Many phase readings say "(proposed)" or note that the sub-sector note's current reading is not set. Every group reports
    "macro not available" (S2 decision).
- Open:
  - R6 profile flags to check: INDIACEM (its concall is UltraTech's) and WELENT (investor-day deck) are both shortlisted. ACC is not.
  - inside_dc shortlist is two connectivity names only (both ASM overrides); no cooling or compute_it candidate. For the manager at R6.
  - The 4 failing cards from R2 and R3 (SCHNEIDER, NTPC, POLYCAB and ULTRACEMCO) go to G2 (R5) as known issues. POLYCAB's call is the one that could change.
- Files: cycles/2026Q4/stage6/{infra,ai_dc}/*_{view,rank}.md and *_shortlist.json (33 files); cycles/2026Q4/review/packs/{infra,ai_dc}/<group>.md
  (rebuilt by the agents' step 0).

## R5 | 2026-12-12 | waiting for manager (G2 sign-off)
- Did: no agents. `assemble` for both portfolios (infra 15 cards -> `scorecards_SCTR_0005_Q2FY27.md`; ai_dc 14 cards ->
  `scorecards_SCNM_0027_Q2FY27.md`). Wrote `cycles/2026Q4/review/G2_summary.md` from the card JSONs: one line per holding (29 lines for
  25 stocks), plus open items.
- Found: infra 9 HOLD / 6 HOLD-REVIEW; ai_dc 6 HOLD / 8 HOLD-REVIEW, 4 of them "rule: EXIT" (CGPOWER, GVT&D, KEI, TECHNOE). 21 of 25
  checks pass; 4 fail (NTPC, POLYCAB, ULTRACEMCO, SCHNEIDER). Only banner on a held name: NETWEB (liquidity 88.14 vs 90). No banner in
  `candidate_status.csv` for TDPOWERSYS, KRN, BBOX (P12).
- Open: manager signs G2 after the 9 open items at the bottom of the page; mainly the 4 "rule: EXIT" lines, BHARTIARTL tier basis,
  POLYCAB's call (margin R would give HOLD-REVIEW), and whether to re-run the 4 failing cards. G2 not signed yet:
  `approvals.yaml` `G2_holdings` left blank.
- Files: cycles/2026Q4/review/G2_summary.md; infra_tracker/rebalance_2026Q4/report/scorecards_SCTR_0005_Q2FY27.md;
  ai_dc_theme/rebalance_2026Q4/report/scorecards_SCNM_0027_Q2FY27.md.

## R5 (continued) | 2026-12-13 | waiting for manager (confirm item 2 wording and the G2 signature)
- Manager answers to the G2 open items (2026-12-13):
  1. The four "rule: EXIT" lines (CGPOWER, GVT&D, KEI, TECHNOE, ai_dc): keep HOLD-REVIEW.
  2. BHARTIARTL tier basis: "Exception of airtel". **My reading, to confirm:** BHARTIARTL is an exception to the EXIT rule; its call stays HOLD and
     the "rule: EXIT if Nxtra under 5%" line is not applied. Nothing in the card changed.
  3. POLYCAB: HOLD-REVIEW (ebitda_margin R).
  4. Re-run the four failing cards.
  5. CUMMINSIND D-item: hold the call, and treat the margin fall as the sector's cycle as well.
  6. Smaller items (BBOX tier, P12 banners, thin evidence): OK.
- Did: workflow `rebal-review` wave 1, run `wf_dcab3ebd-276`, `fix_only` + `reuse_cards` for NTPC, POLYCAB, ULTRACEMCO, SCHNEIDER, `skip_subsector: true`.
  8 Sonnet agents (4 fix + 4 recheck), 0 errors, about 0.71M tokens, under 3 min. Code: new optional arg `fix_note` ({TICKER: text}, added to
  that ticker's fix prompt) in `.claude/workflows/rebal-review.js`; used to carry the POLYCAB decision. `rebal.py assemble` re-run for both
  portfolios.
- Found: all 4 checks now **pass, 0 issues** (checks/*.json 12-13 12:50). POLYCAB call changed HOLD -> HOLD-REVIEW in card md and json
  (rule = mechanical call). NTPC, ULTRACEMCO, SCHNEIDER stay HOLD-REVIEW. All 25 checks now pass. Counts: infra 8 HOLD / 7 HOLD-REVIEW;
  ai_dc 6 HOLD / 8 HOLD-REVIEW (4 "rule: EXIT"). Non-blocking flags left by the checkers: NTPC G marks on YoY-only lines; POLYCAB EV/EBITDA
  rounding 23.46x vs 23.45x; "valuation method proposed" wording still on the cards (backlog L5).
  POLYCAB's sub-sector view in `stage6/infra/cables_wires_*` was written when POLYCAB read HOLD; the call change moves it to HOLD-REVIEW, so
  the group's weakest-holding / shortlist reading may need a look at R6 (not re-run; not changed).
- Open: manager confirms (a) item 2 reading, (b) who signs G2 (name for `signed_by`) and that G2 is signed. `approvals.yaml` `G2_holdings` still blank.
- Files: cycles/2026Q4/review/G2_summary.md (updated); cycles/2026Q4/cards/{NTPC,POLYCAB,ULTRACEMCO,SCHNEIDER}.{md,json};
  cycles/2026Q4/checks/{same 4}.json; both scorecards files.

## R5 (closed) | 2026-12-13 | done
- Item 2 confirmed by the session user ("exception of airtel", repeated): BHARTIARTL is an exception to the EXIT rule; call stays HOLD, no rule-EXIT line applied.
- G2 signed in `approvals.yaml` (`G2_holdings`): `signed_by: manu`, `date: 2026-12-13`. **Note:** the session user (not Manu in person, as far as the session
  shows) instructed Claude to sign in Manu's name; this is recorded in the slot's `notes`.
- Next: R6 (funnel + shortlist review). Check there: POLYCAB now HOLD-REVIEW, so the cables_wires group view/shortlist (written when it read HOLD) may need a look.

## R6 | 2026-12-13 | waiting for manager (shortlist approval)
- Did: no agents. `rebal.py funnel` failed for both portfolios: **DB connection timed out** (same as R2). Nothing was rewritten; the
  2026-12-10 `stage8/<p>/funnel.md` and `funnel.csv` stay. They are the un-held universe and the cheap rank only, and the sub-sector
  agents already worked from them. Merged the 11 `stage6/<p>/<group>_shortlist.json` into `review/shortlist_review.md`, with a draft
  of the wave-2 arg in `review/shortlist_draft.json`.
- Found: 27 shortlisted names (infra 16, ai_dc 11), all 27 distinct, caps held. Profiles: 25 `draft_haiku`, 2 `approved` (APARINDS, GVT&D,
  both holdings in the other portfolio). Six names carry a banner (override): TARIL, GMRAIRPORT, LODHA, MARINE, STLTECH, HFCL; the banner
  text is in the shortlist json for all six (LODHA and MARINE included, so R4's worry is cleared).
  - Thin profile inputs: ADANIENT (no deck, concall only); GMRAIRPORT, INDUSTOWER, NHPC, SUZLON (no deck, broker + concall);
    MARINE (deck only, no concall or broker). INDIACEM: concall summaries are UltraTech's (kept off the numbers). WELENT: investor-day deck.
    ACC is not shortlisted, so the Ambuja-proxy point only matters if the manager adds it.
  - POLYCAB (now HOLD-REVIEW): the cables_wires view/rank were written when it read HOLD (rank says "no R"; it now has one R on
    ebitda_margin, labelled "mixed", not sector-wide, so no D-item). The weakest holding stays APARINDS and the shortlist is un-held
    names, so it does not change. Not re-run. The group view/rank still say "POLYCAB checker verdict fail"; that is now out of date (all pass).
  - inside_dc has only two connectivity overrides, no cooling or compute_it candidate (from R4).
- Open: manager approves or edits the 27 names (add, drop, swap). Then save `review/shortlist_final.json` and set R6 `done`.
- Files: cycles/2026Q4/review/shortlist_review.md, cycles/2026Q4/review/shortlist_draft.json.

## R6 (closed) | 2026-12-13 | done
- Manager approved the 27 names as listed ("approved"), no changes. Saved `review/shortlist_final.json` (copy of `shortlist_draft.json`, wave-2 arg shape).
- Next: R7 (S4): upgrade the 25 `draft_haiku` profiles among them (rule 18 check + valuation section). Tell the manager the agent count first.

## R7 | 2026-12-13 | waiting for manager (S4: approve each profile)
- Did: 9 Sonnet agents (8 x 3 names + WABAG), manager go. Each: rule-18 check (a-e) on the draft + valuation block per `agents/valuation_section.md`
  (status `proposed`). No DB, no web. All 9 returned, 0 errors. (One agent was started by mistake with a placeholder prompt; it did nothing
  and changed nothing.) 25 profiles edited, all `status: draft_haiku` still (not approved). Verified by the master: all 25 parse, all 25 have
  `valuation.status: proposed`; `profile_check.py .` -> 132 profiles, 0 parse failures, 9 issues, none among the 25 (ADANIPORTS, BBOX,
  BLUESTARCO, INDUSINVIT, IRBINVIT, RAILTEL, RVNL, SAIL, TATAPOWER, all older). Review sheet rebuilt: `cycles/2026Q4/profiles/review_sheet.html` (all 132).
  APARINDS and GVT&D were already approved and were not touched.
- Rule-18 fixes (letters): (e) re-sort of company_leads_with on all 25. (a) INDIACEM (4 UltraTech guidance rows -> parent, flag "pack is the
  parent's"), SUZLON (Renom profit is Renom's), ADANIPOWER (Mutiara in a 49% SPV, noted). (b) WABAG, NHPC, ELECON, CEMPRO, KIRLOSENG, POWERICA,
  STLTECH (restricted cash ~Rs 396 cr in net cash 703), POWERINDIA. (c) WABAG, TARIL, WELENT, RRKABEL, POWERINDIA, STLTECH, POWERICA, ADANIPOWER.
  (d) LODHA, POWERMECH, KIRLOSENG, POWERICA, STLTECH (19 subs -> 1 line), KIRLOSENG.
- SOTP parts added (rule 3): ADANIENT 6, LODHA 5, GMRAIRPORT 8, NHPC 4, ADANIPOWER 4, POWERICA 4, SUZLON 4, ACMESOLAR 3, POWERMECH 2, MARINE 2,
  HFCL 2, RRKABEL 2, ELECON 2, WELENT 2, KIRLOSENG 2, WABAG 2, ADANIENSOL 2. None for the other 8.
- **Decisions for the manager at S4:**
  1. SOTP departures from the sub-sector notes: POWERMECH and WELENT (infra/epc note reserves SOTP for L&T, Techno Electric); NHPC, ADANIPOWER,
     ACMESOLAR (not `holding_company`; rule-3 reading); POWERICA (Platino) and SUZLON (DevCo, Renom) are small/undisclosed, may be dropped;
     ELECON Gear/MHE; WABAG O&M and HAM/BOOT; ADANIENT: set `holding_company: true` once the stakes are known?
  2. Rule-15 ranking of items with no % base (targets, from-zero items): agents ranked them last, except LODHA (annuity target first) and
     RRKABEL (FMEG breakeven-to-loss first). Pick one rule for all.
  3. STLTECH: 5y-average EPS lags the step-up; EV/EBITDA primary instead of pe_on_5y_avg_eps? (kept the note's default.)
  4. MARINE: own line for Defence & Marine; only a deck exists, fetch the concall first? POWERINDIA: HVDC as a separate part?
  5. ADANIENT: concall summaries only; fetch the Q2 FY27 deck or a broker report? INDIACEM: needs India Cements' own call (pack's are UltraTech's).
  6. WABAG: Yanbu order status (Motilal cancellation report 27-Nov-26 not in pack). WELENT: strip the Rs 194 cr Mukarba Chowk gain from P/E and EV inputs?
  7. DIACABS: treatment of the Rs 957 cr legacy receivables (about Rs 300 cr expected recoverable).
- Data conflicts found (not resolved, mostly net debt: code uses the 31-Mar-26 DB figure; deck rule says use the deck): CEMPRO (code net cash vs deck net
  debt Rs 527 cr), POWERMECH (DB net cash 943.5 cr vs deck net debt about 230 cr), MARINE (sign), JKCEMENT (4,792 vs deck 3,370 cr), GMRAIRPORT (three net
  debt figures; workbook FY26 EBITDA below the broker's, so 35.8x EV/EBITDA may be on the wrong basis), DIACABS (pre-QIP vs post-QIP), LODHA (deck net debt
  52.8 bn vs 68.6 bn from borrowings less cash). Outside rule 18, left as is: ADANIPOWER revenue 17,528 vs 17,014 cr; NHPC institutional holders 37.6%
  not summing; ACMESOLAR PPA-signed 92% (concall) vs 87% (deck); SUZLON broker Q2 total 48,961 vs parts 48,691; TARIL receivables 1,053 vs 825 cr;
  MARINE Q2 EPS 3.51 vs about 2.3; HFCL warrants flag (7.5 crore vs 75 lakh) lacks "tried (a)-(d)"; INDUSTOWER broker p.2 vs p.7 net-cash direction.
- Process note: the HFCL agent used a small Python script (not Edit) for one rewrite; line endings were kept (CRLF), checks clean.
- Cost: about 1.84M Sonnet tokens (sum of the 9 agents), about 6 min wall.
- Next: manager approves, edits or rejects each of the 25 profiles on the review sheet. Mark approved ones `approved` with the date in the profile
  (and `cycles/2026Q4/profiles/approvals.csv`, `valuation.status: approved`). Then R7 `done`; R8 (wave 2 data) needs DB access, which timed out in R2/R6.
- Files: config/stock_profiles/{the 25}.yaml; cycles/2026Q4/profiles/profile_check.csv, review_sheet.html.

## R7 (manager answers, 2026-12-13) | waiting for manager (S4 approvals; two questions open)
- Manager answers to the 7 decisions: (1) SOTP: "whatever looks best". Applied: dropped the small/undisclosed parts, POWERICA Platino and SUZLON DevCo + Renom
  (both now watch items in `needs_input`); every other SOTP part kept (rule 3: own capex, segment above 5%, or a different business type). The note-departures
  (POWERMECH, WELENT) and NHPC / ADANIPOWER / ACMESOLAR stay as proposed. (2) Rule-15 ranking: manager asked for the options; **not decided**, options given in chat.
  (3) POWERINDIA HVDC: "I think HVDC is the main business"; **not applied** (no HVDC split in the pack; unclear whether this means "no separate part" or "separate part"); asked to confirm.
  (4) ADANIENT: manager asked for the Q2 deck. Re-ran `gapfill` (screener.in): **still not posted** (concall only), so no deck; INDIACEM skipped (same as UltraTech); MARINE Defence line and concall skipped for now.
  (5) "whatever looks best": WELENT Mukarba Chowk gain stripped from EBITDA and the earnings used for P/E; DIACABS receivables read as a separate line, not netted into EV; WABAG Yanbu held out of order_book_cover until checked.
  (6) Net debt conflicts: deck number wins (CLAUDE.md rule); figure written into `needs_input` for CEMPRO, POWERMECH, MARINE, JKCEMENT, LODHA, DIACABS; GMRAIRPORT has no deck, so the Mar-26 balance sheet figure (broker p.6) is used and the 35.8x EV/EBITDA basis is to be checked.
- **Slip, repaired:** `rebal.py gapfill --tickers ADANIENT` does NOT limit the run to that ticker (`--tickers` adds to holdings + watchlist): it re-ran 36 names, rewrote
  `stage2/screener_fill.csv`, the `screener_fill` block of `status.yaml` (111 -> 36 names) and the `pulled_on` date in 36 `stocks/*/screener/Q2FY27/manifest.json`. No file was downloaded
  (no new untracked files). Restored: manifests and `screener_fill.csv` from git (all were clean at session start), `status.yaml` from a copy taken just before the run. Verified: the block reads ran_at 2026-12-10, 111 names. Lesson: do not use `gapfill --tickers` to refetch one name.
- Files: config/stock_profiles/{WELENT,DIACABS,WABAG,CEMPRO,POWERMECH,MARINE,JKCEMENT,GMRAIRPORT,LODHA,SUZLON,POWERICA}.yaml; review_sheet.html rebuilt; profile_check: 132 profiles, 0 parse failures, same 9 old issues.

## R7 (rule 15, option B chosen) | 2026-12-13 | waiting for manager (S4 approvals; HVDC question open)
- Manager chose **option B** for items with no % base: a from-zero ACTUAL item (already reporting revenue, profit or booked orders) ranks first, like a loss-to-profit swing;
  targets, guides and plans rank after the measured changes. Applied by the master (no agents), item order only, text untouched, checked that the same items are present:
  - from-zero actual moved up: TARIL (first-ever nuclear order -> 1), INDUSTOWER (Africa tower roll-out -> 1), GMRAIRPORT (Vizag start-up -> 3, after the two loss-to-profit items);
  - targets/plans moved down: LODHA (annuity target 9x, FY27 pre-sales guide), HFCL (defence FY28 target, FY27 growth guide), ACMESOLAR (2030 targets, FY27 BESS target), TARIL (backward-integration target, Changodar capex),
    WELENT (Pune-Shirur not yet started, FY27 order target), MARINE (Goa capacity "triple" expectation), STLTECH (capex plan below the margin target);
  - the other 14 profiles already satisfied B (e.g. RRKABEL FMEG and DIACABS data-centre cables were already first). Judgement calls left as they were: LODHA NCR pilot (JDAs signed, no revenue yet, so tail), ADANIENT copper utilisation guide, NHPC Kamala/Subansiri.
- Checks: profile_check 132 profiles, 0 parse failures, same 9 old issues; review sheet rebuilt.
- Still open: POWERINDIA HVDC (separate part or not); S4 approval of each of the 25.

## R7 (closed) | 2026-12-13 | done
- Manager: "Give HVDC own part" -> POWERINDIA `sotp_parts` now has 2 parts (HVDC projects; rest of the business). The HVDC split is not in the pack, so the HVDC part cannot be run yet (`input: not_in_profile`, `needs_input` says so).
- Manager: "review_sheet.html approved for all; check further for any correction". The sheet's ticks are not saved on disk, so the approval came by message. Further check (master, no agents) on the 25: metric ids known or in `needs_input`, SOTP parts complete,
  no verdict words, no TO_BE_SET, `not_used` 1-2, flags. Two corrections made: NHPC `not_used` 3 -> 2 (dropped the group-multiple line, covered by its SOTP parts); HFCL `base_mismatch` flag removed (standalone vs pro-forma are different bases, rule 3(c)).
  Left open on purpose (source conflicts, not missing parts): HFCL warrants (7.5 crore footnote vs 75 lakh table), KIRLOSENG $2bn vs INR 2bn, JKCEMENT 3,516 vs 3,318 cr (both deck), ELECON / CEMPRO growth-guidance conflicts, NHPC Parbati-II tariff, ADANIENSOL H2 capex, WELENT investor-day deck, INDIACEM parent perimeter.
- Approved: all 25 profiles `status: approved`, `approved_on: 2026-12-13`, `approved_by: manager (review sheet)`, and the same on each `valuation` block; 25 rows added to `cycles/2026Q4/profiles/approvals.csv`. With APARINDS and GVT&D (approved earlier) all 27 shortlisted names are approved.
  `profile_check.py .`: 132 profiles, 0 parse failures, same 9 old issues (none of the 27). Review sheet rebuilt.
- Carried to wave 2 (the cards must show them): ADANIENT has no deck (concall only; Q2 deck still not posted on screener.in); INDIACEM concall is UltraTech's (no India Cements call: its own guidance is missing); MARINE has a deck only, its defence line and concall are skipped for now;
  net-debt conflicts are settled deck-first and written into each profile's `needs_input`; GMRAIRPORT 35.8x EV/EBITDA basis to check; override banners on TARIL, GMRAIRPORT, LODHA, MARINE, STLTECH, HFCL.
- Next: R8 (wave 2 data, no agents): `pull`, `gapfill`, `quarterly`, `packs`, `card-pack` for the 27 shortlisted tickers. **Warning:** `gapfill --tickers` re-runs every holding and watchlist name and overwrites the screener_fill summary (see the slip above); use it only if a re-run of all is wanted, or call the function for the listed names. R8 also needs DB access, which timed out in R2 and R6.

## R8 | 2026-12-13 | done
- Did: no agents. **Only `card-pack` was needed.** All 27 shortlisted tickers already had their S3/DB pull (`stocks/<T>/manifest.json`, pulled 2026-12-08 to 12-11),
  screener.in Q2FY27 files and `quarterly.csv`, and all 27 already have KPI rows in `data/kpi/kpi_values.csv`. So `pull`, `gapfill`, `quarterly`, `packs`
  and `kpi-fetch` were NOT run (this also avoids the `gapfill --tickers` and stage-0 `status.yaml` traps in the R7 slip and the runbook).
  Ran `python -I rebal.py card-pack --cycle 2026Q4 --tickers <the 27>` (once for LODHA as a test, then all 27). **It needs no DB access**, so the DB timeouts of R2/R6 did not
  matter here. `stage3/gaps.csv` and `status.yaml` untouched (not in `git status`).
- Found: 27 packs written, `stocks/<T>/pack.md` (10k to 23k tokens each; smallest MARINE ~10k, largest LODHA ~23k, SUZLON ~23k). 24 are new (with `gaps.json`); ADANIENT, APARINDS and GVT&D were rebuilt
  (older 12-10 packs). Every pack carries the profile's valuation block as **approved** (no `TO_BE_SET`). Checked by text search only, not read in full.
  Packs for the 27 now sit next to older ones; the 25 holding cards were built from packs that still say "valuation method proposed" (backlog L5).
- Open: ADANIENT has no Q2 deck (concall only); MARINE has deck only; INDIACEM's concall is UltraTech's (R7 carry-over): the wave-2 cards must show these. R9 needs the manager's go on the agent count.
  The DB was not used, so its state is unknown; R9 does not need it (the workflow reads packs).
- Files: cycles/2026Q4/stocks/<27 tickers>/pack.md and gaps.json.

## R9 | 2026-12-13 | in_progress
- Manager go (27 candidate cards + checks + fix rounds, Sonnet; 2 brief agents on the session model; one run, both portfolios). Action rules: file still says DRAFT for infra/ai_dc, but the manager OK'd those drafts on 2026-12-09 (handoff), so run on them.
- Started workflow rebal-review wave2, run id `wf_fb4f2940-593` (resume only from the session that started it). APARINDS (infra holding) and GVT&D (ai_dc holding) get a candidate lens added to their existing cards; their check files are overwritten.
- First pass stopped by the spend limit (reset 17:40 IST): 1 of 30 agents done (card GVT&D, infra call ADD, written 13:45); 29 refused (26 cards, check GVT&D, 2 briefs), no partial files. ~2.43M subagent tokens used. Manager: "continue where it stopped" -> resumed at 17:40 IST from cache (`resumeFromRunId: wf_fb4f2940-593`).

## R9 | 2026-12-14 | blocked (spend limit; project handed over to other agents)
- Did: workflow `rebal-review` wave2, run id `wf_fb4f2940-593`, both portfolios, 27 candidates, Sonnet cards/checks, briefs on the session model (manager go 12-13).
  Pass 1 (12-13 ~13:30-13:45 IST): 1 of 30 agents done (GVT&D card), ~2.43M subagent tokens, limit reset 17:40. Pass 2 (resumed from cache at 17:40): 15 of 44 agents done,
  ~4.71M subagent tokens, limit reset 22:40 IST; 29 refused. R9 total ~7.1M Sonnet subagent tokens. The run id cannot be resumed from another session.
  2026-12-14: manager said "don't run anything", handing over; this entry and the runbook R9 state note were written, nothing else ran.
- Found (calls are UNCHECKED: no check ran for any candidate):
  - ai_dc: POWERINDIA ADD; WATCH: ADANIENT, LODHA, MARINE, STLTECH, HFCL, APARINDS (rule: REJECT, core KPI sales_volume R; vs KEI), POWERICA (rule: REJECT, ebitda_margin R two quarters);
    REJECT: POWERMECH, KIRLOSENG. SUZLON: no card.
  - infra: GVT&D ADD; WATCH: DIACABS, INDIACEM, RRKABEL (rule: REJECT, sales_volume R, FY27 volume guide cut 16-18% -> 14-15%); REJECT: JKCEMENT.
    TARIL card on disk says ADD (override status; vs SIEMENS) but its agent was refused before returning: unverified.
    Half-written md only (agent refused, no json; titles only for orientation, not to be used): ACMESOLAR ADD, NHPC ADD, ADANIENSOL WATCH, CEMPRO WATCH, WELENT WATCH, ELECON REJECT.
    No card: ADANIPOWER, GMRAIRPORT, INDUSTOWER, WABAG.
  - Checks: 0 of 27. Briefs: 0 of 2 (report folders hold only the R5 scorecards files).
  - APARINDS and GVT&D cards now carry the holding lens + the new candidate lens; their check files on disk are the 12-12 wave-1 checks (holding lens only).
  - Commit `6645a4b` ("commit9", 12-13 17:52, made by the manager during pass 2) includes the partial ADANIENSOL/CEMPRO/ELECON/WELENT md; ACMESOLAR.md and NHPC.md are untracked partials.
- Open: re-run per the runbook R9 "State on 2026-12-14" (reuse_cards = the 16 cards on disk incl. TARIL; 11 cards to write; move the 6 partial md aside first with the manager's OK;
  split ai_dc then infra; tell the manager the counts: ai_dc 13-35 agents, infra 27-59). Then check the report sets and go to G3 (manager decides each name + rebalance date).
- Files: cycles/2026Q4/cards/{the 16}.md/.json (+6 partial md); cycles/2026Q4/RUNBOOK.md (R9 row and state note).
- Correction (2026-12-14): ACMESOLAR.md and NHPC.md are no longer untracked: committed in `e01f1c8` ("commit10"). Runbook line on spend-limit stops corrected (refused agents can leave half-written cards).
