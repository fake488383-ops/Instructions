# Execution

Runs configured checks through a controlled execution boundary.

Execution policy:
- allowlist commands and working directories;
- no shell command assembled from untrusted task text;
- explicit timeout, output cap and cancellation;
- record exact command identity, environment, timestamps and exit status;
- distinguish command failure from test failure and infrastructure failure;
- no destructive, deployment, privileged or external side-effect actions by default.

The initial framework does not auto-discover and run arbitrary project commands. Add project-specific checks only after inspecting the real project and its existing test/build configuration.
