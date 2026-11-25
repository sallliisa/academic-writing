## 2.3. Agen Berbasis Kecerdasan Buatan
Purpose: Explain how LLM-based agents plan and execute actions via tool call loops and note common failure points in interactive tasks.

Ideas:
- `LLM`-based agents use a language model to plan and choose actions fitting the assigned task; via `tool`, agents can read data or invoke functions outside the model, using action outcomes to decide the next step (cite: Wang dkk., 2024).
- This interaction can run inside a `tool call loop`: agent chooses a `tool` and `input` parameters, receives the result, and decides whether additional information is still needed (cite: Wang dkk., 2024).
- Example: agent reads schema first to see available columns before fetching data matching the question; if fetched data is not yet sufficient, agent can make a subsequent `tool call`.
- In `Data Interpreter`, the analysis plan can also be adapted based on results obtained while working on the task (cite: Hong dkk., 2025).
- Errors can happen when the agent selects data or interprets `tool call` results -> later calculations rely on wrong information.
- `AgentBench` found reasoning and instruction compliance remain obstacles in completing interactive tasks (cite: X. Liu dkk., 2024).

Keep exact: `LLM`, `tool`, `tool call loop`, `input`, `tool call`, `Data Interpreter`, `AgentBench`, `(Wang dkk., 2024)`, `(Hong dkk., 2025)`, `(X. Liu dkk., 2024)`
