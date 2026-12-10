# Design revision: stock first, fixed fetch, inference later

- **Date:** 2026-12-09.
- **Revises:** `docs/DESIGN_learning_into_agent_workflow.md` (sections 4.2, 5.2, 6 and 9). Everything not named here stays as written.
- **Depends on:** `docs/HANDOFF_net_debt_pe_median_2026-12-09.md`, which is still done first.
- **Status:** for the manager's review. Nothing is built yet.

---

## 1. The change in one paragraph

**The stock is where analysis happens.** Each stock has one profile that fixes four things:
- its business type;
- how it is valued;
- which KPIs matter;
- which signals would break the case.

**Fetching is a fixed job each quarter.** Because the KPI list is known in advance, every quarter we fetch the same numbers for holdings and their main peers into one table. Code does it, or a fill-the-form extraction step; no judgement is involved.

**Each stage then does one kind of thinking:**
- A stock card judges one stock against its own guidance.
- The sub-sector stage draws conclusions across stocks: sector-wide or company-specific, where the cycle is, and the ranking.
- The portfolio stage draws conclusions across sub-sectors and makes the decisions.

**Business types and sub-sectors stop holding the knowledge.** A business type is a template for a new profile; a sub-sector is a comparison group.

---

## 2. The new order

```
 BEFORE THE QUARTER     stock profiles (config/stock_profiles/<T>.yaml)   <- set once, changed only when the business changes
        |
 STAGE 5  FETCH         code: screener quarterly P&L, DB debt/EPS, workbook, computed valuation metrics
 (fixed job)            extract: the profile's KPIs + guidance from the frozen PPT / concall (fill a form, cite the page)
        |               -> cycles/<c>/data/kpi/kpi_values.csv   (stock x KPI x quarter, value, source, date)
        |               -> code checks every extracted value appears on the cited page
 STAGE 7  STOCK CARD    one stock: marks vs its own guidance and trend; narrative; what the price assumes
 (judge one)            reads its pack + its rows of kpi_values.csv; fetches nothing
        |
 STAGE 6+8  SUB-SECTOR  across stocks: peer table, "sector-wide / company-specific / mixed" for every R or A
 (infer across)         on a shared KPI; cycle call; ranking; weakest holding; shortlist
        |
 STAGE 9  PORTFOLIO     across sub-sectors: decisions (marks + attribution), theme coverage, concentration
 (decide)               by business type, conflicts as D-items for the manager
```

**What moves from today's build (2026-12-09):**
- **KPI extraction leaves the stock card** and moves into stage 5. It now covers peers as well as holdings.
- **The sub-sector view runs after the cards, not before.** Its Part A (view) and Part B (rank) become one agent per review group. That saves 13 agents in wave 1.
- **Candidate cards in wave 2 get cheaper,** because shortlisted peers already have their KPI rows.

---

## 3. The stock profile

**Location:** `config/stock_profiles/<TICKER>.yaml`, one file per stock.
- A stock in two portfolios (e.g. KEI in Infra and AI & DC) has one profile. What differs by portfolio stays in the sector yaml (theme fit, role).

**Lifecycle:**
- **New stock:** code writes a draft from its sub-sector's shared KPIs and its business type's template (`rebal.py profiles --draft`).
- **Confirmation:** a person or an agent confirms the draft. Confirmed profiles are needed for holdings and shortlisted names; peers can stay on the draft.
- **Change:** only when the business changes, with a dated line in `changed:`.
- **Each cycle:** code freezes the resolved profile into `cycles/<c>/stocks/<T>/profile.yaml`, so every card can be traced to the profile it used.

```yaml
# config/stock_profiles/ULTRACEMCO.yaml
ticker: ULTRACEMCO
status: confirmed            # draft | confirmed
confirmed: {by: manager, date: 2026-12-xx}
business_type: commodity_converter
valuation:
  primary: [ev_ebitda_ttm, pe_on_5y_avg_eps, ltm_vs_5y_avg_eps]   # computed by code (valuation_metrics.yaml)
  cross_check: [ev_per_tonne]
  not_used: ["pe_ltm alone (flatters at a margin peak)"]
kpis:                         # the fixed fetch list
  - {id: volume_growth,    kind: shared, unit: "% YoY", where: "PPT operational highlights", guidance: "FY volume growth guide"}
  - {id: ebitda_per_tonne, kind: shared, unit: "Rs/t",  where: "PPT", guidance: "target Rs/t"}
  - {id: utilisation,      kind: shared, unit: "%",     where: "PPT, concall"}
  - {id: cost_per_tonne,   kind: shared, unit: "Rs/t",  where: "PPT (power and fuel)"}
  - {id: capacity_added,   kind: own,    unit: "MTPA",  where: "PPT", guidance: "capacity plan by FY"}
  - {id: india_cements_integration, kind: own, unit: "text + utilisation", where: "concall"}
break_signals: ["EBITDA/t below peers' median two quarters running", "capacity plan cut or delayed"]
changed: ["2026-12-09 draft from cement template"]
```

