### 4.4.1. Berdasarkan Ketersediaan Konteks Bisnis
Purpose: Report traffic-volume and LHR evaluation results by business-context availability across T2-C1 and T3-C1.

Before table:
- Traffic volume and `LHR` group covers `T2-C1` (weekly summary) and `T3-C1` (monthly trend).
- Results of both cases are compared under `kondisi dengan dan tanpa konteks bisnis`.
- Each condition covers `12` answers from both models, shown in `Tabel 4.6`.

<!-- frozen: tabel-4-6 -->

After table:
- With `konteks bisnis`: all `12` answers obtain `PASS`.
- Without `konteks bisnis`: eight of `12` answers obtain `PASS`, or `66,67%`.
- All four failed answers come from `T3-C1` and do not list all `golongan kendaraan` requested in `*prompt*`.
- On `T2-C1`, total volume, `LHR`, and vehicle-class breakdown across all answers match `*expected result*`.

Keep exact: `volume lalu lintas`, `LHR`, `T2-C1`, `T3-C1`, `kondisi dengan dan tanpa konteks bisnis`, `konteks bisnis`, `12`, `Tabel 4.6`, `PASS`, `66,67%`, `golongan kendaraan`, `*prompt*`, `*expected result*`
