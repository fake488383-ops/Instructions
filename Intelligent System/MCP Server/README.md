# MCP Server

## Purpose

The MCP Server is the single standard-MCP stdio communication interface between a compatible host AI Agent and Intelligent System. The host AI Agent acts as the MCP client; no separate provider-specific client adapter or duplicate server is required when standard MCP configuration is sufficient. The server exposes framework initialization, readiness and coordination tools. The host AI Agent owns source edits, builds, application launches, UI interaction and production-code fixes.

## Component imports

The server loads modules from dedicated sibling folders:
- `../Core/`: task coordination, role planning and readiness.
- `../Adapters/`: dynamic host-agent adapter profiles.
- `../Governance/`: startup and task-evidence checks.
- `../Tool Manager/`: approved QA tools and runtime management.

## Implemented tools

Development readiness and supervision:
- initialize_development
- run_framework_self_audit
- supervisor_readiness_check (live MCP invocation, framework startup, adapter registration and required host-capability gate)

Adapter and governance:
- register_agent_adapter
- get_agent_adapter
- list_agent_adapters (registration accepts host-reported `capability_evidence`)
- governance_startup_check
- governance_task_check

Coordination:
- system_health
- analyze_task_request
- submit_task
- submit_specialist_plan
- start_professional_workflow (stores the host-reviewed specialist plan and starts the dependency-gated runtime in one call)
- get_task
- list_tasks
- record_qa_result
- record_acceptance_criterion
- get_agent_feedback
- evaluate_task

Persistent runtime:
- start_agent_runtime
- next_runtime_action
- report_runtime_action
- get_runtime_status
- finalize_runtime_run
- cancel_runtime_run

Tool management and QA (implemented in `../Tool Manager/tool_manager.py`):
- list_available_tools
- check_tool
- plan_tool_install
- install_tool
- run_tool
- auto_test_project
- detect_project_technologies
- plan_project_tools
- tool_health_report
- resource_snapshot
- learning_summary
- recovery_guidance

## Startup and development-readiness protocol

The first-run experience is designed around one user instruction: `Follow AGENTS.md`. The host agent—not the user—owns the bootstrap sequence and must not ask for another prompt for routine checks or safe local repairs.

1. Connect the configured MCP server and read the root `AGENTS.md`.
2. Resolve the absolute project root; initialize MCP and discover the complete tool list.
3. Run harmless host-side probes: project read, create/delete a uniquely named temporary write probe, and terminal version command. Probe browser and native build capabilities only when the detected project needs them.
4. Collect the actual command outputs and MCP handshake/tool-discovery results as evidence. Never infer capability verification from a declared capability name.
5. Call `bootstrap_agent_session(project_directory, agent_id, display_name, capabilities, connection_evidence, capability_evidence)`. It registers/refreshes the host profile and invokes the unified readiness gate.
6. If `REPAIR_REQUIRED`, perform every safe and locally actionable repair, rerun affected probes, refresh evidence and call the bootstrap tool again. Continue automatically without asking the user for a second prompt.
7. Do not start development until the tool returns `READY_FOR_DEVELOPMENT` and every required check is PASS. If a real external blocker exists (permission/approval, missing host capability, disconnected transport, provider quota), report it precisely and stop rather than fabricate success.

`supervisor_readiness_check` remains available for a direct gate check. `bootstrap_agent_session` is the preferred first-run entry point because it combines evidence-backed adapter registration and readiness evaluation.

Startup verifies the framework and host's ability to access the project; it does not modify application source, run target-project QA/builds, launch EXEs or perform UI testing. Those actions belong to a real development task after readiness passes.


## Task planning protocol

