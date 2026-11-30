"""M3 risk 5%, ATR dinaikkan — cari WR 60-75%."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R
_o=R.newest_agent_log
def ns(s):
 p,t=_o(s); m=[x.start() for x in re.finditer('expert file added',t)]
 return (p,t[m[-1]:]) if m else (p,t)
R.newest_agent_log=ns
OUT=r'D:\forex project 2\FREE_EA_TEST'
RESULT=os.path.join(OUT,'m3_atr_r5_results.json')
RUNS=['M3_ATR4_R5','M3_ATR5_R5','M3_ATR6_R5']
res=json.load(open(RESULT,encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag in RUNS:
 print('RUN',tag,flush=True)
 res[tag]=R.run_test(tag,'GoldScalperM15.ex5',tag,'2025.09.01','2026.08.31','M3','GOLD.i#',10000)
 r=res[tag]
 print(json.dumps({k:r.get(k) for k in ['trades','trades_per_month','win_rate','profit_factor','net','final_balance','net_matches_final','balance_dd_pct','gate']}),flush=True)
 with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
