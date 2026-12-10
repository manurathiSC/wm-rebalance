"""Render ../report/rebalance_review.html from ../data/report_data.json (built by 02_build_outputs.py)."""
import html
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "report"
OUT.mkdir(exist_ok=True)
D = json.loads((HERE.parent / "data" / "report_data.json").read_text(encoding="utf-8"))
e = lambda s: html.escape("" if s is None else str(s))

SC = [("cleantech", "Global Cleantech"), ("cyber", "Global Cyber Security & Quantum Computing"),
      ("nuclear", "Global Nuclear Renaissance")]
PILL = {"ADD": "add", "KEEP": "keep", "KEEP-EXCEPTION": "exc", "REPLACE": "cut", "REMOVE": "cut",
        "OPTIONAL": "opt", "NOT RECOMMENDED": "no", "DECLINED": "no"}
LABEL = {"KEEP-EXCEPTION": "Keep · exception", "NOT RECOMMENDED": "Not recommended", "DECLINED": "Not added · team call"}


def money(v):
    if v is None:
        return "–"
    return f"${v/1000:,.1f}B" if v >= 1000 else f"${v:,.0f}M"


def tv(v):
    return "–" if v is None else (f"${v:,.1f}M" if v >= 1 else f"${v*1000:,.0f}K")


def aum_cell(v):
    """AUM below the $100M hard floor is highlighted."""
    if v is None:
        return "–"
    return f'<span class="chip b4" title="Below the $100M floor">{money(v)}</span>' if v < 100 else money(v)


def pill(a):
    return f'<span class="pill {PILL[a]}">{e(LABEL.get(a, a.title()))}</span>'


def band_cls(v):
    return "b4" if v >= 50 else "b3" if v >= 30 else "b2" if v >= 15 else "b1"


def ovl_cell(s):
    """'URA 58.6%' or 'ICLN 21.2% (floor)' -> chip coloured by band."""
    if not s:
        return '<span class="ok">–</span>'
    t, rest = s.split(" ", 1)
    v = float(rest.split("%")[0])
    fl = "≥" if "floor" in rest else ""
    return f'<span class="chip {band_cls(v)}"><span class="mono">{e(t)}</span> {fl}{v:.0f}%</span>'


def row(r, show_sub=True):
    flags = []
    if r["aum_usd_m"] is not None and r["aum_usd_m"] < 100:
        flags.append('<span class="flag bad">&lt;$100M</span>')
    if not r["passes_1cr"]:
        flags.append('<span class="flag warn">fails ₹1 Cr</span>')
    if not r["frac_eligible_25nov"]:
        lab = {"ltp": "price", "latest_vol": "latest volume", "avg_vol_30d": "30d avg volume", "aum_m": "AUM"}
        why = ", ".join(lab.get(k.strip(), k.strip()) for k in r["frac_fail_25nov"].split(",") if k.strip())
        flags.append(f'<span class="flag bad">fails fractional rule · {e(why)}</span>')
    w = "" if r["live_weight_pct"] is None else f'{r["live_weight_pct"]:.2f}%'
    rb = f' → <b class="mono">{e(r["replaced_by"])}</b>' if r["replaced_by"] else ""
    other = f'<div class="other">Also held in: {e(r["other_windmill_smallcases"])}</div>' if r["other_windmill_smallcases"] and r["current"] is False else ""
    nov = (f'<p class="hold"><b>Top holdings, Nov-2026:</b> {e(r["top_holdings_nov"])}</p>' if r.get("top_holdings_nov") else "")
    return f"""<tr>
<td class="tk"><span class="mono">{e(r["ticker"])}</span><div class="nm">{e(r["name"])}</div></td>
{"<td class='sub'>" + e(r["subtheme"]) + "</td>" if show_sub else ""}
<td>{pill(r["action"])}{rb}</td>
<td class="num">{w}</td>
<td class="num">{aum_cell(r["aum_usd_m"])}</td>
<td class="num">{tv(r["median_traded_value_30d_usd_m"])}</td>
<td class="num">{"–" if r["expense_ratio_pct"] is None else f'{r["expense_ratio_pct"]:.2f}%'}</td>
<td>{" ".join(flags) or '<span class="ok">clear</span>'}</td>
<td class="ovl">{ovl_cell(r["overlap_max_vs_proposed"])}</td>
</tr>
<tr class="why"><td colspan="{9 if show_sub else 8}"><details><summary>Why</summary>
<p>{e(r["rationale"]).replace('&gt;= ', '≥ ')}</p>{nov}<p class="hold"><b>Top holdings at review:</b> {e(r["holdings_note"])} <span class="src">· {e(r["evidence_source"])}</span></p>{other}</details></td></tr>"""


HEAD = """<tr><th>ETF</th><th>Sub-theme</th><th>Call</th><th class="num">Live wt</th><th class="num">AUM</th>
<th class="num">30D median $/day</th><th class="num">Fee</th><th>Checks</th><th>Max overlap vs final list</th></tr>"""

# ---------------------------------------------------------------- overlap helpers
O = D["overlap"]
STAT_SHORT = {"KEEP": "keep", "KEEP-EXCEPTION": "keep·exc", "ADD": "add", "REPLACE": "leaving", "REMOVE": "leaving",
              "OPTIONAL": "optional", "NOT RECOMMENDED": "rejected", "DECLINED": "not added"}
