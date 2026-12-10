# CEIGALL: memory draft vs Sep-26 quarter documents

Checked 2026-12-09. Sources used, and only these:
- PPT = `cycles/2026Q4/stocks/CEIGALL/screener/Q2FY27/ppt_Nov_2026.txt` (Q2/H1 FY27 investor presentation, 5-Nov-2026). Cited as p.N.
- CC = `cycles/2026Q4/stocks/CEIGALL/concall/Q2FY27/Main_CEIGALL_Q2FY27_6af68694513529a3b5f7a2dd.json` (call of 5-Nov-2026). Cited as chunk index; the JSON repeats chunks, so ranges such as 36-39 are one passage.
- CC-Q1 = `.../concall/Q1FY27/OverallSummary_CEIGALL_Q1FY27_*.txt`.
- SCR = `cycles/2026Q4/stocks/CEIGALL/screener/page.html` (About + peer table).

Units: the PPT reports in INR million; Rs cr = INR mn / 10.

## 1. Claims

| # | Draft claim (conf) | Verdict | What the documents say | Source |
|---|---|---|---|---|
| 1 | Road and highway EPC + HAM: elevated roads, flyovers, bridges, expressways; NHAI main client (high) | confirmed | The segment description matches: "highways, expressways, bridges, flyovers and urban transportation systems". Landmark projects include India's longest 4-lane elevated corridor (Danapur-Bihta, 19.87 km). NHAI is the authority on 9 of 10 HAM projects and on 5 of 18 EPC projects. By our sum, NHAI holds ~Rs 8,350 cr of the Rs 22,681 cr book (~37%), still the largest client. Roads are now only 55% of the order book; see Missed. | PPT p.10, p.12, p.21-23, p.35; SCR About |
| 2 | Base: Ludhiana, Punjab (medium) | partly | The documents say only "humble beginning in Punjab"; Ludhiana as the base is not stated. Punjab's role has shrunk: 49.3% of FY24 revenue, 24.4% of FY26 revenue, and only 11% of the Sep-26 order book. Maharashtra (26%) and Arunachal (14%) are now larger. | PPT p.10, p.26, p.35 |
| 3 | Listing: IPO around Aug-Sep 2024 (medium) | confirmed | The timeline shows "2024: Listed on BSE & NSE". The month is not given. | PPT p.11 |
| 4 | Other work: some airport runways / metro / special bridges (low) | partly | Metro is real: Kanpur, Agra and Jaipur Metro Ph-II, 4% of the order book. Runways appear as the Halwara runway, and tunnels as Ramban-Banihal (6 km twin tube). The list misses the larger new lines: T&D is 21% of the book, renewables (solar + BESS) 16%, and industrial infra 3%. Management lists "11 verticals". | PPT p.10, p.12, p.17, p.35; CC chunk 36-39, 76-77 |
| 5 | Order book ~Rs 10,000-13,000 cr (low) | outdated | The order book is Rs 22,681 cr (INR 2,26,811 mn) at 30-Sep-26. The draft's range fits FY24 (Rs 9,226 cr) and FY25 (Rs 10,806 cr). The book reached Rs 18,554 cr in FY26 and Rs 18,568 cr at Q1 FY27. The draft is about 2x too low for today. | PPT p.20, p.35; CC chunk 36-39; CC-Q1 summary |

## 2. KPIs

| kpi id | Disclosed? | Company's name for it | Page / chunk | Sep-26 quarter value |
|---|---|---|---|---|
| order_inflow | yes | "Order inflow"; "Q2 FY27 Business Development" | PPT p.20, p.34; CC chunk 99-100 | INR 52,047 mn (Rs 5,205 cr). That is Rs 4,500 cr for the Jam Khambhaliya transmission project plus Rs 705 cr for the Lada-Sarli EPC package. The PPT labels the same 52,047 as both Q2 (p.34) and H1 (p.20). The call gives FY27 YTD as "close to INR 5,400 cr" against a Rs 6,000 cr guide; FY26 inflow was Rs 11,332 cr. |
| order_book | yes | "Order Book" | PPT p.20, p.35 | INR 2,26,811 mn (Rs 22,681 cr) |
| book_to_bill | yes | "Book to Bill Ratio (x)"; p.38 prints it as "Bill to Book Ratio" | PPT p.20, p.38; CC chunk 70-72 | 4.8x on FY26; no Sep-26 figure. Our calc: 22,681 / FY26 revenue 4,022 = 5.6x. |
| ham_vs_epc_mix | yes (but three-way, not two-way) | "Revenue Model-Breakup" | PPT p.35; order-book tables p.21-24 | Order book: HAM 37% (Rs 8,410 cr), EPC 25% (Rs 5,605 cr), Tariff Based + DBFOT 38% (Rs 8,666 cr) |
| revenue_guide | yes | "minimum 15%" growth | CC chunk 46-50; CC-Q1 summary | FY27 guide is at least 15%, "will try to overachieve". H1 actual: +16.9% standalone, +21.1% consolidated. |
| ebitda_margin_vs_guide | partly | "The guidance will be same" (level not restated in Q2) | CC chunk 51-56, 76-77; CC-Q1 summary | The guide (from Q1) is 11-12.5% standalone. Q2 actual: standalone 13.4%, consolidated 17.0%. The draft's "low-to-mid teens" overstates the guide. Management also says "13%, 14% EBITDA" for EPC bids. |
| ham_equity_commitment | yes | "total equity required for the entire asset portfolio"; "Invested Equity" per HAM | CC chunk 59-67; PPT p.23 | Total requirement is Rs 2,632 cr, with Rs 1,962 cr pending at the start of FY27. Rs 161 cr went in during H1. Planned: Rs 707 cr in H2 FY27, Rs 730 cr in FY28, Rs 397 cr in FY29. The per-project invested-equity table is on p.23. |
| working_capital_days | partly | "Net Working Capital Days (Consolidated)" | PPT p.43 | FY26 = 49 days (FY25 67, FY24 45); no Sep-26 value. WIP days rose to 98 and creditor days to 124 in FY26. |
| bid_pipeline | partly | "already quoted tenders more than INR 10,000 crores" | CC chunk 99-100 | Bids submitted exceed Rs 10,000 cr (a remark on the call; no formal pipeline table) |

