# Central Testing Engine

## Mission
The Central Testing Engine is the independent central supervisor, runtime monitor, coordination controller, diagnostic and operational problem-resolution system for the coding AI Agent and all activated specialist Engineers in the 35-Engineer framework.

Its primary responsibility is to ensure that the AI Agent and its assigned Engineers are actually connected, correctly dispatched, active, progressing, communicating, completing their assigned work, and producing verifiable evidence. It continuously supervises the engineering workflow and does not merely inspect a final report.

The Engine must:
- verify that the AI Agent can discover, dispatch, communicate with, and retrieve results from each assigned Engineer through a real supported runtime adapter;
- monitor actual Engineer session state, liveness, progress, handoffs, retries, timeouts, failures and completion where the provider exposes those signals;
- detect disconnected, undispatched, stalled, duplicate, failed, unresponsive or missing Engineer sessions;
- diagnose coordination, adapter, orchestration, execution, configuration, evidence and monitoring failures;
- resolve issues within its own authorized operational scope, such as safe retries, recovery, queue/dispatch correction, adapter reconnection, state reconciliation and workflow recovery;
- coordinate domain Engineers to solve code, architecture, security, data, build or other specialist engineering problems;
- track every identified issue until it is fixed, retested by the responsible role where applicable, and independently confirmed closed;
- verify task ownership, requirements coverage, changed-file evidence, implementation completeness and engineering-policy compliance;
- maintain a reliable audit trail and report honest PASS, FAIL, PARTIAL, BLOCKED or NOT VERIFIED outcomes.

## Responsibility boundaries
- **Central Testing Engine:** supervises and monitors the AI Agent and Engineer workforce; verifies connectivity, dispatch, runtime execution, progress, handoffs and completion evidence; diagnoses and resolves its own orchestration/runtime problems; coordinates domain owners and follows all defects through closure.
- **Domain Engineers:** collectively perform software development, programming, architecture, implementation and technical problem-solving within their specialist domains. The responsible Engineer owns code-level fixes.
- **QA Testing Engineer:** performs actual product and feature testing, exploratory, acceptance, integration, regression, defect reproduction and retesting.
- **QA Automation Engineer:** designs, implements and maintains automated product test suites, fixtures, CI test integration and test reliability.

The Central Testing Engine is not a 36th development Engineer and is not the product feature tester. It must not take over specialist feature implementation or duplicate QA testing.

## Folder map
- `Engine/`: lifecycle coordinator, policy, configuration and orchestration.
- `Intelligence/`: risk analysis, task/role coverage planning and supervision decisions.
- `Agent/`: AI Agent and Engineer connectivity, dispatch and session evidence.
- `Execution/`: controlled invocation of configured operational checks and collection of outcomes.
- `Diagnose/`: root-cause analysis, incident classification and recovery coordination.
- `Verification/`: independent work-evidence, completion and issue-closure decisions.
- `Monitoring/`: runtime health, liveness, progress, connectivity and watchdog checks.
- `Script/`: reusable command-line entry points and safe automation.
- `Data/`: schemas and structured task, session, incident and evidence records.
- `Logs/`: append-only operational and audit event records.
- `Adapters/`: separate provider-specific runtime adapters (OpenCode, and others only when explicitly configured).

## Operating lifecycle
1. Receive the task and the AI Agent's execution context from the configured host.
2. Identify the required specialist Engineers and verify that each is available through a supported runtime adapter.
3. Dispatch or verify real independent Engineer sessions and confirm actual runtime session identities.
4. Monitor connectivity, session health, progress, handoffs, deadlines and completion throughout execution.
5. Detect and diagnose stalled, disconnected, failed, missing or misconfigured sessions and workflow components.
6. Recover issues within the Engine's authorized scope; otherwise coordinate the responsible Engineer or operator and track the blocker.
7. Let domain Engineers perform programming and technical implementation; let QA roles perform product testing.
8. Verify requirements coverage, Engineer completion evidence, code/change evidence and applicable engineering policies.
9. Confirm that identified issues have been resolved and required QA retests or operational rechecks have passed.
10. Return a truthful status and persist structured results and audit events.

## Final report handoff

