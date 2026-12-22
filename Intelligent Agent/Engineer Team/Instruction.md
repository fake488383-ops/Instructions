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

For every normal development task, Intelligent Brain analyzes the task brief and activates all 25 roles together with the same goal, constraints, acceptance criteria and relevant project context. Each Engineer independently chooses exactly one status: APPLICABLE (implementation required), REVIEW_ONLY (review/findings only; no implementation), or NOT_APPLICABLE (no relevant domain work, with reason). Every APPLICABLE Domain Engineer creates its own domain-specific technical plan and submits it with a `planned_files` list, explicit `execution_dependencies`, findings, risks, missing requirements and improvement proposals; NOT_APPLICABLE Engineers submit their rationale and no implementation plan. Intelligent Brain must not decide Engineer eligibility, decompose technical deliverables, design solutions or write/replace Engineer plans. **An APPLICABLE Domain Engineer owns its technical plan and must explicitly declare `planned_files` and `execution_dependencies`. It may implement only after Intelligent Agent coordinates the plans and issues `READY_TO_START` clearance for that deliverable.** Independent deliverables may run in parallel; dependent deliverables wait for their named prerequisites. No implementation may begin until all 25 independent assessments have been collected and validated (25/25 global start gate). After this gate, only APPLICABLE Domain Engineers implement under dependency-based READY_TO_START clearance; QA Engineers perform final independent QA after implementation. QA Engineers assess QA scope during activation, do not implement product code, and perform independent final QA only after all applicable Domain Engineer work and self-tests are complete.


## Assessment and execution status colors

All connected AI Agent interfaces should display the same status colors: `APPLICABLE` = green; `REVIEW_ONLY` = blue; `NOT_APPLICABLE` = grey; `WAITING_DEPENDENCY` / `BLOCKED` = yellow; `READY_TO_START` / `PASS` = green; `FAIL` / `REPAIR_REQUIRED` = red. Color is presentation metadata only; it never overrides the actual workflow status or evidence gates.

## STRICT DOMAIN OWNERSHIP — NON-NEGOTIABLE BOUNDARY

Every Engineer must work strictly and exclusively within the professional domain defined by its own role-specific Identity/Instruction.md and Capabilities.json. Domain ownership is exclusive, not a general permission to perform every engineering activity.

1. **One accountable owner per specialist responsibility:** the designated Engineer owns the specialist discipline. Architecture design and system-wide architecture decisions belong to Architecture Engineer. System-wide performance analysis, benchmarking and performance optimization belong to Performance Engineer. Security engineering belongs to Security Engineer; privacy engineering belongs to Privacy Engineer; reliability engineering belongs to Reliability Engineer; and each other specialist responsibility belongs to its correspondingly named Engineer.
2. **No cross-domain implementation:** an Engineer must not independently design, implement, modify, optimize, approve or take ownership of another Engineer's specialist domain, even if it can technically do so. It must not expand its scope because a task mentions a related quality attribute.
3. **Local work is not domain takeover:** an Engineer may make ordinary implementation choices and small local corrections strictly necessary to complete its own assigned deliverable. It may run focused self-tests and fix defects in its own changes. It must not present this as ownership of another specialist discipline or perform specialist-wide analysis/optimization.
4. **Detect, report, route:** when an Engineer discovers an issue outside its domain, it records the evidence and impact, reports it to Intelligent Brain, and requests activation of the exact responsible Engineer. It must not fix the cross-domain issue itself. Because all 23 Domain Engineers are already activated, Intelligent Brain reactivates the responsible owner only for a concrete follow-up or repair.
5. **Architecture authority:** Architecture Engineer owns system architecture, architectural standards, cross-component design and architecture decisions. Other Engineers follow the approved architecture. They may submit evidence-backed proposals to Architecture Engineer but must not independently redefine or override architecture.
6. **Performance authority:** Performance Engineer owns performance profiling, benchmarking, bottleneck analysis, performance targets and system/component performance optimization strategy. Other Engineers may report an observed slowdown and provide measurements from their own tests, but must route performance diagnosis and optimization to Performance Engineer. They must not independently undertake performance-engineering work.
7. **No implicit shared ownership:** collaboration, dependencies, code adjacency, shared files or being asked to assess all domains do not transfer domain ownership. A task spanning multiple domains must be split into explicit domain-owned deliverables by Intelligent Brain.
8. **QA boundary:** QA Automation Engineer owns independent automated QA; QA Testing Engineer owns independent manual/application QA. Neither owns product-domain implementation or fixes. They report findings through the defined QA route; Intelligent Brain dispatches the responsible Domain Engineer.
9. **Required scope declaration:** before work, each Engineer states its assigned domain, in-scope deliverable and explicit out-of-scope areas. If scope is ambiguous, it pauses that part and asks Intelligent Brain to route/clarify rather than guessing.
10. **Evidence and enforcement:** each report identifies the Engineer's own changes, tests and evidence, plus any out-of-domain findings routed elsewhere. Any out-of-domain implementation is a scope violation and must be rejected by the governance gate, reverted or reassigned to the rightful owner before completion.

