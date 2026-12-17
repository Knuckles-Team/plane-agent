# CONN-PLANE-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces`, `tests/test_ontology_one_schema.py` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_ontology_parent_link.py::test_ontology_joins_the_parent_graph` | The test parses each ontology and finds no orphan class beyond the pending list. |
| T-003 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R003` | `tests/test_ingest_sources.py::test_declares_ingestible_sources` | The declaration names a read-only tool for each source, maps `work-items` to `Issue` with `state`, and fans out per project. |
| T-004 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R004` | `tests/test_cq_paths.py::test_issue_carries_state_and_priority` | The test finds `state` and `priority` on `Issue` and no null mapping. |
| T-005 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R005` | `tests/test_catalog_edges.py::test_every_declared_edge_is_an_ontology_property_of_its_record_type` | `tests/test_catalog_edges.py::test_every_declared_edge_is_an_ontology_property_of_its_record_type` and `::test_project_and_work_item_references_become_lead_assignee_and_project_edges`. |
| T-006 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R006` | `tests/test_access_contracts.py::test_competency_contracts_certified` (planned) | Test: `tests/test_access_contracts.py::test_competency_contracts_certified` (L2) runs the connector ontology certification and validates each recording against its contract. |
| T-007 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `plane-delivery-planner` has exactly one row and the row names only tools the prompt holds. |
| T-008 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R009` | `tests/test_agent_rows.py` | The prompt `plane-operator` has exactly one row and the row names only tools the prompt holds. |
| T-009 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R010` | `tests/test_agent_rows.py` | The prompt `project_tracking_specialist` has exactly one row and the row names only tools the prompt holds. |
| T-010 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R011` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R007`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R011`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R007` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R007` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R015` | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R015` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R015` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
