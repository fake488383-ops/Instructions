# MCP Server Capabilities

The MCP Server exposes ten connection-only capabilities. Each module contains executable Python functions and is registered by Core/server_factory.py.

| Capability | Executable behavior | Boundary / limitation |
|---|---|---|
| Discovery | Checks required local entry-point files and returns paths | Does not configure the AI client |
| Bootstrap | Checks local prerequisites and returns a setup plan | AI client must apply its own config |
| Connection | Reads actual Intelligent Agent runtime status | Does not activate Engineers |
| Handshake | Makes a real runtime request/response | Proves runtime reachability, not every client brand |
| Error Handling | Classifies common errors and returns safe recovery actions | Does not restart processes |
| Reconnection | Supplies bounded retry/restart policy | AI client executes process restart for stdio |
| Security | Exposes the bridge's restricted registered-tool scope | Does not replace OS/client security controls |
| Compatibility | Reports stdio contract and verification requirement | Named clients need separate live tests |
| Performance | Measures runtime handshake round-trip duration | Does not measure process startup or client network latency |
| Health Monitoring | Checks MCP tool execution, runtime status and handshake | Read-only; no Engineer activation |

## Architecture boundary

The AI client initiates the connection and owns its MCP stdio process lifecycle. The MCP Server only bridges requests to the Intelligent Agent runtime. It does not orchestrate tasks, route domains, activate Engineers, modify client configuration, execute project work or perform QA.

A capability being present and registered is not proof that it passed runtime testing. Run capability tests and verify a real client connection with intelligent_agent_handshake.
