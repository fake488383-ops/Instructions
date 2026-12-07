# Intelligence Engine

The Intelligence Engine converts a user request and canonical Engineer capability profiles into a structured development plan.

## Current capability
- Deterministic profile/keyword matching and Engineer recommendations.
- Role-scoped work packets, ordered development phases and required quality gates.
- Explicit READY_FOR_AGENT_REVIEW / NEEDS_AGENT_REVIEW status.

## Boundary
This is a planning component, not an LLM. The connected AI Agent must inspect the project, read full Engineer charters, validate scope and make the final assignment decision. Planning does not execute work or dispatch subagents.

MCP entry: plan_development.
