"""GoldScalperM15 TF M5 — turunkan SL/TP ATR, 3 varian."""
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
RESULT=os.path.join(OUT,'gs_m5_atr_results.json')
RUNS=[('GS_M5_ATR2','M5'),('GS_M5_ATR15','M5'),('GS_M5_ATR1','M5')]
res=json.load(open(RESULT,encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag,tf in RUNS:
    print('RUN',tag,flush=True)
    res[tag]=R.run_test('GS_'+tag,'GoldScalperM15.ex5',tag,'2025.09.01','2026.08.31',tf,'GOLD.i#',10000)
    r=res[tag]
    print(json.dumps({k:r.get(k) for k in
      ['trades','trades_per_month','win_rate','profit_factor','net','final_balance',
       'net_matches_final','balance_dd_pct','gate']}),flush=True)
    with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
