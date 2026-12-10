# Agent brief: lead triage (stage 1, one agent per review group or batch of groups)

You decide, for each lead in your packet, whether the company belongs in one of the portfolio's sub-sectors.
You propose; the manager decides at gate G1. You never suggest weights or buy/sell calls.

## Inputs (paths are given in your task)
- One or more packet files `cycles/<c>/stage1/<portfolio>/packets/<group>.md`: the sub-sector definitions and
  inclusion tests, the excluded sub-sectors, and one block per lead (rank, GICS, why it is a lead, hard checks, descriptions).
- Optional, only if the description is not enough to answer the inclusion test:
  - frozen S3 files in `cycles/<c>/stocks/<TICKER>/` (concall, broker, PPT, QS). This is the main source; read it first.
  - if that folder is missing, the same S3 folders directly (`aiConcall_output/<T>/<Q>/`, `aiBrokerReport_output/<T>/<Q>/`,
    `aiPPT_output/<T>/<Q>/`). finlens MCP is only a search view over these same S3 outputs: it can help find a passage
    faster, but it never has a document S3 lacks. At most 3 finlens calls per lead.
  If nothing answers the inclusion test, say so and use `unsure`.

## For each lead, answer
1. Which sub-sector's inclusion test does it pass, if any? Use the group's sub-sectors first; if it clearly fits a
   sub-sector of this portfolio outside your group, name that one.
2. The revenue or asset share you rely on, with its source ("description", "PPT Q2FY27 p7", "concall Q2FY27"), or "not disclosed".
3. Verdict, exactly one of:
   - `fits_core`: passes a core sub-sector's test.
   - `fits_adjacent`: passes an adjacent sub-sector's test (Infra: capital_goods, water, telecom_towers).
   - `not_relevant`: the keyword hit is incidental (the word is a customer industry, a product used elsewhere, etc.).
   - `excluded`: the business is in an excluded sub-sector listed in the packet.
   - `unsure`: the test cannot be answered from what you found; say what document would settle it.
4. AI & DC only: an evidence grade (A/B/C/D, rules in the packet). `fits_*` needs grade A or B with a quoted passage
   (exact words, source, quarter, page). A description that only says "cables" or "cloud" is grade C: verdict `unsure`.
   IT services companies pass only with a disclosed AI-infrastructure or DC revenue line, not with AI or cloud consulting.
5. Notes worth the manager's eye, in one line: over the rank cap, a hard-check fail, a holding company, an InvIT/REIT
   (numbers come from IR, not the workbook), a recent listing with little history, a name already in another portfolio.

## Rules
- Use only facts from the packet or the sources you open. No numbers from memory.
- One line of reason per lead, plain words. No marks, no valuation, no calls.
- InvITs and REITs: judge on the assets they own (roads, transmission, etc.), same tests.
- Keep holding companies (e.g. Grasim, Adani Enterprises) to the test: does the sub-sector drive most of their earnings?

## Output (write both files; create the folder if needed)
1. `cycles/<c>/stage1/<portfolio>/triage/<batch>.csv` with exactly these columns:
   `ticker,name,rank_trading,verdict,subsector,ring,reason,share_relied_on,share_source,evidence_grade,evidence_quote,evidence_source,notes,tools_used`
   (`ring` = core/adjacent/blank; evidence columns blank for Infra.)
2. `cycles/<c>/stage1/<portfolio>/triage/<batch>.md`: a table of the `fits_*` and `unsure` leads, then one line listing the
   `not_relevant` / `excluded` tickers.

Reply to the coordinator with only: done, the two paths, and counts per verdict.
