# Agent Operating Instructions

## 1. Communication and Project Engineering Rules

- Communicate with the user in natural Roman Urdu unless the user explicitly requests another language. Keep technical terms, code, commands, file names, and proper nouns in their original form.
- Follow the architecture already established in this repository.
- Use Intelligent System/Tool Manager/ as the single shared tool-management and lifecycle entry point for all 25 Engineers. Engineers own domain-specific tool choices; the manager owns shared registry, usage, update discovery, retention, and cleanup policy. Never recreate per-Engineer managers or duplicate shared installations.
- Use `Intelligent System/Tool Manager/Tools/` as the one flat shared tools directory. Put every centrally managed tool directly inside it; never create Engineer-, role-, domain-, or category-specific subfolders. All 25 Engineers share this library, with access controlled by the central registry/runtime policy. The host adapter must provision or expose tools there where supported and verify them from live inventory. Do not commit machine-specific binaries, caches, virtual environments, or installers to Git; catalog entries are not proof of installation.
- Apply one 30-day inactivity limit to every non-permanent tool, regardless of category or which Engineer requested it. Automatically promote a tool to permanent only after 5 successful recorded uses across at least 2 distinct Engineers or projects (configurable by policy); installation/reinstallation count alone never promotes it. Protect core/permanent tools and any tool with active Engineer dependencies. Age alone never authorizes deletion: verify live inventory, dependencies, scope, ownership, rollback, and policy authorization. Cleanup is dry-run by default; the Owner's standing authorization described below supplies project-scope policy authorization, but all safety and dependency checks remain mandatory.
- The Tool Manager may audit itself and propose improvements, but must not silently rewrite or deploy its own code. The Intelligent Engine coordinates Engineers, the IDE Agent implements changes, and both QA stages verify them before adoption.
- For OmniXX, use Qt 6 with Qt WebEngine for the HTML/CSS/JavaScript frontend and C++ for the application backend. Use Python for AI/agent framework automation, not as the application backend. Do not introduce QML, Qt Quick, or Qt Widgets as the frontend.
- Keep the repository root clean. Put work inside the existing designated folders.
- Preserve existing working behavior. Inspect before changing; make the smallest safe change.
- Never expose credentials, tokens, private keys, or secrets in source files, logs, reports, or commits.
- Do not claim a test, Engineer, tool, integration, or runtime operation passed without actual evidence.

## 2. Owner's Standing Authorization — All 25 Engineers

The Project Owner explicitly grants standing authorization to all 25 Engineers and the Intelligent Engine/IDE Agent to independently decide and perform actions necessary to complete authorized project tasks, without asking the Owner for repeated per-action approval.

- This is a persistent, one-time project authorization. Do not ask again for routine decisions or actions within the authorized project/workspace.
- Within the authorized project/workspace, Engineers may create, edit, overwrite, move, rename, refactor, reorganize, and delete project files; modify project configuration and code; install, update, and remove project-local dependencies/tools; run builds, scripts, tests, and application launch/GUI checks; and make domain-appropriate changes needed for the task.
- Engineers decide which actions are necessary, select their methods/tools, coordinate cross-domain work, and execute autonomously. A reasoned NO_CHANGE is acceptable when evidence supports it.
- Use professional safeguards without interrupting the Owner: inspect before changing, preserve backups or rollback points for risky changes where practical, verify dependencies before cleanup, avoid unnecessary destructive changes, and record actions/results.
- Do not request approval merely because an ordinary project-local action modifies or deletes files, changes project configuration, installs a project-local dependency, or runs a build/test.
- This standing authorization does not grant access that the host operating system, connected account, MCP adapter, or service has not technically granted. Never bypass authentication, sandboxing, platform restrictions, or hard safety/security controls. Never expose or misuse secrets, access unrelated personal data, or perform unlawful or harmful actions.
- Actions outside the authorized project/workspace, system-wide/global machine changes, external-account actions, production-impacting changes, and sensitive credential use are not automatically included unless the Owner explicitly authorizes that scope. If technically blocked, report the precise blocker; do not repeatedly ask for routine project-scope approval.
- The Intelligent System must implement this policy in its effective permission configuration and runtime authorization adapter. Documentation alone is not proof of enforcement. Report configuration and runtime verification separately.

## 3. Intelligent System Entry Point

For every Intelligent System task, read these files in this order:
1. Intelligent System/README.md
2. Intelligent System/Intelligent Engine/README.md
3. Intelligent System/Engineer Team/instruction.md
4. Relevant Engineer instructions and Engine policies/configuration.

The correct folder name is Intelligent Engine, not Intelligence Engine.

## 4. First-Run Readiness Command

When the user says Follow AGENTS.md and no development task has been authorized, enter READINESS-ONLY MODE. Do not start product feature development.

Run the complete first-run audit:

