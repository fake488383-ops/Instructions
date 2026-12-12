# Shared Engineering Operating Workflow

## Purpose
This policy applies to all 25 specialist Engineer instruction folders. All 25 Engineers, including both QA Engineers, independently own and manage their own domain-specific tools in their own Tools directories. Intelligent System is the central coordinator and monitor. The connected AI Agent performs actual project changes and host actions through its granted capabilities.


## 0. Domain ownership with fast collaboration
- Every Engineer is responsible for the work in its own INSTRUCTIONS.md-defined specialty. Ownership is exclusive: each Engineer makes and implements changes only in its own domain.
- Architecture owns architecture; UI-UX owns UI/UX; Frontend owns frontend; Backend owns backend; Privacy owns privacy; Security owns security; every other Engineer follows the same rule for its named specialty.
- All 25 Engineers are included in one quick task review so relevant expertise is not missed. This is a lightweight domain scan, not 25 separate implementation phases or 25 lengthy reports.
- Each Engineer quickly decides whether the task has meaningful work, risks or improvements in its domain. Relevant Engineers proceed with their work; Engineers with no relevant contribution do not perform unnecessary work or invent changes.
- Engineers may coordinate directly by sharing concise requirements, findings, interfaces, dependencies and risks. Coordination helps the domain owner do its work; it must not become a meeting, approval chain or duplicate handoff process.
- An Engineer that notices work outside its domain sends the finding to the responsible Engineer, but does not implement or take ownership of that work.
- For cross-domain changes, each affected Engineer implements only its own part and coordinates interfaces with other owners. Independent work may proceed in parallel when safe; sequence only real dependencies or conflicting edits.
- Intelligent System keeps the task moving, resolves ownership/dependency conflicts and tracks concise progress without verbose per-Engineer reports.
- The 23 Domain Engineers own domain implementation and basic self-verification. QA Automation Engineer owns professional automated testing. QA Testing Engineer owns final professional manual testing. QA roles do not take over domain implementation.

## 0A. Central Engine monitoring and recovery
- One `Autonomous Intelligent Engine` owns task preparation, activation tracking, continuous monitoring, diagnosis, recovery coordination, requirement verification and final reporting. Do not create additional Engines or shift implementation execution into this Engine.
- Activate all 25 Engineers for one quick, ordered assessment. Track an explicit response/status for each Engineer; all 23 Domain Engineers must complete their assessment before the two QA stages. A domain with no applicable work records `NO CHANGE REQUIRED`.
- During implementation, monitor the connected AI Agent and MCP tool availability, Engineer activation/responses, assigned work, basic self-verification, dependencies, user requirement coverage and evidence. Do not rely only on self-reported claims; check available tool results, logs, health signals and actual test/build evidence.
- If an Engineer does not activate/respond, or a task/tool/connection fails, diagnose the cause and coordinate a safe retry, reactivation, reconnection or correction. After recovery, verify the affected component and resume from the last verified state.
- The Engine decides and coordinates recovery; the connected AI Agent performs project/file/terminal/process actions. If the Agent or MCP Server is unavailable, recovery requires an independent host-side watchdog, service manager or separate recovery channel. Never claim the Engine can command a fully disconnected Agent or restart a crashed MCP Server through that same unavailable connection.
- Keep the workflow simple: task preparation → all 25 assessments → relevant 23 Domain Engineer implementation and basic self-checks → QA Automation → QA Testing → final evidence check and report. Repeat only the failed check/correction path; do not restart the whole workflow without cause.
- The Engine may improve its own planning/monitoring/verification procedures, and each Engineer may improve its own domain practices and tools. Improvements require validation and rollback capability; permission boundaries and required QA gates cannot be weakened.

## 1. Task analysis and activation
- Read root AGENTS.md without changing protected content, then load this workflow and the 25 Engineer role instructions.
- Include all 25 Engineers in one quick, one-pass domain assessment for every task. Do not skip an Engineer's assessment, but do not force all 25 to implement when their domain has no meaningful contribution.
- Each Engineer identifies only improvements, risks or work within its own specialty. Keep assessment concise and move directly into relevant work; no formal report is required from an Engineer with no relevant contribution.
- Responsible Engineers coordinate directly on dependencies and interfaces. Start independent domain work in parallel when safe; sequence only work with real dependencies or conflicting edits.
- Avoid repeated analysis, unnecessary activation cycles, lengthy status narratives, approval queues and duplicate handoffs. Intelligent System tracks concise progress and blockers while development continues.

