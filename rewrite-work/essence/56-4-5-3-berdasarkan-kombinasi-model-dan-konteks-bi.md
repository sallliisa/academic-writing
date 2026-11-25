### 4.5.3. Berdasarkan Kombinasi Model dan Konteks Bisnis
Purpose: Report four-cell results for T4-C1 and T5-C1 and explain the is_accident filtering failure on T5-C1 without business context.

Before Tabel 4.11:
- Comparison of four model and `konteks bisnis` combinations in `Tabel 4.11` covers `T4-C1` and `T5-C1`.
- Each combination produces six answers from three repetitions across both cases.

<!-- frozen: tabel-4-11 -->

Between Tabel 4.11 and Tabel 4.12:
- With `konteks bisnis`, `Muse Spark 1.3` and `DeepSeek v4 Flash` each achieve `6/6` `PASS`.
- Without `konteks bisnis`, `Muse Spark 1.3` achieves `4/6` `PASS` and `DeepSeek v4 Flash` achieves `6/6` `PASS`.
- Two failed answers come from `T5-C1` on the first and third repetitions of `Muse Spark 1.3` without `konteks bisnis`.
- On `T5-C1`, accident cause calculation uses only `insiden` data with `is_accident = true`.
- `total_cause_assignments` = `7` in both failed answers vs. `5` in `*expected result*`.
- `Tabel 4.12` shows the breakdown of differences.

<!-- frozen: tabel-4-12 -->

After Tabel 4.12:
- On the first and third repetitions without `konteks bisnis`, `Muse Spark 1.3` reads data from four `insiden` matching the `ruas` (road section) and date in `*prompt*`.
- One of those `insiden` has `is_accident = false`; its accident report contains `Kelalaian Pengemudi` and `Kondisi Jalan` once each.
- On the third repetition with `konteks bisnis`, `Muse Spark 1.3` reads the rule that only `insiden` data with `is_accident = true` are used to calculate accident causes.
- Agent uses reports from the three `insiden` meeting this condition -> `total_cause_assignments` in its answer = `5`, matching `*expected result*`.

Keep exact: `konteks bisnis`, `Tabel 4.11`, `T4-C1`, `T5-C1`, `Muse Spark 1.3`, `DeepSeek v4 Flash`, `6/6`, `PASS`, `4/6`, `pengulangan pertama`, `pengulangan ketiga`, `insiden`, `is_accident = true`, `total_cause_assignments`, `7`, `5`, `*expected result*`, `Tabel 4.12`, `ruas`, `*prompt*`, `is_accident = false`, `Kelalaian Pengemudi`, `Kondisi Jalan`
