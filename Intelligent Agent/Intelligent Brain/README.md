# Intelligent Brain

## Purpose

Intelligent Brain is the activation, monitoring, workflow-coordination, and system-recovery core of Intelligent Agent. It keeps the Intelligent Agent infrastructure operational, activates the fixed 25-Engineer team, receives their reports, monitors workflow progress, and coordinates recovery of Intelligent Agent internal failures.

The complete VS Code project is the responsibility of the Engineers. Brain does not inspect or analyze project architecture, source files, dependencies, build structure, application behavior, security, or project integrity, and it does not repair project-level defects.

## Component boundaries

| Component | Responsibility |
|---|---|
| Intelligent Brain | Intelligent Agent component activation, internal communication monitoring, 25 Engineer activation/report collection, workflow gates, system-internal recovery, consolidated status |
| 23 Domain Engineers | Complete project/domain inspection, architecture and dependency analysis, technical decisions, implementation, domain self-tests |
| QA Automation Engineer | Project-specific automation analysis and automated quality verification |
| QA Testing Engineer | Project/build discovery and actual application/manual quality verification when a testable target exists |
| Connected IDE AI Agent | Authorized host-side file, process, command, and application execution; submits observed evidence |
| MCP Server | Connection/gateway only; no orchestration or domain logic |

Brain coordinates Intelligent Agent system operation and recovers its own infrastructure failures. Engineers own all project-level technical decisions and work. The connected IDE AI Agent executes authorized host operations. MCP only connects the AI Agent to the Intelligent Agent system.

## Autonomous operating model

The authoritative Brain operating instruction is Identity/Instruction.md; the machine-readable capability profile is Identity/Capabilities.json.

Brain follows this cycle:

Observe → Understand → Discover → Evaluate → Decide → Coordinate → Verify → Learn → Improve → Report

It must inspect its own current state, capability interfaces, task evidence, and limitations before choosing routine next actions. It discovers new Brain capabilities only when evidence proves a reusable gap. A discovered or proposed capability is not active merely because its source file exists.

## Mandatory workflow gates

### Normal development

1. Broadcast the same task brief to all exactly 25 canonical Engineers.
2. Collect 25/25 valid independent assessments.
3. Block implementation until the 25/25 gate passes.
4. Receive and organize Engineer-supplied plans and dependency declarations; do not independently analyze the project. Issue READY_TO_START only to applicable Engineers after the 25/25 gate and declared workflow prerequisites.
5. Let each applicable Engineer own project inspection, domain analysis, implementation, required project tools/dependencies, and domain tests.
6. Require independent QA Automation and QA Testing results.
7. Route every project-level defect to the responsible Engineer. Route Intelligent Agent/MCP/Brain internal infrastructure defects to Brain-owned recovery coordination.
8. Require fresh evidence and re-audit after repair.
9. Report completion only after every mandatory gate passes.

### READINESS_ONLY — explicit `Follow AGENTS.md` trigger

READINESS_ONLY starts only after the user explicitly instructs the connected IDE AI Agent to `Follow AGENTS.md` (or clearly asks it to follow the repository instructions). Workspace open, session start, and unrelated first tasks do not trigger readiness. After the trigger, the IDE AI Agent establishes the live MCP connection and invokes `intelligent_brain_status`, which idempotently creates or resumes the readiness run. Brain then coordinates the complete fixed readiness baseline plus Engineer-discovered domain checks.

Brain verifies its own runtime, internal capabilities, gates, monitoring and recovery ownership. All 25 Engineers activate in parallel and independently inspect the actual VS Code project read-only within their own domains, then submit 25 individually attributable reports. QA Automation independently runs relevant automated suites; QA Testing independently discovers and manually verifies the actual runnable application/project target where one exists. Brain validates report identity, structure, evidence and gate state; it does not perform project architecture, dependency, security, source, build or application analysis. The readiness baseline also requires end-to-end integration evidence across MCP, Brain, Agent, all Engineer reports and both QA reports, plus isolated controlled recovery drills for a project defect and a system failure.

