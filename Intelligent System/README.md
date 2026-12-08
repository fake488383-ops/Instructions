# Intelligent System

Intelligent System is the project's development-readiness and orchestration framework. It provides one standard-MCP server, startup readiness checks, task-scoped specialist planning and governance guidance. The connected AI Agent performs actual project development with its own tools.

## Single location rule

Every Intelligent System component and every file it owns must remain under this directory. This includes source code, adapters, MCP configuration, tool catalog, isolated tool installations, runtime state, logs, test results and temporary QA artifacts. Never create or redirect framework-owned data outside `Intelligent System/`. The Tool Manager has its own dedicated `Tool Manager/` folder. Its source, documentation and all managed runtime data stay there. Python testing tools are installed in `Intelligent System/Tool Manager/data/venv/`; inventory and history stay in `Intelligent System/Tool Manager/data/installed_tools.json`. These runtime folders are generated automatically when first needed and are ignored by Git.

The target application/project may be tested from its own project directory, but the test tools and Intelligent System runtime data remain inside this directory.

## Entry-point analysis and operational verification

The root `AGENTS.md` is the single entry point and task roadmap. This README owns the Intelligent System's internal operating instructions. When the user says `Follow AGENTS.md`, invoke `initialize_development` with the absolute project root. This automatically runs the framework-only self-audit: required-file checks, Python/MCP runtime, safe write probe, core health, Tool Manager health/catalog and the framework-owned MCP integration test. The separate `run_framework_self_audit` tool is available for an explicit repeat audit. The host agent must additionally verify its own permissions, host identity, MCP tool discovery and project-required native tools/skills. Do not report host capabilities as PASS without host-side evidence. Do not perform target-project QA or builds during initialization. Whenever the root roadmap directs an agent here, perform this analysis before changing the framework:

1. Inspect the complete `Intelligent System/` tree and identify each module's purpose and ownership.
2. Read the core implementation, Tool Manager, MCP Server, QA Engineer and QA Automation Engineer documentation and source.
3. Check dependency declarations, local runtime/virtual-environment state, MCP configuration, tool inventory, test files and CI evidence where accessible.
4. Verify the framework through the `initialize_development` MCP tool and inspect available runtime evidence. Do not run project tests or builds as part of readiness initialization.
5. Compare observed behavior with documented capabilities. Mark each capability PASS, FAIL, NOT VERIFIED or NOT APPLICABLE; configuration and documentation alone are not runtime proof.
6. Identify missing, incomplete, duplicated, unsafe or broken components and produce a task-scoped repair plan.
7. Implement framework changes only inside this `Intelligent System/` directory, update its documentation/tests, and rerun affected checks.
8. Keep host-dependent actions (actual editor/AI Agent MCP connection, project builds, executable launches and UI interaction) NOT VERIFIED until tested in the real host environment.

### Runtime setup and verification

Install the framework dependencies from this directory, create its local virtual environment, and configure the host AI Agent to launch `MCP Server/server.py` with that environment's Python executable over standard MCP stdio. On `Follow AGENTS.md`, the host must invoke `initialize_development` with the absolute project root. A successful invocation proves that an MCP client reached the server. The tool then runs the full framework self-audit and checks the target root and readable root `AGENTS.md`. A local configuration file alone is not proof of a live connection. Host permissions, CLI identity, discovered tools, skills and native toolchains must be verified by the connected host agent and reported separately. Do not run project tests, builds, EXE launches, UI automation or code fixes during startup/readiness.

The connected AI Agent remains responsible for application source edits, native builds, app launches, UI interaction and production-code fixes. The Intelligent System coordinates, records evidence, manages its own tools and guides QA; it must not claim to perform host actions it cannot actually execute.

## Architecture and ownership

1. **Connected AI Agent:** understands the user's request, inspects the project, makes the final specialist-role decision, edits code, runs builds, launches the application and fixes code using its own tools.
2. **MCP Server:** exposes coordination and automatic QA tools.
3. **Intelligent System core:** creates tasks, suggests relevant roles, validates host-generated role plans, stores acceptance/test evidence and tracks feedback.
4. **QA Engineer:** manually verifies the actual application and user-facing workflows.
5. **QA Automation Engineer:** selects, installs and runs relevant automated testing tools through the dedicated `Tool Manager/` module.

