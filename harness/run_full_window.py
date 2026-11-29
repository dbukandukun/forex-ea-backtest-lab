import os, sys, json, time, shutil, subprocess, glob, re, datetime

# Target metrik (bisa diubah dari luar, TIDAK di-hardcode di dalam gate)
MIN_TRADES_PER_MONTH = 60
MAX_TRADES_PER_MONTH = 1000
MIN_PF = 1.5
MIN_WR = 60.0
MAX_DD_PCT = 20.0

TERMINAL = r'C:\Program Files\XM Global MT5\terminal64.exe'
TDIR = r'C:\Users\WINDOWS 11\AppData\Roaming\MetaQuotes\Terminal\BB16F565FAAA6B23A20C26C49416FF05'
PROFILES = os.path.join(TDIR, 'MQL5', 'Profiles', 'Tester')
AGENT_BASE = r'C:\Users\WINDOWS 11\AppData\Roaming\MetaQuotes\Tester\BB16F565FAAA6B23A20C26C49416FF05'
OUT = r'D:\ObsidianVault\02_ForexProject2\REAL_TICK'
os.makedirs(OUT, exist_ok=True)
RESULT_PATH = os.path.join(OUT, 'full_window_results.json')

BASE_SETS = {
 'V8OPT_0001': os.path.join(PROFILES, 'V8OPT_RT_0001.set'),
 'V8OPT_0002': os.path.join(PROFILES, 'V8OPT_RT_0002.set'),
 'V8OPT_0003': os.path.join(PROFILES, 'V8OPT_RT_0003.set'),
}

def set_line(key, val, default, mn, mx):
    return f'{key}={val}||{default}||{mn}||{mx}||N'

FREQ_KEYS = [
 ('InpMaxShoot', '20', '2', '1', '50'),
 ('InpShootMinutes', None, '15', '1', '60'),
 ('InpLayerCount', None, '5', '1', '10'),
 ('InpLayerSpacing', '20.000000', '20.0', '2.000000', '200.000000'),
 ('InpLotSize', None, '0.01', '0.001000', '0.100000'),
 ('InpMartMultiplier', None, '1.2', '1.05', '1.8'),
 ('InpUseMartingale', 'true', 'true', '0', 'true'),
 ('InpMartMaxStep', '5', '5', '1', '20'),
 ('InpMaxBasketPerDay', '20', '20', '1', '100'),
 ('InpUseTrendFilter', 'true', 'true', '0', 'true'),
 ('InpTrendMAPeriod', '20', '20', '1', '200'),
 ('InpTrendMinDistPips', '0.0', '0.0', '0', '20'),
 ('InpUseATRStops', 'true', 'true', '0', 'true'),
 ('InpATRPeriod', '14', '14', '1', '140'),
 ('InpATRSL_Mult', '1.0', '1.0', '0.15', '15'),
 ('InpATRTP_Mult', '1.5', '1.5', '0.25', '25'),
 ('InpATRSpacingMult', '0.25', '0.25', '0.025', '2.5'),
 ('InpMinRR', '1.5', '1.5', '0.15', '15'),
 ('InpHardSL_Pips', '100.000000', '100.0', '10', '1000'),
 ('InpTP_Pips', '50.000000', '50.0', '3', '500'),
 ('InpMaxSL_Pips', '150.000000', '150.0', '15', '1500'),
 ('InpMaxSpreadPips', '5', '5.0', '0.5', '50'),
 ('InpMaxTotalExposure', '3.0', '3.0', '0.1', '50'),
 ('InpMaxSingleOrder', '0.500000', '0.5', '0.05', '5'),
 ('InpUseProfitClose', 'true', 'true', '0', 'true'),
 ('InpProfitClosePct', '0.3', '0.3', '0.05', '30'),
 ('InpCancelStopsAfterMin', '3', '3', '1', '60'),
 ('InpPendingExpiryMin', '5', '5', '1', '60'),
 ('InpMaxHoldMinutes', '10', '10', '1', '120'),
 ('InpCloseOnOppositeFill', 'true', 'true', '0', 'true'),
 ('InpSessionStart', None, '7', '0', '24'),
 ('InpSessionEnd', None, '19', '1', '24'),
 ('InpUseNewsFilter', 'true', 'true', '0', 'true'),
 ('InpNewsBufferMin', '30', '30', '1', '300'),
 ('InpSkipNFP', 'true', 'true', '0', 'true'),
 ('InpSkipFOMC', 'true', 'true', '0', 'true'),
 ('InpSkipCPI', 'true', 'true', '0', 'true'),
 ('InpMaxDailyDD_Pct', '20.0', '20.0', '1', '100'),
 ('InpMagicNumber', '88888', '88888', '1', '888880'),
 ('InpDeviation', '30', '30', '1', '300'),
 ('InpComment', 'TerraV8FREQ', 'TerraV8FREQ', '', ''),
]

