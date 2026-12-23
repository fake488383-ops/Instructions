# MCP Server Connection Guide

## Goal

Connect the current AI coding client to this workspace's MCP Server and verify a real request/response with the local Intelligent Agent runtime. The workflow is client-neutral, but each MCP client has its own configuration format and reload mechanism.

## Discovery and setup

1. Read this guide and inspect `README.md`.
2. Call `intelligent_agent_discover` to obtain the server entry point, working directory, requirements file, and supported capabilities.
3. Call `intelligent_agent_bootstrap` for safe setup steps.
4. Identify the active AI client and consult its documented MCP configuration format and reload mechanism.
5. Inspect the existing client configuration. Preserve unrelated settings and MCP entries. Add or update only the `intelligent-agent` entry using the client's actual supported schema. Never guess a config path or overwrite an unknown format.
6. Use the workspace's active Python interpreter. Install only the dependency declared in `requirements.txt` if it is missing.
7. Register a stdio process using the absolute Python executable and absolute path to `server.py`. Set the working directory to the repository root.
8. Use only the client's supported reload or restart mechanism. Editing a config file does not prove the client loaded it.

## Verification

From the actual AI client:

- Confirm MCP initialization succeeds.
- Discover `intelligent_agent_discover`, `intelligent_agent_bootstrap`, `intelligent_agent_status`, and `intelligent_agent_handshake`.
- Invoke `intelligent_agent_status` and confirm the runtime is reachable.
- Invoke `intelligent_agent_handshake` and inspect its returned runtime response.

Report `CONNECTED` only when the actual client has loaded the configuration, discovered the tools, and received a successful handshake response. Otherwise report the exact stage as `CONFIGURED — NOT VERIFIED` or `NOT CONNECTED`.

## Scope boundary and safety

- The MCP Server is only a connection bridge; it must not orchestrate work, route domains, activate Engineers, code, or perform project QA.
- Do not configure `INTELLIGENT_AGENT_URL`; this implementation uses the local in-process runtime.
- Do not modify `AGENTS.md`.
- Do not create duplicate MCP registrations.
- Preserve existing client configuration entries and comments.
- Do not create generated files in the repository root.
- Do not activate any Engineer during connection-only verification.
