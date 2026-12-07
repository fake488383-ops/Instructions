# Agent Adapters

This folder contains per-host MCP client configuration examples for one shared Agentix MCP Server. The server implementation is not duplicated per provider.

## Connection model
- MCP Server: one local service at `../MCP Server/server.py`.
- MCP Client: each AI Agent's native MCP facility.
- Configuration adapter: the host-specific JSON/CLI format in `config_templates/`.
- Provider execution adapter: a separate integration for native subagent/session dispatch, polling and output retrieval. MCP support alone does not provide this.

## Setup
1. Install the server dependency using `../MCP Server/README.md`.
2. Replace the `C:/YOUR/PROJECT/...` placeholders with the real absolute paths for the local project and its `Autonomous Development/` folder. These templates are examples only; they are not pre-connected configurations.
3. Copy only the relevant template into the target Agent's documented configuration location, or enter the same values in its MCP settings UI.
4. Restart/reload that Agent's MCP client.
5. Call `framework_status` and `list_engineers`. Expect exactly 14 valid Engineers.
6. Use `assess_task`, `start_task`, handoff and verification tools during development.
7. Verify provider-native dispatch separately before claiming that independent Engineer sessions work.

## Templates
- `vscode.mcp.json`: VS Code native MCP support (including GitHub Copilot where available).
- `opencode.jsonc`: OpenCode.
- `cline.mcp.json`: Cline.
- `kilo.json`: Kilo Code.
- `roo.mcp.json`: Roo Code.
- `antigravity.mcp.json`: Antigravity.
- `claude-code.ps1`: Claude Code CLI command.

The exact config location and schema can vary by Agent version. The `C:/YOUR/PROJECT/` prefix is intentionally a placeholder. These templates are not proof that a local installation is connected. Do not silently overwrite existing user configuration; merge the server entry into it.

## Cloud Code naming
"Cloud Code" may refer to Google's Cloud Code extension, while "Claude Code" is a separate coding agent. The Claude Code command template is included. Do not treat Google Cloud Code as Claude Code or claim its MCP client support without identifying the exact extension and version.

## Product assistant is separate
The host project's root-level `agents.py` is the product's interactive assistant runtime. These MCP client templates connect coding agents to the development framework; they do not connect the product UI button to the chatbot. Keep these two systems separate.
