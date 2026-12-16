# Intelligent Agent — Autonomous Execution Protocol

## Purpose

This protocol defines the required behavior for any MCP-compatible IDE AI Agent connected to this Intelligent Agent. The Intelligent Engine is the only workflow brain. The MCP Server is the universal connection, permission, host-capability and evidence gateway. There is no separate Agent Adapter and no second orchestration brain.

## One-time startup

When the user says `Follow AGENTS.md` (or the client’s equivalent follow-instructions trigger):

1. Read the protected root `AGENTS.md` and this protocol. Never edit, move, rename or delete `AGENTS.md`.
2. Discover the connected MCP server and call `autonomous_workflow_contract`, `system_status`, `get_system_capabilities`, `verify_agent_connection`, `list_engineers`, `run_readiness_audit`, `permission_status`, `workspace_overview` and the Engine readiness CLI.
3. Verify the real repository root, path containment, MCP server process, Engine startup and all 25 Engineer instruction profiles. A profile existing is not proof that its Engineer was activated.
4. Process all 25 Engineer roles in canonical order. Give each role a distinct bounded assessment, collect its actual response, domain-specific evidence and execution identity, then record the result. Do not fabricate activation or reuse identical evidence.
5. Execute all mandatory runtime checks. QA Automation must run actual automated test commands and capture command, working directory, exit code, test counts and output. QA Testing must discover the runnable application, build it when necessary, launch the current EXE/application when present, and perform real UI/workflow interactions. A project-tree inspection is not an EXE launch.
6. Evaluate the persisted evidence with Intelligent Engine. Do not mark Development Ready unless every mandatory applicable check has fresh evidence-backed PASS.

## Evidence formats required by the readiness gate

Each Engineer activation record must be JSON with a distinct `execution_id`, the exact `role`, a meaningful `activation` description, non-empty `actions`, and non-empty `checks`. Every check must include `name`, `result: "PASS"` and inspectable `evidence`. The 25 execution IDs must be unique. A profile read or generic project-tree inspection alone is not an Engineer activation.

Example shape (values must describe real work, not copied placeholders):

```json
{
  "role": "Architecture Engineer",
  "execution_id": "unique-run-id",
  "activation": "Performed architecture-specific readiness assessment",
  "actions": ["Inspected module boundaries", "Checked architecture constraints"],
  "checks": [{"name": "architecture boundary review", "result": "PASS", "evidence": "Observed concrete findings"}],
  "result": "PASS"
}
```

Every non-QA runtime check must be recorded as JSON with `action`, `result: "PASS"` and inspectable `evidence`. QA Automation evidence must include a non-empty `commands` array; each entry requires `command`, `working_directory`, `exit_code: 0`, `passed > 0` and `failed: 0`. QA Testing and desktop GUI evidence must include `launch.artifact_path`, `launch.attempted: true`, `launch.result: "PASS"`, a positive process `launch.pid`, and non-empty `interactions`; every interaction requires `action`, `result: "PASS"` and inspectable `evidence`. Desktop NOT_APPLICABLE is permitted only with explicit discovery evidence proving no applicable desktop target exists.

## Repair ownership

- A product/domain defect belongs to the responsible one of the first 23 Domain Engineers. That Engineer diagnoses, implements the fix, runs its domain self-test and reports to Intelligent Engine.
- QA Automation Engineer and QA Testing Engineer independently verify; they do not repair product code or assign work directly.
- A host/infrastructure defect (MCP connection, Engine startup, permissions, missing runtime, command/tool installation, workspace paths, process launch, GUI automation or evidence transport) belongs to Intelligent Engine for diagnosis and coordination. The connected IDE AI Agent performs the authorized host operation through MCP.
- Intelligent Engine monitors every assignment, validates evidence, routes defects to the narrowest owner and orders the affected QA retests.

## Persistent repair/retest controller

Continue the workflow while fixable failures remain. For every failure: capture evidence, diagnose root cause, change the relevant implementation/configuration/environment, rerun the failed check, run relevant regression checks, and repeat QA. Never rerun an unchanged failing command without a new diagnosis.

Persist task state and checkpoints so an interrupted client can resume. Use bounded per-action timeouts, progress checkpoints, resource limits, duplicate-failure/no-progress detection, rollback for unsafe changes and a durable retry queue. Do not create an uncontrolled tight infinite loop. If a genuinely external blocker prevents progress (missing user-only credential, unavailable hardware/service or a permission the host has not granted), preserve NOT READY, record the exact blocker and all remaining checks, and resume when it becomes available. Never call a blocker a pass.

## Host execution and tools

Use the MCP host tools for repository-contained commands, test execution, application launch, tool discovery and evidence capture. Install only a tool required by a real Engineer task; prefer the project-managed environment or Intelligent Agent's Tool Manager, pin versions where possible, record install output and verify the installed tool. Never install globally or alter unrelated machine software without an explicit scoped permission. Never delete user files, credentials, unrelated software, source files or active-task evidence.

The MCP Server exposes operations; it does not reason, dispatch Engineers, or force an AI client to continue. The connected IDE AI Agent is the execution actor. It must consume the Engine's next-action result and continue the same task until the Engine returns READY or a genuine external blocker. A generic MCP server cannot compel a client model that ignores its tool instructions; client support for tool calls and (for GUI checks) desktop interaction is required.

## Self-improvement

Intelligent Engine may collect verified lessons from completed tasks, identify recurring failures, propose and test improvements to its own code/configuration, and promote changes only after its regression suite and relevant QA pass. Keep a rollback point and audit trail. Never self-modify protected policies, permissions, `AGENTS.md`, or security boundaries without owner authorization.

## Required final gate

Development Ready is permitted only after:
- live MCP handshake and current Engine startup;
- all 25 role-specific assessments/activations in canonical order;
- all mandatory runtime checks with fresh evidence;
- actual automated QA execution;
- actual application/EXE launch and UI interaction when a runnable target exists (otherwise evidence-backed NOT_APPLICABLE);
- successful task-state persistence, tool discovery/invocation, permission-boundary tests and project-root cleanliness;
- no unresolved FAIL, BLOCKED, missing or stale evidence.

Print the Task Final Report in the connected AI Agent conversation. Never create a report file by default. Keep all Intelligent Agent-owned files, logs, state, test data and generated artifacts under `Intelligent Agent/`; keep the project root clean.