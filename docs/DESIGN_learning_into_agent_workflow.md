# Design: putting sub-sector knowledge into the rebalance agents without loading the learning guides

- **Date:** 2026-12-09.
- **Status:** proposal for the manager's sign-off. Nothing is built yet, apart from the guide move in section 3.
- **Depends on:** `docs/HANDOFF_net_debt_pe_median_2026-12-09.md` (correct net debt and `pe_median` first; the metrics below use them).
- **Revised by:** `docs/DESIGN_revision_stock_first_2026-12-09.md`. It replaces sections 4.2, 5.2, 6 and 9: per-stock profiles, a fixed KPI fetch, and inference at the sub-sector and portfolio stages.

---

## 1. The objective and four principles

**Objective:** when an agent evaluates a stock, it should know the nuances of that stock's sub-sector:
- which numbers decide the case;
- which valuation yardstick fits;
- what the price already assumes;
- which signals would break the thesis.

It should get this without reading the learning guides.

1. **Learning files are for reading, not for the workflow.** `learn/` and the tracker `LEARN_*.md` files explain *why*, with worked examples. People and agents read them when they need to understand something. No workflow stage loads them by default.
2. **What can be computed is computed by code, never by the agent.** Examples are price ÷ 5-year average EPS, net debt on one date, and implied growth from P/E. The formula lives in config, the code writes the result into the pack, and the agent quotes it. One formula, one place, the same answer every time.
3. **What needs judgement is passed as a short "lens", not a guide.** Each business type gets about 20 lines: what earns the money, the deciding numbers, the yardstick, the break signals, the traps. The pack builder copies the stock's lens into its pack. The stock agent still reads only its pack.
4. **Knowledge sits with the business type; sub-sectors only point to a type.** Sub-sectors change: you merge, split and rename them. Business types barely change. A new or renamed sub-sector needs only one line, `business_type: <slug>`, and inherits everything else.

---

## 2. The three layers

```
 LAYER            WHERE                                   WHO READS IT              CHANGES HOW OFTEN
 -------------    -------------------------------------   -----------------------   -----------------------
 1. Learn         learn/LEARN_valuation_by_business_type  you; an agent on demand   when we learn something
                  <tracker>/LEARN_<tracker>_analysis.md    (never auto-loaded)       (with worked examples)
                  learn/<cycle>/evidence/<T>.md

 2. Rules         config/valuation_metrics.yaml            code only                 rarely; manager approves
  (deterministic) lib/rebal/valuation.py  -> pack block    agent quotes the output

 3. Lens          config/business_types.yaml               pack builder copies the   when a learning becomes a
  (judgement)     business_type: in config/sectors/*.yaml  stock's lens into pack;   standing rule; manager
                  stock overrides in the same yaml         sub-sector agent gets     approves
                                                           the group's lenses
```

The flow is one-way. A learning is written up in layer 1 with evidence. When it proves useful across stocks, it is **promoted** into layer 2 (if it is computable) or layer 3 (if it needs judgement), and the guide links to the rule id. Section 8 covers this.

---

## 3. Folder layout (easy for you and agents to navigate and update)

```
learn/
  README.md                               <- NEW: index. One line per guide: what it covers, who it is for, last updated
  LEARN_valuation_by_business_type.md     <- MOVED here 9-Dec (was repo root); the shared method
  2026Q4/                                 <- evidence + scripts behind the worked examples, per cycle
    evidence/<T>.md, data/, scripts/
<tracker>/LEARN_<tracker>_analysis.md     <- stay in tracker folders (their CLAUDE.md / AGENTS.md point there);
                                             listed in learn/README.md
config/
  business_types.yaml                     <- NEW: one lens per business type (layer 3)
  valuation_metrics.yaml                  <- NEW: metric registry (layer 2)
  sectors/<portfolio>.yaml                <- ADD business_type per sub-sector + per-stock overrides
lib/rebal/valuation.py                    <- NEW: computes the metrics; called by the packs stage
docs/                                     <- design notes and handoffs like this one
```

- **Why the tracker guides stay where they are:** Metal and Realty already point to them from their `CLAUDE.md` / `AGENTS.md`. Moving them breaks those pointers for no gain. `learn/README.md` makes everything findable from one place.
- **Done on 9-Dec:** the shared guide moved to `learn/`, and the links in the Infra and AI-DC guides were updated.

