"""BAKOME ulang, window 3 bulan + save agent log sebelum diparse."""
import os, sys, json, re, shutil
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R
_o=R.newest_agent_log
def ns(s):
 p,t=_o(s); m=[x.start() for x in re.finditer('expert file added',t)]
 return (p,t[m[-1]:]) if m else (p,t)
R.newest_agent_log=ns
OUT=r'D:\forex project 2\FREE_EA_TEST'
RESULT=os.path.join(OUT,'bakome_short_result.json')
print('RUN BAKOME 2026.06-2026.08',flush=True)
r=R.run_test('BAKOME_SHORT','BAKOME_Ultimate_ICT_Gold_Scalper_v3.ex5',None,
             '2026.06.01','2026.08.31','M5','GOLD.i#',10000)
# save agent log copy immediately (log rotates aggressiively)
src=r'C:\Users\WINDOWS 11\AppData\Roaming\MetaQuotes\Tester\BB16F565FAAA6B23A20C26C49416FF05\Agent-127.0.0.1-3000\logs\20261130.log'
try: shutil.copy2(src,os.path.join(OUT,'bakome_agent_log_saved.log')); print('LOG SAVED',flush=True)
except Exception as e: print('LOG COPY ERR',e,flush=True)
print(json.dumps({k:r.get(k) for k in ['trades','trades_per_month','win_rate','profit_factor','net','final_balance','net_matches_final','balance_dd_pct','gate']}),flush=True)
json.dump({'BAKOME_SHORT':r},open(RESULT,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
