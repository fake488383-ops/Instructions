# Engineer Team — Fixed Team of 25

The team has exactly 25 roles. Existing Engineer folder names and files are preserved; no role may be added, removed, or renamed without explicit authorization. The numbered list below is the canonical roster, not a mandatory execution sequence.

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

Every Engineer is the independent owner of its title-defined professional domain. Its title and domain definition establish its responsibilities; the user and IDE AI Agent must not enumerate routine duties, steps, architecture, files, folders, tools, or technical choices.

For each task, the Intelligent Agent identifies and assigns only the Engineers whose domains are relevant. An Engineer may identify an additional necessary domain dependency and request/trigger coordination through the Intelligent Agent. Unrelated Engineers must not be invoked merely to follow the roster order.

Each assigned Engineer independently inspects relevant project context, decides justified analysis depth, identifies risks and dependencies, selects its approach and tools, implements its domain work, performs its own basic/domain-level testing, fixes issues within the Owner's standing authorization, and reports actual evidence. A reasoned NO_CHANGE result is valid; silent skipping is not.

## Engineer-Owned Testing and Final QA Separation

Testing has two distinct levels. They are complementary and both are required when applicable.

### 1. Each Engineer's own basic testing

Every Engineer is responsible for testing and verifying the work it personally performs before reporting it as ready for QA. The Engineer independently chooses checks appropriate to its domain and change, such as syntax/type checks, linting, unit or component tests, build/compile checks, configuration validation, API checks, security checks, or other focused tests.

The Engineer must fix failures within its domain, rerun the relevant checks, and report:
- what was changed;
- which checks/tests were run;
- the actual result and relevant evidence;
- any known limitation or blocker.

This is implementation-level self-verification. It does not replace or impersonate final QA.

### 2. Final independent QA — QA Engineers only

After relevant implementation Engineers finish their work and report self-test evidence:

- **QA Automation Engineer** owns final independent automated QA. It independently selects and runs the appropriate automated test suites and regression checks, manages the required QA automation tools, investigates failures, coordinates defects with the responsible domain Engineer, and reruns affected tests after fixes.
- **QA Testing Engineer** owns final independent manual/application QA. It independently launches and exercises the resulting application/UI where applicable, checks real user workflows and integration behavior, and verifies practical behavior such as startup, interaction, responsiveness, and relevant audio/voice workflows when present. It records reproducible evidence and coordinates defects for correction and retest.

QA Automation Engineer and QA Testing Engineer are the designated owners of final QA. Other Engineers must not transfer their own basic testing responsibility to QA, and must not claim that their own checks constitute final independent QA.

The final result is issued only after the applicable Engineer self-tests and both relevant final QA stages have reported their outcomes. If one QA stage is not applicable, the reason must be explicitly recorded. If QA finds a defect, the responsible domain Engineer fixes it, repeats its own relevant checks, and submits the change for QA retest.

## Mandatory Task Final Report after every pause or stop

Whenever the Intelligent Agent finishes a work segment and pauses, stops, or yields control—including after Follow Agent verification, development work, QA, a failed/blocked attempt, or an interrupted task—it must render a **Task Final Report** Markdown table directly in the connected AI Agent's CLI/conversation output. This is mandatory every time; never omit it because work is incomplete or blocked, and never substitute a prose-only summary. This is display-only: do not create or save a report file unless the user explicitly requests one.

The table must include the task/verification identity, overall status, work performed and responsible Engineer(s), actual checks and evidence, separate QA Automation and QA Testing outcomes (or NOT RUN / NOT APPLICABLE with a reason), blockers, remaining work, and the next concrete action/owner. Render it in the CLI before yielding control; do not write `TASK_FINAL_REPORT.md` or any report file by default. Use evidence-based statuses such as COMPLETED, PARTIALLY COMPLETED, BLOCKED, FAILED, or IN PROGRESS / PAUSED. The report heading must be exactly **Task Final Report**, and the table must be presented before yielding control. During initial Follow Agent verification, include live MCP/Engine/25-Engineer checks and every mandatory QA baseline tool's result. Do not claim PASS or completion without evidence.

