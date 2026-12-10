"""Stock-profile review sheet: one HTML page, one row per profile, for the manager to approve or send back.

Run:  python -I lib/rebal/profile_review.py --cycle 2026Q4 [--group holding|can_add]
Reads config/stock_profiles/<T>.yaml and cycles/<c>/profiles/coverage.csv (for portfolio and inputs).
Writes cycles/<c>/profiles/review_sheet.html. Decisions are kept in the browser (localStorage) and exported
with the "Export CSV" button; save the file as cycles/<c>/profiles/approvals.csv.
No model calls; read-only on the profiles.

S1 mode:  python -I lib/rebal/profile_review.py --cycle 2026Q4 --s1
Writes cycles/<c>/profiles/s1_sheet.html with three tabs: A. valuation block of the holding profiles
(plus computed metrics from cycles/<c>/data/valuation/valuation_metrics.csv, context only), B. sub-sector notes
(config/subsector_notes/<p>/_s1_summary.csv and sections 4-5 of each note), C. open points from
cycles/<c>/profiles/s1_open_points.md (each **Pn.** bullet gets an answer box). One "Export CSV" button writes
s1_approvals.csv (section,key,decision,note); save it in cycles/<c>/profiles/. Own localStorage key.
Read-only on all inputs.
"""
import argparse, csv, html, json, pathlib, sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]


def esc(x):
    return html.escape("" if x is None else str(x))


def load(cycle, group):
    cov = {}
    cp = ROOT / "cycles" / cycle / "profiles" / "coverage.csv"
    if cp.exists():
        for r in csv.DictReader(cp.open(encoding="utf-8")):
            cov[r["ticker"]] = r
    out = []
    for f in sorted((ROOT / "config" / "stock_profiles").glob("*.yaml")):
        t = f.stem
        c = cov.get(t, {})
        if group and c.get("group") != group:
            continue
        try:
            d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except Exception as e:  # show the broken file rather than skip it
            d = {"flags": [{"type": "yaml_error", "detail": str(e)[:200]}]}
        gaps = [g.get("item") for g in d.get("guidance") or []
                if isinstance(g, dict) and g.get("status") == "not_in_this_document"]
        kinds = sorted({str(s.get("kind")) for s in d.get("sources_used") or [] if isinstance(s, dict)})
        out.append({
            "t": t, "portfolios": c.get("portfolios", ""), "group": c.get("group", ""),
            "inputs": c.get("input_plan", ""), "kinds": ", ".join(kinds),
            "type": d.get("business_type", ""), "holdco": bool(d.get("holding_company")),
            "fit": d.get("template_fit", ""), "fit_reason": d.get("template_fit_reason", ""),
            "status": d.get("status", ""), "review": d.get("review", ""),
            "leads": [x for x in d.get("company_leads_with") or [] if isinstance(x, dict)],
            "flags": [x for x in d.get("flags") or [] if isinstance(x, dict)],
            "gaps": gaps, "nkpi": len(d.get("kpis") or []), "nseg": len(d.get("segments") or []),
            "path": f"../../../config/stock_profiles/{t}.yaml",
        })
    return out


