### 2.3.1. Tool dan Model Context Protocol
Purpose: Define agent tools, tool-design principles for database access, and the Model Context Protocol client-host-server architecture.

Ideas:
- `tool` = function callable by an agent (e.g., reading schema or fetching data); its description specifies its function, `input` parameters, and returned `output` (cite: Anthropic, 2025).
- Anthropic (2025) recommends aligning `tool` with the agent's task and giving each `tool` an easily distinguishable function; overlapping functions across several `tool` can make selecting the right `tool` difficult; `tool` usage also needs testing on relevant tasks (cite: Anthropic, 2025).
- For database access, lists of tables and `view` help agents pick `sumber data`; schema describes columns and inter-table relationships; values for analysis come from reading data.
- For example, `BridgeScope` provides functions to retrieve schema and run data-reading `query`; for databases with many objects, `BridgeScope` lets agents fetch table and `view` names first and then separately request details of needed objects (cite: Weng dkk., 2026).
- `Model Context Protocol` (`MCP`) connects an agent-running application to servers that supply `tool` and information sources (cite: Model Context Protocol, 2026).
- In `MCP`, `host` manages model interaction and conversation context; `client` inside `host` handles communication with a server; each `client` connects to one server, while one `host` can run several `client` (cite: Model Context Protocol, 2026).

Keep exact: `tool`, `input`, `output`, `view`, `sumber data`, `BridgeScope`, `query`, `Model Context Protocol`, `MCP`, `host`, `client`, `(Anthropic, 2025)`, `(Weng dkk., 2026)`, `(Model Context Protocol, 2026)`
