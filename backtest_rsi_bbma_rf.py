"""Backtest RSI + BBMA + Range Filter (RF) pada XAUUSD M5 / M15 asli.
Pemakaian: python3 backtest_rsi_bbma_rf.py <csv> <out.json>
IS 70% -> cari terbaik -> OOS 30%. Biaya spread dari file. Lot 0.01."""
import csv, math, json, sys
from pathlib import Path
from datetime import datetime

SRC=sys.argv[1]; OUT=sys.argv[2]
rows=[]
with open(SRC,encoding='utf-8') as f:
    for r in csv.DictReader(f):
        rows.append((r['time'],float(r['open']),float(r['high']),float(r['low']),float(r['close']),float(r['spread'])))
n=len(rows); print('BARS',n,rows[0][0],rows[-1][0],flush=True)
op=[r[1] for r in rows]; hi=[r[2] for r in rows]; lo=[r[3] for r in rows]
cl=[r[4] for r in rows]; sp=[r[5] for r in rows]

def ema(v,p):
    k=2/(p+1); o=[0.0]*len(v); s=sum(v[:p])/p; o[p-1]=s
    for i in range(p,len(v)): s=v[i]*k+s*(1-k); o[i]=s
    return o
def atr(h,l,c,p=14):
    tr=[0.0]+[max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1])) for i in range(1,len(c))]
    o=[0.0]*len(c); o[p-1]=sum(tr[1:p+1])/p
    for i in range(p,len(c)): o[i]=(o[i-1]*(p-1)+tr[i])/p
    return o
def rsi(c,p=14):
    o=[50.0]*len(c); g=sum(max(c[i]-c[i-1],0) for i in range(1,p+1))/p
    ls=sum(max(c[i-1]-c[i],0) for i in range(1,p+1))/p
    o[p]=100 if ls==0 else 100-100/(1+g/ls)
    for i in range(p+1,len(c)):
        d=c[i]-c[i-1]; g=(g*(p-1)+max(d,0))/p; ls=(ls*(p-1)+max(-d,0))/p
        o[i]=100 if ls==0 else 100-100/(1+g/ls)
    return o
def bb(c,p=20,dev=2.0):
    u=[0.0]*len(c); d=[0.0]*len(c)
    for i in range(p-1,len(c)):
        w=c[i-p+1:i+1]; m=sum(w)/p; s=math.sqrt(sum((x-m)**2 for x in w)/p)
        u[i]=m+dev*s; d[i]=m-dev*s
    return u,d

E20=ema(cl,20); E50=ema(cl,50); A=atr(hi,lo,cl); R=rsi(cl); BU,BL=bb(cl)

def sim(b,p):
    rlo,rhi,sla,tpa,rf=p
    pos=None; bal=0; gp=gl=0.0; wins=losses=0; peak=0; dd=0
    for i in range(60,b):
        if pos is not None:
            d,e,s,t=pos; cost=sp[i]*0.01
            if d==1:
                if lo[i]<=s: pnl=(s-e-cost)*100; pos=None
                elif hi[i]>=t: pnl=(t-e-cost)*100; pos=None
            else:
                if hi[i]>=s: pnl=(e-s-cost)*100; pos=None
                elif lo[i]<=t: pnl=(e-t-cost)*100; pos=None
            if pos is None:
                bal+=pnl; peak=max(peak,bal); dd=max(dd,peak-bal)
                if pnl>0: wins+=1; gp+=pnl
                else: losses+=1; gl+=-pnl
        if pos is None:
            j=i-1
            if A[j]<=0 or E20[j]==0 or abs(E20[j]-E50[j])/A[j]>rf: continue
            width=BU[j]-BL[j]
            sd=max(A[j]*sla,width*0.20); td=min(A[j]*tpa,width*0.50)
            if sd<=0 or td<=0: continue
            cost=sp[i]*0.01
            if cl[j]<BL[j] and R[j]<rlo: pos=(1,op[i]+cost,op[i]+cost-sd,op[i]+cost+td)
            elif cl[j]>BU[j] and R[j]>rhi: pos=(-1,op[i],op[i]+sd,op[i]-td)
    tr=wins+losses
    if tr<10: return dict(trades=tr,score=-1e9)
    months=(datetime.fromisoformat(rows[b-1][0])-datetime.fromisoformat(rows[60][0])).total_seconds()/(30.44*86400)
    pf=gp/gl if gl>0 else 999.0
    return dict(trades=tr,tpm=tr/months,pf=pf,wr=wins/tr,net=bal,dd=dd,
                score=(bal/tr-24/math.sqrt(tr))*(tr/months)/max(dd,1))

split=int(n*0.70)
grid=[(a,b,c,d,e) for a in (30,35,40) for b in (60,65,70)
      for c in (1.0,1.5,2.0) for d in (0.8,1.0,1.2) for e in (0.8,1.2,2.0)]
res=[]
for p in grid:
    r=sim(split,p); r['params']=p; res.append(r)
res.sort(key=lambda x:x.get('score',-1e9),reverse=True)
best=res[0]['params']; oos=sim(n,best)
print('BEST',best,'IS',{k:res[0][k] for k in ('trades','tpm','pf','wr','net','dd')},flush=True)
print('OOS',oos,flush=True)
json.dump(dict(src=SRC,bars=n,split=split,best=best,is_top=res[:8],oos=oos),
          open(OUT,'w',encoding='utf-8'),indent=2)
print('SAVED',OUT,flush=True)
