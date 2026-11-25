### 3.2.1. Sumber dan Cakupan Data
Purpose: Describe the HKA TROM operational system, the synthetic test database size and coverage, and the agent's need to filter out-of-scope records.

Before table:
- `HKA TROM` is an operational information system of `HK Aston` for toll road management.
- Its data covers toll-gate (`gerbang`) and toll-section (`ruas tol`) activities, incident handling (`insiden`), and asset condition and maintenance.
- Beyond transaction, traffic, and inspection reports, the system also holds toll revenue data, patrol reports, maintenance schedules, and damage repair progress.
- The research database uses `skema HKA TROM` populated with synthetic data (`data sintetis`).
- The test dataset contains 237 rows across 15 operational tables.
- Those rows cover transaction monitoring reports with duration details, traffic reports and vehicle counts, incident records with handling actions, accident reports, and inspection schedules and results.
- `data master` and configuration store toll section identities, gates, vehicle classes (`golongan kendaraan`), assets, and `SPM/SLA` parameters required for analysis.
- `Tabel 3.2` summarizes the primary data sources (`sumber data`) by operational domain.

<!-- frozen: tabel-3-2 -->

After table:
- The toll section (`ruas`), date, gate (`gerbang`), `shift`, or period stated in each `prompt` determines which data must be analyzed.
- Because the agent can also read data outside that scope, it must select the relevant data before running calculations.

Keep exact: `HKA TROM`, `HK Aston`, `gerbang`, `ruas tol`, `ruas`, `insiden`, `tindakan penanganan`, `inspeksi`, `skema HKA TROM`, `data sintetis`, `237`, `15`, `data master`, `golongan kendaraan`, `SPM/SLA`, `sumber data`, `Tabel 3.2`, `shift`, `prompt`
