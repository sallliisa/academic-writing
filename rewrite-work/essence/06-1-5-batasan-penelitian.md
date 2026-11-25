## 1.5. Batasan Penelitian
Purpose: Define the five scope boundaries governing test cases, synthetic data, agent data access, business context bundling, and structured-answer evaluation.
Note: Present as five numbered points.

Ideas:
- First limitation -> testing is limited to 15 cases from nine (`sembilan`) HKA TROM operational analysis `jenis tugas`, covering `transaksi`, `lalu lintas`, `insiden`, `inspeksi`, and `SPM/SLA`.
- Second limitation -> 237 rows of synthetic data (`data sintetis`) are used for the test cases and `expected result` calculations, created based on the structure, table relations, configurations, and `aturan bisnis` of HKA TROM.
- Third limitation -> under both testing conditions, the agent can read `sumber data`, `data master`, and configurations through the same service; the agent is not given analytics feature code, `query` used by those features, `dashboard` results, `expected result`, or data already processed into answers for the test cases.
- Fourth limitation -> seven (`tujuh`) `konteks bisnis` documents are available only in the with-`konteks bisnis` condition and are provided together to the agent; the effect of each individual document or rule is not tested separately.
- Fifth limitation -> evaluation compares 180 structured answers from both models against `expected result`, and scoring results are used to compare `tingkat keberhasilan` of both models and observe whether each case's result changes across repetitions (`pengulangan`).

Keep exact: `15`, `sembilan`, `jenis tugas`, `HKA TROM`, `transaksi`, `lalu lintas`, `insiden`, `inspeksi`, `SPM/SLA`, `237`, `data sintetis`, `*expected result*`, `aturan bisnis`, `sumber data`, `data master`, `query`, `dashboard`, `tujuh`, `konteks bisnis`, `180`, `tingkat keberhasilan`, `pengulangan`
