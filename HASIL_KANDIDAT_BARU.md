# Hasil 5 kandidat EA baru — GOLD.i# XM real tick 2025.09–2026.08

Deposit $10.000, Model=4. Semua `net == final balance` terverifikasi. BAKOME gw skip (1 jam/run, belum selesai).

| EA / preset | TF | /bln | WR% | PF | Net$ | DD% | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| **NYAO_DEFAULT** | M5 | 110,7 | 43,0 | 1,26 | +12.956 | **24,8** | paling seimbang |
| NYAO_HIGHRISK | M5 | 106,0 | 43,9 | 1,31 | +29.018 | 45,1 | netbesar, DD gagal |
| YANSTD_L5 | M15 | 11,1 | 55,6 | 1,21 | +6.644 | **205,0** | DD tidak masuk akal |
| YANSTD_G27B | M15 | 10,9 | 55,4 | 1,19 | +6.105 | **222,2** | DD tidak masuk akal |
| ASQ_XAUUSD_M5 | M5 | 36,5 | 33,9 | 0,56 | −555 | 11,0 | rugi |

Baseline kita: `GoldScalperM15 M3 ATR4 risk3%` → 31,5/bln, WR 74,3%, PF 1,26, net +$9.534, DD 26,9%.

## Perbandingan klaim vs lokal
- **NYAO**: lokal PF 1,26 / DD 24,8% (default) — masuk akal, tapi WR cuma 43%.
- **YANSTD** klaim PF 1,42 / WR 62,1% / DD 10,22% → lokal **PF 1,21 / WR 55,6% / DD 205%**. Klaim tidak terulang; DD ekstrem menandakan sizing preset agresif.
- **ASQ** klaim Monte Carlo Sharpe 1,27 → lokal **PF 0,56**, rugi. Tidak terulang.
- **BAKOME** klaim PF 1,82 / WR 68,7% / DD 12,4% — **belum terverifikasi** (run terlalu lama).

## BAKOME (tambahan)
Klaim: PF 1,82 / WR 68,7% / DD 12,4% / 342 trade. Lokal:
- Run 12 bulan (47,8 menit) — **tidak valid**, log tester ke-rotate sehingga parser kebaca EA lain.
- Run ulang 3 bulan (2026.06–2026.08, 89 detik): 10 trade (3,35/bln), WR **40,0%**, PF **0,97**, `final balance $8.986` (net −$1.014 dari deposit $10k). DD dari sequence 4,11% tetapi tidak konsisten dengan final balance → **tidak reliable**.
- Kesimpulan: klaim tidak terulang; PF <1 dan WR 40%. Tidak ada alasan lanjut run 1 jam.

## Kesimpulan
- Tidak ada kandidat baru yang mengalahkan baseline pada kombinasi PF + DD + WR.
- **NYAO_DEFAULT** paling menarik: PF sama (1,26), DD lebih dangkal (24,8%), frekuensi 110/bln — tapi WR 43% (di bawah target 60%).
- **NYAO_HIGHRISK** memberi net terbesar ($29k) tapi DD 45% — tidak layak.
- YANSTD dan ASQ gugur.

## Catatan compile
- BAKOME butuh 3 perbaikan: filling mode dari `SYMBOL_FILLING_MODE`, `SymbolInfoDouble(ASK/BID)` (bukan `m_symbol.Ask()` yang 0 di tester), dan lot sizing via tick value. Setelah itu 0 errors, 2 warnings.
- YANSTD butuh 59 file repo (Modules/, GUI/) sebelum compile sukses.

## File
- `candidate_others_results.json`, `run_candidates_others.py`
- `CANDIDATES/` berisi source + preset
- `candidate_new_results.json` (percobaan BAKOME, di-stop)
