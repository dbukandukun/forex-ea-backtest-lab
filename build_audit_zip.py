"""Bungkus seluruh artefact audit EA Gold ke satu ZIP + manifest."""
from pathlib import Path
import hashlib, json, zipfile
BASE=Path(r'D:\forex project 2\FREE_EA_TEST')
REAL=Path(r'D:\forex project 2\REAL_TICK')
VAULT=Path(r'D:\ObsidianVault\02_ForexProject2\REAL_TICK')
TDIR=Path(r'C:\Users\WINDOWS 11\AppData\Roaming\MetaQuotes\Terminal\BB16F565FAAA6B23A20C26C49416FF05\MQL5\Profiles\Tester')
EXPERTS=Path(r'C:\Users\WINDOWS 11\AppData\Roaming\MetaQuotes\Terminal\BB16F565FAAA6B23A20C26C49416FF05\MQL5\Experts')
TMP=Path(r'C:\Users\WINDOWS 11\AppData\Local\hermes\cache\scratch')
OUT=Path(r'D:\forex project 2\AUDIT_EA_GOLD_2026-11-30.zip')

items=[]
def add(src,arc):
    p=Path(src)
    if p.is_file() and p.exists(): items.append((p,arc))
def glob_add(root,pat,prefix):
    root=Path(root)
    if not root.exists(): return
    for p in sorted(root.glob(pat)): add(p,prefix+p.name)

# laporan
add(BASE/'AUDIT_LENGKAP.pdf','AUDIT_LENGKAP.pdf')
add(BASE/'AUDIT_LENGKAP.html','AUDIT_LENGKAP.html')
for n in ['AUDIT_LENGKAP.md','AUDIT_LENGKAP_2026-11-30.md','AUDIT_LENGKAP.html','AUDIT_LENGKAP.pdf','AUDIT_PREVIEW.png',
          'HASIL_KANDIDAT_BARU.md','HASIL_PERBANDINGAN_FINAL.md','HASIL_TEST_GDS_MULTITF.md','HASIL_MR_SIDEWAYS.md',
          'HASIL_RSI_BBMA_RF_M5_M15.md','HASIL_REGIME_PAIR.md','HASIL_GS_M5_ATR.md','HASIL_VOLUME_BREAKOUT.md',
          'HASIL_REST_EQUITY.md','OPUS_BUKU_VOLUME_REGIME.md']:
    add(BASE/n,'00_LAPORAN/'+n)
# semua md di BASE
glob_add(BASE,'*.md','00_LAPORAN/')
# sources
glob_add(BASE,'*.mq5','01_SOURCES/')
glob_add(BASE/'CANDIDATES','*.mq5','01_SOURCES/CANDIDATES/')
for sub in ['Modules','GUI']:
    root=EXPERTS/sub
    if root.exists():
        for p in sorted(root.rglob('*.mqh')): add(p,'01_SOURCES/YANSTD_'+sub+'/'+p.relative_to(root).as_posix())
# sets
glob_add(TDIR,'*.set','02_SETS/')
glob_add(BASE/'CANDIDATES','*.set','02_SETS/CANDIDATES/')
# scripts
glob_add(BASE,'*.py','03_SCRIPTS/FREE_EA_TEST/')
glob_add(REAL,'*.py','03_SCRIPTS/REAL_TICK/')
# results
glob_add(BASE,'*.json','04_RESULTS/FREE_EA_TEST/')
glob_add(VAULT,'*.json','04_RESULTS/REAL_TICK/')
glob_add(VAULT,'*.md','04_RESULTS/REAL_TICK/')
# compiled ex5 candidates
for n in ['BAKOME_Ultimate_ICT_Gold_Scalper_v3.ex5','nyao_scalper.ex5','YANSTD.ex5','ASQ_SafeScalping_CodeBase.ex5',
          'GoldScalperM15.ex5','GoldBreakoutEA.ex5','GDS_Renko_Zones_Demo.ex5','GDS_Renko_Bollinger_4Mode_Demo.ex5',
          'GoldVolumeBreakout_v1.ex5']:
    add(EXPERTS/n,'05_EX5/'+n)
# logs (selected)
for n in ['candidates_others_run.log','bakome_run.log','bakome_short_run.log','build_audit.log','spacing_sweep.log']:
    add(TMP/n,'06_LOGS/'+n)

# dedupe
seen={}; ded=[]
for p,a in items:
    if a in seen: continue
    seen[a]=1; ded.append((p,a))
ded.sort(key=lambda x:x[1])

manifest=['# Manifest — AUDIT_EA_GOLD_2026-11-30.zip','',f'Total file: {len(ded)}','']
counts={}
for p,a in ded:
    counts[a.split('/')[0]]=counts.get(a.split('/')[0],0)+1
    h=hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    manifest.append(f'- `{a}` — {p.stat().st_size:,} B — sha256:{h}')
manifest+=['','## Kelompok','']
for k,v in sorted(counts.items()): manifest.append(f'- {k}: {v} file')

with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p,a in ded: z.write(p,a)
    z.writestr('MANIFEST.md','\n'.join(manifest))

with zipfile.ZipFile(OUT) as z:
    bad=z.testzip()
    names=z.namelist()
print('ZIP',OUT,'SIZE',OUT.stat().st_size,'FILES',len(names),'BAD',bad)
print('GROUPS',counts)
for must in ['AUDIT_LENGKAP.pdf','AUDIT_LENGKAP.html','01_SOURCES/CANDIDATES/BAKOME_Ultimate_ICT_Gold_Scalper_v3.mq5',
             '02_SETS/NYAO_DEFAULT.set','MANIFEST.md']:
    print('HAS',must,must in names)
