# Controlled Operational Execution

Runs configured, authorized Governance Engine operations and checks through a controlled execution boundary.

Supported operational uses may include:
- provider/adapter health probes;
- bounded session-status and progress retrieval;
- safe reconnect or retry actions explicitly supported by the adapter;
- queue and workflow-state reconciliation;
- evidence collection and configured engineering-policy checks;
- bounded validation commands configured for the authorized workspace.

Execution policy:
- allowlist commands and working directories;
- no shell command assembled from untrusted task text;
- explicit timeout, output cap and cancellation;
- record exact operation/command identity, environment, timestamps and exit status;
- distinguish operational recovery from product test execution;
- no destructive, deployment, privileged or external side-effect actions by default.

The Engine must not auto-discover and run arbitrary project commands. Product feature tests remain owned by QA roles. Add project-specific operations only after inspecting the real project and its existing runtime/test configuration.

## Supervisory Execution Boundary

Execution authority exists to operate the supervisor—not to replace the engineering workforce. The Engine may run configured monitoring, evidence-collection, policy-validation and adapter-control operations, plus documented bounded recovery actions. It must delegate all product code, architecture, configuration and specialist implementation to the appropriate Engineer. It must delegate product/feature test execution to QA Testing Engineer and automated test engineering to QA Automation Engineer.

Agent corrective commands and Engineer dispatches must use real supported runtime interfaces. Record the action, target session or role, timestamp, provider response, resulting runtime event and retrieved output. Sending a command is not proof that the target complied.

Before recovery, verify capability, scope, authorization, idempotency and duplicate-session risk. Apply bounded retries/timeouts and audit every attempt. If the adapter cannot perform the action, do not simulate it or silently fall back to unsupported shell commands; report the blocker and coordinate the responsible Engineer/operator.

## Autonomous task runner

Use `autonomous_task_runner.py` for actual development execution, not `Intelligence/task_orchestrator.py` (which is a plan-only module):

```powershell
python "Governance Engine/Execution/autonomous_task_runner.py" --root . --task "<task>" --host-adapter-file "<temporary-host-adapter.json>"
```

The runner performs selected Engineer implementation, independent QA, bounded defect repair/retest, checkpoint persistence and the final evidence gate. QA PASS requires real execution evidence and independent acceptance-criterion evidence. Any unresolved failure returns BLOCKED; no failed check is silently waived.