No product source, tests, build outputs or deliverables may be created or modified during READINESS_ONLY. Project findings go to their responsible Engineer/QA owner; Brain recovers only Intelligent Agent/system-internal failures. After every check, QA report, integration handoff and recovery drill is evidenced, Brain provides the consolidated gate state and complete evidence references for the connected IDE Agent. The IDE Agent must always render one final **Task Final Report** Markdown table for every task outcome (including success, partial completion, failure, block or pause), using the fixed schema in `Engineer Team/Instruction.md`. All user-facing result values, QA outcomes, blockers, evidence, remaining work and next action/owner must be inside that table; no prose-only final result is permitted. `READY` is allowed only when all mandatory evidence passes and no critical blocker remains; otherwise the result is `NOT READY` with exact blockers. Passing readiness does not start development; the system waits for the user's actual task.

## Autonomous capability lifecycle

Brain's own reusable capability evolution is governed by Capabilities/Evolution_Manager.py:

- Evidence-backed discovery and proposal.
- Exactly 25 Engineer assessments.
- Required approval for high-risk changes.
- Authorized implementation by the connected IDE AI Agent.
- Actual validation evidence.
- Independent PASS from QA Automation and QA Testing.
- Source identity and SHA-256 verification.
- Controlled registration in Capabilities/Capability_Registry.json.
- Hash-verified invocation through Capability_Runtime.py.
- Evidence-backed rollback when required.

Do not add duplicate helper modules for lifecycle stages already owned by the Brain runtime or Evolution_Manager. Core runtime functions remain in Runtime/Brain.py; dynamically evolved capabilities live directly in Capabilities/.

## Runtime map

| Path | Purpose |
|---|---|
| Identity/Instruction.md | Autonomous operating contract and role boundaries |
| Identity/Capabilities.json | Machine-readable responsibilities, autonomy, interfaces, and safety gates |
| Runtime/Brain.py | Persistent task/readiness workflow, dispatch, gates, tool coordination, recovery state, and evolution API wrappers |
| server.py | Authenticated HTTP interface to Brain runtime |
| ROLE_BOUNDARY.md | Detailed ownership and execution boundary |
| Capabilities/Capability_Discovery.py | Evidence-based capability-gap discovery |
| Capabilities/Evolution_Manager.py | Persistent proposal, assessment, validation, QA, integration, and rollback lifecycle |
| Capabilities/Capability_Runtime.py | Path-, identity-, and hash-verified invocation of registered capabilities |
| Capabilities/Capability_Registry.json | Dynamic capability registry |
| Capabilities/Autonomous_System_Recovery.py | Failure classification, repair ownership, retest planning, and recovery contract |
| Tests/ | Brain, readiness, recovery, capability lifecycle, and runtime tests |

## Non-negotiable boundaries

- Exactly 25 canonical Engineers; no extra or substituted roles.
- No implementation before 25/25 independent assessments.
- Only applicable Engineers implement product work in their own domains.
- QA Automation and QA Testing remain independent final gates.
- Brain activates, monitors, coordinates, and reports on Intelligent Agent system operation; it does not own project analysis or project repair.
- MCP Server remains a gateway only.
- No fabricated test, tool, installation, repair, or live-connection claims.
- No automatic permission expansion or cross-domain authority.
- AGENTS.md / Agent Roadmap is permanently protected and must never be edited, moved, renamed, deleted, or regenerated without the user's clear, specific permission.
- All user-facing communication is Roman Urdu; preserve exact technical literals.

## Verification status

Repository source inspection confirms the Brain runtime, API, evolution lifecycle, recovery capability, and tests are present. This source-level inspection does not execute Python tests, launch the Brain API, or prove live MCP/Kilo Code behavior. Mark runtime readiness only after those checks have actually run and their evidence has been recorded.
