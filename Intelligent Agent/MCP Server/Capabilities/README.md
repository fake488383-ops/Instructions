# MCP Server Capabilities

This folder contains focused capabilities exposed through the MCP bridge.

Initial capability areas:
- Discovery: provide client-neutral connection and setup information.
- Bootstrap: explain the supported steps a client needs to configure this MCP server; never modify a client's files without that client's explicit capability and permission.
- Connection: support connection-level checks.
- Handshake: verify a real request/response with the Intelligent Agent runtime.

These capabilities are connection utilities only. They must not orchestrate work or activate Engineers.
