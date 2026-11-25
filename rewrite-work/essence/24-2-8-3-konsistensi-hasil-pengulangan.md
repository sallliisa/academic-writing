### 2.8.3. Konsistensi Hasil Pengulangan
Purpose: Reference τ-bench's repeated-run evaluation and define this study's 0/3 to 3/3 repetition consistency metric.

Ideas:
- In `τ-bench`, the same task is run several times to evaluate agent consistency; its main evaluation uses `minimal` three repetitions per task and shows agent success can differ (`dapat berbeda`) across repetitions (cite: Yao dkk., 2025).
- In this study, consistency is observed from the `PASS` count across three repetitions for the same case, same business-context condition (with or without `konteks bisnis`), and same model.
- Results are written as `0/3` to `3/3`: `3/3` means all three repetitions succeeded, whereas `0/3` means all repetitions failed.

Keep exact: `τ-bench`, `minimal`, `PASS`, `konteks bisnis`, `0/3`, `3/3`, `(Yao dkk., 2025)`
