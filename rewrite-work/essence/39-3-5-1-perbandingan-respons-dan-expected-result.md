### 3.5.1. Perbandingan Respons dan *Expected Result*
Purpose: Define exact structural and numeric matching criteria for PASS/FAIL grading and walk through a PASS/FAIL example on T5-C1.

Before table:
- An answer is graded `PASS` if it is valid `JSON` and its entire structure and values match `expected result`.
- Matching checks all attributes, values, and `array` element order; property order inside `JSON` does not affect grading.
- Numbers are compared by value with no additional tolerance -> e.g., `10` and `10.0` count as equal.
- `Tabel 3.10` shows an example of `PASS` and `FAIL` grading on two agent answers for case `T5-C1` concerning accident-cause (`penyebab kecelakaan`) distribution on `Ruas PEKBANG` during `April 2030`.

<!-- frozen: tabel-3-10 -->

After table:
- `Jawaban A` is graded `PASS` because all attributes and values match `expected result`.
- In `Jawaban B`, `assignment_count` for `cause_id` `50` is `2`, whereas expected value is `1`.
- `Jawaban B` also adds an object with `cause_id` `51` to the `causes` `array`.
- `total_cause_assignments` in `Jawaban B` is `7`, whereas `expected result` has `5`.
- Those discrepancies cause `Jawaban B` to be graded `FAIL`.

Keep exact: `PASS`, `FAIL`, `JSON`, `expected result`, `array`, `10`, `10.0`, `Tabel 3.10`, `T5-C1`, `penyebab kecelakaan`, `Ruas PEKBANG`, `April 2030`, `Jawaban A`, `Jawaban B`, `assignment_count`, `cause_id`, `50`, `2`, `1`, `51`, `causes`, `total_cause_assignments`, `7`, `5`
