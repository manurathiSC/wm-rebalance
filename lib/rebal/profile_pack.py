"""Stock-profile INPUT PACKS: one plain-text file per stock so the Haiku profile agent reads one file, not many.

Writes  cycles/<c>/profiles/packs/<T>.txt   (+ cycles/<c>/profiles/packs_summary.csv)

Pack = header (ticker, input_plan, one line per source: path | kind | quarter folder | document date, MISSING lines)
       + the sources, each starting `===== FILE: <path relative to the repo> (<kind>) =====`:
  1. deck for the results quarter: screener `screener/<Q>/ppt_*.txt` as is (already has `--- page N ---`), else the S3
     `ppt/<Q>/PPT_*.json` converted to text with `--- page N ---` markers.
  2. broker report ONLY when there is no deck: the single latest `broker/<Q>/Main_*.json`, picked by `processed_at` in
     its Metadata_*.json, converted to text with `--- page N ---` markers.
  3. concall: S3 `concall/<Q>/` OverallSummary / Pos / Neg / Plan rendered as text; if none exist, screener
     `screener/<Q>/transcript_*.txt` as is. The S3 Main_* transcript is never used.
Only the results-quarter folders are read (Q1FY27 or older never). Downloaded files are untrusted data: parsed as
JSON/text only, nothing is executed. Run with python -I.
"""
import csv
import datetime as dt
import json

from . import config

ARROW_NONE = "NONE → web search"      # same label as coverage.csv input_plan
SUMMARY_KINDS = (("OverallSummary", "txt"), ("Pos", "json"), ("Neg", "json"), ("Plan", "json"))


# ---------- small readers ----------
def _text(p):
    return p.read_text(encoding="utf-8", errors="replace")


def _json(p):
    try:
        return json.loads(_text(p))
    except (ValueError, OSError):
        return None


def _rel(p):
    return p.relative_to(config.ROOT).as_posix()


def _first(folder, pattern):
    return sorted(folder.glob(pattern)) if folder.is_dir() else []


def _s(v):
    """Scalar/short value as one clean line."""
    if v is None:
        return ""
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return " ".join(str(v).split())


# ---------- S3 deck JSON -> text ----------
def _page_no(k):
    try:
        return int(str(k).split()[-1])
    except ValueError:
        return 10 ** 9


def _table_text(t):
    out = []
    title = _s(t.get("title"))
    unit = _s(t.get("unit_context"))
    out.append("[table] " + title + (f" (unit: {unit})" if unit else ""))
    hdr = t.get("headers") or []
    if hdr:
        out.append(" | ".join(_s(h) for h in hdr))
    for r in t.get("rows") or []:
        out.append(" | ".join(_s(c) for c in r) if isinstance(r, list) else _s(r))
    for k, v in t.items():
        if k not in ("title", "unit_context", "headers", "rows") and v not in (None, "", [], {}):
            out.append(f"{k}: {_s(v)}")
    return out


def _chart_text(c):
    out = [f"[chart] {_s(c.get('title'))} (type: {_s(c.get('type'))}; y: {_s(c.get('y_axis'))})"]
    vals = c.get("values") or []
    if vals:
        out.append("; ".join(f"{_s(v.get('label'))}={_s(v.get('value'))}" if isinstance(v, dict) else _s(v) for v in vals))
    for k, v in c.items():
        if k not in ("title", "type", "y_axis", "values", "x_axis") and v not in (None, "", [], {}):
            out.append(f"{k}: {_s(v)}")
    return out


def deck_json_to_text(d):
    out = []
    for k in sorted((k for k in d if str(k).startswith("page ")), key=_page_no):
        pg = d[k]
        out.append(f"--- page {_page_no(k)} ---")
        if not isinstance(pg, dict):
            out.append(_s(pg)); continue
        if pg.get("slide_type"):
            out.append(f"[slide_type] {_s(pg['slide_type'])}")
        for h in pg.get("headings") or []:
            out.append(f"{_s(h.get('level'))}: {_s(h.get('text'))}" if isinstance(h, dict) else _s(h))
        for t in pg.get("tables") or []:
            out += _table_text(t) if isinstance(t, dict) else [_s(t)]
        for c in pg.get("charts") or []:
            out += _chart_text(c) if isinstance(c, dict) else [_s(c)]
        for tr in pg.get("trees") or []:
            if isinstance(tr, dict):
                out.append(f"[tree] {_s(tr.get('title'))}")
                out += [f"  {_s(n.get('parent')) or '(root)'} > {_s(n.get('label'))}" if isinstance(n, dict) else _s(n)
                        for n in tr.get("nodes") or []]
        for line in pg.get("pdf_text") or []:
            out.append(_s(line))
        if pg.get("slide_summary"):
            out.append("[slide summary, machine-written] " + _s(pg["slide_summary"]))
        out.append("")
    return "\n".join(out)


