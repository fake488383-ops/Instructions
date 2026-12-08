# Intelligent System

Intelligent System is a self-contained AI-agent development coordinator. All framework-owned source, adapters, governance logic, backend tests, tool installations, configuration templates, runtime state and evidence remain inside this directory. The target application's source remains in its own project folders; the framework never creates adapter or QA files in the project root.

## User workflow

1. User creates/opens a project and places this `Intelligent System/` folder plus the small root `AGENTS.md` entry point in that project.
2. User configures this one MCP stdio server in the chosen AI coding agent and approves the connection. Standard MCP does not provide a universal API for editing every host's private configuration, so this one-time host connection cannot be silently automated.
3. User says `Follow AGENTS.md` once.
4. The connected agent reads this README, identifies itself, confirms live MCP tool discovery, and runs harmless project-read, temporary-write/delete and terminal probes. It checks browser/native build capabilities only when required by the detected project.
5. The agent calls `bootstrap_agent_session` once. The successful tool invocation itself supplies MCP transport evidence, and the tool automatically records `mcp_tools` evidence. The host supplies evidence only for additional capabilities it actually probed. The tool registers/refreshes `Adapters/<agent-id>/adapter.json`, runs initialization/self-audit and performs the supervisor readiness gate in one call. Do not separately call `initialize_development`, `register_agent_adapter` or `supervisor_readiness_check` during normal first-run bootstrap; those calls repeat work.
6. On `REPAIR_REQUIRED`, the host agent MUST enter the autonomous bootstrap repair loop; it is not allowed to stop with an ordinary failure report. It reads full failure evidence, assigns the relevant framework specialist role, diagnoses the root cause, makes a concrete safe repair, runs the affected test, then the complete framework suite, and calls `bootstrap_agent_session` again with refreshed evidence. If a repair fails, it must inspect the new evidence and try a materially different solution. Never weaken, skip, delete or mock away valid tests to force PASS. Do not ask the user to repeat the prompt, reconfigure a callable MCP server, or produce the final Task Final Report while actionable repair work remains. Continue until live bootstrap returns `READY_FOR_DEVELOPMENT`; stop only for a proven external approval/credential/permission/host-capability/transport/provider-quota/service blocker, with exact evidence and the specific user action needed. Track attempts and detect no-progress cycles; never repeat an unchanged attempt or claim false PASS. The host agent owns every ordinary engineering decision: it must select and revise its own strategy, code and tests without asking the user to choose continue/stop/repair/development, approve routine safe revisions, or repeat the prompt. Do not offer decision menus or declare readiness manually. Keep working until live bootstrap and Governance return verified PASS; only a proven external blocker may require one specific user action.

7. For each real development request, the agent creates a task, inspects the project and captures the baseline, then submits its final task-scoped specialist plan through `start_professional_workflow`. This single MCP entry point validates/stores the reviewed plan and starts the persistent dependency-gated runtime.
8. The host keeps calling `next_runtime_action`, performs the assigned work using its approved native tools, and reports actual outcomes with `report_runtime_action`. The runtime schedules project inspection, baseline, impact analysis, planning, relevant specialist implementation, diff/code review, actual build and launch, automated QA, regression QA, applicable manual UI QA, acceptance review and Governance in dependency order. Actionable FAIL results remain in a persistent repair/retest loop with no arbitrary retry cap: inspect evidence, diagnose, repair, rerun the failed action and affected regressions, then continue. If a repair does not work, select a materially different strategy; never replay an unchanged attempt. Governance gaps reopen the gate for repair. The host must keep polling and executing while the run is RUNNING/RETRY_PENDING and must not issue a final report until evidence-backed Governance PASS and runtime state COMPLETED. Genuine external blockers remain NOT VERIFIED/BLOCKED.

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

There is one shared MCP server and a generic adapter manager in `Adapters/adapter_manager.py`, not a separate server per agent. The host agent reports its stable ID, display name and actually probed capabilities through `bootstrap_agent_session`; the successful MCP invocation itself supplies transport evidence. `register_agent_adapter` remains available for explicit profile refreshes. The manager creates an agent-specific profile at `Adapters/<agent-id>/adapter.json`. This is a dynamic universal adapter profile: it normalizes agent identity and capability reporting while leaving host-specific configuration and permissions under the host's control.

