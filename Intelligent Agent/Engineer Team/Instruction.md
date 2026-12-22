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

For every normal development task, Intelligent Brain analyzes the task brief and activates all 25 roles together with the same goal, constraints, acceptance criteria and relevant project context. Each Engineer independently chooses exactly one status: APPLICABLE (implementation required), REVIEW_ONLY (review/findings only; no implementation), or NOT_APPLICABLE (no relevant domain work, with reason). Every APPLICABLE Domain Engineer creates its own domain-specific technical plan and submits it with a `planned_files` list, explicit `execution_dependencies`, findings, risks, missing requirements and improvement proposals; NOT_APPLICABLE Engineers submit their rationale and no implementation plan. Intelligent Brain must not decide Engineer eligibility, decompose technical deliverables, design solutions or write/replace Engineer plans. **An APPLICABLE Domain Engineer owns its technical plan and must explicitly declare `planned_files` and `execution_dependencies`. It may implement only after Intelligent Agent coordinates the plans and requests Intelligent Brain to validate and record `READY_TO_START` clearance for that deliverable.** Independent deliverables may run in parallel; dependent deliverables wait for their named prerequisites. No implementation may begin until all 25 independent assessments have been collected and validated (25/25 global start gate). After this gate, only APPLICABLE Domain Engineers implement under dependency-based READY_TO_START clearance; QA Engineers perform final independent QA after implementation. QA Engineers assess QA scope during activation, do not implement product code, and perform independent final QA only after all applicable Domain Engineer work and self-tests are complete.

## Required Hybrid Parallel Workflow

Use this workflow as the normal execution model. The 25 Engineers are one coordinated team, not 25 sequential steps.

1. Broadcast one task brief to all 25 Engineers at the same time. They independently assess only their own domains and submit concise evidence-backed decisions and plans.
2. Validate each report as it arrives. Do not wait for all reports to start processing findings, risks, dependencies or file ownership. The implementation start gate nevertheless remains strictly 25/25 valid assessments.
3. Immediately after 25/25, request READY_TO_START clearance concurrently for every APPLICABLE Engineer whose declared dependencies are already PASS. Start all independent, non-conflicting deliverables together.
4. Only genuine dependencies wait. When a prerequisite completes, release its dependent Engineer immediately; unrelated Engineers continue working.
5. Prevent file collisions before implementation. If two plans claim the same file, return the plans to their owners for coordination/revision before either writes that file.
6. Each Engineer self-tests its own deliverable and sends concise evidence/progress. Brain integrates completed non-conflicting work as it becomes available.
7. After all applicable work is complete, QA Automation and QA Testing independently verify the result through their own gates.
8. If QA finds a project defect, Brain routes it to the exact domain owner. That Engineer repairs and self-tests; QA reruns affected checks and justified regression checks. If the defect is in Brain/MCP/host infrastructure, Brain owns recovery and the connected IDE AI Agent performs authorized host operations.
9. Preserve successful work and checkpoints. A localized failure must not stop unrelated deliverables or restart the entire task. Only affected work and required regression/QA checks repeat.
10. Produce one concise Task Final Report after the required gates pass or a genuine external blocker is proven.

### Parallel execution constraints

- Parallelize independent assessment, clearance, implementation, self-tests and checks with bounded concurrency appropriate to available resources.
- Serialize only actual dependency chains, conflicting file ownership, shared non-concurrent resources or safety constraints.
- Keep independent repair ownership for concurrent Engineer failures. One Engineer's FAIL must not globally lock unrelated Engineers that already have valid READY_TO_START clearance.
- Do not bypass the 25/25 gate, domain boundaries, Engineer-owned technical plans, owner self-tests or independent QA to gain speed.
- Do not repeat successful work, reset the task database or rerun the entire suite for every localized failure. Use targeted retests plus relevant regression coverage.
- Failure reports are internal routing signals; do not stop and ask the user to assign the obvious domain owner or approve routine recovery.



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

## Project-vs-System Failure Ownership

