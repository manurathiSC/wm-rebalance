"""Command line: python -I rebal.py <command> --cycle <YYYYQn> [options]

  init       stage 0: check inputs.yaml, freeze the workbook, freshness audit  -> gate G0
  workbook   re-run only the workbook extract (refuses if the workbook changed since the freeze; --from-frozen
             rebuilds stock_master.csv from the frozen data_dump_model.csv; --refresh re-freezes the new file)
  db-freeze  freeze rebal_data_bank valuation fields (net debt, 5y EPS) for inputs.db_rebal_date (--refresh)
  freshness  re-run only the freshness audit
  pull       stage 2: freeze S3 + DB sources per stock (holdings + watchlist [+ --tickers])
  universe   stage 1: seeds check + discovery scan + triage packets (needs G0 signed)
  universe-review  after the triage agents: universe_changes.md + universe_proposed.csv for gate G1
  universe-apply   after G1 is signed: write <portfolio>/universe.csv
  gapfill    stage 3a: concall transcript + PPT gaps (S3 not ok) from screener.in [+ --tickers]
  quarterly  stage 3b: 13-quarter P&L from screener.in for tier B, checked against the workbook
  redash-freeze  save the Redash 1235 + 2396 MCP results as dated CSVs (--file1235, --file2396)
  returns    stage 5: portfolio vs benchmark by period, per-holding return + attribution, universe returns
  packs      stages 3c + 4: gaps.json + pack.md per tier-B stock (verbatim), stage3/gaps.csv
  card-pack  stage 7 input: rebuild only the listed stocks' card packs (stocks/<T>/pack.md: profile, KPI rows, valuation block)
             --tickers T1,T2 (stage3/gaps.csv is left alone)
  subsector-pack  stage 8 input: cycles/<c>/review/packs/<p>/<group>.md (workbook CSVs + note + the group's cards)
             --portfolio infra --group <review group | all>
  review-plan  stage 6-8 input for the review workflow: cycles/<c>/review/plan.json [--portfolio a,b] [--tickers]
  funnel     stage 8: un-held universe names ranked within each sub-sector (tier A) -> stage8/<p>/funnel.md
  assemble   stage 9: scorecards_<scid>_<Q>.md from the cards (--portfolio)
  log-decisions  stage 10, after G3: decision_log.csv + thesis_register.csv (--portfolio, --rebalance-date)
  profile-pack  one plain-text input pack per stock for the profile agent: cycles/<c>/profiles/packs/<T>.txt
                [--tickers T1,T2] [--group holding|can_add]
  valuation  revision step 1: valuation metrics by code from the frozen workbook, DB freeze and screener files
             -> cycles/<c>/data/valuation/valuation_metrics.csv (long: ticker x metric, with source and date)
  subsector-workbook  map step 10: per sub-sector / layer folder cycles/<c>/subsectors/<p>/<sub>/ (6 CSVs + xlsx) [--portfolio infra,ai_dc] [--subsector a,b]
  kpi-pack   revision step 9: one extraction pack per stock (fixed form header + source text) ->
             cycles/<c>/data/kpi/packs/<T>.txt; freezes each profile to stocks/<T>/profile.yaml
             [--tickers T1,T2] [--scope holdings_infra_aidc|holdings|can_add] [--mode values|comparators|pye]
             --mode comparators: short form (only rows that already have a value) -> packs_cmp/<T>.txt; answers go to
             extract_cmp/<T>.csv and kpi-fetch overlays them (py_* = year ago, pq_* = previous quarter, pye_* = last year-end)
             --mode pye: only the point-in-time / ratio rows -> packs_pye/<T>.txt; answers go to extract_pye/<T>.csv
             (pye_* only) and kpi-fetch overlays them
  kpi-fetch  revision step 9: code rows + the agents' extract rows + page check by code -> data/kpi/kpi_values.csv,
             recheck.csv [--tickers] [--scope]
  status     print cycles/<c>/status.yaml
"""
import argparse
import sys

import yaml

from . import config


def _inputs(cycle):
    from . import inputs
    inp, errors, warnings = inputs.check(cycle)
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    config.record_stage(cycle, "inputs", errors=errors, warnings=warnings)
    if errors:
        sys.exit(f"{len(errors)} input error(s); fix cycles/{cycle}/inputs.yaml and re-run.")
    print(f"inputs ok ({len(warnings)} warning(s))")
    return inp