Supported capability labels: `mcp_tools`, `project_read`, `project_write`, `terminal`, `subagents`, `browser`, `ui_automation`, `native_build`, `file_edit`. The profile records host-reported capabilities; they are not trusted as verified until capability-specific evidence exists. The bootstrap handler derives MCP connection and `mcp_tools` evidence from the successful live tool invocation, while the host must supply evidence for project access, terminal and other claimed capabilities. Unknown capabilities are rejected. Evidence is still host-reported and is not an independent proof that the host provider implements the feature. The manager validates agent IDs and prevents path traversal.

MCP tools: `bootstrap_agent_session`, `register_agent_adapter`, `get_agent_adapter`, `list_agent_adapters`. `bootstrap_agent_session` is the preferred first-run entry point: it combines evidence-backed registration and the readiness gate. The host agent performs the probes and retries repairs autonomously; no second user prompt is part of the normal workflow.

## Agent Runtime and Orchestrator

`Core/orchestrator.py` converts the reviewed specialist plan into dependency-gated actions: project inspection, planning, specialist implementation, build/run, automated QA, applicable manual QA, acceptance review and governance. Dependencies are enforced; parallel execution is never assumed.

`Core/agent_runtime.py` persists runs under the framework data directory. It exposes the next ready action, records host-observed outcomes, keeps actionable FAIL results in a persistent repair/retest loop, reopens Governance when evidence is incomplete, blocks on genuine NOT VERIFIED/external blockers, supports cancellation and finalizes only after the independent Governance evidence gate passes.

Runtime MCP tools: `start_professional_workflow` (unified reviewed-plan + runtime start), `start_agent_runtime` (lower-level alternative), `next_runtime_action`, `report_runtime_action`, `get_runtime_status`, `finalize_runtime_run`, `cancel_runtime_run`. Startup supervision: `bootstrap_agent_session` performs evidence-backed adapter registration plus the full readiness gate; `supervisor_readiness_check` remains available for direct re-checks.

**Execution boundary:** the connected coding agent remains the model/reasoning provider and executes project filesystem, terminal, browser and native build operations using its own approved host tools. This runtime is the persistent control loop and scheduler; it does not contain a separate LLM, bypass host approvals, or fabricate native subagent dispatch. If the host exposes verified subagents, the host may use them; otherwise actions run sequentially through the connected agent.

## Governance

`Governance/governance.py` is the internal governance gate. It blocks startup unless the framework audit passes and a live connected-agent profile is recorded. It evaluates task acceptance criteria and QA results; missing evidence remains NOT VERIFIED and any recorded failure blocks PASS. Governance does not pretend to grant permissions or verify host features from configuration alone.

MCP tools: `governance_startup_check`, `governance_task_check`.

## Core coordination

`Core/intelligent_system.py` manages task records, acceptance criteria, QA evidence and feedback. `Core/role_planner.py` provides transparent task-scoped role suggestions. `Core/development_readiness.py` runs the framework self-audit and backend test suite.

## Backend QA and task testing

At startup, `bootstrap_agent_session` invokes `initialize_development`, which runs all framework-owned Python tests under `QA Automation Engineer/`, including adapter and governance unit tests and the real MCP stdio handshake/tool-discovery integration test. The synchronous self-test subprocess has a 35-second budget so a slow test returns a bounded, evidence-backed failure instead of holding the host MCP call open beyond common tool-call timeouts. The test suite is discovered with unittest and exact command, exit code, stdout and stderr are retained in the readiness response.

During a development task, the connected agent selects and runs the target project's applicable tests. `auto_test_project` discovers Python tests and runs approved Python QA tools inside `Tool Manager/data/venv/`. For C++/Qt, JavaScript/TypeScript, browser and UI checks, the host agent uses its actual installed native tools and project scripts. The framework does not claim a native test ran unless the host executes it and records evidence. Failed checks are returned for repair and retest.

## Storage safety and concurrency boundaries

`Core/storage_safety.py` provides OS-managed cross-process file locks and unique-temp-file atomic JSON replacement. Adapter profile registration is serialized per agent, and runtime run files plus the Tool Manager inventory use crash-safe atomic replacement so a process interruption cannot leave a half-written JSON file.

Atomic replacement protects file integrity; it does not by itself make every read-modify-write workflow transaction-safe. Concurrent actions against the same runtime/task still require host-level single-owner execution until a dedicated run/task lease is implemented. Do not start two agents on the same task and assume automatic conflict resolution.

The storage safety regression tests are part of the framework's normal unittest discovery. Their presence is not proof they have passed on a user's machine; startup must run them and report the real exit code.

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