---

## 4. Layer 2: the deterministic part

### 4.1 The metric registry: `config/valuation_metrics.yaml`
Each metric has:
- an id;
- a formula;
- its inputs, with source fields and date rules;
- guards (when not to compute it);
- the business types it applies to.

Code reads this file, and no agent ever writes a formula.

```yaml
# config/valuation_metrics.yaml (sketch)
defaults: {cost_of_equity: 0.12, terminal_pe: 20, horizon_years: 10}

metrics:
  pe_on_5y_avg_eps:                      # manager 2026-12-09: the only "history" P/E measure; opt-in per sub-sector
    label: "P/E on 5-year average EPS"
    formula: "price / mean(eps_2022..eps_2026)"
    inputs: {price: "workbook close_current", eps: "rebal_data_bank eps_2022..2026"}
    guard: "blank if any year missing or mean EPS <= 0; say which; print the five EPS values beside it"
    opt_in: true                         # printed only where a sub-sector's yaml lists it
    why: "removes one good or bad year; the cyclical's fair yardstick (learn guide 3.1). Misleads for fast growers."

  ltm_vs_5y_avg_eps:
    label: "LTM EPS / 5-year average EPS"
    formula: "eps_actvalue_ltm / mean(eps_2022..2026)"
    opt_in: true
    read: ">1.3 = earnings above normal (peak risk); <0.8 = below normal"

  implied_10y_eps_cagr:
    label: "EPS growth the P/E assumes for 10 years"
    formula: "(1+r) * (pe_ltm / terminal_pe)^(1/horizon) - 1"
    guard: "blank if pe_ltm <= 0"

  implied_growth_from_pb:
    label: "Growth the P/B assumes (justified P/B)"
    formula: "g = (pb*r - roe) / (pb - 1)"
    applies_to: [regulated_return, policy_protected_manufacturer]
    guard: "blank if pb <= 1 or roe missing"

  net_debt_fy:
    label: "Net debt at FY-end, same date"
    formula: "total_debt_outstanding_<FY> - cash field with the same date"   # handoff 2.2
    guard: "n/m for banks / NBFC / insurance"

  ev_ebitda_ttm:
    formula: "(mcap + net_debt_fy) / EBITDA TTM (screener quarterly)"
    note: "state that net debt is FY-end and EBITDA is TTM"

  pe_vs_industry_group:
    label: "P/E vs GICS industry-group median (NOT own history)"
    formula: "pe / pe_median"

  pe_vs_subsector_median:
    label: "P/E vs our sub-sector median"
    formula: "pe / median(pe of the sub-sector's universe members)"

  # No own-history P/E band or series (manager 2026-12-09). Never label pe_median as own history.

  ev_per_tonne:            {applies_to: [commodity_converter], inputs: {capacity_mt: "valuation_inputs.csv"}}
  dpu_yield_vs_gsec:       {applies_to: [contracted_cash_flow], inputs: {dpu, gsec_10y: "valuation_inputs.csv"}}
```

- **Numbers the DB doesn't have** (cement capacity, InvIT DPU, the 10-year G-sec) go in `cycles/<c>/inputs/valuation_inputs.csv` with a source and date per row. The existing `gap_fill` agent fills them. When an input is missing, the code prints "input missing", not a guess.

### 4.2 Which metrics each stock gets: three levels, most specific wins
```
stock override (sector yaml)  >  sub-sector setting (sector yaml)  >  business-type default (business_types.yaml)
```
**Price ÷ 5-year average EPS is opt-in at the sub-sector level** (manager, 2026-12-09): only a couple of sub-sectors use it.
- **Proposed list:** Infra `cement` now, and the Metal sub-sectors when `metal.yaml` is ported (manager to confirm).
- **Sector yaml for those sub-sectors:**
  ```yaml
  cement:
    business_type: commodity_converter
    valuation: {metrics: [pe_on_5y_avg_eps, ltm_vs_5y_avg_eps, ev_per_tonne]}
  ```
- **Anywhere else:** a sub-sector that doesn't list it never sees it. A single stock can still add it with `stock_overrides: {<T>: {metrics_add: [pe_on_5y_avg_eps]}}` if you decide that later.

### 4.3 Defaults per business type (the starting point; you edit these)

