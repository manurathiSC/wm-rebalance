"""Step 5a: fetch current holdings for every in-scope ETF (current + proposed + optional + removed).

    python scripts/04_fetch_holdings.py

Source precedence (PostgreSQL us_etf_constituents was unreachable on 30-Nov-2026: connection timeout, VPN):
  1. Issuer full-holdings file   -> coverage FULL
       Global X CSV  (assets.globalxetfs.com/funds/holdings/<t>_full-holdings_<yyyymmdd>.csv)  LIT HYDR KROP BUG URA
       First Trust   (ftportfolios.com EtfHoldings.aspx table)                                 QCLN FAN CIBR GRID
       Defiance      (defianceetfs.com/<t>-full-holdings/ table)                                QTUM
  2. stockanalysis.com holdings page -> coverage TOP25 (25 largest positions; overlap with these funds is a FLOOR)
     VanEck, iShares, Invesco, Sprott, WisdomTree, Defiance, Range and Themes files are JS-gated or bot-blocked.
Output: ../data/holdings_latest.csv  (one row per ETF x holding, weight in % of net assets)
"""
import io
import pathlib
import re
import time
import warnings
from datetime import date, timedelta
warnings.filterwarnings("ignore")
import pandas as pd
import requests

OUT = pathlib.Path(__file__).resolve().parents[1] / "data"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}

GLOBALX = ["LIT", "HYDR", "KROP", "BUG", "URA"]
FIRSTTRUST = ["QCLN", "FAN", "CIBR", "GRID"]
DEFIANCE = ["QTUM"]
TOP25 = ["TAN", "PHO", "EVX", "ICLN", "MOO", "CGW", "REMX", "WQTM", "WCBR", "URNM", "URNJ", "NUKZ", "NLR", "SMRF",
         "HACK", "IHAK",
         # other Windmill smallcases that share ETFs/themes with ours (cross-smallcase look-through)
         "DTCR", "XLU",            # SCUSNM_0005 AI Power & Data Centre (with GRID, NLR)
         "SMH", "DRAM", "COPX"]    # SCUSNM_0002 AI Chip & Hardware (with REMX)


def globalx(t):
    d = date.today()
    for _ in range(10):
        url = f"https://assets.globalxetfs.com/funds/holdings/{t.lower()}_full-holdings_{d:%Y%m%d}.csv"
        r = requests.get(url, headers=UA, timeout=40)
        if r.status_code == 200 and "Net Assets" in r.text[:400]:
            asof = re.search(r"as of (\d{1,2}/\d{1,2}/\d{4})", r.text[:200]).group(1)
            x = pd.read_csv(io.StringIO(r.text), skiprows=2)
            x = x[pd.to_numeric(x["% of Net Assets"], errors="coerce").notna()]
            return pd.DataFrame({"symbol": x["Ticker"].astype(str).str.strip(), "holding_name": x["Name"].astype(str).str.strip(),
                                 "weight_pct": x["% of Net Assets"].astype(float), "as_of": pd.to_datetime(asof).date(),
                                 "source": "Global X full holdings", "coverage": "FULL", "url": url})
        d -= timedelta(days=1)
    raise RuntimeError(f"no Global X file for {t}")


def firsttrust(t):
    url = f"https://www.ftportfolios.com/Retail/Etf/EtfHoldings.aspx?Ticker={t}"
    h = requests.get(url, headers=UA, timeout=40).content.decode("utf-8", errors="replace")
    x = max(pd.read_html(io.StringIO(h)), key=len)
    x.columns = x.iloc[0]
    x = x.iloc[1:]
    asof = re.findall(r"\d{1,2}/\d{1,2}/20\d\d", h)[0]
    return pd.DataFrame({"symbol": x["Identifier"].astype(str).str.strip(), "holding_name": x["Security Name"].astype(str).str.strip(),
                         "weight_pct": x["Weighting"].astype(str).str.rstrip("%").astype(float),
                         "as_of": pd.to_datetime(asof).date(), "source": "First Trust full holdings", "coverage": "FULL", "url": url})


def defiance(t):
    url = f"https://www.defianceetfs.com/{t.lower()}-full-holdings/"
    h = requests.get(url, headers=UA, timeout=40).content.decode("utf-8", errors="replace")
    x = max(pd.read_html(io.StringIO(h)), key=len)
    asof = re.search(r"as of (\d{1,2}/\d{1,2}/\d{4})", h).group(1)
    return pd.DataFrame({"symbol": x["Ticker"].astype(str).str.strip(), "holding_name": x["Name"].astype(str).str.strip(),
                         "weight_pct": x["ETF Weight"].astype(str).str.rstrip("%").str.replace(",", "").astype(float),
                         "as_of": pd.to_datetime(asof).date(), "source": "Defiance full holdings", "coverage": "FULL", "url": url})


def stockanalysis(t):
    url = f"https://stockanalysis.com/etf/{t.lower()}/holdings/"
    h = requests.get(url, headers=UA, timeout=40).content.decode("utf-8", errors="replace")
    x = pd.read_html(io.StringIO(h))[0]
    n_total = re.findall(r"(\d+)\s+[Hh]oldings", h)
    wcol = next(c for c in x.columns if "Weight" in str(c))
    return pd.DataFrame({"symbol": x["Symbol"].fillna("").astype(str).str.strip(), "holding_name": x["Name"].astype(str).str.strip(),
                         "weight_pct": x[wcol].astype(str).str.rstrip("%").str.replace(",", "").astype(float),
                         "as_of": date.today(), "source": "stockanalysis.com top 25", "coverage": "TOP25", "url": url,
                         "fund_total_holdings": int(max(map(int, n_total))) if n_total else None})


frames = []
for fn, lst in [(globalx, GLOBALX), (firsttrust, FIRSTTRUST), (defiance, DEFIANCE), (stockanalysis, TOP25)]:
    for t in lst:
        try:
            x = fn(t)
            x.insert(0, "etf", t)
            frames.append(x)
            print(f"{t:5} {x.coverage.iat[0]:5} rows={len(x):3} wsum={x.weight_pct.sum():6.1f}  as_of={x.as_of.iat[0]}")
        except Exception as e:
            print(t, "FAILED", type(e).__name__, e)
        time.sleep(0.8)
df = pd.concat(frames, ignore_index=True)
df.to_csv(OUT / "holdings_latest.csv", index=False)
print("wrote", OUT / "holdings_latest.csv", len(df))
