# Universal Autonomous Self-Healing Engine

## Purpose

The Intelligent System must recover from any safely repairable problem within the connected project and its authorized development environment. This is a general recovery capability, not a Qt-DLL-specific fix.

## Coverage

The engine applies to problems involving:

- project files, folder structure, configuration, source code and dependency integration;
- connected AI Agent capabilities, MCP connection, tool discovery/invocation and engineer handoffs;
- QA Automation Engineer and QA Testing Engineer setup, execution, evidence and reporting;
- missing, incompatible or broken tools, packages, runtimes and project dependencies;
- CMake/build configuration, compiler/linker errors, packaging and deployment;
- EXE startup, missing DLLs, runtime crashes, UI loading, Qt WebEngine and user flows;
- framework state, health checks, evidence integrity, workflow gates and incorrect PASS decisions.

This coverage is broad but not a promise that every external, hardware, permission-restricted or unknowable issue can be repaired automatically.

## Mandatory recovery cycle

For every detected problem, the connected AI Agent must execute this cycle:

1. **Detect:** capture the exact failure, command, exit code, process state, screenshot/log and environment where applicable.
2. **Diagnose:** identify the root cause; distinguish symptoms from causes; inspect relevant files, dependencies and recent changes.
3. **Plan:** select a task-scoped, least-risk repair strategy and identify expected side effects and rollback.
4. **Repair:** execute the change using the connected host's actual terminal/filesystem/build/UI capabilities. Do not claim an action that the host did not execute.
5. **Retest:** QA Automation Engineer reruns affected automated checks. QA Testing Engineer independently repeats real application/runtime/UI checks when applicable.
6. **Governance verification:** validate command results, exit codes, logs, screenshots, artifact hashes and the original acceptance criteria.
7. **Resolve or continue:** only verified PASS closes the recovery. A failed retest returns to diagnosis with a different safe strategy.

## Autonomy and retry policy

- Recovery has no arbitrary attempt ceiling by default. Continue the diagnose → new safe strategy → actual repair → independent retest cycle until verified PASS or a genuine stop condition is reached. An explicit per-case attempt budget may be supplied only when the task requires one.
- Every attempt must record diagnosis, distinct strategy, action, result, evidence and rollback details.
- Do not repeat an identical strategy after it has failed unless materially new evidence changes the diagnosis; record that new evidence and why the strategy is now different.
- After a failed attempt, inspect the new evidence and choose an alternate strategy rather than blindly rerunning the same command.
- Do not stop merely because a fixed retry count was reached. Preserve state and evidence while selecting new safe strategies; never repeat the same failed strategy without materially new evidence.
- This is a persistent convergence loop, not blind command repetition: every cycle must add diagnosis/evidence, change strategy, execute a real repair, and independently retest. Stop only for verified PASS, required user approval, unavailable host capability, unsafe/out-of-scope action, or when no new safe strategy remains.

## Safety, permissions and rollback

The agent may autonomously perform reversible, task-scoped project actions: inspect files, edit project-scoped configuration/source, install approved project-local dependencies from trusted sources, run builds/tests, launch its own test processes, capture evidence and restore its own backups.

Require explicit user approval before:
- administrator/elevated actions or system-wide settings changes;
- firewall, endpoint-security or other security-control changes;
- accessing credentials/secrets or changing authentication;
- paid services, license purchases or billable resources;
- destructive/irreversible operations, broad deletion or production-data changes;
- actions outside the assigned project/environment scope.

Before risky edits, create a recoverable backup or a version-control checkpoint. If verification fails, rollback the attempted change when safe, preserve diagnostic evidence, and try a different strategy. Never delete user-owned data or terminate user-owned active processes.

## Ownership

- **Connected AI Agent:** owns root-cause analysis, repair planning and actual local repair execution.
- **QA Automation Engineer:** owns automated diagnosis support, automated tests, dependency/build/static/security/performance checks and regression after repair.
- **QA Testing Engineer:** owns real EXE launch, UI/runtime inspection, screenshot/log evidence and independent manual retesting.
- **Governance Engine:** enforces workflow state, permissions, evidence requirements, retry policy and truthful PASS/FAIL/BLOCKED/NOT_VERIFIED decisions.

Exactly these two QA engineer roles exist. Do not invent additional engineers.

## MCP recovery tools

- `start_recovery`: opens a durable recovery case with problem, category, severity, evidence and optional retry budget (unlimited by default).
- `record_recovery_attempt`: records diagnosis, strategy, action, result and evidence; rejects repeating an identical failed strategy.
- `complete_recovery`: closes only after independent verification evidence; failed/unverified checks return to retry or blocked state.
- `get_recovery_status`: retrieves recovery history and current state.

The MCP server records and enforces recovery state. It does not itself control the local desktop, run arbitrary shell commands, install software or edit the user's project. The connected AI Agent must execute those actions through its verified host capabilities.

## Truthful completion

A recovery is **RESOLVED** only when:
- the repair action actually ran;
- the relevant automated checks passed;
- real application/runtime/UI retesting passed where applicable;
- evidence is attached and independently reviewed;
- the original failure no longer reproduces.

A missing screenshot, missing DLL check, unexecuted command, unverified build or MCP connection badge alone is never proof of recovery. If a capability is unavailable or approval is required, report BLOCKED. If evidence is missing, report NOT_VERIFIED. Never let a readiness or final report override an unresolved recovery case.
