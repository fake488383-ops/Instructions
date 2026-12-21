# Intelligent Brain

`Intelligent Brain` is the backend runtime of the `Intelligent Agent`. It owns task intake, analysis, orchestration decisions, Engineer activation, monitoring and coordination. The separate MCP Server is only a communication gateway for external AI clients.

## Responsibilities

- Provide the HTTP API used by the MCP Server.
- Receive and persist incoming tasks.
- Own task analysis and orchestration.
- Coordinate the exact 25 domain Engineers through the Intelligent Agent workflow.
- Track task state and return structured status/results.
- Keep MCP protocol and client-specific connection configuration out of the Brain.

## Current HTTP API

Start the service from the repository root:

```bash
python "Intelligent Agent/Intelligent Brain/server.py"
```

Default bind address: `127.0.0.1:8765`.

Optional environment variables:

| Variable | Default | Purpose |
|---|---|---|
| `INTELLIGENT_BRAIN_HOST` | `127.0.0.1` | Local bind host |
| `INTELLIGENT_BRAIN_PORT` | `8765` | HTTP API port |
| `INTELLIGENT_BRAIN_DATA_DIR` | `Intelligent Brain/Runtime` | SQLite task database directory |

### Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health and capability status |
| POST | `/tasks` | Validate and persist a task |
| GET | `/tasks/{task_id}` | Retrieve a persisted task |

Example task request:

```json
{
  "task": "Describe the work to be performed",
  "project_root": "C:/path/to/project"
}
```

The task-intake endpoint returns HTTP `202 Accepted` and a `task_id`. Task records are stored in SQLite under the Runtime directory.

## Important implementation boundary

The HTTP transport and persistent task-intake API are implemented. The current API deliberately reports `task_orchestration` and `engineer_activation` as `not_configured`. An accepted task means it was received and saved; it does not mean the 25 Engineers were activated or that implementation began.

The next implementation stage is the Brain's orchestration runtime: task analysis, the 25/25 Engineer assessment gate, relevant Engineer execution coordination, QA Automation and QA Testing, retry handling, and final reporting. Do not report development readiness until those workflows are actually integrated and tested.

## Boundaries

- MCP Server only exposes MCP tools and forwards HTTP requests.
- Intelligent Brain owns analysis and orchestration.
- Engineers remain restricted to their own domains.
- Do not modify the repository-root `AGENTS.md`.
