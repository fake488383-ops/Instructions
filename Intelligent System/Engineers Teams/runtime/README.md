# Intelligent Development Framework — Runtime

## One-command entry point

From the project root, run:

```powershell
python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .
```

`Follow AGENTS.md` is the only user instruction required. The active agent must execute this bootstrap and all setup actions automatically: validate the 14-role registry, discover the project, run every applicable framework suite, install/configure and verify the shared MCP service, discover/reuse/create/repair the active host adapter through documented native APIs, perform a live handshake, and (on first run or after role-profile changes) verify all 14 Engineers through distinct real host sessions with retrievable outputs. Then run QA, repair defects, retest and obtain Governance approval. Readiness is `READY` only when all mandatory gates pass with evidence.

Evidence and the successful first-run fingerprint are stored under `Engineers Teams/.runtime/`; this directory is ignored by Git. A changed Engineer charter/profile forces a fresh 14-role session verification. A normal unchanged startup repeats the live handshake but does not spend 14 sessions again.

## Host adapter requirement

A generic Python process cannot control every AI coding agent. A provider-specific adapter must be available to the active host. The active agent may persist provider discovery in `runtime/host_adapter.json` and implement the provider adapter under `runtime/adapters/`. Environment variables override this file. Set:

- `ENGINEER_AGENT_PROVIDER` to the provider identifier.
- `ENGINEER_AGENT_ADAPTER` to an importable Python module exposing `create_adapter(context)` (or an `adapter` object).

The adapter must implement `probe()`, `dispatch(task, engineer=...)`, `wait(session_id, timeout_seconds=...)`, and `get_output(session_id)`. `probe()` must explicitly confirm a live connection, independent sessions, dispatch, wait and output retrieval. `dispatch()` must return a real session ID and must not label a mock/dry-run as real. `get_output()` must retrieve the actual completed session output. See `adapter_contract.py` and `HOST_ADAPTER_CONTRACT.md`.

The default `runtime/host_adapter.json` uses `provider: "auto"` and does not guess the active host from installed CLI tools. The loader treats CLI discovery as inventory only; it never selects a provider merely because one CLI (or only one CLI) is installed. The active agent must identify itself from its native runtime context and provide `ENGINEER_AGENT_PROVIDER` (or pass the provider through the host context), then implement/configure `ENGINEER_AGENT_ADAPTER` using the host's documented native interface. Supported provider names and installed CLI paths are diagnostic information, not proof of an active session or working adapter. No built-in provider-specific adapter is claimed until implemented and tested against that provider's real runtime.

## Self-repair boundary

Automatic repair may recreate the framework-owned `.runtime` directory and rebuild its derived role index. It must not silently install/uninstall tools, change credentials/permissions, delete project data, rewrite product source, or bypass provider restrictions. The coding agent must run an autonomous recovery cycle: diagnose → repair → focused test → full retest → Governance re-evaluation. Bound retries for each individual strategy, but do not stop the task merely because one strategy fails; try a different documented adapter/provider/model or safe repair. Honor Retry-After and persist delayed work for automatic resume. Report `BLOCKED` only when all safe supported alternatives are exhausted or a host-enforced user-only prerequisite is required.

## Exit codes

- `0`: local framework checks and required live host/role verification are `READY`.
- `1`: bootstrap execution error.
- `2`: readiness blocked, including missing provider adapter or failed live dispatch.

`--skip-host-dispatch` is for local development tests only and can never produce `READY`.

## Autonomous first-run setup and reuse

When the user says to follow the root AGENTS.md, the active coding agent is authorized to perform the complete in-scope setup without separate routine prompts:

1. Inspect the exact host and version, its native MCP settings and supported session APIs.
2. Reuse a healthy existing MCP virtual environment, dependency set, host configuration and provider adapter.
3. If MCP is not configured, install the requirements in the framework-local virtual environment, merge the server entry into the host's existing native MCP configuration using absolute paths, reload the client, and verify framework_status plus list_engineers.
4. If the provider adapter is missing or invalid, implement/repair it from documented native APIs, test it, configure it, and rerun the full bootstrap. Do not stop at the first expected adapter-missing BLOCKED result when a supported setup path exists.
5. If an adapter is already healthy, reuse it and perform a fresh handshake; never create a duplicate.
6. Report DEVELOPMENT READY only after all mandatory local, MCP, live provider and 14-role readiness checks pass.

The standing authorization covers necessary project/framework changes, dependency installation, host MCP configuration merge, adapter creation/repair and verification. Preserve unrelated settings and data. Platform-enforced sign-in, UAC, credentials, billing, quotas, security controls or user-only approval cannot be bypassed; request only the exact external action if one is genuinely required.
