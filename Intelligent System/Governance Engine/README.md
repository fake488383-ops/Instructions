# Governance Engine

Governance Engine is the supervisory policy and executable completion-control layer for the 14 specialist Engineers. It is not an additional Engineer and does not replace QA Testing Engineer or QA Automation Engineer.

## Responsibilities
- Read the user's request and derive scope, acceptance criteria, risks and affected components.
- Assess all 14 capability profiles; activate only relevant domain owners.
- Require one accountable owner per work item, bounded scope, dependencies and handoff evidence.
- Use the MCP Server task ledger to coordinate task state across connected AI Agent clients.
- Require domain self-checks, independent QA where applicable, and Release Engineer build/release checks.
- Track actual build, test and runtime results. Route failures to the correct domain owner and require retesting.
- Apply `completion_gate.json` through `governance_controller.py`; do not report COMPLETE while a required gate, required session identifier, evidence reference or acceptance condition is missing or failed.

## Boundary
MCP provides shared tools and a shared ledger. It does not create provider subagent sessions. The active AI Agent must use its host's documented agent/subagent API when available. MCP connection readiness is independent of optional native subagent support; never claim independent Engineer sessions unless the host verifies them.

## Source of role authority
The canonical role charters, profiles, registry, QA policy and detailed engineering governance remain in `../Engineers Teams/`. Do not duplicate the 14 Engineer definitions here.

## Executable completion control

- `governance_controller.py` provides the fail-closed completion evaluator used by the MCP Server's `close_task` operation.
- Every successful Engineer handoff must include a concise contribution summary and evidence reference. A real provider-issued session ID is additionally required only for execution_mode `native_subagent`; execution_mode `same_session` is valid when the active Agent performs role-scoped work in its own session. The MCP defect ledger tracks domain owner, severity, fix evidence, independent manual retest and automated retest; unresolved defects block completion.
- Every required gate must be `PASS` with a summary and evidence reference, or `NOT APPLICABLE` with a recorded reason. Acceptance itself also requires an evidence reference.
- MCP connectivity, profile discovery, or a parent-agent summary alone cannot satisfy a completion condition.
- The controller evaluates recorded evidence metadata; the active host remains responsible for verifying that session IDs and evidence are genuine and retrievable.
- Run its unit tests with: `python -m unittest discover -s "Intelligent System/Governance Engine/tests" -p "test_*.py"`.


The connected Agent may use execution_mode `same_session` when it coordinates Engineer responsibilities in its own session. This keeps completion possible without fabricating provider-issued subagent IDs.
