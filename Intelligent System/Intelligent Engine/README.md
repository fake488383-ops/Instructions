# Intelligent Engine

This folder contains the core intelligence and orchestration engine of Intelligent System.

The Intelligent Engine is responsible for understanding tasks, planning and coordinating the fixed Engineer Team, managing execution state, monitoring progress, handling recovery, and enforcing workflow and governance rules. It works with AI Agents through the MCP Server as the single communication interface.

Engine implementation, internal modules, configuration, tests, and technical documentation will be organized here.


## Hybrid Autonomous Orchestration Workflow

The Intelligent Engine must orchestrate the fixed 25-Engineer Team using the Hybrid Autonomous Workflow defined in `../Engineer Team/README.md`.

### Orchestration Lifecycle

1. Intake the user task and create a traceable task record with requirements, constraints, acceptance criteria, and relevant project context.
2. Request an independent assessment from all 25 Engineers in their fixed order. Capture each Engineer's findings, domain decision, proposed actions, dependencies, risks, and evidence. A no-change decision is a valid assessment only when justified.
3. Build an execution graph from the assessments. Detect dependencies, shared files, interface contracts, resource limits, and potential conflicts.
4. Schedule independent work in parallel where safe. Schedule dependent or conflicting work sequentially. Do not parallelize merely to maximize concurrency.
5. Give each executing Engineer a bounded domain assignment, expected deliverables, relevant context, constraints, and acceptance criteria. Preserve Engineer autonomy over technical decisions within that assignment.
6. Track progress, outputs, changed files, decisions, test evidence, and blockers. Resolve scheduling and cross-domain coordination centrally.
7. Integrate completed work and verify cross-domain compatibility before QA.
8. Run QA Automation Engineer followed by QA Testing Engineer. Route failures to the responsible Engineer, require fixes, and repeat the relevant verification.
9. Produce an evidence-based final status and report. Distinguish completed, failed, blocked, deferred, and no-change outcomes. Never fabricate execution, tests, approvals, or readiness.

### Authority Boundaries

- The Intelligent Engine owns task orchestration, scheduling, dependency management, integration, governance, and final reporting.
- Each Engineer owns professional decisions and implementation within its assigned domain.
- Engineers may recommend changes outside their domain but must not implement conflicting or unrelated changes without coordination.
- No Engineer may add, remove, rename, or reorder Engineer roles.
- All 25 assessments must be accounted for in every task lifecycle; applicability may result in a documented no-change decision.
- Parallel execution is conditional on safe independence. Sequential execution is mandatory where dependencies or shared-state conflicts require it.

This document defines the required orchestration behavior; it does not claim that these capabilities are already implemented or runtime-verified.
