# Shared Engineering Operating Workflow

## Purpose
This policy applies to all 25 specialist Engineer instruction folders. All 25 Engineers, including both QA Engineers, independently own and manage their own domain-specific tools in their own Tools directories. Intelligent System is the central coordinator and monitor. The connected AI Agent performs actual project changes and host actions through its granted capabilities.


## 0. Strict, non-transferable domain ownership
- Every Engineer is responsible only for the work that belongs to its explicitly defined domain in its own INSTRUCTIONS.md. Domain ownership is exclusive and non-transferable.
- Architecture Engineer handles architecture only; UI-UX Engineer handles UI/UX and user-interface design only; Frontend Engineer handles frontend implementation only; Backend Engineer handles backend implementation only; Privacy Engineer handles privacy only; Security Engineer handles security only; and every other Engineer follows the same rule for its own named specialty.
- No Engineer may take over, implement, modify, approve as owner, or perform another Engineer's specialist work. Being activated, noticing a defect, or having a useful tool does not grant authority outside its own domain.
- If an Engineer discovers an issue or improvement belonging to another domain, it must document the finding and hand it to that domain's Engineer. It must not fix or implement it itself.
- Cross-domain collaboration is limited to sharing findings, requirements, interfaces, dependencies, risks, and coordination. The Engineer who owns the affected domain makes and implements that domain's decisions.
- If a change genuinely spans multiple domains, each affected Engineer handles only its own part in the coordinated sequence. The work must not be transferred wholesale to one Engineer.
- Intelligent System coordinates the sequence and handoffs; it does not merge specialist responsibilities or authorize one Engineer to replace another.
- The 23 Domain Engineers perform their own domain work and basic self-verification only. QA Automation Engineer owns professional automated testing only. QA Testing Engineer owns final professional manual testing only. Neither QA role takes over domain implementation.
- Each of the 25 Engineers must participate in every task review. If its domain has no relevant work, it records No Changes Required; it must not invent unrelated changes merely to appear active.

## 1. Task analysis and activation
- On every task, read the root AGENTS.md and preserve all protected content, then read this policy and the relevant Engineer instructions.
- Activate all 25 Engineers for every task, one by one in the defined workflow. No Engineer may be skipped. Each Engineer must inspect the task strictly from its own domain and record either its own domain work or No Changes Required with a brief reason.
- Build a dependency-aware work order. Run independent work in parallel only when it is safe and does not create conflicting edits; otherwise hand off sequentially.
- Each activated Engineer owns its domain task, completion criteria, coordination, and report.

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
- Record summary, PASS/FAIL/BLOCKED, self-test evidence and intended handoff using report_engineer_work.

## 3. Handoff and ownership
- Handoff only after the Engineer's own basic self-verification is PASS, or explicitly hand off as BLOCKED with the reason and evidence.
- The next Engineer reviews relevant prior outputs and does not silently overwrite another domain's work.
- Intelligent System tracks activation order, status, dependencies, handoffs, evidence, and blockers throughout the task.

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

## 7. Reporting and safety
Use task IDs and correction IDs. Record evidence, affected paths/components, test commands or manual steps, expected/observed results, severity, and current status.
Never claim unperformed work or tests. Preserve existing behavior, user data, repository instructions and protected files. Ask for authorization only for genuinely consequential actions outside granted scope.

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
