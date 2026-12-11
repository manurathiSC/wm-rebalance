"""Stages 3c + 4: gap check and evidence packs for every tier-B stock (verbatim extracts, no synthesis).

Tier B = the stocks pulled in stage 2 (stage2/pull_summary.csv). For each one:
  stocks/<T>/gaps.json         what a card needs and whether this cycle has it (field, why_needed, tried, status)
  stocks/<T>/pack.md           the stock agent's whole evidence: workbook numbers + eligibility, quarterly P&L,
                               returns, concall, QS rationales, brokers, PPT, news, manager comments, sub-sector KPIs
                               to extract. Every section names its source file. Nothing is summarised or scored here.
  stage3/gaps.csv              all gaps, one row per (ticker, field)
Revision 2026-12-10 (stock-first): the pack also carries A the stock profile, B this stock's rows of kpi_values.csv
(the fixed fetch: the card no longer extracts numbers) and C the computed valuation block (valuation_metrics.csv + the
profile's valuation method, shown as PROPOSED until the manager approves it). `build_card_packs` rebuilds only some stocks.
Order of sources is the data contract: S3 first (frozen in stage 2), screener.in only where S3 lacks the quarter
(stage 3a), DB for news / comments / prices. finlens and DB concall_data are copies of S3 and are not read.
"""
import csv
import datetime as dt
import json
import re
from collections import Counter, defaultdict

from . import config, sources

DIMS = {"mgs": "management narrative", "rss": "risks from the call", "bos": "brokers' opinion", "brs": "brokers' risks",
        "nps": "news positives", "nns": "news negatives"}
MAX_BROKER_TEXT = 1800
PPT_BUDGET = 18000          # chars of slide summaries in the pack; the full deck JSON stays in stocks/<T>/ppt/
ITEM_CAP = 900              # chars per concall positive / negative / plan / executed item


def q_end(q):
    n, fy = config.parse_quarter(q)
    m, y = {1: (6, 2000 + fy - 1), 2: (9, 2000 + fy - 1), 3: (12, 2000 + fy - 1), 4: (3, 2000 + fy)}[n]
    return dt.date(y, m, 1)


def _j(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _csv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def _clean(s):
    s = re.sub(r"<br\s*/?>", "\n", str(s or ""))
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"[ \t]+", " ", s).strip()


def _v(x, nd=1):
    try:
        f = float(x)
    except (TypeError, ValueError):
        return "" if x in (None, "None") else str(x)
    return f"{f:,.{nd}f}" if abs(f) < 1e6 else f"{f / 1e7:,.0f} cr"


def _pc(x):
    """workbook fraction (0.247) -> percent text (24.7)."""
    try:
        return f"{float(x) * 100:.1f}"
    except (TypeError, ValueError):
        return ""


def membership(cycle):
    """{ticker: [{portfolio, scid, role, subsector, weight}]} for holdings (+ universe sub-sector where it exists)."""
    reg, inp = config.portfolios(), config.load_inputs(cycle)
    out = defaultdict(list)
    for p in inp["portfolios"]:
        uni = {u["ticker"]: u for u in _csv(config.ROOT / reg[p]["folder"] / "universe.csv")}
        held = {h["ticker"]: h for h in sources.holdings(reg[p]["scid"])}
        for t in set(held) | set(uni):
            u, h = uni.get(t, {}), held.get(t)
            out[t].append({"portfolio": p, "scid": reg[p]["scid"], "role": "held" if h else "universe",
                           "subsector": u.get("subsector") or (h or {}).get("segment", ""),
                           "subsector_source": "universe.csv" if u else "smallcase_meta segment",
                           "weight": float(h["weight"]) if h and h.get("weight") else None})
        for t in (inp.get("watchlist") or {}).get(p) or []:
            if t not in held:
                out[t].append({"portfolio": p, "scid": reg[p]["scid"], "role": "watchlist",
                               "subsector": uni.get(t, {}).get("subsector", ""), "subsector_source": "universe.csv", "weight": None})
    return out


def _status_banners(cycle, t):
    out = []
    for p in config.load_inputs(cycle)["portfolios"]:
        for r in _csv(config.cycle_dir(cycle) / "stage1" / p / "candidate_status.csv"):
            if r["ticker"] == t and r.get("banner"):
                out.append((p, r["status"], r["banner"]))
    return out


def _kpis(p, sub):
    sec = config.sector(p)
    if not sec:
        return None
    mem = sec.get("subsectors") or sec.get("layers") or {}
    return (mem.get(sub) or {}).get("kpis") or []


def _d(iso):
    """'2026-03-31' -> '31-Mar-26'."""
    try:
        return dt.date.fromisoformat(str(iso)[:10]).strftime("%d-%b-%y")
    except ValueError:
        return str(iso or "")