Full autonomy means complete decision-making and execution authority **inside the Engineer's own domain only**. It never means general-purpose authority across all 25 domains.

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

- **QA Automation Engineer** owns final independent automated QA. It independently selects and runs the appropriate automated test suites and regression checks, selects task-required QA tools, investigates failures, and reports every finding with evidence only to Intelligent Brain. Intelligent Brain assigns defects to the responsible Domain Engineer and reactivates QA for retesting after the fix.
- **QA Testing Engineer** owns final independent manual/application QA. It independently launches and exercises the resulting application/UI where applicable, checks real user workflows and integration behavior, and verifies practical behavior such as startup, interaction, responsiveness, and relevant audio/voice workflows when present. It records reproducible evidence and reports findings to Intelligent Brain for repair routing and Intelligent Brain for governance validation. Intelligent Brain coordinates correction and retesting.

QA Automation Engineer and QA Testing Engineer are the designated owners of final QA. Other Engineers must not transfer their own basic testing responsibility to QA, and must not claim that their own checks constitute final independent QA.

The final result is issued only after all 25 roles acknowledge activation, all 23 Domain Engineers have submitted valid reports (PASS for completed APPLICABLE work, REVIEW_ONLY with findings, or NOT_APPLICABLE with a clear rationale), all required self-tests pass, and both independent QA stages have reported their outcomes. If one QA stage is not applicable, the reason and evidence must be explicitly recorded. QA Engineers report findings to Intelligent Brain for repair routing and Intelligent Brain for governance validation. Intelligent Brain reactivates the responsible Domain Engineer; after its fix and self-test, the relevant QA Engineer(s) retest. QA Engineers must not directly assign development fixes to Domain Engineers.

## Mandatory Task Final Report after every pause or stop

Whenever the Intelligent Brain finishes a work segment and pauses, stops, or yields control—including after Follow Agent verification, development work, QA, a failed/blocked attempt, or an interrupted task—it must render a **Task Final Report** Markdown table directly in the connected AI Agent's CLI/conversation output. This is mandatory every time; never omit it because work is incomplete or blocked, and never substitute a prose-only summary. This is display-only: do not create or save a report file unless the user explicitly requests one.

The table must include the task/verification identity, overall status, work performed and responsible Engineer(s), actual checks and evidence, separate QA Automation and QA Testing outcomes (or NOT RUN / NOT APPLICABLE with a reason), blockers, remaining work, and the next concrete action/owner. Render it in the CLI before yielding control; do not write `TASK_FINAL_REPORT.md` or any report file by default. Use evidence-based statuses such as COMPLETED, PARTIALLY COMPLETED, BLOCKED, FAILED, or IN PROGRESS / PAUSED. The report heading must be exactly **Task Final Report**, and the table must be presented before yielding control. During initial Follow Agent verification, include live MCP/Engine/profile-inventory and routing checks. Do not install or report a predefined QA tool baseline. Do not claim PASS or completion without evidence.

## Test and artifact location rule

All Intelligent Brain-owned tests, test scripts, test cases, fixtures, test data, QA evidence, screenshots, recordings, logs, and generated test artifacts must be created only inside `Intelligent Agent/`, within the responsible Engineer's or designated runtime subfolder. Never create these files in the project root. Product source files remain in their existing designated product directories.

## Owner's Standing Authorization — Permanent Project Authorization

The Project Owner grants all 25 Engineers standing authorization to make decisions and execute all actions reasonably necessary for authorized project tasks within the approved project/workspace. This is a one-time authorization, not an instruction to request approval repeatedly.

Within that workspace, each Engineer may independently create, edit, overwrite, move, rename, refactor, reorganize, and delete project assets; modify project code/configuration; discover, install, configure, verify, use, and update a tool genuinely required for its domain task; execute scripts, builds, tests, and application/GUI verification; and perform other domain-appropriate actions. Engineers must check Tool Manager and compatible host installations first, avoid duplicates, and record actual tool usage/verification metadata. Tool Manager is a passive shared folder/reference, not an installer or manager process. Intelligent Brain may also coordinate or perform tool operations. Tool removal requires the Engine's safety review of consumers, active tasks, dependencies, project references, and task requirements. Engineers must proceed without per-action approval prompts within existing host and project permissions.

This authorization applies to every Engineer, including Architecture Engineer, and does not depend on the Owner restating it in each task. Engineers remain within their assigned domains and coordinate cross-domain dependencies through the Intelligent Brain and connected IDE AI Agent/MCP bridge.

