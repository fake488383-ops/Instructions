# Coding-Agent Integration Contract

## Purpose
This contract defines how a supported coding-agent host uses the 35-Engineer framework in a project. The framework is a specialist instruction and governance system; the coding agent remains the execution runtime.

The required architecture for real independent specialist execution is defined in `MULTI_AGENT_EXECUTION_ARCHITECTURE.md`. Read that document together with this contract before implementing or claiming multi-agent runtime capabilities.

## First-time one-prompt initialization

The first user instruction `Follow AGENTS.md` means initialize and verify the frameworks, not implement a feature.

1. Load the three root packages and run local structural/profile validation.
2. Invoke local Governance bootstrap before adapter discovery; this bootstrap must not depend on a connected provider.
3. Detect the actual host/runtime/version, permissions and documented agent/subagent APIs. Do not assume product names imply capabilities.
4. Reuse a compatible adapter or generate the provider adapter folder from the Governance template. Generate the provider bridge only from documented interfaces genuinely available and callable by the host.
5. Verify adapter loading, live handshake, real read-only smoke dispatch, status and output retrieval.
6. Verify all 35 Engineers serially with independent read-only readiness sessions. Require distinct runtime IDs, completed states and role-specific retrievable outputs; verify Governance receives and records every result.
7. Run local validators and readiness-report generation. Correct safe framework configuration defects and retest.
8. Do not create or modify product files, build/test scaffolding or project architecture during first-time readiness.

Persist a versioned readiness receipt in the existing Governance state/evidence location. Reuse it only while framework, host, adapter and capability fingerprints remain unchanged. If independent dispatch/result retrieval is unavailable, report the exact capability as BLOCKED/NOT VERIFIED. Never simulate Engineers or ask the user to configure routine adapter files.

## Mandatory context loading
Before implementation:
1. Read the project's root `AGENTS.md` when present and supported by the selected agent.
2. On first setup, read the core project profile/map, governance, integration contract, ownership, multi-agent architecture, and continuous workflow. Load other shared documents only when the task needs them.
3. On first initialization, perform a complete project baseline analysis: inventory the full project structure, architecture, source/configuration files, dependencies, integrations, build system, all supported build configurations and runnable targets, existing test systems, and project-specific runtime constraints. Validate and persist a versioned project-knowledge/configuration index with source fingerprints in the existing designated state location. Reuse it on later tasks and refresh only changed or invalidated areas. Do not repeat the full scan for every small task.
4. Discover the actual project structure and relevant existing implementation.
5. Use the cached canonical role index to enumerate all 35 canonical Engineers; refresh it only when registry/profile fingerprints change. The index accelerates roster discovery but does not replace the mandatory real, one-by-one assessment session for each Engineer on every task.
6. For every user task, process all 35 canonical Engineers one by one in a strict serial assessment pass. Load each Engineer's complete `ENGINEER.md` and `CAPABILITY_PROFILE.json`, and dispatch a real, separate read-only domain-assessment session through the active provider. Each Engineer must independently inspect the task and relevant project evidence, identify what its own domain can contribute or improve, and return either a scoped recommendation/work item or evidence-backed `NOT APPLICABLE`. Record the authentic session ID and result. Do not skip a role because keyword routing did not select it. After all 35 assessments, assign implementation only to Engineers with justified, task-relevant work; do not ask irrelevant Engineers to make unnecessary changes.
7. Use serial execution by default. Parallelize only independent work with isolated file ownership, clear interfaces, and confirmed host support.

## Mandatory pre-implementation gate

The host Agent must not begin product coding immediately after reading `AGENTS.md`. It must first initialize and connect the Governance Engine through a real supported host adapter, verify the connection, and complete the required serial read-only assessment of all 35 Engineers with authentic session IDs and retrievable outputs. Only then may it inspect/confirm file ownership and destinations and dispatch relevant implementation work. If the host adapter or required dispatch capability is unavailable, report BLOCKED/NOT VERIFIED; do not claim the Engine was connected and do not silently skip the gate.

Before any file/folder creation, inspect the existing project tree and relevant architecture. Reuse existing folders/files. Never create duplicate language folders (including `JS` or `JavaScript`), demo/mock HTML/CSS/JS, or test scaffolding just because a language or testing category is mentioned. QA Testing Engineer performs read-only discovery and tests the real product; it does not create product UI. QA Automation Engineer adds test assets only when a repeatable test is genuinely required and only within the existing test structure, unless a documented requirement proves that structure absent.