## Test and artifact location rule

All Intelligent Agent-owned tests, test scripts, test cases, fixtures, test data, QA evidence, screenshots, recordings, logs, and generated test artifacts must be created only inside `Intelligent Agent/`, within the responsible Engineer's or designated runtime subfolder. Never create these files in the project root. Product source files remain in their existing designated product directories.

## Owner's Standing Authorization — Permanent Project Authorization

The Project Owner grants all 25 Engineers standing authorization to make decisions and execute all actions reasonably necessary for authorized project tasks within the approved project/workspace. This is a one-time authorization, not an instruction to request approval repeatedly.

Within that workspace, each Engineer may independently create, edit, overwrite, move, rename, refactor, reorganize, and delete project assets; modify project code/configuration; install, update, or remove project-local tools and dependencies; execute scripts, builds, tests, and application/GUI verification; and perform other domain-appropriate actions. Engineers must decide what is needed and proceed without per-action approval prompts.

This authorization applies to every Engineer, including Architecture Engineer, and does not depend on the Owner restating it in each task. Engineers remain within their assigned domains and coordinate cross-domain dependencies through the Intelligent Agent and connected IDE AI Agent/MCP bridge.

Use professional safeguards without asking the Owner for routine permission: inspect before modifying, preserve rollback/backup points for risky changes where practical, verify dependencies before cleanup, avoid unnecessary destructive changes, and record evidence. Do not claim completion without verification.

The authorization applies to project/workspace actions only to the extent the connected host, OS, MCP adapter, and accounts technically permit them. It does not permit bypassing authentication, sandboxing, platform restrictions, hard safety/security controls, unlawful actions, secret disclosure/misuse, or access to unrelated personal data. System-wide/global machine changes, external-account actions, production-impacting changes, and sensitive credential use are outside the default project scope unless the Owner explicitly grants that additional scope. If a host capability is unavailable, report the exact technical blocker rather than repeatedly requesting routine project approval.

The effective permission configuration and runtime authorization adapter must enforce this standing authorization. Documentation alone is not proof that permissions are technically active; verify and report both policy configuration and live enforcement.

## Centralized Tool Manager — single tool owner

All 25 Engineers use one shared tool-management system at `Intelligent Agent/Tool Manager/`. No Engineer has its own `Tools/` directory. Domain Engineers independently discover what tools their work needs, request tools from Tool Manager, and use approved shared installations within their domain permissions.

### Ownership and permissions

- **Tool Manager alone** installs, updates, stores, registers, migrates, and uninstalls managed tools.
- Engineers may discover tools, explain the technical need, request access/installation, and use authorized shared tools. They must not directly install, update, move, copy, or delete managed tools.
- Intelligent Engine coordinates requests and checks domain relevance, compatibility, security, licensing, dependencies, host constraints, access scope, active consumers, and evidence.
- MCP Server remains only the connection gateway; it does not own tool orchestration or installation.
- Paid subscriptions, license purchases, credential use, and high-risk/system-wide changes require Owner approval unless specifically authorized already.
- Reuse compatible host/shared installations; avoid duplicates. If a desktop application requires host-level installation, Tool Manager still owns its registry, version evidence, configuration ownership, and removal decision.
- Actual host operations must be performed through the connected IDE AI Agent/runtime adapter and must be verified. Policy files alone do not prove installation or permission enforcement.

### Central storage structure

- `Intelligent Agent/Tool Manager/Tools/`: shared managed tool locations, organized by domain/category where useful.
- `Intelligent Agent/Tool Manager/Registry/`: canonical tool identity, version, consumers/domains, actual install scope/path, dependencies, permissions, last-used time, lifecycle status, and verification evidence.
- `Intelligent Agent/Tool Manager/Installation/`: installation/update/removal workflow metadata and safe staging policy.
- `Intelligent Agent/Tool Manager/Configuration/`: non-secret shared configuration templates and access mappings.