## 2. Domain Engineer basic self-verification
Every activated Domain Engineer must perform proportionate, domain-specific basic self-verification before handing work to the next Engineer.
- Domain Engineers use basic development and verification tools relevant to their own specialty: for example compilers, formatters, linters, type checkers, static analyzers, schema/config validators, and focused unit or component checks.
- Their tools may include simple tests needed to confirm their own module, but they must not build or duplicate the project-wide automated QA suite, broad regression suite, end-to-end automation, or manual acceptance process owned by QA.
- Architecture: validate component boundaries, dependencies, data/control flows, consistency and impact of the proposed architecture.
- UI-UX: review design requirements, layout/interaction consistency, accessibility basics and usability against the requested outcome.
- Frontend: run relevant lint/build/type/basic component checks and verify affected behavior where host capabilities allow.
- Backend: run relevant compile/lint/type/basic unit or endpoint checks and verify service behavior where possible.
- Database: validate schema/migrations, constraints, representative queries and data integrity without risking user data.
- Security/Privacy: run safe, authorized, scope-appropriate domain analysis and inspect changed trust/data boundaries; leave independent QA regression ownership to QA.
- DevOps/Release: validate configuration, scripts, build/package workflow and artifact expectations without publishing/deploying unless authorized.
- Other specialists: define and run a proportionate check that directly validates their own domain deliverable.
- Reuse valid evidence from a check already run for the same code and unchanged environment. Do not rerun an identical check without a reason such as changed code, changed environment, stale evidence, or a QA sampling/independence requirement.
- If no executable check is applicable, perform a documented review/check and state its limits. Never invent test execution or claim PASS without evidence.
- Keep self-verification evidence brief and attached to the work/status already being tracked. Do not create a separate lengthy report or a no-work report; record a blocker or failed check clearly.

## 3. Direct coordination and ownership
- Engineers coordinate directly when another domain needs an interface, requirement, dependency or concise finding. Do not create a formal handoff for routine collaboration.
- The domain owner implements and verifies its own changes. Where work is independent, Engineers continue in parallel; where work depends on another change, coordinate the minimum necessary sequence.
- Pass work onward when the owning Engineer's part is ready and its basic self-verification is complete. If blocked, communicate the specific blocker directly.
- Intelligent System tracks concise progress, dependencies and blockers; it must not slow development with repeated status requests or approval steps.

## 4. Direct QA-to-Engineer correction (fast path)
- QA Automation Engineer and QA Testing Engineer may directly assign a defect to the responsible Engineer using assign_engineer_correction. Do not route routine defects through a separate Intelligent System approval step.
- The MCP server records every assignment centrally. Intelligent System remains the system of record and monitor; direct routing does not bypass monitoring.
- QA identifies the most likely owner from evidence. If ownership is unclear, multiple domains are implicated, or a fix crosses boundaries, ask Intelligent System to coordinate the owners.
- The assigned Engineer fixes the defect, repeats its own relevant basic self-verification, and records the result with the correction_id. QA then re-tests the issue using the appropriate QA method and checks relevant regression coverage.
- Critical security, privacy, data-loss, destructive, production, financial, physical-safety, or irreversible issues must be escalated to Intelligent System and must not be handled through an unrestricted fast path.

## 5. Separate QA responsibilities and specialized toolsets
QA is not another round of Domain Engineer basic checks. QA owns independent quality assurance using tools and methods specialized for its own testing purpose.

### QA Automation Engineer — automated testing only
- Own automated test strategy, frameworks, suites, pipelines, test data, automation infrastructure and machine-executed verification.
- Select and manage advanced automation tools appropriate to the actual project: unit/integration test frameworks, API automation, UI/E2E automation, regression automation, compatibility automation, coverage and test-reporting tools.
- Build and execute automated tests that validate behavior beyond a Domain Engineer's focused self-check. Include integration and cross-module scenarios, regression coverage, and repeatable CI/local suites where appropriate.
- Do not merely rerun a Domain Engineer's linter, formatter, compiler or type checker and count that as independent QA. Reuse the Engineer's valid basic-check evidence unless changed code, environment, a failure investigation, or an explicit QA requirement justifies rerunning it.
- Do not own hands-on manual acceptance. Coordinate with QA Testing Engineer for real-user workflows and observed application behavior.

