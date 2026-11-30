"""Tanya Opus (Anthropic direct) soal cross-pair + perbedaan lot."""
from pathlib import Path
import json, urllib.request

env=Path(r'C:\Users\WINDOWS 11\AppData\Local\hermes\.env')
key=None
for line in env.read_text(encoding='utf-8',errors='ignore').splitlines():
    if line.startswith('ANTHROPIC_API_KEY='):
        key=line.split('=',1)[1].strip().strip('"\'')
        break
if not key: raise SystemExit('NO KEY')

prompt="""Kamu adalah ahli matematika kuantitatif + IT/system engineer dengan 25 tahun pengalaman trading sistematis. Jawab dalam Bahasa Indonesia, tajam, tanpa basa-basi.

KONTEKS:
Kami punya EA GoldScalperM15 (MQL5) dengan preset terbaik di GOLD: InpTF=3 (M3), InpRiskPct=3.0, InpMaxTradesPerDay=20, InpDailyProfitTargetPct=2.0, InpSL_ATR=4.0, InpTP_ATR=3.0, InpBE_ATR=1.5. Lot dihitung dari risk%: lot = (equity*3%) / (SL_distance_price * tick_value / tick_size), dibatasi min/max/step broker. Jadi lot TIDAK tetap: berubah tiap trade sesuai ATR dan harga instrumen.

Kami backtest MT5 XM, real ticks (Model=4), deposit $10.000, window 2026.03.01-2026.08.31 (6 bulan), timeframe M3, preset SAMA tanpa retune, di 8 pair:

| Pair | trades | /bln | WR% | PF | Net$ | DD% |
|---|---:|---:|---:|---:|---:|---:|
| EURUSD# | 455 | 75.7 | 60.66 | 0.91 | -1067 | 20.82 |
| GBPUSD# | 415 | 69.0 | 57.59 | 0.72 | -3198 | 32.67 |
| USDJPY# | 386 | 64.2 | 56.22 | 0.80 | -2004 | 29.95 |
| AUDUSD# | 292 | 48.6 | 48.97 | 0.51 | -5509 | 56.66 |
| NZDUSD# | 224 | 37.3 | 46.43 | 0.49 | -4750 | 51.52 |
| EURJPY# | 356 | 59.2 | 50.84 | 0.50 | -4458 | 45.44 |
| GBPJPY# | 378 | 62.9 | 51.06 | 0.53 | -5076 | 53.64 |
| EURGBP# | 243 | 40.4 | 37.04 | 0.36 | -4006 | 41.38 |

KONTROL GOLD.i# pada window & preset SAMA: 182 trades, 30.3/bln, WR 75.82%, PF 1.19, net +$2589.79, DD 15.74%.

PERTANYAAN:
1. Karena lot dihitung risk% per trade dan ATR/tick-value berbeda antar pair, apakah perbandingan PF/WR/DD lintas-pair ini VALID? Jelaskan secara matematis apa yang berubah kalau lot tidak konstan. Apakah PF invariant terhadap scaling lot? Kapan tidak?
2. Mengapa USDJPY/EURUSD/GBPUSD WR >55% tapi PF masih <1? Turunkan dari identitas PF = WR*AW / ((1-WR)*AL). Berapa AW/AL implisit masing-masing, dan apa implikasinya terhadap spread/slippage dalam satuan R?
3. Apakah perbedaan lot menjadi alasan hasil forex 'tidak adil' dibanding GOLD, atau justru sudah termasuk cost exposure yang memang berbeda? Mana yang salah: desain EA, desain eksperimen, atau keduanya?
4. Untuk memisahkan EDGE sinyal dari EFEK SIZING, desain eksperimen apa yang benar? Fixed lot 0.10 di semua pair? Atau fixed fractional risk dengan normalisasi R? Beri rumus metrik yang izin bandingkan pair secara adil (LCB, R-multiple expectation, DD$ per unit risk).
5. Dari semua hasil yang kami punya (GOLD M3 ATR4 R3: PF 1.26 / WR 74.34% / DD 26.87% / 31.5 per bulan net +$9534 pada 12 bulan; ATR35_TP3 PF 1.33 net +$13567 DD 30.34%; NYAO_DEFAULT PF 1.26 WR 43% DD 24.8% 110/bln; GoldScalper M15 default PF 1.63 WR 51.32% DD 4.65% 12.67/bln; GoldBreakout H4 PF 2.67 WR 62.96% DD 3.21% 2.25/bln), model mana yang BENAR-BENAR terbaik? Jawab dengan kriteria eksplisit, bukan sekadar PF tertinggi.
6. Beri verdict final + 3 rekomendasi konkret (termasuk apa yang harus dijalankan berikutnya).

Gunakan angka. Jangan mengarang data. Jika suatu kesimpulan tidak bisa ditarik dari angka di atas, katakan terus terang."""

body=json.dumps({
 'model':'claude-opus-5-5',
 'max_tokens':8000,
 'thinking':{'type':'adaptive'},
 'output_config':{'effort':'low'},
 'system':'Kamu adalah ahli matematika kuantitatif dan IT engineer senior 25 tahun. Jawab singkat, padat angka, Bahasa Indonesia.',
 'messages':[{'role':'user','content':prompt}]
}).encode()
req=urllib.request.Request('https://api.anthropic.com/v1/messages',data=body,
    headers={'x-api-key':key,'anthropic-version':'2023-06-01','content-type':'application/json'})
try:
    with urllib.request.urlopen(req,timeout=180) as r:
        resp=json.load(r)
except urllib.error.HTTPError as e:
    print('HTTP',e.code,e.read().decode()[:500]); raise SystemExit(1)
print('RAW',json.dumps(resp)[-1500:])
print('TYPES',[b.get('type') for b in resp.get('content',[])],'USAGE',resp.get('usage'))
text='\n'.join(b.get('text','') for b in resp.get('content',[]) if b.get('type')=='text')
out=Path(r'D:\forex project 2\FREE_EA_TEST\OPUS_CROSS_PAIR_LOT_ANALYSIS.md')
out.write_text('# Analisa Opus — cross-pair & perbedaan lot\n\n'+text+'\n',encoding='utf-8')
print('SAVED',out,'CHARS',len(text))
print(text[:12000])
