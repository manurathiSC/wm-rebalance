"""Map step 10: the sub-sector workbook. One folder per Infra sub-sector / AI & DC layer:

  cycles/<c>/subsectors/<p>/<sub>/  peer_table.csv  peer_pnl.csv  valuation.csv  macro.csv  cycle_markers.csv
                                    last_quarter.csv  <sub>_workbook.xlsx (new file, openpyxl; never an .xlsm)
  cycles/<c>/subsectors/index.csv

Reads only files on disk (no DB, no web): kpi_values.csv (may be missing), per-stock quarterly.csv or the frozen
screener page, valuation_metrics.csv, candidate_status.csv, the profiles (read-only) and the sector config.
macro.csv is never fetched here: rows are written empty with note "to fetch"; rows already filled (this or an
earlier cycle) are kept, so a re-run never wipes fetched values.
"""
import csv
import re
import statistics
from pathlib import Path

from . import config

PORTFOLIOS = ("infra", "ai_dc")
KPI_COLS = ["ticker", "kpi_id", "period", "value", "unit", "basis", "guidance_value", "guidance_period",
            "source_file", "page", "source_date", "method", "status", "note"]
MEMBER_COLS = ["portfolio", "subsector", "ticker", "name", "held_status", "banner"]
PNL_COLS = ["period", "period_end", "revenue_cr", "ebitda_cr", "pat_cr", "ebitda_margin_pct", "pat_margin_pct",
            "basis", "source", "pulled_on"]
VAL_COLS = ["metric_id", "value", "unit", "status", "basis", "source", "date", "note"]
MACRO_COLS = ["indicator", "value", "unit", "period", "source", "url", "fetched_on", "note"]
MARKER_COLS = ["marker", "reading", "source", "date", "note"]
LAST_COLS = ["item", "last_quarter_view", "call", "outcome", "source", "date", "note"]
# Peer-range outliers (manager OK 2026-12-12, runbook R1): a value beyond 1.5 x IQR from the quartiles is marked, never deleted.
# Ranges with fewer than OUTLIER_MIN_N peers are not trimmed, only labelled. Ranges are context only, never a mark.
OUTLIER_K = 1.5
OUTLIER_MIN_N = 5


