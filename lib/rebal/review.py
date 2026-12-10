"""Stages 6-10 plumbing: the files the review agents read and the code steps around them.

review-plan  cycles/<c>/review/plan.json: per portfolio its review groups (sub-sectors, holdings, universe), and one
             entry per stock to card (one card per stock, one lens per portfolio that holds it). The /rebal-review
             skill passes this file to the saved workflow `.claude/workflows/rebal-review.js` as `args`.
funnel       stage8/<p>/funnel.csv + funnel.md: un-held universe names, cheap rank within each sub-sector from tier-A
             data (workbook percentiles + QS), status from stage1 candidate_status.csv (blocked names listed, not ranked).
assemble     <portfolio>/rebalance_<c>/report/scorecards_<scid>_<Q>.md from the cards (shared section + that
             portfolio's lens), holdings first, then candidates.
log-decisions  stage 10 (after G3): append the manager's decisions to <portfolio>/decision_log.csv and update
             <portfolio>/thesis_register.csv from the cards' thesis blocks.
"""
import csv
import json
import re
from collections import defaultdict

from . import config, sources

CALLS_HOLD = ("HOLD", "HOLD-REVIEW", "EXIT")
CALLS_CAND = ("ADD", "WATCH", "REJECT")


def _csv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def _w(p, rows, cols=None):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols or list(rows[0])); w.writeheader(); w.writerows(rows)


def _groups(p):
    """{subsector: group} and {group: [subsectors]} from the sector config; None when not ported."""
    sec = config.sector(p)
    if not sec:
        return None, None
    g_of, subs = {}, {}
    for g, spec in (sec.get("review_groups") or {}).items():
        subs[g] = list(spec.get("subsectors") or spec.get("layers") or [])
        for s in subs[g]:
            g_of[s] = g
    return g_of, subs


def plan(cycle, portfolios=None, tickers=None):
    inp = config.load_inputs(cycle)
    reg = config.portfolios()
    ps = portfolios or inp["portfolios"]
    out = {"cycle": cycle, "results_quarter": inp["results_quarter"], "built_on": config.today(),
           "root": str(config.ROOT).replace("\\", "/"), "portfolios": {}, "stocks": []}
    lens = defaultdict(list)
    for p in ps:
        pr = reg[p]
        g_of, subs = _groups(p)
        uni = _csv(config.ROOT / pr["folder"] / "universe.csv")
        held = sources.holdings(pr["scid"])
        hs = {h["ticker"] for h in held}
        if g_of is None:                                   # Metal / Realty until ported: one group, segments as sub-sectors
            seg = {h["ticker"]: h["segment"] for h in held}
            groups = {"all": {"subsectors": sorted(set(seg.values())), "holdings": sorted(hs), "universe": sorted(hs)}}
            sub_of = seg
            g_of = {s: "all" for s in seg.values()}
        else:
            sub_of = {u["ticker"]: u["subsector"] for u in uni}
            groups = {g: {"subsectors": s, "holdings": sorted(t for t in hs if g_of.get(sub_of.get(t)) == g),
                          "universe": sorted(u["ticker"] for u in uni if g_of.get(u["subsector"]) == g)} for g, s in subs.items()}
            orphans = sorted(t for t in hs if g_of.get(sub_of.get(t)) is None)
            if orphans:
                groups.setdefault("unassigned", {"subsectors": [], "holdings": [], "universe": []})["holdings"] += orphans
        out["portfolios"][p] = {"scid": pr["scid"], "name": pr["name"], "folder": pr["folder"],
                                "benchmark": pr["benchmark"]["name"], "rules": f"config/action_rules.yaml#{p}",
                                "sector_config": pr.get("sector_config"), "groups": groups,
                                "returns_md": f"{pr['folder']}/rebalance_{cycle}/data/returns_{pr['scid']}.md",
                                "funnel": f"cycles/{cycle}/stage8/{p}/funnel.csv",
                                "report_dir": f"{pr['folder']}/rebalance_{cycle}/report"}
        for t in sorted(hs):
            if tickers and t not in tickers:
                continue
            s = sub_of.get(t, "")
            lens[t].append({"portfolio": p, "role": "held", "subsector": s, "review_group": g_of.get(s, "unassigned")})
    for t, ls in sorted(lens.items()):
        out["stocks"].append({"ticker": t, "lenses": ls, "pack": f"cycles/{cycle}/stocks/{t}/pack.md",
                              "card_md": f"cycles/{cycle}/cards/{t}.md", "card_json": f"cycles/{cycle}/cards/{t}.json"})
    dest = config.cycle_dir(cycle) / "review" / "plan.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=1), encoding="utf-8")
    config.record_stage(cycle, "review_plan", portfolios=ps, stocks=len(out["stocks"]),
                        groups=sum(len(v["groups"]) for v in out["portfolios"].values()))
    return out, dest


