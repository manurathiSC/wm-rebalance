"""Stage 3a: fill concall-transcript and PPT gaps from screener.in (S3 stays the main source).

Same approach as wm-quaterly-ppt/screener_pipeline (public company page, no login, 2 s between pages,
BSE PDFs fetched with a bseindia Referer), extended from PPT to the concall transcript.

Which names: every holding / watchlist row in stage0/freshness.csv whose S3 concall or S3 PPT for the results
quarter is not "ok", plus any --tickers (e.g. shortlisted candidates). finlens and DB concall_data are copies of S3,
so they are not tried (manager, 2026-12-09).

Which entry: screener lists concalls by the MONTH OF THE CALL ("Nov 2026"). For results quarter Q the call falls
1-3 months after the quarter end (Q2FY27 = Jul-Sep 2026 -> Oct, Nov or Dec 2026). The latest entry in that window
is used; anything outside it is not.

Writes  cycles/<c>/stocks/<T>/screener/<Q>/transcript_<Mon_YYYY>.pdf + .txt, ppt_<Mon_YYYY>.pdf + .txt, manifest.json
        cycles/<c>/stage2/screener_fill.csv (one row per ticker: what S3 lacked, what screener filled, URLs)
Never invents a document: no entry in the window -> "not on screener" and the card shows the gap.
"""
import csv
import datetime as dt
import json
import time
import urllib.parse
import warnings

from . import config

warnings.filterwarnings("ignore", module="requests")
BASE = "https://www.screener.in"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                         "Chrome/124.0.0.0 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"}
PAUSE = 2.0


def call_window(q):
    """Q2FY27 -> (date(2026,10,1), date(2026,12,1)): months in which that quarter's call is held."""
    n, fy = config.parse_quarter(q)
    end_month, end_year = {1: (6, 2000 + fy - 1), 2: (9, 2000 + fy - 1), 3: (12, 2000 + fy - 1), 4: (3, 2000 + fy)}[n]
    first = dt.date(end_year + (end_month == 12), end_month % 12 + 1, 1)
    m = first.month + 2
    last = dt.date(first.year + (m > 12), (m - 1) % 12 + 1, 1)
    return first, last


class Session:
    def __init__(self):
        import requests
        self.s = requests.Session()
        self.s.headers.update(HEADERS)

    def get(self, url, **kw):
        time.sleep(PAUSE)
        r = self.s.get(url, timeout=kw.pop("timeout", 30), **kw)
        if r.status_code == 429:
            time.sleep(15)
            r = self.s.get(url, timeout=30, **kw)
        return r

    def company_page(self, cycle, ticker, refresh=False):
        """The company's screener.in page, fetched ONCE per cycle and frozen to stocks/<T>/screener/page.html (+ page.json).
        Consolidated first; standalone when the consolidated page has no quarterly numbers. Returns (html, meta) or (None, meta)."""
        d = config.cycle_dir(cycle) / "stocks" / ticker / "screener"
        meta_p, html_p = d / "page.json", d / "page.html"
        if meta_p.exists() and html_p.exists() and not refresh:
            return html_p.read_text(encoding="utf-8"), json.loads(meta_p.read_text(encoding="utf-8"))
        sym = urllib.parse.quote(ticker, safe="")
        got, meta, best = None, {"error": "no page"}, -1
        for basis, path in (("consolidated", f"/company/{sym}/consolidated/"), ("standalone", f"/company/{sym}/")):
            r = self.get(BASE + path)
            if r.status_code == 404:
                continue
            r.raise_for_status()
            run_len = continuous_tail(quarterly_from_html(r.text))
            if run_len > best:     # consolidated wins ties; standalone only when it has a longer unbroken recent run
                got, best = r.text, run_len
                meta = {"url": BASE + path, "basis": basis, "fetched_on": config.today(), "continuous_quarters": run_len}
            if run_len >= 8:
                break
        if got is None:
            return None, meta
        d.mkdir(parents=True, exist_ok=True)
        html_p.write_text(got, encoding="utf-8")
        meta_p.write_text(json.dumps(meta, indent=1), encoding="utf-8")
        return got, meta

    def concalls(self, cycle, ticker, refresh=False):
        """(page_url, [{period, period_dt, transcript, ppt, rec, ai_summary}]) newest first; (None, reason) if none."""
        html, meta = self.company_page(cycle, ticker, refresh)
        if html is None:
            return None, meta["error"]
        out = concalls_from_html(html)
        return (meta["url"], out) if out else (None, "no concalls listed")

    def pdf(self, url, dest):
        r = self.get(url, headers={**HEADERS, "Referer": "https://www.bseindia.com/"}, timeout=90)
        r.raise_for_status()
        if not r.content.startswith(b"%PDF"):
            raise ValueError(f"not a PDF ({r.headers.get('content-type')}, {len(r.content)} bytes)")
        dest.write_bytes(r.content)
        return len(r.content)


