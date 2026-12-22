# Intelligent Brain — Autonomous Evolution

Autonomous Evolution is the Brain-owned capability lifecycle. It enables evidence-backed discovery, proposal, development coordination, validation, integration, monitoring and recovery of Brain capabilities over time.

## Ownership
- Intelligent Brain / Evolution Manager owns proposal state, policy gates, evidence checks, registry and activation decision.
- Intelligent Agent coordinates the work.
- All 25 Engineers independently assess every Brain self-evolution implementation request before implementation (25/25 gate). Only applicable domain owners implement.
- QA Automation Engineer and QA Testing Engineer independently verify every completed capability change.
- Connected IDE AI Agent performs authorized host-side file edits, commands, tests and rollback.
- MCP Server remains a connection gateway only.

## Lifecycle
1. Discover a gap from observed failures, missing functions, performance gaps, user requirements, manual bottlenecks or security findings. Every signal requires evidence.
2. Record a proposal with rationale, expected behavior, owner, planned files, acceptance checks, evidence references and risk.
3. Collect all 25 independent assessments. Implementation is blocked until 25/25 are present and the owning Engineer is APPLICABLE.
4. Connected IDE AI Agent executes the approved plan; the owner performs self-tests.
5. Validate actual commands, exit code zero, acceptance/regression checks and inspectable artifacts.
6. Require independent PASS from both QA Engineers.
7. Register the capability in Capability_Registry.json only after all gates pass.
8. Monitor observed health. A regression triggers owner-routed recovery and verified rollback.

## Project-vs-system recovery ownership

Autonomous System Recovery applies the same mandatory ownership split as the Brain:

- Product/project source, product configuration, application behavior, build and product-test defects route to the exact responsible Domain Engineer. Brain coordinates and verifies; that Engineer implements and self-tests.
- MCP integration/server, Brain runtime/API/dispatcher/state, Engineer discovery/activation, orchestration, readiness/evidence framework and shared tool-management infrastructure route to Intelligent Brain for diagnosis, repair decisions, coordination and re-audit. The connected IDE AI Agent executes authorized host operations.
- If MCP is disconnected, its Brain tools cannot be invoked through that connection. Use an already available authorized local/host channel for recovery. If Brain is down, restricted bootstrap recovery may be performed by the IDE AI Agent, then Brain resumes verification. No alternate authorized channel or permission means preserve the checkpoint and report the exact blocker.
- BLOCKED is an external hard blocker only when evidence proves the missing credential, permission, administrator authority, hardware, external service or host capability. An ordinary MCP or Engineer activation failure remains recoverable.

## Safety
- Brain governs and records; it does not edit its own source, run arbitrary shell commands or install arbitrary packages. Registered Python capabilities execute inside the Brain process only after approval gates, module identity and source-hash verification; they are not an OS sandbox and must remain within the Brain's granted permissions.
- AGENTS.md is permanently protected.
- No permission self-escalation, security bypass or unrestricted OS access.
- Every active capability requires version, module, entrypoint, test command and source hash.
- Failed validation or either QA failure blocks integration.
- Evolution requests persist in Runtime/brain_evolution.sqlite3.
- These modules are Python interfaces, not yet exposed as MCP tools or automatically invoked by every Brain task. Live IDE Agent testing and MCP integration are still required before claiming operational readiness.

## Modules
Evolution_Manager.py: persistent lifecycle and registry.
Capability_Runtime.py: loads only ACTIVE capabilities after path, source-hash and module-identity verification; invokes the registered entrypoint.
Capability_Discovery.py: evidence-based gap discovery.
Capability_Development.py: 25-assessment development plan.
Capability_Validation.py: acceptance and regression evidence.
Capability_Integration.py: QA and manifest gate.
Capability_Monitoring.py: observed health.
Capability_Recovery.py: owner-routed recovery.
Autonomous_System_Recovery.py: system/readiness recovery.
Capability_Registry.json: active capability registry, created on first integration.
Intelligent Brain/Tests/Test_Evolution_Manager.py, Test_Evolution_Capabilities.py and Test_Capability_Runtime.py: lifecycle, safety and hash-verified invocation tests.


## Evolution during ordinary work

At task completion and during scheduled/triggered health reviews, Brain should inspect actual task outcomes, repeated failure signatures, manual bottlenecks, user feedback and verified lessons. If the evidence indicates a reusable Brain-level capability gap, create a proposal without waiting for the user to name a file or capability. Do not create capabilities for one-off task logic, duplicate existing features or speculative improvements. Keep the change inside Intelligent Agent/Intelligent Brain/.

LOW and MEDIUM risk proposals may proceed after the complete 25/25 assessment gate and owning Engineer applicability. HIGH and CRITICAL proposals remain BLOCKED until the user supplies an explicit approval reference through approve_high_risk_brain_evolution. No proposal may skip owner self-tests, regression checks, independent QA or Brain re-audit.


## Flat folder layout

All Brain evolution capability modules live directly in this folder. Newly approved capabilities are created as direct `.py` files here; do not create a nested `Capabilities/` directory. The active registry is `Capability_Registry.json` in this same folder. All Brain tests, including evolution tests, live centrally in `../Tests/`; do not create a nested `Tests/` directory here.


## Brain execution-speed and coordination capabilities

Autonomous Evolution must improve the Brain's ability to coordinate work quickly and reliably. Reusable Brain-level gaps may include autonomous decision-making, parallel dispatch/check execution, immediate Engineer-report intake and classification, dependency-aware planning, fast evidence verification, safe hash-based caching with strict invalidation, capability/tool discovery, adaptive bounded concurrency, owner-routed recovery, resource optimization, continuous performance monitoring and concise evidence-backed reporting.

The intended operating behavior is that Brain reads and validates each Engineer report as soon as it arrives, extracts findings/risks/dependencies/tool needs, updates its plan and prepares the correct next Engineer action without waiting unnecessarily. Independent work should run in parallel. The mandatory 25/25 assessment gate remains absolute: early report analysis and planning are allowed, but no implementation starts before all 25 independent assessments are collected. After that gate, only applicable domain Engineers implement, followed by independent QA Automation and QA Testing.

Evolution proposals for these capabilities must include measurable acceptance criteria such as report-ingestion latency, dispatch latency, verification duration, cache-hit validity/invalidation, bounded concurrency, resource use and recovery success. Record actual baseline and post-change measurements; never invent speed improvements. These capabilities are not ACTIVE merely because they are described here: runtime/API/MCP wiring, focused tests, regression tests, both independent QA PASS results and Brain re-audit are required before activation.