| Business type (slug) | Primary metrics (printed first) | Secondary | Do not lead with |
|---|---|---|---|
| `regulated_return` (POWERGRID, NTPC core) | `implied_growth_from_pb`, P/B vs RoE, dividend yield | `ev_ebitda_ttm`, net debt / EBITDA | P/E vs group |
| `contracted_cash_flow` (INDIGRID, annuity roads, REITs) | `dpu_yield_vs_gsec`, net debt / EBITDA (LTV) | `ev_ebitda_ttm` | P/E |
| `volume_asset_owner` (ports, airports, towers) | `ev_ebitda_ttm`, net debt / EBITDA, `implied_10y_eps_cagr` | `pe_vs_subsector_median` | P/B |
| `order_book_contractor` (LT core, NCC, KEC, RVNL) | `pe_ltm`, `implied_10y_eps_cagr`, fwd P/E | `pe_vs_subsector_median` | consolidated EV with a lender inside |
| `upcycle_equipment` (CGPOWER, SIEMENS, GVT&D) | `implied_10y_eps_cagr`, fwd P/E | `pe_vs_subsector_median` | P/E vs group as "cheap or expensive"; 5-year average EPS (fast growers) |
| `commodity_converter` (cement, metals) | `ev_per_tonne`, `ev_ebitda_ttm` (run-rate); **plus `pe_on_5y_avg_eps` and `ltm_vs_5y_avg_eps` in the opted-in sub-sectors** | P/B | `pe_ltm` alone at a peak |
| `policy_protected_manufacturer` (modules, cables under protection) | `implied_10y_eps_cagr`, margin vs the sub-sector | `pe_vs_subsector_median` | `pe_ltm` alone |
| `compute_systems` (NETWEB, E2E) | `implied_10y_eps_cagr`, fwd P/E | `pe_vs_subsector_median` | 5-year average (business too young) |
| `property_developer` (**to add** for Realty) | P/B, `implied_10y_eps_cagr`; pre-sales multiple (input) | NAV (broker) | `pe_ltm` (lumpy) |
| overlay `holdco_sotp` (LT, BHARTIARTL, ANANTRAJ) | per-part metrics + holdco discount (input) | | consolidated multiples alone |

### 4.4 What the agent sees: the pack's "Valuation context (computed)" block
Printed by `packs.py` and kept under 15 lines. Illustrative numbers, to be recomputed after the net-debt fix:

```
## Valuation context (computed; context, not a mark)
Business type: upcycle_equipment (sub-sector heavy_electrical)
- Primary: P/E 93.5 assumes ~31% EPS growth a year for 10 years (r 12%, exit 20x) (d); fwd P/E 1y / 2y 77.6 / 58.9
- Secondary: P/E vs heavy_electrical sub-sector median <y>x ; vs Capital Goods industry-group median 26.0 (not own history)
- Net cash Rs 3,101 cr at 31-Mar-26 (DB rebal_data_bank 4-Dec-26)
- Inputs missing: none
```

And for a stock in an opted-in sub-sector (UltraTech, cement), one extra line:
```
- Primary: P/E on 5y avg EPS 55.5x vs 42.8x trailing; LTM EPS / 5y avg 1.30 (earnings above normal)
  (EPS FY22-26: 248.9, 175.5, 244.7, 206.3, 279.9; LTM 299.7; rebal_data_bank 4-Dec-26) (d)
```

---

## 5. Layer 3: the judgement part

### 5.1 The lens file: `config/business_types.yaml`
One block per type, about 20 lines. The content is the guide's sections 4-11 and 13 compressed, and each block points back to the guide section for anyone who wants the reasoning.

