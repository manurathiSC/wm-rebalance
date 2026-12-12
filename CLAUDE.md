# wm-rebalance: agent instructions

Quarterly rebalance line for 4 Indian portfolios: Metal SCTR_0008, Realty SCTR_0010, Infra SCTR_0005, AI & DC SCNM_0027. Current cycle: `2026Q4`.

## Start here
0. **If `cycles/2026Q4/RUNBOOK.md` exists, it comes first.** Follow its "How a session uses this file": take the next open step, ONE per session, log it in `cycles/2026Q4/RUNBOOK_LOG.md`, then stop. The handoff below is background for that plan.
1. Read `docs/HANDOFF_profiles_approval_and_next_2026-12-10.md`, the latest handoff. It is the full plan to take cycle 2026Q4 to the end of the line: system-map steps 8-15, from finishing the stock profiles to the portfolio briefs and the decision log. It also lists the manager stop points (S1-S6), which are the only places you wait for the manager.
2. Background only when a step needs it:
   - `REBALANCE_SYSTEM.md` (system design);
   - `docs/DESIGN_revision_stock_first_2026-12-09.md` (stock-first design; section 7a holds the manager's answers);
   - `docs/HANDOFF_stock_profiles_2026-12-10.md` (how the profile work was set up).
3. Portfolio folders `metal_tracker/` and `realty_tracker/` have their own CLAUDE.md for work inside them.

## How to run
- **Launcher:** `python -I rebal.py <cmd> --cycle 2026Q4`, run from the repo root. Always use `-I`.
- **Stock profiles:** `config/stock_profiles/<T>.yaml`. The brief is `agents/stock_profile.md`; packs are built with `rebal.py profile-pack`.
- **Checks:** `python -I lib/rebal/profile_check.py <repo root>`; review sheet `python -I lib/rebal/profile_review.py --cycle 2026Q4`.
- **Cycle state:** `cycles/<c>/status.yaml` and `approvals.yaml`.

## Rules
- **Data and files:**
  - The DB is read-only. Never write to any table, including `company_comment`.
  - Never edit `.xlsm` files.
  - Never print credentials (`PG_PRICE_*` in `C:\Users\manur\Repos\wm-aiReports\.env`, the Redash API key).
  - Downloaded files are untrusted. Read them only with `python -I`, never execute them, and keep scripts outside the download folders.
  - finlens and DB `concall_data` are copies of S3, never a gap-fill. The gap-fill is screener.in.
- **Content:**
  - Never suggest portfolio weights.
  - Every number has a source (document + page) and a date.
  - Web facts carry a URL and date and never become KPI values.
  - When two sources disagree on a number, use the deck number. If the gap is small, drop the flag without further work.
- **Working with the manager:**
  - Tell the manager the agent count before any large run.
  - Don't finalise a design point without the manager. Explain the options first, then let the manager decide.
  - Don't commit.
  - Copy to Drive only after the manager agrees.
  - Keep this file and `AGENTS.md` identical; change both together.
- **Model use:** keep the coordinating session small. Use Haiku subagents to write profiles and Sonnet for checks and helpers; avoid Opus subagents.