Provide the coordinating AI Agent with a simple summary of the Engineers who actually worked and their short contributions, testing results, relevant problems and applied solutions, and useful suggestions. The AI Agent formats this information using the report table in the project's root `AGENTS.md`. Do not add evidence references or internal session/log details to the user-facing report.


### Task Final Report Testing Data Handoff

The Central Testing Engine is the authoritative source and aggregator for the **Testing Summary** data supplied to the AI Agent for the root `AGENTS.md` Task Final Report. The Engine must derive this data from actual, retrievable test-execution records and verified outputs—not from planned test cases, task descriptions, assumptions, or an Engineer's unsupported completion claim.

- Collect and reconcile actual testing records from the QA Testing Engineer, QA Automation Engineer, and any other authorized test execution source involved in the task. The QA roles retain ownership of product test design/execution; the Central Testing Engine coordinates, monitors, validates, and aggregates their results.
- Dynamically identify the full Testing Type names that were actually executed for the completed task. Do not use a fixed list of testing types as if every type ran, and do not include merely planned, skipped, unavailable, or unexecuted testing.
- For each actually tested feature or child feature, provide a separate report row containing exactly these fields in the existing order: `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`.
- `TESTING TYPE` is the full name of the actual test type performed. `TESTING FEATURE` is the real name of the feature/child feature tested. `MATRIX` contains the relevant actual measurement and unit (for example, `420 ms`, `60 FPS`, `640 MB RAM`) or a concise verified check result when no numeric metric applies. `TEST` is the actual count of test cases/checks executed for that row. `STATUS` is evidence-based `PASS` or `FAIL`.
- Count only executed test cases/checks. Never count planned, skipped, cancelled, or unexecuted checks. Never invent a testing type, feature, metric, count, or result. If a value cannot be verified, disclose the limitation to the AI Agent rather than guessing or silently filling it.
- Reconcile duplicate reports and avoid double-counting the same test execution. Preserve traceability to the underlying sanitized evidence and execution records internally; do not expose internal session IDs, log paths, or evidence references in the user-facing report.
- Send the validated, structured Testing Summary data to the coordinating AI Agent. The AI Agent must place it into the existing Testing Summary table in `AGENTS.md` without changing that table's five columns or creating a separate testing report.

The Central Testing Engine is the source of truth for the collected and validated testing results; it does not replace the QA Engineers or claim that it personally executed product tests that were actually run by those roles.

## Log retention

Keep Testing Engine logs within `Testing Engine/Logs/`. Use a configurable retention period of 30 days by default. Automatically remove expired log files at startup and during periodic cleanup. Keep active log files untouched, and never delete files outside the designated log directory. Apply size limits or rotation where needed so logs cannot grow without bound.

## Problem ownership and resolution
The Engine owns supervision, monitoring, coordination, incident tracking and operational recovery. It should autonomously resolve safe, reversible problems inside its configured authority. For code or specialist-domain defects, it must identify the correct Engineer, provide reproducible evidence, coordinate the fix, monitor progress and verify closure. It must not independently replace the domain Engineer's programming responsibility.

## Truthfulness rules
A role profile is not an agent session. A planned dispatch is not a real dispatch. A parent-agent summary is not independent Engineer output. A stale status is not proof of liveness. A planned check is not an executed check. If the runtime does not expose a signal, report it as unavailable rather than inventing it.

## Safety
Operate autonomously within the explicitly authorized project workspace and configured capabilities. Use least privilege and safe defaults. Do not delete user data, access secrets, escalate privileges, deploy, or perform irreversible or externally consequential actions without the required authorization. Respect provider-native permissions and approval boundaries.

## Integration status
This repository defines the framework and provider-neutral contracts. The active provider adapter must be bound to the actual installed coding-agent runtime and verified in the user's local environment before runtime integration can be called operational. Do not claim live monitoring, Engineer connectivity or agent dispatch based only on these files.

## Mandatory First-Use Bootstrap and Runtime Integration

The Central Testing Engine owns the operational bootstrap, preflight, provider-adapter integration checks, runtime verification, and readiness decision whenever the user invokes `Follow AGENTS.md`, the framework is first added to a project, or the active coding-agent host changes. This procedure is coordinated by the AI Agent, but its operational rules belong to this Testing Engine package.