No permanent domain Engineer roster, separate Engineer Team or per-domain Engineer folders are required. Specialist roles are temporary responsibilities for a particular task. QA roles remain separate and do not own production-code fixes.

## Automatic task-scoped specialist roles

1. The host calls `analyze_task_request` or `submit_task`.
2. The core returns a specialist plan using a transparent keyword fallback.
3. The host AI Agent inspects the real project and submits its final plan with `submit_specialist_plan`.
4. The validator checks role fields, unique IDs, dependency references, execution order and task-scoped lead.
5. If no role matches, the host must inspect the project rather than inventing a specialist.
6. Parallel subagents are used only when the host actually supports and verifies them.

## Task and verification lifecycle

1. Inspect the project and root `AGENTS.md`.
2. Analyse the user's development request and create a task record.
3. Inspect affected files and submit the final task-scoped specialist plan.
4. Implement through the connected AI Agent using its own verified tools.
5. Run only the checks relevant to the actual development task; this is not part of framework startup.
6. Record results only when checks were actually performed; never fabricate evidence.
7. Retrieve relevant feedback, fix defects and rerun affected checks when required by the task.
8. Generate the Task Final Report required by root `AGENTS.md` when the task is complete.

### Completion gate

A task is PASS only when at least one named check has a latest PASS result and every declared acceptance criterion has explicit PASS evidence. Any FAIL makes the task FAIL; missing or unrun evidence keeps it NOT VERIFIED. A record is an audit entry, not independent proof; the host must submit it only after performing the check.

## QA and feedback

- QA Engineer manually launches and tests the real application/UI when host interaction is available.
- QA Automation Engineer discovers applicable tests and calls `auto_test_project` to install missing allowlisted Python QA tools and execute relevant checks automatically.
- QA roles report; the connected AI Agent fixes production code.
- Preserve exact command, tool/version, project revision, environment, exit code, test counts and output where available.
- Never invent timings, screenshots, logs, test counts, application launches or MCP connectivity.
- If an executable, UI interaction, credentials or environment is unavailable, record NOT VERIFIED.

## MCP tools

Development readiness and automatic framework audit: `initialize_development`, `run_framework_self_audit`. Coordination: `system_health`, `analyze_task_request`, `submit_task`, `submit_specialist_plan`, `get_task`, `list_tasks`, `record_qa_result`, `record_acceptance_criterion`, `get_agent_feedback`, `evaluate_task`.

Tool management and QA: `list_available_tools`, `check_tool`, `plan_tool_install`, `install_tool`, `run_tool`, `auto_test_project`, `detect_project_technologies`, `plan_project_tools`, `tool_health_report`, `resource_snapshot`, `learning_summary`, `recovery_guidance`.

MCP transports coordination data. It does not independently edit project files, build/launch the application, perform UI automation or spawn provider-native subagents.

## Runtime setup

All framework runtime files and virtual environments must be created under this directory. From this directory:

    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python -m unittest discover -s "QA Automation Engineer" -p "test_*.py" -v
    python "MCP Server/server.py"

The root requirements file is the single dependency source. Configure the host MCP stdio process to use this local virtual-environment Python executable. Keep host-specific configuration and credentials inside the framework's designated private/local configuration handling; never commit secrets.

A local stdio test proves only that the local MCP client can initialize and invoke tools. It does not prove connection to the user's actual editor or AI Agent.

## Tool Manager and automatic testing

The implementation lives in `Tool Manager/tool_manager.py`; its responsibilities and managed-data layout are documented in `Tool Manager/README.md`.

The approved Python QA catalog includes `pytest`, `ruff`, `pyright` and `coverage`, plus supported utility libraries. The catalog is bounded to 250 entries; never accept arbitrary package names, URLs or executables.

When `auto_test_project(project_directory)` is called:

1. Discover Python source and test files in the target project.
2. If no Python source exists, return NOT_APPLICABLE without installing Python tools.
3. If Python tests exist, ensure `pytest` is installed; ensure `ruff` and `pyright` for Python source.
4. Automatically create the isolated environment and install any missing allowlisted packages without asking for a second confirmation.
5. Verify each installed package and executable before use.
6. Run `pytest -q` when tests exist, `ruff check .` and `pyright .` for Python projects.
7. Return exact commands, exit codes and output. Any failing check makes the overall result FAIL; never report a skipped or unavailable check as PASS.