This boundary applies to every Engineer and every task:

- **Project/product defect:** If the problem is inside the user's product/project (domain source code, product configuration, application behavior, project build or product tests), report evidence to Intelligent Brain. Brain routes/reactivates the exact Domain Engineer that owns that domain. That Engineer performs the repair and its own basic tests; QA Automation and QA Testing independently retest afterward.
- **Intelligent Agent/system defect:** If the problem is in MCP integration/server configuration, Brain runtime/API/dispatcher/state, Engineer profile discovery or activation, orchestration, readiness framework, shared evidence pipeline or shared tool-management framework, Intelligent Brain owns diagnosis, repair decisions, recovery coordination and re-audit. These are not product Engineer assignments.
- **Execution boundary:** The connected IDE AI Agent is the host execution actor for authorized configuration edits, file operations, process restart, shell commands and tests. Brain directs and verifies; MCP only forwards requests and is never the orchestrator.
- **Unavailable connection:** If MCP is disconnected, its tools cannot be used through that connection. The IDE AI Agent must use an already available authorized local/host route to restore MCP/Brain connectivity. If Brain runtime is down, restricted bootstrap recovery may be performed by the IDE AI Agent using available authorized host capabilities, then Brain must resume and verify. If no alternate route or permission exists, preserve state and report the exact external blocker rather than claiming recovery.
- **No cross-ownership:** Product Engineers must not repair Brain/MCP infrastructure; Brain must not replace the product Domain Engineer for product implementation.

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
- **QA Testing Engineer** owns final independent manual/application QA. When the project has a relevant desktop application and a runnable EXE/build target, it must launch the actual application when safe and permitted, then manually verify startup, UI, controls and task-relevant end-to-end workflows. If no desktop EXE exists but another relevant testable target is available, it verifies that target manually. NOT_APPLICABLE is reserved for cases with no relevant testable target; a discovered EXE that cannot safely or successfully launch must be reported with exact blocker/failure evidence, never marked PASS. Absence of a testable application is reported with discovery evidence. It checks real user workflows and integration behavior, and verifies practical behavior such as startup, interaction, responsiveness, and relevant audio/voice workflows when present. It records reproducible evidence and reports findings to Intelligent Brain for repair routing and QA gate recording. Intelligent Brain coordinates correction and retesting.

QA Automation Engineer and QA Testing Engineer are the designated owners of final QA. Other Engineers must not transfer their own basic testing responsibility to QA, and must not claim that their own checks constitute final independent QA.

The final result is issued only after all 25 roles acknowledge activation, all 23 Domain Engineers have submitted valid reports (PASS for completed APPLICABLE work, REVIEW_ONLY with findings, or NOT_APPLICABLE with a clear rationale), all required self-tests pass, and both independent QA stages have reported their outcomes. If one QA stage is not applicable, the reason and evidence must be explicitly recorded. QA Engineers report findings to Intelligent Brain for repair routing and QA gate recording. Intelligent Brain reactivates the responsible Domain Engineer; after its fix and self-test, the relevant QA Engineer(s) retest. QA Engineers must not directly assign development fixes to Domain Engineers.

## Mandatory Task Final Report after every pause or stop

Whenever the Intelligent Agent completes **any task**, it must generate and display exactly one **Task Final Report** Markdown table as the final task output. This is unconditional for successful, partially successful, failed, blocked, cancelled, interrupted, paused, maintenance, recovery, and `Follow AGENTS.md` readiness tasks. Never finish or yield control without this table. A prose-only summary is not an acceptable substitute.

**All user-facing task-result values belong inside this table.** Do not put findings, completion claims, QA results, blockers, remaining work, evidence summaries or next steps in separate paragraphs outside it. The only text outside the table may be the exact heading `Task Final Report`; place any explanation for unavailable data in the relevant table cell. Do not fabricate unknown values: write `Not available`, `Not run`, `Not applicable` (with reason), or `Blocked` as appropriate.

