# Communication Contract

## Roles

- AI Agent host: executes authorized project commands, edits, tests and IDE interactions.
- MCP server: exposes declared tools, validates requests, coordinates Engineer instructions and records host-reported results.
- Engineer Team: provides domain-specific instructions and scoped responsibilities.
- Governance Engine: evaluates task lifecycle and supplied evidence; it does not replace product QA.

## Connection sequence

1. Host starts `server.py` using the configured stdio MCP transport.
2. Host performs MCP initialization/handshake and discovers the advertised tools.
3. Host calls `system_status`, `run_self_check` and `intelligence_modules_status`.
4. Host calls `dispatch_task`; Intelligent System returns Engineer instructions, scope, acceptance criteria and evidence requirements.
5. Host performs authorized work and reports the actual outcome using `report_task_result`.
6. Host sends activity events through `record_agent_activity(task_id, event_type, detail, source)` when meaningful execution milestones occur.
7. Host can retrieve events using `get_agent_activity` and request a governance review using `governance_review_task`.
8. Verification evaluates only supplied records and artifacts. Missing host evidence is NOT VERIFIED, never inferred as PASS.

## Activity event contract

Each event must include:
- `task_id`: task ID returned by `dispatch_task` in the current server session.
- `event_type`: short event name such as `started`, `engineer_selected`, `file_changed`, `command_finished`, `test_finished`, `blocked` or `completed`.
- `detail`: concise factual description; never include credentials, tokens or secrets.
- `source`: host/adapter identifier; defaults to `connected_agent_host`.

The monitor is event-driven and in-memory. It sees only events explicitly submitted by the host. It does not passively inspect agent reasoning, IDE state, Terminal, Problems or Debug Console. The host must separately provide genuine diagnostic/test evidence for those surfaces.

## Safety and status rules

- No secrets in messages, event details or logs.
- Paid, privileged, destructive and production actions require explicit approval.
- The MCP server does not execute project commands, edit project source, or run tests.
- Governance review is not a product release PASS. It returns a review decision based on supplied data.
- Host disconnects, unavailable diagnostics and missing evidence remain BLOCKED or NOT VERIFIED.