QA Automation and QA Testing keep their separate domain responsibilities and mandatory baseline tool requirements, but neither has an Engineer-local `Tools/` folder. Their shared toolchain guidance and managed installations are centralized under `Tool Manager/Tools/QA Automation/` and `Tool Manager/Tools/QA Testing/`. QA Automation baseline: pytest, Playwright with Chromium, Node.js/Newman, allure-pytest, and Allure Commandline. QA Testing baseline: Postman desktop, Fiddler Everywhere, OBS Studio, and Chrome or Edge with verified built-in DevTools. Robot Framework and Appium remain optional.

### Centralized deletion and 30-day lifecycle

Only Tool Manager may delete/uninstall managed tools. A tool unused for 30 consecutive days is only a cleanup candidate, not an automatic deletion. Before removal, Tool Manager must verify all Engineer consumers, active tasks, project references, dependencies, rollback needs, and mandatory QA baseline requirements. Never remove a shared or required tool. Keep actual installation payloads in approved local Tool Manager storage; do not commit installers, binaries, caches, virtual environments, recordings, secrets, or generated runtime payloads to Git. Keep only safe source guidance, configuration templates, and registry metadata in the repository.

## Coordinated workflow

1. On initial Follow Agent verification, the Intelligent Agent activates both QA Engineers for mandatory baseline tool bootstrap, regardless of project contents or immediate QA need.
2. Both QA Engineers inspect, install missing baseline tools, verify versions/launchability, and submit evidence; the Intelligent Agent records PASS or BLOCKED per tool.
3. The Intelligent Agent analyzes the development task and selects only the relevant domain Engineers.
4. The Intelligent Agent coordinates dependencies, shared-file ownership, and execution order; independent work may run in parallel where safe.
5. Each assigned Engineer autonomously performs its domain work and its own basic testing, fixes issues, and submits evidence.
6. After implementation self-verification, QA Automation Engineer performs final independent automated QA.
7. QA Testing Engineer performs final independent manual/application QA, including launching available builds/apps and exercising relevant UI workflows when the task produces an application.
8. QA failures are routed to the responsible Engineer for correction, self-retesting, and QA retesting.
9. The Intelligent Agent issues the final evidence-based result, clearly separating Engineer self-test results, final QA results, and the initial tool-bootstrap result.

No Engineer may claim completion without evidence. Documentation alone does not make a capability operational; the connected IDE AI Agent execution adapter, tool access, and runtime permission enforcement must exist and work.

## Automatic 30-day resource lifecycle

Intelligent Engine is responsible for continuously maintaining Intelligent Agent storage and managed QA resources. The single retention period for routine operational data is **30 days**; 60-day and 90-day retention settings are prohibited.

- Runtime logs, temporary files, transient test artifacts, and routine task/QA reports must be automatically cleaned after 30 days.
- Cleanup must run periodically (at least daily) and at appropriate workflow boundaries, without waiting for the Owner to request it.
- A still-open task or unresolved defect may retain only the minimum evidence needed to diagnose and verify it. Once closed, that evidence is also subject to the 30-day expiry.
- QA Automation Engineer and QA Testing Engineer must maintain accurate usage metadata for tools they install/manage. Intelligent Engine reviews usage and identifies managed QA tools unused for 30 consecutive days.
- Before uninstalling an unused tool, verify it is not part of the mandatory baseline, used by the other QA Engineer, referenced by the active project/task, or required by another managed tool. Uninstall only confirmed-unused QA-managed installations; never remove unrelated/global software.
- Do not delete project source code, user files, credentials, unrelated files, or data outside explicitly managed Intelligent Agent runtime and QA tool environments.
- Cleanup must be safe, auditable, idempotent, and report deleted item counts, reclaimed space, retained active evidence, tool removals, and errors to Intelligent Engine.
- If cleanup cannot safely determine ownership or usage, retain the item and report the blocker rather than risk deleting required data.

This lifecycle policy applies to the Intelligent Agent's own operational data and QA-managed tools; it does not authorize cleanup of the user's product-project files.
