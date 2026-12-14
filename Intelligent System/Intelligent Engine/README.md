# Intelligent Engine

Autonomous coordinator for Intelligent System. The Engine contains task intake, canonical 25-Engineer assessment, dependency planning, agent dispatch, evidence validation, final QA, event monitoring, governance, recovery, knowledge, and controlled improvement.

## Readiness-first operation

When the user says Follow AGENTS.md, the IDE AI Agent enters readiness-only mode and must not begin product development until the report returns READY_FOR_DEVELOPMENT. The MCP audit verifies local files and tests; live IDE Agent, AgentGateway, Engineer activation, desktop UI, and external integrations require actual host-side evidence.

## Central Autonomous Tool Lifecycle

All 25 Engineers use Intelligent System/Tool Manager/ as their shared entry point. Engineers choose their domain tools; the manager handles shared discovery, deduplication, usage records, retention, update checks, and cleanup planning.

Core/pinned tools are protected permanently. Every non-permanent tool becomes a cleanup candidate after 30 inactive days. A tool is automatically promoted to permanent only after 5 successful recorded uses across at least 2 distinct Engineers or projects; installation count alone is not enough. Cleanup is dry-run by default and must check active dependencies, scope, authorization, and rollback before removal. Binaries and virtual environments stay in managed runtime/project environments, not Git.

The manager audits adapter capabilities and proposes improvements but never silently modifies or deploys its own code. The Engine coordinates relevant Engineers, the IDE Agent implements approved changes, and QA Automation plus QA Testing verify before adoption. Missing live adapter capabilities are NOT_AVAILABLE, never PASS.

## Execution boundary

The Engine is not an LLM. A connected IDE AI Agent supplies reasoning and host tool execution through an AgentGateway. The Engine validates the gateway contract and execution evidence. Host adapters enforce real workspace and approval boundaries.

The MCP readiness session is in-memory and resets when the server restarts. Rerun verification after a restart.

## Runtime

Python 3.10+, standard library only.
Run unit tests from repository root:
python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v