ORDER = {"KEEP": 0, "KEEP-EXCEPTION": 0, "ADD": 1, "REPLACE": 2, "REMOVE": 2, "DECLINED": 3, "OPTIONAL": 4, "NOT RECOMMENDED": 5}
PAIR = {(p["a"], p["b"]): p for p in O["pairs"]}
PAIR.update({(p["b"], p["a"]): p for p in O["pairs"]})


def matrix(sc):
    mem = sorted(O["smallcases"][sc]["members"], key=lambda m: ORDER[m["action"]])
    t = [m["ticker"] for m in mem]
    head = "".join(f'<th class="mx-h"><span class="mono">{e(x)}</span><small>{STAT_SHORT[m["action"]]}</small></th>'
                   for x, m in zip(t, mem))
    body = []
    for a, m in zip(t, mem):
        cells = []
        for b in t:
            if a == b:
                cells.append('<td class="mx d">·</td>')
                continue
            p = PAIR[(a, b)]
            v, floor = p["overlap_nov"], not p["basis_nov"].startswith("exact")
            jul = "n/a" if p["overlap_jul_full"] is None else f'{p["overlap_jul_full"]:.1f}%'
            rng = f' (could be up to {p["ceiling_nov"]:.0f}%)' if floor and p["ceiling_nov"] > v + 0.5 else ""
            tip = (f'{a} / {b}: Nov {"at least " if floor else ""}{v:.1f}%{rng}; July full book {jul}; '
                   f'{p["common_names"]} common names. Top shared: {p["top_shared"] if isinstance(p["top_shared"], str) else "none"}')
            cells.append(f'<td class="mx {band_cls(v)}" title="{e(tip)}">{"≥" if floor else ""}{v:.0f}</td>')
        body.append(f'<tr><th class="mx-r"><span class="mono">{e(a)}</span><small>{STAT_SHORT[m["action"]]}</small></th>{"".join(cells)}</tr>')
    return f'<div class="tbl mxwrap"><table class="mxt"><tr><th></th>{head}</tr>{"".join(body)}</table></div>'


def top_pairs(sc):
    prop = set(O["smallcases"][sc]["proposed"])
    ps = [p for p in O["pairs"] if p["smallcase"] == sc and p["overlap_nov"] >= 15 and (p["a"] in prop or p["b"] in prop)]
    def one(p):
        fl = "" if p["basis_nov"].startswith("exact") else "≥"
        jul = "–" if p["overlap_jul_full"] is None else f'{p["overlap_jul_full"]:.1f}%'
        return (f'<tr><td class="mono" style="white-space:nowrap">{e(p["a"])} · {e(p["b"])}</td><td class="num"><span class="chip {band_cls(p["overlap_nov"])}">'
                f'{fl}{p["overlap_nov"]:.1f}%</span></td><td class="num">{jul}</td><td class="small">{e(p["top_shared"])}</td></tr>')
    rows = "".join(one(p) for p in ps)
    return ("<div class='tbl'><table><tr><th>Pair</th><th class='num'>Nov 2026</th><th class='num'>Jul 2026 (full book)</th>"
            f"<th>Largest shared positions (overlap points)</th></tr>{rows}</table></div>") if ps else ""


def scen_table(sc):
    rs = [s for s in O["scenarios"] if s["smallcase"] == sc]
    body = "".join(
        f'<tr class="{"chosen" if s["chosen"] else ""}"><td>{e(s["scenario"])}{" <b class=tag>final</b>" if s["chosen"] else ""}'
        f'<div class="nm mono">{e(s["etfs"])}</div></td><td class="num">{s["avg_pair_overlap"]:.1f}%</td><td class="mono small">{e(s["max_pair"])}%</td>'
        f'<td class="num">{s["pairs_ge_30"]}</td><td class="num">{s["distinct_names"]}</td><td class="num">{s["top10_pct"]:.1f}%</td>'
        f'<td class="small">{e(s["largest_name"])}%</td></tr>' for s in rs)
    return ("<div class='tbl'><table><tr><th>Basket</th><th class='num'>Avg pair overlap</th><th>Largest pair</th>"
            "<th class='num'>Pairs ≥30%</th><th class='num'>Distinct names</th><th class='num'>Top-10 names</th><th>Largest name</th></tr>"
            f"{body}</table></div>")


def lt_table(sc):
    c, p = O["smallcases"][sc]["lt_current"], O["smallcases"][sc]["lt_proposed"]
    rows = []
    for i in range(10):
        a = c["top"][i] if i < len(c["top"]) else None
        b = p["top"][i] if i < len(p["top"]) else None
        f = lambda x: (f'<td>{e(x["name"])}<div class="nm mono">{e(x["held_by"])}</div></td><td class="num">{x["weight_pct"]:.2f}%</td>'
                       if x else "<td></td><td></td>")
        rows.append(f'<tr><td class="num muted">{i+1}</td>{f(a)}{f(b)}</tr>')
    stat = lambda d: (f'{d["distinct_names"]} names · top-10 {d["top10_pct"]:.1f}% · '
                      f'{d["weight_in_names_held_2plus"]:.1f}% in names held by 2+ ETFs')
    return (f"<div class='tbl'><table><tr><th></th><th>Current · live weights</th><th class='num'>%</th>"
            f"<th>Proposed · equal weight (illustration)</th><th class='num'>%</th></tr>"
            f"<tr class='stat'><td></td><td colspan=2>{stat(c)}</td><td colspan=2>{stat(p)}</td></tr>{''.join(rows)}</table></div>")


