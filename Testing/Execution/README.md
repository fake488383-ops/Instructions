# Controlled Operational Execution

Runs configured, authorized Testing Engine operations and checks through a controlled execution boundary.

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
