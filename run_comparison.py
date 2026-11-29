"""Perbandingan apple-to-apple: v2 relaxed / v2 market / GoldScalperM15 / GoldBreakoutEA."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R

_o = R.newest_agent_log
def ns(s):
    p,t = _o(s)
    m=[x.start() for x in re.finditer('expert file added',t)]
    return (p,t[m[-1]:]) if m else (p,t)
R.newest_agent_log=ns

OUT=r'D:\forex project 2\FREE_EA_TEST'
RESULT=os.path.join(OUT,'comparison_results.json')
RUNS=[
 ('VOL2_RELAX','GoldVolumeBreakout_v2.ex5',None,'M15','GOLD.i#'),
 ('VOL2_MARKET','GoldVolumeBreakout_v2.ex5','VOL2_MARKET','M15','GOLD.i#'),
 ('GS15_M15','GoldScalperM15.ex5',None,'M15','GOLD.i#'),
 ('GB_H4','GoldBreakoutEA.ex5',None,'H4','GOLD.i#'),
]
res=json.load(open(RESULT,encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag,ex,st,tf,sym in RUNS:
    print('RUN',tag,ex,tf,flush=True)
    res[tag]=R.run_test(tag,ex,st,'2025.09.01','2026.08.31',tf,sym,10000)
    r=res[tag]
    print(json.dumps({k:r.get(k) for k in
      ['trades','trades_per_month','win_rate','profit_factor','net','final_balance',
       'net_matches_final','balance_dd_pct','gate']}),flush=True)
    with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