**Why profiles beat a sub-sector KPI list,** using the Metal pipes sub-sector:

| | APL Apollo | Welspun Corp |
|---|---|---|
| Business type | `spread_processor` (buys coil, sells branded tubes) | `order_book_contractor` + `holdco_sotp` |
| Primary valuation | P/E and EV/EBITDA with ROCE | Sum of the parts; order-book cover |
| Own KPIs | volume vs guide, EBITDA a tonne, value-added share, inventory gain/loss | order book, execution vs revenue guide, US margins locked in |
| Shared with the sub-sector | volume growth | none really, so it is compared on marks and "price assumes" only |

**What `kind` means:**
- **`shared`:** the KPI is defined the same way across the sub-sector and is read against peers at the sub-sector stage.
- **`own`:** the KPI is read only against the company's own guidance.

---

## 4. The fixed fetch (stage 5)

**Output:** `cycles/<c>/data/kpi/kpi_values.csv`, with one row per stock × KPI × quarter. Columns:

| Column | Holds |
|---|---|
| `ticker`, `kpi_id`, `period` | which stock, which KPI, which quarter |
| `value`, `unit` | the number |
| `basis` | consolidated or standalone |
| `guidance_value`, `guidance_period` | the company's own guidance |
| `source_file`, `page`, `source_date` | where the number came from |
| `method` | code or extract |
| `status` | `ok` / `not_disclosed` / `not_found` / `definition_changed` |
| `note` | free text |

**Who fills it:**
- **Code:** P&L lines (screener quarterly, already built), debt and EPS (DB freeze from the handoff), the workbook, and the computed valuation metrics.
- **Extraction step:** operating KPIs and guidance from the frozen S3 files (PPT first, then the concall, then the screener gap-fill copy).
  - Each agent gets a fixed form: "for each stock, fill these rows from these files and give the page". It makes no judgement.
  - "Not disclosed" is a valid answer; a guess is not.
  - It uses a cheaper model, with about 5 stocks per agent.
- **Check, by code:** the extracted value (or its rounding) must appear in the text of the cited page. A row that fails goes back once, then is marked `not_found`.

**Scope per sub-sector:**
- every holding;
- the top 8 un-held names by market cap;
- any name already in the funnel's default shortlist.

The scope is an estimate, to be counted at build:
- **Stocks:** about 100 across Infra and AI & DC.
- **Extraction agents:** about 20 for the first quarter. Later quarters re-use the `where` hints, so they should get faster.

---

## 5. What each judging stage does now

| Stage | Reads | Writes | Does not |
|---|---|---|---|
| 7 Stock card | pack, its own rows of `kpi_values.csv`, profile, lens | marks vs own guidance and trend; narrative; "what the price assumes"; triggers from the break signals | fetch numbers; compare with peers |
| 6+8 Sub-sector | all cards in the group, `kpi_values.csv` for the group, computed metrics, macro | peer table per shared KPI; a sector / company / mixed label on every R or A of a shared KPI; cycle call; ranking; weakest holding; shortlist | re-mark a stock |
| 9 Portfolio | cards, sub-sector outputs | decisions with marks + attribution side by side; concentration by business type; conflicts as D-items | suggest weights |
| Checker | card + `kpi_values.csv` | every number on the card matches a row in the table or a cited source | |

**`config/action_rules.yaml` is unchanged.** When an EXIT or HOLD-REVIEW trigger rests on a KPI that the sub-sector stage labels sector-wide, the portfolio brief raises it as a D-item for the manager. It does not change the rule.

---

## 6. Revised build order

