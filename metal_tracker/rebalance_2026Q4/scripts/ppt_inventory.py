"""Inventory investor-presentation (PPT) JSON coverage in S3 aiPPT_output for a ticker list.
Usage: python ppt_inventory.py --universe data/candidate_universe_...csv --out data/ppt_inventory_<date>.csv
"""
import argparse, csv, datetime as dt, boto3
ap=argparse.ArgumentParser(); ap.add_argument('--universe',required=True); ap.add_argument('--out',required=True)
ap.add_argument('--profile',default='682914319924_WmReadOnlyPermissionSet'); ap.add_argument('--period',default='Q2FY27')
a=ap.parse_args()
s3=boto3.Session(profile_name=a.profile).client('s3'); pg=s3.get_paginator('list_objects_v2')
rows=[]
for r in csv.DictReader(open(a.universe,encoding='utf-8')):
    t=r['ticker']; per={}
    for p in pg.paginate(Bucket='wm-sagemaker-data',Prefix=f'aiPPT_output/{t}/'):
        for o in p.get('Contents',[]):
            parts=o['Key'].split('/')
            if len(parts)>=4: per.setdefault(parts[2],[]).append((parts[3],o['LastModified']))
    up=min((lm for _,lm in per.get(a.period,[])),default=None)
    rows.append(dict(ticker=t,periods=';'.join(sorted(per)),has_target='yes' if a.period in per else 'NO',uploaded=up.date() if up else '',files=';'.join(sorted(f for f,_ in per.get(a.period,[])))))
    print(t,'|',rows[-1]['periods'],'|',rows[-1]['has_target'],'|',rows[-1]['uploaded'])
w=csv.DictWriter(open(a.out,'w',newline='',encoding='utf-8'),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
