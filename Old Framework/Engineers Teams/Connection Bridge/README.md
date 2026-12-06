# Connection Bridge

Provider-neutral communication and coordination framework connecting the active VS Code AI Agent with the Engineers Teams framework.

## Responsibilities
- Understand tasks and evaluate all 27 Engineer capability profiles.
- Select only relevant Engineers and coordinate real host dispatch through the active AI Agent.
- Maintain the communication and handoff boundary between the AI Agent and selected Engineers.
- Verify adapter discovery, live handshake, session status and retrievable outputs.
- Monitor observable progress, ownership, handoffs, timeouts and failures.
- Verify self-checks, independent QA evidence and completion gates.
- Diagnose blockers and request safe corrective action with bounded retries.

## Authority
AI Agent owns implementation. Connection Bridge connects, coordinates, supervises and verifies; it does not implement product features or replace QA. The Engineers Teams framework owns the 27 domain roles.

## Lifecycle
Discover both frameworks; verify active host and adapter; evaluate all 27 profiles; dispatch only relevant Engineers; monitor actual sessions and handoffs; require domain self-checks and independent QA where applicable; stop after the configured retry limit; close only with verified acceptance evidence.

Configuration is policy, not proof of runtime operation. Never simulate connections, sessions, tests or PASS results.