def ov_block(slug, sc):
    v = "".join(f"<li>{e(x).replace('&gt;= ', '≥ ')}</li>" for x in O["verdict"][sc])
    return f"""
 <div class="ovsc" id="{slug}-overlap">
  <h3 class="ovh">Holdings overlap · final list <span class="mono">{e(", ".join(O["smallcases"][sc]["proposed"]))}</span></h3>
  <p class="legend">Bands: <span class="chip b4">≥50% redundant</span> <span class="chip b3">30–50% high</span>
  <span class="chip b2">15–30% moderate</span> <span class="chip b1">&lt;15% low</span> · ≥ marks a floor (top-25 book only) ·
  <a href="#across-overlap">how it is measured</a></p>
  <div class="note verdict"><ol>{v}</ol></div>
  <h4>Pairwise overlap, Nov 2026 (%) · hover a cell for July and shared names</h4>{matrix(sc)}
  <h4>Pairs at 15% or more involving a proposed ETF</h4>{top_pairs(sc)}
  <h4>Basket options compared</h4>{scen_table(sc)}
  <h4>Look-through: largest underlying names</h4>{lt_table(sc)}
 </div>"""

cross_rows = "".join(
    f'<tr><td>{e(c["a"])}</td><td>{e(c["b"])}</td><td class="num">{c["overlap_current_pct"]:.1f}%</td>'
    f'<td class="num"><span class="chip {band_cls(c["overlap_proposed_pct"])}">{c["overlap_proposed_pct"]:.1f}%</span></td>'
    f'<td class="mono">{e(c["shared_etfs_proposed"]) or "–"}</td><td class="small">{e(c["top_shared_names"])}</td></tr>'
    for c in O["cross"])
full = [c["etf"] for c in O["coverage"] if c["full_book"]]
part = [f'{c["etf"]} {c["weight_covered"]:.0f}%' for c in O["coverage"] if not c["full_book"]]
rules_html = "".join(f'<div class="rule"><b>{e(a)} · {e(b)}</b>{e(c)}</div>' for a, b, c in O["rules"])

OVERLAP_NOTES = f"""
 <div id="across-overlap" class="ovsc">
  <h3 class="ovh">Holdings overlap · how it is measured</h3>
  <p class="lede">Overlap of two ETFs is the share of their books held in common: for every security in both, take the smaller of
  the two weights and add them up. 0% means no shared names; 100% means identical books. Look-through weights for proposed
  baskets use equal weights only to make the comparison fair; they are not a weight proposal.</p>
  <div class="rules">{rules_html}</div>
  <div class="note small"><b>Data.</b> Full books for {len(full)} funds (issuer files dated 27–30 Nov: {e(", ".join(full))}).
  For the others only the 25 largest positions were available (stockanalysis.com, 30-Nov), so their overlap is shown as a floor
  (≥); the share of each book that was visible: {e(", ".join(part))}. Each figure is checked against the July full-book matrix
  (13-Jul-2026). The holdings database was unreachable from this machine, and iShares, Invesco, VanEck, Sprott and WisdomTree
  block automated downloads. Hover any matrix cell for the July figure and the shared names.</div>
 </div>
 <div id="across-cross" class="ovsc">
  <h3 class="ovh">Overlap between smallcases</h3>
  <p class="small muted">Look-through overlap between whole baskets (current at live weights, proposed at equal weight). Other Windmill
  smallcases use their live weights from the universe file.</p>
  <div class="tbl"><table><tr><th>Smallcase</th><th>Versus</th><th class="num">Current</th><th class="num">Proposed</th>
  <th>Shared ETFs</th><th>Largest shared names (points)</th></tr>{cross_rows}</table></div>
 </div>"""

# ---------------------------------------------------------------- fractional eligibility (official rule) section
FROW = {x["ticker"]: x for x in D["frac"]["rows"]}


def fcell(v, ok, fmt, sub=""):
    if v is None:
        return '<td class="num">–</td>'
    sub = f'<div class="nm" style="max-width:none">{sub}</div>' if sub else ""
    return f'<td class="num"><span class="{"" if ok else "chip b4"}">{fmt.format(v)}</span>{sub}</td>'


def frac_reasons(s):
    lab = {"ltp": "price", "latest_vol": "latest volume", "avg_vol_30d": "30d avg volume", "aum_m": "AUM"}
    return ", ".join(lab.get(k.strip(), k.strip()) for k in (s or "").split(",") if k.strip())


def frac_row(t, call_html):
    x = FROW[t]
    res = ('<span class="pill add">eligible</span>' if x["eligible_on_25nov"]
           else f'<span class="pill cut">fails · {e(frac_reasons(x["fail_reasons_25nov"]))}</span>')
    flag = "yes" if x["tt_fraction_universe"] else "no"
    return (f'<tr><td class="tk"><span class="mono">{e(t)}</span></td><td>{call_html}</td>'
            + fcell(x["last_price"], x["last_price"] > 10, "${:,.2f}")
            + fcell(x["volume_25nov"], (x["volume_25nov"] or 0) > 25_000, "{:,.0f}")
            + fcell(x["avg_volume_30d"], (x["avg_volume_30d"] or 0) > 25_000, "{:,.0f}",
                    f'median: {x["median_volume_30d"]:,.0f}')
            + f'<td class="num">{aum_cell(x["aum_m"])}</td>'
            + f'<td class="num">{flag}</td><td>{res}</td></tr>')


FHEAD = ("<tr><th>ETF</th><th>Call</th><th class='num'>Last price<br>(&gt;$10)</th><th class='num'>Latest volume<br>25-Nov (&gt;25,000)</th>"
         "<th class='num'>30d avg volume<br>(&gt;25,000)</th><th class='num'>AUM<br>(&gt;$50M)</th>"
         "<th class='num'>Fractional on<br>Tickertape now</th><th>Result</th></tr>")
