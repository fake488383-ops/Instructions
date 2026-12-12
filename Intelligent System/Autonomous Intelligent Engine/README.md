# Autonomous Intelligent Engine

## Purpose

The `Autonomous Intelligent Engine` is the single workflow authority inside Intelligent System. It owns task planning, the ordered 25-Engineer assessment, coordination, monitoring, failure diagnosis, recovery coordination, evidence verification, knowledge and final reporting. Its modules are capabilities of one Engine, not separate Engines.

The Engine does not edit project files, run host commands or control applications itself. A connected host integration must supply the `AgentAdapter` defined in `Coordination/coordinator.py`; that adapter delegates actual implementation and permitted host actions to the connected AI Agent. No adapter or disconnected Agent means BLOCKED, never simulated success. The MCP Server remains a transport and evidence interface, not a second decision-making Engine.

## Implemented module layout

- `Core/`: Engine runtime, task lifecycle and transactional SQLite state.
- `Coordination/`: canonical 25-Engineer registry and Agent adapter contract.
- `Monitoring/`: connection health and task progress snapshots.
- `Recovery/`: bounded recovery attempts with fresh health verification.
- `Knowledge/`: explicit, validated lessons stored separately from task state.
- `Improvement/`: evidence-backed proposals, test and approval gates; no automatic self-modification.
- `Governance/`: protected-path and high-impact-action policy checks.
- `Verification/`: all-25 assessment, domain self-test and ordered QA evidence gates.
- `Tests/`: automated unit tests for the Engine lifecycle and safety gates.

Configuration is in `ENGINE CONFIGURATION.json`; policy is in `ENGINE POLICY.md`. Runtime SQLite state is created under `Runtime/` and must not be committed.

## Local core checks

Run from this directory with Python 3.11 or newer:

```powershell
python engine.py --self-check
python -m unittest discover -s Tests -v
```

The self-check initializes the local SQLite state store only. The unit tests use a fake in-memory Agent adapter to test the Engine contract; they do not prove a real host Agent or MCP connection.

## Agent integration contract

The host integration must provide these methods:

- `health()`: return a fresh `{"healthy": true}` only while the Agent can accept work.
- `assess(name, task)`: obtain the Engineer's domain assessment. Return `RELEVANT`, `WORK_REQUIRED`, `NO CHANGE REQUIRED` or `BLOCKED`.
- `execute_domain(name, task)`: delegate that Engineer's scoped implementation and return status plus basic self-test evidence.
- `qa_automation(task)`: run the independent automated QA stage and return status/evidence.
- `qa_testing(task)`: run the manual/runtime QA stage after automation and return status/evidence.
- `recover(failure)`: request recovery through an independent permitted channel and report whether it was restored.

The adapter must not fabricate evidence. It must preserve Engineer ownership, permissions, protected files and QA order. MCP tool availability alone is not proof that the host Agent is connected or can execute the requested action.

## Current readiness boundary

The Engine core and module interfaces are implemented, but a real host-specific `AgentAdapter` has not yet been connected or exercised against the local Agent/MCP runtime. Therefore this commit is an executable Engine core baseline, **not a claim that the complete local Intelligent System is production-ready**. End-to-end host integration, live connection recovery, real application/UI QA and local runtime verification remain required before declaring overall READY.