| Step | Work | Depends on |
|---|---|---|
| 0 | Net-debt and `pe_median` handoff | none |
| 1 | `config/valuation_metrics.yaml` + `lib/rebal/valuation.py` (as in the original design, 4.1) | 0 |
| 2 | `config/business_types.yaml` as templates, adding `spread_processor` and `property_developer`; `kind: shared` marked on sector-yaml KPIs | none |
| 3 | `config/stock_profiles/` + `rebal.py profiles --draft`. Drafts for every Infra and AI & DC holding and its scope peers; **manager confirms the holdings' profiles** | 2 |
| 4 | Stage 5 fetch: `rebal.py kpi-fetch` (code part), the extraction brief `agents/kpi_extract.md` and its workflow step, and the page check | 1, 3 |
| 5 | Packs read `kpi_values.csv`, the computed block and the profile; briefs edited (`stock_card.md` loses extraction; `subsector_view.md` becomes one post-card agent); `rebal-review.js` re-ordered | 4 |
| 6 | Trial on one stock per type: POWERGRID, CGPOWER, ULTRACEMCO, INDIGRID, NETWEB, ANANTRAJ, plus the cement peers' fetch, so the sub-sector stage is tested | 5 |

Metal and Realty move onto this in the porting step (system step 6). APL Apollo and Welspun are the test of the profiles.

---

## 7a. Manager's answers (2026-12-09)
- **Q1 (one profile per stock):** yes. A profile can hold whatever matters for the stock.
- **Q3 (sub-sector stage after the cards):** yes, and the sub-sector agent gets its **own workbook and context**. Its contents and format are to be agreed; see `docs/system_map.html`.
- **Q4 (sector-wide exit trigger):** a D-item for the manager; the rule is unchanged.
- **Q5 (holding profiles):** an agent drafts them and the manager approves in one sitting.
- **Grasim:** valued as separate businesses through its profile, without the cement P/E-on-5y measure.
- **Q6a and Q6b are dropped.** The valuation measures (including P/E on 5-year average EPS) are chosen per stock in the profile. A business-type default is only the starting draft and is reviewed in Q5.
- **Q2 (profile and fetch scope), decided later on 9-Dec:** counted on the Dec-26 universe (Infra + AI & DC, unique tickers):

  | Layer | Count | Profile | Quarterly KPI fetch | Card |
  |---|---|---|---|---|
  | Holdings | 25 | full, manager approves | yes | yes |
  | Can be added (eligible 68 + manager override 15) | 83 | draft checked against company documents | yes (ranking and peer comparison need it) | no; a row in the sub-sector workbook |
  | Blocked by a hard check | 28 | memory draft only | no (DB numbers only) until the check clears | no |
  | Shortlist (from the 83) | ~15–20 | upgraded, manager approves at the candidates step | already fetched | candidate card |

  This replaces section 4's "holdings + top 8 by market cap + default shortlist". The recommendation limit (shortlist, max 3 per review group, 2 per sub-sector) is separate and unchanged.
- **First drafts from model memory (agreed 9-Dec):** a profile's first draft may come from model memory, marked `source: memory, status: unverified`. An agent then checks it against the company's latest deck and concall, line by line (confirmed / changed, with page). Memory never supplies a number, a card line, the ranking or the shortlist. It is used once per stock; later changes come from documents. The manager sees a one-page list of names whose template only partly fits or does not fit.
  - **Test (done 9-Dec):** six memory drafts were written before any document was read (GRASIM, LT, KRN, CEIGALL, ESDS, BIRLACORPN) and checked by independent agents; files in `cycles/2026Q4/profile_memory_test/results.md`.
    - Claims: 17 confirmed, 12 partly, 1 wrong, 5 outdated, 1 not in documents (36 in all). 62 front-page items were missed.
    - The biggest current fact was missing in 5 of 6 names: ESDS's USD 1.25 bn GPU contract, KRN's data-centre share (~36%), CEIGALL's move into transmission and solar, L&T's segment re-cut, Grasim's pulp write-off and renewables.
    - **Consequences:**
      - The profile check is a full read of the deck and concall, not a confirm-the-draft pass.
      - Memory supplies no guidance or capacity number.
      - The quarterly fetch agent flags "profile may be stale" when the deck shows a new segment, acquisition, contract or re-cut.
      - The first-quarter check costs about 85-90k agent tokens per stock on the session model. Haiku with one document: about 60k subagent tokens per stock, 0 invented numbers in 78 checked, 40 of 45 KPIs found; see `cycles/2026Q4/profile_memory_test/haiku_results.md`. Method decided 10-Dec (below).
  - **Coverage found:** S3 had no Sep-26 deck for any of the four non-held test names; screener.in filled CEIGALL, ESDS (and GRASIM earlier); Birla Corp posted no deck (concall only). The fetch for the 83 will lean on the screener.in gap-fill.
