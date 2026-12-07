# Agentix Shared MCP Server

One local MCP service shared by compatible AI coding agents. This is the **single framework connection**. It provides a common 14-Engineer registry, deterministic development planning, role-scoped work packets, safe execution contracts, quality plans, task ledger, handoff records, verification evidence and a strict completion gate.

## Responsibilities and limits

- One service implementation; configure each AI Agent as an MCP client.
- Local STDIO transport is the default and is suitable for a single Windows development machine.
- The service loads the active 14-role roster from the repository-root `Development Engineers/`; the original `Intelligent System/Engineers Teams/` source copy is preserved.
- Every prepared task starts with Architecture review, runs relevant domain Engineers sequentially, then runs QA Testing Engineer and QA Automation Engineer in that order. Governance performs the final completion decision.
- The service stores shared task state under `.runtime/task_ledger.json` and verified project knowledge under `.runtime/knowledge_store.json`.
- It does not edit product source, execute arbitrary shell commands, build applications, run tests or spawn provider subagents.
- The active AI Agent performs implementation, build/test/runtime checks and records their actual evidence through MCP tools.
- Where the host has native subagent tools, the active Agent may use them directly. No separate Connection Bridge or provider connection is part of this framework.
- If native subagents are unavailable, the active Agent coordinates Engineer responsibilities within its own session and reports that limitation honestly.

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
| `plan_development` | Build an ordered Engineer orchestration plan, work packets and quality gates |
| `prepare_development_task` | One-call planning, task creation, execution contract and quality plan |
| `get_execution_contract` | Define safe host-agent execution boundaries |
| `get_quality_plan` | Prepare required test and evidence gates |
| `framework_capabilities` | Report framework modules and adapter templates |
| `remember_project_knowledge` | Store verified, evidence-backed, non-secret project facts |
| `search_project_knowledge` | Search persistent project knowledge using lexical matching |
| `start_task` | Create a shared task record and required quality gates |
| `record_engineer_handoff` | Record an assigned Engineer's handoff and evidence; use `same_session` when work stayed in the active Agent session |
| `record_verification` | Record actual build, tests, runtime, security or acceptance results |
| `record_defect` | Track domain ownership, fix evidence and independent QA retests |
| `get_task_status` | Show missing handoffs, quality gates and unresolved defects |
| `close_task` | Require acceptance evidence, real provider session IDs only when independent native subagent sessions were used, QA gates and defect resolution |

## First connection check

Connect the Agent using its native MCP settings, reload the MCP client if required, then call `framework_status` and `list_engineers`. Expect 14 valid Engineers and no missing framework files. Reuse an existing healthy MCP connection rather than creating duplicates.

A successful MCP handshake verifies the framework connection only. Call `framework_status`, `list_engineers`, and `plan_development` to confirm that all 14 copied roles are loaded and the sequential QA workflow is returned. Do not report native subagent dispatch, builds, tests or product runtime as PASS unless those operations were separately performed and evidenced.

## Security

Keep STDIO local. Do not expose this server over an unauthenticated network. Do not put API keys or provider credentials in committed config files. The MCP tools do not accept arbitrary filesystem paths or shell commands.

## Agent-managed setup

The active coding agent performs first-time setup automatically:
1. Identify the exact host and its documented native MCP configuration.
2. Reuse a healthy framework virtual environment and MCP configuration; otherwise install declared requirements and merge the single server entry using absolute paths.
3. Preserve unrelated host settings and existing MCP servers.
4. Reload the host MCP client, then invoke `framework_status` and `list_engineers`.
5. Do not create a second server or a separate Connection Bridge/provider connection.

Host authentication, user-only approval, UAC, quotas, billing and security restrictions remain in force.

## Governance completion enforcement

The MCP Server imports `Governance Engine/governance_controller.py` and calls its fail-closed evaluator from `close_task`. Use `record_defect` to track domain ownership and require fix, independent manual retest and automated retest evidence before resolving a defect. A task cannot close unless acceptance is met with evidence, every selected Engineer has a valid handoff and evidence reference; independent native subagent handoffs also require a real provider session ID, every required gate is PASS with evidence or NOT APPLICABLE with a reason, and all defects are resolved with retest evidence.

The ledger validates recorded fields; it cannot independently authenticate an external session or prove an artifact is retrievable. The active Agent must record only evidence it actually verified.
