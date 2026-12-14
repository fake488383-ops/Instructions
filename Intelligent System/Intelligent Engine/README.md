# Intelligent Engine

Autonomous coordinator for Intelligent System. The Engine contains task intake, canonical 25-Engineer assessment, dependency planning, agent dispatch, evidence validation, final QA, event monitoring, governance, recovery, knowledge, and controlled improvement modules.

## Readiness-first operation

When the user says **Follow AGENTS.md**, the IDE AI Agent must enter readiness-only mode. It must not begin product development until the readiness report returns `READY_FOR_DEVELOPMENT`.

The first-run audit is exposed through the Intelligent System MCP Server:

1. `verify_agent_connection` proves a live IDE Agent-to-MCP tool round trip.
2. `run_readiness_audit` checks local Engine files, imports, configuration, Engineer profiles, CI workflow, and Python unit tests.
3. All 25 Engineer roles must complete real readiness checks in canonical order, with evidence recorded using `record_engineer_readiness`.
4. Required live integration checks must be recorded using `record_runtime_check`.
5. `get_readiness_report` is the final development gate.

The local audit does not claim that the live IDE Agent, AgentGateway, Engineer activation, desktop UI, or external integrations passed. Those require actual host-side evidence.

## Central Tool Management

All 25 Engineers request tool discovery and access through `Intelligent System/Tool Manager/`. The central manager maintains a shared metadata registry, deduplicates discovered tool records, tracks requesting Engineer roles, and routes installation requests through the connected IDE Agent adapter. Tool binaries and virtual environments belong in their appropriate runtime/project environments; they must not be committed into the repository. Use isolated environments when tool versions or dependencies conflict. Engineer-local duplicate tool-manager implementations are not used.

## Execution boundary

The Engine is not an LLM. A connected IDE AI Agent supplies reasoning and host tool execution through an AgentGateway. The Engine validates the gateway contract and execution evidence. Host adapters must enforce real workspace and approval boundaries.

The readiness session in the MCP Server is currently in-memory and resets when the server restarts. Rerun verification after a restart.

## Runtime

Python 3.10+, standard library only for the Engine.

Run unit tests from the repository root:

```powershell
python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v
```
