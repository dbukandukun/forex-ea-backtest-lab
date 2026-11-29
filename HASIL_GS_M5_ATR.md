# GoldScalperM15 TF M5 — turunkan SL/TP ATR

GOLD.i# XM, real tick Model=4, 2025.09.01–2026.08.31, deposit $10.000. Semua profil: `MaxTradesPerDay=5`, `MinDailyATRPct=0`, `RangeEndHour=6`, `StopEntry=true`, news ±5 menit, `EndHour=19`, `RiskPct=0,30%` (0,25% di ATR1). `net == final balance` terverifikasi.

| Profil | SL | TP | Trade | /bln | WR% | PF | Net$ | DD% | Gate 10–400/bln + PF>1 + DD<30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| GS_M5_ATR2 | 2,0 ATR | 2,0 ATR | 848 | 70,67 | **67,33** | **1,14** | +1.151,57 | 4,38 | ✅ lolos (PF>1) |
| GS_M5_ATR15 | 1,5 ATR | 1,5 ATR | 897 | 74,75 | 64,55 | 1,06 | +515,18 | 4,98 | ✅ lolos (tipis) |
| GS_M5_ATR1 | 1,0 ATR | 1,5 ATR | 937 | 78,08 | 59,87 | 0,94 | −505,53 | 11,37 | ❌ PF<1 |

Perbandingan sebelumnya (M15, default ATR SL=4 / no TP):
- Baseline GS15: 12,67/bln, WR 51,32%, PF 1,63, DD 4,65%.
- GS_A (M15, MaxTradesPerDay=2, MinDailyATRPct=1,2, EndHour=19): 17,33/bln, WR 46,63%, PF 1,39, DD 7,76%, net +$1.550,87.

## Kesimpulan
- Menurunkan SL/TP ATR di M5 **berhasil menaikkan frekuensi** dari ~12,7 ke ~71–78 trade/bulan dan WR dari ~51% ke 60–67%.
- Tapi **PF turun** dari 1,63 ke 1,14 → 1,06 → 0,94. Ini persis prediksi Opus: biaya spread dalam satuan R naik saat SL dipendekkan.
- Kalau target sekarang **10–400/bln + PF>1 + DD<30%**, maka **ATR2 dan ATR15 lolos**. Kalau target lama **PF>1,5**, masih gagal semua.
- Titik manis: **ATR2** (PF 1,14, WR 67%, DD 4,38%, 70/bln). ATR1 sudah rugi.

## File
- `gs_m5_atr_results.json`, `run_gs_m5_atr.py`
- Set: `GS_M5_ATR2.set`, `GS_M5_ATR15.set`, `GS_M5_ATR1.set` di `MQL5/Profiles/Tester/`
