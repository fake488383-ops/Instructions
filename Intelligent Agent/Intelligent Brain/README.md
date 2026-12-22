# Intelligent Brain

## Purpose

Intelligent Brain is the autonomous workflow-control and assurance core of Intelligent Agent. It receives work, coordinates the fixed 25-Engineer team, enforces workflow gates, monitors execution evidence, coordinates recovery, verifies outcomes, and reports the actual state.

Brain is autonomous within its own responsibilities. It does not replace domain Engineers, perform their technical analysis, implement product features, or execute host commands directly.

## Component boundaries

| Component | Responsibility |
|---|---|
| Intelligent Brain | Task lifecycle, 25/25 assessment gate, coordination, monitoring, governance, verification, recovery, capability evolution, reporting |
| 25 Domain Engineers | Independent domain analysis, technical plans, domain implementation, domain self-tests |
| QA Automation Engineer | Independent automation/framework verification |
| QA Testing Engineer | Independent project-contextual QA |
| Connected IDE AI Agent | Authorized host-side file, process, command, and application execution; submits observed evidence |
| MCP Server | Connection/gateway only; no orchestration or domain logic |

The Brain decides and coordinates. The connected IDE AI Agent executes authorized host operations. MCP only connects the AI Agent to the Intelligent Agent system.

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
4. Consolidate reports, validate dependencies and file ownership, and issue READY_TO_START only to applicable Engineers.
5. Let each applicable Engineer implement only its own domain and run its domain tests.
6. Require independent QA Automation and QA Testing results.
7. Route product defects to the owning Domain Engineer and Intelligent Agent infrastructure defects to Brain-owned recovery coordination.
8. Require fresh evidence and re-audit after repair.
9. Report completion only after every mandatory gate passes.

### READINESS_ONLY

Follow AGENTS.md and first-startup verification are READINESS_ONLY. Brain verifies the live connection, runtime, all 25 Engineer profiles/reports, readiness checks, tool behavior, and QA evidence without creating a development task or changing product source. Recoverable failures continue through owner-routed recovery. A genuine external blocker must be supported by evidence.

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
- Brain coordinates and audits; it does not directly perform host-side execution.
- MCP Server remains a gateway only.
- No fabricated test, tool, installation, repair, or live-connection claims.
- No automatic permission expansion or cross-domain authority.
- AGENTS.md / Agent Roadmap is permanently protected and must never be edited, moved, renamed, deleted, or regenerated without the user's clear, specific permission.
- All user-facing communication is Roman Urdu; preserve exact technical literals.

## Verification status

Repository source inspection confirms the Brain runtime, API, evolution lifecycle, recovery capability, and tests are present. This source-level inspection does not execute Python tests, launch the Brain API, or prove live MCP/Kilo Code behavior. Mark runtime readiness only after those checks have actually run and their evidence has been recorded.
