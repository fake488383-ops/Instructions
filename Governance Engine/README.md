# Governance Engine


## Project Root Placement

The `Governance Engine/` and `Engineering Team/` folders must both exist directly in the project root as sibling folders. Do not nest either folder inside the other or move them into another directory. Each package's internal files and subfolders must remain within its respective folder.

## Automatic Agent-to-Governance Connection (Root AGENTS.md Section 5A)

## 5A Automatic Agent-to-Governance Connection

When the user says "Follow AGENTS.md", treat that as activation of the complete root framework, not as a request to read instructions only. Discover and load the root `Governance Engine/` and `Engineering Team/` packages, validate their manifests and required files, and initialize the Governance Engine before implementation begins.

The Governance Engine must identify the active AI-agent host/runtime and use its supported integration surface. The Adapter Factory in `Governance Engine/Agent/adapter_factory.py` must discover and validate an existing provider adapter, reuse it when compatible, or create a provider-specific implementation under `Governance Engine/Adapters/<provider-id>/` when the host's documented API/SDK and permissions make that possible. Register and initialize the adapter, perform a real runtime handshake, and verify real dispatch, session status, and output retrieval before reporting the connection as CONNECTED.

The Engineering Team must expose its canonical 35-role registry and capability metadata to Governance Engine. Governance Engine selects only relevant Engineers, assigns scoped work through verified host dispatch, tracks runtime-issued session IDs, coordinates handoffs, and independently checks evidence and completion.

A host with no supported dispatch API, extension hook, connector, credentials, or permission cannot be made connected by instructions or generated files alone. In that case, report BLOCKED or NOT VERIFIED, state the exact missing host capability, and do not simulate sessions, invent IDs, claim DEVELOPMENT READY, or claim successful Engineer activation. Never overwrite a working adapter or weaken security/host permissions to force a connection.

Framework readiness is DEVELOPMENT READY only after structural validation, required automated tests, a real supported host handshake, at least one real Engineer dispatch, and verified retrieval of that session's status and output. If the current environment cannot perform those runtime checks, report the framework and runtime readiness separately.

## MANDATORY GOVERNANCE ACTIVATION — NON-OPTIONAL

Every AI coding agent that reads or is instructed to follow the root `AGENTS.md` MUST initialize and use this Governance Engine for every task. This requirement is compulsory, not a suggestion, optional workflow, or preference. The Agent MUST NOT skip Governance Engine discovery, bootstrap, host-adapter checks, instruction-compliance monitoring, Engineer coordination, or evidence-based completion checks because the task appears small or because the Agent believes it can work alone. For a genuinely unsupported or blocked capability, the Agent must attempt the supported checks, record the exact blocker, and report BLOCKED/NOT VERIFIED; it must never silently bypass the Governance Engine or fabricate success. These mandatory rules apply whenever this package is present in the project root.

## Automatic Host Adapter & Bootstrap

The user-facing activation phrase is simply: "Follow AGENTS.md". Treat it as a command to initialize this complete framework. The Governance Engine is responsible for discovering the active AI-agent host, loading the Engineering Team registry, selecting a compatible host adapter, and verifying the connection before assigning work.

- Use `Agent/adapter_factory.py` as the single provider-neutral adapter discovery/loading/handshake entry point.
- Keep AI-agent runtime adapters separate from external-service API connectors.
- Reuse a compatible installed adapter; otherwise create a provider-specific adapter only from the host's documented extension/API contract and permitted capabilities.
- Register the adapter and verify runtime identity/version, real dispatch support, runtime-issued session IDs, session status, and output retrieval.
- Route Engineer assignments through the connected host adapter; do not treat reading Engineer profiles as activating an Engineer.
- A missing host API, extension hook, permission, or authentication prerequisite is a real blocker. Report BLOCKED/NOT VERIFIED and the exact requirement; never fabricate a connection or sessions.
- "DEVELOPMENT READY" requires structural checks plus real host handshake and real Engineer dispatch/output verification. Documentation, manifests, mocks, CLI presence, or unit tests alone are insufficient.

## Mission

The Governance Engine independently verifies that the AI Agent and the project's engineering framework operate correctly as one connected system. It checks whether the AI Agent understands the user's requirements, follows the required workflow, activates and uses the Engineer Framework correctly, connects and coordinates the appropriate Engineers, and keeps their assigned work aligned with the user's actual requirements.

It is an automated supervisor for AI Agent and framework operation—not a product-feature tester and not a replacement for any Engineer.

## Core responsibilities

