# MCP Server

## Purpose

The MCP Server is the single communication interface between a supported host AI Agent and Intelligent System. Keep its implementation, dependencies and connection examples inside this directory.

## Capability contract

When implemented, expose only capabilities that have working handlers and validated inputs. The initial useful capability groups are:

- **System status:** report server readiness, configured modules and capability availability.
- **Task coordination:** accept a task summary and return the documented workflow/acceptance checklist; do not assume authority to edit project files.
- **QA dispatch:** make the manual QA and automated QA procedures discoverable to the host Agent and accept their structured findings when supported.
- **Evidence recording:** validate and store task/test outcomes with status, timestamp, revision and evidence references.
- **Health diagnostics:** report MCP process/handshake state and module/tool availability that the server can actually observe.
- **Feedback retrieval:** return recorded QA findings and outstanding verification items to the host Agent.

Do not advertise a tool until its handler, input validation, output schema and error behavior exist and have been tested. Capability names and schemas must be documented alongside the implementation.

## Ownership and safety boundaries

- The connected AI Agent owns source edits, arbitrary shell commands, builds, application launches and code fixes using its own host tools and permissions.
- MCP provides communication and framework capabilities only; it does not independently perform arbitrary project execution.
- QA procedures detect, reproduce and report problems. They do not silently modify production code.
- Do not claim provider-native subagent dispatch unless a real supported host integration has been implemented and verified.
- Keep credentials and tokens out of source control. Use the host's secure environment/secret settings.
- Validate inputs, constrain file access to the intended project/framework locations, and return clear errors without exposing secrets.

## Runtime verification requirements

A working MCP integration requires evidence of all applicable steps:

1. The server starts with the documented interpreter and configuration.
2. The host completes a real MCP initialization/handshake.
3. The host discovers the expected tools/resources.
4. A harmless status or diagnostic capability can be invoked successfully.
5. Invalid input returns a controlled, documented error.
6. The server can be stopped/restarted without corrupting recorded evidence.

A JSON example, dependency list, README or import check alone is not proof of a working server or host connection.

## Current implementation status

The repository now includes an initial runnable MCP stdio server in `server.py` and a Python coordination core. This confirms implementation files exist, but does not prove the target host has completed a live MCP handshake or discovered/invoked the tools. Complete the runtime verification checklist below in the actual host before marking the connection operational.

## Configuration

- `mcp-server.example.json` is a template, not a ready-to-run host configuration.
- Replace placeholders with the actual local Python executable and absolute server script path.
- Configure the host AI Agent to start this one server; do not create a duplicate MCP connection.


## Implemented runtime

The initial runnable server is `server.py`, using the official Python MCP SDK dependency declared in `../requirements.txt`. It runs over stdio and exposes:

- `system_health`
- `submit_task`
- `get_task`
- `list_tasks`
- `record_qa_result`
- `get_agent_feedback`
- `evaluate_task`

Launch it from the Intelligent System directory with the configured virtual-environment interpreter:

```powershell
python "MCP Server/server.py"
```

The host Agent must configure this process as an MCP stdio server and perform the real initialization handshake and tool discovery. The server does not execute arbitrary project commands or perform UI automation. It coordinates tasks and records outcomes supplied by the host after actual execution. Do not treat a successful Python import or process start as proof of host connectivity.


## Tool Manager MCP tools

The server also exposes `list_available_tools`, `check_tool`, `plan_tool_install`, `install_tool` and `run_tool`. Installation plans do not install anything. The host must obtain explicit user approval before invoking `install_tool` with the returned one-time approval token and `user_approved=true`. Installed Python packages live in the Tool Manager's dedicated virtual environment. CLI execution uses a fixed catalog, argument arrays (no shell), an existing working directory and a maximum 300-second timeout. The initial catalog supports pytest, ruff and coverage CLI execution, plus httpx and requests as Python libraries. It does not yet install Node.js, browser binaries, Qt, CMake or MSVC.