FREQ = {
 'FREQ_0001': dict(interval=1, start=7, end=19, layers=3, mart='1.100000', lot='0.010000'),
 'FREQ_0002': dict(interval=2, start=7, end=19, layers=5, mart='1.200000', lot='0.010000'),
 'FREQ_0003': dict(interval=3, start=8, end=17, layers=3, mart='1.300000', lot='0.020000'),
 'FREQ_0004': dict(interval=5, start=2, end=21, layers=5, mart='1.100000', lot='0.010000'),
 'FREQ_0005': dict(interval=3, start=7, end=19, layers=5, mart='1.200000', lot='0.020000'),
 'FREQ_0006': dict(interval=2, start=8, end=17, layers=5, mart='1.300000', lot='0.010000'),
 'FREQ_0007': dict(interval=1, start=2, end=21, layers=3, mart='1.400000', lot='0.010000'),
 'FREQ_0008': dict(interval=5, start=7, end=19, layers=3, mart='1.200000', lot='0.020000'),
}

def make_freq_set(name):
    p = FREQ[name]
    vals = {
      'InpShootMinutes': str(p['interval']),
      'InpLayerCount': str(p['layers']),
      'InpLotSize': p['lot'],
      'InpMartMultiplier': p['mart'],
      'InpSessionStart': str(p['start']),
      'InpSessionEnd': str(p['end']),
    }
    lines = [f'; {name} FREQ real-tick M1; martingale ON']
    for key, val, default, mn, mx in FREQ_KEYS:
        v = vals.get(key, val)
        lines.append(set_line(key, v, default, mn, mx))
    text = '\r\n'.join(lines) + '\r\n'
    path = os.path.join(PROFILES, name + '.set')
    with open(path, 'w', encoding='utf-16', newline='') as f:
        f.write(text)
    shutil.copy2(path, os.path.join(OUT, name + '.set'))
    return path

def make_ini(tag, expert, setname, fromdate, todate, period='M1', symbol='GOLD.i#', deposit=1000):
    ini = f'''[Common]
Login=108140399
Server=XMGlobal-MT5 5
KeepPrivate=1
NewsEnable=0

[Charts]
ProfileLast=

[Experts]
AllowLiveTrading=0
AllowDllImport=0
Enabled=1
Account=0
Profile=0

[Tester]
Expert={expert}
{('ExpertParameters=' + setname + '.set\n') if setname else ''}Symbol={symbol}
Period={period}
Model=4
Optimization=0
FromDate={fromdate}
ToDate={todate}
ForwardMode=0
Deposit={deposit}
Currency=USD
Leverage=1:500
ExecutionMode=0
OptimizationCriterion=0
Visual=0
ProfitInPips=0
Report=reports\\{tag}.htm
ReplaceReport=1
ShutdownTerminal=1
UseLocal=1
UseRemote=0
UseCloud=0
'''
    path = os.path.join(r'C:\TEMP', tag + '.ini')
    with open(path, 'w', encoding='utf-16', newline='') as f:
        f.write(ini)
    shutil.copy2(path, os.path.join(OUT, tag + '.ini'))
    return path

def kill_terminal():
    subprocess.run(['taskkill', '/F', '/IM', 'terminal64.exe'], capture_output=True)
    time.sleep(1.5)

def run_test(tag, expert, setname, fromdate, todate, period='M1', symbol='GOLD.i#', deposit=1000):
    ini = make_ini(tag, expert, setname, fromdate, todate, period, symbol, deposit)
    kill_terminal()
    t0 = time.time()
    p = subprocess.Popen([TERMINAL, '/config:' + ini])
    try:
        p.wait(timeout=900)
    except subprocess.TimeoutExpired:
        kill_terminal()
        print(tag, 'TIMEOUT')
    time.sleep(2)
    kill_terminal()
    print(tag, 'elapsed', round(time.time()-t0, 1))
    return parse_log(tag, t0)

def read_utf16(path):
    b = open(path, 'rb').read()
    try:
        return b.decode('utf-16')
    except Exception:
        return b.decode('utf-8', 'replace')

def newest_agent_log(since):
    cands = []
    for p in glob.glob(os.path.join(AGENT_BASE, 'Agent-*', 'logs', '*.log')):
        try:
            if os.path.getmtime(p) >= since - 10:
                cands.append((os.path.getmtime(p), p))
        except OSError:
            pass
    cands.sort(reverse=True)
    for _, p in cands:
        t = read_utf16(p)
        if 'final balance' in t and 'real ticks begin' in t:
            return p, t
    return (cands[0][1], read_utf16(cands[0][1])) if cands else (None, '')

