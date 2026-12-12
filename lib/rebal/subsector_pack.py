"""Stage 6+8 (stock-first order): the pack for the sub-sector agent of one review group.

    python -I rebal.py subsector-pack --cycle 2026Q4 --portfolio infra --group cement      (or --group all)

Written to cycles/<c>/review/packs/<p>/<group>.md as plain text. It holds everything the agent reads, nothing else:
  1  group, members with status and banner, holdings, the funnel default shortlist
  2  the sector-config block per sub-sector (KPIs with `shared`, nudge, macro list, mark rule) and the lasting note(s)
  3  the sub-sector workbook (cycles/<c>/subsectors/<p>/<sub>/*.csv, compacted: peer table per shared KPI, peer P&L,
     valuation matrix, macro, cycle markers, last quarter)
  4  the holding cards of the group (shared section + this portfolio's lens), when they exist
The pack is rebuilt (idempotent) by the sub-sector agent as its first step, so it always carries the cards written in
wave 1. It reads frozen files only. Numbers are copied as the workbook has them; the only computed values are marked (d).
"""
import csv
import json
import re
from collections import OrderedDict, defaultdict

from . import config

VAL_ORDER = ["mcap_cr", "ev_ebitda_ttm", "pe_ltm", "pe_on_5y_avg_eps", "ltm_vs_5y_avg_eps", "pb", "dividend_yield", "net_debt_cr",
             "ev_cr", "ebitda_ttm_cr", "pe_median"]
PNL_QUARTERS = 5


def _csv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def _c(x, n=110):
    return str(x or "").replace("|", "/").replace("\n", " ")[:n]


def _short(src):
    return re.sub(r"^cycles/[^/]+/stocks/", "", str(src or "").replace("\\", "/"))


def _f(x):
    try:
        return float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None


def _sub_cfg(p, sub):
    sec = config.sector(p) or {}
    return sec, ((sec.get("subsectors") or sec.get("layers") or {}).get(sub) or {})


def _note(p, sub):
    f = config.CONFIG / "subsector_notes" / p / f"{sub}.md"
    if not f.exists():
        return None, []
    txt = f.read_text(encoding="utf-8")
    out = [(f"config/subsector_notes/{p}/{sub}.md", txt)]
    m = re.search(r"^Base note:\s*(\S+)", txt, re.M)
    if m and (config.ROOT / m.group(1)).exists():
        out.insert(0, (m.group(1), (config.ROOT / m.group(1)).read_text(encoding="utf-8")))
    return txt, out