## Team operating model
- The Technical Lead Engineer coordinates the work and resolves ownership/dependency conflicts.
- The Requirements Engineer defines scope and acceptance criteria when needed.
- The Architecture Engineer and Systems Engineer handle system-level decisions when the task warrants them.
- Each implementation Engineer owns its own domain and changes.
- **Strict boundary:** each work item has one accountable specialist owner. An Engineer performs only its own domain work and basic local self-checks; it must route other specialist analysis, implementation, profiling, optimization, audits, and sign-offs to the correct Engineer. Finding a cross-domain concern does not authorize taking it over.
- **Every Engineer must autonomously discover and handle the full set of responsibilities reasonably belonging to its domain; listed duties and capability keywords are not exhaustive.** Apply `ENGINEERING_GOVERNANCE.md` to every role, merge overlapping guidance, and do not wait for the user to spell out routine domain work.
- QA Automation Engineer owns repeatable automation, test harnesses and CI.
- QA Testing Engineer independently verifies behavior and retests defects. For meaningful feature/code changes, involve both QA roles according to the continuous workflow. The separate Governance Engine supervises dispatch, progress, evidence and closure; it does not perform product QA or add another Engineer role.
- Release Engineer evaluates release readiness when relevant.
- Every task requires a serial, one-by-one assessment session for all 35 Engineers. This is the user's requested default operating mode, not an optional full-team audit. Each Engineer independently checks its own domain for task relevance, risks, missing work and useful improvements, then returns a reasoned work proposal or `NOT APPLICABLE`. Only after the 35 assessments does the coordinator create implementation work for relevant Engineers. The 35 assessment sessions must be real provider sessions with unique IDs and retrievable outputs; profile scans or parent-agent summaries do not count. Implementation remains serial by default; parallelize only independent work with isolated ownership and verified host support.
- For a full 35-role audit, all 35 roles must receive real separate runtime sessions, including roles that may conclude NOT APPLICABLE. A role-based assessment written by the parent agent is not independent Engineer execution.

## Work execution
For each task, produce a bounded plan containing outcomes, acceptance criteria, affected components, the complete ordered 35-Engineer assessment roster, each domain assessment result, selected implementation Engineers, one accountable owner per work item, dependencies, file boundaries, risks, and verification steps. Complete the assessment pass before implementation begins. Compare alternatives when the trade-off is material. Each Engineer must expand its own domain task plan by analyzing implicit responsibilities, edge cases, standards, downstream impacts, and lifecycle obligations. Execute through configured agent tools and permissions. Integrate changes only after ownership and interface conflicts are resolved.

For every Engineer counted as independently executed:
- Dispatch through the configured runtime's real agent/subagent mechanism.
- Record the runtime-generated session/run ID and actual runtime state.
- Collect that session's own output and role-specific evidence.
- Validate the result before counting it as completed.
- Do not substitute parent-agent analysis, role-labelled prose, mocks, or profile reads for a real session.

If independent dispatch is unavailable, return BLOCKED with the detected runtime capabilities. Do not silently fall back to simulated or parent-agent-only role work.

## Runtime integration requirements
The project may use a provider-specific Agent Execution Adapter around the detected active coding-agent runtime. Inspect the installed runtime and its supported interfaces before implementation; do not guess tool names or assume capabilities.

The execution adapter and coordinator must support capability detection, real dispatch, session identity, status retrieval, result collection, bounded concurrency, timeouts, cancellation where supported, error handling, scope controls, result validation, and auditable reporting. Preserve the read-only Instructions Adapter and safe repository sync boundary. GitHub remains the canonical source, while the complete `Engineering Team/` directory is synchronized as the single local runtime package at the host project root. Do not copy the entire Instructions repository into the project and do not keep duplicate active Engineer-package trees. The adapter must load the project-root `Engineering Team/` package.

The existing Python task planner/candidate selector is not itself an execution adapter. Extend or integrate the existing Engineering Coordination Engine after inspecting its current implementation; do not create duplicate orchestrators or overwrite working components without justification.

## Execution modes
### Normal task
Dispatch all 35 Engineers one by one for a read-only domain assessment on every task. Each must inspect the task and relevant evidence, then return a domain-specific improvement/work proposal or justified NOT APPLICABLE. After the full assessment pass, select only relevant Engineers for implementation. Do not let irrelevant Engineers make unnecessary code changes. Run domain self-checks during implementation, QA Testing Engineer manual product verification, then QA Automation Engineer automated/backend checks. Follow `CONTINUOUS_ENGINEERING_WORKFLOW.md`.

### Explicit full-team audit
Assess and dispatch all 35 canonical roles as separate sessions. Each role must independently assess applicability and return a role-specific result. NOT APPLICABLE is allowed only as the result of a real completed session with justification. The audit passes only when all 35 have distinct, completed, verifiable session outputs.

