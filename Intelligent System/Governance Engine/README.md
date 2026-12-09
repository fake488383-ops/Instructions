# Governance Engine

Governance Engine is now an initial runtime-connected supervision and policy layer. It is not a coding agent and does not replace product QA.

## Implemented components

- `supervision.py` — reviews task lifecycle, status and evidence presence.
- `compliance_checker.py` — validates supplied structured check records and flags missing evidence.
- `health_monitor.py` — summarizes explicitly reported agent events.
- `server.py` loads these components and exposes `governance_review_task`, which returns `COMPLIANT_FOR_REVIEW` or `FOLLOW_UP_REQUIRED`; it does not independently certify test execution.

## Monitoring boundary

The MCP server can only monitor events the connected AI Agent host explicitly sends through `record_agent_activity`. It cannot silently observe VS Code, Terminal, Problems, Debug Console, or agent internal reasoning. Missing host events and unavailable diagnostics remain NOT VERIFIED.

## Verification status

Governance unit/integration tests passed in GitHub Actions run #58. Live MCP host discovery and real external event-delivery verification remain pending. Do not claim full governance readiness until these checks pass.
