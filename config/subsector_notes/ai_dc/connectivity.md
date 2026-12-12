# AI & DC sub-sector note: connectivity (telecom, fibre, optical and network equipment)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed). Scope and KPIs: `config/sectors/ai_dc.yaml` layers.connectivity.

Members: BHARTIARTL (held), TATACOMM, HFCL, STLTECH, TEJASNET, RAILTEL.
- HFCL: ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
- STLTECH: ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
- RAILTEL: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- TEJASNET: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2)

## 1. What it is and how it makes money
- Two kinds of member. Telcos and carriers (Bharti, Tata Communications) earn subscription and enterprise data revenue and own a DC arm (Nxtra at Bharti). Equipment makers (HFCL, STL, Tejas) sell fibre, optical and network gear against orders. RailTel sells government network and DC services.
- Bharti's price follows mobile ARPU; the DC case rests on Nxtra's MW (ai_dc.yaml nudge).
- Example: Nxtra land purchase Rs 2,900 cr in Q2 FY27, potential 400-500 MW, capex lumpy for 12-18 months (profile BHARTIARTL, broker p.2 and concall Plan, Q2 FY27).

## 2. The KPIs that matter
From ai_dc.yaml (connectivity.kpis):
1. DC / enterprise revenue: Nxtra MW and revenue (Bharti); data and enterprise segment (Tata Comm).
2. Order book for equipment makers, with the optical or DC share.
3. EBITDA margin trend.
4. Theme-fit tier, tiered on Nxtra MW for Bharti, not group revenue (theme_fit note).
5. Funding of DC capex against group net debt (proposed). Bharti net debt ex-leases Rs 88,277 cr, up Rs 6,425 cr QoQ (profile BHARTIARTL, broker p.3, Q2 FY27).

## 3. The cycle
- Drivers: mobile tariff and ARPU (telcos); global hyperscaler capex and optical demand (equipment); BharatNet tenders (RailTel, equipment).
- Reading the phase: for telcos, ARPU trend and Nxtra MW progress separately; for equipment makers, order book vs revenue (proposed).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: Bharti profile uses volume_asset_owner (EV/EBITDA, cross-check EV per unit of capacity and P/E on 5-year average EPS). No default exists for equipment makers.
- **Main method (proposed):** two tracks. Telcos and carriers: EV/EBITDA, with Nxtra valued separately by EV per MW when disclosed (sum of the parts). Equipment makers: P/E on 5-year average EPS read with the order book (equipment_upcycle default).
- **Cross-check:** P/E on 5-year average EPS (telcos); EV/EBITDA (equipment makers).
- **Not used:** P/B (book is historic cost); P/E LTM alone for equipment makers (lumpy earnings).
- **Normal range:** current peer range (d), market cap 2-Dec-26: EV/EBITDA TTM 11.23x-127.54x, n=5 (BHARTIARTL, HFCL, RAILTEL, STLTECH, TATACOMM). The width mixes telcos with small equipment makers, so read within each track. P/E LTM 23.35x-45.18x, n=5. Source `valuation_metrics.csv`. Historical range: no history yet.

## 5. Ranking and filters
- Rank on fundamentals (proposed): telcos: (1) Nxtra MW and revenue, (2) EBITDA margin trend, (3) DC capex funding; equipment makers: (1) order book and growth, (2) optical/DC share, (3) margin, (4) receivables.
- Valuation shown beside, never as a mark.
- Filters: theme-fit tier (Bharti tiered on Nxtra); ASM and liquidity flags; override and blocked banners above.

## 6. Red flags and traps
- Reading a telco's ARPU move as a DC signal (LEARN section 6: Bharti +11.6% was telecom, not DC).
- Bare-metal GPU leasing risk named by Bharti's management: froth and counterparty risk (profile BHARTIARTL, concall Neg).
- Equipment makers with ASM or pledge flags; order book that is government-driven and lumpy.
- DC capex lumpy for 12-18 months while group debt rises.

## 7. Hypothesis template
"[Company] is held for [Nxtra MW / optical orders]. The DC share is [x]% of [revenue/orders]; the price is driven by [ARPU / order book]. It holds if [MW or order] milestones land by [date]; it breaks if DC capex lifts net debt without contracted MW, or the order book shrinks." (proposed)

## 8. Macro to watch
- Global hyperscaler capex: quarterly results of MSFT, GOOGL, AMZN, META (company filings).
- BharatNet tenders (Bharat Broadband Network Ltd / DoT notices).
- TRAI telecom subscription and ARPU data (TRAI monthly reports) for telcos (accepted by manager 2026-12-12).

## 9. What changed this quarter
Dec-26 is the setup quarter.
- Bharti: Nxtra land purchase Rs 2,900 cr in Q2; equity proceeds about US$ 800 mn in hand (profile BHARTIARTL, broker p.2, Q2 FY27).
- Bharti rose 11.6% vs layer peers -12.4% between 17-Sep and 3-Dec (LEARN section 6).
