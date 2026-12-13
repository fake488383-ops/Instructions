# Autonomous Intelligent Engine

## Purpose
The `Autonomous Intelligent Engine` is the single workflow authority inside Intelligent System. It owns task planning, the ordered 25-Engineer assessment, coordination, monitoring, failure diagnosis, recovery coordination, evidence verification, knowledge and final reporting. Its modules are capabilities of one Engine, not separate Engines.

The Engine does not edit project files, run host commands or control applications itself. A connected host integration must supply the `AgentAdapter` defined in `Coordination/coordinator.py`; that adapter delegates actual implementation and permitted host actions to the connected AI Agent. No adapter or disconnected Agent means BLOCKED, never simulated success. The MCP Server remains a transport and evidence interface, not a second decision-making Engine.

## AI Agent entry, discovery and task routing

The root `AGENTS.md` is a short discovery pointer only. When the user requests the Intelligent System workflow or says `Follow AGENTS.md` / `follow agent`, the connected AI Agent must discover `Intelligent System/`, read this README, then follow `ENGINE POLICY.md`, `ENGINE CONFIGURATION.json` and the MCP Server documentation/configuration. Connect through the configured MCP host and verify the live tools; if any required file, connection or capability is unavailable, report the actual blocker. Never assume or simulate readiness.

For a first-time setup or an unverified readiness state, run the readiness-only gate described below before product development. This gate verifies the framework, live MCP/Agent connection, all 25 Engineer folders and their readiness, applicable QA tools, project structure, and relevant Debug/Release build and launch paths. When a QA Engineer provides a bootstrap script, execute it through the connected Agent within existing permissions, then verify the installed tools by real version/invocation checks and update that Engineer's own Tools/manifest.json. Merely finding a script or manifest is not tool-readiness evidence; skipped required bootstrap or unverified required tools must remain NOT_READY/BLOCKED, not be reported as READY. It may repair framework-owned setup and bootstrap required QA tools only within their owners' locations and existing permissions; it must not implement product features or modify product source code during this initial gate.

After readiness passes, the task flow is: user request → Engine analysis and planning → connected AI Agent execution under the ordered 25-Engineer workflow → QA Automation Engineer → QA Testing Engineer → evidence-based verification and final report. The Engine is the sole workflow decision authority; the MCP Server is the transport, input-validation and evidence interface. The connected AI Agent performs host actions.

## Strict artifact and folder ownership

- The complete Intelligent System framework, its source code, configuration, runtime state, audit records, logs, recovery data, integration adapters, documentation and AI-Agent working artifacts that belong to this framework must remain inside `Intelligent System/`.
- The root `AGENTS.md` is the single intentional root-level entry point. It points to this framework; do not create additional Intelligent System files, logs, reports, caches, temporary files or configuration beside it in the project root.
- Each Engineer exclusively owns its own folder under `Intelligent System/Engineer Team/<Engineer Name>/`. That Engineer's instructions, tools, manifests, tool environments, test assets, domain knowledge, working notes and Engineer-specific reports belong inside that folder or its explicitly designated subfolders.
- One Engineer must not create, modify, move or manage another Engineer's owned files or tools. Shared framework policy, coordination, runtime and audit records belong to their corresponding locations inside `Intelligent System/`, not inside an arbitrary Engineer folder.
- When an Engineer performs legitimate product development, product source files must still go to the project's established product-code locations. The ownership rule does not mean putting application source code, production configuration or user deliverables inside an Engineer's private folder. The Engineer remains the domain owner and must use the designated project destination.
- Never use the project root as a scratch, staging, download, build, report or runtime directory. Keep generated framework artifacts inside the framework and generated Engineer artifacts inside their owner folder.
- Before creating or changing an artifact, identify its owner and canonical destination. If the destination is ambiguous or conflicts with another owner's boundary, stop and report the conflict rather than writing elsewhere.

## Implemented module layout

