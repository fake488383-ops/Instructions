# Intelligent Agent MCP Server

This directory contains a connection-only MCP bridge.

## Architecture

- `server.py`: MCP stdio entry point. It imports the local Intelligent Agent runtime and exposes connection tools.
- `../Runtime/agent_runtime.py`: minimal in-process runtime identity, status, and handshake contract.
- `requirements.txt`: MCP SDK dependency.

The MCP Server does not orchestrate work, activate Engineers, route domains, code, or run QA. Those responsibilities are not part of this connection test.

## Tools

- `intelligent_agent_status`: calls the local Intelligent Agent runtime and returns its status.
- `intelligent_agent_handshake`: sends a request through the MCP tool into the runtime and returns the runtime's response.

A successful MCP protocol handshake alone is not sufficient. The AI client must also discover these tools and successfully invoke `intelligent_agent_handshake`. The returned response is evidence that the MCP bridge reached the local runtime. It does not mean Engineers were activated.

## Install and launch

From the repository root:

```powershell
python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"
python "Intelligent Agent/MCP Server/server.py"
```

For an IDE MCP registration, use the absolute path to the current workspace's Python executable and this `server.py`, with `cwd` set to the MCP Server directory or repository root. Use the client's documented MCP configuration and reload mechanism; do not assume all clients share one configuration format.

## Scope and truthful status

Report `CONNECTED` only after the actual IDE client starts this stdio server, completes MCP initialization, discovers both tools, and receives a successful response from `intelligent_agent_handshake`. A manually launched server or a standalone Python test is not proof of IDE connectivity.
