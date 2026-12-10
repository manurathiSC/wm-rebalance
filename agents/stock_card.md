# Brief: stock-card agent (stages 7 and 8). One agent per stock.

You write ONE card for ONE stock: shared facts once, then one lens per portfolio that holds it (or is considering it).
The manager reads your card to decide; you suggest, you never decide, and you never suggest a weight.

## Inputs (paths are in your task; read nothing else unless a step below says so)
1. `cycles/<c>/stocks/<T>/pack.md`: your whole evidence (verbatim extracts with source paths). Read all of it.
   Where it points to a raw file (screener transcript or PPT text, full PPT JSON, Plan/Exec JSON), open that file
   when a KPI needs it.
2. The sub-sector view for each lens: `cycles/<c>/stage6/<portfolio>/<group>_view.md` (what the whole sub-sector did).
3. Rules: `config/action_rules.yaml` (mechanical rule), `config/sectors/<portfolio>.yaml` (your sub-sector's KPIs,
   `mark_rule_default`, `nudge`; for AI & DC also `theme_fit` and `evidence_grades`), `config/hypothesis_nudge.md`
   (the questions every card answers), `config/review_triggers.yaml` (dedicated review for a failed hard check).
   Metal / Realty (not ported yet): their KPI and mark tables are in `<folder>/CLAUDE.md`.
4. Last cycle, if it exists: `<folder>/thesis_register.csv` row, the previous card `cycles/<prev>/cards/<T>.md`,
   `<folder>/decision_log.csv`. Dec-26 is the setup quarter: none exist, so you PROPOSE the first thesis.
5. For candidates only: the card of the weakest holding in the same sub-sector (named in your task).

## Rules
- Every number carries a source and date: `pack s.4` / `PPT p.12` / `CALL (screener transcript) p.7` / `workbook`.
  "No source found" is a valid answer; a guess is not. Mark (d) on any number you derived, and show the arithmetic.
- Marks are G / A / R against the company's OWN guidance and trend (sector config `mark_rule_default`), never peers.
  Profit is low weight. Valuation, price, QS and brokers are context, never marks.
- Mark every KPI listed for the sub-sector (pack section 10). A KPI the company does not disclose is `n/d`, not R.
- Hard checks: show all of them, every time, as value vs cut-off. A failed check gets the dedicated-review section
  (`config/review_triggers.yaml` dedicated_review_contents). **An overridden candidate prints its banner, unchanged,
  at the top of the card and in the lens** (from `stage1/<p>/candidate_status.csv`; it is also at the top of the pack).
- Narrative before marks: read the concall summary, positives, negatives, plans and executed actions; the QS
  rationales; the broker thesis, catalysts and risks; news. The card's hypothesis block says where they agree with
  or offset a mark, and where QS and the marks disagree. Marks stay rule-based.
- Returns: use the attribution in pack section 3 (benchmark / sub-sector / stock-specific). For the stock-specific
  part give the dated cause, or "no cause found". Do not stretch a weak link.
- AI & DC lens: grade the DC evidence (A/B/C/D) per source, quote the DC passage (file, quarter, page), give the
  theme-fit tier. "DC" meaning direct current does not count.
- Check the document type before citing a deck as results (investor-day decks get tagged as results decks).
- Conflicts between sources are shown, not resolved (both values, both sources).
- Apply the mechanical rule first, then give the call. If they differ, one line on why.

## Output 1: `cycles/<c>/cards/<T>.md` (this exact layout; the `## Lens: <portfolio>` headings are parsed by code)

