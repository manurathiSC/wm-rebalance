"""Extract the sub-matrix for our tickers from the 97MB July master overlap matrix (13-Jul-2026)."""
import warnings
warnings.filterwarnings("ignore")
from openpyxl import load_workbook
import csv

T = set("QCLN TAN FAN HYDR LIT PHO EVX ICLN GRID MOO CGW REMX KROP CIBR BUG WQTM QTUM WCBR HACK IHAK URNM URNJ NUKZ NLR URA SMRF".split())
OUT = r"C:\Users\manur\AppData\Local\Temp\claude\96e305dbddd900eb\47df624b-95e4-4aa5-b8d7-25cb0028bddd\scratchpad\july_sub.csv"
wb = load_workbook(r"C:\Users\manur\Repos\wm-research\US_ETF\Baskets\US_etfs_overlap_matrix_13072026_master.xlsx", read_only=True)
print("sheets:", wb.sheetnames)
ws = wb[wb.sheetnames[0]]
rows = ws.iter_rows(values_only=True)
hdr = None
for i, r in enumerate(rows):
    if hdr is None:
        if r and sum(1 for v in r if v in T) >= 3:
            hdr = list(r)
            idx = [j for j, v in enumerate(hdr) if v in T]
            print("header row", i, "found", len(idx))
            out = open(OUT, "w", newline="")
            w = csv.writer(out)
            w.writerow(["ticker"] + [hdr[j] for j in idx])
        continue
    lab = next((v for v in r[:3] if v in T), None)
    if lab:
        w.writerow([lab] + [r[j] for j in idx])
out.close()
print("done")
