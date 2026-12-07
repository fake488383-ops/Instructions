# Host Adapter Contract

A host adapter is the only supported boundary between Connection Bridge and a provider's actual AI-agent runtime. It is provider-specific and must use documented host APIs, native subagent tools, or supported session interfaces. Do not scrape private UI state, fabricate session IDs, or infer dispatch success from a CLI executable being present.

## Module loading

Set `ENGINEER_AGENT_PROVIDER` and `ENGINEER_AGENT_ADAPTER`, or let the active agent persist the detected provider and module in `runtime/host_adapter.json`. Environment variables take precedence. The module must expose `create_adapter(context)` returning an object with:

- `probe() -> dict`: must report `connected`, `supports_independent_sessions`, `supports_dispatch`, `supports_wait`, and `supports_output_retrieval` as explicit booleans.
- `dispatch(task, engineer=...)`: starts one independent host session and returns a provider-issued `session_id`; mock/dry-run sessions are rejected.
- `wait(session_id, timeout_seconds=...)`: returns `completed: true` only after the provider confirms terminal completion.
- `get_output(session_id)`: retrieves the actual output for that exact session. The readiness check must include matching `engineer_name`, `charter_read: true`, `profile_read: true`, `domain_understood: true`, and `status: PASS`.

## First-run behavior

After local registry and test gates pass, Connection Bridge probes the provider and sequentially dispatches one read-only readiness task to each of the 14 Engineers. Every role must return its own real session ID, completed state and retrievable matching output. A missing, duplicate, timed-out, simulated or mismatched session is not PASS. The bridge may retry an individual pre-session strategy a bounded number of times. Exhausting one strategy must trigger diagnosis and selection of another supported safe adapter/provider/model strategy where available; it must not silently end the overall task. Once a provider session ID exists, never redispatch the same work merely because waiting/output retrieval failed.

## Ongoing behavior

On every startup, perform a fresh host handshake. Re-run the full 14-role check when the canonical profile/charter fingerprint changes or the prior readiness state is not READY. For normal tasks, assess all 14 capability profiles locally, then dispatch only relevant roles. Preserve independent QA roles where applicable.

## Security and scope

Adapters must use the active user's existing authorization and host permissions. Never print or persist secrets. Do not change provider settings, install extensions, incur paid usage, grant permissions, or bypass rate limits without the host's applicable authorization. Provider limitations must be recorded with exact evidence. Honor Retry-After and quota windows; automatically use another already-authorized compatible provider/model when available, then persist and resume the original check when eligible. Never bypass provider limits or fabricate sessions.

## Idempotent adapter lifecycle

- Discover the exact active host and version from its native runtime context.
- If the configured adapter exists and passes import, contract, compatibility and live-probe checks, reuse it. Do not generate a second adapter or reinstall a healthy integration.
- If it is missing, stale or failing, inspect documented native host APIs and implement/repair the provider-specific module under runtime/adapters/, add focused tests, update runtime/host_adapter.json, and verify a real end-to-end session.
- Do not treat a CLI executable, template, MCP connection, module import or mock response as proof of independent dispatch.
- The active coding agent owns this setup loop: after a first bootstrap reports a missing adapter, implement it when a supported interface exists and rerun bootstrap without --skip-host-dispatch. Do not ask the user to repeat setup instructions.
