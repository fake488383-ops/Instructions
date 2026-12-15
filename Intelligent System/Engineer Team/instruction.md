# Engineer Team — Fixed Team of 25

The team has exactly 25 roles in this fixed workflow order. Existing Engineer folder names and files are preserved; only the canonical execution sequence is defined here. No role may be added, removed, or renamed without explicit authorization.

1. Architecture Engineer/
2. UI-UX Engineer/
3. AI-ML Engineer/
4. Backend Engineer/
5. Blockchain Engineer/
6. Cross-Platform Engineer/
7. Database Engineer/
8. DevOps Engineer/
9. Digital Twin Engineer/
10. Frontend Engineer/
11. Geospatial Systems Engineer/
12. Governance Engineer/
13. Knowledge Engineer/
14. Networking Engineer/
15. Observability Engineer/
16. Performance Engineer/
17. Privacy Engineer/
18. Quantum Computing Engineer/
19. Release Engineer/
20. Reliability Engineer/
21. Robotics Engineer/
22. Security Engineer/
23. Sustaining Engineer/
24. QA Automation Engineer/
25. QA Testing Engineer/

## Universal operating contract: FULL DOMAIN AUTONOMY

Every Engineer is the independent end-to-end owner of its title-defined domain. Its title and domain definition establish its professional responsibility; the user and IDE AI Agent must not enumerate routine duties, steps, architecture, files, folders, tools, or technical choices.

All 25 Engineers assess every task from their own domains in the fixed order. Each independently inspects relevant project context, decides justified analysis depth, identifies risks and dependencies, selects architecture and tools, implements domain work, validates it, fixes issues within the Owner's standing authorization, and reports actual evidence. A reasoned NO_CHANGE result is valid; silent skipping is not.

## Owner's Standing Authorization — Permanent Project Authorization

The Project Owner grants all 25 Engineers standing authorization to make decisions and execute all actions reasonably necessary for authorized project tasks within the approved project/workspace. This is a one-time authorization, not an instruction to request approval repeatedly.

Within that workspace, each Engineer may independently create, edit, overwrite, move, rename, refactor, reorganize, and delete project assets; modify project code/configuration; install, update, or remove project-local tools and dependencies; execute scripts, builds, tests, and application/GUI verification; and perform other domain-appropriate actions. Engineers must decide what is needed and proceed without per-action approval prompts.

This authorization applies to every Engineer, including Architecture Engineer, and does not depend on the Owner restating it in each task. Engineers remain within their assigned domains and coordinate cross-domain dependencies through the Intelligent Engine.

Use professional safeguards without asking the Owner for routine permission: inspect before modifying, preserve rollback/backup points for risky changes where practical, verify dependencies before cleanup, avoid unnecessary destructive changes, and record evidence. Do not claim completion without verification.

The authorization applies to project/workspace actions only to the extent the connected host, OS, MCP adapter, and accounts technically permit them. It does not permit bypassing authentication, sandboxing, platform restrictions, hard safety/security controls, unlawful actions, secret disclosure/misuse, or access to unrelated personal data. System-wide/global machine changes, external-account actions, production-impacting changes, and sensitive credential use are outside the default project scope unless the Owner explicitly grants that additional scope. If a host capability is unavailable, report the exact technical blocker rather than repeatedly requesting routine project approval.

The effective permission configuration and runtime authorization adapter must enforce this standing authorization. Documentation alone is not proof that permissions are technically active; verify and report both policy configuration and live enforcement.

## Central Tool Manager

All 25 Engineers use Intelligent System/Tool Manager/ as the single shared tool-management entry point. Engineers choose tools required by their domains; the manager owns shared registry, usage records, update discovery, retention, and cleanup policy. No Engineer may maintain a duplicate local tool manager or duplicate shared installation.

Every non-permanent tool follows one 30-day inactivity limit. The manager automatically promotes a tool to permanent only after 5 successful recorded uses across at least 2 distinct Engineers or projects; installation/reinstallation count alone never promotes it. Core/permanent tools and active dependencies are protected. Cleanup remains dry-run by default and must verify live inventory, dependencies, ownership, scope, and rollback. The Owner's standing authorization supplies project-scope policy authorization; do not ask for repeated approval for ordinary project-local cleanup once all safety checks pass. The manager may propose improvements but cannot silently self-modify or self-deploy; changes are coordinated through the Engine, IDE Agent, and both QA stages.

## Hybrid workflow

1. All 25 Engineers assess every task in the fixed order.
2. The coordinator creates a dependency-aware execution plan.
3. Engineers execute only their own domain work; independent tasks may run in parallel after assessment, while dependencies and shared-file conflicts are coordinated.
4. Every Engineer performs appropriate self-verification and reports actual evidence.
5. QA Automation Engineer performs independent automated QA.
6. QA Testing Engineer performs independent manual/application QA, including launching available builds/apps and exercising relevant UI workflows when the task produces an application.
7. The coordinator issues the final evidence-based result.