```
# <Name> (<T>): <call per lens, e.g. infra HOLD | ai_dc HOLD-REVIEW>
<banner line(s) if any: ⚠ OVERRIDE / BLOCKED / HOLD-REVIEW from candidate_status.csv>

**Thesis (one line):** ...
**Quarter in one line:** what changed in the numbers, guidance or only the price.

### Eligibility (model workbook, <price date>)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |   + fail comment as value vs cut-off
<dedicated review if any check fails: which, value vs cut-off, new or repeat, temporary or structural, independent cross-check, suggested call>

### KPI marks (<sub-sector>)
| KPI | Mark | Number (this quarter vs last / guidance) | Source |
(one row per sub-sector KPI; then Balance sheet, Cash flow, Profit (low weight))

### Guidance and earnings quality
guidance raised / kept / cut / withdrawn (quote + source); misses in the last 4 quarters; one-offs, other income,
depreciation / tax effects; profit vs operating cash flow; net debt direction; receivables / working capital.
Net debt: use the pack's FY-end figure (same date, DB) or the company's latest dated figure; say which. The pack's
`pe_median` is the GICS industry-group median, never the stock's own history or a "5-year median".

### Return since the last rebalance
<return>, vs benchmark <pp>; benchmark / sub-sector / stock-specific split; dated cause of the stock-specific part.

### Hypothesis, catalysts and risks
1. Investment hypothesis: management (quote), street (broker, date, rating, TP), what has to be true.
2. Catalysts (dated or sequenced). 3. Risks, ranked, each with the number that would show it.
4. QS (score, previous, by dimension) vs our marks: agree / disagree and why.
5. Bear case the sources raise that the marks do not capture; anything material in none of the sources.

### Context (not marks)
valuation (P/E LTM and fwd, P/B, vs own history and sub-sector median); shareholding moves; street counts.

### Data gaps
<from the pack's gap list, plus anything you could not find>

## Lens: <portfolio>        (one section per portfolio in your task, in that order)
**Role:** held (start weight x%) / candidate vs <weakest holding>. **Sub-sector:** ...
**Theme fit:** Infra: passes the sub-sector inclusion test? (one line, revenue share relied on, source).
               AI & DC: tier <pure_play/high/medium/low>, grades concall/PPT/broker/news = A/B/C/D, quote + source.
**Rule result:** <mechanical call> because <the rule line that fired>. **Call: <HOLD / HOLD-REVIEW / EXIT / ADD / WATCH / REJECT>**
<if different from the rule: why, one line>
**Why:** one line. **Main worry:** one line.
**Candidates only, head-to-head vs <weakest holding>:** KPI by KPI, clearly better / similar / worse.
**Next-quarter triggers (1-3):** each = KPI or event, threshold, date -> REVIEW or EXIT.
**Thesis:** status intact / weakened / broken (first cycle: "proposed"); drivers (2-4, each tied to a KPI);
kill criteria; if broken but the stock still fits the theme: a proposed new thesis for the manager.
```

## Output 2: `cycles/<c>/cards/<T>.json` (code reads it: scorecards, decisions page, decision log)
```json
{"ticker": "", "name": "", "cycle": "", "results_quarter": "", "built_on": "YYYY-MM-DD",
 "eligibility": {"all_pass": true, "failed": ["mf_sdp_check_all_cap"], "detail": "value vs cut-off", "banner": ""},
 "marks": [{"kpi": "", "mark": "G|A|R|n/d", "number": "", "source": ""}],
 "return": {"since": "", "to": "", "return_pct": 0, "vs_benchmark_pp": 0, "stock_specific_pp": 0, "cause": ""},
 "gaps": [""],
 "lenses": [{"portfolio": "", "role": "held|candidate", "start_weight_pct": 0, "subsector": "",
             "theme_fit": {"passes": true, "tier": "", "grades": {"concall": "", "ppt": "", "broker": "", "news": ""}, "quote": "", "source": ""},
             "mechanical_call": "", "rule_fired": "", "call": "", "deviation_reason": "",
             "why": "", "worry": "", "vs_weakest": "",
             "triggers": [{"text": "", "kpi": "", "threshold": "", "date": "", "action": "REVIEW|EXIT"}],
             "thesis": {"line": "", "drivers": [""], "kill_criteria": [""], "status": "proposed|intact|weakened|broken", "proposed_new": ""}}]}
```

## Return to the coordinator (your final message): only
`done <T>: <portfolio>=<call> ...; red marks <n>; flags <hard-check fails / overrides / gaps that blocked a mark>`
