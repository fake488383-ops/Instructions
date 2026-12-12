# Universal MCP Agent Compatibility

## Policy

The Intelligent System MCP Server is agent-neutral. It is not built for, owned by, or restricted to Kilo Code or any single AI coding agent. Any AI agent/client that supports the Model Context Protocol (MCP), local stdio server connections, tool discovery and tool invocation can connect using its own MCP client configuration.

Examples the project intends to support include:

- Antigravity
- OpenCode
- Kilo Code
- GitHub Copilot
- Other MCP-compatible AI agents and clients

The examples are not an exclusive allowlist. Actual connection availability depends on the installed client version and whether its MCP client capability is enabled.

## Stable server contract

All compatible clients connect to the same server entry point:

`Intelligent System/MCP Server/server.py`

Transport: MCP over local stdio.

The server exposes one common tool contract defined in `intelligent_system.config.json`. Client-specific setup must not fork the server implementation, duplicate the Engineer workflow, or change the tool semantics.

## Client setup responsibilities

1. Confirm the chosen AI agent supports MCP clients and local stdio servers.
2. Add the Intelligent System server command to that agent's MCP configuration using the syntax and configuration location documented by that agent.
3. Point the command to the local Python interpreter and the shared `MCP Server/server.py` path.
4. Set `AGENTIX_FRAMEWORK_ROOT` to the local Agentic AI project root.
5. Reload the client's MCP connection.
6. Verify that the client discovers and can invoke the complete expected Intelligent System tool list.
7. Report missing tools, launch errors, permission restrictions or unsupported transport as a client-side compatibility blocker; do not silently substitute a different server or claim success.

A Kilo Code configuration example in the main README is only one client example. It does not make Kilo Code a required host. Antigravity, OpenCode, GitHub Copilot and other clients use their own configuration formats and may expose different host-side execution capabilities.

## Execution boundary

The MCP server provides the same coordination tools regardless of client. The connected AI agent executes local file, terminal, process, browser and UI actions only to the extent that the client exposes those capabilities and the user has granted permission. MCP connectivity alone does not guarantee every host action is available.

The Autonomous Intelligent Engine remains the central monitoring, diagnosis, repair-coordination, recovery and verification component. It must not depend on Kilo Code-specific APIs or assumptions.

## Recovery boundary

A crashed stdio MCP server cannot restart itself through its own unavailable connection. Recovery requires an independent host-side watchdog, service manager or separately available host-agent mechanism. This requirement is independent of which MCP-compatible AI agent is connected.
