# MCP Server

## Purpose

The MCP Server is the single stdio communication interface between the connected host AI Agent and Intelligent System. It exposes implemented coordination and QA handlers. The host AI Agent owns source edits, builds, application launches, UI interaction and production-code fixes.

## Implemented tools

Coordination:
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

## Task planning protocol

1. Call submit_task with the user's request and acceptance criteria.
2. Inspect the actual project and review the returned specialist_plan.
3. Call submit_specialist_plan with the host AI Agent's final task-scoped role plan.
4. Execute the work using the host's own tools.
5. Run auto_test_project for automatic Python QA setup and applicable checks.
6. Submit only actual test outcomes with record_qa_result.
7. Submit a result for every declared acceptance criterion using record_acceptance_criterion.
8. Call get_agent_feedback, fix defects and retest.
9. Call evaluate_task. PASS requires all acceptance criteria and all latest named checks to have evidence-backed PASS results.

The built-in role analyser is a keyword-based fallback. Its result is labelled rule_based_fallback and must not be represented as LLM reasoning. The connected AI Agent must inspect the project and submit its final plan. Roles are task-scoped responsibilities, not permanent agents or folders. Parallel subagent execution is not assumed.

## Automatic QA tool setup

Call `auto_test_project(project_directory)` after identifying the target project's root:

- Detect Python source and test files.
- Automatically install missing allowlisted tools: `pytest` when tests exist, and `ruff` plus `pyright` for Python source.
- Verify installation before running each tool.
- Run `pytest -q`, `ruff check .` and `pyright .` when applicable.
- Return installation details, exact commands, exit codes and output.
- Return NOT_APPLICABLE when the project has no Python source; any failed check makes the result FAIL.

Automatic installation is pre-authorized only for the fixed allowlisted QA packages. It does not install arbitrary packages, URLs, executables or system-wide software. Manual install_tool calls still require explicit approval.

All Intelligent System-owned files and runtime data stay under `Intelligent System/`. Tool packages, pip caches, temporary install files and Pyright's Node runtime/cache are stored inside the dedicated Tool Manager folder:

```text
Intelligent System/
└── Tool Manager/
    └── data/
        ├── venv/
        ├── pip-cache/
        ├── pyright-cache/
        ├── pyright-node-env/
        ├── tmp/
        └── installed_tools.json
```

These directories are created automatically when needed and ignored by Git. The target project is tested in its own directory; only the testing tools and framework runtime remain inside Intelligent System.

## Runtime setup

Install the dependency from the Intelligent System directory using its requirements.txt, then launch this server with the same virtual-environment interpreter:

    python "MCP Server/server.py"

Configure the host AI Agent to start the server over stdio. Keep local host configuration and credentials in the designated private Intelligent System configuration location; never commit secrets.

## Verification

A local MCP test verifies the SDK server's stdio initialization, tool discovery and harmless tool invocation. It does not prove a live connection to a specific editor or AI Agent. Verify the actual host handshake, discovered tools and invocation in that host before reporting live integration as PASS.

## Security and boundaries

- Validate tool inputs and keep secrets out of source control.
- Automatic package installation is restricted to the reviewed allowlist.
- MCP does not execute arbitrary project commands or modify application files.
- QA modules report findings; the connected AI Agent owns fixes.
- Do not claim provider-native subagent dispatch unless supported and verified by the host.
