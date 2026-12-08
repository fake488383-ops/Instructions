# Core

This folder owns Intelligent System coordination, orchestration and host-agent execution state.

- `intelligent_system.py`: task records, acceptance criteria, QA evidence and feedback.
- `role_planner.py`: task-scoped specialist suggestions; the connected host agent reviews the plan.
- `orchestrator.py`: dependency-safe specialist planning and the full professional workflow.
- `agent_runtime.py`: persistent run state, exclusive action leases, host dispatch envelopes, bounded retries, cancellation and evidence-gated finalization.
- `development_readiness.py`: framework self-audit and development-readiness bootstrap.

## Required task lifecycle

1. Project inspection and technology/toolchain discovery.
2. Pre-change baseline: record existing build/test state, warnings, errors and visible behavior where possible.
3. Impact analysis: identify affected files, dependencies, compatibility risks and regression scope.
4. Host-reviewed implementation plan: acceptance criteria, specialist ownership and test strategy.
5. Task-scoped implementation by relevant specialists only.
6. Diff review: correctness, architecture, security, maintainability and accidental/unrelated changes.
7. Actual build and application launch using the project's existing toolchain.
8. Automated unit/integration/component checks.
9. Regression checks against existing behavior and the captured baseline.
10. Manual QA for user-visible changes: launch the real app and exercise the actual interaction, including relevant error/permission states.
11. Acceptance review and independent Governance evidence gate.

Each action is leased and dependency-gated. The runtime does not silently skip a required stage. Failed actions receive bounded repair/retest attempts; NOT VERIFIED, unresolved defects or exhausted retries block completion. A PASS action must include evidence. Task completion additionally requires every declared acceptance criterion and every latest QA check to have evidence-backed PASS, with no unresolved feedback.

## Execution boundary

The connected coding agent supplies model reasoning and performs project actions with its approved native tools. The runtime coordinates execution and returns one leased action at a time. A specialist assignment is handed to a native subagent only when the host reports a capability together with explicit capability evidence; otherwise the connected host agent performs the assignment sequentially. This is a host handoff contract, not an independent LLM or provider API inside this framework.

The framework records only checks actually performed by the host. A build is not proof of successful launch; source inspection is not proof of UI behavior; a test file is not proof that tests ran. If a required tool, executable, permission or environment is unavailable, report NOT VERIFIED with the blocker. Preserve pre-existing failures separately from regressions introduced by the task.
