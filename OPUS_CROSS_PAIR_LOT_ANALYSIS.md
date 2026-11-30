# Analisa Opus — cross-pair & perbedaan lot

# Analisis GoldScalperM15 lintas-pair

Asumsi yang saya pakai (perlu diverifikasi):
- Kerugian penuh ≈ 1R. Hasil BE/partial diabaikan, jadi distribusi diperlakukan dua titik.
- Semua run "12 bulan" memang 12 bulan.
- Spread/ATR per pair tidak diberikan, jadi biaya hanya bisa dihitung sebagai rumus, bukan angka.

## 1. Validitas perbandingan lintas-pair

PF dalam $ adalah rata-rata tertimbang lot:

PF$ = Σ lᵢ·wᵢ / Σ lⱼ·Lⱼ

- **Invariant** jika lot konstan, atau lot tidak berkorelasi dengan hasil trade.
- **Tidak invariant** jika:
  - **Compounding:** lot ∝ equity. Setelah losing streak lot mengecil, sehingga PF$ bergantung urutan trade (path-dependent).
  - **Pembulatan lot:** min/step lot memecah normalisasi R. Pada $10k dengan risk $300 efeknya kecil.
  - **Sizing berkorelasi dengan outcome:** misalnya ATR tinggi memberi lot kecil, dan rezim ATR tinggi kebetulan lebih sering menang/kalah.
- **WR** invariant total terhadap lot.
- **DD%** path-dependent, tapi setara antar pair karena risk/trade sama (3%).

**Kesimpulan:** risk% sizing justru *adalah* normalisasi R. Perbandingan ini lebih valid daripada fixed lot. Distorsi yang tersisa hanya compounding, dan itu orde kecil dibanding selisih PF 0.36–0.91 vs 1.19.

## 2. WR > 55% tetapi PF < 1

Dari PF = WR·b / (1−WR), payoff ratio implisit:

**b = AW/AL = PF·(1−WR)/WR**

WR breakeven = 1/(1+b).

| Pair | b implisit | WR breakeven | WR aktual | Gap |
|---|---:|---:|---:|---:|
| EURUSD | 0.590 | 62.9% | 60.7% | −2.2 pp |
| USDJPY | 0.623 | 61.6% | 56.2% | −5.4 pp |
| GBPUSD | 0.530 | 65.4% | 57.6% | −7.8 pp |
| AUDUSD | 0.531 | 65.3% | 49.0% | −16 pp |
| EURGBP | 0.612 | 62.0% | 37.0% | −25 pp |
| **GOLD (6 bln)** | **0.380** | **72.5%** | **75.8%** | **+3.3 pp** |

Struktur exit TP 3 ATR / SL 4 ATR memberi b nominal 0.75. BE di 1.5 ATR dan biaya menurunkan b efektif ke 0.38–0.62. Sistem ini butuh WR >60–72% hanya untuk impas, sehingga biaya kecil pun mematikan.

**Expectancy per trade dalam R** (E ≈ Net / (N × $300); sedikit underestimate karena equity menyusut):
- EURUSD −0.008R
- USDJPY −0.017R
- GBPUSD −0.026R
- AUDUSD −0.063R
- GOLD +0.047R

**Biaya dalam R:** c_R = (spread + slippage) / (4·ATR_M3).
- Contoh ilustratif (bukan data): jika ATR M3 EURUSD ≈ 2–3 pip, SL ≈ 8–12 pip, dan spread XM ≈ 1–1.6 pip, maka c_R ≈ 0.1–0.2R per trade.
- Untuk EURUSD, angka itu jauh lebih besar daripada defisit −0.008R. Artinya edge kotor (sebelum biaya) EURUSD mungkin positif, tapi edge bersihnya habis dimakan biaya.
- Ini perlu dikonfirmasi dengan run spread=0 (lihat poin 4).

## 3. Apakah hasil forex "tidak adil"?

Tidak. Perbedaan lot sudah dinetralkan oleh risk%. Yang **tidak** netral adalah biaya dalam satuan R, dan itu exposure riil, bukan artefak.

Yang salah:
- **Desain EA (utama):** payoff b < 1 dengan WR dependen tinggi. Edge-nya spesifik GOLD dan tidak portable. 6 dari 8 pair punya WR < 57% dan PF ≤ 0.80.
- **Desain eksperimen (sekunder):**
  - Window 6 bulan.
  - Tidak ada baseline spread=0.
  - Kontrol GOLD sendiri lemah: N=182, t ≈ 1.06, **tidak signifikan**.
  - Dengan 8 pair yang diuji, tetap ada masalah multiple testing.

**Jawaban: keduanya, dominan EA.**

## 4. Desain eksperimen yang benar

Fixed lot 0.10 **salah**: risiko $ per trade beda puluhan kali antar instrumen. Yang benar:

1. **Fixed risk tanpa compounding:** risk$ = 1% × modal awal, konstan. Ini menghapus path dependence.
2. **Catat R per trade:** Rᵢ = PnLᵢ / risk$ᵢ.
3. **Dua run per pair:** spread=0 dan spread riil + slippage. Selisihnya = biaya dalam R. Run spread=0 = edge sinyal.
4. **Baseline entry acak** dengan exit identik, untuk memisahkan edge entry dari struktur exit.

Metrik:
- E = mean(R), σ = sd(R)
- **LCB95** = E − 1.645·σ/√N. Syarat lolos: > 0.
- **SQN** = √N·E/σ
- **PF_R** = ΣR⁺ / |ΣR⁻|
- **MaxDD_R** = max drawdown dalam R. DD$ per unit risk = MaxDD$ / risk$.
- **Margin biaya** = E_gross − c_R
- Bootstrap 10k resample untuk CI PF dan MaxDD_R.

## 5. Model mana yang terbaik

Kriteria eksplisit:
- t-stat (signifikansi)
- margin biaya (E dalam R)
- N
- DD

| Model | b | E (R) | σ (R) | N/thn | t-stat | Return/DD |
|---|---:|---:|---:|---:|---:|---:|
| GOLD M3 ATR4 R3 | 0.435 | 0.067 | 0.63 | 378 | 2.07 | 3.55 |
| ATR35_TP3 | – | – | – | ? | ? | 4.47 |
| NYAO | 1.670 | 0.148 | 1.32 | 1320 | **≈4.1** | ? |
| M15 default | 1.546 | **0.307** | 1.27 | 152 | **≈3.0** | ? (DD 4.65%) |
| H4 Breakout | 1.571 | 0.619 | 1.24 | 27 | 2.6 | N terlalu kecil |
| GOLD M3, 6 bln | 0.380 | 0.046 | 0.59 | 182 | 1.06 | – |

Penilaian per model:
- **GOLD M3 (ATR4 maupun ATR35):**
  - Margin biaya hanya 0.05–0.07R: tambahan biaya 0.07R per trade sudah membuat impas.
  - PF turun dari 1.26 ke 1.19 di window terbaru.
  - ATR35 adalah tetangga parameter dari optimasi, sehingga rawan overfit. Return/DD 4.47 tanpa N tidak bisa dinilai.
  - Status: **rapuh**.
- **H4 Breakout:**
  - Edge per trade terbesar, tapi N≈27, sehingga CI PF sangat lebar.
  - Status: **belum terbukti**.
- **NYAO:**
  - Bukti statistik terkuat (t≈4), margin biaya 0.15R.
  - DD 24.8% perlu dinormalisasi ke risk/trade.
- **M15 default:**
  - Margin biaya terbesar di antara sampel memadai (0.31R), t≈3, DD 4.65%.
  - Return dan risk% tidak diberikan, jadi DD-nya belum bisa dibandingkan langsung.

**Terbaik: M15 default (robust terhadap biaya), dengan NYAO sebagai pembanding terkuat secara statistik.**

Catatan: kesimpulan pasti "mana paling baik secara risk-adjusted" **tidak bisa** ditarik tanpa:
- net dan risk% M15 dan NYAO,
- jumlah trade ATR35,
- periode yang sama untuk semua model.

## 6. Verdict final

Preset GOLD M3 (risk 3%) **tidak layak jadi produksi utama**:
- tidak signifikan di window terbaru (t≈1.06),
- margin biaya ~0.05R,
- edge-nya tidak portable (0/8 pair).

Kegagalan di forex adalah kegagalan sinyal + payoff, bukan artefak sizing.

**Rekomendasi:**

1. **Re-run semua kandidat** (M15 default, NYAO, GOLD M3, ATR35, H4) di GOLD dengan setup seragam:
   - window identik 24+ bulan,
   - fixed risk 1% tanpa compounding,
   - ekspor R per trade.

   Hitung LCB95, SQN, MaxDD_R. Buang model dengan LCB95 ≤ 0.
2. **Stress test biaya:** jalankan spread=0, riil, dan riil+50%, plus slippage 0.05R. Lolos hanya jika E bersih > 0.05R pada skenario +50%. Diprediksi GOLD M3 gagal; M15 dan NYAO kemungkinan lolos.
3. **Walk-forward plus pengujian H4:**
   - Walk-forward 6×(12 bulan IS / 3 bulan OOS) untuk 2 finalis. Lolos jika OOS PF ≥ 80% dari IS.
   - H4 hanya diteruskan jika N ≥ 100 (perpanjang histori atau tambah instrumen).
   - Turunkan risk ke ≤1% sampai LCB95 terbukti positif. Risk 3% dengan t≈1 berisiko ruin tinggi.
