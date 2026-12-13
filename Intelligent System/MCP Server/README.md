# Intelligent System — MCP Server

## Purpose

This folder contains the MCP communication adapter for Intelligent System. It owns the MCP stdio entry point, tool registration, protocol-level input validation, configuration, dependencies and the local evidence/event journal. The configured host for this project is Kilo Code. Kilo Code connects as the MCP client and performs host actions; the Engine and server do not add a second agent or adapter layer.

The Intelligence Engine is the sole owner of task intelligence and workflow authority. It analyzes, decides, plans, activates and coordinates Engineers, monitors execution, diagnoses failures, chooses recovery actions, verifies evidence and determines the final result. The connected AI Agent performs permitted project and host actions. The MCP Server only transports tool requests/results, validates protocol inputs, exposes read interfaces and records submitted evidence/events; it does not make workflow decisions.

## Folder contents

- `server.py` — MCP server entry point, 25-Engineer registry, readiness checks, workflow tools and the evidence-driven autonomous-cycle interface.
- `intelligent_system.config.json` — MCP transport, entrypoint, expected tool contract and system workflow policy.
- `requirements.txt` — Python dependencies required by the MCP server.
- `README.md` — setup, connection, responsibilities and verification guidance.
- `.intelligent_system_state.json` — generated local workflow state at runtime; do not commit private state or credentials.

## Responsibility boundaries

### MCP Server

- Starts the Intelligent System MCP service using stdio.
- Registers and exposes the Intelligent System MCP tools.
- Accepts and validates MCP tool calls from the connected AI Agent.
- Exposes the canonical 25-Engineer registry, instructions and read-only readiness facts.
- Records Engine-submitted decisions, Engineer/QA results, execution evidence and event history without independently choosing the next workflow action.
- Returns stored records to the Engine for interpretation; it does not own planning, activation policy, monitoring strategy, diagnosis, recovery decisions, QA sequencing decisions or the final PASS/FAIL/BLOCKED judgment.
- Does not execute host actions or grant permissions to the connected AI Agent.

### Intelligence Engine

The `Intelligence Engine/` is the sole owner of system-level analysis, planning, Engineer activation and coordination, monitoring strategy, diagnosis, repair planning, recovery decisions, evidence interpretation, QA gate enforcement and final reporting. It uses the MCP Server only as its communication and evidence interface. Recovery of a crashed MCP Server requires an independent host-side watchdog, service manager or separate host-agent recovery path; a failed server cannot restart itself through its own unavailable MCP channel.

### Connected AI Agent

The connected MCP-compatible AI agent/client performs actual local filesystem, terminal, process, browser and UI actions using its granted capabilities. The engine coordinates and verifies; the agent executes permitted host actions.

## Local installation

The canonical repository is `fake488383-ops/Instructions`. Sync the Intelligent System folder into:

