# Intelligent System

Intelligent System is a self-contained AI-agent development coordinator. All framework-owned source, adapters, governance logic, backend tests, tool installations, configuration templates, runtime state and evidence remain inside this directory. The target application's source remains in its own project folders; the framework never creates adapter or QA files in the project root.

## User workflow

1. User creates/opens a project and places this `Intelligent System/` folder plus the small root `AGENTS.md` entry point in that project.
2. User configures this one MCP stdio server in the chosen AI coding agent and approves the connection. Standard MCP does not provide a universal API for editing every host's private configuration, so this one-time host connection cannot be silently automated.
3. User says `Follow AGENTS.md`.
4. The connected agent reads this README, inspects its own identity and available tools, invokes `register_agent_adapter`, and the framework automatically creates/updates `Adapters/<agent-id>/adapter.json` inside this directory.
5. The agent invokes `initialize_development`; the framework automatically runs its backend self-test suite and health checks. The agent verifies project access and host permissions with harmless probes.
6. For each real development request, the agent creates a task, inspects the project and captures the baseline, then submits its final task-scoped specialist plan through `start_professional_workflow`. This single MCP entry point validates/stores the reviewed plan and starts the persistent dependency-gated runtime.
7. The host repeatedly calls `next_runtime_action`, performs the assigned work using its approved native tools, and reports actual outcomes with `report_runtime_action`. The runtime schedules project inspection, baseline, impact analysis, planning, relevant specialist implementation, diff/code review, actual build and launch, automated QA, regression QA, applicable manual UI QA, acceptance review and Governance in dependency order. Failed checks receive bounded repair/retest attempts; pre-existing failures are distinguished from new regressions. Required unavailable checks remain NOT VERIFIED and block completion.

No separate permanent roster of 35 Engineers is used. The connected AI agent performs the requested development. Intelligent System coordinates the workflow, manages backend QA and records evidence. No root-level Engineer Team or Governance Engine folders are required.

## Internal folder ownership

- `Adapters/`: universal adapter manager, adapter documentation and dynamically generated per-agent profiles.
- `Governance/`: startup and task-evidence governance rules.
- `Core/`: task coordination, specialist planning, dependency-aware orchestration, persistent agent runtime and development-readiness bootstrap.
- `MCP Server/`: the single MCP stdio server and connection documentation.
- `QA Automation Engineer/` and `QA Engineer/`: automated and manual QA responsibilities.
- `Tool Manager/`: approved tools, isolated installations and tool runtime state.

Do not place implementation modules directly in the `Intelligent System/` root. Keep that root for the top-level README, requirements and ignore rules only.

## Universal adapter architecture

There is one shared MCP server and a generic adapter manager in `Adapters/adapter_manager.py`, not a separate server per agent. The host agent reports its stable ID, display name, supported capabilities and connection evidence through `register_agent_adapter`. The manager creates an agent-specific profile at `Adapters/<agent-id>/adapter.json`. This is a dynamic universal adapter profile: it normalizes agent identity and capability reporting while leaving host-specific configuration and permissions under the host's control.

Supported capability labels: `mcp_tools`, `project_read`, `project_write`, `terminal`, `subagents`, `browser`, `ui_automation`, `native_build`, `file_edit`. The profile records host-reported capabilities; they are not trusted as verified until the host supplies non-empty capability-specific evidence through `capability_evidence`. Generic MCP connection evidence is also required before a profile is considered CONNECTED. Unknown capabilities are rejected. Evidence is still host-reported and is not an independent proof that the host provider implements the feature. The manager validates agent IDs and prevents path traversal.

MCP tools: `register_agent_adapter`, `get_agent_adapter`, `list_agent_adapters`. The agent must call registration after it has identified itself. This is automatic through the `Follow AGENTS.md` workflow, not a manual user task.

## Agent Runtime and Orchestrator

`Core/orchestrator.py` converts the reviewed specialist plan into dependency-gated actions: project inspection, planning, specialist implementation, build/run, automated QA, applicable manual QA, acceptance review and governance. Dependencies are enforced; parallel execution is never assumed.

`Core/agent_runtime.py` persists runs under the framework data directory. It exposes the next ready action, records host-observed outcomes, retries failures up to a bounded limit, blocks on NOT VERIFIED/permission failures, supports cancellation and finalizes only after the independent Governance evidence gate passes.

Runtime MCP tools: `start_professional_workflow` (unified reviewed-plan + runtime start), `start_agent_runtime` (lower-level alternative), `next_runtime_action`, `report_runtime_action`, `get_runtime_status`, `finalize_runtime_run`, `cancel_runtime_run`.

**Execution boundary:** the connected coding agent remains the model/reasoning provider and executes project filesystem, terminal, browser and native build operations using its own approved host tools. This runtime is the persistent control loop and scheduler; it does not contain a separate LLM, bypass host approvals, or fabricate native subagent dispatch. If the host exposes verified subagents, the host may use them; otherwise actions run sequentially through the connected agent.

## Governance

`Governance/governance.py` is the internal governance gate. It blocks startup unless the framework audit passes and a live connected-agent profile is recorded. It evaluates task acceptance criteria and QA results; missing evidence remains NOT VERIFIED and any recorded failure blocks PASS. Governance does not pretend to grant permissions or verify host features from configuration alone.

MCP tools: `governance_startup_check`, `governance_task_check`.

## Core coordination

`Core/intelligent_system.py` manages task records, acceptance criteria, QA evidence and feedback. `Core/role_planner.py` provides transparent task-scoped role suggestions. `Core/development_readiness.py` runs the framework self-audit and backend test suite.

## Backend QA and task testing

At startup, `initialize_development` runs all framework-owned Python tests under `QA Automation Engineer/`, including adapter and governance unit tests and the real MCP stdio handshake/tool-discovery integration test. The test suite is discovered with unittest and exact command, exit code, stdout and stderr are retained in the readiness response.

During a development task, the connected agent selects and runs the target project's applicable tests. `auto_test_project` discovers Python tests and runs approved Python QA tools inside `Tool Manager/data/venv/`. For C++/Qt, JavaScript/TypeScript, browser and UI checks, the host agent uses its actual installed native tools and project scripts. The framework does not claim a native test ran unless the host executes it and records evidence. Failed checks are returned for repair and retest.

## Safe boundaries

- The user manually connects/approves the MCP server once per host. Provider-specific MCP config formats, authentication, permission grants and approval dialogs are not standardized by MCP.
- The framework can generate its adapter profile after connection; it cannot silently edit every host's private config or bypass permissions.
- The connected agent performs application source edits, builds, launches and UI interaction using its own verified tools.
- Automatic Python QA installs are restricted to the reviewed allowlist and isolated under this directory. No arbitrary package, URL, executable, system-wide install or permission bypass.
- No secrets are committed. Host-specific credentials stay in private local configuration.
- Do not create Engineer Team, Governance Engine, adapter, Python QA or runtime files in the target project root. Framework-owned files stay here.

## Local setup

From this directory:

    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python -m unittest discover -s "QA Automation Engineer" -p "test_*.py" -v

Configure the host MCP stdio process to run `MCP Server/server.py` with this environment's Python executable. The framework's one MCP server is shared by all supported agents; each host needs its own one-time connection entry.