## 3. Missed

| # | What the documents lead with that the draft lacks | Source |
|---|---|---|
| 1 | **Diversification into power is now ~37% of the order book.** T&D is 21% and renewables 16%; roads are down from 85% (FY24) to 69% (FY26) to 55% (Sep-26). The company calls itself "a diversified infrastructure company". | PPT p.6, p.17, p.35; CC chunk 13-16, 36-39 |
| 2 | **Transmission project, Lakadia-Jam Khambhaliya-Jamnagar (LOI from RECPDCL).** Rs 5,700 cr including GST (Rs 4,500 cr in the order book); 765/400 kV, ~300 km of lines; 36 months to build, then 35 years of operation; annual transmission charges INR 6,087 mn. Also the Velgaon 400/220 kV substation (TBCB). This makes Ceigall an asset owner earning tariffs, not only a contractor. | PPT p.11, p.13, p.18, p.24; CC chunk 16, 66-67 |
| 3 | **Renewables / BESS portfolio.** MSKVY 2.0 solar 147 MW + 190 MW (MSEDCL); Morena 600 MWac solar + BESS (Rs 1,488 cr, start "this year looks tough"); KUSUM-C (MP); 150 MW BESS in Punjab (Rs 375 cr). The first 10 MW was commissioned early. Renewables revenue was Rs 143 cr in H1 FY27, nil a year earlier, and management names it the growth driver. | PPT p.18, p.24, p.34; CC chunk 20-21, 46-56, 94-98 |
| 4 | **Third business model: "Tariff Based" + DBFOT = Rs 8,666 cr (38% of the order book).** The draft's EPC-vs-HAM framing misses it. "Developer side" is 73% of the order book, and management bids at a 25% project-IRR hurdle. | PPT p.19, p.24, p.35; CC chunk 70-72, 76-77 |
| 5 | **HAM monetisation programme.** Malout-Abohar has been sold (100%) to Neo Asset Management. Bathinda-Dabwali has a binding offer signed; Jalbehra-Shahbad has a non-binding offer signed, with due diligence under way. Expected: ~Rs 250 cr inflow and ~Rs 540 cr debt off the books, all before Mar-27. | PPT p.25; CC chunk 20-24, 57-58 |
| 6 | **Geographic shift.** Maharashtra is 26% of the order book, Arunachal 14% (six MoRTH Frontier Highway NH-913 packages, Rs 3,128 cr), MP 13%, Bihar 12%, Jharkhand 11%, Punjab 11%. There are new subsidiaries in Singapore and the UAE. | PPT p.10-11, p.22, p.35; CC chunk 17-19 |
| 7 | **Consolidated leverage and cash burn.** Consolidated debt is INR 17,303 mn and net debt INR 13,518 mn; net D/E is 0.6x consolidated vs 0.2x standalone. H1 consolidated operating cash flow was -INR 4,302 mn; management blames HAM (only 40% of payments come from NHAI). | PPT p.36, p.42; CC chunk 40-42, 88-93 |
| 8 | **Standalone vs consolidated margin gap.** Q2 EBITDA margin is 17.0% consolidated vs 13.4% standalone. The extra margin comes from renewables, transmission and HAM subsidiaries, so the draft's single "EBITDA margin" KPI is ambiguous. | PPT p.7-8, p.32; CC chunk 97-98 |
| 9 | **Promoter stake must fall from 82.06% to 75%** under SEBI minimum public shareholding, so a share sale (supply) is coming. Also: asset-light model (rental equipment ~14% of equipment cost) and credit rating IND AA-/Stable. | CC chunk 59-62; PPT p.28 |

## 4. template_fit and valuation

- **template_fit "fits (roads)" is not supported; partly_fits is the right call.** The EPC/order-book template still covers the 62% of the book that is road EPC + HAM. But 38% is tariff-based transmission, solar and BESS assets with 25-35-year operating periods. The company now presents itself as diversified infrastructure, not roads.
- **Valuation: P/E on EPC + HAM at invested equity is supported for the road part.** The documents give per-HAM invested equity (p.23), and monetisation deals price those assets. Two things are missing. First, the tariff-based assets need their own line: invested equity or DCF of annual tariffs (INR 6,087 mn/yr on Lakadia alone). Second, P/E should be on standalone EPC earnings, because consolidated profit includes the asset subsidiaries.

## 5. Score

Claims (5): confirmed 2 / partly 2 / wrong 0 / outdated 1 / not_in_docs 0. KPIs (9): disclosed yes 6 / partly 3 / no 0. Missed items: 9.
