"""MA2 Product Filter 1.1. Offline scoring and MA2 handoff. Python 3.10+."""
import json, sys, csv, math, re, argparse
from pathlib import Path
from datetime import datetime, timezone, timedelta
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parent
VN=timezone(timedelta(hours=7))
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def save(p,data):
    tmp=p.with_suffix('.part')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf8')
    tmp.replace(p)
CFG=read(ROOT/'config.json')
def timeof(x):
    t=datetime.fromisoformat(x.replace('Z','+00:00'))
    if t.tzinfo is None: raise ValueError('Thiếu múi giờ')
    return t.astimezone(VN)
def num(x):
    return type(x) in (float,int) and math.isfinite(x) and x>=0
def rate(x):return num(x) and x<=100
def band(x,rules,last=0):
    return next((v for low,v in rules if x>=low),last)
def change(a,b):
    return 100*(a-b)/b if num(a) and num(b) and b>0 else None
def url(x):
    if not isinstance(x,str):return False
    u=urlparse(x)
    return u.scheme=='https' and bool(u.hostname) and not u.username and not u.password
def proof(x):
    return isinstance(x,str) and (url(x) or (x.startswith('drive:') and len(x)>10))
def fresh(t,now,mins):
    try:return bool(t) and 0<=(now-timeof(t)).total_seconds()<=mins*60
    except (ValueError,AttributeError,TypeError):return False
def reliable(p,k,now,days=1):
    e=p.get('evidence',{}).get(k,{})
    return isinstance(e,dict) and proof(e.get('ref')) and bool(str(e.get('note') or '').strip()) and fresh(e.get('at'),now,days*1440)
def archive(p):
    return list(dict.fromkeys([p['url']]+[v['ref'] for v in p['evidence'].values() if url(v.get('ref'))]))
def repeat(p,now):
    h=p.get('history')
    if not isinstance(h,dict) or h.get('checked') is not True:return 'VERIFY_HISTORY'
    if h.get('pending_upload') is not False:return 'WAIT_POST'
    if p.get('angle','').strip().casefold() in {x.strip().casefold() for x in h.get('angles',[])}:return 'REPEAT_ANGLE'
    times=sorted(timeof(t) for t in h['posted'])
    if not times:return ''
    if times[-1]>now:return 'FUTURE_POST'
    ages=[(now-t).total_seconds()/3600 for t in times]
    days={(now.date()-t.date()).days for t in times}
    if 0 in days:return 'ALREADY_TODAY'
    if sum(a<168 for a in ages)>=5:return 'FIVE_WEEK'
    if not all(num(h.get(k)) for k in ['orders','views','clicks']):return 'WAIT_METRICS'
    if h['orders']==0:
        if sum(a<72 for a in ages)>=2 or {1,2}<=days:return 'WAIT_72H'
        if h.get('zero_review_at'):
            checked=timeof(h['zero_review_at'])
            if checked>now:return 'VERIFY_REVIEW_DATE'
            if (now-checked)<timedelta(days=7):return 'COOLDOWN_7D'
        if ages[-1]>=72 and (h['views']>=3000 or h['clicks']>=100):
            if not h.get('zero_review_at') or timeof(h['zero_review_at'])<times[-1]:return 'START_COOLDOWN_7D'
        if len(times)>=2 and ages[-1]<72:return 'WAIT_72H'
        if len(times)>=3 and ages[-1]<168:return 'WAIT_MORE_DATA'
    else:
        limit=4 if h.get('strong_settled') is True else 3
        if set(range(1,limit+1))<=days:return 'STREAK'
    return ''
