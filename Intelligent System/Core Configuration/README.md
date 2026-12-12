# Intelligent System — MCP Core Configuration

## Purpose
This agent-neutral MCP server coordinates the Intelligent System engineering workflow. Kilo Code is the first host, but any compatible MCP stdio agent can connect. The connected AI Agent executes project changes and host actions; Intelligent System plans, coordinates, monitors, records evidence and reports.

## Repository layout
- `server.py` — MCP server, canonical 25-Engineer registry, readiness audit, autonomous recovery-cycle tool and workflow tools.
- `../Autonomous Intelligent Engine/README.md` — autonomous analyze/diagnose/plan/repair/recover/re-verify operating contract.
- `intelligent_system.config.json` — operating policy.
- `requirements.txt` — Python dependency.
- `../Engineer Team/*/INSTRUCTIONS.md` — 25 domain instruction sets.
- `../Engineer Team/ENGINEERING WORKFLOW.md` — mandatory shared self-testing, handoff, direct QA correction and monitoring policy.

## Required operating model
1. Before development, run `verify_readiness` in read-only mode, then start `autonomous_engine_step(operation='begin')` for the full host-assisted audit/repair cycle. It checks the canonical 25-Engineer registry, configuration, instructions, tool folders/manifests and server-side readiness; it does not edit project files.
2. Read root `AGENTS.md` without modifying protected sections or the Final Task Table, then read `ENGINEERING WORKFLOW.md` and all 25 Engineer instructions.
3. All 25 Engineers perform one quick, one-pass domain assessment for every task. Only relevant Engineers implement; relevant Domain Engineers work in dependency order or safe parallel and self-verify before handoff.
4. QA Automation Engineer performs automated testing, then QA Testing Engineer performs hands-on manual/runtime testing.
5. QA may directly assign ordinary defects to the responsible Engineer with `assign_engineer_correction`. Every assignment is centrally recorded and monitored.
6. The Engineer fixes, self-tests and reports via `report_engineer_work`; QA re-tests. Escalate cross-domain, unclear ownership and high-risk issues to Intelligent System.
7. Final PASS requires execution evidence, every activated Domain Engineer self-test PASS, both QA stages PASS, and no unresolved corrections.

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

## Autonomous Intelligent Engine

The single `Autonomous Intelligent Engine/` component owns analyze, diagnose, repair planning, recovery, retry strategy and evidence-gated re-verification. It is not an Adaptive Intelligence Engine. Use `autonomous_engine_step` to persist each cycle transition. After a failed repair, diagnose from new evidence and choose a materially different strategy; never loop the same failed action. Continue while safe progress is possible. Stop only at evidence-backed READY or a genuine external/safety blocker requiring user action. The MCP server coordinates and records; Kilo Code/connected AI Agent performs actual host actions within granted permissions.

## MCP tools
- `system_status`, `get_system_capabilities`, `run_self_check`, `verify_readiness`
- `list_engineers`, `get_engineer_instructions`, `start_task`
- `record_execution`, `report_engineer_work`
- `assign_engineer_correction` — direct QA-to-owner correction fast path, centrally recorded
- `record_automation_qa`, `record_manual_qa`
- `get_workflow_status`, `generate_final_report`

This Intelligent System MCP server exposes **15 tools**. A Kilo Code screen showing **27 discovered tools** may include tools from other connected MCP servers; it is not the Engineer count and must not be treated as this server's tool count. `verify_readiness` returns the exact 14-name contract for the connected AI Agent to compare against its live MCP tool discovery.

## Verification boundary
`verify_readiness` is read-only and verifies exactly 25 registered Engineer folders (23 Domain + 2 QA), each instruction file, each Tools directory and each valid manifest, configuration and shared workflow. Calling it confirms this MCP server is reachable. The connected AI Agent must compare the actual host-discovered Intelligent System tool names against the expected 14; the server cannot inspect Kilo Code's aggregate tools from other MCP servers, host permissions, project build or UI behavior. Report those host-side checks separately and never claim they passed without evidence.

## State and privacy
Workflow state is local in `.intelligent_system_state.json` beside this config by default. Do not store credentials or unnecessary personal data.

## Engineer-owned tools
All 25 Engineers, including both QA Engineers, have their own `Tools/` directory and `manifest.json`. Each Engineer independently decides which tools its task requires and owns discovery, selection, installation, configuration, verification, updates, replacement, inventory and removal. There is no central Tool Manager, no shared tool lifecycle engine and no fixed tool-count limit.

Install dependencies inside the owning Engineer's `Tools/` directory or an appropriate project-local environment, using the package manager or installer suitable for the actual technology and host. Reuse verified tools where possible. Do not modify another Engineer's tools, perform privileged/system-wide installation, or bypass host security and permission boundaries. Keep each Engineer's manifest and runtime inventory current; record versions and verification evidence. Intelligent System coordinates and monitors work but does not choose or manage Engineers' tools.
