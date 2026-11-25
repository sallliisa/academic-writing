# Bidirectional semantic audit rubric

Check semantic equivalence in **both directions**. A clean deterministic pass guarantees tokens and frozen blocks survived; this audit guarantees meaning survived without drift or invention.

Prefer a fresh auditor agent that did not write the text being audited.

## Pass A. Source <-> Essence (during Extract)

Compare `source_slices/<slug>.md` against `essence/<slug>.md` before realizing drafts.

- **Source -> Essence (Omissions / weakenings):**
  - Is every subsentence fact, condition, exception, denominator, population, unit, repetition number, and citation captured?
  - Are hedges (`belum tentu`, `dapat berbeda`, `beberapa`) and explicit framings (`dalam penelitian ini`, `sebagai pembanding`, `meskipun`) preserved at the exact same strength?
  - Did any substantive fact get buried in a bullet label instead of the claim body?
  - Are recurring domain nouns (such as `insiden`, `ketepatan jawaban`) and exact terms listed on `Keep exact:`?
- **Essence -> Source (Inventions / strengthenings):**
  - Did the extractor introduce any label, artifact name (`trace`, `dokumen`), intensifier (`exact same`), or detail pulled from another chapter that is not stated in this subsection?

Fix every Essence defect now. Fixing one extraction bug prevents the same error across every future writer run.

## Pass B. Essence <-> Draft (during Verify)

Compare `essence/<slug>.md` (and `source_slices/<slug>.md` when final-checking) against `drafts/<run-name>/<slug>.md`.

- **Forward check (`Essence -> Draft`, omissions and weakenings):**
  - Every proposition, condition, hedge, repetition index, scope qualifier (`dalam penelitian ini`), and citation is entailed by the draft.
  - No domain term drifted into a narrower or wrong technical meaning (for example `ketepatan` turning into `akurasi`, `insiden` turning into `kejadian`, or `*expected result*` narrowed to `nilai *expected result*`).
- **Reverse check (`Draft -> Essence`, inventions and strengthenings):**
  - No unsupported factual claim, causal jump (`membuktikan`, `menyebabkan` where only observation exists), unstated evidence source (`berdasarkan jejak eksekusi`), or representativeness upgrade (`mewakili beragam` for `mencakup beberapa`).
  - No cross-entity scope bleed (for example linking a behavior documented for one model back to another model via `pola tersebut`).
  - Strictly entailed arithmetic summaries (such as noting 4 failures total when 1 + 3 failures are stated) are acceptable; flag any claim that goes beyond strict entailment.
- **Prose craft check (secondary to fidelity):**
  - Natural target-language flow, varied cadence, consistent numeral style (EYD), and zero forced synonym-swapping or AI template transitions.

## Output format for audit reports

Report per subsection:
1. `Verdict`: `PASS` or `NEEDS FIX`.
2. `Omissions / weakenings`: bullet list with exact quotes, or `None`.
3. `Inventions / strengthenings`: bullet list with exact quotes, or `None`.
4. `Prose note`: 1–2 concrete sentences on flow or style issues.
