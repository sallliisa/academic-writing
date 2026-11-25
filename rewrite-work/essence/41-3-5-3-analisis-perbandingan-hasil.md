### 3.5.3. Analisis Perbandingan Hasil
Purpose: Describe the descriptive comparison procedure across business-context conditions, models, and combinations, plus failure inspection and repetition-consistency checks.

Ideas:
- Descriptive analysis is conducted for each task group (`kelompok tugas`) using all answers from the three repetitions.
- Success rate with `konteks bisnis` is compared against success rate without `konteks bisnis`; `PASS` percentage per condition is computed from both models' answers. Example: `T1` has two cases run three times by two models -> 12 answers per condition.
- To compare both models, `PASS` percentage is computed from each model's answers across both conditions (with and without `konteks bisnis`); in `T1`, each model produces 12 answers from two cases run three times per condition.
- Results of each combination of `konteks bisnis` and model are also compared: both models are compared under the same business-context condition, and for each model, results with `konteks bisnis` are compared against results without `konteks bisnis`; in `T1`, each combination covers six answers.
- `FAIL` answers are inspected to find which parts differ from `expected result`.
- The agent `trace` is then read to examine retrieved data, `tool call` results, and calculation steps that produced that answer.
- In several cases, that `trace` is compared with the `trace` from a passing test run on the same case.
- To check consistency, `PASS`/`FAIL` status is compared across the three repetitions for the same case, business-context condition, and model.

Keep exact: `kelompok tugas`, `tiga pengulangan`, `tingkat keberhasilan`, `konteks bisnis`, `PASS`, `FAIL`, `T1`, `12`, `enam`, `expected result`, `trace`, `tool call`, `konsistensi`
