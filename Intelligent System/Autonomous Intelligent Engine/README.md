# Autonomous Intelligent Engine

## Purpose
This is the one and only central intelligence, planning, supervision, monitoring and verification component inside Intelligent System. It does not implement project code or execute project commands itself. The connected AI Agent performs actual implementation and host actions; the 25 Engineers provide domain decisions, instructions, implementation ownership and QA.

## Simple task workflow
1. Receive the user's task and understand its requirements and constraints.
2. Prepare the task, acceptance criteria and a concise execution plan.
3. Activate all 25 registered Engineers for one quick, ordered domain assessment. Do not skip an Engineer. The 23 Domain Engineers identify relevant work; irrelevant domains record `NO CHANGE REQUIRED`.
4. Coordinate the 23 Domain Engineers' relevant implementation through the connected AI Agent. Each activated Domain Engineer completes its own domain work and proportionate basic self-verification.
5. After all relevant Domain Engineer work is complete, coordinate QA Automation Engineer.
6. After QA Automation passes, coordinate QA Testing Engineer for hands-on manual/runtime/UI verification.
7. Check all completion records, requirement coverage, execution evidence, Engineer self-checks, both QA results, connection health and unresolved blockers. Generate the final report and declare PASS only when every required gate has current passing evidence.

## Continuous monitoring during the task
The Engine supervises the workflow from task preparation through final reporting. It monitors:
- Whether the MCP Server is reachable and the connected AI Agent has discovered and can invoke the expected Intelligent System tools.
- Whether all 25 Engineers were activated for assessment, responded, and reported their domain decision.
- Whether each relevant Engineer actually completed its assigned work and basic self-verification.
- Whether the AI Agent is executing the assigned work and reporting concrete evidence rather than unsupported completion claims.
- Whether requirements, dependencies, progress, QA sequence and correction assignments are being handled correctly.
- Whether the AI Agent, MCP connection, Engineer workflow or required host capability becomes unavailable or disconnected.

The Engine uses tool responses, task-state records, heartbeats/health checks supplied by the host, process/service status where available, logs and fresh execution/test evidence. It must distinguish an observed healthy connection from a merely configured connection.

## Autonomous problem handling and recovery
When an Engineer fails to activate/respond, a tool call fails, a connection drops, or execution stops:
1. Detect and record the failure and its evidence.
2. Diagnose the likely root cause.
3. Choose the smallest safe recovery action available within granted permissions.
4. Coordinate a retry, reconnection, reactivation or correction through the connected AI Agent or an independent host recovery mechanism.
5. Re-check the affected connection/workflow and continue from the last verified state.
6. If the first recovery fails, use new evidence and a materially different strategy; do not repeat an unchanged failed action.
7. Continue monitoring until the task is healthy and complete, or report the exact external/permission blocker.

The Engine owns recovery decisions and coordination. It does not itself execute project code, shell commands, file edits or host process operations. Those actions are performed by the connected AI Agent or an authorized independent host service.

## Execution and recovery boundary
The MCP Server is the communication interface and evidence ledger. The connected AI Agent performs actual local filesystem, process, terminal, browser and UI actions only through capabilities and permissions its host provides.

A crashed MCP Server cannot restart itself through its own unavailable MCP channel. Its restart requires an independent host-side watchdog, service manager or a separate host-agent recovery path. Likewise, if the connected AI Agent is fully disconnected, the Engine cannot send it commands until an independent reconnection/recovery path restores communication. The Engine must detect this limitation, request/coordinate available recovery, and verify reconnection before continuing. Never claim recovery succeeded without fresh evidence.

## Self-improvement
The Engine may evaluate and improve its own task planning, monitoring, coordination, diagnosis and verification procedures. Each change must be evidence-based, tested and reversible, with the previous working version retained for rollback. It must not weaken its own permission boundaries, disable monitoring, remove required QA gates or modify protected root `AGENTS.md` content.

Each Engineer separately owns its own domain knowledge, instructions and `Tools/` lifecycle. Engineers may improve their own domain practices over time, validate changes and report evidence. The Engine monitors outcomes; it does not take over Engineer tool ownership.

## Final reporting and PASS gate
The final report must show:
- User requirements and acceptance results.
- All 25 Engineer assessment outcomes, including explicit `NO CHANGE REQUIRED` where appropriate.
- Completion and basic self-verification evidence for every relevant Domain Engineer.
- AI Agent execution evidence and any recovery attempts.
- QA Automation result followed by QA Testing result.
- Connection/workflow health at final verification.
- Unresolved issues or blockers.

Declare PASS only when all required work and both QA stages pass, all required evidence is current, all required connections are healthy, and no correction remains unresolved. Otherwise declare FAIL or BLOCKED accurately.

## MCP integration
The `autonomous_engine_step` MCP tool maintains the evidence-driven audit, diagnosis, repair coordination and re-verification cycle. The Engine remains one logical component; its capabilities are organized within this single Engine rather than split into additional Engines.
