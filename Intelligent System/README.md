# Intelligent System

Intelligent System is the single gateway between a compatible AI agent and the Engineer Team.

## Architecture

`AI Agent (MCP host) -> Intelligent System (MCP server) -> Engineer Team (18 role instruction sets)`

The connected AI agent remains the execution host. Intelligent System discovers the configured roles, selects relevant engineers, returns each engineer's authoritative instructions and a scoped dispatch contract, and records the agent's reported result.

**Important:** Engineer folders are role definitions and operating instructions, not 18 independently deployed LLM processes. This implementation does not spawn separate AI agents or execute project code on its own.

## Files

- `server.py` — MCP server, task-routing tools and capability registration.
- `capabilities.py` — persistent memory, dependency-aware task orchestration, failure diagnosis, read-only project inspection, tool inventory, Git rollback preparation and evidence validation.
- `intelligent_system.config.json` — system, routing, lifecycle and safety configuration.
- `requirements.txt` — Python dependency.
- `AGENT_MCP_CONFIG.example.json` — generic MCP host configuration example.
- `Engineer Team/` — authoritative 18-engineer definitions and shared autonomy standard.

Keep `server.py` as the root MCP entry point. Supporting architecture is organized into `Core/`, `Agent Adapters/`, `Connection Bridge/`, `Governance Engine/`, and `Tests/`. Do not create a second MCP server or duplicate the existing Engineer Team.

## Autonomous Intelligence Architecture

The 14 Core Python modules now contain initial working service logic and are imported by the MCP gateway. The connected AI agent remains the execution host; these modules plan, inspect, classify, compare, validate and coordinate rather than independently editing project code.

| Python file | Current implementation | Remaining boundary |
|---|---|---|
| `project_analyzer.py` | Read-only path and manifest discovery; exposed through architecture review | No deep source/dependency analysis |
| `architecture_intelligence.py` | Basic layout heuristics; exposed through architecture review | No semantic architecture graph |
| `task_planner.py` | Dependency ordering and cycle validation; MCP tool | Does not execute subtasks |
| `autonomous_orchestrator.py` | Handoff packet helper; imported by gateway | Agent executes the handoff; advanced orchestration pending |
| `agent_monitor.py` | Bounded explicit-event recorder; MCP activity tools | No passive/background IDE monitoring |
| `diagnostic_engine.py` | Failure-text classification; MCP tool | Root cause requires evidence and Engineer review |
| `self_healing_engine.py` | Safe recovery-plan generation; imported by gateway | Does not apply fixes or run retests |
| `performance_optimizer.py` | Supplied before/after metric comparison; MCP tool | Does not run benchmarks |
| `memory_engine.py` | Adapter to existing persistent memory tools; imported by gateway | SQLite implementation remains in `capabilities.py` |
| `tool_manager.py` | Inventory assessment; imported by gateway | No install/update/removal actions |
| `verification_engine.py` | Structured evidence-record validation; imported by gateway | Does not authenticate outputs or execute tests |
| `self_improvement_engine.py` | Evidence-gated proposal helper; imported by gateway | No self-modification; approval remains required |
| `recovery_manager.py` | Rollback approval validation; imported by gateway | Existing Git checkpoint tools remain in `capabilities.py`; no rollback execution |
| `safety_policy_engine.py` | Conservative risk screening; MCP tool | Host permissions remain authoritative |

### Governance Engine

The `Governance Engine/` now contains `supervision.py`, `compliance_checker.py` and `health_monitor.py`. The MCP server loads these components and exposes `governance_review_task`. It checks task lifecycle and supplied evidence records; it does not independently prove that a test or IDE check ran. The review returns `COMPLIANT_FOR_REVIEW` or `FOLLOW_UP_REQUIRED`, not an automatic product release approval.

### Agent activity and monitoring

The MCP server exposes `record_agent_activity` and `get_agent_activity`. The connected host must explicitly send task events. The monitor cannot passively see the agent's internal activity, VS Code Terminal, Problems panel or Debug Console. Missing event/diagnostic data remains NOT VERIFIED.

### Tests and implementation status

