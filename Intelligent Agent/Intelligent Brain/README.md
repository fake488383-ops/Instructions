# Intelligent Brain

Intelligent Brain is the single central brain of the Intelligent Agent. It owns the complete operational lifecycle and all internal monitoring, governance, verification and quality-control responsibilities. There is no separate Monitor, Evaluation Engine or Evolution Engine.

## Responsibilities
- Receive and analyze the user's task brief, clarify its goal, constraints and expected outcome, and maintain task identity, lifecycle, checkpoints and evidence. Do not create technical decomposition, solutions or implementation plans.
- Activate all exactly 25 Engineers for every normal development task. Each APPLICABLE Domain Engineer creates its own technical plan, planned_files and explicit execution_dependencies. Intelligent Agent coordinates the plans into a dependency graph and issues per-deliverable READY_TO_START clearance; independent deliverables may run in parallel and dependent deliverables wait for their named prerequisites. Collect all 25 assessments before final QA/completion.
- Require every Domain Engineer to independently decide APPLICABLE/NOT_APPLICABLE for its own domain. Each APPLICABLE Engineer creates its own domain-specific technical plan and owns its implementation; NOT_APPLICABLE Engineers report their rationale without planning implementation.
- Coordinate all Engineer-owned plans without rewriting them; build the dependency graph, validate architecture/interface/resource prerequisites, serialize conflicting writes, issue per-deliverable execution clearance, and coordinate domain ownership, file claims and approved file placement.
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
