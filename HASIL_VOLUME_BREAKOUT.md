# GoldVolumeBreakout_v1 — hasil backtest 7 pair (real tick M15)

EA `GoldVolumeBreakout_v1.ex5` compile sukses (`0 errors, 0 warnings`) setelah 4 perbaikan MQL5. Log tester berisi marker `VOL_SETUP`, `VOL_RETEST`, `VOL_GUARD` — artinya kode benar-benar jalan, bukan gagal load.

Window: 2025.09.01–2026.08.31, `GOLD.i#` + 6 forex `#`, M15, `Model=4`, deposit $1.000.

| Pair | Setup terdeteksi | Trade | PF | Net | DD |
|---|---:|---:|---:|---:|---:|
| GOLD.i# | 2 | 0 | 0 | 0 | 0 |
| EURUSD# | 1 | 0 | 0 | 0 | 0 |
| GBPUSD# | 2 | 0 | 0 | 0 | 0 |
| AUDUSD# | 2 | 0 | 0 | 0 | 0 |
| EURJPY# | 0 | 0 | 0 | 0 | 0 |
| GBPJPY# | 1 | 0 | 0 | 0 | 0 |
| NZDUSD# | 3 | 0 | 0 | 0 | 0 |

## Kenapa 0 trade (bukan bug order)
Contoh debug log GOLD 2026-06-05 (bear setup):
- box `4475.83 / 4458.59`, breakout VR 2,16 → setup aktif.
- 5 bar berikutnya: `VOL_RETEST ok=false`, VR masih 1,87–2,49, close `4406–4389` — **harga lari terus ke bawah, tidak pernah kembali ke zona box ±0,25 ATR**.
Contoh GOLD 2026-08-19 (bull setup): box `4374.09 / 4353.37`, close setelah breakout `4438–4460`, VR 1,78–2,16 — juga lari ke atas, tidak retest.

Jadi filter `VR retest ≤1,0` + zona retest sempit menggugurkan semua setup. Ini konsisten dengan peringatan Opus: di spot/MT5 tick volume tetap tinggi saat momentum, dan Brooks bilang kebanyakan breakout gagal/atau malah lari tanpa retest.

## Verdict
- EA volume **tidak menghasilkan satu pun order** di 7 pair dalam 12 bulan.
- Ini bukan hasil "netral": karena 0 trade, tidak ada bukti edge — desain terlalu ketat.
- Tidak ada alasan untuk mengklaim EA ini profitable.

## Perbandingan dengan EA gratis
Klaim EA gratis terbaik (GoldScalperM15 PF1,50 DD3,7%; Gold Breakout H4 PF1,77 DD11,38%) tetap **klaim penulis**, belum direproduksi di `GOLD.i#` XM. Detail di `PERBANDINGAN_EA_GRATIS_PROVEN.md`.

## Opsi lanjut (belum dijalankan)
1. Longgarkan retest: VR ≤1,5 dan zona ±0,5 ATR, atau terima entry market di close breakout (mengabaikan aturan Brooks).
2. Uji versi "breakoutonly" tanpa syarat retest untuk melihat apakah ada edge kasar di data kita.
3. Download + compile `GoldScalperM15` dan `Gold Breakout EA H4`, lalu jalankan lewat harness yang sama supaya perbandingan apple-to-apple.
