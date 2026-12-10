"""Marks and card text for the six scope-clear candidates that pass the model (Dec-26, Q2 FY27). Same DRAFT rules as scorecard_data.py.
Mark: G/A/R; * = rests on a statement or inference; ! = data caveat. Every number comes from data/evidence/<TICKER>_evidence_Q2FY27.md
(page references are theirs). (d) = derived by the analyst."""

KPIS = ["Volume", "EBITDA per tonne / spread", "Capacity and capex", "Balance sheet", "Cash flow", "Profit (low weight)"]

# valuation inputs for the run-rate EV/EBITDA (H1 FY27 EBITDA x 2): mcap Rs cr (DB 4-Dec), net debt (+) / net cash (-) Rs cr, H1 EBITDA Rs cr
VAL = {
    "RATNAMANI":  dict(mcap=15748, nd=-414,  h1=399.64, nd_note="Mar-26 consolidated net cash (Sep-26 n/d)"),
    "JINDALSAW":  dict(mcap=15003, nd=2174,  h1=732.7,  nd_note="consolidated Sep-26 net debt"),
    "VENUSPIPES": dict(mcap=4022,  nd=-29.7, h1=103.2,  nd_note="pro forma for the Rs 372 cr issue (not in the 30-Sep balance sheet)"),
    "MAHSEAMLES": dict(mcap=6427,  nd=-3701, h1=317.0,  nd_note="company net cash incl. Rs 3,329 cr mutual funds"),
    "GPIL":       dict(mcap=14590, nd=17,    h1=530.0,  nd_note="consolidated Sep-26 (d)"),
    "KSL":        dict(mcap=3630,  nd=-259.6, h1=198.6, nd_note="consolidated Sep-26 (d); operating EBITDA (d)"),
}

C = {}

C["KSL"] = dict(
    name="Kalyani Steels", rank=962, adtv=9.8, ret=-11.6, vs_nm=-4.4, closest="JSL, SAIL (special / alloy steel)",
    verdict="SHORTLIST (conditional)",
    qs="2.5 (**stale: 7-Sep, Q1 FY27**; 2 of 6 dimensions; built on a plant-closure order)", brokers="None",
    pe="12.8x (no forward estimates)", pe_avg="15.4x", pb="1.7x", cash="Net cash Rs 260 cr (d); cash and bank Rs 789 cr = 21.7% of market cap (d)",
    thesis="Special and alloy steel maker with rising margins and net cash on a low multiple; the data is the problem: no volumes, no deck, no call, no guidance, and two unresolved events.",
    marks=[
        ("A!", "Volume n/d. Revenue Rs 494 cr: +8.4% YoY, +6.4% QoQ; H1 +6.7%", "FIL p.7"),
        ("G", "Operating EBITDA margin 21.7% (d): up from 18.7% YoY and 19.7% QoQ. EBITDA/t n/d (margin used as proxy)", "FIL p.7 (d)"),
        ("A!", "H1 capex Rs 51 cr (1.9x depreciation); CWIP Rs 503 cr with the project undescribed; no schedule", "FIL p.8-9"),
        ("G", "Net cash Rs 260 cr (d): borrowings Rs 530 cr vs cash and bank Rs 789 cr", "FIL p.8 (d)"),
        ("A", "H1 OCF 80.9 less capex 51.4 = +29.5 (d); FY26 +79.3 (d); H1 FY26 n/d", "FIL p.9"),
        ("G", "PAT Rs 79.9 cr: +27.7% YoY, +17.0% QoQ; EPS Rs 18.30", "FIL p.7"),
    ],
    flags="No volumes, realisation, guidance, deck, concall or broker: only a scanned results filing (OCR). **Koppal plant:** a CPCB closure order (14-Jul) is in the Q1-era QS text; plant status now n/d, and the Q2 filing is silent. **Promoter family inheritance dispute** (23-Nov news; promoter stakes named incl. Kalyani Steels; effect on control not stated); Chairman change 28-Oct. Mcap rank 962 vs the 1,000 cut-off; liquidity Rs 9.8 cr a day (thin). Pledge and MF holding n/d. DB FY26 EPS differs from the filing (DQ-KSL-2).",
    vs_closest="Against JSL: KSL's margin is rising (21.7%, +3 pp YoY) while JSL's EBITDA/t fell 6% QoQ and its volume guide was cut; KSL is on 12.8x trailing P/E vs JSL 17.5x. But JSL has volumes, guidance, a concall and an outstanding balance sheet disclosure; KSL has none of those.",
    vs_moil="Beats MOIL on every mark that can be measured (spread 🟢 vs 🔴, profit 🟢 vs 🟡) with the same net-cash strength (21.7% of market cap vs MOIL 17%), on a similar multiple (12.8x vs 15.7x P/E; 1.7x P/B for both). Equally thin liquidity (Rs 9.8 cr vs Rs 12.7 cr). It does not 'clearly' beat MOIL until volume, guidance and the Koppal status are known.",
    why="Zero red marks; margin and profit rising; net cash; 12.8x trailing P/E.",
    worry="Almost no operating data; the Koppal closure order and the promoter dispute are unresolved; thin liquidity and a rank near the cut-off.",
    trigger="Add to the shortlist only if (1) Koppal status is confirmed operating, (2) the Dec-26 shareholding shows no pledge above the gate and (3) Q3 margin stays at or above 20%",
    nextq=["Q3 operating EBITDA margin vs 21.7% (d); revenue vs Rs 494.4 cr", "Manufacturing expense at or below 16.6% of revenue (14.8% a year ago)",
           "Koppal CPCB order: any disclosure by 14-Feb-2027", "Cash and bank vs Rs 789.5 cr; borrowings vs Rs 529.9 cr; CWIP vs Rs 503.2 cr; H2 capex vs H1 Rs 51.4 cr",
           "Promoter dispute steps after 23-Nov; Dec-26 shareholding pattern (pledge, MF holding)"],
)

