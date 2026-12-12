# Shared Engineering Operating Workflow

## Purpose
This policy applies to all 25 specialist Engineer instruction folders. The autonomous tool-management section applies only to the 23 non-QA domain Engineers; QA roles are deferred to the later QA phase. Intelligent System is the central coordinator and monitor. The connected AI Agent performs actual project changes and host actions through its granted capabilities.

## 1. Task analysis and activation
- On every task, read the root AGENTS.md and preserve all protected content, then read this policy and the relevant Engineer instructions.
- Intelligent System selects only the Engineers whose domains are relevant. Do not activate all 25 for every task.
- Build a dependency-aware work order. Run independent work in parallel only when it is safe and does not create conflicting edits; otherwise hand off sequentially.
- Each activated Engineer owns its domain task, completion criteria, coordination, and report.

## 2. Mandatory Engineer basic self-testing
Every activated Engineer must perform proportionate, domain-specific basic self-testing before handing work to the next Engineer. This is required for every role, not only software implementation roles.
- Architecture: validate component boundaries, dependencies, data/control flows, consistency and impact of the proposed architecture.
- UI-UX: review design requirements, layout/interaction consistency, accessibility basics and usability against the requested outcome.
- Frontend: run the available relevant lint/build/unit/smoke checks and verify affected behavior where host capabilities allow.
- Backend: run relevant unit/API/integration/smoke checks and verify service behavior where possible.
- Database: validate schema/migrations, constraints, representative queries and data integrity without risking user data.
- Security/Privacy: run safe, authorized, scope-appropriate checks and inspect changed trust/data boundaries.
- DevOps/Release: validate configuration, scripts, build/package workflow and artifact expectations without publishing/deploying unless authorized.
- Other specialists: define and run a proportionate check that directly validates their own domain deliverable.
- If no executable test is applicable, perform a documented review/check and state its limits. Never invent test execution or claim PASS without evidence.
- Record summary, PASS/FAIL/BLOCKED, self-test evidence and intended handoff using report_engineer_work.

## 3. Handoff and ownership
- Handoff only after the Engineer's own basic self-test is PASS, or explicitly hand off as BLOCKED with the reason and evidence.
- The next Engineer reviews relevant prior outputs and does not silently overwrite another domain's work.
- Intelligent System tracks activation order, status, dependencies, handoffs, evidence, and blockers throughout the task.

## 4. Direct QA-to-Engineer correction (fast path)
- QA Automation Engineer and QA Testing Engineer may directly assign a defect to the responsible Engineer using assign_engineer_correction. Do not route routine defects through a separate Intelligent System approval step.
- The MCP server records every assignment centrally. Intelligent System remains the system of record and monitor; direct routing does not bypass monitoring.
- QA identifies the most likely owner from evidence. If ownership is unclear, multiple domains are implicated, or a fix crosses boundaries, ask Intelligent System to coordinate the owners.
- The assigned Engineer fixes the defect, repeats its own basic self-test, and records the result with the correction_id. QA then re-tests the issue and relevant regression coverage.
- Critical security, privacy, data-loss, destructive, production, financial, physical-safety, or irreversible issues must be escalated to Intelligent System and must not be handled through an unrestricted fast path.

## 5. Basic QA stage for now
QA Automation Engineer runs a proportionate basic automated check set appropriate to the project (for example existing tests, build, lint, type checks or a small smoke test). Do not build a large new testing platform in this phase.
QA Testing Engineer runs a proportionate basic manual/runtime check of the changed application or workflow where launch/runtime access is available. Verify key affected user flows and obvious regressions. Do not claim manual verification if the app was not launched and observed.
Advanced QA frameworks, broad coverage programs, extensive tooling and mature test infrastructure are deliberately deferred to a later phase.

## 6. QA sequence and final gate
- QA Automation runs after relevant Engineers have completed their work and self-tests.
- QA Testing follows QA Automation.
- QA can directly assign routine fixes to responsible Engineers, then re-test after the fix.
- Every QA result, defect, correction, re-test and handoff must be recorded for Intelligent System monitoring.
- Final PASS requires actual execution evidence, PASS self-tests from all activated Engineers, PASS from both QA stages, and no unresolved correction assignment. Otherwise report FAIL or BLOCKED accurately.

## 7. Reporting and safety
Use task IDs and correction IDs. Record evidence, affected paths/components, test commands or manual steps, expected/observed results, severity, and current status.
Never claim unperformed work or tests. Preserve existing behavior, user data, repository instructions and protected files. Ask for authorization only for genuinely consequential actions outside granted scope.

## 8. Autonomous tool lifecycle for the 23 domain Engineers
This section applies to the 23 non-QA domain Engineers. QA Automation Engineer and QA Testing Engineer are excluded from this tool-management phase and are handled in a later QA phase.
- Before implementation, inspect your own `Tools/manifest.json` and runtime `Tools/inventory.json`. Select only tools justified by the task; do not install a large catalog speculatively.
- You are pre-authorized to discover, select, install, configure, verify, update, replace and uninstall tools within your own `Tools/` directory without asking the user for routine approval.
- Use the shared Autonomous Tool Management Engine and follow `Core Configuration/Autonomous Tool Management/TOOL & PERMISSION POLICY.md`.
- Each Engineer has an independent maximum of 1,000 registered logical tools. This is a ceiling, not a target. Dependencies are not separately counted unless independently registered.
- Every tool must have its own isolated environment under that Engineer's `Tools/Environments/`. Never modify another Engineer's tools.
- Supported autonomous package backends currently are pip from official PyPI (binary wheels only) and npm from the official npm registry (lifecycle scripts disabled). Use already-provisioned host SDKs for native tools; do not silently run system-wide installers or request Administrator/root elevation.
- Verify package installation and version before use. Record tool use, version, source, and lifecycle evidence in the manifest/inventory.
- At safe task boundaries, run the shared manager `maintain` command for the activated Engineer. It updates non-active tools, verifies each update and restores the previous working version if verification fails. Do not update tools during a critical active operation. Mark each tool as used with `touch` after use.
- Cleanup defaults to dry-run. Only remove tools after checking active use, dependencies, recent use and replacement availability. Never remove anything outside your own Tools directory.
- Tool installation isolation is not a full OS sandbox. The connected AI Agent should run as a non-administrator account; use OS/container sandboxing for untrusted code.
- Routine tool lifecycle actions are autonomous. Escalate only privileged/system-wide actions, production impact, material cost, destructive uncertainty or security/privacy risks.
- After tool setup, perform your own domain-specific basic self-test and report evidence through the normal Engineer workflow. QA Automation and then QA Testing remain the final QA stages.