`C:\Users\Um_Er\Documents\Projects\Agentic_AI\Intelligent System\`

From PowerShell at the local project root:

```powershell
python -m pip install -r "Intelligent System/MCP Server/requirements.txt"
```

## Connect Kilo Code directly

Use the Kilo Code MCP configuration file already established for this project. Keep the stdio server entry in Kilo Code's configuration and reload its MCP connection after changes.

Example stdio server entry using a JSONC-style client configuration (illustrative only; adapt the syntax, key names and placement to the chosen client's documented MCP configuration; preserve its existing settings):

```jsonc
{
  "mcp": {
    "servers": {
      "intelligent-system": {
        "type": "stdio",
        "command": "python",
        "args": ["C:/Users/Um_Er/Documents/Projects/Agentic_AI/Intelligent System/MCP Server/server.py"],
        "env": {
          "AGENTIX_FRAMEWORK_ROOT": "C:/Users/Um_Er/Documents/Projects/Agentic_AI"
        },
        "enabled": true
      }
    }
  }
}
```

After saving, reload/restart that AI agent's MCP connection and confirm it discovers the Intelligent System tool list. Kilo Code is the project's direct MCP client. The server exposes the workflow API; Kilo Code invokes it and executes the returned work packages.

The stdio server process is normally started and supervised by the connected MCP host when it opens the configured server connection. A separate always-on background process or independent auto-start service is not required for the normal stdio workflow; verify host-managed startup by reconnecting and invoking the live tools.

See `UNIVERSAL_MCP_AGENT_COMPATIBILITY.md` for the Kilo Code connection contract and client setup requirements.

## MCP tool contract

The server exposes 18 tools. `generate_final_report` assembles recorded evidence and gate facts; the Intelligence Engine must submit `engine_final_status` explicitly. The MCP layer rejects `PASS` if a required evidence gate is not satisfied. The server does not independently decide the final result.



- `system_status`
- `get_system_capabilities`
- `run_self_check`
- `verify_readiness`
- `autonomous_engine_step`
- `list_engineers`
- `get_engineer_instructions`
- `start_task`
- `record_execution`
- `report_engineer_work`
- `assign_engineer_correction`
- `record_automation_qa`
- `record_manual_qa`
- `get_workflow_status`
- `generate_final_report`
- `record_readiness_audit`\n- `plan_work_packages`\n- `get_ready_work_batch`

The count refers only to this Intelligent System MCP server. Tools exposed by other connected MCP servers are separate. The connected host must compare its live discovery against the exact 18-name contract in `intelligent_system.config.json`.

## Readiness and verification boundary

`verify_readiness` and `run_self_check` verify server-side configuration, the exact 25 Engineer folders, instructions, Tools directories/manifests and shared workflow. They do not prove that the selected AI agent has discovered the tools, that the local project builds, or that an application UI/runtime works. The connected AI Agent must perform and report those host-side checks with fresh evidence.

## State and privacy

The MCP-side `.intelligent_system_state.json` is a local event/evidence journal and compatibility snapshot, not an independent workflow brain. The Engine remains the sole authority for interpreting task state and deciding what happens next. Keep credentials and unnecessary personal data out of the journal; keep generated state and temporary files out of version control. A future Engine runtime migration must preserve one authoritative task-state owner rather than creating a second competing state store.

## Engineer-owned tools

All 25 Engineers, including both QA Engineers, own their own `Tools/` directory and `manifest.json`. Each Engineer independently selects, installs, configures, verifies, updates, replaces, inventories and removes its tools within its permitted Tools directory or a project-local environment. There is no central Tool Manager and no fixed tool-count limit. The MCP Server records and coordinates workflow; it does not manage Engineers' tool lifecycles.


## Evidence-backed readiness audit

The connected Agent must perform real host probes and submit their complete results through `record_readiness_audit`. A PASS requires live evidence for MCP server connection, exact MCP tool discovery, successful MCP tool invocation, Agent health, the exact Engineer registry, readiness responses from all 25 registered Engineers (23 Domain Engineers plus both QA roles), both QA tool environments, project structure/read/write and terminal/process execution. GUI interaction and Debug/Release build/launch checks are additionally required when applicable.

The MCP Server stores the submitted audit; it cannot independently inspect the host Agent's private runtime or perform the probes itself. A configuration entry, tool manifest, folder, installer script or successful CI run is not proof of local readiness. The server's `system_status.status` describes only the server-side baseline; use `overall_readiness` for the most recently recorded host audit. Until a fresh evidence-backed audit passes, overall readiness remains `NOT_VERIFIED` or `NOT_READY`.

The Engine diagnoses readiness failures and returns safe repair/work instructions through MCP. Kilo Code performs those actions inside the user's explicitly pre-authorized scope without repeated routine prompts, then repeats failed probes. A policy cannot grant host permissions or bypass OS/client controls. If one permission is genuinely missing, attempt any already-authorized recovery path and continue unaffected checks; mark only the affected operation blocked if no permitted path exists. If the MCP connection is down, use Kilo Code's supported reconnect/reload controls and verify a fresh tool invocation before resuming.
