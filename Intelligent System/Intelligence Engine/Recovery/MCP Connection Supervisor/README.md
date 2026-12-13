# MCP Connection Supervisor

## Ownership and placement

This component belongs to the one and only `Intelligence Engine`.

Canonical location:

`Intelligent System/Intelligence Engine/Recovery/MCP Connection Supervisor/`

It is an internal recovery subsystem, not a second engine, a standalone product, an AgentAdapter layer, or another workflow authority. The Intelligence Engine remains responsible for every decision, diagnosis, recovery plan, retry policy, verification decision and final readiness status.

## Responsibilities

- Independently monitor the configured MCP Server process and its health endpoint or supported client-visible health signal.
- Detect process exit, failed health checks, stale heartbeat, failed MCP tool discovery, and failed harmless tool invocation.
- Record timestamped failure evidence and the affected process/connection state inside Engine-owned runtime storage.
- Apply a bounded, rate-limited recovery plan using only the configured process and permissions.
- Restart a server process only when the selected transport/deployment mode makes that process Engine-supervised.
- Request or trigger a supported Kilo Code client reconnect/reload path when the MCP client owns the connection.
- Recheck process health, MCP connectivity, tool discovery and a harmless tool invocation after recovery.
- Return fresh evidence to the Intelligence Engine. The Engine alone decides whether the system is READY, BLOCKED or FAIL.

## Transport boundary

The current configuration uses MCP `stdio`. In this mode Kilo Code normally owns the server process and the stdio pipes. A separate monitor can observe an available process signal, but it cannot repair a broken pipe by sending commands through that same broken connection. It must use a supported host-side restart/reload capability or an independently managed process.

If the selected Kilo Code version supports a suitable remote MCP transport, the Engine may evaluate a locally hosted Streamable HTTP deployment. In that model, the Supervisor can own and restart the MCP Server process and the client can establish a new connection. Do not change transport automatically: verify client support, security, localhost binding, authentication requirements and actual reconnect behavior first.

## Runtime independence

For recovery from a complete MCP outage, this component must be runnable as a separately supervised operating-system process while remaining part of the Intelligence Engine codebase. On Windows, deployment may use Task Scheduler or a Windows Service to launch the Engine's Supervisor entry point. This is process-level independence, not a second intelligence engine.

The Supervisor must not depend on the MCP Server, its stdio channel, or an Agent connection to detect and initiate recovery. It reports results back through Engine-owned local state/logging and the Engine consumes that evidence when communication is restored.

## Safety and retry policy

- Monitor and control only the explicitly configured Intelligent System MCP Server process.
- Use bounded retries with backoff, a cooldown and a persistent recovery record; never run an infinite restart loop.
- Do not kill unrelated processes, elevate privileges, change firewall/security settings, edit Kilo Code configuration, or restart the whole VS Code application without the required authorization.
- Keep credentials and tokens out of logs and state.
- Treat a successful process start as an intermediate event, not proof of recovery.
- Mark recovery PASS only after fresh process, connection, tool-discovery and tool-invocation checks succeed.
- If the host client exposes no supported reconnect control, report the exact blocker and request the minimum host-side action. Never claim automatic reconnection.

## Integration sequence

1. The Intelligence Engine defines the expected MCP health and recovery checks.
2. The Supervisor monitors independently and records failures.
3. The Intelligence Engine evaluates evidence and authorizes a safe recovery plan within existing permissions.
4. The Supervisor performs only the configured process-level action.
5. The host MCP client reconnects through its supported mechanism.
6. The Supervisor/Engine re-run health, discovery and invocation checks.
7. The Intelligence Engine resumes workflow only after fresh evidence confirms recovery.

No product development or Engineer workflow may continue while a mandatory MCP health check is failed or unverified.
