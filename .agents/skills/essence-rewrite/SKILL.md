---
name: essence-rewrite
description: De-anchored rewriting for theses and long manuscripts via cross-lingual subsection essence extraction, blind realization without reading the source, and deterministic plus bidirectional semantic verification. Use when extracting a manuscript to essence notes, rewriting sections or a full thesis from essence across one or more agents or models, stitching frozen tables and citations back verbatim, or auditing a rewrite for omissions, inventions, and lexical anchoring.
---

# Essence rewrite

Rewrite prose from its underlying ideas instead of editing source sentences. Separate extraction from writing behind a strict **blind wall**: the writer agent reads only essence notes, frozen artifacts, and writing constraints, never the source manuscript.

This skill has three independent modes: **Extract**, **Realize**, and **Verify**. Run whichever mode and scope (one subsection, one chapter, or the full manuscript) the user asks for. Never hardcode model choices or orchestration; follow whatever agent, model, or multi-run plan the user requests at runtime.

## Workspace layout

Default working directory is `rewrite-work/` (or any directory the user names):

- `manifest.json` — ordered heading tree, subsection slugs, and frozen block IDs.
- `frozen/` — verbatim non-prose artifacts (tables, captions, source lines, equations, prompts, code blocks, bibliography). Read-only.
- `source_slices/` — per-subsection source prose with `<!-- frozen: id -->` markers. Readable during **Extract** and **Verify** only. **Off-limits during Realize.**
- `essence/` — extracted cross-lingual essence Markdown files, one per prose subsection.
- `drafts/<run-name>/` — realized prose per run (for example `drafts/claude/`, `drafts/gemini/`, `drafts/v1/`).

All deterministic partitioning, stitching, and invariant checks live in `scripts/essence_tool.py`.

## Mode 1. Extract (`source -> essence`)

Use when preparing a subsection, chapter, or full manuscript as reusable source-free material.

1. **Partition deterministically.** Run:
   `python3 .agents/skills/essence-rewrite/scripts/essence_tool.py partition <source.md> --out <workdir>`
   Confirm round-trip integrity by stitching `source_slices/` once if this is a new manuscript.
2. **Read the extraction rules.** Load [essence-format.md](references/essence-format.md) before writing any essence file. If the source contains defensive caveats, truisms, or deprecated project terms that should not survive into the rewrite, run Mode 2 (Cut and audit) of [id-technical-prose](../id-technical-prose/SKILL.md) before extraction or normalize terminology against the project profile so Extract does not lock banned terms onto `Keep exact:`.
3. **Extract per subsection.** For each prose subsection in scope, read `source_slices/<slug>.md` (plus its referenced `frozen/<id>.md` files for context) and write `<workdir>/essence/<slug>.md` in de-sentenced English notes with `<!-- frozen: id -->` anchors in place and a complete `Keep exact:` line.
4. **Audit Source against Essence.** Load [verify-audit.md](references/verify-audit.md) and run the **Source <-> Essence** check on every extracted subsection. Fix any dropped hedge, missing scope limit, unpinned domain noun, or accidental label/invention before handing the essence to writers.

**Done when:** every subsection in scope has an audited essence file whose facts, hedges, citations, frozen anchors, and exact terms match `source_slices/`.

## Mode 2. Realize (`essence -> draft`)

Use when drafting fresh prose from already-extracted essence files.

1. **Enforce the blind wall.** A Realize agent reads ONLY:
   - `<workdir>/essence/<slug>.md` for the requested scope,
   - referenced `<workdir>/frozen/<id>.md` files as read-only context so prose aligns with table labels and numbers,
   - any writing skill, style guide, or terminology rules the user supplies for this run (for Indonesian technical prose in this workspace, load [id-technical-prose](../id-technical-prose/SKILL.md) and [thesis-profile.md](../id-technical-prose/references/thesis-profile.md); exclude any file containing sample target-language prose from the original document),
   - any style or voice direction the user gives for this run.
   A Realize agent **never** opens the original manuscript or `<workdir>/source_slices/`. If spawning writer subagents, state this blind wall explicitly as the first constraint in each kickoff and pass file paths only for `essence/`, `frozen/`, and rules.
2. **Draft with subsection freedom.** Write natural, formal target-language prose for each subsection. Choose paragraph boundaries, sentence rhythm, and clause order freely inside the subsection while preserving every idea, condition, hedge, repetition count, citation, and logical relationship from the essence. Follow standard target-language conventions (for Indonesian academic prose, apply EYD numeral spelling for standalone single-digit counts while keeping ratios, decimals, tables, and codes exact).
3. **Keep frozen anchors untouched.** Place every `<!-- frozen: id -->` line verbatim at the exact point where the frozen artifact belongs; never copy-edit or inline-rewrite frozen tables, prompts, equations, or bibliography blocks.
4. **Maintain cross-section continuity.** When realizing multiple consecutive subsections, keep a brief running list of concepts and acronyms already introduced so later subsections do not re-define them or drift in terminology.
5. **Save and stitch.** Write each realized subsection to `<workdir>/drafts/<run-name>/<slug>.md`. When assembling a full or partial manuscript, run:
   `python3 .agents/skills/essence-rewrite/scripts/essence_tool.py stitch <workdir>/drafts/<run-name> --manifest <workdir>/manifest.json --out <output.md>`
   Pass `--fallback <other-dir>` when stitching a partial rewrite alongside untouched subsections.

**Done when:** every subsection in scope is written to `drafts/<run-name>/` without reading source prose, and every frozen anchor matches `manifest.json`.

## Mode 3. Verify (`draft vs. essence and invariants`)

Use after Realize (or before comparing candidate runs) to prove factual fidelity and check de-anchoring.

1. **Run the deterministic checkers.** Run both `essence_tool.py verify` and (for Indonesian drafts) `prose_lint.py`:
   `python3 .agents/skills/essence-rewrite/scripts/essence_tool.py verify <workdir>/drafts/<run-name> --manifest <workdir>/manifest.json --essence <workdir>/essence --source <workdir>/source_slices --no-semicolons`
   `python3 .agents/skills/id-technical-prose/scripts/prose_lint.py <workdir>/drafts/<run-name> --rules .agents/skills/id-technical-prose/references/thesis-rules.json`
   (Omit `--no-semicolons` or `--rules` if the target project uses different conventions; add `--scope <prefix>` for partial runs.) Fix every hard failure (`essence_tool.py` errors and `prose_lint.py` `ERROR` findings) and review `prose_lint.py` `WARN` findings in context.
2. **Run bidirectional semantic audit.** Load [verify-audit.md](references/verify-audit.md) and audit each realized subsection in both directions (`Essence -> Draft` for omissions/weakenings and `Draft -> Essence` for inventions/strengthenings/scope bleed). Prefer a fresh auditing agent that was not the writer.
3. **Read the overlap diagnostic accurately.** `verify` prints 3-gram Jaccard and ROUGE-L against `source_slices/` only to catch verbatim copying. Treat very high overlap (`J3 > 0.65`) as a leak warning; never chase artificially low overlap, which encourages awkward synonym-swapping.

**Done when:** `essence_tool.py verify` and `prose_lint.py` exit `0` with zero hard errors and every semantic audit finding is resolved or explicitly accepted by the user.

## Optional: Un-sequenced mode (radical rewrite)

Skip this section on normal runs. Only when the user explicitly asks for a **radical**, **un-sequenced**, or **restructured** rewrite of a subsection or chapter, also load [unsequenced-mode.md](references/unsequenced-mode.md) during Extract, Realize, and Verify. Normal runs never load it and keep the standard ordered flow above unchanged.
