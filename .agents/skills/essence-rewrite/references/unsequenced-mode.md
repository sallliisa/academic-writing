# Un-sequenced mode (opt-in radical rewrite)

Load this reference **only** when the user explicitly requests a radical, un-sequenced, or restructured rewrite of a subsection or chapter. Do not apply these rules during normal ordered runs.

## Goal

Break round-trip structural convergence by removing source topic order and discourse openers from the essence, while preventing writers from inventing causal claims or leaving forward references ungrounded.

## Extract changes (overrides ordered bullet flow in `essence-format.md`)

1. **Group facts into non-chronological category buckets.** Replace the single ordered `Ideas:` list with 2 to 4 thematic buckets (for example `Operational problem and case study`, `Study setup and comparison`, `Domain background and prior work`). Keep any `<!-- frozen: id -->` markers in place only where surrounding layout requires them; for prose-only subsections, place facts purely by category.
2. **Strip source sentence skeletons and discourse openers.** Omit sequential connectives (`However,`, `As an example,`, `In some cases,`, `In other cases,`, `, for instance,`) and avoid inline target-language phrasing hints inside bullets (except exact domain nouns pinned on `Keep exact:`).
3. **Preserve exact semantic precision.** Because reordering strips implicit context, make every boundary explicit inside the claim body (never inside a prefix label):
   - Keep uncited general statements strictly separate from cited claims (mark uncited neighbors explicitly so writers do not widen a citation's scope).
   - Keep exact qualifier words (`fulfillment` vs. `compliance`, `conditions under which a rule applies` vs. `when`, `several` vs. `diverse`, `spesialis BI` vs. generic `spesialis`).
   - Preserve explicit partitions (`in some cases ...; in other cases ...`) and exact study-role statements (`is the case study of this research`, `compares answer correctness of Model A and Model B`).
   - Keep EYD italics verbatim on `Keep exact:` tokens where target conventions require them.
4. **Add the writer note header.** Put this line directly under `Purpose:` in each un-sequenced essence file:
   `Mode: un-sequenced fact sheet (choose a fresh narrative arc; follow unsequenced-mode.md bridge and grounding guardrails).`
5. **Run Pass A (`Source <-> Essence`) before realizing.** Never skip Pass A on un-sequenced sheets.

## Realize changes (adds guardrails behind the blind wall)

1. **Choose a fresh rhetorical arc.** Plan a new opening angle and paragraph grouping (for example problem-first instead of chronological funnel) rather than walking the buckets in file order.
2. **Bridge guardrails.** Neutral signposting transitions between paragraphs (such as `"Pada tingkat organisasi, ..."`, `"Di sisi lain, ..."`, `"Selain itu, ..."`) are allowed. Never invent:
   - unstated historical or evolutionary causation (`"muncul seiring pergeseran..."`, `"Agar ..., berkembang..."`),
   - unstated motivational derivations between cited work and this study (`"Berdasarkan temuan tersebut, dilakukan pengujian..."`),
   - premature error labels or architectural artifacts not in the essence (for example calling a counterfactual difference an `"error"` or adding `"basis data operasional"` when the essence says only `"table and column names"`).
3. **First-use grounding.** Whenever reordering moves a topic earlier in the subsection, ground every concept or actor on its first mention (for example introduce LLM-based agents before leaning on `"agen"` in paragraph 1).

## Verify changes

Run `essence_tool.py verify` and Pass B (`verify-audit.md`) normally. In Pass B, allow neutral signposting transitions while flagging any invented causal/historical bridge, ungrounded forward reference, widened citation scope, or dropped qualifier as `NEEDS FIX`.