def _qs_latest(cycle, tickers):
    """Latest QS combined score per ticker from S3 (cached in cycles/<c>/data/qs_latest.csv)."""
    cache_p = config.cycle_dir(cycle) / "data" / "qs_latest.csv"
    cache = {r["ticker"]: r for r in _csv(cache_p)}
    for t in tickers:
        if t in cache:
            continue
        keys = sorted(k for k, _, _ in sources.s3_list(f"aiQSPanel_output/{t}/combined/") if k.endswith(".json"))
        rec = {"ticker": t, "qs": "", "as_of": "", "target_period": ""}
        if keys:
            try:
                d = json.loads(sources.s3_get(keys[-1]))
                rec.update(qs=d.get("qs"), as_of=d.get("as_of"), target_period=d.get("target_period"))
            except Exception:                                  # noqa: BLE001 - a missing score is shown, not fatal
                pass
        cache[t] = rec
    _w(cache_p, list(cache.values()), ["ticker", "qs", "as_of", "target_period"])
    return cache


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def funnel(cycle, top_n=2):
    inp = config.load_inputs(cycle)
    reg = config.portfolios()
    wb = {r["ticker"]: r for r in _csv(config.cycle_dir(cycle) / "data" / "workbook" / "stock_master.csv")}
    res = {}
    for p in inp["portfolios"]:
        pr = reg[p]
        uni = _csv(config.ROOT / pr["folder"] / "universe.csv")
        if not uni:
            continue
        st = {r["ticker"]: r for r in _csv(config.cycle_dir(cycle) / "stage1" / p / "candidate_status.csv")}
        hs = {h["ticker"] for h in sources.holdings(pr["scid"])}
        cands = [u for u in uni if u["ticker"] not in hs]
        qs = _qs_latest(cycle, [u["ticker"] for u in cands])
        watch = set((inp.get("watchlist") or {}).get(p) or [])
        rows = []
        for u in cands:
            t, w = u["ticker"], wb.get(u["ticker"], {})
            s = st.get(t, {})
            pct = {k: _f(w.get(f"{k}_score_percentile")) for k in ("quality", "stg", "momentum", "value")}
            q = _f(qs.get(t, {}).get("qs"))
            parts = [v for v in pct.values() if v is not None] + ([q * 10] if q is not None else [])
            rows.append({"ticker": t, "name": w.get("Full Name", ""), "subsector": u["subsector"], "ring": u.get("ring", ""),
                         "status": s.get("status", "eligible" if w else "no workbook row"), "banner": s.get("banner", ""),
                         "rank_trading": w.get("mcap_rank_trading_universe", ""),
                         **{f"{k}_pct": "" if v is None else round(v, 1) for k, v in pct.items()},
                         "qs": "" if q is None else q, "qs_as_of": qs.get(t, {}).get("as_of", ""),
                         "ttm_ni_1y_cagr": w.get("net_income_ttm_1_year_cagr", ""),
                         "score": round(sum(parts) / len(parts), 1) if parts else "", "n_inputs": len(parts),
                         "watchlist": t in watch, "rank_in_subsector": "", "shortlist_default": False})
        by = defaultdict(list)
        for r in rows:
            if r["status"] in ("eligible", "override") and r["score"] != "":
                by[r["subsector"]].append(r)
        for s, rs in by.items():
            for i, r in enumerate(sorted(rs, key=lambda r: -r["score"]), 1):
                r["rank_in_subsector"] = i
                r["shortlist_default"] = i <= top_n
        for r in rows:
            r["shortlist_default"] = r["shortlist_default"] or r["watchlist"]
        rows.sort(key=lambda r: (r["subsector"], r["rank_in_subsector"] if r["rank_in_subsector"] != "" else 999))
        d = config.cycle_dir(cycle) / "stage8" / p
        _w(d / "funnel.csv", rows)
        L = [f"# Candidate funnel: {pr['name']} ({pr['scid']}), cycle {cycle}", "",
             f"Un-held universe names ({len(rows)}). Score = mean of workbook quality / STG / momentum / value percentiles and QS x 10 "
             f"(tier A only; a cheap rank, not a call). Default shortlist = top {top_n} per sub-sector + watchlist; the sub-sector "
             "agent confirms or swaps with a reason. Blocked names are listed with their failed check and get no card.", "",
             "| Sub-sector | Rank | Ticker | Status | Score | Q / STG / Mom / Val pct | QS (as of) | Default shortlist |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| {r['subsector']} | {r['rank_in_subsector']} | {r['ticker']} | {r['status']}{' ⚠' if r['status'] == 'override' else ''} | {r['score']} | "
              f"{r['quality_pct']} / {r['stg_pct']} / {r['momentum_pct']} / {r['value_pct']} | {r['qs']} ({r['qs_as_of']}) | {'yes' if r['shortlist_default'] else ''} |"
              for r in rows if r["status"] in ("eligible", "override")]
        blk = [r for r in rows if r["status"] not in ("eligible", "override")]
        L += ["", f"## Not ranked ({len(blk)})", ""] + [f"- {r['ticker']} ({r['subsector']}): {r['banner'] or r['status']}" for r in blk]
        (d / "funnel.md").write_text("\n".join(L) + "\n", encoding="utf-8")
        res[p] = {"candidates": len(rows), "ranked": sum(1 for r in rows if r["rank_in_subsector"] != ""),
                  "default_shortlist": sum(1 for r in rows if r["shortlist_default"]), "not_ranked": len(blk)}
    config.record_stage(cycle, "funnel", portfolios=res)
    return res


