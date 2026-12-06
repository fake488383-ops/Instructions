# Governance Engine

Governance Engine is the supervisory policy layer for the 14 specialist Engineers. It is not an additional Engineer and does not replace QA Testing Engineer or QA Automation Engineer.

## Responsibilities
- Read the user's request and derive scope, acceptance criteria, risks and affected components.
- Assess all 14 capability profiles; activate only relevant domain owners.
- Require one accountable owner per work item, bounded scope, dependencies and handoff evidence.
- Use the MCP Server task ledger to coordinate task state across connected AI Agent clients.
- Require domain self-checks, independent QA where applicable, and Release Engineer build/release checks.
- Track actual build, test and runtime results. Route failures to the correct domain owner and require retesting.
- Apply the completion policy in `completion_gate.json`; do not report COMPLETE while a required gate is missing or failed.

## Boundary
MCP provides shared tools and a shared ledger. It does not create provider subagent sessions. The active AI Agent must use its host's documented agent/subagent API when available. A missing provider-native dispatch capability is BLOCKED, not a successful Engineer connection.

## Source of role authority
The canonical role charters, profiles, registry, QA policy and detailed engineering governance remain in `../Engineers Teams/`. Do not duplicate the 14 Engineer definitions here.
