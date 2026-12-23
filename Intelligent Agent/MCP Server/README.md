# Intelligent Agent MCP Server

This directory contains the connection-only MCP bridge between an AI client and the Intelligent Agent runtime.

## Structure

- `server.py`: executable stdio entry point.
- `Core/`: creates the MCP server and registers its tools.
- `Capabilities/`: discovery, bootstrap guidance, runtime status, and handshake functions.
- `Tests/`: unit tests for the connection capabilities.
- `CONNECT.md`: client-neutral connection and verification guide.
- `requirements.txt`: MCP SDK dependency.

## MCP tools

- `intelligent_agent_discover`: returns server paths, transport, available capabilities, and client-neutral discovery information.
- `intelligent_agent_bootstrap`: returns safe setup steps for the active AI client. It does not edit client configuration files.
- `intelligent_agent_status`: reads the real in-process runtime status.
- `intelligent_agent_handshake`: verifies a real request/response with the Intelligent Agent runtime.

## Run

From the repository root:

```powershell
python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"
python "Intelligent Agent/MCP Server/server.py"
```

Register the server using the active client's documented MCP stdio configuration. Each client may use a different configuration format and reload mechanism.

## Responsibility boundary

The MCP Server only handles MCP communication, discovery, safe bootstrap guidance, connection status, and handshake verification. It must not orchestrate tasks, route domains, activate Engineers, write application code, or run project QA. Those responsibilities remain with the Intelligent Agent.

A successful MCP protocol initialization alone does not prove runtime connectivity. The actual AI client must discover and invoke `intelligent_agent_handshake` and receive a successful runtime response before reporting `CONNECTED`.
