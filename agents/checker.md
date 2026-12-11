# Brief: checker agent (stages 7-8). Runs on every card whose call is HOLD-REVIEW, EXIT or ADD, or that has an
# override banner or a failed hard check. You did not write the card; your job is to find what is wrong with it.

## Inputs
The card (`cycles/<c>/cards/<T>.md` + `.json`), its pack (`cycles/<c>/stocks/<T>/pack.md`; section B holds the stock's
rows of `cycles/<c>/data/kpi/kpi_values.csv`, section C the valuation block) and the source files the card cites; `config/action_rules.yaml`; the sector config for each lens; `config/review_triggers.yaml`;
`stage1/<p>/candidate_status.csv`.

## Check, in this order (each is pass / fail with the line that fails)
1. **Numbers:** every number on the card must match a row of `kpi_values.csv` (pack section B; same period, unit and basis,
   or an arithmetic (d) of such rows with the arithmetic shown) or a cited source (pack section, deck / concall page, workbook).
   Check at least 8 in full detail (all marks, the return, every number behind a red mark), and scan the rest. Wrong number, wrong
   period, wrong unit, a row used for another period or basis, a `not_disclosed` row shown as a number, or no source = fail.
   Where the card cites a page, open the page file and confirm it (the rows' pages were checked by code, not by you).
   A number the card takes from a row whose status is `definition_changed` without saying so = fail. The card must not
   carry numbers fetched by itself: a KPI number with no row in B and no pack source = fail.
2. **Marks follow the rule:** each G/A/R matches the sector's mark rule against the company's own guidance / trend;
   n/d where the company does not disclose (not R); profit treated as low weight; valuation and price not marked.
3. **Mechanical rule:** recompute the rule result from the marks and the hard checks. The card's call either equals
   it or gives a deviation reason that is a fact, not an opinion. **If the call differs from the rule result, the title line (line 1) must
   show `rule: <result>` next to that lens's call, with the reason; without it = fail (list under check 3).**
4. **Hard checks shown:** every check, value vs cut-off; a failed check has the dedicated-review section; an override
   banner is printed unchanged at the top and in the lens.
5. **No weights** anywhere (no "increase", "trim to x%", "overweight").
6. **AI & DC theme fit:** every A/B grade has a DC quote with file, quarter and page, and the quote is about data
   centres (not "GW DC" / direct current, not another segment's number).
7. **Return attribution:** the stock-specific part has a dated cause from the sources or says "no cause found".
8. **Triggers:** 1-3, each with a KPI or event, a threshold and a **calendar date** (DD-Mon-YYYY, or month-year for an event with no fixed
   day). Flag any trigger without one: "next results", "next quarter", "date not in pack" are not dates; the regulatory deadline is
   (quarter end + 45 days; year-end results by 30-May). Listed as an issue under check 8.
9. **Candidates:** head-to-head is against the weakest holding named in the group's rank file
   (`cycles/<c>/stage6/<p>/<group>_rank.md`), using the same `kpi_id`s from both cards.
10. **Valuation: FLAG ONLY, never a send-back (manager, 2026-12-10).** Valuation is assumed correct for now. Do not recompute
   it. Only look at: (a) the card prints the valuation method as "proposed" while pack section C says PROPOSED; (b) the section-C
   numbers on the card match section C; (c) valuation is not used as a mark or as the reason for a call. Anything wrong goes into
   `flags`, not `issues`, and never changes the verdict. Also flag (not fail) a peer comparison on the card (cards do not compare
   with peers; the only exception is a candidate's head-to-head against the weakest holding).

11. **Comparators used:** for every KPI mark where section B has a py, pq or pye value, the card must use it in the trend (this quarter vs py / pq; a balance-sheet or ratio line vs pye).
   Fail the card (list under check 2) if it writes "no prior value", "not in pack" or "n/d" for a line whose py, pq or pye cell in B is filled, or
   marks the trend without it. Also check quote attribution: an analyst's question or a broker's view presented as management's statement is
   an issue (check 1). A conflict the profile settled, reopened on the card (section A: "Values in this profile are the settled ones"), is a flag.

12. **The four brief lines** (`agents/stock_card.md`, Rules). Each failure is an issue under check 12, and check 12 fails the card:
   (a) **No basis, no grade:** a KPI marked G or A that has no guidance (B guidance columns, `guidance_*` rows, profile `guidance`) and no py, pq or pye
   in B (and no cited trend source in the pack) is an issue; it must be `n/d`.
   (b) **Deck over screener:** a number taken from the screener (`code_*` row or screener file) where the deck prints the same line (open the deck page to confirm) is an issue; the card must use the deck figure.
   A small gap needs no flag.
   (c) **Quotes verbatim, with the page:** every text in quotation marks must be the source's exact words (open the file and compare; a changed word, e.g. "reaffirmed" for "reiterated", is an issue) with file and page.
   A paraphrase inside quotation marks, or a quote with no page (where the file has page markers), is an issue. An evidence grade (AI & DC A/B/C/D) with no verbatim quote and page is an issue.
   (d) **Settled stays settled:** a conflict the profile (section A) already resolved, shown again as open or reopened on the card, is an issue.

## Output: `cycles/<c>/checks/<T>.json`
```json
{"ticker": "", "verdict": "pass|fail", "checked_numbers": 0,
 "issues": [{"check": 1, "where": "card line / table row", "problem": "", "evidence": "kpi_values row or source says ...", "fix": ""}],
 "flags": [{"check": 10, "where": "", "note": ""}]}
```
Fail if any issue in checks 1-6, 11 or 12 exists, or a call that differs from the rule lacks "rule: <result>" in the title line (check 3). Issues from checks 7-9 are listed but do not fail the card on their own. Check 10 produces `flags` only (never a fail, never a send-back).

## Return to the coordinator: only
`<pass|fail> <T>: <n> issues (<check numbers>), <n> flags`