- `Core/`: Engine runtime, task lifecycle and transactional SQLite state.
- `Coordination/`: canonical 25-Engineer registry and Agent adapter contract.
- `Monitoring/`: connection health and task progress snapshots.
- `Recovery/`: bounded recovery attempts with fresh health verification.
- `Knowledge/`: explicit, validated lessons stored separately from task state.
- `Improvement/`: evidence-backed proposals, test and approval gates; no automatic self-modification.
- `Governance/`: protected-path and high-impact-action policy checks.
- `Verification/`: all-25 assessment, domain self-test and ordered QA evidence gates.
- `Tests/`: automated unit tests for the Engine lifecycle and safety gates.
- `Runtime/`: local-only Engine state and runtime artifacts; never commit generated runtime data.

Configuration is in `ENGINE CONFIGURATION.json`; policy is in `ENGINE POLICY.md`. Runtime SQLite state is created under `Intelligent System/Runtime/` and must not be committed.

## First-run readiness and permissions

When the user invokes `Follow AGENTS.md`, the connected AI Agent must first perform a readiness-only audit. It must verify the live MCP connection by invoking actual Intelligent System tools, inspect the Engine and all 25 Engineer folders, verify required host capabilities, discover the real project structure and build outputs, execute available QA Engineer bootstrap scripts, verify required tools, and check the applicable Debug and Release build/launch paths. It must not begin requested product development during this initial gate.

For Windows file-lock-safe Engine tests, every SQLite connection must be closed deterministically after each operation; do not rely on the sqlite3 connection context manager alone because it commits/rolls back but does not close the handle. The canonical unit-test suite must pass on both Windows and Linux CI before the Engine test gate is marked PASS.

A VS Code `.vscode/launch.json` Release profile is a convenience, not a prerequisite for proving that a Release executable works. If a project has a valid Release EXE but no Release launch profile, launch the EXE directly using the project's verified runtime environment, capture real launch/exit evidence, and report the missing profile as a non-blocking configuration improvement. Do not claim the Release build is unverified solely because a launch profile is absent.

The Engine coordinates, monitors, diagnoses and assigns work; the connected AI Agent performs actual host actions. The Agent should use already-granted, least-privilege capabilities for project read/write, terminal and process execution, build execution, MCP tool invocation, network access when required for dependencies, and GUI/application interaction when manual launch verification requires it. A capability is considered available only after a harmless real probe or equivalent fresh host evidence. Instructions and MCP tools cannot grant, elevate or bypass operating-system, account, repository, sandbox or host permissions.

The audit may repair framework-owned configuration and bootstrap required tools inside their owning locations when the Agent already has permission. It must not silently change product code during readiness-only verification. If an approval, credential, external service or unavailable host capability is genuinely required, record the exact blocker and minimum user action. Never report READY while a required check is unverified or blocked.

## Local core checks

Run from this directory with Python 3.11 or newer:

```powershell
python engine.py --self-check
python -m unittest discover -s Tests -v
```

The self-check initializes the local SQLite state store only. The unit tests use a fake in-memory Agent adapter to test the Engine contract; they do not prove a real host Agent or MCP connection.

## Agent integration contract

The host integration must provide these methods:

- `health()`: return a fresh `{"healthy": true}` only while the Agent can accept work.
- `mcp_health()`: independently probe the live Intelligent System MCP connection and a real tool invocation; return healthy only when both succeed. This probe is required before every delegated Engine operation, not only at startup.
- `readiness_audit()`: run all required live host checks and return per-check evidence plus a live activation record for all 25 Engineers.
- `repair_readiness(issue)`: safely repair an in-scope readiness failure through an available authorized host channel.
- `assign_correction(issue, task)`: route a QA failure to the exact registered owner and return correction plus self-test evidence.
- `assess(name, task)`: obtain the Engineer's domain assessment. Return `RELEVANT`, `WORK_REQUIRED`, `NO CHANGE REQUIRED` or `BLOCKED`.
- `execute_domain(name, task)`: delegate that Engineer's scoped implementation and return status plus basic self-test evidence.
- `qa_automation(task)`: run the independent automated QA stage and return status/evidence.
- `qa_testing(task)`: run the manual/runtime QA stage after automation and return status/evidence.
- `recover(failure)`: request recovery through an independent permitted channel and report whether it was restored.

The adapter must not fabricate evidence. It must preserve Engineer ownership, permissions, protected files, artifact destinations and QA order. MCP tool availability alone is not proof that the host Agent is connected or can execute the requested action.