### QA Testing Engineer — manual testing only
- Own hands-on manual, exploratory and real-runtime verification from the user's point of view.
- Launch and operate the actual application using mouse, keyboard, touch, voice or other relevant input. Manually inspect user journeys, visible UI, layout, navigation, controls, usability, startup/shutdown, stability and real-world behavior.
- Use manual-testing support tools only when useful, such as UI inspection/accessibility inspection utilities, screenshot capture/comparison for manual review, process monitoring and input-control tools. A tool may assist manual observation; it must not turn this role into the owner of automated test suites.
- Do not build, maintain or execute the automated regression/API/E2E suites owned by QA Automation Engineer. Do not repeat automated checks just because they are available.
- Never claim manual verification if the app was not launched and the behavior was not actually observed.

### No-duplicate-testing coordination
- The two QA roles must agree on clear test ownership: QA Automation Engineer owns machine-executed test suites; QA Testing Engineer owns hands-on manual verification.
- A tool's name alone does not define duplication. The test objective, method, scope and evidence define ownership. The same product feature may be covered by both roles when one performs automated assertions and the other performs genuine manual user interaction.
- Share test plans, execution results and defect evidence. Reuse valid prior results and avoid rerunning identical checks without a concrete reason.
- QA toolsets are specialized and separate from the other Domain Engineers' basic/domain toolsets. Common utilities may be reused where appropriate; do not install duplicate copies solely to create artificial separation.
- QA Automation and QA Testing manage their own role-specific tools and resources under their own instructions and permitted locations. No central tool-management system manages any Engineer's tool lifecycle.

## 6. QA sequence and final gate
- QA Automation Engineer runs after relevant Domain Engineers have completed their work and self-verification.
- QA Testing Engineer follows QA Automation Engineer and performs hands-on manual verification.
- QA can directly assign routine fixes to responsible Engineers, then the appropriate automated and/or manual checks are repeated after the fix. Do not rerun unrelated suites without reason.
- Every QA result, defect, correction, re-test and handoff must be recorded for Intelligent System monitoring.
- Final PASS requires actual execution evidence, PASS self-verification from all activated Domain Engineers, PASS from QA Automation Engineer, PASS from QA Testing Engineer, and no unresolved correction assignment. Otherwise report FAIL or BLOCKED accurately.

## 7. Lightweight reporting and safety
- Keep coordination and progress updates concise. Record meaningful changes, test outcomes, defects and blockers; do not generate a separate lengthy report for every Engineer or for domains with no relevant work.
- Maintain enough evidence to support QA and the final task result: affected components, relevant checks, observed outcomes and unresolved blockers.
- Never claim unperformed work or tests. Preserve existing behavior, user data, repository instructions and protected files. Ask for authorization only for genuinely consequential actions outside granted scope.

## 8. Independent Engineer-owned tool lifecycle
This policy applies to all 25 Engineers, including QA Automation Engineer and QA Testing Engineer.
- Every Engineer owns its own `Tools/` directory, `manifest.json`, runtime inventory and tool environments. Its tool list must reflect its actual domain and current task needs.
- The Engineer itself decides whether a tool is needed, researches/selects the suitable tool, checks existing verified tools, and independently installs, configures, verifies, updates, replaces or removes tools within its own permitted Tools directory or project-local environment.
- No central Tool Manager, shared tool lifecycle engine, fixed tool-count limit or separate tool-management department exists. Intelligent System coordinates and monitors; it does not select or manage tools on behalf of Engineers.
- Choose the appropriate package manager, SDK, framework or installation method for the actual technology and host. Do not assume every tool is a pip/npm package. Reuse verified existing installations where suitable and avoid unnecessary duplicate dependencies.
- Keep your own manifest and inventory accurate, including tool name, purpose, version, installation location, status and verification evidence. Do not claim a tool is installed until its actual invocation and version have been verified.
- Keep installations isolated to your own Tools directory or a suitable project-local environment whenever possible. Never modify another Engineer's tools. Do not use Administrator/root elevation or system-wide installation unless separately authorized and genuinely required by host policy.
- Routine, safe, reversible tool decisions within granted permissions are pre-authorized. Escalate only genuine permission, security, privacy, destructive, material-cost or host-level blockers.
- Remove a tool only when it is no longer needed and its removal will not break active work or dependencies. Do not run arbitrary automatic cleanup based only on age.
- After tool setup, perform your own domain-specific self-verification and report actual evidence through the normal Engineer workflow. QA Automation and then QA Testing remain the independent final QA stages.
