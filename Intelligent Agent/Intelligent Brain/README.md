# Intelligent Brain

Intelligent Brain is the single central brain of the Intelligent Agent. It owns the complete operational lifecycle and all internal monitoring, governance, verification and quality-control responsibilities. There is no separate Monitor, Evaluation Engine or Evolution Engine.

## Responsibilities
- Receive and analyze the user's task brief, clarify its goal, constraints and expected outcome, and maintain task identity, lifecycle, checkpoints and evidence. Do not create technical decomposition, solutions or implementation plans.
- Activate all exactly 25 Engineers for every normal development task. Each APPLICABLE Domain Engineer may implement after its own valid assessment and non-empty technical plan; it never waits for the other 24 assessments. Collect and validate all 25 assessments before final QA/completion.
- Require every Domain Engineer to independently decide APPLICABLE/NOT_APPLICABLE for its own domain. Each APPLICABLE Engineer creates its own domain-specific technical plan and owns its implementation; NOT_APPLICABLE Engineers report their rationale without planning implementation.
- Coordinate architecture adherence, domain ownership, file claims, dependencies, project cleanliness and approved file placement.
- Coordinate task-scoped tool discovery and installation requests through Tool Manager.
- Track progress, validate reports, enforce permissions and domain boundaries, inspect test/build/launch evidence, and make evidence-backed PASS/FAIL/BLOCKED decisions.
- Coordinate Engineer self-tests, both QA roles, evidence-backed repairs, bounded retries and regression retests.
- Run Follow AGENTS.md in READINESS_ONLY mode without product development changes.
- Learn only from verified outcomes; require regression evidence and rollback references before promoting improvements.
- Produce a truthful Task Final Report as a Markdown pipe table.

## Boundaries
- Connected IDE AI Agent performs authorized host operations, commands, builds, tests and GUI interactions through MCP. Brain analyzes the task brief, activates Engineers, coordinates their independent plans and verifies evidence; it never creates their technical plans or pretends to have executed host actions.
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
