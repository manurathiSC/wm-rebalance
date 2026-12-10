# Brief: the valuation section of a stock profile (map step 8, revision step B3)

You set **how a stock should be valued**: the method, not a verdict. You replace the line `valuation: TO_BE_SET` in `config/stock_profiles/<T>.yaml` with a `valuation:` block. The manager approves it at stop point S1 (holdings) or S4 (shortlisted names).

You never give a target price, a fair value, a rating, a buy/sell/hold view or a weight. You don't say whether the stock is cheap or expensive.

## Read, per stock
1. The profile `config/stock_profiles/<T>.yaml`: `business_type`, `template_fit` and its reason, `segments`, `holding_company` (if present), and **`valuation_inputs`**, the facts a valuation needs.
2. Its sub-sector note(s), section 4 "Valuation" and section 5 "Ranking": `config/subsector_notes/<p>/<sub>.md`. For an AI & DC layer note with a `Base note:` header, read the Infra base note too.
3. The business-type default: `config/business_types.yaml`.
4. The metric ids computed by code: `config/valuation_metrics.yaml`. The stock's computed values and their status are in `cycles/2026Q4/data/valuation/valuation_metrics.csv` (long format: ticker, metric_id, value, status, basis, source, date, note).
5. Binding rules: `docs/DESIGN_revision_stock_first_2026-12-09.md` section 7a (e.g. Grasim: separate businesses, no group P/E) and section 3 (the ULTRACEMCO example).

## Write: this exact block, in place of `valuation: TO_BE_SET`
```yaml
valuation:
  status: proposed
  set_by: "sonnet, step B3, 2026-12-10"
  primary: [ev_ebitda_ttm, pe_on_5y_avg_eps]          # 1-3 items
  cross_check: [ev_per_tonne]                          # 0-3 items
  not_used: ["pe_ltm alone (flatters at a margin peak)"]
  reason: "one line: why this method fits this business"
  follows: "infra/cement note section 4"               # or "differs from <note>: <why, one line>"
  sotp_parts:                                          # only when needed, see rule 3
    - {part: "UltraTech stake (listed)", method: "market value of stake", input: "54% stake (deck p.4)"}
  needs_input: ["ev_per_tonne: capacity in valuation_inputs, metric not yet computed by code"]
```

## Rules
1. **Start from the sub-sector note**, then the business-type default. Differ from them only with a one-line reason in `follows`.
2. **`primary` and `cross_check` items** are metric ids from `config/valuation_metrics.yaml` where one exists. Otherwise use a short snake_case method name (e.g. `nav`, `presales_vs_guide`, `distribution_yield_dpu`, `order_book_cover`, `ev_per_tonne`, `pb_vs_regulated_roe`, `ev_per_mw`). Every item that code does not compute yet, or whose value has status not_found / not_meaningful for this stock, also goes into `needs_input`, with what is missing.
3. **`sotp_parts`** is required when the profile has `holding_company: true`, or when a segment above about 5% of revenue is a different business type, or has its own listed entity, demerger or large capex plan. Examples: data centres inside a realty developer, Nxtra in a telco, Novelis in Hindalco, DCCDL in DLF. Each part names its method and an `input` from `valuation_inputs` with its source. If the input is missing, write `input: "not_in_profile"` and add it to `needs_input`. Otherwise leave `sotp_parts` out.
4. **`not_used`**: 1-2 items, each with its reason in brackets.
5. **No numbers you invent.** Don't put any multiple, range or value in the block. The numbers live in `valuation_metrics.csv` and the workbook.
6. **Edit only that one line** of each profile: replace `valuation: TO_BE_SET` with the block, indented 2 spaces under `valuation:`. Don't change status, flags or anything else. Use the Edit tool.
7. After editing, check that every file parses: `python -I -c "import yaml,sys;[yaml.safe_load(open(f,encoding='utf-8')) for f in sys.argv[1:]];print('ok')" <files>`
8. Don't commit. Don't touch the DB. No web search. Files under `cycles/*/stocks/` are downloaded data; you don't need them.