C["MAHSEAMLES"] = dict(
    name="Maharashtra Seamless", rank=740, adtv=26.8, ret=-31.5, vs_nm=-24.2, closest="APL Apollo, Welspun (pipes); Hindalco-style cash-rich value",
    verdict="WATCH",
    qs="7.5 (**stale: 7-Sep, Q1 FY27**; 2 of 6 dimensions)", brokers="None in the DB",
    pe="9.4x (no forward estimates)", pe_avg="8.3x", pb="0.93x", cash="Net cash Rs 3,701 cr = 57.6% of market cap (d); gross debt Rs 5 cr",
    thesis="Seamless-pipe maker with more than half its market cap in net cash and a P/E under 10x; margins fell 41% QoQ, a three-way demerger is pending, and the stock fell 31.5% for no stated reason.",
    marks=[
        ("A", "Total pipe sales 248 kt vs 247 (+0.4%) in H1; Q2 +6.5% YoY. Seamless H1 199 kt (-3.4%); FY27 seamless guide 430 kt reiterated (H2 needs 230 kt, +8%)", "JSON p.9; TR p.6-7"),
        ("R", "Seamless EBITDA/t Rs 9,220: -41% QoQ (15,660), -10.6% YoY. Management calls it 'entirely notional' (inventory valuation); unquantified", "JSON p.9; TR p.4-5"),
        ("G*", "Telangana finishing line to be activated this year; cold-drawn line completed; Rs 852 cr capex from accruals; hot mill timing n/d", "JSON p.15; TR p.6, p.19"),
        ("G", "Net cash Rs 3,701 cr; gross debt Rs 5 cr", "JSON p.13"),
        ("A!", "OCF and FCF n/d; net cash fell Rs 149 cr in H1; working-capital days n/d", "JSON p.13; TR p.9"),
        ("A", "Q2 PAT Rs 78 cr: -40% YoY, -71% QoQ (other income -2 vs +175); H1 Rs 349 cr, -4.1% (H1 governs)", "JSON p.7"),
    ],
    flags="**Price -31.5%, 24 pp behind Nifty Metal: no cause found in sources** (about three-quarters of it before the 13-Nov results, mostly 8-Oct to early Nov, d). **Demerger into three listed entities pending** (exchange approval hoped Jan-Feb 2027; treasury split unanswered). Anti-dumping duty on Chinese seamless pipes runs only to 27-Jan-2027. QS stale (Q1). No broker. Deck basis (standalone-like) differs from consolidated PAT (DQ-MAH-1). 'Notional' margin loss not verifiable from the deck cost lines (DQ-MAH-4). ONGC and oil are 33% of the order book.",
    vs_closest="Against APL Apollo and Welspun: about a fifth of their multiples (EV/EBITDA 4.3x run-rate (d) vs 21.5x and 20.3x; P/E 9.4x vs 33.9x) with comparable pipe-market exposure, but their growth and ROCE are not shared: seamless volumes are flat and EBITDA/t is falling.",
    vs_moil="Cheaper than MOIL on every yardstick (EV/EBITDA 4.3x vs 7.8x, P/E 9.4x vs 15.7x, P/B 0.93x vs 1.7x; net cash 58% vs 17% of market cap) and more liquid (Rs 26.8 cr vs Rs 12.7 cr a day), with the same count of red marks. Event risk is higher than MOIL's (demerger, duty expiry, unexplained fall).",
    why="Deepest value in the screen: net cash is more than half the market cap and earnings are reasonable.",
    worry="Margin down 41% QoQ with an unverifiable explanation; demerger and anti-dumping outcome both land in Jan-Feb 2027; the share price is falling with no stated cause.",
    trigger="Revisit after the Jan-Feb 2027 demerger approval and the 27-Jan duty decision; Q3 seamless EBITDA/t back above Rs 15,660 would confirm the 'notional' claim",
    nextq=["Q3 seamless EBITDA/t above Rs 15,660 (Q1 level); management says 'good margins in the December quarter'", "Seamless sales H2 at least 230 kt (H1 199 kt)",
           "Other income and net cash vs Rs 3,701 cr (Q2 other income -2 vs Q1 175)", "Anti-dumping duty decision before 27-Jan-2027; demerger approval Jan-Feb 2027",
           "Telangana finishing line active by 31-Mar-2027; order book at or above Rs 2,203 cr"],
)

