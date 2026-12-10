"""Build data/narrative/<TICKER>_narrative_Q2FY27.md from frozen inputs: concall Summary / Positives / Negatives (data/text),
QS dimension rationales and change vs previous (data/qs_s3), broker report text (thesis, catalysts, risks, valuation basis) and news themes (data/text).
Verbatim extracts only (HTML tags stripped); no synthesis. Run: python -I build_narrative_packs.py"""
import glob, json, re
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "data"
OUT = D / "narrative"; OUT.mkdir(exist_ok=True)
TICKERS = "APLAPOLLO SHYAMMETL WELCORP JSL JSWSTEEL HINDALCO NMDC JINDALSTEL SAIL MOIL NATIONALUM TATASTEEL RATNAMANI JINDALSAW VENUSPIPES MAHSEAMLES GPIL KSL".split()
DIMS = {"mgs": "management narrative", "rss": "risks from the call", "bos": "brokers' opinion", "brs": "brokers' risks", "nps": "news positives", "nns": "news negatives"}

def clean(s):
    s = re.sub(r"</?h3>", "\n", s); s = re.sub(r"<br\s*/?>", "\n", s); s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"[ \t]+", " ", s).strip()

def sections(txt):
    parts = re.split(r"\n(?=## )", txt)
    return [p for p in parts if p.startswith("## ")]

for t in TICKERS:
    txt = (D / "text" / f"{t}.md").read_text(encoding="utf-8")
    secs = sections(txt)
    o = [f"# {t}: narrative pack, Q2 FY27 (verbatim extracts; no synthesis)", "",
         "Sources: `data/text/{0}.md` (DB concall summary, positives, negatives; broker report text; news themes) and `data/qs_s3/{0}_score_*.json` (QS rationales). Built {1}.".format(t, "2026-12-08"), ""]
    # concall
    cc = [s for s in secs if s.startswith("## CONCALL")]
    o.append("## 1. Concall: summary, positives, negatives (DB)")
    if cc:
        for s in cc:
            o.append(s.split("\n", 1)[0].replace("## ", "**") + "**")
            for name in ("Summary", "Positives", "Negatives"):
                m = re.search(rf"### {name}\n(.*?)(?=\n### |\Z)", s, re.S)
                o.append(f"\n**{name}**\n" + (clean(m.group(1)) if m else "(none)"))
    else:
        o.append("No Q2 FY27 concall in the DB for this stock (see the transcript PDF in `data/filings/<TICKER>/` if one exists, or none was held).")
    # QS
    files = sorted(glob.glob(str(D / "qs_s3" / f"{t}_score_*.json")))
    o.append("\n## 2. QS evidence by dimension (S3 `rationales`)")
    if files:
        cur = json.loads(open(files[-1], encoding="utf-8").read())
        prev = json.loads(open(files[-2], encoding="utf-8").read()) if len(files) > 1 else None
        o.append(f"as_of {cur.get('as_of')} (target {cur.get('target_period')}); QS {cur.get('qs')}"
                 + (f"; previous {prev.get('qs')} at {prev.get('as_of')}" if prev else "; no previous file")
                 + f"; NA dimensions: {', '.join(cur.get('na_dimensions') or []) or 'none'}; caps: {'; '.join(map(str, cur.get('caps_applied') or [])) or 'none'}")
        for k, label in DIMS.items():
            pv = prev.get(k) if prev else None
            o.append(f"\n**{k.upper()} ({label}): {cur.get(k)}**" + (f" (previous {pv})" if prev else ""))
            for b in (cur.get("rationales") or {}).get(k, []):
                o.append(f"- {b}")
    else:
        o.append("No QS file in S3 for this stock.")
    # brokers
    br = [s for s in secs if s.startswith("## BROKER")]
    o.append("\n## 3. Brokers: thesis, catalysts, risks, valuation basis (frozen broker text)")
    if br:
        for s in br:
            head = s.split("\n", 1)[0].replace("## BROKER source=broker_report_documents ", "")
            body = s.split("\n", 1)[1] if "\n" in s else ""
            body = re.sub(r"### \[p(None|\d+)-?(None|\d+)?\] ?", "- ", body)
            lines = [l for l in body.split("\n") if l.strip() and not l.startswith("Numbers:")]
            text = "\n".join(lines)
            o.append(f"\n**{head}**\n" + text[:7000] + (" ...[truncated; full text in data/text]" if len(text) > 7000 else ""))
    else:
        o.append("No broker report in the DB for this stock since 16-Sep.")
    # news
    nw = [s for s in secs if s.startswith("## NEWS")]
    o.append("\n## 4. News themes since 16-Sep (DB)")
    o.append(clean(nw[0].split("\n", 1)[1])[:6000] if nw else "(none)")
    (OUT / f"{t}_narrative_Q2FY27.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print(t, round(len("\n".join(o)) / 1000), "KB; concall sections", len(cc), "; brokers", len(br), "; QS files", len(files))