def row_html(p):
    leads = "".join(f"<li>{esc(x.get('fact'))} <span class=src>[{esc(x.get('period'))}; {esc(x.get('source'))}]</span></li>"
                    for x in p["leads"][:3])
    more = f"<details><summary>{len(p['leads']) - 3} more</summary><ol start=4>" + "".join(
        f"<li>{esc(x.get('fact'))} <span class=src>[{esc(x.get('source'))}]</span></li>" for x in p["leads"][3:]) + "</ol></details>" \
        if len(p["leads"]) > 3 else ""
    flags = "".join(f"<li><b>{esc(x.get('type'))}</b>: {esc(x.get('detail'))}</li>" for x in p["flags"])
    gaps = ", ".join(esc(g) for g in p["gaps"]) or "none listed"
    tags = []
    if p["holdco"]:
        tags.append("<span class=tag>holding co</span>")
    if p["review"]:
        tags.append("<span class='tag ok'>sample-checked</span>")
    if p["fit"] and p["fit"] != "fits":
        tags.append(f"<span class='tag warn' title='{esc(p['fit_reason'])}'>{esc(p['fit'])}</span>")
    return f"""
<tr data-t="{esc(p['t'])}" data-port="{esc(p['portfolios'])}">
 <td class=tk><a href="{esc(p['path'])}">{esc(p['t'])}</a><div class=small>{esc(p['portfolios'])}</div>
   <div class=small>{esc(p['type'])}</div>{''.join(tags)}
   <div class=small>inputs: {esc(p['inputs'])}<br>{esc(p['kinds'])}</div>
   <div class=small>{p['nseg']} segments, {p['nkpi']} KPIs</div></td>
 <td><ol>{leads}</ol>{more}</td>
 <td>{'<ul>' + flags + '</ul>' if flags else '<span class=small>none</span>'}
   <div class=small><b>Guidance not in documents:</b> {gaps}</div></td>
 <td class=dec>
   <label><input type=radio name="d_{esc(p['t'])}" value=approve> Approve</label><br>
   <label><input type=radio name="d_{esc(p['t'])}" value=fix> Fix</label><br>
   <label><input type=radio name="d_{esc(p['t'])}" value=hold> Hold</label>
   <textarea placeholder="note for the fix" name="n_{esc(p['t'])}"></textarea></td>
</tr>"""


