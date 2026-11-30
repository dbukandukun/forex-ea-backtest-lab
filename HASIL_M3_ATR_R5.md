# M3 risk 5% — ATR dinaikkan, WR target 60–75%

GOLD.i# XM, real tick, 2025.09–2026.08, deposit $10k. `MaxTradesPerDay=20`, rest +2% equity, MaxDD guard 50%. Semua `net == final balance`.

| Varian | SL | TP | /bln | WR% | PF | Net$ | DD% | WR 60–75? |
|---|---:|---:|---:|---:|---:|---:|---:|:-:|
| M3_ATR4_R5 | 4 ATR | 3 ATR | 25,42 | 70,82 | 1,13 | +3.513,87 | 32,76 | ✅ |
| **M3_ATR5_R5** | 5 ATR | 4 ATR | 18,25 | 70,32 | **1,27** | **+5.690,57** | 41,55 | ✅ |
| M3_ATR6_R5 | 6 ATR | 5 ATR | 11,08 | 62,41 | 1,07 | +935,16 | 24,79 | ✅ |

## Temuan
- Naikin ATR dari 3/2 → 5/4 **menaikkan PF 1,15 → 1,27** dan net +$4.894 → +$5.691, tapi WR turun tipis 74,2% → 70,3% (masih dalam target lo).
- ATR 6/5 kebablasen: PF jatuh 1,07, net cuma +$935.
- **Risk 5% bikin DD meledak**: 32,8% / 41,6% / 24,8%. Dua dari tiga gagal DD<30%.
- Frekuensi turun 72 → 11–25 trade/bln, tapi masih dalam range 10–400.

## Verdict
- WR target lo (60–75%) **terpenuhi semua**.
- Net terbesar: **ATR5/R5** (+$5.691), tapi DD 41,6% → terlalu berisiko.
- paling aman DD: ATR6/R5 (24,8%), tapi net kecil dan PF 1,07.
- **Risk 5% bukan jalan yang benar** untuk naikin PF; Opus sudah memperingatkan. PF naik tipis, DD naik banyak.
- Calon lanjut: **M3 ATR5 risk 3%** (ekstrapolasi: DD bisa turun ke ~25%, PF tetap ~1,25).

## File
- `m3_atr_r5_results.json`, `run_m3_atr_r5.py`
- `sets/M3_ATR4_R5.set`, `M3_ATR5_R5.set`, `M3_ATR6_R5.set`
