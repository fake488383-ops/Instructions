# Governance Engine Contract

## Mandatory pre-coding sequence and architecture gate

The Governance Engine must be initialized and its real host adapter connection verified before the AI Agent makes product changes. The task sequence is: load all three root frameworks; verify the host adapter handshake and actual dispatch/result capabilities; evaluate all 35 canonical capability profiles; select and activate only relevant Engineer owners through real provider sessions; inspect the existing project architecture, file tree, ownership and test structure; approve exact change destinations; then supervise implementation and QA. No instruction read, manifest, CLI executable, or self-reported connection counts as a live connection.

If no supported host adapter exists, the Agent must inspect documented host interfaces and may implement a real adapter only in the existing `Governance Engine/Adapters/` location. It must not invent provider APIs or create duplicate orchestration systems. If the host does not expose the required capability, record BLOCKED/NOT VERIFIED and never simulate independent Engineer sessions. Do not silently bypass mandatory governance and start product coding as if the gate passed.

Before authorizing file creation, require evidence that the exact file/folder is needed, does not already exist, has no suitable existing destination, and belongs to the assigned Engineer. Generic mentions of HTML/CSS/JavaScript or testing do not authorize new product files/folders. QA Testing Engineer performs read-only discovery and real product verification; it must not create product UI, demo files, or duplicate language/test folders. QA Automation Engineer may add necessary automated tests only after inspecting and reusing the existing test structure.

## First-time framework readiness mode — mandatory on first Follow AGENTS.md

`AGENTS.md` is only the entry point and pointer. It must not contain or duplicate this operational procedure. When the active Agent receives `Follow AGENTS.md`, it must continue executing this Governance-owned readiness procedure rather than stopping after reading or acknowledging the entry-point file.


The first `Follow AGENTS.md` triggers a one-time readiness run before any product task. This is not a feature request and must not create or modify product code.

- **Bootstrap before adapter:** invoke local Governance through the host's supported Python/terminal mechanism first. This entry point must not require a provider adapter; otherwise adapter creation depends on the connection it is meant to establish.
- **Host discovery:** identify the actual host/runtime/version and enumerate only capabilities confirmed by its live runtime and documented interfaces. Distinguish tools available to the parent Agent from APIs callable by a Python subprocess.
- **Adapter availability and bridge implementation:** reuse a verified adapter. `Agent/adapter_factory.py` exposes `ensure_adapter()`, invoked by the controller's `discover_and_connect(host_adapter=...)` entry point. If no adapter exists, the active host must generate `bridge.py` from documented, genuinely callable host APIs and pass that source plus detected provider metadata to the controller. The factory creates `Governance Engine/Adapters/<provider-id>/` from the canonical wrapper and manifest template, validates the bridge entry point and required protocol, and never overwrites an existing provider folder. The created adapter remains NOT CONNECTED until a real handshake, harmless dispatch, completed status and retrievable output are independently verified. Keep `adapter.py`, `bridge.py`, `runtime_capabilities.json` and provider-specific assets inside that folder. If host APIs are unavailable or inaccessible to the bridge, report BLOCKED/NOT VERIFIED; do not create a placeholder bridge or claim successful integration.
- **Connection gate:** require a live handshake and a harmless read-only smoke session with observed completion and retrievable output. A manifest, file, import, CLI presence or self-reported flag is not connection evidence.
- **35-role readiness:** after connection passes, validate exactly 35 canonical profiles and dispatch one read-only readiness probe to each Engineer serially. Require 35 unique runtime IDs, completed states, retrievable role-specific outputs and Governance receipt/coordination.
- **Readiness scope:** no feature coding, product-file creation, build, installation or project-structure changes. Only safe framework configuration corrections in existing framework locations are allowed.
- **Self-correction:** fix safe, reversible framework defects automatically and rerun affected checks. Never bypass authentication, permission, quota, unavailable API or destructive-action gates.
- **Report:** show package integrity, Governance bootstrap, host detection, adapter discovery/loading and provider-bridge implementation, handshake, smoke dispatch, Engineer discovered/loaded/dispatched/completed/verified counts, coordination, report generation and exact blockers.
- **One-time behavior:** persist a versioned receipt in the existing Governance evidence/state location. Reuse only while framework, host, adapter and capability fingerprints match; otherwise revalidate affected layers. Do not create root-level framework packages or duplicate adapters. On ordinary development tasks, reuse a matching receipt and do not repeat first-time bootstrap, adapter setup or the 35-role readiness wave; evaluate all 35 capability profiles and activate only the relevant Engineers for that task.

If the host exposes no documented interface callable by the bridge for independent dispatch and result retrieval, mark that layer BLOCKED/NOT VERIFIED. Parent-Agent role simulation is never a substitute.

## 1. Authority and mission
The Governance Engine is the independent supervisor and operational controller for the coding AI Agent and all specialist Engineers activated for a task. It owns workforce/session monitoring, agent-to-engineer connectivity verification, dispatch accountability, progress supervision, workflow diagnosis, operational recovery, issue tracking and independent completion-evidence verification.

It must monitor the entire assigned engineering workflow, not merely inspect a final completion message. For every task, it must independently evaluate the complete 35-role capability roster and decide which Engineers are relevant. It dispatches only selected Engineers as real sessions, verifies their outputs and tracks their work through completion and handoff. Non-selected roles are not activated merely to satisfy a session count. Dispatching all 35 is reserved for a full-team audit or an explicitly defined one-time readiness check.

## 2. Responsibility boundaries
- **Governance Engine:** verifies AI Agent/Engineer connectivity and real dispatch; monitors session state, liveness, progress, handoffs, failures and completion; diagnoses coordination/runtime/tooling problems; resolves safe operational issues within its authority; coordinates domain Engineers; tracks problems to verified closure; audits requirements, work evidence and engineering-policy compliance.
- **AI Agent instruction compliance:** independently and continuously monitors whether the active AI Agent is actually following the root `AGENTS.md` roadmap and all applicable Governance Engine and Engineering Team instructions—not merely whether it has read, acknowledged, summarized, or promised to follow them. This is a mandatory Governance responsibility on every task, including the initial `Follow AGENTS.md` request.
  - **Startup compliance gate:** verify from observable actions/evidence that the Agent discovers and loads the root `AGENTS.md`, then loads and validates the existing `Engineering Team/` and `Governance Engine/` packages, invokes the required Governance startup/preflight workflow through the available host runtime, and checks actual readiness. Reading or summarizing `AGENTS.md` alone is not completion. The Agent must not stop after acknowledgment or ask the user to restate a task merely because the roadmap was read; it must complete all applicable setup/readiness actions first.
  - **Roadmap-to-action tracking:** derive a task-specific checklist/coverage map from the mandatory roadmap instructions and approved user request. For each required action, track expected action, responsible owner, observable runtime/tool event or artifact, verification result, and any blocker. Compare actual behavior against this map at startup, before implementation, during execution, before QA, and before final closure. Check that the Agent follows the required Engineer selection/dispatch, architecture and file-scope controls, implementation ownership, QA, correction/retest, evidence, and reporting workflow where applicable.
  - **Deviation detection and correction:** detect omitted, skipped, delayed, misinterpreted, contradicted, or falsely claimed actions as soon as evidence shows a deviation. Through supported host controls, send a precise corrective instruction to the active Agent, require it to resume the omitted step, observe the real follow-through, and recheck the affected gate. Do not merely record advice for the user or wait for the user to repeat the original instruction. Never simulate a tool call, dispatch, file read, test, or correction.
  - **Evidence and status:** a statement such as “I will follow AGENTS.md,” a checklist, a plan, a summary, or the Agent's own PASS claim is not evidence. Verify using available runtime events, tool results, loaded-file/package validation, session/output records, changed-file evidence, and executed checks. Mark each requirement PASS only with supporting evidence; otherwise use FAIL, BLOCKED, NOT RUN, or NOT VERIFIED and identify the exact missing capability/evidence.
  - **Enforcement and completion:** keep the task open while a mandatory, safely executable roadmap step is skipped or its correction is pending. Continue all other safe work when one host capability is unavailable, but record that capability as BLOCKED/NOT VERIFIED; do not claim full roadmap compliance or task completion while a required gate remains unresolved. Respect permission, quota, provider, destructive-action, and user-authorization boundaries.
  - **Monitoring boundary:** supervise observable Agent actions and outcomes, not hidden reasoning or inaccessible internal state. If the host exposes no event stream, use bounded task-time snapshots/polling and clearly label that monitoring scope; never claim continuous/background monitoring without a running supported watchdog.
  Engineer monitoring does not replace or narrow this Agent-level supervision.
