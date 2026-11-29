# Perbandingan EA gold GRATIS yang klaim PF>1 & DD<30%

Riset: GitHub / MQL5 CodeBase / MyFxBook, divalidasi ulang dengan web_extract. Angka di bawah adalah **klaim penulis/sinyal**, bukan hasil test lokal kita.

| EA | Sumber | PF | DD | WR | Trade/Periode | Status bukti | Catatan kritis |
|---|---|---:|---:|---:|---|---|---|
| **GoldScalperM15** (Kla1524) | github.com/Kla1524/GoldScalperM15 | 1,50 (real tick), 1,54 (validasi) | 3,7% | tidak diumumkan | 227, Okt 2024–Okt 2026 | author backtest (MIT, gratis) | Punya dev/validation split + Monte Carlo; forward demo mulai Okt 2026 belum selesai; WR tidak dipublikasikan. |
| **Gold Breakout EA H4** (RanaAli878) | mql5.com/en/code/77691 | 1,77 | 11,38% equity | 46,97% | 198, 2020-01→2026-09 | author backtest (gratis) | Turtle breakout, 1% risk, random delay, swap termasuk; 2021 −2,9%; 6/7 tahun hijau; 2026 real-tick 15 trade PF 2,02 DD 2,89%; **tidak ada live**. |
| YANSTD Institutional SMC Scalper | github.com/yanstd888/institutional-smc-scalper-mt5 | 1,42 | 10,22% (tabel lain 11,29%) | 62,1% (tabel lain 50,17%) | 1.353, 2020–2026 | klaim README (MIT, gratis) | Angka bertabrakan di halaman yang sama; hanya screenshot; no live track. |
| XAUUSD Trend-Following (maker-tung) | github.com/maker-tung/xauusd-trend-follow | ~1,17 | 6,22% | 25,8% | ~1.354, 2022–2026 | author backtest (CC BY-NC) | HTML report lengkap, 100% real ticks; edge dari RR ~4,8:1; long-only; no live. |
| BAKOME Ultimate ICT Gold Scalper | github.com/BAKOME-Hub/BAKOMEGoldScalper | 1,82 | 12,4% | 68,7% | 342, 2024–2025 | klaim README (MIT, gratis) | Tidak ada file report/broker; angka identik dipakai ulang di repo lain sebagai "live signal" tanpa link → tidak reliability. |
| Vilona Basic Gold | github.com/DIRJEN-BOT/mt5-gold-trading-ea | 1,15 | 12,9% | 63% | 346, periode tidak disebut | klaim README (gratis) | Tanpa periode/broker/settings; repo yang sama jual Pro PF1,99. |
| Stable Gold EA Real Set_1 | myfxbook.com/members/stablefxrobots/.../12030155 | 1,39 | 22,37% | 61% YTD | 661 YTD, sejak Apr 2026 | **verified live signal** (EA berbayar) | Bulan terakhir **−7,48%**; DD melebar dari iklan 8,82% → 22,37%; track record pendek, leverage 1:500. |
| Gold_XAUUSD_AI_BOT | myfxbook.com/members/GOLD_PROFIT_BOT/.../11799285 | **0,90** | **99,96%** | 61% | 10.893 | **verified live — Blow up** | DATA TERBARU: balance USC0,07, YTD −99,90%, PF 0,90. Klaim lama PF2,23/DD4,29% sudah kedaluwarsa. |

## Jawaban atas pertanyaan user
"Masa dari sekian banyak EA nggak ada yang untung terus DD<30%?"
- Ada **klaim** yang masuk kriteria (7 dari 8 tabel), tapi **tidak ada yang benar-benar proven** secara independen dan jangka panjang.
- Dua research lead paling serius: **GoldScalperM15** (metodologi dev/validation + Monte Carlo, tapi WR tidak dibuka) dan **Gold Breakout EA H4** (laporan lengkap + jujur soal tahun negatif).
- Contoh nyata bahaya klaim: `Gold_XAUUSD_AI_BOT` dulu terlihat PF 2,23 / DD 4,29%, sekarang **blow up PF 0,90 / DD 99,96%**.

## Perbandingan dengan hasil lokal kita
- EA buatan kita: PF maksimal 1,04 (MR_M15), WR maksimal 61,01% (GOLD regime), DD minimum 13,3% (EURUSD regime). Semua gagal gate.
- Klaim EA gratis di atas PF 1,15–1,82 dengan DD 11–12%. Karena beda broker/symbol/window, ini **harus diuji ulang di GOLD.i# MI workspace kita** sebelum dipercaya.

## Status EA volume-breakout kita
`GoldVolumeBreakout_v1.mq5` sudah ditulis sesuai desain Opus (tick-volume ternormalisasi per jam, box 16 bar, breakout VR≥1,8, entry di retest VR≤1,0, partial@1R + time stop). **Compile diblokir approval tool**, jadi belum ada `.ex5` dan belum ada backtest. Tidak ada jalur alternatif yang dipakai.
