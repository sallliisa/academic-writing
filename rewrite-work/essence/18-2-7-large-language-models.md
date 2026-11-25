## 2.7. Large Language Models
Purpose: Define LLMs, summarize context-window constraints and long-context sensitivity, and introduce the two models compared in this study ahead of Table 2.2.

Before table:
- `Large Language Model` (`LLM`) = language model trained on large-scale text collections to learn language patterns and generate context-dependent `output` (cite: Brown dkk., 2020).
- Inside agents, `LLM` is used to choose actions and compose answers from available information (cite: Wang dkk., 2024).
- During task execution, context received by the model can include `prompt`, `tool call` results, and document contents supplied in `input`; total `input` + `output` tokens in a single request are limited by `context window` (cite: Anthropic, n.d.).
- Testing information placement at different positions in a long context showed that model performance on information-retrieval tasks depends on where needed information sits (cite: N. F. Liu dkk., 2024).
- Irrelevant information can also disrupt models when solving arithmetic problems (cite: Shi dkk., 2023).
- This study uses `Muse Spark 1.3` from `Meta` and `DeepSeek v4 Flash` from `DeepSeek`.
- Both models support `tool call` to request data through functions provided by the application (cite: Meta, 2026b; DeepSeek, 2026c).
- Returned data must be combined with `aturan bisnis` to compute the answer.
- This study compares `ketepatan jawaban` of both models when `dokumen konteks bisnis` are available vs. unavailable.
- Developers and `context window` of both models are presented in `Tabel 2.2`.

<!-- frozen: tabel-2-2 -->

Keep exact: `Large Language Model`, `LLM`, `output`, `prompt`, `tool call`, `input`, `context window`, `Muse Spark 1.3`, `Meta`, `DeepSeek v4 Flash`, `DeepSeek`, `aturan bisnis`, `ketepatan jawaban`, `konteks bisnis`, `Tabel 2.2`, `(Brown dkk., 2020)`, `(Wang dkk., 2024)`, `(Anthropic, n.d.)`, `(N. F. Liu dkk., 2024)`, `(Shi dkk., 2023)`, `(Meta, 2026b)`, `(DeepSeek, 2026c)`