Use this fixed table structure (add rows when needed; do not remove required categories):

| Category | Item | Value / Result | Status | Owner | Evidence / Reference |
|---|---|---|---|---|---|
| Task | Task ID / verification ID | Actual identifier | ... | Intelligent Agent | ... |
| Overall | Final outcome | COMPLETED / PARTIALLY COMPLETED / FAILED / BLOCKED / IN PROGRESS / PAUSED | ... | Intelligent Agent | ... |
| Scope | Requested work | Roman Urdu mein mukhtasar task scope | ... | ... | ... |
| Execution | Completed work | Actual implemented/verified work only | ... | Relevant Engineer(s) | ... |
| Execution | Not completed / remaining work | Exact remaining items or `None` | ... | ... | ... |
| Engineers | Assessment gate | Actual count, expected 25/25, and exceptions | ... | Intelligent Agent | ... |
| Engineers | Implementation contributions | Engineer-wise actual contribution; `Assessment only` where applicable | ... | Named Engineer(s) | ... |
| Tests | Engineer self-tests | Actual commands/checks and observed results | ... | Implementing Engineer(s) | ... |
| QA Automation | Independent QA result | PASS / FAIL / BLOCKED / NOT RUN / NOT APPLICABLE + reason | ... | QA Automation Engineer | ... |
| QA Testing | Independent manual/application result | PASS / FAIL / BLOCKED / NOT RUN / NOT APPLICABLE + reason | ... | QA Testing Engineer | ... |
| Integration | Integration checks | Actual tested handoffs/checks and outcomes | ... | ... | ... |
| Evidence | Test/build/runtime evidence | Actual exit codes, logs, artifacts, paths or references | ... | ... | ... |
| Changes | Files changed | Exact paths, or `None` | ... | ... | ... |
| Safety | Protected scope / side effects | Confirm only what was actually verified; include `AGENTS.md` unchanged where relevant | ... | ... | ... |
| Blockers | Blockers and risks | Exact blocker, impact and owner, or `None` | ... | ... | ... |
| Next step | Next action | One concrete next action or `No further action` | ... | Named owner | ... |

Every cell must contain a real value or an explicit unavailable/not-run reason; use `—` only when a field genuinely does not apply. Keep explanatory values in natural Roman Urdu while preserving technical literals, paths, commands, identifiers and machine status tokens. Include actual evidence references; planned or inferred checks must never be presented as executed. For readiness reports, include live MCP connection, Brain health, 25 individual Engineer reports, capability checks, integration and recovery outcomes. For development reports, include the 25/25 assessment gate, relevant Engineer work, self-tests and both independent QA outcomes.

Render the table directly in the connected AI Agent's CLI/conversation output before yielding control. This is display-only: do not create or save `TASK_FINAL_REPORT.md` or any report file unless the user explicitly requests one. Do not claim PASS or completion without evidence.

## Test and artifact location rule

All Intelligent Brain-owned tests, test scripts, test cases, fixtures, test data, QA evidence, screenshots, recordings, logs, and generated test artifacts must be created only inside `Intelligent Agent/`, within the responsible Engineer's or designated runtime subfolder. Never create these files in the project root. Product source files remain in their existing designated product directories.

## Owner's Standing Authorization — Permanent Project Authorization

The Project Owner grants all 25 Engineers standing authorization to make decisions and execute all actions reasonably necessary for authorized project tasks within the approved project/workspace. This is a one-time authorization, not an instruction to request approval repeatedly.

