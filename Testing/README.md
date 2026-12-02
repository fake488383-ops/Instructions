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

## Problem ownership and resolution
The Engine owns supervision, monitoring, coordination, incident tracking and operational recovery. It should autonomously resolve safe, reversible problems inside its configured authority. For code or specialist-domain defects, it must identify the correct Engineer, provide reproducible evidence, coordinate the fix, monitor progress and verify closure. It must not independently replace the domain Engineer's programming responsibility.

## Truthfulness rules
A role profile is not an agent session. A planned dispatch is not a real dispatch. A parent-agent summary is not independent Engineer output. A stale status is not proof of liveness. A planned check is not an executed check. If the runtime does not expose a signal, report it as unavailable rather than inventing it.

## Safety
Operate autonomously within the explicitly authorized project workspace and configured capabilities. Use least privilege and safe defaults. Do not delete user data, access secrets, escalate privileges, deploy, or perform irreversible or externally consequential actions without the required authorization. Respect provider-native permissions and approval boundaries.

## Integration status
This repository defines the framework and provider-neutral contracts. The OpenCode adapter must be bound to the actual installed OpenCode runtime and verified in the user's local environment before runtime integration can be called operational. Do not claim live monitoring, Engineer connectivity or agent dispatch based only on these files.

## Local validation
Requires Python 3.10 or newer; the core scaffold uses only the Python standard library.

From the repository root:
```powershell
python Testing/Script/validate_configs.py
python -m unittest discover -s Testing/tests -v
```

These checks validate JSON parsing and the provider-neutral contract only. They do not prove that OpenCode can dispatch real independent Engineer sessions or that a project application was tested.

## Implementation maturity
- DOCUMENTED: supervision responsibilities, folder responsibilities, contracts, policies and schemas.
- IMPLEMENTED (provider-neutral foundation): run coordinator, risk-plan helper, session-evidence validator, allowlist-only command runner, failure classifier, evidence gate, snapshot health assessor and audit event writer.
- CONTINUOUS RUNTIME MONITORING: NOT VERIFIED until a host process and real provider event/polling integration are implemented and tested.
- RUNTIME-INTEGRATED: NOT VERIFIED.
- OpenCode adapter: contract and integration checklist exist; actual runtime binding awaits inspection of the user's installed OpenCode version and a real-session integration test.
