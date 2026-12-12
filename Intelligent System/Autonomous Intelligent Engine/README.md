# Autonomous Intelligent Engine

## Purpose

The `Autonomous Intelligent Engine` is the one and only central intelligence and coordination component inside Intelligent System. Its job is to understand tasks, reason, plan, coordinate the 25 Engineers and connected AI Agent, monitor progress, diagnose failures, coordinate recovery, verify evidence and produce the final report.

It does not implement project code or execute host commands itself. The connected AI Agent performs actual implementation and permitted filesystem, terminal, process, browser and UI actions. The MCP Server is only the communication/API adapter and evidence journal; it has no independent workflow authority.

## Simple task workflow

1. Understand the user's request, constraints and expected result.
2. Prepare requirements, acceptance criteria and a concise execution plan.
3. Activate all 25 registered Engineers in the canonical order for one quick domain assessment. Do not skip any Engineer. The 23 Domain Engineers identify relevant work; irrelevant domains record `NO CHANGE REQUIRED`.
4. Coordinate relevant implementation through the connected AI Agent. Each Domain Engineer owns only its domain and performs proportionate basic self-verification.
5. After Domain Engineer work is complete, coordinate QA Automation Engineer.
6. After QA Automation completes, coordinate QA Testing Engineer for hands-on manual/runtime/UI verification.
7. Verify requirement coverage, all 25 assessment outcomes, implementation evidence, self-checks, both QA results, connection health and unresolved blockers. Generate the final report.

Declare PASS only when all required work and both QA stages have fresh passing evidence and no required correction remains unresolved. Otherwise declare FAIL or BLOCKED accurately.

## Engine capabilities

The Engine has one coordinated capability architecture:

- **Task understanding and reasoning:** understand intent, constraints, risks, dependencies and possible approaches.
- **Planning and requirement tracking:** create an ordered plan, acceptance criteria and traceable requirements.
- **Engineer coordination:** activate and track all 25 Engineers; coordinate the 23 domain owners and enforce QA order.
- **AI Agent and MCP supervision:** monitor live availability, tool discovery/invocation and communication health.
- **Execution monitoring:** follow progress, dependencies, timeouts, events and actual execution evidence.
- **Diagnosis and recovery coordination:** identify failures, select safe recovery actions, coordinate retries/reconnection/corrections and verify recovery.
- **Knowledge and learning:** preserve validated lessons and reusable failure patterns.
- **Controlled self-improvement:** improve Engine-owned procedures through tests, versioning and rollback.
- **Security and governance:** enforce granted permissions, protected resources and audit records.
- **Verification and reporting:** map requirements to evidence, verify QA gates and report PASS / FAIL / BLOCKED truthfully.

These are modules of one Engine, not separate Engines.

## Continuous monitoring and recovery

The Engine monitors the task from preparation through final reporting. It tracks Engineer activation/responses, AI Agent and MCP availability, assigned work, requirement coverage, dependencies, self-verification, QA sequence, failures and evidence freshness.

When an Engineer does not respond, a tool call fails, a connection drops or execution stops, the Engine records the failure, diagnoses it, coordinates the smallest safe permitted recovery and verifies the affected component. It resumes from the last verified state and retries only the failed path. If a recovery attempt fails, it must use new evidence and a materially different strategy rather than repeating the same failed action.

The Engine uses actual tool results, state records, heartbeats/health checks supplied by the host, logs and fresh test/build evidence. A configured connection is not proof of a live connection, and a self-reported completion is not sufficient proof of execution.

## Execution and recovery boundary

The Engine owns all task/workflow decisions and coordination; the connected AI Agent executes permitted host actions. The MCP Server only transports requests/results, validates API inputs and stores evidence/events. It does not independently plan, activate Engineers, monitor/diagnose, choose recovery actions, enforce workflow progression or decide final status. MCP by itself does not grant filesystem, terminal, process or UI control.

If the MCP Server is crashed, it cannot restart itself through its own unavailable channel. If the AI Agent is fully disconnected, the Engine cannot command it through that lost connection. Recovery requires an independent host-side watchdog, service manager or separate recovery path. The Engine coordinates where possible and verifies reconnection before resuming. Never claim recovery succeeded without fresh evidence.

## Self-improvement

The Engine may improve its own planning, monitoring, coordination, diagnosis and verification procedures. Each improvement must be evidence-based, tested, versioned and reversible. It must not weaken permission boundaries, disable monitoring, bypass the 25-Engineer assessment, remove either QA gate or modify protected root `AGENTS.md`.

Each Engineer separately owns its domain knowledge, instructions and `Tools/` lifecycle. The Engine monitors outcomes; it does not become a central tool manager.

## Architecture and implementation

See [ENGINE ARCHITECTURE.md](ENGINE%20ARCHITECTURE.md) for the capability map, recommended modular file structure, state principles, safeguards and staged implementation order.

The architecture is intentionally incremental: inspect and reuse existing implementations before adding modules. Do not create empty placeholders, duplicate managers or multiple sources of truth. Keep runtime state, logs, reports and backups separate from source code.

## Final reporting

The final report must include user requirements and acceptance results, all 25 Engineer assessment outcomes, relevant Domain Engineer completion/self-check evidence, AI Agent execution evidence, recovery attempts, QA Automation result, QA Testing result, final connection/workflow health and unresolved blockers.

The `autonomous_engine_step` MCP tool is a compatibility API for recording Engine-directed audit, diagnosis, repair and verification events; its operation labels do not make the MCP Server an Engine. The Engine remains the only decision-making component. The MCP-side task snapshot is an evidence journal, not a competing workflow authority. When calling `generate_final_report`, the Engine must provide its own explicit `engine_final_status` (`PASS`, `FAIL` or `BLOCKED`); the MCP layer only returns gate facts and validates that a claimed `PASS` is supported by recorded evidence.
