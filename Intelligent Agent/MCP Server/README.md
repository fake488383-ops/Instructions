# MCP Server

MCP Server is the connection gateway between compatible AI clients and the Intelligent Agent domain.

## Request flow

```text
AI Agent
   |
   | MCP (stdio)
   v
MCP Server
   |
   | HTTP API
   v
Intelligent Brain
   |
   +--> Task analysis
   +--> Activate and coordinate the 25 Engineers
   +--> Manage execution, verification and reporting
```

## Responsibilities

- Accept MCP connections over the standard stdio transport.
- Expose a small, stable set of MCP tools.
- Forward requests and responses to Intelligent Brain.
- Return clear connection and API errors.
- Keep task analysis, Engineer activation, orchestration and execution out of this server.

## Exposed MCP tools

| Tool | Purpose |
|---|---|
| `intelligent_brain_status` | Check the Brain service health endpoint. |
| `submit_task` | Forward a task to the Brain task-intake endpoint. |
| `get_task_status` | Retrieve a task by its ID from the Brain. |

## Requirements

Python 3.10 or newer is recommended.

Install dependencies:

```bash
python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"
```

## Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `INTELLIGENT_BRAIN_URL` | `http://127.0.0.1:8765` | Base URL of the Intelligent Brain API. |
| `INTELLIGENT_PROJECT_ROOT` | Empty | Optional default workspace root forwarded with new tasks. |
| `INTELLIGENT_BRAIN_TIMEOUT` | `30` | Brain API request timeout in seconds. |

## Start command

Run from the project root:

```bash
python "Intelligent Agent/MCP Server/server.py"
```

The server uses MCP stdio transport. Configure each MCP-compatible AI client to launch this command using its own MCP configuration format. Do not create duplicate client configuration files inside this folder.

## Required Brain API contract

The gateway expects the Intelligent Brain service to implement:

- `GET /health` — service health response.
- `POST /tasks` — accepts JSON containing `task` and optional `project_root`; returns a task identifier and initial status.
- `GET /tasks/{task_id}` — returns the current task status and available result.

The Brain API is a separate implementation. Until it is running and these endpoints are implemented, the MCP tools can be discovered by a client but task operations will return `BRAIN_UNAVAILABLE` or an HTTP error. An MCP handshake alone does not prove that the Brain or Engineer workflow is operational.

## Security and scope

- The gateway does not execute shell commands or edit project files.
- It forwards only the defined API requests to the configured Brain URL.
- Workspace authorization and all task-level permissions must be enforced by Intelligent Brain and the connected AI client's host environment.
