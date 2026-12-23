# MCP Server Tests

Tests for the MCP bridge and its capabilities.

Organize tests by scope:
- unit: isolated Core and capability behavior.
- integration: MCP protocol and runtime request/response.
- client_compatibility: verify supported AI clients can configure, connect, discover tools, and complete a real handshake.

Tests must not modify AGENTS.md, alter the original Intelligent Agent runtime, or activate Engineers during connection-only verification.