def page(cycle, rows):
    ports = sorted({x.split(":")[0] for p in rows for x in p["portfolios"].split(";") if x})
    opts = "".join(f"<option>{esc(x)}</option>" for x in ports)
    body = "".join(row_html(p) for p in rows)
    key = f"profile_review_{cycle}"
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><title>Stock profile review {esc(cycle)}</title>
<style>
body{{font:13px/1.4 system-ui,Segoe UI,sans-serif;margin:16px;color:#1d1d1f;background:#fafafa}}
h1{{font-size:18px;margin:0 0 4px}} .bar{{position:sticky;top:0;background:#fafafa;padding:8px 0;z-index:2;border-bottom:1px solid #ddd}}
table{{border-collapse:collapse;width:100%;background:#fff}} td{{border-bottom:1px solid #e5e5e5;vertical-align:top;padding:8px}}
th{{text-align:left;padding:6px 8px;background:#f0f0f0;position:sticky;top:44px}}
.tk{{width:170px}} .tk a{{font-weight:600;font-size:14px}} .dec{{width:150px}} .small{{color:#666;font-size:11.5px;margin-top:3px}}
.src{{color:#888;font-size:11px}} ol,ul{{margin:0;padding-left:18px}} li{{margin-bottom:3px}}
.tag{{display:inline-block;font-size:10.5px;padding:1px 6px;border-radius:8px;background:#e8eefc;color:#2a4a9a;margin:3px 3px 0 0}}
.tag.ok{{background:#e5f5e8;color:#1f6b33}} .tag.warn{{background:#fdf0dc;color:#8a5a00}}
textarea{{width:100%;height:46px;margin-top:4px;font:12px system-ui}}
tr.approve{{background:#f3fbf4}} tr.fix{{background:#fff6ec}} tr.hold{{background:#f4f4f4}}
button,select,input[type=search]{{font:13px system-ui;padding:3px 8px;margin-right:6px}}
</style></head><body>
<div class=bar><h1>Stock profile review, cycle {esc(cycle)}: {len(rows)} profiles</h1>
<input type=search id=q placeholder="filter ticker / text">
<select id=port><option value="">all portfolios</option>{opts}</select>
<button id=exp>Export CSV</button> <span id=cnt class=small></span>
<span class=small>Decisions save in this browser. Export, then save as cycles/{esc(cycle)}/profiles/approvals.csv.</span></div>
<table><thead><tr><th>Stock</th><th>Top facts (first 3, ranked by size of change)</th><th>Flags and gaps</th><th>Decision</th></tr></thead>
<tbody>{body}</tbody></table>
<script>
const KEY={json.dumps(key)};
let S=JSON.parse(localStorage.getItem(KEY)||"{{}}");
const rows=[...document.querySelectorAll("tbody tr")];
function paint(){{let c={{approve:0,fix:0,hold:0}};
 rows.forEach(r=>{{const t=r.dataset.t,s=S[t]||{{}};r.className=s.d||"";if(s.d)c[s.d]++;}});
 document.getElementById("cnt").textContent=`approve ${{c.approve}} · fix ${{c.fix}} · hold ${{c.hold}} · open ${{rows.length-c.approve-c.fix-c.hold}}`;}}
rows.forEach(r=>{{const t=r.dataset.t,s=S[t]||{{}};
 r.querySelectorAll("input[type=radio]").forEach(i=>{{if(i.value===s.d)i.checked=true;
  i.onchange=()=>{{S[t]={{...(S[t]||{{}}),d:i.value}};localStorage.setItem(KEY,JSON.stringify(S));paint();}};}});
 const ta=r.querySelector("textarea");ta.value=s.n||"";
 ta.oninput=()=>{{S[t]={{...(S[t]||{{}}),n:ta.value}};localStorage.setItem(KEY,JSON.stringify(S));}};}});
function filt(){{const q=document.getElementById("q").value.toLowerCase(),p=document.getElementById("port").value;
 rows.forEach(r=>{{r.style.display=(!q||r.textContent.toLowerCase().includes(q))&&(!p||r.dataset.port.includes(p))?"":"none";}});}}
document.getElementById("q").oninput=filt;document.getElementById("port").onchange=filt;
document.getElementById("exp").onclick=()=>{{const q=v=>'"'+String(v||"").replace(/"/g,'""')+'"';
 let out="ticker,decision,note\\n"+rows.map(r=>{{const s=S[r.dataset.t]||{{}};return [r.dataset.t,s.d,s.n].map(q).join(",");}}).join("\\n");
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([out],{{type:"text/csv"}}));a.download="approvals.csv";a.click();}};
paint();
</script></body></html>"""


# ---------------------------------------------------------------- S1 sheet
METRICS = ["ev_ebitda_ttm", "pe_ltm", "pe_on_5y_avg_eps", "pb", "dividend_yield", "net_debt_cr"]


def lst(x):
    if isinstance(x, (list, tuple)):
        return "; ".join(str(i) for i in x)
    return "" if x is None else str(x)


def load_metrics(cycle):
    m = {}
    p = ROOT / "cycles" / cycle / "data" / "valuation" / "valuation_metrics.csv"
    if p.exists():
        for r in csv.DictReader(p.open(encoding="utf-8-sig")):
            if r["metric_id"] in METRICS:
                m.setdefault(r["ticker"], {})[r["metric_id"]] = r
    return m


def load_s1_valuation(cycle):
    cov = {}
    cp = ROOT / "cycles" / cycle / "profiles" / "coverage.csv"
    if cp.exists():
        for r in csv.DictReader(cp.open(encoding="utf-8-sig")):
            cov[r["ticker"]] = r
    met = load_metrics(cycle)
    out = []
    for f in sorted((ROOT / "config" / "stock_profiles").glob("*.yaml")):
        t = f.stem
        c = cov.get(t, {})
        if c.get("group") != "holding":
            continue
        try:
            d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        except Exception as e:
            d = {"valuation": f"yaml error: {str(e)[:150]}"}
        v = d.get("valuation")
        out.append({"t": t, "type": d.get("business_type", ""), "port": c.get("portfolios", ""),
                    "v": v if isinstance(v, dict) else None, "raw": "" if isinstance(v, dict) else v,
                    "m": met.get(t, {}), "path": f"../../../config/stock_profiles/{t}.yaml"})
    return out


def sotp_html(parts):
    if not isinstance(parts, list) or not parts:
        return ""
    li = ""
    for x in parts:
        if isinstance(x, dict):
            li += f"<li><b>{esc(x.get('part'))}</b>: {esc(x.get('method'))} <span class=src>[{esc(x.get('input'))}]</span></li>"
        else:
            li += f"<li>{esc(x)}</li>"
    return f"<ul>{li}</ul>"


def val_row(p):
    v = p["v"]
    if v is None:
        body = "<td colspan=4 class=small><i>not set yet</i>" + (f" ({esc(p['raw'])})" if p["raw"] else "") + "</td>"
    else:
        body = (f"<td><b>{esc(lst(v.get('primary')))}</b><div class=small>cross-check: {esc(lst(v.get('cross_check')))}</div>"
                f"<div class=small>not used: {esc(lst(v.get('not_used')))}</div></td>"
                f"<td>{esc(v.get('reason'))}<div class=small>follows: {esc(v.get('follows'))}</div>"
                f"<div class=small>status: {esc(v.get('status'))}; {esc(v.get('set_by'))}</div></td>"
                f"<td>{sotp_html(v.get('sotp_parts')) or '<span class=small>none</span>'}</td>"
                f"<td>{'<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in (v.get('needs_input') or [])) + '</ul>' if v.get('needs_input') else '<span class=small>none</span>'}</td>"
                )
    mrows = ""
    for k in METRICS:
        r = p["m"].get(k)
        if r:
            val = r["value"] if r["value"] != "" else "-"
            mrows += f"<tr><td>{k}</td><td>{esc(val)}</td><td class=st_{esc(r['status'])}>{esc(r['status'])}</td></tr>"
    mt = f"<table class=mini>{mrows}</table><div class=small>context only</div>" if mrows else "<span class=small>no metrics</span>"
    return f"""
<tr data-s="valuation" data-k="{esc(p['t'])}" data-port="{esc(p['port'])}">
 <td class=tk><a href="{esc(p['path'])}">{esc(p['t'])}</a><div class=small>{esc(p['port'])}</div><div class=small>{esc(p['type'])}</div></td>
 {body}
 <td>{mt}</td>{dec_cell("valuation", p['t'])}
</tr>"""


def dec_cell(sec, key):
    n = esc(f"{sec}|{key}")
    return (f"<td class=dec><label><input type=radio name=\"d_{n}\" value=approve> Approve</label><br>"
            f"<label><input type=radio name=\"d_{n}\" value=fix> Fix</label><br>"
            f"<label><input type=radio name=\"d_{n}\" value=hold> Hold</label>"
            f"<textarea placeholder=\"note\"></textarea></td>")


def note_sections(path):
    """Text of sections 4 and 5 of a note (from '## 4.' up to the next '## ' after section 5)."""
    if not path.exists():
        return "(note file not found)"
    keep, on = [], False
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            on = ln.startswith("## 4.") or ln.startswith("## 5.")
        if on:
            keep.append(ln)
    return "\n".join(keep) or "(sections 4 and 5 not found)"


def load_notes():
    out = []
    base = ROOT / "config" / "subsector_notes"
    for sp in sorted(base.glob("*/_s1_summary.csv")):
        port = sp.parent.name
        for r in csv.DictReader(sp.open(encoding="utf-8-sig")):
            r["port"] = port
            r["path"] = f"../../../config/subsector_notes/{port}/{r['note_file']}"
            r["text"] = note_sections(sp.parent / r["note_file"])
            out.append(r)
    return out


def note_row(r):
    key = f"{r['port']}/{r['subsector']}"
    f = lambda k: esc(r.get(k))
    return f"""
<tr data-s="note" data-k="{esc(key)}" data-port="{esc(r['port'])}">
 <td class=tk><a href="{esc(r['path'])}">{esc(r['subsector'])}</a><div class=small>{esc(r['port'])}</div>
   <div class=small>{f('members_holdings')}</div></td>
 <td><b>{f('valuation_primary')}</b><div class=small>cross-check: {f('cross_check')}</div>
   <div class=small>not used: {f('not_used')}</div><div class=small>normal range: {f('normal_range')}</div></td>
 <td><div><b>Fundamentals:</b> {f('ranking_fundamentals')}</div><div class=small>filters: {f('ranking_filters')}</div>
   <details><summary>sections 4 and 5 of the note</summary><pre>{esc(r['text'])}</pre></details></td>
 {dec_cell("note", key)}
</tr>"""


def inline_md(x):
    return __import__("re").sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(x))


def open_points_html(cycle):
    p = ROOT / "cycles" / cycle / "profiles" / "s1_open_points.md"
    if not p.exists():
        return "<p class=small>No s1_open_points.md yet.</p>", 0
    import re
    out, para, inul, n = [], [], False, 0

    def flush():
        if para:
            out.append("<p>" + inline_md(" ".join(para)) + "</p>")
            para.clear()
    for ln in p.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        m = re.match(r"^[-*]\s+(.*)$", s)
        h = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            flush()
            if not inul:
                out.append("<ul class=op>")
                inul = True
            pm = re.match(r"^\*\*(P\d+)\.\*\*", m.group(1))
            if pm:
                n += 1
                out.append(f"<li data-s=open_point data-k=\"{pm.group(1)}\" data-port=\"\">{inline_md(m.group(1))}"
                           f"<textarea class=ans placeholder=\"answer for {pm.group(1)}\"></textarea></li>")
            else:
                out.append(f"<li>{inline_md(m.group(1))}</li>")
            continue
        if inul:
            out.append("</ul>")
            inul = False
        if h:
            flush()
            lv = len(h.group(1)) + 1
            out.append(f"<h{lv}>{inline_md(h.group(2))}</h{lv}>")
        elif not s:
            flush()
        else:
            para.append(s)
    flush()
    if inul:
        out.append("</ul>")
    return "\n".join(out), n


S1_TEMPLATE = r"""<!DOCTYPE html><html><head><meta charset=utf-8><title>S1 review __CYCLE__</title>
<style>
body{font:13px/1.4 system-ui,Segoe UI,sans-serif;margin:16px;color:#1d1d1f;background:#fafafa}
h1{font-size:18px;margin:0 0 4px} .bar{position:sticky;top:0;background:#fafafa;padding:8px 0;z-index:2;border-bottom:1px solid #ddd}
table.main{border-collapse:collapse;width:100%;background:#fff} td{border-bottom:1px solid #e5e5e5;vertical-align:top;padding:8px}
th{text-align:left;padding:6px 8px;background:#f0f0f0}
.tk{width:150px} .tk a{font-weight:600;font-size:14px} .dec{width:150px} .small{color:#666;font-size:11.5px;margin-top:3px}
.src{color:#888;font-size:11px} ol,ul{margin:0;padding-left:18px} li{margin-bottom:3px}
textarea{width:100%;height:46px;margin-top:4px;font:12px system-ui} textarea.ans{height:60px;display:block}
tr.approve{background:#f3fbf4} tr.fix{background:#fff6ec} tr.hold{background:#f4f4f4}
table.mini td{padding:1px 6px;border:0;font-size:11.5px} .st_ok{color:#1f6b33} .st_not_meaningful,.st_not_found{color:#8a5a00}
pre{white-space:pre-wrap;font:12px/1.4 system-ui;background:#f7f7f7;padding:8px;margin:4px 0}
button,select,input[type=search]{font:13px system-ui;padding:3px 8px;margin-right:6px}
button.tab.on{background:#dde6fb;font-weight:600} section{display:none} section.on{display:block}
ul.op li{margin-bottom:10px}
</style></head><body>
<div class=bar><h1>S1 review, cycle __CYCLE__: valuation of holdings, sub-sector notes, open points</h1>
<button class="tab on" data-t=A>A. Valuation (__NA__)</button><button class=tab data-t=B>B. Sub-sector notes (__NB__)</button><button class=tab data-t=C>C. Open points (__NC__)</button>
<input type=search id=q placeholder="filter text">
<button id=exp>Export CSV</button> <span id=cnt class=small></span>
<span class=small>Decisions save in this browser. Export, then save as cycles/__CYCLE__/profiles/s1_approvals.csv.</span></div>
<section id=A class=on><table class=main><thead><tr><th>Stock</th><th>Primary / cross-check / not used</th><th>Reason / follows</th><th>SOTP parts</th><th>Needs input</th><th>Computed metrics</th><th>Decision</th></tr></thead>
<tbody>__A__</tbody></table></section>
<section id=B><table class=main><thead><tr><th>Sub-sector</th><th>Valuation method</th><th>Ranking rule</th><th>Decision</th></tr></thead>
<tbody>__B__</tbody></table></section>
<section id=C>__C__</section>
<script>
const KEY=__KEY__;
let S=JSON.parse(localStorage.getItem(KEY)||"{}");
const items=[...document.querySelectorAll("[data-s]")];
const id=e=>e.dataset.s+"|"+e.dataset.k;
const save=()=>localStorage.setItem(KEY,JSON.stringify(S));
function paint(){let c={approve:0,fix:0,hold:0},n=0;
 items.forEach(e=>{if(e.tagName!=="TR")return;n++;const s=S[id(e)]||{};e.className=s.d||"";if(s.d)c[s.d]++;});
 document.getElementById("cnt").textContent=`approve ${c.approve} · fix ${c.fix} · hold ${c.hold} · open ${n-c.approve-c.fix-c.hold}`;}
items.forEach(e=>{const k=id(e),s=S[k]||{};
 e.querySelectorAll("input[type=radio]").forEach(i=>{if(i.value===s.d)i.checked=true;
  i.onchange=()=>{S[k]={...(S[k]||{}),d:i.value};save();paint();};});
 const ta=e.querySelector("textarea");ta.value=s.n||"";
 ta.oninput=()=>{S[k]={...(S[k]||{}),n:ta.value};save();};});
document.querySelectorAll("button.tab").forEach(b=>b.onclick=()=>{
 document.querySelectorAll("button.tab").forEach(x=>x.classList.toggle("on",x===b));
 document.querySelectorAll("section").forEach(x=>x.classList.toggle("on",x.id===b.dataset.t));});
document.getElementById("q").oninput=()=>{const q=document.getElementById("q").value.toLowerCase();
 items.forEach(e=>{if(e.tagName==="TR")e.style.display=(!q||e.textContent.toLowerCase().includes(q))?"":"none";});};
document.getElementById("exp").onclick=()=>{const q=v=>'"'+String(v||"").replace(/"/g,'""')+'"';
 let out="section,key,decision,note\n"+items.map(e=>{const s=S[id(e)]||{};
  return [e.dataset.s,e.dataset.k,e.dataset.s==="open_point"?"answer":s.d,s.n].map(q).join(",");}).join("\n");
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([out],{type:"text/csv"}));a.download="s1_approvals.csv";a.click();};
paint();
</script></body></html>"""


def s1_page(cycle):
    vals = load_s1_valuation(cycle)
    notes = load_notes()
    ophtml, nop = open_points_html(cycle)
    rep = {"__CYCLE__": esc(cycle), "__NA__": str(len(vals)), "__NB__": str(len(notes)), "__NC__": str(nop),
           "__A__": "".join(val_row(p) for p in vals), "__B__": "".join(note_row(r) for r in notes),
           "__C__": ophtml, "__KEY__": json.dumps(f"s1_review_{cycle}")}
    s = S1_TEMPLATE
    for k, v in rep.items():
        s = s.replace(k, v)
    return s, len(vals), len(notes), nop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cycle", required=True)
    ap.add_argument("--group", default="", help="holding | can_add (coverage.csv group); default all")
    ap.add_argument("--s1", action="store_true", help="write s1_sheet.html (valuation, sub-sector notes, open points)")
    a = ap.parse_args()
    if a.s1:
        html_s, nv, nn, no = s1_page(a.cycle)
        out = ROOT / "cycles" / a.cycle / "profiles" / "s1_sheet.html"
        out.write_text(html_s, encoding="utf-8")
        print(f"{nv} valuation rows, {nn} note rows, {no} open points -> {out}")
        return
    rows = load(a.cycle, a.group)
    out = ROOT / "cycles" / a.cycle / "profiles" / "review_sheet.html"
    out.write_text(page(a.cycle, rows), encoding="utf-8")
    print(f"{len(rows)} profiles -> {out}")


if __name__ == "__main__":
    sys.exit(main())
