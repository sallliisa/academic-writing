## 3.3. Penyusunan Prompt dan Konteks Bisnis
Purpose: Introduce the shared system prompt given to both models across all test runs and route to the case-prompt and business-context subsections.

Before callout:
- Both models use the same `system prompt` during testing with and without `konteks bisnis`.
- This `system prompt` positions the agent as `ALASKA`, an `HKA TROM` assistant, and specifies how the agent should answer when required information is unavailable or conflicting.

<!-- frozen: box-31-3-3-penyusunan-pr -->

After callout:
- Alongside that `system prompt`, the agent receives a per-case `prompt` as explained in `Bagian 3.3.1`.
- In testing with `konteks bisnis`, the agent additionally has access to the documents explained in `Bagian 3.3.2`.

Keep exact: `system prompt`, `konteks bisnis`, `ALASKA`, `HKA TROM`, `prompt`, `Bagian 3.3.1`, `Bagian 3.3.2`
