# Intelligent System

Intelligent System coordinates task-scoped engineering responsibilities, QA, evidence, recovery and completion between the connected AI Agent and the project.

## Architecture and ownership

1. **Connected AI Agent:** understands the user's request, inspects the project, makes the final specialist-role decision, edits code, runs commands, builds, launches and fixes the application using its own tools.
2. **MCP Server:** exposes the implemented coordination tools.
3. **Intelligent System core:** creates tasks, suggests relevant roles, validates host-generated role plans, stores acceptance/test evidence and tracks feedback.
4. **QA Engineer:** manually verifies the actual application and user-facing workflows.
5. **QA Automation Engineer:** runs automated tests and regression checks.

The user only describes the desired outcome. No permanent domain Engineer roster, separate Engineer Team or per-domain Engineer folders are required. Specialist roles are temporary responsibilities for a particular task. QA roles remain separate and do not own production-code fixes.

## Automatic task-scoped specialist roles

The runtime now has an executable fallback analyser and a host-plan submission path.

1. The host calls analyze_task_request or submit_task.
2. The core returns a specialist_plan with role IDs, titles, rationale, responsibilities, execution order, optional task-scoped lead and limitations.
3. The fallback method is explicitly labelled rule_based_fallback. It is keyword matching, not semantic LLM reasoning.
4. The host AI Agent must inspect the real project and call submit_specialist_plan with its final, justified role plan.
5. The validator checks role fields, unique IDs, dependency references, execution order and task-scoped lead.
6. If no role matches, the fallback returns NEEDS_HOST_ANALYSIS; the host must inspect the project rather than inventing a specialist.
7. Parallel subagents are never assumed. Use them only when the host actually supports and verifies that capability.

Capability signals are internal categories, not permanent Engineer identities: UI/frontend, backend/systems, audio/voice, data/storage, security, performance, build/release, architecture and automated testing. A host may submit other justified task-specific specialties.

## Task and verification lifecycle

1. Inspect the project and root AGENTS.md.
2. Analyse the request and create a task record.
3. Inspect affected files and submit the final specialist plan.
4. Implement through the connected AI Agent.
5. Run applicable automated and manual QA.
6. Record actual checks with record_qa_result.
7. Record every declared acceptance criterion with record_acceptance_criterion.
8. Retrieve failures using get_agent_feedback, fix them and rerun affected checks.
9. Call evaluate_task and review all criteria, checks and blockers.
10. Generate the Task Final Report required by root AGENTS.md.

### Completion gate

A task is PASS only when:
- At least one named check has a latest PASS result.
- Every declared acceptance criterion has an explicit PASS result and evidence record.
- No latest named check or acceptance criterion is FAIL or NOT VERIFIED.

A failing check/criterion makes the task FAIL. Missing or unrun evidence keeps it NOT VERIFIED. A recorded PASS is an audit record from the host executor, not independent proof that the runtime action happened; the host must submit it only after performing the check.

## QA and feedback

- QA Engineer manually launches and tests the real application/UI when host interaction is available.
- QA Automation Engineer runs applicable unit, integration and regression tests.
- QA roles report; the connected AI Agent fixes production code.
- Preserve command/scenario, environment/build, expected/actual result and evidence references where available.
- Never invent timings, screenshots, logs, test counts, application launches or MCP connectivity.
- If an executable, UI interaction, credentials or environment is unavailable, record NOT VERIFIED.

## MCP tools

- system_health
- analyze_task_request
- submit_task
- submit_specialist_plan
- get_task
- list_tasks
- record_qa_result
- record_acceptance_criterion
- get_agent_feedback
- evaluate_task
- list_available_tools
- check_tool
- plan_tool_install
- install_tool
- run_tool

MCP transports coordination data. It does not independently edit project files, execute arbitrary project commands, build or launch the application, perform UI automation or spawn provider-native subagents.

## Runtime setup

From the Intelligent System directory:

    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python -m unittest discover -s "QA Automation Engineer" -p "test_*.py" -v
    python "MCP Server/server.py"

The root requirements file is the single dependency source. The MCP Server requirements file includes it using a relative requirements reference. Configure the host to launch the server with the virtual-environment Python executable. Keep host-specific configuration and credentials outside source control.

A local stdio test proves only that the local MCP client can initialize, discover tools and invoke a test tool. It does not prove connection to the user's actual editor or AI Agent. The real host must complete its own handshake and tool invocation before live integration is marked PASS.

## Tool Manager

The allowlisted catalog currently contains pytest, ruff, coverage, httpx and requests. It checks availability, prepares install plans, requires explicit user approval, installs Python packages in its dedicated virtual environment and runs supported CLI tools without a shell and with a bounded timeout.

- Check the catalog before installing.
- plan_tool_install does not install anything.
- Obtain explicit approval before install_tool.
- Never install arbitrary package names, URLs or executables.
- The catalog ceiling is 150 entries. Do not automatically uninstall or upgrade tools.
- Node.js, browsers, Qt, CMake and MSVC are not supported by this Python package catalog.

## Design boundaries

Keep the existing module folders. Do not create permanent domain Engineer folders, a separate Engineer Team, duplicate MCP servers or competing orchestration layers. Keep source files and project data; only disposable logs and temporary artifacts may be subject to retention cleanup.
