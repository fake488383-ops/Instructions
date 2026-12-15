# Intelligent System MCP Server

Yeh **single, universal Central MCP Server** hai. Kilo Code aur doosre MCP-compatible AI Agents isay standard MCP connection (stdio) se directly connect kar sakte hain. Har AI Agent ya Engineer ke liye alag MCP Server ya custom Adapter banana required nahi.

## Responsibilities

- **MCP Server:** MCP communication, tool discovery, workspace access, controlled command execution, permission requests, approval records, task state, Engineer instructions aur QA evidence.
- **Intelligent Agent:** system ka coordinator/brain; task samajhta, plan karta aur Engineers ko coordinate karta hai.
- **Connected AI Agent:** apne AI model se reasoning karta hai aur MCP tools invoke karta hai.
- **Engineer Team:** domain execution; final QA roles sirf QA Automation Engineer aur QA Testing Engineer.

MCP Server khud AI brain nahi hai. MCP protocol apne aap host permissions grant nahi karta; access server process ke OS account aur server ki permission policy ke andar hota hai.

## Built-in capabilities

- Coordination: `system_status`, `get_system_capabilities`, Engineer instructions, task lifecycle, activity/evidence aur QA reports.
- Workspace: overview, file listing, UTF-8 read/write (repository root ke andar).
- Tool discovery: installed CLI tools aur selected Python modules.
- Execution: allowlisted project commands, repository-local working directory, `shell=False`, bounded timeout.
- Permissions: `permission_status`, `request_permission`, `review_permission_request`.
- Audit: permission requests, decisions aur grants `MCP Server/runtime/permissions.json` mein persist hote hain.

## Permission workflow

1. Basic read/discovery scopes least-privilege defaults ke taur par available hain.
2. Write ya command execution jaisi missing permission par tool action execute nahi hota; server `APPROVAL_REQUIRED` aur request ID return karta hai.
3. AI Agent user ko request/details dikhata hai.
4. User ki explicit approval ke baad MCP client `review_permission_request(request_id, "APPROVE")` invoke karta hai. Denial ke liye `"DENY"`.
5. Approved scope future calls ke liye grant hota hai; grants local permission file mein persist hote hain.

**Important:** MCP protocol har client mein universal popup/approval UI guarantee nahi karta. Is liye server approval request record karta hai; connected client/user ko approval action explicitly karna hota hai. Server khud se user ki taraf se approve nahi karta.

## Security boundaries

- Workspace paths configured repository root ke andar confined hain.
- `AGENTS.md` aur `Intelligent System/README.md` protected hain.
- Git internals aur credential files read/write se blocked hain.
- Command execution allowlist tak limited hai; unrestricted shell, arbitrary executable paths aur destructive Git operations allowed nahi.
- Command execution host OS account ke permissions se chalti hai; yeh full OS sandbox nahi.
- System-wide installs, secret access, production deployment, arbitrary browser automation aur admin privileges automatically grant nahi hote. In ke liye dedicated, narrowly scoped tools aur approval enforcement implement karna zaroori hai.
- Trusted workspace aur least-privilege OS account use karein.

## Setup and connection

1. Python 3.10+ install karein.
2. `python -m pip install -r "Intelligent System/MCP Server/requirements.txt"`
3. MCP client config mein server ka local absolute script path aur Python interpreter set karein; `mcp-client.example.json` example dekhein.
4. Har compatible MCP Agent apni MCP client configuration se isi server ko connect kar sakta hai. Transport stdio hai; remote agents ke liye compatible hosted/remote transport deployment separately configure karna hoga.
5. Client reload karke `system_status`, `get_system_capabilities`, `permission_status` aur `verify_agent_connection` test karein.

## Verification

Run tests from this directory:

```powershell
python -m unittest discover -s tests -v
```

Local readiness audit live AI reasoning, actual host permissions, remote transport ya GUI behavior ka proof nahi.
