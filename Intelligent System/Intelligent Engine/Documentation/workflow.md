# Professional Task Execution Workflow

## Design principle
The Intelligent System is the planning, governance, monitoring, evidence, and reporting control plane. The 25 Engineers are the autonomous domain-owned implementation team. The Intelligent Engine does not routinely implement domain code or take over an Engineer's work.

## Phase 1 — Prompt intake and deep preparation
1. User gives a development prompt to Kilo Code AI Agent.
2. Kilo Code forwards the task through the MCP Server to the Intelligent Engine.
3. Intelligent Engine deeply analyzes the request and relevant workspace.
4. It defines scope, requirements, acceptance criteria, constraints, risks, dependencies, and initial milestones.
5. Architecture Engineer owns architecture, file/folder structure, naming, component boundaries, and placement decisions. UI-UX Engineer owns UX and visual design. Every other Engineer owns its specialist domain.

## Phase 2 — Activate all 25 Engineers
All 25 canonical Engineers receive the same task context and independently assess it. Each returns:
- ACTION with proposed domain deliverables, or reasoned NO_CHANGE;
- domain risks and dependencies;
- interfaces and coordination needs;
- acceptance criteria and evidence plan.

No Engineer is silently skipped. QA roles are activated for assessment but reserve final QA execution for the end.

## Phase 3 — Shared plan and ownership
Intelligent Engine consolidates assessments into one shared plan, publishes task ownership, interfaces, dependency links, file/resource ownership, and integration expectations. Each implementation task has one accountable domain owner. Shared files/interfaces have an explicitly agreed owner and change protocol.

## Phase 4 — Autonomous collaborative development
- Each applicable Engineer independently plans and implements its own domain.
- Engineers coordinate directly through a shared coordination channel.
- Independent work runs in parallel.
- Only real dependencies, shared-resource conflicts, or integration prerequisites cause waits.
- Engineers do not take over another Engineer's domain.
- Each Engineer self-checks its deliverables and records progress, changed files, decisions, tests, logs, evidence, blockers, and status.
- Engineers coordinate integration through agreed contracts and handoffs.

## Phase 5 — Intelligent Engine continuous monitoring
Throughout development, the Engine monitors activation, assignments, progress, dependencies, ownership boundaries, integration state, evidence, failures, and blockers. It flags issues and routes them to the responsible Engineer, coordinates replanning, and records the audit trail. It does not routinely write domain code or replace the responsible Engineer.

## Phase 6 — Engineer completion and integration handoff
Every Engineer submits an evidence-backed report to the Intelligent Engine. The Engine checks that all applicable domain work is accounted for, integration outcomes are recorded, and unresolved issues are explicitly classified. Missing evidence prevents a PASS.

## Phase 7 — Independent final QA, in strict order
1. **QA Automation Engineer:** runs applicable automated tests, build/code checks, and machine-verifiable checks; submits logs and results.
2. **QA Testing Engineer:** runs last; launches the actual application/package and performs relevant manual/UI workflows where applicable.

A failed QA stage routes the defect to its owning domain Engineer. After correction, rerun the failed checks and relevant regression checks. An unavailable environment is BLOCKED, never PASS.

## Phase 8 — Final consolidation and delivery
Intelligent Engine validates evidence and consolidates all 25 assessments, domain reports, integration outcomes, monitoring events, test evidence, blockers, and both QA reports. It returns a structured result to Kilo Code/IDE AI Agent. The Agent presents the user-facing report with changed files, checks performed, evidence, blockers, and truthful final status.

## Status rules
- **PASS:** all applicable work and both QA stages pass with inspectable evidence.
- **FAIL:** a required check identifies a reproducible defect.
- **BLOCKED:** a required host capability, dependency, or environment prevents completion/verification.
- **PARTIAL:** some work completed but required work or QA remains incomplete.
- **NO_CHANGE:** an Engineer assessed its domain and justified why no implementation is needed.

## Non-negotiable rules
- Exactly 25 canonical Engineers; do not add, remove, or rename roles.
- All 25 assess every task; all applicable roles own and execute their domain work.
- Domain ownership is exclusive; collaboration does not mean taking over another role's work.
- Parallelize independent work; synchronize genuine dependencies and shared resources.
- Intelligent Engine plans, governs, monitors, collects evidence, and reports; it is not the routine domain implementer.
- QA Automation runs before QA Testing; QA Testing is the final QA activity.
- Never claim parallel execution, application launch, GUI verification, or PASS without actual runtime evidence.

## Runtime alignment requirement
This document defines the target workflow. The existing Engine/Gateway implementation must be updated and validated to support Engineer-owned execution, peer-to-peer/shared-channel coordination, monitor-only Engine behavior during implementation, evidence collection, and final report handoff. Until end-to-end tests prove those capabilities, report them as target design rather than operational facts.
