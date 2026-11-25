## 2.4. Agentic Business Intelligence
Purpose: Define Agentic Business Intelligence for this study and detail its core analytical operations: multi-source joining, grouped aggregation, and boundary-sensitive status checks.

Ideas:
- In this study, `Agentic Business Intelligence` = using an agent to run business data analysis: user poses a question -> agent reads data via `tool`, performs calculations, and produces an answer.
- Answering a question can require information from multiple sources.
- In `DABstep`, agents select required data, link information across different sources, and apply `aturan bisnis` in calculations (cite: Egg dkk., 2025).
- In this study, `HKA TROM` `insiden` data must be joined with handling-action data stored in a separate table; an `insiden` is declared completed if it has `minimal` one handling action AND all those handling actions are completed.
- After obtaining data, an agent can sum values, count data items, or compute averages; when a question asks for results per category or per period, calculation runs per data group.
- `TableBench` covers total calculations, counts, and `antarperiode` result comparisons (cite: Wu dkk., 2025).
- To determine status against a `batas`, the agent must inspect the comparison operator and applicable condition: `lebih dari` excludes values exactly at the `batas`, whereas `lebih dari atau sama dengan` includes the boundary value.
- `NumericBench` tests greater-than, less-than, or equal-to comparisons, including comparisons combined with specific conditions (cite: Li dkk., 2025).

Keep exact: `Agentic Business Intelligence`, `tool`, `DABstep`, `aturan bisnis`, `HKA TROM`, `insiden`, `minimal`, `TableBench`, `antarperiode`, `batas`, `lebih dari`, `lebih dari atau sama dengan`, `NumericBench`, `(Egg dkk., 2025)`, `(Wu dkk., 2025)`, `(Li dkk., 2025)`
