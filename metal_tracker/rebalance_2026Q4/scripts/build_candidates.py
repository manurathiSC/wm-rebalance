"""Render the candidates report and marks CSV. Run: python -I build_candidates.py (reads candidates_data.py and scorecard_data.py)."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from candidates_data import C, ORDER, KPIS, VAL, reds, ems, runrate
import scorecard_data as H
ROOT = Path(__file__).resolve().parent.parent
D, R = ROOT / "data", ROOT / "report"

import re as _re
def narr(t):
    p = D / "narrative" / f"{t}_synthesis_Q2FY27.md"
    if not p.exists():
        return "*(narrative synthesis not available)*"
    s = p.read_text(encoding="utf-8")
    i = s.find("## 1.")
    s = s[i:] if i >= 0 else s
    s = _re.sub(r"## 6\..*?(?=\n## 7\.)", "", s, flags=_re.S)
    s = _re.sub(r"^## ", "#### ", s, flags=_re.M)
    return ("#### Hypothesis, catalysts and risks (concall, QS and brokers)\n\nSource: `../data/narrative/%s_synthesis_Q2FY27.md` (built from the narrative pack). Tags: [marks] already in a mark or number above; [card] elsewhere on the card; [evidence] only in the evidence file; [MISSING] not shown before this block. Marks and calls are not changed by this block.\n\n" % t) + s

with open(D / "marks_candidates_Q2FY27.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["ticker", "kpi", "mark", "number", "source", "verdict", "red_count"])
    for t in ORDER:
        for k, (m, n, s) in zip(KPIS, C[t]["marks"]):
            w.writerow([t, k, m, n, s, C[t]["verdict"], reds(t)])

L = []; A = L.append
moil = H.S["MOIL"]
A("# Metal Tracker: candidates for the Dec-26 rebalance")
A("")
A("Data: Q2 FY27 results; prices 16-Sep to 3-Dec-2026; DB 4-Dec-2026; model flags from `summary_data_2026-12-03_mf_2_5_non_model.xlsx` with `model_final` beside it. Prepared 2026-12-08. Evidence per stock (numbers with pages): `data/evidence/<TICKER>_evidence_Q2FY27.md`; marks follow the same **draft** rules as the holdings (unconfirmed). Companion to [metal_decisions_Q2FY27.md](metal_decisions_Q2FY27.md). **Scope:** the six names that pass the model and are clearly in scope. The seven scope-pending names and VSSL are not scored (they wait on theme decision M2). The theme-scope screen for pipes assumes pipes stay in (held sub-industry).")
A("")
A("## Bottom line")
A("**No candidate clearly beats the weakest holding (MOIL), so I would not replace anything this cycle.** One name is worth shortlisting, with conditions: **Kalyani Steels** (the only candidate with no red marks), but it has almost no operating data. **Maharashtra Seamless** is the cheapest name in the screen and goes on a watch list until its demerger and duty decisions land in Jan-Feb 2027. The other four are passes this cycle: Godawari Power (3 red marks, guidance cut), Jindal SAW (2 red marks and a pledge flag), Ratnamani and Venus Pipes (a red mark each and 35-40x P/E).")
A("")
A("All six fell since 16-Sep (-8% to -32%); none outperformed Nifty Metal (-7.2%). The basket has 12 stocks and the draft ideal is fewer than 15, so up to two additions would not need an exit. The basket already has 21.4% in two pipe names (APL Apollo and Welspun), so adding pipe candidates deepens a sub-sector that is also the one with the ASM question.")
A("")
A("## Your decisions (4)")
A("")
A("| # | Decision | My suggestion | Why |")
A("|---|---|---|---|")
A("| **C1** | **Kalyani Steels:** shortlist it? | **Shortlist, do not add yet** | Zero red marks, margin 21.7% (+3 pp YoY), PAT +27.7%, net cash, 12.8x P/E. But no volumes, deck, call, guidance or broker; QS is Q1-era and built on a plant-closure order (Koppal); the promoter family dispute names Kalyani Steels; liquidity Rs 9.8 cr a day; rank 962 of the 1,000 cut-off. Add it only if (1) Koppal is confirmed operating, (2) the Dec-26 shareholding shows no pledge above the gate, (3) Q3 margin holds at 20% or more. |")
A("| **C2** | **MOIL:** replace it with a candidate? | **No** | The rule is that a candidate must clearly beat the weakest holding. Kalyani beats it on the marks but not on data; Maharashtra Seamless is cheaper and more liquid but has a pending demerger and an unexplained 31.5% fall. |")
A("| **C3** | **Jindal SAW pledge:** how do you want it treated? | **Flag it; classify before ranking** | The model passes its pledge check, but its own pledge fields read 21.5% and 13.6% (my reading: of promoter holding and of total shares), above the draft gate of 10% of promoter holding. Whether it is a margin pledge or a non-disposal undertaking is not in the sources (Oberoi was a non-disposal undertaking in the Realty review). |")
A("| **C4** | **Scope (M2):** score the seven pending-scope names (PTC Industries, Usha Martin, Gravita, Jain Resource Recycling, MIDHANI, Shivalik Bimetal, Bansal Wire) and VSSL? | **Only after you decide M2** | They pass the model, but whether recyclers, wire, castings and defence alloys are in the theme is your call. Shivalik Bimetal is also on ASM Stage I. |")
A("")
A("## The six on one screen")
A("")
A("Sorted by verdict. 'vs NM' = return minus Nifty Metal (-7.2%) since 16-Sep.")
A("")
A("| Candidate | Verdict | Mcap rank | ADTV (Rs cr) | Return | vs NM | 🔴 | Why consider | Main worry |")
A("|---|---|---|---|---|---|---|---|---|")
for t in ORDER:
    c = C[t]
    A(f"| {c['name']} | **{c['verdict']}** | {c['rank']} | {c['adtv']} | {c['ret']:+.1f}% | {c['vs_nm']:+.1f} pp | **{reds(t)}** | {c['why']} | {c['worry']} |")
A("")
A("## Health check (🟢 good, 🟡 watch, 🔴 problem; `*` statement or inference, `!` data caveat)")
A("")
A("| | Volume | EBITDA/t or spread | Capex | Balance sheet | Cash flow | Profit | 🔴 |")
A("|---|---|---|---|---|---|---|---|")
for t in ORDER:
    A(f"| {C[t]['name']} | " + " | ".join(ems(m[0]) for m in C[t]['marks']) + f" | **{reds(t)}** |")
A(f"| *MOIL (weakest holding)* | " + " | ".join(H.ems(m[0]) for m in moil['marks']) + f" | **{H.reds('MOIL')}** |")
A("")
A("## Head-to-head with the weakest holding (MOIL)")
A("")
A("Rule (draft): a candidate replaces a holding only if it clearly beats the weakest holding. Valuation is context, not a mark. EV/EBITDA is the run-rate (H1 FY27 x 2), see [LEARN_metal_analysis.md](../../LEARN_metal_analysis.md).")
A("")
hdr = "| | " + " | ".join(C[t]["name"] for t in ORDER) + " | **MOIL** |"
A(hdr); A("|---|" + "---|" * (len(ORDER) + 1))
A("| **🔴 count** | " + " | ".join(str(reds(t)) for t in ORDER) + f" | {H.reds('MOIL')} |")
A("| **P/E, last 12 months** | " + " | ".join(C[t]["pe"].split(" (")[0] for t in ORDER) + " | 15.7x |")
A("| **P/E on 5-year average EPS** | " + " | ".join(C[t]["pe_avg"] for t in ORDER) + " | 15.3x |")
A("| **P/B (FY26 book)** | " + " | ".join(C[t]["pb"].split(" (")[0] for t in ORDER) + " | 1.7x |")
A("| **EV/EBITDA, run-rate (d)** | " + " | ".join(f"{runrate(t)}x" for t in ORDER) + " | 7.8x |")
A("| **Net cash (debt) % of mcap (d)** | +7.2% (cash and bank 21.7%) | +57.6% | +2.6% (Mar-26) | -14.5% | +0.7% (pro forma) | -0.1% | +16.9% |")
A("| **Liquidity (Rs cr a day)** | " + " | ".join(str(C[t]["adtv"]) for t in ORDER) + " | 12.7 |")
A("| **QS** | " + " | ".join(C[t]["qs"].split(" (")[0] for t in ORDER) + " | 8.2 (stale) |")
A("| **Return vs Nifty Metal** | " + " | ".join(f"{C[t]['vs_nm']:+.1f} pp" for t in ORDER) + f" | {moil['vs_nm']:+.1f} pp |")
A("")
A("Net-cash basis: KSL, Ratnamani (Mar-26), GPIL from consolidated company documents; Venus pro forma for the Rs 372 cr issue; Jindal SAW consolidated net debt.")
A("")
A("**Reading it:** only Kalyani has fewer red marks than MOIL (0 vs 1), and only Maharashtra Seamless is clearly cheaper than MOIL on every yardstick. No candidate has MOIL's mix of cash and a low multiple together with clean marks and good data.")
A("")
A("## How each compares with the closest holding")
A("")
A("| Candidate | Closest holding | Comparison |")
A("|---|---|---|")
for t in ORDER:
    A(f"| {C[t]['name']} | {C[t]['closest']} | {C[t]['vs_closest']} |")
A("")
A("## What the narrative adds (2026-12-08)")
A("")
A("Concall summaries, QS evidence and broker theses were read after the first version. **They change no mark and no verdict.** New points (full blocks in each card):")
A("")
A("- **Kalyani Steels:** the Koppal closure order (14-Jul) fell inside the quarter, yet Q2 revenue rose 6.4% QoQ; whether the plant closed, and Koppal's share of output, is in no file. QS 2.5 (stale, news-only) points the other way from the shortlist.")
A("- **Maharashtra Seamless:** the only sizing of the 'notional' margin loss is an analyst's, about Rs 64 cr (d); the company gave no number. QS (7.5, Q1-era) cannot test the red mark: the demerger, the fall and the results all came after its window.")
A("- **Ratnamani:** the revenue guide is +25-40% YoY (d) but only about -0.5% to +6.9% on the Q2 run-rate (d); Q2 includes tariff and freight pass-through. QS 7.2 reads better than PASS; its fall from 9.5 is mostly a basis change.")
A("- **Jindal SAW:** Systematix projects net debt rising from Rs 37.1bn to Rs 72.8bn by FY29E, against the company's Rs 21.7bn and our 'debt falling'; QS says nothing on the pledge.")
A("- **Venus Pipes:** only Rs 29 cr of the Rs 185 cr data-centre LOI is firm and none of it was in H1 revenue; no QS exists to compare.")
A("- **Godawari:** QS 6.2 -> 9.0 is mostly a basis change (call dimensions dropped; news-negatives 5 -> 10); on the same news-only basis it moved 6.0 -> 9.0. QS 9.0 counts capex approvals as positives and cannot see the guidance cut.")
A("- **WB is not used** (DB WB dated 2026-09-09; S3 not checked).")
A("")
A("## Open data checks")
A("1. **Kalyani Steels:** Koppal plant status; promoter, pledge and MF holding (Dec-26 shareholding, due mid-Jan 2027); volumes, guidance and capex project (none in the filing).")
A("2. **Jindal SAW:** pledge classification (margin pledge or non-disposal undertaking) and the model's pledge cut-off.")
A("3. **Maharashtra Seamless:** cause of the 31.5% fall (no source); whether the 'notional' margin loss is real (cost lines do not verify it); basis of the deck (standalone or consolidated).")
A("4. **Venus Pipes:** tonnes and realisation (not in the deck or call); no QS; post-issue share count.")
A("5. **Godawari Power:** its QS of 9.0 rests on 2 of 6 dimensions and conflicts with the fundamentals; FY27 pellet guidance baseline (4.0 vs 4.4 mt).")
A("6. **Ratnamani:** volumes, EBITDA/t, Sep-26 net cash and H1 operating cash flow (none disclosed).")
A("7. **All six:** no daily price file is frozen, so price causes are 'not found in sources'; model run and MF cut-off still open (decision D4).")
A("")
A("---")
A("")
A("# Candidate cards")
for i, t in enumerate(ORDER, 1):
    c = C[t]
    A("")
    A(f"## {i}. {c['name']} ({t}): {c['verdict']}")
    A("")
    A(f"**Thesis:** {c['thesis']}")
    A("")
    A(f"**Price and size:** return {c['ret']:+.1f}% ({c['vs_nm']:+.1f} pp vs Nifty Metal); market-cap rank {c['rank']} (cut-off 1,000); liquidity Rs {c['adtv']} cr a day.")
    A("")
    A("| KPI | Mark | Number | Source |"); A("|---|---|---|---|")
    for k, (m, n, s) in zip(KPIS, c["marks"]):
        A(f"| {k} | {ems(m)} | {n} | {s} |")
    A("")
    A(f"**Valuation (context, not a mark; d):** P/E {c['pe']}; P/E on 5-year average EPS {c['pe_avg']}; P/B {c['pb']}; EV/EBITDA run-rate {runrate(t)}x ({VAL[t]['nd_note']}). {c['cash']}.")
    A("")
    A(f"**QS:** {c['qs']}. **Brokers:** {c['brokers']}.")
    A("")
    A(f"**Open flags:** {c['flags']}")
    A("")
    A(narr(t))
    A("")
    A(f"**Against the closest holding:** {c['vs_closest']}")
    A("")
    A(f"**Against MOIL (weakest holding):** {c['vs_moil']}")
    A("")
    A(f"**Next quarter:** {c['trigger']}.")
    A("")
    for j, n in enumerate(c["nextq"], 1):
        A(f"{j}. {n}")
    A("")
    A(f"**Sources:** `../data/evidence/{t}_evidence_Q2FY27.md`; `../data/ppt/PPT_{t}_Q2FY27_*.json` and `../data/filings/{t}/` where present; `../data/text/{t}.md`.")
A("")
A("---")
A("Changelog: 2026-12-08 first version.")
(R / "metal_candidates_Q2FY27.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("ok", {t: (reds(t), runrate(t)) for t in ORDER})
