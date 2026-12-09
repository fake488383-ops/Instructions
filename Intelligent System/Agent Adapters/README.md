# Agent Adapters

Purpose: keep vendor-specific host configuration and compatibility guidance separate from the MCP server.

## Current integration contract

The generic stdio MCP server is the active transport. A compatible host must:

1. Launch `../server.py` with the configured Python interpreter.
2. Complete the MCP handshake and discover tools.
3. Call the system health and module-status tools after connection.
4. Dispatch tasks and report actual results.
5. Send explicit activity events through `record_agent_activity` using the contract in `../Connection Bridge/COMMUNICATION_CONTRACT.md`.
6. Supply actual test and IDE diagnostic evidence; never claim passive IDE monitoring.

No provider-specific adapter has been verified against a live external agent yet. Do not mark an adapter as supported until its host configuration, handshake, tool discovery, event delivery and reconnect behavior are tested on that provider.