C["RATNAMANI"] = dict(
    name="Ratnamani Metals & Tubes", rank=438, adtv=9.5, ret=-16.0, vs_nm=-8.7, closest="APL Apollo, Welspun (pipes); JSL (stainless)",
    verdict="PASS this cycle",
    qs="7.2 (1-Dec; 4 of 6, no broker; Sep 9.5)", brokers="None in the DB",
    pe="39.7x (FY28E 24.0x)", pe_avg="31.7x", pb="3.8x", cash="Standalone debt-free; consolidated Mar-26 net cash Rs 414 cr (d); Sep-26 n/d",
    thesis="High-end stainless and carbon-steel pipes and tubes with a growing order book; margin fell to 16.3% on freight and the US tariff, and the stock is priced at 40x trailing earnings.",
    marks=[
        ("A!", "Volume n/d. Revenue +13.1% YoY (C) in Q2 but H1 -1.0% (C), -7.8% (S). FY27 revenue guide reiterated: H2 needs +25-40% YoY (d) but only about -0.5% to +6.9% on the Q2 run-rate (d; Q2 includes tariff and freight pass-through)", "JSON p.5-8; CALL p.9"),
        ("R", "EBITDA margin (C) 16.3%: -3.7 pp YoY (20.0%), -2.2 pp QoQ (18.5%). Standalone EBITDA -20% YoY. EBITDA/t n/d", "JSON p.5-8 (d)"),
        ("G", "Spiral Mill-3 and 3LPE plant commissioned; RFSS induction bends start Q3 FY27; Jayva 60% complete", "JSON p.10-11, p.24; CALL p.3"),
        ("G", "Standalone debt-free (Sep-26); consolidated net cash Rs 414 cr at Mar-26", "JSON p.6, p.33; CALL p.2"),
        ("A*", "H1 OCF negative per an analyst, not disputed; figure n/d. Inventory plus receivables stretched by deferred exports", "CALL p.11"),
        ("A", "PAT (C) Rs 133 cr: -14.5% YoY, +24.6% QoQ; H1 -15.1% (S -47%)", "JSON p.5-8"),
    ],
    flags="Liquidity Rs 9.5 cr a day (thin). No broker report, no volumes, no EBITDA/t. QS fell 2.3 and rests on 4 of 6 dimensions. Pledge % n/d (model fields blank). Order book Rs 2,600+ cr, about 20% US at tariff-inflated billing; margin pressure guided 6-12 months. Soft model fails (stg/ltg scores, income CAGR) do not flip the pass flag. Scope: subsidiary RFSS spooling is 39% of Q2 EBITDA (d); RTL is automotive forging.",
    vs_closest="Against APL Apollo: Ratnamani is smaller, thinner (Rs 9.5 cr vs Rs 362 cr a day) and earns a lower and falling margin (16.3% vs APL's rising Rs 5,999/t), at a similar run-rate EV/EBITDA (19.2x (d) vs 21.5x) and a higher P/E (39.7x vs 33.9x).",
    vs_moil="Does not clearly beat MOIL: one red mark each, but thinner liquidity (Rs 9.5 cr vs Rs 12.7 cr), a far higher multiple (P/E 39.7x vs 15.7x; P/B 3.8x vs 1.7x) and no volume data.",
    why="Debt-free, specialist order book, upgraded credit rating (standalone AA+).",
    worry="Margin down on freight and tariff, 40x P/E, thin trading, and an H2 revenue guide that is +25-40% YoY (but only about 0 to +7% on the Q2 run-rate, which includes pass-through).",
    trigger="Revisit if Q3 consolidated EBITDA margin is back above 18% and H1 OCF is positive",
    nextq=["Q3 consolidated margin vs 16.3% (management: 'around same level')", "Standalone H2 revenue at least Rs 2,155 cr (about Rs 1,077 cr a quarter)",
           "Order book at or above Rs 2,600 cr and RFSS Rs 3,000 cr", "Standalone other expenses vs 21.3% of revenue (freight guided elevated 6-12 months)", "H1 OCF and Sep-26 inventory plus receivables from the filed Q2 results"],
)

