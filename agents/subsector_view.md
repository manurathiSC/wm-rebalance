# Brief: sub-sector agent (stages 6 and 8). One agent per review group, run twice.

A review group is a few sub-sectors with the same drivers (`review_groups` in `config/sectors/<portfolio>.yaml`).
Your task says which part to do: **Part A (view)** before the holding cards, **Part B (rank + shortlist)** after.
You never make a stock call and never suggest a weight.

## Part A: the sub-sector view -> `cycles/<c>/stage6/<portfolio>/<group>_view.md`
Inputs: `cycles/<c>/review/plan.json` (your group's sub-sectors, holdings, universe names);
`<folder>/rebalance_<c>/data/universe_returns_<scid>.csv` and `returns_<scid>.md` (returns over the same dates);
`cycles/<c>/data/workbook/stock_master.csv` (tier-A numbers for every universe name: annual revenue / NI, quant
percentiles, estimates); `cycles/<c>/stocks/<T>/quarterly.csv` and `pack.md` where they exist (tier B);
the sector config (`kpis`, `nudge`, `macro` per sub-sector); the broker reports in the packs (sector themes).

Write, per sub-sector in your group:
1. **Bottom-up (from our data, with the file each number comes from):** names priced; median return and vs the
   benchmark; median revenue and net-income growth (latest FY and latest quarter YoY where quarterly.csv exists);
   margin direction; QS median where known; management tone across the calls you can read (count of guidance
   raised / kept / cut).
2. **Top-down:** the 3-5 macro indicators listed under `macro` in the sector config. Fetch each from the web with
   its source URL and date (official sources first: CEA, Grid-India, MoRTH, IPA, MoSPI, company-neutral reports).
   If you cannot find a current value, say "not found" and leave it. Never use a number without its date.
3. **Street:** sector themes repeated across broker reports in the packs (quote two or three, with broker and date).
4. **What the sub-sector did, in one paragraph:** so a stock agent can tell whether its stock's move is
   stock-specific. State the sub-sector's return vs the benchmark first.
End with "Questions for the stock agents": 2-4 things each holding in this group must answer (from the `nudge`).

## Part B: rank and shortlist -> `cycles/<c>/stage6/<portfolio>/<group>_shortlist.json` and `<group>_rank.md`
Inputs: the holding cards of your group (`cycles/<c>/cards/<T>.md` + `.json`, your portfolio's lens only), your
Part A view, the funnel `cycles/<c>/stage8/<portfolio>/funnel.md` / `.csv` (un-held names ranked within each
sub-sector, status eligible / override / blocked), and the lead table from stage 1 if a name is missing.

1. **Compare the holdings** in your group on their marks (not price): a table of KPI marks side by side, and name
   the **weakest holding per sub-sector** with a one-line reason. A sub-sector with no holding: say so.
2. **Shortlist for wave-2 cards:** at most **3 per review group** (and at most 2 per sub-sector), chosen from funnel
   names with status `eligible` or `override` (an override keeps its banner on every line you write). Start from
   the funnel's default shortlist; swap a name in or out only with a one-line reason (e.g. a lead table name with
   A/B evidence, a sub-sector with no holding). Blocked names are never shortlisted.
3. Write `<group>_rank.md` (the comparison table, weakest holding, shortlist with reasons, names considered and
   dropped) and `<group>_shortlist.json`:
```json
{"portfolio": "", "group": "", "weakest": {"<subsector>": "<ticker or none>"},
 "shortlist": [{"ticker": "", "subsector": "", "status": "eligible|override", "vs_weakest": "<ticker>", "reason": ""}],
 "dropped": [{"ticker": "", "reason": ""}]}
```

## Return to the coordinator: only
Part A: `done view <portfolio>/<group>: <n> sub-sectors; macro found <x>/<y>`.
Part B: `done rank <portfolio>/<group>: weakest <...>; shortlist <tickers>`.
