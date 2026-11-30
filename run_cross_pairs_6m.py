"""Model terbaik (GoldScalperM15 M3 ATR4 R3) di 8 pair lain, 6 bulan real tick."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R
_o=R.newest_agent_log
def ns(s):
 p,t=_o(s); m=[x.start() for x in re.finditer('expert file added',t)]
 return (p,t[m[-1]:]) if m else (p,t)
R.newest_agent_log=ns
OUT=r'D:\forex project 2\FREE_EA_TEST'
RESULT=os.path.join(OUT,'cross_pairs_6m_results.json')
PAIRS=['EURUSD#','GBPUSD#','USDJPY#','AUDUSD#','NZDUSD#','EURJPY#','GBPJPY#','EURGBP#']
res=json.load(open(RESULT,encoding='utf-8')) if os.path.exists(RESULT) else {}
for s in PAIRS:
 tag='X_'+s.replace('#','')
 print('RUN',tag,s,flush=True)
 res[tag]=R.run_test(tag,'GoldScalperM15.ex5','M3_ATR4_R3',
                     '2026.03.01','2026.08.31','M3',s,10000)
 r=res[tag]
 print(json.dumps({k:r.get(k) for k in ['trades','trades_per_month','win_rate','profit_factor','net','final_balance','net_matches_final','balance_dd_pct','gate']}),flush=True)
 with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
