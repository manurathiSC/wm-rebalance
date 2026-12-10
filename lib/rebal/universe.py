"""Stage 1: universe per portfolio = seed members (sector config) + leads from the discovery scan, for gate G1.

Needs the workbook extract (stage 0). Per portfolio, writes cycles/<c>/stage1/<portfolio>/:
  seeds.csv            every seed / holding with sub-sector, review group, rank, hard checks, flags
  leads.csv            names not in the universe that the scan found, with why (keywords, agent_review, new listing)
  packets/<group>.md   one triage packet per review group: definitions + inclusion tests + one block per lead
  summary.md           counts, boundary names, holdings out of scope, sub-sectors with no holding
Discovery rules and keywords: config/sectors/<key>_discovery.yaml. Seeds: config/sectors/<key>.yaml.
Membership after G1: <portfolio folder>/universe.csv (written by `rebal universe-apply`, not here).
"""
import csv
import datetime as dt
import re
from collections import defaultdict

from . import config, sources

csv.field_size_limit(10 ** 9)


def _f(x):
    try:
        v = float(x)
        return v if v == v else None
    except (TypeError, ValueError):
        return None


def _members(sec):
    return sec.get("subsectors") or sec.get("layers") or {}


def _patterns(phrases):
    out = []
    for p in phrases:
        body = re.escape(p.strip())
        out.append((p, re.compile(r"(?<![A-Za-z0-9])" + body + r"(?![A-Za-z0-9])", re.I)))
    return out


def load_workbook_rows(cycle):
    base = config.cycle_dir(cycle) / "data" / "workbook"
    sm = {r["ticker"]: r for r in csv.DictReader(open(base / "stock_master.csv", encoding="utf-8"))}
    extra_cols = ["Business Description", "Business Description_eikon", "ipo_date", "GICS Sector", "GICS Sub industry_eikon",
                  "Smallcase Prop Indicator", "Full Name", "date"]
    for r in csv.DictReader(open(base / "data_dump_model.csv", encoding="utf-8")):
        t = r["Ticker Symbol"]
        if t in sm:
            for k in extra_cols:
                sm[t].setdefault(k, r.get(k, ""))
            sm[t]["_bd"] = r.get("Business Description", "") or ""
            sm[t]["_bde"] = r.get("Business Description_eikon", "") or ""
    return sm


