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
