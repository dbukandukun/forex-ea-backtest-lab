# RSI + BBMA + Range Filter — test M5 vs M15 (data gold asli)

Sumber: `XAUUSD_m5_2020_2026.csv` (99.857 bar) dan `XAUUSD_m15_2020_2026.csv` (33.289 bar), keduanya **2025-03-17 → 2026-08-13**. Biaya spread dari file. 243 kombinasi parameter dicari di 70% pertama, pemenang dicek di 30% terakhir. Logika: RSI + Bollinger + MA(20/50) + Range Filter `|EMA20−EMA50|/ATR ≤ RF`, SL/TP dinamis dari ATR & lebar band.

## Hasil OOS (30% data terakhir, tidak dipakai saat optimasi)

| TF | Trade/bln | WR | PF | Net$ | DD$ | Lolos target? |
|---|---:|---:|---:|---:|---:|---|
| **M5** | 69,5 | 47,6% | 1,017 | +6.158 | 22.001 | ❌ PF/WR/DD |
| **M15** | 26,2 | 48,4% | 1,170 | +38.749 | 35.212 | ❌ WR/freq/DD |

Parameter terbaik identik di kedua TF: RSI 30/70, SL 1,0×ATR, TP 1,2×ATR, RF 0,8. Konsistensi parameter bagus, tapi **edge-nya tidak cukup**.

## Verdict
- M15 lebih baik PF-nya (1,17 vs 1,02), tapi frekuensinya cuma 26 trade/bulan — di bawah batas 60.
- M5 frekuensinya masuk target (69,5/bln), tapi PF-nya nyaris 1,0 — biaya saja hampir menghabiskan keunggulan.
- Keduanya gagal WR >60% dan DD <20%.
- Menambah MA + Range Filter **tidak mengubah kesimpulan** dari eksperimen MR sebelumnya:WR ≈47–48%, bukan 60%.

## File
- `GoldRSI_BBMA_RF_v1.mq5` — EA (belum dikompilasi; approval MetaEditor masih diblokir).
- `backtest_rsi_bbma_rf.py` — simulator.
- `M5_rsi_bbma_rf.json`, `M15_rsi_bbma_rf.json` — hasil grid lengkap.