def build(cycle, pkey, wb, other_seeds):
    reg = config.portfolios()[pkey]
    sec = config.sector(pkey)
    disc_p = config.CONFIG / "sectors" / f"{pkey}_discovery.yaml"
    if sec is None or not disc_p.exists():
        return None
    disc = config.load_yaml(disc_p)
    rules = disc["lead_rules"]
    dmem = disc.get("subsectors") or disc.get("layers")
    mem = _members(sec)
    group_of = {}
    for g, spec in (sec.get("review_groups") or {}).items():
        for s in spec.get("subsectors") or spec.get("layers") or []:
            group_of[s] = g
    cap = rules["rank_cap"]
    held = {h["ticker"]: h for h in sources.holdings(reg["scid"])}

    # ---------- seeds ----------
    seed_sub, excluded, forced = {}, {}, defaultdict(list)
    for s, spec in mem.items():
        for t in (spec.get("include") or []) + (spec.get("held") or []):
            seed_sub.setdefault(t, s)
        for t in spec.get("exclude") or []:
            excluded[t] = s
        for t in (spec.get("agent_review") or []) + (spec.get("leads_to_review") or []):
            forced[t].append(f"agent_review in {s}")
    for t, note in (sec.get("low_fit_review") or {}).items():
        forced[t].append(f"low_fit_review: {note}")
    seeds = []
    for t in sorted(set(seed_sub) | set(held)):
        w = wb.get(t)
        rank = _f(w.get("mcap_rank_trading_universe")) if w else None
        s = seed_sub.get(t, "")
        flags = []
        if t in held and not s:
            flags.append("HELD but in no sub-sector seed list")
        if w is None:
            flags.append("not in workbook (trust / unlisted / ticker mismatch)")
        elif rank is None or rank > cap:
            flags.append(f"over rank cap ({rank})")
        elif rank >= 950:
            flags.append(f"near the cap ({int(rank)})")
        if w and w.get("dedicated_review"):
            flags.append("hard check: " + (w.get("review_trigger") or "summary_data_check_pass=0"))
        seeds.append({"ticker": t, "name": (w or {}).get("Full Name", held.get(t, {}).get("name", "")),
                      "subsector": s, "review_group": group_of.get(s, ""), "role": "held" if t in held else "seed",
                      "weight": round(float(held[t]["weight"]), 4) if t in held else "",
                      "rank_trading": int(rank) if rank else "", "in_other_portfolio": ", ".join(other_seeds.get(t, [])),
                      "summary_check_fail": (w or {}).get("summary_data_check_fail_comment", ""),
                      "flags": "; ".join(flags)})

    # ---------- leads ----------
    universe_now = set(seed_sub) | set(held)
    prev_u = config.ROOT / reg["folder"] / "universe.csv"
    if prev_u.exists():
        universe_now |= {r["ticker"] for r in csv.DictReader(open(prev_u, encoding="utf-8"))}
    pats = {s: _patterns(spec.get("keywords") or []) for s, spec in dmem.items()}
    distinctive = {s for s, spec in dmem.items() if spec.get("distinctive")}
    full_pats = _patterns(rules.get("full_text_phrases") or [])
    n_chars = rules["text_chars"]
    ignore = [rx for _, rx in _patterns(rules.get("ignore_phrases") or [])]
    wb_date = None
    first = next(iter(wb.values()))
    try:
        wb_date = dt.date.fromisoformat(str(first.get("date", ""))[:10])
    except ValueError:
        pass

    leads = []
    stats = defaultdict(int)
    for t, w in wb.items():
        rank = _f(w.get("mcap_rank_trading_universe"))
        if t in universe_now or t in excluded:
            continue
        reasons, hits, matched = [], {}, {}
        in_cap = rank is not None and rank <= cap
        if in_cap:
            stats["in_cap_not_member"] += 1
            text = w["_bd"][:n_chars] + " \n " + w["_bde"][:n_chars]
            for ig in ignore:
                text = ig.sub(" ", text)
            for s, ps in pats.items():
                m = [p for p, rx in ps if rx.search(text)]
                if m:
                    hits[s] = len(m); matched[s] = m
            if hits:
                stats["any_hit"] += 1
            full = [p for p, rx in full_pats if rx.search(w["_bd"] + " " + w["_bde"])]
            if w.get("GICS Sector") in rules["drop_gics_sectors"] and t not in forced:
                if hits or full:
                    stats["dropped_by_gics"] += 1
                hits, full = {}, []
            if hits:
                best = max(hits, key=lambda s: (hits[s], s in distinctive))
                if sum(hits.values()) >= rules["min_hits"] or best in distinctive:
                    reasons.append(f"keywords ({best}: {', '.join(matched[best])})")
            if full:
                reasons.append(f"DC phrase in full description ({', '.join(full)})")
            ipo = str(w.get("ipo_date", ""))[:10]
            if hits and wb_date and re.match(r"\d{4}-\d{2}-\d{2}", ipo):
                if (wb_date - dt.date.fromisoformat(ipo)).days <= rules["new_listing_days"]:
                    reasons.append(f"new listing ({ipo})")
        if t in forced:
            reasons += forced[t]
        if not reasons:
            continue
        best = max(hits, key=lambda s: (hits[s], s in distinctive)) if hits else ""
        if not best:
            best = next((r.split(" in ")[1] for r in forced.get(t, []) if r.startswith("agent_review in ")), "")
        leads.append({
            "ticker": t, "name": w.get("Full Name", ""), "rank_trading": int(rank) if rank else "",
            "over_cap": "" if in_cap else "YES", "best_subsector": best, "review_group": group_of.get(best, "unassigned"),
            "all_hits": "; ".join(f"{s}:{', '.join(m)}" for s, m in matched.items()),
            "why_lead": " | ".join(reasons), "gics": f"{w.get('GICS Sector', '')} / {w.get('GICS Sub industry_eikon', '')}",
            "prop_indicator": w.get("Smallcase Prop Indicator", ""), "in_other_portfolio": ", ".join(other_seeds.get(t, [])),
            "hard_checks": "pass" if not w.get("dedicated_review") else (w.get("review_trigger") or "fail"),
            "fail_comment": w.get("summary_data_check_fail_comment", ""),
            "mcap_cr": w.get("mcap_scaled_in_cr", ""),
            "_bd": w["_bd"], "_bde": w["_bde"],
        })
    # forced names not in the workbook at all
    for t in forced:
        if t not in wb and t not in universe_now:
            leads.append({"ticker": t, "name": "", "rank_trading": "", "over_cap": "not in workbook", "best_subsector": "",
                          "review_group": "unassigned", "all_hits": "", "why_lead": " | ".join(forced[t]), "gics": "",
                          "prop_indicator": "", "in_other_portfolio": "", "hard_checks": "n/a", "fail_comment": "",
                          "mcap_cr": "", "_bd": "", "_bde": ""})
    leads.sort(key=lambda r: (r["review_group"], r["best_subsector"], _f(r["rank_trading"]) or 9999))
    stats["leads"] = len(leads)
    return {"pkey": pkey, "sec": sec, "disc": disc, "seeds": seeds, "leads": leads, "stats": dict(stats),
            "group_of": group_of, "held": held, "mem": mem}


