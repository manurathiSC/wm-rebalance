"""Step 1-2: eligibility funnel + keyword/tag candidate search.

Input : <US ETF>/data/universe/US_ETF_Universe_2026-11-27.xlsx  (sheet 'ETF Universe', header row 2)
Output: ../data/eligible_universe.csv, ../data/keyword_hits.csv, printed funnel
Rules : tradable + fractionable required; leveraged/inverse, defined-outcome and option-income
        wrappers excluded; AUM >= $100M is the hard floor for PROPOSED ETFs (sub-$100M hits are
        kept in keyword_hits.csv only so exceptions can be documented). 1 Cr liquidity = report only.
"""
import re
import warnings
import pathlib
warnings.filterwarnings("ignore")
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]                      # .../US ETF
UNIVERSE = ROOT / "data" / "universe" / "US_ETF_Universe_2026-11-27.xlsx"
OUT = HERE.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_excel(UNIVERSE, sheet_name="ETF Universe", header=1)

funnel = [("All ETFs in universe", len(df))]
d = df[df.tt_tradable == True]
funnel.append(("Tradable on Tickertape", len(d)))
d = d[d.tt_fraction == True]
funnel.append(("+ Fractionable", len(d)))
d = d[~d.primary_shelf.isin(["Leveraged / Inverse", "Defined Outcome / Buffer"])]
WRAP = re.compile(r"covered call|option income|buywrite|buffer|premium income|\b[23]x\b|daily (bull|bear)|inverse|leveraged|enhanced income|yieldmax", re.I)
d = d[~d.name.fillna("").str.contains(WRAP)]
funnel.append(("+ Excl. leveraged/inverse, buffer, option-income wrappers", len(d)))
eligible_any_aum = d.copy()
d100 = d[d.aum_usd_m >= 100]
funnel.append(("+ AUM >= $100M (hard floor for proposals)", len(d100)))

for k, v in funnel:
    print(f"{v:>6}  {k}")

# keyword map -> (smallcase, sub-theme). Existing + candidate-new sub-themes.
KW = {
    ("Cleantech", "Diversified clean-transition core"): r"clean energy|renewable|green energy|energy transition|climate|low carbon|decarboni|clean tech|cleantech|sustainable energy|net zero",
    ("Cleantech", "Solar"): r"\bsolar\b",
    ("Cleantech", "Wind"): r"\bwind\b",
    ("Cleantech", "Hydrogen"): r"hydrogen|fuel cell",
    ("Cleantech", "Battery, storage & EV"): r"lithium|battery|batteries|energy storage|electric vehicle|\bEV\b|autonomous|electrification|future mobility",
    ("Cleantech", "Water & Waste"): r"\bwater\b|waste|environmental services|recycl|circular economy|pollution",
    ("Cleantech", "Sustainable agri & AgriTech"): r"agri|agtech|farm|food innovation|\bfood\b|fertili",
    ("Cleantech", "NEW: Grid & electrification infra"): r"\bgrid\b|smart grid|power infrastructure|electrical equipment|transmission|utilit",
    ("Cleantech", "NEW: Critical / transition minerals"): r"copper|rare earth|critical (metal|mineral)|strategic metal|battery metal|nickel|graphite|cobalt|transition metal",
    ("Cleantech", "NEW: Carbon markets"): r"carbon (allowance|credit|offset|market|strategy)|emission allowance",
    ("Cyber & Quantum", "Cybersecurity"): r"cyber|security|hacker|\bhack\b|data protection|zero trust",
    ("Cyber & Quantum", "Quantum computing"): r"quantum",
    ("Cyber & Quantum", "NEW: Defence / govt IT"): r"defen[cs]e|aerospace|national security",
    ("Cyber & Quantum", "NEW: Cloud / data infra"): r"\bcloud\b|data cent|software",
    ("Nuclear", "Uranium miners & physical fuel"): r"uranium",
    ("Nuclear", "Diversified nuclear value chain"): r"nuclear",
    ("Nuclear", "Small Modular Reactors"): r"small modular|\bSMR\b|advanced reactor|next.gen.* nuclear",
    ("Nuclear", "NEW: Power for AI / data centres"): r"power demand|data cent.* power|ai power|electricity demand|power producer|power & infra|power and infra",
}

text = (eligible_any_aum.name.fillna("") + " || " + eligible_any_aum.Objective.fillna("") + " || "
        + eligible_any_aum.themes_tag.fillna("") + " " + eligible_any_aum.primary_subshelf.fillna(""))
rows = []
for (sc, st), pat in KW.items():
    rx = re.compile(pat, re.I)
    hit = eligible_any_aum[text.str.contains(rx)]
    for _, r in hit.iterrows():
        rows.append({"smallcase": sc, "subtheme": st, **r[[
            "ticker", "name", "aum_usd_m", "delisting_risk", "expense_ratio", "1 Cr PASSES ALL 3",
            "30D median traded value", "primary_shelf", "primary_subshelf", "theme_cluster",
            "windmill_us_smallcases", "Objective"]].to_dict()})
hits = pd.DataFrame(rows)
hits.to_csv(OUT / "keyword_hits.csv", index=False)
eligible_any_aum.to_csv(OUT / "eligible_universe.csv", index=False)
pd.DataFrame(funnel, columns=["step", "etfs_remaining"]).to_csv(OUT / "funnel.csv", index=False)
print("hits:", len(hits), "unique tickers:", hits.ticker.nunique())