C["JINDALSAW"] = dict(
    name="Jindal SAW", rank=453, adtv=47.0, ret=-16.0, vs_nm=-8.8, closest="Welspun (line pipe), APL Apollo; JSW / Jindal Steel (pellets)",
    verdict="PASS this cycle",
    qs="5.8 (1-Dec; 6 of 6; Sep 5.7)", brokers="Systematix Buy, TP Rs 362 (8x EV/EBITDA); 360 ONE Buy, TP Rs 423 (news)",
    pe="27.5x (FY28E 9.6x; FY28E EPS is 2.85x LTM)", pe_avg="13.8x", pb="1.19x", cash="Consolidated net debt Rs 2,174 cr; standalone Rs 2,245 cr, 1.45x LTM EBITDA (d), down 32% YoY",
    thesis="Water and oil-and-gas pipes plus pellets with a big order book and falling debt; profit collapsed, MENA exports have been halted since March, and the model flags a promoter pledge.",
    marks=[
        ("G", "Pipe sales 370 kt: +2.2% QoQ; H1 732 kt, +18.3% YoY. FY27 guide 'above FY26' needs only >644 kt in H2 (vs 757 kt H2 FY26). Pipe order book 1.73 mt, -10% YoY", "JSON p.6-7; CALL p.12"),
        ("R", "Standalone EBITDA margin 6.8%: -3.0 pp YoY (9.8%), -2.3 pp QoQ (9.1%); H1 EBITDA -32%. Blended EBITDA/t Rs 3,841 (d) vs 5,295 in Q1", "JSON p.4-5, p.7 (d)"),
        ("A", "MENA exports halted since March (force majeure); ~600,000 t Saudi job-work order delayed; Abu Dhabi plant ~50%; Abu Dhabi seamless (USD ~330 mn) financial closure pending", "JSON p.7, p.11-12; CALL p.5-8"),
        ("G", "Standalone net debt Rs 2,245 cr, 1.45x LTM EBITDA (d), -4.3% QoQ, -32% YoY", "JSON p.4-5; CALL p.3"),
        ("G*", "OCF n/d; working-capital debt fell 5.3% QoQ and 37.5% YoY, net debt down", "JSON p.5"),
        ("R", "Standalone PAT Rs 707 mn: -10.8% YoY, -35.6% QoQ; PBT Rs 440 mn (-58% YoY); PAT above PBT only on a Rs 267 mn prior-year tax claim; H1 PAT -59%", "JSON p.4"),
    ],
    flags="**Pledge:** model fields read 21.5% and 13.6% (my reading: share of promoter holding and share of total shares; the column meaning is not stated), above the draft gate of 10% of promoter holding, while the model's own flag passes (its cut-offs are 39.4 and 17.1); classify pledge vs non-disposal undertaking before ranking (DQ-JSA-10). MENA force majeure; order book shrinking; JITF-NTPC arbitration (Rs 1,891 cr, hearing 22-Jan-2027). Q2 sales table year-ago column mislabelled (DQ-JSA-1). Soft model fails: income CAGRs, 3m price change.",
    vs_closest="Against Welspun: both have large order books, but Welspun's EBITDA is up 25% YoY with net cash and no pledge flag, while Jindal SAW's is down 32% in H1 with net debt. Cheaper on forward P/E (9.6x vs 20.9x) only if FY28E EPS (2.85x trailing) arrives.",
    vs_moil="Two red marks (spread and profit) vs MOIL's one, plus a pledge flag. Better liquidity (Rs 47 cr vs Rs 12.7 cr) and a Buy from two houses, but it does not beat MOIL on the marks.",
    why="Order book USD 1.1 bn plus LOIs, debt falling, cheap on FY28E, liquid.",
    worry="Two red marks, MENA halt, shrinking order book, and a 21.5% promoter pledge.",
    trigger="Revisit when the pledge is classified as a non-disposal undertaking (or released) and Q3 standalone EBITDA margin is at or above 10%",
    nextq=["Q3 standalone margin at or above 10% (Q2 6.8%; mgmt 'towards double-digit')", "LOIs of USD 625 mn converted by the Q3 results; order book at or above Rs 16,200 cr",
           "H2 pipe sales above 644 kt", "Standalone net debt at or below Rs 2,245 cr at 31-Dec-26", "Abu Dhabi seamless financial closure; MENA shipments resuming; pledge classification"],
)

