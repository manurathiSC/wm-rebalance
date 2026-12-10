"""Stage 1, after triage: compile the G1 review, then (after G1 is signed) write <portfolio>/universe.csv.

compile(cycle) -> cycles/<c>/stage1/<p>/universe_changes.md   the page the manager reads at G1
                  cycles/<c>/stage1/<p>/universe_proposed.csv the editable list: column `include` = yes / no / review
apply(cycle)   -> <portfolio folder>/universe.csv            members with since / reason / source (needs G1 signed)

Pre-fill of `include` (the manager changes any row):
  holdings                      yes (an out-of-scope holding is flagged, never dropped here)
  seeds inside the rank cap     yes
  seeds over the rank cap       no  (boundary list; re-checked each cycle)
  leads fits_core / fits_adjacent  yes if inside the cap, else no
  leads unsure                  review
  leads not_relevant / excluded no
"""
import csv
import re
from collections import Counter, defaultdict

from . import config

csv.field_size_limit(10 ** 9)


def _read(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def _int(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None


def fmt_fail(comment):
    """'mf_shareholding_gt100 [cutoff: 2.5, got: 2.3176], ...' -> 'mf_shareholding_gt100 2.32 vs cut-off 2.5; ...'"""
    parts = []
    for m in re.finditer(r"([A-Za-z_0-9]+)\s*\[cutoff:\s*([^,\]]+),\s*got:\s*([^,\]]+)", comment or ""):
        name, cut, got = m.group(1), m.group(2).strip(), m.group(3).strip()
        try:
            got = f"{float(got):.2f}"
        except ValueError:
            pass
        parts.append(f"{name} {got} vs cut-off {cut}")
    for tag in ("in_asm", "in_gsm", "in_ptt"):
        if tag in (comment or ""):
            parts.append(tag.replace("in_", "in ").upper())
    return "; ".join(parts) or (comment or "").strip(" ,")


def override_banner(row, date):
    """The one line every report prints for an overridden stock (REBALANCE_SYSTEM.md 5.8)."""
    return (f"⚠ OVERRIDE: fails {row['failed_checks']} ({row['check_detail']}); "
            f"allowed as a candidate by the manager on {date}.")


def _status_cell(r):
    s = r.get("candidate_status", "")
    return {"override": f"**{r.get('banner', '')}**", "blocked": r.get("banner", "blocked"),
            "eligible": "eligible", "held": r.get("banner") or "held"}.get(s, "not in universe")


def compile(cycle):
    out_all = {}
    for p in config.load_inputs(cycle)["portfolios"]:
        base = config.cycle_dir(cycle) / "stage1" / p
        if not (base / "seeds.csv").exists():
            continue
        sec = config.sector(p)
        mem = sec.get("subsectors") or sec.get("layers")
        cap = config.portfolios()[p]["rank_cap"]
        seeds = _read(base / "seeds.csv")
        leads = {r["ticker"]: r for r in _read(base / "leads.csv")}
        tri = {}
        for f in sorted((base / "triage").glob("*.csv"), key=lambda x: x.stat().st_mtime):   # later passes win
            for r in _read(f):
                tri[r["ticker"].strip()] = {**r, "batch": f.stem}
        missing = [t for t in leads if t not in tri]

        rows = []
        for s in seeds:
            rank = _int(s["rank_trading"])
            ring = (mem.get(s["subsector"]) or {}).get("ring", "core")
            if s["role"] == "held":
                inc = "yes"
            else:
                inc = "yes" if rank is not None and rank <= cap else "no"
            rows.append({"ticker": s["ticker"], "name": s["name"], "source": s["role"], "subsector": s["subsector"],
                         "review_group": s["review_group"], "ring": ring, "rank_trading": s["rank_trading"],
                         "include": inc, "reason": "seed list approved 2026-12-08" if s["role"] == "seed" else "current holding",
                         "flags": s["flags"], "evidence": "", "manager_note": "",
                         "check_fail": s.get("summary_check_fail", "")})
        for t, l in leads.items():
            tr = tri.get(t, {})
            v = tr.get("verdict", "NOT TRIAGED").strip()
            rank = _int(l["rank_trading"])
            in_cap = rank is not None and rank <= cap
            inc = {"fits_core": "yes" if in_cap else "no", "fits_adjacent": "yes" if in_cap else "no",
                   "unsure": "review"}.get(v, "no" if v in ("not_relevant", "excluded") else "review")
            sub = tr.get("subsector") or l["best_subsector"]
            ev = ""
            if tr.get("evidence_grade"):
                ev = f"{tr['evidence_grade']}: \"{tr.get('evidence_quote', '')[:200]}\" ({tr.get('evidence_source', '')})"
            rows.append({"ticker": t, "name": l["name"], "source": f"lead:{v}", "subsector": sub,
                         "review_group": l["review_group"], "ring": tr.get("ring", ""), "rank_trading": l["rank_trading"],
                         "include": inc, "reason": tr.get("reason", l["why_lead"]),
                         "flags": "; ".join(x for x in [("over rank cap" if l["over_cap"] else ""),
                                                        ("hard check: " + l["hard_checks"]) if l["hard_checks"] not in ("pass", "n/a") else "",
                                                        tr.get("notes", "")] if x),
                         "evidence": ev, "manager_note": "",
                         "check_fail": l.get("fail_comment", "") if l["hard_checks"] not in ("pass", "n/a") else ""})
        # manager decisions at G1 (stage1/<p>/g1_decisions.yaml) override the pre-fill
        dec_p = base / "g1_decisions.yaml"
        dec = (config.load_yaml(dec_p) or {}) if dec_p.exists() else {}
        co = dec.get("candidate_overrides") or {}
        co_set = set(co.get("tickers") or [])
        for r in rows:
            o = (dec.get("overrides") or {}).get(r["ticker"])
            if o:
                r["include"] = str(o.get("include", r["include"])).lower()
                r["manager_note"] = o.get("note", "")
            r["candidate_status"] = ("held" if r["source"] == "held" else
                                     "" if r["include"] != "yes" else
                                     ("override" if r["ticker"] in co_set and "hard check" in r["flags"] else
                                      "blocked" if "hard check" in r["flags"] else "eligible"))
        not_blocked = sorted(t for t in co_set if not any(r["ticker"] == t and r["candidate_status"] == "override" for r in rows))
        # candidate_status.csv: the one file later stages (cards, candidates page, decisions page) read for block / override
        st_rows = []
        for r in rows:
            if not r["candidate_status"]:
                continue
            failed = ", ".join(x.strip() for x in r["flags"].split("hard check:", 1)[1].split(";")
                               if re.fullmatch(r"[a-z_0-9]+", x.strip())) if "hard check:" in r["flags"] else ""
            st = {"ticker": r["ticker"], "status": r["candidate_status"], "failed_checks": failed,
                  "check_detail": fmt_fail(r["check_fail"]) if failed else "",
                  "override_by": "manager" if r["candidate_status"] == "override" else "",
                  "override_date": str(co.get("decided_on", "")) if r["candidate_status"] == "override" else ""}
            st["banner"] = override_banner(st, st["override_date"]) if st["status"] == "override" else (
                f"BLOCKED: fails {failed} ({st['check_detail']})" if st["status"] == "blocked" else
                (f"HOLD-REVIEW: fails {failed} ({st['check_detail']})" if st["status"] == "held" and failed else ""))
            st_rows.append(st)
            r["banner"] = st["banner"]
        with open(base / "candidate_status.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(st_rows[0])); w.writeheader(); w.writerows(st_rows)
        with open(base / "universe_proposed.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

        # ---- the G1 page ----
        reg = config.portfolios()[p]
        cnt = Counter(r["include"] for r in rows)
        vc = Counter(r["source"] for r in rows if r["source"].startswith("lead:"))
        held = [r for r in rows if r["source"] == "held"]
        L = [f"# G1 universe review: {reg['name']} ({reg['scid']}), cycle {cycle}", "",
             "Edit `include` in `universe_proposed.csv` (yes / no), or tell Claude the changes; then sign G1 in `approvals.yaml`.", "",
             f"**Proposed universe: {cnt['yes']} names** ({sum(1 for r in rows if r['source'] == 'seed' and r['include'] == 'yes')} seeds, "
             f"{len(held)} holdings, {sum(1 for r in rows if r['source'].startswith('lead:fits') and r['include'] == 'yes')} new from the scan). "
             f"Needs your call: {cnt['review']}. Left out: {cnt['no']}.", "",
             f"Scan: {len(leads)} leads triaged -> " + ", ".join(f"{k[5:]} {v}" for k, v in sorted(vc.items())) +
             (f". NOT TRIAGED: {', '.join(missing)}" if missing else ""), ""]
        if dec:
            L += [f"**Your decisions ({dec.get('decided_on', '')}):**", *[f"- {x}" for x in dec.get("rules") or []],
                  f"- Overrides applied: {len(dec.get('overrides') or {})}", ""]
        ovr = [r for r in rows if r["candidate_status"] == "override"]
        if ovr:
            L += [f"> **⚠ Overridden hard checks ({len(ovr)}).** These names FAIL a hard check this cycle and are candidates "
                  f"only because the manager overrode the block on {co.get('decided_on', '')}. Every later card and page "
                  "repeats this line (source: `candidate_status.csv`).", ">"]
            L += [f"> - **{r['ticker']}** ({r['subsector']}): {r['banner']}" for r in sorted(ovr, key=lambda r: r["ticker"])]
            L += [""]
        L += ["## 1. Holdings", "", "| Ticker | Sub-sector | Rank | Candidate status | Flags |", "|---|---|---|---|---|"]
        L += [f"| {r['ticker']} | {r['subsector'] or '**none**'} | {r['rank_trading']} | {r.get('banner') or 'held'} | {r['flags']} |" for r in held]
        adds = [r for r in rows if r["source"].startswith("lead:fits")]
        L += ["", f"## 2. Proposed additions from the scan ({len(adds)})", "",
              "| Ticker | Name | Sub-sector | Rank | Include | Candidate status | Reason | Evidence | Flags |", "|---|---|---|---|---|---|---|---|---|"]
        L += [f"| {r['ticker']} | {r['name']} | {r['subsector']} ({r['ring']}) | {r['rank_trading']} | {r['include']} | "
              f"{_status_cell(r)} | {r['reason']} | {r['evidence']} | {r['flags']} |"
              for r in sorted(adds, key=lambda r: (r["subsector"], _int(r["rank_trading"]) or 9999))]
        uns = [r for r in rows if r["include"] == "review"]
        L += ["", f"## 3. Needs your call ({len(uns)})", "", "| Ticker | Name | Sub-sector | Rank | What would settle it / reason | Flags |", "|---|---|---|---|---|---|"]
        L += [f"| {r['ticker']} | {r['name']} | {r['subsector']} | {r['rank_trading']} | {r['reason']} | {r['flags']} |" for r in uns]
        so = [r for r in rows if r["source"] == "seed" and r["include"] == "no"]
        L += ["", f"## 4. Seeds left out: over the rank cap ({len(so)}); kept as boundary names, re-checked each cycle", "",
              ", ".join(f"{r['ticker']} ({r['rank_trading']})" for r in so) or "none"]
        sf = [r for r in rows if r["source"] == "seed" and r["include"] == "yes" and r["flags"]]
        L += ["", f"## 5. Seeds in the universe with a hard-check fail or near the cap ({len(sf)}): stay in the universe; blocked as candidates until clean", "",
              "| Ticker | Sub-sector | Rank | Candidate status | Flags |", "|---|---|---|---|---|"]
        L += [f"| {r['ticker']} | {r['subsector']} | {r['rank_trading']} | {_status_cell(r)} | {r['flags']} |" for r in sf]
        blk = [r for r in rows if r["candidate_status"] in ("blocked", "override")]
        hrv = [r for r in rows if r["source"] == "held" and "hard check" in r["flags"]]
        n_ovr = sum(1 for r in blk if r["candidate_status"] == "override")
        L += ["", f"## 5b. Failing a hard check ({len(blk)} of {cnt['yes']}): blocked as candidates unless you override by name "
              f"({n_ovr} overridden, {len(blk) - n_ovr} blocked)",
              "", "Rule (confirmed 2026-12-08): any failed hard check blocks a candidate. Checks are re-read from each quarter's "
              "workbook, so a name that comes clean is a candidate again automatically. Overrides (`candidate_overrides` in "
              "`g1_decisions.yaml`) hold for this cycle only; the failed check stays on the card.", "",
              "| Ticker | Sub-sector | Source | Status | Failed check: value vs cut-off |", "|---|---|---|---|---|"]
        L += [f"| {r['ticker']} | {r['subsector']} | {r['source']} | "
              f"{'**⚠ OVERRIDE** (you, ' + str(co.get('decided_on', '')) + ')' if r['candidate_status'] == 'override' else 'blocked'} | "
              f"{fmt_fail(r['check_fail']) or r['flags']} |"
              for r in sorted(blk, key=lambda r: (r["candidate_status"] != "override", r["subsector"], r["ticker"]))]
        if not_blocked:
            L += ["", f"Override listed but the name is not blocked (no effect): {', '.join(not_blocked)}"]
        if hrv:
            L += ["", f"Holdings failing a check (HOLD-REVIEW, never blocked): " + ", ".join(f"{r['ticker']} ({r['check_fail'] or r['flags']})" for r in hrv)]
        rej = [r for r in rows if r["source"] in ("lead:not_relevant", "lead:excluded")]
        L += ["", f"## 6. Leads rejected ({len(rej)})", "", "; ".join(f"{r['ticker']} ({r['reason'][:90]})" for r in rej) or "none"]
        by_sub = defaultdict(lambda: [0, 0])
        for r in rows:
            if r["include"] == "yes" and r["subsector"]:
                by_sub[r["subsector"]][0] += 1
                by_sub[r["subsector"]][1] += r["source"] == "held"
        L += ["", "## 7. Universe by sub-sector (if approved as proposed)", "", "| Sub-sector | Group | Names | Held |", "|---|---|---|---|"]
        grp = {}
        for g, spec in (sec.get("review_groups") or {}).items():
            for s in spec.get("subsectors") or spec.get("layers") or []:
                grp[s] = g
        L += [f"| {s} | {grp.get(s, '')} | {by_sub[s][0]} | {by_sub[s][1]} |" for s in mem]
        (base / "universe_changes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
        out_all[p] = {"yes": cnt["yes"], "review": cnt["review"], "no": cnt["no"], "not_triaged": missing,
                      "blocked": len(blk) - n_ovr, "overridden": n_ovr, "override_no_effect": not_blocked}
    config.record_stage(cycle, "universe_review", portfolios=out_all)
    return out_all


def apply(cycle):
    appr = config.load_yaml(config.cycle_dir(cycle) / "approvals.yaml") or {}
    if not (appr.get("G1_universe") or {}).get("signed_by"):
        raise SystemExit("G1 is not signed in approvals.yaml; universe.csv is not written before it.")
    done = {}
    for p in config.load_inputs(cycle)["portfolios"]:
        prop = config.cycle_dir(cycle) / "stage1" / p / "universe_proposed.csv"
        if not prop.exists():
            continue
        rows = _read(prop)
        left = [r["ticker"] for r in rows if r["include"] not in ("yes", "no")]
        if left:
            raise SystemExit(f"{p}: include is still '{rows[0]['include']}' for {left}; set yes or no first.")
        dest = config.ROOT / config.portfolios()[p]["folder"] / "universe.csv"
        prev = {r["ticker"]: r for r in _read(dest)}
        keep = [r for r in rows if r["include"] == "yes"]
        out = []
        for r in keep:
            pr = prev.get(r["ticker"])
            out.append({"ticker": r["ticker"], "name": r["name"], "subsector": r["subsector"], "review_group": r["review_group"],
                        "ring": r["ring"] or "core", "since": pr["since"] if pr else cycle,
                        "reason": pr["reason"] if pr else (r["manager_note"] or r["reason"]),
                        "source": pr["source"] if pr else r["source"], "last_reviewed": cycle})
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
        dropped = sorted(set(prev) - {r["ticker"] for r in keep})
        done[p] = {"members": len(out), "dropped_since_last": dropped}
        print(f"{p}: {len(out)} members -> {dest.relative_to(config.ROOT)}" + (f"; dropped {dropped}" if dropped else ""))
    config.record_stage(cycle, "universe_apply", portfolios=done)
    return done
