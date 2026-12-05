# Governance Engine

## Purpose
Provider-neutral supervisor for the 35-Engineer framework. It analyzes tasks, ranks relevant roles, coordinates host-adapter dispatch, tracks progress/evidence, plans bounded recovery and applies final verification. It is not Engineer #36 and does not perform product QA.

## Operational truth
- The host coding-agent runtime executes work; this package cannot create capabilities the host does not expose.
- Capability ranking is implemented by `Engineering Team/role_selector.py`; Governance loads the canonical 35 profiles and returns ranked candidates. The mandatory serial assessment wave must use real host sessions; project context is supplied by the active Agent as task context, not as a separate user approval step.
- Bounded recovery and persistent failed-strategy memory are implemented in `Intelligence/recovery.py`. `Engine/autonomous_controller.py` adds executable adapter discovery, real runtime handshakes, two-session smoke verification, and serial read-only assessment dispatch for all 35 Engineers. Recovery remains bounded and never fabricates a provider capability.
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
From the project root, run the structural preflight and then the real runtime self-check:

```bash
python "Governance Engine/bootstrap.py" --root .
python "Governance Engine/Engine/autonomous_controller.py" --root . --self-check
```

The self-check discovers configured provider adapters, performs a live handshake, then dispatches two read-only Engineer probes and verifies distinct runtime session IDs, completed states and retrievable outputs. It does not treat CLI presence or a manifest as a connection.

The controller also provides a bounded autonomous self-improvement cycle. It runs the existing framework validator, maps failed checks to existing Engineer capability profiles, dispatches up to five real implementation tasks through a verified host adapter, waits for retrievable session results, and independently reruns the validator. It does not simulate dispatch, invent Engineer roles, or perform destructive/external actions.

**Host-internal operation only — not a user setup step.** After the one-time `Follow AGENTS.md` initialization, the active coding Agent invokes this controller itself through its supported terminal/Python/runtime tool whenever the automatic task lifecycle requires a bounded self-improvement cycle. The Agent supplies task context and handles all command execution internally; the user must never be asked to run this command.

The cycle is bounded to a configurable 1-10 Engineer repair tasks (default 5). If no verified provider adapter is connected, the audit still runs and findings are returned, but implementation is reported BLOCKED rather than claimed complete. This is a task-bounded cycle, not a background daemon; continuous lifecycle coverage requires automatic host invocation and the strongest real event/polling mechanism the host supports.

For a user task, the active host can invoke the serial 35-role read-only assessment through the controller:

```bash
python "Governance Engine/Engine/autonomous_controller.py" --root . --assess-task-json "{\"title\":\"Describe the task\",\"acceptance_criteria\":[\"Expected outcome\"]}"
```

The controller dispatches each canonical Engineer one by one and collects each real result before moving to the next. Only relevant Engineers should receive implementation work after assessment. A missing adapter, unsupported dispatch, timeout or missing output returns BLOCKED/PARTIAL/NOT VERIFIED; it never simulates success. Implement and verify the active host adapter under `Governance Engine/Adapters/<provider-id>/` before expecting live operation.

## Mandatory task-start sequence

The active coding Agent must invoke Governance internally before making product changes. The required order is: load all three root frameworks; discover and verify the real host adapter connection; perform the real serial read-only assessment of all 35 canonical Engineers; select only relevant implementation owners; inspect the existing project architecture and file destinations; then authorize the smallest necessary implementation. QA discovery must not create product files. Reuse existing project/test folders and files; create new assets only when a verified task requirement needs them.

The current repository does **not** bundle a provider-specific live adapter. Therefore, a copied framework package alone cannot connect to an arbitrary host Agent. The host adapter must be implemented against that host's documented, actually available interface and pass a real handshake/dispatch/result test. If unsupported, report BLOCKED/NOT VERIFIED; do not bypass the gate or simulate Engineer sessions. The user must not be asked to run internal controller commands.

## Authoritative contract
`ENGINEERING_CONTRACT.md` is the detailed operational policy. This README is an overview and navigation page.

## Development efficiency and safety
- Break large tasks into scoped work items with one accountable owner and explicit dependencies.
- Dispatch all 35 Engineers one by one for read-only domain assessment on every task; after collecting all 35 real outputs, assign implementation only to relevant Engineers. Parallelize independent implementation work only (maximum configured concurrency: three).
- Reuse verified context/artifacts only while source and dependency fingerprints remain valid.
- Prefer incremental builds and impact-based regression only when the dependency map is complete and current; unknown/stale impact requires broader regression.
- Persist sanitized failure metadata; never repeat an identical failed strategy. Recovery is bounded (default three attempts), proposes materially different alternatives, and escalates when exhausted.
- Stop and request human intervention for credentials, permissions, provider quota/rate limits, destructive actions or missing approvals.
- Policies and planning APIs do not replace real runtime dispatch, automated test execution, continuous monitoring or independent product QA. Report these as NOT VERIFIED until runtime evidence exists.