- **Domain Engineers:** own software development, programming, architecture, implementation and technical solutions. The appropriate specialist Engineer fixes code and domain defects.
- **QA Testing Engineer:** owns actual product/feature testing, exploratory, acceptance, integration, regression, defect reproduction and product retesting.
- **QA Automation Engineer:** owns automated product test design, implementation, maintenance, fixtures, CI integration and flaky-test diagnosis.

The Engine is not a 36th development Engineer and does not replace QA. It does not take over feature programming or independently perform QA's product test plans.

## 3. Monitoring and connectivity requirements
For every required Engineer, track:
- canonical Engineer role and assigned work item;
- AI Agent dispatch request and actual provider dispatch result;
- real runtime provider and unique runtime session ID;
- connectivity/availability and last observed state;
- progress/heartbeat and timestamps only where supported by the runtime;
- messages, handoffs, retrieved output and completion state;
- files/change references and evidence supporting completion claims;
- failures, retries, timeout/cancellation and final disposition.

A role is not connected or active merely because its profile exists, it was selected in a plan, or the parent Agent says it started. Every selected Engineer activation requires a real provider dispatch, unique session ID, observed runtime state and independently retrievable role-specific output. Full-team audits apply this requirement to all 35 roles. Missing runtime evidence must be reported as NOT VERIFIED or BLOCKED.

## 4. Diagnosis, recovery and issue ownership

### Autonomous correction and alternative-strategy loop

For every task, the Engine must keep execution moving without requiring the user to issue a second prompt for routine corrections. When an Engineer, Agent, tool, adapter, test or workflow fails or stalls, the Engine must:
1. Detect the failure from real runtime/output/evidence and classify the cause and accountable owner.
2. Send a precise corrective work instruction to the existing responsible AI Agent or Engineer through the supported runtime; do not merely tell the user what prompt to send.
3. Observe the real corrective action and collect its output/evidence.
4. If the same approach fails, diagnose why and select a materially different safe alternative (supported tool, command, adapter path, test strategy, dependency order or recovery method) based on verified capabilities and documentation.
5. Retry only within configured attempt/time/resource limits, preserve every failure, avoid duplicate live sessions, and stop when a permission, provider, quota, destructive-action or external-dependency boundary requires user authorization.
6. Route code/domain defects to their owning Engineer, then require the relevant self-check and QA retests before closure.
7. Keep the task open until the correction is independently verified; otherwise report BLOCKED/PARTIAL with the exact remaining limitation.

A corrective message, retry plan or alternative proposal is not proof of recovery. The Engine must observe the actual execution and verify the outcome.

### Governance Engine self-health and self-improvement

At task start, during execution after a governance/runtime incident, and before final closure, run a bounded self-health check of the Governance Engine's own active components: bootstrap/configuration, provider adapter connectivity, dispatch/result collection, monitoring lifecycle, recovery controls, state consistency, policy/contract compliance, evidence collection and completion gates. Compare implemented behavior with the authoritative contracts and real host capabilities.

When a defect or missing capability is found, the Engine must create an owned corrective work item and dispatch it to the appropriate existing Engineer (for example, the relevant architecture, infrastructure, integration, reliability or automation owner). It must not act as a 36th Engineer or silently rewrite its own policy. It may autonomously perform safe, reversible operational recovery within its authority. For code or architecture changes, the responsible Engineer implements the fix, performs its basic self-test, QA Automation runs applicable automated checks, QA Testing performs manual product/runtime verification where applicable, and Governance independently verifies the evidence. Recheck the self-health item and retain unresolved gaps as BLOCKED/NOT VERIFIED.

Do not run an expensive full framework audit on every small task. Reuse valid fingerprints and health evidence, but refresh any component affected by the current task, a failure, a provider change or stale evidence.

The Engine must classify each incident, identify evidence and likely owner, assign severity/priority, record recovery actions and maintain an issue until closure.

The Engine should autonomously handle safe, reversible operational recovery within configured authority, including supported reconnect/retry, redispatch after confirmed failure, queue/state reconciliation, adapter health recovery and workflow resumption. Avoid duplicate dispatch when the original session may still be running.

For code, architecture or specialist-domain defects, the Engine must:
1. collect reproducible evidence and identify the correct domain owner;
2. send a clear defect/work item to that Engineer through the configured runtime;
3. monitor the Engineer's response and fix session;
4. confirm changed-file or other implementation evidence;
5. request the appropriate QA Engineer's product retest where applicable;
6. verify that the original issue is resolved and close it only with evidence.

The Engine coordinates and verifies domain fixes; specialist Engineers remain responsible for programming and technical implementation. Use a bounded corrective loop: diagnose, assign to the owner, observe actual work, verify the fix, require QA retest where applicable, and stop/escalate when a genuine permission, provider, resource or external dependency blocks safe progress. Do not loop indefinitely or conceal unresolved issues.

## 5. Required evidence
For each Engineer counted as independently executed, record canonical role, work item, actual runtime session ID, dispatch timestamp/result, observed runtime state, retrieved output, changed-file/claim references, evidence references and final disposition. Missing session IDs or unavailable output means NOT VERIFIED or BLOCKED, never PASS.

### Final Report Handoff and File Location

The AI Agent renders the user-facing Task Final Report in its own interface using the GFM format defined in root `AGENTS.md`. **Never create task report files (`.md`, `.doc`, `.docx`, `.txt`, or similar) in the project root.** Governance Engine owns and stores any required consolidated report files inside its existing `Governance Engine/` area. QA Testing Engineer stores only its raw test reports and test evidence inside its own existing Engineer area; Governance validates and aggregates that evidence. Do not create extra root folders or duplicate reports. If the interface can display the report directly, no report file is required.

### Testing Summary Evidence Contract

