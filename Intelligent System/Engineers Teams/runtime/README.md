# Engineers Teams Runtime

## One-command entry point

From the project root, run:

```powershell
python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .
```

The script validates the 14-role registry, rebuilds the derived role index when required, discovers the project, runs framework unit-test suites, loads the active host adapter, performs a live handshake, and (on first run or after role-profile changes) checks each of the 14 roles through a distinct real host session. Readiness is `READY` only when all mandatory local gates and live host checks pass.

Evidence and the successful first-run fingerprint are stored under `Engineers Teams/.runtime/`; this directory is ignored by Git. A changed Engineer charter/profile forces a fresh 14-role session verification. A normal unchanged startup repeats the live handshake but does not spend 14 sessions again.

## Development readiness authorization

After bootstrap, run the machine-verifiable readiness gate from the project root:

```powershell
python "Intelligent System/Engineers Teams/runtime/development_readiness.py" `
  --verify-provider-sessions `
  --output "Intelligent System/Engineers Teams/.runtime/retest_evidence/development_readiness.json"
```

Actual application development may start only when `development_ready=true`, `marker=DEVELOPMENT READY`, `governance_closed=true`, `governance_state=CLOSED`, `blockers=[]`, and `governance_blockers=[]`. Fail-closed checks cover Governance closure + acceptance, all selected Engineers + unique retrievable provider sessions, all defects + independent retests, mandatory verifications, quality/coverage + runtime + GUI evidence, real 14-role readiness, scheduler + crash recovery, packaging, CI + environment integrity, and Debug/Release artifacts. Framework setup completion alone is not application feature completion.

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

## Engineer task dispatch

`runtime/engineer_dispatch.py` connects local role selection to the verified host
adapter. It builds each selected Engineer's task from its complete charter and
capability profile, dispatches one independent session per role, waits for
provider-confirmed completion, retrieves the exact session output and returns
evidence records for the MCP task ledger. It never treats a readiness check as
development work.

From `Intelligent System/Engineers Teams`:

```powershell
python -m runtime.engineer_dispatch --spec task.json --output .runtime/engineer_results.json
```

The spec is a JSON object with `title`, `instructions`, optional
`acceptance_criteria`, `context`, `context_files` (project-relative or absolute),
`project_root` and `engineers`. A role only counts as PASS when its retrieved
output matches the exact Engineer identity and contains evidence.

## Quota state and crash recovery

A provider HTTP 429 / rate limit is persisted by the OpenCode adapter in
`.runtime/quota_state.json` with the provider `Retry-After` value. Later runs must
not dispatch before that window ends.

`runtime/pending_resume.py` reads the shared MCP task ledger and the quota state
and reports pending handoffs, open defects and missing gates without mutating
anything:

```powershell
python -m runtime.pending_resume --status
```

Exit code `3` means pending work exists but the provider retry window is still
open; `0` means resume is allowed or nothing is pending. The scheduled host
automation resumes the same task after the window; no duplicate session is
created.


## Autonomous first-run setup and reuse

When the user says to follow the root AGENTS.md, the active coding agent is authorized to perform the complete in-scope setup without separate routine prompts:

1. Inspect the exact host and version, its native MCP settings and supported session APIs.
2. Reuse a healthy existing MCP virtual environment, dependency set, host configuration and provider adapter.
3. If MCP is not configured, install the requirements in the framework-local virtual environment, merge the server entry into the host's existing native MCP configuration using absolute paths, reload the client, and verify framework_status plus list_engineers.
4. If the provider adapter is missing or invalid, implement/repair it from documented native APIs, test it, configure it, and rerun the full bootstrap. Do not stop at the first expected adapter-missing BLOCKED result when a supported setup path exists.
5. If an adapter is already healthy, reuse it and perform a fresh handshake; never create a duplicate.
6. Report DEVELOPMENT READY only after all mandatory local, MCP, live provider and 14-role readiness checks pass.

The standing authorization covers necessary project/framework changes, dependency installation, host MCP configuration merge, adapter creation/repair and verification. Preserve unrelated settings and data. Platform-enforced sign-in, UAC, credentials, billing, quotas, security controls or user-only approval cannot be bypassed; request only the exact external action if one is genuinely required.
