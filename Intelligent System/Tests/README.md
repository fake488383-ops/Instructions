# Intelligent System Tests

This folder is reserved for automated tests of the MCP gateway and modular intelligence layer.

Required groups:
- `Unit/` — individual functions and modules.
- `Integration/` — server, capabilities, adapters and governance interactions.
- `MCP/` — live handshake, tool discovery and tool-call round trips.
- `Security/` — secrets handling, path boundaries, permissions and approval gates.
- `End-to-End/` — complete task lifecycle with evidence.

Do not mark a test group PASS until tests actually exist and have been run. Keep test output and transient evidence out of source control unless explicitly required.