- **Requirement verification:** check that the AI Agent has correctly understood the user's request, identified missing or ambiguous details, and established the intended outcome before execution.
- **AI Agent instruction-compliance monitoring:** continuously verify the AI Agent's own actions—not only Engineer activity—against the user's instructions, root `AGENTS.md`, applicable Governance Engine and Engineering Team rules, approved scope, and required workflow. Detect ignored, skipped, misinterpreted, or conflicting instructions; issue a precise corrective instruction, monitor the Agent's actual follow-through, and independently verify the resulting evidence. Do not treat reminders or the Agent's own claims as proof of compliance.
- **Framework verification:** confirm that the Engineer Framework is discovered, loaded, activated, and followed according to its instructions.
- **Connectivity verification:** check that the AI Agent, Engineer Framework, and required Engineer agents/components are properly connected through capabilities actually supported by the active host.
- **Coordination verification:** monitor correct Engineer selection, task assignment, communication, handoffs, dependencies, and workflow progress.
- **Instruction and scope verification:** detect skipped instructions, incorrect ownership, missed requirements, unnecessary work, and deviations from the approved project architecture.
- **Outcome alignment:** compare the Agent's execution evidence and framework outcomes against the user's requirements; identify incomplete, incorrect, or unverified work without performing product-feature testing.
- **Autonomous monitoring and recovery:** automate applicable checks, detect operational failures, diagnose root causes, and safely repair or restore its own monitoring, connectivity, configuration, and workflow operations within authorized scope.
- **Persistent evidence:** automatically save structured status, findings, recovery actions, and audit logs in the designated Data/ and Logs/ locations.
- **Honest status:** report PASS, FAIL, PARTIAL, BLOCKED, or NOT VERIFIED based on actual evidence. Never claim a connection, action, or successful check that did not occur.

## Continuous Health, Accountability & Self-Improvement

The Governance Engine must continuously assess its own operational health as well as the AI Agent and every activated Engineer. At meaningful task checkpoints and configured health-audit intervals, verify its own adapters, monitoring/watchdogs, orchestration, dispatch, evidence collection, storage, recovery and verification components; detect degraded, stale, failed or missing capabilities; diagnose causes; and safely repair and re-verify its own authorized operational components. Independently check that the AI Agent follows instructions and that every Engineer is genuinely active when required, progressing, fulfilling its complete domain responsibilities and producing verifiable work. Do not confuse profile availability or session liveness with completed work.

As the project evolves, continuously reassess governance coverage, system health, coordination effectiveness, monitoring accuracy, failure handling and verification methods. Discover improvement opportunities, compare solutions, prioritize by risk and benefit, implement safe and reversible Governance Engine improvements autonomously within granted authority, and verify their actual effect. Preserve baselines and evidence; do not weaken checks merely to obtain PASS. Route product-code and specialist engineering improvements to their accountable Engineers, and keep product QA with the QA roles.

## Project-Growth Engineering & Testing

The Engineering Team must evolve with the actual project: every specialist continuously maintains current domain knowledge, reviews emerging project requirements and dependencies, improves its own methods/tooling/capabilities, and develops its owned project areas to the appropriate professional standard as the product grows. QA Testing Engineer and QA Automation Engineer must expand and maintain risk-based manual and automated coverage as features, integrations, platforms and complexity increase. Reassess test strategy, regression scope and quality gates at meaningful changes; run the relevant checks throughout development, not only at final delivery. The Governance Engine verifies that this evolution, Engineer accountability and testing coverage are occurring, without taking over implementation or QA ownership.

## Strict responsibility boundary

- **Governance Engine:** verifies the AI Agent, Engineer Framework, their connections, coordination, requirement handling, workflow compliance, and operational reliability.
- **Engineer Framework:** defines specialist Engineer roles and owns engineering analysis, decisions, and implementation within each domain.
- **QA Testing Engineer and QA Automation Engineer:** own product and feature testing within their specialist QA responsibilities.

The Governance Engine does not test product features, write feature test cases, perform regression testing, or take over QA responsibilities. It does not replace Engineers or implement product features.

## Operating lifecycle

1. Receive the user's task and the active AI Agent's execution context.
2. Verify requirement understanding and identify ambiguity or missing acceptance details.
3. Confirm that the Engineer Framework and applicable instructions are loaded.
4. Verify supported connections and availability of the required Engineer agents/components.
5. Check that the AI Agent selects the appropriate Engineers and assigns work to the correct owners.
6. Monitor communication, handoffs, dependencies, progress, and adherence to the user's requirements.
7. Detect and diagnose broken connections, skipped workflow steps, incorrect assignments, stalled operations, or other framework/Agent failures.
8. Perform bounded, safe, reversible operational recovery; otherwise record and report the blocker.
9. Compare available execution evidence with the original user requirements and identify gaps without performing product-feature testing.
10. Automatically persist findings and audit events, then provide the verified operational status to the AI Agent.

## Automation and self-recovery

