# Intelligent System — MCP Core Configuration

## Purpose
This agent-neutral MCP server coordinates the Intelligent System engineering workflow. Kilo Code is the first host, but any compatible MCP stdio agent can connect. The connected AI Agent executes project changes and host actions; Intelligent System plans, coordinates, monitors, records evidence and reports.

## Repository layout
- `server.py` — MCP server and workflow tools.
- `intelligent_system.config.json` — operating policy.
- `requirements.txt` — Python dependency.
- `../Engineer Team/*/INSTRUCTIONS.md` — 25 domain instruction sets.
- `../Engineer Team/ENGINEERING WORKFLOW.md` — mandatory shared self-testing, handoff, direct QA correction and monitoring policy.

## Required operating model
1. Read root `AGENTS.md` without modifying protected sections or the Final Task Table, then read `ENGINEERING WORKFLOW.md` and relevant Engineer instructions.
2. Select only relevant Engineers; activate in dependency order. Every activated Engineer performs and records its own basic self-test before handoff.
3. QA Automation Engineer performs basic automated checks, then QA Testing Engineer performs basic manual/runtime checks. Advanced QA expansion is deferred.
4. QA may directly assign ordinary defects to the responsible Engineer with `assign_engineer_correction`. This is the fast path; it does not wait for a separate central approval. Every assignment is centrally recorded and monitored.
5. The Engineer fixes, self-tests and reports via `report_engineer_work`; QA re-tests. Escalate cross-domain, unclear ownership and high-risk issues to Intelligent System.
6. Final PASS requires execution evidence, every activated Engineer self-test PASS, both QA stages PASS, and no unresolved corrections.

## Local installation
The canonical repository is `fake488383-ops/Instructions`. The Intelligent System folder must be synced into:
`C:\Users\Um_Er\Documents\Projects\Agentic_AI\Intelligent System\`

From PowerShell in the local project:
```powershell
python -m pip install -r "Intelligent System/Core Configuration/requirements.txt"
```

## Kilo Code configuration
Global config: `C:\Users\Um_Er\.config\kilo\kilo.jsonc`

Merge this entry into the existing `mcp.servers` object; preserve every other setting/server:
```jsonc
{
  "mcp": {
    "servers": {
      "intelligent-system": {
        "type": "stdio",
        "command": "python",
        "args": ["C:/Users/Um_Er/Documents/Projects/Agentic_AI/Intelligent System/Core Configuration/server.py"],
        "env": {"AGENTIX_FRAMEWORK_ROOT": "C:/Users/Um_Er/Documents/Projects/Agentic_AI"},
        "enabled": true
      }
    }
  }
}
```
Restart/reload Kilo Code MCP connections after saving.

## MCP tools
- `system_status`, `get_system_capabilities`, `run_self_check`
- `list_engineers`, `get_engineer_instructions`, `get_engineer_tool_inventory`, `start_task`
- `record_execution`, `report_engineer_work`
- `assign_engineer_correction` — direct QA-to-owner correction fast path, centrally recorded
- `record_automation_qa`, `record_manual_qa`
- `get_workflow_status`, `generate_final_report`

## Verification boundary
Server self-check verifies server-side files only. It cannot prove local Kilo handshake, host permissions, project build or UI behavior. Verify these on the user's machine and report only observed evidence.

## State and privacy
Workflow state is local in `.intelligent_system_state.json` beside this config by default. Do not store credentials or unnecessary personal data.

## Autonomous Engineer Tool Management
The 23 non-QA Engineers each have an independent `Tools/` directory and `manifest.json`. Their tools are selected and managed on demand; no large catalog is preinstalled.

The shared lifecycle engine is:
`Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py`

Policy:
`Intelligent System/Core Configuration/Autonomous Tool Management/TOOL & PERMISSION POLICY.md`

Each Engineer may autonomously install, verify, update and remove tools within its own isolated Tools environment. Maximum 1,000 registered logical tools per Engineer (ceiling, not target). Current safe installation backends are isolated pip environments using official PyPI binary wheels and isolated npm prefixes using the official npm registry with lifecycle scripts disabled. No system-wide installer, Administrator/root elevation, or cross-Engineer tool access is granted.

Example:
```powershell
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" list
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" ensure --tool-id eslint --manager npm --package eslint
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" verify --tool-id eslint
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" update --tool-id eslint
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" touch --tool-id eslint
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" maintain
python "Intelligent System/Core Configuration/Autonomous Tool Management/tool_manager.py" --engineer "Frontend Engineer" prune --dry-run
```
The `maintain` command updates and verifies non-active tools and performs safe automatic cleanup. `prune` applies safe cleanup by default; use `--dry-run` to preview. Tool management isolation is not a complete OS sandbox. Keep the host AI Agent non-elevated.
