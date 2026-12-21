# Connect Intelligent Agent

## Trigger keyword

When the user says **Follow Agent Root**, **Connect Intelligent Agent**, **connect Intelligent Agent to MCP**, or an equivalent direct request, treat it as an instruction to begin the repository bootstrap sequence. This file is the first operational step: connect the current AI agent/client to this repository's Intelligent Agent MCP Server before reading and following `Intelligent Agent/README.md`.

## Objective

Establish and verify the MCP connection only. Do not start project development, task orchestration, engineer activation, Brain setup, or Brain-dependent tool execution as part of this connection procedure.

## Required procedure

1. Inspect the current workspace/project root and locate the `Intelligent Agent` directory.
2. Locate the MCP server entry point at:
   `Intelligent Agent/MCP Server/server.py`
3. Read the server's adjacent `README.md` and `requirements.txt` before configuring or launching it. Use the existing implementation; do not create a replacement server.
4. Identify the active AI client and its documented MCP configuration format. Configure that client only.
5. Check the client's existing MCP configuration before editing:
   - Reuse an existing Intelligent Agent server entry if it already points to this server.
   - Do not add duplicate entries.
   - Preserve unrelated MCP servers and settings.
   - Do not create example, template, or backup configuration files.
   - Do not edit repository-root `AGENTS.md` unless the repository owner gives explicit, specific permission for that change.
6. Use the project's existing Python environment where available. Install only the dependencies listed in the server's `requirements.txt` if they are missing and installation is permitted. Do not install unrelated packages.
7. Configure the MCP server to launch the located `server.py` using the active client's supported stdio MCP settings. Use an absolute path where the client requires it; quote paths correctly on Windows.
8. Launch or reload the MCP server using the AI client's supported workflow.
9. Verify the actual MCP handshake and request the server's tool list. A configuration edit or successful process launch alone is not proof of connection.
10. Do not read or execute the system-wide task workflow in `Intelligent Agent/README.md` until the live MCP handshake succeeds and the server's tools are returned. If verification cannot be performed, stop this bootstrap sequence and report the exact limitation; do not continue as though connected.
11. After successful connection verification, read `Intelligent Agent/README.md` and follow its startup and operating instructions.
12. Report the observed result accurately:
    - **CONNECTED** only when the MCP handshake succeeds and the server's tools are returned.
    - **NOT CONNECTED** when launch, handshake, or tool discovery fails; include the exact error and the next corrective action.
    - **CONFIGURED — NOT VERIFIED** when configuration was written but the client cannot perform or expose a live handshake in the current session.

## Scope and safety boundaries

- This procedure verifies transport connectivity and MCP tool discovery only.
- Do not call the exposed tools to submit tasks or start work during this connection test.
- The current MCP gateway may expose tools that depend on the separate Intelligent Brain HTTP API. Their presence in the MCP tool list proves MCP discovery, not that the Brain API is running or that task execution works.
- Do not start, modify, rebuild, or troubleshoot Intelligent Brain unless the user separately asks.
- Do not modify application source code or unrelated project files.
- Do not overwrite an existing client configuration without first reading it and preserving its unrelated contents.
- Do not claim that every VS Code AI agent is supported. MCP support, filesystem/terminal access, configuration permissions, and the client's reload/approval workflow are required.
- If the current agent cannot access the workspace, terminal, or client MCP settings, explain the limitation and provide the exact manual steps instead of claiming completion.

## Completion report

Return a concise report containing:
- AI client name
- MCP server script path
- MCP configuration path changed (or state that no change was needed)
- Server launch result
- MCP handshake result
- Tool discovery result and number of tools returned
- Final status: CONNECTED, NOT CONNECTED, or CONFIGURED — NOT VERIFIED

Never describe a connection as verified unless the live handshake and tool discovery actually succeeded.
