# Agent Adapters

This folder contains per-host MCP client configuration examples for the one shared Agentix MCP Server. It does not contain a second server or a provider-execution bridge.

## Single connection model
- MCP Server: the only framework service at `../MCP Server/server.py`.
- MCP Client: each compatible AI Agent's native MCP facility.
- Configuration templates: host-specific JSON/CLI formats under `config_templates/`.
- Native subagents: if the host exposes documented subagent/session tools, the active Agent may use those host tools directly. No separate framework adapter or Connection Bridge is installed.

## Setup
1. Install the server dependency using `../MCP Server/README.md`.
2. Replace the `C:/YOUR/PROJECT/...` placeholders with the real absolute paths for the local project and its `Intelligent System/` folder. Templates are examples only.
3. Copy only the relevant template into the target Agent's documented configuration location, or enter the same values in its MCP settings UI.
4. Restart/reload that Agent's MCP client.
5. Call `framework_status` and `list_engineers`. Expect exactly 14 valid Engineers.
6. Use `assess_task`, `start_task`, handoff and verification tools during development.
7. Call `framework_capabilities` to inspect available modules and templates.
8. Call `plan_development`, review the proposed Engineer scope, then obtain `get_execution_contract` and `get_quality_plan` before execution.
9. Treat native subagent dispatch as a separate host capability. Verify it through the host's own documented tools before claiming independent Engineer sessions.

## Templates
- `vscode.mcp.json`: VS Code native MCP support (including GitHub Copilot where available).
- `opencode.jsonc`: OpenCode.
- `cline.mcp.json`: Cline.
- `kilo.json`: Kilo Code.
- `roo.mcp.json`: Roo Code.
- `antigravity.mcp.json`: Antigravity.
- `claude-code.ps1`: Claude Code CLI command.

The exact config location and schema can vary by Agent version. The `C:/YOUR/PROJECT/` prefix is intentionally a placeholder. Do not silently overwrite existing user configuration; merge the server entry into it.

## Cloud Code naming
"Cloud Code" may refer to Google's Cloud Code extension, while "Claude Code" is a separate coding agent. The Claude Code command template is included. Do not treat Google Cloud Code as Claude Code or claim its MCP client support without identifying the exact extension and version.

## Product assistant is separate
The host project's root-level `agents.py` is the product's interactive assistant runtime. These MCP client templates connect coding agents to the development framework; they do not connect the product UI button to the chatbot. Keep these two systems separate.