def _debt_line(row):
    """Net debt on one date from rebal_data_bank (workbook.derive_db); never the workbook's AE+Stdebt+Ltdebt field."""
    src = f"DB rebal_data_bank {_d(row.get('db_snapshot'))}"
    cash = (f"latest cash Rs {_v(row.get('cash_latest_cr'), 0)} cr at {_d(row.get('cash_latest_date'))}"
            if row.get("cash_latest_cr") not in ("", None) else "latest cash n/a")
    nd, flag = row.get("net_debt_fy_cr"), row.get("net_debt_flag") or ""
    if flag == "no rebal_data_bank row":
        return "- Net debt: blank: not in rebal_data_bank (trusts are not covered). Trust: IR numbers: use the IR databook's net debt / LTV with its date."
    if nd == "n/m":
        return f"- Net debt: n/m ({flag}); {cash} ({src})"
    trend = ""
    try:
        tr = {k: v for k, v in json.loads(row.get("gross_debt_trend_cr") or "{}").items() if v is not None}
        trend = "; gross debt " + ", ".join(f"{k} {v:,.0f}" for k, v in tr.items()) if tr else ""
    except ValueError:
        pass
    if nd in ("", None):
        g = (f"gross debt Rs {_v(row.get('gross_debt_fy_cr'), 0)} cr at {_d(row.get('net_debt_fy_date'))}; "
             if row.get("gross_debt_fy_cr") not in ("", None) else "")
        return f"- Net debt: not computed ({flag or 'no data'}); {g}{cash} ({src}){trend}. Use the company's dated figure."
    note = f" [{flag}]" if flag else ""
    nd_txt = f"Net debt Rs {_v(nd, 0)} cr" if float(nd) >= 0 else f"Net cash Rs {_v(-float(nd), 0)} cr"
    return (f"- {nd_txt} at {_d(row.get('net_debt_fy_date'))}{note} (total debt {_v(row.get('gross_debt_fy_cr'), 0)} - cash "
            f"{_v(row.get('cash_fy_cr'), 0)}, same date; {src}); {cash}{trend}. A later company figure (half-year balance "
            f"sheet) is better where the deck gives one: say which you use.")


def _valuation_metrics(roles):
    """Opt-in valuation metrics listed under the stock's sub-sector(s): sector yaml `valuation: {metrics: [...]}`."""
    out = []
    for r in roles:
        sec = config.sector(r["portfolio"]) or {}
        sub = ((sec.get("subsectors") or sec.get("layers") or {}).get(r["subsector"]) or {})
        out += [m for m in (sub.get("valuation") or {}).get("metrics") or [] if m not in out]
    return out


def _opt_in_lines(row, metrics):
    if not ({"pe_on_5y_avg_eps", "ltm_vs_5y_avg_eps"} & set(metrics)):
        return []
    src = f"rebal_data_bank {_d(row.get('db_snapshot'))}"
    if row.get("eps_5y_avg") in ("", None):
        return [f"- P/E on 5y avg EPS: blank (a year missing or the 5-year mean EPS <= 0; EPS FY22-26 {row.get('eps_fy22_26') or 'n/a'}; {src})"]
    ratio = float(row.get("ltm_vs_5y_avg_eps") or 0)
    read = " (earnings above normal: peak risk)" if ratio > 1.3 else " (earnings below normal)" if 0 < ratio < 0.8 else ""
    return [f"- P/E on 5y avg EPS {_v(row.get('pe_on_5y_avg_eps'))}x vs trailing P/E {_v(row.get('pe'))}x; LTM EPS / 5y avg "
            f"{_v(row.get('ltm_vs_5y_avg_eps'), 2)}{read} (EPS FY22-26 {row.get('eps_fy22_26')}; LTM {_v(row.get('eps_ltm_db'), 1)}; {src}). "
            "Sub-sector opt-in metric; context, not a mark."]


# ---- stock-first sections: profile, KPI values, valuation block --------------------------------------------------
KPI_STATUS_GAP = ("not_found", "not_disclosed")


def _short(src):
    """cycles/2026Q4/stocks/POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt -> screener/Q2FY27/ppt_Nov_2026.txt"""
    return re.sub(r"^cycles/[^/]+/stocks/[^/]+/", "", str(src or "").replace("\\", "/"))


def shared_ids(roles):
    """{kpi id: sub-sector} of `shared: true` KPIs in the sector yaml for this stock's sub-sector(s)."""
    out = {}
    for r in roles:
        for kp in _kpis(r["portfolio"], r["subsector"]) or []:
            if kp.get("shared") and kp.get("id"):
                out[kp["id"]] = r["subsector"]
    return out


def kpi_rows(cycle, t):
    p = config.cycle_dir(cycle) / "data" / "kpi" / "kpi_values.csv"
    return [r for r in _csv(p) if r["ticker"] == t]


def valuation_rows(cycle, t):
    p = config.cycle_dir(cycle) / "data" / "valuation" / "valuation_metrics.csv"
    return [r for r in _csv(p) if r["ticker"] == t and "median" not in r["metric_id"]]    # no peer / group medians on a card


def _cell(x, n=140):
    return str(x or "").replace("|", "/").replace("\n", " ")[:n]


