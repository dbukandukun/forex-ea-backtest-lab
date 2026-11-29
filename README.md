# Forex EA Backtest Lab (MT5 / XM GOLD.i#)

Kumpulan source EA, harness backtest, `.set`, dan laporan hasil riset EA gold.
Semua angka di sini berasal dari MT5 Strategy Tester **real ticks (`Model=4`)**,
symbol `GOLD.i#`, server `XMGlobal-MT5 5`, window `2025.09.01–2026.08.31`.

## Isi folder
- `*.mq5` — source EA: buatan sendiri + EA gratis (GoldScalperM15 MIT, GoldBreakoutEA MQL5 CodeBase, GDS Renko).
- `*.py` — runner backtest & parser hasil.
- `harness/run_full_window.py` — tester harness (ini generator + log parser).
- `sets/` — semua `.set` UTF-16LE dengan BOM, format native MT5 5-field.
- `*.md` — laporan hasil & ringkasan konsultasi Opus.
- `*.json` — hasil mentah per konfigurasi.

## Hasil ringkas
| EA | /bln | WR | PF | DD |
|---|---:|---:|---:|---:|
| GoldScalperM15 (default M15) | 12,7 | 51,3% | 1,63 | 4,65% |
| GoldBreakoutEA (H4) | 2,25 | 63,0% | 2,67 | 3,21% |
| GoldScalper M5 SL/TP 2 ATR | 70,7 | 67,3% | 1,14 | 4,38% |
| GoldScalper M5 SL/TP 1 ATR | 78,1 | 59,9% | 0,94 | 11,37% |

Detail: `HASIL_PERBANDINGAN_FINAL.md`, `HASIL_GS_M5_ATR.md`.

## Catatan penting
- `GoldScalperM15.mq5` sudah dimodifikasi dengan `InpDailyProfitTargetPct=2.0`: target **+2% dari equity awal hari**, stop entry sampai besok.
- Compile terakhir sukses `0 errors, 0 warnings`.
- EA volume buatan sendiri masih 0–2 trade/tahun (filter terlalu ketat), belum layak dipakai.

## Cara pakai
1. Copy `.mq5` ke `<DataFolder>/MQL5/Experts/`, compile di MetaEditor (F7).
2. Copy `.set` ke `<DataFolder>/MQL5/Profiles/Tester/`.
3. Jalankan: `python3 run_<nama>.py` (butuh `D:\forex project 2\REAL_TICK\run_full_window.py` atau versi di `harness/`).
4. Verifikasi input terbaca di tester log (`InpX=...`) sebelum percaya hasil.

## Jangan
- Jangan pakai deposit $1.000 untuk EA risk-% — lot minimum membuat semua sinyal ke-skip.Pakai $10.000.
- Jangan tulis `.set` sebagai `Key=value` polos — MT5 mengabaikannya.