def _lens_split(md):
    """Card md -> (shared text, {portfolio: lens text}); lenses start with '## Lens: <portfolio>'."""
    parts = re.split(r"\n(?=## Lens: )", md)
    lenses = {}
    for x in parts[1:]:
        m = re.match(r"## Lens: (\w+)", x)
        if m:
            lenses[m.group(1)] = x
    return parts[0], lenses


def assemble(cycle, p):
    inp = config.load_inputs(cycle)
    pr = config.portfolios()[p]
    q = inp["results_quarter"]
    cards = config.cycle_dir(cycle) / "cards"
    rows = []
    for f in sorted(cards.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for ln in d.get("lenses") or []:
            if ln.get("portfolio") == p:
                rows.append((d, ln, f.with_suffix(".md")))
    rows.sort(key=lambda x: (x[1].get("role") != "held", -(x[1].get("start_weight_pct") or 0), x[0]["ticker"]))
    L = [f"# {pr['name']} ({pr['scid']}): scorecards, {q}", "",
         f"Evidence per stock: the card's shared facts, then the {p} lens. Built {config.today()} by `rebal.py assemble` "
         f"from `cycles/{cycle}/cards/`. Calls are suggestions; the manager decides. No weights.", "",
         "| Stock | Role | Call | Rule result | Sub-sector | Status |", "|---|---|---|---|---|---|"]
    L += [f"| {d['ticker']} | {ln.get('role')} | **{ln.get('call')}** | {ln.get('mechanical_call')} | {ln.get('subsector')} | "
          f"{(d.get('eligibility') or {}).get('banner') or 'clean'} |" for d, ln, _ in rows]
    for d, ln, mdp in rows:
        shared, lenses = _lens_split(mdp.read_text(encoding="utf-8")) if mdp.exists() else ("(card md missing)", {})
        L += ["", "---", "", shared.strip(), "", lenses.get(p, f"## Lens: {p}\n(missing)").strip()]
    dest = config.ROOT / pr["folder"] / f"rebalance_{cycle}" / "report" / f"scorecards_{pr['scid']}_{q}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(L) + "\n", encoding="utf-8")
    return dest, len(rows)


def log_decisions(cycle, p, rebalance_date):
    """After G3: <portfolio>/rebalance_<c>/decisions_input.csv (ticker, your_decision, your_reason) -> decision log + register."""
    appr = config.load_yaml(config.cycle_dir(cycle) / "approvals.yaml") or {}
    if not (appr.get("G3_decisions") or {}).get("signed_by"):
        raise SystemExit("G3 is not signed in approvals.yaml; decisions are logged only after it.")
    pr = config.portfolios()[p]
    base = config.ROOT / pr["folder"]
    inp_rows = _csv(base / f"rebalance_{cycle}" / "decisions_input.csv")
    if not inp_rows:
        raise SystemExit(f"{base}/rebalance_{cycle}/decisions_input.csv is missing or empty")
    cards = {}
    for f in (config.cycle_dir(cycle) / "cards").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        for ln in d.get("lenses") or []:
            if ln.get("portfolio") == p:
                cards[d["ticker"]] = (d, ln)
    # rebalance date: asked at this step (REBALANCE_SYSTEM 5.9) and written back to inputs.yaml
    ip = config.cycle_dir(cycle) / "inputs.yaml"
    txt = ip.read_text(encoding="utf-8")
    txt = re.sub(r"^rebalance_date:[^\n]*", f"rebalance_date: {rebalance_date}               # given by the manager at stage 10",
                 txt, count=1, flags=re.M)
    ip.write_text(txt, encoding="utf-8")
    log_p = base / "decision_log.csv"
    cols = ["cycle", "scid", "rebalance_date", "ticker", "our_call", "your_decision", "agreed", "your_reason", "triggers_next", "logged_on"]
    log = [r for r in _csv(log_p) if r["cycle"] != cycle]          # re-logging a cycle replaces its rows
    for r in inp_rows:
        d, ln = cards.get(r["ticker"], ({}, {}))
        ours = ln.get("call", "")
        log.append({"cycle": cycle, "scid": pr["scid"], "rebalance_date": rebalance_date, "ticker": r["ticker"], "our_call": ours,
                    "your_decision": r["your_decision"], "agreed": "y" if ours and ours.split()[0] == r["your_decision"].split()[0] else "n",
                    "your_reason": r.get("your_reason", ""),
                    "triggers_next": " | ".join(t.get("text", "") for t in ln.get("triggers") or []), "logged_on": config.today()})
    _w(log_p, log, cols)
    reg_p = base / "thesis_register.csv"
    rcols = ["ticker", "version", "thesis", "drivers", "kill_criteria", "watch_items", "set_on", "status", "last_tested"]
    reg = _csv(reg_p)
    for r in inp_rows:
        d, ln = cards.get(r["ticker"], ({}, {}))
        th = ln.get("thesis") or {}
        cur = [x for x in reg if x["ticker"] == r["ticker"] and x["status"] != "retired"]
        dec = r["your_decision"].upper()
        if dec.startswith(("EXIT", "REJECT")):
            for x in cur:
                x["status"], x["last_tested"] = "retired", cycle
            continue
        if dec.startswith("WATCH"):
            continue
        if cur and not th.get("proposed_new"):
            for x in cur:
                x["status"], x["last_tested"] = th.get("status", x["status"]), cycle
                x["watch_items"] = " | ".join(t.get("text", "") for t in ln.get("triggers") or [])
            continue
        for x in cur:
            x["status"] = "retired"
        line = th.get("proposed_new") or th.get("line", "")
        reg.append({"ticker": r["ticker"], "version": str(len([x for x in reg if x["ticker"] == r["ticker"]]) + 1),
                    "thesis": line, "drivers": " | ".join(th.get("drivers") or []), "kill_criteria": " | ".join(th.get("kill_criteria") or []),
                    "watch_items": " | ".join(t.get("text", "") for t in ln.get("triggers") or []), "set_on": cycle,
                    "status": "intact", "last_tested": cycle})
    _w(reg_p, reg, rcols)
    config.record_stage(cycle, f"decision_log_{p}", rows=len(inp_rows), rebalance_date=str(rebalance_date))
    return log_p, reg_p, len(inp_rows)
