## 4.9. Interpretasi Hasil
Purpose: Synthesize overall test outcomes across business context, models, task topics, failure mechanisms, repetition stability, and study limitations.

Ideas:
- Overall, 170 of 180 agent answers match `*expected result*` and achieve `PASS`.
- Tests with `konteks bisnis` yield `90/90` `PASS`, whereas tests without `konteks bisnis` yield `80/90` `PASS` and 10 `FAIL`; each condition covers 45 answers from each model.
- With `konteks bisnis`, `Muse Spark 1.3` and `DeepSeek v4 Flash` each achieve `45/45` `PASS` (`100,00%`).
- Without `konteks bisnis`, `Muse Spark 1.3` achieves `41/45` `PASS` (`91,11%`), whereas `DeepSeek v4 Flash` achieves `39/45` `PASS` (`86,67%`).
- On the tested cases (`pada kasus yang diuji`), both models achieve more `PASS` results when given `konteks bisnis`.
- Without `konteks bisnis`, `Muse Spark 1.3` achieves more `PASS` than `DeepSeek v4 Flash` on `volume lalu lintas dan LHR` and on `SPM/SLA per laporan`.
- Without `konteks bisnis`, `DeepSeek v4 Flash` achieves more `PASS` on `insiden dan penyebab kecelakaan`.
- On `durasi transaksi`, `inspeksi aset`, and `SPM/SLA periode dan antarperiode`, all answers achieve `PASS` across all four combinations.
- Answer completeness (`kelengkapan jawaban`) also determines evaluation results (`hasil evaluasi`).
- Values listed in the failing `T3-C1` answers and in one `T7-C2` answer match `*expected result*`, yet those answers are graded `FAIL` because vehicle-class details (`rincian golongan kendaraan`) on `T3-C1` and indicator evaluations (`evaluasi indikator`) on `T7-C2` are incomplete.
- As an example on `T5-C1`, the agent included incidents (`insiden`) with `is_accident = false` in the accident-cause calculation (`perhitungan penyebab kecelakaan`) even though those incidents should have been excluded -> `total_cause_assignments` in the answer became `7`, whereas the value in `*expected result*` is `5`.
- As an example on `T7-C1`, the agent compared an already-rounded average duration (`rata-rata durasi yang sudah dibulatkan`) against the indicator limit (`batas indikator`) -> a toll booth (`gardu`) with an average duration above the limit was declared to meet `SPM/SLA`.
- With `konteks bisnis`, both models achieve `15/15` `PASS` on every repetition.
- Without `konteks bisnis`, `Muse Spark 1.3` achieves `14/15`, `13/15`, and `14/15` `PASS`, whereas `DeepSeek v4 Flash` achieves `13/15` `PASS` on each repetition.
- On `DeepSeek v4 Flash` without `konteks bisnis`, the `PASS` count stays `13/15` on every repetition: `T3-C1` gets `FAIL` on all three repetitions, while the one other failing case changes by repetition (`T7-C2` gets `FAIL` on the first and third repetitions, whereas `T7-C1` gets `FAIL` on the second repetition).
- Per-case and per-repetition result recaps are presented in `Tabel L1.2` and `Tabel L1.3` in `Lampiran 1`.
- Without `konteks bisnis`, `Muse Spark 1.3` always gets `PASS` on 12 cases, has status changing between `PASS` and `FAIL` on 3 cases, and has 0 cases that always `FAIL`.
- Without `konteks bisnis`, `DeepSeek v4 Flash` has 12 cases always `PASS`, 2 cases with changing status, and 1 case always `FAIL`.
- With `konteks bisnis`, all 15 cases always `PASS` on both models.
- These test results are limited to 15 cases with 3 repetitions per combination.
- The 7 `konteks bisnis` documents (`tujuh dokumen konteks bisnis`) were tested together -> differences in results cannot yet be attributed to any single specific document.
- A `PASS` grade indicates that an answer matches `*expected result*`, while whether those answers help users make operational decisions (`keputusan operasional`) has not yet been evaluated.

Keep exact: `170`, `180`, `*expected result*`, `PASS`, `FAIL`, `konteks bisnis`, `90/90`, `80/90`, `45`, `Muse Spark 1.3`, `DeepSeek v4 Flash`, `45/45`, `100,00%`, `41/45`, `91,11%`, `39/45`, `86,67%`, `volume lalu lintas`, `LHR`, `SPM/SLA per laporan`, `insiden`, `penyebab kecelakaan`, `durasi transaksi`, `inspeksi aset`, `SPM/SLA periode dan antarperiode`, `kelengkapan jawaban`, `hasil evaluasi`, `T3-C1`, `T7-C2`, `golongan kendaraan`, `evaluasi indikator`, `T5-C1`, `is_accident = false`, `total_cause_assignments`, `7`, `5`, `T7-C1`, `rata-rata durasi`, `batas indikator`, `gardu`, `SPM/SLA`, `15/15`, `14/15`, `13/15`, `pengulangan pertama`, `pengulangan kedua`, `pengulangan ketiga`, `Tabel L1.2`, `Tabel L1.3`, `Lampiran 1`, `12`, `15`, `tujuh dokumen konteks bisnis`, `keputusan operasional`
