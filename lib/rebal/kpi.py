"""Revision step 9: the fixed quarterly KPI fetch.

  kpi-pack   one EXTRACTION PACK per stock: cycles/<c>/data/kpi/packs/<T>.txt
             = a fixed form header (one line per `kpis` row and per `guidance` row of the stock's profile)
             + the source text from profile_pack.build_one() (frozen deck / broker / concall, `--- page N ---` markers).
             Also freezes the profile as it is now to cycles/<c>/stocks/<T>/profile.yaml (a copy).
  kpi-fetch  1. code rows  (method: code): screener quarterly P&L lines, DB-freeze EPS / debt / cash, workbook fields,
                valuation metrics. Each row names its source file and field.
             2. merges the rows the extraction agents wrote to cycles/<c>/data/kpi/extract/<T>.csv (method: extract)
             3. page check by code: the cited value (or a reasonable rounding of it) must appear in the text of the
                cited page of the cited file, in that stock's pack. Failure -> status `recheck` + recheck.csv; a row
                that fails again after the agent re-wrote it -> `not_found` (state: data/kpi/check_state.csv).
             -> cycles/<c>/data/kpi/kpi_values.csv (columns COLS below), kpi_fetch entry in status.yaml.

Comparators (added after the first 14 columns): py_* = same period a year ago, pq_* = previous quarter, each with value,
period, source_file, page. Code rows take them from screener quarterly.csv. Extract rows: the agents fill them, either in the
main extract CSV or (cheaper, values already fetched) in `kpi-pack --mode comparators` -> packs_cmp/<T>.txt, answered in
extract_cmp/<T>.csv (columns CMP_COLS); fetch overlays that file on the extract rows. The page check applies to py and pq too;
a failing comparator is blanked with a note and never fails or rechecks the main value. A value `not_disclosed` is allowed and
not page-checked. Old extract CSVs without the columns load with comparators empty.

Third comparator pye_* = the last financial year-end value as printed (31-Mar-2026 for a March year-end company; ENRIN, September
year-end: 30-Sep-2025), for balance-sheet / ratio lines only (never a quarterly flow line; see pye_eligible). Columns pye_value,
pye_period, pye_source_file, pye_page follow the pq_* columns. Code rows leave it empty. Filled in the main extract CSV, in the
comparator-fill CSV (at the end of its columns), or in `kpi-pack --mode pye` -> packs_pye/<T>.txt, answered in extract_pye/<T>.csv
(columns PYE_OUT_COLS); fetch overlays extract_cmp then extract_pye before the page check, which treats pye like py and pq.

Scopes: holdings_infra_aidc (status `held` in stage1/infra + stage1/ai_dc candidate_status.csv), holdings (every
profile with status: approved), can_add (coverage.csv group can_add, profile approved or draft_haiku; see OK_STATUS).
kpi-fetch replaces only the rows of the stocks in the run; other stocks' rows in kpi_values.csv are kept.
Frozen files only; no DB connection. Downloaded files are read as text, never executed. Run with python -I.
"""
import csv
import re
import shutil
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

import yaml

from . import config

COLS = ["ticker", "kpi_id", "period", "value", "unit", "basis", "guidance_value", "guidance_period",
        "source_file", "page", "source_date", "method", "status", "note"]
CMP_FIELDS = ["value", "period", "source_file", "page"]
CMP_COLS_NEW = [f"{p}_{f}" for p in ("py", "pq") for f in CMP_FIELDS]
PYE_COLS = [f"pye_{f}" for f in CMP_FIELDS]                         # last financial year-end, after the pq_* columns
COLS = COLS + CMP_COLS_NEW + PYE_COLS
CMP_OUT_COLS = ["ticker", "kpi_id"] + CMP_COLS_NEW + ["note"] + PYE_COLS   # answer file of the comparator-fill mode (pye last: old files stay valid)
PYE_OUT_COLS = ["ticker", "kpi_id"] + PYE_COLS + ["note"]          # answer file of `kpi-pack --mode pye`
CMP_KEYS = ("py", "pq", "pye")
FY_END_HINT = {"ENRIN": "30-Sep-2025"}                              # default 31-Mar-2026; others: as the document prints it
NOT_DISCLOSED = "not_disclosed"
STATUSES = {"ok", "not_disclosed", "not_found", "definition_changed", "recheck"}
SCOPES = ("holdings_infra_aidc", "holdings", "can_add")
FILE_RE = re.compile(r"^===== FILE: (.+?) \((\w+)\) =====\s*$", re.M)
PAGE_RE = re.compile(r"^--- page (\d+) ---\s*$", re.M)


# ---------------------------------------------------------------- paths / scope
def kpi_dir(cycle):
    return config.cycle_dir(cycle) / "data" / "kpi"


def _rel(p):
    return p.relative_to(config.ROOT).as_posix()


