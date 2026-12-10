"""Stock-profile review sheet: one HTML page, one row per profile, for the manager to approve or send back.

Run:  python -I lib/rebal/profile_review.py --cycle 2026Q4 [--group holding|can_add]
Reads config/stock_profiles/<T>.yaml and cycles/<c>/profiles/coverage.csv (for portfolio and inputs).
Writes cycles/<c>/profiles/review_sheet.html. Decisions are kept in the browser (localStorage) and exported
with the "Export CSV" button; save the file as cycles/<c>/profiles/approvals.csv.
No model calls; read-only on the profiles.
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cycle", required=True)
    ap.add_argument("--group", default="", help="holding | can_add (coverage.csv group); default all")
    a = ap.parse_args()
    rows = load(a.cycle, a.group)
    out = ROOT / "cycles" / a.cycle / "profiles" / "review_sheet.html"
    out.write_text(page(a.cycle, rows), encoding="utf-8")
    print(f"{len(rows)} profiles -> {out}")


if __name__ == "__main__":
    sys.exit(main())