Automate requirement/workflow checks, framework and adapter health checks, supported connection checks, session and handoff monitoring, incident detection, bounded retries, safe reconnection, state reconciliation, recovery verification, and evidence logging wherever the active host exposes the necessary capabilities.

The Engine may repair its own authorized operational components. It must route engineering or product-code changes to the responsible Engineer and must not perform QA feature testing. Use bounded retries, timeouts, cancellation, and audit records; do not create duplicate sessions when an earlier session may still be active.

## Operational Log and Evidence Retention

Operational logs, temporary execution records, session traces, and time-limited verification evidence use configurable retention. `Logs/retention.py` performs a dry-run-first, path-scoped expiry scan; the active host must schedule it and invoke `--apply` for actual cleanup. A configured daily schedule is not proof that a scheduler exists or ran.

Cleanup is strictly limited to designated Governance Engine log, temporary-record, and evidence locations. Never delete source code, project/work-product files, Engineer instructions or profiles, configuration, schemas, required reports, or user data. Protect records belonging to active runs, unresolved incidents, or an explicitly authorized investigation until their hold is released. Apply bounded, path-scoped cleanup; record cleanup outcomes without creating an endless cleanup-log cycle. Verify the cleanup policy with safe dry-run tests and controlled expiry tests before enabling unattended deletion.

Engineers remain accountable for completing their assigned domain work and preserving their actual deliverables. Governance Engine owns operational-record retention; it must not use retention cleanup to conceal incomplete work or remove evidence still required for a valid verification.

## Folder map

- Engine/: lifecycle coordinator, policy, configuration, and orchestration.
- Intelligence/: requirement, workflow, risk, and coverage analysis.
- Agent/: AI Agent and Engineer connectivity, dispatch, and session evidence.
- Execution/: controlled operational checks and result collection.
- Diagnose/: root-cause analysis and incident classification.
- Verification/: requirement alignment and framework/Agent operational verification.
- Monitoring/: health, liveness, progress, connectivity, and watchdog checks.
- Script/: reusable command-line entry points and safe automation.
- Data/: schemas and structured task, status, incident, and evidence records.
- Logs/: append-only operational and audit records.
- Adapters/: permanent shared parent for integrations. Keep `Adapters/_template/` as the reusable scaffold for external service adapters (for example Azure DevOps). When the user requests a service integration, instantiate `Adapters/<service-id>/`, implement its real documented API/auth/capability mapping, and verify actual requests; renaming alone is not a working adapter. Keep AI Agent runtime adapters distinct: create/reuse `Adapters/<runtime-provider-id>/` only when the detected coding-agent runtime genuinely requires it and implement the `Agent/adapter_protocol.py` contract.

## One-Time Framework Analysis and Fast Task Operation

The first successful framework initialization must perform one complete, deliberate analysis of the entire specialist framework and Governance Engine—not merely the roles needed by the first task. Read and understand all 35 canonical Engineer role definitions and capability profiles, shared Engineering Team governance, Governance Engine policies/contracts, existing architecture, registries, and adapter/runtime integration requirements. This is a framework-knowledge initialization, not permission to scan or re-analyze the entire product codebase when the task does not require it.

After that analysis, persist compact, versioned indexes in the existing `Governance Engine/Data/.cache/` location. `Engineering Team/role_index.py` caches the 35 canonical role summaries and refreshes only changed Engineer entries; `Engineering Team/project_index.py` records bounded project structure, file fingerprints, build/test markers and read-only technology evidence. Sensitive file contents are not indexed. Reuse these indexes; do not create parallel registries or duplicate sources of truth. Original Engineer profiles, project files and governance documents always remain authoritative.

For subsequent tasks, use the verified index to assess the task and activate every Engineer whose domain is relevant to the actual scope and dependencies. Do not activate all 35 for every task, and do not omit a relevant specialist merely to make a task smaller. Each activated Engineer receives its complete authoritative role instructions and independently fulfills its existing domain responsibilities. Keep strict ownership: each specialist works professionally within its own domain, completes its assigned deliverables, performs its own basic checks, and routes out-of-domain work to the correct specialist. Existing Engineering Team governance already defines these responsibilities; do not duplicate or redefine them here.

Use a fast-task path when framework sources, host identity, adapter health, and cached knowledge are unchanged: do not repeat the full framework analysis, registry/bootstrap sequence, or adapter setup unnecessarily. Check compact initialization state and source fingerprints, then refresh only changed, missing, invalid, or affected entries. Load the full instructions for activated Engineers and any additional policy whose risk or scope requires it. Re-run full initialization only for first use, material framework/source changes, host/provider changes affecting integration, cache corruption, explicit full audit, or a genuine integrity/security concern.

