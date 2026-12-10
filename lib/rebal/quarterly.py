"""Stage 3b: quarterly P&L (13 quarters) from screener.in for every tier-B stock, checked against the workbook.

Tier B = the stocks pulled in stage 2 (stage2/pull_summary.csv: holdings + watchlist + --tickers) plus any --tickers.
Source: the company's screener.in page, frozen once per cycle (stocks/<T>/screener/page.html, consolidated first).
Writes  stocks/<T>/quarterly.csv  one row per quarter: period, period_end, Sales, YoY Sales growth, Expenses,
                                  Operating Profit, OPM %, Other Income, Interest, Depreciation, Profit before tax,
                                  Tax %, Net Profit, EPS in Rs (+ source_url, basis, pulled_on). Rs crore; % rows in %.
        stage3/quarterly_check.csv  screener Net Profit vs the workbook's last 8 quarters (quarterly_net_income_last8_cr)
                                  -> match / differs (>max(2%, Rs 1 cr) on any quarter) / no workbook series.
The workbook stays the number of record; a "differs" row is shown on the card (minority interest, restatement,
standalone vs consolidated), never silently resolved.
"""
import csv
import json

from . import config, screener


def tier_b(cycle, extra=()):
    p = config.cycle_dir(cycle) / "stage2" / "pull_summary.csv"
    ts = [r["ticker"] for r in csv.DictReader(open(p, encoding="utf-8"))] if p.exists() else []
    return sorted(set(ts) | set(extra))


def _wb_series(cycle):
    p = config.cycle_dir(cycle) / "data" / "workbook" / "stock_master.csv"
    out = {}
    for r in csv.DictReader(open(p, encoding="utf-8")):
        try:
            out[r["ticker"]] = json.loads(r["quarterly_net_income_last8_cr"]) if r["quarterly_net_income_last8_cr"] else None
        except ValueError:
            out[r["ticker"]] = None
    return out


def compare(scr, wb):
    """Align the workbook's last 8 (oldest -> newest, ending at the latest reported quarter) with screener's last 8."""
    if not wb:
        return "no workbook series", ""
    s = [r.get("Net Profit") for r in scr][-len(wb):]
    if len(s) < len(wb):
        return "screener has fewer quarters", ""
    diffs = []
    for i, (a, b) in enumerate(zip(s, wb)):
        if a is None or b is None:
            continue
        if abs(a - b) > max(abs(b) * 0.02, 1.0):
            diffs.append(f"{scr[-len(wb) + i]['period']}: screener {a:g} vs workbook {b:g}")
    # one-quarter shift = workbook not yet updated for the latest quarter
    if diffs and len(s) >= 2:
        s_shift = [r.get("Net Profit") for r in scr][-len(wb) - 1:-1]
        if len(s_shift) == len(wb) and all(a is not None and b is not None and abs(a - b) <= max(abs(b) * 0.02, 1.0)
                                           for a, b in zip(s_shift, wb)):
            return "workbook one quarter behind", f"workbook ends at {scr[-2]['period']}; screener has {scr[-1]['period']}"
    hint = ""
    if diffs and all(a is not None and b is not None and a >= b for a, b in zip(s, wb)):
        hint = " | screener >= workbook in every quarter: likely minority interest (screener = total profit, workbook = owners' share)"
    return ("match" if not diffs else f"differs on {len(diffs)} of {len(wb)}"), "; ".join(diffs[:4]) + hint


def run(cycle, extra=(), refresh=False):
    sess = screener.Session()
    wb = _wb_series(cycle)
    checks = []
    for t in tier_b(cycle, extra):
        html, meta = sess.company_page(cycle, t, refresh)
        row = {"ticker": t, "basis": meta.get("basis", ""), "quarters": 0, "latest": "", "status": "", "detail": "",
               "source_url": meta.get("url", ""), "pulled_on": meta.get("fetched_on", "")}
        q = screener.quarterly_from_html(html) if html else []
        if not q:
            row.update(status="no screener numbers", detail=meta.get("error", "quarterly table empty"))
            checks.append(row)
            print(f"{t}: {row['detail']}")
            continue
        run_len = screener.continuous_tail(q)
        if run_len < len(q):
            q = q[-run_len:]           # keep only the unbroken recent run; older, disconnected columns are dropped
        cols = ["period", "period_end"] + [k for k in q[-1] if k not in ("period", "period_end")]
        dest = config.cycle_dir(cycle) / "stocks" / t / "quarterly.csv"
        with open(dest, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=cols + ["source_url", "basis", "pulled_on"], extrasaction="ignore")
            w.writeheader()
            w.writerows({**r, "source_url": meta["url"], "basis": meta["basis"], "pulled_on": meta["fetched_on"]} for r in q)
        st, det = compare(q, wb.get(t))
        row.update(quarters=len(q), latest=q[-1]["period"], status=st, detail=det)
        checks.append(row)
        print(f"{t}: {len(q)} quarters to {q[-1]['period']} ({meta['basis']}); vs workbook: {st}")
    out = config.cycle_dir(cycle) / "stage3" / "quarterly_check.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(checks[0])); w.writeheader(); w.writerows(checks)
    from collections import Counter
    summ = dict(Counter(r["status"].split(" on ")[0] for r in checks))
    config.record_stage(cycle, "quarterly", stocks=len(checks), check=summ)
    return checks, summ
