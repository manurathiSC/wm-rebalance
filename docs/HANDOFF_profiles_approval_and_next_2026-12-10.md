# Handoff: finish the Dec-26 line, from stock profiles to the portfolio briefs (written 2026-12-10)

For: the next agent taking over `wm-rebalance`. **Your job is to take cycle `2026Q4` from where it stands to the end of the line:**
- map step 14, the decision-first portfolio briefs;
- then step 15, the decision log, once the manager has decided.

Read this file first. It replaces `docs/HANDOFF_stock_profiles_2026-12-10.md`, whose steps are done.

The steps below follow the **system map**:
- `docs/system_map.html`, also published as the artifact "Rebalance system map", slug `efeadc1a-6b6d-45d7-b455-ef3844c812b2`;
- its "What each step does" table (steps 1-15);
- its "Build order from here" table (build items 1-6).

Map steps 1-7 are built and have run. Steps 8-10 are to build. Steps 11-13 are built and must change. Steps 14-15 are built and have not run.

**The manager has no open design decisions for this work, except the Metal rules (section 7).** The manager still has to sign and approve at the stop points listed in section 2. Prepare everything so that each stop point is one sitting for the manager, then wait.

Everything is in git except the downloaded filing PDFs under `cycles/2026Q4/stocks/<T>/screener/...`, which are local only. Don't commit; the manager commits.

---

## 1. Background you need

- **Portfolios:**
  - Metal `SCTR_0008`
  - Realty `SCTR_0010`
  - Infra `SCTR_0005`
  - AI & DC `SCNM_0027`
- **What runs on the new line this quarter:** Infra and AI & DC run through the full new line. Metal and Realty run from their own folders (`metal_tracker/`, `realty_tracker/`) this quarter; porting them is section 7.
  - Only their 24 holdings get profiles now.
