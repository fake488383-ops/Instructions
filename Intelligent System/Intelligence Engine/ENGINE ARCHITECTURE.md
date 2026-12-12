# Autonomous Intelligent Engine — Capability Architecture

## 1. Architectural rule

The Intelligent System contains exactly one central Engine: `Autonomous Intelligent Engine`. The capabilities below are modules of that one Engine, not separate Engines, agents or independent authorities.

The Engine reasons, plans, activates and coordinates, monitors, diagnoses, chooses recovery, verifies and reports. The connected AI Agent performs actual project implementation and permitted host actions. The MCP Server is a transport/API adapter: it registers tools, validates inputs, exposes registry/instruction data and stores submitted evidence/events. It must not independently decide workflow progression, recovery, QA gates or final status. The Engine must never claim that it directly edited files, ran commands or controlled a disconnected host unless an authorized execution component supplied verifiable evidence.

## 2. Capability map

| Capability | Responsibility | Required output |
|---|---|---|
| Task Understanding | Parse the request, constraints, scope, risks and expected outcome. | Normalized task and constraints |
| Reasoning and Decisions | Compare viable approaches, dependencies, trade-offs and safe decisions. | Decision with rationale |
| Planning and Requirements | Break work into ordered, trackable steps and acceptance criteria. | Execution plan and requirement checklist |
| Engineer Coordination | Activate all 25 Engineers in the canonical order; track each assessment and route domain work. | 25 assessment outcomes and ownership map |
| Agent and MCP Supervision | Observe tool discovery, invocation results, connection health and evidence freshness. | Connection/availability state |
| Execution Monitoring | Track progress, dependencies, timeouts, reported actions and actual evidence. | Live task state and event history |
| Failure Diagnosis | Classify errors, identify likely causes and distinguish local faults from external blockers. | Diagnosis and supporting evidence |
| Recovery Coordination | Select safe retries, reconnection, reactivation, correction or rollback paths. | Recovery action and result |
| Learning and Knowledge | Preserve validated task lessons, recurring failure patterns and useful domain knowledge. | Versioned, traceable knowledge |
| Self-Improvement | Improve planning, monitoring, diagnosis and verification procedures using tested changes. | Tested improvement with rollback point |
| Security and Governance | Enforce permissions, protected paths, approval boundaries and auditability. | Policy decision and audit record |
| Verification and Reporting | Trace requirements to evidence, enforce QA order and produce the final declaration. | PASS / FAIL / BLOCKED report |

## 3. Canonical task lifecycle

1. Understand the user request and constraints.
2. Prepare requirements, acceptance criteria, dependencies and a concise plan.
3. Activate all 25 Engineers in the canonical order for one quick domain assessment. Record a result for every Engineer; irrelevant domains explicitly record `NO CHANGE REQUIRED`.
4. Coordinate relevant work across the 23 Domain Engineers. Each owner implements only its own domain through the connected AI Agent and performs proportionate basic self-verification.
5. Run QA Automation Engineer after Domain Engineer work is complete.
6. Run QA Testing Engineer after QA Automation Engineer completes.
7. Verify requirement coverage, implementation evidence, all Engineer outcomes, both QA results, connection health and unresolved blockers.
8. Declare PASS only when every required gate has fresh passing evidence. Otherwise declare FAIL or BLOCKED with the exact reason.

The Engine monitors this lifecycle continuously. On failure, it diagnoses and retries only the failed path, then resumes from the last verified state. It must not restart the entire workflow without a reason.

## 4. Recovery boundary

The Engine can coordinate recovery only through a functioning connection or an independent recovery channel. If the MCP Server itself is down, it cannot restart itself through that unavailable server. If the AI Agent is fully disconnected, the Engine cannot command it through the lost connection. An independent host-side watchdog, service manager or separate recovery mechanism must restore the channel; the Engine then verifies recovery before continuing.

Never treat configuration as proof of a live connection. Never claim a recovery, command, test or host action succeeded without fresh evidence.

## 5. Recommended internal file structure

This is the target modular structure. Before adding a module, inspect the repository and reuse or extend an existing implementation when it already owns the responsibility. Do not create empty placeholder files, duplicate managers or multiple competing sources of truth.