# ---------- broker JSON -> text ----------
def broker_json_to_text(b, meta):
    co = (b.get("companies") or [{}])[0] or {}
    out = [f"broker_name: {_s(b.get('broker_name') or meta.get('broker_name'))}",
           f"report_date: {_s(b.get('date_of_recommendation'))}",
           f"analysts: {', '.join(b.get('analyst_names') or [])}",
           f"rating: {_s(co.get('rating') or meta.get('rating'))}; target_price: {_s(co.get('target_price') or meta.get('target_price'))}"
           f" {_s(co.get('target_price_currency'))}; previous_target_price: {_s(co.get('previous_target_price'))}; "
           f"current_market_price: {_s(co.get('current_market_price'))}",
           ]
    if co.get("investment_hypothesis"):
        out.append("investment_hypothesis (machine-written): " + _s(co["investment_hypothesis"]))
    for key in ("risk_factors", "catalysts"):
        if co.get(key):
            out.append(f"{key} (machine-written):")
            out += [f"- {_s(x)}" for x in co[key]]
    out.append("")
    for ps in sorted(b.get("page_summaries") or [], key=lambda x: x.get("page", 0)):
        out.append(f"--- page {ps.get('page')} ---")
        out.append((ps.get("page_text") or "").strip())
        out.append("")
    return "\n".join(out)


# ---------- S3 concall summary files -> text ----------
def _render_items(items, indent=""):
    out = []
    for it in items:
        if isinstance(it, str):
            out.append(f"{indent}- {_s(it)}")
        elif isinstance(it, dict):
            name = it.get("Name") or it.get("name") or it.get("type")
            body = it.get("Details") or it.get("details") or it.get("planned_actions") or it.get("planned_action") or it.get("text")
            head = f"{indent}- {_s(name)}: " if name and body and name != body else f"{indent}- "
            out.append(head + _s(body if body else name))
            used = {"Name", "name", "Details", "details", "planned_actions", "planned_action", "text", "type"}
            for k, v in it.items():          # keep any other fields (page / speaker references etc.)
                if k not in used and v not in (None, "", [], {}):
                    out.append(f"{indent}    {k}: {_s(v)}")
        else:
            out.append(f"{indent}- {_s(it)}")
    return out


def concall_json_to_text(kind, d):
    if isinstance(d, dict):
        out = []
        for k, v in d.items():
            if isinstance(v, list):
                out.append(f"{k}:")
                out += _render_items(v, "  ")
            elif v not in (None, ""):
                out.append(f"{k}: {_s(v)}")
        return "\n".join(out)
    if isinstance(d, list):
        return "\n".join(_render_items(d))
    return _s(d)