## Project technology constraints
Use the project's `PROJECT_PROFILE.json` as the source of truth. Current primary environment is Windows 11. Current stack is Qt 6 as the application framework; Qt WebEngine is used only to render the HTML/CSS/JavaScript/TypeScript frontend. C++ remains the core application backend, and Python remains the AI/agent layer. Keep frontend libraries separate from backend and AI responsibilities. Do not use QML, Qt Quick, Qt Widgets, or Ubuntu/Linux CI unless the user explicitly changes the project requirements.

## Verification and evidence
Run domain self-checks during implementation, then QA Testing Engineer manual GUI/E2E testing, followed by QA Automation Engineer automated/regression testing. For runnable application changes on any supported operating system, discover the actual configured build and launch matrix from project files and IDE/run profiles. Build and launch every supported, relevant target; when the project defines four runnable targets, verify all four actual targets. Do not assume fixed configuration names or executable filenames. Exercise the changed user journey in each applicable target. These are configuration variants, not necessarily four differently named EXEs. Report unavailable checks as BLOCKED, NOT RUN, or NOT VERIFIED. Preserve commands, environment, test counts, logs, artifacts, and defect/retest links.

For multi-agent execution, record each Engineer's canonical identity, work-item ID, real runtime session ID, dispatch/final state, charter/profile version or hash, assigned responsibility, inspected/changed files, findings, tests, evidence references, handoffs, and final status. Parent task reports must separate discovered, loaded, assessed, dispatched, completed, verified, and integrated counts.

## Honest implementation status
A documented contract, capability profile, or planning script does not itself dispatch specialist agents or execute code. Each coding-agent integration must be configured for that agent and verified in its actual runtime before it is described as operational. Do not claim autonomous multi-agent execution, parallelism, tool health, or successful application runtime without direct evidence.

The 35 Engineers are specialist engineering roles with separate ownership, charters, capability profiles and responsibilities. Their existence does not automatically create 35 independent AI model instances or 35 parallel processes. A configured coding agent may apply selected roles as coordinated specialist workstreams; actual independent execution exists only when the configured runtime creates separate agent sessions and returns verifiable outputs for them.

Report capability maturity separately:
- DOCUMENTED: architecture and contract exist.
- IMPLEMENTED: runtime adapter, orchestration, controls, validation and audit recording exist in code.
- RUNTIME-INTEGRATED: the configured provider environment successfully dispatches and collects real independent sessions.
- 35-AGENT VERIFIED: all 35 sessions pass the full-team audit acceptance criteria.

Do not report a higher maturity state than evidence supports.

## What the 35 Engineers represent
The 35 Engineers are the canonical specialist role library, not 35 pre-existing OpenAI model instances. Their instructions guide the coding-agent runtime. The runtime must create separate sessions when independent Engineer execution is required. The full execution architecture, evidence requirements, failure behavior and acceptance tests are specified in `MULTI_AGENT_EXECUTION_ARCHITECTURE.md`.


## Engineer Framework Responsibilities During Activation

During framework activation, the Engineers package remains the authoritative source for the 35 specialist roles and their engineering responsibilities. The coding agent and Governance Engine must respect the following ownership:

1. Load the canonical role map, engineering governance, autonomous domain-ownership standard, capability architecture, continuous engineering workflow, and relevant project profile.
2. Maintain exactly the canonical 35 Engineer roles. Do not add a 36th role or treat the Governance Engine as an Engineer.
3. Keep every role's complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` accurate, consistent with the shared schema and registry, and specific to that role's domain.
4. For each task, assess the 35-role library and activate only the smallest sufficient set. Give every activated Engineer its complete charter, capability profile, project context, bounded assignment, acceptance criteria, dependencies, and file boundaries.
5. Require each Engineer to discover and perform all routine and implicit responsibilities within its own domain, compare relevant technical alternatives, select a justified best-fit solution, and make safe domain decisions autonomously.
6. Enforce one accountable specialist owner per work item. Engineers may collaborate and hand off, but must not take over another Engineer's specialist implementation, audit, optimization, or sign-off.
7. Preserve the separate responsibilities of QA Testing Engineer and QA Automation Engineer. Domain Engineers perform basic self-checks; they do not replace independent QA.
8. Keep Engineer-owned role definitions, capability profiles, shared engineering standards, and role-specific guidance inside the existing `Engineering Team/` package. Do not place Governance Engine bootstrap, provider-adapter, session-monitoring, or operational-recovery procedures in Engineer role instructions.

