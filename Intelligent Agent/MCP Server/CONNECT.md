# MCP Server Connection Guide

## Purpose

This guide is the connection procedure referenced by Section 4 of the project-root `AGENTS.md`. Its only responsibility is to help the current AI client discover, configure, launch, and verify the project's MCP Server.

The MCP Server is a connection gateway only. It must not contain task planning, engineer orchestration, domain routing, coding, or QA logic. Those responsibilities belong to the Intelligent Agent.

## Required sequence

1. Resolve the project root and confirm that this file and `MCP Server/server.py` exist. Use the existing paths; do not create duplicate MCP Server folders or files.
2. Identify the active AI client and its documented MCP configuration format and supported reload mechanism. Inspect the actual configuration before changing it.
3. Preserve all existing MCP entries and unrelated settings. Add or update only the `intelligent-agent` server entry using the client's supported format. Do not guess a config path, rewrite JSONC as JSON, or overwrite an unknown format. If the client configuration cannot be safely identified or edited, stop and report the exact blocker.
4. Use the project's existing Python environment where available. Check the dependencies in `requirements.txt`; install only missing dependencies required by this MCP Server.
5. Configure the MCP process command to launch this project's `server.py` with the correct absolute path and the environment required by the current implementation.
6. Use only the AI client's documented MCP reload/restart mechanism. Do not claim that editing a config file automatically reloads the client.
7. Verify from the actual AI client that the MCP server process starts, the MCP handshake succeeds, and the server's tools are discovered. Where possible, invoke a harmless status/handshake tool and record its real response.
8. Report the result as `CONNECTED` only when the live client-to-server MCP connection and tool discovery are verified. Otherwise report `CONFIGURED — NOT VERIFIED`, `NOT CONNECTED`, or the precise failure stage. Never infer success from a config entry or process launch alone.

## Important implementation limitation

The current `server.py` is an HTTP forwarding gateway. It requires `INTELLIGENT_AGENT_URL` and expects an Intelligent Agent service implementing `GET /health`, `POST /mcp/handshake`, and `POST /mcp/requests/{action}`.

Do not invent, deploy, or create a separate Intelligent Agent API service to satisfy this dependency. Do not set a fake URL or report a successful end-to-end Intelligent Agent connection when that service is absent. If no already-existing, approved Intelligent Agent endpoint is available, report the MCP gateway's dependency as a blocker and stop before claiming end-to-end readiness. The gateway must remain free of orchestration logic.

## Safety and scope

- Do not edit or move `AGENTS.md` beyond the explicitly described Section 4 reference change.
- Do not delete or overwrite existing MCP configuration entries.
- Do not create duplicate server registrations.
- Do not create files in the project root.
- Do not modify application or engineer-team files as part of connection setup.
- Keep all changes limited to the MCP connection configuration and the MCP Server's designated folder.
- Include evidence: client name, config path, server command, handshake result, discovered tool names, and any blocker.
