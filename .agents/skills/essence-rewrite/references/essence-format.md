# Essence extraction format

Extract each prose subsection into plain-English, de-sentenced notes so a blind writer must build target-language syntax from scratch while remaining entitled to every single conclusion in the source.

## Why English de-sentenced notes

Cross-lingual extraction breaks target-language lexical and syntactic inertia when rewriting Indonesian (or any non-English) manuscripts. De-sentenced notes prevent the writer from doing line-by-line sentence translation. If the source manuscript itself is in English, still strip prose syntax into compact predicate/claim notes and vary clause structure during extraction.

## File template

Write one Markdown file per prose subsection at `<workdir>/essence/<slug>.md`:

```markdown
## <Exact heading from manifest.json>
Purpose: <One plain sentence stating the subsection's job and macro arc.>

Before table:
- <Atomic idea note>

<!-- frozen: tabel-4-8 -->

After table:
- <Atomic idea note>
- <Atomic idea note with explicit hedge/condition/relation>

Keep exact: `token1`, `token2`, `(Author dkk., 2024)`
```

For subsections without frozen blocks, place ideas under a single `Ideas:` heading. Keep `<!-- frozen: id -->` markers in the exact sequence they appear in `source_slices/<slug>.md`.

## Extraction rules

1. **No paragraph-locking subheadings.** Do not split a subsection into `### Beat 1`, `### Beat 2`, or paragraph headers. Keep one flat logical list per contiguous prose span (between frozen anchors) so the writer owns paragraph boundaries.
2. **Write atomic notes, not polished prose sentences.** Use compact notation (`X -> Y`, `X = formula`, `condition -> result`) so every subsentence fact, exception, denominator, repetition index, and comparison is explicit without imposing sentence phrasing.
3. **Never hide a fact inside a bullet label.** If the source says "HKA TROM is the case study of this research", put that inside the claim body (`HKA TROM is an internal system of HK Aston and is the case study of this research`), not as a prefix like `Case study: HKA TROM...` that a writer may treat as metadata and drop.
4. **Never invent interpretive labels or strengtheners.** Do not add words the source subsection does not state (such as `Trace cause:`, `exact same` for `sama`, or `documents` when the source says only `konteks bisnis`). Preserve the exact strength of every hedge (`not necessarily`, `can differ`, `may serve as consideration`, `several` vs. `diverse`) and every explicit comparative framing (`as a comparison`, `even though`).
5. **Keep attribution and scope attached.** Keep citations attached to the exact claim they support (`cite: Author dkk., 2024`). Distinguish published findings, general definitions, local study setup (`in this study`), observed results, and limitations.
6. **Pin every exact token on `Keep exact:`.** Include all:
   - verbatim identifiers, field names, case codes, model names, system names, acronyms, and numbers/ratios/units/ranges (`17,2–23,2 poin persentase`, `6/6`, `T3-C1`, `Gol. 5`, `is_accident = true`),
   - required domain terms from the project's terminology map AND recurring domain nouns that must not drift into generic synonyms (for example `insiden`, `ketepatan jawaban`, `konteks bisnis`, `data master`, `expected result`); normalize any deprecated or banned term in the source to the project profile's canonical term rather than pinning banned wording,
   - exact cross-references (`Tabel 4.8`, `Gambar 3.1`, `Bagian 3.3.1`, `Lampiran 1`) and citation strings,
   - spelled-out ordinal forms (`first repetition`, `second repetition`) rather than `1st`/`2nd` when natural prose spells them out.
7. **Mark optional split/merge intent only when requested.** If the user explicitly wants a wall-of-text subsection split into distinct paragraphs (or a specific emphasis), add a single `Note:` line below `Purpose:`.
