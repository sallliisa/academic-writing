### 2.8.1. Kesesuaian Struktur dan Nilai Jawaban
Purpose: Describe structural and value checks for JSON outputs and define the study's exact PASS/FAIL scoring rule.

Ideas:
- Inspecting `JSON` answers covers both generated structure and values.
- Structure encompasses requested attributes, value types, and `array` element ordering.
- In `in-context learning` evaluation, `DataBench` checks whether `output` is valid `JSON` containing required attributes before judging content correctness (cite: Osés Grijalba dkk., 2024).
- `InfiAgent-DABench` uses a specific `format jawaban` so analysis results can be checked automatically; a question counts as successful only when every part of its answer is correct (cite: Hu dkk., 2024).
- In this study, an answer is assigned status `PASS` if its structure and all values match `expected result`; if any part does not match, the answer is graded `FAIL`.

Keep exact: `JSON`, `array`, `in-context learning`, `DataBench`, `output`, `ketepatan`, `InfiAgent-DABench`, `format jawaban`, `PASS`, `expected result`, `FAIL`, `(Osés Grijalba dkk., 2024)`, `(Hu dkk., 2024)`