def _peer_table(rows):
    L = []
    by = OrderedDict()
    for r in rows:
        by.setdefault(r["kpi_id"], []).append(r)
    for kid, rs in by.items():
        L += [f"**{kid}**", "", "| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(rs, key=lambda r: (r["held_status"] != "held", r["ticker"])):
            flag = f"{r['held_status']}{' (banner)' if r.get('banner') else ''}"
            L.append(f"| {r['ticker']} | {flag} | {_c(r['period'], 24)} | {_c(r['value'], 24)} | {_c(r['unit'], 14)} | {_c(r['basis'], 24)} | "
                     f"{_c(r['guidance_value'], 60)}{(' (' + r['guidance_period'] + ')') if r['guidance_value'] else ''} | "
                     f"{_c(_short(r['source_file']), 55)}{': p.' + r['page'] if r.get('page') else ''} | {r['source_date']} | {r['status']} | {_c(r['note'], 100)} |")
        L.append("")
    return L


def _pnl(rows):
    """Compact peer P&L: last PNL_QUARTERS quarters for revenue, EBITDA margin, PAT; YoY (d) for the latest quarter."""
    if not rows:
        return ["No peer P&L rows."]
    ends = sorted({r["period_end"] for r in rows})[-(PNL_QUARTERS + 0):]
    labels = {r["period_end"]: r["period"] for r in rows}
    latest = ends[-1]
    yago = sorted({r["period_end"] for r in rows})
    ya = next((e for e in yago if e[:4] == str(int(latest[:4]) - 1) and e[5:7] == latest[5:7]), None)
    ids = OrderedDict()
    for r in sorted(rows, key=lambda r: (r["held_status"] != "held", r["ticker"])):
        ids.setdefault(r["ticker"], r["held_status"])
    idx = {(r["ticker"], r["period_end"]): r for r in rows}
    L = [f"Source: `peer_pnl.csv` (screener.in quarterly, {rows[0]['basis']} where stated; pulled {rows[0]['pulled_on']}). Rs crore. YoY (d) = latest vs {labels.get(ya, 'n/a')}, computed here."]
    for col, title in (("revenue_cr", "Revenue (Rs cr)"), ("ebitda_margin_pct", "EBITDA margin (%)"), ("pat_cr", "PAT (Rs cr)")):
        L += ["", f"**{title}**", "", "| ticker | status | " + " | ".join(labels[e] for e in ends) + (" | YoY (d) |" if col != "ebitda_margin_pct" else " | change in pp (d) |"),
              "|---|---|" + "---|" * (len(ends) + 1)]
        for t, hs in ids.items():
            vals = [(idx.get((t, e)) or {}).get(col, "") for e in ends]
            a, b = _f((idx.get((t, latest)) or {}).get(col)), _f((idx.get((t, ya)) or {}).get(col)) if ya else None
            if col == "ebitda_margin_pct":
                ch = f"{a - b:+.1f}" if a is not None and b is not None else ""
            else:
                ch = f"{(a / b - 1) * 100:+.1f}%" if a is not None and b not in (None, 0) and b > 0 else ""
            L.append(f"| {t} | {hs} | " + " | ".join(vals) + f" | {ch} |")
    return L


def _val(rows):
    mem = [r for r in rows if r["row_type"] == "member"]
    if not mem:
        return ["No valuation rows."]
    mets = [m for m in VAL_ORDER if any(r["metric_id"] == m for r in mem)] + sorted({r["metric_id"] for r in mem} - set(VAL_ORDER))
    cell, ids = {}, OrderedDict()
    for r in sorted(mem, key=lambda r: (r["held_status"] != "held", r["ticker"])):
        ids.setdefault(r["ticker"], r["held_status"])
        cell[(r["ticker"], r["metric_id"])] = r
    hold = sorted({r["ticker"] for r in mem if r.get("valued_in_parts")})
    L = ["Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` "
         "(<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); "
         "`n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of "
         "the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). "
         f"Holding companies shown but outside every range: {', '.join(hold) or 'none'}.", "",
         "| ticker | status | " + " | ".join(mets) + " |", "|---|---|" + "---|" * len(mets)]
    for t, hs in ids.items():
        cs = []
        for m in mets:
            r = cell.get((t, m))
            cs.append("" if not r else (_c(r["value"], 12) if r["status"] == "ok" and r["value"] != "" else "n/m")
                      + ("" if r["in_range"] in ("yes", "") else " out") + (" OUTLIER" if r.get("outlier") == "yes" else ""))
        L.append(f"| {t} | {hs} | " + " | ".join(cs) + " |")
    for typ, label in (("median", "median (all in range)"), ("trimmed_min", "trimmed min"), ("trimmed_max", "trimmed max"),
                       ("min", "full min"), ("max", "full max"), ("outliers", "outlier tickers")):
        rs = {r["metric_id"]: r for r in rows if r["row_type"] == typ}
        if rs:
            def show(r):
                if not r:
                    return ""
                if r.get("status") == "too_few_peers":
                    return f"too few peers (n={r.get('n')})"
                if typ == "outliers":
                    return _c(r.get("value"), 40) or ("none" if r.get("status") == "ok" else "")
                return _c(r.get("value", ""), 12)
            L.append(f"| **{label}** | | " + " | ".join(show(rs.get(m)) for m in mets) + " |")
    L += ["", "Basis / source / date per metric (first member row): "
          + "; ".join(f"{m}: {_c(next(r for r in mem if r['metric_id'] == m)['basis'], 40)} / {_c(next(r for r in mem if r['metric_id'] == m)['source'], 45)} / {next(r for r in mem if r['metric_id'] == m)['date']}" for m in mets)]
    return L


def _simple(rows, cols, widths):
    if not rows:
        return ["(empty)"]
    L = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    L += ["| " + " | ".join(_c(r.get(c), w) for c, w in zip(cols, widths)) + " |" for r in rows]
    return L


def _cards(cycle, p, holdings):
    from . import review
    out = []
    for t in holdings:
        md = config.cycle_dir(cycle) / "cards" / f"{t}.md"
        if not md.exists():
            out += [f"### {t}", "", f"Card not written yet (`cycles/{cycle}/cards/{t}.md`). Do not mark or rank {t} from anywhere else; say the card is missing.", ""]
            continue
        shared, lenses = review._lens_split(md.read_text(encoding="utf-8"))
        chk = config.cycle_dir(cycle) / "checks" / f"{t}.json"
        cv = ""
        if chk.exists():
            try:
                d = json.loads(chk.read_text(encoding="utf-8"))
                cv = f"Checker verdict: **{d.get('verdict')}** ({len(d.get('issues') or [])} issues; `checks/{t}.json`)."
            except ValueError:
                cv = "Checker file unreadable."
        else:
            cv = "No checker file for this card (the checker only runs on HOLD-REVIEW / EXIT / ADD / override / failed-check cards)."
        out += [f"### {t} (`cycles/{cycle}/cards/{t}.md`, `{t}.json`)", "", cv, "", shared.strip(), "", lenses.get(p, f"## Lens: {p}\n(this card has no {p} lens)").strip(), ""]
    return out


def build(cycle, p, group):
    plan = json.loads((config.cycle_dir(cycle) / "review" / "plan.json").read_text(encoding="utf-8"))
    pl = plan["portfolios"][p]
    g = pl["groups"][group]
    inp = config.load_inputs(cycle)
    q = inp["results_quarter"]
    sec = config.sector(p) or {}
    subs = g["subsectors"]
    L = [f"# Sub-sector pack: {pl['name']} ({pl['scid']}) / review group `{group}`, {q} (cycle {cycle})", "",
         f"Built {config.today()} by `rebal.py subsector-pack` from frozen files. Sub-sectors: {', '.join(subs) or '(none)'}. "
         f"Holdings in this group: {', '.join(g['holdings']) or 'none'}. Universe names: {len(g['universe'])}.", "",
         f"Benchmark {pl['benchmark']}. Returns file for context: `{pl['returns_md']}` (not part of this pack).", ""]
    sizes = {}

    # 1. funnel default shortlist for this group
    fun = [r for r in _csv(config.ROOT / pl["funnel"]) if r["subsector"] in subs]
    L += ["## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)", ""]
    if fun:
        L += _simple(fun, ["subsector", "rank_in_subsector", "ticker", "status", "score", "shortlist_default", "banner"], [20, 4, 14, 10, 6, 6, 160])
    else:
        L += [f"No funnel file rows (`{pl['funnel']}`); run `rebal.py funnel --cycle {cycle}` first, or shortlist from the peer table and say so."]
    L.append("")

    n = 2
    for sub in subs:
        sc, cfg = _sub_cfg(p, sub)
        d = config.cycle_dir(cycle) / "subsectors" / p / sub
        if not d.exists():
            L += [f"## Sub-sector `{sub}`: no workbook folder `cycles/{cycle}/subsectors/{p}/{sub}/` (run `rebal.py subsector-workbook`)", ""]
            continue
        L += [f"## {n}. Sub-sector `{sub}`: {cfg.get('name', sub)}", ""]
        n += 1
        L += ["### Config (what to look at)", "", f"Mark rule (applied on the cards, not by you): {json.dumps(sec.get('mark_rule_default'), ensure_ascii=False)}", "",
              "KPIs (shared = compared across peers in the peer table):", ""]
        L += [f"- `{k.get('id')}`{' (shared)' if k.get('shared') else ''}: {k.get('name')}: {k.get('def')}" for k in cfg.get("kpis") or []]
        L += ["", "Nudge questions: " + " | ".join(cfg.get("nudge") or ["none"]), "", "Macro indicators listed: " + "; ".join(cfg.get("macro") or ["none"]), ""]
        _, notes = _note(p, sub)
        if notes:
            for path, txt in notes:
                L += [f"### Sub-sector note (`{path}`; lasting; items marked proposed are not yet approved)", "", txt.strip(), ""]
        else:
            L += [f"### Sub-sector note: none at `config/subsector_notes/{p}/{sub}.md`", ""]
        pt, pp = _csv(d / "peer_table.csv"), _csv(d / "peer_pnl.csv")
        va, ma = _csv(d / "valuation.csv"), _csv(d / "macro.csv")
        cm, lq = _csv(d / "cycle_markers.csv"), _csv(d / "last_quarter.csv")
        mem = OrderedDict()
        for r in pt + pp + [x for x in va if x["row_type"] == "member"]:
            mem.setdefault(r["ticker"], (r["name"], r["held_status"], r.get("banner", "")))
        L += [f"### Workbook 1: members ({len(mem)}) and peer table of the shared KPIs (`{sub}/peer_table.csv`, {len(pt)} rows)", "",
              "Members: " + "; ".join(f"{t} ({v[1]})" for t, v in sorted(mem.items(), key=lambda kv: (kv[1][1] != 'held', kv[0]))), ""]
        bn = [(t, v[2]) for t, v in mem.items() if v[2]]
        if bn:
            L += ["**Banners (print each, unchanged, on every line that mentions the name):**", ""] + [f"- {t}: {b}" for t, b in bn] + [""]
        L += _peer_table(pt)
        L += [f"### Workbook 2: peer quarterly P&L (`{sub}/peer_pnl.csv`, {len(pp)} rows)", ""] + _pnl(pp) + [""]
        L += [f"### Workbook 3: valuation (`{sub}/valuation.csv`, {len(va)} rows)", ""] + _val(va) + [""]
        L += [f"### Workbook 4: macro indicators (`{sub}/macro.csv`)", ""] + _simple(ma, ["indicator", "value", "unit", "period", "source", "url", "fetched_on", "note"], [60, 20, 10, 14, 40, 60, 12, 80])
        if all(not r.get("value") for r in ma):
            L += ["", "**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch."]
        L += ["", f"### Workbook 5: cycle markers (`{sub}/cycle_markers.csv`)", ""] + _simple(cm, ["marker", "reading", "source", "date", "note"], [70, 70, 50, 12, 400])
        L += ["", f"### Workbook 6: last quarter's view and calls (`{sub}/last_quarter.csv`)", ""] + _simple(lq, ["item", "last_quarter_view", "call", "outcome", "source", "date", "note"], [40, 80, 20, 40, 40, 12, 80])
        L += ["", f"Excel copy for the manager: `cycles/{cycle}/subsectors/{p}/{sub}/{sub}_workbook.xlsx` (do not read it; it is the same data).", ""]

    L += [f"## {n}. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)", ""]
    L += _cards(cycle, p, g["holdings"])
    txt = "\n".join(L) + "\n"
    dest = config.cycle_dir(cycle) / "review" / "packs" / p / f"{group}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(txt, encoding="utf-8")
    return dest, len(txt)


def run(cycle, portfolios, group):
    plan = json.loads((config.cycle_dir(cycle) / "review" / "plan.json").read_text(encoding="utf-8"))
    out = []
    for p in portfolios or list(plan["portfolios"]):
        for g in plan["portfolios"][p]["groups"]:
            if group in ("", "all") or g == group:
                dest, n = build(cycle, p, g)
                out.append((p, g, dest, n))
    if not out:
        raise SystemExit(f"no review group matches --group {group!r} (see cycles/{cycle}/review/plan.json)")
    return out