FRAC_NOTE = {
    "Global Cleantech": "FAN, HYDR and EVX fail the official rule even though Tickertape still flags them as fractionable. "
                        "FAN's 30-day average (23,300 shares) is just under the line; HYDR trades about 18,500 shares on a "
                        "median day; EVX averages about 9,700. If fractional status is reviewed against the rule, these three "
                        "(41% of today's live weight; 60% with KROP, which is being replaced) could become untradeable in the smallcase.",
    "Global Cyber Security & Quantum Computing": "All three funds in the final list pass every test, and so do the funds "
                        "considered and not added.",
    "Global Nuclear Renaissance": "URNM, URNJ, NUKZ and NLR pass every test. SMRF fails on latest volume (3,900 shares), "
                                  "30-day average volume (about 9,400) and AUM ($10.8M against $50M). Tickertape still "
                                  "flags it as fractionable, but it is the fund most at risk of losing that status.",
}


def frac_block(slug, sc):
    s = next(x for x in D["summary"] if x["smallcase"] == sc)
    reg = sorted([r for r in D["register"] if r["smallcase"] == sc],
                 key=lambda r: (ORDER[r["action"]], -(FROW[r["ticker"]]["avg_volume_30d"] or 0)))
    rows = "".join(frac_row(r["ticker"], pill(r["action"])) for r in reg)
    return f"""
 <div class="ovsc" id="{slug}-frac">
  <h3 class="ovh">Fractional eligibility</h3>
  <p class="legend">Official rule (Oct-2026): last price &gt; $10 · latest volume &gt; 25,000 · 30-day average volume &gt; 25,000 ·
  AUM &gt; $50M. Latest volume is the 25-Nov session. Red marks a failed test; AUM is red below the $100M floor ·
  <a href="#across-frac">rules and data</a></p>
  <div class="kv">
   <div><span>Proposed funds eligible</span><b class="mono">{e(s["proposed_passing_frac"]) or "—"}</b></div>
   <div><span>Proposed funds failing</span><b class="mono">{e(s["proposed_failing_frac"]) or "—"}</b></div>
   <div><span>Live weight in failing funds today</span><b>{s["current_wt_failing_frac_pct"]:.1f}%</b></div>
  </div>
  <div class="note verdict">{e(FRAC_NOTE[sc])}</div>
  <div class="tbl" style="margin-top:12px"><table>{FHEAD}{rows}</table></div>
 </div>"""


blk_rows = "".join(frac_row(b["ticker"], '<span class="pill no">Blocked</span>') for b in D["blocked"])

FRAC_NOTES = f"""
 <div id="across-frac" class="ovsc">
  <h3 class="ovh">Fractional eligibility · rules and data</h3>
  <p class="lede">The team's fractional-order rule (wm-research/common/etf/fractional_eligibility.py, criteria as of Oct-2026),
  applied to every ETF discussed here. A fund is eligible only if all four tests pass. A fund that is not fractional cannot be
  held in a smallcase.</p>
  <div class="rules">
   <div class="rule"><b>Last price · &gt; $10</b>Last trade price.</div>
   <div class="rule"><b>Latest volume · &gt; 25,000</b>Shares traded in the most recent session.</div>
   <div class="rule"><b>30-day average volume · &gt; 25,000</b>Average shares traded per day.</div>
   <div class="rule"><b>AUM · &gt; $50M</b>Fund assets.</div>
  </div>
  <div class="note small"><b>Data.</b> Run on 30-Nov-2026 through common/etf/metrics.py: last price, 30-day average volume and AUM
  from TT Global Markets (viewtrade_universe and universe, Redash); latest volume is the 25-Nov-2026 session from Yahoo Finance.
  "Fractional on Tickertape now" is the live flag
  from the universe file: every fund in our lists is flagged fractional today, so failures are a risk at the next review rather
  than a block today.</div>
  <h4>Relevant funds blocked because they are not fractionable</h4>
  <p class="small muted">VEGI passes the rule, so it could be requested for fractional trading. It trades about
  $2M a day.</p>
  <div class="tbl"><table>{FHEAD}{blk_rows}</table></div>
 </div>"""

