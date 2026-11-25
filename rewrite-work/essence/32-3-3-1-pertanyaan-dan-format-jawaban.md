### 3.3.1. Pertanyaan dan Format Jawaban
Purpose: Describe the structure and constraints of per-case prompts and their embedded output_schema block, illustrated with T2-C1.

Before table:
- Each case uses a single `prompt` containing an analysis question and answer format (`format jawaban`), excluding table names, formulas, or solution steps.
- The `output_schema` block contains a `JSON Schema` specifying attributes, data types, and permitted status values in the answer.
- Instructions within `output_schema` also govern preserving name spelling from the data, numeric rounding, and `array` ordering.
- As an example, `Tabel 3.6` shows the `T2-C1` `prompt` used in testing; this `prompt` does not state the day count used to calculate `LHR` or how to handle days without reports.

<!-- frozen: tabel-3-6 -->

Keep exact: `prompt`, `format jawaban`, `output_schema`, `JSON Schema`, `array`, `Tabel 3.6`, `T2-C1`, `LHR`
