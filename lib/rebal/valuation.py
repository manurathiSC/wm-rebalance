"""Revision step 1: valuation metrics computed by code from frozen files (no DB, no network).

Inputs (all frozen, all read-only):
  cycles/<c>/data/workbook/stock_master.csv                  numbers of record (8-Dec freeze)
  cycles/<c>/data/db/rebal_data_bank_valuation_<date>.csv    DB freeze (cross-check of the net-debt date)
  cycles/<c>/stocks/<T>/quarterly.csv                        screener.in quarterly P&L (Rs cr), for EBITDA TTM
  cycles/<c>/stocks/<T>/screener/page.html                   screener top ratios, parsed as TEXT only (never executed)
Output: cycles/<c>/data/valuation/valuation_metrics.csv, long: one row per ticker x metric.
Metric definitions: config/valuation_metrics.yaml. Missing input -> blank value + status not_found; never guessed.
"""
import csv
import datetime as dt
import glob
import json
import re
from pathlib import Path

from . import config

COLS = ["ticker", "business_type", "metric_id", "value", "unit", "status", "basis", "source", "date", "note"]
FIN_GROUPS = {"Banks", "Financial Services", "Insurance"}
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}
WB = "stock_master.csv"


def _f(x):
    try:
        return float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None


def _num(v, nd=2):
    return "" if v is None else round(v, nd)


def _qend(label):
    """'Sep 2026' -> (2026, 9, '2026-09-30')."""
    m, y = label.split()
    mo, yr = MONTHS[m[:3]], int(y)
    last = (dt.date(yr + (mo == 12), mo % 12 + 1, 1) - dt.timedelta(days=1)).isoformat()
    return yr, mo, last


def _ebitda_ttm(qfile):
    """Last 4 consecutive quarters of Operating Profit -> (sum, 'Dec 2025..Sep 2026', end date) or None."""
    if not qfile.exists():
        return None
    with open(qfile, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) < 4:
        return None
    last4 = rows[-4:]
    idx = []
    for r in last4:
        try:
            y, m, _ = _qend(r["period"])
        except (KeyError, ValueError):
            return None
        idx.append(y * 12 + m)
    if any(b - a != 3 for a, b in zip(idx, idx[1:])):
        return None                                          # gap in the quarters: do not sum
    vals = [_f(r["Operating Profit"]) for r in last4]
    if None in vals:
        return None
    return sum(vals), f"{last4[0]['period']}..{last4[-1]['period']}", _qend(last4[-1]["period"])[2]


def _screener_page(tdir):
    """Top ratios from screener page.html, read as text. Returns (dict, fetched_on) or ({}, '')."""
    html_f, json_f = tdir / "screener" / "page.html", tdir / "screener" / "page.json"
    if not html_f.exists():
        return {}, ""
    h = html_f.read_text(encoding="utf-8", errors="replace")
    i = h.find("top-ratios")
    seg = h[i:i + 6000] if i >= 0 else ""
    out = {}
    for m in re.finditer(r'<span class="name">\s*(.*?)\s*</span>\s*<span class="nowrap value">(.*?)</li>', seg, re.S):
        n = re.search(r'<span class="number">\s*([-\d,.]+)\s*</span>', m.group(2))
        if n:
            out[re.sub(r"\s+", " ", m.group(1))] = _f(n.group(1))
    fetched = ""
    if json_f.exists():
        try:
            fetched = json.loads(json_f.read_text(encoding="utf-8")).get("fetched_on", "")
        except ValueError:
            pass
    return out, fetched


