# Intelligent Engine

Autonomous coordinator for Intelligent System. The Engine contains task intake, canonical 25-Engineer assessment, dependency planning, agent dispatch, evidence validation, final QA, event monitoring, governance, recovery, knowledge, and controlled improvement.

## Readiness-first operation

When the user says Follow AGENTS.md, the IDE AI Agent enters readiness-only mode and must not begin product development until the report returns READY_FOR_DEVELOPMENT. The MCP audit verifies local files and tests; live IDE Agent, AgentGateway, Engineer activation, desktop UI, and external integrations require actual host-side evidence.

A readiness audit is not a substitute for application QA. If an existing runnable application is clearly part of the inspected workspace, QA Testing Engineer may perform a non-destructive launch/smoke check without changing product features. If no runnable application exists, record discovery evidence and APPLICATION_NOT_PRESENT; do not invent an artifact or claim launch success.

## Central Autonomous Tool Lifecycle

All 25 Engineers use Intelligent System/Tool Manager/ as their shared entry point. Engineers choose their domain tools; the manager handles shared discovery, deduplication, usage records, retention, update checks, and cleanup planning.

Core/pinned tools are protected permanently. Every non-permanent tool becomes a cleanup candidate after 30 inactive days. A tool is automatically promoted to permanent only after 5 successful recorded uses across at least 2 distinct Engineers or projects; installation count alone is not enough. Cleanup is dry-run by default and must check active dependencies, scope, authorization, and rollback before removal. Binaries and virtual environments stay in managed runtime/project environments, not Git.

The manager audits adapter capabilities and proposes improvements but never silently modifies or deploys its own code. The Engine coordinates relevant Engineers, the IDE Agent implements changes, and QA Automation plus QA Testing verify before adoption. Missing live adapter capabilities are NOT_AVAILABLE, never PASS.

## QA ownership and evidence

- QA Automation Engineer independently runs relevant real automated checks and records exact commands, exit codes, counts, tool versions, failures, and artifact locations.
- QA Testing Engineer independently discovers and launches the actual changed application artifact, exercises relevant real UI/user workflows, and records artifact identity, launch/process status, observed behavior, defects, and evidence.
- A successful process start alone is not proof of functional/UI success. If desktop access or an expected artifact is unavailable, report BLOCKED and the precise reason. Use NOT_APPLICABLE only with evidence that the task has no relevant runnable application.
- The coordinator must not mark QA complete while either required QA stage is FAIL or BLOCKED. Failures return to the owning Engineer for repair and retest.

## Execution boundary

The Engine is not an LLM. A connected IDE AI Agent supplies reasoning and host tool execution through an AgentGateway. The Engine validates the gateway contract and execution evidence. Host adapters enforce real workspace and approval boundaries.

## Runtime

Python 3.10+, standard library only.
Run unit tests from repository root:
python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v
