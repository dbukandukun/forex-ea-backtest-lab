"""Test GDS Renko Zones + Bollinger 4-Mode di GOLD.i# real ticks, M1/M5/M15/M30."""
import os, sys, json, re
sys.path.insert(0, r'D:\forex project 2\REAL_TICK')
import run_full_window as R

# Potong log per run (MT5 meng-append banyak run dalam satu file)
_orig = R.newest_agent_log

def newest_slice(since):
    path, txt = _orig(since)
    marks = [m.start() for m in re.finditer('expert file added', txt)]
    return (path, txt[marks[-1]:]) if marks else (path, txt)

R.newest_agent_log = newest_slice

OUT = r'D:\forex project 2\FREE_EA_TEST'
RESULT = os.path.join(OUT, 'free_ea_results.json')

EAS = {
    'GDSZ': 'GDS_Renko_Zones_Demo.ex5',
    'GDSB': 'GDS_Renko_Bollinger_4Mode_Demo.ex5',
}
TFS = ['M1', 'M5', 'M15', 'M30']

res = json.load(open(RESULT, encoding='utf-8')) if os.path.exists(RESULT) else {}

for key, expert in EAS.items():
    for tf in TFS:
        tag = f'{key}_{tf}'
        print('RUN', tag, flush=True)
        res[tag] = R.run_test(tag, expert, None, '2025.09.01', '2026.08.31', tf)
        r = res[tag]
        print(json.dumps({k: r.get(k) for k in
              ['trades', 'trades_per_month', 'win_rate', 'profit_factor', 'net',
               'final_balance', 'net_matches_final', 'balance_dd_pct', 'gate']}), flush=True)
        with open(RESULT, 'w', encoding='utf-8') as f:
            json.dump(res, f, indent=2, ensure_ascii=False)
print('DONE', RESULT, flush=True)
