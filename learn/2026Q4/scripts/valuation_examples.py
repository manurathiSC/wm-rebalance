"""Valuation table for the learning guides (Infra + AI-DC), Dec-26 cycle.

Reads only frozen files:
  cycles/2026Q4/data/workbook/stock_master.csv   (model workbook summary_data_2026-12-03_mf_2_5_non_model.xlsx, price date 2026-12-02)
  cycles/2026Q4/stocks/<T>/quarterly.csv          (screener.in consolidated quarterly P&L, pulled 2026-12-09; held stocks only)
  infra_tracker/universe.csv, ai_dc_theme/universe.csv

Writes (v2, 2026-12-09 afternoon, after the net-debt fix; the first run's files are kept unchanged):
  learn/2026Q4/data/valuation_examples_2026-12-09_v2.csv   one row per example stock
  learn/2026Q4/data/subsector_medians_2026-12-09_v2.csv     median multiples per sub-sector (universe members with data)

Units: workbook P&L / balance-sheet fields are raw rupees; converted to Rs crore (/1e7).
(d) columns are our arithmetic. Net debt (v2): stock_master `net_debt_fy_cr` = total_debt_outstanding at FY-end
(31-Mar-26) minus the cash field with the SAME date, from DB rebal_data_bank 4-Dec-26 (docs/HANDOFF_net_debt_pe_median_
2026-12-09.md). v1 used FY26 debt minus 30-Sep-26 cash (mixed dates). The old derived field (current liabilities only) is
not used. `pe_median` is the GICS industry-group median P/E, not the stock's own history.
Workbook `operating_profit` is after depreciation (EBIT-like): POWERGRID FY26 26,363 cr vs screener
quarterly operating profit (EBITDA) of ~9,700 cr a quarter. So EV/EBIT from the workbook, EV/EBITDA (TTM)
from screener quarterly.csv where we have it.

Run: python -I learn/2026Q4/scripts/valuation_examples.py   (from the repo root)
"""
import csv
import math
import os
import statistics as st

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
WB = os.path.join(ROOT, "cycles", "2026Q4", "data", "workbook", "stock_master.csv")
OUT = os.path.join(ROOT, "learn", "2026Q4", "data")

EXAMPLES = [
    # ticker, business type (guide), infra sub-sector, ai-dc layer
    ("POWERGRID", "regulated_asset", "transmission", ""),
    ("NTPC", "regulated_asset", "power_generation", ""),
    ("NTPCGREEN", "contracted_asset", "renewable_ipp", ""),
    ("ADANIGREEN", "contracted_asset", "renewable_ipp", ""),
    ("ADANIPOWER", "contracted_asset", "power_generation", ""),
    ("INDUSTOWER", "contracted_asset", "telecom_towers", ""),
    ("GMRAIRPORT", "regulated_asset", "airports", ""),
    ("IRB", "contracted_asset", "roads", ""),
    ("ADANIPORTS", "volume_asset", "ports", ""),
    ("JSWINFRA", "volume_asset", "ports", ""),
    ("LT", "contractor", "epc", "construction_mep"),
    ("NCC", "contractor", "epc", ""),
    ("KEC", "contractor", "epc", "construction_mep"),
    ("TECHNOE", "contractor", "epc", "construction_mep"),
    ("RVNL", "contractor", "rail_govt", ""),
    ("WABAG", "contractor", "water", ""),
    ("CGPOWER", "equipment_upcycle", "heavy_electrical", "electrical_infra"),
    ("SIEMENS", "equipment_upcycle", "heavy_electrical", "electrical_infra"),
    ("ENRIN", "equipment_upcycle", "heavy_electrical", ""),
    ("GVT&D", "equipment_upcycle", "heavy_electrical", "electrical_infra"),
    ("SCHNEIDER", "equipment_upcycle", "heavy_electrical", "electrical_infra"),
    ("TDPOWERSYS", "equipment_upcycle", "heavy_electrical", "electrical_infra"),
    ("CUMMINSIND", "equipment_upcycle", "capital_goods", "power_backup"),
    ("SUZLON", "policy_manufacturer", "renewable_equipment", "renewable_power_for_dc"),
    ("WAAREEENER", "policy_manufacturer", "renewable_equipment", "renewable_power_for_dc"),
    ("ULTRACEMCO", "commodity_converter", "cement", ""),
    ("POLYCAB", "commodity_converter", "cables_wires", "cables"),
    ("KEI", "commodity_converter", "cables_wires", "cables"),
    ("APARINDS", "commodity_converter", "cables_wires", "cables"),
    ("ANANTRAJ", "holdco_hybrid", "", "dc_platforms"),
    ("BHARTIARTL", "holdco_hybrid", "", "connectivity"),
    ("BLUESTARCO", "equipment_upcycle", "", "cooling"),
    ("KRN", "equipment_upcycle", "", "cooling"),
    ("NETWEB", "compute", "", "compute_it"),
    ("BBOX", "compute", "", "compute_it"),
    ("E2E", "compute", "", "compute_it"),
]

