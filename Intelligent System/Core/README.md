# Core Intelligence Modules

This folder is the target home for the 14 modular intelligence components listed below. Existing working implementations currently live in `../capabilities.py` and `../server.py`; migrate them incrementally without breaking MCP tool names or behavior.

## Module migration map

| Module | Responsibility | Current state |
|---|---|---|
| `project_analyzer.py` | Read-only project structure, manifests, dependencies and stack discovery | Existing partial coverage in `../capabilities.py` |
| `architecture_intelligence.py` | Architecture boundaries and file/folder placement assessment | Planned |
| `task_planner.py` | Subtasks, dependencies and acceptance criteria | Existing partial coverage in `../capabilities.py` |
| `autonomous_orchestrator.py` | Agent/Engineer coordination and task handoffs | Existing partial lifecycle coverage in `../server.py` |
| `agent_monitor.py` | Consume real host-side agent events | Planned; requires host event integration |
| `diagnostic_engine.py` | Failure classification and root-cause analysis | Existing partial coverage in `../capabilities.py` |
| `self_healing_engine.py` | Bounded fix/retest coordination through connected agent | Planned |
| `performance_optimizer.py` | Evidence-based benchmark comparison | Planned |
| `memory_engine.py` | Persistent non-secret memory | Existing partial coverage in `../capabilities.py` |
| `tool_manager.py` | Tool inventory and reuse assessment | Existing partial coverage in `../capabilities.py` |
| `verification_engine.py` | Evidence and artifact consistency checks | Existing partial coverage in `../capabilities.py` |
| `self_improvement_engine.py` | Approval-gated improvement proposals | Planned |
| `recovery_manager.py` | Checkpoints and approval-gated rollback preparation | Existing partial coverage in `../capabilities.py` |
| `safety_policy_engine.py` | Permissions, risk and approval policy enforcement | Declarative policy exists in root config |

## Migration rules

- Do not add empty placeholder modules or duplicate existing functions.
- Extract one capability at a time, preserve public MCP contracts, and add tests before switching imports.
- A module is IMPLEMENTED only after it has working code, server/orchestrator wiring, tests and runtime evidence.
- The connected AI agent remains responsible for executing project commands and changing project files.
