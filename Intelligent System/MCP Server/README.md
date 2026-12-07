# Agentix Shared MCP Server

One local MCP service shared by compatible AI coding agents. This is a development-coordination service, not the conversational AI backend used by the product's UI button. It provides a common 14-Engineer registry, task ledger, domain handoff records, verification evidence records, and a strict completion gate.

## Responsibilities and limits

- One service implementation; configure each AI Agent as an MCP client.
- Local STDIO transport is the default and is suitable for a single Windows development machine.
- The service stores shared task state under `.runtime/task_ledger.json`.
- It does not edit product source, execute arbitrary shell commands, build applications, run tests, or spawn provider subagents.
- The active AI Agent still performs implementation, build/test/runtime checks and records their actual evidence.
- MCP connectivity does not prove independent Engineer dispatch. That requires a separately verified provider-native adapter.

## Install on Windows

From the host project root (the framework folder is `Autonomous Development/`):

```powershell
py -m venv "Autonomous Development/MCP Server/.venv"
& "Autonomous Development/MCP Server/.venv/Scripts/python.exe" -m pip install -r "Autonomous Development/MCP Server/requirements.txt"
```

Use the resulting absolute Python executable and the absolute `server.py` path in the selected Agent's MCP configuration. Set `AGENTIX_FRAMEWORK_ROOT` to the absolute `Autonomous Development` directory. See `../Agent Adapters/config_templates/`.

## Available MCP tools

| Tool | Purpose |
|---|---|
| `framework_status` | Validate framework location and canonical 14-role registry |
| `list_engineers` | List all valid Engineer profiles |
| `get_engineer_profile` | Read a complete charter and capability profile |
| `assess_task` | Score all role profiles and suggest relevant owners |
| `start_task` | Create a shared task record and required quality gates |
| `record_engineer_handoff` | Record an assigned Engineer's handoff and evidence |
| `record_verification` | Record actual build, tests, runtime, security or acceptance results |
| `get_task_status` | Show missing handoffs and quality gates |
| `close_task` | Refuse completion until required gates have PASS evidence |

## First connection check

Connect the Agent using its native MCP settings, restart/reload the MCP client if required, and call `framework_status`. It must return 14 Engineers and no missing framework files. Then call `list_engineers`.

A successful MCP handshake is only a connection PASS. Do not report provider subagent dispatch, build, tests, or product runtime as PASS unless those operations were separately performed and evidenced.

## Security

Keep STDIO local. Do not expose this server over an unauthenticated network. Do not put API keys or provider credentials in committed config files. The MCP tools do not accept arbitrary filesystem paths or shell commands.
