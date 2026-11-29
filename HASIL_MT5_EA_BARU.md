# Hasil final MT5 real-tick: GoldRSI_BBMA_RF_v1 + GoldPivotTrend_v1

Symbol `GOLD.i#` (XM), `Model=4` (every tick based on real ticks), 2025.09.01–2026.08.31, deposit $1.000, leverage 1:500. Kedua EA **berhasil dikompilasi** di MetaEditor (`0 errors, 0 warnings`) dan `.set` terverifikasi di log tester. Semua `net == final balance`.

| Run | EA | TF | Trade | /bulan | WR% | PF | Net$ | Final$ | DD% | Gate |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| MR_M5 | GoldRSI_BBMA_RF_v1 | M5 | 1541 | 128,4 | 51,27 | 0,85 | −390,73 | 609,27 | 40,58 | ❌ |
| MR_M15 | GoldRSI_BBMA_RF_v1 | M15 | 537 | 44,8 | 55,31 | 1,04 | +41,90 | 1041,90 | 23,44 | ❌ |
| TR_M5 | GoldPivotTrend_v1 | M5 | 5039 | 419,9 | 55,59 | 0,95 | −457,27 | 542,73 | 113,97 | ❌ |
| TR_M15 | GoldPivotTrend_v1 | M15 | 2192 | 182,7 | 59,58 | 0,91 | −407,83 | 592,17 | 69,34 | ❌ |

Gate: 60–1000 trade/bulan, PF > 1,5, WR > 60%, DD < 20%.

## Catatan
- Input terbaca benar: `InpRSILow=30.0`, `InpRSIHigh=70.0`, `InpRFMax=0.8`, `InpSL_ATR=1.0`, `InpTP_ATR=1.2`, `InpATRSL=1.5`, `InpRR=1.2`.
- `inputs_match: null` bukan error: parser tidak punya expected-input map untuk EA baru; input diverifikasi manual dari log tester.
- TR_M15 nyaris WR 60% (59,58%) tapi PF 0,91 dan DD 69% — tetap gagal.
- MR_M15 satu-satunya yang net positif, tapi PF 1,04, freq 44,8/bln, DD 23,4%.

## Verdict
**Tidak ada satu pun kombinasi yang lolos.** Hasil ini mengonfirmasi backtest Python sebelumnya: RSI+BBMA+RF dan trend-pullback tidak punya edge bersih di GOLD.i# XM setelah biaya/slippage real tick.

## File
- `GoldRSI_BBMA_RF_v1.mq5` / `.ex5`
- `GoldPivotTrend_v1.mq5` / `.ex5`
- `GoldRSI_MR.set`, `GoldPivotTrend.set`
- `gold_eas_mt5_results.json`
- `run_gold_eas.py`
