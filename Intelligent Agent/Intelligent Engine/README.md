# Intelligent Engine

Intelligent Engine is the single central coordinator of Intelligent Agent. It owns workflow preparation, task coordination policy, architecture-aware decisions, QA gating, and evidence-based reporting. It does not replace the connected IDE AI Agent as the reasoning and host-execution actor, and it does not turn the MCP Server into a second brain.

## Component boundaries

- **Intelligent Engine:** Coordinates the task lifecycle, keeps system-level decisions consistent, applies QA gates, and evaluates supplied evidence.
- **Connected IDE AI Agent:** Performs contextual reasoning, code editing, commands, builds, tests, and other authorized host-side operations.
- **MCP Server:** Provides the MCP communication gateway, exposed tools, permission checks, workspace operations, task evidence recording, and reporting endpoints.
- **Engineer Team:** Provides domain ownership and specialist assessment. Final QA owners are QA Automation Engineer and QA Testing Engineer.

## Problem ownership

The 25 Engineers solve development-task problems only within their own domains, including coding defects and corrections. They do not troubleshoot or repair Intelligent Agent infrastructure. Intelligent Engine handles system-level and host-side issues such as Engineer activation, dispatch, MCP/Engine communication, workflow and configuration, and coordinates authorized repairs through the connected IDE AI Agent.

## Module map

| File or directory | Current responsibility |
|---|---|
| agent.py | CLI entry point that prepares a workflow request |
| workflow.py | Creates the planning request and describes the next connected-agent step |
| planner.py | Validates the prompt and creates a task identity/request |
| Core/task_manager.py | Creates task IDs and initial task metadata |
| executor.py | Defines the host execution adapter protocol and dispatch boundary |
| architecture_manager.py | Inspects project layout and validates destination containment |
| tool_manager.py | Assesses tool requirements and safe tool-selection policy |
| qa_manager.py | Enforces Engineer self-test evidence before the two final-QA results |
| report_manager.py | Builds a final report from supplied execution, QA, and evidence records |
| config.py | Resolves Core, Engineer Team, MCP Server, and runtime paths |

## Current implementation status

These modules establish boundaries and validation helpers; they do not, by themselves, prove a fully autonomous end-to-end runtime.

- workflow.py currently prepares a planning request; it does not execute an Engineer workflow.
- planner.py records a task request; detailed reasoning and plan refinement are supplied by the connected IDE AI Agent.
- executor.py defines an adapter contract; a live host execution adapter must be configured and verified before dispatch can work.
- qa_manager.py validates evidence supplied for Engineer self-tests and final QA; it does not launch the QA Engineers itself.
- Mandatory initial Follow Agent QA tool bootstrap is directed by Engineer Team policy and executed by the connected IDE AI Agent through permitted host tools; the Engine must not claim the bootstrap occurred without per-tool installation and verification evidence.
- report_manager.py formats supplied evidence; it does not independently verify host execution.
- tool_manager.py provides assessment policy; it is not a separate shared Tool Manager service or a managed tools directory.

## Path and runtime rules

Paths are derived from this directory through config.py:

- AGENT_ROOT: this Intelligent Engine directory.
- SYSTEM_ROOT: parent Intelligent Agent directory.
- REPOSITORY_ROOT: repository root.
- ENGINEER_TEAM_ROOT: Intelligent Agent/Engineer Team/.
- MCP_SERVER_ROOT: Intelligent Agent/MCP Server/.
- Runtime reports and tasks remain under Intelligent Engine/runtime/.

Do not hardcode the old Central Brain path or invent a separate Tool Manager directory. Keep the root AGENTS.md unchanged.

## Verification boundary

A successful import, unit test, MCP tool response, or generated plan is evidence only for that specific check. Do not report live AI-agent connectivity, Engineer execution, final QA, or end-to-end completion unless the corresponding operation has actually run and produced evidence.
