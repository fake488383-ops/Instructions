# Governance Engine

Governance Engine is the supervision and policy layer for the Intelligent System. It checks task understanding, Engineer routing, MCP/tool readiness, evidence quality, safety boundaries and completion status.

It is not a coding agent, does not spawn independent LLMs, and does not replace product QA. Actual host/IDE monitoring requires explicit supported host events and evidence.

## Planned components

- `governance_config.json` — governance policy and required checks.
- `supervision.py` — task and handoff supervision.
- `compliance_checker.py` — policy and evidence compliance checks.
- `health_monitor.py` — event-driven health observations.

These are architecture scaffolds, not yet active runtime components. Do not claim governance automation until implementation, server integration and tests are complete.