C["VENUSPIPES"] = dict(
    name="Venus Pipes & Tubes", rank=927, adtv=46.4, ret=-8.9, vs_nm=-1.7, closest="APL Apollo (branded pipes); JSL (stainless)",
    verdict="PASS this cycle",
    qs="None in S3", brokers="ICICI Direct Buy, TP Rs 2,340 (multiple n/d)",
    pe="35.0x (38.9x post-issue; FY28E 20.7x)", pe_avg="49.8x", pb="6.0x (3.7x pro forma)", cash="Net debt Rs 342 cr at 30-Sep, 1.70x LTM EBITDA (d); about net cash after the Rs 372 cr issue (pro forma)",
    thesis="Stainless pipes maker moving into fittings and spooling for data centres; revenue is up 24% but profit has been flat for seven quarters and it trades at 35x.",
    marks=[
        ("A!", "Volume (tonnes) n/d. About 8% H1 volume growth vs the ~15% FY27 target; H2 'will look stronger'. Revenue +23.9% YoY", "CC p.5-8, p.18; JSON p.14"),
        ("R", "EBITDA margin 14.3%: -2.0 pp YoY (16.3%), -1.8 pp QoQ (16.1%). EBITDA/kg Rs 62 vs Rs 64", "JSON p.13-14; CC p.7-9"),
        ("G", "Second seamless line from May-26; spooling commercial from Oct-26; data-centre capacity Jan-Feb 2027; FY27 capex Rs 130-140 cr", "CC p.8, p.12-13; JSON p.8"),
        ("G", "Net debt Rs 342 cr, 1.70x LTM EBITDA (d), up from 1.35x; Rs 372 cr preferential issue not yet in the balance sheet", "JSON p.15; CC p.2, p.13"),
        ("A", "H1 OCF 44.4 (+28%) less capex about 105 = about -61 (d); OCF/EBITDA 43% vs 59% in FY26", "JSON p.16; CC p.12"),
        ("A", "PAT Rs 26.0 cr: -0.3% YoY, -1.5% QoQ; Rs 24-26 cr for seven quarters while revenue rose 258 to 361", "JSON p.13-14; CC p.13"),
    ],
    flags="**No QS.** No tonnes or realisation in the deck or call. Preferential issue of 2.23 mn shares at Rs 1,670 raised the share count by ~10.8% (d) and is not in the 30-Sep balance sheet. Mcap rank 927 is close to the 1,000 cut-off. Only one broker (ICICI Direct) with no stated multiple. Scope: stainless pipes (nickel exposure); data-centre spooling is a move into engineered piping.",
    vs_closest="Against APL Apollo: similar run-rate EV/EBITDA (19.3x (d) pro forma vs 21.5x) but with a margin falling, profit flat and no tonnes disclosed, versus APL's rising EBITDA/t, +27% profit and net cash. APL is also far more liquid (Rs 362 cr vs Rs 46 cr a day).",
    vs_moil="One red mark each, but 2.2x MOIL's P/E (35.0x vs 15.7x) and 3.5x its P/B (6.0x vs 1.7x) with no QS and flat profit. Not a better holding.",
    why="Liquid, new high-margin lines (spooling, fittings), pro forma net cash.",
    worry="Priced for growth that has not shown up in profit; margin falling; no QS; dilution.",
    trigger="Revisit if Q3 EBITDA/kg is back above Rs 62 and spooling revenue reaches ~Rs 70 cr in H2",
    nextq=["EBITDA/kg above Rs 62; pipe margin back near 16%", "Gross borrowings at 31-Mar-27 vs Rs 382 cr with about Rs 344 cr repaid",
           "H2 spooling about Rs 70 cr and fittings Rs 40-50 cr (Q2: nil and Rs 8.9 cr)", "Q3 volume growth above 8% YoY if tonnes are disclosed", "Order book at or above Rs 670 cr; data-centre capacity live Jan-Feb 2027"],
)

