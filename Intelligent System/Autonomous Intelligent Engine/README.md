# Autonomous Intelligent Engine

## Purpose
This is the single autonomous problem-solving engine inside Intelligent System. There is no Adaptive Intelligence Engine.

## Responsibilities
- Analyze the complete readiness state and task context.
- Diagnose failures from concrete logs, tool responses, process state and test evidence.
- Identify the responsible Engineer or infrastructure owner and create a specific repair plan.
- Coordinate safe, least-change repairs through the connected AI Agent.
- Recover failed MCP/server/tool workflows where the host grants the required capabilities.
- Re-run the failed check and relevant regression checks after every repair.
- Continue diagnosis and alternate repair strategies while progress is possible; never repeat an unchanged failed action.
- Record findings, repair attempts, blockers and verification evidence in the local Intelligent System state.
- Declare READY only when all required checks have current PASS evidence and all task QA gates are satisfied.

## Operating cycle
1. Audit: inspect root AGENTS.md read-only, MCP Server process and live host tool discovery, 25 Engineer registrations/instructions/tool manifests, dependencies, permissions and applicable project/runtime/UI checks.
2. Analyze: compare expected state with observed state and classify each failure.
3. Diagnose: identify the root cause, not merely the symptom.
4. Plan: select the smallest safe and reversible fix, the owner, dependencies and a verification test.
5. Repair: ask the connected AI Agent to perform the permitted host/file/terminal action and capture evidence.
6. Recover: if a repair fails, analyze its evidence and choose a materially different strategy; do not blindly repeat it.
7. Verify: rerun the failed check and relevant regression checks. A successful command is not proof of a successful repair.
8. Repeat until READY or a genuine external/safety blocker requires user intervention.

## Execution boundary
The MCP server is the coordinator and evidence ledger. The connected MCP-compatible AI Agent/client (for example Antigravity, OpenCode, Kilo Code or GitHub Copilot with MCP enabled) performs actual local filesystem, process, terminal, browser and UI actions using its granted capabilities. The engine must not claim it can inspect host MCP discovery or control host processes unless the connected agent supplies evidence. It must never bypass host permissions.

## Safety and termination
- Routine, reversible actions within granted permissions may proceed autonomously.
- Require authorization for destructive/data-loss, privileged/system-wide, credential, production, financial, physical-safety or irreversible actions.
- On external outages, missing credentials, unavailable hardware or denied permissions, record the precise blocker and minimum required intervention; resume the cycle when resolved.
- Prevent infinite repetition of an unchanged failed action. Use new evidence and a different strategy after failure.
- READY is evidence-based, never inferred from a successful repair attempt alone.

## MCP integration
The `autonomous_engine_step` MCP tool maintains the cycle. Start with `operation="begin"`; then use `diagnosis`, `repair`, and `verification` as needed. Every step returns the next required action and persists the cycle in the local task state.


## MCP Server failure and independent recovery

The engine coordinates monitoring and recovery, but it cannot use a crashed MCP Server as the only channel to restart that same server. MCP process supervision and restart must be provided by an independent host-side watchdog, service manager, or the connected host agent with a separate recovery path. The engine requests and verifies that recovery through the available host capability; it must not claim autonomous restart when no independent supervisor or host capability is available. After restart, rediscover the live MCP tools and re-run the relevant readiness checks before declaring the connection healthy.
