# Dari buku mana + Opus: volume explosion, bull/bear/sideways

## Buku yang sudah di-chunk (full-text digest, bukan blurb)
Sumber: `D:\forex project 2\bacaan\PUSTAKA_UTUH\_digest_md\` dan vault `bacaan-pustaka\`.

- **Anna Coulling — A Complete Guide To Volume Price Analysis (2013)**: Bab 4/5/7/9/11. Kutipan kunci: *"There are only two leading indicators... price and volume... explosive combination."* Aturan: breakout dari congestion harus **close jelas di luar box, candle wide spread, volume di atas rata-rata**; volume saat konsolidasi **di bawah rata-rata**; `stopping volume`/climax + test volume rendah; VAP; MTF 30m bias / 15m trading / 5m konfirmasi. Catatan kritis: di MT5 `GOLD.i#` hanya ada **tick volume**, bukan kontrak futures — harus dinormalisasi per jam dan tetap diuji.
- **Al Brooks — Trading Price Action Trends (2011)**: hampir semua breakout gagal dalam 5 bar → entry di **retest**, bukan naked breakout.
- **David Aronson — Evidence-Based Technical Analysis (2007)**: data-mining bias; wajib OOS + hypothesis test.
- **John Person — Candlestick & Pivot Triggers (2006)**: pivot confluence D/W/M sebagai filter lokasi.

## Jawaban Opus (tersimpan)
- `C:\Users\WINDOWS 11\AppData\Local\hermes\cache\scratch\opus_buku_volume.md`
- `C:\Users\WINDOWS 11\AppData\Local\hermes\cache\scratch\opus_buku_volume_lanjutan.md`

Ringkasan:
1. Peringkat: **Brooks (#1)**, Coulling (#2, tapi tick-volume = hipotesis), Person (#3, filter lokasi), Aronson (#4 sebagai strategi, tapi wajib sebagai validator).
2. EA volume-breakout: bias M30 EMA50 naik; congestion M15 16 bar, range ≤2,5 ATR, VR≤0,9; breakout close > boxHigh+0,2ATR, range≥1,3ATR, body≥60%, VR≥1,8; retest ≤5 bar dengan VR≤1,0; entry buy stop; SL di bawah box; TP 50%@1R + BE, sisa min(box height, 3R); time stop 8 bar.
3. Tick volume ≠ true volume; pengganti sah: volume GC futures, atau VR ternormalisasi time-of-day, atau proxy range/ATR.
4. Target lama (PF1,5+WR60%+60–1000/bln+DD<20%) hampir mustahis. Alternatif jujur: PF OOS ≥1,25–1,3, expectancy ≥2× biaya, DD≤20–25%, WR bebas 35–55%, 10–30 trade/bln.
5. Validasi 4-run: IS → OOS → uji hipotesis volume (VR on/off +acak urutan volume 100×) → holdout murni.

## Implementasi pair-matching (sesuai permintaan terakhir)
EA `RegimeSwitch_v1.mq5` mengklasifikasi tiga rezim pada H1:
- **BULL** (`EMA20>EMA50` dan `|EMA20−EMA50|/ATR > 0,8`) → strategi trend pullback (Brooks).
- **BEAR** (kebalikan) → trend pullback short.
- **SIDEWAYS** (strength ≤0,8) → mean-reversion RSI+BBMA (Person/Coulling).

Dijalankan M15 real tick pada 7 pair: `GOLD.i#`, `EURUSD#`, `GBPUSD#`, `AUDUSD#`, `EURJPY#`, `GBPJPY#`, `NZDUSD#`.
Hasil: lihat `HASIL_REGIME_PAIR.md` (dibuat setelah backtest selesai).
