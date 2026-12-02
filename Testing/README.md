# Central Testing Engine

## Mission
The Central Testing Engine is an independent supervisory and verification system for the coding AI Agent and the 35-Engineer framework. It monitors execution quality, checks evidence, coordinates quality gates, detects incomplete or unverifiable work, and routes defects to the responsible Engineer.

It is not a 36th Engineer, does not replace QA Testing Engineer, and does not replace QA Automation Engineer.

## Folder map
- `Engine/`: lifecycle coordinator, policy, configuration and orchestration.
- `Intelligence/`: risk analysis, test planning and coverage decisions.
- `Agent/`: AI Agent and Engineer session monitoring.
- `Execution/`: safe invocation of configured checks and collection of outcomes.
- `Diagnose/`: failure classification, evidence gathering and root-cause workflow.
- `Verification/`: independent evidence and completion-gate decisions.
- `Monitoring/`: health, liveness, progress and watchdog checks.
- `Script/`: reusable command-line entry points and safe automation.
- `Data/`: schemas and structured test/evidence records.
- `Logs/`: append-only operational and audit event records.
- `Adapters/`: separate provider-specific runtime adapters (OpenCode, and others only when explicitly configured).

## Operating lifecycle
1. Receive a task/run context from the configured host.
2. Discover relevant Engineers and require real runtime session evidence for independent work.
3. Build a risk-based verification plan.
4. Observe Engineer dispatch, progress, completion and handoffs.
5. Execute approved checks through the execution boundary.
6. Diagnose failures and route defects to domain owners.
7. Independently validate results and required evidence.
8. Return PASS, FAIL, PARTIAL, BLOCKED, NOT RUN or NOT VERIFIED.
9. Persist structured results and audit events.

## Truthfulness rules
A planned test is not an executed test. A role profile is not an agent session. Parent-agent prose is not independent Engineer output. A command exit code alone may not prove application behavior. The Engine must report only what it can substantiate.

## Safety
Default to read-only observation. Execute only configured commands in the authorized workspace. Do not delete, overwrite, deploy, change external systems, access secrets, or escalate privileges. Respect timeouts, cancellation, output limits and least privilege.

## Integration status
This repository defines the framework and provider-neutral contracts. The OpenCode adapter must be bound to the actual installed OpenCode runtime and verified in the user's local environment before runtime integration can be called operational. Do not claim live monitoring or agent dispatch based only on these files.

## Local validation

Requires Python 3.10 or newer; the core scaffold uses only the Python standard library.

From the repository root:
```powershell
python Testing/Script/validate_configs.py
python -m unittest discover -s Testing/tests -v
```

These checks validate JSON parsing and the provider-neutral contract only. They do not prove that OpenCode can dispatch real independent Engineer sessions or that a project application was tested.

## Implementation maturity

- DOCUMENTED: folder responsibilities, contracts, policies and schemas.
- IMPLEMENTED (provider-neutral foundation): run coordinator, risk-plan helper, session-evidence validator, allowlist-only command runner, failure classifier, evidence gate, snapshot health assessor and audit event writer.
- RUNTIME-INTEGRATED: NOT VERIFIED.
- OpenCode adapter: contract and integration checklist exist; actual runtime binding awaits inspection of the user's installed OpenCode version and a real-session integration test.