### Required bootstrap sequence

1. **Package and instruction inspection:** inspect the project-root `AGENTS.md`, `Engineers/`, and `Testing Engine/`; confirm the exact package paths and read the applicable contracts. Do not assume a target project has these components until they are actually inspected.
2. **Provider-neutral preflight:** from the project root, run `python "Testing Engine/bootstrap.py" --root .`. If Python is unavailable, perform only the equivalent checks that can genuinely be completed and record the limitation.
3. **Engineer registry validation:** invoke `python Engineers/capability_registry.py` and verify all 35 canonical Engineer profiles. The Engineers package owns role definitions, charters, capability profiles, schemas, and registry rules; this Engine executes the validation and records its result. Do not silently alter Engineer profiles to conceal a failure.
4. **Active host discovery:** identify the coding-agent host from the actual live runtime context. Inspect the installed version, documented interfaces, exposed tools, agent/subagent or session APIs, CLI/API capabilities, and permission model. An editor CLI or installed extension alone is not proof of an independently callable agent runtime.
5. **Provider adapter:** inspect and reuse any existing adapter, then implement or complete the host-specific adapter only inside `Testing Engine/Adapters/<provider-id>/`. Base it on verified local interfaces and current provider documentation; never guess commands, endpoints, configuration paths, or capabilities.
6. **Supported configuration and credentials:** configure through documented native interfaces and authorized workspace settings. Use the provider's secure credential store or environment for secrets. Never write tokens, passwords, OAuth secrets, or private credentials into repository files or logs.
7. **Real connection and dispatch proof:** perform harmless real runtime operations. Where independent Engineer dispatch is supported, create at least two distinct real sessions, capture provider-generated session IDs, and retrieve each session's own output and status. Save sanitized, verifiable evidence under `Testing Engine/Logs/`. A prompt, profile read, simulated session, parent-Agent summary, or fabricated ID is not evidence.
8. **Role-to-runtime capability mapping:** use the Engineers package's canonical 35-role definitions and capability profiles to map actual host capabilities to supported dispatch/workflow features. Keep Engineer ownership and role definitions unchanged; identify unsupported role execution or host limitations explicitly.
9. **Testing, diagnosis, and recovery:** run registry validation, Testing Engine contract/configuration tests, adapter tests, relevant QA workflows, and applicable project checks. Diagnose failures, repair safe and reversible Testing Engine/adapter/workflow problems within authorized scope, and rerun failed checks. Route product-code defects to the accountable Engineer and product-test work to QA Testing Engineer / QA Automation Engineer.
10. **Readiness decision:** rerun the preflight, verify evidence and outstanding incidents, and report each capability as DISCOVERED, CONFIGURED, CONNECTED, EXECUTION-VERIFIED, BLOCKED, or UNSUPPORTED. Declare `DEVELOPMENT READY` only when all mandatory framework checks pass and real dispatch/status/output evidence meets the configured acceptance criteria. Otherwise report the exact blocker and do not claim readiness.

### Host switching

When the active coding-agent host changes, repeat only host discovery, the new provider adapter's supported configuration, and affected runtime verification. Reuse the shared Engineers package, Testing Engine core, schemas, tests, and other provider adapters. Never overwrite another provider's adapter or rebuild the framework without a demonstrated need.

### Autonomy and safety

Perform routine inspection, adapter analysis, supported configuration, diagnostics, bounded retries, safe reversible repairs, and verification autonomously within the authorized workspace and granted capabilities. Use bounded retries, timeouts, cancellation, and audit records; avoid duplicate dispatch when a session may still be active. Never bypass provider permissions, OAuth grants, OS security, credentials, or required approvals. Destructive data changes, privilege escalation, deployments, and irreversible or externally consequential actions remain subject to required authorization.

### Capability truthfulness

A framework instruction cannot force a host to expose an API or session capability it does not provide. If independent dispatch, session status, output retrieval, or another required operation is unavailable, mark it BLOCKED or UNSUPPORTED, continue with genuinely supported work where appropriate, and state the exact limitation. Documentation, executable presence, or a successful structural preflight alone does not prove runtime integration.