def gates(p,now,cap):
    errors=[]
    for k in ('id','shop','sku','family','name','angle','hook','motion','claim','audience','objection','risk','asset_ref'):
        if not isinstance(p.get(k),str) or not p[k].strip():errors.append('MISSING_'+k)
    if not url(p.get('url')):errors.append('BAD_LINK')
    if not proof(p.get('asset_ref')):errors.append('WAIT_ASSET')
    for k in ('policy_ok','sku_match','authentic','in_stock','attachable','motion_safe','new_content','denylist_clear'):
        if p.get(k) is not True:errors.append('CHECK_'+k)
    for k,days in [('listing',1),('policy',7),('creative',7),('history',1)]:
        if not reliable(p,k,now,days):errors.append('VERIFY_'+k)
    if not reliable(p,'live',now,CFG['ttl_minutes']/1440):errors.append('REFRESH_LIVE')
    if not num(p.get('shop_rating')) or not CFG['shop_rating']<=p['shop_rating']<=5:errors.append('SHOP')
    if not num(p.get('rating')) or not CFG['rating']<=p['rating']<=5:errors.append('RATING')
    price=p.get('price');pct=p.get('standard_pct')
    if not num(price) or not price or not rate(pct):return errors+['VERIFY_PRICE_RATE'],0,'UNKNOWN',0
    if num(p.get('min_price')) and (p['min_price']==0 or price>2*p['min_price']):
        if not reliable(p,'sku_recheck',now,CFG['ttl_minutes']/1440):errors.append('VERIFY_BAIT')
    commission=math.floor(price*pct/100+1e-8)
    if p.get('standard_vnd') is not None:
        if not num(p['standard_vnd']):errors.append('BAD_COMMISSION')
        else:commission=min(commission,p['standard_vnd'])
    if pct<CFG['standard_pct'] or commission<CFG['standard_vnd']:errors.append('COMMISSION_A')
    if p.get('ads_pct') is not None and not rate(p['ads_pct']):errors.append('ADS_RATE')
    why=repeat(p,now)
    if why:errors.append(why)
    flags=[('tiktok_ad',30),('creator_wave',20),('brand',15),('sales_surge',15),('meta',10),('affiliate',10)]
    ads=sum(w for k,w in flags if p.get(k) is True and reliable(p,k,now,7))
    state=p.get('gmv','UNKNOWN')
    if state=='INACTIVE':errors.append('INACTIVE')
    elif state in ('CONFIRMED','LAST_CONFIRMED','UNKNOWN'):
        if state=='CONFIRMED' and reliable(p,'gmv',now,CFG['ttl_minutes']/1440):
            state='GMV_CONFIRMED'
        else:
            state='UNKNOWN'
            if cap.get('mode')=='UNAVAILABLE' and cap.get('reason') and fresh(cap.get('tested_at'),now,1440) and isinstance(cap.get('samples'),list) and len(set(str(x) for x in cap['samples'] if x))>=5 and cap.get('no_direct_access') is True and ads>=CFG['ads_min'] and len({p['evidence'][k]['ref'] for k,_ in flags if p.get(k) is True and reliable(p,k,now,7)})>=2:
                state='ADS_SIGNAL_HIGH_UNVERIFIED'
            else:errors.append('VERIFY_GMV')
    else:errors.append('INVALID_GMV')
    return errors,commission,state,ads

