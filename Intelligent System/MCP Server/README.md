# MCP Server

## Purpose

The MCP Server is the single standard-MCP stdio communication interface between a compatible host AI Agent and Intelligent System. The host AI Agent acts as the MCP client; no separate provider-specific client adapter or duplicate server is required when standard MCP configuration is sufficient. The server exposes framework initialization, readiness and coordination tools. The host AI Agent owns source edits, builds, application launches, UI interaction and production-code fixes.

## Implemented tools

Development readiness:
- initialize_development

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

## Startup and development-readiness protocol

1. The host AI Agent connects to this server using standard MCP stdio configuration.
2. On the user's `Follow AGENTS.md` instruction, invoke `initialize_development` with the absolute project root.
3. This tool invocation proves an MCP client reached the server; the tool checks the project root, readable root `AGENTS.md`, required framework files, Python version and MCP SDK.
4. If initialization is BLOCKED, report the exact failed prerequisite. Do not claim readiness from a config file alone.
5. After initialization passes, the host AI Agent inspects the project using its own tools and confirms the project is understood before development begins.
6. Startup does not run project tests, builds, EXE launches, UI automation, package installs or source fixes.

## Task planning protocol

1. For an actual user development task, call submit_task with the request and relevant acceptance criteria.
2. Inspect the affected project files and review the suggested specialist_plan.
3. Call submit_specialist_plan with the host AI Agent's final task-scoped role plan.
4. Execute development using the host's own verified tools and permissions.
5. Run only checks relevant to that development task; optional QA tools are not part of startup/readiness.
6. Submit only real, evidence-backed outcomes when using the optional result-recording tools.
7. Fix issues and repeat affected checks when required by the task. The host AI Agent owns all production-code fixes.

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


## CLI host connection (one-time per host)

This is one MCP server using standard MCP stdio. Configure it once in the selected CLI agent's own MCP settings; do not start a second server for another provider. The host-specific file/command differs by CLI, but the server command on Windows follows this pattern:

```json
{
  "mcpServers": {
    "intelligent-system": {
      "command": "C:/ABSOLUTE/PATH/Intelligent System/.venv/Scripts/python.exe",
      "args": [
        "C:/ABSOLUTE/PATH/Intelligent System/MCP Server/server.py"
      ],
      "env": {
        "INTELLIGENT_SYSTEM_DATA": "C:/ABSOLUTE/PATH/Intelligent System/data"
      }
    }
  }
}
```

Replace both paths with the real absolute paths on the user's PC. Use forward slashes in JSON paths or escape Windows backslashes. First create the venv and install `requirements.txt` as described below. Restart/reload the CLI host after saving its MCP configuration and approve the server if the host asks.

After connecting, the host must discover `initialize_development` and `run_framework_self_audit`, invoke `initialize_development` with the absolute target project root, and include the returned evidence in its startup report. A saved config, visible server name or local unit test alone is not a live-host PASS. Never paste secrets into this file or commit machine-specific configuration.

Standard MCP does not grant terminal/file permissions, install provider skills, or standardize each CLI's config format. The connected CLI must safely verify its own read/write/terminal capabilities. These host checks cannot be performed or permission prompts bypassed by this server.
