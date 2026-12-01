---
name: id-technical-prose
description: Draft, rewrite, or cut-audit Indonesian technical and academic prose so it reads like an Indonesian engineer rather than translated AI output. Use when writing Indonesian thesis chapters, papers, or technical reports, realizing Indonesian drafts in essence-rewrite, or running a substantive cut-and-clarity pass on existing drafts.
---

# Indonesian technical prose

Write formal Indonesian technical prose as an Indonesian engineer explaining their system and experiment plainly to a technical colleague. Use direct everyday Indonesian, keep established English engineering terms, and make every sentence earn its place.

When working on a specific manuscript, load its project profile for canonical glossary terms, hierarchy, and extra lint rules. For this workspace, read [thesis-profile.md](references/thesis-profile.md). Neither this skill nor the profile contains source manuscript prose, so both are safe behind the `essence-rewrite` blind wall.

## Core writing principles

Apply all five principles during drafting (Mode 1) and auditing (Mode 2).

### 1. Earn every sentence

State what the reader needs to understand the problem, method, or result. Omit implied premises, obvious truisms, prompt echoes, unasked reviewer defenses, and manufactured benefits (such as unresearched framework selling points or inflated practical advice framed as the research goal). Ground operational pain points with citations rather than stating them as bare opinion, and state contributions in terms of the empirical evidence the study produces. Let clear list items (such as *Rumusan Masalah* or objectives) stand on their own instead of padding each item with a trailing meta-explanation (`Pertanyaan ini melihat/menelaah/memeriksa ...`) that restates the question or previews methodology.

- Bad: `Jawaban dari setiap pengujian disimpan untuk evaluasi. Pengujian tidak menggunakan validator JSON Schema terpisah, dan penelaahan pakar independen belum didokumentasikan.`
- Bad: `Bagaimana pengaruh ketersediaan konteks bisnis terhadap ketepatan jawaban kedua model? Pertanyaan ini melihat perubahan tingkat keberhasilan kedua model antara kondisi dengan dan tanpa konteks bisnis.`
- Good: `Setiap jawaban dibandingkan langsung dengan hasil yang diharapkan pada struktur dan nilainya.`

### 2. Build causal chains, not spec-sheet checklists

Connect sentences through cause, contrast, and concrete evidence rather than stacking parallel SVO summary cards. Lead with the concrete mechanism or anomaly, introduce examples explicitly (`Sebagai contoh, ...`), and unify every paragraph around one point. When framing a literature gap, state the exact missing intersection (*prior work tests X without Z and Z without X; this study tests X inside Z*) rather than listing papers side by side. When a section uses a bulleted or numbered list, always precede it with a framing sentence or short paragraph rather than dropping bare list items.

- Bad: `Layanan ini memakai cache Redis. Cache menyimpan respons API. Pengujian mengukur latensi pada 100 permintaan. Hasil menunjukkan penurunan latensi.`
- Good: `Dengan menyimpan respons API di Redis, rata-rata latensi pada 100 permintaan turun dari 180 ms menjadi 24 ms.`

### 3. State the goal before edge cases and anchor every referent

Say what the system, actor, or task must do before listing exceptions or data quirks. Every reference word (`hasil`, `berbeda`, `berlaku`, `kondisi tersebut`) must make clear *of what*, *against what*, or *where* without forcing the reader to guess.

- Bad: `Antrean dapat berisi pesan duplikat dan waktu tunggu bisa habis. Sistem perlu memproses pesan tersebut agar status berbeda tidak muncul.`
- Good: `Sistem memproses setiap pesan tepat satu kali agar status pesanan tidak berubah akibat pengiriman ulang. Pesan duplikat diabaikan, sedangkan pesan yang melewati batas waktu dicoba ulang maksimal tiga kali.`

### 4. Use modern Indonesian technical register

