# GoldScalperM15 — MaxTrades 20/hari, Risk 3%, Rest +2% equity/hari

GOLD.i# XM, real tick Model=4, 2025.09.01–2026.08.31, deposit $10.000. Input terverifikasi di log tester: `InpRiskPct=3.0`, `InpMaxTradesPerDay=20`, `InpDailyProfitTargetPct=2.0`. `net == final balance` cocok.

| Varian | TF | Trade | /bln | WR% | PF | Net$ | Final$ | DD% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| REST_M5_R3 | M5 | 424 | 35,33 | **75,94** | 1,21 | +7.027,79 | 17.027,79 | 23,83 |
| REST_M15_R3 | M15 | 244 | 20,33 | 72,13 | **1,43** | +8.489,53 | 18.489,53 | 28,05 |

## Bukti fitur "rest +2% equity"
Tester log mencatat:
- `DAILY_TARGET_RESET` **514×** (satu per hari trading, lebih dari 12 bulan).
- `DAILY_TARGET_HIT` **67×** — contoh: `2026.08.27 12:37:05 DAILY_TARGET_HIT day=238 equity=17481.61 target=17455.86 - rest until tomorrow`.

Artinya aturan "begitu +2% equity, berhenti sampai besok" benar-benar jalan, bukan cuma di source.

## Verdict
- Target terbaru (**10–400 trade/bulan + PF>1 + DD<30%**): **dua-duanya lolos**. M5 35,3/bln, M15 20,3/bln; PF 1,21 / 1,43; DD 23,8% / 28,1%.
- Target lama (**PF>1,5 + 60–1000/bln + DD<20%**): tetap gagal — PF di bawah 1,5 dan DD di atas 20%.
- WR sangat tinggi (72–76%) tapi PF modest karena avg win kecil terhadap avg loss; ini konsekuensi SL/TP ATR yang dipendekkan.
- M15 lebih bersih PF-nya (1,43) tapi DD lebih dalam (28%); M5 lebih dangkal DD-nya (23,8%) dengan PF 1,21.

## Catatan
Risk 1% **tidak dijalankan** sesuai permintaan (ditahan). Semua angka di atas risk 3%.

## File
- `rest_results.json`, `run_rest.py`
- `sets/REST_M5_R3.set`, `sets/REST_M15_R3.set`
- `GoldScalperM15.mq5` (sudah Include `InpDailyProfitTargetPct=2.0`)
