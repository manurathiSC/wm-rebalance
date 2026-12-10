# Sub-sector note: Roads and highways (developers, HAM/EPC, toll)

Portfolio: Infra (SCTR_0005). Sub-sector id: `roads`. Cycle: 2026Q4 (setup quarter). Business type: contracted_cash_flow for toll and HAM owners; order_book_contractor for road builders. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (12): CAPINVIT, CEIGALL, CITIUSINVT, CUBEINVIT, GRINFRA, INDUSINVIT, IRB, IRBINVIT, IRBIT, NHIT, RIIT, VERTIS. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Toll concessions (BOT, TOT), hybrid annuity projects (HAM: government pays 40% during construction, annuities later) and road EPC. Developers earn toll or annuity; builders earn contract margin. Source: LEARN_infra_analysis.md 3.9.

## 2. The KPIs that matter, and why
- Order inflow and book, HAM vs EPC mix (config).
- Toll revenue and traffic growth (config).
- Execution: revenue vs guide, appointed dates (config).
- Equity commitment still to invest and net debt (config).

## 3. The cycle
- Drivers and phase reading: NHAI and MoRTH awarding (lumpy), toll rates indexed to WPI, traffic growth, InvIT recycling. Phase read (proposed): a weak inflow quarter may be the sector, not the company, so check the macro first (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA for owners with traffic risk (volume_asset_owner) and for toll/annuity owners (contracted_cash_flow); sum of the parts where value sits in an InvIT stake or claims (LEARN 3.9, IRB). Builders: order-book cover with P/E.
- Cross-check: EV per unit of volume or capacity; P/E on 5-year average EPS; NAV of contracts (defaults).
- What not to use, and why: P/B as the main measure (book is historic cost, default). Book-to-bill for developers whose book is mostly O&M on their own roads (LEARN 3.9, IRB).
- Adjustment from the default: Two defaults apply depending on whether the company owns or builds (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 6.52x to 22.56x, median 7.08x, n=3 (CEIGALL, GRINFRA, IRB)
  - P/B: 0.75x to 3.05x, median 0.99x, n=3 (CEIGALL, GRINFRA, IRB)
  - P/E (LTM): 6.29x to 19.27x, median 18.45x, n=3 (CEIGALL, GRINFRA, IRB)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Toll or annuity growth vs WPI-linked increases; (2) Order book and execution vs guide; (3) Equity still to invest; (4) Net debt.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (InvITs are mostly `blocked`); the rank-1000 cap leaves few names (config `cap_note`: PNC, Ashoka, KNR, HG Infra over the cap at Dec-26).

## 6. Red flags and traps
- Value held in claims or arbitration awards.
- Awarding lumps mistaken for company weakness.
- InvIT stake value depends on the InvIT price.

## 7. Hypothesis template
> [Developer] value sits in [InvIT stake / toll portfolio / claims]; toll growth is [x]% and claims collected [y]. It breaks if toll growth slows below WPI-linked increases or claims are not paid. (LEARN 3.9 frame)

## 8. Macro to watch
- NHAI/MoRTH awarding (km) and construction (km/day) (MoRTH annual report; NHAI updates)
- FASTag toll collection (NPCI monthly FASTag statistics)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Config cap note: only IRB and GR Infra sit inside the rank-1000 cap in the Dec-26 workbook (config `roads.cap_note`). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