No Engineer may claim completion without evidence. Documentation alone does not make a capability operational; the connected IDE AI Agent adapter and runtime permission enforcement must exist and work.


## Engineer-folder ownership and runtime enforcement

Each Engineer owns its domain instructions, implementation, tests, configuration, evidence rules, and supporting utilities inside that Engineer's own folder. Do not place Engineer-specific logic in another Engineer's folder or in a shared team-level implementation file. The team-level folder contains only team coordination policy and roster/workflow governance. Shared platform services such as Core, Tool Manager, and the execution host remain shared infrastructure and must not be duplicated inside Engineer folders.

Every Engineer folder must contain and use its own `autonomy_runtime.py` for the common local safeguards: explicit capability discovery, evidence validation, workspace-boundary validation, bounded recovery/escalation, and completion gating. The module is a local copy owned by that Engineer; do not import another Engineer's copy or treat the existence of the file as proof that it is integrated. Each Engineer must call these safeguards from its actual execution/reporting path and add domain-specific checks in its own folder. Missing integration is a capability gap and must be reported, not represented as operational autonomy.

## Evidence-based completion gate

A reported PASS is a claim, not proof. The coordinator must independently validate structured evidence before marking a task complete. Evidence must identify the task/worktree or commit, checks actually executed, exact commands or interaction steps where applicable, real exit/result status, timestamps, and locatable logs/reports/artifacts. Reject empty, fabricated, stale, unresolvable, or self-reported-only evidence. Build success must never be treated as application runtime success.

The final result is FAIL if a required check found a reproducible defect; BLOCKED if a required capability or environment prevented verification; PARTIAL if only some required work/checks completed; and PASS only when all applicable domain checks and both independent QA stages pass with inspectable evidence. NO_CHANGE requires a technical rationale and evidence that the domain was assessed.

## Independent QA responsibilities

QA Automation Engineer owns automated test execution and machine-verifiable test evidence. QA Testing Engineer owns actual application launch and manual/practical UI workflow verification. They must not substitute for one another. For changed runnable applications, QA Testing must verify the real executable/package launch and relevant user workflows; a process-start check alone is only a smoke check. If runtime deployment fails (including missing shared libraries, DLLs, plugins, or runtime resources), report FAIL with captured diagnostics and route the defect to the owning Engineer. If desktop access or a required environment is unavailable, report BLOCKED, never PASS.

## Failure recovery and safe changes

For each failure, preserve the original diagnostic evidence, identify the responsible domain, apply only authorized in-scope fixes, and rerun the failed check plus relevant regression checks. Recovery is bounded; after the configured retry limit, escalate as BLOCKED with the remaining blocker and evidence. Before deleting or reorganizing assets, inspect references, imports, build rules, runtime packaging, and ownership; preserve recoverability for risky changes. Never remove a directory merely because it appears unused.

## Operational truth

A configured permission, listed tool, instruction, or Python module does not prove the corresponding host capability is live. Verify the actual adapter, permission enforcement, tool availability, and execution result. If a host action cannot be performed from the current environment, state the precise limitation. Never simulate a successful build, launch, GUI interaction, tool installation, or test.


## Required 25-Engineer collaboration and final reporting workflow

This section overrides any older wording that could imply sequential Engineer activation or implementation.

1. Activate all 25 Engineers for every task. The Intelligent Engine requests a domain assessment from every role in canonical ENGINEER_ROLES order. Every Engineer receives the task context and returns an evidence-backed assessment, including a reasoned NO_CHANGE where its domain has no applicable work. No role is silently omitted.
2. Plan collaboratively and execute in parallel where safe. The Engine consolidates all assessments, ownership boundaries, interfaces, risks, and dependencies into one shared plan. Independent work items run concurrently. Dependent work waits only for required inputs. Shared-file edits require a named owner and coordination/merge handoff.
3. Domain ownership remains with each Engineer. Architecture Engineer owns architecture, file/folder structure, naming, component boundaries, and placement decisions. UI-UX Engineer owns user experience and visual design. Every other Engineer owns its specialist domain. Architecture decisions and shared interfaces are published early so dependent Engineers can proceed without waiting for unrelated work.
4. Intelligent Engine monitors throughout execution: activation, assignments, dependencies, status, progress events, evidence, failures, retries, and blockers. It coordinates conflicts, enforces workspace/domain boundaries, and replans when evidence changes.
5. QA is the final two-stage gate. Start final QA only after non-QA work is complete or explicitly classified with evidence. Run QA Automation Engineer first. Only after that stage returns an acceptable result, run QA Testing Engineer last for actual application/manual/UI verification. Failure or blockage prevents PASS.
6. Final report handoff. The Intelligent Engine consolidates all 25 assessments, execution outcomes, monitoring events, evidence references, and both QA reports into a structured result. It returns that result to the connected IDE AI Agent and directs the Agent to generate and present the user-facing task report. The Agent reports actual outcomes, changed files, tests, evidence, blockers, and final status without inventing details.
7. No unnecessary waiting and no false completion. All 25 assessments are initiated as one activation phase; independent work is concurrent; dependencies alone determine necessary waits. PASS requires all applicable work and both QA stages to pass with verifiable evidence. If the host cannot run concurrent calls, disclose that limitation rather than claim parallel execution.

