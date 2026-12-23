# MCP Server Connection Guide

## Goal
Connect the current AI coding client to this workspace's MCP Server and verify a real request/response with the local Intelligent Agent runtime. The AI client initiates and owns the connection setup. The Intelligent Agent does not connect outward to the MCP Server.

## Mandatory first-run behavior
When the user says `Follow AGENTS.md`, treat it as an execution request, not a request to summarize documentation. Read `AGENTS.md`, discover and read this guide, then carry out the connection procedure below. Do not stop after reading or explaining either file. Do not claim connection success until the real MCP handshake succeeds.

## Autonomous client setup
1. Read `AGENTS.md`, then discover and read this `CONNECT.md`.
2. Identify the active AI client (for example OpenCode, Kilo Code, or Claude Code) and its actual MCP configuration format and version.
3. Resolve the repository root and the absolute paths to the active Python interpreter and `Intelligent Agent/MCP Server/server.py`.
4. Inspect the existing client MCP configuration. Preserve unrelated settings and entries; add or update only the `intelligent-agent` registration. Do not create duplicate registrations.
5. Ensure the dependency in `Intelligent Agent/MCP Server/requirements.txt` is installed in the selected Python environment. Do not reinstall it when it is already available.
6. Register the server as a local `stdio` MCP process using the absolute Python executable and absolute server path. Use the repository root as the working directory.
7. Reload or restart the client using its supported mechanism. A written config file alone does not prove the server is connected.
8. Verify MCP initialization, discover the tools, call `intelligent_agent_status`, then invoke `intelligent_agent_handshake`.
9. Report `CONNECTED` only after the real handshake response confirms success. Otherwise report the exact failed stage and error.

## OpenCode configuration
Detect the installed OpenCode major version before writing configuration. OpenCode v2 uses `mcp.servers` and `disabled`; do not use the v1 `mcp.<name>` layout or `enabled` field with v2. Do not rely on `OPENCODE_CONFIG` or undocumented inline-config environment variables to select a custom config file. Create or update the workspace `opencode.json` (or `opencode.jsonc`) for project configuration, preserving all unrelated entries. When testing configuration discovery in an isolated temporary directory, initialize that directory as a project (for example, with `git init`) before invoking the OpenCode CLI; otherwise the CLI may not resolve the project config.

OpenCode v2 example (replace both paths with the resolved absolute paths):
```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "intelligent-agent": {
        "type": "local",
        "command": ["C:/absolute/path/python.exe", "C:/absolute/path/Intelligent Agent/MCP Server/server.py"],
        "cwd": "C:/absolute/path/workspace",
        "disabled": false
      }
    }
  }
}
```

For a new registration, prefer OpenCode's supported project command:
```powershell
opencode mcp add intelligent-agent -- "C:/absolute/path/python.exe" "C:/absolute/path/Intelligent Agent/MCP Server/server.py"
```
Run it from the repository root. If the registration already exists, inspect and update that entry instead of adding a duplicate. The command writes the project `opencode.json`.

After registration, run `opencode debug config` and confirm the project config source contains `mcp.servers.intelligent-agent`. OpenCode 2.x has a cold-location registry race: the first `opencode mcp list` can report no servers or `pending` before the MCP registry is ready, even when the config is valid. Initialize the exact workspace location, then retry the list until the server reports `connected`:
```powershell
opencode api get "/api/mcp?location[directory]=<URL-encoded-absolute-repository-path>"
opencode mcp list
```
Do not treat the first empty result as proof that configuration is missing. A config parse or `connected` listing alone is not sufficient proof of the Intelligent Agent runtime handshake; invoke `intelligent_agent_status` and `intelligent_agent_handshake` through the connected MCP tools before reporting `CONNECTED`.

## Server tools
After the client has registered and started this server, it can discover and invoke:
- `intelligent_agent_discover`: server paths and supported connection capabilities.
- `intelligent_agent_bootstrap`: safe setup guidance; it does not edit client configuration.
- `intelligent_agent_status`: actual Intelligent Agent runtime status.
- `intelligent_agent_handshake`: real runtime request/response verification.

Important: MCP tools are available only after the client has configured and started the MCP Server. The client must use this guide for the initial setup; it cannot call the server's bootstrap tool before connecting to it.

## Startup performance
- Reuse the active Python environment and installed MCP dependency.
- Do not run package installation on every connection when the dependency is already present.
- Use the direct `stdio` process; do not add an unnecessary HTTP service or background daemon.
- Keep standard output reserved for MCP protocol traffic. Diagnostics must go to standard error.
- Start the server once per client-managed MCP process and let the client manage its lifecycle.

## Scope boundary and safety
- The MCP Server is only a communication bridge; it must not orchestrate work, route domains, activate Engineers, code, or perform project QA.
- Do not configure `INTELLIGENT_AGENT_URL`; this implementation uses the local in-process runtime.
- Do not modify `AGENTS.md`.
- Preserve existing client configuration entries and comments.
- Do not create generated files in the repository root.
- Do not activate any Engineer during connection-only verification.
