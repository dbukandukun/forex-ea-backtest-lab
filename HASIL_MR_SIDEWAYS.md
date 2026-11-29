# GoldRangeMR_v1 — MR/sideways dengan SL/TP dinamis

## Yang dibuat
- `GoldPivotTrend_v1.mq5` (trend) sebelumnya, dan sekarang **`GoldRangeMR_v1.mq5`** (mean-reversion/sideways).
- SL/TP **bisa berubah-ubah** tiap entry, dirumuskan:
  - `slDist = max(ATR × InpSL_ATR, (BBupper − BBlower) × 0.20)`
  - `tpDist = min(ATR × InpTP_ATR, (BBupper − BBlower) × 0.50)`
  - plus breakeven & trailing ATR setelah profit.
- Filter sideways: `|EMA20 − EMA50| / ATR ≤ InpFlatRatio`.
- Entry: close < lower BB + RSI < low → buy; close > upper BB + RSI > high → sell.
- Tidak ada grid/martingale.

## Data nyata yang dipakai
`D:\forex project 2\00_DATA_RAW\XAUUSD_m5_2020_2026.csv`
- 99.857 bar M5, **2025-03-17 → 2026-08-13** (nama file menyesatkan, tidak ada data 2020).
- Biaya: spread dari kolom file (≈16–20 poin) dikonversi ke harga.
- Split: 70% in-sample, 30% out-of-sample. 243 kombinasi parameter diuji di IS, pemenangnya dievaluasi di OOS.
- Simulator tanpa trailing (konservatif), lot 0,01 tetap.

## Hasil terbaik (IS → OOS)
| | Trade | /bulan | WR | PF | Net$ | DD$ |
|---|---:|---:|---:|---:|---:|---:|
| IS | 796 | 67,3 | 46,7% | 1,029 | +6.484,94 | 22.001,50 |
| **OOS** | **1.173** | **69,5** | **47,6%** | **1,017** | **+6.157,68** | **22.001,50** |

Parameter pemenang: RSI low 30, RSI high 70, SL 1,0×ATR, TP 1,2×ATR, flat ratio 0,8.

## Verdict jujur
- ❌ WR 47,6% < 60%
- ❌ PF 1,017 < 1,5
- ❌ DD $22.001 ( dengan deposit $1.000 berarti ~2.200% )
- ✅ frekuensi 69,5/bulan masuk rentang 60–1000

Kesimpulan: **MR/sideways dengan SL/TP dinamis bisa dibuat, tapi tidak memenuhi target lo.** Hampir semua kombinasi kalah setelah biaya; yang paling bagus pun cuma PF ~1,02. Ini konsisten dengan temuan Opus: WR tinggi + PF tinggi tidak bisa didapat dengan menggeser SL/TP saja kalau edge entry-nya tidak ada.

## File
- `GoldRangeMR_v1.mq5` — sumber EA (belum dikompilasi: approval tool compile masih diblokir).
- `backtest_mr.py` — simulator Python, bias dijaga: IS/OOS + biaya spread.
- `mr_backtest_results.json` — seluruh hasil grid.