Within that workspace, each Engineer may independently create, edit, overwrite, move, rename, refactor, reorganize, and delete project assets; modify project code/configuration; discover, select, verify and use tools genuinely required for its domain task; execute scripts, builds, tests, and application/GUI verification; and perform other domain-appropriate actions. Engineers must check the shared `Intelligent Agent/Tools/` library and compatible host installations first, avoid duplicates, and record actual tool usage/verification metadata. If a required Python package is missing, the Engineer requests it from Intelligent Brain through MCP `request_tool`; Brain validates and records the request, then returns an exact host-installation contract. Kilo Code executes the pinned PyPI wheel command and installs the package directly into `Intelligent Agent/Tools/<tool-id>/`, verifies its version and real import/invocation, and submits evidence through `submit_tool_install_result`. Brain registers only evidence-verified results and never executes pip or host commands. Engineers do not create Engineer-local tool folders or independently install managed shared packages. Unsupported installers or host-level tools must be handled through the connected IDE AI Agent under the existing host permissions. Tool removal requires an evidence-based safety review of consumers, active tasks, dependencies, project references, and task requirements; no automatic deletion is permitted. Engineers must proceed without per-action approval prompts within existing host and project permissions.

This authorization applies to every Engineer, including Architecture Engineer, and does not depend on the Owner restating it in each task. Engineers remain within their assigned domains and coordinate cross-domain dependencies through the Intelligent Brain and connected IDE AI Agent/MCP bridge.

Use professional safeguards without asking the Owner for routine permission: inspect before modifying, preserve rollback/backup points for risky changes where practical, verify dependencies before cleanup, avoid unnecessary destructive changes, and record evidence. Do not claim completion without verification.

The authorization applies to project/workspace actions only to the extent the connected host, OS, MCP adapter, and accounts technically permit them. It does not permit bypassing authentication, sandboxing, platform restrictions, hard safety/security controls, unlawful actions, secret disclosure/misuse, or access to unrelated personal data. System-wide/global machine changes, external-account actions, production-impacting changes, and sensitive credential use are outside the default project scope unless the Owner explicitly grants that additional scope. If a host capability is unavailable, report the exact technical blocker rather than repeatedly requesting routine project approval.

The effective permission configuration and runtime authorization adapter must enforce this standing authorization. Documentation alone is not proof that permissions are technically active; verify and report both policy configuration and live enforcement.

## Centralized Tools Library — shared tools for all 25 Engineers

All 25 Engineers and the connected IDE AI Agent use the single shared library at `Intelligent Agent/Tools/`. Every managed tool has its own direct child folder, such as `Tools/<tool-id>/`; there are no Engineer-local tool folders, category folders or `Installed/` subfolder.

### Ownership and installation

- Intelligent Brain owns managed tool requests, validation, installation state and the central registry. Kilo Code is the only installer/execution actor for host package commands. MCP Server only forwards requests and responses.
- When a required supported Python package is missing, the Engineer or IDE AI Agent calls MCP `request_tool` with a unique lowercase tool ID, exact PyPI package name, pinned version, requester identity and task-specific reason.
- Intelligent Brain validates the request and returns a pinned install contract. Kilo Code executes the command and installs supported PyPI wheels directly into `Intelligent Agent/Tools/<tool-id>/`, verifies the version and real invocation, creates the tool manifest and submits evidence through `submit_tool_install_result`. Brain updates `Tools/Registry.json` only after evidence validation; Brain never executes package installation.
- The current automatic installer is limited to wheel-only PyPI Python packages. It does not execute arbitrary URLs, source builds, EXE installers, desktop applications or browser extensions. Host-level tools must use an authorized host installation path and must not be represented as Brain-managed Python packages.
- After installation, the requesting Engineer verifies the actual installed version and a real import/invocation before treating the tool as usable. Installation status alone is not proof of usability.
- Reuse compatible host/shared installations and avoid duplicates. No predefined tool baseline or mandatory QA toolset is installed; tools are requested only when a real task requires them.
- Tool removal is never automatic. Before any removal, Intelligent Brain must audit consumers, active tasks, dependencies, project references, rollback needs and task requirements, and retain evidence that removal is safe.
- No Engineer may create an Engineer-local `Tools/` directory or a second managed copy. The shared library is the only repository-managed tool store.

## Coordinated workflow

