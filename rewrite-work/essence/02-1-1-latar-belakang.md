## 1.1. Latar Belakang
Purpose: Motivate evaluating LLM-based Agentic Business Intelligence with and without business context on HKA TROM operational analysis cases, moving from general BI and natural-language analytics limitations to the HKA TROM case study and two-model comparison setup.

Ideas:
- *Business Intelligence* (BI) provides reports and analysis -> users understand organizational data and use it for decision-making (cite: Chaudhuri dkk., 2011).
- BI is used for both strategic and operational needs.
- Through *self-service* BI, business users can create reports and analyze data with less assistance from BI specialists (cite: Alpar dan Schulz, 2016).
- Through a natural-language interface (`bahasa alami`), users can ask questions about data without needing to write *query* directly.
- However, systems still struggle to answer complex analytical questions and to understand the business context and business terminology used (cite: Sawant dan Sonawane, 2024).
- To answer user questions, *Large Language Model* (LLM)-based agents can execute data analysis.
- An agent plans analysis steps -> selects `tool` -> inspects the result of each step before providing an answer (cite: Wang dkk., 2024).
- In this study, *Agentic Business Intelligence* is a BI approach using an agent to read data, perform calculations, and answer user questions *on-demand*.
- In operational analysis, an agent needs to understand data meaning and apply appropriate calculation rules or status-determination rules.
- HKA TROM is an internal system of HK Aston and is the case study of this research -> manages data on `transaksi`, `lalu lintas`, `insiden`, `inspeksi`, and measurement of Standar Pelayanan Minimal (SPM) and Service Level Agreement (SLA).
- Table names and column names do not necessarily (`belum tentu`) explain what an indicator measures, the formula used, the conditions under which a rule applies, or the meaning of statuses.
- As an example in HKA TROM, Lalu Lintas Harian Rata-rata (LHR) = total vehicle volume divided by the number of calendar days in the requested period.
- If total volume is divided only by the number of days that have reports -> the LHR value can differ (`dapat berbeda`).
- Rumiantsau dan Fokeev (2026) tested *semantic layer* in LLM-based analysis using documents that explain what is calculated, the rules used, and clarify business terms -> across 99 evaluated retail questions, providing those documents increased *Analytical Pass Rate* by 17,2–23,2 poin persentase.
- In this study, `konteks bisnis` provided to the agent explains data meaning and HKA TROM analysis rules.
- This study tests whether agent `ketepatan jawaban` differs between conditions with and without access to that `konteks bisnis`.
- Test cases are selected to cover several (`beberapa`) types of analysis requiring different information and `aturan bisnis`.
- In some cases, the agent must combine information from multiple reports, or consider actions related to an event to determine its status.
- In other cases, the agent must account for unavailable data, or compare the fulfillment status of each `SPM/SLA` indicator across two periods.
- This study compares `ketepatan jawaban` of Muse Spark 1.3 and DeepSeek v4 Flash on HKA TROM operational analysis cases.
- Each model is tested with and without `konteks bisnis` using the same test cases and the same `expected result`.
- `expected result` is calculated from each case's data according to HKA TROM `aturan bisnis`, then used to evaluate agent answers.
- Comparison results may serve as consideration (`dapat menjadi pertimbangan`) when selecting a model and creating business documentation for agent-based analysis.

Keep exact: `*Business Intelligence* (BI)`, `*self-service* BI`, `bahasa alami`, `*query*`, `*Large Language Model* (LLM)`, `tool`, `*Agentic Business Intelligence*`, `*on-demand*`, `HKA TROM`, `HK Aston`, `transaksi`, `lalu lintas`, `insiden`, `inspeksi`, `Standar Pelayanan Minimal (SPM)`, `Service Level Agreement (SLA)`, `SPM/SLA`, `Lalu Lintas Harian Rata-rata (LHR)`, `*semantic layer*`, `99`, `*Analytical Pass Rate*`, `17,2–23,2 poin persentase`, `konteks bisnis`, `ketepatan jawaban`, `aturan bisnis`, `Muse Spark 1.3`, `DeepSeek v4 Flash`, `*expected result*`, `(Chaudhuri dkk., 2011)`, `(Alpar dan Schulz, 2016)`, `(Sawant dan Sonawane, 2024)`, `(Wang dkk., 2024)`, `Rumiantsau dan Fokeev (2026)`