def _workbook(cycle, refresh=False, from_frozen=False):
    from . import workbook
    if from_frozen:
        man = workbook.rebuild_master(cycle)
        print(f"stock_master.csv rebuilt from the frozen data_dump_model.csv; DB freeze {man['db_freeze']}")
        return
    man = workbook.extract(cycle, refresh=refresh)
    s = man["sheets"]["data_dump_model"]
    print(f"workbook: data_dump_model {s['rows']} stocks x {s['columns']} cols (header row {s['header_row']}); "
          f"model_values {man['sheets']['model_values']['rows']} rows; "
          f"missing contract columns: {man['stock_master']['contract_columns_missing'] or 'none'}; "
          f"summary_pass inconsistent rows: {man['stock_master']['summary_pass_inconsistent_rows']}")


def _freshness(cycle):
    from . import freshness
    _, _, md = freshness.audit(cycle)
    print(md)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="rebal", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["init", "workbook", "db-freeze", "freshness", "pull", "status", "regress", "universe",
                                        "universe-review", "universe-apply", "gapfill", "quarterly",
                                        "redash-freeze", "returns", "packs", "profile-pack", "valuation", "kpi-pack", "kpi-fetch", "review-plan", "card-pack", "subsector-pack", "funnel", "assemble",
                                        "log-decisions", "subsector-workbook"])
    ap.add_argument("--portfolio", default="", help="review-plan: comma list (default: all in inputs); assemble / log-decisions: one")
    ap.add_argument("--rebalance-date", default="", help="log-decisions: the actual rebalance date (YYYY-MM-DD)")
    ap.add_argument("--subsector", default="", help="subsector-workbook: comma list of sub-sector / layer ids (default: all)")
    ap.add_argument("--group", default="", help="profile-pack: only this coverage.csv group (holding | can_add); subsector-pack: a review group id or all")
    ap.add_argument("--scope", default="holdings_infra_aidc", help="kpi-pack / kpi-fetch: holdings_infra_aidc | holdings | can_add")
    ap.add_argument("--mode", default="values", choices=["values", "comparators", "pye"], help="kpi-pack: values (default) | comparators | pye")
    ap.add_argument("--cycle", required=True)
    ap.add_argument("--tickers", default="", help="pull: extra comma-separated tickers (candidates)")
    ap.add_argument("--refresh", action="store_true", help="pull: re-download files already on disk; workbook / db-freeze: re-freeze")
    ap.add_argument("--from-frozen", action="store_true", help="workbook: rebuild stock_master.csv from the frozen CSV only")
    ap.add_argument("--file1235", default="", help="redash-freeze: saved MCP result of Redash 1235 (scidList = all scids)")
    ap.add_argument("--file2396", default="", help="redash-freeze: saved MCP result of Redash 2396 (scids = all scids)")
    a = ap.parse_args(argv)
    c = a.cycle
    if a.command == "status":
        print(yaml.safe_dump(config.read_status(c), sort_keys=False)); return
    if a.command == "regress":
        from . import regress_dec26
        print(regress_dec26.run(c)); return
    if a.command == "universe":
        g0 = (config.load_yaml(config.cycle_dir(c) / "approvals.yaml") or {}).get("G0_inputs_and_freshness", {})
        if not g0.get("signed_by"):
            sys.exit("Gate G0 is not signed in approvals.yaml; stage 1 does not run before it.")
        from . import universe
        universe.run(c)
        print("Next: triage agents (agents/lead_triage.md) write stage1/<p>/triage/*.csv, then `universe-review`."); return
    if a.command == "universe-review":
        from . import universe_review
        for p, v in universe_review.compile(c).items():
            print(f"{p}: proposed {v['yes']}, needs your call {v['review']}, left out {v['no']}, "
                  f"blocked {v['blocked']}, overridden {v['overridden']}"
                  + (f" (override with no effect: {v['override_no_effect']})" if v["override_no_effect"] else "")
                  + (f"; NOT TRIAGED {v['not_triaged']}" if v["not_triaged"] else "") + f" -> cycles/{c}/stage1/{p}/universe_changes.md")
        return
    if a.command == "gapfill":
        from . import screener
        rows, s = screener.fill(c, extra=[t for t in a.tickers.split(",") if t], refresh=a.refresh)
        print(f"screener.in fill ({s['window']}): {s['tickers']} names checked, concall filled {s['concall_filled']}, "
              f"ppt filled {s['ppt_filled']} -> cycles/{c}/stage2/screener_fill.csv"); return
    if a.command == "quarterly":
        from . import quarterly
        rows, s = quarterly.run(c, extra=[t for t in a.tickers.split(",") if t], refresh=a.refresh)
        print(f"quarterly P&L: {len(rows)} stocks; vs workbook {s} -> cycles/{c}/stage3/quarterly_check.csv"); return
    if a.command == "db-freeze":
        from . import dbfreeze
        f, n, d = dbfreeze.freeze(c, refresh=a.refresh)
        print(f"rebal_data_bank {d}: {n} rows -> {f.relative_to(config.ROOT)}"); return
    if a.command == "redash-freeze":
        from . import returns
        print(returns.freeze_redash(c, a.file1235, a.file2396)); return
    if a.command == "returns":
        from . import returns
        for p, v in returns.run(c).items():
            print(f"{p}: {v['start']} -> {v['end']}: portfolio {v['portfolio_pct']}%, benchmark {v['benchmark_pct']}%, "
                  f"excess {v['excess_pp']} pp; {v['holdings']} holdings" + (f"; NO PRICE {v['no_price']}" if v["no_price"] else "")
                  + f" -> {v['file']}")
        return
    if a.command == "valuation":
        from collections import Counter
        from . import valuation
        rows, out, profiled = valuation.run(c)
        cnt = Counter((x["metric_id"], x["status"]) for x in rows if x["ticker"] in set(profiled))
        print(f"{len(rows)} rows ({len({x['ticker'] for x in rows})} tickers) -> {out.relative_to(config.ROOT)}")
        print(f"{'metric (profiled tickers)':<22}{'ok':>5}{'not_found':>11}{'not_meaningful':>16}")
        for m in dict.fromkeys(x["metric_id"] for x in rows):
            print(f"{m:<22}{cnt[(m, 'ok')]:>5}{cnt[(m, 'not_found')]:>11}{cnt[(m, 'not_meaningful')]:>16}")
        return
    if a.command == "subsector-workbook":
        from . import subsector
        idx = subsector.run(c, [x for x in a.portfolio.split(",") if x] or None, [x for x in a.subsector.split(",") if x] or None)
        print(f"{'portfolio':<9}{'subsector':<24}{'members':>8}{'held':>6}{'peer':>6}{'pnl':>6}{'val':>6}{'macro':>6}{'mark':>6}")
        for r in idx:
            print(f"{r['portfolio']:<9}{r['subsector']:<24}{r['members']:>8}{r['holdings']:>6}{r['peer_table_rows']:>6}"
                  f"{r['peer_pnl_rows']:>6}{r['valuation_rows']:>6}{r['macro_rows']:>6}{r['cycle_marker_rows']:>6}")
        print(f"{len(idx)} sub-sectors -> cycles/{c}/subsectors/index.csv"); return
    if a.command in ("kpi-pack", "kpi-fetch"):
        from . import kpi
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        tk = [t for t in a.tickers.split(",") if t]
        if a.command == "kpi-pack":
            ts, skipped = kpi.scope_tickers(c, a.scope, tk)
            for t, why in skipped:
                print(f"SKIP {t}: {why}")
            res, outdir = kpi.build_packs(c, ts, a.mode)
            print(f"{'ticker':<12}{'input_plan':<18}{'lines':>6}{'est_tokens':>11}  missing")
            for r in res:
                print(f"{r['ticker']:<12}{r['input_plan']:<18}{r['lines']:>6}{r['est_tokens']:>11}  {r['missing'] or '-'}")
            print(f"{len(res)} packs, ~{sum(r['est_tokens'] for r in res)} tokens -> {outdir.relative_to(config.ROOT)}" + ("; profiles frozen to stocks/<T>/profile.yaml" if a.mode == "values" else ""))
        else:
            summ, counts, rech, out = kpi.fetch(c, a.scope, tk)
            print(f"{summ['rows']} rows for {summ['tickers']} stocks -> {out.relative_to(config.ROOT)}")
            print("by method/status:", summ["by_method_status"])
            print(f"page check: {summ['recheck']} recheck, {summ['not_found_after_recheck']} not_found after recheck "
                  f"(see {out.parent.relative_to(config.ROOT)}/recheck.csv); stocks with no extract file yet: {summ['no_extract_file']}")
            if summ["skipped_no_profile"]:
                print("skipped (no approved profile):", summ["skipped_no_profile"])
        return
    if a.command == "profile-pack":
        from . import profile_pack
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # the "NONE → web search" label
        res, outdir = profile_pack.run(c, [t for t in a.tickers.split(",") if t], a.group)
        print(f"{'ticker':<12}{'input_plan':<22}{'est_tokens':>10}  missing")
        for r in res:
            print(f"{r['ticker']:<12}{r['input_plan']:<22}{r['est_tokens']:>10}  {r['missing'] or '-'}"
                  + ("" if r["agrees"] == "yes" else f"   [coverage.csv says {r['coverage_input_plan']}]"))
        print(f"{len(res)} packs, ~{sum(r['est_tokens'] for r in res)} tokens -> {outdir.relative_to(config.ROOT)}"); return
    if a.command == "card-pack":
        from . import packs
        tk = [t for t in a.tickers.split(",") if t]
        if not tk:
            sys.exit("card-pack needs --tickers T1,T2")
        ts, hard, sizes = packs.run(c, only=tk)
        for t in ts:
            print(f"{t:<12}{sizes[t]:>8} chars  ~{sizes[t] // 4} tokens  -> cycles/{c}/stocks/{t}/pack.md")
        return
    if a.command == "subsector-pack":
        from . import subsector_pack
        for p, g, dest, n in subsector_pack.run(c, [x for x in a.portfolio.split(",") if x], a.group or "all"):
            print(f"{p}/{g:<22}{n:>8} chars  ~{n // 4} tokens  -> {dest.relative_to(config.ROOT)}")
        return
    if a.command == "packs":
        from . import packs
        ts, hard, sizes = packs.run(c, extra=[t for t in a.tickers.split(",") if t])
        big = sorted(sizes.items(), key=lambda kv: -kv[1])[:3]
        print(f"packs: {len(ts)} stocks -> cycles/{c}/stocks/<T>/pack.md (largest: {', '.join(f'{t} {n // 1000} KB' for t, n in big)}); "
              f"gaps by field: {dict(hard)} -> cycles/{c}/stage3/gaps.csv"); return
    if a.command in ("review-plan", "funnel", "assemble", "log-decisions"):
        from . import review
        ps = [x for x in a.portfolio.split(",") if x]
        if a.command == "review-plan":
            pl, dest = review.plan(c, ps or None, [t for t in a.tickers.split(",") if t] or None)
            print(f"review plan: {len(pl['stocks'])} stocks to card, "
                  f"{sum(len(v['groups']) for v in pl['portfolios'].values())} review groups -> {dest.relative_to(config.ROOT)}")
        elif a.command == "funnel":
            for p, v in review.funnel(c).items():
                print(f"{p}: {v['candidates']} un-held names, {v['ranked']} ranked, default shortlist {v['default_shortlist']}, "
                      f"not ranked {v['not_ranked']} -> cycles/{c}/stage8/{p}/funnel.md")
        elif a.command == "assemble":
            for p in ps:
                dest, n = review.assemble(c, p)
                print(f"{p}: {n} cards -> {dest.relative_to(config.ROOT)}")
        else:
            if len(ps) != 1 or not a.rebalance_date:
                sys.exit("log-decisions needs --portfolio <one> and --rebalance-date YYYY-MM-DD")
            lp, rp, n = review.log_decisions(c, ps[0], a.rebalance_date)
            print(f"{n} decisions -> {lp.relative_to(config.ROOT)}; register -> {rp.relative_to(config.ROOT)}")
        return
    if a.command == "universe-apply":
        from . import universe_review
        universe_review.apply(c); return
    _inputs(c)
    if a.command in ("init", "workbook"):
        _workbook(c, refresh=a.refresh, from_frozen=a.from_frozen)
    if a.command in ("init", "freshness"):
        _freshness(c)
    if a.command == "pull":
        from . import pull
        rows = pull.pull(c, extra=[t for t in a.tickers.split(",") if t], refresh=a.refresh)
        print(f"pulled {len(rows)} stocks -> cycles/{c}/stocks/; summary cycles/{c}/stage2/pull_summary.csv")
    if a.command == "init":
        print(f"\nStage 0 done. Gate G0: review cycles/{c}/stage0/freshness.md, then sign G0 in cycles/{c}/approvals.yaml.")
