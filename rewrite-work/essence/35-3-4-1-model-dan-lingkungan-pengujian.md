### 3.4.1. Model dan Lingkungan Pengujian
Purpose: Specify the two evaluated LLM models, their execution environment, invariant configuration settings, and testing workflow diagram.

Before table:
- `Muse Spark 1.3` and `DeepSeek v4 Flash` (`DeepSeek-V4.1-Flash-1017`) run via `OpenCode` on `Cloudflare OS` (cite: `Cloudflare, 2026`).
- Enabling or disabling `konteks bisnis` in testing is configured through `Cloudflare OS` as the agent environment.
- Settings listed in `Tabel 3.8` are held constant across testing with and without `konteks bisnis`.
- `sampling` parameters use the `default` values from each model's `provider`.

<!-- frozen: tabel-3-8 -->

Between table and figure:
- `Gambar 3.2` illustrates the testing workflow for each model and testing condition (with and without `konteks bisnis`), including three repetitions per case.

<!-- frozen: gambar-3-2 -->

Keep exact: `Muse Spark 1.3`, `DeepSeek v4 Flash`, `DeepSeek-V4.1-Flash-1017`, `OpenCode`, `Cloudflare OS`, `(Cloudflare, 2026)`, `konteks bisnis`, `Tabel 3.8`, `sampling`, `default`, `provider`, `Gambar 3.2`, `tiga pengulangan`
