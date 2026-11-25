## 2.5. Analisis Data melalui Bahasa Alami
Purpose: Explain natural-language interfaces for data analysis and why mapping user terminology to domain semantics, measures, dimensions, and explicit business definitions is necessary.

Ideas:
- Natural-language interfaces let users request analysis via questions or instructions.
- Sawant dan Sonawane (2024) discuss `Natural Language Interface to Databases` (`NLIDB`) for database access and `Natural Language Interface to Visualization` (`NLIV`) for creating visualizations (cite: Sawant dan Sonawane, 2024).
- The system must understand terms in the question and map them to available data.
- Example: answering total vehicle volume per month requires grouping data by month and summing volume in each group; if the user also names a road section (`ruas`) or date range, the system uses only data matching those constraints.
- In `conversational BI`, question terms are linked to knowledge of the domain, `measure`, and `dimension` so the system can determine the requested analysis (cite: Quamar dkk., 2020).
- Business terms also require clear definitions (cite: Quamar dkk., 2020).
- In this study, rules defining when an `insiden` counts as completed and how to compute daily averages exemplify information that cannot necessarily (`belum tentu`) be deduced from column names.

Keep exact: `Natural Language Interface to Databases`, `NLIDB`, `Natural Language Interface to Visualization`, `NLIV`, `conversational BI`, `measure`, `dimension`, `insiden`, `(Sawant dan Sonawane, 2024)`, `(Quamar dkk., 2020)`
