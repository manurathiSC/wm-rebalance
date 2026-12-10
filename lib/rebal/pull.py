"""Stage 2: freeze every source locally, one shared folder per stock (overlap names are pulled once).

cycles/<c>/stocks/<TICKER>/
  qs/combined/score_<as_of>.json        latest + previous combined QS
  qs/{concall,broker}/<Q>/...           QS parts for the results quarter
  concall/<Q>/, concall/<prevQ>/        S3 aiConcall_output quarter folders (summary, Pos, Neg, Plan, Exec, Main, meta)
  broker/<Q>/,  broker/<prevQ>/         S3 aiBrokerReport_output quarter folders (Metadata, Main)
  broker/UNKNOWN/                       reports the pipeline could not tag with a period (check the date inside)
  ppt/<Q>/,     ppt/<prevQ>/            S3 aiPPT_output quarter folders (cost_* files skipped)
  db_concall_<Q>.json                   DB fallback, only when the S3 concall folder for <Q> is empty
  db_broker_since_<date>.json           DB fallback, only when the S3 broker folder for <Q> is empty
  news_since_<date>.json                DB news_themes since the last rebalance (the only date-filtered source)
  comments.json                         DB company_comment (manager comments; read-only)
  manifest.json                         what was pulled, from where, sizes, gaps, pulled_on
Files already on disk are kept (frozen) unless --refresh.
"""
import concurrent.futures as cf
import csv
import datetime as dt
import json

from . import config, freshness, sources

SKIP_PREFIX = ("cost_",)


def _json_default(o):
    return o.isoformat() if hasattr(o, "isoformat") else str(o)


def _mirror(prefix, dest, refresh, files):
    """Download every object under an S3 prefix into dest (relative layout kept). Returns (n, bytes)."""
    objs = [(k, s) for k, s, _ in sources.s3_list(prefix) if not k.rsplit("/", 1)[-1].startswith(SKIP_PREFIX)]
    n = b = 0
    for k, size in objs:
        p = dest / k[len(prefix):]
        if p.exists() and not refresh and p.stat().st_size == size:
            files.append({"key": k, "bytes": size, "status": "kept"}); n += 1; b += size; continue
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(sources.s3_get(k))
        files.append({"key": k, "bytes": size, "status": "downloaded"}); n += 1; b += size
    return n, b


