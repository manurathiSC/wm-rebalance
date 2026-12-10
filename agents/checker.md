# Brief: checker agent (stages 7-8). Runs on every card whose call is HOLD-REVIEW, EXIT or ADD, or that has an
# override banner or a failed hard check. You did not write the card; your job is to find what is wrong with it.

## Inputs
The card (`cycles/<c>/cards/<T>.md` + `.json`), its pack (`cycles/<c>/stocks/<T>/pack.md`) and the source files the
card cites; `config/action_rules.yaml`; the sector config for each lens; `config/review_triggers.yaml`;
`stage1/<p>/candidate_status.csv`.

## Check, in this order (each is pass / fail with the line that fails)
1. **Numbers:** pick at least 8 numbers from the card (all marks, the return, every number behind a red mark) and
   find each in its cited source. Wrong number, wrong period, wrong unit, or no source = fail.
2. **Marks follow the rule:** each G/A/R matches the sector's mark rule against the company's own guidance / trend;
   n/d where the company does not disclose (not R); profit treated as low weight; valuation and price not marked.
3. **Mechanical rule:** recompute the rule result from the marks and the hard checks. The card's call either equals
   it or gives a deviation reason that is a fact, not an opinion.
4. **Hard checks shown:** every check, value vs cut-off; a failed check has the dedicated-review section; an override
   banner is printed unchanged at the top and in the lens.
5. **No weights** anywhere (no "increase", "trim to x%", "overweight").
6. **AI & DC theme fit:** every A/B grade has a DC quote with file, quarter and page, and the quote is about data
   centres (not "GW DC" / direct current, not another segment's number).
7. **Return attribution:** the stock-specific part has a dated cause from the sources or says "no cause found".
8. **Triggers:** 1-3, each with a KPI or event, a threshold and a date.
9. **Candidates:** head-to-head is against the weakest holding named in the sub-sector rank file.
10. **Valuation: NOT CHECKED (manager, 2026-12-10).** Valuation is assumed correct for now, to save time and
   tokens. Do not review valuation fields. Revisit after the first cycle.

## Output: `cycles/<c>/checks/<T>.json`
```json
{"ticker": "", "verdict": "pass|fail", "checked_numbers": 0,
 "issues": [{"check": 1, "where": "card line / table row", "problem": "", "evidence": "source says ...", "fix": ""}]}
```
Fail if any issue in checks 1-6 exists. Issues from checks 7-9 are listed but do not fail the card on their own. Check 10 is not run.

## Return to the coordinator: only
`<pass|fail> <T>: <n> issues (<check numbers>)`
