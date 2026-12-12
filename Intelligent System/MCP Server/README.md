# Intelligent System — MCP Server

## Purpose

This folder contains the complete MCP server component for Intelligent System. It owns the MCP stdio entry point, MCP tool registration, server-side coordination, configuration, dependencies and local workflow state. The server is agent-neutral: it is designed for any AI agent/client that supports the MCP protocol and can connect to a local stdio MCP server. Examples include Antigravity, OpenCode, Kilo Code and GitHub Copilot when MCP support is enabled in the installed version. No single AI agent is required or privileged.

The connected AI Agent executes permitted project and host actions. The MCP Server exposes tools, coordinates requests, records evidence and maintains workflow state. The Autonomous Intelligent Engine is the system's intelligence and recovery coordinator; it is a separate component and does not become part of the MCP server implementation.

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
- Accepts tool calls from the connected AI Agent.
- Coordinates Engineer workflow, task state, evidence, QA results and final reporting.
- Provides server-side readiness checks and the interface used by the Autonomous Intelligent Engine.
- Does not claim to execute arbitrary host actions itself or bypass the connected agent's permissions.

### Autonomous Intelligent Engine

The separate `Autonomous Intelligent Engine/` component owns system-level monitoring strategy, analysis, diagnosis, repair planning, recovery coordination and evidence-based re-verification. It uses the MCP Server while the server is available. Recovery of a crashed MCP Server requires an independent host-side watchdog, service manager or separate host-agent recovery path; a failed server cannot restart itself through its own unavailable MCP channel.

### Connected AI Agent

The connected MCP-compatible AI agent/client (for example Antigravity, OpenCode, Kilo Code or GitHub Copilot with MCP enabled) performs actual local filesystem, terminal, process, browser and UI actions using its granted capabilities. The engine coordinates and verifies; the agent executes permitted host actions.

## Local installation

The canonical repository is `fake488383-ops/Instructions`. Sync the Intelligent System folder into:

`C:\Users\Um_Er\Documents\Projects\Agentic_AI\Intelligent System\`

From PowerShell at the local project root:

```powershell
python -m pip install -r "Intelligent System/MCP Server/requirements.txt"
```

## Connect any MCP-compatible AI agent

There is no single global configuration path. Each MCP-compatible AI agent has its own configuration file and schema; use the MCP setup instructions for the selected client.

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

After saving, reload/restart that AI agent's MCP connection and confirm it discovers the Intelligent System tool list. The server implementation does not depend on Kilo Code-specific APIs.

See `UNIVERSAL_MCP_AGENT_COMPATIBILITY.md` for the agent-neutral connection contract and client setup notes.

## MCP tool contract

The server exposes 15 tools:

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

The count refers only to this Intelligent System MCP server. Tools exposed by other connected MCP servers are separate. The connected host must compare its live discovery against the exact 15-name contract in `intelligent_system.config.json`.

## Readiness and verification boundary

`verify_readiness` and `run_self_check` verify server-side configuration, the exact 25 Engineer folders, instructions, Tools directories/manifests and shared workflow. They do not prove that the selected AI agent has discovered the tools, that the local project builds, or that an application UI/runtime works. The connected AI Agent must perform and report those host-side checks with fresh evidence.

## State and privacy

Workflow state is stored locally in `.intelligent_system_state.json` beside this server by default. Do not store credentials or unnecessary personal data. Keep generated state and temporary files out of version control.

## Engineer-owned tools

All 25 Engineers, including both QA Engineers, own their own `Tools/` directory and `manifest.json`. Each Engineer independently selects, installs, configures, verifies, updates, replaces, inventories and removes its tools within its permitted Tools directory or a project-local environment. There is no central Tool Manager and no fixed tool-count limit. The MCP Server records and coordinates workflow; it does not manage Engineers' tool lifecycles.
