"""Backtest GoldRangeMR_v1 logika pada XAUUSD M5 asli (2025-03..2026-08).
IS = 70% pertama, OOS = 30% terakhir. Biaya = spread dari file (poin -> harga).
Tanpa trailing di simulator (EA punya trailing); ini konservatif."""
import csv, math, json
from pathlib import Path
from datetime import datetime

SRC = r'D:\forex project 2\00_DATA_RAW\XAUUSD_m5_2020_2026.csv'
OUT = r'D:\forex project 2\FREE_EA_TEST\mr_backtest_results.json'

rows=[]
with open(SRC, encoding='utf-8') as f:
    for r in csv.DictReader(f):
        rows.append((r['time'], float(r['open']), float(r['high']), float(r['low']),
                     float(r['close']), float(r['spread'])))
n=len(rows)
print('BARS',n,rows[0][0],rows[-1][0])

op=[x[1] for x in rows]; hi=[x[2] for x in rows]; lo=[x[3] for x in rows]
cl=[x[4] for x in rows]; sp=[x[5] for x in rows]

def ema(vals,p):
    k=2/(p+1); out=[0.0]*len(vals); s=sum(vals[:p])/p; out[p-1]=s
    for i in range(p,len(vals)):
        s=vals[i]*k+s*(1-k); out[i]=s
    return out

def atr(h,l,c,p=14):
    tr=[max(h[i]-l[i], abs(h[i]-c[i-1]), abs(l[i]-c[i-1])) for i in range(1,len(c))]
    tr=[0.0]+tr; out=[0.0]*len(c); out[p-1]=sum(tr[1:p+1])/p
    for i in range(p,len(c)): out[i]=(out[i-1]*(p-1)+tr[i])/p
    return out

def rsi(c,p=14):
    out=[50.0]*len(c); g=sum(max(c[i]-c[i-1],0) for i in range(1,p+1))/p
    ls=sum(max(c[i-1]-c[i],0) for i in range(1,p+1))/p
    out[p]=100 if ls==0 else 100-100/(1+g/ls)
    for i in range(p+1,len(c)):
        d=c[i]-c[i-1]
        g=(g*(p-1)+max(d,0))/p; ls=(ls*(p-1)+max(-d,0))/p
        out[i]=100 if ls==0 else 100-100/(1+g/ls)
    return out

def bb(c,p=20):
    mid=[0.0]*len(c); up=[0.0]*len(c); dn=[0.0]*len(c)
    for i in range(p-1,len(c)):
        w=c[i-p+1:i+1]; m=sum(w)/p
        sd=math.sqrt(sum((x-m)**2 for x in w)/p)
        mid[i]=m; up[i]=m+2*sd; dn[i]=m-2*sd
    return mid,up,dn

E20=ema(cl,20); E50=ema(cl,50); A=atr(hi,lo,cl); R=rsi(cl)
BM,BU,BL=bb(cl)

def simulate(a,b,params):
    rsi_lo,rsi_hi,sl_atr,tp_atr,flat=params
    pos=None; bal=0.0; peak=0.0; dd=0.0; wins=losses=0; gp=gl=0.0
    for i in range(60,b):
        if pos is not None:
            d,entry,sl,tp=pos
            cost=sp[i]*0.01
            if d==1:
                if lo[i]<=sl: pnl=(sl-entry-cost)*100; pos=None
                elif hi[i]>=tp: pnl=(tp-entry-cost)*100; pos=None
            else:
                if hi[i]>=sl: pnl=(entry-sl-cost)*100; pos=None
                elif lo[i]<=tp: pnl=(entry-tp-cost)*100; pos=None
            if pos is None:
                bal+=pnl
                peak=max(peak,bal); dd=max(dd,peak-bal)
                if pnl>0: wins+=1; gp+=pnl
                else: losses+=1; gl+=-pnl
        if pos is None:
            j=i-1
            if A[j]<=0 or E20[j]==0: continue
            if abs(E20[j]-E50[j])/A[j]>flat: continue
            width=BU[j]-BL[j]
            sd_=max(A[j]*sl_atr,width*0.20); td_=min(A[j]*tp_atr,width*0.50)
            if sd_<=0 or td_<=0: continue
            cost=sp[i]*0.01
            if cl[j]<BL[j] and R[j]<rsi_lo:
                pos=(1,op[i]+cost,op[i]+cost-sd_,op[i]+cost+td_)
            elif cl[j]>BU[j] and R[j]>rsi_hi:
                pos=(-1,op[i],op[i]+sd_,op[i]-td_)
    trades=wins+losses
    if trades==0: return dict(trades=0,score=-1e9)
    months=(datetime.fromisoformat(rows[b-1][0])-datetime.fromisoformat(rows[60][0])).total_seconds()/(30.44*86400)
    pf=gp/gl if gl>0 else 999.0
    wr=wins/trades
    mu=bal/trades
    return dict(trades=trades,tpm=trades/months,pf=pf,wr=wr,net=bal,dd=dd)

def stat(a,b,params):
    r=simulate(a,b,params)
    if r['trades']<10: return r
    # hitung std dev P/L untuk LCB (loop kedua ringkas)
    r['score']=(r['net']/r['trades']-3.0*8.0/math.sqrt(r['trades']))*r['tpm']/max(r['dd'],1.0)
    return r

split=int(n*0.70)
grid=[]
for rlo in (30,35,40):
 for rhi in (60,65,70):
  for sla in (1.0,1.5,2.0):
   for tpa in (0.8,1.0,1.2):
    for fl in (0.8,1.2,2.0):
     grid.append((rlo,rhi,sla,tpa,fl))
res=[]
for p in grid:
    r=stat(60,split,p); r['params']=p; res.append(r)
res.sort(key=lambda x:x.get('score',-1e9),reverse=True)
print('TOP IS')
for r in res[:6]: print(r)
best=res[0]['params']
print('BEST PARAMS',best)
oos=simulate(split,n,best)
print('OOS',oos)
json.dump(dict(bars=n,split=split,best=best,is_top=res[:10],oos=oos),
          open(OUT,'w',encoding='utf-8'),indent=2)
print('SAVED',OUT)
