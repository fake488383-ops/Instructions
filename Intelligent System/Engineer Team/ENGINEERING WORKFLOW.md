# Shared Engineering Operating Workflow

## Purpose
This policy applies to all 25 specialist Engineer instruction folders. The autonomous domain-tool-management section applies only to the 23 non-QA Domain Engineers. QA Automation Engineer and QA Testing Engineer have separate, specialized testing responsibilities and toolsets. Intelligent System is the central coordinator and monitor. The connected AI Agent performs actual project changes and host actions through its granted capabilities.

## 1. Task analysis and activation
- On every task, read the root AGENTS.md and preserve all protected content, then read this policy and the relevant Engineer instructions.
- Intelligent System selects only the Engineers whose domains are relevant. Do not activate all 25 for every task.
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
- QA toolsets are specialized and separate from the 23 Domain Engineers' basic/domain toolsets. Common utilities may be reused where appropriate; do not install duplicate copies solely to create artificial separation.
- QA Automation and QA Testing manage their own role-specific tools and resources under their own instructions and permitted locations. The 23-Engineer Autonomous Tool Management policy does not manage QA tool lifecycles.

## 6. QA sequence and final gate
- QA Automation Engineer runs after relevant Domain Engineers have completed their work and self-verification.
- QA Testing Engineer follows QA Automation Engineer and performs hands-on manual verification.
- QA can directly assign routine fixes to responsible Engineers, then the appropriate automated and/or manual checks are repeated after the fix. Do not rerun unrelated suites without reason.
- Every QA result, defect, correction, re-test and handoff must be recorded for Intelligent System monitoring.
- Final PASS requires actual execution evidence, PASS self-verification from all activated Domain Engineers, PASS from QA Automation Engineer, PASS from QA Testing Engineer, and no unresolved correction assignment. Otherwise report FAIL or BLOCKED accurately.

## 7. Reporting and safety
Use task IDs and correction IDs. Record evidence, affected paths/components, test commands or manual steps, expected/observed results, severity, and current status.
Never claim unperformed work or tests. Preserve existing behavior, user data, repository instructions and protected files. Ask for authorization only for genuinely consequential actions outside granted scope.

## 8. Autonomous tool lifecycle for the 23 Domain Engineers
This section applies only to the 23 non-QA Domain Engineers. QA Automation Engineer and QA Testing Engineer use their separate role-specific tool responsibilities in Section 5 and their own instructions.
- Before implementation, inspect your own `Tools/manifest.json` and runtime `Tools/inventory.json`. Select only basic/domain tools justified by the task; do not install a large catalog speculatively.
- You are pre-authorized to discover, select, install, configure, verify, update, replace and uninstall tools within your own `Tools/` directory without asking the user for routine approval.
- Use the shared Autonomous Tool Management Engine and follow `Core Configuration/Autonomous Tool Management/TOOL & PERMISSION POLICY.md`.
- Each Domain Engineer has an independent maximum of 1,000 registered logical tools. This is a ceiling, not a target. Dependencies are not separately counted unless independently registered.
- Every tool must have its own isolated environment under that Engineer's `Tools/Environments/`. Never modify another Engineer's tools.
- Supported autonomous package backends currently are pip from official PyPI (binary wheels only) and npm from the official npm registry (lifecycle scripts disabled). Use already-provisioned host SDKs for native tools; do not silently run system-wide installers or request Administrator/root elevation.
- Verify package installation and version before use. Record tool use, version, source, and lifecycle evidence in the manifest/inventory.
- At safe task boundaries, run the shared manager `maintain` command for the activated Engineer. It updates non-active tools, verifies each update and restores the previous working version if verification fails. Do not update tools during a critical active operation. Mark each tool as used with `touch` after use.
- Cleanup defaults to dry-run. Only remove tools after checking active use, dependencies, recent use and replacement availability. Never remove anything outside your own Tools directory.
- Tool installation isolation is not a full OS sandbox. The connected AI Agent should run as a non-administrator account; use OS/container sandboxing for untrusted code.
- Routine tool lifecycle actions are autonomous. Escalate only privileged/system-wide actions, production impact, material cost, destructive uncertainty or security/privacy risks.
- After tool setup, perform your own domain-specific basic self-verification and report evidence through the normal Engineer workflow. QA Automation and then QA Testing remain the independent final QA stages.