- Unit and integration test files have been added under `Tests/Unit/` and `Tests/Integration/`.
- Unit, integration, static MCP-contract and security tests completed successfully in GitHub Actions (run #65).
- The same suite can be run locally with: `python -m unittest discover -s Tests -p "test_*.py" -v`.
- In-process MCP server dispatch/activity/result/governance integration passed. Live stdio handshake, external host tool discovery, actual external host event delivery and IDE diagnostics remain NOT VERIFIED.
- Do not mark the system DEVELOPMENT READY until tests execute successfully and the connected host verifies live MCP tools and applicable IDE surfaces.

## Folder architecture

| Folder | Purpose | Current state |
|---|---|---|
| `Core/` | 14 initial Python intelligence services | Code added and imported by MCP gateway; test execution pending |
| `Agent Adapters/` | Agent-host compatibility guidance and sanitized config templates | Documentation/config scaffold; concrete provider-specific adapters pending |
| `Connection Bridge/` | MCP communication contract and bridge configuration | stdio contract documented; explicit host event reporting added through MCP tools |
| `Engineer Team/` | Authoritative 18 Engineer role definitions | Existing |
| `Governance Engine/` | Supervision, compliance and event-health services | Initial code wired into MCP gateway; tests/live verification pending |
| `Tests/` | Unit, integration, MCP, security and end-to-end checks | Unit/integration test files added; not yet run; other suites pending |

A code file or test file is not proof of a passing runtime. Preserve the distinction between IMPLEMENTED, TESTED and LIVE-VERIFIED in all reports.

## Requirements

- Python 3.10 or newer.
- A compatible MCP host that supports MCP over stdio.
- Access to this project folder.

## Install and run (Windows PowerShell)

From the `Intelligent System` folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe server.py
```

The server communicates over standard input/output. Do not add print/debug output to stdout; use stderr or the host's logging facilities.

## Connect an AI agent

Configure the agent's MCP settings with the equivalent of:

```json
{
  "mcpServers": {
    "intelligent-system": {
      "command": "C:/FULL/PATH/TO/PROJECT ROOT FOLDER/Intelligent System/.venv/Scripts/python.exe",
      "args": [
        "C:/FULL/PATH/TO/PROJECT ROOT FOLDER/Intelligent System/server.py"
      ]
    }
  }
}
```

Replace the example paths with the actual absolute path on the machine running the agent. The exact settings file/location depends on the MCP host. Keep the command and args as separate fields. Do not put API keys or passwords in this file.

## MCP tools exposed

| Tool | Purpose |
|---|---|
| `system_status` | Check gateway/team readiness. |
| `run_self_check` | Validate engineer files, team count and routing references. |
| `list_engineers` | List the configured engineer roles and boundaries. |
| `get_engineer_instructions` | Read one role's `ENGINEER.md`. |
| `dispatch_task` | Select relevant engineers and return scoped assignments/instructions. |
| `report_task_result` | Record the connected agent's actual task result and evidence. |
| `get_task_status` | Retrieve task status during the current server session. |
| `diagnose_system` | Diagnose local configuration and Engineer Team issues. |
| `recover_system` | Attempt bounded, safe in-process recovery and verify the result. |

## One-command Development Readiness Gate

The root `AGENTS.md` is only the entry point. When the user says `follow agents.md` (also accept `follow AGENTS.md` and the legacy `follow agile roadmap`), the connected AI agent MUST run this complete gate automatically. Do not ask the user to repeat steps that are already defined here.

### Gate execution contract

1. **Discover the actual project root.** Confirm that the root `AGENTS.md` and this `Intelligent System/` directory are present. Read the authoritative configuration and Engineer Team files. Do not assume a copied framework is connected merely because files exist.
2. **MCP process and live connection.** From the AI Agent host, verify the configured MCP server process/session, complete a live MCP handshake, discover all tools actually advertised by the server, and successfully call every advertised tool. For the current server, expect these nine tools: `system_status`, `run_self_check`, `list_engineers`, `get_engineer_instructions`, `dispatch_task`, `report_task_result`, `get_task_status`, `diagnose_system`, and `recover_system`. Compare discovered tools with the actual server advertisement; missing, extra-unexpected, undiscoverable, or uncallable required tools are not PASS. Record tool names, results, errors and measured latency. A server-side `READY` response alone is not proof of host connectivity.
3. **Server and configuration health.** Call `system_status`, `run_self_check`, and `diagnose_system`. Require valid JSON, correct paths, healthy routing, no missing/duplicate role IDs, and all 18 configured Engineer instruction files. If degraded, call `recover_system` once within its documented safe limits, then rerun affected checks. Do not edit authoritative files or perform privileged/destructive recovery without approval.
4. **Engineer activation and dispatch round-trip.** Call `list_engineers`; verify the configured 18 roles and their boundaries. Load each role's `ENGINEER.md` using `get_engineer_instructions` and confirm the returned role matches the requested role. Run a harmless readiness-probe dispatch using the appropriate configured Engineer(s), then report the probe result and retrieve it with `get_task_status`. Confirm that dispatch, result reporting, status retrieval and handoff metadata work. This proves instruction delivery and routing, not 18 independent running AI processes; Engineers are role instruction sets executed by the connected AI Agent.
5. **Project environment readiness.** Inspect the actual project stack, required SDKs/toolchains, dependency manifests, configured build system, environment variables by presence only (never reveal secrets), required local services, permissions and available test commands. Run only safe, relevant environment checks. Do not install, upgrade, delete or change system settings without authorization. A capability that is irrelevant to the current project must be marked N/A with a reason, not silently skipped.
6. **Build and test capability.** Identify and run the project's existing non-destructive validation commands, such as syntax/compile checks, configuration validation, unit tests, integration tests, static analysis and build checks where applicable. Verify that test discovery works and that results are real. Do not claim GUI/manual/EXE tests unless the connected agent actually launches and observes the application. Do not invent performance, CPU, RAM, GPU, latency or timing measurements.
7. **QA and release readiness.** Verify that QA Automation and QA Testing instructions load and their responsibilities are distinct. Confirm available test runners and manual launch access. For projects requiring multiple build targets, check every required target; any unlaunched or unobserved target is NOT VERIFIED. Do not mark release readiness from configuration inspection alone.
8. **Evidence and gate decision.** Maintain a per-check record containing check ID, expected condition, command/tool/action, timestamp, actual result, evidence reference/output, duration, and PASS/FAIL/BLOCKED/NOT VERIFIED/N/A. N/A requires an explicit applicability reason. Re-run failed checks after safe remediation. Do not suppress errors or warnings that the project's governance defines as blockers.
9. **PASS-only report.** Generate the final `DEVELOPMENT READY` report only when every mandatory applicable check is PASS and every N/A has a valid reason. If any check remains FAIL, BLOCKED, NOT VERIFIED, skipped, timed out or lacks evidence, do not generate a readiness-success report. Instead return a concise `DEVELOPMENT NOT READY` blocker report listing each failed/unverified gate, evidence and next action. Never label partial readiness as full readiness.

### IDE diagnostics and zero-output gate (strict)

The Development Readiness Gate MUST inspect and validate the project's actual diagnostics, not merely state that the IDE looks clean.

**Required surfaces**
- **Terminal:** Run the project's relevant configure, build, test, lint, type-check and validation commands through the connected AI Agent host. Capture complete stdout, stderr, process exit code and command. Fail on non-zero exit, compiler/build/test errors, or any warning/error diagnostic emitted by the project's required validation commands under the strict zero-warning policy.
- **Problems:** Obtain diagnostics from the actual VS Code Problems collection through a supported IDE/agent integration when available. Also run the project's authoritative compiler, language-server-compatible CLI, linter, formatter check, type checker and static-analysis tools where configured. Record severity, file, line, source and message. The CLI checks are supporting evidence; they are not proof that the VS Code Problems panel itself is empty.
- **Debug Console:** Start the real configured debug launch through the connected IDE/agent host when that launch is part of the project readiness requirements. Capture Debug Console output and debug-session termination/exit status. Fail on runtime exceptions, unhandled errors, failed assertions, crash reports, or warning/error diagnostics under the strict zero-warning policy. If the host cannot read Debug Console output, mark this surface NOT VERIFIED; do not infer it is empty from a successful build.
- **Warnings policy:** The user's strict readiness target is zero unresolved errors AND zero warnings across the required project diagnostics. Do not hide, suppress, downgrade, filter out, or relabel diagnostics merely to obtain PASS. Existing third-party/toolchain informational notices may be separately classified only if the project's policy explicitly permits them; otherwise they remain blockers under strict zero-warning mode.
- **Fix and retest loop:** For each finding, capture evidence, identify the owning Engineer, dispatch the correction through Intelligent System, apply only authorized changes, rerun the exact failing command/debug scenario, then rerun the broader affected test suite. Repeat while progress is being made; if a fix is unsafe, needs approval, cannot be reproduced, or remains unresolved, stop and report BLOCKED/NOT VERIFIED with evidence. Never claim that all future runs will be warning-free.
- **Clean baseline:** PASS requires fresh post-fix evidence showing zero errors and zero warnings on every required surface, successful exit codes, and all applicable tests passing. A clean build alone does not prove a clean Problems panel or Debug Console. If the VS Code host integration does not expose a surface, that surface is NOT VERIFIED and the Development Ready gate stays closed.

**Important capability boundary:** An MCP stdio server does not automatically receive VS Code Terminal, Problems or Debug Console contents. The connected AI Agent needs actual host-side IDE/terminal/debugger capabilities or an explicitly configured supported integration to read them. If those capabilities are unavailable, it must report NOT VERIFIED rather than fabricate output. This policy checks and repairs current findings; it cannot guarantee that no new warning/error will ever appear after future code or environment changes.

### Required gate groups

- **G0 — Entry & project identity:** root path, root instruction file, Intelligent System folder, authoritative config and team registry.
- **G1 — MCP host connection:** process/session, handshake, advertised tool discovery, successful call of every required tool.
- **G2 — Intelligent System health:** config parse, self-check, diagnostics, recovery result and healthy status.
- **G3 — Engineer Team:** expected count 18/18, unique role IDs, all instruction files readable, correct role mapping and domain boundaries.
- **G4 — Activation & lifecycle:** Engineer instruction retrieval, scoped dispatch, result reporting, task status retrieval and handoff validation.
- **G5 — Development environment:** project toolchain, dependencies, services, permissions and relevant command availability.
- **G6 — Build & automated testing:** applicable syntax, compile, configuration, unit, integration, static and build checks.
- **G7 — QA/manual/release capability:** QA role readiness, test runner availability and actual required target launch/observation where applicable.
- **G8 — IDE diagnostics:** actual Terminal, VS Code Problems and Debug Console evidence; zero unresolved errors and warnings under strict policy.
- **G9 — Evidence integrity:** every result traceable to actual output; no fabricated metrics or inferred PASS.
- **G10 — Final decision:** PASS-only readiness report or explicit blocker report.

### Host/server responsibility boundary

The connected AI Agent host performs host-side MCP handshake/tool discovery and executes project commands/tests. The MCP server performs its own local configuration and Engineer Team checks and supplies routing/instructions/task tracking. The stdio server cannot prove its own host connection, call its own tools through the host, restart its parent host, or reconnect a disconnected agent. If the host cannot reconnect it, the gate must stop as BLOCKED/NOT VERIFIED. Do not claim continuous monitoring or autonomous recovery that is not implemented.

### Development start rule

After all mandatory gates pass, the AI Agent may begin development and must continue using Intelligent System dispatch, Engineer domain ownership, evidence-based testing and task-result reporting. The readiness gate is a preflight, not a substitute for testing each development task.

## Task flow

1. The AI agent calls `system_status`, `run_self_check`, and `list_engineers` when it connects.
2. Health checks reload and validate authoritative configuration. Before a core Engineer operation, the server makes one bounded reload/validation attempt and blocks the operation if the system remains unhealthy.
3. The agent can call `diagnose_system` to inspect local failures and `recover_system` to request a bounded recovery attempt.
4. The agent calls `dispatch_task` with the user's request and acceptance criteria.
5. Intelligent System selects relevant engineers (or honors explicit `requested_engineers`) and returns instructions, scope, boundaries, dependencies, evidence and handoffs.
6. The connected AI agent executes the work, observing project instructions, permissions and engineer ownership boundaries.
7. The agent calls `report_task_result` with the actual status, changed paths and evidence.
8. The agent can call `get_task_status` to retrieve the latest report.

## Routing behavior

Automatic routing uses configurable keyword matching against the task description and returns up to four relevant roles. If no role matches, Architecture Engineer is returned for initial scoping. This is a deterministic first-pass router, not an LLM semantic classifier; the connected agent should review relevance and request a corrected dispatch if needed.

## Self-healing and recovery

- Recovery is bounded and event-driven: health checks run on status/self-check calls and before core Engineer operations; each core operation gets one safe configuration reload and validation attempt, and remains blocked if health is still degraded.
- Recovery can reload valid on-disk JSON configuration into memory, preserve the last-known-good in-memory configuration when reload fails, and revalidate Engineer instruction files and routing references.
- `diagnose_system` reports local configuration and Engineer Team problems. `recover_system` attempts safe in-process recovery and reports whether the system remains blocked.
- The server does not silently rewrite source/configuration files, install packages, change permissions, or perform destructive repairs. Missing or corrupted source files require restoration from a trusted source.
- This is not a continuous external watchdog. An MCP stdio server cannot guarantee that it can restart itself after its own process exits, nor can it independently restart VS Code or reconnect a disconnected AI Agent. The MCP host must restart/reconnect the server and verify the live handshake and tool discovery.
- Local `READY` means only that configuration and Engineer instruction checks passed. It does not prove that the AI Agent host is connected or that the host discovered/can call every tool.

## Task state and limitations

- Task records are held in memory and are cleared when the MCP server restarts.
- The server reads the live `TEAM_CONFIG.json` and role `ENGINEER.md` files at startup/on request.
- It does not access or edit the user's project files, run shell commands, install project dependencies, or deploy code.
- It does not create independent AI workers. The connected agent performs the work using the returned role instructions.
- Paid, privileged, destructive, external-data-transfer and production-impacting actions still require approval.
- An MCP server process must be started by the MCP host; adding files to GitHub alone does not establish a live connection.

## Verification

Run:

```powershell
.\.venv\Scripts\python.exe -m compileall -q server.py
.\.venv\Scripts\python.exe -c "import json; json.load(open('intelligent_system.config.json', encoding='utf-8')); json.load(open('Engineer Team/TEAM_CONFIG.json', encoding='utf-8')); print('JSON OK')"
```

A successful local startup and MCP handshake must still be verified on the machine and host that will run the agent.


## Seven capability groups

The connected AI agent remains the coding and command-execution host. These services give it durable context, structured planning and evidence checks without pretending that the MCP server is a second coding agent.

1. **Persistent Memory System** — `memory_save` and `memory_recall` store non-secret project decisions, constraints and context in local SQLite at `.state/intelligent_system.sqlite3`. This data survives MCP server restarts; credentials and secrets must never be stored.
2. **Task Orchestration** — `orchestrate_task` accepts explicit subtasks, engineer ownership, acceptance criteria and dependencies; it validates unknown dependencies and cycles, then persists a topological execution plan. It does not spawn independent workers.
3. **Error Detection & Recovery** — `analyze_failure` classifies reported errors, stores incident history and recommends bounded next actions. It does not silently edit files, install packages or claim that a repair ran.
4. **Project Understanding Engine** — `inspect_project` performs bounded, read-only directory and manifest discovery. It excludes common generated/dependency directories and does not read source contents or secrets.
5. **Tool & Capability Manager** — `manage_tool_inventory` supports inventory sync/list and reuse assessment. It never installs, updates or removes tools; the connected agent must check compatibility and obtain required approval.
6. **Version Control & Rollback** — `create_git_checkpoint` records a Git commit only when the working tree is clean. `prepare_rollback` returns a rollback command only after the exact `ROLLBACK <checkpoint_id>` phrase. The server never executes the rollback; the connected agent must present the destructive effect and obtain user confirmation.
7. **Independent Quality Verification** — `verify_evidence_bundle` checks supplied command metadata, exit codes, evidence-file existence and SHA-256 hashes. Its result is only `EVIDENCE_VALID` / `EVIDENCE_INVALID`; it does not run tests or replace QA Testing Engineer's real launch/runtime checks.

### Capability boundaries and persistence

- SQLite capability records (memory, plans, tool inventory, incidents and checkpoints) persist across server restarts and are stored under `.state/`, which is excluded from Git.
- Existing `dispatch_task` / `report_task_result` task-session records remain in memory and still clear when the MCP server restarts. Use the persistent orchestration plan and memory tools for durable context.
- Project inspection and Git checkpoint creation use read-only inspection. No project source edits, package installation, tool removal, test execution, or rollback execution are performed by this server.
- Evidence validation confirms artifact/report consistency only. A connected agent must still run the commands, capture genuine outputs, and complete independent automated and manual QA.
- New capability tools must be discovered and individually called by the MCP host after deployment. A successful GitHub commit does not prove a live MCP connection or host discovery.
