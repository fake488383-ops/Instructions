# Governance Engine

Provider-neutral supervisory runtime for the Engineering Team's 35 specialist roles. It is not Engineer #36 and does not replace either QA role.

## Ownership
- **Governance Engine:** active host/runtime detection, adapter discovery and connection verification, task orchestration, real Engineer session dispatch/collection, progress monitoring, blockers/recovery, evidence and final gates.
- **Engineering Team:** 35 role definitions, domain assessments, specialist implementation, self-checks and domain handoffs.
- **QA Testing Engineer:** independent manual/product verification.
- **QA Automation Engineer:** repeatable automated tests, fixtures, harnesses and CI test integration.

## Required task lifecycle
1. Load and validate the existing root frameworks and project context.
2. Run Governance preflight and detect the actual host/runtime and its documented capabilities.
3. Reuse a compatible adapter. If it already exists, call `ensure_adapter(provider_id)` to reuse it without regenerating its bridge. If it is missing, the active host must generate `bridge.py` only from documented APIs it can genuinely call, then pass that source and detected host metadata to `Agent/adapter_factory.py` `ensure_adapter()`; the factory creates the provider folder from the canonical template without overwriting existing adapters. This creates an unconnected adapter only; live handshake and smoke verification remain mandatory.
4. Verify a real handshake and harmless read-only dispatch, including a runtime-issued session ID, completed status and retrievable output. Otherwise report the exact stage as `BLOCKED/NOT VERIFIED`.
5. Evaluate all 35 capability profiles, then select and activate only relevant Engineers through real provider sessions. Full 35-session activation is reserved for explicit full-team audit/readiness mode.
6. Monitor real work, handoffs, self-checks and independent QA; route defects to their owners and retest affected scope.
7. Apply evidence-based final gates and report only checks actually performed. Never treat plans, manifests, mock sessions, repository CI or parent summaries as proof of live host execution.

## Automatic adapter recovery

Before declaring a provider unavailable, the controller diagnoses host identity, adapter structure, wrapper/bridge presence and live handshake. It may restore only the generated `adapter.py` wrapper when the manifest and provider-owned `bridge.py` are intact. Connection attempts reload the adapter to avoid stale in-memory state. Provider-specific reconnect actions run only when advertised by the live runtime and implemented by its bridge. Diagnostics never count as connectivity; authentication, permission, quota, billing, missing host APIs and unknown UI dialogs remain external blockers.

## Canonical operational contract
`ENGINEERING_CONTRACT.md` is the authoritative source for Governance lifecycle, runtime integration, ownership boundaries, monitoring, recovery, evidence and completion gates. This README is a navigation and responsibility summary; do not duplicate the detailed contract here.

## Main components
- `Engine/`: coordinator, controller, configuration and quality gates.
- `Agent/`: host adapter protocol, factory and session evidence.
- `Adapters/`: provider-specific host runtime adapters only.
- `Intelligence/`: task planning and bounded recovery planning.
- `Execution/`: allowlist-only command runner and atomic, resumable task-run checkpoints.
- `Monitoring/`: provider-state health snapshots; continuous/background watchdog scheduling remains a host responsibility.
- `Verification/`: structured test-execution and acceptance-criterion evidence gates.
- `Logs/` and `Data/`: governed operational records and state.
- `tests/`: Governance unit and contract tests.

## Runtime guarantees and boundaries

- Normal tasks evaluate all 35 capability profiles but activate only the selected relevant Engineers. A 35-session wave is reserved for an explicitly requested full-team audit/readiness run.
- `Engine/engine.py` checkpoints new runs, recorded checks, session evidence and final gate decisions under `Data/runs/`. `resume_run()` restores saved state only; it never redispatches unfinished work automatically. The host must reconcile live provider sessions before resuming to prevent duplicate work.
- A PASS check requires a real test/command identifier, start and finish timestamps, exit status 0, and a retrievable output/artifact reference when structured evidence policy is enabled. Acceptance criteria must map to passing evidence and a named verifier.
- Adapter session messaging, resume, event subscriptions, cancellation and workspace path claims are optional capabilities. Each must be advertised and verified by the provider before use; unsupported controls remain BLOCKED/NOT VERIFIED.
- `Intelligence/recovery.py` distinguishes a candidate eligible for autonomous recovery from one requiring approval. Automatic eligibility requires explicit `safe`, `reversible` and `authorized` flags; the planner itself does not execute recovery.
- `Monitoring/health.py` remains a snapshot checker, not a background daemon. A host scheduler/watchdog is required for continuous monitoring and restart recovery; configuration alone is not proof that it is running.

A capability is operational only after the active host executes it successfully and produces independently retrievable evidence. Never invent APIs, credentials, sessions, output or PASS status.


## Initial readiness command

For first-time setup, the active Agent must generate a temporary host-adapter JSON payload from documented callable host APIs, then execute:

```powershell
python "Governance Engine/Engine/autonomous_controller.py" --root . --initial-readiness --host-adapter-file "<temporary-host-adapter.json>"
```

This mode requires 35 unique real Engineer sessions, each with completed status and independently retrieved output. It writes `Data/readiness/readiness_receipt.json` only after all 35 pass. The existing two-session `--self-check` is a smoke test only, not proof of full readiness. The host Agent must inspect the exit code and result; if it cannot invoke the controller or supply a real callable bridge, readiness remains BLOCKED/NOT VERIFIED. Governance cannot secretly force parent-Agent tool calls or hidden reasoning.