# ---------------------------------------------------------------- one dedicated section per portfolio
sections = []
for slug, sc in SC:
    s = next(x for x in D["summary"] if x["smallcase"] == sc)
    reg = [r for r in D["register"] if r["smallcase"] == sc]
    prop = [r for r in reg if r["in_proposed"]]
    out = [r for r in reg if r["action"] in ("REPLACE", "REMOVE")]
    rest = [r for r in reg if r["action"] in ("OPTIONAL", "NOT RECOMMENDED")]
    declined = [r for r in reg if r["action"] == "DECLINED"]
    subs = [x for x in D["subthemes"] if x["smallcase"] == sc]
    sub_html = "".join(
        f'<li class="{"new" if x["status"].startswith("new") else ""}"><span class="st">{e(x["subtheme"])}</span>'
        f'<span class="ss">{e(x["status"])}</span><span class="mono se">{e(x["proposed_etfs"]) or "—"}</span></li>' for x in subs)
    n_pass = len([t for t in O["smallcases"][sc]["proposed"] if FROW[t]["eligible_on_25nov"]])
    sections.append(f"""
<section id="{slug}">
 <div class="sec-head"><h2>{e(sc)}</h2>
  <div class="delta"><span class="big">{s["etfs_now"]}</span><span class="arrow">→</span><span class="big">{s["etfs_proposed"]}</span><span class="lbl">ETFs</span></div></div>
 <div class="subnav"><a href="#{slug}-portfolio">Portfolio</a><a href="#{slug}-overlap">Overlap</a>
  <a href="#{slug}-frac">Fractional eligibility</a><a href="#{slug}-subs">Sub-themes</a></div>
 <div class="kv">
  <div><span>Add</span><b class="mono">{e(s["add"]) or "—"}</b></div>
  <div><span>Replace / remove</span><b class="mono">{e(s["replace_remove"]) or "—"}</b></div>
  <div><span>Kept as exception (&lt;$100M)</span><b class="mono">{e(s["kept_as_exception"]) or "—"}</b></div>
  <div><span>Live weight in &lt;$100M funds today</span><b>{s["current_wt_below_100m_pct"]:.2f}%</b></div>
  <div><span>Final list passing fractional rule</span><b>{n_pass} of {s["etfs_proposed"]}</b></div>
 </div>
 <div class="ovsc" id="{slug}-portfolio">
 <h3 class="ovh">Final portfolio · team decision 30-Nov-2026</h3>
 <div class="tbl"><table>{HEAD}{"".join(row(r) for r in prop)}</table></div>
 {"<h4>Leaving the portfolio</h4><div class='tbl'><table>" + HEAD + "".join(row(r) for r in out) + "</table></div>" if out else ""}
 {"<h4>Proposed in the review, not added (team call)</h4><div class='tbl'><table>" + HEAD + "".join(row(r) for r in declined) + "</table></div>" if declined else ""}
 <h4>Considered, not proposed</h4>
 <div class="tbl"><table>{HEAD}{"".join(row(r) for r in rest)}</table></div>
 </div>
 {ov_block(slug, sc)}
 {frac_block(slug, sc)}
 <div class="ovsc" id="{slug}-subs"><h3 class="ovh">Sub-theme map</h3><ul class="subs">{sub_html}</ul></div>
</section>""")

ACROSS = f"""
 <section id="across">
  <h2>Across smallcases · how the checks work</h2>
  {OVERLAP_NOTES}
  {FRAC_NOTES}
 </section>"""

funnel = "".join(f'<tr><td>{e(f["step"])}</td><td class="num mono">{f["etfs_remaining"]:,}</td></tr>' for f in D["funnel"])
blocked = "".join(
    f'<tr><td class="tk"><span class="mono">{e(b["ticker"])}</span><div class="nm">{e(b["name"])}</div></td><td>{e(b["would_fit"])}</td>'
    f'<td class="num">{money(b["aum_usd_m"])}</td><td>{e(b["note"])}</td></tr>' for b in D["blocked"])

