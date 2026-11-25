## 5.1. Kesimpulan
Purpose: Summarize the overall PASS rates, model comparison by task topic, failure breakdown, repetition consistency per case, and scope boundary of the conclusions.

Ideas:
- In testing with `konteks bisnis`, Muse Spark 1.3 and DeepSeek v4 Flash each achieved 45/45 `PASS` (100,00%) in answering HKA TROM operational analysis cases.
- Without `konteks bisnis`, Muse Spark 1.3 achieved 41/45 `PASS` (91,11%), whereas DeepSeek v4 Flash achieved 39/45 `PASS` (86,67%).
- `tingkat keberhasilan` with `konteks bisnis` was higher by 8,89 poin persentase for Muse Spark 1.3 and by 13,33 poin persentase for DeepSeek v4 Flash.
- In testing without `konteks bisnis`, Muse Spark 1.3 obtained two (`dua`) more `PASS` than DeepSeek v4 Flash.
- Without `konteks bisnis`, Muse Spark 1.3 produced more `PASS` on `volume lalu lintas dan LHR` and `SPM/SLA per laporan`, while DeepSeek v4 Flash produced more `PASS` on `insiden dan penyebab kecelakaan`.
- For `durasi transaksi`, `inspeksi aset`, and `SPM/SLA periode dan antarperiode`, all answers achieved `PASS` on both models, both with and without `konteks bisnis`.
- All ten (`sepuluh`) `FAIL` answers came entirely from testing without `konteks bisnis`.
- On `T3-C1`, four (`empat`) answers omitted `Gol. 5`.
- On two (`dua`) answers for `T5-C1`, the frequency of `Kelalaian Pengemudi` was too large and an extra category `Kondisi Jalan` appeared that does not exist in `expected result`, whereas the frequency of `Mengantuk` remained matching (`tetap sesuai`).
- Discrepancies on `T7-C1` and `T7-C2` included three (`tiga`) answers with incorrect `SPM/SLA` status, plus one (`satu`) `T7-C2` answer containing only four (`empat`) of the 20 requested evaluation results.
- All 15 cases achieved 3/3 `PASS` on both models when `konteks bisnis` was available.
- Without `konteks bisnis`, each model achieved 3/3 `PASS` on 12 cases.
- On Muse Spark 1.3 without `konteks bisnis`, `T3-C1` and `T7-C2` each achieved 2/3 `PASS`, while `T5-C1` achieved 1/3 `PASS`, and all three cases had status changing across repetitions (`pengulangan`).
- On DeepSeek v4 Flash without `konteks bisnis`, `T3-C1` always failed with 0/3 `PASS`, while `T7-C1` achieved 2/3 `PASS` and `T7-C2` achieved 1/3 `PASS`.
- Both models had not reached (`belum mencapai`) 3/3 `PASS` on `T3-C1` and `T7-C2`; the one other case not reaching 3/3 `PASS` was `T5-C1` on Muse Spark 1.3 and `T7-C1` on DeepSeek v4 Flash.
- Assessment was conducted on the structure and values of final answers based on `expected result`.
- These conclusions are limited to 15 cases, each run three (`tiga`) times for every model and testing condition.

Keep exact: `konteks bisnis`, `Muse Spark 1.3`, `DeepSeek v4 Flash`, `45/45`, `PASS`, `100,00%`, `HKA TROM`, `41/45`, `91,11%`, `39/45`, `86,67%`, `tingkat keberhasilan`, `8,89 poin persentase`, `13,33 poin persentase`, `volume lalu lintas dan LHR`, `SPM/SLA per laporan`, `insiden dan penyebab kecelakaan`, `durasi transaksi`, `inspeksi aset`, `SPM/SLA periode dan antarperiode`, `antarperiode`, `FAIL`, `T3-C1`, `Gol. 5`, `T5-C1`, `Kelalaian Pengemudi`, `Kondisi Jalan`, `*expected result*`, `Mengantuk`, `T7-C1`, `T7-C2`, `SPM/SLA`, `20`, `15`, `3/3`, `12`, `2/3`, `1/3`, `0/3`, `pengulangan`