```yaml
# config/business_types.yaml (sketch: two of the nine)
regulated_return:
  earns_money_by: "regulated RoE on a growing equity base; volume and price barely matter"
  deciding_numbers: ["regulated equity / capitalisation growth vs guide", "availability vs incentive threshold", "new project wins (TBCB)"]
  yardstick: "P/B against RoE; the price implies a growth rate in regulated equity"
  priced_in_metric: implied_growth_from_pb
  break_signals:
    - "capitalisation below guide two quarters running"
    - "regulated RoE cut in a tariff order"
    - "receivable days rising (state discoms)"
  traps: ["P/E vs industry group is not a yardstick here", "net debt must be same-date (handoff 2.2)"]
  scorecard_prompts:
    - "Is the growth the P/B implies (about 7.5% for POWERGRID) covered by capitalisation already guided?"
  guide: "learn/LEARN_valuation_by_business_type.md#4"

upcycle_equipment:
  earns_money_by: "volume and price in a multi-year capex upcycle; margins expand with utilisation"
  deciding_numbers: ["order inflow YoY", "order book / revenue", "EBITDA margin vs own 5-year range", "capacity added"]
  yardstick: "growth the P/E assumes vs order-book visibility; margin vs history (is it normal?)"
  priced_in_metric: implied_10y_eps_cagr
  break_signals:
    - "order inflow down YoY two quarters running"
    - "margin falls while revenue still grows (price competition)"
    - "book-to-bill below 1"
  traps: ["EPS at a margin peak flatters P/E", "export orders lumpy"]
  scorecard_prompts:
    - "Does order-book cover (years) support the implied growth, or must new orders accelerate?"
  guide: "learn/LEARN_valuation_by_business_type.md#8"
```

### 5.2 Sub-sector → type in the sector yaml (one line each; hybrids list their parts)
```yaml
# config/sectors/infra.yaml
subsectors:
  transmission:
    business_type: regulated_return
    stock_overrides:
      INDIGRID: {business_type: contracted_cash_flow}
  heavy_electrical:
    business_type: upcycle_equipment
  epc:
    business_type: order_book_contractor
    stock_overrides:
      LT: {business_type: [order_book_contractor, holdco_sotp], parts: "E&C, IT services, L&T Finance"}
      TECHNOE: {business_type: [order_book_contractor, volume_asset_owner], parts: "EPC + data centres"}
```
- **If you change sub-sectors** (merge, split, rename), give the new sub-sector a `business_type`. The KPIs and nudges you already keep per sub-sector stay. Nothing in layer 3 needs rewriting.
- **For AI-DC**, the layer (theme-fit) logic stays in `ai_dc.yaml`. The business type is added per layer the same way.
- **Metal and Realty** sector yamls aren't ported yet (`config/portfolios.yaml`). When they are, metal maps to `commodity_converter`. Realty needs the new `property_developer` type, and REITs map to `contracted_cash_flow`.

---

## 6. Stage by stage: what each agent gets and what it must produce

| Stage | Gets (added) | Must produce (added) | How it nudges the decision |
|---|---|---|---|
| 5 Packs (code) | `business_types.yaml`, `valuation_metrics.yaml`, sector yaml | Pack gains the **Valuation context (computed)** block (4.4) and the stock's **lens** block (5.1, ≤20 lines) | The agent starts with the right yardstick and the right numbers, already calculated |
| 6A Sub-sector view | Lenses for the types in its group; computed CSV of the group's metrics (medians, spread, cycle position) | A **valuation map** paragraph: where the group trades, whether margins/EPS are above normal, and **questions for stock agents drawn from the break signals** | Each stock is judged against its own sub-sector's cycle and pricing |
| 7/8 Stock card | Pack only (lens + computed block are inside) | 1) `business_type` (and parts). 2) **"What the price assumes"**: one line quoting the primary metric, plus whether this quarter's data moved it. 3) Drivers tied to the lens's deciding numbers. 4) Triggers taken from the break signals. 5) Answers to the lens's `scorecard_prompts` | The card has to say what must be true, and whether it still is |
| 8B Rank / shortlist | Computed metrics for candidates and the weakest holding | A priced-in column, used as a tie-break after marks | It avoids swapping into a name that needs heroic growth when marks are similar |
| Checker | Pack + card | Check 10 (an issue, not a fail, in the first cycle): the price-assumes line is present, quotes the pack's computed number, uses the type's primary metric, is not used as a mark, and doesn't call `pe_median` own history | It stops the concept being skipped or numbers being invented |
| 9 Portfolio brief | Cards | A "price assumes" column. Conflicts (weak marks with a rich implied growth, or strong marks with a cheap price) become **D-items for the manager** | You see the conflicts in one place; no rule changes |
| 10 Log | Manager decisions | Optional: "learning to promote" notes appended to `learn/<cycle>/promotions.md` | The loop back into layers 2 and 3 |