## Current readiness boundary

The Engine core and module interfaces are implemented, but a real host-specific `AgentAdapter` has not yet been connected or exercised against the local Agent/MCP runtime. Therefore this commit is an executable Engine core baseline, **not a claim that the complete local Intelligent System is production-ready**. End-to-end host integration, live connection recovery, real application/UI QA and local runtime verification remain required before declaring overall READY.


## QA tool bootstrap is an evidence gate

`QA Automation Engineer/Tools/manifest.json` and `QA Testing Engineer/Tools/manifest.json` are the only canonical manifests for their respective owners. Each QA Engineer owns its own `Tools/` directory, bootstrap/installer lifecycle and isolated `.runtime/` environment; neither QA Engineer may manage the other's tools.

On the first `Follow AGENTS.md` readiness run, the connected host Agent must invoke both QA bootstrap entrypoints in order, subject to each Engineer's platform/applicability checks. A successful installer must perform real package installation, verify actual versions and imports/invocations using the isolated interpreter, and persist the verified records (`status: ready`, version, install location and verification timestamp) in that owner's `Tools/manifest.json`. The readiness gate must independently re-check those recorded tools against the live host; stale manifest records are not proof.

An empty `tools` array means **no tools have been recorded as installed**. A present folder, README, manifest, installer script, CI pass, package name, or planned tool list is not installation evidence. If a required applicable tool is absent, its verification fails, bootstrap is skipped, or the connected Agent cannot execute it, report `NOT_READY` / `BLOCKED` with the exact missing tools and reason. Never convert an unverified or failed QA bootstrap into `READY`. A platform-specific tool set may be marked not applicable only when the host is actually detected and that decision is recorded with evidence; the other QA Engineer's successful bootstrap cannot substitute for it.

The two installers use only their owner's isolated `Tools/.runtime/venv` and do not perform administrator or global installation. Their manifests record observed installation state, not permission grants. GitHub CI validates repository structure and code; it does not install QA tools on the user's computer or prove local host readiness.


## Autonomous readiness and correction lifecycle

The Engine exposes `run_readiness()` as the first-run gate. It must pass before `run_task()` is allowed to begin product development. The host adapter's `readiness_audit()` must perform real probes and return a `checks` object with fresh evidence for: MCP server connection, actual host tool discovery, successful tool invocation, Agent health, exact Engineer registry, live activation response from every one of the 25 Engineers, both QA tool environments, project structure, project read/write and terminal/process execution. GUI interaction and Debug/Release build/launch checks are mandatory when the inspected project/host makes them applicable.

Every readiness activation record must include the exact registered Engineer name, a PASS/ACTIVE status and non-empty evidence. Every task assessment must also include non-empty live evidence; a name-only response or a declared activation without a real response is insufficient. Every mandatory readiness check must return PASS with non-empty evidence. A manifest, configuration entry, folder, script or declared connection is not proof of runtime readiness.

When a check fails, the Engine calls the adapter's `repair_readiness(issue)` only for a permitted, safe repair, then performs a completely fresh audit. Readiness cycles are bounded and resumable to prevent an endless hung process; reaching the cycle limit, losing the Agent, or encountering unavailable permissions returns NOT_READY/BLOCKED and preserves the evidence. The Engine never starts product development until a later readiness run passes.

During task QA, failed test output must identify the responsible registered owner in `failed_checks`. The adapter's `assign_correction(issue, task)` must route the issue to that owner, return PASS and provide correction evidence. The Engine then reruns QA Automation followed by QA Testing. Corrections are bounded and resumable; missing owner/evidence, repeated failure or an unavailable host capability keeps the task from PASS. Domain correction evidence is merged into that owner's verified result before final verification.

The host adapter contract therefore includes `readiness_audit()`, `repair_readiness(issue)` and `assign_correction(issue, task)` in addition to the task execution and recovery methods. These methods are host integration requirements, not capabilities created by this Python module. A real Kilo Code/other MCP host adapter, independent host-side MCP recovery watchdog, and local UI/build probes must still be connected and exercised before the deployed project can be called fully READY.
