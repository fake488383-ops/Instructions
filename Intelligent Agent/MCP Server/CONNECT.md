# MCP Server Connection Guide

## Goal
Connect the current AI coding client to this workspace's MCP Server and verify a real request/response with the local Intelligent Agent runtime. The AI client initiates and owns the connection setup. The Intelligent Agent does not connect outward to the MCP Server.

## Mandatory first-run behavior
When the user says `Follow AGENTS.md`, treat it as an execution request, not a request to summarize documentation. Read `AGENTS.md`, discover and read this guide, then carry out the connection procedure below. Do not stop after reading or explaining either file. Do not claim connection success until the real MCP handshake succeeds.

## Autonomous client setup
1. Read `AGENTS.md`, then discover and read this `CONNECT.md`.
2. Identify the active AI client (for example OpenCode, Kilo Code, or Claude Code) and its actual MCP configuration format.
3. Resolve the repository root and the absolute paths to the active Python interpreter and `Intelligent Agent/MCP Server/server.py`.
4. Inspect the existing client MCP configuration. Preserve unrelated settings and entries; add or update only the `intelligent-agent` registration. Do not create duplicate registrations.
5. Ensure the dependency in `Intelligent Agent/MCP Server/requirements.txt` is installed in the selected Python environment. Do not reinstall it when it is already available.
6. Register the server as a local `stdio` MCP process using the absolute Python executable and absolute server path. Use the repository root as the working directory.
7. Reload or restart the client using its supported mechanism. A written config file alone does not prove the server is connected.
8. Verify MCP initialization, discover the tools, call `intelligent_agent_status`, then invoke `intelligent_agent_handshake`.
9. Report `CONNECTED` only after the real handshake response confirms success. Otherwise report the exact failed stage and error.

## OpenCode configuration
For OpenCode, create or update `opencode.json` in the workspace root. Its local MCP entry uses `type: "local"`, a single `command` array containing the Python executable followed by the absolute `server.py` path, `enabled: true`, and `cwd` set to the repository root. The top-level key is `mcp`; do not use `mcpServers`, `servers`, or separate `args`.

Example structure (replace both paths with the resolved absolute paths):
```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "intelligent-agent": {
      "type": "local",
      "command": ["C:/absolute/path/python.exe", "C:/absolute/path/Intelligent Agent/MCP Server/server.py"],
      "cwd": "C:/absolute/path/workspace",
      "enabled": true
    }
  }
}
```

After creating the file, run `opencode mcp list` from the workspace and confirm the server is connected. Then invoke the real handshake tool through OpenCode.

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
