# Monitor Framework Contract

## Mission
Supervise the active AI Agent's coordination with the 35 Specialist Engineer framework using observable runtime actions and independently retrievable evidence.

## Single ownership
- AI Agent: task execution, implementation, tool invocation and applying fixes.
- Monitor Framework: task analysis, Engineer relevance assessment, adapter checks, progress supervision, bounded recovery requests and completion verification.
- Specialist Engineers: domain implementation and self-checks.
- QA Testing Engineer: independent manual/product verification.
- QA Automation Engineer: automated test design and execution.

## Required controls
1. Evaluate all 35 canonical roles; dispatch only relevant Engineers.
2. Require real provider dispatch IDs, completed session states and retrievable outputs.
3. Verify adapter capability and live handshake before relying on dispatch.
4. Give each work item one accountable owner; prevent duplicate assignments and conflicting instructions.
5. Track observable progress, handoffs, blockers and evidence.
6. Require independent QA evidence for meaningful feature changes.
7. Map acceptance criteria to actual test/evidence records.
8. Limit retries to the configured maximum; on exhaustion stop and report BLOCKED.
9. Continue safe supported work when a capability is blocked, but never claim full completion while a mandatory gate is unresolved.
10. Respect host permissions, credentials, quotas, billing and user-approval boundaries.

## Evidence statuses
Use PASS, FAIL, BLOCKED, NOT RUN, NOT VERIFIED or NOT APPLICABLE. PASS requires independently retrievable evidence. Never fabricate sessions, test results, monitoring events or output.

## Monitoring boundary
Use supported host events or bounded snapshots/polling. Do not claim continuous/background monitoring unless a supported running scheduler or watchdog is verified.