```text
Autonomous Intelligent Engine/
├── README.md
├── ENGINE ARCHITECTURE.md
├── ENGINE POLICY.md
├── ENGINE CONFIGURATION.json
├── Core/
│   ├── engine.py
│   ├── task_manager.py
│   ├── reasoning.py
│   ├── decision_manager.py
│   ├── planner.py
│   ├── requirement_tracker.py
│   └── state_manager.py
├── Coordination/
│   ├── engineer_coordinator.py
│   ├── agent_coordinator.py
│   └── mcp_coordinator.py
├── Monitoring/
│   ├── health_monitor.py
│   ├── execution_monitor.py
│   └── event_monitor.py
├── Recovery/
│   ├── failure_diagnostics.py
│   ├── recovery_coordinator.py
│   └── recovery_verifier.py
├── Knowledge/
│   ├── memory_manager.py
│   ├── experience_learner.py
│   └── knowledge_manager.py
├── Improvement/
│   ├── improvement_analyzer.py
│   ├── change_validator.py
│   └── version_manager.py
├── Governance/
│   ├── permission_policy.py
│   └── audit_logger.py
├── Verification/
│   ├── evidence_verifier.py
│   ├── qa_gate.py
│   └── final_reporter.py
└── Tests/
    ├── test_workflow.py
    ├── test_monitoring.py
    ├── test_recovery.py
    └── test_improvement.py
```

### Module ownership

- `Core/`: single Engine entry point, task context, reasoning, planning, requirement tracking and the authoritative Engine task state.
- `Coordination/`: Engine-owned workflow decisions and coordination with the 25 Engineers and connected AI Agent, using the MCP interface only for transport and evidence exchange. It does not execute host actions itself.
- `Monitoring/`: Engine-owned interpretation of health signals, event history, progress, timeouts and evidence freshness. The MCP journal only stores submitted records.
- `Recovery/`: diagnosis, safe recovery selection/coordination and post-recovery verification.
- `Knowledge/`: validated memory and reusable lessons. Store only useful, traceable information; do not turn memory into an unbounded log.
- `Improvement/`: controlled improvement proposals, tests, versioning and rollback.
- `Governance/`: permission boundaries, protected resources and audit trail.
- `Verification/`: Engine-owned requirement-to-evidence checks, QA sequence enforcement and final reporting. The MCP API may validate input shape and return stored records but does not decide the verdict.
- `Tests/`: automated tests for Engine behavior and safety-critical lifecycle rules.

Runtime state, logs, reports and backups should be stored in dedicated data locations defined by configuration, not mixed with source modules. Avoid committing volatile runtime state or generated logs unless explicitly required.

## 6. Data and state principles

- Keep one authoritative task state owned by the Engine and one canonical Engineer registry. MCP-side task snapshots/events are transport evidence only and must never become a competing authority or independently drive workflow decisions.
- Store task IDs, current lifecycle stage, per-Engineer status, requirement IDs, evidence references, recovery attempts and timestamps.
- Separate durable validated knowledge from transient task state, logs and generated reports.
- Make state updates atomic where practical and recover safely from interrupted writes.
- Mark evidence with its source, timestamp, scope and the code/environment version it verifies. Invalidate stale evidence when relevant inputs change.
- Do not store credentials, access tokens or unnecessary personal data in task memory, logs or reports.

## 7. Self-improvement safeguards

The Engine may improve only its own planning, coordination, monitoring, diagnosis and verification methods. An improvement must have a clear problem statement, evidence, bounded change, automated tests, before/after result and rollback path. It must not weaken permissions, remove the 25-Engineer assessment, bypass either QA gate, disable monitoring or alter protected root `AGENTS.md`.

Each Engineer independently owns its own domain instructions and `Tools/` lifecycle. The Engine monitors results but does not become a central tool manager.

## 8. Implementation order

Build and verify incrementally:

1. **Core lifecycle:** task state, requirements, planner and canonical workflow.
2. **Coordination and monitoring:** all-25 tracking, Agent/MCP health, evidence and progress.
3. **Recovery:** diagnosis, bounded retries, reconnection coordination and re-verification.
4. **Verification and reporting:** QA gates, requirement traceability and truthful final status.
5. **Knowledge and controlled improvement:** validated lessons, tested improvements and rollback.

Do not create all proposed files in advance. Add a module only when its responsibility is clear, its interface is defined and it can be tested. Keep the Engine understandable, modular and maintainable.