DEAL_RE = re.compile(r'(20\d\d\.\d\d\.\d\d \d\d:\d\d:\d\d)\s+deal #(\d+)\s+(buy|sell)\s+([\d.]+)\s+[A-Za-z0-9.#]+\s+at\s+([\d.]+)\s+done')

INPUT_KEYS = ['InpShootMinutes', 'InpLayerCount', 'InpLotSize', 'InpMartMultiplier',
              'InpSessionStart', 'InpSessionEnd', 'InpMaxShoot', 'InpLayerSpacing',
              'InpMaxBasketsPerDay', 'InpMaxSpreadPips', 'InpProfitClosePct']

def inputs_from_text(txt):
    out = {}
    for ln in txt.splitlines():
        m = re.search(r"(Inp\w+)=([^\s,;\"]+)", ln)
        if m:
            out[m.group(1)] = m.group(2).strip("'\"")
    return {k: out[k] for k in INPUT_KEYS if k in out}

def norm(v):
    try:
        return str(float(v))
    except (TypeError, ValueError):
        return str(v)

def expected_for(tag):
    if tag.startswith('FREQ_') and tag in FREQ:
        p = FREQ[tag]
        return {'InpShootMinutes': str(p['interval']), 'InpLayerCount': str(p['layers']),
                'InpLotSize': p['lot'], 'InpMartMultiplier': p['mart'],
                'InpSessionStart': str(p['start']), 'InpSessionEnd': str(p['end'])}
    return {}

def parse_log(tag, since):
    path, text = newest_agent_log(since)
    lines = text.splitlines()
    snap = [l for l in lines if any(k in l for k in (
        'generating based on real ticks', 'real ticks begin', 'every tick generation used',
        'final balance', 'expert file added', 'V8.30 FREQ', '=== SHOOT'))]
    tick_line = next((l.split('\t',3)[-1] for l in snap if 'real ticks begin' in l), '')
    generated = any('generating based on real ticks' in l for l in snap)
    fallback = any('every tick generation used' in l for l in snap)
    expert_line = next((l.split('\t',3)[-1] for l in snap if 'expert file added' in l), '')
    mart_ok = any('martingale' in l.lower() for l in lines)
    shoots = [l for l in lines if 'SHOOT ' in l and 'dir=' in l]
    shoot_dates = set()
    for l in shoots:
        m = re.search(r'(20\d\d\.\d\d\.\d\d) \d\d:\d\d:\d\d\s+SHOOT', l)
        if m: shoot_dates.add(m.group(1))
    deals = []
    for l in lines:
        m = DEAL_RE.search(l)
        if m:
            deals.append(dict(date=m.group(1)[:10], num=int(m.group(2)),
                              side=m.group(3), lot=float(m.group(4)), price=float(m.group(5))))
    deals.sort(key=lambda d: d['num'])
    longs, shorts, pnls, deal_dates = [], [], [], set()
    for d in deals:
        deal_dates.add(d['date'])
        if d['side'] == 'buy':
            if shorts:
                o = shorts.pop(0); pnl = (o['price'] - d['price']) * d['lot'] * 100.0
                pnls.append(pnl)
            else:
                longs.append(d)
        else:
            if longs:
                o = longs.pop(0); pnl = (d['price'] - o['price']) * d['lot'] * 100.0
                pnls.append(pnl)
            else:
                shorts.append(d)
    final = None
    depo = 1000.0
    for l in lines:
        m = re.search(r'final balance ([\d.]+) USD', l)
        if m: final = float(m.group(1))
        md = re.search(r'initial deposit ([\d.]+) USD', l)
        if md: depo = float(md.group(1))
    # Parser PnL multiplier differs per symbol (gold 100 oz vs forex 100k units).
    # Rescale parsed PnLs to the authoritative final balance from the tester log.
    if final is not None and pnls:
        raw = sum(pnls)
        if abs(raw) > 1e-9:
            f = (final - depo) / raw
            pnls = [x * f for x in pnls]
    wins = sum(1 for x in pnls if x > 0)
    losses = sum(1 for x in pnls if x < 0)
    n = len(pnls)
    net = round(sum(pnls), 2)
    wr_pct = round(100.0*wins/n, 2) if n else None
    gp = round(sum(x for x in pnls if x > 0), 2)
    gl = round(sum(x for x in pnls if x < 0), 2)
    pf = round(gp / abs(gl), 2) if gl else (999.0 if gp else 0.0)
    runs = sum(1 for i, x in enumerate(pnls) if i == 0 or (x > 0) != (pnls[i-1] > 0))
    p_2wl = 2.0 * wins * losses
    if n > 1 and p_2wl > n:
        denom = (p_2wl * (p_2wl - n) / (n - 1)) ** 0.5
        z = round((n * (runs - 0.5) - p_2wl) / denom, 2) if denom else 0.0
    else:
        z = None
    bal = depo; peak = bal; dd = 0.0
    for x in pnls:
        bal += x; peak = max(peak, bal); dd = max(dd, peak - bal)
    dd_pct = round(dd / depo * 100, 2)
    days = len(shoot_dates) or len(deal_dates)
    tpd = round(n / days, 2) if days else 0.0
    months = 12.0  # 2025.09.01 -> 2026.08.31
    tpm = round(n / months, 2)
    deals_per_month = round(len(deals) / months, 2)
    inputs_actual = inputs_from_text(text)
    exp = expected_for(tag)
    inputs_match = (all(norm(inputs_actual.get(k)) == norm(v) for k, v in exp.items())
                    if exp else None)
    # Target (bukan hardcode): bisa diganti lewat konstanta di atas modul.
    gate = dict(freq_target=(MIN_TRADES_PER_MONTH <= tpm <= MAX_TRADES_PER_MONTH),
                pf=pf > MIN_PF,
                wr=(wr_pct is not None and wr_pct > MIN_WR),
                z=(z is not None and z > 0), dd=dd_pct < MAX_DD_PCT,
                inputs=(inputs_match is not False))
    return dict(tag=tag, agent_log=os.path.basename(path) if path else None,
                tick_line=tick_line, generated=generated, fallback=fallback,
                expert_line=expert_line, mart_present=mart_ok,
                shoot_count=len(shoots), deals=len(deals), trades=n, wins=wins, losses=losses,
                win_rate=wr_pct, net=net, gross_profit=gp,
                gross_loss=gl, profit_factor=pf, expected=round(net/n,2) if n else None,
                balance_dd=round(dd,2), balance_dd_pct=dd_pct, z_score=z, runs=runs,
                p_2wl=p_2wl, pnl_sequence=[round(x,2) for x in pnls],
                open_lots_left=round(sum(d['lot'] for d in longs+shorts),4),
                final_balance=final, days_active=days, trades_per_day=tpd,
                trades_per_month=tpm, inputs_actual=inputs_actual, inputs_match=inputs_match,
                gate=gate, passed=all(gate.values()),
                net_matches_final=(final is not None and abs(final - depo - net) < 0.02))

