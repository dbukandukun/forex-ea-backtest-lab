# RegimeSwitch_v1 — bull/bear/sideways dicocokin ke 7 pair

Symbol XM, real tick (`Model=4`), 2025.09.01–2026.08.31, M15, deposit $1.000. EA `RegimeSwitch_v1.ex5` (compile `0 errors, 0 warnings`). Semua `net == final balance` terverifikasi setelah parser multi-pair diperbaiki.

| Pair | Trade/bln | WR% | PF | Net$ | DD% | Lolos |
|---|---:|---:|---:|---:|---:|---|
| GOLD.i# | 122,25 | **61,01** | 0,99 | −18,80 | 39,96 | ❌ |
| EURUSD# | 92,25 | 42,73 | 0,77 | −121,25 | 13,30 | ❌ |
| GBPUSD# | 91,50 | 44,44 | 0,83 | −109,33 | 13,42 | ❌ |
| AUDUSD# | 94,58 | 40,53 | 0,63 | −193,68 | 19,37 | ❌ |
| EURJPY# | 88,83 | 40,34 | 0,68 | −184,38 | 19,52 | ❌ |
| GBPJPY# | 84,58 | 41,77 | 0,70 | −204,06 | 20,56 | ❌ |
| NZDUSD# | 93,08 | 35,27 | 0,49 | −255,11 | 25,55 | ❌ |

Gate: 60–1000/bln, PF>1,5, WR>60%, DD<20%.

## Temuan
- Gold satu-satunya yang **WR lolos** (61,01%), tapi PF masih 0,99 dan DD hampir 40%.
- Forex pair WR 35–44%, PF 0,49–0,83 — kalahannya lebih dalam dari gold.
- "Pair paling jinak": **GBPUSD#** (PF 0,83, DD 13,42%), tapi tetap net negatif.
- Pair terburuk: **NZDUSD#** (PF 0,49, WR 35%, DD 25,55%).
- **Kesimpulan: pendekatan regime-switch (bull/bear→trend, sideways→MR) TIDAK menyelamatkan hasil di pair mana pun.**

## Kenapa (dari Opus + buku)
- Brooks: breakout kebanyakan gagal dalam 5 bar; tanpa retest, entry kena trap.
- Coulling: di spot/MT5 cuma ada *tick volume*, bukan volume kontrak; konfirmasi volume tidak bisa dijadikan fakta tanpa uji hipotesis.
- Aronson: 7 pair × ratusan trade = multiple testing; memilih pair terbaik secara retroaktif = data snooping.
- Secara matematis, WR 61% + PF <1 berarti rata-rata loss > rata-rata win — masalahnya ada di **asimetri SL/TP**, bukan di klasifikasi rezim.

## Target alternatif versi Opus (jujur)
PF OOS ≥1,25–1,3 · expectancy ≥2× biaya · DD ≤20–25% · WR 35–55% · 10–30 trade/bln · PF OOS ≥70% PF IS.

## File
- `RegimeSwitch_v1.mq5` / `.ex5`
- `regime_results.json`
- `OPUS_BUKU_VOLUME_REGIME.md` (jawaban Opus + kutipan buku)
- `run_regime.py`
