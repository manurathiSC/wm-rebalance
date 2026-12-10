"""Freeze Q2 PPT JSONs (PPT_*, Metadata_*) from S3 aiPPT_output for a ticker list into data/ppt/ and index them."""
import argparse, csv, json, boto3
from pathlib import Path
ap=argparse.ArgumentParser(); ap.add_argument('--tickers',required=True); ap.add_argument('--period',default='Q2FY27')
ap.add_argument('--out',required=True); ap.add_argument('--profile',default='682914319924_WmReadOnlyPermissionSet'); a=ap.parse_args()
s3=boto3.Session(profile_name=a.profile).client('s3'); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
rows=[]
for t in a.tickers.split(','):
    pre=f'aiPPT_output/{t}/{a.period}/'
    objs=s3.list_objects_v2(Bucket='wm-sagemaker-data',Prefix=pre).get('Contents',[])
    row=dict(ticker=t,files=len(objs))
    for o in objs:
        name=o['Key'].split('/')[-1]
        if name.startswith('cost_'): continue
        body=s3.get_object(Bucket='wm-sagemaker-data',Key=o['Key'])['Body'].read(); (out/name).write_bytes(body)
        if name.startswith('Metadata_'):
            m=json.loads(body); row.update({k:(str(m.get(k))[:120]) for k in ('doc_id','source_url','period','pages','page_count','title','doc_type','company') if k in m}); row['meta_keys']=','.join(list(m)[:14])
        if name.startswith('PPT_'):
            d=json.loads(body); sl=d.get('slides') if isinstance(d,dict) else d
            row['slides']=len(sl) if sl else ''
    rows.append(row); print(row)
keys=sorted({k for r in rows for k in r}); w=csv.DictWriter(open(out/'ppt_index.csv','w',newline='',encoding='utf-8'),fieldnames=keys); w.writeheader(); w.writerows(rows)
