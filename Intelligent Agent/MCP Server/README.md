# Intelligent Agent MCP Server

Yeh **single, universal Central MCP Server** hai. Kilo Code aur doosre MCP-compatible AI Agents standard MCP connection (stdio) se directly connect karte hain. Har Agent ya Engineer ke liye alag MCP Server ya Adapter required nahi.

## Responsibilities

- **MCP Server:** MCP communication, tool discovery, workspace access, narrowly profiled project checks aur permission request gateway.
- **Intelligent Engine:** system ka central coordinator; task analysis, planning, decisions, Engineer coordination aur tool-management ownership.
- **Connected AI Agent:** MCP client; server ke exposed tools invoke karta hai.
- **Engineer Team:** specialist domain work; QA owners `QA Automation Engineer` aur `QA Testing Engineer`.

MCP Server AI brain nahi hai aur task planning/Engineer coordination ka duplicate nahi. MCP protocol khud unrestricted OS access nahi deta; actual access server process ke OS account aur exposed tools/policy tak limited hota hai.

## Built-in capabilities

- MCP communication and tool discovery.
- Workspace overview, listing, UTF-8 read/write; repository-root path containment.
- Tool discovery aur controlled project operations MCP Server ke exposed tools se hotay hain; task decisions aur coordination Intelligent Engine ki responsibility hain.
- Narrow command profiles: version checks, read-only Git diagnostics, workspace-contained pytest/ruff/pyright checks.
- Permission status and permission requests.
- Raw task/readiness evidence endpoints store supplied records only. They do not select Engineers, sequence work, enforce QA gates, decide task completion, or generate Task Final Report files; those decisions belong to Intelligent Engine.

## Project-scoped standing authorization

The server automatically grants `workspace.read`, `workspace.write`, `command.execute`, `tools.discover`, `logs.read`, and `qa.execute` within the configured repository boundary. This implements the Owner's standing authorization for routine project-local engineering actions without repeated approval prompts.

These grants do not provide unrestricted shell access. Workspace writes remain path-contained, sensitive files and protected entry-point/documentation files remain blocked, and command execution remains limited to the explicit safe profiles implemented in `runtime_tools.py`. Arbitrary scripts, package installation, deployment, unrestricted Git writes, global machine changes, and external-account actions are not enabled by these grants.

## Permission workflow (trusted local approval)

1. Missing permission par requested action execute nahi hota; server `APPROVAL_REQUIRED` aur request ID return karta hai.
2. Connected Agent request ko user tak present karta hai. Agent sirf request/status dekh sakta hai; woh approval grant nahi kar sakta.
3. User trusted local host terminal se yeh command chalata hai:

```powershell
python "Intelligent Agent/MCP Server/permission_admin.py" --policy "Intelligent Agent/MCP Server/runtime/permissions.json" --request-id "perm-000001" --decision APPROVE
```

Denial ke liye `--decision DENY` use karein. Request ID `permission_status` se copy karein. Approval helper MCP tool ke taur par register nahi hota.

Yeh local OS user/trusted terminal boundary hai, cryptographic identity authentication nahi. Jis process/user ko policy file par write access hai woh policy badal sakta hai; trusted host account aur file permissions zaroori hain.

## Command execution security

Generic arbitrary command execution allowlist nahi hai. `python -c`, `node -e`, package installation, arbitrary scripts, build/deploy commands aur destructive Git commands reject hote hain. Sirf explicit narrow profiles accept hotay hain. `shell=False`, repository-contained working directory aur 1-120 second timeout enforce hotay hain. Project test code khud executable code hota hai; sirf trusted repository ke tests run karein.

## Protected workspace boundaries

- Workspace paths configured repository root ke andar confined hain.
- `AGENTS.md` aur `Intelligent Agent/README.md` MCP write tool se protected hain.
- Git internals aur sensitive credential files read/list se hidden/blocked hain.
- Yeh full OS sandbox nahi. Server ko least-privilege OS account ke under run karein.

## Setup and direct client connection

1. Python 3.10+ install karein.
2. `python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"`
3. MCP client config mein local Python interpreter aur server script ka absolute path set karein; `mcp-client.example.json` dekhein.
4. Har compatible local MCP client isi server ko directly stdio se launch/connect kar sakta hai. Remote clients ke liye remote-compatible transport aur authentication separately deploy/test karna hoga.
5. Client reload karke `system_status`, `get_system_capabilities`, `permission_status` aur `verify_agent_connection` invoke karein.

## Verification

Is directory se run karein:

```powershell
python -m unittest discover -s tests -v
```

Unit tests pass hona live Kilo Code connection, remote transport, host OS sandbox ya GUI behavior ka proof nahi. Unhein actual host par separately verify karna hoga.
