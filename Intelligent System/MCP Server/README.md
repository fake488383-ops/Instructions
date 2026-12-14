# Intelligent System MCP Server

This is the single stdio MCP endpoint for compatible IDE AI agents, including Kilo Code.

## First-run readiness workflow

The first user command is **Follow AGENTS.md**. The IDE Agent must:

1. Call `verify_agent_connection` to prove a live MCP request/response round trip.
2. Call `run_readiness_audit` to check the local Engine structure, configuration, Engineer profiles, CI workflow, imports, and Python tests.
3. Review and activate all 25 Engineer roles in the canonical order. Record each real check with `record_engineer_readiness`; a failed role must be fixed and retested before the next role.
4. Execute the required integration checks and record their actual evidence with `record_runtime_check`.
5. Call `get_readiness_report`. Development is allowed only when it returns `READY_FOR_DEVELOPMENT`.

## Available MCP tools

- `system_status`
- `get_system_capabilities`
- `list_engineers`
- `get_engineer_instructions`
- `verify_agent_connection`
- `run_readiness_audit`
- `record_engineer_readiness`
- `record_runtime_check`
- `get_readiness_report`

## Important boundaries

- A green MCP indicator alone is not the complete readiness proof; the agent must successfully call the verification tool.
- Local unit-test success does not prove live gateway execution, Engineer activation, or desktop UI behavior.
- Evidence fields must describe real operations and outputs. Never fabricate PASS results.
- The Owner's standing authorization covers ordinary actions inside the approved project/workspace; do not repeatedly ask for routine per-action approval. Use safeguards for project changes: inspect ownership and dependencies, preserve rollback for risky work where practical, and verify results. This authorization does not bypass OS/host permissions, authentication, sandboxing, security controls or safety boundaries. External-account, system-wide, production-impacting and sensitive credential operations remain outside default project scope.
- Retry actionable failures until they pass. If a blocker requires unavailable credentials, external access, user approval, or a host capability, report it as BLOCKED rather than looping forever or claiming readiness.
- Readiness records are held in memory for the current MCP server process and reset when that process restarts. Run the audit again after a restart.

## Setup

1. Use Python 3.10 or newer.
2. Install dependencies with `python -m pip install -r "Intelligent System/MCP Server/requirements.txt"`.
3. Configure the MCP client using `mcp-client.example.json`, replacing example paths with absolute local paths.
4. Restart or reload the IDE MCP server.
5. In Kilo Code, call `verify_agent_connection` and `get_system_capabilities`.

## Implementation boundary

The Intelligent Engine implementation is present in `Intelligent System/Intelligent Engine/`. Its live task execution requires the IDE Agent to provide a real AgentGateway. The readiness tools collect evidence; they do not pretend to supply a missing host gateway or perform desktop UI tests themselves.
