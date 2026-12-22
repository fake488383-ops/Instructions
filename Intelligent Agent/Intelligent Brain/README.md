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

### READINESS_ONLY

Follow AGENTS.md and first-startup verification are READINESS_ONLY. Brain verifies MCP/Brain connectivity and internal communication, activates all 25 Engineers, receives their individual domain inspection/availability reports, and receives QA Engineer readiness reports. Engineers inspect the VS Code project and report all project-level findings themselves. Brain does not perform project architecture, dependency, security, source, build, or application analysis. Brain recovers only Intelligent Agent/system-internal failures; project findings go to the responsible Engineer. No product implementation occurs during READINESS_ONLY.

## Autonomous capability lifecycle

Brain's own reusable capability evolution is governed by Autonomous Evolution/Evolution_Manager.py:

- Evidence-backed discovery and proposal.
- Exactly 25 Engineer assessments.
- Required approval for high-risk changes.
- Authorized implementation by the connected IDE AI Agent.
- Actual validation evidence.
- Independent PASS from QA Automation and QA Testing.
- Source identity and SHA-256 verification.
- Controlled registration in Autonomous Evolution/Capability_Registry.json.
- Hash-verified invocation through Capability_Runtime.py.
- Evidence-backed rollback when required.

Do not add duplicate helper modules for lifecycle stages already owned by the Brain runtime or Evolution_Manager. Core runtime functions remain in Runtime/Brain.py; dynamically evolved capabilities live directly in Autonomous Evolution/.

## Runtime map

| Path | Purpose |
|---|---|
| Identity/Instruction.md | Autonomous operating contract and role boundaries |
| Identity/Capabilities.json | Machine-readable responsibilities, autonomy, interfaces, and safety gates |
| Runtime/Brain.py | Persistent task/readiness workflow, dispatch, gates, tool coordination, recovery state, and evolution API wrappers |
| server.py | Authenticated HTTP interface to Brain runtime |
| ROLE_BOUNDARY.md | Detailed ownership and execution boundary |
| Autonomous Evolution/Capability_Discovery.py | Evidence-based capability-gap discovery |
| Autonomous Evolution/Evolution_Manager.py | Persistent proposal, assessment, validation, QA, integration, and rollback lifecycle |
| Autonomous Evolution/Capability_Runtime.py | Path-, identity-, and hash-verified invocation of registered capabilities |
| Autonomous Evolution/Capability_Registry.json | Dynamic capability registry |
| Autonomous Evolution/Autonomous_System_Recovery.py | Failure classification, repair ownership, retest planning, and recovery contract |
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