def _btype(t):
    p = config.CONFIG / "stock_profiles" / f"{t}.yaml"
    if not p.exists():
        return ""
    m = re.search(r"^business_type:\s*(\S+)", p.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else ""


def run(cycle):
    cd = config.cycle_dir(cycle)
    master = list(csv.DictReader(open(cd / "data" / "workbook" / WB, encoding="utf-8-sig", newline="")))
    profiled = {Path(f).stem for f in glob.glob(str(config.CONFIG / "stock_profiles" / "*.yaml"))}
    tickers = {r["ticker"]: r for r in master}
    for t in profiled - set(tickers):
        tickers[t] = {"ticker": t}                          # profiled name missing from the workbook: all not_found
    db_files = sorted((cd / "data" / "db").glob("rebal_data_bank_valuation_*.csv"))
    db_date = db_files[-1].stem.rsplit("_", 1)[-1] if db_files else ""
    rows = []

    def add(t, bt, mid, val, unit, status, basis, source, date, note=""):
        rows.append({"ticker": t, "business_type": bt, "metric_id": mid, "value": val, "unit": unit, "status": status,
                     "basis": basis, "source": source, "date": date, "note": note})

    for t in sorted(tickers):
        r = tickers[t]
        bt = _btype(t)
        tdir = cd / "stocks" / t
        sp, sp_date = _screener_page(tdir)
        sp_src = f"stocks/{t}/screener/page.html top ratios"
        wb = lambda c: _f(r.get(c))                         # noqa: E731
        grp = r.get("gics_industry_group", "")
        fin = grp in FIN_GROUPS or str(r.get("net_debt_flag", "")).startswith("financial")
        px_date = (r.get("price_close_date") or "")[:10]
        in_wb = bool(r.get("Ticker Symbol")) and wb("mcap_scaled_in_cr") is not None
        add_wb = lambda mid, v, unit, col, date, note="": add(  # noqa: E731
            t, bt, mid, _num(v, 4), unit, "ok", "workbook", f"{WB} {col}", date, note)

        # ---- market cap
        mcap, mcap_date, mcap_src, mcap_basis = wb("mcap_scaled_in_cr"), px_date, f"{WB} mcap_scaled_in_cr", "workbook"
        if mcap is None and sp.get("Market Cap") is not None:
            mcap, mcap_date, mcap_src, mcap_basis = sp["Market Cap"], sp_date, f"{sp_src} Market Cap", "screener"
        if mcap is None:
            add(t, bt, "mcap_cr", "", "Rs cr", "not_found", "", "", "", "no market cap in workbook or screener page")
        else:
            add(t, bt, "mcap_cr", _num(mcap, 1), "Rs cr", "ok", mcap_basis, mcap_src, mcap_date)

        # ---- net debt (FY-end, same-date debt and cash)
        nd, nd_date, flag = wb("net_debt_fy_cr"), r.get("net_debt_fy_date", ""), r.get("net_debt_flag", "")
        if nd is not None:
            add(t, bt, "net_debt_cr", _num(nd, 1), "Rs cr", "ok", "DB FY-end", f"{WB} net_debt_fy_cr (DB freeze {db_date})", nd_date,
                f"debt and cash both at {nd_date}; negative = net cash; latest cash {r.get('cash_latest_cr', '')} Rs cr at {r.get('cash_latest_date', '')} not used")
        elif fin:
            add(t, bt, "net_debt_cr", "", "Rs cr", "not_meaningful", "", f"{WB} net_debt_flag", "", "financial company: debt is raw material")
        else:
            add(t, bt, "net_debt_cr", "", "Rs cr", "not_found", "", f"{WB} net_debt_flag", "", flag or "no net debt in workbook")

        # ---- EBITDA TTM
        eb = _ebitda_ttm(tdir / "quarterly.csv")
        if eb:
            ebitda, eb_basis, eb_date = eb[0], f"TTM {eb[1]}", eb[2]
            eb_src = f"stocks/{t}/quarterly.csv Operating Profit (screener.in, Rs cr)"
        elif wb("operating_profit_2026") is not None:
            ebitda, eb_basis, eb_date = wb("operating_profit_2026") / 1e7, "FY26 (fallback: no 4 consecutive quarters)", "2026-03-31"
            eb_src = f"{WB} operating_profit_2026 / 1e7"
        else:
            ebitda = None
        if ebitda is None:
            add(t, bt, "ebitda_ttm_cr", "", "Rs cr", "not_found", "", "", "", "no 4 consecutive quarters in quarterly.csv (recent listing?) and no FY26 operating profit in the workbook")
        elif fin:
            add(t, bt, "ebitda_ttm_cr", "", "Rs cr", "not_meaningful", eb_basis, eb_src, eb_date, "financial company")
        elif ebitda <= 0:
            add(t, bt, "ebitda_ttm_cr", _num(ebitda, 1), "Rs cr", "not_meaningful", eb_basis, eb_src, eb_date, "EBITDA <= 0")
        else:
            add(t, bt, "ebitda_ttm_cr", _num(ebitda, 1), "Rs cr", "ok", eb_basis, eb_src, eb_date)

        # ---- EV and EV/EBITDA
        dates = f"mcap at {mcap_date}; net debt at {nd_date}; EBITDA {eb[1] if eb else 'FY26'}" if (mcap is not None and nd is not None) else ""
        if mcap is not None and nd is not None:
            ev = mcap + nd
            add(t, bt, "ev_cr", _num(ev, 1), "Rs cr", "ok", "mcap + FY-end net debt", "derived: mcap_cr + net_debt_cr", mcap_date, dates)
            if ebitda is not None and ebitda > 0:
                add(t, bt, "ev_ebitda_ttm", _num(ev / ebitda, 2), "x", "ok", eb_basis, "derived: ev_cr / ebitda_ttm_cr", mcap_date, dates)
            elif ebitda is not None:
                add(t, bt, "ev_ebitda_ttm", "", "x", "not_meaningful", eb_basis, "derived", mcap_date, "EBITDA <= 0")
            else:
                add(t, bt, "ev_ebitda_ttm", "", "x", "not_found", "", "derived", "", "no EBITDA")
        else:
            st = "not_meaningful" if fin else "not_found"
            why = "financial company" if fin else ("no market cap" if mcap is None else f"no net debt ({flag or 'blank'})")
            add(t, bt, "ev_cr", "", "Rs cr", st, "", "derived", "", why)
            add(t, bt, "ev_ebitda_ttm", "", "x", st, "", "derived", "", why)

        # ---- P/E LTM
        pe, eps_ltm = wb("pe"), wb("eps_ltm_db")
        if pe is not None:
            add_wb("pe_ltm", pe, "x", "pe", px_date)
        elif sp.get("Stock P/E") is not None:
            add(t, bt, "pe_ltm", _num(sp["Stock P/E"], 2), "x", "ok", "screener", f"{sp_src} Stock P/E", sp_date, "screener basis, not the workbook")
        elif eps_ltm is not None and eps_ltm <= 0:
            add(t, bt, "pe_ltm", "", "x", "not_meaningful", "", f"{WB} eps_ltm_db", px_date, "LTM EPS <= 0")
        else:
            add(t, bt, "pe_ltm", "", "x", "not_found", "", "", "", "no pe in workbook or screener page")

        # ---- 5-year average EPS metrics
        e5 = wb("eps_5y_avg")
        for mid, col in (("pe_on_5y_avg_eps", "pe_on_5y_avg_eps"), ("ltm_vs_5y_avg_eps", "ltm_vs_5y_avg_eps")):
            v = wb(col)
            if v is not None:
                add_wb(mid, v, "x", col, px_date, f"mean EPS FY22-26 = {e5} (DB freeze {db_date})")
            elif r.get("eps_fy22_26", "") and "null" not in r["eps_fy22_26"]:
                add(t, bt, mid, "", "x", "not_meaningful", "", f"{WB} eps_fy22_26", "", "mean of FY22-26 EPS <= 0")
            else:
                add(t, bt, mid, "", "x", "not_found", "", f"{WB} eps_fy22_26", "",
                    f"fewer than 5 FY EPS in the DB freeze: {r['eps_fy22_26']}" if r.get("db_snapshot") else (flag or "no DB row"))

        # ---- P/B
        pb = wb("pb_derived")
        px, bv = sp.get("Current Price"), sp.get("Book Value")
        if pb is not None:
            add_wb("pb", pb, "x", "pb_derived", px_date, "mcap / total equity FY26 (31-Mar-26)")
        elif px and bv and bv > 0:
            add(t, bt, "pb", _num(px / bv, 2), "x", "ok", "screener", f"{sp_src} Current Price / Book Value", sp_date, "screener basis, not the workbook")
        elif bv is not None and bv <= 0:
            add(t, bt, "pb", "", "x", "not_meaningful", "", sp_src, sp_date, "book value <= 0")
        else:
            add(t, bt, "pb", "", "x", "not_found", "", "", "", "no pb_derived and no screener page")

        # ---- dividend / distribution yield
        dy = sp.get("Dividend Yield")
        if dy is not None:
            note = ("screener counts only the dividend part of REIT/InvIT distributions; may understate: check distribution per unit in the deck"
                    if bt in ("rent_owner", "contracted_cash_flow") and not in_wb else "")
            add(t, bt, "dividend_yield", _num(dy, 2), "%", "ok", "screener", f"{sp_src} Dividend Yield", sp_date, note)
        else:
            add(t, bt, "dividend_yield", "", "%", "not_found", "", "", "", "no screener page or no yield on it")

        # ---- pe_median (reference)
        pm = wb("pe_median")
        if pm is not None:
            add_wb("pe_median", pm, "x", "pe_median", px_date, f"GICS industry group: {grp}")
        else:
            add(t, bt, "pe_median", "", "x", "not_found", "", f"{WB} pe_median", "", "no GICS industry group in the workbook")

    out = cd / "data" / "valuation" / "valuation_metrics.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    config.record_stage(cycle, "valuation", rows=len(rows), tickers=len(tickers), profiled=len(profiled),
                        file=str(out.relative_to(config.ROOT)), db_freeze=db_date)
    return rows, out, sorted(profiled)
