## 3.1. Gambaran Umum Penelitian
Purpose: Present the comparative research design, workflow stages, task-code grouping, and overall answer volume across models and business-context conditions.

Before figure:
- This study uses a quantitative comparative approach to evaluate agent answer correctness (`ketepatan jawaban`) on HKA TROM operational analysis cases.
- Each case contains an analysis question and an answer format specification (`format jawaban`).
- The agent's final answer is delivered in JSON format and evaluated by matching its structure and values against `expected result`.
- Testing runs under two conditions: with vs. without access to business context documents (`konteks bisnis`).
- Under both conditions, Muse Spark 1.3 and DeepSeek v4 Flash use the same cases, data, `tool`, and `prompt`.
- The `expected result` for each case also remains the same and is inaccessible to the agent.
- Research starts by preparing data and `expected result` for 15 cases based on HKA TROM rules.
- Next, prompts and business context documents are constructed: each `prompt` contains an Indonesian question plus JSON answer-format instructions, while business context documents explain the data and analysis rules.
- During answer generation, the agent reads data and produces an answer based on the `prompt`; the answer is then compared against `expected result` to determine `PASS` or `FAIL`.
- During result analysis, both models' success rates are compared between testing with and without `konteks bisnis`; failed answers and differences across three repetitions are also examined.
- `Gambar 3.1` summarizes the five research stages.

<!-- frozen: gambar-3-1 -->

Between figure and table:
- The 15 cases in this study are grouped into nine task types (`jenis tugas`), `T1` through `T9`.
- As an example, code `T1-C2` indicates the second case within task type `T1`.
- Under each testing condition (with and without `konteks bisnis`), each of the two models runs all 15 cases three times -> 45 answers per model per condition -> 90 answers per condition -> 180 answers overall.
- Testing breakdown appears in `Tabel 3.1`.

<!-- frozen: tabel-3-1 -->

Keep exact: `ketepatan jawaban`, `HKA TROM`, `format jawaban`, `JSON`, `expected result`, `konteks bisnis`, `kondisi dengan dan tanpa konteks bisnis`, `Muse Spark 1.3`, `DeepSeek v4 Flash`, `tool`, `prompt`, `15`, `bahasa Indonesia`, `PASS`, `FAIL`, `tingkat keberhasilan`, `tiga pengulangan`, `lima tahap`, `Gambar 3.1`, `jenis tugas`, `T1`, `T9`, `T1-C2`, `45`, `90`, `180`, `Tabel 3.1`