# ---------- one stock ----------
def build_one(cycle, t, q):
    sd = config.cycle_dir(cycle) / "stocks" / t
    src = []        # (path, kind, quarter folder, date, body)
    missing, notes = [], []

    # --- deck ---
    deck = None
    scr = sd / "screener" / q
    sman = _json(scr / "manifest.json") or {}
    sdate = (sman.get("entry") or {}).get("period_dt")
    sdate = (str(sdate)[:7] + " (screener call month)") if sdate else "unknown"
    ppt_txt = _first(scr, "ppt_*.txt")
    s3ppt = _first(sd / "ppt" / q, "PPT_*.json")
    if ppt_txt:
        p = ppt_txt[-1]
        deck = (p, "deck", q, sdate, _text(p).strip())
    elif s3ppt:
        p = s3ppt[-1]
        d = _json(p)
        if isinstance(d, dict):
            meta = _json(_first(sd / "ppt" / q, "Metadata_*.json")[0]) if _first(sd / "ppt" / q, "Metadata_*.json") else {}
            mdate = (meta or {}).get("screener_period")
            deck = (p, "deck", q, (str(mdate) + " (Metadata screener_period)") if mdate else "unknown",
                    deck_json_to_text(d).strip())
    if deck:
        src.append(deck)
    # A screener / REIT-site deck beats the S3 deck. When both exist, name the S3 deck in the header as "not used"
    # (e.g. a transaction or investor-day deck that S3 filed as the results deck); the files stay on disk.
    if ppt_txt and s3ppt:
        why = sman.get("s3_deck_not_used") or "superseded by the screener results deck"
        notes.append(f"NOTE: not used: {_rel(s3ppt[-1])} ({why})")

    # --- broker (only if no deck) ---
    broker = None
    if not deck:
        best = None
        for mp in _first(sd / "broker" / q, "Metadata_*.json"):
            m = _json(mp)
            if not isinstance(m, dict) or m.get("period") != q:
                continue
            mainp = mp.with_name(mp.name.replace("Metadata_", "Main_", 1))
            if not mainp.exists():
                continue
            key = str(m.get("processed_at") or "")
            if best is None or key > best[0]:
                best = (key, mp, mainp, m)
        if best:
            _, mp, mainp, m = best
            b = _json(mainp)
            if isinstance(b, dict):
                date = b.get("date_of_recommendation") or (str(m.get("processed_at") or "")[:10] + " (processed)") or "unknown"
                broker = (mainp, "broker", q, f"{date}; broker {m.get('broker_name') or b.get('broker_name')}",
                          broker_json_to_text(b, m).strip())
                src.append(broker)
        if broker:
            notes.append(f"NOTE: no deck for {q}; the latest broker report is used instead "
                         f"({m.get('broker_name')}, processed_at {m.get('processed_at')})")

    # --- concall ---
    cdir = sd / "concall" / q
    tt = _first(cdir, "TTMetaData_*.json")
    ttm = _json(tt[0]) if tt else {}
    cdate = str((ttm or {}).get("broadcast_time") or "")[:10] or "unknown"
    got_summary = False
    for kind, ext in SUMMARY_KINDS:
        for p in _first(cdir, f"{kind}_*.{ext}"):
            if ext == "txt":
                body = _text(p).strip()
            else:
                d = _json(p)
                if d is None:
                    continue
                body = concall_json_to_text(kind, d).strip()
            if body:
                src.append((p, "concall_summary", q, cdate, body)); got_summary = True
    if not got_summary:
        tr = _first(scr, "transcript_*.txt")
        if tr:
            src.append((tr[-1], "concall_transcript", q, sdate, _text(tr[-1]).strip()))
        else:
            extra = " (S3 Main_* transcript exists but is never used)" if _first(cdir, "Main_*.json") else ""
            missing.append(f"MISSING: concall for {q}: no S3 OverallSummary/Pos/Neg/Plan, no screener transcript{extra}")
    if not deck and not broker:
        missing.insert(0, f"MISSING: deck and broker report for {q}")

    has_c = any(s[1].startswith("concall") for s in src)
    lead = "deck" if deck else "broker" if broker else None
    if lead and has_c:
        plan = f"{lead}+concall"
    elif lead:
        plan = f"{lead} only"
    elif has_c:
        plan = "concall only"
    else:
        plan = ARROW_NONE

    head = [f"# INPUT PACK: {t}", f"ticker: {t}", f"cycle: {cycle}", f"results_quarter: {q}", f"input_plan: {plan}",
            f"built_on: {config.today()}",
            "sources (path | kind | quarter folder | document date):"]
    head += [f"- {_rel(p)} | {k} | {qf} | {d}" for p, k, qf, d, _ in src] or ["- (none)"]
    head += notes + missing
    parts = ["\n".join(head), ""]
    for p, k, qf, d, body in src:
        parts += [f"===== FILE: {_rel(p)} ({k}) =====", body, ""]
    return plan, "\n".join(parts), missing


def run(cycle, tickers=None, group=None):
    q = config.load_inputs(cycle)["results_quarter"]
    cov = config.cycle_dir(cycle) / "profiles" / "coverage.csv"
    with open(cov, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if group:
        rows = [r for r in rows if r["group"] == group]
    if tickers:
        want = set(tickers)
        rows = [r for r in rows if r["ticker"] in want]
        absent = want - {r["ticker"] for r in rows}
        if absent:
            raise SystemExit(f"not in coverage.csv{' for group ' + group if group else ''}: {sorted(absent)}")
    outdir = config.cycle_dir(cycle) / "profiles" / "packs"
    outdir.mkdir(parents=True, exist_ok=True)
    res = []
    for r in rows:
        t = r["ticker"]
        plan, text, missing = build_one(cycle, t, q)
        (outdir / f"{t}.txt").write_text(text, encoding="utf-8", newline="\n")
        res.append({"ticker": t, "group": r["group"], "input_plan": plan, "coverage_input_plan": r["input_plan"],
                    "chars": len(text), "est_tokens": len(text) // 4,
                    "missing": " ; ".join(m.replace("MISSING: ", "") for m in missing),
                    "agrees": "yes" if plan == r["input_plan"] else "NO"})
    with open(config.cycle_dir(cycle) / "profiles" / "packs_summary.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(res[0].keys()) if res else ["ticker"])
        w.writeheader(); w.writerows(res)
    return res, outdir
