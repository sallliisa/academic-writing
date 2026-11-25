## 2.1. State-of-the-art
Purpose: Survey prior research on natural-language data access, LLM-based analytical agents, and business-task benchmarks, then position this study's HKA TROM evaluation setup against that literature.

Before table:
- Prior research related to `Agentic Business Intelligence` covers three areas: using natural language to access data, `LLM`-based agents to execute analysis, and evaluating agents on business tasks.
- Comparison of those studies is presented in `Tabel 2.1`.

<!-- frozen: tabel-2-1 -->

After table:
- Natural-language interfaces let users access data without writing a `query` themselves, yet such systems still struggle with complex analytical questions, including the context and meaning of the data intended by the user (cite: Sawant dan Sonawane, 2024).
- Beyond understanding the user's question, an agent must select `sumber data` and determine analysis steps to answer it.
- Comparison of models given only a data schema vs. models also given `dokumen konteks bisnis`: under both conditions, each model generates one `SQL` `query` per question with no execution feedback and no chance to fix the `query` (cite: Rumiantsau dan Fokeev, 2026).
- On `99` `retail` questions, adding `dokumen konteks bisnis` raised `Analytical Pass Rate` by `17,2–23,2 poin persentase`, with `Claude Sonnet 4.6` acting as `judge` to assess answers while taking `query` execution results into account (cite: Rumiantsau dan Fokeev, 2026).
- `AgentBench` evaluates agent task-execution ability across various interactive environments and finds difficulties in reasoning, decision-making, and instruction compliance (cite: X. Liu dkk., 2024).
- For `data science` tasks, `Data Interpreter` employs graph-based planning and stepwise verification while analysis runs (cite: Hong dkk., 2025).
- Business tasks used in agent evaluation are quite varied (`cukup beragam`).
- `InsightBench` evaluates `open-ended` analysis `insight` and summaries (cite: Sahu dkk., 2025), whereas `EnterpriseBench` covers work across several organizational functions (cite: Vishwakarma dkk., 2025).
- `Spider 2.0` tests `Text-to-SQL` `workflow` in `enterprise` environments, requiring comprehension of `metadata` and data documentation (cite: Lei dkk., 2025).
- `DABstep` uses analysis questions drawn from operational activities of `Adyen`, a payment services provider (cite: Adyen, n.d.).
- In `DABstep`, the agent must read structured data and business documentation and run several analysis steps; final answers are compared against `expected result` (the expected answer for the question), with comparison rules adapted to answer type (cite: Egg dkk., 2025).
- In this study, operational analysis cases use synthetic data following `skema HKA TROM`; each case requests a calculation result or status determination, such as average transaction duration and `insiden` completion status.
- In this study, `expected result` is prepared before testing from `HKA TROM` data and `aturan bisnis`, then used to evaluate the agent's final answer.
- Table and column names do not necessarily (`belum tentu`) explain data meaning and calculation rules; those explanations are supplied via `dokumen konteks bisnis`.
- In this study, to observe whether `ketepatan jawaban` changes when `dokumen konteks bisnis` are available, `Muse Spark 1.3` and `DeepSeek v4 Flash` are each tested with and without access to `dokumen konteks bisnis`.

Keep exact: `Agentic Business Intelligence`, `LLM`, `Tabel 2.1`, `query`, `sumber data`, `konteks bisnis`, `SQL`, `99`, `retail`, `Analytical Pass Rate`, `17,2–23,2 poin persentase`, `Claude Sonnet 4.6`, `judge`, `AgentBench`, `data science`, `Data Interpreter`, `InsightBench`, `insight`, `open-ended`, `EnterpriseBench`, `Spider 2.0`, `workflow`, `Text-to-SQL`, `enterprise`, `metadata`, `DABstep`, `Adyen`, `expected result`, `skema HKA TROM`, `HKA TROM`, `insiden`, `aturan bisnis`, `ketepatan jawaban`, `Muse Spark 1.3`, `DeepSeek v4 Flash`, `(Sawant dan Sonawane, 2024)`, `(Rumiantsau dan Fokeev, 2026)`, `(X. Liu dkk., 2024)`, `(Hong dkk., 2025)`, `(Sahu dkk., 2025)`, `(Vishwakarma dkk., 2025)`, `(Lei dkk., 2025)`, `(Adyen, n.d.)`, `(Egg dkk., 2025)`
