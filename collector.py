"""Local append-only observations, Trends CSV, clock and private Google Sheets exports."""
import sys, csv, json, sqlite3, argparse, statistics, re
from datetime import datetime,timedelta
from pathlib import Path
from filter import timeof,VN,CFG,num,read,proof

def clock(start,now):
    elapsed=(now-timeof(start)).total_seconds()/60
    if elapsed<0:raise ValueError('Future start')
    total=0
    for i,n in enumerate(CFG['budget'],1):
        total+=n
        if elapsed<total:return dict(stage=i,minutes_left=round(300-elapsed,1),stage_until=total,reserve=i==10)
    return dict(stage='STOP',minutes_left=0)
def trends(path,column):
    with open(path,encoding='utf-8-sig') as f: rows=list(csv.reader(f))
    data={}
    for r in rows:
        if not r or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',r[0]):continue
        if r[0] in data or len(r)<=column or not r[column].isdigit() or int(r[column])>100:raise ValueError('Dữ liệu Trends trùng, thiếu hoặc <1')
        data[r[0]]=int(r[column])
    days=sorted(data)
    if len(days)<14 or (datetime.fromisoformat(days[-1])-datetime.fromisoformat(days[-14])).days!=13:raise ValueError('Cần 14 ngày liên tục, cùng một biểu đồ')
    return dict(end=days[-1],prev_trend7=statistics.mean(data[d] for d in days[-14:-7]),trend7=statistics.mean(data[d] for d in days[-7:]))
def record(db,rows):
    db.execute('CREATE TABLE IF NOT EXISTS obs (shop TEXT,pid TEXT,sku TEXT,at TEXT,units INTEGER,source TEXT,PRIMARY KEY(shop,pid,sku,at))')
    out=[]
    with db:
        for r in rows:
            t=timeof(r['at']);key=(r['shop'],r['id'],r['sku'])
            if not all(key) or not proof(r['ref']) or not re.fullmatch('[0-9]+',r['sold']):raise ValueError('Chuỗi đã bán phải chính xác, không nhập 1,2K hoặc 5k+')
            v=int(r['sold']);stamp=t.isoformat()
            found=db.execute('SELECT units,source FROM obs WHERE shop=? AND pid=? AND sku=? AND at=?',key+(stamp,)).fetchone()
            if found and found!=(v,r['ref']):raise ValueError('Conflicting snapshot')
            db.execute('INSERT OR IGNORE INTO obs VALUES(?,?,?,?,?,?)',key+(stamp,v,r['ref']))
            info=dict(id=key[1],shop=key[0],sku=key[2],at=stamp)
            for days in [1,3,7,14,30]:
                target=(t-timedelta(days=days)).timestamp()
                old=db.execute('SELECT units,at FROM obs WHERE shop=? AND pid=? AND sku=? AND at<? ORDER BY abs(strftime("%s",at)-?) LIMIT 1',key+(stamp,target)).fetchone()
                if old and abs(target-timeof(old[1]).timestamp())<=3600 and old[0]<=v:
                    info['units_delta_'+str(days)]=v-old[0]
            out.append(info)
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['clock','trends','record']);ap.add_argument('value');ap.add_argument('extra',nargs='?')
    a=ap.parse_args()
    if a.action=='clock':out=clock(a.value,datetime.now(VN))
    elif a.action=='trends':out=trends(a.value,int(a.extra or 1))
    else:
        if not a.extra:ap.error('record observations.csv private.sqlite')
        with sqlite3.connect(a.extra) as db,open(a.value,encoding='utf-8-sig') as f:
            out=record(db,csv.DictReader(f))
    print(json.dumps(out,ensure_ascii=False,indent=2))