Prioritize clarity over sounding sophisticated or inflated. Never choose a heavier or fancier phrase just to look academic when a direct everyday word conveys the exact same meaning (`persen` instead of `poin persentase`, `batas` instead of `ambang`, `minimal` instead of `sedikitnya`). Be blunt about deterministic errors instead of AI-hedging them (`nilai LHR yang keluar menjadi salah`, not `nilai LHR dapat berbeda`). Unpack English-style `Noun + Noun` stacks (`agen data`, `pertanyaan retail`, `batas aturan bisnis`) using prepositions (`pada`, `untuk`, `dalam`) or a verb clause (`agen dalam menganalisis data`, `pertanyaan pada data retail`, `batas indikator`). Keep English for technical terms whose Indonesian translation sounds forced or loses engineering precision (`tool call`, `prompt`, `data master`, `expected result`, `JSON`). Use plain everyday Indonesian when a natural counterpart exists (`batas`, `minimal`, `sebelumnya`, `tugas`, `membaca data`, `persen`). Choose understandable phrasing over pretentious academic jargon, abstract wrapper nouns (`dimensi penilaian`), AI-sounding labels (`sumber kegagalan`), or stiff nominalizations (`ketepatan pemilihan data`); prefer direct verbs and concrete actions (`menilai secara terpisah`, `kesesuaian data yang diambil`, `letak kesalahannya`).

- Bad: `Agen menggunakan alat untuk membaca catatan dari data induk dan membandingkannya dengan ambang pada periode lampau. Sedikitnya satu baris harus memenuhi syarat status.`
- Good: `Agen menjalankan tool call untuk membaca data dari data master, lalu membandingkannya dengan batas pada periode sebelumnya. Minimal satu baris harus memenuhi syarat tersebut.`

### 5. Use real actors and respect section boundaries

Name the actor or use clear passive voice instead of making abstract stages perform verbs. Keep general definitions in general sections; never attribute general capabilities to one specific tool or model. Keep methodology and test-case design details out of *Latar Belakang* — motivate the problem and gap there, and elaborate test-case selection and edge cases in the methodology chapter (Bab 3). Describe the analytical process in methodology sections rather than previewing the layout of later chapters.

- Bad: `Tahap pertama menyiapkan data uji dan jawaban yang diharapkan.`
- Good: `Penelitian diawali dengan penyiapan data uji dan jawaban yang diharapkan.`

## Mode 1. Write

Use when drafting new prose or running `essence-rewrite` Realize.

1. Load any project profile (for this workspace, [thesis-profile.md](references/thesis-profile.md)) before writing.
2. Draft directly in Indonesian from the ideas or essence notes. Do not translate English bullet syntax word for word.
3. Apply the five principles above, keeping one canonical term per concept and one consistent comparison hierarchy across subsections.
4. Run the deterministic linter on the finished file or directory and fix every `ERROR`; review every `WARN` in context.

**Done when:** prose reads causally without calques or filler, matches the project profile, and `prose_lint.py` exits `0`.

## Mode 2. Cut and audit

Use for a substantive pass on an existing draft (or before `essence-rewrite` Extract so fluff does not get frozen into essence notes). Unlike a copy-editor, this mode is authorized to cut unearned text and move misplaced explanations.

1. Run `prose_lint.py` first (with `--rules` if a project rules file exists) to surface mechanical `ERROR` and `WARN` findings.
2. Audit paragraph by paragraph for:
   - unearned sentences (obvious truisms, unasked defensive caveats, prompt echoes, adjacent repetition),
   - spec-sheet fact-stacking, textbook citation bridges, or choppy limitation parades,
   - unanchored referents, edge-cases-before-goal ordering, scope bleed, or misattributed general traits.
3. Rewrite affected passages while preserving all substantive facts, numbers, hedges, and citations that earn their place. Keep the author's natural Indonesian cadence and everyday wording (`memberikan`, `yang keluar menjadi salah`) instead of over-sanitizing it into sterile textbook synonyms unless there is a genuine clarity, factual, or calque issue.
4. Re-run `prose_lint.py` and confirm `0` errors.
5. Return the clean draft plus a compact **Cut list** naming every deleted or relocated sentence and a one-line reason so the author can veto any cut.

**Done when:** `prose_lint.py` exits `0`, every deletion or move is listed in the Cut list, and no unanchored referents or defensive filler remain.

## Deterministic linter

Run after writing or auditing any Indonesian markdown file or directory:

```bash
python3 .agents/skills/id-technical-prose/scripts/prose_lint.py <path> \
  --rules .agents/skills/id-technical-prose/references/thesis-rules.json
```

Omit `--rules` for general Indonesian documents outside this thesis. `ERROR` findings exit `1` and must be fixed. `WARN` findings exit `0` and require judgment in context rather than blind synonym swapping.
