"""Render marks CSV, decisions page and scorecards from scorecard_data.py + the return-attribution CSV.
Run:  python build_reports.py   (reads ../data, writes ../data/marks_Q2FY27.csv and ../report/*.md)"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from scorecard_data import KPIS, ORDER, S, reds, ems  # noqa: E402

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
attr = {r["ticker"]: r for r in csv.DictReader(open(D / "return_attribution_SCTR_0008_2026-09-16_to_2026-12-03.csv", encoding="utf-8"))}

SHORT = {
    "JSWSTEEL": ["7.46 mt, +13%", "Rs 13,326/t, -11% QoQ", "capex on plan", "1.28x", "FCF + (stated)", "PAT +222%"],
    "TATASTEEL": ["7.92 mt, flat", "Rs 13,462/t, +17%", "UK slips to Q4", "2.4x", "+1,880 cr (d)", "PAT +16% (one-off)"],
    "JINDALSTEL": ["2.38 mt, +27%", "Rs 10,529/t, -12% QoQ", "Angul 10k tpd", "1.51x", "FCF + (inferred)", "PAT +21%; H1 -24%"],
    "SAIL": ["5.2 mt; guide cut to 21", "Rs 8,771/t (d), -16% QoQ", "capex 15k kept", "D/E 0.34x", "OCF n/d", "PAT x4.2"],
    "SHYAMMETL": ["15.49 lakh t, +26%", "Rs 5,313/t (d), -4% QoQ", "on schedule", "0.12x", "+253 cr H1 (d)", "PAT +96% (dep.)"],
    "WELCORP": ["305 kmt, -18.5%", "margin 16.8%, -1.7 pp QoQ", "KSA ready Q3 FY27", "net cash 3,887 cr", "+1,623 cr H1 (d)", "PAT +13%"],
    "JSL": ["664 kt, +2.5%; guide cut", "Rs 21,600/t, -6% QoQ", "capex kept; HAPL late", "0.55x", "OCF n/d", "PAT +11% (one-off)"],
    "HINDALCO": ["345 kt, +1%", "$2,125/t, -9% QoQ", "Bay Minette on track", "1.80x", "+2,600 cr H1 (d)", "PAT +59% (one-offs)"],
    "NATIONALUM": ["metal +8%; alumina -14%", "margin 44.5%, -6.6 pp QoQ", "5th stream ~1 mo late", "cash ~12,000 cr", "cash up (inferred)", "PAT +28%; -8% QoQ"],
    "NMDC": ["sales -2%; prod +19%", "Rs 5,488/t, flat QoQ", "pellet plant not live", "net cash 8,158 cr", "+1,773 cr H1 (d)", "PAT -2%"],
    "MOIL": ["sales +16%", "Rs 9,025/t, -10% QoQ", "plants under repair", "no debt", "+38 cr H1 (d)", "Q2 -12%; H1 +22.5%"],
    "APLAPOLLO": ["963k t, +13%; guide withdrawn", "Rs 5,999/t, +9% QoQ", "capacity still 5 Mt", "net cash 16,281 mn", "FCF 1,795 mn H1", "PAT +27%"],
}

# --- marks CSV -------------------------------------------------------------------------------
with open(D / "marks_Q2FY27.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["ticker", "weight_start_pct", "kpi", "mark", "number", "source", "call", "mechanical_result", "red_count"])
    for t in ORDER:
        s = S[t]
        for k, (m, n, src) in zip(KPIS, s["marks"]):
            w.writerow([t, s["w"], k, m, n, src, s["call"], s["mech"], reds(t)])

# --- decisions page ----------------------------------------------------------------------------
n_hold = sum(1 for t in ORDER if S[t]["call"] == "HOLD")
n_rev = sum(1 for t in ORDER if S[t]["call"] == "HOLD-REVIEW")

def row_call(t):
    s = S[t]; a = attr[t]
    ret = f"{s['ret']:+.1f}%"; vs = f"{s['vs_nm']:+.1f} pp"
    call = f"**{s['call']}**"
    return f"| {s['name']} | {call} | {s['w']:.2f}% | {ret} | {vs} | {s['why']} | {s['worry']} | {s['trigger']} |"

lines = []
A = lines.append
A("# Metal Tracker: what to decide for the Dec-26 rebalance")
A("")
A("Data: Q2 FY27 results (quarter to 30-Sep-2026); prices 16-Sep to 3-Dec-2026 (index series ends 3-Dec); **narrative (call positives and negatives, QS evidence, street view) added 2026-12-08: see \"What the narrative adds\" below and each card**; model flags from `summary_data_2026-12-03_mf_2_5_non_model.xlsx` (model date 20-Nov, trading flag 2-Dec) with `model_final` beside it. Prepared 2026-12-07. Numbers and sources are in [metal_scorecards_Q2FY27.md](metal_scorecards_Q2FY27.md); source conflicts are in [data_qa_Q2FY27.md](data_qa_Q2FY27.md). **The mark rules are drafts you have not confirmed (decision D5).** This page covers the 12 holdings only; the candidate review is the next step.")
A("")
A("## Bottom line")
w_ = S["WELCORP"]["w"] + S["APLAPOLLO"]["w"]
A(f"**No holding has hit the draft exit rule on fundamentals.** {n_hold} HOLD, {n_rev} HOLD-REVIEW. The basket is 3.4 pp ahead of Nifty Metal (-3.84% vs -7.23%), but one stock, APL Apollo (-25.7%), cost 3.05 pp; Shyam Metalics (+28.7%) added 3.04 pp.")
A(f"**The one thing that could force an exit is the ASM rule.** Welspun Corp is on ASM Stage I (finlens 6-Dec, NSE list 27-Nov) and APL Apollo's status is disputed between sources. Together they were {w_:.1f}% of the basket at the last rebalance. The draft rule exits on any ASM listing; I suggest otherwise (D2). **Check both on NSE live first.**")
A("")
A("## Your decisions (5)")
A("")
A("| # | Decision | My suggestion | Why |")
A("|---|---|---|---|")
A("| **D1** | **APL Apollo** (largest holding, 11.89%): keep on review, or act now? | **Keep on review** | Unit economics hold (EBITDA/t Rs 5,999, +15% YoY; net cash Rs 1,628 cr; profit +27%). The 1-Dec revision (reported by news and four brokers, no filing in the pack) removes the Rs 28,000 cr debt-funded asset purchase, and the stock closed at Rs 1,580 on 3-Dec, ~31% below the Rs 2,301.40 open-offer price. Against that: company-wide FY27 volume guidance was withdrawn (H1 +3.6% vs 15-20%), Tata could reach 42.47%, and CCI and SEBI approvals are pending. If ASM is confirmed, see D2. |")
A("| **D2** | **ASM rule:** is an ASM listing an automatic exit for a tracker holding (draft rule), or a flag? | **A flag at Stage I; exit at Stage II or higher, or any GSM** | Welspun's fundamentals are strong (order book ~Rs 50,000 cr, net cash Rs 3,887 cr, guidance intact) and Stage I is the lowest stage. The model passes Welspun because its ASM check counts only some stages, so the model and the exchange list disagree. If you keep the draft rule, Welspun is an EXIT and APL Apollo is one if its ASM listing is confirmed. |")
A("| **D3** | **Tata Steel:** is last quarter's 'cut if Europe EBITDA is still negative at H1' met? | **Treat as met on the combined view, keep on review, move the exit test to Q4** | The company gives no combined Europe figure. Netherlands H1 is +EUR 76m and UK H1 is -GBP 83m; a rupee sum I derived (before eliminations) is -Rs 231 cr for H1 but +Rs 71 cr for Q2. Netherlands restarted in August. The UK is guided to break-even only in Q4. |")
A("| **D4** | **Model MF-SDP check:** does it apply to current holdings, and at which MF cut-off (2 or 2.5)? | **Show it, do not move calls on it** | Shyam Metalics fails at both cut-offs (MF holding 1.76%). MOIL fails at 2.5 (2.36%) and passes at 2. The draft action rule does not list a model-check failure as an exit trigger. |")
A("| **D5** | **Mark rules and defaults:** adopt the draft table, the defaults below, and the next-quarter triggers in the table? | **Adopt, with two edits** (see below) | The rules are untested on Metal; Realty's changed three times in a week. Edits: (a) the balance-sheet row overlaps ('below 2x, or falling' vs 'rising from below 2x'; it matters for Shyam at 0.12x); (b) say how to mark a KPI when the prior-quarter comparison was not recorded (Hindalco's Bay Minette, Nalco's 5th stream). |")
A("")
A("## The 12 calls on one screen")
A("")
A("Sorted by start weight. 'vs NM' = stock return minus Nifty Metal (-7.2%). Triggers are suggestions, built from each stock's own guidance.")
A("")
A("| Stock | Call | Start wt | Return | vs NM | Why hold | Main worry | Next-quarter trigger |")
A("|---|---|---|---|---|---|---|---|")
for t in ORDER:
    A(row_call(t))
A("")
A("**Weakest holding on the marks:** MOIL, then NMDC. Six holdings have one 🔴 each, but MOIL's is on unit economics (realisation and EBITDA per tonne), and it also has a stale QS, no concall, no results deck and the thinnest liquidity. NMDC's is on volume, with no concall and the receivables concentration. I would use MOIL as the reference for the candidate head-to-heads. **Largest single risk:** APL Apollo (weight, event, ASM dispute).")
A("")
A("## Health check (🟢 good, 🟡 watch, 🔴 problem; `*` = rests on a statement or inference, `!` = data caveat)")
A("")
A("| | Volume | EBITDA/t | Capex | Balance sheet | Cash flow | Profit | 🔴 |")
A("|---|---|---|---|---|---|---|---|")
for t in ORDER:
    s = S[t]
    A(f"| {s['name']} | " + " | ".join(ems(m[0]) for m in s["marks"]) + f" | **{reds(t)}** |")
A("")
A("Profit counts least: these are cyclical earnings, and several are flattered by one-offs (Tata Steel, Hindalco, JSL, Shyam Metalics).")
A("")
A("## Defaults I applied (none changes a call; tell me if you disagree)")
A("- **Flat band:** changes within ±1% (or ±0.5 pp for margins) count as flat, so rounding does not flip a mark (JSL EBITDA/t YoY +1%; Nalco margin YoY -0.4 pp; NMDC realisation QoQ -1%).")
A("- **H1 governs when Q2 and H1 disagree** (MOIL profit: Q2 -12%, H1 +22.5%; APL Apollo volume: Q2 +12.6%, H1 +3.6%).")
A("- **Where a company gives no EBITDA per tonne,** I used a proxy and say so: Welspun and Nalco use EBITDA margin; NMDC and MOIL use EBITDA per tonne computed from reported EBITDA (ex other income) and volume; Shyam uses a blended figure that is not comparable with steel-only peers.")
A("- **Tata Steel** is marked on consolidated EBITDA/t (up on both comparisons); India EBITDA/t is down 7% QoQ.")
A("- **Q1 comparisons** come from last quarter's rationale text where the Q1 filing is not in the pack.")
A("- **Last quarter's explicit conditions** (for example Jindal Steel's 'drop if Q2 EBITDA/t is below Rs 11,937') count as a one-quarter miss and put the stock on review.")
A("")
A("## What the narrative adds (2026-12-08)")
A("")
A("The call summaries, QS dimension evidence and broker theses were read after the first version of this pack. **They change no mark and no call.** They add these points the cards did not show (full blocks in each card):")
A("")
A("- **APL Apollo:** QS 3.9 -> 5.8 is not a rise: September's score was capped (uncapped 6.3), so like for like QS fell 0.5. QS's deal dimensions describe the original 23-Nov deal, not the 1-Dec revision. Post-restructuring broker targets (Rs 1,875 Centrum; Rs 2,100 Axis Direct) are anchored on a raised multiple and on Tata's own price, not independent value.")
A("- **Jindal Steel:** management's structural offset to the Q3 coal rise (coal-gas syngas switch, 105,000 Nm3/h gasifiers by June, slurry pipeline) is not on the card. QS 8.0 (up) disagrees with our review; QS covers 4 of 6 dimensions and its broker-risk range includes the Rs 187bn net debt we discarded.")
A("- **JSW Steel:** the EU 9.5% anti-dumping duty and the Chinese import surge (QS news-negatives 6 -> 4) are on no card; Systematix net debt (about Rs 514bn) conflicts with the deck's Rs 44,482 cr.")
A("- **Tata Steel:** the broker range Rs 180-235 mixes pre-deal and post-deal notes (post-deal Rs 180-190); the deal's cost is in no mark.")
A("- **SAIL:** imported coking coal Rs 22,930/t (Q2), guided about Rs 23,850/t for Q3, is the call's main margin message; Q2 volume (+24% QoQ) was helped by a 0.56 mt inventory drawdown.")
A("- **JSL:** the card said 'no Q2 broker'. The DB has none, but S3 holds three Q2 notes (all Buy, Rs 835-910 vs ~Rs 685): a source conflict, now logged.")
A("- **Welspun:** no valuation line on the card (only Systematix, Rs 2,713); QS says nothing about the ASM Stage I listing that drives the draft exit rule.")
A("- **Hindalco:** trades near its own history (about 5.7x EV/EBITDA vs a 7.3x high); brokers say upside must come from earnings, not a re-rating.")
A("- **Nalco:** management says alumina is oversupplied by about 1.6 mt and export prices are unlikely above $350/t, which bears on the 5th-stream payoff and the Rs 35,000/t H2 guide.")
A("- **NMDC:** the street's premise is that the Q2 shortfall is monsoon timing; the filings show post-monsoon sales still at 72% of production.")
A("- **Shyam:** other broker views (Goldman Buy Rs 1,120; UBS-news median Rs 1,195.50) are below the price of about Rs 1,341; QS credits the +96% profit without the depreciation change.")
A("- **MOIL:** QS's broker score rests on a Q1 note with a target of Rs 360, above both current brokers (Rs 280-307); QS is stale and does not test our marks.")
A("- **WB is not used.** The DB's WB is dated 2026-09-09 for every name and S3 was not checked (login expired); whether WB was run for Metal this cycle is a question for you.")
A("")
A("## Open data checks (data, not decisions)")
A("1. **ASM status** of APL Apollo and Welspun on NSE live (sources disagree; DQ-APL-9, DQ-WEL-8). Also confirm what the model's `ptt/asm/gsm` columns mean (1 = pass assumed).")
A("2. **APL Apollo / Tata Steel 1-Dec revision:** no company or exchange filing in the pack. Reported consistently by news and four brokers; two uses of '9.91%' are not reconciled (DQ-APL-7).")
A("3. **No Q2 concall** for NMDC or MOIL; **no results deck** for MOIL; **no official PDFs** for JSL, and its Q2 broker notes are in S3 but not in the DB; **no broker report** for Shyam Metalics.")
A("4. **MOIL QS** is a quarter stale (Sep). NMDC and Shyam QS rest on 4 of 6 dimensions.")
A("5. **No commodity context table** (LME, HRC, coking coal, iron ore): no price source yet, so the commodity share of each return is estimated only from Nifty Metal and peers.")
A("6. **No daily price file** is frozen, so day-level price causes are 'not found in sources' (APL Apollo's 23-Nov fall is explained by the transaction; Shyam's +28.7% is not explained by any source).")
A("7. **Which model run is the cut-off?** Neither model file is dated 4-Dec (mf_2_5: 20-Nov; model_final: 2-Dec).")
A("")
A("## Not in this pack")
A("The candidate review (14 names pass the model; scope pending for 7), the commodity context table, the HTML report and the rationale CSV in the `trackerSC` format. Next steps are in `PLAN.md`.")
A("")
A("---")
A("Changelog: 2026-12-07 first version.")
(R / "metal_decisions_Q2FY27.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

# --- scorecards ----------------------------------------------------------------------------------
L = []
B = L.append
B("# Metal Tracker, Dec-26: holdings scorecards (Q2 FY27)")
B("")
B("Evidence for the calls in [metal_decisions_Q2FY27.md](metal_decisions_Q2FY27.md). Every number has a source and page; the full KPI tables (Q2, Q1, Q2 FY26, H1) for each stock are in `../data/evidence/<TICKER>_evidence_Q2FY27.md`. Prepared 2026-12-07. Marks follow the **draft** rules in `metal_tracker/CLAUDE.md` (unconfirmed, D5). `*` = rests on a statement or inference; `!` = data caveat; `(d)` = derived by the analyst.")
B("")
B("**Each card has a \"Hypothesis, catalysts and risks\" block** (concall summary, positives and negatives, QS dimension evidence, street view) added 2026-12-08 from `../data/narrative/`. WB is not used (DB WB dated 2026-09-09 for every name; S3 not checked).")
B("")
B("Source keys: **DECK / PPT / PRES** = company results presentation (page numbers are PDF pages; 'JSON p.N' = the processed deck in `data/ppt`); **CALL / TR** = concall transcript; **PR** = press release; **RES** = results filing; **BRK** = broker report (doc_id).")
B("")
B("## Side-by-side")
B("")
hdr = "| | " + " | ".join(S[t]["name"] for t in ORDER) + " |"
B(hdr)
B("|---|" + "---|" * len(ORDER))
def rowc(label, f):
    B(f"| **{label}** | " + " | ".join(f(t) for t in ORDER) + " |")
rowc("Call", lambda t: f"**{S[t]['call']}**")
rowc("Draft-rule result", lambda t: S[t]["mech"])
rowc("Start weight", lambda t: f"{S[t]['w']:.2f}%")
rowc("Return vs Nifty Metal", lambda t: f"{S[t]['ret']:+.1f}% ({S[t]['vs_nm']:+.1f} pp)")
for i, k in enumerate(KPIS):
    rowc(k, lambda t, i=i: f"{ems(S[t]['marks'][i][0])} {SHORT[t][i]}")
rowc("🔴 count", lambda t: f"**{reds(t)}**")
rowc("QS (S3)", lambda t: S[t]["qs"])
rowc("Brokers", lambda t: S[t]["brokers"])
B("")
B("## Price since the last rebalance (16-Sep to 3-Dec-2026)")
B("")
B("Basket -3.84% vs Nifty Metal -7.23%. Sector = Nifty Metal; sub-industry = peer-group average (ex the stock) minus Nifty Metal; stock-specific = the rest. Peer groups are my labels (see [return_attribution_2026-12-07.md](return_attribution_2026-12-07.md)).")
B("")
B("| Stock | Start wt % | Return % | Contribution pp | Sub-industry pp | Stock-specific pp |")
B("|---|---|---|---|---|---|")
for t in ORDER:
    a = attr[t]
    B(f"| {S[t]['name']} | {a['weight_start']} | {a['ret_pct']} | {a['contribution_pp']} | {a['subindustry_pp'] or 'n/a'} | {a['stock_specific_pp'] or 'n/a'} |")
B("")
B("---")
for i, t in enumerate(ORDER, 1):
    s = S[t]; a = attr[t]
    B("")
    B(f"## {i}. {s['name']} ({t}): {s['call']}")
    B("")
    B(f"**Thesis:** {s['thesis']}")
    B("")
    B(f"**Price:** start weight {s['w']:.2f}%, return {s['ret']:+.1f}% ({s['vs_nm']:+.1f} pp vs Nifty Metal), contribution {a['contribution_pp']} pp. Draft-rule result: {s['mech']}.")
    B("")
    B("| KPI | Mark | Number | Source |")
    B("|---|---|---|---|")
    for k, (m, n, src) in zip(KPIS, s["marks"]):
        B(f"| {k} | {ems(m)} | {n} | {src} |")
    B("")
    B(f"**Brokers:** {s['brokers']}. **QS:** {s['qs']}.")
    B("")
    B("**Last quarter's watch items (Sep-26 rationale):**")
    B("")
    B("| Watch item | Verdict | Evidence |")
    B("|---|---|---|")
    for item, v, ev in s["promise"]:
        B(f"| {item} | {v} | {ev} |")
    B("")
    B(f"**Open flags:** {s['flags']}")
    B("")
    B(narr(t))
    B("")
    B(f"**Next quarter:** trigger: {s['trigger']}.")
    B("")
    for j, n in enumerate(s["nextq"], 1):
        B(f"{j}. {n}")
    B("")
    B(f"**Sources:** `../data/evidence/{t}_evidence_Q2FY27.md`; filings in `../data/filings/{t}/` where present; `../data/ppt/PPT_{t}_Q2FY27_*.json`; `../data/text/{t}.md`.")
B("")
B("---")
B("Changelog: 2026-12-07 first version.")
(R / "metal_scorecards_Q2FY27.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("wrote marks csv, decisions, scorecards;", n_hold, "HOLD,", n_rev, "HOLD-REVIEW")
