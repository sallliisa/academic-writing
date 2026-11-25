### 3.2.3. Penyusunan Expected Result
Purpose: Explain how ground-truth expected results are derived from HKA TROM business rules and illustrate the calculation step by step using T1-C2.

Before first table:
- `expected result` for each case is calculated from data matching the `prompt` using `HKA TROM` business rules (`aturan bisnis`) and written in `JSON` format.
- The same `expected result` is used across all repetitions and cannot be accessed by the agent.
- `Tabel 3.4` summarizes the business rules used to compute `expected result`.
- Reports are selected by operational date (`tanggal operasional`) falling within the case's date range, inclusive of both start and end dates.
- For `SPM/SLA per laporan` evaluation, reports must additionally match the toll section (`ruas`), gate (`gerbang`), and `shift` schedule specified in the `prompt`.
- Duration data (`data durasi`) is then grouped by lane/booth number (`nomor gardu`) within each report to calculate average duration per `gardu`.

<!-- frozen: tabel-3-4 -->

Between first and second table:
- As an example, `T1-C2` asks for average transaction duration on `Ruas BINSTA` during `25–30 Januari 2030`.
- Calculation uses the transaction report from that section with operational date `27 Januari 2030`.
- That report contains six `booth` duration records (`data durasi`) of `10 detik` each and one `longbooth` duration record of `2 detik`.
- `Tabel 3.5` shows the record counts and their total durations.

<!-- frozen: tabel-3-5 -->

Between second table and first equation:
- In `T1-C2`, total duration `D` is calculated from the six `booth` duration records and one `longbooth` duration record in `Tabel 3.5`.

<!-- frozen: eq-30-3-2-3-penyusunan- -->

Between first and second equation:
- All duration records are `non-null`, so record count used is `n = 7`; average duration `d̄` is calculated by dividing that total duration by the record count.

<!-- frozen: eq-30-3-2-3-penyusunan--2 -->

After second equation:
- The average is rounded to two decimal places (`8,86 detik`) and stored in attribute `average_transaction_duration`.
- The answer object also includes toll section identity, period, and unit (`satuan`).
- `Lampiran 1` contains a summary of `expected result` for all cases plus the complete `prompt` and `expected result` for all tasks (`tugas`) and cases.

Keep exact: `expected result`, `prompt`, `aturan bisnis`, `HKA TROM`, `JSON`, `Tabel 3.4`, `tanggal operasional`, `SPM/SLA per laporan`, `ruas`, `gerbang`, `shift`, `data durasi`, `gardu`, `T1-C2`, `Ruas BINSTA`, `25–30 Januari 2030`, `27 Januari 2030`, `booth`, `longbooth`, `10 detik`, `2 detik`, `Tabel 3.5`, `D`, `non-null`, `n = 7`, `d̄`, `8,86 detik`, `average_transaction_duration`, `tugas`, `Lampiran 1`
