# Core

This folder owns Intelligent System coordination, orchestration and host-agent execution state.

- `intelligent_system.py`: task records, acceptance criteria, QA evidence and feedback.
- `role_planner.py`: task-scoped specialist suggestions; the connected host agent reviews the plan.
- `orchestrator.py`: dependency-aware execution plan, specialist work assignment and QA stages.
- `agent_runtime.py`: persistent run state, next-action scheduling, bounded retries, cancellation and evidence-gated finalization.
- `development_readiness.py`: framework self-audit and development-readiness bootstrap.

The host coding agent supplies model reasoning and performs project actions with its approved native tools. The runtime coordinates execution; it does not pretend to own host credentials, bypass approvals, or spawn subagents when the host does not expose that capability.
