# Handoff: stock profiles (written 2026-12-10)

For: a fresh agent or session that takes over the stock-profile work. Read this file first, then the files it names. Don't re-read the long design history unless a step needs it.

## Where things stand
- **Design:** `docs/DESIGN_revision_stock_first_2026-12-09.md` (section 7a holds the manager's answers). Map: `docs/system_map.html`, published as the artifact "Rebalance system map" (slug efeadc1a-6b6d-45d7-b455-ef3844c812b2, last version 1796887661-ef91, published 10-Dec).
- **Terms:**
  - stock profile = how to judge the stock (lasting), `config/stock_profiles/<T>.yaml`;
  - KPI values = this quarter's numbers;
  - sub-sector workbook = all peers' numbers together;
  - stock card = this quarter's verdict (holdings + shortlist only).
- **Scope (unique tickers, Dec-26):**
  - holdings 25: profile, manager approves;
  - can be added 83 (68 eligible + 15 overridden): profile, no approval;
  - blocked 28: memory draft only;
  - shortlist ~15–20: upgraded at the candidates step.
  - Lists for Infra and AI & DC are in `cycles/2026Q4/stage1/<p>/candidate_status.csv`. Metal and Realty holdings and candidates are in their portfolio folders. Reconcile the totals to 25 / 83 / 28.
- **Tests done** (folder `cycles/2026Q4/profile_memory_test/`):
  - `results.md`: memory drafts get the kind of business right but miss what is changing now.
  - `check_<T>.md`: full Opus checks, the ground truth for 6 names (GRASIM, LT, KRN, CEIGALL, ESDS, BIRLACORPN).
  - `haiku/<T>.yaml` + `haiku_results.md`: Haiku with ONE document. 0 invented numbers in 78 checked, 2–3 wrong; 40 of 45 KPIs found. The biggest current fact was in the concall for 4 of 6 names. Valuation reasoning was weak.

## Decided with the manager (2026-12-10)
1. **Profile input:**
   - the company deck for the latest quarter; if there is none, the latest broker report;
   - PLUS the concall summary files: S3 `concall/<Q>/` OverallSummary, Pos, Neg, Plan;
   - not the full transcript, where the summaries exist.
2. **Haiku writes the facts section:** business type, template fit, segments as reported, KPIs with where each is disclosed (page), guidance, current big facts, and corrections to the memory draft. Every fact carries a page.
3. **Valuation is a separate section,** only for holdings + shortlist. It is set by the manager or a stronger model, never by Haiku.
4. **Run method: option (b),** Claude Code subagents with `model: haiku`, about 3 stocks per agent. There is no API script.
   - Cost is about 60k subagent tokens per stock. This counts toward the manager's weekly limit (81% left on 2026-12-10).
   - Keep the coordinating session small; use Sonnet, not Opus, for any helper agent.
5. **Web search** ($10 per 1,000 searches) has two uses:
   - (a) last fallback when a stock has no deck, broker report or concall;
   - (b) one "anything big since the document date?" check per stock.
   - Web facts carry a URL and date and are marked `source: web`. They never become KPI values.
   - Before searching, check `stocks/<T>/news_since_<date>.json`, which is already pulled for many names and may cover (b) for free.

## Screener-only concalls (decided 2026-12-10)
- Anything fetched from screener.in (e.g. KRN) has **no summary files**, only `screener/<Q>/transcript_*.txt`.
- The manager's decision: give Haiku the **full transcript** directly. It is cheap for Haiku, and no separate summary pass is needed.
- Reading order for the profile: (1) deck, (2) broker report if there is no deck, (3) concall (S3 summary files where they exist, else the full screener transcript). The concall is read alongside the deck, not only when the deck is missing.

## Other open items (the manager's 2026-12-10 screenshot of the map's Open list), picked up at the step that needs them
- Sub-sector workbook: the six parts as CSVs plus one Excel file per sub-sector for the manager to open. Needed at build step 7 (sub-sector workbook).
- Checker's valuation check: only flag it in the first cycle, don't send the card back. Needed at the card trial.
- Metal action rules (M1–M7, D2 on ASM): answer before Metal moves onto this line.

## Next steps (agreed order)
1. Record decisions 1–5 in the design doc section 7a and in `docs/system_map.html`:
   - the profile card;
   - the Settled list;
   - the Open list: remove "which model"; add "transcript-only names" and "web search role".
   - Republish the map with list_files, then publish_files using base_version 1796825775-8d85.
2. **Coverage count, code only.** For each of the 25 + 83 tickers, record:
   - whether there is a deck for the latest quarter, from S3 (`stocks/<T>/ppt` or the S3 pull) or the screener gap-fill;
   - whether there is a broker report (`stocks/<T>/broker/<Q>/`);
   - whether there are concall summaries (S3 `concall/<Q>/`), only a screener transcript (with its estimated tokens), or none;
   - whether there is a news file.

   Run `python -I rebal.py gapfill --cycle 2026Q4 --tickers ...` for names not yet pulled; it downloads only and never executes files. Output `cycles/2026Q4/profiles/coverage.csv` + a one-screen summary.
3. **Write the brief** `agents/stock_profile.md`: the Haiku prompt + YAML schema. The schema is the `haiku/<T>.yaml` field list without valuation, plus `sources_used`. Build in guards for the slips the test found (see `haiku_results.md` "Failure types"):
   - quarter vs half-year figures;
   - the `--- page N ---` marker, not the printed slide number;
   - flag totals that don't add up;
   - "not in document" ≠ "does not exist";
   - "changed" only when comparing on the same base;
   - say which document each fact came from;
   - for each business found, give it a line.
4. **Pilot:** rerun the same 6 names with the new inputs, using Haiku in 2 agents. Score against `check_<T>.md` with one Sonnet scorer, writing `haiku_v2_results.md`. Pass means:
   - KRN data-centre share (~36%) and GRASIM renewables appear where the concall summary has them;
   - 0 invented numbers.
5. Run the 25 holdings, then send them to the manager for approval. Then the 83 names that can be added.
6. Valuation section for holdings + shortlist.
7. Then build: the quarterly KPI fetch, the sub-sector workbook, and the trial on POWERGRID, CGPOWER, ULTRACEMCO, INDIGRID, NETWEB, ANANTRAJ.

## Rules (from repo CLAUDE.md, still in force)
- DB read-only.
- Never edit `.xlsm`.
- Never print credentials.
- Read downloaded files only with `python -I`, never execute them.
- finlens = S3 copy, never a gap-fill (screener.in is).
- Never suggest weights.
- Every number has a source and a date.
- Tell the manager the agent count before a big run.
- Don't finalise a design point without the manager.
- Don't commit.
