# Plane

Connects to Plane projects and lists cycles, epics, modules and work items, then creates issues, adds comments and logs work.

**Ask your agent**

- Which work items are in the current cycle?
- How much time was logged on this project?
- What modules and milestones are still open?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Plane tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install plane-agent
```

**What needs your approval.** Anything that changes data asks first, for example `plane_add_work_items_to_cycle`, `plane_add_work_items_to_milestone`, `plane_add_work_items_to_module`, `plane_archive_module`.

## Overview

`plane-agent` wraps the [Plane](https://plane.so/) REST API with typed,
tools conversationally. It provides:

- **`Api`** — a composed REST client (`plane_agent.api_client.Api`) over the Plane
  workspace API, organized by domain (projects, work items, cycles, modules,
  states, initiatives, intake, milestones, workspaces).
- **A broad MCP tool surface** — one typed tool per operation for every Plane
  resource, gated individually by `*TOOL` environment toggles.

The agent **remains inactive when credentials are absent** — a `PLANE_API_KEY`
and `PLANE_WORKSPACE_SLUG` are required before any tool will run.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, uv, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP server and agent, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `Api` client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy a self-hosted Plane instance with Docker.
- :material-sitemap: **[Overview](overview.md)** — ecosystem role, enterprise posture, and architecture.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:PLANE-*` registry.

</div>

## Quick start

```bash
pip install plane-agent
plane-mcp                       # stdio MCP server (default transport)
```

Connect it to a Plane workspace:

```bash
export PLANE_BASE_URL=https://api.plane.so
export PLANE_API_KEY=your_plane_api_key
export PLANE_WORKSPACE_SLUG=your-workspace
plane-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
proxy, DNS).
