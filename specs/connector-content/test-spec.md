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
| T-007 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-008 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-009 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-010 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-011 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-012 | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R009`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R007`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R007` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R007` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R008` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R009` | `CONN-PLANE-AGENT-CONNECTOR-CONTENT-R009` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
