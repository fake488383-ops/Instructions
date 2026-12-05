# Governance Engine

## Purpose
Provider-neutral supervisor for the 35-Engineer framework. It analyzes tasks, ranks relevant roles, coordinates host-adapter dispatch, tracks progress/evidence, plans bounded recovery and applies final verification. It is not Engineer #36 and does not perform product QA.

## First-time initialization — one user instruction

The first `Follow AGENTS.md` triggers framework readiness, not product development. The host Agent owns the process; never ask the user to run internal commands or configure routine adapter files.

1. Load and validate all three root packages without changing the project tree.
2. Start the local Governance controller through the host's supported Python/terminal capability. This bootstrap must work before an adapter exists.
3. Detect the actual host product, runtime/version, permissions and documented agent/subagent APIs from runtime evidence, not product-name guesses or CLI presence.
4. Reuse a compatible adapter or generate `Adapters/<provider-id>/adapter.py`, `bridge.py` and `runtime_capabilities.json` from the canonical template. Generate the bridge only from documented interfaces genuinely exposed to, and callable by, the active host.
5. Require a live handshake and a harmless read-only smoke dispatch with a real session ID, observed completion and retrievable output.
6. Only after the connection gate, run a serial read-only readiness probe for all 35 Engineers. Require 35 distinct runtime-issued IDs, completed states, role-specific outputs and Governance receipt. No product edits, builds, installs or product folders during this test.
7. Run framework validators and report generation checks. Correct safe framework-only defects in existing framework locations and rerun affected checks.
8. Persist a versioned readiness receipt in the existing Governance evidence/state location. Revalidate when framework, host, adapter or capability fingerprints change. On later development tasks, reuse a matching receipt; do not repeat first-time readiness probes or adapter setup. The normal task-specific 35-role assessment remains separate.

A generated adapter or manifest is not a connection. If no documented bridgeable host API exists, report the exact limitation as BLOCKED/NOT VERIFIED. Never invent APIs, credentials, sessions or PASS results.

## Operational truth
- The host coding-agent runtime executes work; this package cannot create capabilities the host does not expose.
- Capability ranking is implemented by `Engineering Team/role_selector.py`; Governance loads the canonical 35 profiles and returns ranked candidates. The mandatory serial assessment wave must use real host sessions; project context is supplied by the active Agent as task context, not as a separate user approval step.
- Bounded recovery and persistent failed-strategy memory are implemented in `Intelligence/recovery.py`. `Engine/autonomous_controller.py` adds executable adapter discovery, real runtime handshakes, two-session smoke verification, and serial read-only assessment dispatch for all 35 Engineers. Recovery remains bounded and never fabricates a provider capability.
- A real Engineer dispatch still requires a host-specific adapter, runtime-generated session ID, observable status, retrievable session output and role-specific evidence.
- The repository supplies a canonical host-bridge wrapper and manifest template. The active host Agent must generate its provider-specific bridge from APIs actually exposed by that host, then pass real handshake and dispatch/result tests. This automates packaging and verification where a documented bridge exists; it cannot manufacture a missing host API.
- Bootstrap and local framework tests do not prove live provider connectivity, real dispatch or product runtime behavior.

## Components
- `Agent/`: adapter protocol and session evidence validation.
- `Adapters/`: the exclusive location for provider adapters; each generated provider has its own `Adapters/<provider-id>/` folder, alongside the reusable template.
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

For later user tasks, reuse the valid first-time readiness receipt and run only the normal task-specific 35-role assessment; rerun first-time readiness only when its fingerprints are invalidated. After preparing the final report, launch the configured Release EXE as the last runtime check and update the report with the observed result (or the exact BLOCKED/NOT VERIFIED reason).

For a user task, the active host can invoke the serial 35-role read-only assessment through the controller:

```bash
python "Governance Engine/Engine/autonomous_controller.py" --root . --assess-task-json "{\"title\":\"Describe the task\",\"acceptance_criteria\":[\"Expected outcome\"]}"
```

The controller dispatches each canonical Engineer one by one and collects each real result before moving to the next. Only relevant Engineers should receive implementation work after assessment. A missing adapter, unsupported dispatch, timeout or missing output returns BLOCKED/PARTIAL/NOT VERIFIED; it never simulates success. Implement and verify the active host adapter under `Governance Engine/Adapters/<provider-id>/` before expecting live operation.

## Mandatory task-start sequence

The active coding Agent must invoke Governance internally before making product changes. The required order is: load all three root frameworks; discover and verify the real host adapter connection; perform the real serial read-only assessment of all 35 canonical Engineers; select only relevant implementation owners; inspect the existing project architecture and file destinations; then authorize the smallest necessary implementation. QA discovery must not create product files. Reuse existing project/test folders and files; create new assets only when a verified task requirement needs them.

The host Agent creates every provider-specific adapter file only inside `Governance Engine/Adapters/<provider-id>/`, reusing that provider folder when it already exists. It generates `bridge.py` there using only documented, actually callable interfaces; it must never scatter adapter files elsewhere. The canonical wrapper loads it through the manifest configuration. If the host cannot expose dispatch and result retrieval to that bridge, report BLOCKED/NOT VERIFIED; do not bypass the gate or simulate sessions. The user must not be asked to configure routine files.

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

## Automatic Adapter, Verification & End-to-End Governance

The Governance Engine owns the complete host-runtime integration and supervisory lifecycle; the Engineering Team owns specialist role definitions, domain assessment, implementation and Engineer self-checks. Keep this boundary strict.

1. **Automatic host adapter:** At framework startup and whenever host/runtime fingerprints change, detect the actual active coding Agent and inspect its genuinely exposed, documented interfaces. Reuse and validate a compatible adapter; otherwise generate the provider-specific adapter and bridge only from the canonical template and callable documented APIs, inside the existing `Adapters/<provider-id>/` location. Do not create duplicate adapters or infer support from a product name, CLI, manifest or documentation alone.
2. **Live connection verification:** Before relying on Engineer dispatch, require a real handshake and harmless read-only dispatch. Verify provider acceptance, runtime-issued unique session ID, observed terminal state and independently retrievable role-specific output. Verify status/progress/result retrieval and any control capability before claiming it. If a required interface is unavailable, report the exact stage as `BLOCKED` or `NOT VERIFIED`; never simulate a connection or session.
3. **Automatic end-to-end lifecycle:** The active host Agent must invoke the existing Governance controller internally—without asking the user to run commands—load/reuse valid readiness state, coordinate the Engineering Team's required role assessments, dispatch only relevant implementation owners, monitor actual execution, collect evidence, coordinate bounded recovery, require domain self-checks and independent QA, rerun affected checks after fixes, and perform final Governance verification. Reinitialize only when source/runtime/adapter fingerprints invalidate readiness; do not repeat first-time setup on every task.
4. **Self-test and honest completion:** The Governance self-test must cover framework integrity, adapter discovery/handshake, real read-only dispatch, distinct session IDs, completed states and retrievable outputs, plus controller/verification contracts. Unit tests and GitHub Actions validate repository code only; they do not prove a live host connection. Report each layer separately and mark unsupported or unexecuted stages accurately.
5. **Ownership boundary:** Governance supervises the Agent, adapter, orchestration, progress, blockers, evidence, recovery and final gates. Engineering Team owns all 35 specialist Engineers, their domain work and self-checks. QA Testing Engineer and QA Automation Engineer remain the independent product-QA owners. Governance is not a 36th Engineer and must not take over implementation or QA.

These requirements define the intended behavior, not proof that a particular host currently supports it. A capability is operational only after the actual host integration executes it successfully and produces retrievable evidence.
