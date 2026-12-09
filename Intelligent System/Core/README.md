# Core Intelligence Modules

All 14 target Python modules now have non-empty initial service implementations under this folder and are imported by the MCP gateway. Several functions are exposed as MCP tools; the remaining services are imported and are available for further orchestration wiring. This is an initial modular service layer, not a claim that every advanced capability is complete.

## Module status

| Module | Current implementation | Remaining limitation |
|---|---|---|
| `project_analyzer.py` | Read-only path and manifest discovery; MCP architecture review tool | Deeper source/dependency analysis is not implemented |
| `architecture_intelligence.py` | Basic path heuristics; MCP architecture review tool | No full dependency graph or semantic architecture analysis |
| `task_planner.py` | Dependency ordering and cycle checks; MCP planning tool | No autonomous worker execution |
| `autonomous_orchestrator.py` | Handoff packet helper | Connected agent still executes; broader lifecycle automation pending |
| `agent_monitor.py` | Bounded event recorder; MCP activity tools | Explicit host events only; no background IDE visibility |
| `diagnostic_engine.py` | Deterministic failure-text classification; MCP tool | Root cause still requires evidence and Engineer confirmation |
| `self_healing_engine.py` | Bounded recovery-plan generation | No automatic project edits or test execution |
| `performance_optimizer.py` | Before/after supplied benchmark comparison; MCP tool | Does not collect or run benchmarks |
| `memory_engine.py` | Adapter to existing persistent memory tools; obvious-secret guard | Existing SQLite storage remains implemented in root `capabilities.py` |
| `tool_manager.py` | Inventory quality/limit assessment | No install, update or removal operations |
| `verification_engine.py` | Structured check-record validation | Does not authenticate host output or run tests |
| `self_improvement_engine.py` | Evidence-gated improvement proposal helper | No self-modification; approval required |
| `recovery_manager.py` | Rollback request/approval validation helper | Existing Git checkpoint tools remain in root `capabilities.py`; no rollback execution |
| `safety_policy_engine.py` | Conservative risk screening; MCP policy tool | Host permissions remain authoritative |

## Integration and verification status

- `server.py` imports all 14 modules and exposes module status, architecture review, task planning, activity, diagnosis, benchmark and policy tools.
- Governance modules are loaded from `Governance Engine/` and task review is exposed through MCP.
- Unit, integration, static MCP-contract and security test suites completed successfully in GitHub Actions (run #65).
- In-process MCP server dispatch/activity/result/governance integration passed. Live external stdio handshake, host tool discovery, external event delivery, and Terminal/Problems/Debug Console checks remain NOT VERIFIED.
- Do not mark the system DEVELOPMENT READY until the tests run successfully and the connected host completes live integration checks.

The connected AI agent remains the execution authority for project commands, source edits, test runs and IDE interactions.
