# Plane

[Pages](https://knuckles-team.github.io/plane-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=plane-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/plane-agent)](https://pypi.org/project/plane-agent/) [![License](https://img.shields.io/pypi/l/plane-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/plane-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/plane-agent/actions/workflows/connector.yml)

Read and manage Plane projects: work items, cycles, modules, milestones, epics, initiatives, pages and their comments.

## What you can ask

- Which work items in the Website project are still open, and who has them?
- Create a work item 'Fix login redirect' in the Website project and add it to the current cycle.
- Show me the comments and activity on work item WEB-42.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Plane tools")`. Arbora serves this connector as the fleet server `plane-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `plane-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install plane-agent
PLANE_API_KEY=plane_api_xxxxxxxx PLANE_WORKSPACE_SLUG=my-workspace plane-agent --transport stdio
```

## Example

Returns the projects of your workspace; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "plane-agent",
        "tool": "plane_list_projects",
        "arguments": {},
    },
)
```

## Tools by purpose

105 tools; 47 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Workspace and people | Read the workspace, its features, the current user, and the workspace and project members. | `plane_update_workspace_features` |
| Projects | List, read and delete projects, read or change their features and read their work log summary. | `plane_delete_project`, `plane_update_project_features` |
| Work items | List, read, create, update and delete work items, including by identifier such as WEB-42. | `plane_create_work_item`, `plane_delete_work_item`, `plane_update_work_item` |
| Search | Search work items across the workspace, with simple or advanced filters. | none |
| Comments | List, read, create, update and delete comments on a work item. | `plane_create_work_item_comment`, `plane_delete_work_item_comment`, `plane_update_work_item_comment` |
| Links and relations | Attach links to work items and relate work items to each other. | `plane_create_work_item_link`, `plane_create_work_item_relation`, `plane_delete_work_item_link`, `plane_remove_work_item_relation`, `plane_update_work_item_link` |
| Activity and work logs | Read a work item's activity history and record or edit time logged against it. | `plane_create_work_log`, `plane_delete_work_log`, `plane_update_work_log` |
| Work item types and properties | Manage work item types and the custom properties on them. | `plane_create_work_item_property`, `plane_create_work_item_type`, `plane_delete_work_item_property`, `plane_delete_work_item_type`, `plane_update_work_item_property`, `plane_update_work_item_type` |
| States and labels | Manage the workflow states and labels of a project. | `plane_create_label`, `plane_create_state`, `plane_delete_state`, `plane_update_state` |
| Cycles | Manage cycles, add, remove or transfer their work items and list archived cycles. | `plane_add_work_items_to_cycle`, `plane_create_cycle`, `plane_delete_cycle`, `plane_remove_work_item_from_cycle`, `plane_transfer_cycle_work_items`, `plane_update_cycle` |
| Modules | Manage modules, add or remove their work items, and archive or restore them. | `plane_add_work_items_to_module`, `plane_archive_module`, `plane_create_module`, `plane_delete_module`, `plane_remove_work_item_from_module`, `plane_unarchive_module`, `plane_update_module` |
| Milestones | Manage milestones and the work items assigned to them. | `plane_add_work_items_to_milestone`, `plane_create_milestone`, `plane_delete_milestone`, `plane_remove_work_items_from_milestone`, `plane_update_milestone` |
| Epics | List, read, create, update and delete epics. | `plane_create_epic`, `plane_delete_epic`, `plane_update_epic` |
| Initiatives | List, read, create, update and delete workspace initiatives. | `plane_create_initiative`, `plane_delete_initiative`, `plane_update_initiative` |
| Intake | Manage the work items submitted to a project's intake queue. | `plane_create_intake_work_item`, `plane_delete_intake_work_item`, `plane_update_intake_work_item` |
| Pages | Create and read project pages. | `plane_create_project_page` |
| Knowledge graph | Load projects, work items and cycles into the knowledge graph. | `plane_ingest_cycles`, `plane_ingest_projects`, `plane_ingest_work_items` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `PLANE_API_KEY` | yes | A Plane API token from your profile settings. |
| `PLANE_WORKSPACE_SLUG` | yes | The workspace name as it appears in your Plane address. |
| `PLANE_BASE_URL` | no | Address of a self-hosted Plane server (Plane cloud by default). |
| `PLANE_TLS_PROFILE` | no | Name of the TLS profile used to verify the server certificate. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
