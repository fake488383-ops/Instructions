# Intelligent System — MCP Core Configuration

## Purpose

This directory contains the agent-neutral MCP entry point for Intelligent System. Kilo Code is the first configured host, but any AI agent that supports MCP over local stdio can connect using the same server.

The connected AI Agent performs implementation through its own granted editor, terminal, filesystem, and UI capabilities. Intelligent System coordinates task intake, Engineer guidance, workflow state, QA evidence, and final reporting. The MCP server must never claim that it performed host actions that the connected agent did not actually execute.

## Repository layout

- \`server.py\` — MCP stdio server and workflow tools.
- \`intelligent_system.config.json\` — machine-readable operating policy.
- \`requirements.txt\` — Python dependency.
- \`../Engineer Team/*/INSTRUCTIONS.md\` — domain ownership instructions.

## Local installation

The GitHub repository \`fake488383-ops/Instructions\` stores the canonical instructions. The local project that Kilo Code works in is:

\`C:\Users\Um_Er\Documents\Projects\Agentic_AI\`

The Intelligent System folder from this repository must be present in that local project at:

\`C:\Users\Um_Er\Documents\Projects\Agentic_AI\Intelligent System\`

Do not point Kilo Code at a GitHub URL as a stdio command. MCP stdio starts a local process on the user's machine.

From PowerShell, in the local project:

\`\`\`powershell
python -m pip install -r "Intelligent System/Core Configuration/requirements.txt"
\`\`\`

## Kilo Code host configuration

Kilo Code global MCP configuration file:

\`C:\Users\Um_Er\.config\kilo\kilo.jsonc\`

Merge this server entry into the existing \`mcp.servers\` object. Preserve all other settings and existing servers:

\`\`\`jsonc
{
  "mcp": {
    "servers": {
      "intelligent-system": {
        "type": "stdio",
        "command": "python",
        "args": [
          "C:/Users/Um_Er/Documents/Projects/Agentic_AI/Intelligent System/Core Configuration/server.py"
        ],
        "env": {
          "AGENTIX_FRAMEWORK_ROOT": "C:/Users/Um_Er/Documents/Projects/Agentic_AI"
        },
        "enabled": true
      }
    }
  }
}
\`\`\`

If \`mcp.servers\` already exists, add only the \`intelligent-system\` entry inside it; do not replace the complete configuration file. Restart/reload Kilo Code's MCP connections after saving.

## MCP tools

- \`system_status\` — server and local directory status.
- \`get_system_capabilities\` — available workflow and host boundaries.
- \`run_self_check\` — bounded server-side checks; not a substitute for host verification.
- \`list_engineers\` — discover Engineer instruction folders.
- \`get_engineer_instructions\` — retrieve a domain's instructions.
- \`start_task\` — register a user task and return the coordination sequence.
- \`record_execution\` — record actual connected-agent execution evidence.
- \`record_automation_qa\` — record QA Automation results.
- \`record_manual_qa\` — record QA Testing results.
- \`get_workflow_status\` — inspect task state.
- \`generate_final_report\` — produce an evidence-based final status.

## Required workflow

1. Connected agent reads root \`AGENTS.md\` and relevant Engineer instructions.
2. Agent calls \`system_status\`, \`get_system_capabilities\`, and \`run_self_check\`.
3. Agent registers the request with \`start_task\`.
4. Agent plans and performs implementation using its own host capabilities; records real execution evidence.
5. QA Automation Engineer performs appropriate automated verification and records its results.
6. QA Testing Engineer performs appropriate hands-on/runtime verification and records its results.
7. Agent calls \`generate_final_report\`. PASS is allowed only when execution and both QA stages have recorded PASS evidence.

## Verification boundary

A server-side self-check cannot prove that Kilo Code has connected, that the host can access the local project, that terminal/UI permissions work, or that the application builds and runs. The connected agent must perform a live MCP tool discovery/invocation, host capability checks, and project-specific readiness tests. Report BLOCKED or NOT VERIFIED when evidence is absent.

## State and privacy

Workflow state is stored locally in \`.intelligent_system_state.json\` beside this configuration by default. It is not automatically uploaded. Do not store credentials, API keys, passwords, or unnecessary personal data in task records.