def profile_section(t):
    """A. the stock profile, verbatim (config/stock_profiles/<T>.yaml)."""
    pf = config.CONFIG / "stock_profiles" / f"{t}.yaml"
    if not pf.exists():
        return ["## A. Stock profile", "", f"No profile file `config/stock_profiles/{t}.yaml`. Say so on the card; mark from the KPI rows only.", ""], {}
    txt = pf.read_text(encoding="utf-8")
    d = config.load_yaml(pf) or {}
    val = d.get("valuation") or {}
    L = ["## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/%s.yaml`)" % t, "",
         f"Profile status: **{d.get('status')}**" + (f" (approved {d.get('approved_on')})" if d.get("approved_on") else "")
         + f"; valuation section status: **{val.get('status', 'none')}**. Use `kpis` for what to mark, `guidance` for the company's own "
         "targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. "
         "A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.",
         "**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**", "",
         "```yaml", txt.rstrip(), "```", ""]
    return L, d


def _cmp_cell(r, k):
    """py / pq / pye of a kpi_values row -> 'value (period; p.N)' ; the file is named only when it is not the row's own."""
    v = (r.get(f"{k}_value") or "").strip()
    if not v:
        return ""
    if v == "not_disclosed":
        return "not disclosed"
    src = r.get(f"{k}_source_file") or ""
    where = [r.get(f"{k}_period") or ""]
    if r.get(f"{k}_page"):
        where.append("p." + r[f"{k}_page"])
    if src and src != r.get("source_file"):
        where.append(_short(src))
    return f"{_cell(v, 30)} ({'; '.join(w for w in where if w)})"


