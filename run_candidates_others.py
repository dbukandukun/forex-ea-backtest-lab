"""5 kandidat lain (tanpa BAKOME yang lambat), GOLD.i# real tick."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R
_o=R.newest_agent_log
def ns(s):
 p,t=_o(s); m=[x.start() for x in re.finditer('expert file added',t)]
 return (p,t[m[-1]:]) if m else (p,t)
R.newest_agent_log=ns
OUT=r'D:\forex project 2\FREE_EA_TEST'
RESULT=os.path.join(OUT,'candidate_others_results.json')
RUNS=[
 ('NYAO_DEF','nyao_scalper.ex5','NYAO_DEFAULT','M5'),
 ('NYAO_RISK','nyao_scalper.ex5','NYAO_HIGHRISK','M5'),
 ('YANSTD_L5','YANSTD.ex5','YANSTD_L5','M15'),
 ('YANSTD_G27B','YANSTD.ex5','YANSTD_G27B','M15'),
 ('ASQ_M5','ASQ_SafeScalping_CodeBase.ex5','ASQ_XAUUSD_M5','M5'),
]
res=json.load(open(RESULT,encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag,ex,st,tf in RUNS:
 print('RUN',tag,ex,tf,flush=True)
 res[tag]=R.run_test(tag,ex,st,'2025.09.01','2026.08.31',tf,'GOLD.i#',10000)
 r=res[tag]
 print(json.dumps({k:r.get(k) for k in ['trades','trades_per_month','win_rate','profit_factor','net','final_balance','net_matches_final','balance_dd_pct','gate']}),flush=True)
 with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
