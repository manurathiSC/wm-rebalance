# S1 open points (cycle 2026Q4)

These are the points raised while finishing the holding profiles (step A), the valuation metrics (B1-B2), the sub-sector notes (D) and the valuation sections (B3). Each one has options and a recommendation. Answer in the box, or write "ok" to accept the recommendation.

## Valuation data

- **P1.** **Net debt date in EV.** Market cap is at 2-Dec-26. Net debt is the DB FY figure at 31-Mar-26, because the DB has no debt figure after March. Debt and cash are on the same date, and each EV row's note states all the dates. (a) Accept the March net debt for Dec-26, labelled. (b) Rebuild Sep-26 net debt from half-year balance sheets in the decks. *Recommended: (a) now, (b) inside the KPI fetch (step E).*
- **P2.** **REIT / InvIT distribution yield and net debt** (EMBASSY, MINDSPACE, BIRET, KRT, NXST, INDIGRID; plus BAGMANE net debt). Screener's dividend yield is a proxy that likely understates distribution. (a) Take DPU and borrowings / cash from each trust's deck in step E. (b) Use the screener proxy. *Recommended: (a).*
- **P3.** **Holding companies in peer ranges.** GRASIM and NTPC are left out of the Infra cement and power-generation ranges (design 7a: valued in parts). DLF is still inside the Realty developer range, and BHARTIARTL inside the AI & DC connectivity range. (a) Leave every `holding_company` name out of every range. (b) Only GRASIM. *Recommended: (a).*
- **P4.** **Business-type defaults** in `config/business_types.yaml` (all `proposed`). The least certain are `equipment_upcycle` (P/E on 5-year average EPS read with order growth), `compute_systems_integration` and `volume_asset_owner` (EV/EBITDA, P/B not used). *Approve, or name the change.*
- **P5.** **Cement P/E on 5-year average EPS** is an opt-in that the sector config proposed on 9-Dec. The metric is now computed for every stock, and each profile picks it or not. *Confirm.*

## Profiles: flags kept after the cleanup

- **P6.** **CUMMINSIND** has no deck, so the broker was used as the main document. Sales and PBT now use the broker's 3,301 / 641. The segment shares are still computed on the concall's 3,247. (a) Recompute the shares on 3,301. (b) Leave them and add a note. *Recommended: (a), as a small edit.*
- **P7.** **CGPOWER RoCE.** The concall gives 25-27% with no basis stated; the broker p.12 gives 20.9% (FY26) and 18.9% (FY27E). The KPI keeps the concall figure. (a) Keep it, with the flag. (b) Switch to the broker's FY26 figure. *Recommended: (a); the stock card reads both.*
- **P8.** **NXST rent-to-sales target:** 13-14% vs 12-14%, two speakers on the same call. *Recommended: drop the flag (small gap).*
- **P9.** **NCC meters installed:** 54% (deck p.30) vs 50% (deck p.29, p.33), all deck pages. The KPI uses 54%. *Recommended: keep the flag.*
- **P10.** **WELCORP net cash:** group Rs 3,439 cr (deck p.12) vs Welspun Corp Ltd Rs 3,887 cr (deck p.45). The KPI uses 3,887. *Recommended: switch to the group figure, which matches the consolidated perimeter.*
- **P11.** **SHYAMMETL net debt:** deck Rs 192 cr vs Rs 1,277 cr rebuilt from the deck p.40 balance sheet. Kept as a flag. The valuation uses workbook net debt either way. *Recommended: keep the flag.*

## Banners

- **P12.** **TDPOWERSYS, KRN and BBOX have no override banner** in `stage1/ai_dc/candidate_status.csv`; they show as plain "held". The handoff says TDPOWERSYS and KRN were overridden at the AI & DC launch, and BBOX was added in Sep with no recorded reason. A banner must appear on every report that names them (REBALANCE_SYSTEM 5.8). *Please give the reason for each, so the banners can be written before the briefs.*

## Sub-sector notes

