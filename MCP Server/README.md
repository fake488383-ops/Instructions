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

From the host project root (the framework folder is `Intelligent System/`):

```powershell
py -m venv "Intelligent System/MCP Server/.venv"
& "Intelligent System/MCP Server/.venv/Scripts/python.exe" -m pip install -r "Intelligent System/MCP Server/requirements.txt"
```

Use the resulting absolute Python executable and the absolute `server.py` path in the selected Agent's MCP configuration. Set `AGENTIX_FRAMEWORK_ROOT` to the absolute `Intelligent System` directory. See `../Agent Adapters/config_templates/`.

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
| `record_defect` | Track domain ownership, fix evidence and independent QA retests |
| `get_task_status` | Show missing handoffs, quality gates and unresolved defects |
| `close_task` | Require acceptance evidence, real session IDs, QA gates and defect resolution |

## First connection check

Connect the Agent using its native MCP settings, restart/reload the MCP client if required, and call `framework_status`. It must return 14 Engineers and no missing framework files. Then call `list_engineers`.

A successful MCP handshake is only a connection PASS. Do not report provider subagent dispatch, build, tests, or product runtime as PASS unless those operations were separately performed and evidenced.

## Security

Keep STDIO local. Do not expose this server over an unauthenticated network. Do not put API keys or provider credentials in committed config files. The MCP tools do not accept arbitrary filesystem paths or shell commands.

## Agent-managed first-time installation

The active coding agent is expected to install and connect this service automatically when instructed to follow the project-root AGENTS.md; the user should not need to run setup commands manually or issue separate MCP-connection prompts.

- Inspect the existing framework-local .venv and dependency state first; reuse it when healthy.
- If absent or invalid, create the local virtual environment and install requirements.txt.
- Discover the exact host's documented native MCP configuration. Merge the service entry with absolute paths and STDIO transport; preserve unrelated settings and existing MCP servers.
- Reload the host MCP client using supported controls, then invoke framework_status and list_engineers and verify the canonical 14-role registry.
- Reuse an already connected healthy service rather than creating duplicate entries or environments.
- Continue to provider-adapter setup separately: MCP connection does not prove independent subagent dispatch.

The user's standing authorization covers these routine in-scope setup and configuration actions. Host-enforced authentication, user-only approval, UAC, quotas, billing and security restrictions remain in force and must never be bypassed.

## Governance completion enforcement

The MCP Server imports `Governance Engine/governance_controller.py` and calls its fail-closed evaluator from `close_task`. Use `record_defect` to track domain ownership and require fix, independent manual retest and automated retest evidence before resolving a defect. A task cannot close unless acceptance is met with evidence, every selected Engineer has a PASS handoff with a provider session ID and evidence reference, every required gate is PASS with evidence or NOT APPLICABLE with a reason, and all defects are resolved with retest evidence.

The MCP ledger validates that these fields are present; it cannot independently authenticate a provider session ID or prove that an external evidence URI is retrievable. The active host and Connection Bridge must verify those facts before recording PASS. MCP connectivity is never dispatch proof.
