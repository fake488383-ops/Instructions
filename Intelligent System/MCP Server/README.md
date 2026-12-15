# Intelligent System MCP Server

Yeh **single central MCP Server** Kilo Code ya kisi compatible AI Agent ke saath MCP stdio connection provide karta hai. Yeh 25-role Engineer Team ke liye shared coordination aur controlled workspace capability gateway hai. Har Engineer ke liye alag MCP Server ya alag execution adapter required nahi.

## Architecture and responsibility

- **MCP Server:** communication interface, Engineer instructions, task state, evidence, QA workflow, workspace tools aur controlled command execution expose karta hai.
- **Intelligent Agent:** task coordination aur workflow ownership.
- **Connected AI Agent (misal: Kilo Code):** model reasoning karta hai aur MCP tools/host capabilities invoke karta hai.
- **25 Engineers:** domain-specific instructions aur responsibilities.
- **Final QA:** sirf `QA Automation Engineer` aur `QA Testing Engineer`.

MCP Server khud 25 independent AI models run nahi karta. MCP protocol bhi apne aap host permissions grant nahi karta; actual access server process ke OS account aur configured safety policy ke andar hota hai.

## Capability groups

### Coordination and discovery
- `system_status`, `get_system_capabilities`, `list_engineers`, `get_engineer_instructions`
- `verify_agent_connection`
- `start_task`, `record_agent_activity`, `get_workflow_status`

### Readiness and QA
- `run_readiness_audit`, `record_engineer_readiness`, `record_runtime_check`, `get_readiness_report`
- `record_automation_qa`, `record_manual_qa`, `generate_task_final_report`

### Controlled workspace operations
- `workspace_overview` — repository root ka top-level overview.
- `workspace_list_files` — repository ke andar files/folders list.
- `workspace_read_file` — UTF-8 file read, max 1 MB.
- `workspace_write_file` — repository ke andar UTF-8 file create/update, max 1 MB.
- `discover_tools` — host par allowlisted CLI tools aur selected Python modules discover.
- `run_project_command` — allowlisted command repository ke andar run; default mein disabled.

## Security and permissions

1. File operations configured repository root ke andar confined hain; path traversal reject hota hai.
2. `AGENTS.md` aur `Intelligent System/README.md` MCP write tool se protected hain.
3. Command execution default mein **disabled** hai. Repository owner ko local environment mein `INTELLIGENT_SYSTEM_EXECUTION_ENABLED=true` set karna hoga.
4. Command execution sirf built-in allowlist (`python`, `pytest`, `git`, `cmake`, `ctest`, `node`, `npm`, `npx`, `ruff`, `pyright`, `dotnet`, `msbuild`) se hoti hai; shell invocation nahi hota, working directory repository ke andar hoti hai aur timeout 120 seconds tak limited hai.
5. Allowlist aur shell=False risk ko kam karte hain, lekin arbitrary project scripts phir bhi host account ki permissions se chal sakte hain. Is liye sirf trusted repository/workspace par execution enable karein. MCP Server OS sandbox ya privilege boundary ka replacement nahi.
6. Package installation/system-wide changes built-in execution tools se allowed nahi. Dependency install ke liye project owner ki approval aur separately controlled setup process use karein.
7. Runtime session/reports `MCP Server/runtime/` mein rehte hain; generated runtime data Git mein commit na karein.

## Setup

1. Python 3.10+ install karein.
2. `python -m pip install -r "Intelligent System/MCP Server/requirements.txt"`
3. MCP client config mein `mcp-client.example.json` ko local absolute paths ke saath configure karein.
4. Kilo Code/IDE reload karein.
5. `system_status`, `get_system_capabilities`, `verify_agent_connection`, `workspace_overview` aur `discover_tools` call karke verify karein.
6. Pehle execution disabled rakhein. Review ke baad hi trusted local workspace par `INTELLIGENT_SYSTEM_EXECUTION_ENABLED=true` set karein.

## Verification

Run unit tests from this directory:

```powershell
python -m unittest discover -s tests -v
```

Local readiness audit folder structure verify karta hai; yeh live Kilo Code execution, OS-level sandboxing ya GUI behavior ka proof nahi. Actual end-to-end tests connected host par evidence ke saath run karne honge.