**Unchanged:** `config/action_rules.yaml`. Marks stay on the sub-sector KPIs against the company's own guidance. Valuation stays context.

### Card fragment (what good looks like)
```
Business type: regulated_return
What the price assumes: P/B 2.59 at RoE <r>% implies ~7.5% a year growth in regulated equity (pack, computed).
  This quarter: capitalisation Rs <x> cr vs the FY guide Rs <y> cr -> on track; the assumption holds.
Lens prompt: covered by capitalisation already guided? Yes for FY27; FY28 depends on TBCB wins (<n> won in Q2).
Triggers (from break signals): capitalisation < 80% of the H2 guide; any regulated-RoE change in the CERC draft.
```

---

## 7. Scorecards for sub-sectors and portfolios

These are built from the lens, not from the guides.
- **Stock scorecard:** the existing sub-sector KPI marks (G/A/R, unchanged), plus three non-mark rows:
  - price assumes;
  - break signals hit (none / which);
  - margin or EPS vs normal (from `ltm_vs_5y_avg_eps`).
- **Sub-sector scorecard (stage 6A):**
  - median of each primary metric;
  - share of members with EPS above normal;
  - number of break signals hit across members;
  - one-line cycle call ("early / mid / late upcycle", with the evidence).
- **Portfolio scorecard (stage 9):** weight by business type, so you can see how much of the book depends on one assumption (e.g. "42% is upcycle equipment whose prices assume more than 25% EPS growth").

---

## 8. Keeping learning and workflow in step

1. **Promotion.** When a learning should change what agents do:
   - write it in the guide with its evidence;
   - add or edit the metric (layer 2) or the lens field (layer 3);
   - put the rule id in the guide next to the learning, e.g. "→ `valuation_metrics.pe_on_5y_avg_eps`".
   - Agents may propose promotions (stage 10 notes); **you approve config changes**.
2. **Changelog.** Each config file starts with a dated "changed" list, so a card can be traced to the rule version it used.
3. **When sub-sectors change:** assign `business_type`, then re-run the packs. The guide doesn't change.
4. **Each quarter:** the evidence goes in `learn/<cycle>/`. Refresh the worked-example numbers in the guides only when a learning changes, not every quarter.
5. **Context budget:**
   - the stock agent's extra input is no more than about 35 lines (computed block plus lens);
   - the sub-sector agent's is no more than about 20 lines per type in its group;
   - nobody loads the guides unless a step explicitly says "open guide section X".

---

## 9. Build order

| Step | Work | Depends on |
|---|---|---|
| 0 | Net-debt and `pe_median` fixes (handoff) | none |
| 1 | `learn/README.md` index | none |
| 2 | `config/valuation_metrics.yaml` + `lib/rebal/valuation.py`. Port the logic from `learn/2026Q4/scripts/valuation_examples.py` and `metal_tracker/.../valuation_table.py` | 0 |
| 3 | `config/business_types.yaml` (nine types + the SOTP overlay, from guide sections 4-13) and `business_type` in `infra.yaml` / `ai_dc.yaml` | none |
| 4 | `packs.py`: computed block + lens block; rebuild the Dec-26 packs | 2, 3 |
| 5 | Brief edits: `subsector_view.md`, `stock_card.md`, `hypothesis_nudge.md`, `checker.md` (check 10), `portfolio_brief.md`; a pointer in `REBALANCE_SYSTEM.md` | 4 |
| 6 | Trial `/rebal-review` on 3 holdings of different types (e.g. POWERGRID, CGPOWER, ULTRACEMCO); review the cards together before the full run | 5 |

Steps 0-5 fit before the Dec-26 `/rebal-review`.

---

## 10. Decisions for the manager

1. ~~Own-history P/E source~~ **Decided 2026-12-09:**
   - price ÷ 5-year average EPS only, opt-in per sub-sector;
   - no own-history P/E series.
   - **Still to confirm:** which sub-sectors opt in (proposed: Infra cement, plus Metal when ported).
2. **Type defaults** in 4.3: edit or approve the primary metric per type.
3. **Stock overrides to start with:** e.g. L&T and Techno (parts).
4. **Checker check 10:** an issue (recommended) or a fail in the first cycle.
5. **Realty:** add a `property_developer` type now, or when `realty.yaml` is ported.
