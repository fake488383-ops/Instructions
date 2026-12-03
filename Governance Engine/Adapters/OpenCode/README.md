# OpenCode Adapter Binding

This is the provider-specific integration boundary for OpenCode.

The active coding AI Agent owns this integration work. It must perform the inspection, implementation, configuration, smoke tests, evidence capture, and re-verification itself through its available authorized tools. Never instruct the user to manually run PowerShell/Terminal commands or hand-configure routine adapter files when the Agent can do the work. Do not stop after writing a plan or printing commands. If the host does not expose a required API or permission, identify that exact blocker and do not fabricate a working adapter.

Before writing executable bindings:
1. Inspect the actual installed OpenCode version and executable.
2. Inspect the official documentation/help output for agent definitions, subagent/task tools, session listing, session status and message/output retrieval.
3. Determine whether the current host exposes these operations to the Governance Engine process.
4. Record exact supported operations and limitations in `runtime_capabilities.json`.
5. Implement only verified operations and map them to `../adapter_contract.json`.
6. Run a harmless integration test that dispatches at least two real independent role sessions, captures distinct runtime-generated session IDs, retrieves both outputs, and records evidence.
7. Test error, timeout and unavailable-provider paths.

Do not assume OpenCode can load agent definitions from arbitrary folders. Do not create root-level OpenCode configuration as part of this framework without checking the user's root-structure constraint and asking before any required exception.

Until the above steps are completed in the actual local OpenCode environment, status is NOT RUNTIME-INTEGRATED.
