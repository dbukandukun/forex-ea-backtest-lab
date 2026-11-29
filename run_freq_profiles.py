"""Opus frequency profiles: GS15 A/B + GoldBreakout A/B, GOLD.i# real ticks."""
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
RESULT=os.path.join(OUT,'freq_results.json')
RUNS=[
 ('GS_A','GoldScalperM15.ex5','GS_A','M15'),
 ('GS_B','GoldScalperM15.ex5','GS_B','M5'),
 ('GB_A','GoldBreakoutEA.ex5','GB_A','H1'),
 ('GB_B','GoldBreakoutEA.ex5','GB_B','M30'),
]
res=json.load(open(RESULT,encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag,ex,st,tf in RUNS:
    print('RUN',tag,tf,flush=True)
    res[tag]=R.run_test('FREQ_'+tag,ex,st,'2025.09.01','2026.08.31',tf,'GOLD.i#',10000)
    r=res[tag]
    print(json.dumps({k:r.get(k) for k in
      ['trades','trades_per_month','win_rate','profit_factor','net','final_balance',
       'net_matches_final','balance_dd_pct','gate']}),flush=True)
    with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
