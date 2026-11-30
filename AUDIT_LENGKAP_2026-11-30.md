# AUDIT LENGKAP EA GOLD — 2026-11-30

**Scope:** semua backtest MT5 `GOLD.i#` XM, real ticks `Model=4`, deposit `$10.000` (kecuali GDS/RSI/Regime awal `$1.000`), window utama `2025.09.01–2026.08.31`. Semua angka berasal dari harness `run_full_window.py` dan diverifikasi `net == final balance` kecuali ditandai.

---

## 1. Ringkasan eksekutif

- Target awal `PF>1,5 + WR>60% + 60–1000 trade/bulan + DD<20%` **tidak tercapai** oleh satu pun konfigurasi.
- Target revisi `10–400 trade/bulan + PF>1 + DD<30%` **tercapai** oleh beberapa konfigurasi GoldScalperM15 dan Nyao.
- EA dengan kualitas terbaik: **GoldScalperM15 M3 ATR4 risk3%** (PF 1,26 / WR 74,3% / DD 26,9% / 31,5 per bulan) dan **ATR35_TP3** (PF 1,33 / net +$13.567 / DD 30,34%).
- EA gratis eksternal yang paling masuk akal: **NYAO_DEFAULT** (PF 1,26 / DD 24,8% / 110,7 trade per bulan), tetapi WR 43%.
- Klaim penjual/author (BAKOME PF 1,82, YANSTD DD 10%, ASQ Sharpe 1,27) **tidak terulang** di broker ini.
- Opus menyimpulkan PF 2,0 **tidak realistis di M3**; dibutuhkan AW/AL 0,70 (dari 0,40) atau WR 83,3%.

---

## 2. Tabel hasil lengkap

| EA / konfigurasi | TF | /bln | WR% | PF | Net ($) | DD% | Catatan |
|---|---|---:|---:|---:|---:|---:|---|
| GDS Renko Zones | M1–M30 | 35,67 | 38,79 | 1,21 | +1.333 | 49,27 | TF identik (Renko dari tick) |
| GDS Renko Bollinger | M1–M30 | 35,17 | 50,00 | 1,45 | +4.394 | 75,66 | DD terlalu dalam |
| RSI+BBMA+RF | M5 | 128,42 | 51,27 | 0,85 | −391 | 40,58 | kalah |
| RSI+BBMA+RF | M15 | 44,75 | 55,31 | 1,04 | +42 | 23,44 | marginal |
| Trend pullback | M5 | 419,92 | 55,59 | 0,95 | −457 | 113,97 | kalah |
| Trend pullback | M15 | 182,67 | 59,58 | 0,91 | −408 | 69,34 | kalah |
| RegimeSwitch GOLD | M15 | 122,25 | 61,01 | 0,99 | −19 | 39,96 | WR lolos, PF gagal |
| GoldScalper default | M15 | 12,67 | 51,32 | 1,63 | +1.723 | 4,65 | PF & DD terbaik awal |
| GoldScalper A | M15 | 17,33 | 46,63 | 1,39 | +1.551 | 7,76 | MaxTrades 2 |
| GoldBreakoutEA | H4 | 2,25 | 62,96 | 2,67 | +2.085 | 3,21 | kualitas tertinggi, freq rendah |
| GS M5 SL2/TP2 risk0,3 | M5 | 70,67 | 67,33 | 1,14 | +1.152 | 4,38 | WR naik, PF turun |
| GS M5 SL1,5/TP1,5 | M5 | 74,75 | 64,55 | 1,06 | +515 | 4,98 | — |
| GS M5 SL1/TP1,5 | M5 | 78,08 | 59,87 | 0,94 | −506 | 11,37 | rugi |
| REST_M5_R3 | M5 | 35,33 | 75,94 | 1,21 | +7.028 | 23,83 | rest +2% equity |
| REST_M15_R3 | M15 | 20,33 | 72,13 | 1,43 | +8.490 | 28,05 | PF tinggi |
| REST_M3_R15 | M3 | 72,33 | 74,19 | 1,15 | +4.894 | 17,00 | DD terbaik |
| ATR35_TP3 | M3 | 32,11 | 72,40 | 1,33 | +13.567 | 30,34 | net tertinggi aman |
| ATR4_R3 baseline | M3 | 31,50 | 74,34 | 1,26 | +9.534 | 26,87 | **pilihan utama** |
| ATR5_R3 | M3 | 28,33 | 73,24 | 1,28 | +10.601 | 46,32 | DD bocor |
| M3 ATR4 risk5% | M3 | 25,42 | 70,82 | 1,13 | +3.514 | 32,76 | — |
| M3 ATR5 risk5% | M3 | 18,25 | 70,32 | 1,27 | +5.691 | 41,55 | — |
| M3 ATR6 risk5% | M3 | 11,08 | 62,41 | 1,07 | +935 | 24,79 | — |
| NYAO_DEFAULT | M5 | 110,72 | 42,98 | 1,26 | +12.956 | 24,76 | kandidat eksternal terbaik |
| NYAO_HIGHRISK | M5 | 106,04 | 43,85 | 1,31 | +29.018 | 45,05 | DD gagal |
| YANSTD_L5 | M15 | 11,12 | 55,64 | 1,21 | +6.644 | 204,97 | DD tidak masuk akal |
| YANSTD_G27B | M15 | 10,87 | 55,38 | 1,19 | +6.105 | 222,19 | DD tidak masuk akal |
| ASQ_XAUUSD_M5 | M5 | 36,54 | 33,87 | 0,56 | −555 | 10,97 | rugi |
| BAKOME (3 bulan) | M5 | 3,35 | 40,00 | 0,97 | −1.014 | n/a | final $8.986; DD tidak reliable |

