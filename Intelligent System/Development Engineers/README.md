# Development Engineers

This folder contains the 14 copied specialist Engineer roles used by the shared MCP Server as its active runtime roster.

## Canonical roster (14)

1. AI-ML Engineer
2. Architecture Engineer
3. Backend Engineer
4. Code Quality Engineer
5. Data Engineer
6. DevOps Engineer
7. Frontend Engineer
8. Performance Engineer
9. QA Automation Engineer
10. QA Testing Engineer
11. Release Engineer
12. Robotics Engineer
13. Security Engineer
14. UI-UX Engineer

Each Engineer folder preserves its source instructions and role resources, including `ENGINEER.md`, `CAPABILITY_PROFILE.json`, and any existing QA-specific scripts, tests, workflows, configuration and documentation.

## Shared execution rules

1. The MCP Server loads Engineer charters and profiles from this folder.
2. The Orchestrator assesses all 14 profiles and selects task-relevant domain Engineers.
3. Architecture Engineer performs the opening discovery/review stage.
4. Selected domain Engineers work in a defined sequence. Each must complete its self-check and evidence-backed handoff before the next stage starts.
5. QA Testing Engineer performs independent manual/product verification.
6. QA Automation Engineer performs automated/integration/regression checks and prepares the testing report from actual results.
7. Governance Engine independently evaluates acceptance, handoffs, defects and required evidence before a task can close.

Both QA roles are mandatory in every prepared task. Irrelevant implementation Engineers are not activated merely to inflate the roster; all 14 are assessed, and only relevant domain roles are selected.

## One MCP connection

Configure only the existing `Intelligent System/MCP Server/server.py` entry in the AI Agent's MCP client. Do not add one MCP server per Engineer. The server reads this folder and exposes the shared registry, planning, orchestration, task ledger, handoffs and quality gates.

## Execution boundary

The Orchestrator does not itself run AI models, create provider subagent sessions, edit project files, run shell commands, build or launch applications. The connected host AI Agent performs those actions using its own documented tools. Native subagents may be used only after live capability verification. Otherwise, run the ordered Engineer stages in the active Agent session and record `same_session` handoffs honestly.

## Source-copy integrity

The original `Engineers Teams/` folder is preserved unchanged as the source copy. When an Engineer charter/profile/resource is intentionally updated, keep the corresponding copy here synchronized and validate both registries. Do not delete or rename either roster.
