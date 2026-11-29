...ang secara struktur masih layak dioptimasi. Versi turunannya, REST_M3_R15, lolos syarat frekuensi (72.3/bln) dan DD (17%), tetapi **gagal telak di PF** (1.15 vs target 2.0). Edge per trade terlalu tipis, sehingga win rate 74.2% tidak cukup menutup ukuran loss. **Verdict audit: REST_M3_R15 tidak lolos dan tidak layak live dalam bentuk sekarang.**

---

## 2) Dekomposisi PF

Rumus: PF = (WR × AW) / ((1−WR) × AL), sehingga **AW/AL = PF × (1−WR) / WR**.

**Kondisi sekarang (WR 74.2%, PF 1.15):**
- AW/AL = 1.15 × 0.258 / 0.742 = **0.40**
- Turunan dari net +$4894 dan PF 1.15:
  - Gross loss = 4894 / 0.15 ≈ $32.627
  - Gross profit ≈ $37.521
- Jumlah trade: ≈644 win dan ≈224 loss.
- **AW ≈ $58, AL ≈ $146.** Ini rata-rata nominal dan terdistorsi compounding, jadi pakai rasionya saja, bukan dolarnya.

**Yang dibutuhkan untuk PF 2.0:**
- Jika WR tetap 74.2%, AW/AL harus **0.70** (naik sekitar 74%).
- Jika AW/AL tetap 0.40, WR harus **83.3%**. Ini tidak realistis.

**Temuan kunci:** desain TP 2 / SL 3 ATR secara teoretis memberi rasio 0.67. Pada rasio itu, PF 2 hanya butuh WR **75%**, hampir sama dengan WR Anda sekarang. Artinya masalahnya bukan sinyal, tetapi **kebocoran eksekusi**. Rasio riil turun dari 0.67 ke 0.40 karena:
- BE di 1 ATR memotong trade menjadi scratch kecil yang tercatat sebagai win,
- penutupan rest/daily close sebelum TP,
- spread dan slippage.

---

## 3) Tiga profil .set (hipotesis, belum teruji)

**Profil A: target PF 1.5, perbaikan kebocoran di M3**
```
InpTF=M3
InpRiskPct=1.0
InpMaxTradesPerDay=10
InpDailyProfitTargetPct=0
InpSL_ATR=3.0
InpTP_ATR=2.0
InpBE_ATR=0
InpTrail_ATR=0
InpMinConfidence=(naikkan 1 tingkat dari default)
InpMaxSpread=(set ≤ 10% ATR M3 rata-rata)
InpMaxDailyLossPct=3
InpMaxDDPct=18
```
Tujuannya mengembalikan rasio riil mendekati 0.67. Fitur rest +2% dimatikan karena memotong winner.

**Profil B: PF 1.5–2.0, transisi ke M5**
```
InpTF=M5
InpRiskPct=1.0
InpMaxTradesPerDay=8
InpSL_ATR=2.5
InpTP_ATR=2.5
InpBE_ATR=1.5
InpTrailStart_ATR=1.5
InpTrail_ATR=1.0
InpStartHour/InpEndHour=sesi London–NY overlap saja
InpNewsMinsBefore=30
InpNewsMinsAfter=30
InpMaxDDPct=18
```
Dengan rasio 1.0, PF 2 butuh WR **66.7%**.

**Profil C: target PF 2.0, kembali ke M15**
```
InpTF=M15
InpRiskPct=0.75
InpMaxTradesPerDay=5
InpSL_ATR=2.0
InpTP_ATR=3.0
InpBE_ATR=1.5
InpTrailStart_ATR=2.0
InpTrail_ATR=1.0
InpMinDailyATRPct=(naikkan, filter hari sepi)
InpMinConfidence=(tingkat tertinggi yang masih memberi ≥10 trade/bln)
InpMaxLossStreak=4
InpMaxDDPct=18
```
Dengan rasio 1.5, PF 2 butuh WR **57.1%**.

---

## 4) Realistiskah PF 2 di M3 + spread XM?

Ukur sendiri dengan rumus berikut:

**Biaya per trade (dalam satuan ATR) = spread rata-rata XM saat sesi trading / ATR(M3) rata-rata.**

- ATR M3 jauh lebih kecil dari ATR M15, sedangkan spread nominalnya sama. Akibatnya biaya relatif di M3 berlipat.
- Biaya ini memotong AW dan menambah AL sekaligus, sehingga rasio 0.67 sulit dicapai.
- Jika biaya melebihi sekitar 10% ATR, rasio riil hampir pasti tertahan jauh di bawah teori.

**Penilaian saya:** PF 2 di M3 **tidak realistis**. PF sekitar 1.5 mungkin tercapai jika kebocoran BE/rest dihilangkan, tetapi ini harus dibuktikan dengan data. PF 2 jauh lebih masuk akal di M15 (Profil C).

---

## 5) Verdict final

**Dipilih:** **Profil C (M15)** sebagai kandidat utama PF 2.0, dan **Profil A** sebagai eksperimen diagnostik untuk membuktikan bahwa kebocoran adalah penyebab PF rendah.

**Dihentikan:**
- REST_M3_R15 dalam bentuk sekarang.
- Daily profit target / rest +2%, karena memotong winner.
- BE 1 ATR dengan SL 3 ATR, karena kombinasi ini menghasilkan scratch massal.
- Risk 1.5% dan MaxTrades 20/hari.
- Optimasi lanjutan di M3 untuk target PF 2.

---

## 6) Protocol validasi 4-run

Bagi data yang tersedia menjadi **70% IS / 30% OOS**. Gunakan model **"Every tick based on real ticks"** dengan spread riil XM.

1. **Run 1 (IS baseline):** jalankan Profil A dan C tanpa diubah. Catat PF, WR, AW/AL riil, DD, trade/bln, dan persentase trade BE.
2. **Run 2 (IS optimasi terbatas):**
   - Maksimal 3 parameter: SL_ATR, TP_ATR, MinConfidence.
   - Gunakan langkah kasar.
   - Pilih nilai dari **plateau**, bukan puncak tunggal.
3. **Run 3 (OOS buta):** jalankan parameter Run 2 tanpa perubahan apa pun.
4. **Run 4 (OOS stress):** sama dengan Run 3, tetapi spread dinaikkan (misalnya ×1.5) dan ditambah slippage.

**Kriteria lolos (semua wajib):**
- OOS PF ≥ 80% dari IS PF.
- Run 4 PF ≥ 1.5.
- DD ≤ 20% di semua run.
- Frekuensi 10–400 trade/bln.
- Minimal sekitar 100 trade di OOS.
- AW/AL riil OOS tidak turun lebih dari 15% dari IS.

Jika gagal di Run 3 atau Run 4, **jangan kembali mengoptimasi data OOS yang sama.** Ganti hipotesis, lalu ulangi dari Run 1.