# MCP Server Capabilities

Each module exposes one connection-focused capability:

- `discovery.py`: returns server identity, paths, transport, and available tools.
- `bootstrap.py`: returns safe setup steps for the active AI client; it does not edit client configuration.
- `connection.py`: reads Intelligent Agent runtime status without activating Engineers.
- `handshake.py`: verifies a real request/response with the runtime.
- `__init__.py`: marks Capabilities as a Python package.

These capabilities are limited to MCP discovery, setup guidance, and connectivity. Operational orchestration remains in Intelligent Agent.