def concalls_from_html(html):
    from bs4 import BeautifulSoup
    box = BeautifulSoup(html, "lxml").find("div", class_="concalls")
    ul = box.find("ul", class_="list-links") if box else None
    out = []
    for li in (ul.find_all("li", recursive=False) if ul else []):
        per = li.find("div", class_="ink-600")
        if not per:
            continue
        e = {"period": per.get_text(strip=True)}
        try:
            e["period_dt"] = dt.datetime.strptime(e["period"], "%b %Y").date()
        except ValueError:
            continue
        for el in li.find_all(["a", "button"]):
            lab = el.get_text(strip=True).lower()
            href = el.get("href") or el.get("data-url") or ""
            key = {"transcript": "transcript", "ppt": "ppt", "rec": "rec", "ai summary": "ai_summary"}.get(lab)
            if key and href:
                e[key] = href if href.startswith("http") else BASE + href
        out.append(e)
    return out


def _num(s):
    s = (s or "").replace(",", "").replace("%", "").replace("+", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def quarterly_from_html(html):
    """Quarterly Results table -> [{period, period_end, <row label>: value, ...}] oldest first. Values in Rs crore
    (percent rows in %); row labels as screener prints them, without the '+' expander."""
    from bs4 import BeautifulSoup
    sec = BeautifulSoup(html, "lxml").find("section", id="quarters")
    tb = sec.find("table") if sec else None
    if tb is None or tb.find("thead") is None:
        return []
    hdr = [th.get_text(strip=True) for th in tb.find("thead").find_all("th")][1:]
    rows = {}
    for tr in tb.find("tbody").find_all("tr"):
        cells = [td.get_text(strip=True) for td in tr.find_all("td")]
        if not cells or cells[0].lower().startswith("raw pdf"):
            continue
        rows[cells[0].rstrip("+").strip()] = cells[1:]
    out = []
    for i, per in enumerate(hdr):
        try:
            end = dt.datetime.strptime(per, "%b %Y").date()
        except ValueError:
            continue
        rec = {"period": per, "period_end": end.isoformat()}
        for lab, vals in rows.items():
            rec[lab] = _num(vals[i]) if i < len(vals) else None
        out.append(rec)
    return out if any(v is not None for r in out for k, v in r.items() if k not in ("period", "period_end")) else []


def continuous_tail(q):
    """How many consecutive quarters end at the latest one (screener's consolidated page can mix 2019 with 2026)."""
    if not q:
        return 0
    ends = [dt.date.fromisoformat(r["period_end"]) for r in q]
    n = 1
    for a, b in zip(ends[::-1][1:], ends[::-1]):
        if (b.year - a.year) * 12 + b.month - a.month != 3:
            break
        n += 1
    return n


def pdf_text(path):
    """Text of a PDF via PyMuPDF; returns (pages, chars). Scanned PDFs give ~0 chars and are flagged."""
    import fitz
    with fitz.open(path) as doc:
        txt = "\n".join(f"--- page {i + 1} ---\n{p.get_text()}" for i, p in enumerate(doc))
        pages = doc.page_count
    path.with_suffix(".txt").write_text(txt, encoding="utf-8")
    return pages, len(txt.strip()) - 14 * pages


def quarter_check(txt, q):
    """Does the transcript name the results quarter? 'ok: <top hits>' or 'CHECK: ...' (e.g. an analyst meet, not a results call)."""
    import re
    from collections import Counter
    n, fy = config.parse_quarter(q)
    end_m = {1: "June", 2: "September", 3: "December", 4: "March"}[n]
    end_y = 2000 + fy - (n < 4)
    word = {1: "first", 2: "second", 3: "third", 4: "fourth"}[n]
    pat = re.compile(rf"(Q{n}\s*(of\s*)?FY\s*'?(20)?{fy}|{word} quarter|{end_m}\s*(30|31)?(st|th)?,?\s*{end_y}|"
                     rf"(30|31)(st|th)?\s*{end_m},?\s*{end_y}" + (rf"|H1\s*FY\s*'?(20)?{fy}" if n == 2 else "") + ")", re.I)
    hits = Counter(re.sub(r"\s+", " ", m.group(0)).strip() for m in pat.finditer(txt[:30000]))
    head = re.sub(r"\s+", " ", txt[:3000]).lower()
    kind = "analyst/investor meet, not a results call; " if ("analysts' meet" in head or "analysts meet" in head
                                                              or "investors meet" in head) else ""
    if sum(hits.values()) >= 2 and not kind:
        return "ok: " + ", ".join(f"{k} x{v}" for k, v in hits.most_common(2))
    return f"CHECK: {kind}{sum(hits.values())} mention(s) of {q}"


def recheck(cycle):
    """Re-run quarter_check on the PDFs already downloaded and rewrite screener_fill.csv (no network)."""
    q = config.load_inputs(cycle)["results_quarter"]
    p = config.cycle_dir(cycle) / "stage2" / "screener_fill.csv"
    rows = list(csv.DictReader(open(p, encoding="utf-8")))
    for r in rows:
        fs = sorted((config.cycle_dir(cycle) / "stocks" / r["ticker"] / "screener" / q).glob("transcript_*.txt"))
        r["quarter_check"] = quarter_check(fs[-1].read_text(encoding="utf-8"), q) if fs else ""
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return rows


def gap_tickers(cycle):
    """{ticker: {portfolios, concall_flag, ppt_flag}} for rows whose S3 concall or PPT is not ok."""
    p = config.cycle_dir(cycle) / "stage0" / "freshness.csv"
    out = {}
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["concall_flag"] != "ok" or r["ppt_flag"] != "ok":
            o = out.setdefault(r["ticker"], {"portfolios": set(), "concall_flag": r["concall_flag"], "ppt_flag": r["ppt_flag"]})
            o["portfolios"].add(r["portfolio"])
    return out


def fill(cycle, extra=(), refresh=False):
    inp = config.load_inputs(cycle)
    q = inp["results_quarter"]
    lo, hi = call_window(q)
    gaps = gap_tickers(cycle)
    for t in extra:
        if t in gaps:
            continue
        # S3 status for names outside the freshness roster: from the stage-2 pull manifest (files frozen per section)
        sec = (json.loads((config.cycle_dir(cycle) / "stocks" / t / "manifest.json").read_text(encoding="utf-8"))
               if (config.cycle_dir(cycle) / "stocks" / t / "manifest.json").exists() else {}).get("sections", {})
        gaps[t] = {"portfolios": {"(requested)"},
                   "concall_flag": "ok" if sec.get(f"concall_{q}") else "MISSING",
                   "ppt_flag": "ok" if sec.get(f"ppt_{q}") else "MISSING"}
        if gaps[t]["concall_flag"] == "ok" and gaps[t]["ppt_flag"] == "ok":
            del gaps[t]
    sess = Session()
    rows = []
    for t in sorted(gaps):
        g = gaps[t]
        row = {"ticker": t, "portfolios": ";".join(sorted(g["portfolios"])), "s3_concall": g["concall_flag"],
               "s3_ppt": g["ppt_flag"], "window": f"{lo:%b %Y}-{hi:%b %Y}", "screener_period": "", "transcript": "",
               "transcript_chars": "", "ppt": "", "fills": "", "page": "", "transcript_url": "", "ppt_url": "",
               "ai_summary_url": "", "pulled_on": config.today(), "note": "", "quarter_check": ""}
        try:
            page, entries = sess.concalls(cycle, t, refresh)
        except Exception as e:                                   # noqa: BLE001 - record and go on
            page, entries = None, f"error {type(e).__name__}: {e}"
        if page is None:
            row.update(transcript=entries, ppt=entries, fills="none")
            rows.append(row)
            print(f"{t}: {entries}")
            continue
        row["page"] = page
        inwin = [e for e in entries if lo <= e["period_dt"] <= hi]
        if not inwin:
            latest = entries[0]["period"] if entries else "none"
            row.update(transcript="not on screener", ppt="not on screener", fills="none",
                       note=f"no call listed in the window; latest listed: {latest}")
            rows.append(row)
            print(f"{t}: nothing in {row['window']} (latest {latest})")
            continue
        e = max(inwin, key=lambda x: x["period_dt"])
        row["screener_period"] = e["period"]
        row["ai_summary_url"] = e.get("ai_summary", "")
        dest = config.cycle_dir(cycle) / "stocks" / t / "screener" / q
        dest.mkdir(parents=True, exist_ok=True)
        tag = e["period"].replace(" ", "_")
        filled = []
        for kind in ("transcript", "ppt"):
            url = e.get(kind)
            row[f"{kind}_url"] = url or ""
            if (g["concall_flag"] if kind == "transcript" else g["ppt_flag"]) == "ok":
                row[kind] = "S3 ok, not fetched"            # S3 is primary: never fetch what S3 already has
                continue
            if not url:
                row[kind] = "not posted"
                continue
            f = dest / f"{kind}_{tag}.pdf"
            try:
                if refresh or not f.exists():
                    sess.pdf(url, f)
                pages, chars = pdf_text(f)
                row[kind] = f"downloaded ({pages} p)" + (" SCANNED, no text" if chars < 500 else "")
                if kind == "transcript":
                    row["transcript_chars"] = chars
                    row["quarter_check"] = quarter_check(f.with_suffix(".txt").read_text(encoding="utf-8"), q)
                needed = (g["concall_flag"] if kind == "transcript" else g["ppt_flag"]) != "ok"
                if needed and chars >= 500:
                    filled.append("concall" if kind == "transcript" else "ppt")
            except Exception as ex:                              # noqa: BLE001
                row[kind] = f"error {type(ex).__name__}: {str(ex)[:80]}"
        row["fills"] = "+".join(filled) or "none"
        (dest / "manifest.json").write_text(json.dumps(
            {"ticker": t, "results_quarter": q, "screener_page": page, "entry": {k: (str(v) if k == "period_dt" else v) for k, v in e.items()},
             "pulled_on": row["pulled_on"], "why": f"S3 concall {g['concall_flag']}, S3 ppt {g['ppt_flag']}",
             "rule": "screener.in fill; S3 is primary; never used when S3 has the quarter"}, indent=2), encoding="utf-8")
        rows.append(row)
        print(f"{t}: {e['period']} transcript {row['transcript']}; ppt {row['ppt']}")
    out = config.cycle_dir(cycle) / "stage2" / "screener_fill.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    notes_p = out.parent / "screener_notes.yaml"      # hand-checked notes, kept across re-runs
    notes = (config.load_yaml(notes_p) or {}) if notes_p.exists() else {}
    for r in rows:
        if r["ticker"] in notes:
            r["note"] = notes[r["ticker"]]
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summ = {"tickers": len(rows), "concall_filled": sum("concall" in r["fills"] for r in rows),
            "ppt_filled": sum("ppt" in r["fills"] for r in rows), "window": f"{lo}..{hi}"}
    config.record_stage(cycle, "screener_fill", **summ)
    return rows, summ