def _read(p):
    p = Path(p)
    if not p.exists():
        return []
    with open(p, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def _write(p, cols, rows):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------- inputs
def _profiles():
    """ticker -> profile dict (read-only)."""
    out = {}
    for f in sorted((config.CONFIG / "stock_profiles").glob("*.yaml")):
        try:
            d = config.load_yaml(f) or {}
        except Exception:
            continue
        out[f.stem] = d
    return out


def _shared_ids(members, profiles, cfg_kpis):
    ids = []
    for t in members:
        for k in (profiles.get(t, {}).get("kpis") or []):
            if isinstance(k, dict) and k.get("kind") == "shared" and k.get("id") and k["id"] not in ids:
                ids.append(k["id"])
    for k in cfg_kpis or []:                    # a sector-config KPI that carries an id (kind: shared) counts too
        if isinstance(k, dict) and k.get("id") and k.get("kind", "shared") == "shared" and k["id"] not in ids:
            ids.append(k["id"])
    return ids


def _quarters(cycle, t):
    """Last 8 quarters of the stock's P&L: stocks/<T>/quarterly.csv, else its frozen screener page. Rs crore."""
    d = config.cycle_dir(cycle) / "stocks" / t
    rows = _read(d / "quarterly.csv")
    src = f"stocks/{t}/quarterly.csv (screener.in)"
    if not rows and (d / "screener" / "page.html").exists():
        try:
            from . import screener
            html = (d / "screener" / "page.html").read_text(encoding="utf-8", errors="replace")
            q = screener.quarterly_from_html(html)
            n = screener.continuous_tail(q)
            rows = q[-n:] if n else []
            meta = {}
            pj = d / "screener" / "page.json"
            if pj.exists():
                import json
                meta = json.loads(pj.read_text(encoding="utf-8"))
            for r in rows:
                r.setdefault("source_url", meta.get("url", ""))
                r.setdefault("basis", meta.get("basis", ""))
                r.setdefault("pulled_on", meta.get("fetched_on", ""))
            src = f"stocks/{t}/screener/page.html (frozen screener.in page)"
        except Exception:
            rows = []
    out = []
    for r in rows[-8:]:
        sales, op, np_ = _num(r.get("Sales")), _num(r.get("Operating Profit")), _num(r.get("Net Profit"))
        out.append({
            "period": r.get("period", ""), "period_end": r.get("period_end", ""),
            "revenue_cr": sales, "ebitda_cr": op, "pat_cr": np_,
            "ebitda_margin_pct": round(op / sales * 100, 1) if sales and op is not None else "",
            "pat_margin_pct": round(np_ / sales * 100, 1) if sales and np_ is not None else "",
            "basis": r.get("basis", ""), "source": r.get("source_url") or src, "pulled_on": r.get("pulled_on", ""),
        })
    return out


def _note_markers(portfolio, sub):
    """Bullets of section 3 'The cycle' of the sub-sector note -> (marker, text)."""
    p = config.CONFIG / "subsector_notes" / portfolio / f"{sub}.md"
    if not p.exists():
        return None, []
    lines = p.read_text(encoding="utf-8").splitlines()
    out, on = [], False
    for ln in lines:
        if re.match(r"^##\s+3\b", ln):
            on = True
            continue
        if on and ln.startswith("## "):
            break
        if on and ln.lstrip().startswith("- "):
            txt = ln.lstrip()[2:].strip()
            label, sep, rest = txt.partition(":")
            if sep and len(label) <= 60:
                out.append((label.strip(), rest.strip()))
            else:
                out.append((txt[:60].rstrip(), txt))
    return f"config/subsector_notes/{portfolio}/{sub}.md section 3", out


# ---------------------------------------------------------------- the six parts
def _valuation(members, status_of, vrows, holding, p_sub):
    by = {}
    order = []
    for r in vrows:
        if r["metric_id"] not in order:
            order.append(r["metric_id"])
        by[(r["ticker"], r["metric_id"])] = r
    rows, summary = [], []
    for m in order:
        vals = []
        for t in members:
            r = by.get((t, m))
            base = {**p_sub, "ticker": t, "name": status_of[t]["name"], "held_status": status_of[t]["status"],
                    "banner": status_of[t]["banner"], "metric_id": m, "row_type": "member",
                    "valued_in_parts": "valued in parts" if t in holding else "", "n": ""}
            if r is None:
                rows.append({**base, "status": "not_found", "note": "no row in valuation_metrics.csv", "in_range": "no"})
                continue
            use = r["status"] == "ok" and t not in holding and _num(r["value"]) is not None
            rows.append({**base, **{k: r.get(k, "") for k in VAL_COLS}, "in_range": "yes" if use else "no", "outlier": ""})
            if use:
                vals.append((t, float(r["value"])))
        unit = next((r["unit"] for r in rows if r["metric_id"] == m and r.get("unit")), "")
        out_t, trimmed, rng_note = _outliers(vals)
        for r in rows:
            if r["metric_id"] == m and r["ticker"] in out_t:
                r["outlier"] = "yes"
        xs = [v for _, v in vals]
        base_note = "members with status ok, holding companies excluded"
        few = bool(vals) and len(vals) < OUTLIER_MIN_N
        for kind, fn, data in (("median", statistics.median, xs), ("min", min, xs), ("max", max, xs),
                               ("trimmed_min", min, trimmed), ("trimmed_max", max, trimmed)):
            is_trim = kind.startswith("trimmed")
            if is_trim and few:
                summary.append({**p_sub, "ticker": kind.upper(), "metric_id": m, "row_type": kind, "unit": unit,
                                "value": "", "n": len(vals), "status": "too_few_peers", "note": rng_note})
                continue
            summary.append({**p_sub, "ticker": kind.upper(), "metric_id": m, "row_type": kind, "unit": unit,
                            "value": round(fn(data), 2) if data else "", "n": len(data),
                            "status": "ok" if data else "not_found",
                            "note": base_note + ("; outliers left out" if is_trim else "; full range, outliers included")})
        summary.append({**p_sub, "ticker": "OUTLIERS", "metric_id": m, "row_type": "outliers", "unit": unit,
                        "value": " ".join(sorted(out_t)), "n": len(out_t),
                        "status": "too_few_peers" if few else ("ok" if vals else "not_found"), "note": rng_note})
    return rows + summary


def _outliers(vals):
    """vals: [(ticker, value)]. Returns (outlier tickers, values kept for the trimmed range, note).
    Tukey fences: below Q1 - 1.5 IQR or above Q3 + 1.5 IQR (quartiles by the inclusive method). Fewer than
    OUTLIER_MIN_N values: nothing is trimmed and the range is labelled 'too few peers'."""
    xs = [v for _, v in vals]
    if not xs:
        return set(), [], "no values"
    if len(xs) < OUTLIER_MIN_N:
        return set(), xs, f"too few peers (n={len(xs)} < {OUTLIER_MIN_N}): range not trimmed"
    q1, _, q3 = statistics.quantiles(xs, n=4, method="inclusive")
    lo, hi = q1 - OUTLIER_K * (q3 - q1), q3 + OUTLIER_K * (q3 - q1)
    out = {t for t, v in vals if v < lo or v > hi}
    kept = [v for t, v in vals if t not in out]
    return out, kept, (f"outside {OUTLIER_K} x IQR from the quartiles (Q1 {q1:.2f}, Q3 {q3:.2f}; fences {lo:.2f} to {hi:.2f}); "
                       "marked, not deleted; context only, never a mark")


def _macro(cycle, portfolio, sub, indicators):
    mine = config.cycle_dir(cycle) / "subsectors" / portfolio / sub / "macro.csv"
    existing = _read(mine)
    rows = [{k: r.get(k, "") for k in MACRO_COLS} for r in existing]
    have = {r["indicator"] for r in rows}
    for ind in indicators:
        if ind not in have:
            rows.append({"indicator": ind, "note": "to fetch"})
    seen = {tuple(r.get(k, "") for k in MACRO_COLS) for r in rows}
    for f in sorted(config.CYCLES.glob(f"*/subsectors/{portfolio}/{sub}/macro.csv")):   # history from earlier cycles
        if f.resolve() == mine.resolve() or f.parts[-5] >= cycle:
            continue
        for r in _read(f):
            if (r.get("value") or "").strip():
                row = {k: r.get(k, "") for k in MACRO_COLS}
                key = tuple(row.values())
                if key not in seen:
                    seen.add(key)
                    row["note"] = (row["note"] + " " if row["note"] else "") + f"[history from {f.parts[-5]}]"
                    rows.append(row)
    return rows


def _median_rows(pnl_by, members):
    """Computed cycle markers from the peer P&L: medians over members on the latest quarter label most of them share."""
    latest = {t: pnl_by[t][-1] for t in members if pnl_by.get(t)}
    if not latest:
        return []
    from collections import Counter
    lab = Counter(r["period"] for r in latest.values()).most_common(1)[0][0]
    opm_now, opm_ago, sales_yoy, pat_yoy, dates = [], [], [], [], []
    for t in members:
        q = pnl_by.get(t) or []
        if not q or q[-1]["period"] != lab:
            continue
        dates.append(q[-1]["pulled_on"])
        yr = q[-5] if len(q) >= 5 else None
        if q[-1]["ebitda_margin_pct"] != "":
            opm_now.append(q[-1]["ebitda_margin_pct"])
        if yr:
            if yr["ebitda_margin_pct"] != "":
                opm_ago.append(yr["ebitda_margin_pct"])
            if yr["revenue_cr"] and q[-1]["revenue_cr"] is not None and yr["revenue_cr"] > 0:
                sales_yoy.append((q[-1]["revenue_cr"] / yr["revenue_cr"] - 1) * 100)
            if yr["pat_cr"] and q[-1]["pat_cr"] is not None and yr["pat_cr"] > 0:
                pat_yoy.append((q[-1]["pat_cr"] / yr["pat_cr"] - 1) * 100)
    d = max(dates) if dates else ""

    def med(xs, label, unit):
        return {"marker": label, "reading": f"{statistics.median(xs):.1f} {unit} (n={len(xs)}, {lab})" if xs else "",
                "source": "peer_pnl.csv (screener.in quarterly)", "date": d,
                "note": "computed by code over members reporting " + lab}
    return [med(opm_now, "Peer median EBITDA margin, latest quarter", "%"),
            med(opm_ago, "Peer median EBITDA margin, same quarter a year ago", "%"),
            med(sales_yoy, "Peer median revenue growth YoY, latest quarter", "%"),
            med(pat_yoy, "Peer median PAT growth YoY, latest quarter (members with positive PAT a year ago)", "%")]


# ---------------------------------------------------------------- excel
NUMERIC = ("value", "revenue_cr", "ebitda_cr", "pat_cr", "ebitda_margin_pct", "pat_margin_pct", "n", "guidance_value")


def _cell(v, col):
    if v is None:
        return ""
    return _num(v) if col in NUMERIC and _num(v) is not None else v


def _xlsx(path, parts):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    from openpyxl.utils import get_column_letter
    assert path.suffix == ".xlsx"
    wb = Workbook()
    wb.remove(wb.active)
    for name, (cols, rows) in parts.items():
        ws = wb.create_sheet(name[:31])
        ws.append(cols)
        for c in ws[1]:
            c.font = Font(bold=True)
        for r in rows:
            ws.append([_cell(r.get(c), c) for c in cols])
        ws.freeze_panes = "A2"
        for i, c in enumerate(cols, 1):
            w = max([len(str(c))] + [len(str(r.get(c, ""))) for r in rows[:200]])
            ws.column_dimensions[get_column_letter(i)].width = min(max(w + 2, 10), 60)
    wb.save(path)


# ---------------------------------------------------------------- run
def run(cycle, portfolios=None, subsectors=None):
    prof = _profiles()
    kv = _read(config.cycle_dir(cycle) / "data" / "kpi" / "kpi_values.csv")
    kv_found = (config.cycle_dir(cycle) / "data" / "kpi" / "kpi_values.csv").exists()
    vrows = _read(config.cycle_dir(cycle) / "data" / "valuation" / "valuation_metrics.csv")
    # P3a (2026-12-12): every profile with holding_company: true is shown but kept out of every range.
    holding = {t for t, d in prof.items() if d.get("holding_company") is True}
    index, pnl_cache = [], {}
    for pk in portfolios or PORTFOLIOS:
        pcfg = config.portfolios()[pk]
        sec = config.sector(pk)
        subs = sec.get("subsectors") or sec.get("layers")
        uni = _read(config.ROOT / pcfg["folder"] / "universe.csv")
        cs = {r["ticker"]: r for r in _read(config.cycle_dir(cycle) / "stage1" / pk / "candidate_status.csv")}
        for sub, scfg in subs.items():
            if subsectors and sub not in subsectors:
                continue
            ms = [r for r in uni if r["subsector"] == sub]
            members = sorted(r["ticker"] for r in ms)
            names = {r["ticker"]: r["name"] for r in ms}
            st = {t: {"status": (cs.get(t) or {}).get("status", "not in candidate_status"),
                      "banner": (cs.get(t) or {}).get("banner", ""), "name": names[t]} for t in members}
            held = [t for t in members if st[t]["status"] == "held"]
            p_sub = {"portfolio": pk, "subsector": sub}
            mem = lambda t: {**p_sub, "ticker": t, "name": st[t]["name"], "held_status": st[t]["status"], "banner": st[t]["banner"]}
            out = config.cycle_dir(cycle) / "subsectors" / pk / sub

            # 1 peer table
            ids = _shared_ids(members, prof, scfg.get("kpis"))
            peer = [{**mem(r["ticker"]), **{k: r.get(k, "") for k in KPI_COLS[1:]}}
                    for r in kv if r["ticker"] in st and r["kpi_id"] in ids]
            peer.sort(key=lambda r: (r["kpi_id"], r["ticker"]))
            pcols = MEMBER_COLS + KPI_COLS[1:]
            # 2 peer P&L
            pnl, pnl_by = [], {}
            for t in members:
                if t not in pnl_cache:
                    pnl_cache[t] = _quarters(cycle, t)
                pnl_by[t] = pnl_cache[t]
                pnl += [{**mem(t), **q} for q in pnl_by[t]]
            ncols = MEMBER_COLS + PNL_COLS
            # 3 valuation
            val = _valuation(members, st, vrows, holding, p_sub)
            vcols = ["portfolio", "subsector", "ticker", "name", "held_status", "banner", "metric_id", "row_type", "value",
                     "unit", "status", "n", "valued_in_parts", "in_range", "outlier", "basis", "source", "date", "note"]
            # 4 macro
            macro = _macro(cycle, pk, sub, scfg.get("macro") or [])
            # 5 cycle markers
            src, bullets = _note_markers(pk, sub)
            markers = [{"marker": a, "reading": "", "source": src, "date": "", "note": b} for a, b in bullets]
            if src is None:
                markers.append({"marker": "(sub-sector note not found)", "note": f"config/subsector_notes/{pk}/{sub}.md"})
            markers += _median_rows(pnl_by, members)
            # 6 last quarter
            last = [{"note": "setup quarter"}]

            _write(out / "peer_table.csv", pcols, peer)
            _write(out / "peer_pnl.csv", ncols, pnl)
            _write(out / "valuation.csv", vcols, val)
            _write(out / "macro.csv", MACRO_COLS, macro)
            _write(out / "cycle_markers.csv", MARKER_COLS, markers)
            _write(out / "last_quarter.csv", LAST_COLS, last)
            _xlsx(out / f"{sub}_workbook.xlsx", {
                "peer_table": (pcols, peer), "peer_pnl": (ncols, pnl), "valuation": (vcols, val),
                "macro": (MACRO_COLS, macro), "cycle_markers": (MARKER_COLS, markers), "last_quarter": (LAST_COLS, last)})
            index.append({"portfolio": pk, "subsector": sub, "members": len(members), "holdings": len(held),
                          "holding_tickers": " ".join(held), "shared_kpi_ids": len(ids), "peer_table_rows": len(peer),
                          "peer_pnl_rows": len(pnl), "valuation_rows": len(val), "macro_rows": len(macro),
                          "cycle_marker_rows": len(markers), "last_quarter_rows": len(last),
                          "workbook": f"{pk}/{sub}/{sub}_workbook.xlsx"})
    icols = list(index[0]) if index else []
    ip = config.cycle_dir(cycle) / "subsectors" / "index.csv"
    if portfolios or subsectors:       # partial run: merge into the existing index
        old = [r for r in _read(ip) if (r["portfolio"], r["subsector"]) not in {(i["portfolio"], i["subsector"]) for i in index}]
        index = sorted(old + index, key=lambda r: (r["portfolio"], r["subsector"]))
    if index:
        _write(ip, icols, index)
    config.record_stage(cycle, "subsector_workbook", subsectors=len(index), kpi_values_found=kv_found,
                        kpi_values_rows=len(kv), outputs=f"subsectors/<p>/<sub>/ (6 CSVs + xlsx), subsectors/index.csv",
                        note="macro.csv rows are 'to fetch' (no web in this build)")
    return index
