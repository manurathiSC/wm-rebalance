"""Stage 0c: freshness audit for every holding + watchlist name of every portfolio in the cycle.

S3 is primary and is checked by QUARTER FOLDER ({results_quarter}), never by date. DB is the fallback and is shown
beside it. A section is STALE when its as-of is before results_cutoff, MISSING when not found.
Outputs: cycles/<c>/stage0/freshness.csv (one row per stock x portfolio), stage0/portfolio_level.csv, stage0/freshness.md
"""
import csv
import datetime as dt
import json

from . import config, sources


def _d(x):
    if x in (None, ""):
        return None
    if isinstance(x, dt.datetime):
        return x.date()
    if isinstance(x, dt.date):
        return x
    try:
        return dt.date.fromisoformat(str(x)[:10])
    except ValueError:
        return None


def _flag(d, cutoff):
    d = _d(d)
    return "MISSING" if d is None else ("ok" if d >= cutoff else "STALE")


def roster(cycle, inp):
    """[(portfolio, ticker, role, weight, segment, last_rebalanced)] for holdings + watchlist."""
    reg = config.portfolios()
    out = []
    for p in inp["portfolios"]:
        held = sources.holdings(reg[p]["scid"])
        hs = {h["ticker"] for h in held}
        out += [(p, h["ticker"], "held", float(h["weight"] or 0), h["segment"], h["last_rebalanced"]) for h in held]
        lr = held[0]["last_rebalanced"] if held else None
        out += [(p, t, "watchlist", 0.0, "", lr) for t in (inp.get("watchlist") or {}).get(p) or [] if t not in hs]
    return out


def s3_status(t, q):
    """Per-source status for one ticker from S3 quarter folders."""
    r = {}
    keys = [k for k, _, _ in sources.s3_list(f"aiQSPanel_output/{t}/combined/") if k.endswith(".json")]
    latest = sorted(keys)[-1] if keys else None
    r["qs_as_of"] = latest.rsplit("score_", 1)[-1][:10] if latest else None
    r["qs_target_period"] = None
    if latest:
        try:
            doc = json.loads(sources.s3_get(latest))
            r["qs_target_period"] = doc.get("target_period")
            r["qs"] = doc.get("qs")
        except Exception as e:                      # noqa: BLE001 - show, don't stop the audit
            r["qs_target_period"] = f"read error {type(e).__name__}"
    cc = sources.s3_list(f"aiConcall_output/{t}/{q}/")
    r["concall_s3_files"] = len(cc)
    r["concall_s3_date"] = None
    meta = [k for k, _, _ in cc if k.split("/")[-1].startswith("TTMetaData")]
    if meta:
        try:
            m = json.loads(sources.s3_get(sorted(meta)[-1]))
            m = m[0] if isinstance(m, list) and m else m
            r["concall_s3_date"] = str(m.get("broadcast_time") or m.get("BroadcastTime") or "")[:10] or None
        except Exception:                           # noqa: BLE001
            pass
    if cc and not r["concall_s3_date"]:
        r["concall_s3_date"] = min(lm for _, _, lm in cc).date().isoformat()
    br = sources.s3_list(f"aiBrokerReport_output/{t}/{q}/")
    r["broker_s3_reports"] = sum(1 for k, _, _ in br if k.split("/")[-1].startswith("Metadata"))
    r["broker_s3_latest_upload"] = max(lm for _, _, lm in br).date().isoformat() if br else None
    pp = sources.s3_list(f"aiPPT_output/{t}/{q}/")
    r["ppt_s3_files"] = sum(1 for k, _, _ in pp if k.split("/")[-1].startswith("PPT_"))
    r["ppt_s3_upload"] = min(lm for _, _, lm in pp).date().isoformat() if pp else None
    return r


def db_status(tickers, q, since):
    n, fy = config.parse_quarter(q)
    fy_year = 2000 + fy
    cc = {r["ticker"]: r for r in sources.query(
        """select ticker, max(broadcast_time) as dt, count(*) as n from concall_data
           where ticker = any(%s) and fy_year=%s and fy_quarter=%s group by ticker""", (tickers, fy_year, n))}
    br = {r["ticker"]: r for r in sources.query(
        """select ticker, max(recommendation_date) as dt, count(*) as n from broker_report_documents
           where processing_status='completed' and ticker = any(%s) and recommendation_date >= %s group by ticker""",
        (tickers, since))}
    nw = {r["ticker"]: r for r in sources.query(
        "select ticker, max(date) as dt, count(*) as n from news_themes where ticker = any(%s) and date >= %s group by ticker",
        (tickers, since))}
    cm = {r["ticker"]: r for r in sources.query(
        "select ticker, max(created_at) as dt, count(*) as n from company_comment where ticker = any(%s) group by ticker",
        (tickers,))}
    return cc, br, nw, cm


def workbook_index(cycle):
    p = config.cycle_dir(cycle) / "data" / "workbook" / "stock_master.csv"
    if not p.exists():
        return None
    with open(p, encoding="utf-8") as fh:
        return {r["ticker"]: r for r in csv.DictReader(fh)}