C["GPIL"] = dict(
    name="Godawari Power & Ispat", rank=466, adtv=31.0, ret=-7.8, vs_nm=-0.6, closest="Shyam Metalics (integrated pellets, sponge, steel); NMDC (iron ore); JSW / Jindal Steel",
    verdict="PASS this cycle",
    qs="9.0 (1-Dec; **2 of 6 dimensions, news only**; Sep 6.2)", brokers="None",
    pe="18.9x (FY28E 11.2x; FY28E EPS is +82% on FY27E)", pe_avg="14.5x", pb="2.5x", cash="Net debt Rs 17 cr at Sep-26 vs net cash Rs 718 cr at Mar-26 (d; definition-sensitive, DQ-GPIL-5)",
    thesis="Integrated iron-ore, pellet and steel maker with captive mines; FY27 mining and pellet guidance was cut, margins fell from 19% to 12% and PAT -62% QoQ, while capex flows into battery storage.",
    marks=[
        ("R", "Pellet sales +42% YoY but FY27 production guide cut: mining 3.4 -> 2.5 mt, pellets 4.0 (or 4.4) -> 3.5 mt. H2 mining must run +69% on Q2 (d)", "DECK p.14, p.19; TR p.4"),
        ("R", "EBITDA margin 12.0%: -7.1 pp QoQ (19.1%), -7.9 pp YoY (19.9%). EBITDA Rs 196 cr, -41% QoQ. Pellet realisation Rs 9,354/t, -10% QoQ. EBITDA/t n/d", "DECK p.15, p.17"),
        ("A", "100 MW solar slipped ~2 months (Dec-26); CRM Dec-27 'might stretch to March 28'; mining permissions 'substantial delay' (tree felling 19-Nov, dumping 4-Dec); 45% of project cost is battery storage and containers", "TR p.5, p.9, p.14; DECK p.23-26"),
        ("G!", "Net debt Rs 17 cr, 0.01x LTM EBITDA (d); net cash Rs 718 cr at Mar-26 (company says Rs 837 cr at FY26)", "DECK p.18, p.29"),
        ("A*", "No cash-flow statement. Net cash swung by about Rs 735 cr in H1 (d) with capex of Rs 1,328 cr to date on listed projects; management cites 'free cash about Rs 900 cr'", "DECK p.18, p.26; TR p.7"),
        ("R", "PAT Rs 85 cr: -62% QoQ, -47% YoY; H1 -19%. Exceptional item Rs -22 cr (nature n/d)", "DECK p.17"),
    ],
    flags="**QS 9.0 rests on news only (2 of 6 dimensions) and does not fit the fundamentals.** No broker content. FY27 pellet guidance baseline conflicts (4.0 vs 4.4 mt; DQ-GPIL-1). Q3 outlook conflicts ('similar to Q2' vs 'some improvement'; DQ-GPIL-8). Management says Q4 improves slightly and normal margins return from Q1 FY28. Borderline scope: BESS, EPC and CRM diversification. Pledge and MF holding % n/d.",
    vs_closest="Against Shyam Metalics: Shyam's margins and profit are rising with net cash and a rising volume; Godawari's are falling with a guidance cut. On P/E Godawari is cheaper (18.9x vs 27.3x) because earnings are lower.",
    vs_moil="Three red marks (volume guide cut, spread, profit) vs MOIL's one, and a QS that is flattering. Better liquidity (Rs 31 cr vs Rs 12.7 cr) does not offset it.",
    why="Captive 165 mt mines, low net debt, 11x FY28E, liquid.",
    worry="Guidance cut, margin and profit down sharply, delayed mining permissions, and capital going into batteries.",
    trigger="Revisit if mining output recovers above 0.76 mt a quarter (needed for the 2.5 mt guide) and Q3 EBITDA margin is above 12%",
    nextq=["Mining production above 447,820 t in Q3; 1.51 mt needed in H2", "Beneficiation plant (5.4 mtpa) commissioned by 31-Dec-26; 100 MW solar and 45 MWh BESS by Dec-26",
           "Q3 EBITDA margin vs 12.0% (mgmt: similar to Q2); pellet realisation vs Rs 9,354/t", "Net debt at 31-Dec-26 vs Rs 17 cr; balance capex Rs 791 cr (BESS) and Rs 991 cr (CRM)", "Merchant high-grade pellet sales resuming in Q4 FY27"],
)

ORDER = ["KSL", "MAHSEAMLES", "RATNAMANI", "JINDALSAW", "VENUSPIPES", "GPIL"]  # shortlist first


def reds(t):
    return sum(1 for m in C[t]["marks"] if m[0].startswith("R"))


def ems(m):
    return {"G": "\U0001F7E2", "A": "\U0001F7E1", "R": "\U0001F534"}[m[0]] + (m[1:] if len(m) > 1 else "")


def runrate(t):
    v = VAL[t]
    return round((v["mcap"] + v["nd"]) / (v["h1"] * 2), 1)
