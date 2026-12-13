# Intelligent System MCP Server

This is the single MCP communication endpoint for compatible IDE AI agents, including Kilo Code and other MCP-compatible clients.

## Transport

- MCP transport: stdio
- Python package: `mcp`
- Entry point: `server.py`
- No secondary AgentAdapter server is used.

## Setup

1. Use Python 3.10 or newer.
2. Install dependencies:

   ```powershell
   python -m pip install -r "requirements.txt"
   ```

3. Copy the settings from `mcp-client.example.json` into the MCP client's configuration.
4. Replace both example paths with the absolute path to this repository on the host computer.
5. Restart the IDE or reload its MCP servers.
6. Confirm that `system_status`, `get_system_capabilities`, and `list_engineers` are available.

## Current implementation boundary

The server currently exposes status, capability discovery, the canonical 25-role Engineer Team, and read-only Engineer README access.

**Important:** The MCP connection/interface can be started, but the Intelligent Engine's autonomous planning, Engineer orchestration, execution, QA lifecycle, persistence, recovery, and rollback are not implemented by this initial server file. The server reports the Engine as `NOT_IMPLEMENTED` rather than claiming those workflows are operational.

## Security

- The server uses stdio; protocol output is written to stdout by the MCP library.
- Engineer profile reads are restricted to the Engineer Team directory.
- No shell execution, arbitrary file writes, or unrestricted filesystem access is exposed.
- Keep this server configuration local to the developer machine; do not commit personal absolute paths or credentials.