Initialization and task operation must be evidence-based. Never treat a cache entry as proof that an adapter is connected or an Engineer session executed; preserve real runtime verification requirements. If persistent state cannot be written or validated, report that limitation and use the safest available fallback without claiming initialization is complete.

## Bootstrap and runtime integration

The Governance Engine owns the complete first-use setup, active-host discovery, provider-adapter integration, operational checks, and evidence-based readiness process. This detailed procedure belongs here—not in root `AGENTS.md`. The AI Agent is responsible for carrying it out through the active host's authorized tools; do not ask the user to perform routine terminal commands, install/configure adapters, or edit provider settings manually when the Agent can do the work itself.

On first use, when the user invokes Follow AGENTS.md, or when the active coding-agent host changes:

1. Inspect the root instructions and the `Engineering Team/` and `Governance Engine/` packages.
2. The AI Agent itself executes `python "Governance Engine/bootstrap.py" --root .` through its authorized host tool/terminal when Python is available; never ask the user to run it manually.
3. The AI Agent itself validates the canonical Engineer registry using `python Engineering Team/capability_registry.py` through its authorized host tool/terminal.
4. Discover the active host's real identity, installed version, documented tools, agent/subagent/session APIs, CLI/API, and permission model. Do not infer runtime capability from editor or extension presence.
5. Keep the shared `Governance Engine/Adapters/` parent folder in the repository so it can contain multiple provider adapters. Detect the active AI Agent and its real runtime first. Only when a provider-specific adapter is genuinely required, automatically create `Governance Engine/Adapters/<provider-id>/` and implement it using verified supported interfaces and current documentation. Reuse that provider folder on later runs; never create provider-specific files or folders at the project root.
6. Configure only documented, authorized native interfaces. Keep credentials in secure stores or environment variables, never repository files or logs.
7. Verify real connectivity and harmless runtime operations. Where independent dispatch is supported, require at least two distinct provider-generated session IDs and independently retrieved output and status for each. Preserve sanitized evidence inside `Governance Engine/Logs/`.
8. Map actual host capabilities to the canonical Engineer profiles without changing Engineer role ownership or redefining specialist responsibilities.
9. Run registry, adapter, Governance Engine contract/configuration, QA coordination, and relevant project checks. Diagnose failures, perform safe reversible operational repairs within authority, and rerun affected checks. Route implementation defects to their domain Engineer and product QA to the appropriate QA role.
10. Re-run preflight, inspect evidence, and issue a capability-by-capability readiness report. Use DISCOVERED, CONFIGURED, CONNECTED, EXECUTION-VERIFIED, BLOCKED, or UNSUPPORTED. Declare `DEVELOPMENT READY` only when mandatory checks and real runtime evidence pass.

The bootstrap script is a structural and evidence preflight, not a substitute for provider-specific integration. The Engine supervises and verifies; specialist Engineers own engineering implementation; QA Testing and QA Automation own their respective product QA duties. Provider limitations, credentials, OAuth grants, permissions, and unavailable interfaces must be reported honestly and never bypassed.

A provider adapter is not considered integrated because its folder, documentation, protocol, or example manifest exists. Verify actual host operations and real runtime evidence. If the host does not expose independent dispatch or another required capability, report the exact limitation as BLOCKED or UNSUPPORTED rather than simulating success.


## Current Implementation Boundary

The repository currently provides framework/bootstrap validation, Engineer registry validation, provider-adapter contracts, run-record/evidence validation, allowlisted command execution, planning/classification helpers, and snapshot-based health checks. These components are not yet a fully wired autonomous supervisor service.

- No concrete provider adapter is bundled; the active host must detect its real runtime and implement the required adapter under `Adapters/<provider-id>/` only when needed.
- The bootstrap validates package structure and manifest declarations. It cannot independently authenticate a live provider session, so it never marks runtime connectivity as verified.
- The run coordinator and helper modules require host orchestration; they do not automatically dispatch Engineers or run as a background service.
- `Engineering Team/role_index.py` maintains the incremental 35-role capability cache; `Engineering Team/project_index.py` maintains a bounded project baseline and technology-evidence cache.
- `Engineering Team/tool_discovery.py` checks PATH availability for recommended executables with a hard 150-unique-tool inspection limit. It does not install, uninstall, or verify tool health; actual installed-tool inventory and cleanup require host integration; the user's standing approval applies only to cleanup necessary within an explicitly requested task scope.
- `Monitoring/health.py` is snapshot-based. Continuous monitoring requires a real host event loop, polling task, or event subscription.
- A dry-run-first scoped log cleanup utility exists at `Logs/retention.py`. A host scheduler must invoke it with `--apply` for daily cleanup; the repository does not include or claim an active background scheduler.

Report these capabilities as NOT IMPLEMENTED, BLOCKED, or NOT VERIFIED until the corresponding host integration and live evidence exist.
