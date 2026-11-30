# Cross-pair 8 mata uang — model terbaik, 6 bulan real tick

Model: `GoldScalperM15.ex5` + preset `M3_ATR4_R3.set` (konfigurasi terbaik di GOLD).
Window: **2026.03.01–2026.08.31**, `Model=4` real ticks, deposit `$10.000`, timeframe `M3`.
Semua hasil terverifikasi `net == final balance`.

| Pair | Trade | /bln | WR% | PF | Net ($) | DD% |
|---|---:|---:|---:|---:|---:|---:|
| EURUSD# | 455 | 75,7 | 60,66 | 0,91 | −1.067 | 20,82 |
| GBPUSD# | 415 | 69,0 | 57,59 | 0,72 | −3.198 | 32,67 |
| USDJPY# | 386 | 64,2 | 56,22 | 0,80 | −2.004 | 29,95 |
| AUDUSD# | 292 | 48,6 | 48,97 | 0,51 | −5.509 | 56,66 |
| NZDUSD# | 224 | 37,3 | 46,43 | 0,49 | −4.750 | 51,52 |
| EURJPY# | 356 | 59,2 | 50,84 | 0,50 | −4.458 | 45,44 |
| GBPJPY# | 378 | 62,9 | 51,06 | 0,53 | −5.076 | 53,64 |
| EURGBP# | 243 | 40,4 | 37,04 | 0,36 | −4.006 | 41,38 |
| **GOLD.i# (kontrol)** | 182 | 30,3 | 75,82 | **1,19** | **+2.590** | **15,74** |

## Verdict

- **0/8 pair** lolos PF > 1. Rata-rata PF 0,60; semua net negatif.
- WR EURUSD/GBPUSD/USDJPY di atas 55%, tapi PF tetap <1 → `AW/AL` terlalu kecil; spread + slippage memakan edge saat SL/TP ATR dipakai ke pair dengan volatilitas lebih rendah.
- DD rata-rata 40,2%; AUDUSD, NZDUSD, EURJPY, GBPJPY, EURGBP semuanya >40%.
- Kontrol GOLD pada window yang sama tetap positif (PF 1,19 / WR 75,8% / DD 15,7%).

**Kesimpulan:** konfigurasi ini **khusus GOLD**, bukan model generalis. Jangan dipakai ke pair lain tanpa re-optimasi SL/TP dan filter sesi. Tidak ada bukti edge lintas-pair.

File mentah: `cross_pairs_6m_results.json`.
