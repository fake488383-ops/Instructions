# Intelligent System

Intelligent System is the single gateway between a compatible AI agent and the Engineer Team.

## Architecture

`AI Agent (MCP host) -> Intelligent System (MCP server) -> Engineer Team (18 role instruction sets)`

The connected AI agent remains the execution host. Intelligent System discovers the configured roles, selects relevant engineers, returns each engineer's authoritative instructions and a scoped dispatch contract, and records the agent's reported result.

**Important:** Engineer folders are role definitions and operating instructions, not 18 independently deployed LLM processes. This implementation does not spawn separate AI agents or execute project code on its own.

## Files

- `server.py` — MCP server and task-routing tools.
- `intelligent_system.config.json` — system, routing, lifecycle and safety configuration.
- `requirements.txt` — Python dependency.
- `AGENT_MCP_CONFIG.example.json` — generic MCP host configuration example.
- `Engineer Team/` — authoritative 18-engineer definitions and shared autonomy standard.

All Intelligent System runtime/configuration files stay directly in this folder. Do not create a separate connector folder.

## Requirements

- Python 3.10 or newer.
- A compatible MCP host that supports MCP over stdio.
- Access to this project folder.

## Install and run (Windows PowerShell)

From the `Intelligent System` folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe server.py
```

The server communicates over standard input/output. Do not add print/debug output to stdout; use stderr or the host's logging facilities.

## Connect an AI agent

Configure the agent's MCP settings with the equivalent of:

```json
{
  "mcpServers": {
    "intelligent-system": {
      "command": "C:/FULL/PATH/TO/PROJECT ROOT FOLDER/Intelligent System/.venv/Scripts/python.exe",
      "args": [
        "C:/FULL/PATH/TO/PROJECT ROOT FOLDER/Intelligent System/server.py"
      ]
    }
  }
}
```

Replace the example paths with the actual absolute path on the machine running the agent. The exact settings file/location depends on the MCP host. Keep the command and args as separate fields. Do not put API keys or passwords in this file.

## MCP tools exposed

| Tool | Purpose |
|---|---|
| `system_status` | Check gateway/team readiness. |
| `run_self_check` | Validate engineer files, team count and routing references. |
| `list_engineers` | List the configured engineer roles and boundaries. |
| `get_engineer_instructions` | Read one role's `ENGINEER.md`. |
| `dispatch_task` | Select relevant engineers and return scoped assignments/instructions. |
| `report_task_result` | Record the connected agent's actual task result and evidence. |
| `get_task_status` | Retrieve task status during the current server session. |
| `diagnose_system` | Diagnose local configuration and Engineer Team issues. |
| `recover_system` | Attempt bounded, safe in-process recovery and verify the result. |

## Task flow

1. The AI agent calls `system_status`, `run_self_check`, and `list_engineers` when it connects.
2. Health checks reload and validate authoritative configuration. Before a core Engineer operation, the server makes one bounded reload/validation attempt and blocks the operation if the system remains unhealthy.
3. The agent can call `diagnose_system` to inspect local failures and `recover_system` to request a bounded recovery attempt.
4. The agent calls `dispatch_task` with the user's request and acceptance criteria.
5. Intelligent System selects relevant engineers (or honors explicit `requested_engineers`) and returns instructions, scope, boundaries, dependencies, evidence and handoffs.
6. The connected AI agent executes the work, observing project instructions, permissions and engineer ownership boundaries.
7. The agent calls `report_task_result` with the actual status, changed paths and evidence.
8. The agent can call `get_task_status` to retrieve the latest report.

## Routing behavior

Automatic routing uses configurable keyword matching against the task description and returns up to four relevant roles. If no role matches, Architecture Engineer is returned for initial scoping. This is a deterministic first-pass router, not an LLM semantic classifier; the connected agent should review relevance and request a corrected dispatch if needed.

## Self-healing and recovery

- Recovery is bounded and event-driven: health checks run on status/self-check calls and before core Engineer operations; each core operation gets one safe configuration reload and validation attempt, and remains blocked if health is still degraded.
- Recovery can reload valid on-disk JSON configuration into memory, preserve the last-known-good in-memory configuration when reload fails, and revalidate Engineer instruction files and routing references.
- `diagnose_system` reports local configuration and Engineer Team problems. `recover_system` attempts safe in-process recovery and reports whether the system remains blocked.
- The server does not silently rewrite source/configuration files, install packages, change permissions, or perform destructive repairs. Missing or corrupted source files require restoration from a trusted source.
- This is not a continuous external watchdog. An MCP stdio server cannot guarantee that it can restart itself after its own process exits, nor can it independently restart VS Code or reconnect a disconnected AI Agent. The MCP host must restart/reconnect the server and verify the live handshake and tool discovery.
- Local `READY` means only that configuration and Engineer instruction checks passed. It does not prove that the AI Agent host is connected or that the host discovered/can call every tool.

## Task state and limitations

- Task records are held in memory and are cleared when the MCP server restarts.
- The server reads the live `TEAM_CONFIG.json` and role `ENGINEER.md` files at startup/on request.
- It does not access or edit the user's project files, run shell commands, install project dependencies, or deploy code.
- It does not create independent AI workers. The connected agent performs the work using the returned role instructions.
- Paid, privileged, destructive, external-data-transfer and production-impacting actions still require approval.
- An MCP server process must be started by the MCP host; adding files to GitHub alone does not establish a live connection.

## Verification

Run:

```powershell
.\.venv\Scripts\python.exe -m compileall -q server.py
.\.venv\Scripts\python.exe -c "import json; json.load(open('intelligent_system.config.json', encoding='utf-8')); json.load(open('Engineer Team/TEAM_CONFIG.json', encoding='utf-8')); print('JSON OK')"
```

A successful local startup and MCP handshake must still be verified on the machine and host that will run the agent.