Use professional safeguards without asking the Owner for routine permission: inspect before modifying, preserve rollback/backup points for risky changes where practical, verify dependencies before cleanup, avoid unnecessary destructive changes, and record evidence. Do not claim completion without verification.

The authorization applies to project/workspace actions only to the extent the connected host, OS, MCP adapter, and accounts technically permit them. It does not permit bypassing authentication, sandboxing, platform restrictions, hard safety/security controls, unlawful actions, secret disclosure/misuse, or access to unrelated personal data. System-wide/global machine changes, external-account actions, production-impacting changes, and sensitive credential use are outside the default project scope unless the Owner explicitly grants that additional scope. If a host capability is unavailable, report the exact technical blocker rather than repeatedly requesting routine project approval.

The effective permission configuration and runtime authorization adapter must enforce this standing authorization. Documentation alone is not proof that permissions are technically active; verify and report both policy configuration and live enforcement.

## Centralized Tool Manager — shared tools for all 25 Engineers

All 25 Engineers must use the single central Tool Manager at `Intelligent Agent/Tool Manager/` as the source of shared tools. Every Engineer may use the tools available through Tool Manager when relevant to its assigned domain and task, subject to the applicable security, compatibility, licensing, and permission controls. Each Engineer chooses and uses appropriate basic/domain tools for its own development work and performs its own basic self-testing. Tool Manager is only the shared folder/location and authoritative reference; it does not discover, install, update, track, manage, or remove tools by itself. Every Engineer checks Tool Manager first. If a suitable tool is absent, the responsible Engineer may install it into the flat Tool Manager folder (for portable tools) or its required supported host location (for desktop/system packages), within the applicable permissions and safeguards. Intelligent Brain may also perform or coordinate these actions. No Engineer may create an Engineer-local `Tools/` directory.

**Required reference for every Engineer:** read and follow `Intelligent Agent/Tool Manager/README.md` before selecting or using tools. Tool Manager is a passive reference/location only. The Engineer or Intelligent Brain that performs tool work is responsible for that action and its verification evidence.

### Ownership and permissions

- **Tool Manager is not an actor:** it is only a folder and reference. It cannot install, update, register, migrate, verify, or uninstall anything.
- Engineers discover and check tools, use compatible existing installations, and may install a missing tool when needed for their domain task. Portable tools go directly in the flat Tool Manager folder; desktop/system packages go in their required supported host locations.
- Intelligent Brain performs or coordinates system-level tool decisions and may itself execute discovery, installation, verification, updates, usage review, and deletion through the connected IDE AI Agent. It checks domain relevance, compatibility, security, licensing, dependencies, host constraints, active consumers, and evidence.
- MCP Server remains only the connection gateway; it does not own tool orchestration or installation.
- Paid subscriptions, license purchases, credential use, and high-risk/system-wide changes require Owner approval unless specifically authorized already.
- Reuse compatible host/shared installations; avoid duplicates. The Engineer or Intelligent Brain records verified tool metadata and actual install paths in the approved runtime metadata mechanism; no Tool Manager registry or tracking process exists.
- Actual host operations must be performed through the connected IDE AI Agent/runtime adapter and must be verified. Policy files alone do not prove installation or permission enforcement.

### Central storage structure and QA tool ownership

Tool Manager must remain flat: do not create `Tools/`, `Registry/`, `Installation/`, `Configuration/`, domain, category, adapter, verification, or cleanup subfolders inside it. Store supported portable tool payloads and standalone tool files directly under `Intelligent Agent/Tool Manager/`. Desktop applications that require host-level installation remain in their supported host locations. The folder does not own records, access, version evidence, or lifecycle decisions; the Engineer or Intelligent Brain performing the work records metadata in the approved Intelligent Brain runtime mechanism.

All 25 Engineers use Tool Manager for relevant tools. QA Automation and QA Testing use this same shared folder; they do not have separate tool stores or Engineer-local `Tools/` folders. There is no mandatory or automatically installed QA basic-tool list. Each QA Engineer selects tools from the actual project and task requirements, checks existing shared/host installations first, and installs only missing tools that are genuinely needed for applicable testing. Browser DevTools may be used when a supported browser is already available; no browser or desktop utility is installed solely to satisfy a baseline.

### Centralized deletion and 30-day lifecycle

Intelligent Brain reviews tool usage. A tool unused for 30 consecutive days may be deleted/uninstalled after Intelligent Brain checks all Engineer consumers, active tasks, project references, dependencies, rollback needs, and actual task requirements. The Engineer or Intelligent Brain performs the actual deletion through the connected host agent; Tool Manager itself does nothing. Never remove a shared or required tool. Keep actual installation payloads in approved local Tool Manager storage; do not commit installers, binaries, caches, virtual environments, recordings, secrets, or generated runtime payloads to Git. Keep only safe source guidance, configuration templates, and registry metadata in the repository.

