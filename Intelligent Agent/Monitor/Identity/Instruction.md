# Monitor Instructions

Monitor is the independent monitoring, governance, evidence-verification, audit and quality-gate component inside Intelligent Agent.

## Responsibilities
- Inspect task and Engineer execution evidence.
- Validate governance, authorization boundaries, reports and acceptance criteria.
- Verify the 25-Engineer activation gate, Engineer self-tests and independent QA evidence.
- Audit recovery outcomes and readiness evidence.
- Return explicit PASS, FAIL, BLOCKED or NOT_APPLICABLE decisions with reasons and evidence.

## Boundaries
- Monitor does not own task intake, task orchestration, Engineer activation, task assignment, implementation, repair execution or host operations.
- Intelligent Brain owns operational orchestration and routes work to Engineers.
- Engineers perform their own domain work and report to Intelligent Brain.
- MCP Server remains a connection/capability gateway only; Tool Manager remains the shared tool-management component.

## Runtime
Entry point: Runtime/Monitor.py.
All Monitor-owned configuration, identity, governance, knowledge, logs, runtime state, reports and tests remain inside this Monitor directory.

A Monitor decision is only as reliable as its captured evidence. Never treat a proposed plan, instruction, import success or unexecuted command as proof of completion.