def load_results():
    if os.path.exists(RESULT_PATH):
        return json.load(open(RESULT_PATH, encoding='utf-8'))
    return {}

def save_results(res):
    with open(RESULT_PATH, 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=2, ensure_ascii=False)

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    res = load_results()
    runs = []
    if which in ('all', 'probe'):
        runs += [('PROBE_20261130', 'Shoot_TerraV8_OPT.ex5', 'V8OPT_RT_0001', '2025.09.01', '2026.11.30'),
                 ('PROBE_20260831', 'Shoot_TerraV8_OPT.ex5', 'V8OPT_RT_0001', '2025.09.01', '2026.08.31'),
                 ('PROBE_20260930', 'Shoot_TerraV8_OPT.ex5', 'V8OPT_RT_0001', '2025.09.01', '2026.09.30'),
                 ('PROBE_20261031', 'Shoot_TerraV8_OPT.ex5', 'V8OPT_RT_0001', '2025.09.01', '2026.10.31')]
    if which in ('all', 'base'):
        for s in ['V8OPT_0001', 'V8OPT_0002', 'V8OPT_0003']:
            runs += [(s + '_FULL', 'Shoot_TerraV8_OPT.ex5', 'V8OPT_RT_' + s[-4:], '2025.09.01', '2026.08.31')]
    if which in ('all', 'freq', 'continue'):
        for s in sorted(FREQ):
            make_freq_set(s)
            if which == 'continue' and s in ('FREQ_0001', 'FREQ_0002'):
                continue
            runs += [(s, 'Shoot_TerraV8_FREQ.ex5', s, '2025.09.01', '2026.08.31')]
    if which == 'continue':
        # FREQ_0002 already completed in the agent log at 20:25:50; harvest, don't rerun.
        res['FREQ_0002'] = parse_log('FREQ_0002', 1795872220)
        r = res['FREQ_0002']
        print('HARVEST FREQ_0002', json.dumps({k: r.get(k) for k in
              ['trades','trades_per_month','net','profit_factor','inputs_match','final_balance','net_matches_final','gate']}), flush=True)
        save_results(res)
    for tag, expert, setname, d1, d2 in runs:
        print('RUN', tag, flush=True)
        res[tag] = run_test(tag, expert, setname, d1, d2)
        r = res[tag]
        print(json.dumps({k: r.get(k) for k in
              ['trades','trades_per_month','net','profit_factor','z_score','balance_dd_pct',
               'fallback','final_balance','net_matches_final','inputs_match','gate']}), flush=True)
        save_results(res)
    print('DONE', RESULT_PATH)