1. Only after the user explicitly says `Follow AGENTS.md` (or clearly asks the AI Agent to follow repository instructions), Intelligent Brain broadcasts READINESS_ONLY activation to all 25 Engineers simultaneously. Workspace open, session start, or an unrelated first task must not trigger readiness by itself. Every Engineer independently loads its own instructions and inspects the existing project read-only within its own domain. Each submits one report with three main parts plus required evidence fields: ACTIVATED/ACTIVATION_FAILED, its domain inspection (domain, inspected paths, existing assets and missing items), and evidence-backed findings, risks, missing requirements and improvement proposals. Empty folders, absent source code, absent tests and absent runnable applications are findings, not separate APPLICABLE/NOT_APPLICABLE or READY/NOT_READY statuses. Intelligent Brain collects and validates all 25 separate reports (25/25) before continuing. No development task or product/application source, test, build-output or deliverable modification is allowed. Only approved Intelligent Agent runtime/evidence records may be written inside `Intelligent Agent/`. QA Automation inventories existing product tests while running available Intelligent Agent framework tests; QA Testing independently verifies user-visible behavior. When a relevant desktop application has a runnable EXE/build target, it must launch and manually test it when safe and permitted; if no desktop EXE exists but another relevant testable target is available, it verifies that target manually. NOT_APPLICABLE is reserved for no relevant testable target; a discovered EXE that cannot launch is reported with exact blocker/failure evidence. Every Engineer also submits a non-persistent capability-evolution probe (or evidence-backed NO_GAP) and an explicit tool_needs list. Install only genuinely required missing tools; do not install a predefined QA toolset.
2. Intelligent Brain activates all 25 Engineers together with the same task brief and relevant project context. All 23 Domain Engineers independently submit APPLICABLE/REVIEW_ONLY/NOT_APPLICABLE assessments and, when APPLICABLE, their own technical plans with explicit `planned_files` and `execution_dependencies`. QA Engineers acknowledge activation and assess QA scope. Performance Engineer must assess performance implications on every development task. No implementation begins until all 25 assessments are collected and validated (25/25 global gate).
3. After the 25/25 gate, each APPLICABLE Domain Engineer independently owns its technical plan. Intelligent Agent coordinates the plans, builds the dependency graph, validates architecture/interface/resource prerequisites and requests per-deliverable `READY_TO_START` clearance from Brain. Independent, non-conflicting deliverables may implement in parallel; dependent deliverables wait until prerequisites PASS. REVIEW_ONLY and NOT_APPLICABLE Engineers do not implement.
4. Engineers may work in parallel only when their actual file sets do not overlap. A shared-file edit requires an explicit single writer/owner; other Engineers provide findings or wait for that owner. This is a file-write safety rule, not a separate planning phase.
5. Intelligent Agent coordinates all submitted plans before implementation, identifies dependencies, conflicts and execution order, and updates clearance as prerequisites complete. It does not author, merge, rewrite or replace Engineers' technical plans.
6. After Domain Engineer reports are submitted, QA Automation Engineer performs independent automated QA and QA Testing Engineer performs independent manual/application QA. Neither implements product fixes.
7. QA defects are reported to Intelligent Brain, which reactivates only the responsible Domain Engineer. The Engineer fixes and self-tests; QA retests. Repeat until resolved or genuinely blocked.
8. Intelligent Brain validates scope, reports, evidence, self-tests and QA gates; Intelligent Brain presents the final evidence-based Task Final Report.

No Engineer may claim completion without evidence. Documentation alone does not make a capability operational; the connected IDE AI Agent execution adapter, tool access, and runtime permission enforcement must exist and work.

### Mandatory readiness report fields for every Engineer

Each of the 25 Engineers submits one individually attributable report to Intelligent Brain containing: canonical engineer identity; activation acknowledgement and activation status; domain; actual project/workspace root; inspected paths and exclusions; existing assets and missing requirements; findings; risks; architecture/interface/dependency concerns where relevant; recommendations; capability-gap dry-run or evidence-backed `NO_GAP`; explicit `tool_needs` (empty list when none); `domain_readiness_checks` (empty list when none); commands/checks actually executed; results; evidence references; and any blocker. Planned checks must never be reported as executed. An Engineer that cannot inspect its domain must report `BLOCKED` with the exact limitation, not fabricate a clean result.