This automatic installation behavior is authorized for the fixed, reviewed allowlist only. Manual `install_tool` still requires an explicit approval token. Installations are local to `Intelligent System/Tool Manager/data/venv/`; pip caches and temporary installer files stay in `Intelligent System/Tool Manager/data/`. Pyright's downloaded Node runtime and cache are also redirected into this same Tool Manager directory. They do not modify system Python or install system-wide software. Browsers, Qt, CMake and MSVC are outside this Python tool catalog.

Only logs and temporary artifacts may be retention-cleaned. Do not automatically delete installed tools, source files, configuration or evidence history.


## Centralized Tool Manager: reuse, limits and cleanup

- The approved catalog remains capped at 250 entries; managed installed-tool inventory also has a hard limit of 250 distinct catalog tools.
- Before installing, the manager checks the isolated environment and reuses a verified existing installation. Existing installations missing from the inventory are registered instead of reinstalled.
- Each managed tool tracks installation time, last use, usage count, version and optional pin status. Run activity updates last-use metadata.
- Before an install would exceed the installed-tool limit, the manager automatically attempts safe cleanup of stale managed tools (30-day default), protecting every tool required by the current QA run.
- Cleanup considers only tools in the approved managed catalog. It never removes pinned or protected tools. The public cleanup operation is preview-only by default; actual removal requires apply=true.
- Cleanup removes the managed top-level package through the isolated venv's pip and updates the inventory only after successful uninstall. It does not aggressively prune shared dependencies, unknown packages, project files or evidence.
- Audit history is bounded to the latest 500 entries. Temporary caches are separate from installed tools and may be cleared independently.
- If no safe stale tool is available at capacity, installation stops with an explicit error instead of deleting an active dependency.


## Intelligent Tool Manager capabilities

- **Technology Discovery:** bounded project scan identifies Python, C/C++, JavaScript, TypeScript, web assets, CMake and Qt 6 markers. Detection is evidence-based and does not install tools.
- **Task-aware Selection:** Python QA tools are selected from the reviewed allowlist. Native C++/Qt and frontend tools are reported as host-managed recommendations so the connected agent can use the project's existing compiler, CMake/Ninja, Qt, Node package manager and configured test scripts.
- **Install and Reuse:** verified allowlisted tools are reused; missing tools are installed only in the isolated framework venv. The 250-entry catalog and 250-installed-tool caps remain separate.
- **Health Monitoring:** tool_health_report checks venv presence, registry consistency, inventory capacity and bounded audit history. check_tool verifies individual packages.
- **Security Boundaries:** no arbitrary package names, URLs or executables; no system-wide installation; commands use shell=False and bounded timeouts. Native toolchains are not silently installed. A security audit is NOT VERIFIED unless an actual approved scanner is configured and run.
- **Dependency Safety:** capacity cleanup considers only stale, unpinned, managed allowlist entries and protects current-task tools. It does not aggressively remove shared dependencies or unknown packages.
- **Resource Monitoring:** resource_snapshot reports CPU/RAM/disk only when an already-installed psutil is available; unsupported metrics remain unavailable rather than guessed.
- **Learning:** learning_summary summarizes recorded PASS/FAIL history to suggest regression priorities. It does not silently change code, configuration or policy.
- **Recovery:** recovery_guidance turns observed failures into next steps for the connected AI Agent. The host agent owns code fixes and reruns; guidance is not a claim of automatic repair.
- **Evidence:** auto_test_project includes the detected technology profile, selected tool plan, actual command outputs and recovery guidance. Missing native toolchains or live UI access remain NOT VERIFIED.

### Additional MCP tools

detect_project_technologies, plan_project_tools, tool_health_report, resource_snapshot, learning_summary, and recovery_guidance.

### Important scope note

The manager is intelligent about discovery and planning, but it is not a universal installer or autonomous production-code fixer. Native C++/Qt build, Windows MSVC, browser/UI automation, JavaScript package scripts and security scanners require supported host tools and explicit project configuration. Tool selection recommendations alone are not proof that a tool is installed or a check has passed.
