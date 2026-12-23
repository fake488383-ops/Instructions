# Intelligent Agent MCP Server

This folder contains a connection gateway only. Engineer activation, task planning, orchestration, routing, and QA remain owned by the Intelligent Agent.

## Components

- `server.py`: MCP stdio server exposing status, handshake, and request-forwarding tools.
- `bootstrap.py`: setup/report entry point for the connected IDE agent.
- `environment_detector.py`: read-only host and config discovery.
- `config_manager.py`: idempotently adds the gateway to an explicitly supplied, plain-JSON Kilo config. It refuses JSONC/unknown formats and never overwrites an unrecognized config.
- `connection_verifier.py`: checks service health and performs a live handshake.
- `requirements.txt`: Python dependencies.

## Required Intelligent Agent service contract

The Intelligent Agent runtime must expose:

- `GET /health` returning JSON health information.
- `POST /mcp/handshake` accepting a JSON object and returning `{"status":"PASS"}` (or `OK` / `READY`) only after validating the gateway.
- `POST /mcp/requests/{action}` accepting the forwarded JSON payload and returning a JSON object.

The gateway does not implement these endpoints and does not contain orchestration logic. Until the Intelligent Agent runtime implements this contract and is reachable, verification correctly reports NOT_READY/FAIL.

## Setup

From this directory, install dependencies with `python -m pip install -r requirements.txt`.

Set `INTELLIGENT_AGENT_URL` to the actual reachable base URL of the Intelligent Agent service. Then run:

```powershell
python bootstrap.py --config "FULL_PATH_TO_SUPPORTED_KILO_JSON_CONFIG"
```

The config manager only supports a plain JSON file with a top-level `mcp.servers` object. JSONC and unsupported Kilo config layouts are left untouched. It does not claim to reload Kilo; use only a host-supported reload mechanism.

Start the MCP server with:

```powershell
python server.py
```

## Truthful readiness rule

A config entry or running MCP process alone is not proof of connection. Report CONNECTED/PASS only after the real IDE MCP client connects and a request/response succeeds through this gateway to the Intelligent Agent. The bootstrap HTTP handshake is a service-level check, not proof of IDE registration or IDE-to-server connectivity.