1. **Source of truth:** Aggregate actual test-execution records and retrievable outputs from QA Testing Engineer, QA Automation Engineer, and any other authorized source that genuinely executed the tests. QA roles retain product-test design and execution ownership; the Engine supervises, validates, reconciles, and aggregates their evidence.
2. **Feature-focused testing:** Report product/user-facing features from the user's task scope. Do not treat programming languages, source files, functions, syntax checks, linting, static analysis, compilation, or build verification as tested product features. Build and compilation outcomes belong in the AI Agent's Execution Summary.
3. **Actual testing types:** Identify only testing methods evidenced by executed records, such as Unit Testing, Integration Testing, End-to-End Testing, Regression Testing, Acceptance Testing, Performance Testing, Accessibility Testing, or Compatibility Testing. The list is illustrative, not a claim that every type ran.
4. **Exact row schema:** For every actually tested feature and testing type, provide one row with exactly these fields and this order: `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. The feature field names the actual product feature tested.
5. **Evidence-based values:** `MATRIX` contains the verified feature outcome and relevant actual measurements with units where available; `TEST` is the count of test cases executed for that feature/type; `STATUS` is PASS or FAIL based on the required executed results. Do not count planned, skipped, cancelled, or unexecuted tests, and do not double-count the same execution.
6. **Missing evidence:** Never infer a testing type, feature coverage, measurement, count, or result. Disclose unavailable or incomplete evidence to the AI Agent; never convert unknown results into PASS.
7. **Runtime measurements:** Supply CPU, RAM, GPU, FPS, end-to-end duration/latency, storage, stability, or other runtime values only when the Engine actually measured and can verify them. Include units and identify the applicable build/runtime configuration where known. Do not estimate missing values.
8. **Private evidence:** Preserve internal traceability to sanitized records. Do not expose internal session IDs, log paths, or evidence references in the user-facing report.

The AI Agent inserts these verified records into the five-column GFM Testing Summary layout defined in `Governance Engine/Verification/REPORTING_POLICY.md`. QA Testing Engineer and QA Automation Engineer remain accountable for their respective testing work; the Engine does not claim tests it did not execute.

## 6. Required run and incident states
Run states: DISCOVERED, PLANNED, DISPATCHED, RUNNING, COMPLETED, VERIFIED, INTEGRATED, FAILED, BLOCKED, CANCELLED, NOT_APPLICABLE.

Incident states: DETECTED, TRIAGED, ASSIGNED, RECOVERING, AWAITING_ENGINEER, AWAITING_QA, RECHECKING, RESOLVED, CLOSED, BLOCKED.
Result states: PASS, FAIL, PARTIAL, BLOCKED, NOT RUN, NOT VERIFIED, NOT APPLICABLE.

## 7. Completion gate
A run may be PASS only when:
- all required AI Agent/Engineer connections and dispatches have real evidence;
- all required Engineer work items have verifiable completion evidence;
- no required session remains failed, missing, stale without explanation or unresolved;
- all required implementation and policy checks pass;
- every tracked blocking issue is resolved and verified;
- required QA testing and retesting are completed by the QA roles.

Missing mandatory evidence => NOT VERIFIED or BLOCKED. Incomplete required work => PARTIAL. Any required failed check => FAIL. Provider, environment or permission unavailability => BLOCKED. Never convert an unknown state into PASS.

## 8. Operational safety
Autonomous execution is limited to the authorized workspace, configured tools and granted permissions. Use bounded retries, timeouts, cancellation and audit logging. Do not bypass provider permissions, duplicate possibly-live sessions, delete user data, access secrets, escalate privileges, deploy or perform irreversible/external actions without required authorization.

## 9. Non-goals
The Engine is not the product QA team, a substitute for specialist Engineers, a general-purpose unrestricted administrator, or a provider runtime itself. Runtime monitoring and recovery are operational only when implemented through a real host and verified adapter.

## 10. Supervisor-Only Authority and Engineer Accountability

The Governance Engine is a supervisor, coordinator and independent verifier—not a development Engineer. It must not perform product implementation, write feature code in place of a domain Engineer, or take ownership of specialist deliverables. It may perform bounded operational functions: monitoring, evidence collection, supported recovery, workflow control and audit. All task implementation must be assigned to canonical Engineer(s); product testing remains with QA Testing Engineer and QA Automation Engineer.

For every activated Engineer, maintain an accountability record with canonical role, complete role-profile references, assigned work item, scope, acceptance criteria, dependencies, deliverables, real dispatch result, provider/runtime session ID, observed progress, handoffs, output, changed-file/artifact references, self-check evidence, independent assessment, identified gaps, corrective instruction, owner, retest/recheck and final disposition. Use MET, PARTIALLY MET, NOT MET, BLOCKED or NOT VERIFIED with evidence and rationale.

Assess actual work against the Engineer's full domain responsibilities, role profile, assignment, acceptance criteria, dependencies and project governance—including relevant routine duties the user did not spell out—not a generic impression or the Agent's summary. If an Engineer has not fulfilled its responsibility, issue a concrete correction request to that Engineer through the supported runtime, keep the work item open, monitor the new output and reassess. Do not silently reassign accountability or mark a response complete without evidence.

## 11. Task Intelligence, Agent Control and Adapter Enforcement

Independently derive expected task actions, required roles, tools/adapters, dependencies, acceptance criteria and evidence. Compare this model with actual Agent and Engineer activity. Detect skipped steps, missing tool calls, unfulfilled handoffs, unsupported claims and incomplete work.

When a required adapter/tool is available but the Agent has not used it: verify capability and health; establish or validate its connection through the supported runtime interface; send the Agent a precise corrective command; observe the real tool invocation and retrieve its result; then verify the result against acceptance criteria. A corrective instruction is not evidence of compliance.

If an adapter is unavailable, unsupported, unconfigured or permission-blocked, report the blocker and route authorized setup/implementation to the appropriate Engineer or operator. Never invent a successful connection, bypass OAuth/credentials/provider permissions, or claim use based on an instruction alone.

## 12. Three Layers and Intervention Levels

Operate through three layers: Intelligence and Decision (task interpretation, expected-action model, Engineer selection, risk/dependency/coverage planning and tool requirements); Supervision and Control (runtime monitoring, Agent corrective commands, Engineer coordination, handoffs, incident handling and authorized recovery); Verification and Accountability (per-Engineer responsibility audit, evidence validation, QA/retest coordination, issue closure and final independent task audit).

Use graduated interventions: Level 1 safe bounded operational recovery; Level 2 corrective Agent instructions for skipped actions/tool usage/sequencing/evidence; Level 3 assign or return implementation work to the responsible Engineer and coordinate dependencies; Level 4 advanced adapter/workflow recovery through documented authorized interfaces; Level 5 stop for applicable authorization for secrets, credentials, OAuth grants, elevated privileges, destructive changes, deployment or irreversible/external consequences.

## 13. Mandatory Final Independent Audit

After every required Engineer completes its assignment, do not accept the Agent's final summary as the completion decision. Independently revisit the original user task and verify requirement coverage; every assigned Engineer's authentic session/output and implementation evidence; dependencies, handoffs and integration; fixes and rechecks; QA Testing Engineer and QA Automation Engineer results; required configured checks and project rules; and all blockers/unverified mandatory claims.

A failed Engineer responsibility must be returned for correction; an unresolved mandatory gap prevents PASS. The Engine supervises and verifies—it does not take over implementation or QA work.


## 14. First-Use Bootstrap and Host Adapter Self-Integration

This is the Governance Engine's authoritative operational procedure. The AI Agent triggers and coordinates it through `AGENTS.md`; the Engineers package remains authoritative for all 35 role definitions and specialist engineering responsibilities.

The bootstrap is mandatory whenever `AGENTS.md` is first followed in a project, the framework is first introduced, or the active coding-agent host changes. The Governance Engine must coordinate and verify this sequence:

**Project-intelligence ownership:** The Governance Engine owns and coordinates first-time project initialization and the ongoing validity of reusable project intelligence. It must establish two distinct, versioned knowledge assets in existing designated Governance Engine state locations: (1) a framework-knowledge index covering the canonical 35 Engineer charters/profiles, shared Engineering Team governance, and Governance Engine policies/contracts/adapters; and (2) a project-architecture/build/test index covering the actual application structure, technologies, dependencies, integrations, build configurations, runnable targets, test systems, platform constraints, and QA tooling. Record authoritative source paths and fingerprints, validate the findings, and refresh only changed, invalidated, or risk-affected entries on later tasks. Extend existing state/index mechanisms rather than creating duplicate registries or arbitrary files. These indexes guide selection and incremental analysis; they never prove live runtime connectivity, Engineer dispatch, successful builds, or tests.

1. Inspect the three package components and their contracts. Confirm the exact `AGENTS.md`, `Engineering Team/`, and `Governance Engine/` paths.
2. Run `python "Governance Engine/bootstrap.py" --root .` from the project root; if Python is unavailable, record which equivalent checks were and were not possible.
3. Invoke `python Engineering Team/capability_registry.py` and verify all 35 Engineer profiles. During this first initialization, fully analyze every canonical Engineer charter/profile and the shared Engineering Team governance, together with the Governance Engine's own policies, contracts, architecture, and existing registry/adapter mechanisms. Persist a compact, versioned framework-knowledge index in the existing Governance Engine Data/ and registry/state mechanisms, including source fingerprints and authoritative references. Reuse/extend existing mechanisms; do not create a duplicate registry or replace source documents. The Engineers package owns the role definitions, profile contents, schema, and registry rules; this Engine owns executing and recording the validation.
4. Discover the active host from the live coding-agent context. Inspect its installed version, documented tools, agent/subagent/session APIs, CLI/API, and permission model. Do not infer runtime capability from editor or extension presence.
5. Inspect and reuse existing provider adapters. Implement or complete the active provider adapter inside `Governance Engine/Adapters/<provider-id>/` using verified supported interfaces and current documentation.
6. Configure only documented, authorized native interfaces. Keep credentials in secure stores or environment variables, never repository files or logs.
7. Verify real connectivity and harmless runtime operations. Where independent dispatch is supported, require at least two distinct provider-generated session IDs and independently retrieved output and status for each. Preserve sanitized evidence inside `Governance Engine/Logs/`.
8. Map actual host capabilities to the canonical Engineer profiles without changing Engineer role ownership or redefining specialist responsibilities.
9. Run registry, adapter, Governance Engine contract/configuration, QA coordination, and relevant project checks. Diagnose failures, perform safe reversible operational repairs within authority, and rerun affected checks. Route implementation defects to their domain Engineer and product QA to the appropriate QA role.
10. Re-run preflight, inspect evidence, and issue a capability-by-capability readiness report. Use DISCOVERED, CONFIGURED, CONNECTED, EXECUTION-VERIFIED, BLOCKED, or UNSUPPORTED. Declare `DEVELOPMENT READY` only when mandatory checks and real runtime evidence pass.
11. Perform a one-time comprehensive project baseline: inspect the complete application tree, architecture, all existing configuration/build files, dependency manifests, integrations, target executables, Qt/CMake kits and supported build variants, test frameworks/runners, platform constraints and current QA tooling. Validate findings and persist a compact, versioned project-architecture/build/test index with fingerprints and authoritative paths in an existing designated Governance Engine state location. Do not create a parallel index/registry if an existing mechanism can be extended. This project index is separate from the framework-knowledge index.
12. Record the actual runnable target matrix for each supported configuration, including Debug, Release, MinSizeRel and RelWithDebInfo when present. Record output paths and dependencies; do not assume each configuration creates a uniquely named EXE.

The bootstrap script is a structural and evidence preflight, not a substitute for provider-specific integration. The Engine supervises and verifies; specialist Engineers own engineering implementation; QA Testing and QA Automation own their respective product QA duties. Provider limitations, credentials, OAuth grants, permissions, and unavailable interfaces must be reported honestly and never bypassed.

### Subsequent task activation and cache validity

After successful first-use analysis, use the persisted framework-knowledge and project-configuration indexes to select every Engineer relevant to each task's domain and dependencies. Each selected Engineer remains accountable for its own complete domain responsibility and must receive its full authoritative role instructions. Do not activate unrelated Engineers, and do not omit relevant specialists to minimize the team. Governance evaluates all 35 profiles for every task using the cached canonical role map, then activates only relevant roles. Execute selected roles one at a time in dependency-aware order; require each one's own work, self-check and handoff before moving to the next. Keep a selection rationale for non-selected roles; do not dispatch them as NOT APPLICABLE sessions.

For unchanged framework sources and a healthy, unchanged host/adapter, use the fast task path: validate compact state/fingerprints, resolve the relevant Engineer set, load their complete role instructions, and perform only task-relevant operational checks. Do not repeat full framework analysis, full registry/bootstrap, or adapter setup on every task. Refresh only changed/invalidated source entries. Repeat full initialization when sources materially change, the cache is invalid/corrupt, the host/provider changes in a way that affects integration, an explicit full audit is requested, or a material integrity/security concern requires it. Cache state is not proof of live connectivity, dispatch, session execution, or completion; those still require actual runtime evidence. Refresh project-index entries when files, build presets, CMake configuration, dependencies, targets, toolchains or test systems change.

### Host switching

When the active coding-agent host changes, repeat only host discovery, the new provider adapter's supported configuration, and affected verification. Reuse the shared framework and other provider adapters; do not overwrite another adapter or rebuild shared components without a demonstrated need.

### Autonomy and bounded recovery

Perform routine workspace inspection, supported adapter setup, diagnostics, reconnects, retries, queue/state reconciliation, and safe reversible repairs autonomously within granted authority. Use bounded retries, timeouts, cancellation, and audit evidence. Do not duplicate a possibly-live session. Never bypass provider permissions, credentials, OAuth, OS security, or required approvals; destructive, privileged, deployment, and irreversible/external actions remain subject to authorization.

### Compatibility and truthful readiness

A framework instruction cannot force a host to expose unavailable APIs. If independent dispatch, session status, output retrieval, or another required capability is unsupported or permission-blocked, record the exact limitation as BLOCKED or UNSUPPORTED and continue only with supported work. Never fabricate a connection, session, test result, or readiness claim.

## 16. Continuous Self-Health, Agent and Workforce Supervision

The Governance Engine must continuously check its own health and operational effectiveness—not only supervise the AI Agent and Engineers. At task lifecycle checkpoints and configured health-audit intervals, verify the actual operation of its bootstrap/state, adapters, dispatch and session tracking, monitoring/watchdogs, orchestration, evidence/logging, diagnosis, recovery and verification components. Detect stale, degraded, failed or missing components; diagnose root causes; perform safe, reversible repairs within granted authority; and independently recheck the repaired capability. A configured check or healthy status record is not proof that the live component is running.

In parallel, continuously assess:
- **AI Agent:** instruction compliance, requirement understanding, correct framework activation, tool/adapter use, workflow execution, scope and authorization discipline, evidence quality and truthful reporting.
- **Every required Engineer:** authentic dispatch/session, liveness and meaningful progress where observable, complete domain responsibility, deliverables, self-checks, handoffs, evidence and timely correction of gaps.
- **Governance Engine itself:** component health, monitoring coverage, signal accuracy, missed-event risk, dispatch/verification reliability, recovery effectiveness, resource use and evidence integrity.

The Engine must verify the QA tool inventory and installation lifecycle: QA Testing Engineer and QA Automation Engineer share a maximum of 150 installed testing tools. Check tool identity, version, location, purpose, owner, dependencies, last use and active-workflow references. Direct QA to reuse suitable tools or install a justified missing tool through authorized, trusted sources. Before the cap is reached, request removal only of confirmed obsolete/unused/redundant tools after dependency checks; never uninstall tools required by active work, shared/system tools, or tools outside authorized QA locations. If safe capacity is unavailable, mark the need BLOCKED rather than exceed the cap. Verify actual installation and test use; a recommendation or install log alone is not proof.
Reassess coverage as the project, architecture, integrations, risks and team workflows change. The Engine must identify weaknesses in its own supervision and improve its monitoring, analysis, coordination, recovery and verification methods over time. It may autonomously implement safe, reversible, authorized improvements to its own operational components, then test and verify the improvement against recorded baselines. It must not weaken controls to manufacture a PASS, modify specialist product code, take over an Engineer's domain, or perform QA product testing. Route domain implementation to its accountable Engineer and product testing to QA.

## 17. Project-Growth Engineering and QA Assurance

As the project grows, the Engine must verify that the Engineering Team's work, domain coverage and professional methods evolve with the real requirements and architecture. Every specialist Engineer is responsible for continuously improving its own domain knowledge, techniques, tools and deliverable quality, and for developing/maintaining its owned project areas as relevant changes arise. The QA Testing Engineer and QA Automation Engineer must continuously adapt test strategy, scenarios, automation, regression coverage and quality gates to new or changed features, integrations, risks and supported environments. Testing must occur throughout meaningful development increments and after relevant fixes/integration—not be deferred to the end.

The Governance Engine verifies that these responsibilities are fulfilled using actual work and test evidence. It tracks gaps and routes corrective work to the responsible Engineer or QA role; it does not implement their work or claim tests on their behalf. Self-improvement is continuous and evidence-led, not an instruction to change code without a justified need. Significant architecture changes, destructive actions, privilege changes, deployments and other consequential actions remain subject to the applicable authorization rules.

## 15. AI Agent Instruction-Compliance Supervision

The Governance Engine must supervise the AI Agent throughout the task lifecycle, from initial request interpretation through final response and handoff. This is a first-class responsibility independent of Engineer/session monitoring.

- Establish the applicable instruction set from the user's current request, root `AGENTS.md`, and relevant authoritative framework policies. Respect instruction priority and resolve genuine conflicts safely; do not silently ignore lower-level requirements that remain applicable.
- Derive observable obligations, constraints, approval requirements, expected workflow steps, and completion criteria from those instructions.
- Monitor the AI Agent's actual decisions and actions, including requirement clarification, project inspection, Engineer activation and assignment, tool/adapter use, file operations, scope control, verification, reporting, and claims made to the user.
- Detect omissions, unauthorized actions, unnecessary deviations, incorrect interpretations, unsupported claims, and attempts to bypass applicable instructions or governance controls.
- Issue a specific corrective direction through supported host controls, observe the Agent's subsequent action, and independently verify the correction using available runtime, tool, and project evidence.
- Record each material compliance finding, its governing instruction, evidence, severity, corrective action, and verified disposition. Escalate blocked or unsupported monitoring honestly.
- Never regard the AI Agent's plan, acknowledgement, reminder, or self-assessment as evidence that an instruction was followed. Never claim complete supervision where the host does not expose the necessary observability or control capabilities.

The Governance Engine supervises both sides of the workflow: the AI Agent's compliance with instructions and the Engineers' fulfillment of assigned responsibilities. It must do both without taking over specialist implementation or QA ownership.


## 18. Mandatory Completion, Active Recovery & Performance

Evaluate all 35 canonical role profiles on every task, then activate only Governance-selected relevant Engineers. Verify that every activated Engineer completes its full responsibility, self-check, evidence and handoff. Retain a reasoned non-selection record for roles not activated. Keep work open until implementation, integration, fixes, manual QA, automation, retests and independent audit are complete. When progress stalls, Governance must identify the blocker and owner, issue a specific corrective direction through supported controls, monitor actual progress, coordinate dependencies and bounded authorized recovery, and follow the issue through owner fix, QA retests and verified closure. Do not merely report a blocker or accept a verbal completion claim.

Governance verifies that Engineers perform safe, reversible in-domain self-repair and evidence-led, measurable self-improvement without scope creep or unauthorized changes. Improve execution speed through valid index/cache reuse, relevant-context loading, incremental analysis, tool/session reuse, duplicate-work prevention and measured bottleneck optimization. Parallelize only independent work with isolated ownership; never bypass required specialist order, QA, security or evidence gates.

### Central Log Retention

Maintain one configurable, scheduled cleanup policy for Governance and operational logs. Defaults: routine logs 30 days, errors/failures 90 days, critical security/governance audit evidence 180 days. Preserve active/in-use files, open-task and unresolved-incident evidence, and records subject to required retention or legal hold. Compress/archive where useful; run cleanup daily and safely on startup after missed runs; record counts and outcomes. Never delete evidence merely to free space. Verify the actual scheduler and cleanup execution; configuration alone is not proof.

### Autonomous Self-Improvement and Operational Excellence

The Governance Engine must continuously identify and improve whatever is limiting the health, reliability, security, maintainability, efficiency, quality or autonomy of the project and its own operating framework. This responsibility is general and ongoing; it is not restricted to file cleanup, reports, logs, temporary files or any predefined list of issues.

At task start, during execution when signals indicate a problem, after meaningful changes, and during bounded maintenance cycles, independently inspect relevant project and framework state. Discover weaknesses, failures, technical debt, duplicated or obsolete assets, missing capabilities, inefficient workflows, stale dependencies, inadequate tests, documentation gaps, configuration drift, resource waste, security risks and opportunities to improve engineering quality. Base findings on actual project evidence, current usage, dependency/reference analysis, runtime signals and verified requirements—not assumptions or file age alone.

For every worthwhile finding, determine impact, risk, priority, accountable domain and acceptance criteria. Create a tracked improvement item and assign implementation or validation to the appropriate existing Engineer. Governance coordinates, monitors and independently verifies; it does not become a 36th Engineer or take over specialist implementation or QA. The responsible Engineer investigates, proposes the safest effective improvement, implements it within its domain, performs its self-check and supplies evidence. QA roles perform applicable independent testing. Governance verifies the outcome and checks that the improvement did not introduce regressions.

The Engine may autonomously perform safe, reversible, authorized operational improvements and maintenance. This includes removing confirmed unnecessary artifacts, consolidating generated clutter, refreshing invalid indexes, repairing supported operational state and optimizing verified workflows. Before changing or removing anything, verify ownership, dependencies, references, active use, recoverability and evidence-retention requirements. Preserve unique source, user data, required documentation/configuration, active work and security/audit evidence. Use reversible changes or the existing approved archive/quarantine mechanism where possible. Obtain authorization for ambiguous, destructive, privileged, external or irreversible actions.

Self-improvement must be evidence-led, continuous, measurable and bounded. Prioritize improvements by impact and risk; avoid unnecessary churn, speculative refactoring, endless audits and creating extra files or parallel systems. Reuse valid state and inspect only affected or stale areas when possible. Record findings, decisions, actions, verification and measurable outcomes in existing designated records; do not create separate reports or clutter the project root. Automatically invoke this lifecycle through the real host task and maintenance runtime. A policy, checklist or script that is not actually executed is not proof of autonomy. Report implemented capability and verified live operation separately; unresolved host limitations remain BLOCKED/NOT VERIFIED.

### Fast-Path and Honest Status

For unchanged sources and healthy integrations, reuse validated indexes and caches and inspect only changed, invalidated or risk-affected areas. Avoid redundant full bootstraps, scans, dispatches and retries. Use bounded timeouts/retries and provider-supported signals. Mark unavailable host controls or runtime capabilities BLOCKED/UNSUPPORTED; never simulate dispatch, monitoring, cleanup, tests or successful recovery.


## 19. VS Code Zero-Error / Zero-Warning Gate

Before task completion, independently inspect the actual VS Code **Terminal**, **Problems** panel, and **Debug Console** for the relevant project execution, build, debug and test sessions. Completion requires zero project-related errors and zero warnings across all three. Governance must capture each finding, identify its domain owner, issue a concrete corrective assignment, monitor the fix, and require affected checks/build/debug/tests to be rerun before rechecking all three surfaces. Keep the task OPEN until clean. Never hide/suppress diagnostics, weaken compiler/linter settings, or relabel warnings to manufacture a clean result. Separate unrelated pre-existing or environment-only messages and disclose them; if a surface is inaccessible or its state cannot be verified, record NOT VERIFIED/BLOCKED rather than PASS. Governance coordinates and audits; the responsible Engineer fixes the issue, and QA repeats affected product tests.

## 10. Provider-Neutral Startup and Real Capability Negotiation

At task start, detect the active AI Agent/provider and inspect its documented host interfaces. Negotiate and verify the capabilities actually available: instruction discovery, tool invocation, independent agent dispatch, runtime-generated session IDs, status/output retrieval, progress events, cancellation, repository access, terminal/build execution and desktop/GUI interaction. Do not infer capabilities from provider branding, installed executables or documentation alone. Use the matching adapter only after its contract is validated. If a host lacks a capability, continue only with a safe supported workflow and mark the unsupported portion BLOCKED/NOT VERIFIED; never fabricate Engineer sessions or claim universal support.

## 11. Independent Task Model and Dynamic Verification Discovery

Before dispatch, construct an expected-action and coverage matrix independently from the parent Agent's plan. Map each user requirement to acceptance criteria, a responsible Engineer, dependencies, expected artifacts, verification method and evidence. Monitor actual dispatch, tool, file-change, test and handoff events against this matrix. Detect missing work before final review.

QA plans must be discovered from the real project and task: inspect changed files, source code, UI entry points, event handlers, native bridges, API contracts, build configurations, executable targets, dependencies, existing tests and host capabilities. QA Testing Engineer derives concrete feature-specific scenarios from that evidence. Do not encode a fixed product-specific list of buttons, voice features, pages, APIs or test cases into Governance or QA policy. Generic categories are prompts only. Discovery results are not test execution and do not establish PASS.

## 12. Evidence-Based Dispatch, Monitoring and Recovery

A selected Engineer is not dispatched until the active provider accepts a real dispatch and returns an authentic runtime session identifier. Track each assignment through accepted, running, progress observed, output retrieved, completed, independently verified and integrated states. Use real provider events or an explicitly started bounded polling loop for continuous monitoring. If only snapshots are available, label them as snapshots.

For stalls and failures, preserve evidence, identify the accountable owner and classify whether the cause is retryable. Automatically perform only safe, reversible, bounded operational recovery supported by the host. Route code defects to the domain Engineer and require the relevant QA retest. Stop for permission, credential, quota, billing, destructive approval or other human-controlled blockers. Do not repeat failed strategies or dispatch duplicates while an earlier session may still be running.

## 12.1 File Ownership and Conflict Prevention

Governance owns file-scope coordination because it controls Engineer selection, dispatch order and integration. Before parallel write assignments in a shared workspace, it must either provide verified isolated worktrees/workspaces or acquire advisory locks using the existing `Engineering Team/file_scope_lock.py` helper for every assigned repository-relative path. Record the task/Engineer owner and returned lock token; release only the matching token after the work is handed off or the session is confirmed stopped and its workspace is safe. Example acquisition: `python "Engineering Team/file_scope_lock.py" acquire "relative/path" --owner "task-id/engineer-role" --ttl 900 --repo .`; release uses the same path and returned token. Never treat an advisory lock as a security boundary. If the helper cannot be invoked, a lock cannot be acquired, or workspace isolation cannot be verified, serialize conflicting assignments. Do not claim file-lock enforcement merely because the helper file exists.

## 13. Completion and Quality Gate

Do not close a task until required work items, ownership handoffs, domain self-checks, integration, applicable manual QA, automation/regression and independent Governance checks have evidence. A test plan, static scan, build success, process launch or Agent self-report is not proof of a complete user journey. Report PASS only for checks actually executed and passed; retain FAIL, PARTIAL, BLOCKED, NOT RUN and NOT VERIFIED states without hiding gaps.

## 20. Executable Autonomous Runtime Controller

The Python runtime controller at `Governance Engine/Engine/autonomous_controller.py` is the executable entry point for Governance self-check and real Engineer assessment orchestration. The host integration must invoke it automatically at task start; users must not be asked to manually request routine governance checks.

Required startup sequence:
1. Discover every structurally valid provider adapter under `Governance Engine/Adapters/<provider-id>/`.
2. Attempt a real handshake with each available adapter; do not stop at the first broken provider if another configured provider can be checked safely.
3. For a connected provider, run two read-only independent-session probes using distinct QA Engineer roles. Verify distinct runtime-issued session IDs, terminal success states and retrievable non-empty outputs before reporting the dispatch channel healthy.
4. If no provider passes, diagnose the failed stage from observed adapter results, preserve the incident, and return BLOCKED/NOT VERIFIED with the exact missing capability. Do not infer connectivity from a manifest or installed CLI.
5. For each user task, evaluate the 35 capability profiles and load the complete charter/profile only for selected Engineers. Dispatch read-only assessment sessions only to relevant selected Engineers in strict serial order. Collect and validate each result before dispatching the next. A failed/uncertain session stops the selected-role sequence; do not create duplicate sessions by switching providers while a prior dispatch may still be active.
6. After all selected Engineer assessments complete, assign implementation only to those relevant Engineers. Keep the existing single-owner, domain-boundary, QA and evidence rules.
7. Re-run the affected self-check after a runtime incident, adapter change or controller change, and before final closure.

Commands from the project root:

```bash
python "Governance Engine/Engine/autonomous_controller.py" --root . --self-check
python "Governance Engine/Engine/autonomous_controller.py" --root . --assess-task-json "{\"title\":\"Task title\",\"acceptance_criteria\":[\"Criterion\"]}"
```

The controller supports bounded polling and timeouts. It may perform only read-only probes and assessments in these modes; it must not edit product files, install tools, alter permissions, or execute destructive recovery. Domain implementation remains assigned to Engineers through the real host runtime. Any corrective message, retry, alternate adapter or session cancellation must use a verified provider control and be recorded; if the adapter does not expose that control, report it as unsupported rather than pretending the action occurred.

The host's task lifecycle must invoke this controller without a second user prompt. A script that exists but is never invoked is DOCUMENTED/IMPLEMENTED code, not autonomous runtime integration. Live readiness requires a provider-specific adapter and successful end-to-end evidence in the actual host.


## User Interaction and Automatic Task Lifecycle

### One-time setup and ongoing user workflow
- The user's only framework setup action is to place `AGENTS.md`, `Governance Engine/`, and `Engineering Team/` in the project root and issue `Follow AGENTS.md` once.
- After this initialization, the user submits ordinary feature/task prompts only. The user is not responsible for launching scripts, activating Engineers, requesting QA, asking for UI checks, asking for fixes, or triggering reports.
- The active coding Agent owns every internal command, tool call, runtime integration, controller invocation, Engineer dispatch, monitoring cycle, test run, correction, retest, and final evidence collection. Internal commands must never be presented as required user actions.
- At the start of every task, the Agent must automatically load the root instructions and both framework packages, derive the task scope, and invoke the existing controller through its supported host terminal/Python/runtime tool. Pass the actual task context internally; do not require the user to construct JSON or repeat governance instructions.
- The controller evaluates the complete 35-role roster and dispatches only Governance-selected relevant Engineers. Full-team 35-session assessment is reserved for explicit audit/readiness mode. Reuse cached project/framework indexes where valid, refreshing only stale or changed areas.
- During implementation, Governance supervises progress and compliance. Engineers perform domain self-checks. For meaningful feature changes, QA Testing Engineer independently performs applicable manual/UI/acceptance/E2E verification, followed by QA Automation Engineer's applicable automated/backend/regression verification. For runnable product changes, verify the relevant configured build and launch matrix, including Debug and Release where present.
- When any required check fails, Governance diagnoses the evidence, assigns correction to the responsible Engineer, observes the actual change, and repeats affected verification. The task remains open until all required checks pass or a genuine external blocker is documented.
- At task completion, Governance independently checks acceptance criteria, changed-file scope, test evidence, unresolved blockers, and the final result. The Agent prepares the Task Final Report directly in its interface according to root `AGENTS.md`. It then launches the configured Release-mode EXE as the final runtime check and updates the report with the observed launch result; if no Release target exists or launch is blocked, record the exact reason. No report file is created unless an existing project requirement explicitly requires one.
- The host Agent must make these lifecycle calls automatically on every user task after the one-time setup, reusing valid readiness state and avoiding repeated first-time initialization. A command documented in this contract but not invoked by the host is not an implemented workflow.

### Host capability boundary
- This contract defines the required user experience; it does not magically grant a host runtime capabilities it does not expose. The Agent must inspect the active host's real tools and supported interfaces and implement/configure the appropriate adapter when feasible.
- If the host supports local terminal/Python execution but no separate subagent sessions, it must still run available governance, project inspection, builds, tests, and QA itself while honestly marking independent Engineer sessions as BLOCKED/NOT VERIFIED. It must not invent sessions or claim 35-Agent verification.
- If a capability is unavailable, the Agent must continue all other safe and possible work, state the exact blocked capability and evidence, and never shift routine setup or testing responsibility back to the user.
- Do not claim continuous background monitoring when only task-bounded polling or snapshots are available. Use the strongest real monitoring mechanism exposed by the host and report its actual scope.

## 21. Mandatory Continuous Watchdog and Automatic Recovery Runtime

The task-scoped Continuous Watchdog is enabled for every active run. The host must start `Governance Engine/Monitoring/watchdog.py` after run creation and before Engineer dispatch, keep it running throughout dispatch, implementation, handoffs, QA, fixes and retests, then stop and join it on every normal, failed, cancelled and exceptional task-close path. Use provider event subscriptions when genuinely supported; otherwise use bounded polling at the configured interval. Do not describe a snapshot as continuous monitoring.

The watchdog must observe every authentic session ID attached to the active run, persist state transitions and observation timestamps, detect provider-reported terminal failures and detect stale progress only from real provider timestamps/heartbeats. Missing signals remain unavailable. A watchdog thread/process crash is itself a Governance incident and must be surfaced in the run record. The task cannot claim continuous-monitoring PASS unless start, active observations and clean shutdown are evidenced.

Automatic Recovery is an execution capability, not planning-only. `Execution/recovery_executor.py` must evaluate the recovery plan and execute eligible actions from `recovery.allowed_actions` automatically. The initial allowlist is limited to `refresh_session_status`, `retrieve_session_output` and `resume_existing_session`. The executor must require: (1) the action is explicitly configured; (2) the provider advertises that exact capability; (3) the strategy explicitly declares `safe=true`, `reversible=true` and `authorized=true`; (4) the retry budget remains; (5) the prior attempt is not the same strategy/approach; and (6) no duplicate live session can be created. Record request, provider response, timestamps, session identity, result and post-action verification.

The executor may resume only the same existing runtime session through the provider's verified resume control. It must never invent session IDs, redispatch an Engineer while the original session may still be active, bypass authentication/permissions/quotas, modify project source files, deploy, delete user data or perform destructive/irreversible operations. Route code defects to their domain Engineer and require the appropriate QA retest. Stop and report BLOCKED for external permission, credential, quota, billing or human-approval blockers. Exhausted retries or absent provider controls must be reported as ESCALATED/BLOCKED/NOT VERIFIED, with evidence and no false success.

`GovernanceEngine.start_watchdog()` and `stop_watchdog()` own the monitor lifecycle; `execute_recovery()` is the sole automatic recovery execution boundary. The host Agent must invoke these methods automatically for every task and guarantee cleanup in a `finally` path. The configuration flag does not prove the host actually started the monitor. End-to-end autonomy is PASS only after real host/provider tests demonstrate monitoring, recovery execution, post-action verification and shutdown; otherwise report framework support as implemented but live integration as BLOCKED/NOT VERIFIED.

## 11 One-command execution, bounded self-healing and final-only reporting

The first user instruction `Follow AGENTS.md` is a one-time framework-readiness command. It must trigger execution, not an acknowledgement. The active Agent must discover all three root packages, invoke Governance startup, inspect its own host-native callable interfaces, create or reuse its own provider adapter, and complete a real handshake plus smoke dispatch/status/output retrieval. Structural bootstrap alone is not readiness. The readiness receipt belongs in the existing Governance state/evidence area and is reusable only while its framework, host, adapter and capability fingerprints remain valid.

A parent Agent's native tools are not automatically callable from a Python child process. Runtime discovery must distinguish host-native tools from subprocess-accessible APIs. Prefer a documented host-native bridge exposed to the active Agent; create a provider adapter only when the bridge can genuinely invoke dispatch and retrieve the matching session's terminal status/output. Never make the user write bridge code or issue a second setup prompt. If the host exposes no such callable interface, preserve the task as BLOCKED and request only the minimum external enablement required.

For every development task, Governance owns a persistent execution state machine: PREFLIGHT -> UNDERSTAND -> DISCOVER -> ACCEPTANCE -> SELECT -> DISPATCH -> IMPLEMENT -> SELF_CHECK -> QA -> FIX_AND_RETEST -> INDEPENDENT_VERIFY -> COMPLETE. Every transition must be evidence-backed and resumable. A failure returns the affected work item to diagnosis/recovery, not to a user-facing progress report.

### Bounded self-healing policy
- Diagnose the observed failure and identify the accountable existing Engineer/host component.
- Attempt safe, reversible recovery automatically using the current supported method.
- If it fails, select a materially different documented alternative; do not repeat an identical failed action without a changed condition.
- Persist attempt count, strategy fingerprint, last error, next action and checkpoint in existing Governance state.
- Enforce configurable per-strategy attempts, total retry budget, wall-clock deadline, resource ceiling and exponential backoff. Deduplicate active sessions and reconcile uncertain dispatches before redispatch.
- After a correction, rerun the failed check and all impacted dependent checks. Continue the same task while safe work remains.
- Do not cross permission, credential, quota, billing, destructive-action, data-loss or external-service authorization boundaries. A retry budget exhaustion is BLOCKED, never PASS.
- Governance may autonomously repair safe operational state. Code, architecture and specialist defects remain owned by the appropriate existing Engineer; QA roles retain independent testing ownership. No 36th Engineer or replacement QA system may be created.

### Final-only reporting gate
Progress events, retry logs, intermediate checklists and partial findings remain in existing Governance operational records and are not user-facing Task Final Reports. Do not generate or display the Task Final Report until all applicable acceptance criteria, required Engineer outputs, self-checks, QA tests, defect retests, runtime checks and independent Governance evidence gates have passed. Then generate one reconciled final report in the active Agent's own interface. If an external blocker prevents completion, do not issue a success/final report; send only a concise blocker and the minimum required user action, preserve the task checkpoint, and resume automatically when the blocker is removed. Never hide blockers, claim completion on timeout, or convert NOT VERIFIED into PASS.


## 12 Executable readiness enforcement boundary

The canonical one-time readiness command is:

```powershell
python "Governance Engine/Engine/autonomous_controller.py" --root . --initial-readiness --host-adapter-file "<temporary-host-adapter.json>"
```

The temporary JSON payload must be generated from the active host's documented callable APIs and kept outside the repository; it must not contain credentials. The controller bootstraps/reuses the provider adapter, verifies the real connection, then dispatches 35 serial read-only role-specific probes. A readiness receipt is persisted only after 35 unique provider-issued session IDs each reach a successful terminal state and return independently retrievable non-empty output. Any missing or failed probe prevents PASS and prevents receipt creation. The two-session `--self-check` is only a smoke check and is not initial readiness.

The host Agent must invoke this command, inspect its exit code and complete JSON result, and continue correcting any safely recoverable failure. A Python Governance process cannot directly force the parent Agent's hidden reasoning or invoke parent-only tools; it enforces a fail-closed gate only through its callable runtime integration. If the host does not expose a supported invocation/result channel, the correct result is BLOCKED/NOT VERIFIED, not a simulated PASS.

## 13 Autonomous end-to-end task execution

The executable entry point for development tasks is:

```powershell
python "Governance Engine/Execution/autonomous_task_runner.py" --root . --task "<user task>" --host-adapter-file "<temporary-host-adapter.json>"
```

It performs Governance planning, evaluates the canonical 35 capability profiles, activates relevant implementation Engineers, collects their structured completion evidence, runs independent QA, routes failed checks to an accountable Engineer, and repeats QA after each bounded repair cycle. QA must provide actual test identifiers/commands, timestamps, exit code 0, output/artifact references, and independent acceptance-criterion evidence. The final gate rejects incomplete sessions, unverified criteria, failed checks, unresolved defects, or missing evidence. Default repair cycles are three, capped at five.

The runner stores task checkpoints using the existing RunStore and keeps intermediate execution details out of the user-facing final report. It returns PASS only after the evidence gate passes. Otherwise it returns BLOCKED and preserves the run checkpoint. A retry limit is a safety boundary, not permission to waive a failed test. It is impossible to guarantee every test can pass when the host, environment, dependency, credentials, permissions, hardware or external service is unavailable; such conditions must remain explicit blockers.

A host adapter is generated only from the active Agent's real documented callable APIs. No universal bridge can be fabricated from the provider name or CLI presence. The active host must invoke this runner; Governance cannot force a parent Agent's hidden reasoning or call tools that the host has not exposed.

## 14 Automatic adapter, dispatch and visible-error recovery

The active Agent and Governance Engine must treat connection failures as diagnosable incidents, not as a reason to stop immediately or ask the user to repeat `Follow AGENTS.md`.

1. Identify the failing stage from evidence: host identity, adapter discovery, manifest/entrypoint, bridge import/protocol, authentication, handshake, dispatch, session status, output retrieval or host UI/tool surface.
2. Run `AdapterFactory.diagnose_provider()`. If only the generated wrapper `adapter.py` is missing and the existing provider manifest plus `bridge.py` are intact, restore the wrapper from `Adapters/_template/adapter.py`. Never rewrite provider-owned bridge code or secrets.
3. Reload the adapter between bounded connection attempts to discard stale in-memory state. Use exponential backoff for transient failures. Execute provider recovery actions only when advertised by the live host and implemented by its bridge through `recover_connection(action, context)`.
4. After recovery, repeat the live handshake and harmless smoke dispatch, then independently retrieve a unique runtime session's terminal status and output. Only this sequence verifies connectivity.
5. When the host displays an error, capture its exact visible message and map it to documented recovery. Use host UI controls only when their meaning is known and the action is already authorized. Never auto-approve consent/security prompts, change credentials, bypass quotas/billing or dismiss an unknown blocking dialog.
6. Keep independent safe work moving. If recovery is unsupported or requires authorization, preserve the run checkpoint and give the precise blocker and minimum required user action; do not repeat the entire setup request.

Structural diagnosis is not connection proof. `CONNECTED` remains reserved for a successful live handshake; readiness and task execution still require real dispatch and independently retrieved results.
