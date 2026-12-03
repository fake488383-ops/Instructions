# Governance Engine

## Mission

The Governance Engine independently verifies that the AI Agent and the project's engineering framework operate correctly as one connected system. It checks whether the AI Agent understands the user's requirements, follows the required workflow, activates and uses the Engineer Framework correctly, connects and coordinates the appropriate Engineers, and keeps their assigned work aligned with the user's actual requirements.

It is an automated supervisor for AI Agent and framework operation—not a product-feature tester and not a replacement for any Engineer.

## Core responsibilities

- **Requirement verification:** check that the AI Agent has correctly understood the user's request, identified missing or ambiguous details, and established the intended outcome before execution.
- **Framework verification:** confirm that the Engineer Framework is discovered, loaded, activated, and followed according to its instructions.
- **Connectivity verification:** check that the AI Agent, Engineer Framework, and required Engineer agents/components are properly connected through capabilities actually supported by the active host.
- **Coordination verification:** monitor correct Engineer selection, task assignment, communication, handoffs, dependencies, and workflow progress.
- **Instruction and scope verification:** detect skipped instructions, incorrect ownership, missed requirements, unnecessary work, and deviations from the approved project architecture.
- **Outcome alignment:** compare the Agent's execution evidence and framework outcomes against the user's requirements; identify incomplete, incorrect, or unverified work without performing product-feature testing.
- **Autonomous monitoring and recovery:** automate applicable checks, detect operational failures, diagnose root causes, and safely repair or restore its own monitoring, connectivity, configuration, and workflow operations within authorized scope.
- **Persistent evidence:** automatically save structured status, findings, recovery actions, and audit logs in the designated Data/ and Logs/ locations.
- **Honest status:** report PASS, FAIL, PARTIAL, BLOCKED, or NOT VERIFIED based on actual evidence. Never claim a connection, action, or successful check that did not occur.

## Strict responsibility boundary

- **Governance Engine:** verifies the AI Agent, Engineer Framework, their connections, coordination, requirement handling, workflow compliance, and operational reliability.
- **Engineer Framework:** defines specialist Engineer roles and owns engineering analysis, decisions, and implementation within each domain.
- **QA Governance Engineer and QA Automation Engineer:** own product and feature testing within their specialist QA responsibilities.

The Governance Engine does not test product features, write feature test cases, perform regression testing, or take over QA responsibilities. It does not replace Engineers or implement product features.

## Operating lifecycle

1. Receive the user's task and the active AI Agent's execution context.
2. Verify requirement understanding and identify ambiguity or missing acceptance details.
3. Confirm that the Engineer Framework and applicable instructions are loaded.
4. Verify supported connections and availability of the required Engineer agents/components.
5. Check that the AI Agent selects the appropriate Engineers and assigns work to the correct owners.
6. Monitor communication, handoffs, dependencies, progress, and adherence to the user's requirements.
7. Detect and diagnose broken connections, skipped workflow steps, incorrect assignments, stalled operations, or other framework/Agent failures.
8. Perform bounded, safe, reversible operational recovery; otherwise record and report the blocker.
9. Compare available execution evidence with the original user requirements and identify gaps without performing product-feature testing.
10. Automatically persist findings and audit events, then provide the verified operational status to the AI Agent.

## Automation and self-recovery

Automate requirement/workflow checks, framework and adapter health checks, supported connection checks, session and handoff monitoring, incident detection, bounded retries, safe reconnection, state reconciliation, recovery verification, and evidence logging wherever the active host exposes the necessary capabilities.

The Engine may repair its own authorized operational components. It must route engineering or product-code changes to the responsible Engineer and must not perform QA feature testing. Use bounded retries, timeouts, cancellation, and audit records; do not create duplicate sessions when an earlier session may still be active.

## Folder map