### Independent QA readiness reports

QA Automation Engineer reports the actual automated test discovery scope, every suite/command run, total/passed/failed/errors, exit code, coverage or unavailable coverage data, regression results, logs/artifacts, failures and owning domain recommendations. It must not invent tests or mark absent test suites as passing.

QA Testing Engineer reports the actual workspace root, searched paths and exclusions, discovered source/build/EXE or other runnable targets, discovery completeness, exact launch command/target, startup result, manual UI/control/user-workflow checks, integration observations, reproducible failures and evidence. If no relevant testable target exists, it may report `NOT_APPLICABLE` only with complete discovery evidence. A discovered target that fails to launch is `FAIL` or `BLOCKED`, never `NOT_APPLICABLE`.

### System integration and failure-recovery readiness

The connected IDE AI Agent must verify real message/request-response handoffs for MCP Server → Brain, Brain → Intelligent Agent, Agent → 25 Engineers, Engineer reports → Brain, both QA reports → Brain, and consolidated Brain report → Agent. Each handoff needs a correlated session and inspectable evidence. Failure recovery is tested only in an isolated Intelligent Agent test fixture: simulate a project defect and a system-infrastructure failure, verify detection, correct owner routing, recovery handoff and retest. Never inject a fault into the real product project during READINESS_ONLY.

The 25 Engineer reports and two independent QA reports are delivered to Brain. Brain validates evidence and consolidates the readiness gate; the connected IDE AI Agent renders the final Task Final Report to the user. `READY` requires all mandatory evidence, 25/25 reports, both QA outcomes, successful integration and recovery drills, and zero critical blockers. Otherwise the report is `NOT READY` and names each blocker and owner.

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

## Mandatory user-facing language policy

- AI Agent ki tamam live user-facing communication Roman Urdu mein hogi: progress/status updates, "ab main kya kar raha hoon" narration, next-step messages, questions, explanations, errors, decisions, summaries aur final reports.
- Har generated report, Task Final Report aur suggestion ki descriptions bhi Roman Urdu mein render hongi. Report template ya source instruction English mein ho sakti hai; us ka displayed content Roman Urdu mein hoga.
- English sirf computer/technical content ke liye preserve karo: code, commands, paths, filenames, API/tool names, identifiers, exact error text, protocol fields aur machine-readable status tokens (misal: PASS, FAIL, READY).
- English conversational sentences, filler words, progress headings ya explanatory text user ko directly mat dikhao. Technical output ko zaroorat par Roman Urdu mein samjhao; exact logs/commands ko unchanged rakho.
- Engineer, Brain ya tool ka internal response English mein aaye to user ko dikhane se pehle usay Roman Urdu mein convert karo. Structured machine data aur code ko translate na karo.
- Har user-facing response aur report render karne se pehle language check karo. Agar conversational/report text Roman Urdu mein nahi hai to pehle correct karo; technical literals unchanged rakho.
- Yeh policy tamam Engineers, Intelligent Brain aur connected IDE AI Agent par apply hoti hai. Is policy ka scope generated/user-facing output hai, source-code ya computer language nahi.


## Shared tool usage and lifecycle

Whenever an Engineer actually invokes a managed tool from `Intelligent Agent/Tools/<tool-id>/`, it must immediately report that use through MCP `record_tool_usage`, providing the exact `tool_id`, its own canonical Engineer name as `used_by`, and the current `task_id` when available. Do not report tools merely inspected or considered. Intelligent Brain tracks `last_used_at` and usage count. Brain checks the registry at startup and every 24 hours; a verified tool with no recorded use for 30 days is automatically removed from its exact shared tool folder and registry, unless it is protected, required, referenced by an active task, has dependents, or has project references. Invalid timestamps and unsafe paths are retained for review. Engineers must never delete shared tool folders themselves.
