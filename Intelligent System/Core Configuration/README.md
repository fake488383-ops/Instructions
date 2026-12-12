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
- `list_engineers`, `get_engineer_instructions`, `start_task`
- `record_execution`, `report_engineer_work`
- `assign_engineer_correction` — direct QA-to-owner correction fast path, centrally recorded
- `record_automation_qa`, `record_manual_qa`
- `get_workflow_status`, `generate_final_report`

## Verification boundary
Server self-check verifies server-side files only. It cannot prove local Kilo handshake, host permissions, project build or UI behavior. Verify these on the user's machine and report only observed evidence.

## State and privacy
Workflow state is local in `.intelligent_system_state.json` beside this config by default. Do not store credentials or unnecessary personal data.

## Engineer-owned tools
All 25 Engineers, including both QA Engineers, have their own `Tools/` directory and `manifest.json`. Each Engineer independently decides which tools its task requires and owns discovery, selection, installation, configuration, verification, updates, replacement, inventory and removal. There is no central Tool Manager, no shared tool lifecycle engine and no fixed tool-count limit.

Install dependencies inside the owning Engineer's `Tools/` directory or an appropriate project-local environment, using the package manager or installer suitable for the actual technology and host. Reuse verified tools where possible. Do not modify another Engineer's tools, perform privileged/system-wide installation, or bypass host security and permission boundaries. Keep each Engineer's manifest and runtime inventory current; record versions and verification evidence. Intelligent System coordinates and monitors work but does not choose or manage Engineers' tools.


## Autonomous Release Completion & Voice Notification

The Intelligent System/Completion & Notifications/README.md policy is part of the mandatory task-completion workflow. After both QA stages PASS, the connected AI Agent launches the approved Release executable as a single instance and verifies its visible window. It records the actual executable path, PID and evidence using record_release_launch. generate_final_report cannot return PASS without this gate. The final-report operation automatically calls announce_completion; local Windows System.Speech creates a WAV and attempts playback. If speakers are muted/off, the WAV and notification record are retained, but audible output cannot be guaranteed. No cloud voice service is used.