def score(p,now,c):
    parts={}
    def add(k,w,x):
        parts[k]={'max':w,'points':x}
    def val(k,source):
        return p.get(k) if reliable(p,source,now) and num(p.get(k)) else None
    n=val('orders7','sales');old=val('prev7','sales')
    g=change(n,old)
    a=band(g,[(150,12),(100,10),(50,8),(20,6),(0,4),(-20,2)]) if g is not None else None
    add('A1',12,min(a,6) if a is not None and old<30 else a)
    add('A2',8,band(n,[(3000,8),(1000,7),(500,6),(200,4),(50,2)]) if n is not None else None)
    age=p.get('age_days')
    add('B1',5,band(age,[(181,1),(91,2),(61,3),(31,4)],5) if num(age) and reliable(p,'launch',now,90) else None)
    for k,w,d in [('brand',3,30),('tvc',2,14),('meta',2,7),('tiktok_ad',2,7),('affiliate',1,7)]:
        add('B2_'+k,w,w*int(p[k]) if type(p.get(k)) is bool and reliable(p,k,now,d) else None)
    h=p['history']
    v=h.get('cohort_views');paid=h.get('settled_vnd');pending=h.get('pending_vnd')
    ad_c=math.floor(p['price']*p['ads_pct']/100) if rate(p.get('ads_pct')) else None
    q=h.get('ads_fraction')
    eff=c if ad_c is None else ((1-q)*c+q*ad_c if num(q) and q<=1 else min(c,ad_c))
    def scenario(z):return [round(1000*t*r*z*(1-ref),2) for t,r,ref in CFG['epm_scenarios']]
    projections={'standard':scenario(c),'ads':scenario(ad_c) if ad_c is not None else None,'used':scenario(eff)}
    kind='ASSUMED';epm=projections['used'][1];cap=8
    if num(v) and v>=3000 and num(h.get('cohort_orders')) and h['cohort_orders']>=5 and reliable(p,'cohort',now):
        if num(paid) and h.get('fully_settled') is True:
            kind,epm,cap='SETTLED',1000*paid/v,15
        elif num(pending):
            kind,epm,cap='PENDING',1000*pending/v,12
    if kind=='ASSUMED' and reliable(p,'peers',now,7):
        ratios=p.get('peer_rates',[])
        if len(ratios)==3 and all(num(x) and x<=1 for x in ratios):
            t,r,ref=ratios
            kind,epm,cap='PEERS',1000*t*r*eff*(1-ref),10
    add('C',15,min(cap,band(epm,[(30000,15),(20000,13),(15000,11),(10000,9),(7000,7),(4000,5),(2000,3)],1)))
    creators=val('creators7','creators') if p.get('complete_creators') is True else None
    gc=change(creators,val('prev_creators7','creators'))
    add('D1',10,band(n/creators,[(100,10),(50,8),(25,6),(10,4),(5,2)]) if creators and n is not None else None)
    add('D2',5,band(g-gc,[(100,5),(50,4),(20,3),(0,2),(-30,1)]) if g is not None and gc is not None and creators else None)
    for k,w in zip(['problem','contact','mechanism','hooks3','packshot','distinct'],[2,2,2,2,1,1]):
        x=p.get('animation',{}).get(k)
        add('E_'+k,w,w*int(x) if type(x) is bool else None)
    t=val('trend7','trends');base=val('prev_trend7','trends')
    tg=change(t,base)
    add('F',10,band(tg,[(100,10),(50,8),(25,6),(10,5),(0,3),(-20,1)]) if tg is not None and 5<=base<=100 and t<=100 else None)
    m=val('comments','comments');buy=val('intent','comments')
    count=val('videos','comments') or 0
    lim=10 if count>=3 and m and m>=50 else 8 if m and m>=30 else 5
    add('G',10,min(lim,band(100*buy/m,[(25,10),(15,8),(10,6),(5,4),(2,2)])) if m and m>=10 and buy is not None and buy<=m and count else None)
    add('H',5,band(p['shop_rating'],[(4.9,3),(4.8,2)],1)+band(p['rating'],[(4.8,2),(4.6,1)]))
    known=[i for i in parts.values() if i['points'] is not None]
    w=sum(i['max'] for i in known);a=sum(i['points'] for i in known)
    final=100*a/w*(.7+.003*w) if w else 0
    label='WATCH'
    if final>=70 and w>=65:label='TEST'
    if final>=80 and w>=75 and kind!='ASSUMED':label='WIN'
    if final>=90 and w>=90 and kind=='SETTLED':label='SUPER_WIN'
    return dict(score=round(final,3),coverage=w,points=a,upper=a+100-w,parts=parts,level=label,epm_kind=kind,epm=round(epm,2),scenarios=projections)

def run(d,now):
    cap=d['capabilities']
    people=d['products']
    if not isinstance(people,list) or not re.fullmatch('[a-zA-Z0-9_-]{1,64}',d['run']):raise ValueError('Invalid run')
    rows=[];pool=[];seen=set()
    if any(p.get('gmv') in ('CONFIRMED','LAST_CONFIRMED') and reliable(p,'gmv',now,CFG['ttl_minutes']/1440) for p in people):
        cap={**cap,'mode':'DIRECT'}
    for p in people:
        key=(p.get('shop'),p.get('id'),p.get('sku'))
        if not d.get('demo') and ('example.org' in str(p) or d['run'].startswith('DEMO')):raise ValueError('Sample cannot become live')
        if key in seen:raise ValueError('Duplicate listing/SKU. Merge observations first.')
        seen.add(key)
        row={k:p.get(k) for k in ('name','id','shop','sku','family','price','standard_pct','angle','url')}
        rows.append(row)
        try:
            errors,c,gmv,ads=gates(p,now,cap)
            row.update(errors=errors,commission=c,gmv=gmv,ads_score=ads,status='HOLD')
            if errors:continue
            row.update(score(p,now,c))
            if row['level']=='WATCH':row['status']='WATCH';continue
            if gmv!='GMV_CONFIRMED' and row['level']=='SUPER_WIN':row['level']='WIN'
            row['status']='ELIGIBLE'
            pool.append((row,p))
        except (ValueError,KeyError,TypeError,AttributeError,OverflowError) as ex:
            row.update(status='HOLD',errors=['BAD_INPUT '+str(ex)])
    pool.sort(key=lambda z:(z[0]['gmv']!='GMV_CONFIRMED',z[0]['level']=='TEST',-z[0]['score'],-z[0]['coverage'],-z[0]['epm'],z[0]['id']))
    picks=[];spares=[];families=set();tests=0
    for r,p in pool:
        family=p['family'].strip().casefold()
        if family in families:r['status']='DUPLICATE_FAMILY';continue
        is_test=r['level']=='TEST'
        if is_test and tests>=1 and not (r['gmv']=='ADS_SIGNAL_HIGH_UNVERIFIED' and r['score']>=80 and r['coverage']>=75 and r['epm_kind']=='ASSUMED'):r['status']='WATCH_TEST_LIMIT';continue
        if len(picks)<4:
            picks.append((r,p));tests+=int(is_test);r['status']='SELECTED'
        elif len(spares)<2:
            spares.append(p['id']);r['status']='RESERVE'
        else:continue
        families.add(family)
    return rows,picks,spares

