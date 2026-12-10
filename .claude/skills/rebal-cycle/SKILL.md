---
name: rebal-cycle
description: Run or resume the code stages 0-5 of a quarterly India rebalance cycle (Metal SCTR_0008, Realty SCTR_0010, Infra SCTR_0005, AI & DC SCNM_0027) in wm-rebalance, stopping at each gate. Use when the user says "/rebal-cycle <cycle>", "start the Mar-27 rebalance", "carry on with the cycle", or asks where a cycle stands.
---

# /rebal-cycle <cycle>   (e.g. 2027Q1)

You are the coordinator. You run code and read its one-line outputs; you do not read packs or cards yourself.
State lives in files: read `cycles/<c>/status.yaml` and `cycles/<c>/approvals.yaml` first and carry on from the
first stage not done. The design is `REBALANCE_SYSTEM.md`; every command is `python -I rebal.py <cmd> --cycle <c>`.

## 0. Inputs and freshness (gate G0)
1. If `cycles/<c>/inputs.yaml` is missing: copy `config/inputs_template.yaml`, and ask the manager only for what
   code cannot know: the model workbook file name (must contain `_mf_2_5_non_model`), the results quarter and
   results cut-off, the watchlist, and the cut-off date (blank = the workbook's price date). `rebalance_date` stays
   blank until stage 10. `last_rebalance` comes from Redash 1235 (step 3 below) or `smallcase_meta`.
2. `init` (inputs check + workbook extract + freshness audit). Show the manager `stage0/freshness.md` in a few lines
   (stale / missing per portfolio) and ask them to sign G0 in `approvals.yaml`. Stop until G0 is signed.

## 1. Universe (gate G1)
3. `universe` (scan + packets). Triage agents: one per packet with `agents/lead_triage.md` (Agent tool, model
   sonnet), each writing `stage1/<p>/triage/<batch>.csv`. Then `universe-review` and show `stage1/<p>/universe_changes.md`
   (the override block at the top, sections 2, 3, 5b). Record the manager's answers in `stage1/<p>/g1_decisions.yaml`
   (`overrides`, `candidate_overrides` with `decided_on`), re-run `universe-review`, and ask them to sign G1.
   After G1: `universe-apply`.

## 2-5. Data (no gate)
4. `pull` (S3 first, by quarter folder), then `gapfill` (screener.in transcripts / PPTs only where S3 lacks the
   quarter; hand notes go in `stage2/screener_notes.yaml`), then `quarterly` (screener P&L vs workbook).
5. Redash through the MCP (`mcp__redash__execute_parameterized_query`, `maxAge: 0`): query 1235 with
   `scidList` = all cycle scids comma-joined, and 2396 with `scids` = the same. Each result is saved to a file by the
   MCP; pass both paths: `redash-freeze --file1235 <path> --file2396 <path>`. Then `returns`.
6. `packs` (gaps.json + pack.md per tier-B stock; `stage3/gaps.csv`). Optional: gap-fill agents
   (`agents/gap_fill.md`) on the non-KPI gaps that matter for a holding (missing concall / PPT for the results quarter).
7. `review-plan` and `funnel`. Report to the manager: performance per portfolio (one line each from `returns`),
   the count of gaps by type, and that stages 6-9 run with `/rebal-review`.

## Rules
Read-only DB; never print credentials; S3 is the main source, finlens and DB concall_data are copies of S3 (never a
gap-fill); screener.in may be scraped (2 s between pages). Never suggest weights. Report outcomes faithfully: a
stage that failed or was skipped is said so.
