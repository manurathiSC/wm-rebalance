# Flags cleanup, group 1

Rule: deck number (broker for CUMMINSIND); small gap or non-number flag deleted; keep only if material and tied to a KPI/guidance/valuation value.

## APARINDS (0 kept)
- new orders 4,775 vs 4,725: deleted (1% gap, deck used)
- H1 margin 11.8% vs 10.8%: deleted (concall figure is a division figure; deck used)
- division revenue sum vs consolidated: deleted (segments only, not a KPI)
- deck p.9 column labels: deleted (layout note)
- cable margin target 11-12% vs 10-12%: deleted (small)
- finance cost definitions: deleted (definition note)
- deck cover date: deleted (date note)
- "(see flags)" wording removed in new_orders_q2.where, cable margin guidance, two balance-sheet facts.

## BBOX (1 kept)
- FY27 revenue growth: kept: deck +23-27% on Rs 7,800-8,000 cr (deck p.16, used) vs about +20-23% (concall Plan)
- order booking USD 1,325-1,450 mn vs 1.31-1.5 bn: deleted (small)
- H1 PAT growth 25% vs 16%: deleted (deck used)
- USD/INR 95.51 vs 90: deleted (deck-internal assumption)
- operating cash/EBITDA 35-36% vs 34.3%: deleted; KPI cash_conversion 35-36 -> 34.3 (d: deck p.11 Rs 115 cr / deck p.9 Rs 335 cr)
- hiring 700 vs 700-800: deleted (small)
- "(see flag N)" pointers removed (PAT, cash_conversion, order booking); revenue-growth row now "(see flags)".

## BLUESTARCO (0 kept)
- all 6 deleted: concall-internal basis conflicts (DC revenue vs order book, DC order target, FY30 components, growth basis), order-book date label, deck file date. "(see flags)" wording removed in 6 places.

## CUMMINSIND (1 kept; no deck, broker used)
- Q2 sales 3,301 vs 3,247 (and Q2 FY26, Q1 FY27): deleted (about 1.7% gap); total_sales 3,247 -> 3,301 (broker p.2), alt_value removed
- PBT 641 vs 601: kept: Q2 FY27 PBT Rs 641 cr, -22.2% YoY (broker p.2, used) vs Rs 601 cr, -28.4% (concall p.3); pbt 601 -> 641 (broker p.2), alt_value removed
- power-gen split vs DC share: deleted (not a KPI); "; see flags" removed from DC gensets share
- domestic/exports sums: deleted
- broker growth CAGR snapshot vs Our Call: deleted
- broker valuation table shifted rows: deleted (note)
- construction/railways Rs 130 vs 131, 120 vs 117: deleted (small)
- Also (outside the strict KPI list, for consistency): the Q2 fact "Sales ... PBT ..." changed from concall 3,247 / 601 / -28.4% to broker 3,301 / 641 / -22.2%, source broker p.2.

## ENRIN (0 kept)
- period label, backlog date, capex 28.0 vs ~30 (both deck, rounded approximate), exports 30.7 vs 32 (4%, deck used): all deleted; "(see flags)" wording removed in 3 places.

## HINDALCO (0 kept)
- all 8 deleted (EBITDA label already deck; capex scope, hybrid MW, renewable label, coal timing, currency basis, copper run rate small, call date). "(see flags)" wording removed in 4 places.

## JSL (0 kept)
- period label, net debt guidance vs actual (not a source conflict), call date, 2 rounding flags: deleted. "(see flags)" removed in 3 places.

## KEI (1 kept)
- Others H1 < Q2: deleted (not a KPI); "see flags" pointer in Others share kept as "H1 figure conflicts" without pointer
- EBITDA margin 11.73 vs 11.09 / 10.62 vs 9.97: deleted (deck used)
- "debt-free" claim: deleted
- exports direction: deleted (deck used)
- inventory days: kept: roughly 90 days of COGS by Mar-27 (concall Plan_KEI) vs elevated around current levels through Mar-27 (concall Neg_KEI)
- QIP interest income: deleted
- blank financial charges: deleted

## LT (0 kept)
- Hyderabad Metro stale date: deleted (timing)

## NATIONALUM (1 kept)
- H1 revenue 11,143 (total income) vs 10,721: deleted (basis note; fact is not a KPI, KPI uses deck 5,419); pointer removed
- coal 4.8 mt vs last year: deleted; pointer removed
- alumina price USD 370-380 vs 350: kept: about USD 370-380/t (concall Plan, spot bullet) vs export prices unlikely to move much above USD 350/t (Neg and Plan surplus bullet)
- refinery and smelter nameplate: deleted

## NMDC (0 kept)
- EBITDA reconciliation (KPI already deck 2,436), Additional Amount label: deleted

## PHOENIXLTD (0 kept)
- net debt/EBITDA 1.2x vs 1.26x, residential psf, GLA 18 vs 19 msft (deck used), completion timing, stale ISMDPL date, Palladium bases, occupancy period: all deleted

## PRESTIGE (0 kept)
- segment totals, hotel ADR/occupancy (2.5%), launch GDV (4%), exit rentals (2.4%), CPP stake, area sum, launched area: all deleted (profile already uses deck numbers)

## SHYAMMETL (1 kept)
- net debt: kept: Rs 192 cr (deck p.45, used) vs Rs 1,277 cr (d) from borrowings 1,331.9 less cash and investments 55.1 (deck p.40)
- capex scope, power capacity, beneficiation status, Alom status, market cap date, FY26 product sum, EBITDA margin base: deleted; "see flags" pointers removed (Alom, capex fact, EBITDA target, share price)

## TATASTEEL (0 kept)
- cost savings 7,140 vs 7,000 (2%), tinplate wording, UK EAF 3 vs 3.2, EBITDA table gap 133 cr: deleted; pointers removed

## ULTRACEMCO (0 kept)
- fuel rate, volume growth (profile uses deck 12.9%), industry growth, segment sum, green power 46.4 vs 47 (deck used), Ultravolt capex, UBS outlets, PAT rounding: all deleted; pointer removed from green_power_mix

## KPI values changed
- BBOX cash_conversion: 35-36 (concall Neg) -> 34.3 (d, deck p.11 / p.9)
- CUMMINSIND total_sales: 3,247 (concall p.3) -> 3,301 (broker p.2)
- CUMMINSIND pbt: 601 (concall p.3) -> 641 (broker p.2)