PAGE = f"""<title>US Smallcase Rebalance Q4-2026</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap">
<style>
/* layout: single reading column, sticky section nav, tables scroll inside their own box */
:root {{
  --bg:#f6f7f5; --panel:#ffffff; --fg:#1c2421; --muted:#5d6b66; --line:#dfe4e1; --accent:#1f6b57;
  --add:#d7efe4; --add-fg:#145a43; --exc:#fbecc6; --exc-fg:#7a5600; --cut:#f6d9d9; --cut-fg:#8a2323;
  --opt:#dde7f5; --opt-fg:#26487a; --no:#eceeed; --no-fg:#55605c;
  --display:"Space Grotesk",system-ui,sans-serif; --body:"Inter",system-ui,sans-serif; --mono:"JetBrains Mono",ui-monospace,monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg:#121816; --panel:#19211e; --fg:#e4ebe8; --muted:#9aa9a3; --line:#2c3833; --accent:#5cc2a2;
  --add:#173d31; --add-fg:#8fe0c2; --exc:#3d3215; --exc-fg:#f2cf74; --cut:#3f1f1f; --cut-fg:#f3a5a5;
  --opt:#1c2b42; --opt-fg:#a9c4ee; --no:#232b28; --no-fg:#a3b0ab; color-scheme:dark }} }}
:root[data-theme="dark"] {{
  --bg:#121816; --panel:#19211e; --fg:#e4ebe8; --muted:#9aa9a3; --line:#2c3833; --accent:#5cc2a2;
  --add:#173d31; --add-fg:#8fe0c2; --exc:#3d3215; --exc-fg:#f2cf74; --cut:#3f1f1f; --cut-fg:#f3a5a5;
  --opt:#1c2b42; --opt-fg:#a9c4ee; --no:#232b28; --no-fg:#a3b0ab; color-scheme:dark }}
body {{ background:var(--bg); color:var(--fg); font:15px/1.55 var(--body); }}
.wrap {{ max-width:1120px; margin:0 auto; padding-block:28px 64px;
  padding-left:max(16px, env(safe-area-inset-left,0px)); padding-right:max(16px, env(safe-area-inset-right,0px)); }}
h1,h2,h3 {{ font-family:var(--display); text-wrap:balance; margin:0 }}
h1 {{ font-size:clamp(26px,4vw,36px); letter-spacing:-.01em }}
h2 {{ font-size:24px }} h3 {{ font-size:15px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); margin:28px 0 10px }}
.mono {{ font-family:var(--mono); font-size:.92em }}
.lede {{ color:var(--muted); max-width:70ch; margin:10px 0 0 }}
nav {{ position:sticky; top:env(safe-area-inset-top,0px); z-index:5; background:var(--bg); border-bottom:1px solid var(--line);
  display:flex; gap:6px; flex-wrap:wrap; padding:10px 0; margin:20px 0 8px }}
body::before {{ content:""; position:fixed; inset:0 0 auto; height:env(safe-area-inset-top,0px); z-index:10; background:var(--bg) }}
nav a {{ color:var(--fg); text-decoration:none; padding:6px 12px; border-radius:999px; border:1px solid var(--line); font-size:13px; background:var(--panel) }}
nav a:hover,nav a:focus-visible {{ border-color:var(--accent); outline:none }}
.cards {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:14px; margin-top:18px }}
.card {{ background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:16px 18px; display:flex; flex-direction:column; gap:8px; min-width:0 }}
.card .t {{ font-family:var(--display); font-weight:600 }}
.card .n {{ font-family:var(--display); font-size:30px; font-weight:600; font-variant-numeric:tabular-nums }}
.card .n small {{ font-size:14px; color:var(--muted); font-weight:500 }}
.card ul {{ margin:0; padding-left:18px; color:var(--muted); font-size:14px }}
.rules {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:10px; margin-top:14px }}
.rule {{ border-left:3px solid var(--accent); padding:4px 0 4px 12px; font-size:14px }}
.rule b {{ display:block; font-size:12px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted) }}
section {{ margin-top:44px; scroll-margin-top:70px }}
.sec-head {{ display:flex; justify-content:space-between; align-items:flex-end; gap:12px; flex-wrap:wrap; border-bottom:2px solid var(--fg); padding-bottom:8px }}
.delta {{ display:flex; align-items:baseline; gap:8px; font-family:var(--display) }}
.delta .big {{ font-size:28px; font-weight:600 }} .delta .arrow {{ color:var(--muted) }} .delta .lbl {{ color:var(--muted); font-size:13px }}
.kv {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:10px 20px; margin-top:14px }}
.kv span {{ display:block; font-size:12px; color:var(--muted); text-transform:uppercase; letter-spacing:.05em }}
.tbl {{ overflow-x:auto; background:var(--panel); border:1px solid var(--line); border-radius:10px }}
table {{ border-collapse:collapse; width:100%; min-width:820px; font-size:14px }}
th {{ text-align:left; font-weight:600; font-size:12px; color:var(--muted); text-transform:uppercase; letter-spacing:.04em; padding:10px 12px; border-bottom:1px solid var(--line) }}
td {{ padding:10px 12px; vertical-align:top; border-top:1px solid var(--line) }}
tr.why td {{ border-top:none; padding-top:0 }}
.num {{ text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap }}
.tk .mono {{ font-weight:500; font-size:15px }} .nm {{ color:var(--muted); font-size:12px; max-width:26ch }}
.sub {{ max-width:22ch; font-size:13px }}
.pill {{ display:inline-block; padding:2px 9px; border-radius:999px; font-size:12px; font-weight:600; white-space:nowrap }}
.add {{ background:var(--add); color:var(--add-fg) }} .keep {{ background:var(--no); color:var(--fg) }}
.exc {{ background:var(--exc); color:var(--exc-fg) }} .cut {{ background:var(--cut); color:var(--cut-fg) }}
.opt {{ background:var(--opt); color:var(--opt-fg) }} .no {{ background:var(--no); color:var(--no-fg) }}
.flag {{ display:inline-block; font-size:12px; padding:1px 7px; border-radius:4px; margin:0 4px 4px 0; max-width:30ch }}
.flag.bad {{ background:var(--cut); color:var(--cut-fg) }} .flag.warn {{ background:var(--exc); color:var(--exc-fg) }}
.ok {{ color:var(--muted); font-size:12px }}
details summary {{ cursor:pointer; color:var(--accent); font-size:13px; width:max-content }}
details summary:focus-visible {{ outline:2px solid var(--accent); outline-offset:2px }}
details p {{ margin:6px 0; max-width:95ch }} .hold {{ font-size:13px; color:var(--muted) }} .src {{ font-style:italic }}
.other {{ font-size:12px; color:var(--exc-fg) }}
.subs {{ list-style:none; padding:0; margin:0; display:grid; gap:6px }}
.subs li {{ display:grid; grid-template-columns:minmax(0,2fr) minmax(0,2fr) minmax(0,1.2fr); gap:12px; padding:8px 12px; background:var(--panel); border:1px solid var(--line); border-radius:8px; font-size:14px }}
.subs li.new {{ border-style:dashed }} .subs .ss {{ color:var(--muted); font-size:13px }}
@media (max-width:640px) {{ .subs li {{ grid-template-columns:1fr }} }}
.note {{ background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:14px 18px; margin-top:12px; overflow-wrap:anywhere }}
.note ol {{ margin:6px 0 0; padding-left:20px }} .note li {{ margin:6px 0 }}
.small {{ font-size:13px }} .muted {{ color:var(--muted) }}
td.ovl {{ white-space:nowrap }}
.chip {{ display:inline-block; padding:1px 8px; border-radius:4px; font-size:12px; font-variant-numeric:tabular-nums; white-space:nowrap }}
.b4 {{ background:var(--cut); color:var(--cut-fg) }} .b3 {{ background:var(--exc); color:var(--exc-fg) }}
.b2 {{ background:var(--opt); color:var(--opt-fg) }} .b1 {{ background:transparent; color:var(--muted) }}
.ovsc {{ margin-top:30px; scroll-margin-top:110px }}
.subnav {{ display:flex; flex-wrap:wrap; gap:6px; margin-top:12px }}
.subnav a {{ font-size:12px; color:var(--accent); text-decoration:none; padding:3px 10px; border-radius:999px; border:1px solid var(--line); background:var(--panel) }}
.subnav a:hover, .subnav a:focus-visible {{ border-color:var(--accent); outline:none }}
.legend {{ font-size:12px; color:var(--muted); margin:6px 0 10px; line-height:2 }}
.legend a, .lede a {{ color:var(--accent) }}
.ovh {{ text-transform:none; letter-spacing:0; color:var(--fg); font-size:18px; border-bottom:1px solid var(--line); padding-bottom:6px }}
.ovh .mono {{ color:var(--accent); font-size:14px }}
h4 {{ font-family:var(--display); font-size:14px; margin:20px 0 8px; color:var(--fg) }}
.verdict li {{ max-width:100ch }}
.mxwrap table.mxt {{ min-width:0; width:auto; font-size:13px }}
.mxt th, .mxt td {{ padding:6px 8px; text-align:center }}
.mx-h small, .mx-r small {{ display:block; font-size:10px; font-weight:500; color:var(--muted); text-transform:none; letter-spacing:0 }}
.mx-r {{ text-align:left !important; white-space:nowrap }}
td.mx {{ font-variant-numeric:tabular-nums; min-width:44px; cursor:default; border:1px solid var(--line) }}
td.mx.d {{ color:var(--muted) }}
tr.chosen td {{ background:var(--add) }} tr.chosen td, tr.chosen .nm {{ color:var(--add-fg) }}
.tag {{ font-size:11px; font-weight:600; margin-left:6px; text-transform:uppercase; letter-spacing:.05em }}
tr.stat td {{ font-size:12px; color:var(--muted); border-top:none }}
footer {{ margin-top:48px; color:var(--muted); font-size:13px; border-top:1px solid var(--line); padding-top:14px }}
@media (prefers-reduced-motion: reduce) {{ * {{ scroll-behavior:auto }} }}
</style>
<div class="wrap">
 <header>
  <h1>US Thematic Smallcases · Q4-2026 rebalance review</h1>
  <p class="lede">Candidate ETFs for Global Cleantech, Global Cyber Security &amp; Quantum Computing and Global Nuclear Renaissance,
  screened from the 27-Nov-2026 US ETF universe. Covers new additions, new sub-themes, a liquidity and delisting-risk check
  on every current and proposed fund, a holdings-overlap check and the team's fractional-eligibility rule. Each portfolio has its own
  section with its ETF tables, overlap and fractional eligibility; the rules shared by all three are under "Across smallcases".
  The final lists reflect the team's decisions of 30-Nov-2026. Weights come in the next step.</p>
  <div class="rules">
   <div class="rule"><b>Hard filter</b>Tradable on Tickertape and fractionable</div>
   <div class="rule"><b>Hard floor (proposed)</b>AUM ≥ $100M unless absolutely necessary. The file's delisting-risk flag is the same test.</div>
   <div class="rule"><b>Reported, not filtered</b>₹1 Cr liquidity test (66 trading days)</div>
   <div class="rule"><b>Fractional rule (Oct-2026)</b>Price &gt; $10, latest and 30-day average volume &gt; 25,000 shares, AUM &gt; $50M</div>
   <div class="rule"><b>Size</b>1 to 15 ETFs per smallcase</div>
  </div>
 </header>
 <nav aria-label="Sections"><a href="#summary">Summary</a><a href="#cleantech">Cleantech</a><a href="#cyber">Cyber &amp; Quantum</a>
  <a href="#nuclear">Nuclear</a><a href="#across">Across smallcases</a><a href="#exceptions">Exceptions</a><a href="#method">Method &amp; sources</a></nav>

 <section id="summary" style="margin-top:20px">
  <h2>Summary</h2>
  <div class="cards">
   <div class="card"><span class="t">Global Cleantech</span><span class="n">8 → 8 <small>ETFs</small></span>
    <ul><li>Replace KROP ($14M) with MOO ($1.0B)</li>
    <li>Not added (team call): ICLN, which overlaps TAN and QCLN; GRID, not a cleantech fit</li>
    <li>HYDR and EVX stay as documented exceptions under $100M</li><li>46.9% of today's weight sits in sub-$100M funds</li>
    <li>Overlap: no pair in the final list reaches 30%; the highest is PHO–EVX at 22%</li>
    <li>Fractional rule: FAN, HYDR and EVX fail (41% of today's weight); still flagged fractional on Tickertape, so a risk at the next review</li></ul></div>
   <div class="card"><span class="t">Cyber Security &amp; Quantum</span><span class="n">3 → 3 <small>ETFs</small></span>
    <ul><li>No change: CIBR, BUG and WQTM all clear the AUM and ₹1 Cr checks</li>
    <li>Not added (team call): QTUM, because only about 23% of it is quantum and 73% is chips, AI software, defence and telecom</li>
    <li>CIBR–BUG overlap 47.9%, just under the 50% line: weight them as one bucket</li>
    <li>WCBR rejected: 70% of it is already in BUG</li>
    <li>Fractional rule: all three funds pass</li></ul></div>
   <div class="card"><span class="t">Nuclear Renaissance</span><span class="n">5 → 5 <small>ETFs</small></span>
    <ul><li>No change: URNM, URNJ, NUKZ, NLR and SMRF stay</li>
    <li>Not added (team call): URA, proposed as a replacement for URNM</li>
    <li>SMRF ($11.7M, fails ₹1 Cr) kept by team decision; watch for closure</li>
    <li>Overlap: NLR–SMRF ≥51% (above the 50% line) and URNM–URNJ ≥47%; weight each pair as one group</li>
    <li>Fractional rule: SMRF fails (volume and AUM); the other four pass</li></ul></div>
  </div>
 </section>
 {"".join(sections)}
 {ACROSS}

 <section id="exceptions">
  <h2>Exceptions and watch list</h2>
  <div class="note"><b>Funds kept below the $100M floor.</b> HYDR and EVX pass the exception test: no fund at or above $100M covers the
  sub-theme, and the sub-theme is named in the client description. SMRF is kept by team decision rather than by the test.
  None has an announced closure (web check, 30-Nov-2026).
  <ol>
   <li><b class="mono">HYDR</b> · $59–64M and falling (about $112M in Aug-2026). Exit if a closure is announced or AUM drops below $50M,
   then rely on QCLN for fuel-cell exposure (Bloom is about 15% of HYDR and 7.6% of QCLN in November).
   Also fails the fractional rule on latest volume (median day about 18,500 shares against 25,000).</li>
   <li><b class="mono">EVX</b> · $98.7M, just under the floor. It is the only waste and environmental-services fund; FIW is water-only and CGW
   reaches waste only through Veolia (about 4%). Exit if a closure is announced or AUM drops below $75M.
   Also fails the fractional rule on 30-day average volume (about 9,700 shares against 25,000).</li>
   <li><b class="mono">FAN</b> · above the floor at $174M but fails the ₹1 Cr test and has fallen from about $249M in April. It is the only wind fund. It also fails the fractional rule on both volume tests (30-day average about
   23,300 shares against 25,000). Watch closely.</li>
   <li><b class="mono">SMRF</b> · $11.7M, about nine months after launch, and 19.7% of the Nuclear smallcase. Kept by team decision
   (01-Dec-2026). It trades about $0.11M a day, fails the ₹1 Cr test and the fractional rule, and NLR already holds at least 51% of it.
   Suggested exit trigger: a closure notice or AUM below $10M, with NLR and NUKZ carrying the SMR exposure afterwards.</li>
  </ol></div>
  <h3>Relevant funds blocked because they are not fractionable</h3>
  <div class="tbl"><table><tr><th>ETF</th><th>Would fit</th><th class="num">AUM</th><th>Note</th></tr>{blocked}</table></div>
 </section>

 <section id="method">
  <h2>Method and sources</h2>
  <div class="note"><ol>
   <li><b>Funnel.</b> <table style="min-width:0;margin-top:6px">{funnel}</table></li>
   <li><b>Search.</b> Keyword and tag search across all categories (name, objective and theme tags), mapped to the existing sub-themes plus
   tested new ones: grid &amp; electrification, transition minerals, carbon markets, defence tech and AI power demand.</li>
   <li><b>Evidence reused.</b> July-2026 basket research in wm-research/US_ETF/Baskets (index method, top holdings, correlation study),
   the working file US Thematic ETF (Google Sheet and local copy) and its 20-Jul expanded version, and the 27-Sep holdings file.</li>
   <li><b>New web research, 30-Nov-2026.</b> FIW, CGW, VOLT, ZAP, POWR, AIPO, REMX, SHLD and WCBR holdings, and a closure check on HYDR, EVX, KROP, SMRF, FAN and URNJ.</li>
   <li><b>Live weights.</b> Smallcase website, checked 30-Nov-2026. AUM, fee and liquidity come from the universe file dated 27-Nov-2026.</li>
   <li><b>Overlap.</b> Issuer full-holdings files (Global X, First Trust, Defiance) and stockanalysis.com top-25 positions, 27–30 Nov 2026,
   cross-checked against the July full-book overlap matrix. Company names are matched across sources by a normalised name with a
   hand-checked alias list; cash and currency lines are excluded.</li>
   <li><b>Fractional eligibility.</b> wm-research/common/etf/fractional_eligibility.py through common/etf/metrics.py (TT Global Markets
   via Redash, volume from Yahoo Finance), run 30-Nov-2026; latest volume is the 25-Nov session.</li>
  </ol></div>
  <h3>Next steps</h3>
  <div class="note"><ol>
   <li>Update the client description for Cleantech: reword "Sustainable agriculture &amp; AgriTech" to "Sustainable agriculture
   &amp; agribusiness" for MOO.</li>
   <li>Set equal-risk weights on the final lists. Treat CIBR + BUG (48% overlap), NLR + SMRF (≥51%) and URNM + URNJ (≥47%) as
   single buckets.</li>
   <li>When the holdings database is reachable, rerun scripts/05_overlap.py on full books for TAN, PHO, MOO, NUKZ, URNM, URNJ,
   SMRF and WQTM to turn the floors into exact figures.</li>
   <li>Confirm with the platform team whether FAN, HYDR, EVX and SMRF keep fractional status, given they fail the Oct-2026 rule.
   If any loses it, its sub-theme has no fractional alternative of its own: hydrogen would be held only through QCLN, and SMR
   only through NLR and NUKZ.</li>
  </ol></div>
 </section>
 <footer>Data: US_ETF_Universe_2026-11-27.xlsx · full decision register and keyword hits in US_ETF_rebalance_review_2026Q4.xlsx.</footer>
</div>
"""
(OUT / "rebalance_review.html").write_text(PAGE, encoding="utf-8")
print("wrote", OUT / "rebalance_review.html", len(PAGE))
