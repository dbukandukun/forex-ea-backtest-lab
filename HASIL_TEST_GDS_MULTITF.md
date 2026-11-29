# Hasil final: GDS Renko Zones & Bollinger 4-Mode — GOLD.i# XM, real ticks

Window 2025.09.01–2026.08.31, deposit $1000, Model=4 (every tick based on real ticks). Gate sekarang **bukan hardcode**: konstanta modul `MIN_TRADES_PER_MONTH=60`, `MAX=1000`, `MIN_PF=1.5`, `MIN_WR=60`, `MAX_DD=20`. Semua Angka di bawah terverifikasi `net == final balance`.

| Run | TF | Trade | /bulan | WR% | PF | Net$ | DD% | Final$ | Lolos gate |
|---|---|---:|---:|---:|---:|---:|---:|---:|:-:|
| GDSZ_M1 | M1 | 428 | 35,67 | 38,79 | 1,21 | +1.332,89 | 49,27 | 2.332,89 | ❌ |
| GDSZ_M5 | M5 | 428 | 35,67 | 38,79 | 1,21 | +1.332,89 | 49,27 | 2.332,89 | ❌ |
| GDSZ_M15 | M15 | 428 | 35,67 | 38,79 | 1,21 | +1.332,89 | 49,27 | 2.332,89 | ❌ |
| GDSZ_M30 | M30 | 428 | 35,67 | 38,79 | 1,21 | +1.332,89 | 49,27 | 2.332,89 | ❌ |
| GDSB_M1 | M1 | 422 | 35,17 | 50,00 | 1,45 | +4.393,78 | 75,66 | 5.393,78 | ❌ |
| GDSB_M5 | M5 | 422 | 35,17 | 50,00 | 1,45 | +4.393,78 | 75,66 | 5.393,78 | ❌ |
| GDSB_M15 | M15 | 422 | 35,17 | 50,00 | 1,45 | +4.393,78 | 75,66 | 5.393,78 | ❌ |
| GDSB_M30 | M30 | 422 | 35,17 | 50,00 | 1,45 | +4.393,78 | 75,66 | 5.393,78 | ❌ |

## Temuan kunci
1. **Multi-TF identik.** Renko dibangun dari tick, host timeframe (M1–M30) hanya jadi penampung chart. Jadi tidak ada gunanya cari TF terbaik untuk EA ini.
2. **Klaim penjual tidak terulang.** GDS mengklaim Bollinger PF 4,22 / WR 65,74% / DD 2,06% di XAUUSD M1 dengan 230 ms delay di broker lain. Di XM GOLD.i# dapat PF 1,45 / WR 50% / DD 75,66%.
3. **DD ekstrem.** Bollinger net +$4.393 terlihat bagus, tapi DD 75,66% — tidak lolos kriteria risiko mana pun.
4. **Gate gagal semua.** Frekuensi 35/bulan < 60; PF < 1,5; WR < 60; DD > 20.

## MM Flip
Repo `Lin-Thet-Zaw/xauusd5mTimeFrameAndDailyTFrame` hanya menyediakan `MM_Flip_Auto_Trade_EA_v3.ex4` (MT4). Tidak ada sumber `.mq5` dan tidak ada terminal MT4 terpasang → **tidak bisa ditest di MT5**. File sudah di-download ke `D:\forex project 2\FREE_EA_TEST\`. Alternatif di repo sama: `Gold Price Flip EA.ex5` (MT5, tanpa sumber) jika user setuju dipakai.

## Catatan ping 5–200 ms
Pertanyaan lanjutan user ("gimana ngatasin ping 5–200 ms") **tidak sempat ditanyakan ke Opus** karena tool call diblokir approval (timeout, bukan error model). Tidak ada jawaban Opus yang dibuat-buat. Dari data kami sendiri saja: Shoot10M5 tetap −$992 pada real tick 5 ms, jadi ping rendah saja tidak menyelamatkan strategi yang sensitif terhadap eksekusi.