- Engine/: lifecycle coordinator, policy, configuration, and orchestration.
- Intelligence/: requirement, workflow, risk, and coverage analysis.
- Agent/: AI Agent and Engineer connectivity, dispatch, and session evidence.
- Execution/: controlled operational checks and result collection.
- Diagnose/: root-cause analysis and incident classification.
- Verification/: requirement alignment and framework/Agent operational verification.
- Monitoring/: health, liveness, progress, connectivity, and watchdog checks.
- Script/: reusable command-line entry points and safe automation.
- Data/: schemas and structured task, status, incident, and evidence records.
- Logs/: append-only operational and audit records.
- Adapters/: provider-specific runtime adapters.

## Bootstrap and runtime integration

On first use, when the user invokes Follow AGENTS.md, or when the active coding-agent host changes:

1. Inspect the root instructions and the Engineering Team/ and Governance Engine/ packages.
2. The AI Agent itself executes python "Governance Engine/bootstrap.py" --root . through its authorized host tool/terminal when Python is available; never ask the user to run it manually.
3. The AI Agent itself validates the canonical Engineer registry using python Engineering Team/capability_registry.py through its authorized host tool/terminal.
4. Discover the active host's real, documented runtime and session capabilities.
5. Reuse or configure the provider adapter only through supported, authorized interfaces.
6. Verify real connections, dispatch, status, and output retrieval wherever supported; save sanitized evidence.
7. Run applicable Governance Engine contract, configuration, and adapter checks; diagnose and safely repair operational failures.
8. Report each capability as DISCOVERED, CONFIGURED, CONNECTED, EXECUTION-VERIFIED, BLOCKED, or UNSUPPORTED.

A profile, prompt, installed extension, executable, or simulated session is not proof of a real agent connection. If the host does not expose a required capability, report BLOCKED or UNSUPPORTED rather than inventing success.

## Safety and autonomy

Perform routine checks, monitoring, diagnosis, bounded retries, safe reconnection, and reversible operational repairs autonomously inside the authorized workspace and granted capabilities. Respect host permissions and security controls. Do not access or expose secrets, escalate privileges, delete user data, deploy, or perform irreversible or externally consequential actions without required authorization.

## Current implementation boundary

The repository currently contains a provider-neutral adapter protocol, configuration/contract schemas, a bootstrap validator, session-evidence validation, a run-record coordinator, a check planner, a safe allowlist subprocess runner, and verification gates. These components provide a foundation; they do not by themselves constitute a working multi-agent runtime.

Verified source boundaries on this branch:

- `Adapters/adapter_protocol.py` defines the provider interface only.
- `Adapters/OpenCode/` currently contains integration instructions and an example capability manifest. It does not contain an executable OpenCode adapter or a verified `runtime_capabilities.json`.
- `Engine/engine.py` creates and finalizes run records; it does not dispatch Engineer sessions or schedule work.
- `Intelligence/planner.py` proposes checks from declared change signals; it is not a dependency-graph scheduler.
- `Execution/runner.py` runs only fixed allowlisted local commands; it is not an agent-session dispatcher.
- `Engineering Team/file_scope_lock.py` provides an advisory file lock, but the runtime does not automatically enforce it for agent writes. It is not a security boundary.
- `bootstrap.py` validates package structure and supplied adapter evidence; it does not create or simulate a provider adapter.

Therefore, independent OpenCode Engineer dispatch, live session monitoring, result retrieval, dependency-aware orchestration, and enforced parallel-write isolation must remain `NOT VERIFIED` or `BLOCKED` until implemented and tested against the actual installed OpenCode runtime. Do not report multi-agent runtime readiness from documentation, example manifests, mocks, or structural tests alone. Normal development may proceed using only the execution capabilities actually available in the active host; do not claim independent Engineer sessions unless real session evidence exists.

## Evidence and maturity

Persist actual observations and actions; distinguish observed facts from assumptions. A planned check is not an executed check, and a framework instruction is not proof that the host supports it.

The repository may define provider-neutral contracts and automation, but live connectivity, continuous monitoring, and self-recovery are only operational when implemented and verified against the actual local host. Never claim runtime readiness based only on documentation or structural validation.