COE = 0.12          # illustrative cost of equity for the reverse-P/E years (assumption, not a source)
TERMINAL_PE = 20.0  # illustrative P/E the stock settles at once high growth ends (assumption)


def f(x):
    try:
        v = float(x)
        return None if math.isnan(v) else v
    except (TypeError, ValueError):
        return None


def cr(x):
    v = f(x)
    return None if v is None else v / 1e7


def r(v, n=1):
    return "" if v is None else round(v, n)


def years_needed(pe, g):
    """Years of EPS growth g needed before P/E falls from `pe` to TERMINAL_PE at a constant price path
    earning COE: pe = TERMINAL_PE * ((1+g)/(1+COE))**N  ->  N = ln(pe/TERMINAL_PE) / ln((1+g)/(1+COE))."""
    if pe is None or pe <= TERMINAL_PE:
        return 0.0 if pe is not None else None
    return math.log(pe / TERMINAL_PE) / math.log((1 + g) / (1 + COE))


def implied_cagr(pe, years):
    """EPS growth a year for `years` that takes P/E from `pe` to TERMINAL_PE while the holder earns COE:
    g = (1+COE) * (pe/TERMINAL_PE)**(1/years) - 1. In %."""
    if pe is None or pe <= 0:
        return None
    return ((1 + COE) * (pe / TERMINAL_PE) ** (1 / years) - 1) * 100


def ttm_ebitda(ticker):
    p = os.path.join(ROOT, "cycles", "2026Q4", "stocks", ticker, "quarterly.csv")
    if not os.path.exists(p):
        return None, ""
    rows = list(csv.DictReader(open(p, encoding="utf-8")))
    vals = [(row.get("Quarter") or row.get("quarter"), f(row.get("Operating Profit"))) for row in rows]
    vals = [v for v in vals if v[1] is not None]
    if len(vals) < 4:
        return None, ""
    last4 = vals[-4:]
    return sum(v for _, v in last4), f"{last4[0][0]}..{last4[-1][0]}"


