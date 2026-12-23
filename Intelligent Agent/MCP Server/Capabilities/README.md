# MCP Server Capabilities

The MCP Server exposes connection-only capabilities:

- `discovery.py`: server identity, paths, transport and capability discovery.
- `bootstrap.py`: safe client setup guidance; never edits client configuration.
- `connection.py`: reads Intelligent Agent runtime status without activating Engineers.
- `handshake.py`: verifies a real request/response with the runtime.
- `error_handling.py`: classifies common bridge errors and suggests safe diagnostics.
- `reconnection.py`: gives recovery steps; the AI client owns stdio process restart.
- `security.py`: publishes the bridge security boundary and safe-use rules.
- `compatibility.py`: describes the client-neutral MCP stdio interface.
- `performance.py`: measures lightweight capability-call overhead, not full startup latency.
- `health_monitoring.py`: provides read-only bridge/runtime health status without activating Engineers.

These capabilities do not orchestrate tasks, activate Engineers, execute project work, or perform QA. Reconnection is client-owned because the client manages the stdio process lifecycle.
