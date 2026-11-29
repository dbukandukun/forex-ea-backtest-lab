# Audit Kuantitatif: GoldScalper M3 vs Target PF 2,0

## 1. Audit edge setelah koreksi multiple-testing

**Metode.** σ per trade tidak tersedia di data, jadi saya turunkan dari angka yang ada. Ini aproksimasi: distribusi dua titik, dan compounding diabaikan. σ sebenarnya harus dihitung dari trade list.

- N = trade/bln × 12
- GL = Net/(PF−1), GW = PF·GL
- AW = GW/(N·WR), AL = GL/(N·(1−WR))
- σ² = WR·AW² + (1−WR)·AL² − μ², dengan μ = Net/N
- Bonferroni m=14, satu sisi α=0,05/14 → **z ≈ 2,69**. Jika RegimeSwitch dihitung 7 tes (m≈20), z ≈ 2,81.

| Peringkat | Konfigurasi | N | μ $/trade | σ | t | LCB (z=2,69) |
|---|---|---:|---:|---:|---:|---:|
| 1 | GDS Renko Bollinger | 422 | 10,41 | 56,7 | 3,77 | **+2,99** |
| 2 | GoldScalper default M15 | 152 | 11,34 | 47,0 | 2,97 | **+1,08** |
| 3 | REST_M15_R3 | 244 | 34,80 | 202,1 | 2,69 | **≈0,0** (batas) |
| 4 | GoldBreakout H4 | 27 | 77,2 | 155,0 | 2,59 | −3,0 |
| 5 | GoldScalper A | 208 | 7,46 | 46,3 | 2,32 | −1,18 |
| 6 | Renko Zones | 428 | 3,11 | 34,3 | 1,88 | −1,35 |
| 7 | **REST_M3_R15** | 868 | 5,64 | 89,2 | 1,86 | **−2,51** |
| 8 | M5 SL2/TP2 | 848 | 1,36 | 21,6 | 1,83 | −0,64 |
| 9 | REST_M5_R3 | 424 | 16,58 | 193,9 | 1,76 | −8,75 |
| 10 | M5 SL1.5/TP1.5 | 898 | 0,57 | 20,4 | 0,84 | negatif |
| 11 | RSI+BBMA M15 | 540 | 0,08 | 4,0 | 0,45 | negatif |
| — | RSI+BBMA M5 | 1536 | −0,25 | 3,16 | **−3,16** | rugi signifikan |
| — | RegimeSwitch, M5 SL1/TP1.5 | — | <0 | — | <0 | gugur |

**Kesimpulan audit:**
- **Renko Bollinger** lolos secara statistik, tetapi DD 75,7% → tidak layak dipakai.
- **GoldScalper default M15** adalah satu-satunya y