def _read_csv(p):
    with open(p, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def load_profile(t):
    p = config.CONFIG / "stock_profiles" / f"{t}.yaml"
    return yaml.safe_load(open(p, encoding="utf-8")) if p.exists() else None


# Profile statuses each scope accepts. Holdings use approved profiles only. Can-add names have Haiku drafts
# (approved only at S4, when shortlisted); web-only drafts (draft_haiku_web) have no documents to extract from.
OK_STATUS = {"holdings_infra_aidc": {"approved"}, "holdings": {"approved"},
             "can_add": {"approved", "draft_haiku"}}


def profiles_with_status(statuses):
    """-> {ticker: profile} for profiles whose status is in `statuses`; also {ticker: status} for all profiles."""
    out, every = {}, {}
    for p in sorted((config.CONFIG / "stock_profiles").glob("*.yaml")):
        d = yaml.safe_load(open(p, encoding="utf-8")) or {}
        t = d.get("ticker") or p.stem
        every[t] = d.get("status")
        if d.get("status") in statuses:
            out[t] = d
    return out, every


def approved_profiles():
    return profiles_with_status({"approved"})[0]


def scope_tickers(cycle, scope="holdings_infra_aidc", tickers=None):
    """-> (tickers whose profile status the scope accepts (OK_STATUS), skipped list of (ticker, reason)).
    With --tickers, the scope still decides which statuses are accepted."""
    if scope not in OK_STATUS:
        raise SystemExit(f"scope must be one of {SCOPES}")
    appr, every = profiles_with_status(OK_STATUS[scope])
    if tickers:
        want = list(dict.fromkeys(tickers))
    elif scope == "holdings":
        want = sorted(appr)
    elif scope == "holdings_infra_aidc":
        want = set()
        for p in ("infra", "ai_dc"):
            f = config.cycle_dir(cycle) / "stage1" / p / "candidate_status.csv"
            want |= {r["ticker"] for r in _read_csv(f) if r["status"] == "held"}
        want = sorted(want)
    elif scope == "can_add":
        cov = _read_csv(config.cycle_dir(cycle) / "profiles" / "coverage.csv")
        want = sorted(r["ticker"] for r in cov if r["group"] == "can_add")
    else:
        raise SystemExit(f"scope must be one of {SCOPES}")
    ok = [t for t in want if t in appr]
    return ok, [(t, f"profile status not accepted for scope {scope}: {every.get(t, 'no profile')}")
                for t in want if t not in appr]


# ---------------------------------------------------------------- the form (from the profile)
def _slug(s, n=40):
    return re.sub(r"[^a-z0-9]+", "_", str(s).lower()).strip("_")[:n]


# ---- shared KPIs: the sub-sector / layer KPIs of the sector config (entries with `id` + `shared: true`) ----
_SECTORS = (("infra", "subsectors", "infra_tracker"), ("ai_dc", "layers", "ai_dc_theme"))
# hint only: shared id -> regex on a profile kpi id (agent decides)
_ALIAS = {"ebitda_margin": r"^(consolidated_|core_)?ebitda_margin(_q2)?$", "order_book": r"^order_(book|backlog)",
          "order_inflow": r"^order_inflow", "net_debt": r"^net_debt$", "sales_volume": r"volume",
          "capacity_utilisation": r"utili[sz]ation", "ebitda_per_tonne": r"ebitda_per_t", "ebitda": r"^(consolidated_)?ebitda(_q2)?$",
          "pat": r"^pat(_q2)?$", "revenue_growth": r"revenue_growth", "receivable_days": r"receivable|debtor",
          "dpu": r"^dpu", "net_debt_to_ebitda": r"net_debt_to_ebitda", "cuf": r"^cuf|plf"}


def shared_kpis(ticker):
    """Shared KPI lines for the ticker's sub-sector(s) / layer(s): [{id, name, def, source, subsector}]; ids deduped."""
    out, seen = [], set()
    for cfg, key, folder in _SECTORS:
        uf = config.ROOT / folder / "universe.csv"
        if not uf.exists():
            continue
        subs = [r["subsector"] for r in _read_csv(uf) if r["ticker"] == ticker]
        if not subs:
            continue
        d = yaml.safe_load(open(config.CONFIG / "sectors" / f"{cfg}.yaml", encoding="utf-8")) or {}
        for sub in subs:
            for k in ((d.get(key) or {}).get(sub) or {}).get("kpis") or []:
                if k.get("shared") and k.get("id") and k["id"] not in seen:
                    seen.add(k["id"])
                    out.append({"id": k["id"], "name": k["name"], "def": k.get("def", ""), "source": k.get("source", ""),
                                "subsector": f"{cfg}/{sub}"})
    return out


def form_rows(profile, results_quarter, ticker=None):
    """One dict per form line: line, kind(kpi|guidance), kpi_id, name, unit, where, period, basis, extra."""
    q_label = f"Q{results_quarter[1]} FY{results_quarter[4:]}" if re.match(r"^Q\dFY\d\d$", results_quarter) else results_quarter
    rows, seen = [], set()
    for i, k in enumerate(profile.get("kpis") or [], 1):
        kid = str(k["id"])
        lat = k.get("latest") or {}
        rows.append({"line": f"K{i:02d}", "kind": "kpi", "kpi_id": kid, "name": k.get("name_in_document", ""),
                     "unit": k.get("unit", ""), "where": k.get("where", ""), "kpi_kind": k.get("kind", ""),
                     "period": str(lat.get("period") or q_label), "basis": str(lat.get("base") or ""), "extra": ""})
        seen.add(kid)
    for i, g in enumerate(profile.get("guidance") or [], 1):
        kid = "guidance_" + _slug(g.get("item", f"item{i}"))
        n = 2
        while kid in seen:
            kid = f"guidance_{_slug(g.get('item', ''), 34)}_{n}"; n += 1
        seen.add(kid)
        rows.append({"line": f"G{i:02d}", "kind": "guidance", "kpi_id": kid, "name": g.get("item", ""), "unit": "",
                     "where": str(g.get("source", "")), "kpi_kind": "", "period": "as stated by the company",
                     "basis": "", "extra": f"profile_status={g.get('status', '')}"})
    t = ticker or profile.get("ticker")
    own = {r["kpi_id"]: r for r in rows if r["kind"] == "kpi"}
    for i, sk in enumerate(shared_kpis(t), 1):
        if sk["id"] in own:                     # the profile row IS the shared row: same kpi_id
            own[sk["id"]]["extra"] = f"SHARED ({sk['subsector']}): {sk['name']}"
            continue
        hint = next((r["kpi_id"] for r in own.values() if re.search(_ALIAS.get(sk["id"], r"$^"), r["kpi_id"])), "")
        rows.append({"line": f"S{i:02d}", "kind": "shared", "kpi_id": sk["id"], "name": sk["name"], "unit": "as printed",
                     "where": f"{sk['source']}", "kpi_kind": "shared", "period": q_label, "basis": "",
                     "extra": f"{sk['subsector']}: {sk['def']}" + (f" | same as profile kpi {hint}? (fill from it if it is the same item)" if hint else "")})
    return rows


def form_header(t, cycle, q, rows, files):
    L = [f"# KPI EXTRACTION FORM: {t}", f"ticker: {t}", f"cycle: {cycle}", f"results_quarter: {q}",
         f"output_file: cycles/{cycle}/data/kpi/extract/{t}.csv",
         f"output_columns: {','.join(COLS)}", "",
         "## Files in this pack (copy source_file exactly as written; page = the number in `--- page N ---`)"]
    for p, kind, pages in files:
        L.append(f"- {p} ({kind}) " + (f"pages {pages[0]}-{pages[-1]} ({len(pages)} page markers)" if pages
                                         else "NO page markers: leave page empty"))
    L += ["", "## KPI lines: write one output row per line. kpi_id, unit and period are given; fill the rest.",
          "line | kpi_id | name_in_document | unit | kind | where (try first) | expected_period | profile_basis [| SHARED]"]
    for r in rows:
        if r["kind"] == "kpi":
            L.append(f"{r['line']} | {r['kpi_id']} | {r['name']} | {r['unit']} | {r['kpi_kind']} | {r['where']} | "
                     f"{r['period']} | {r['basis'] or 'n/a'}" + (f" | {r['extra']}" if r["extra"] else ""))
    sh = [r for r in rows if r["kind"] == "shared"]
    L += ["", "## SHARED lines (sector KPIs that every peer in the sub-sector reports; kpi_id as given so peers line up). "
          "Fill from the profile kpi named in the hint if it is the same item; otherwise from the files; "
          "not_disclosed if the company does not report it. KPI lines marked SHARED above are shared too.",
          "line | kpi_id | name | unit | where (try first) | expected_period | sub-sector definition / hint"]
    for r in sh:
        L.append(f"{r['line']} | {r['kpi_id']} | {r['name']} | {r['unit']} | {r['where']} | {r['period']} | {r['extra']}")
    if not sh:
        L.append("(none for this stock)")
    L += ["", "## GUIDANCE lines: write one output row per line (value empty; guidance_value = the company's words/number "
          "as printed; guidance_period = the period it covers).",
          "line | kpi_id | item | profile_status | where (profile's source) | expected_period"]
    for r in rows:
        if r["kind"] == "guidance":
            L.append(f"{r['line']} | {r['kpi_id']} | {r['name']} | {r['extra'].split('=', 1)[1]} | {r['where']} | {r['period']}")
    L += ["", "## END OF FORM. The source text starts below.", ""]
    return "\n".join(L)


def split_pack(text):
    """pack text -> {path: (kind, {page_no or 0: text}, has_markers)}"""
    out = {}
    ms = list(FILE_RE.finditer(text))
    for i, m in enumerate(ms):
        body = text[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        pm = list(PAGE_RE.finditer(body))
        pages = {}
        if pm:
            for j, x in enumerate(pm):
                pages[int(x.group(1))] = body[x.end(): pm[j + 1].start() if j + 1 < len(pm) else len(body)]
        else:
            pages[0] = body
        out[m.group(1).strip()] = (m.group(2), pages, bool(pm))
    return out


# ---- which extract rows can have a last-year-end value (pye): point-in-time and ratio lines, never quarterly flows ----
# Judged from the kpi_id (ids are free text; this is a filter, not a rule of the data). Order:
# (1) period flows and quarterly operating ratios -> no; (2) balance-sheet / return / stock lines -> yes;
# (3) period-suffixed ids and P&L / volume lines -> no; (4) anything else -> yes (an agent writes not_disclosed or nothing, which is cheap).
_PYE_FLOW_STRONG = re.compile(
    r"inflow|intake|booking|new_orders|orders_(q|h1|total|added|secured)|growth|yoy|margin|_per_t($|onne)|_pmt$|_pt$|"
    r"additions|added|capex|expansion|commissioned|deliver|collections|dividend|dpu|utili[sz]ation|plf|cuf|availability|(^|_)paf($|_)")
_PYE_POINT = re.compile(
    r"net_debt|net_cash|debt|borrowing|leverage|dscr|gearing|cash_(and|bank|balance|equiv|invest|consol)|(^|_)cash$|net_de$|"
    r"roce|(^|_)roe($|_)|ronw|receivable|payable|debtor|inventor|days|nwc|working_capital|net_worth|equity|current_ratio|"
    r"interest_rate|cost_of_debt|cost_debt|wacd|order_book|backlog|pending|unexecuted|order_balance|capacity|cwip|gross_fixed|"
    r"asset_base|aum|loan_book|lending_book|fs_book|nav|units_outstanding|employees|headcount|attrition|customers|subscribers|"
    r"stores|land_bank|credit_rating|promoter|govt_holding|pledg|retention_money|mobilisation|unbilled|installed|portfolio|fleet|"
    r"network|towers|tenanc|dealers|clients")
_PYE_FLOW_WEAK = re.compile(
    r"(^|_)(h1|ytd|q|q2|quarter|half)($|_)|fy\d\d|revenue|sales|turnover|ebitda|ebit|(^|_)pat|pbt|pbdit|pbidt|pbit|income|profit|eps|"
    r"orders|execution|volume|generation|cfo|cash_flow|operating_cash|ocf|fcf|realisation|realization|nsr|nsp|cost|production|"
    r"output|traffic|cargo|depreciation|finance_cost|exceptional|forex|disincentive|reimbursement|charges|billing")


def pye_eligible(kpi_id, unit="", period=""):
    """True when the extract row can have a last-year-end value: a point-in-time or ratio line, not a quarterly flow line."""
    k = str(kpi_id).lower()
    if "yoy" in str(unit).lower() or _PYE_FLOW_STRONG.search(k):
        return False
    if _PYE_POINT.search(k):
        return True
    return not _PYE_FLOW_WEAK.search(k)


def _extract_todo(t, kv_rows):
    return [r for r in kv_rows if r["ticker"] == t and r["method"] == "extract" and r["status"] in ("ok", "definition_changed")
            and r["value"].strip() and r["kpi_id"] != "profile_may_be_stale" and not r["kpi_id"].startswith("guidance_")]


def _fy_end(t):
    return FY_END_HINT.get(t, "31-Mar-2026")


def pye_form(t, cycle, q, kv_rows, files):
    """Short form of `kpi-pack --mode pye`: only the extract rows that are point-in-time or ratio lines with a current value."""
    todo = [r for r in _extract_todo(t, kv_rows) if pye_eligible(r["kpi_id"], r["unit"], r["period"])]
    L = [f"# KPI YEAR-END COMPARATOR FORM (pye): {t}", f"ticker: {t}", f"cycle: {cycle}", f"results_quarter: {q}",
         f"last_financial_year_end: {_fy_end(t)} (for a March year-end company 31-Mar-2026; if the document's last financial year ends on another date, use that date)",
         f"output_file: cycles/{cycle}/data/kpi/extract_pye/{t}.csv", f"output_columns: {','.join(PYE_OUT_COLS)}", "",
         "## Files in this pack (copy source_file exactly as written; page = the number in `--- page N ---`)"]
    for p, kind, pages in files:
        L.append(f"- {p} ({kind}) " + (f"pages {pages[0]}-{pages[-1]} ({len(pages)} page markers)" if pages
                                         else "NO page markers: leave page empty"))
    L += ["", "## Rows to fill: the current value is already fetched. Find the SAME item, on the same basis, at the last financial year-end (pye), as printed.",
          "kpi_id | unit | current period | current value | basis | current page (file: page)"]
    for r in todo:
        L.append(f"{r['kpi_id']} | {r['unit']} | {r['period']} | {r['value']} | {r['basis'] or 'n/a'} | "
                 f"{r['source_file']}: {r['page'] or '-'}")
    L += ["", "## END OF FORM. The source text starts below.", ""]
    return "\n".join(L), len(todo)


def comparator_form(t, cycle, q, kv_rows, files):
    """Short form of the comparator-fill mode: only the extract rows that already have a value. Each row also says whether
    it needs a last-year-end value (pye): `ask` for point-in-time / ratio lines, `no` for quarterly flow lines."""
    todo = _extract_todo(t, kv_rows)
    L = [f"# KPI COMPARATOR FORM: {t}", f"ticker: {t}", f"cycle: {cycle}", f"results_quarter: {q}",
         f"last_financial_year_end: {_fy_end(t)} (pye column: the item at that date, only on rows marked `pye: ask`)",
         f"output_file: cycles/{cycle}/data/kpi/extract_cmp/{t}.csv", f"output_columns: {','.join(CMP_OUT_COLS)}", "",
         "## Files in this pack (copy source_file exactly as written; page = the number in `--- page N ---`)"]
    for p, kind, pages in files:
        L.append(f"- {p} ({kind}) " + (f"pages {pages[0]}-{pages[-1]} ({len(pages)} page markers)" if pages
                                         else "NO page markers: leave page empty"))
    L += ["", "## Rows to fill: the current value is already fetched. Find the SAME line a year ago (py) and in the previous quarter (pq); "
          "on rows marked `pye: ask` also the last financial year-end (pye). Rows marked `pye: no` are quarterly flow lines: write nothing in pye.",
          "kpi_id | unit | current period | current value | basis | current page (file: page) | pye"]
    for r in todo:
        L.append(f"{r['kpi_id']} | {r['unit']} | {r['period']} | {r['value']} | {r['basis'] or 'n/a'} | "
                 f"{r['source_file']}: {r['page'] or '-'} | {'pye: ask' if pye_eligible(r['kpi_id'], r['unit'], r['period']) else 'pye: no'}")
    L += ["", "## END OF FORM. The source text starts below.", ""]
    return "\n".join(L), len(todo)


def build_packs(cycle, tickers, mode="values"):
    from . import profile_pack
    q = config.load_inputs(cycle)["results_quarter"]
    if mode not in ("values", "comparators", "pye"):
        raise SystemExit("--mode must be values, comparators or pye")
    d = kpi_dir(cycle) / {"comparators": "packs_cmp", "pye": "packs_pye"}.get(mode, "packs")
    kvp = kpi_dir(cycle) / "kpi_values.csv"
    kvr = _read_csv(kvp) if (mode != "values" and kvp.exists()) else []
    if mode != "values" and not kvr:
        raise SystemExit(f"{mode} mode needs data/kpi/kpi_values.csv (run kpi-fetch first)")
    d.mkdir(parents=True, exist_ok=True)
    res = []
    for t in tickers:
        prof = load_profile(t)
        plan, body, missing = profile_pack.build_one(cycle, t, q)
        files = [(p, kind, sorted(pg) if has else []) for p, (kind, pg, has) in split_pack(body).items()]
        rows = form_rows(prof, q, t)
        if mode in ("comparators", "pye"):
            head, n_todo = (comparator_form if mode == "comparators" else pye_form)(t, cycle, q, kvr, files)
            text = head + "\n" + body
            (d / f"{t}.txt").write_text(text, encoding="utf-8", newline="\n")
            res.append({"ticker": t, "input_plan": plan, "lines": n_todo, "kpi_lines": n_todo, "shared_lines": 0, "guidance_lines": 0,
                        "chars": len(text), "est_tokens": len(text) // 4,
                        "missing": " ; ".join(m.replace("MISSING: ", "") for m in missing)})
            continue
        text = form_header(t, cycle, q, rows, files) + body
        (d / f"{t}.txt").write_text(text, encoding="utf-8", newline="\n")
        fd = config.cycle_dir(cycle) / "stocks" / t
        fd.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(config.CONFIG / "stock_profiles" / f"{t}.yaml", fd / "profile.yaml")
        res.append({"ticker": t, "input_plan": plan, "lines": len(rows),
                    "kpi_lines": sum(r["kind"] == "kpi" for r in rows), "shared_lines": sum(r["kind"] == "shared" for r in rows), "guidance_lines": sum(r["kind"] == "guidance" for r in rows),
                    "chars": len(text), "est_tokens": len(text) // 4,
                    "missing": " ; ".join(m.replace("MISSING: ", "") for m in missing)})
    with open(kpi_dir(cycle) / {"comparators": "packs_cmp_summary.csv", "pye": "packs_pye_summary.csv"}.get(mode, "packs_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(res[0]) if res else ["ticker"]); w.writeheader(); w.writerows(res)
    return res, d


# ---------------------------------------------------------------- code rows
def _row(t, kid, period, value, unit, basis, src, date, status="ok", note="", page=""):
    return {"ticker": t, "kpi_id": kid, "period": period, "value": value, "unit": unit, "basis": basis,
            "guidance_value": "", "guidance_period": "", "source_file": src, "page": page, "source_date": date,
            "method": "code", "status": status, "note": note,
            **{c: "" for c in CMP_COLS_NEW + PYE_COLS}}


_MONTH = {1: "Jun", 2: "Sep", 3: "Dec", 4: "Mar"}
SCREENER_FIELDS = [("Sales", "code_sales", "Rs cr"), ("Operating Profit", "code_operating_profit", "Rs cr"),
                   ("OPM %", "code_opm_pct", "%"), ("Other Income", "code_other_income", "Rs cr"),
                   ("Interest", "code_interest", "Rs cr"), ("Depreciation", "code_depreciation", "Rs cr"),
                   ("Profit before tax", "code_pbt", "Rs cr"), ("Net Profit", "code_net_profit", "Rs cr"),
                   ("EPS in Rs", "code_eps_quarter", "Rs")]


def _screener_label(q):
    n, fy = config.parse_quarter(q)
    return _screener_label_nf(n, fy)


def _screener_label_nf(n, fy):
    yr = 2000 + fy - 1 if n <= 3 else 2000 + fy
    return f"{_MONTH[n]} {yr}"


def _comparator_quarters(q):
    """-> {"py": (n, fy), "pq": (n, fy)} for results quarter q (Q2FY27 -> py Q2 FY26, pq Q1 FY27)."""
    n, fy = config.parse_quarter(q)
    return {"py": (n, fy - 1), "pq": (n - 1, fy) if n > 1 else (4, fy - 1)}


def _f(x):
    try:
        return float(str(x).replace(",", ""))
    except ValueError:
        return None


def _fmt(x):
    return f"{x:.6g}"


def code_rows(cycle, t, q, db, wb, val):
    n, fy = config.parse_quarter(q)
    period = f"Q{n} FY{fy:02d}"
    out = []
    # (a) screener quarterly P&L
    qp = config.cycle_dir(cycle) / "stocks" / t / "quarterly.csv"
    src = _rel(qp)
    label = _screener_label(q)
    srow = None
    cmp_rows = {}
    if qp.exists():
        rows = _read_csv(qp)
        srow = next((r for r in rows if r["period"] == label), None)
        latest = rows[-1]["period"] if rows else "none"
        for k, (cn, cfy) in _comparator_quarters(q).items():
            lab = _screener_label_nf(cn, cfy)
            cr = next((r for r in rows if r["period"] == lab), None)
            if cr is not None:
                cmp_rows[k] = (f"Q{cn} FY{cfy:02d}", cr)
    for field, kid, unit in SCREENER_FIELDS:
        if srow is None:
            out.append(_row(t, kid, period, "", unit, "", src, "", "not_found",
                            f"screener quarterly has no {label} row (latest: {latest if qp.exists() else 'file missing'}); field {field}"))
        else:
            v = _f(srow.get(field))
            row = _row(t, kid, period, "" if v is None else _fmt(v), unit, srow["basis"], src, srow["pulled_on"],
                       "ok" if v is not None else "not_found", f"screener.in column '{field}', Rs crore")
            for k, (cper, cr) in cmp_rows.items():
                cv = _f(cr.get(field))
                if cv is not None and cr.get("basis") == srow["basis"]:
                    row.update({f"{k}_value": _fmt(cv), f"{k}_period": cper, f"{k}_source_file": src})
            out.append(row)
    # (b) DB freeze
    d = db.get(t)
    dsrc = _rel(db["_file"])
    if d:
        eps = _f(d.get("eps_actvalue_ltm"))
        out.append(_row(t, "code_eps_ltm", "LTM", "" if eps is None else _fmt(eps), "Rs", "not stated", dsrc, d["rebal_date"],
                        "ok" if eps is not None else "not_found", "DB freeze field eps_actvalue_ltm"))
        yr = next((y for y in (2026, 2025, 2024, 2023) if _f(d.get(f"total_debt_outstanding_{y}")) is not None), None)
        if yr:
            out.append(_row(t, "code_total_debt", d[f"total_debt_outstanding_date_{yr}"], _fmt(_f(d[f"total_debt_outstanding_{yr}"]) / 1e7),
                            "Rs cr", "not stated", dsrc, d["rebal_date"],
                            note=f"DB freeze field total_debt_outstanding_{yr} (Rs) / 1e7; FY-end, not the results quarter"))
        else:
            out.append(_row(t, "code_total_debt", "", "", "Rs cr", "", dsrc, d["rebal_date"], "not_found", "no total_debt_outstanding in DB freeze"))
        cash = _f(d.get("cash_and_st_investments_fi0"))
        out.append(_row(t, "code_cash_st_investments", d.get("cash_and_st_investments_fi0_date", ""),
                        "" if cash is None else _fmt(cash / 1e7), "Rs cr", "not stated", dsrc, d["rebal_date"],
                        "ok" if cash is not None else "not_found", "DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7"))
    else:
        out.append(_row(t, "code_eps_ltm", "LTM", "", "Rs", "", dsrc, "", "not_found", "ticker not in DB freeze"))
    # (c) workbook
    w = wb.get(t)
    wsrc = _rel(wb["_file"])
    for field, kid, unit, div in (("net_income_ltm", "code_net_income_ltm", "Rs cr", 1e7),
                                  ("promoter_shareholding_pct_t", "code_promoter_holding_pct", "%", 1),
                                  ("pledged_shareholding_pct_t", "code_pledged_pct", "%", 1)):
        v = _f(w.get(field)) if w else None
        out.append(_row(t, kid, "LTM" if "ltm" in field else "latest filing", "" if v is None else _fmt(v / div), unit,
                        "workbook", wsrc, (w or {}).get("date_t", "")[:10] if "ltm" not in field else (w or {}).get("price_close_date", "")[:10],
                        "ok" if v is not None else "not_found", f"stock_master.csv {field}" + (" / 1e7" if div != 1 else "")))
    # (d) valuation metrics
    for r in val.get(t, []):
        st = {"ok": "ok", "not_meaningful": "not_disclosed"}.get(r["status"], "not_found")
        out.append(_row(t, "val_" + r["metric_id"], r["date"], r["value"], r["unit"], r["basis"],
                        r["source"], r["date"], st, ("not meaningful: " if r["status"] == "not_meaningful" else "") + r["note"]))
    return out


def load_code_sources(cycle):
    d = config.cycle_dir(cycle) / "data"
    dbf = sorted((d / "db").glob("rebal_data_bank_valuation_*.csv"))[-1]
    db = {r["ticker"]: r for r in _read_csv(dbf)}; db["_file"] = dbf
    wbf = d / "workbook" / "stock_master.csv"
    wb = {r["ticker"]: r for r in _read_csv(wbf)}; wb["_file"] = wbf
    val = {}
    for r in _read_csv(d / "valuation" / "valuation_metrics.csv"):
        val.setdefault(r["ticker"], []).append(r)
    return db, wb, val


# ---------------------------------------------------------------- page check
# A number may follow a currency prefix glued to it ("INR11,340", "Rs1,200", "USD4.5", "US$2"), but not other letters
# ("FY27", "Q2", "H1"), which would only add noise.
_NUM = re.compile(r"(?:(?<=INR)|(?<=Rs)|(?<=USD)|(?<=EUR)|(?<=US\$)|(?<![A-Za-z\d]))\d[\d,]*(?:\.\d+)?")
_GROUP = re.compile(r"^\d{1,3}(,\d{2})*,\d{3}(\.\d+)?$|^\d{1,3}(,\d{3})+(\.\d+)?$")
_SCALES = [Decimal(x) for x in ("1000", "100000", "10000000", "100", "1000000", "1000000000",
                                "0.001", "0.00001", "0.0000001", "0.01", "0.000001", "0.000000001")]


def _tokens(s):
    """numbers in text -> list of Decimal-able strings (commas removed; ambiguous comma lists also split)."""
    out = []
    for m in _NUM.finditer(s):
        tok = m.group(0).rstrip(",")
        if not tok:
            continue
        if "," in tok and not _GROUP.match(tok):
            out += [x for x in tok.split(",") if x]
        else:
            out.append(tok.replace(",", ""))
    return out


def _dec(s):
    try:
        return Decimal(s)
    except InvalidOperation:
        return None


def _decs(s):
    return len(s.split(".")[1]) if "." in s else 0


def _sig(s):
    digits = s.replace(".", "").lstrip("0")
    if "." not in s:
        digits = digits.rstrip("0")
    return len(digits)


def _round(x, d):
    return x.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def _num_in_page(vs, page_nums):
    v = _dec(vs)
    dv = _decs(vs)
    for ps, p in page_nums:
        d = min(dv, _decs(ps))
        if _round(p, d) == _round(v, d):
            return True
    sv = _sig(vs)
    for ps, p in page_nums:
        sg = min(sv, _sig(ps))
        if sg < 2 or p == 0 or v == 0:
            continue
        tol = min(Decimal("0.5") * Decimal(10) ** (1 - sg), Decimal("0.01"))
        for f in _SCALES:
            if abs(p * f - v) <= abs(v) * tol:
                return True
    return False


def _norm(s):
    return " ".join(str(s).lower().split())


def value_in_text(value, text):
    """(ok, reason). Numeric values: every number in `value` must appear (as printed or a rounding, any 1e3 scale).
    Text with no digits: the normalised text is a substring, or >=80% of its words (4+ letters) are on the page."""
    nums = _tokens(str(value))
    if nums:
        pn = [(s, _dec(s)) for s in _tokens(text)]
        miss = [n for n in nums if not _num_in_page(n, pn)]
        return (not miss), ("" if not miss else f"number(s) {', '.join(miss)} not on the cited page")
    nv, nt = _norm(value), _norm(text)
    if nv in nt:
        return True, ""
    words = {w for w in re.findall(r"[a-z]{4,}", nv)}
    if words and sum(w in nt for w in words) / len(words) >= 0.8:
        return True, ""
    return False, "text not found on the cited page"


def check_row(r, pack):
    """pack = split_pack(...). Returns "" when ok, else the failure reason."""
    sf = str(r["source_file"]).replace("\\", "/").strip()
    if sf not in pack:
        return f"source_file not in the pack: {sf!r}"
    _, pages, has = pack[sf]
    pg = str(r["page"]).strip()
    if has:
        nums = [x for x in re.findall(r"\d+", pg)]
        if not nums:
            return "page missing (file has page markers)"
        missing = [n for n in nums if int(n) not in pages]
        if len(missing) == len(nums):
            return f"page {pg} not in the file"
        text = "\n".join(pages[int(n)] for n in nums if int(n) in pages)
    else:
        text = pages[0]
    for col in ("value", "guidance_value"):
        if str(r.get(col, "")).strip():
            ok, why = value_in_text(r[col], text)
            if not ok:
                return f"{col} {r[col]!r}: {why}"
    return ""


# ---------------------------------------------------------------- merge + fetch
def _sig_of(r):
    return "|".join(str(r.get(c, "")).strip() for c in ("value", "guidance_value", "source_file", "page", "status"))


def _load_state(cycle):
    p = kpi_dir(cycle) / "check_state.csv"
    return {(r["ticker"], r["kpi_id"], r["period"]): r for r in _read_csv(p)} if p.exists() else {}


def check_comparators(r, pack, counts=None):
    """Page-check py, pq and pye of an extract row. A failing comparator is blanked (all four fields) with a note; the main
    value is never touched. `not_disclosed` is kept as is (no page check)."""
    for k in CMP_KEYS:
        v = r.get(f"{k}_value", "")
        if not v:
            for f in CMP_FIELDS[1:]:        # a stray period / source without a value: drop it
                r[f"{k}_{f}"] = ""
            continue
        if v.strip().lower() == NOT_DISCLOSED:
            r[f"{k}_value"] = NOT_DISCLOSED
            continue
        why = check_row({"value": v, "source_file": r.get(f"{k}_source_file", ""), "page": r.get(f"{k}_page", "")}, pack)
        if why:
            note = f"{k} comparator blanked, page check failed ({why}); extracted {v!r}"
            r["note"] = (r["note"] + "; " + note).strip("; ")
            for f in CMP_FIELDS:
                r[f"{k}_{f}"] = ""
            if counts is not None:
                counts["comparator_blanked"] += 1


def _load_cmp(cycle, t, folder="extract_cmp", cols=None):
    """comparator-fill answers: {kpi_id: row} from extract_cmp/<T>.csv, or extract_pye/<T>.csv (empty when the file is absent;
    columns missing in an older file read as empty)."""
    f = kpi_dir(cycle) / folder / f"{t}.csv"
    if not f.exists():
        return {}
    out = {}
    for r in _read_csv(f):
        if (r.get("ticker") or "").strip() == t and (r.get("kpi_id") or "").strip():
            out[r["kpi_id"].strip()] = {c: (r.get(c) or "").strip() for c in (cols or CMP_OUT_COLS)}
    return out


def extract_rows(cycle, t, form, pack, state, new_state, recheck, counts):
    f = kpi_dir(cycle) / "extract" / f"{t}.csv"
    if not f.exists():
        counts["no_extract_file"].append(t)
        return []
    raw = [r for r in _read_csv(f)]
    cmp_ans = _load_cmp(cycle, t)
    pye_ans = _load_cmp(cycle, t, "extract_pye", PYE_OUT_COLS)
    by_id, out, ids = {}, [], {r["kpi_id"]: r for r in form}
    for r in raw:
        r = {c: (r.get(c) or "").strip() for c in COLS}
        if r["ticker"] != t:
            counts["wrong_ticker"] += 1
            continue
        by_id[r["kpi_id"]] = r      # last row wins
    for kid, c in cmp_ans.items():  # overlay comparator-fill answers where the main row has none
        r = by_id.get(kid)
        if r is None:
            continue
        for k in CMP_COLS_NEW:
            if c.get(k) and not r.get(k):
                r[k] = c[k]
        for k in PYE_COLS:
            if c.get(k) and not r.get(k):
                r[k] = c[k]
        if c.get("note"):
            r["note"] = (r["note"] + "; " + c["note"]).strip("; ") if "comparator" not in r["note"] else r["note"]
    for kid, c in pye_ans.items():  # overlay the year-end answers (extract_pye) where the row has no pye
        r = by_id.get(kid)
        if r is None:
            continue
        added = False
        for k in PYE_COLS:
            if c.get(k) and not r.get(k):
                r[k] = c[k]
                added = True
        if added and c.get("note") and c["note"] not in r["note"]:
            r["note"] = (r["note"] + "; " + c["note"]).strip("; ")
    order = [x["kpi_id"] for x in form] + [k for k in by_id if k not in ids]
    for kid in order:
        fl = ids.get(kid)
        r = by_id.get(kid)
        if r is None:
            r = {c: "" for c in COLS}
            r.update(ticker=t, kpi_id=kid, period=fl["period"], unit=fl["unit"], status="recheck")
            reason, sig = "no row written for this form line", "MISSING"
        else:
            orig_status = r["status"]
            reason = ""
            if orig_status not in STATUSES:
                reason = f"invalid status {orig_status!r}"
            elif kid == "profile_may_be_stale":
                pass
            elif r["status"] in ("ok", "definition_changed"):
                if not (r["value"] or r["guidance_value"]):
                    reason = f"status {r['status']} but no value"
                else:
                    reason = check_row(r, pack)
            sig = _sig_of(r)
        r["method"] = "extract"
        if fl is None and kid != "profile_may_be_stale":
            r["note"] = ("kpi_id not on the form; " + r["note"]).strip("; ")
        key = (t, kid, r["period"])
        raw_value, raw_gv = r["value"], r["guidance_value"]
        if reason:
            prev = state.get(key)
            rnd = 1
            if prev is not None and (int(prev["round"]) >= 2 or prev["signature"] != sig):
                rnd = 2
            new_state[key] = {"ticker": t, "kpi_id": kid, "period": r["period"], "round": rnd, "signature": sig}
            recheck.append({"ticker": t, "kpi_id": kid, "period": r["period"], "form_name": (fl or {}).get("name", ""),
                            "where": (fl or {}).get("where", ""), "value": raw_value, "guidance_value": raw_gv,
                            "source_file": r["source_file"], "page": r["page"], "round": rnd, "reason": reason,
                            "outcome": "recheck" if rnd == 1 else "not_found"})
            r["note"] = (f"page check failed ({reason}); extracted value {r['value']!r}" if not r["guidance_value"] else
                         f"page check failed ({reason}); extracted value {r['value']!r}, guidance {r['guidance_value']!r}")
            r["value"] = r["guidance_value"] = ""
            r["status"] = "recheck" if rnd == 1 else "not_found"
            counts["recheck" if rnd == 1 else "not_found_after_recheck"] += 1
        check_comparators(r, pack, counts)
        out.append(r)
    return out


def fetch(cycle, scope="holdings_infra_aidc", tickers=None):
    q = config.load_inputs(cycle)["results_quarter"]
    ts, skipped = scope_tickers(cycle, scope, tickers)
    db, wb, val = load_code_sources(cycle)
    state, new_state, recheck = _load_state(cycle), {}, []
    counts = {"comparator_blanked": 0, "recheck": 0, "not_found_after_recheck": 0, "wrong_ticker": 0, "no_extract_file": []}
    allrows = []
    for t in ts:
        allrows += code_rows(cycle, t, q, db, wb, val)
        pf = kpi_dir(cycle) / "packs" / f"{t}.txt"
        if (kpi_dir(cycle) / "extract" / f"{t}.csv").exists():
            if not pf.exists():
                raise SystemExit(f"{pf} missing: run kpi-pack first (the page check reads the pack)")
            pack = split_pack(pf.read_text(encoding="utf-8"))
            prof = load_profile(t)
            allrows += extract_rows(cycle, t, form_rows(prof, q, t), pack, state, new_state, recheck, counts)
        else:
            counts["no_extract_file"].append(t)
    # state: keep entries of tickers outside this run unchanged; replace those inside
    keep = {k: v for k, v in state.items() if k[0] not in set(ts)}
    keep.update(new_state)
    d = kpi_dir(cycle)
    d.mkdir(parents=True, exist_ok=True)
    # keep rows of tickers outside this run; replace only this run's tickers
    old = _read_csv(d / "kpi_values.csv") if (d / "kpi_values.csv").exists() else []
    allrows = [r for r in old if r["ticker"] not in set(ts)] + allrows
    with open(d / "kpi_values.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n"); w.writeheader(); w.writerows(allrows)
    rc = ["ticker", "kpi_id", "period", "form_name", "where", "value", "guidance_value", "source_file", "page", "round", "reason", "outcome"]
    with open(d / "recheck.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=rc, lineterminator="\n"); w.writeheader(); w.writerows(recheck)
    with open(d / "check_state.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["ticker", "kpi_id", "period", "round", "signature"], lineterminator="\n")
        w.writeheader(); w.writerows(keep.values())
    from collections import Counter
    sc = Counter((r["method"], r["status"]) for r in allrows)
    summary = {"scope": scope if not tickers else "tickers", "tickers": len(ts), "rows": len(allrows),
               "by_method_status": {f"{m}/{s}": n for (m, s), n in sorted(sc.items())},
               "recheck": counts["recheck"], "not_found_after_recheck": counts["not_found_after_recheck"],
               "no_extract_file": len(counts["no_extract_file"]), "comparator_blanked": counts["comparator_blanked"], "skipped_no_profile": [t for t, _ in skipped]}
    config.record_stage(cycle, "kpi_fetch", outputs="data/kpi/kpi_values.csv, recheck.csv", **summary)
    return summary, counts, recheck, d / "kpi_values.csv"
