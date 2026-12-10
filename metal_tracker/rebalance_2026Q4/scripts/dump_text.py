"""Freeze the quarter's concall and broker-report text per ticker from the cockpit DB into data/text/<TICKER>.md.

These files are the frozen evidence the KPI extraction cites (source keys: concall ann_id, broker doc_id + page).
Usage: python dump_text.py [--tickers DLF,SOBHA] [--fy-year 2027] [--fy-quarter 2] [--since 2026-09-20]
"""
import argparse
from pathlib import Path

from freshness_check import connect

DEV = "PHOENIXLTD,SOBHA,GODREJPROP,DLF,BRIGADE,PRESTIGE"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tickers", default=DEV)
    ap.add_argument("--fy-year", type=int, default=2027)
    ap.add_argument("--fy-quarter", type=int, default=2)
    ap.add_argument("--since", default="2026-09-20", help="broker reports dated on/after this")
    ap.add_argument("--news-since", default="2026-09-16", help="news on/after this (last rebalance date)")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "data" / "text"))
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cur = connect().cursor()
    for t in a.tickers.split(","):
        parts = [f"# {t}: Q{a.fy_quarter} FY{a.fy_year % 100} evidence pack (cockpit DB, frozen)\n"]
        cur.execute("""select ann_id, fy_period, broadcast_time, description, summary, possum, negsum, concall_raw
                       from concall_data where ticker=%s and fy_year=%s and fy_quarter=%s order by broadcast_time""",
                    (t, a.fy_year, a.fy_quarter))
        rows = cur.fetchall()
        if not rows:
            parts.append(f"\n## CONCALL: none in concall_data for Q{a.fy_quarter}FY{a.fy_year}\n")
        for ann, per, bt, desc, summ, pos, neg, raw in rows:
            parts.append(f"\n## CONCALL source=concall_data ann_id={ann} period={per} date={bt:%Y-%m-%d}\n{desc or ''}\n")
            for name, body in (("Summary", summ), ("Positives", pos), ("Negatives", neg), ("Raw", raw)):
                if body:
                    parts.append(f"\n### {name}\n{body}\n")
        cur.execute("""select doc_id, broker_name, recommendation_date, period, rating, target_price, previous_target_price,
                              current_market_price from broker_report_documents
                       where processing_status='completed' and ticker=%s and recommendation_date >= %s
                       order by recommendation_date""", (t, a.since))
        for doc, bn, rd, per, rt, tp, ptp, cmp_ in cur.fetchall():
            parts.append(f"\n## BROKER source=broker_report_documents doc_id={doc} broker={bn} date={rd} period_tag={per} "
                         f"rating={rt} TP={tp} prevTP={ptp} CMP={cmp_}\n")
            cur.execute("""select content_order, page_start, page_end, title, body, numeric_highlights from broker_report_content
                           where doc_id=%s order by content_order""", (doc,))
            for _, ps, pe, title, body, nh in cur.fetchall():
                parts.append(f"\n### [p{ps}-{pe}] {title or ''}\n{body or ''}\n" + (f"Numbers: {nh}\n" if nh else ""))
        cur.execute("""select id, date, theme_name, theme_details, positive, negative from news_themes
                       where ticker=%s and date >= %s order by date""", (t, a.news_since))
        news = cur.fetchall()
        parts.append(f"\n## NEWS source=news_themes since {a.news_since} ({len(news)} items)\n")
        for nid, nd, name, det, pos, neg in news:
            parts.append(f"\n### news id={nid} date={nd} pos={pos} neg={neg}: {name}\n{det or ''}\n")
        f = out / f"{t}.md"
        f.write_text("".join(parts), encoding="utf-8")
        print(f"{t}: {len(rows)} concall(s), {f.stat().st_size:,} bytes -> {f}")


if __name__ == "__main__":
    main()
