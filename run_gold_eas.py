"""MT5 real-tick backtest: GoldRSI_BBMA_RF_v1 + GoldPivotTrend_v1, M5/M15."""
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
RESULT = os.path.join(OUT, 'gold_eas_mt5_results.json')

RUNS = [
    ('MR_M5',  'GoldRSI_BBMA_RF_v1.ex5', 'GoldRSI_MR',   'M5'),
    ('MR_M15', 'GoldRSI_BBMA_RF_v1.ex5', 'GoldRSI_MR',   'M15'),
    ('TR_M5',  'GoldPivotTrend_v1.ex5',  'GoldPivotTrend','M5'),
    ('TR_M15', 'GoldPivotTrend_v1.ex5',  'GoldPivotTrend','M15'),
]

res = json.load(open(RESULT, encoding='utf-8')) if os.path.exists(RESULT) else {}
for tag, expert, setname, tf in RUNS:
    print('RUN', tag, flush=True)
    res[tag] = R.run_test(tag, expert, setname, '2025.09.01', '2026.08.31', tf)
    r = res[tag]
    print(json.dumps({k: r.get(k) for k in
        ['trades','trades_per_month','win_rate','profit_factor','net','final_balance',
         'net_matches_final','balance_dd_pct','inputs_match','gate']}), flush=True)
    with open(RESULT,'w',encoding='utf-8') as f:
        json.dump(res,f,indent=2,ensure_ascii=False)
print('DONE',RESULT,flush=True)
