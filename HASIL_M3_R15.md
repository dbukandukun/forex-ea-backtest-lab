# GoldScalperM15 M3 — risk 1,5%, MaxTrades 20, rest +2% equity

GOLD.i# XM, real tick Model=4, 2025.09.01–2026.08.31, deposit $10.000. Input terverifikasi di log: `InpTF=3`, `InpRiskPct=1.5`, `InpMaxTradesPerDay=20`, `InpDailyProfitTargetPct=2.0`. `net == final balance` cocok. Log mencatat 126× `DAILY_TARGET_HIT` (total kumulatif di file log).

| Varian | TF | Risk | Trade | /bln | WR% | PF | Net$ | DD% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **REST_M3_R15** | M3 | 1,5% | 868 | 72,33 | 74,19 | 1,15 | +4.894,49 | **17,00** |
| REST_M5_R3 | M5 | 3,0% | 424 | 35,33 | 75,94 | 1,21 | +7.027,79 | 23,83 |
| REST_M15_R3 | M15 | 3,0% | 244 | 20,33 | 72,13 | **1,43** | +8.489,53 | 28,05 |

## Temuan
- Turun ke M3 + risk 1,5% **menaikkan frekuensi** ke 72 trade/bln (dari 35 di M5) dan **menurunkan DD ke 17%** (dari 23,8%) — DD kini lolos kriteria <20%.
- Tapi **PF turun ke 1,15** (M5 1,21, M15 1,43). Makin kecil TF, biaya spread per trade makin mahal dalam satuan R — sesuai prediksi Opus.
- WR tetap tinggi 74%, tapi avg win/avg loss menipis.

## Verdict
- Target terbaru (**10–400/bln + PF>1 + DD<30%**): **lolos** (72/bln, PF 1,15, DD 17%).
- Target lama (**PF>1,5 + WR>60% + DD<20%**): WR dan DD lolos, **PF masih gagal**.
- M3 + risk 1,5% = profil **paling dangkal DD-nya**, tapi bukan yang paling efisien. M15 risk 3% tetap PF terbaik (1,43).

## File
- `m3_r15_results.json`, `run_m3_r15.py`
- `sets/REST_M3_R15.set`
