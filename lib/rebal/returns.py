"""Stage 5: performance vs benchmark, per-stock returns and attribution, per portfolio (REBALANCE_SYSTEM.md 5.5).

Inputs (all frozen first):
  cycles/<c>/data/redash/1235_rebalances_<pulled>.csv   Redash 1235 (scidList = all cycle scids): constituents + weights
  cycles/<c>/data/redash/2396_index_<pulled>.csv        Redash 2396 (scids): daily portfolio index
      -> freeze them with `rebal.py redash-freeze --file1235 <mcp result> --file2396 <mcp result>` (the coordinating
         agent runs the two Redash MCP queries; no Redash key lives in this code)
  DB merged_historical_data_with_rics (stock closes), index_price_data (benchmarks), read-only
  <portfolio>/universe.csv (sub-sector peers) when the portfolio has one; else peers = holdings in the same
  smallcase_meta segment (Metal / Realty until they are ported), and the page says so.

Dates: start = the last rebalance (inputs.last_rebalance, checked against 1235); end = cutoff_date, blank = the
workbook's price date; a non-trading end moves back to the last day with both a portfolio and a benchmark close.

Writes <portfolio folder>/rebalance_<c>/data/:
  returns_periods_<scid>.csv   since rebalance / 3M / 1Y / 3Y / since inception: portfolio, benchmark, excess
  returns_<scid>.csv           per holding: start weight, return, contribution, vs benchmark, peer return,
                               attribution (benchmark / sub-sector / stock-specific), peers used
  universe_returns_<scid>.csv  every universe name's return over the same dates (for the sub-sector view)
  returns_<scid>.md            the performance block that opens the decisions page
"""
import csv
import datetime as dt
import json
from collections import defaultdict

from . import config, sources

RD = "data/redash"


