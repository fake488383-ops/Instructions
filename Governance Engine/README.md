# Governance Engine

## Purpose
Provider-neutral supervisor for the 35-Engineer framework. It analyzes tasks, ranks relevant roles, coordinates host-adapter dispatch, tracks progress/evidence, plans bounded recovery and applies final verification. It is not Engineer #36 and does not perform product QA.

## Operational truth
- The host coding-agent runtime executes work; this package cannot create capabilities the host does not expose.
- Capability ranking is implemented by `Engineering Team/role_selector.py`; Governance loads the canonical 35 profiles and returns ranked candidates. Human/project-context review remains required before dispatch.
- Bounded recovery and persistent failed-strategy memory are implemented in `Intelligence/recovery.py`. Recovery proposes an untried strategy and stops at the configured attempt limit; it does not autonomously execute risky actions.
- A real Engineer dispatch still requires a host-specific adapter, runtime-generated session ID, observable status, retrievable session output and role-specific evidence.
- This repository contains an adapter protocol and template, not a bundled provider-specific live adapter. Live runtime integration remains BLOCKED/NOT VERIFIED until a concrete host adapter is implemented and tested.
- Bootstrap and local framework tests do not prove live provider connectivity, real dispatch or product runtime behavior.

## Components
- `Agent/`: adapter protocol and session evidence validation.
- `Adapters/`: provider adapter implementations and reusable template.
- `Engine/`: run coordination, role ranking entry point and recovery-memory integration.
- `Intelligence/`: impact-aware planning and bounded alternative-strategy recovery.
- `Execution/`: allowlist-only command execution.
- `Monitoring/`: health snapshots and monitoring support.
- `Verification/`: evidence gate and reporting policy.
- `Logs/`: event and retention utilities.
- `tests/`: framework contract tests.

## Setup and verification
From the project root, run:

```bash
python "Governance Engine/bootstrap.py" --root .
```

For strict readiness, use `--strict`; it intentionally returns non-zero while live runtime verification is unavailable. Implement the active host's adapter under `Governance Engine/Adapters/<provider-id>/` and verify real independent sessions before claiming dispatch readiness.

## Authoritative contract
`ENGINEERING_CONTRACT.md` is the detailed operational policy. This README is an overview and navigation page.

## Development efficiency and safety
- Break large tasks into scoped work items with one accountable owner and explicit dependencies.
- Assess all 35 profiles, activate only relevant roles, and parallelize only independent work (maximum configured concurrency: three).
- Reuse verified context/artifacts only while source and dependency fingerprints remain valid.
- Prefer incremental builds and impact-based regression only when the dependency map is complete and current; unknown/stale impact requires broader regression.
- Persist sanitized failure metadata; never repeat an identical failed strategy. Recovery is bounded (default three attempts), proposes materially different alternatives, and escalates when exhausted.
- Stop and request human intervention for credentials, permissions, provider quota/rate limits, destructive actions or missing approvals.
- Policies and planning APIs do not replace real runtime dispatch, automated test execution, continuous monitoring or independent product QA. Report these as NOT VERIFIED until runtime evidence exists.