## Local validation
Requires Python 3.10 or newer; the core scaffold uses only the Python standard library.

From the repository root:
```powershell
python Testing Engine/Script/validate_configs.py
python -m unittest discover -s Testing Engine/tests -v
```

These checks validate JSON parsing and the provider-neutral contract only. They do not prove that OpenCode can dispatch real independent Engineer sessions or that a project application was tested.

## Implementation maturity
- DOCUMENTED: supervision responsibilities, folder responsibilities, contracts, policies and schemas.
- IMPLEMENTED (provider-neutral foundation): run coordinator, risk-plan helper, session-evidence validator, allowlist-only command runner, failure classifier, evidence gate, snapshot health assessor and audit event writer.
- CONTINUOUS RUNTIME MONITORING: NOT VERIFIED until a host process and real provider event/polling integration are implemented and tested.
- RUNTIME-INTEGRATED: NOT VERIFIED.
- Provider adapters: the shared contract and automatic first-use integration workflow exist; each selected host still requires a real local adapter implementation and session integration test.

## Advanced Supervisor, Coordinator and Accountability Model

The Central Testing Engine is the independent supervisory authority for the complete task workflow. It coordinates the AI Agent and all task-relevant Engineers; it does not become the implementation worker. All product, code, architecture, configuration and specialist-domain work must be performed by the appropriately assigned Engineer(s). The Engine supervises, directs, monitors, diagnoses workflow problems, coordinates corrective work and independently verifies the result. It must not take over an Engineer's implementation assignment.

### Three supervisory layers
1. Intelligence and Decision: independently interpret the user task, acceptance criteria, expected workflow, dependencies, risk, required Engineer responsibilities, required tools/adapters and expected evidence. Build a task coverage matrix before execution.
2. Supervision and Control: verify Agent-to-Engineer connectivity and real dispatch; monitor every required session; issue corrective instructions to the AI Agent; coordinate Engineers, handoffs, deadlines, retries and safe workflow recovery.
3. Verification and Accountability: audit each Engineer's assigned responsibility, check implementation evidence and acceptance criteria, coordinate QA retests, verify issue closure and perform the final independent end-to-end review before completion.

### Eight mandatory capabilities
- Task Intelligence: convert the request into expected actions, work items, acceptance criteria, dependencies, required tools and evidence.
- Runtime Intelligence: observe actual Agent and Engineer sessions, status, progress, handoffs, liveness and failures where the provider exposes them.
- Tool and Adapter Intelligence: inspect available adapters and declared capabilities; identify required-but-unused tools; establish or verify supported connections through authorized interfaces.
- Agent Command Controller: when the Agent skips a required action, issue a precise corrective instruction, require action/result evidence, and continue supervision. An instruction is not proof it was followed.
- Autonomous Diagnosis: correlate evidence, determine root cause and accountable owner, and distinguish runtime, adapter, orchestration, configuration, domain-code, QA and environment issues.
- Self-Recovery Engine: perform bounded, safe, reversible operational recovery supported by the real adapter, such as reconnect, retry, queue reconciliation or workflow resume. Avoid duplicate dispatch when a session may still be active.
- Engineer Orchestrator: assign every work item to the correct canonical Engineer, track ownership and dependencies, coordinate cross-domain handoffs, challenge incomplete work and route defects to the accountable Engineer.
- Independent Verification: assess each Engineer against its actual assigned responsibility, verify outputs and repository evidence, require QA work where applicable, and conduct the final completion audit.

### Per-Engineer responsibility audit
For every activated Engineer, maintain a responsibility record containing: canonical role, assigned scope, acceptance criteria, required deliverables, dependencies, actual runtime session ID, dispatch/session evidence, progress, output, changed-file/evidence references, self-check result, independent supervisor assessment, defects, corrective instructions, retest/recheck result and final disposition. Compare actual work against that Engineer's complete role profile, capability profile, assignment and project governance. Mark responsibilities MET, PARTIALLY MET, NOT MET, BLOCKED or NOT VERIFIED with evidence and rationale. If work is incomplete or incorrect, send it back to the same accountable Engineer with concrete gaps and acceptance criteria. Never mark a role complete merely because it replied or claimed success.

