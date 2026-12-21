# Intelligent Brain

Intelligent Brain is the single central brain of the Intelligent Agent. It owns the complete operational lifecycle and all internal monitoring, governance, verification and quality-control responsibilities. There is no separate Monitor or Evaluation Engine.

## Responsibilities
- Receive and analyze the user's task brief, clarify its goal, constraints and expected outcome, and maintain task identity, lifecycle, checkpoints and evidence. Do not create technical decomposition, solutions or implementation plans.
- Activate all exactly 25 Engineers together for every normal development task and collect their independent assessments before implementation. No implementation starts until the complete 25/25 assessment gate passes. Each APPLICABLE Domain Engineer creates its own technical plan, planned_files and explicit execution_dependencies; after the global gate, Intelligent Agent coordinates the plans into a dependency graph and issues per-deliverable READY_TO_START clearance. Independent deliverables may run in parallel and dependent deliverables wait for their named prerequisites.
- Require every Domain Engineer to independently decide APPLICABLE/NOT_APPLICABLE for its own domain. Each APPLICABLE Engineer creates its own domain-specific technical plan and owns its implementation; NOT_APPLICABLE Engineers report their rationale without planning implementation.
- Coordinate all Engineer-owned plans without rewriting them; build the dependency graph, validate architecture/interface/resource prerequisites, serialize conflicting writes, issue per-deliverable execution clearance, and coordinate domain ownership, file claims and approved file placement.
- Coordinate task-scoped tool discovery and installation requests through Tool Manager.
- Track progress, validate reports, enforce permissions and domain boundaries, inspect test/build/launch evidence, and make evidence-backed PASS/FAIL/BLOCKED decisions.
- Classify every defect using one primary ownership keyword: `PROJECT_DEFECT` means the relevant Domain Engineer owns product/application repair and self-test; `INTELLIGENT_AGENT_DEFECT` means Intelligent Brain owns framework/operational diagnosis, repair decisions, dispatch, verification and closure. The connected IDE AI Agent executes authorized host operations; restricted bootstrap recovery is allowed only if Brain itself cannot start, after which control returns to Brain. MCP Server remains passive.
- Coordinate Engineer self-tests, both QA roles, evidence-backed repairs and regression retests through an unbounded evidence-driven recovery controller. Never impose a fixed retry count for recoverable failures; every failed attempt requires new diagnosis/strategy, durable checkpointing, targeted/regression QA and a fresh Brain audit. Pause only for a proven external/authority/safety hard blocker.
- Own controlled self-evolution of Brain runtime, policies, schemas and tests: checkpoint before changes, make minimal reversible changes, run focused and full relevant regressions, obtain independent QA, then retain or roll back. Store only evidence-verified lessons and revalidate them before reuse.
- Run Follow AGENTS.md in READINESS_ONLY mode without product development changes.
- During READINESS_ONLY, broadcast activation to all 25 Engineers simultaneously. Each independently submits one report: ACTIVATED/ACTIVATION_FAILED, read-only domain inspection (paths/assets/missing items), and findings/evidence. Collect and validate all 25 separate reports (25/25); do not use READY/NOT_READY or APPLICABLE/NOT_APPLICABLE as readiness labels.
- Produce a truthful Task Final Report as a Markdown pipe table.

## Boundaries
- Connected IDE AI Agent performs authorized host operations, commands, builds, tests and GUI interactions through MCP. Brain analyzes the task brief, activates Engineers, coordinates their independent plans and verifies evidence; it never creates their technical plans or pretends to have executed host actions.
- Engineers perform actual technical work only inside their assigned domains.
- MCP Server is only the connection, permission-gated capability and passive raw-evidence gateway. It contains no orchestration or business decisions.
- Tool Manager remains the shared tool-management component.
- Monitoring, audit and verification are internal Brain mechanisms.


## Autonomous MCP Recovery Controller

- `Runtime/RecoveryController.py` performs a safe local MCP preflight: discovers supported client configs, validates JSON/server entries, resolves the configured executable and server script, detects case-only path mismatches, and persists a recovery checkpoint under `Intelligent Brain/runtime/recovery/`.
- Run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --recovery-preflight` before readiness dispatch when MCP tools are absent.
- After the IDE client reports its actual exposed tool names, run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --recovery-session-tools start_task record_runtime_check claim_task_file release_task_file record_host_operation get_workflow_status` (replace the names with the actual reported list). The Brain validates the capability gate; missing tools remain blocked.
- A valid config is not a live handshake. Only real client-side tool exposure and successful invocation prove the session connection. The controller cannot force-restart/reconfigure an IDE client when that client/MCP session is unavailable; it emits the exact next recovery action and checkpoint instead of fabricating success.
- Regression coverage: `Tests/Test_recovery_controller.py`.

## Layout
- Runtime/Brain.py — single runtime entry point and workflow implementation.
- Identity/ — identity, instructions and capabilities.
- Governance/ — configuration and permission boundaries.
- Knowledge/ — verified reusable system-level lessons; `VerifiedLessons.json` is written only after focused tests, regression tests, independent QA and Brain audit all PASS, and every lesson must be revalidated before reuse.
- Logs/ and runtime/ — operational records and generated state.
- Tests/ — Brain and workflow regression suites.

Plans, file presence and PASS labels are not proof of execution. Every claimed operation requires fresh, inspectable host/MCP evidence.