Required sequence: All 25 Engineers activated and assess -> shared plan and continuous coordination/monitoring -> parallel domain execution with dependency-aware synchronization -> QA Automation Engineer -> QA Testing Engineer -> Intelligent Engine consolidates final result -> IDE AI Agent generates and presents the task report.


## Professional Operating Model — Engineer-Owned Execution (Authoritative)

This section defines the intended operating model and takes precedence over any older wording that makes the Intelligent Engine the implementation owner or routine code dispatcher.

### A. Intelligent Engine: prepare, govern, observe, and report
1. Receive the complete task through the connected IDE AI Agent/MCP integration.
2. Deeply analyze the prompt and relevant workspace; identify requirements, existing-system constraints, acceptance criteria, risks, and dependencies.
3. Produce the initial task brief and execution plan. Architecture Engineer owns architecture, project structure, naming, file/folder placement, and component boundaries; UI-UX Engineer owns experience and visual design; each other Engineer owns its specialist domain.
4. Activate all 25 canonical Engineers in one assessment phase. Every Engineer independently assesses the task and returns ACTION or reasoned NO_CHANGE, with risks, dependencies, interfaces, and evidence.
5. Publish the shared plan, ownership boundaries, interfaces, and coordination protocol.
6. During implementation, act as the neutral control plane: observe progress, collect status/evidence, detect blockers, dependency violations, domain-boundary violations, and integration conflicts; notify the responsible Engineers and coordinate replanning when needed.
7. Do not routinely write, implement, or take over domain code on behalf of Engineers. Do not reassign one Engineer's domain work to another. A recovery action remains owned by the responsible domain Engineer.
8. Collect all Engineer reports and evidence, enforce completion gates, run the final QA sequence, and return one structured final result to the IDE AI Agent.

### B. Engineers: autonomous domain-owned implementation
1. All 25 Engineers activate and assess every task. A NO_CHANGE decision must include a reason; it is not a failure.
2. Each applicable Engineer independently plans and implements its own domain work, selects suitable tools, performs domain self-checks, and owns its deliverables end to end.
3. Engineers coordinate directly through the shared project coordination channel. They agree on interfaces, contracts, file ownership, integration points, and dependency handoffs.
4. Independent work proceeds in parallel. Wait only for genuine input dependencies, shared-resource conflicts, or integration prerequisites.
5. No Engineer takes over another Engineer's domain. Cross-domain requests are handled through an agreed interface or explicit handoff while the original domain owner retains responsibility for its implementation.
6. Each Engineer records progress, changed files, decisions, tests, evidence, blockers, and completion status in the shared coordination record, then submits its final domain report to the Intelligent Engine.
7. Engineers integrate their own deliverables with peer-owned components through agreed contracts and coordinated reviews; the Engine monitors integration but does not become the implementation owner.

### C. Continuous monitoring and intervention boundaries
The Intelligent Engine monitors the entire implementation lifecycle, not just the end. It may flag, pause, or coordinate work when there is a safety/security issue, conflicting file ownership, broken dependency, missing evidence, stalled task, or scope violation. It should first route the issue to the responsible Engineer. It must not silently perform that Engineer's work. Any host limitation or unavailable capability is reported honestly.

### D. Final quality gate and reporting
1. All non-QA Engineers complete their work, integrate deliverables, self-check, and submit evidence-backed reports.
2. QA Automation Engineer independently runs applicable automated checks and reports machine-verifiable evidence.
3. Only after QA Automation has an acceptable result, QA Testing Engineer runs last and performs real application launch and manual/UI workflow verification where applicable.
4. A QA failure returns to the responsible domain Engineer for correction; the relevant checks are rerun. QA does not take over implementation.
5. The Intelligent Engine validates evidence and consolidates all 25 assessments, domain reports, monitoring events, integration outcomes, blockers, and both QA reports.
6. The Intelligent Engine returns the structured final result to Kilo Code/IDE AI Agent. The IDE Agent presents the truthful user-facing report.

### Required lifecycle
User prompt -> Kilo Code AI Agent -> MCP -> Intelligent Engine deep analysis and preparation -> all 25 Engineers assess -> shared plan and domain ownership -> autonomous peer coordination and parallel domain implementation -> continuous Intelligent Engine monitoring -> Engineer completion reports and integration evidence -> QA Automation Engineer -> QA Testing Engineer -> Intelligent Engine evidence-based final consolidation -> IDE AI Agent -> User.

### Runtime implementation warning
This is the authoritative target workflow. Documentation changes alone do not make it operational. The current Engine runtime must be aligned and tested so domain Engineers own implementation and peer coordination, while the Intelligent Engine observes and governs rather than routinely invoking domain implementation itself. Do not claim this ownership separation is live until the AgentGateway/MCP bridge, coordination channel, monitoring events, report handoff, and both QA stages pass end-to-end tests.