def freeze_redash(cycle, f1235, f2396):
    """MCP result files -> dated CSVs in cycles/<c>/data/redash/."""
    out = config.cycle_dir(cycle) / RD
    out.mkdir(parents=True, exist_ok=True)
    done = {}
    for qid, f, name in (("1235", f1235, "rebalances"), ("2396", f2396, "index")):
        d = json.load(open(f, encoding="utf-8"))
        rows = (d.get("result") or d)["query_result"]["data"]["rows"]
        dest = out / f"{qid}_{name}_{config.today()}.csv"
        cols = list(dict.fromkeys(k for r in rows for k in r))
        with open(dest, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
        done[qid] = {"file": dest.name, "rows": len(rows)}
    config.record_stage(cycle, "redash_freeze", **done)
    return done


def _latest(cycle, prefix):
    fs = sorted((config.cycle_dir(cycle) / RD).glob(f"{prefix}_*.csv"))
    if not fs:
        raise SystemExit(f"no {prefix} file in cycles/{cycle}/{RD}; run the Redash queries and `redash-freeze` first")
    return fs[-1]


def _d(s):
    return dt.date.fromisoformat(str(s)[:10].replace("/", "-"))


def closes(tickers, on, table="merged_historical_data_with_rics", lookback=10):
    """{ticker: (date, close)} = last close on or before `on` (within `lookback` days)."""
    if not tickers:
        return {}
    rows = sources.query(f"""select distinct on (ticker) ticker, date, close from {table}
                             where ticker = any(%s) and date <= %s and date >= %s
                             order by ticker, date desc""", (list(tickers), on, on - dt.timedelta(days=lookback)))
    out = {r["ticker"]: (_d(r["date"]), float(r["close"])) for r in rows if r["close"] is not None}
    miss = [t for t in tickers if t not in out]
    if miss and table == "merged_historical_data_with_rics":
        # REITs / InvITs are not in the stock table; mcap_based_universe carries their unit closes (instrument_class 'trust')
        for t, v in closes(miss, on, table="mcap_based_universe", lookback=lookback).items():
            out[t] = v
            TRUST_PRICED.add(t)
    return out


TRUST_PRICED = set()


def index_series(name, start, end):
    rows = sources.query("select date, close from index_price_data where ticker=%s and date between %s and %s order by date",
                         (name, start, end))
    return {_d(r["date"]): float(r["close"]) for r in rows if r["close"] is not None}


def _on_or_before(series, d):
    ks = [k for k in series if k <= d]
    return (max(ks), series[max(ks)]) if ks else (None, None)


def _maxdd(series, start, end):
    peak, dd = None, 0.0
    for k in sorted(series):
        if k < start or k > end:
            continue
        v = series[k]
        peak = v if peak is None or v > peak else peak
        dd = min(dd, v / peak - 1)
    return dd


def _pct(x, nd=1):
    return "" if x is None else round(x * 100, nd)


def _isin_map(cycle):
    p = config.cycle_dir(cycle) / "data" / "workbook" / "stock_master.csv"
    m = {}
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r.get("ISIN"):
            m[r["ISIN"]] = r["ticker"]
    return m, r.get("price_close_date", "")


def run(cycle):
    inp = config.load_inputs(cycle)
    reg = config.portfolios()
    f1235, f2396 = _latest(cycle, "1235_rebalances"), _latest(cycle, "2396_index")
    reb = list(csv.DictReader(open(f1235, encoding="utf-8")))
    idx = defaultdict(dict)
    for r in csv.DictReader(open(f2396, encoding="utf-8")):
        idx[r["_id.scid"]][_d(r["_id.date"])] = float(r["index"])
    isin, _ = _isin_map(cycle)
    wb_price_date = None
    for r in csv.DictReader(open(config.cycle_dir(cycle) / "data" / "workbook" / "stock_master.csv", encoding="utf-8")):
        if r.get("price_close_date"):
            wb_price_date = _d(r["price_close_date"]); break
    end_req = _d(inp["cutoff_date"]) if inp.get("cutoff_date") else wb_price_date
    out = {}
    for p in inp["portfolios"]:
        pr = reg[p]
        scid, bname = pr["scid"], pr["benchmark"]["db_ticker"]
        dates = sorted({r["date"] for r in reb if r["scid"] == scid})
        start = _d(dates[-1])
        lr = (inp.get("last_rebalance") or {}).get(scid)
        notes = []
        if lr and _d(lr) != start:
            notes.append(f"inputs.last_rebalance {lr} differs from Redash 1235 latest {start}; 1235 used")
        pidx = idx[scid]
        bser = index_series(bname, min(pidx) - dt.timedelta(days=10), end_req)
        ref = pr["benchmark"].get("reference")
        rser = index_series(ref, start - dt.timedelta(days=10), end_req) if ref else {}
        end = max(d for d in pidx if d <= end_req and _on_or_before(bser, d)[0] == d)
        if end != end_req:
            notes.append(f"end moved from {end_req} to {end} (last day with portfolio and benchmark closes)")
        if wb_price_date and end != wb_price_date:
            notes.append(f"workbook price date is {wb_price_date}; returns end {end}")

        # ---- portfolio vs benchmark, by period ----
        inception = min(pidx)
        periods = [("since last rebalance", start), ("3 months", end - dt.timedelta(days=91)),
                   ("1 year", end - dt.timedelta(days=365)), ("3 years", end - dt.timedelta(days=3 * 365)),
                   ("since inception", inception)]
        prow = []
        for label, s in periods:
            if s < inception:
                prow.append({"period": label, "from": "", "to": end, "portfolio_pct": "", "benchmark_pct": "", "excess_pp": "",
                             "note": f"before the portfolio index starts ({inception})"}); continue
            ps, pv = _on_or_before(pidx, s); pe, pv1 = _on_or_before(pidx, end)
            bs, bv = _on_or_before(bser, s); be, bv1 = _on_or_before(bser, end)
            pr_, br_ = pv1 / pv - 1, (bv1 / bv - 1) if bv else None
            prow.append({"period": label, "from": ps, "to": pe, "portfolio_pct": _pct(pr_, 2), "benchmark_pct": _pct(br_, 2),
                         "excess_pp": _pct(pr_ - br_, 2) if br_ is not None else "",
                         "note": "" if bs == ps else f"benchmark start {bs}"})
        dd_p, dd_b = _maxdd(pidx, start, end), _maxdd(bser, start, end)
        bret = bser[_on_or_before(bser, end)[0]] / bser[_on_or_before(bser, start)[0]] - 1
        rret = (rser[_on_or_before(rser, end)[0]] / rser[_on_or_before(rser, start)[0]] - 1) if rser else None

        # ---- holdings at the last rebalance ----
        hold = [r for r in reb if r["scid"] == scid and r["date"] == dates[-1]]
        for h in hold:
            h["nse"] = isin.get(h.get("ISIN"), h["ticker"])
        # peers
        uni_p = config.ROOT / pr["folder"] / "universe.csv"
        if uni_p.exists():
            uni = list(csv.DictReader(open(uni_p, encoding="utf-8")))
            sub_of = {u["ticker"]: u["subsector"] for u in uni}
            peer_src = f"{pr['folder']}/universe.csv (approved sub-sectors)"
        else:
            seg = {x["ticker"]: x["segment"] for x in sources.holdings(scid)}
            uni = [{"ticker": h["nse"], "subsector": seg.get(h["nse"], "")} for h in hold]
            sub_of = {u["ticker"]: u["subsector"] for u in uni}
            peer_src = "holdings in the same smallcase_meta segment (no universe.csv yet for this portfolio)"
        names = {u["ticker"] for u in uni} | {h["nse"] for h in hold}
        c0, c1 = closes(names, start), closes(names, end)
        ret = {t: (c1[t][1] / c0[t][1] - 1) if t in c0 and t in c1 and c0[t][1] else None for t in names}
        by_sub = defaultdict(list)
        for t, s in sub_of.items():
            by_sub[s].append(t)
        rows = []
        for h in hold:
            t, w = h["nse"], float(h["weight"])
            s = sub_of.get(t, "")
            peers = [x for x in by_sub.get(s, []) if x != t and ret.get(x) is not None]
            peer = sum(ret[x] for x in peers) / len(peers) if peers else None
            r = ret.get(t)
            rows.append({"ticker": t, "name": h["name"], "subsector": s, "weight_start_pct": round(w * 100, 2),
                         "return_pct": _pct(r), "contribution_pp": _pct(w * r, 2) if r is not None else "",
                         "vs_benchmark_pp": _pct(r - bret) if r is not None else "",
                         "peer_return_pct": _pct(peer), "n_peers": len(peers),
                         "attr_benchmark_pp": _pct(bret), "attr_subsector_pp": _pct(peer - bret) if peer is not None else "",
                         "attr_stock_specific_pp": _pct(r - peer) if r is not None and peer is not None else "",
                         "start_close": c0.get(t, (None, ""))[1], "start_close_date": c0.get(t, ("", ""))[0],
                         "end_close": c1.get(t, (None, ""))[1], "end_close_date": c1.get(t, ("", ""))[0],
                         "peers": " ".join(sorted(peers)), "redash_ticker": h["ticker"]})
        rows.sort(key=lambda x: -(x["contribution_pp"] if x["contribution_pp"] != "" else -99))
        missing = [x["ticker"] for x in rows if x["return_pct"] == ""]
        sum_contrib = sum(x["contribution_pp"] for x in rows if x["contribution_pp"] != "")
        port_ret = pidx[_on_or_before(pidx, end)[0]] / pidx[_on_or_before(pidx, start)[0]] - 1

        # ---- write ----
        d = config.ROOT / pr["folder"] / f"rebalance_{cycle}" / "data"
        d.mkdir(parents=True, exist_ok=True)
        for fname, data in ((f"returns_periods_{scid}.csv", prow), (f"returns_{scid}.csv", rows)):
            with open(d / fname, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
        urows = [{"ticker": t, "subsector": sub_of.get(t, ""), "held": t in {h["nse"] for h in hold},
                  "return_pct": _pct(ret.get(t)), "vs_benchmark_pp": _pct(ret[t] - bret) if ret.get(t) is not None else "",
                  "start_close_date": c0.get(t, ("", ""))[0], "end_close_date": c1.get(t, ("", ""))[0]} for t in sorted(names)]
        with open(d / f"universe_returns_{scid}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(urows[0])); w.writeheader(); w.writerows(urows)
        sub_med = {}
        for s, ts in by_sub.items():
            v = sorted(ret[x] for x in ts if ret.get(x) is not None)
            if v:
                sub_med[s] = (v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2, len(v))
        valid = [x for x in rows if x["return_pct"] != ""]
        L = [f"# Performance: {pr['name']} ({scid}) vs {pr['benchmark']['name']}", "",
             f"Since the last rebalance: **{start} to {end}**. Portfolio {_pct(port_ret, 2)}%, "
             f"{pr['benchmark']['name']} {_pct(bret, 2)}%, **excess {_pct(port_ret - bret, 2)} pp**."
             + (f" Reference {ref}: {_pct(rret, 2)}%." if rret is not None else ""), "",
             f"Sources: Redash 2396 daily index (`{f2396.name}`), Redash 1235 weights (`{f1235.name}`), DB `index_price_data` "
             f"({bname}), DB `merged_historical_data_with_rics` closes. Built {config.today()}.", ""]
        L += [f"- {n}" for n in notes]
        L += ["", "| Period | From | To | Portfolio % | Benchmark % | Excess pp | Note |", "|---|---|---|---|---|---|---|"]
        L += [f"| {r['period']} | {r['from']} | {r['to']} | {r['portfolio_pct']} | {r['benchmark_pct']} | {r['excess_pp']} | {r['note']} |" for r in prow]
        def _ls(xs, key, unit):
            return ", ".join("{} {}{}".format(x["ticker"], ("%+.2f" % x[key]) if unit == "pp" else x[key], " pp" if unit == "pp" else "%")
                             for x in xs)
        best = sorted(valid, key=lambda x: -x["return_pct"])[:3]
        worst = sorted(valid, key=lambda x: x["return_pct"])[:3]
        L += ["", f"Max drawdown since the last rebalance: portfolio {_pct(dd_p)}%, benchmark {_pct(dd_b)}%.", "",
              f"Best: {_ls(best, 'return_pct', '%')}. Worst: {_ls(worst, 'return_pct', '%')}.",
              f"Top contributors: {_ls(valid[:3], 'contribution_pp', 'pp')}. Top detractors: {_ls(valid[::-1][:3], 'contribution_pp', 'pp')}.", "",
              f"Check: sum of (start weight x return) = {sum_contrib:.2f} pp vs portfolio index {_pct(port_ret, 2)}% "
              f"(gap = dividends, corporate actions, intra-period changes)." + (f" **No price for: {', '.join(missing)}**." if missing else "")
              + (f" Priced from DB `mcap_based_universe` (trust units; price only, distributions not added back): "
                 f"{', '.join(sorted(TRUST_PRICED & {x['ticker'] for x in rows}))}." if TRUST_PRICED & {x['ticker'] for x in rows} else ""), "",
              "## Per holding: return and attribution", "",
              f"Attribution = benchmark + sub-sector (equal-weight peers excluding the stock, minus benchmark) + stock-specific. "
              f"Peers: {peer_src}.", "",
              "| Ticker | Sub-sector | Start wt % | Return % | Contribution pp | vs bench pp | Peers (n) % | Sub-sector pp | Stock-specific pp |",
              "|---|---|---|---|---|---|---|---|---|"]
        L += [f"| {x['ticker']} | {x['subsector']} | {x['weight_start_pct']} | {x['return_pct']} | {x['contribution_pp']} | {x['vs_benchmark_pp']} | "
              f"{x['peer_return_pct']} ({x['n_peers']}) | {x['attr_subsector_pp']} | {x['attr_stock_specific_pp']} |" for x in rows]
        L += ["", "## Sub-sector medians over the same dates (universe)", "", "| Sub-sector | Names priced | Median return % | vs bench pp |", "|---|---|---|---|"]
        L += [f"| {s} | {n} | {_pct(m)} | {_pct(m - bret)} |" for s, (m, n) in sorted(sub_med.items(), key=lambda kv: -kv[1][0])]
        (d / f"returns_{scid}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
        out[p] = {"start": str(start), "end": str(end), "portfolio_pct": _pct(port_ret, 2), "benchmark_pct": _pct(bret, 2),
                  "excess_pp": _pct(port_ret - bret, 2), "holdings": len(rows), "no_price": missing,
                  "file": str((d / f'returns_{scid}.md').relative_to(config.ROOT))}
    config.record_stage(cycle, "returns", portfolios=out)
    return out
