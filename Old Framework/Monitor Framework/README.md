# Monitor Framework

Provider-neutral supervisory framework connecting the active VS Code AI Agent with the 35 Specialist Engineer framework.

## Responsibilities
- Understand tasks and evaluate all 35 Engineer capability profiles.
- Select only relevant Engineers and coordinate real host dispatch through the active AI Agent.
- Verify adapter discovery, live handshake, session status and retrievable outputs.
- Monitor observable progress, ownership, handoffs, timeouts and failures.
- Verify self-checks, independent QA evidence and completion gates.
- Diagnose blockers and request safe corrective action with bounded retries.

## Authority boundaries
- AI Agent owns implementation and tool/host actions.
- Monitor Framework supervises, verifies and requests corrections; it does not implement product features or replace QA.
- 35 Specialist Engineer owns the 35 domain roles.
- QA Testing Engineer performs independent manual/product testing; QA Automation Engineer owns automated tests.

## Task lifecycle
1. Discover project instructions and both framework packages.
2. Identify the active AI Agent and inspect documented, callable host capabilities.
3. Verify adapter handshake and real dispatch/output retrieval.
4. Evaluate all 35 profiles and select only relevant Engineers.
5. Monitor actual sessions, ownership, progress and handoffs.
6. Require domain self-checks and independent QA where applicable.
7. Allow at most the configured retries; then stop with BLOCKED and evidence.
8. Close only when acceptance criteria have verified evidence.

Configuration is policy, not proof of runtime operation. Never simulate connections, sessions, tests or PASS results.