def main():
    wb = {row["ticker"]: row for row in csv.DictReader(open(WB, encoding="utf-8"))}
    rows = []
    for t, btype, sub_i, sub_a in EXAMPLES:
        x = wb.get(t)
        out = {"ticker": t, "business_type": btype, "infra_subsector": sub_i, "aidc_layer": sub_a}
        if not x:
            out["note"] = "not in workbook stock_master"
            rows.append(out)
            continue
        eps = [f(x[f"eps_{y}"]) for y in range(2022, 2027)]
        eps_ok = [e for e in eps if e is not None]
        eps_avg = sum(eps_ok) / len(eps_ok) if len(eps_ok) >= 3 else None
        price = f(x["close_current"])
        eps_ltm = f(x["eps_actvalue_ltm"])
        mcap = f(x["mcap_scaled_in_cr"])
        debt = f(x["gross_debt_fy_cr"])
        cash = f(x["cash_fy_cr"])
        nd = f(x["net_debt_fy_cr"])          # same date; None when flagged (n/m, no same-date cash)
        ev = (mcap + nd) if (mcap is not None and nd is not None) else None
        ebit = cr(x["operating_profit_2026"])
        ebitda_ttm, ebitda_span = ttm_ebitda(t)
        cfo = [cr(x[f"cash_from_operating_activities_{y}"]) for y in range(2022, 2027)]
        opp = [cr(x[f"operating_profit_{y}"]) for y in range(2022, 2027)]
        fcf = [cr(x[f"free_cash_flow_{y}"]) for y in range(2022, 2027)]
        pairs = [(c, o) for c, o in zip(cfo, opp) if c is not None and o is not None]
        roes = [f(x[f"roe_{y}_derived"]) for y in range(2022, 2027)]
        roes = [v for v in roes if v is not None]
        pe = f(x["pe"])
        out.update({
            "name": x["Full Name"],
            "price_date": x["price_close_date"][:10],
            "price": r(price, 1),
            "mcap_cr": r(mcap, 0),
            "mcap_rank": x["mcap_rank"],
            **{f"eps_{y}": r(e, 2) for y, e in zip(range(2022, 2027), eps)},
            "eps_ltm": r(eps_ltm, 2),
            "eps_5y_avg_d": r(eps_avg, 2),
            "ltm_vs_5y_avg_d": r(eps_ltm / eps_avg, 2) if (eps_ltm and eps_avg and eps_avg > 0) else "",
            "eps_fy27e": r(f(x["eps_smart_estimate_2027"]), 2),
            "eps_fy28e": r(f(x["eps_smart_estimate_2028"]), 2),
            "pe_ltm": r(pe, 1),
            "gics_industry_group": x["gics_industry_group"],
            "pe_industry_group_median": r(f(x["pe_median"]), 1),
            "pe_on_5y_avg_eps_d": r(price / eps_avg, 1) if (price and eps_avg and eps_avg > 0) else "",
            "fwd_pe_1y": r(f(x["fwd_pe_1y_via_smart_estimate"]), 1),
            "fwd_pe_2y": r(f(x["fwd_pe_2y_via_smart_estimate"]), 1),
            "fy1_eps_growth_pct": r(f(x["fy1_eps_growth_estimate_via_smart_estimate"]), 1),
            "fy2_eps_growth_pct": r(f(x["fy2_eps_growth_estimate_via_smart_estimate"]), 1),
            "eps_cagr_3y": r(f(x["three_year_eps_growth"]), 1),
            "rev_cagr_3y": r(f(x["three_year_revenue_growth"]), 1),
            "pb": r(f(x["pb_derived"]), 2),
            "roe_2026_pct": r(f(x["roe_2026_derived"]), 1),
            "roe_5y_avg_pct_d": r(sum(roes) / len(roes), 1) if roes else "",
            "opm_2026": r(f(x["operating_profit_margin_2026"]), 3),
            "revenue_fy26_cr": r(cr(x["total_revenue_2026"]), 0),
            "ebit_fy26_cr": r(ebit, 0),
            "ebitda_ttm_cr_screener": r(ebitda_ttm, 0),
            "ebitda_ttm_span": ebitda_span,
            "debt_fy_cr": r(debt, 0),
            "cash_same_date_cr": r(cash, 0),
            "net_debt_fy_cr": r(nd, 0),
            "net_debt_date": x["net_debt_fy_date"],
            "net_debt_flag": x["net_debt_flag"],
            "cash_latest_cr": r(f(x["cash_latest_cr"]), 0),
            "cash_latest_date": x["cash_latest_date"],
            "ev_d_cr": r(ev, 0),
            "ev_ebit_fy26_d": r(ev / ebit, 1) if (ev and ebit and ebit > 0) else "",
            "ev_ebitda_ttm_d": r(ev / ebitda_ttm, 1) if (ev and ebitda_ttm and ebitda_ttm > 0) else "",
            "net_debt_to_ebitda_ttm_d": r(nd / ebitda_ttm, 2) if (nd is not None and ebitda_ttm) else "",
            "cfo_to_ebit_5y_d": r(sum(c for c, _ in pairs) / sum(o for _, o in pairs), 2) if pairs and sum(o for _, o in pairs) > 0 else "",
            "fcf_5y_sum_cr_d": r(sum(v for v in fcf if v is not None), 0) if any(v is not None for v in fcf) else "",
            "implied_10y_eps_cagr_pct_d": r(implied_cagr(pe, 10), 1),
            "yrs_needed_g15_d": r(years_needed(pe, 0.15), 1),
            "yrs_needed_g20_d": r(years_needed(pe, 0.20), 1),
            "yrs_needed_g25_d": r(years_needed(pe, 0.25), 1),
            "return_1y": r(f(x["pct_change_1y"]) * 100 if f(x["pct_change_1y"]) is not None else None, 1),
            "dist_52wk_high": r(f(x["52wk_dist"]) * 100 if f(x["52wk_dist"]) is not None else None, 1),
            "buy_ratio": r(f(x["buy_ratio"]), 2),
            "num_recs": x["num_recommendations"],
        })
        rows.append(out)

    cols = []
    for row in rows:
        for k in row:
            if k not in cols:
                cols.append(k)
    os.makedirs(OUT, exist_ok=True)
    p1 = os.path.join(OUT, "valuation_examples_2026-12-09_v2.csv")
    with open(p1, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    # sub-sector medians over universe members that have the field
    med_rows = []
    for port, path in (("infra", "infra_tracker/universe.csv"), ("ai_dc", "ai_dc_theme/universe.csv")):
        uni = list(csv.DictReader(open(os.path.join(ROOT, path), encoding="utf-8")))
        groups = {}
        for u in uni:
            groups.setdefault(u["subsector"], []).append(u["ticker"])
        for sub, tickers in sorted(groups.items()):
            def vals(field, lo=None, hi=None):
                out = []
                for tk in tickers:
                    v = f(wb.get(tk, {}).get(field))
                    if v is None:
                        continue
                    if lo is not None and v <= lo:
                        continue
                    if hi is not None and v > hi:
                        continue
                    out.append(v)
                return out
            pe = vals("pe", 0, 500)
            fpe = vals("fwd_pe_2y_via_smart_estimate", 0, 500)
            pb = vals("pb_derived", 0, 100)
            roe = vals("roe_2026_derived", -100, 200)
            g3 = vals("three_year_eps_growth", -100, 1000)
            med_rows.append({
                "portfolio": port, "subsector": sub, "members": len(tickers),
                "n_pe": len(pe), "median_pe_ltm": r(st.median(pe), 1) if pe else "",
                "median_fwd_pe_2y": r(st.median(fpe), 1) if fpe else "",
                "median_pb": r(st.median(pb), 2) if pb else "",
                "median_roe_2026": r(st.median(roe), 1) if roe else "",
                "median_eps_cagr_3y": r(st.median(g3), 1) if g3 else "",
                "members_list": " ".join(tickers),
            })
    p2 = os.path.join(OUT, "subsector_medians_2026-12-09_v2.csv")
    with open(p2, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(med_rows[0].keys()))
        w.writeheader()
        w.writerows(med_rows)
    print("wrote", p1, len(rows), "rows;", p2, len(med_rows), "rows")


if __name__ == "__main__":
    main()