- **Design documents:**
  - `REBALANCE_SYSTEM.md`: stages, automation (section 6), reports (5.8), decision log (5.9);
  - `docs/DESIGN_revision_stock_first_2026-12-09.md`: the stock-first redesign. Sections 3 (profile), 4 (fixed fetch, with the `kpi_values.csv` columns), 5 (what each judging stage reads and writes), 6 (build order), 7a (the manager's answers, binding).
- **Terms.** Keep them apart; the manager once called a profile a "card".
  - **stock profile** = how to judge the stock. It lasts, and lives in `config/stock_profiles/<T>.yaml`.
  - **KPI values** = this quarter's numbers, in `cycles/<c>/data/kpi/kpi_values.csv`.
  - **sub-sector workbook** = all peers' numbers together, in `cycles/<c>/subsectors/<p>/<sub>/`.
  - **sub-sector note** = the lasting "how to read this sub-sector" note.
  - **stock card** = this quarter's verdict, for holdings and the shortlist only, in `cycles/<c>/cards/<T>.md|json`.
- **Launcher:** `python -I rebal.py <cmd> --cycle 2026Q4`, run from the repo root. `-I` is required; the launcher adds `lib/`. The code is in `lib/rebal/` (`cli.py` registers the commands).
- **State:**
  - `cycles/2026Q4/status.yaml` records the stages run. Every new command should write its entry there.
  - `cycles/2026Q4/approvals.yaml` holds the gates. G0 and G1 are signed; G2 and G3 are open.
- **Built pieces you will reuse:**
  - **Briefs** in `agents/`: `stock_profile.md`, `stock_card.md`, `subsector_view.md`, `checker.md`, `portfolio_brief.md`, `gap_fill.md`, `lead_triage.md`.
  - **Workflow** `.claude/workflows/rebal-review.js`: modes `wave1`, `wave2` and `brief`; args are described in its header.
  - **Skills** `.claude/skills/rebal-cycle`, `rebal-review` and `rebal-log`.
  - **`lib/rebal/review.py`:** `review-plan` writes `cycles/<c>/review/plan.json`; `funnel` writes `stage8/<p>/funnel.md`; `assemble`; `log-decisions`.
  - **`config/action_rules.yaml`:** the mechanical call rule per portfolio. The manager OK'd the Infra and AI & DC drafts on 2026-12-09; Metal's stay DRAFT.
  - **`config/sectors/infra.yaml` and `ai_dc.yaml`:** sub-sectors, `review_groups`, KPIs and macro indicators.
  - **Profile tools:**
    - `lib/rebal/profile_pack.py` (`rebal.py profile-pack`);
    - `lib/rebal/profile_check.py` (code check);
    - `lib/rebal/profile_review.py` (the HTML review sheet the manager uses to approve, fix or hold, exported as `approvals.csv`).
  - **Gap-fill:** the screener.in fetcher is in `lib/rebal/screener.py` (class `Screener`).
  - **The Dec-26 freeze:**
    - workbook `cycles/2026Q4/data/workbook/stock_master.csv` (the 8-Dec freeze is the numbers of record; ignore the changed Drive file);
    - DB freeze `data/db/`;
    - Redash freeze `data/redash/`;
    - returns in `<folder>/rebalance_2026Q4/data/`.
- **Universe and lists:**
  - `infra_tracker/universe.csv` (117) and `ai_dc_theme/universe.csv` (47).
  - Per-name status (held / eligible / blocked / override, with a `banner` line) is in `cycles/2026Q4/stage1/<p>/candidate_status.csv`.
  - **An overridden name's banner must appear on every md report where the name appears** (REBALANCE_SYSTEM 5.8).
- **Model use** (the manager's weekly limit matters):
  - Haiku subagents for profiles and KPI extraction;
  - Sonnet for cards, checks and helpers;
  - the strongest model only where the design says so (valuation sections, sub-sector and portfolio agents, if the budget allows; otherwise Sonnet).
  - Keep the coordinating session small: it runs code and starts agents, and never reads packs or cards itself.
  - **Tell the manager the agent count before every large run.**

## 2. Manager stop points (the only times you wait)

| # | When | What the manager does | What you prepare |
|---|---|---|---|
| S1 | After step A3 + B | Approves the valuation section of the 49 holding profiles, and the valuation method + ranking rule of each sub-sector note, in one sitting | Extend the review sheet (`profile_review.py`) with a valuation column and a sub-sector-note page, each with approve / fix / hold + an `approvals.csv` export |
| S2 | After the trial (step G) | Looks at 6 trial cards + the cement sub-sector output; says go or tune | A one-page trial summary: what worked, what broke, and the token cost per card |
| S3 | Gate **G2** (after wave 1) | Signs the holdings calls before candidates run | `cycles/2026Q4/review/` G2 page: one line per holding (call, reason, trigger, banner), per portfolio |
| S4 | Candidate step | Approves the upgraded profiles of shortlisted names (design 7a) | The shortlisted names in the review sheet |
| S5 | Gate **G3** | Final decisions + the actual rebalance date | The decision-first reports (step 14) |
| S6 | Before Metal is ported | Answers Metal rules M1-M7 and D2 | Nothing new; the questions are in `metal_tracker/PLAN.md` |

Also, before any copy to Google Drive (the rationale CSVs), ask first.

## 3. Where things stand (2026-12-10, end of day)

- **Map steps 1-7:** done for Dec-26 (see `status.yaml`).
- **Map step 8, Profiles:** all 49 holding profiles are written (`status: draft_haiku`), and all pass the code check.
  - **Manager review:** the manager reviewed them in `cycles/2026Q4/profiles/review_sheet.html`, and the results are in `cycles/2026Q4/profiles/approvals.csv`:
    - **46 approve**;
    - **2 fix**: ADANIPORTS, ANANTRAJ;
    - **1 blank**: BAGMANE. Treat it as approved; the manager said no decisions are left.
  - **The manager's rule for flags,** given with the approvals:
    - Most number conflicts are the same item shown by two sources. Use the **deck number**.
    - If the gap is small (rounding, or within about 2%), delete the flag. Don't spend effort on it.
    - Keep a flag only if the gap is material **and** it changes a KPI value someone would use.
  - **Was in progress when the last session stopped:** applying the 2 fixes and that rule. Nothing has been edited yet; this is step A.
- **Can-add profiles (83 names):** not started. 77 of them still need `pull` + `gapfill`, which need the DB.
  - Postgres (cockpit, `PG_PRICE_*` creds) was timing out on 10-Dec.
  - The screener.in fetch does not need the DB.
- **Quality evidence for profiles:** `cycles/2026Q4/profiles/spot_check_sonnet.md`.
  - No invented numbers; ~94% of numbers right.
  - About a third of flags were misreads.
  - The brief was tightened afterwards (rules 2, 3, 4, 7, 8, 9, 15, 16, 17).
- **Steps 9-10:** nothing built.
  - `config/valuation_metrics.yaml`, `lib/rebal/valuation.py` and `config/business_types.yaml` do **not** exist yet.
- **Steps 11-15:** built for the old order, where the sub-sector view comes before the cards and the cards extract KPIs themselves. Never run on real data. Only a dry run with stand-in agents passed.

---

## 4. The work, in order

### A. Finish the holding profiles (map step 8)

1. **ANANTRAJ (fix).** The manager's note: "Birla Navya is not part of Anant Raj; it is part of Aditya Birla Real Estate."
   - The deck (pack `cycles/2026Q4/profiles/packs/ANANTRAJ.txt`, p.20) shows Birla Navya as a project developed and sold by Birla Estates. Anant Raj's link is a joint development on its land: "expected cash flow Rs 1,000 cr across all phases".
   - **Changes to make:**
     - Remove Birla Navya from the Residential segment.
     - Replace the "Birla Navya (JV ...)" segment with "Joint development receipts (Birla Navya, developed and sold by Birla Estates)", whose `what_it_does` is "Anant Raj's share of a project developed and sold by Birla Estates; company estimate Rs 1,000 cr across all phases". Keep the deck page as the source.
     - Make sure no KPI or lead fact counts Birla Navya sales as Anant Raj's own.
   - **Flags, under the manager's rule:**
     - The stated margins (31.72%, 23.05%) imply a base of about Rs 679 cr, which is total income including other income. Keep the stated margins, set their `base` to "total income incl. other income (implied, d)", and delete the flag.
     - H1 FY27 revenue = Rs 1,293 cr (deck p.6 chart). Drop `alt_value` and the garbled-text flag.
     - Delete the Birla Navya phase-timing flags and the Ashok Estate wording flag.
     - Keep the leasable-area flag (1.92 vs 0.72 msf): it is material.
2. **ADANIPORTS (fix).** The manager's note: "use as it is, or web search on specific things to verify".
   - Up to **3 web searches**, each with a URL and date. Put the results in `web_facts`, never in KPI values. Search on:
     - (a) Karanja (KTLPL) capacity: the broker's 671 mntpa is almost certainly APSEZ group capacity; Karanja's own is 5 mntpa;
     - (b) the Evos BV deal terms;
     - (c) APSEZ net debt/EBITDA for Q2 FY27.
   - Delete:
     - the Exhibit 10 rounding-sum flag;
     - the free-float flag;
     - the FY27E EBITDA 269,025 vs 270,489 flag.
   - Keep at most: the leverage-basis note (1.8x vs ~2.5x incl. Evos vs 2.76x pro forma) and the TP-horizon note, one line each.
3. **The other 47: a flags-only cleanup.**
   - Code lists every flag of type `total_mismatch`, `source_conflict`, `basis_conflict` or `period_conflict`.
   - Then **one Sonnet agent** applies the manager's rule:
     - small gap: delete the flag; if a KPI used the non-deck number, set it to the deck number;
     - material gap: keep the flag, as one line.
   - It touches nothing else.
4. **Mark approved.** For all 49, set:
   - `status: approved`
   - `approved_on: 2026-12-10`
   - `approved_by: manager (review sheet)`

   Then rerun `python -I lib/rebal/profile_check.py C:/Users/manur/Repos/wm-rebalance`. It accepts `approved`; its 3 "multiple" hits are known false positives.

### B. Valuation sections for the 49 holdings (end of map step 8) → stop point S1

The design: valuation is a separate section, set by the manager or a stronger model, never by Haiku. See `DESIGN_revision_stock_first` section 3 (the ULTRACEMCO example) and 7a (Grasim: separate businesses, no cement P/E).

1. **Build revision step 1** (in that doc's section 6): `config/valuation_metrics.yaml` + `lib/rebal/valuation.py`.
   - Computed by code from the frozen workbook + DB freeze:
     - EV/EBITDA TTM;
     - P/E LTM;
     - P/E on 5-year average EPS;
     - LTM vs 5-year average EPS;
     - P/B;
     - dividend / distribution yield for REITs and InvITs;
     - net debt on the same date.
   - Output: `cycles/2026Q4/data/valuation/valuation_metrics.csv`, with a source column.
   - `pe_median` means the GICS industry-group median.
2. **Build revision step 2**, light: `config/business_types.yaml`.
   - The 11 types used in profiles, each with a default valuation (main measure, cross-check, what not to use).
   - Example defaults:
     - `realty_developer`: NAV / pre-sales;
     - `rent_owner`: NAV and distribution yield;
     - `order_book_contractor`: order-book cover + P/E;
     - `regulated_return`: P/B vs regulated RoE;
     - `commodity_converter`: EV/EBITDA, EV per tonne, P/E on 5-year average EPS.
3. **For each holding, fill `valuation:`** (replacing `TO_BE_SET`) with:
   - `primary`, `cross_check`, `not_used`;
   - one line of reason;
   - and, where the profile has `holding_company: true` or several businesses, `sotp_parts`.
   - Use the profile's `valuation_inputs` and the business-type default.
   - Run with Sonnet subagents, about 8 stocks each (~6 agents), or the session model if the budget allows. **Never Haiku.**
4. **Add these to the review sheet,** together with the sub-sector notes from step D, so the manager approves both in one sitting (**S1**).

### C. Can-add profiles, 83 names (map step 8) — needs the DB

1. Test the DB read-only (`SELECT 1`). If it is still down, do D-G for holdings only, and come back to C when it works. C must be done before the full run (H), because ranking and the workbook need the 83.
2. `python -I rebal.py pull --cycle 2026Q4` for the 77 un-pulled names, then `gapfill --tickers ...`.
   - The list = eligible + `candidate_overrides` from `stage1/<p>/candidate_status.csv`, minus names already pulled.
3. Rebuild `cycles/2026Q4/profiles/coverage.csv`, then run `rebal.py profile-pack --cycle 2026Q4 --group can_add`.
4. **Tell the manager the agent count** (~28 Haiku agents at 3 stocks each), then run them with the brief `agents/stock_profile.md`.
5. Run the code check, then a Sonnet spot check of ~6 names, written to `profiles/spot_check_sonnet_can_add.md`. Apply the flags rule from A3.
   - No manager approval: they stay `draft_haiku`. Their valuation section stays `TO_BE_SET` until shortlisted (S4).
6. **Blocked 28:** memory draft only, no fetch. This is low priority; skip it if the budget is tight.

### D. Sub-sector notes, ~28 (before the workbook) → approved at S1

As agreed 10-Dec (design 7a):
- **Count:** one lasting note per sub-sector: Infra 15, AI & DC 9, Metal 6, Realty ~3. AI & DC layers that are also Infra sub-sectors reuse the Infra note and add a DC section.
- **Nine sections:**
  - what it is and how it makes money;
  - the 3-5 KPIs that matter;
  - the cycle;
  - valuation (main method, cross-check, what not to use, normal range);
  - ranking and filters;
  - red flags and traps;
  - hypothesis template;
  - macro to watch, with sources;
  - what changed this quarter.
- **Who:** 4 Sonnet agents, one per portfolio. Each assembles the LEARN guide sections (`learn/`), the sector config and the members' profiles, and marks new content "proposed".
- **Ranking rule:** ranking is on fundamentals, with valuation shown beside it, never as a mark.
- **File:** `config/subsector_notes/<p>/<sub>.md` (lasting).
- **Manager approval:** only the valuation method and the ranking rule, at S1.

### E. Map step 9: the fixed quarterly KPI fetch (build item 2)

The spec is `DESIGN_revision_stock_first` section 4. In short:
1. **Code part:** `rebal.py kpi-fetch` (new module `lib/rebal/kpi.py`).
   - It writes `cycles/<c>/data/kpi/kpi_values.csv`, columns: `ticker, kpi_id, period, value, unit, basis, guidance_value, guidance_period, source_file, page, source_date, method, status (ok/not_disclosed/not_found/definition_changed), note`.
   - Code fills the P&L lines (screener `quarterly.csv`), debt and EPS (DB freeze), the workbook numbers, and the valuation metrics (from B1).
   - It also freezes each resolved profile into `cycles/<c>/stocks/<T>/profile.yaml`.
2. **Extraction brief:** `agents/kpi_extract.md`.
   - A fixed form: for each stock, fill its profile's `kpis` and `guidance` rows from the frozen deck/concall, using the profile's `where` hints, with the page.
   - No judgement. "Not disclosed" is valid; a guess is not.
   - It flags "profile may be stale" on a new segment, acquisition, contract or re-cut.
   - Haiku, ~5 stocks per agent.
   - Its input: one extraction pack per stock (reuse `profile_pack.py`).
3. **Page check, by code:** the value, or its rounding, must appear in the text of the cited page. A failure goes back once, then is marked `not_found`.
4. **Scope:** holdings (49; the 25 Infra + AI & DC holdings are needed first) + the can-add 83.
   - Holdings-only is fine for the trial; the full run needs both.
   - Add a workflow step for it, either in `rebal-review.js` (mode `fetch`) or a small `.claude/workflows/kpi-fetch.js`.

### F. Map step 10: the sub-sector workbook (build item 3)

- **Command:** `rebal.py subsector-workbook`, writing `cycles/<c>/subsectors/<p>/<sub>/`.
- **Six parts, as CSVs** (agreed 10-Dec):
  1. a peer table of the shared KPIs (from `kpi_values.csv`, `kind: shared`);
  2. peers' quarterly P&L;
  3. a valuation table (from B1);
  4. macro indicators with their history (from the sector config list; each fetched from the web with source and date, and history kept across cycles);
  5. cycle markers;
  6. last quarter's view and calls (empty in Dec-26, the setup quarter).
- **Plus one Excel file per sub-sector** for the manager: a new `.xlsx` written with openpyxl. Never touch `.xlsm`.
- **The sub-sector agent reads only:** this workbook, the sub-sector note and the cards.

### G. Map steps 11-13: change the judging stages, then the trial (build items 4-5) → stop point S2

1. **Packs:** `packs.py` / `pack.md` gain the profile, the stock's `kpi_values.csv` rows and the computed valuation block.
2. **Briefs:**
   - `agents/stock_card.md` loses KPI extraction: it marks the fetched numbers against the company's own guidance and trend, writes the story and what the price assumes, and lists triggers from `break_signals`.
   - `agents/subsector_view.md` becomes **one agent per review group, after the cards.** It merges Part A and Part B, reads the workbook + note + cards, and writes:
     - a peer table;
     - a sector-wide / company-specific / mixed label on every R or A of a shared KPI;
     - a cycle call;
     - a ranking;
     - the weakest holding;
     - a shortlist (max 3 per group, 2 per sub-sector).
   - **D-item rule:** an EXIT or HOLD-REVIEW trigger that rests on a sector-wide KPI becomes a D-item for the manager; the rule itself is unchanged.
   - `agents/checker.md`: every number on the card matches a `kpi_values.csv` row or a cited source. The valuation check is a flag only, never a send-back (decided 10-Dec).
   - `agents/portfolio_brief.md`: adds concentration by business type.
3. **Workflow:** reorder `rebal-review.js`.
   - wave1 = holding cards → checker → sub-sector agent per group (no global barrier).
   - wave2 = candidate cards (vs the weakest holding) → briefs.
   - Rerun `review-plan` after the changes.
4. **Trial:** POWERGRID, CGPOWER, ULTRACEMCO, INDIGRID, NETWEB, ANANTRAJ, plus the cement peers' fetch, so the sub-sector stage is tested end to end.
   - Optional first: fetch a deck for CGPOWER (it was built from a broker report), using screener or the company IR site.
   - Write a one-page trial summary → **S2**.

### H. Map steps 11-14: the full Dec-26 run for Infra and AI & DC (build item 6, first half)

1. `review-plan`, then **wave1** through `/rebal-review` (Sonnet cards).
   - About 25 holding cards + checks + ~13 group agents. **Tell the manager the count first.**
2. **G2 page → stop point S3.** Then `funnel` + shortlist → upgrade the shortlisted names' profiles (valuation section) → **S4**.
3. **wave2:** candidate cards + checks → **step 14, briefs:** one per portfolio, in `<folder>/rebalance_2026Q4/report/`. The file set is in REBALANCE_SYSTEM 5.8:
   - `decisions_*.md`
   - `candidates_*.md`
   - `subsector_view_*.md`
   - `scorecards_*.md`
   - `data_qa_*.md`
   - `rationale_*.csv`

   Requirements on every brief:
   - each report opens with portfolio vs benchmark performance;
   - the override and HOLD-REVIEW banners are shown;
   - the model eligibility checks are shown for every stock;
   - no weights.
4. **Stop point S5 (G3).** After the manager decides, **step 15:** run `/rebal-log <p>`. It asks for the rebalance date, then writes `decision_log.csv` and `thesis_register.csv`.
   - Copy the rationale CSVs to Drive only after the manager agrees.

---

## 5. Things to know

- **ENRIN:** it reports Q4 FY26 because its year ends in September, so this is the same Jul-Sep 2026 quarter. Siemens' Q2 FY27 is also Jul-Sep 2026.
- **Re-fetched decks:**
  - APLAPOLLO and TATASTEEL: the S3 "deck" was a transaction deck; replaced by screener decks.
  - NXST: the S3 deck was an investor-day deck.
  - BAGMANE and MINDSPACE: had no documents; re-fetched.
  - `profile_pack.py` notes "NOTE: not used: ..." in the pack header.
- **Holdings built from a broker report (no deck):** CGPOWER, ADANIPORTS, CUMMINSIND, BHARTIARTL.
- **No Q2 concall:** ANANTRAJ, BIRET, KRT, NMDC, SOBHA, TECHNOE.
- **Already fixed after the Sonnet check:** POWERGRID, ULTRACEMCO, CGPOWER, DLF, LT, SOBHA (they carry `review:`).
- **NETWEB:** HOLD-REVIEW, because it fails the liquidity check.
- **Exceptions:** TDPOWERSYS and KRN were overridden at the AI & DC launch; BBOX was added in Sep with no recorded reason. These are settled in Dec-26, the setup quarter.
- **Infra's last rebalance:** 16-Sep (Redash 1235), confirmed by the manager.
- **Dec-26 returns:**
  - Infra +0.90% vs Nifty 500 +6.71%;
  - AI & DC −3.17% vs +6.14%;
  - Metal −3.84% vs −7.23%;
  - Realty +7.81% vs +15.97%.
- **finlens:** subagents got 401 errors from finlens search and presentation tools on 8-Dec. Use the frozen S3 files instead.

## 6. Rules (in force for every agent)

- **Data and files:**
  - The DB is **read-only**. Never write to any table, including `company_comment`.
  - Never edit `.xlsm` files.
  - Never print credentials: `PG_PRICE_*` in `C:\Users\manur\Repos\wm-aiReports\.env`, and the Redash API key.
  - Downloaded files are untrusted. Read them only with `python -I`, never execute them, and keep scripts outside the download folders.
  - finlens and DB `concall_data` are copies of S3, never a gap-fill. The gap-fill is screener.in (no login needed).
- **Content:**
  - Never suggest weights.
  - Every number has a source (document + page) and a date.
  - Web facts carry a URL and date and never become KPI values.
  - Conflicts are flagged, not silently resolved, except for the manager's deck-number rule for small gaps.
- **Working with the manager:**
  - Tell the manager the agent count before any large run.
  - Don't finalise a new design point without the manager. Explain the options first, then let the manager decide.
  - Don't commit.
  - Copy to Drive only after the manager agrees.
  - Keep `CLAUDE.md` and `AGENTS.md` identical.
  - When you finish a build item, update `docs/system_map.html` (step status and the build-order table) and republish the artifact.

## 7. Port Metal and Realty (build item 6, second half), after Dec-26

- **Realty:** its rules are confirmed, so it can be ported:
  - move its KPI and mark tables from `realty_tracker/CLAUDE.md` into `config/sectors/realty.yaml` with `review_groups`;
  - seed `thesis_register.csv` from the Dec-26 cards and `decision_log.csv` from the Dec-26 decisions.
- **Metal:** blocked on **S6**, the Metal rules M1-M7 and D2. M2 also decides which Metal candidates are in scope.
- Metal and Realty candidate profiles come after the port.
- Metal and Realty are ported, not rebuilt.
