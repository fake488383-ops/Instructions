# MCP Server Connection Guide

## Goal

Connect the current AI coding client to this workspace's MCP Server and verify a real request/response with the local Intelligent Agent runtime. This guide is client-neutral at the workflow level; each MCP client has its own configuration format, process lifecycle, and reload mechanism.

## Required sequence

1. Resolve the repository root and confirm these paths exist:
   - `Intelligent Agent/MCP Server/server.py`
   - `Intelligent Agent/Runtime/agent_runtime.py`
2. Identify the active AI client and inspect its documented MCP configuration format and supported reload mechanism.
3. Inspect the existing client configuration. Preserve all unrelated settings and MCP entries. Add or update only the `intelligent-agent` entry using the client's actual supported schema. Preserve JSONC comments where applicable. Never guess a config path or overwrite an unknown format.
4. Use the workspace's active Python interpreter. Install only the dependency declared in `Intelligent Agent/MCP Server/requirements.txt` if it is missing.
5. Register a stdio process using the absolute Python executable and absolute path to `Intelligent Agent/MCP Server/server.py`. Set the working directory to the repository root. Do not configure `INTELLIGENT_AGENT_URL`; this implementation uses a local in-process runtime.
6. Use only the client's supported reload/restart mechanism. Editing a config file does not prove the client loaded it.
7. From the actual AI client, verify:
   - MCP initialization succeeds.
   - `intelligent_agent_status` and `intelligent_agent_handshake` are discovered.
   - Invoke `intelligent_agent_handshake` and inspect its returned runtime response.
8. Report `CONNECTED` only if all client-side steps and the runtime response are verified. Otherwise report the exact stage as `CONFIGURED — NOT VERIFIED` or `NOT CONNECTED`.

## Scope boundary

The MCP Server is only a connection bridge. It must not activate Engineers, orchestrate tasks, route domains, code, or perform QA during connection verification. The runtime handshake must leave Engineer activation untouched.

Do not claim that a universal config/reload mechanism exists. If the current client does not expose a supported way to register or reload MCP servers, report that precise limitation rather than claiming success or attempting unsupported UI automation.

## Safety

- Do not modify `AGENTS.md`.
- Do not create duplicate MCP registrations.
- Preserve existing client configuration entries and comments.
- Do not create generated files in the repository root.
- Do not activate any Engineer during this connection test.