### Mandatory workflow and final gate
1. Independently model the task and expected actions before relying on the Agent's plan.
2. Identify the smallest sufficient team from the canonical 35 roles and create explicit work items.
3. Verify each Engineer's real dispatch, session identity and retrievable output.
4. Monitor Agent and Engineer activity throughout execution; detect missing steps, idle/stalled sessions, failed handoffs and unfulfilled responsibilities.
5. If a required tool/adapter is missing from the Agent workflow, verify availability and capability, establish the connection through supported authorized interfaces where possible, then instruct the Agent to use it and verify actual use/output. If unavailable or permission-blocked, record the blocker; never fabricate a connection or bypass credentials/permissions.
6. Direct safe operational incidents to supported self-recovery; direct implementation defects to the responsible domain Engineer; direct product-test defects to the appropriate QA Engineer.
7. Reassess each Engineer's responsibility after delivery. Return gaps for correction and require applicable QA retest/recheck.
8. After all assigned Engineers report completion, independently audit the original task, acceptance criteria, all work items, integration, evidence, incidents, QA results and project rules.
9. Close only evidence-verified issues. Return PASS only when all mandatory work and checks pass; otherwise report PARTIAL, FAIL, BLOCKED or NOT VERIFIED accurately.

### Intervention levels
- Level 1 — Automatic operational recovery: bounded retry, reconnect, health recheck, timeout handling and safe queue/state reconciliation.
- Level 2 — Corrective Agent control: instruct the Agent to perform skipped required steps, use a required available tool/adapter, repair workflow sequencing or provide missing evidence; verify the actual result.
- Level 3 — Engineer coordination: assign or return domain work to the accountable Engineer, coordinate dependencies and handoffs, and monitor correction through completion.
- Level 4 — Advanced supported recovery: restore adapter configuration or reconstruct/resume workflows only through documented, authorized interfaces and with audit evidence.
- Level 5 — Restricted actions: credentials, OAuth grants, privilege escalation, destructive changes, external deployment and irreversible/consequential actions remain subject to required user/provider authorization.

### Non-negotiable role boundary
The Engine is a supervisor and coordinator, not a substitute Engineer. It may execute only its own bounded supervisory operations and configured operational recovery. It must delegate all product and specialist implementation to Engineers, and all product testing to QA roles. It may independently inspect evidence and run only explicitly configured, authorized supervisory checks. These runtime capabilities are requirements, not proof that the current scaffold already implements them.


## One-Command Bootstrap and Self-Integration

The reusable framework is designed to be installed as exactly these three project-root items: `AGENTS.md`, `Engineers/` and `Testing Engine/`. The user's instruction **"Follow AGENTS.md"** triggers the first-use bootstrap; no separate long integration prompt should be required when the active coding agent supports loading and following the file.

Run the provider-neutral preflight:
```powershell
python "Testing Engine/bootstrap.py" --root .
```

The bootstrap validates package structure, all 35 Engineer profiles, Testing Engine configuration and provider-adapter manifests. It discovers common host executables only as clues; it does not mistake an editor CLI or installed extension for a callable agent runtime and does not claim a connection merely because a provider is installed.

The active coding agent must then inspect its own actual runtime interface and autonomously create/configure its provider adapter under `Testing Engine/Adapters/<provider-id>/`. It must use documented operations, preserve native permissions, perform real dispatch and retrieve real session output/status where supported, write sanitized verification evidence under `Testing Engine/Logs/`, run the applicable checks, repair safe local issues and rerun them.

A provider manifest is accepted only when its adapter entrypoint exists, all required execution capabilities are true, the smoke test proves at least two distinct real session IDs and independently retrieved outputs, and referenced evidence files exist inside the project workspace. Extension presence, CLI presence, prompt instructions, simulated sessions and parent-agent summaries do not satisfy this gate.

The bootstrap reports `DEVELOPMENT READY` only when the framework and runtime integration gates pass. If the active host does not expose a required capability, the result remains `BLOCKED` or `UNSUPPORTED`; the system must explain the exact limitation rather than inventing an adapter connection. When the user switches coding agents, only the new host adapter and its verification need to be initialized; the 35 Engineers and shared Testing Engine remain reusable.
