"""Parse a Redash MCP result dump (JSON; rows at result.query_result.data.rows) into a CSV."""
import sys, json, csv
src,out=sys.argv[1],sys.argv[2]
raw=open(src,encoding='utf-8').read()
i=raw.find('{'); d=json.loads(raw[i:])
rows=d['result']['query_result']['data']['rows'] if 'result' in d else d['query_result']['data']['rows']
flat=[]
for r in rows:
    f={}
    for k,v in r.items():
        if isinstance(v,dict):
            for k2,v2 in v.items(): f[f'{k}.{k2}']=v2
        else: f[k]=v
    flat.append(f)
cols=list(flat[0]); w=csv.DictWriter(open(out,'w',newline='',encoding='utf-8'),fieldnames=cols); w.writeheader(); w.writerows(flat)
print(len(flat),'rows',cols)