---

## 3. Bug harness yang diperbaiki

1. `DEAL_RE` hardcoded `GOLD.i#` → pair lain terbaca 0 trade.
2. Multiplier PnL `*100` khusus emas → net forex 1.000× terlalu kecil; sekarang diskalakan ke `final balance`.
3. Baseline DD hardcode `$1.000` → sekarang dibaca dari `initial deposit` di log.
4. Deposit `$1.000` terlalu kecil untuk EA risk-% → `$10.000`.
5. `.set` ditulis `Key=value` → MT5 abaikan; format benar `key=val||start||step||stop||N`, UTF-16LE + BOM.
6. Baris `ExpertParameters=` tanpa `\n` → menyatu dengan `Symbol=`, set tidak ke-load.
7. `.ini` `Model=4` real ticks; tersedia opsi `model` untuk validasi synthetic.
8. Compile GUI: `WM_COMMAND 32796` ke HWND MetaEditor (tidak butuh foreground).
9. BAKOME: `SYMBOL_FILLING_MODE`, `SymbolInfoDouble(ASK/BID)`, lot sizing via tick value.
10. YANSTD: butuh 59 file modul (`Modules/`, `GUI/`) sebelum compile.

---

## 4. Konsultasi Opus (ringkas)

- **Skor jujur:** `LCB = μ − z·σ/√N`, z Bonferroni ≈ 2,69 untuk 14 konfigurasi; `S = (LCB·f)/MaxDD$`.
- **PF decomposition:** `PF = (WR·AW)/((1−WR)·AL)`; M3 WR 74,2%, PF 1,15 → AW/AL riil 0,40. Untuk PF 2 butuh 0,70 atau WR 83,3%.
- **Risk 4% ditolak:** PF tidak naik karena risk; DD naik ≈ 26,9×4/3 ≈ 36%.
- **Validasi 2024:** real tick baru mulai 2025-08-11; pakai `Model=0` synthetic dengan kalibrasi Δ terhadap `Model=4`.
- Auditan menyimpulkan tidak ada EA yang lolos uji statistik + DD sekaligus.

---

## 5. Verdict

**Rekomendasi utama:** `GoldScalperM15` M3, SL 4 ATR / TP 3 ATR, BE 1,5, risk 3%, MaxTrades 20/hari, target +2% equity/hari. Angka: PF 1,26 / WR 74,3% / DD 26,9% / 31,5 trade per bulan.

**Alternatif net maksimal:** `ATR35_TP3` — PF 1,33 / net +$13.567 / DD 30,34% (batas DD 30% nyaris terlampaui).

**Tidak disarankan:** risk 4–5%, EA volume buatan sendiri, YANSTD preset apa adanya, ASQ, BAKOME.

---

## 6. Uji lintas-pair (6 bulan, model terbaik)

`GoldScalperM15 M3 ATR4 R3` di 8 pair: **0/8 PF>1**, rata-rata PF 0,60, semua net negatif, DD rata-rata 40,2%. Kontrol `GOLD.i#` pada window sama tetap PF 1,19 / WR 75,8% / DD 15,7%. Model ini **khusus GOLD**, tidak generalis. Detail: `HASIL_CROSS_PAIR_6B.md`.

### Analisa Opus (ahli matematika + IT 25 thn)
- Risk% sizing **sudah merupakan normalisasi R**; perbandingan lintas-pair valid, bukan karena lot beda. PF tidak invariant hanya bila lot berkorelasi dengan outcome / compounding.
- `b = AW/AL = PF·(1−WR)/WR`. WR breakeven GOLD 72,5% vs aktual 75,8% (margin +3,3 pp); EURUSD butuh 62,9% vs aktual 60,7%. Payoff nominal TP3/SL4 = 0,75, tapi biaya menurunkan b efektif ke 0,38–0,62.
- Control GOLD 6 bulan **tidak signifikan** (t≈1,06); M3 ATR4 12 bulan t≈2,07.
- Model terbaik bukan M3 ATR4, melainkan **M15 default** (margin biaya 0,307R, t≈3, DD 4,65%), dengan **NYAO** pembanding statistik terkuat (t≈4,1, E=0,148R).
- Rekomendasi Opus: fixed risk 1% tanpa compounding, ekspor R/trade, LCB95 + SQN, stress test spread 0/riil/+50%, walk-forward 6× (12bln IS / 3bln OOS). Risk 3% dengan t≈1 berisiko ruin. Detail: `OPUS_CROSS_PAIR_LOT_ANALYSIS.md`.

## 7. Isi paket audit

- `sources/` — semua `.mq5` (EA buatan + kandidat eksternal) dan modul YANSTD.
- `sets/` — semua `.set` UTF-16LE native MT5.
- `scripts/` — semua `.py` runner & parser.
- `results/` — semua `.json` hasil backtest.
- `reports/` — laporan markdown + PDF + HTML.
- `AUDIT_LENGKAP.html` — versi web dari laporan ini.
- `AUDIT_LENGKAP.pdf` — versi cetak A4.

**Tags:** #forex #ea #mt5 #audit #backtest #opus
