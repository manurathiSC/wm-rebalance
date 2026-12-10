"""Valuation context for the 12 holdings (Dec-26). Reads frozen DB pulls in ../data and writes data/valuation_table_2026-12-08.csv.
Inputs hard-coded below come from the evidence files (company Q2 FY27 documents), each with its source.
EV/EBITDA uses H1 FY27 EBITDA x 2 (a run-rate, NOT a normalised figure) and Sep-26 net debt; see the LEARN guide for why that matters.
All Rs crore unless stated. FX for $/t: Rs 93 (Hindalco call, raw p.10)."""
import csv
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "data"
FX = 93.0

# net debt (+) / net cash (-), Rs cr, Sep-26; H1 FY27 EBITDA (ex other income where the company gives it), H1 sales tonnes (mt)
# source keys: evidence file section 1
INP = {
    "JSWSTEEL":   dict(nd=44482, ebitda=19314, t=13.71, note="consol; adj EBITDA; net debt DECK p.37"),
    "TATASTEEL":  dict(nd=91423, ebitda=20035, t=15.19, note="consol; PR p.1-2; deliveries 15.19 mt (d)"),
    "JINDALSTEL": dict(nd=14786, ebitda=5171,  t=4.61,  note="consol; adj EBITDA; DECK p.19-20"),
    "SAIL":       dict(nd=20583, ebitda=8917,  t=9.326, note="GROSS borrowings used (net debt n/d); EV overstated"),
    "SHYAMMETL":  dict(nd=192,   ebitda=1588.3, t=None, note="operating EBITDA ex other income; multi-metal, no single tonne"),
    "JSL":        dict(nd=3121,  ebitda=2762,  t=1.245, note="consol; bank and FI loans only"),
    "APLAPOLLO":  dict(nd=-1628, ebitda=989.1, t=1.708, note="net cash 16,281 mn; EBITDA ex other income; 9,891 mn"),
    "WELCORP":    dict(nd=-3887, ebitda=1419.1, t=None, note="EBITDA ex other income (d) 1,419; company figure 1,538 includes it"),
    "HINDALCO":   dict(nd=80435, ebitda=28746, t=None, note="consol reported EBITDA; incl Novelis, copper"),
    "NATIONALUM": dict(nd=-12000, ebitda=5118, t=None, note="cash+investments ~12,000 (borrowings n/d); EBITDA ex other non-op (d)"),
    "NMDC":       dict(nd=-8158, ebitda=4413, t=None, note="net cash (d); EBITDA ex other income (d)"),
    "MOIL":       dict(nd=-778.5, ebitda=245.4, t=None, note="cash (d), no borrowings; EBITDA ex other income (d)"),
}
PRICE = {"JSWSTEEL": 1311.5, "TATASTEEL": 161.55, "JINDALSTEL": 1100.9, "SAIL": 158.9, "SHYAMMETL": 1340.0, "JSL": 709.0,
         "APLAPOLLO": 1595.0, "WELCORP": 2336.8, "HINDALCO": 914.2, "NATIONALUM": 299.7, "NMDC": 67.18, "MOIL": 228.25}  # 4-Dec-26 closes (DB)

v1 = {r["ticker"]: r for r in csv.DictReader(open(D / "valuation_inputs_databank_2026-12-04_pulled-2026-12-08.csv", encoding="utf-8"))}
v2 = {r["ticker"]: r for r in csv.DictReader(open(D / "valuation_inputs2_databank_2026-12-04_pulled-2026-12-08.csv", encoding="utf-8"))}
f = lambda x: float(x) if x not in ("", None) else None

rows = []
for t, i in INP.items():
    a, b = v1[t], v2[t]
    mcap = f(a["mcap_scaled_in_cr"]); price = PRICE[t]
    shares = mcap / price  # crore shares
    ev = mcap + i["nd"]; ann = i["ebitda"] * 2
    eps = [f(a[f"eps_{y}"]) for y in (2022, 2023, 2024, 2025, 2026)]
    avg = sum(eps) / 5; ltm = f(a["eps_actvalue_ltm"]); e27 = f(a["eps_smart_estimate_2027"]); e28 = f(a["eps_smart_estimate_2028"])
    eq = f(b["total_equity_2026"]) / 1e7  # Rs -> Rs cr
    bvps = eq / shares
    r = dict(
        ticker=t, price=price, mcap_cr=round(mcap), net_debt_cr=i["nd"], ev_cr=round(ev), annualised_ebitda_cr=round(ann),
        ev_ebitda_x=round(ev / ann, 1), pe_ltm_x=round(price / ltm, 1), pe_fy27e_x=round(price / e27, 1), pe_fy28e_x=round(price / e28, 1),
        eps_ltm=round(ltm, 1), eps_5yr_avg=round(avg, 1), ltm_vs_5yr_avg=round(ltm / avg, 2), pe_on_5yr_avg_x=round(price / avg, 1),
        pb_fy26_x=round(mcap / eq, 2), ltm_eps_over_bvps_pct=round(100 * ltm / bvps, 1),
        ev_per_tonne_rs=round(ev * 1e7 / (i["t"] * 2 * 1e6)) if i["t"] else "",
        ev_per_tonne_usd=round(ev * 1e7 / (i["t"] * 2 * 1e6) / FX) if i["t"] else "", note=i["note"],
    )
    rows.append(r)
w = csv.DictWriter(open(D / "valuation_table_2026-12-08.csv", "w", newline="", encoding="utf-8"), fieldnames=list(rows[0]))
w.writeheader(); w.writerows(rows)
cols = ["ticker", "mcap_cr", "ev_cr", "ev_ebitda_x", "pe_ltm_x", "pe_fy28e_x", "eps_ltm", "eps_5yr_avg", "ltm_vs_5yr_avg", "pe_on_5yr_avg_x", "pb_fy26_x", "ltm_eps_over_bvps_pct", "ev_per_tonne_usd"]
print(" | ".join(cols))
for r in rows:
    print(" | ".join(str(r[c]) for c in cols))
