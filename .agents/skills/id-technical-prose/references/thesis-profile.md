# Thesis writing profile (HKA TROM skripsi)

Project-specific terminology, hierarchy, and formatting rules for this thesis. Load alongside [SKILL.md](../SKILL.md). This file intentionally contains zero source manuscript passages so it remains safe behind the `essence-rewrite` blind wall.

## Canonical terminology

Use one term consistently for each concept. Never swap synonyms for stylistic variety.

| Concept | Use this | Avoid |
| --- | --- | --- |
| Business context docs | `konteks bisnis` | `paket konteks`, bare `konteks` |
| With/without condition | `kondisi dengan dan tanpa konteks bisnis` | `kondisi konteks` |
| Ground-truth answer | `expected result` | `ketentuan jawaban`, `acuan`, `jawaban acuan` |
| Prompt output schema spec | `format jawaban` | `ketentuan jawaban` |
| Data source | `sumber data` | `data sumber` |
| Master data | `data master` | `data induk` |
| Duration rows | `data durasi` or `data` | `sampel`, `catatan` |
| Evaluation task class | `jenis tugas` / `tugas` (`T1`–`T9`) | italicized *task* in body prose |
| Case prompt vs question | `prompt` (full input), `pertanyaan dalam bahasa alami` (question text) | `permintaan`, `permintaan analisis` |
| Agent tool invocation | `tool`, `tool call` | `alat`, `menggunakan alat` |
| Per-report SPM/SLA | `SPM/SLA per laporan` | `SPM/SLA satu kegiatan` |
| Cross-period | `antarperiode` (closed per KBBI/EYD V) | `antar periode` |
| Database schema | `skema HKA TROM` | `skema public` |
| Limits and thresholds | `batas`, `minimal`, `periode sebelumnya`, `evaluasi` | `ambang`, `sedikitnya`, `periode lampau`, `evaluasi otomatis` |
| Task groupings in Bab 4 | Name the specific topic or `kelompok tugas` | undefined `kelompok analisis` or invented `ringkasan` |
| Separate evaluation checks | `menilai secara terpisah ...` | `memisahkan dimensi penilaian ...` |
| Data selection check | `kesesuaian data yang diambil` | `ketepatan pemilihan data` |
| Calculation/status rule check | `kesesuaian perhitungan dan penentuan status` | `penerapan aturan bisnis` (easily confused with the `konteks bisnis` condition) |
| Where an error happened | `letak kesalahannya`, `bagian yang salah` | `sumber kegagalan` |
| Percentage difference | `persen` (English: `percent`) | `poin persentase` (English: `percentage points`) |
| Data-analysis agent | `agen`, `agen dalam menganalisis data` | `agen data` |
| Retail-data questions | `pertanyaan pada data retail` | `pertanyaan retail` |
| Indicator threshold / rule | `batas indikator`, `aturan perhitungannya` | `batas aturan bisnis` |

Rule for English vs Indonesian here: keep English when the Indonesian translation sounds forced or loses engineering meaning (`tool call`, `prompt`, `expected result`, `data master`, `context window`, `JSON`). Use Indonesian when an everyday word is already idiomatic in Indonesian theses (`tugas`, `batas`, `hasil`, `aturan bisnis`).

## Fixed comparison hierarchy

Keep one consistent grouping order whenever reporting or explaining experimental comparisons:

1. **Konteks bisnis** first (dengan konteks bisnis vs tanpa konteks bisnis).
2. **Model** second (Muse Spark 1.3 vs DeepSeek v4 Flash).
3. **Kombinasi konteks bisnis dan model** third (the four cells).

Do not flip top-level order mid-paragraph or between Bab 3 and Bab 4.

## Section scope and first-use rules

- **Define codes before use.** Explain `T[n]` (jenis tugas ke-n) and `T[n]-C[m]` (kasus ke-m pada jenis tugas ke-n) in the Glosarium and on first relevant mention.
- **Ground external or domain names on first mention.** Briefly identify external entities (`Adyen`) and HKA TROM terms (`booth`, `longbooth`) when first introduced in prose.
- **Keep test-case design out of Bab 1.1.** *Latar Belakang* motivates the problem, domain, and research gap; put test-case selection rationale and edge-case elaboration in `3.2.2. Pemilihan Kasus Uji`.
- **Place model comparison at the end of Bab 1.1.** Introduce `Muse Spark 1.3` and `DeepSeek v4 Flash` only in the closing paragraph of *Latar Belakang* after the gap and domain scope are established, framed as checking whether the effect of business context is consistent across models.
- **Keep `1.2. Rumusan Masalah` items crisp.** Write each research question directly without a trailing `Pertanyaan ini melihat/menelaah/memeriksa ...` gloss.
- **Logical order in Bab 2.** Place *Agentic LLM* before *Agentic Business Intelligence*.
- **Strict scope in Bab 2.7 model subsections.** Put only model-specific facts (release, access, context window, documented features) in the Muse Spark 1.3 and DeepSeek v4 Flash subsections. Keep general LLM behavior, context-window mechanics, and thesis comparison setup in parent sections.
- **Bab 3.5.3 describes process, not Bab 4 layout.** Explain how PASS/FAIL rates, failed answers, traces, and repetition consistency are analyzed, rather than describing which tables appear in Bab 4.
- **Bab 5 opener.** Begin Bab 5 with a brief chapter-introductory paragraph before starting `5.1. Kesimpulan`.

## Formatting and punctuation rules

- **No semicolons (`;`)** anywhere in prose.
- **Indonesian `dan` in in-text citations.** Write `(Alpar dan Schulz, 2016)` or `Rumiantsau dan Fokeev (2026)` in prose; reserve `&` for *Daftar Pustaka*. Ground workflow pain-point claims with citations where a source exists.
- **No single-item bullet lists.** When a section has only one point (such as Rumusan Masalah or Tujuan Penelitian), write a normal paragraph.
- **Lead into every list.** Always precede numbered or bulleted lists with a framing sentence or short paragraph; never write bare list items.
- **Numbered lists for thesis points.** Use numbered lists (`1., 2., 3.`) rather than unnumbered bullets for Rumusan Masalah, Tujuan Penelitian, Manfaat, Batasan, Kesimpulan, and Saran, and keep 1-to-1 alignment across `1.2`, `1.3`, and `5.1`.
- **Display equations for formulas and arithmetic.** Put multi-step calculations and formulas in standalone equation blocks rather than inline raw text.
- **Callout boxes for verbatim prompts.** Place verbatim `system prompt` and `SKILL.md` routing excerpts in single-cell markdown tables.
- **Avoid unreferenced config trivia.** Do not list uncommon defaults such as `top_p` or API inspection timestamps unless the analysis depends on them.

## Mechanical enforcement

Run the thesis lint preset on every draft and final check:

```bash
python3 .agents/skills/id-technical-prose/scripts/prose_lint.py <path> \
  --rules .agents/skills/id-technical-prose/references/thesis-rules.json
```
