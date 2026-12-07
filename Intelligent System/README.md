# Intelligent System

Intelligent System is the coordination, QA, evidence-verification and continuous-improvement layer between the user's connected AI Agent and the project.

## Architecture

1. **AI Agent** — understands the user's request, plans and performs actual source-code edits, shell commands, builds, application launches and fixes using its own host tools and permissions.
2. **MCP Server** — provides the supported communication interface between the host AI Agent and Intelligent System. It exposes only capabilities that are actually implemented.
3. **Intelligent System** — coordinates the task lifecycle, selects relevant QA checks, tracks failures and evidence, monitors framework health, and determines whether completion criteria have been met.
4. **QA Engineer** — manually verifies the real application and user-visible workflows.
5. **QA Automation Engineer** — executes automated tests and regression checks.

The MCP Server is a module inside this folder, not a separate top-level framework. QA roles report findings; the connected AI Agent owns implementation and fixes.

## Core modules

- `QA Engineer/`: manual application launch, UI/workflow verification, reproducible issue reports and post-fix rechecks.
- `QA Automation Engineer/`: automated test discovery/execution, regression coverage and machine-readable results.
- `MCP Server/`: MCP runtime implementation, dependencies, capability contracts and host connection configuration.

Keep orchestration guidance in this README and module-specific procedures in the existing module READMEs. Do not create duplicate engines, per-domain Engineer folders or unnecessary subfolders.

## Intelligent capabilities

### 1. Task understanding and planning

- Convert the user's request into a concise task objective and implementation plan.
- Inspect the existing project before deciding what to change.
- Identify affected components, relevant technical domains, dependencies and risks.
- Define acceptance criteria and applicable verification before implementation.
- Keep the plan proportional to task size; do not create ceremony for trivial changes.
- Ask the user only when a required permission, credential or product decision is genuinely missing.

### 2. Automatic task-scoped engineering roles

The framework does not require a prebuilt roster of domain Engineers. The connected AI Agent must automatically determine which engineering specialties a request needs and apply those specialties as temporary task roles.

- The user describes the desired outcome; the user does not need to provide Engineer names or choose technical roles.
- Before implementation, the AI Agent inspects the project, identifies affected components and maps the work to relevant specialties (for example UI/frontend, backend, audio, architecture, security, performance or release).
- The AI Agent adopts or assigns only the relevant role responsibilities. These roles are task-scoped labels and work modes, not persistent Engineer folders, registered agents or a fixed roster.
- Reuse roles across related subtasks. Do not create a new role for every small action or invent a specialist when the task does not need one.
- For multi-domain work, the AI Agent coordinates sequencing, dependencies and integration. It may assign a temporary lead responsibility to one role for that task; this does not establish a permanent Engineering Team Lead position or add a 36th Engineer.
- Actual parallel subagent creation is allowed only if the connected host supports it and the capability is verified. Otherwise, the host AI Agent performs the specialist responsibilities itself.
- QA Engineer and QA Automation Engineer remain the two dedicated QA modules. They test and report; they do not own production implementation or fixes.

This distinction is important: automatic specialist-role selection is a behavior of the connected AI Agent guided by this framework. The current coordination runtime records task plans and QA evidence; it does not itself use an LLM to discover, create or spawn domain Engineers.

## 2. QA orchestration

- Select manual, automated or combined QA based on the feature and risk.
- Run automated checks through the QA Automation Engineer procedures.
- Run real application/UI checks through the QA Engineer procedures when the environment permits.
- Include relevant smoke, integration, regression, accessibility and failure-state checks.
- Avoid running irrelevant suites; record why an important check could not run.

### 3. Closed-loop feedback and recovery

1. AI Agent implements the task.
2. Intelligent System selects applicable verification.
3. QA modules execute checks and return structured findings.
4. Intelligent System correlates failures with the changed feature and supplies actionable evidence to the AI Agent.
5. AI Agent investigates and fixes the issue.
6. Relevant failed tests and regression checks run again.
7. Repeat while useful and within the task scope; if blocked or still failing, report the unresolved state honestly.

QA modules detect, reproduce and report issues. They do not silently take ownership of production-code changes.

### 4. Failure detection and prioritization

- Detect build/test failures, application crashes, startup failures, broken workflows and regressions from actual outputs.
- Group duplicate symptoms where evidence supports a common cause.
- Classify findings as Critical, High, Medium or Low using impact, reproducibility and scope.
- Include the exact failing command or scenario, expected/actual result, relevant log excerpt and evidence reference.
- Distinguish a confirmed root cause from a suspected cause.

### 5. Evidence and verification

Every executed check should record, where available:

- Unique test/check ID and timestamp.
- Project revision, build and configuration.
- Feature/scenario and preconditions.
- Exact command or manual reproduction steps.
- Expected and actual result.
- Test counts, measured metrics and relevant logs/screenshots.
- Status: `PASS`, `FAIL` or `NOT VERIFIED`.

A status is evidence-based: `PASS` requires a successful actual check; `FAIL` requires a reproduced or observed failure; unavailable or unrun checks are `NOT VERIFIED`. Code inspection, configuration files and example scaffolding alone are not runtime evidence.

### 6. Framework and integration health

Check these when relevant and when the host exposes enough information:

- MCP server process and protocol handshake.
- AI Agent-to-MCP tool discovery and invocation.
- Required QA module/configuration availability.
- Test runner and required dependency availability.
- Task progress, timeouts and stuck operations.
- Evidence write/read integrity.