def pull_stock(cycle, t, q, since, refresh=False):
    base = config.cycle_dir(cycle) / "stocks" / t
    base.mkdir(parents=True, exist_ok=True)
    pq = config.prev_quarter(q)
    files, sec, gaps = [], {}, []

    # QS combined: latest + previous
    keys = sorted(k for k, _, _ in sources.s3_list(f"aiQSPanel_output/{t}/combined/") if k.endswith(".json"))
    for k in keys[-2:]:
        p = base / "qs" / "combined" / k.rsplit("/", 1)[-1]
        if not p.exists() or refresh:
            p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(sources.s3_get(k))
        files.append({"key": k, "bytes": p.stat().st_size, "status": "kept/downloaded"})
    sec["qs_combined"] = [k.rsplit("score_", 1)[-1][:10] for k in keys[-2:]]
    if not keys:
        gaps.append("qs: no combined score in S3")
    for part in ("concall", "broker"):
        sec[f"qs_{part}_{q}"] = _mirror(f"aiQSPanel_output/{t}/{part}/{q}/", base / "qs" / part / q, refresh, files)[0]

    for name, root in (("concall", "aiConcall_output"), ("broker", "aiBrokerReport_output"), ("ppt", "aiPPT_output")):
        for qq in (q, pq):
            sec[f"{name}_{qq}"] = _mirror(f"{root}/{t}/{qq}/", base / name / qq, refresh, files)[0]
        if not sec[f"{name}_{q}"]:
            gaps.append(f"{name}: S3 folder {root}/{t}/{q}/ empty")
    # broker reports whose period could not be tagged sit in UNKNOWN/; freeze them too (the agent checks the date inside)
    sec["broker_UNKNOWN"] = _mirror(f"aiBrokerReport_output/{t}/UNKNOWN/", base / "broker" / "UNKNOWN", refresh, files)[0]

    # DB fallbacks
    n, fy = config.parse_quarter(q)
    if not sec[f"concall_{q}"]:
        rows = sources.query("""select ann_id, fy_period, broadcast_time, description, summary, possum, negsum
                                from concall_data where ticker=%s and fy_year=%s and fy_quarter=%s order by broadcast_time""",
                             (t, 2000 + fy, n))
        if rows:
            (base / f"db_concall_{q}.json").write_text(json.dumps(rows, default=_json_default, indent=1), encoding="utf-8")
        sec[f"db_concall_{q}"] = len(rows)
        gaps.append(f"concall: DB fallback rows {len(rows)}")
    if not sec[f"broker_{q}"]:
        docs = sources.query("""select doc_id, broker_name, recommendation_date, period, rating, target_price,
                                       previous_target_price, current_market_price
                                from broker_report_documents where processing_status='completed' and ticker=%s
                                and recommendation_date >= %s order by recommendation_date""", (t, since))
        for d in docs:
            d["content"] = sources.query("""select content_order, page_start, page_end, title, body, numeric_highlights
                                            from broker_report_content where doc_id=%s order by content_order""", (d["doc_id"],))
        if docs:
            (base / f"db_broker_since_{since}.json").write_text(json.dumps(docs, default=_json_default, indent=1), encoding="utf-8")
        sec["db_broker_docs"] = len(docs)
        gaps.append(f"broker: DB fallback docs {len(docs)}")

    news = sources.query("""select id, date, theme_name, theme_details, positive, negative, neutral from news_themes
                            where ticker=%s and date >= %s order by date""", (t, since))
    (base / f"news_since_{since}.json").write_text(json.dumps(news, default=_json_default, indent=1), encoding="utf-8")
    sec["news"] = len(news)
    com = sources.query("select id, scid, author, created_at, body from company_comment where ticker=%s order by created_at", (t,))
    (base / "comments.json").write_text(json.dumps(com, default=_json_default, indent=1), encoding="utf-8")
    sec["comments"] = len(com)

    man = {"ticker": t, "cycle": cycle, "results_quarter": q, "prev_quarter": pq, "news_since": str(since),
           "pulled_on": config.today(), "sections": sec, "gaps": gaps, "files": files}
    (base / "manifest.json").write_text(json.dumps(man, indent=1, default=_json_default), encoding="utf-8")
    return man


def pull(cycle, extra=(), refresh=False, workers=8):
    inp = config.load_inputs(cycle)
    q = inp["results_quarter"]
    ros = freshness.roster(cycle, inp)
    since_by = {}
    for p, t, role, *_ , lr in ros:
        d = lr or (dt.date.fromisoformat(str(inp["results_cutoff"])) - dt.timedelta(days=90))
        since_by[t] = min(since_by.get(t, d), d)
    default_since = min(since_by.values()) if since_by else dt.date.fromisoformat(str(inp["results_cutoff"]))
    for t in extra:
        since_by.setdefault(t, default_since)
    tickers = sorted(since_by)
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(pull_stock, cycle, t, q, since_by[t], refresh): t for t in tickers}
        mans = {}
        for f in cf.as_completed(futs):
            t = futs[f]
            try:
                mans[t] = f.result()
            except Exception as e:                  # noqa: BLE001 - one stock failing must not stop the rest
                mans[t] = {"ticker": t, "error": f"{type(e).__name__}: {e}"}
            m = mans[t]
            print(t, "ERROR " + m["error"] if "error" in m else f"{len(m['files'])} files, gaps: {m['gaps'] or '-'}", flush=True)
    out = config.cycle_dir(cycle) / "stage2"
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for t in tickers:
        m = mans[t]
        rows.append({"ticker": t, "error": m.get("error", ""), "files": len(m.get("files", [])),
                     **{k: v for k, v in (m.get("sections") or {}).items()}, "gaps": "; ".join(m.get("gaps", []))})
    keys = []
    for r in rows:
        keys += [k for k in r if k not in keys]
    with open(out / "pull_summary.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
    errs = [r["ticker"] for r in rows if r["error"]]
    config.record_stage(cycle, "pull", stocks=len(tickers), errors=errs, outputs="stocks/, stage2/pull_summary.csv")
    return rows
