# Perbandingan final apple-to-apple — GOLD.i# real tick 2025.09–2026.08

Deposit **$10.000** (risk-% EAs butuh ini; $1.000 bikin `Breakout skipped: risk too small for minimum lot`). Model=4 real ticks. Semua `net == final balance` terverifikasi.

| Run | EA | TF | Trade | /bln | WR% | PF | Net$ | DD% | Gate |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| VOL2_RELAX | GoldVolumeBreakout_v2 (retest dilonggarkan) | M15 | 0 | 0 | — | 0 | 0 | 0 | ❌ |
| VOL2_MARKET | GoldVolumeBreakout_v2 (`InpUseRetest=false`) | M15 | 2 | 0,17 | 100 | 999* | +25,55 | 0,00 | ❌ freq |
| GS15_M15 | **GoldScalperM15** (GitHub, MIT) | M15 | 152 | 12,67 | 51,32 | **1,63** | +1.722,98 | **4,65** | ❌ freq/WR, ✅ PF/DD |
| GB_H4 | **GoldBreakoutEA** (MQL5 CodeBase) | H4 | 27 | 2,25 | **62,96** | **2,67** | +2.084,78 | **3,21** | ❌ freq, ✅ PF/WR/DD |

\* PF 999 hanya karena 2 trade keduanya menang — sampel terlalu kecil untuk dipercaya.

## Temuan penting
1. **EA gratis ternyata jalan di broker kita.** Klaim author tidak sepenuhnya ngaco:
   - GoldScalperM15 klaim PF 1,50 / DD 3,7% → lokal **PF 1,63 / DD 4,65%** (mirip).
   - GoldBreakoutEA klaim PF 1,77 / DD 11,38% → lokal **PF 2,67 / DD 3,21%** (lebih bagus, tapi window hanya 12 bulan vs 6,7 tahun).
2. **EA volume buatan kita masih bermasalah.** Mode market akhirnya jalan (log `InpUseRetest=false`, `VOL_MARKET_ENTRY` 2×), tapi cuma 2 trade/tahun — terlalu jarang.
3. Akar masalah "0 semua" sebelumnya **bukan EA**, melainkan 3 bug harness:
   - deposit $1.000 terlalu kecil untuk risk-% + lot minimum;
   - `.set` ditulis `Key=value` tanpa format 5-field MT5 → diabaikan;
   - baris `ExpertParameters=` di `.ini` tidak diakhiri `\n`, jadi menyatu dengan `Symbol=` → diabaikan.

## Verdict
- Kalau targetnya **PF>1 + DD<30%**, dua EA gratis itu **lolos** di data kita.
- Kalau target lama **60–1000 trade/bulan + WR>60% + PF>1,5 + DD<20% secara bersamaan**, tetap **tidak ada yang lolos** (frekuensi GS15 12,7/bln, GB_H4 2,25/bln).
- Pilihan paling realistis: **GoldScalperM15** untuk frekuensi, **GoldBreakoutEA** untuk kualitas (PF/WR/DD).

## File
- `comparison_results.json`, `run_comparison.py`
- `GoldScalperM15.mq5/.ex5`, `GoldBreakoutEA.mq5/.ex5`, `GoldVolumeBreakout_v2.mq5/.ex5`
- `opus_dok_mt5_2026.md` (jawaban Opus soal dokumentasi MT5)
