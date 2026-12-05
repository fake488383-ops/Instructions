# Governance Engine

## Purpose
Provider-neutral supervisor for the 35-Engineer framework. It coordinates task analysis, relevant Engineer selection, host-adapter dispatch, progress/evidence tracking, recovery and final verification. It is not Engineer #36 and does not perform product QA.

## Operational truth
- The host coding-agent runtime executes work; this package cannot create capabilities the host does not expose.
- A real Engineer dispatch requires a runtime-generated session ID, observable status, retrievable session output and role-specific evidence.
- Profile loading, simulated sessions, dry runs and parent-agent summaries are not independent execution.
- The current repository includes an adapter protocol and template, not a bundled provider-specific live adapter. Runtime integration remains BLOCKED/NOT VERIFIED until the active host adapter is implemented and tested.
- Bootstrap validates package structure and local framework tests; it does not prove live provider connectivity or agent dispatch.

## Components
- `Agent/`: adapter protocol and session evidence validation.
- `Adapters/`: provider adapter implementations and reusable template.
- `Engine/`: run coordination and quality-gate configuration.
- `Intelligence/`: task planning and role selection support.
- `Execution/`: bounded command execution.
- `Monitoring/`: health snapshots and monitoring support.
- `Verification/`: evidence gate and reporting policy.
- `Logs/`: event and retention utilities.
- `tests/`: framework contract tests.

## Setup and verification
From the project root, run:

```bash
python "Governance Engine/bootstrap.py" --root .
```

For strict readiness, use `--strict`; it intentionally returns non-zero while live runtime verification is unavailable. Inspect the active host's documented interfaces, implement its adapter under `Adapters/<provider-id>/`, and verify real independent sessions before claiming execution readiness.

## Authoritative contract
`ENGINEERING_CONTRACT.md` is the single detailed operational policy. This README is an overview and navigation page; do not duplicate contract rules here.

See also:
- [Reporting policy](./Verification/REPORTING_POLICY.md)
- [Adapter protocol](./Agent/adapter_protocol.py)
- [Bootstrap](./bootstrap.py)
- [Framework tests](./tests/)

## Development efficiency
- Break large tasks into small work items with clear owners, acceptance criteria and dependencies.
- Dispatch only relevant Engineers. Parallelize only explicitly independent work; serialize shared-file or dependency-conflicting work. The configured concurrency ceiling is three and must be reduced when host resources require it.
- Reuse verified project context and artifacts only while their source/dependency fingerprints remain valid; invalidate stale results.
- Prefer incremental builds and dependency-aware regression. Run impacted tests when the dependency map is complete; run broader/full regression when impact is unknown, the map is stale, or risk requires it.
- Avoid duplicate analysis, repeated tests and unbounded retries. Never improve speed by skipping required QA, security checks or evidence.
- These settings express policy; live parallel dispatch, caching, resource enforcement and provider integration require implementation and runtime evidence before they can be reported as operational.
