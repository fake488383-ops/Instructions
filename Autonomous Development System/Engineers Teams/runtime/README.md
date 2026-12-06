# Engineers Teams Runtime

## One-command entry point

From the project root, run:

```powershell
python "Autonomous Development System/Engineers Teams/bootstrap.py" --project-root .
```

The script validates the 14-role registry, rebuilds the derived role index when required, discovers the project, runs framework unit-test suites, loads the active host adapter, performs a live handshake, and (on first run or after role-profile changes) checks each of the 14 roles through a distinct real host session. Readiness is `READY` only when all mandatory local gates and live host checks pass.

Evidence and the successful first-run fingerprint are stored under `Engineers Teams/.runtime/`; this directory is ignored by Git. A changed Engineer charter/profile forces a fresh 14-role session verification. A normal unchanged startup repeats the live handshake but does not spend 14 sessions again.

## Host adapter requirement

A generic Python process cannot control every AI coding agent. A provider-specific adapter must be available to the active host. The active agent may persist provider discovery in `runtime/host_adapter.json` and implement the provider adapter under `runtime/adapters/`. Environment variables override this file. Set:

- `ENGINEER_AGENT_PROVIDER` to the provider identifier.
- `ENGINEER_AGENT_ADAPTER` to an importable Python module exposing `create_adapter(context)` (or an `adapter` object).

The adapter must implement `probe()`, `dispatch(task, engineer=...)`, `wait(session_id, timeout_seconds=...)`, and `get_output(session_id)`. `probe()` must explicitly confirm a live connection, independent sessions, dispatch, wait and output retrieval. `dispatch()` must return a real session ID and must not label a mock/dry-run as real. `get_output()` must retrieve the actual completed session output. See `adapter_contract.py` and `HOST_ADAPTER_CONTRACT.md`.

The default `runtime/host_adapter.json` uses automatic provider discovery. If exactly one provider CLI is found, the loader attempts `runtime.adapters.<provider>_adapter`; the agent should implement that adapter from the provider's documented/native host interface when available. CLI detection is informational only. Detecting `cline`, `opencode`, `codex`, `gemini`, `cursor`, `aider` or `gh` does not prove a provider adapter exists. No built-in provider-specific adapter is claimed until implemented and tested against that provider's real runtime.

## Self-repair boundary

Automatic repair may recreate the framework-owned `.runtime` directory and rebuild its derived role index. It must not silently install/uninstall tools, change credentials/permissions, delete project data, rewrite product source, or bypass provider restrictions. The coding agent may fix framework implementation defects within the authorized framework scope, then rerun the full quality gate. Retry a failed strategy at most three times; then report `BLOCKED` with evidence.

## Exit codes

- `0`: local framework checks and required live host/role verification are `READY`.
- `1`: bootstrap execution error.
- `2`: readiness blocked, including missing provider adapter or failed live dispatch.

`--skip-host-dispatch` is for local development tests only and can never produce `READY`.
