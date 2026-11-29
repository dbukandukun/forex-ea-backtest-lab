"""RegimeSwitch_v1 — bull/bear/sideways cocok ke 7 pairs, M15 real tick."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R

_orig = R.newest_agent_log
def newest_slice(since):
    path, txt = _orig(since)
    marks = [m.start() for m in re.finditer('expert file added', txt)]
    return (path, txt[marks[-1]:]) if marks else (path, txt)
R.newest_agent_log = newest_slice

OUT = r'D:\forex project 2\FREE_EA_TEST'
RESULT = os.path.join(OUT, 'regime_results.json')
PAIRS = [
    ('GOLD',  'GOLD.i#'),
    ('EURUSD','EURUSD#'),
    ('GBPUSD','GBPUSD#'),
    ('AUDUSD','AUDUSD#'),
    ('EURJPY','EURJPY#'),
    ('GBPJPY','GBPJPY#'),
    ('NZDUSD','NZDUSD#'),
]
res = json.load(open(RESULT, encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag, sym in PAIRS:
    print('RUN', tag, sym, flush=True)
    res[tag] = R.run_test('RS_'+tag, 'RegimeSwitch_v1.ex5', None,
                          '2025.09.01','2026.08.31','M15', sym)
    r = res[tag]
    print(json.dumps({k:r.get(k) for k in
        ['trades','trades_per_month','win_rate','profit_factor','net','final_balance',
         'net_matches_final','balance_dd_pct','gate']}), flush=True)
    with open(RESULT,'w',encoding='utf-8') as f: json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