def write(cycle, res):
    pkey = res["pkey"]
    out = config.cycle_dir(cycle) / "stage1" / pkey
    (out / "packets").mkdir(parents=True, exist_ok=True)
    with open(out / "seeds.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(res["seeds"][0])); w.writeheader(); w.writerows(res["seeds"])
    cols = [k for k in res["leads"][0] if not k.startswith("_")] + ["description"]
    with open(out / "leads.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for r in res["leads"]:
            w.writerow({**r, "description": (r["_bd"] or r["_bde"])[:600]})

    dmem = res["disc"].get("subsectors") or res["disc"].get("layers")
    sec = res["sec"]
    by_group = defaultdict(list)
    for r in res["leads"]:
        by_group[r["review_group"]].append(r)
    for g, rows in by_group.items():
        subs = (sec.get("review_groups") or {}).get(g, {})
        subs = subs.get("subsectors") or subs.get("layers") or list(dmem)
        L = [f"# Lead triage packet: {pkey} / review group `{g}` ({cycle})", "",
             f"Portfolio theme: {sec.get('theme', '')}", "", "## Sub-sectors in this group", ""]
        for s in subs:
            d = dmem.get(s, {})
            members = (res["mem"].get(s) or {}).get("include") or []
            L += [f"### {s}: {(res['mem'].get(s) or {}).get('name', '')}",
                  f"- Definition: {d.get('definition', '')}",
                  *[f"- Test: {q}" for q in d.get("inclusion_test", [])],
                  f"- Current seed members: {', '.join(members) or 'none'}", ""]
        if sec.get("excluded_subsectors"):
            L += ["## Excluded from this portfolio (never in the universe)", "", *[f"- {x}" for x in sec["excluded_subsectors"]], ""]
        if sec.get("evidence_grades"):
            L += ["## Evidence rule (AI & DC)", "", f"- {sec['evidence_grades']['rule']}", ""]
        L += [f"## Leads ({len(rows)})", ""]
        for r in rows:
            L += [f"### {r['ticker']}: {r['name']}",
                  f"- Rank {r['rank_trading'] or 'n/a'}{' (OVER CAP)' if r['over_cap'] == 'YES' else ''}; mcap Rs {r['mcap_cr']} cr; "
                  f"GICS {r['gics']}; prop tag {r['prop_indicator']}",
                  f"- Why a lead: {r['why_lead']}",
                  f"- Keyword hits: {r['all_hits'] or '-'}",
                  f"- Hard checks: {r['hard_checks']}" + (f" ({r['fail_comment']})" if r['fail_comment'] else ""),
                  f"- Also in: {r['in_other_portfolio'] or '-'}",
                  f"- Description: {r['_bd'][:900]}",
                  *([f"- Description (Eikon): {r['_bde'][:600]}"] if r["_bde"] and r["_bde"][:80] != r["_bd"][:80] else []), ""]
        (out / "packets" / f"{g}.md").write_text("\n".join(L), encoding="utf-8")

    # summary
    seeds = res["seeds"]
    subs_held = {s["subsector"] for s in seeds if s["role"] == "held"}
    no_hold = [s for s in res["mem"] if s not in subs_held]
    flagged = [s for s in seeds if s["flags"]]
    L = [f"# Universe build {pkey} ({cycle}, run {config.today()})", "",
         f"- Seeds + holdings: {len(seeds)} ({sum(1 for s in seeds if s['role'] == 'held')} held)",
         f"- Workbook names inside the rank cap and not in the universe: {res['stats'].get('in_cap_not_member', 0)}; "
         f"any keyword hit: {res['stats'].get('any_hit', 0)}; dropped by GICS coarse filter: {res['stats'].get('dropped_by_gics', 0)}",
         f"- Leads for triage: {len(res['leads'])} ({', '.join(f'{g} {len(v)}' for g, v in sorted(by_group.items()))})",
         f"- Sub-sectors with no holding: {', '.join(no_hold) or 'none'}", "",
         "## Seeds and holdings with a flag", "", "| Ticker | Role | Sub-sector | Rank | Flags |", "|---|---|---|---|---|"]
    L += [f"| {s['ticker']} | {s['role']} | {s['subsector']} | {s['rank_trading']} | {s['flags']} |" for s in flagged]
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


def run(cycle):
    inp = config.load_inputs(cycle)
    wb = load_workbook_rows(cycle)
    other = defaultdict(list)
    for p in config.portfolios():
        sec = config.sector(p)
        if sec:
            for spec in _members(sec).values():
                for t in (spec.get("include") or []) + (spec.get("held") or []):
                    if p not in other[t]:
                        other[t].append(p)
    done = {}
    for p in inp["portfolios"]:
        res = build(cycle, p, wb, {t: [x for x in v if x != p] for t, v in other.items()})
        if res is None:
            print(f"{p}: no sector config / discovery file yet; skipped")
            continue
        out = write(cycle, res)
        done[p] = {"seeds": len(res["seeds"]), "leads": len(res["leads"])}
        print(f"{p}: {done[p]['seeds']} seeds/holdings, {done[p]['leads']} leads -> {out.relative_to(config.ROOT)}")
    config.record_stage(cycle, "universe_scan", portfolios=done)
    return done
