### 3.2.2. Pemilihan Kasus Uji
Purpose: Explain the analytical rationale behind selecting the 15 test cases across T1–T9 and detail the specific data conditions and business rules tested in each task type.

Before table:
- This study uses 15 cases spanning nine task types (`jenis tugas`), `T1` through `T9`.
- Transaction and traffic analyses are chosen to test whether the agent can select appropriate reports, calculate average transaction duration, vehicle volume, or `LHR`, and group outputs by period or vehicle class (`golongan kendaraan`).
- Incident (`insiden`) and inspection (`inspeksi`) analyses require linking information across multiple tables: handling-action data determines incident status, while damaged inspection items must be linked to asset data so the summary identifies the inspected assets.
- `SPM/SLA` evaluation tests applying limits (`batas`) and conditions in business rules (`aturan bisnis`): comparing average transaction duration against indicator limits and checking whether `SLA` applies to that indicator on the analyzed section (`ruas`); testing also covers determining single-period status and comparing status between two periods using evaluation results from multiple reports.
- In `T1`, agent calculates average transaction duration from duration data (`data durasi`) inside reports.
- In `T1-C1`, the count of `data durasi` varies per report and includes `null` duration values -> overall average = total duration across all reports / count of non-null `data durasi`.
- In `T1-C2`, calculation uses both types of transaction duration data in `HKA TROM`, namely `booth` and `longbooth`.
- In `T2`, agent calculates vehicle volume and `LHR` for the period specified in the `prompt`; `LHR` = total vehicle volume / number of calendar days in that period, including days with no reports.
- In `T3`, agent displays monthly volume and `LHR` trends grouped by vehicle class (`golongan kendaraan`), computing `LHR` using the number of days in each respective month.
- In `T4`, agent determines incident status from available handling-action data: an incident is completed (`selesai`) if it has at least one (`minimal`) action record AND the `stage` value on every action record is `100`; `stage` values `50` and `null` are treated as incomplete actions.
- `T4-C1` covers four incidents: one with no action records; one with a single action record of `50`; one with two action records of `100`; and one with two action records of `100` and `null`.
- In `T5`, agent counts how many times each accident cause (`penyebab kecelakaan`) appears in the data; one accident can have multiple causes, and every occurrence is counted including repeated causes.
- In `T6`, agent summarizes the count of damaged inspection items alongside breakdowns by damage category (`kategori kerusakan`), repair priority (`prioritas perbaikan`), and inspected asset; agent must match each item to its inspection and read the asset identity recorded on that inspection schedule (`jadwal inspeksi`).
- In `T6-C1`, inspection items with a damage category are still counted as damaged even if their repair priority is empty.
- In `T7`, agent determines `SPM/SLA` status by comparing each booth/lane's (`gardu`) average duration against indicator limits and checking whether `SLA` applies to each indicator on the analyzed section.
- In `T7-C1`, average durations include values right on the indicator limit and values slightly above the limit; rounding average duration before comparing against the limit can make a slightly exceeding value look equal to the limit.
- In `T7-C2`, `SLA` applies only to the third indicator (`indikator ketiga`), whereas in `T7-C3`, no `SLA` applies.
- In `T8`, agent inspects compliance status of each `SPM/SLA` indicator across all reports to determine status over the period requested in the `prompt`; in `T8-C1`, an indicator is met in one report and unmet in another report.
- In `T9`, agent compares compliance status of each `SPM/SLA` indicator across two periods and classifies each status as unchanged (`tetap`), improved (`membaik`), or worsened (`memburuk`).
- `Tabel 3.3` presents the conditions of each case and the analytical abilities tested.

<!-- frozen: tabel-3-3 -->

Keep exact: `15`, `jenis tugas`, `T1`, `T2`, `T3`, `T4`, `T5`, `T6`, `T7`, `T8`, `T9`, `T1-C1`, `T1-C2`, `T4-C1`, `T6-C1`, `T7-C1`, `T7-C2`, `T7-C3`, `T8-C1`, `LHR`, `golongan kendaraan`, `insiden`, `tindakan penanganan`, `inspeksi`, `SPM/SLA`, `SLA`, `aturan bisnis`, `batas`, `ruas`, `data durasi`, `null`, `non-null`, `HKA TROM`, `booth`, `longbooth`, `prompt`, `minimal`, `stage`, `100`, `50`, `penyebab kecelakaan`, `kategori kerusakan`, `prioritas perbaikan`, `jadwal inspeksi`, `gardu`, `indikator ketiga`, `tetap`, `membaik`, `memburuk`, `Tabel 3.3`