- **Profile method (decided 10-Dec):**
  - **Input:** the latest-quarter company deck; the latest broker report if there is no deck. Plus the concall: S3 `concall/<Q>/` OverallSummary, Pos, Neg, Plan where they exist.
  - **Screener-only concalls** (e.g. KRN) have no summary files: Haiku reads the full `screener/<Q>/transcript_*.txt`. No separate summary pass.
  - **Reading order:** deck, then broker report (if no deck), then concall. The concall is read alongside the deck, not only when the deck is missing.
  - **Haiku writes the facts section:** business type, template fit, segments as reported, KPIs with the page where each is disclosed, guidance, current big facts, corrections to the memory draft. Every fact carries a page.
  - **Valuation is a separate section,** only for holdings + shortlist. Set by the manager or a stronger model, never by Haiku.
  - **Run:** Claude Code subagents with `model: haiku`, about 3 stocks per agent; no API script. About 60k subagent tokens per stock, counted against the manager's weekly limit. Keep the coordinating session small; Sonnet for any helper agent.
  - **Web search** ($10 per 1,000 searches):
    - (a) last fallback when a stock has no deck, broker report or concall;
    - (b) one "anything big since the document date?" check per stock.
    - Web facts carry a URL and date, marked `source: web`; they never become KPI values.
    - Check `stocks/<T>/news_since_<date>.json` first; it may cover (b) for free.
- **Words (fixed 9-Dec):** stock profile = how to judge the stock (lasting); KPI values = this quarter's numbers; sub-sector workbook = all peers' numbers together; stock card = this quarter's verdict, for holdings and shortlisted names only.
- **Decided 10-Dec:**
  - Sub-sector workbook: the six parts, as CSVs plus one Excel file per sub-sector. Approved.
  - Checker check 10 (valuation) is dropped. Valuation is assumed correct for now; revisit after the first cycle.
  - Profiles now for: Infra + AI & DC holdings 25 and can-add 83, plus the 24 Metal & Realty holdings. Metal and Realty candidates come later.
  - **Sub-sector note** (agreed 10-Dec): one lasting note per sub-sector, about 28 in all (Infra 15, AI & DC 9, Metal 6, Realty ~3). AI & DC layers that are also Infra sub-sectors reuse the Infra note and add a DC section.
    - The nine sections:
      - what it is and how it makes money;
      - the 3-5 KPIs that matter and why;
      - the cycle (drivers, how to read the phase, current reading);
      - valuation (main method, cross-check, what not to use, normal range);
      - ranking and filters;
      - red flags and traps;
      - hypothesis template;
      - macro to watch with sources;
      - what changed this quarter.
    - Built by 4 Sonnet agents (one per portfolio). They assemble the existing LEARN guide sections and sector config, use the members' profiles, and mark new content "proposed".
    - The manager approves only the valuation method and the ranking rule per note.
    - Timing: after the holdings profiles, before the sub-sector workbook.
    - Ranking: on fundamentals, with valuation shown beside it, never as a mark (the standing rule; the manager can change it).
- **Still open:**
  - **OPEN POINTER, the Metal rules (M1-M7 in `metal_tracker/PLAN.md`, D2 on ASM):** parked 10-Dec. Resolve before Metal moves onto this line. Note that M2 (theme boundary) also decides which Metal candidates are in scope.
  - Web search use: confirm in pilot.

## 7. Decisions for the manager (as first asked)

1. **Profiles per stock**, with business type and sub-sector as templates only. Approve?
2. **Peer scope for the fetch:** holdings + top 8 by market cap + the default shortlist. Is 8 right?
3. **Sub-sector stage after the cards** (one agent per group), not before. Approve?
4. **Sector-wide attribution on an EXIT trigger:** a D-item for you, with the rule unchanged (proposed). Or should the rule change?
5. **Who confirms holding profiles:** you directly, or an agent drafts and you approve in one sitting (proposed)?
6. **Open items still carried from the original design, section 10:**
   - which sub-sectors opt in to P/E on 5-year average EPS;
   - the default metrics per type;
   - check 10 as an issue rather than a fail.