1. For an actual user development task, call submit_task with the request and relevant acceptance criteria.
2. Inspect the affected project files and review the suggested specialist_plan.
3. Inspect the project, capture the baseline and finalize the dependency-aware specialist plan.
4. Call start_professional_workflow(task_id, agent_id, specialist_plan). This validates/stores the host-reviewed plan and starts the persistent professional workflow in one operation. (The separate submit_specialist_plan and start_agent_runtime tools remain available for advanced/manual control.)
5. Keep calling next_runtime_action, execute the leased action using verified host tools, and report its actual result with report_runtime_action. Do not report PASS without evidence.
6. The runtime enforces the order: inspection, baseline, impact analysis, plan, relevant specialist work, diff review, build/launch, automated QA, regression QA, applicable manual UI QA, acceptance review and Governance.
7. An actionable FAIL enters a persistent repair/retest loop with no fixed retry count. Inspect the previous failure, make a concrete correction, then rerun the action with fresh evidence; never repeat an unchanged attempt.
8. If Governance returns REPAIR_REQUIRED, the runtime reopens the governance action so the host can fix missing/failed QA or acceptance evidence and run the gate again.
9. Continue until runtime state is COMPLETED and Governance is evidence-backed PASS. NOT VERIFIED is reserved for genuine external blockers such as denied permission, mandatory approval, unavailable MCP transport or provider quota; do not falsely mark the task ready.

The built-in role analyser is a keyword-based fallback. Its result is labelled rule_based_fallback and must not be represented as LLM reasoning. The connected AI Agent must inspect the project and submit its final plan. Roles are task-scoped responsibilities, not permanent agents or folders. The runtime provides scheduling and specialist handoff contracts; it does not contain an independent LLM or directly call provider-native subagent APIs. The host agent must keep its own execution loop active while the runtime is RUNNING; MCP tools cannot force a provider model to continue after its turn, quota or session ends. Parallel/native dispatch remains host-controlled and is never inferred from a capability label alone.

## Automatic QA tool setup

Call `auto_test_project(project_directory)` after identifying the target project's root. It detects Python source/tests, installs only reviewed allowlisted QA tools when applicable, verifies installations and returns commands, exit codes and output. It returns NOT_APPLICABLE when the project has no Python source; any failed check makes the result FAIL.

All Intelligent System-owned files and runtime data stay under `Intelligent System/`. Tool packages, pip caches, temporary install files and Pyright's Node runtime/cache stay in the dedicated Tool Manager folder. The target project is tested in its own directory.

## Runtime setup

Install the dependency from the Intelligent System directory using its requirements.txt, then launch this server with the same virtual-environment interpreter:

    python "MCP Server/server.py"

Configure the host AI Agent to start the server over stdio. Keep local host configuration and credentials private; never commit secrets.

## Verification

A local MCP test verifies the SDK server's stdio initialization, tool discovery and harmless tool invocation. It does not prove a live connection to a specific editor or AI Agent. Verify the actual host handshake, discovered tools and invocation in that host before reporting live integration as PASS.

## Security and boundaries

- Validate tool inputs and keep secrets out of source control.
- Automatic package installation is restricted to the reviewed allowlist.
- MCP does not execute arbitrary project commands or modify application files.
- QA modules report findings; the connected AI Agent owns fixes.
- Do not claim provider-native subagent dispatch unless supported and verified by the host.

## CLI host connection (one-time per host)

Configure this one MCP stdio server in the selected CLI agent's own MCP settings. The host-specific file/command differs by CLI; the server command on Windows follows this pattern:

```json
{
  "mcpServers": {
    "intelligent-system": {
      "command": "C:/ABSOLUTE/PATH/Intelligent System/.venv/Scripts/python.exe",
      "args": ["C:/ABSOLUTE/PATH/Intelligent System/MCP Server/server.py"],
      "env": {
        "INTELLIGENT_SYSTEM_DATA": "C:/ABSOLUTE/PATH/Intelligent System/Core/data"
      }
    }
  }
}
```

Replace paths with real absolute paths. Restart/reload the host and approve the server if requested. Standard MCP does not grant terminal/file permissions, install provider skills or standardize every CLI's configuration format.