def audit(cycle):
    inp = config.load_inputs(cycle)
    q = inp["results_quarter"]
    cutoff = _d(inp["results_cutoff"])
    reg = config.portfolios()
    ros = roster(cycle, inp)
    tickers = sorted({t for _, t, *_ in ros})
    since = min((_d(lr) for *_, lr in ros if lr), default=cutoff - dt.timedelta(days=90))
    wbi = workbook_index(cycle)
    s3s = {t: s3_status(t, q) for t in tickers}
    cc, br, nw, cm = db_status(tickers, q, since)

    rows = []
    for p, t, role, w, seg, lr in ros:
        s = s3s[t]; m = (wbi or {}).get(t)
        rank = m.get("mcap_rank_trading_universe") if m else None
        row = {
            "portfolio": p, "ticker": t, "role": role, "weight": round(w, 4), "segment": seg,
            "in_workbook": ("yes" if m else "NO") if wbi is not None else "workbook not extracted",
            "rank_trading": rank,
            "over_rank_cap": "YES" if rank and float(rank) > reg[p]["rank_cap"] else "",
            "dedicated_review": (m or {}).get("dedicated_review", ""), "review_trigger": (m or {}).get("review_trigger", ""),
            "qs_as_of": s["qs_as_of"], "qs": s.get("qs"), "qs_target_period": s["qs_target_period"],
            "qs_flag": _flag(s["qs_as_of"], cutoff) if s["qs_target_period"] in (q, None) else f"period {s['qs_target_period']}",
            "concall_s3_files": s["concall_s3_files"], "concall_s3_date": s["concall_s3_date"],
            "concall_flag": "ok" if s["concall_s3_files"] else ("MISSING (DB has it)" if t in cc else "MISSING"),
            "concall_db_date": _d(cc[t]["dt"]) if t in cc else None,
            "broker_s3_reports": s["broker_s3_reports"], "broker_s3_latest_upload": s["broker_s3_latest_upload"],
            "broker_db_reports_since_last_rebal": br.get(t, {}).get("n", 0),
            "broker_flag": "ok" if s["broker_s3_reports"] else ("MISSING (DB has it)" if t in br else "MISSING"),
            "ppt_s3_files": s["ppt_s3_files"], "ppt_s3_upload": s["ppt_s3_upload"],
            "ppt_flag": "ok" if s["ppt_s3_files"] else "MISSING",
            "news_since_last_rebal": nw.get(t, {}).get("n", 0), "news_latest": _d(nw[t]["dt"]) if t in nw else None,
            "manager_comments": cm.get(t, {}).get("n", 0), "manager_comment_latest": _d(cm[t]["dt"]) if t in cm else None,
        }
        rows.append(row)

    # portfolio level: last rebalance, benchmark freshness
    plev = []
    for p in inp["portfolios"]:
        bm = reg[p]["benchmark"]
        names = [bm["db_ticker"]] + ([bm["reference"]] if bm.get("reference") else [])
        for nm in names:
            r = sources.query("select max(date) as dt, count(*) as n from index_price_data where ticker=%s", (nm,))[0]
            lr = next((lr for pp, *_, lr in ros if pp == p), None)
            plev.append({"portfolio": p, "scid": reg[p]["scid"], "last_rebalanced": lr, "index": nm,
                         "index_latest": _d(r["dt"]), "index_rows": r["n"],
                         "index_flag": _flag(r["dt"], _d(inp["cutoff_date"]))})

    out = config.cycle_dir(cycle) / "stage0"
    out.mkdir(parents=True, exist_ok=True)
    for name, data in (("freshness.csv", rows), ("portfolio_level.csv", plev)):
        with open(out / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    md = summary_md(cycle, inp, rows, plev)
    (out / "freshness.md").write_text(md, encoding="utf-8")
    config.record_stage(cycle, "freshness", outputs="stage0/", stocks=len(tickers), rows=len(rows))
    return rows, plev, md


def summary_md(cycle, inp, rows, plev):
    q = inp["results_quarter"]
    L = [f"# Freshness audit {cycle} (results quarter {q}, results cut-off {inp['results_cutoff']}, run {config.today()})", ""]
    L += ["## Portfolio level", "", "| Portfolio | Last rebalance | Index | Latest | Flag |", "|---|---|---|---|---|"]
    L += [f"| {r['portfolio']} | {r['last_rebalanced']} | {r['index']} | {r['index_latest']} | {r['index_flag']} |" for r in plev]
    L += ["", "## Gaps per stock (only rows with something not ok)", "",
          "| Portfolio | Ticker | Role | Hard checks | QS | Concall | Broker | PPT |", "|---|---|---|---|---|---|---|---|"]
    n = 0
    for r in rows:
        bad = [r["qs_flag"], r["concall_flag"], r["broker_flag"], r["ppt_flag"]]
        if any(b != "ok" for b in bad) or r["dedicated_review"] or r["in_workbook"] == "NO" or r["over_rank_cap"]:
            n += 1
            hc = r["review_trigger"] or ("not in workbook" if r["in_workbook"] == "NO" else "")
            if r["over_rank_cap"]:
                hc = (hc + "; " if hc else "") + f"rank {r['rank_trading']} > cap"
            L.append(f"| {r['portfolio']} | {r['ticker']} | {r['role']} | {hc} | {r['qs_flag']} ({r['qs_as_of']}) | "
                     f"{r['concall_flag']} | {r['broker_flag']} ({r['broker_s3_reports']}) | {r['ppt_flag']} |")
    L += ["", f"{n} of {len(rows)} rows have a gap or a review trigger. Full table: `stage0/freshness.csv`."]
    return "\n".join(L) + "\n"
