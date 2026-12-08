# Core

This folder owns Intelligent System coordination, orchestration and host-agent execution state.

- `intelligent_system.py`: task records, acceptance criteria, QA evidence and feedback.
- `role_planner.py`: task-scoped specialist suggestions; the connected host agent reviews the plan.
- `orchestrator.py`: validates a host-reviewed, dependency-safe specialist DAG and creates explicit role handoff contracts plus build/QA/acceptance stages.
- `agent_runtime.py`: persistent run state, exclusive action leases, host dispatch envelopes, bounded retries, cancellation and evidence-gated finalization.
- `intelligent_system.py`: rejects cyclic/incorrect specialist dependencies and prevents PASS when acceptance or latest QA evidence is missing.
- `development_readiness.py`: framework self-audit and development-readiness bootstrap.

The host coding agent supplies model reasoning and performs project actions with its approved native tools. The runtime coordinates execution and returns one leased action at a time. A specialist assignment is handed to a native subagent only when the host reports a capability together with explicit capability evidence; otherwise the connected host agent performs the assignment sequentially. This is a host handoff contract, not an independent LLM or provider API inside this framework.

A runtime run requires a registered adapter with MCP connection evidence. Every successful action must include evidence. Failed actions are retried at most twice after the initial attempt; NOT VERIFIED, permission failures and exhausted retries block the run. Governance also requires every acceptance criterion and latest QA result to have non-empty evidence and no unresolved feedback.
