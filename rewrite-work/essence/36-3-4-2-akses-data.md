### 3.4.2. Akses Data
Purpose: Describe the three MCP server tools that let agents discover sources, inspect schemas, and read paginated HKA TROM data.

Before table:
- Access to `HKA TROM` data is provided via three `tool`s on an `MCP server`.
- The agent can list available data sources (`sumber data`), inspect the schema of a chosen source, and fetch data for analysis.
- The agent selects the `tool` and `input` parameters; the `MCP server` executes the request and returns the output.
- `list_entities` lists readable tables and `view`s without requiring any `input` parameters.
- `describe_entity` takes an entity name and returns column information, `primary key`, `foreign key`, and available filters for inspecting the selected data source's schema.
- `read_records` retrieves one page of data based on entity, columns, filters, sort order, `limit`, and `cursor`; the same `tool` reads different tables by changing `input` parameters.
- The agent can paginate further using `cursor`, then combine the retrieved data and compute the answer.
- `Tabel 3.9` summarizes the `input` and purpose of the three data-access `tool`s.

<!-- frozen: tabel-3-9 -->

After table:
- Details on parameters, filters, and `pagination` appear in `Lampiran 2`.

Keep exact: `HKA TROM`, `tool`, `MCP server`, `sumber data`, `input`, `list_entities`, `view`, `describe_entity`, `primary key`, `foreign key`, `read_records`, `limit`, `cursor`, `Tabel 3.9`, `pagination`, `Lampiran 2`
