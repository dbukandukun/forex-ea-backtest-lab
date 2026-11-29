"""GoldScalperM15 M3, risk 1.5%, MaxTrades 20, rest +2% equity."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R
_o=R.newest_agent_log
def ns(s):
 p,t=_o(s); m=[x.start() for x in re.finditer('expert file added',t)]
 return (p,t[m[-1]:]) if m else (p,t)
R.newest_agent_log=ns
OUT=r'D:\forex project 2\FREE_EA_TEST'
RESULT=os.path.join(OUT,'m3_r15_results.json')
print('RUN REST_M3_R15',flush=True)
r=R.run_test('REST_M3_R15','GoldScalperM15.ex5','REST_M3_R15','2025.09.01','2026.08.31','M3','GOLD.i#',10000)
print(json.dumps({k:r.get(k) for k in ['trades','trades_per_month','win_rate','profit_factor','net','final_balance','net_matches_final','balance_dd_pct','gate']}),flush=True)
json.dump({'REST_M3_R15':r},open(RESULT,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