- **P13.** **Realty split:** residential developers (DLF, GODREJPROP, PRESTIGE, BRIGADE, SOBHA, ANANTRAJ), office REITs (EMBASSY, MINDSPACE, BIRET, KRT, BAGMANE), retail malls (PHOENIXLTD, NXST). The realty_tracker files give no list. *Confirm, or change it.*
- **P14.** **Metal: SHYAMMETL** has its own note (multi_metal_steel). `metal_tracker/CLAUDE.md` puts it in integrated steel, but the LEARN guide treats it separately. *Keep it separate, or fold it in?*
- **P15.** **Metal: no copper / zinc note,** because no holding exists there. Hindalco's copper sits in the aluminium note, and other non-ferrous names depend on rule M2. *Confirm.*
- **P16.** **HINDALCO:** value as parts (India + Novelis) or as one group? Its profile says `holding_company: false`. *Recommended: parts; Novelis is a separate large business with its own reporting.*
- **P17.** **Mixed sub-sectors** in Infra get one default per stock type: transmission (regulated utilities vs InvITs), power generation (cost-plus PSUs vs private PPA producers), roads (owners vs builders). *Confirm.*
- **P18.** **Macro series:** publishers the agents named that are not in the repo (e.g. Anarock, PropEquity, JLL, CBRE; others in the Metal and Infra notes) are marked proposed. *Strike the ones you don't want.*
- **P19.** **Wide peer ranges** (e.g. connectivity EV/EBITDA 11x-128x; compute_it P/E on 5-year average EPS 3x-574x). Each note shows n, the tickers and the median, and labels the ranges "context only". *Recommended: keep them as context; they are never used as a mark.*

## Valuation sections of the 49 holdings (step B3)

Each block is in tab A, one row per stock, with approve / fix / hold. The points below are the ones that cut across stocks, or that the agents could not settle.

- **P20.** **Methods code does not compute yet.** Many blocks name a method that `valuation_metrics.csv` lacks: `order_book_cover`, `pb_vs_regulated_roe`, `ev_per_tonne`, `nav`, `presales_vs_guide`, `distribution_yield_dpu`, `cap_rate_on_noi`, `roce`, `working_capital_days`, `ex_metal_volume_growth`. Each is listed in that stock's `needs_input`. (a) Fetch the inputs (order book, regulated equity, capacity, DPU, NAV, pre-sales guide) in the KPI fetch (step E), and compute the ratios in `valuation.py`. (b) Leave them for the stock-card agent to read from the profile. *Recommended: (a) for order-book cover, P/B vs regulated RoE, EV per tonne, DPU yield and ROCE; (b) for the rest.*
- **P21.** **Sum-of-parts added beyond the notes** (rule 3: a segment above about 5% that is a different business, or has its own listed entity or capex plan): PRESTIGE and BRIGADE (rental, hospitality), POLYCAB (FMEG, EPC), BLUESTARCO (unitary products as a separate part), HINDALCO (copper as a third part), SIEMENS (Mobility), JSWINFRA (logistics), ULTRACEMCO (Ultravolt at capital spent), NCC (Pachhwara coal), EMBASSY (hotels). *Approve or strike per row in tab A.*
- **P22.** **TATASTEEL UK:** EBITDA is negative, so the part has no multiple. It is read as transition cost and net debt. *Confirm.*
- **P23.** **Parts left out for lack of figures:** JSL (Indonesia nickel, Maharashtra project, Spain), APARINDS (oil division, about half of H1 EBITDA), MINDSPACE (data centres and hotels), NXST (hospitality), SOBHA (contractual and manufacturing). *Say which of these should become parts; their figures would then be fetched in step E.*
- **P24.** **SAIL:** EV per tonne is not used because the note calls its replacement-cost source unverified. The cross-checks are P/B and P/E on 5-year average EPS. *Confirm.*
- **P25.** **NETWEB:** P/E on 5-year average EPS is primary, but the peer range is very wide (3x-574x), so it is a weak anchor. *Keep it, or lead on order-book cover?*
- **P26.** **BHARTIARTL:** valued in 7 parts (India wireless + Airtel Business, Nxtra on EV per MW, and listed stakes at market value). Group EV/EBITDA is kept only as an India-core reference. No group P/E (design 7a). *Confirm.*
- **P27.** **SIEMENS and ENRIN** lead on EV/EBITDA, against the note's P/E-first rule, because their 5-year average EPS is not available (Siemens' 18-month FY26; ENRIN is a recent listing). *Confirm.*