Report each health check as verified, failed or not verified. Do not imply that a process, connection or capability exists when the host does not expose evidence. Recovery may retry safe transient operations; do not repeatedly retry permanent permission, configuration or credential failures.

### 7. Learning and continuous improvement

- Retain concise, project-relevant failure patterns and regression-test references.
- Detect recurring failures and gaps in test coverage.
- Suggest targeted tests, diagnostics or workflow improvements based on evidence.
- Track whether a previously recurring issue returns.
- Do not silently change project code, framework policy, security settings or user-approved configuration as a learning side effect. Propose material changes for approval.

## Default task lifecycle

1. Receive the task through the connected AI Agent.
2. Inspect the project and relevant framework instructions.
3. Produce a proportionate plan and acceptance criteria.
4. AI Agent implements the requested change.
5. Intelligent System selects and coordinates applicable QA.
6. QA Automation Engineer runs relevant automated tests.
7. QA Engineer checks the actual application/UI when applicable.
8. Findings and evidence are returned to the AI Agent for fixes.
9. Re-run failed checks and relevant regression coverage.
10. Verify completion criteria, integration health and outstanding risks.
11. Record evidence and produce the Task Final Report required by root `AGENTS.md`.

## Completion gate

A task is complete only when its acceptance criteria have been assessed and all required checks have evidence-backed outcomes. A task may be reported as partially complete or blocked when a required check fails or cannot be performed. Never convert `NOT VERIFIED` into `PASS` for presentation purposes.

## Ownership and limitations

- The AI Agent executes project code changes, shell commands, builds, application launches and fixes using its own tools and permissions.
- QA Engineer and QA Automation Engineer detect, reproduce, test and report; the AI Agent owns fixes.
- Intelligent System coordinates, prioritizes, tracks and verifies evidence. It must not claim work it did not execute or evidence it did not receive.
- MCP transports requests/results only to the extent supported by the connected host and configured server. It does not independently execute arbitrary project work or spawn provider-native subagents unless a real supported integration explicitly provides that capability.
- This directory and its configuration are framework documentation/scaffolding unless a runnable implementation is present. A live MCP handshake, real host integration, test run or application launch must be verified separately before being reported as operational.

## Design rules

- Keep the existing three module folders; do not add separate Engineer Team, per-domain Engineer folders, duplicate MCP servers or competing orchestration layers.
- Apply domain-specific engineering practices through the connected AI Agent when relevant.
- Keep secrets out of the repository.
- Preserve raw failure evidence needed to diagnose issues; apply retention/cleanup only to disposable logs and temporary artifacts, never source files or project data.
- Prefer deterministic, repeatable checks and machine-readable results where supported.


## Executable implementation

The framework now includes an initial Python coordination runtime:

- `intelligent_system.py` — task creation, acceptance-criteria storage, task state, QA result/evidence records, failure feedback, retest evaluation and local health checks.
- `MCP Server/server.py` — MCP stdio server exposing task submission/retrieval, QA-result recording, feedback retrieval, evaluation and health tools.
- `requirements.txt` — scoped Python dependency for the MCP runtime.
- `QA Automation Engineer/test_intelligent_system.py` — standard-library unit tests for core task lifecycle, evidence status, feedback and health behavior.

### Runtime setup

From the `Intelligent System/` directory:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s "QA Automation Engineer" -p "test_*.py" -v
python "MCP Server/server.py"
```

The MCP server uses stdio. Configure the host AI Agent to launch that exact script using the virtual-environment Python executable. Keep host-specific configuration and credentials outside source control.

### MCP tools

- `system_health`
- `submit_task`
- `get_task`
- `list_tasks`
- `record_qa_result`
- `get_agent_feedback`
- `evaluate_task`

### Current execution boundary

This runtime coordinates and records work; it does not independently launch the user's application, click UI controls, execute arbitrary project commands, or spawn QA subagents. The host AI Agent must perform those actions with its own tools and submit the actual results through MCP. Manual UI testing remains NOT VERIFIED unless the host provides real UI interaction and evidence. The core stores task records locally under `Intelligent System/data/tasks/` by default; set `INTELLIGENT_SYSTEM_DATA` to change the data location.

A result record is an audit entry, not proof by itself. Only the host/QA executor that actually performed a check may submit its outcome. Review acceptance-criteria coverage before declaring a task complete. Live host handshake, tool discovery and end-to-end feedback have not been verified from this repository update alone.


## Tool Manager

The Tool Manager is implemented in `tool_manager.py` and exposed through the MCP server. It maintains an allowlisted catalog (currently pytest, ruff, coverage, httpx and requests), checks existing installations, prepares install plans, installs approved packages into a dedicated virtual environment, verifies imports/CLI availability, and launches supported CLI tools for QA.

MCP tools: `list_available_tools`, `check_tool`, `plan_tool_install`, `install_tool`, and `run_tool`.

Installation flow:
1. QA/host checks the catalog and calls `check_tool`.
2. If missing, call `plan_tool_install`; this creates a one-time approval token and performs no installation.
3. Obtain explicit user approval. Only then call `install_tool(name, approval_token, user_approved=true)`.
4. Verify the returned status and use `run_tool` for supported CLI tools.

Packages are installed only in `INTELLIGENT_SYSTEM_DATA/tool-manager/venv` (or the default local data directory), not into system Python. Commands run without a shell and have a bounded timeout. Unknown packages and arbitrary package URLs are rejected. The catalog limit is 150 entries; the current catalog is deliberately small. Uninstall and automatic system-wide installers are not enabled. Node.js, browser binaries, CMake, Qt and MSVC need separate platform-specific adapters and are not claimed as supported by this Python package manager.
