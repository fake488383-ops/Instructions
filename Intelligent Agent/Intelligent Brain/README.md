# Intelligent Brain

Intelligent Brain is the single central brain of the Intelligent Agent. It owns the complete operational lifecycle and all internal monitoring, governance, verification and quality-control responsibilities. There is no separate Monitor, Evaluation Engine or Evolution Engine.

## Responsibilities
- Receive, understand, decompose and plan tasks; maintain task identity, lifecycle, checkpoints and evidence.
- Activate all exactly 25 Engineers for every normal development task and collect all 25 independent assessments before implementation (25/25 gate).
- Let all 23 Domain Engineers independently decide applicability in their own domains; coordinate applicable implementation while QA Engineers acknowledge activation and later perform independent final QA.
- Coordinate architecture adherence, domain ownership, file claims, dependencies, project cleanliness and approved file placement.
- Coordinate task-scoped tool discovery and installation requests through Tool Manager.
- Track progress, validate reports, enforce permissions and domain boundaries, inspect test/build/launch evidence, and make evidence-backed PASS/FAIL/BLOCKED decisions.
- Coordinate Engineer self-tests, both QA roles, evidence-backed repairs, bounded retries and regression retests.
- Run Follow AGENTS.md in READINESS_ONLY mode without product development changes.
- Learn only from verified outcomes; require regression evidence and rollback references before promoting improvements.
- Produce a truthful Task Final Report as a Markdown pipe table.

## Boundaries
- Connected IDE AI Agent performs authorized host operations, commands, builds, tests and GUI interactions through MCP. Brain plans, coordinates and verifies; it never pretends to have executed host actions.
- Engineers perform actual technical work only inside their assigned domains.
- MCP Server is only the connection, permission-gated capability and passive raw-evidence gateway. It contains no orchestration or business decisions.
- Tool Manager remains the shared tool-management component.
- Monitoring, audit and verification are internal Brain mechanisms, not a separate component or folder.

## Layout
- Runtime/Brain.py — single runtime entry point and workflow implementation.
- Identity/ — identity, instructions and capabilities.
- Governance/ — configuration and permission boundaries.
- Knowledge/ — verified reusable system-level lessons.
- Logs/ and runtime/ — operational records and generated state.
- Tests/ — Brain and workflow regression suites.

Plans, file presence and PASS labels are not proof of execution. Every claimed operation requires fresh, inspectable host/MCP evidence.
