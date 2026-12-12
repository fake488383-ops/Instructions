# Universal MCP Agent Compatibility

## Universal compatibility policy

The Intelligent System MCP Server is vendor-neutral and agent-neutral. It is not built for, owned by, or restricted to any particular AI agent, coding assistant, model provider or client.

Any AI agent/client can connect when it implements the Model Context Protocol (MCP) and supports:
- MCP client connections.
- Local stdio MCP server transport.
- MCP tool discovery.
- MCP tool invocation.

There is no fixed allowlist of supported AI-agent names. Compatibility is determined by MCP protocol and transport capabilities, not by a product name.

## Shared server contract

All compatible clients connect to the same server entry point:

`Intelligent System/MCP Server/server.py`

Transport: MCP over local stdio.

The server exposes one common tool contract defined in `intelligent_system.config.json`. Client-specific setup must not fork the server implementation, duplicate the Engineer workflow, or change the tool semantics.

## Client setup responsibilities

1. Confirm that the selected AI agent/client implements MCP client functionality and supports local stdio servers.
2. Add the Intelligent System server command to that client's MCP configuration using its documented configuration format and location.
3. Point the command to the local Python interpreter and the shared `MCP Server/server.py` path.
4. Set `AGENTIX_FRAMEWORK_ROOT` to the local Agentic AI project root.
5. Reload the client's MCP connection.
6. Verify that the client discovers and can invoke the complete expected Intelligent System tool list.
7. Report missing tools, launch errors, permission restrictions or unsupported transport as a client-side compatibility blocker; do not silently substitute a different server or claim success.

Every client uses its own configuration format and may expose different host-side execution capabilities. These differences do not change the shared MCP server implementation or its tool contract.

## Execution boundary

The MCP server provides the same coordination tools regardless of client. The connected AI agent executes local file, terminal, process, browser and UI actions only to the extent that the client exposes those capabilities and the user has granted permission. MCP connectivity alone does not guarantee every host action is available.

The Autonomous Intelligent Engine remains the central monitoring, diagnosis, repair-coordination, recovery and verification component. It must not depend on vendor-specific APIs, product names or assumptions about one AI agent.

## Recovery boundary

A crashed stdio MCP server cannot restart itself through its own unavailable connection. Recovery requires an independent host-side watchdog, service manager or separately available host-agent mechanism. This requirement is independent of which MCP-compatible AI agent is connected.
