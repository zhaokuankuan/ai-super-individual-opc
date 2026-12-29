"""python daily.py 091.csv 日报.csv"""
import csv,sys,re
from decimal import Decimal
from collections import defaultdict
totals=defaultdict(list)
errors=[]
with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
    rows=csv.DictReader(f)
    if not {'门店','金额'} <= set(rows.fieldnames or []):
        raise SystemExit('须含门店、金额两列')
    for r in rows:
        name=(r['门店'] or '').strip()
        value=(r['金额'] or '').strip()
        if not name or not re.fullmatch(r'-?\d+(?:\.\d{1,2})?',value):
            errors.append([f'第 {rows.line_num} 行待核','',''])
            continue
        if name.startswith(('=','+','-','@')):name="'"+name
        totals[name].append(Decimal(value))
with open(sys.argv[2],'x',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['门店','笔数','收入'])
    for k,v in totals.items():w.writerow([k,len(v),sum(v)])
    w.writerow(['合计',sum(map(len,totals.values())),sum(sum(v) for v in totals.values())])
    w.writerows(errors)
