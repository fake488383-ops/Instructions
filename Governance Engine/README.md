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
3. Reuse a compatible adapter or implement a provider bridge only when the host exposes documented, callable APIs. The current `Agent/adapter_factory.py` discovers and loads existing adapters; it does not generate provider bridges.
4. Verify a real handshake and harmless read-only dispatch, including a runtime-issued session ID, completed status and retrievable output. Otherwise report the exact stage as `BLOCKED/NOT VERIFIED`.
5. Evaluate all 35 capability profiles, then select and activate only relevant Engineers through real provider sessions. Full 35-session activation is reserved for explicit full-team audit/readiness mode.
6. Monitor real work, handoffs, self-checks and independent QA; route defects to their owners and retest affected scope.
7. Apply evidence-based final gates and report only checks actually performed. Never treat plans, manifests, mock sessions, repository CI or parent summaries as proof of live host execution.

## Canonical operational contract
`ENGINEERING_CONTRACT.md` is the authoritative source for Governance lifecycle, runtime integration, ownership boundaries, monitoring, recovery, evidence and completion gates. This README is a navigation and responsibility summary; do not duplicate the detailed contract here.

## Main components
- `Engine/`: coordinator, controller, configuration and quality gates.
- `Agent/`: host adapter protocol, factory and session evidence.
- `Adapters/`: provider-specific host runtime adapters only.
- `Intelligence/`: task planning and bounded recovery planning.
- `Execution/`: safe execution controls.
- `Monitoring/`: health and progress observation.
- `Verification/`: evidence validation and reporting policy.
- `Logs/` and `Data/`: governed operational records and state.
- `tests/`: Governance unit and contract tests.

A capability is operational only after the active host executes it successfully and produces independently retrievable evidence. Never invent APIs, credentials, sessions, output or PASS status.