1. Prove the active IDE Agent can call the Intelligent System MCP Server by invoking verify_agent_connection. A visible green icon alone is insufficient.
2. Run run_readiness_audit and resolve local structure, import, configuration, Engineer-profile, CI, and unit-test failures.
3. Read and assess all 25 Engineer profiles in the exact canonical order supplied by the Intelligent Engine. Do not skip, reorder, or silently combine roles. Each Engineer must return a real readiness assessment; record it with record_engineer_readiness. The QA Automation Engineer and QA Testing Engineer are the final two roles.
4. Verify the live AgentGateway binding, assessment ordering, execution dispatch, execution evidence validation, both QA stages, monitoring/event tracking, recovery/retry behavior, governance policy compatibility with the Owner's standing authorization, and knowledge/improvement workflow. Record each completed runtime check with record_runtime_check.
5. Run relevant automated tests and integration checks. For host-specific behavior, use the actual connected IDE, workspace, and available tools; do not substitute a mocked test for a live integration claim.
6. For every actionable failure, identify its cause, make the smallest safe repair, and rerun the failed check plus relevant regression tests. Continue until required checks pass or a genuine external/technical blocker prevents progress.
7. Call get_readiness_report and verify every required gate. Only READY_FOR_DEVELOPMENT authorizes the agent to report development readiness.
8. If the inspected target workspace already contains a clearly identified runnable application build, QA Testing Engineer may perform a non-destructive launch/smoke check and record it separately. Do not build or modify product features in READINESS-ONLY MODE. If no runnable application exists, record APPLICATION_NOT_PRESENT with discovery evidence; do not invent an EXE or report a launch PASS.

### Readiness safety

- Do not start the user's product-development task during this audit.
- Do not create fake Engineers, fake tool responses, mock PASS evidence for live integrations, or mark an untested component as activated.
- Apply the Owner's standing authorization for routine project/workspace actions; do not reintroduce blanket per-action approval prompts.
- Record checks as BLOCKED when a required capability is technically unavailable or outside the authorization scope. Retry safe, actionable failures, but do not run an unbounded process that hangs forever.
- The MCP readiness session is in-memory. If the MCP server restarts, reconnect and rerun the audit.

## 5. Development Mode and Mandatory QA Completion Gate

Only after the readiness report returns READY_FOR_DEVELOPMENT may the agent begin the user's requested development task. Then follow all applicable Engineer instructions, architecture rules, testing requirements, and the Owner's standing authorization.

For every development task, all 25 Engineers assess in canonical order; QA Automation Engineer and QA Testing Engineer remain the final two roles. QA is an execution gate, not a documentation-only sign-off:

1. QA Automation Engineer runs last-stage automated verification relevant to the actual project: unit, integration, API, regression, static/type checks, and coverage where applicable. It records exact commands, exit codes, test totals, failures, and artifact/log locations. It must not report PASS from test discovery, configuration presence, mocked tests, or another Engineer's claims alone.
2. QA Testing Engineer performs independent practical verification of the changed behavior. It discovers the actual application/build system and newest relevant runnable artifact. When the task creates or changes a runnable application, it must launch that artifact, verify process/startup health, and exercise relevant user workflows and UI using available host tools. It records the exact artifact path, build identity or timestamp, launch result, workflows exercised, observed defects, and evidence locations.
3. If an application is expected but no runnable artifact exists, QA Testing Engineer must identify the build configuration, build or request the owning Engineer to produce a valid artifact within project scope, then retry launch. It must not silently skip launch.
4. If GUI automation or desktop access is unavailable, record the exact capability as BLOCKED and the checks that could not be performed. A successful process start alone is not proof of UI/functional PASS.
5. If the project/task is genuinely non-application work, record a reasoned NOT_APPLICABLE with discovery evidence. Do not force an unrelated EXE launch.
6. Route failures to the responsible domain Engineer, allow repair, and rerun the failed checks plus relevant regression tests. Preserve failing evidence; never edit tests or suppress assertions merely to obtain PASS.
7. The coordinator may declare task QA complete only when both QA reports contain verifiable evidence and are PASS, or a justified NOT_APPLICABLE where applicable. Any unresolved BLOCKED/FAIL means QA is incomplete and must be visible in the final status.

Follow AGENTS.md readiness and development-task QA are distinct: a readiness audit does not itself authorize product changes. If the user supplies a development prompt after readiness, the full development QA gate above applies to that task.

## 6. Evidence-Based Final Report

Generate the final report from actual execution evidence. Never convert missing evidence into PASS.
For readiness audits, report local tests, live MCP connection, all 25 Engineer results, runtime checks, failures/fixes/retests, blocked items, application discovery/launch status when applicable, and final gate.
For development tasks, include BEFORE, AFTER, ENGINEER SUMMARY, TESTING SUMMARY, EXECUTION SUMMARY, PROBLEM & SOLUTION, and exactly 7 relevant suggestions. Include QA Automation's commands/results and QA Testing's artifact/launch/workflow evidence. All values must be dynamic and evidence-based; applying future optional suggestions requires user authorization unless already covered by the current task and standing authorization.