The Engineers package defines and maintains role/profile integrity. The Governance Engine invokes `Engineering Team/capability_registry.py` during its own bootstrap and health checks and reports the evidence-backed result. The coordinating AI Agent ensures both packages are followed, but does not merge their ownership or duplicate their detailed procedures.

## Automatic Discovery, Provider Compatibility & Task Coverage

- Treat the active AI coding agent as an external host runtime. At startup, detect the actual host/provider identity, version, available tools, permission model, agent/subagent dispatch support, session status/output retrieval, cancellation, event subscriptions and desktop-control capabilities. Verify each capability by its documented interface and a safe runtime probe; executable presence or an advertised feature alone is not proof.
- Keep the framework provider-neutral. Use a dedicated adapter only for the detected host and implement only capabilities the host actually exposes. Do not assume every provider supports independent Engineer sessions, live progress events, GUI control or cancellation. Unsupported capabilities must be explicit as BLOCKED/NOT VERIFIED; never simulate sessions or fabricate evidence.
- Derive an independent expected-action model from the user's request before implementation. Map every requirement to acceptance criteria, an accountable Engineer, dependencies, expected deliverables, required tools, verification evidence and status. Compare actual tool/session/file events against this matrix during execution and at final review.
- Discover the real project root, source tree, UI entry points, application routes, API contracts, native bridges, build configurations, runnable targets, dependencies and existing test inventory. Reuse a valid fingerprinted project index; refresh changed or stale areas. Do not assume product technologies or create a parallel project structure.
- QA test scope must be discovered from the actual task, acceptance criteria, changed files, source/UI/API/native implementation, runtime capabilities, build matrix, dependency graph, existing tests and risk. QA Testing Engineer must derive concrete scenarios after inspecting the real feature. Do not hardcode a product-specific list of buttons, voice actions, pages, endpoints or test cases into the framework. Examples and generic categories are guidance only, never a mandatory fixed checklist.
- Discovery output is a candidate scope, not proof that a test ran. Each scenario must have a source/requirement rationale, expected result, execution method and evidence. The QA owner decides applicability; omitted, blocked, unavailable and unexecuted checks remain visible.
- For meaningful user-visible or runnable-product changes, assign QA Testing Engineer for independent manual/exploratory verification and then QA Automation Engineer for repeatable automation/regression. Derive the actual user journey from the implementation rather than assuming a particular product feature.
- Use the current file ownership and dependency model. One accountable Engineer owns each work item; protect overlapping writes with verified isolation/locks. Integrate sequentially by default and parallelize only when the host proves independent sessions and isolated file scope.
- Continuous monitoring exists only while a real host event loop, provider event subscription or bounded polling process is active. A health snapshot, planned poll or stale session record is not live monitoring.
- Recovery must be bounded, idempotent where possible, and based on observed failure. Automatically retry only safe, reversible, retryable operational failures within configured authority. Never retry permission, authentication, quota, billing, destructive-approval or other human-controlled blockers by bypassing controls.


## Engineering Team file and folder ownership

The Engineering Team owns the placement and lifecycle of its framework and Engineer-specific artifacts. Before creating or modifying a file, inspect the existing package and reuse its designated location.

- Shared Engineer registry, role schemas, shared engineering policies, coordination contracts and team-level utilities belong in their existing shared locations inside `Engineering Team/`.
- An Engineer's charter, capability profile, role-specific notes, work records and Engineer-owned supporting artifacts belong inside that Engineer's own folder: `Engineering Team/<Engineer Name>/`.
- QA Testing Engineer's manual scenarios, screenshots, test results and reports belong inside `Engineering Team/QA Testing Engineer/`, using its existing evidence or `reports/` location.
- QA Automation Engineer's framework-owned test code, fixtures, automation logs and reports belong inside `Engineering Team/QA Automation Engineer/`, using its existing `tests/` or `reports/` location. Product regression tests, when they are part of the product repository, must remain in the product's existing canonical test structure.
- Product source code is not copied into the Engineer framework. The accountable Engineer edits the product's existing source location according to the inspected project architecture; do not create parallel source trees or duplicate folders.
- The ordinary final task report is rendered in the host Agent interface. Save a persistent report only when explicitly required, inside the folder owned by the report's purpose.
- Do not create files, folders, reports, logs, tests, evidence, caches or temporary artifacts directly in the project root. Do not create duplicate test/report folders. Use existing designated locations and create a new subfolder only inside the correct owning package when genuinely necessary.
- Before handoff, verify every created or modified artifact's owner and destination. Never move or delete pre-existing user files without authorization.