def kpi_section(cycle, t, roles, rows):
    """B. this stock's rows of kpi_values.csv (the fixed fetch). Valuation ids (val_*) are shown in C."""
    sh = shared_ids(roles)
    kp = [r for r in rows if not r["kpi_id"].startswith("val_")]
    L = [f"## B. KPI values for {t} (`cycles/{cycle}/data/kpi/kpi_values.csv`, {len(kp)} rows; the fixed quarterly fetch)", "",
         "Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were "
         "read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end "
         "(balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, "
         "so say \"not in pack\" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | "
         "definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers "
         "(you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.", ""]
    if not kp:
        return L + ["**No rows for this stock.** Mark nothing from memory; say \"no fetched KPI values\" under Data gaps.", ""]
    own = [r for r in kp if not r["kpi_id"].startswith("guidance_") and r["kpi_id"] != "profile_may_be_stale"]
    gd = [r for r in kp if r["kpi_id"].startswith("guidance_")]
    stale = [r for r in kp if r["kpi_id"] == "profile_may_be_stale"]
    L += ["| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in own:
        L.append(f"| {r['kpi_id']} | {'yes' if r['kpi_id'] in sh else ''} | {_cell(r['period'], 30)} | {_cell(r['value'], 30)} | "
                 f"{_cmp_cell(r, 'py')} | {_cmp_cell(r, 'pq')} | {_cmp_cell(r, 'pye')} | {_cell(r['unit'], 16)} | "
                 f"{_cell(r['basis'], 30)} | {_cell(_short(r['source_file']), 60)}{': p.' + r['page'] if r.get('page') else ''} | {r['source_date']} | "
                 f"{r['method']} | {r['status']} | {_cell(r['note'])} |")
    if gd:
        L += ["", "**Company guidance rows** (the company's own targets; compare the numbers above with these)", "",
              "| guidance id | guidance | for period | source: page | source date | status | note |", "|---|---|---|---|---|---|---|"]
        for r in gd:
            L.append(f"| {r['kpi_id']} | {_cell(r['guidance_value'], 260) or 'not given'} | {_cell(r['guidance_period'], 30)} | "
                     f"{_cell(_short(r['source_file']), 60)}{': p.' + r['page'] if r.get('page') else ''} | {r['source_date']} | {r['status']} | {_cell(r['note'])} |")
    for r in stale:
        L += ["", f"**Profile may be stale** (fetch agent, {r['source_date']}): {_cell(r['note'], 400)} (source {_short(r['source_file'])}). Say on the card whether it changes the thesis."]
    L.append("")
    return L


def valuation_section(cycle, t, prof, vrows):
    """C. computed valuation block + the profile's valuation method, labelled PROPOSED unless approved."""
    val = (prof or {}).get("valuation") or {}
    st = val.get("status", "none")
    L = [f"## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **{st.upper()}**", ""]
    if st != "approved":
        L += ["**The valuation method below is PROPOSED, not approved (the manager approves at stop point S1). The card must print it as 'proposed'. "
              "Valuation is context for 'what the price assumes', never a mark and never a reason for a call.**", ""]
    if val:
        L += [f"- primary: {val.get('primary')}; cross-check: {val.get('cross_check')}; not used: {val.get('not_used')}",
              f"- reason: {val.get('reason')}; follows: {val.get('follows')}; needs input: {val.get('needs_input')}", ""]
    else:
        L += ["No valuation section in the profile (say so; show the metrics below as plain context).", ""]
    if vrows:
        L += ["| metric | value | unit | status | basis | source | date | note |", "|---|---|---|---|---|---|---|---|"]
        for r in vrows:
            L.append(f"| {r['metric_id']} | {_cell(r['value'], 20)} | {r['unit']} | {r['status']} | {_cell(r['basis'], 50)} | {_cell(r['source'], 70)} | {r['date']} | {_cell(r['note'], 120)} |")
        L += ["", "Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). "
              "Cards do not compare with peers: no industry-group median is shown."]
    else:
        L.append("No computed rows for this stock.")
    L.append("")
    return L


def _cutoffs(wb):
    """Run cut-offs printed in the workbook's fail-comment columns: {name: cutoff}. The percentile cut-offs (pledge) are
    recomputed each run and appear only in the comments of stocks that fail, so they are read from any row."""
    out = {}
    for r in wb.values():
        for col in ("liquidity_fail_comment", "promoter_pledge_fail_comment", "mf_sdp_all_cap_fail_comment"):
            for n, v in re.findall(r"(\w+) \[cutoff: ([-\d.eE]+)", r.get(col) or ""):
                out.setdefault(n, v)
    return out


def thresholds_block(row, wb):
    """Hard-check thresholds (config/review_triggers.yaml + the run's cut-offs) next to this stock's values."""
    c = _cutoffs(wb)
    g = lambda k: row.get(k) if row.get(k) not in (None, "") else "n/a"
    L = ["**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's "
         "fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).", "",
         "| check | this stock | threshold to pass |", "|---|---|---|",
         f"| trading on the price date | {g(next((k for k in row if k.startswith('trading_on_')), ''))} | 1 |",
         f"| PTT list | {g('ptt_fail')} | 1 = not on the list |", f"| ASM | {g('asm_flag')} | 1 = not under ASM |",
         f"| GSM | {g('gsm_flag')} | 1 = not under GSM |",
         f"| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | {g('liq_perc_days_rpt')} | >= {c.get('liq_perc_days', '90')} |",
         f"| liquidity: Rs 10 lakh as % of average daily traded value | {g('liq_one_mil_perc_rpt')} | < {c.get('liq_one_mil', '20')} |",
         f"| liquidity: Rs 10 lakh as % of the least-traded day | {g('liq_max_rpt')} | < {c.get('liq_max', '50')} |",
         f"| liquidity overall (lookback {str(row.get('turnover_liq_check_lookback_start_date'))[:10]} to {str(row.get('turnover_liq_check_lookback_end_date'))[:10]}) | {g('liquidity_check_pass')} | 1 |",
         f"| promoter pledge, % of promoter holding | {g('promoter_pledged_shareholding_pct_t')} | < {c.get('promoter_pledged', 'n/a')} (percentile cut-off, recomputed each run) |",
         f"| total pledged, % of shares | {g('pledged_shareholding_pct_t')} | < {c.get('pledged_shareholding', 'n/a')} (same) |",
         f"| MF holding, % | {g('mf_shareholding_pct_t')} | >= {c.get('mf_shareholding_top100', c.get('mf_shareholding_gt100', '2.5'))} |",
         f"| default probability (SDP) | {g('raw_sdp')} | < {c.get('sdp_gt100', 'n/a')} (cut-off shown for the all-cap check) |", "",
         "Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.", ""]
    return L


def build_one(cycle, t, mem, wb, qchk, rets, scr_fill):
    inp = config.load_inputs(cycle)
    q, pq = inp["results_quarter"], config.prev_quarter(inp["results_quarter"])
    S = config.cycle_dir(cycle) / "stocks" / t
    man = _j(S / "manifest.json") or {}
    gaps, L = [], []

    def gap(field, why, tried, status):
        gaps.append({"ticker": t, "field": field, "why_needed": why, "tried": tried, "status": status})

    row = wb.get(t)
    name = (row or {}).get("Full Name") or t
    roles = mem.get(t, [])
    L += [f"# {t}: evidence pack, {q} (cycle {cycle}; verbatim extracts, no synthesis)", "",
          f"**{name}**. Built {config.today()} by `rebal.py packs` from frozen files in `cycles/{cycle}/stocks/{t}/`.", ""]
    for r in roles:
        L.append(f"- **{r['portfolio']}** ({r['scid']}): {r['role']}"
                 + (f", start weight {r['weight'] * 100:.2f}%" if r["weight"] else "")
                 + f"; sub-sector **{r['subsector'] or 'none'}** (from {r['subsector_source']})")
    for p, st, banner in _status_banners(cycle, t):
        L.append(f"- **{p} candidate status: {st}.** {banner}")
    L.append("")
    kv, vr = kpi_rows(cycle, t), valuation_rows(cycle, t)
    pa, prof = profile_section(t)
    L += pa + kpi_section(cycle, t, roles, kv) + valuation_section(cycle, t, prof, vr)
    for r in kv:
        if r["status"] in KPI_STATUS_GAP and not r["kpi_id"].startswith(("val_", "guidance_")):
            gap(f"kpi:{r['kpi_id']}", "fetched KPI row", "kpi-fetch", r["status"])

    # ---- 1. workbook ----
    L += ["## 1. Model workbook (input of record)", ""]
    if not row:
        L.append("Not in the model workbook (trusts and some new listings are not): numbers come from IR filings / the data bank.")
        gap("workbook_row", "numbers of record", "stock_master.csv", "missing (trust or not covered)")
    else:
        L.append(f"Source: `data/workbook/stock_master.csv` (workbook `{inp['model_workbook']}`, price date {row.get('price_close_date', '')[:10]}).")
        L += ["", f"Mcap Rs {_v(row.get('mcap_scaled_in_cr'), 0)} cr; rank (trading universe) {row.get('mcap_rank_trading_universe')}; "
              f"GICS {row.get('GICS Sub industry_eikon')}; last results {str(row.get('nearest_actual_announcement_date'))[:10]}.", "",
              "| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |", "|---|---|---|---|---|---|---|---|---|---|"]
        for y in range(2022, 2027):
            L.append(f"| {y} | {_v(row.get(f'total_revenue_{y}'))} | {_v(row.get(f'operating_profit_{y}'))} | {_pc(row.get(f'operating_profit_margin_{y}'))} | "
                     f"{_v(row.get(f'net_income_{y}'))} | {_v(row.get(f'eps_{y}'), 2)} | {_v(row.get(f'roe_{y}_derived'))} | "
                     f"{_v(row.get(f'debt_to_equity_{y}'), 2)} | {_v(row.get(f'cash_from_operating_activities_{y}'))} | {_v(row.get(f'free_cash_flow_{y}'))} |")
        L += ["", "Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).", "",
              f"- TTM net income {_v(row.get('net_income_ttm_sum'))}; 1y / 3y TTM NI CAGR {_v(row.get('net_income_ttm_1_year_cagr'), 3)} / {_v(row.get('net_income_ttm_3_year_cagr'), 3)}; "
              f"quality comment: {row.get('prev_4_net_income_data_quality_comment') or 'none'}",
              _debt_line(row),
              f"- P/B {_v(row.get('pb_derived'), 2)}; P/E {_v(row.get('pe'))}; "
              f"fwd P/E 1y / 2y {_v(row.get('fwd_pe_1y_via_smart_estimate'))} / {_v(row.get('fwd_pe_2y_via_smart_estimate'))}",
              *_opt_in_lines(row, _valuation_metrics(roles)),
              f"- Estimates: FY1 revenue growth {_v(row.get('fy1_total_revenue_growth_estimate'), 3)}; FY1 / FY2 EPS growth {_v(row.get('fy1_eps_growth_estimate_via_smart_estimate'), 3)} / "
              f"{_v(row.get('fy2_eps_growth_estimate_via_smart_estimate'), 3)}",
              f"- Price: close {_v(row.get('close_current'), 2)}; change 1m / 3m / 6m / 1y {_pc(row.get('pct_change_1m'))}% / {_pc(row.get('pct_change_3m'))}% / "
              f"{_pc(row.get('pct_change_6m'))}% / {_pc(row.get('pct_change_1y'))}%; distance from 52-week high {_pc(row.get('52wk_dist'))}%",
              f"- Shareholding {str(row.get('date_t'))[:10]} vs {str(row.get('date_t_minus_1'))[:10]}: promoter {_v(row.get('promoter_shareholding_pct_t'), 2)}% ({_v(row.get('promoter_shareholding_pct_abs_change'), 2)} pp), "
              f"MF {_v(row.get('mf_shareholding_pct_t'), 2)}% ({_v(row.get('mf_shareholding_pct_abs_change'), 2)} pp), FII {_v(row.get('fii_shareholding_pct_t'), 2)}% ({_v(row.get('fii_shareholding_pct_abs_change'), 2)} pp), "
              f"pledged {_v(row.get('pledged_shareholding_pct_t'), 2) or 'n/a'}%",
              f"- Street: {row.get('num_recommendations')} recommendations, buy ratio {row.get('buy_ratio')} (3m ago {row.get('buy_ratio_3m_ago')})",
              f"- Quant percentiles: quality {row.get('quality_score_percentile')}, STG {row.get('stg_score_percentile')}, LTG {row.get('ltg_score_percentile')}, "
              f"value {row.get('value_score_percentile')}, RS 1y {row.get('rs1yr_score_percentile')}, momentum {row.get('momentum_score_percentile')}; bottom-quintile: {row.get('scores_bottom_comment') or 'none'}",
              "", "**Eligibility (hard checks; 1 = pass)**", "",
              "| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |", "|---|---|---|---|---|---|---|---|---|",
              "| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(*[row.get(k) for k in [next((c for c in row if c.startswith("trading_on_")), ""), "ptt_fail", "asm_flag",
                                                                         "gsm_flag", "liquidity_check_pass", "promoter_pledge_flag",
                                                                         "mf_sdp_check_all_cap", "summary_data_check_pass", "not_in_psu"]]),
              "", *thresholds_block(row, wb),
              f"Fail comment: {row.get('summary_data_check_fail_comment') or 'none'}. All checks failing (incl. soft): {row.get('fail_comment_merged') or 'none'}.",
              f"Liquidity: avg Rs {row.get('avg_liq_in_cr')} cr/day; % days {row.get('liq_perc_days_rpt')}; one-mil % {row.get('liq_one_mil_perc_rpt')}; max {row.get('liq_max_rpt')}.", ""]

    # ---- 2. quarterly P&L ----
    L += ["## 2. Quarterly P&L (screener.in, Rs crore)", ""]
    qrows = _csv(S / "quarterly.csv")
    if qrows:
        c = qchk.get(t, {})
        L.append(f"Source: `stocks/{t}/quarterly.csv` <- {qrows[-1]['source_url']} ({qrows[-1]['basis']}, pulled {qrows[-1]['pulled_on']}). "
                 f"Check vs workbook net income: **{c.get('status', '')}** {c.get('detail', '')}")
        cols = [k for k in ("Sales", "YoY Sales growth", "Operating Profit", "OPM %", "Other Income", "Profit before tax", "Net Profit", "EPS in Rs") if k in qrows[-1]]
        L += ["", "| Quarter | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]
        L += [f"| {r['period']} | " + " | ".join(r.get(k, "") for k in cols) + " |" for r in qrows[-9:]]
        if dt.date.fromisoformat(qrows[-1]["period_end"]) < q_end(q):
            gap("quarterly_latest", f"{q} result", "screener.in", f"latest is {qrows[-1]['period']}")
    else:
        L.append("No screener.in quarterly numbers.")
        gap("quarterly_pnl", "8-12 quarters of P&L", "screener.in", qchk.get(t, {}).get("detail", "missing"))
    L.append("")

    # ---- 3. returns ----
    L += ["## 3. Return since the last rebalance", ""]
    for r in roles:
        rr = rets.get((r["portfolio"], t))
        if rr:
            L.append(f"- {r['portfolio']}: {rr.get('return_pct')}% ({rr.get('start_close_date')} -> {rr.get('end_close_date')}); vs benchmark {rr.get('vs_benchmark_pp')} pp"
                     + (f"; contribution {rr['contribution_pp']} pp; sub-sector {rr['attr_subsector_pp']} pp; "
                        f"stock-specific {rr['attr_stock_specific_pp']} pp" if rr.get("contribution_pp") not in (None, "") else "")
                     + f"  [source: {rr['_file']}]")
    if not any(rets.get((r["portfolio"], t)) for r in roles):
        L.append("Not computed (run `rebal.py returns`, or no price).")
    L.append("")

    # ---- 4. concall ----
    L += [f"## 4. Concall {q} (S3 `aiConcall_output/{t}/{q}/`)", ""]
    cdir = S / "concall" / q
    summ = sorted(cdir.glob("OverallSummary_*.txt")) if cdir.exists() else []
    if summ:
        meta = _j(next(iter(sorted(cdir.glob("TTMetaData_*.json"))), S)) or {}
        L += [f"Call: {meta.get('broadcast_time', '')[:10]}; transcript {meta.get('pdf_url', '')}", "", "**Summary**", "",
              _clean(summ[-1].read_text(encoding="utf-8"))]
        for lab, pat in (("Positives", "Pos_*.json"), ("Negatives", "Neg_*.json")):
            items = _j(next(iter(sorted(cdir.glob(pat))), S)) or []
            L += ["", f"**{lab}**", ""] + [f"- **{x.get('Name', '')}**: {_clean(x.get('Details', ''))[:ITEM_CAP]}" for x in items if isinstance(x, dict)]
        pl = (_j(next(iter(sorted(cdir.glob("Plan_*.json"))), S)) or {}).get("planned_actions") or []
        L += ["", "**Plans / guidance**", ""] + [f"- {_clean(x.get('planned_actions', x) if isinstance(x, dict) else x)[:ITEM_CAP]}" for x in pl[:20]]
        ex = (_j(next(iter(sorted(cdir.glob("Exec_*.json"))), S)) or {}).get("executed_actions") or []
        L += ["", "**Delivered this quarter (executed actions)**", ""] + [f"- {_clean(x)[:ITEM_CAP]}" for x in ex[:20]]
        if len(pl) > 20 or len(ex) > 20:
            L.append(f"- ... more in `stocks/{t}/concall/{q}/` (Plan_*, Exec_*)")
    else:
        fr = scr_fill.get(t, {})
        tx = sorted((S / "screener" / q).glob("transcript_*.txt"))
        if tx:
            L.append(f"Not in S3. Transcript from screener.in ({fr.get('screener_period', '')}): `stocks/{t}/screener/{q}/{tx[-1].name}` "
                     f"(read it in full; quarter check: {fr.get('quarter_check', '')}). {fr.get('note', '')}")
            gap("concall_s3", "management narrative", "S3; screener.in", "filled from screener.in transcript (raw text, no S3 summary)")
        else:
            L.append(f"No {q} concall in S3 or on screener.in ({fr.get('transcript', 'not checked')}). {fr.get('note', '')}")
            gap("concall", "management narrative", "S3; screener.in", fr.get("transcript", "missing") or "missing")
    pdir = S / "concall" / pq
    psum = sorted(pdir.glob("OverallSummary_*.txt")) if pdir.exists() else []
    if psum:
        L += ["", f"**Previous quarter ({pq}) summary, for comparison**", "", _clean(psum[-1].read_text(encoding="utf-8"))]
    L.append("")

    # ---- 5. QS ----
    L += ["## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)", ""]
    qs = sorted((S / "qs" / "combined").glob("score_*.json"))
    if qs:
        cur, prev = _j(qs[-1]) or {}, (_j(qs[-2]) if len(qs) > 1 else None)
        L.append(f"as_of {cur.get('as_of')} (target {cur.get('target_period')}); **QS {cur.get('qs')}**"
                 + (f" (previous {prev.get('qs')} at {prev.get('as_of')})" if prev else "; no previous file")
                 + f"; NA: {', '.join(cur.get('na_dimensions') or []) or 'none'}; caps: {'; '.join(map(str, cur.get('caps_applied') or [])) or 'none'}; "
                 f"sector label: {cur.get('sector', '')}")
        if cur.get("target_period") != q:
            gap("qs", "QS for the results quarter", "S3 combined", f"target_period {cur.get('target_period')} (not {q})")
        if str(cur.get("as_of", "")) < str(inp["results_cutoff"]):
            gap("qs_as_of", "fresh QS", "S3 combined", f"as_of {cur.get('as_of')} before results_cutoff")
        for k, lab in DIMS.items():
            L += ["", f"**{k.upper()} ({lab}): {cur.get(k)}**" + (f" (previous {prev.get(k)})" if prev else "")]
            L += [f"- {b}" for b in (cur.get("rationales") or {}).get(k, [])]
    else:
        L.append("No QS file in S3.")
        gap("qs", "QS", "S3 combined", "missing")
    L.append("")

    # ---- 6. brokers ----
    L += [f"## 6. Broker reports (S3 `aiBrokerReport_output/{t}/{q}/`, plus `UNKNOWN/`; {pq} for target-price changes)", ""]
    n_cur = 0
    for per in (q, "UNKNOWN"):
        for f in sorted((S / "broker" / per).glob("Main_*.json")) if (S / "broker" / per).exists() else []:
            d = _j(f) or {}
            for c in d.get("companies") or []:
                if str(c.get("ticker", "")).upper() not in (t.upper(), "") and len(d.get("companies") or []) > 1:
                    continue
                n_cur += 1
                L += [f"**{d.get('broker_name', '?')}, {d.get('date_of_recommendation', '?')}** ({per}): {c.get('rating')}; TP {c.get('target_price')} "
                      f"(previous {c.get('previous_target_price')}); CMP {c.get('current_market_price')}  [`{f.name}`]", "",
                      "Thesis: " + _clean(c.get("investment_hypothesis"))[:MAX_BROKER_TEXT], "",
                      "Catalysts: " + "; ".join(_clean(x) for x in c.get("catalysts") or []), "",
                      "Risks: " + "; ".join(_clean(x) for x in c.get("risk_factors") or []), ""]
    if not n_cur:
        L.append(f"No {q} broker report in S3.")
        gap("broker", "street view", f"S3 {q} + UNKNOWN", "none this quarter")
    prev_b = []
    for f in sorted((S / "broker" / pq).glob("Metadata_*.json")) if (S / "broker" / pq).exists() else []:
        m = _j(f) or {}
        prev_b.append(f"{m.get('broker_name')}: {m.get('rating')} TP {m.get('target_price')}")
    if prev_b:
        L += [f"{pq} reports (for TP changes): " + "; ".join(prev_b), ""]

    # ---- 7. PPT ----
    L += [f"## 7. Investor presentation {q}", ""]
    ppts = sorted((S / "ppt" / q).glob("PPT_*.json")) if (S / "ppt" / q).exists() else []
    if ppts:
        d = _j(ppts[-1]) or {}
        mf = _j(next(iter(sorted((S / "ppt" / q).glob("Metadata_*.json"))), S)) or {}
        L.append(f"Source: S3 `aiPPT_output/{t}/{q}/{ppts[-1].name}` ({d.get('total_pages')} pages; original {mf.get('source_url', '')}). "
                 "Check the deck type on the cover before citing it as results.")
        used, cut = 0, 0
        for k in sorted((k for k in d if k.startswith("page ")), key=lambda k: int(k.split()[1])):
            pg = d[k]
            if not isinstance(pg, dict) or pg.get("slide_type") in ("cover_admin",):
                continue
            if used > PPT_BUDGET:
                cut += 1
                continue
            lines = [f"- p{k.split()[1]} [{pg.get('slide_type')}]: {_clean(pg.get('slide_summary'))[:600]}"]
            for tb in (pg.get("tables") or [])[:2]:
                hdr = " | ".join(map(str, tb.get("headers") or []))
                rows = "; ".join(" | ".join(map(str, r)) if isinstance(r, list) else str(r) for r in (tb.get("rows") or [])[:8])
                lines.append(f"  - table '{tb.get('title')}' ({tb.get('unit_context', '')}): {hdr} :: {rows[:700]}")
            used += sum(map(len, lines))
            L += lines
        if cut:
            L.append(f"- ... {cut} more slides not shown (budget {PPT_BUDGET // 1000} KB); read `stocks/{t}/ppt/{q}/{ppts[-1].name}` for them.")
    else:
        sp = sorted((S / "screener" / q).glob("ppt_*.txt"))
        if sp:
            L.append(f"Not in S3. PPT text from screener.in: `stocks/{t}/screener/{q}/{sp[-1].name}` (raw text; read for the KPIs below).")
            gap("ppt_s3", "segment / KPI tables", "S3; screener.in", "filled from screener.in PDF (raw text)")
        else:
            L.append(f"No {q} PPT in S3 or on screener.in.")
            gap("ppt", "segment / KPI tables", "S3; screener.in", scr_fill.get(t, {}).get("ppt", "missing") or "missing")
    L.append("")

    # ---- 8. news ----
    nf = sorted(S.glob("news_since_*.json"))
    news = (_j(nf[-1]) or []) if nf else []
    L += [f"## 8. News themes since the last rebalance (DB `news_themes`, `{nf[-1].name if nf else 'none'}`)", ""]
    L += [f"- {n.get('date')} [{n.get('theme_name')}; +{n.get('positive')}/-{n.get('negative')}]: {_clean(n.get('theme_details'))[:400]}"
          for n in sorted(news, key=lambda n: str(n.get("date")), reverse=True)[:25]]
    if len(news) > 25:
        L.append(f"- ... {len(news) - 25} older items in the file")
    if not news:
        L.append("none")
    L.append("")

    # ---- 9. comments ----
    cm = _j(S / "comments.json") or []
    L += ["## 9. Manager comments (DB `company_comment`, read only)", ""]
    for c in sorted(cm, key=lambda c: str(c.get("created_at")), reverse=True)[:3]:
        L += [f"**{str(c.get('created_at'))[:10]} ({c.get('scid')}, {c.get('author')})**", "", _clean(c.get("body")), ""]
    if not cm:
        L += ["none", ""]

    # ---- 10. KPIs to mark (values are in section B; nothing is extracted by the card) ----
    L += ["## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)", ""]
    seen = set()
    byid = {}
    for r in kv:
        byid.setdefault(r["kpi_id"], r)
    for r in roles:
        k = _kpis(r["portfolio"], r["subsector"])
        if k is None:
            L.append(f"- {r['portfolio']}: sector config not ported yet; use the KPI table in `{config.portfolios()[r['portfolio']]['folder']}/CLAUDE.md`.")
            continue
        for kp in k:
            key = (kp.get("id") or kp.get("name"), r["subsector"])
            if key in seen:
                continue
            seen.add(key)
            row = byid.get(kp.get("id"))
            have = (f"row in B: {row['value']} {row['unit']} ({row['period']}, {row['status']})" if row
                    else "no row with this id in B (look for the profile KPI that covers it; else `n/d` and list under Data gaps)")
            L.append(f"- **{kp.get('name')}** (`{kp.get('id', '')}`{', shared' if kp.get('shared') else ''}; {r['portfolio']} / {r['subsector']}): {kp.get('def', '')}. {have}")
    L.append("")
    L += ["", "## 11. Last cycle", "", "No thesis register or previous card yet (setup quarter for this system)." if not
          any((config.ROOT / config.portfolios()[r["portfolio"]]["folder"] / "thesis_register.csv").exists() for r in roles)
          else "See `<portfolio>/thesis_register.csv` and the previous cycle's card.", ""]
    gl = [g for g in gaps if not g["field"].startswith("kpi:")]
    L[L.index("") + 1:L.index("") + 1] = (["**Gaps this cycle:** " + "; ".join(f"{g['field']} ({g['status']})" for g in gl), ""] if gl else [])
    (S / "pack.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (S / "gaps.json").write_text(json.dumps(gaps, indent=1, ensure_ascii=False), encoding="utf-8")
    return gaps, len("\n".join(L))


def run(cycle, extra=(), only=None):
    """All tier-B packs (+ extra); with `only` (a ticker list) rebuild just those packs and leave stage3/gaps.csv alone."""
    from . import quarterly
    tickers = sorted(set(only)) if only else quarterly.tier_b(cycle, extra)
    mem = membership(cycle)
    wb = {r["ticker"]: r for r in _csv(config.cycle_dir(cycle) / "data" / "workbook" / "stock_master.csv")}
    qchk = {r["ticker"]: r for r in _csv(config.cycle_dir(cycle) / "stage3" / "quarterly_check.csv")}
    scr = {r["ticker"]: r for r in _csv(config.cycle_dir(cycle) / "stage2" / "screener_fill.csv")}
    rets = {}
    for p in config.load_inputs(cycle)["portfolios"]:
        pr = config.portfolios()[p]
        d = config.ROOT / pr["folder"] / f"rebalance_{cycle}" / "data"
        for f, key in ((d / f"universe_returns_{pr['scid']}.csv", "u"), (d / f"returns_{pr['scid']}.csv", "h")):
            for r in _csv(f):
                rets[(p, r["ticker"])] = {**rets.get((p, r["ticker"]), {}), **r, "_file": str(f.relative_to(config.ROOT))}
    allg, sizes = [], {}
    for t in tickers:
        g, n = build_one(cycle, t, mem, wb, qchk, rets, scr)
        allg += g
        sizes[t] = n
    if only:
        return tickers, Counter(g["field"] for g in allg if not g["field"].startswith("kpi:")), sizes
    out = config.cycle_dir(cycle) / "stage3" / "gaps.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["ticker", "field", "why_needed", "tried", "status"]); w.writeheader(); w.writerows(allg)
    hard = Counter(g["field"] for g in allg if not g["field"].startswith("kpi:"))
    config.record_stage(cycle, "packs", stocks=len(tickers), gaps=dict(hard), kpi_rows_not_found=sum(1 for g in allg if g["field"].startswith("kpi:")))
    return tickers, hard, sizes