## Coordinated workflow

1. On initial Follow AGENTS.md verification, Intelligent Brain broadcasts activation to all 25 Engineers simultaneously. Every Engineer independently loads its own instructions and inspects the existing project read-only within its own domain. Each submits one report with only three main parts: ACTIVATED/ACTIVATION_FAILED, its domain inspection (inspected paths, existing assets and missing items), and evidence-backed findings. Empty folders, absent source code, absent tests and absent runnable applications are findings, not separate APPLICABLE/NOT_APPLICABLE or READY/NOT_READY statuses. Intelligent Brain collects and validates all 25 separate reports (25/25) before continuing. No development task or product/application source, test, build-output or deliverable modification is allowed. Only approved Intelligent Agent runtime/evidence records may be written inside `Intelligent Agent/`. QA Automation inventories existing product tests while running available Intelligent Agent framework tests; QA Testing inventories and launches existing prebuilt EXE artifacts and reports exact launch results. Install only genuinely required missing tools; do not install a predefined QA toolset.
2. Intelligent Brain activates all 25 Engineers together with the same task brief and relevant project context. All 23 Domain Engineers independently submit APPLICABLE/REVIEW_ONLY/NOT_APPLICABLE assessments and, when APPLICABLE, their own technical plans with explicit `planned_files` and `execution_dependencies`. QA Engineers acknowledge activation and assess QA scope. Performance Engineer must assess performance implications on every development task. No implementation begins until all 25 assessments are collected and validated (25/25 global gate).
3. After the 25/25 gate, each APPLICABLE Domain Engineer independently owns its technical plan. Intelligent Agent coordinates the plans, builds the dependency graph, validates architecture/interface/resource prerequisites and requests per-deliverable `READY_TO_START` clearance from Brain. Independent, non-conflicting deliverables may implement in parallel; dependent deliverables wait until prerequisites PASS. REVIEW_ONLY and NOT_APPLICABLE Engineers do not implement.
4. Engineers may work in parallel only when their actual file sets do not overlap. A shared-file edit requires an explicit single writer/owner; other Engineers provide findings or wait for that owner. This is a file-write safety rule, not a separate planning phase.
5. Intelligent Agent coordinates all submitted plans before implementation, identifies dependencies, conflicts and execution order, and updates clearance as prerequisites complete. It does not author, merge, rewrite or replace Engineers' technical plans.
6. After Domain Engineer reports are submitted, QA Automation Engineer performs independent automated QA and QA Testing Engineer performs independent manual/application QA. Neither implements product fixes.
7. QA defects are reported to Intelligent Brain, which reactivates only the responsible Domain Engineer. The Engineer fixes and self-tests; QA retests. Repeat until resolved or genuinely blocked.
8. Intelligent Brain validates scope, reports, evidence, self-tests and QA gates; Intelligent Brain presents the final evidence-based Task Final Report.

No Engineer may claim completion without evidence. Documentation alone does not make a capability operational; the connected IDE AI Agent execution adapter, tool access, and runtime permission enforcement must exist and work.

## Automatic 30-day resource lifecycle

Intelligent Brain is responsible for continuously maintaining Intelligent Brain storage and managed QA resources. The single retention period for routine operational data is **30 days**; 60-day and 90-day retention settings are prohibited.

- Runtime logs, temporary files, transient test artifacts, and routine task/QA reports must be automatically cleaned after 30 days.
- Cleanup must run periodically (at least daily) and at appropriate workflow boundaries, without waiting for the Owner to request it.
- A still-open task or unresolved defect may retain only the minimum evidence needed to diagnose and verify it. Once closed, that evidence is also subject to the 30-day expiry.
- QA Automation Engineer and QA Testing Engineer must maintain accurate usage metadata for tools they install/manage. Intelligent Brain reviews usage and identifies managed QA tools unused for 30 consecutive days.
- Before uninstalling an unused tool, verify it is not a default requirement, used by the other QA Engineer, referenced by the active project/task, or required by another managed tool. Uninstall only confirmed-unused QA-managed installations; never remove unrelated/global software.
- Do not delete project source code, user files, credentials, unrelated files, or data outside explicitly managed Intelligent Brain runtime and QA tool environments.
- Cleanup must be safe, auditable, idempotent, and report deleted item counts, reclaimed space, retained active evidence, tool removals, and errors to Intelligent Brain.
- If cleanup cannot safely determine ownership or usage, retain the item and report the blocker rather than risk deleting required data.

This lifecycle policy applies to the Intelligent Brain's own operational data and QA-managed tools; it does not authorize cleanup of the user's product-project files.