def export(d,out,now):
    rows,picks,spares=run(d,now)
    slots=d.get('slots',[])
    if not all(isinstance(s,str) and re.fullmatch(r'(?:[01]?\d|2[0-3])h(?:[0-5]\d)?',s) for s in slots):raise ValueError('Invalid slots')
    if len({int(s.split('h')[0])*60+int(s.split('h')[1] or 0) for s in slots})!=len(slots):raise ValueError('Duplicate slots')
    if len(slots)<len(picks):slots=slots+['']*(len(picks)-len(slots))
    template=read(ROOT/'templates/ca.json')
    case={**template,'caseId':d['run'],'requestId':d['run'],'channel':d.get('channel',''),'openedDate':now.date().isoformat(),'updated':now.isoformat(),'count':len(picks),'jobs':[]}
    briefs=[]
    for i,((r,p),slot) in enumerate(zip(picks,slots),1):
        name=re.sub(r'[\\/:*?"<>|\x00-\x1f]','-',p['name']).strip(' .')
        job={**template['jobs'][0],'id':f"{d['run']}-{i:02}",'product':p['name'],'slot':slot,'sku':p['sku'],'filename':name+'-'+slot if slot else '','sourceURLs':archive(p),'facts':[p['claim']],'angle':p['angle']}
        case['jobs'].append(job)
        briefs.append(dict(job=job['id'],snapshot=p,decision=r,ad_disclosure='GMV Max chưa xác minh' if r['gmv']!='GMV_CONFIRMED' else 'Xác minh tại '+p['evidence']['gmv']['at']))
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    save(out/'audit.json',dict(as_of=now.isoformat(),run=d['run'],capabilities=d['capabilities'],rows=rows,spares=spares,shortfall=4-len(picks)))
    save(out/'briefs.json',briefs)
    if d.get('demo'):case['schema']='DEMO_ONLY';case['scope']='NO_HANDOFF'
    save(out/'ma2-draft.json',case)
    with (out/'ranking.csv').open('w',encoding='utf-8-sig',newline='') as f:
        cols='status name id shop sku price standard_pct commission gmv ads_score level score coverage epm_kind epm errors'.split()
        w=csv.writer(f);w.writerow(cols)
        for r in sorted(rows,key=lambda x:(x.get('status')!='SELECTED',-x.get('score',0))):
            vals=[str(r.get(k,'')) for k in cols]
            w.writerow(["'"+v if v.lstrip().startswith(('=','-','+','@')) or k in ('id','shop','sku') else v for k,v in zip(cols,vals)])
    summary=[f"# {d['run']} · {now.isoformat()}",f"Đã chọn {len(picks)}/4. Dự phòng {len(spares)}."]
    for b in briefs:
        r=b['decision']
        summary.append(f"- {b['job']} · {r['name']} · {r['score']} điểm · {r['coverage']}% dữ liệu · {b['ad_disclosure']} · {r['angle']}")
    summary+=['','## Cần xử lý']+[str(r['id'])+' '+r['status']+' '+', '.join(r['errors']) for r in rows if r['status'] not in ('SELECTED','RESERVE')]
    if d.get('demo'):summary.insert(0,'DEMO ONLY · Không gửi MA2')
    if not picks or not all(slots[:len(picks)]) or not case['channel']:summary.append('HOLD — Không gửi dựng nếu thiếu sản phẩm, kênh hoặc giờ.')
    (out/'report.md').write_text('\n\n'.join(summary),encoding='utf8')
    return len(picks)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('input');ap.add_argument('output')
    ap.add_argument('--demo',action='store_true')
    a=ap.parse_args();d=read(a.input)
    if bool(d.get('demo'))!=a.demo:ap.error('Dữ liệu mẫu phải dùng --demo. Không chuyển ca mẫu sang MA2.')
    moment=timeof(d['as_of']) if a.demo else datetime.now(VN)
    print('SELECTED',export(d,a.output,moment))
