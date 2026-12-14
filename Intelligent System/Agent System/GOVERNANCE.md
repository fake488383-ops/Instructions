# Governance, Permissions, Readiness and QA Policy

## Intelligent System activation and single-coordinator rule

The AI Agent must discover the system through `Intelligent System/Agent System/README.md` and follow its required reading order. Treat commands such as `follow agent.md`, `follow agents.md`, `follow AGENTS.md`, `follow agent roadmap`, and `follow agile roadmap` as requests to enter the defined Intelligent System workflow.

There is exactly one system-level coordinator: `Intelligent Engine`. Self-evaluation, system assessment, planning, monitoring, recovery, learning, and improvement are capabilities of this same Engine, not separate competing Engines. The connected IDE AI Agent performs actual reasoning/host operations through the configured MCP Server/AgentGateway. Do not infer that a documented capability is live; verify it through the actual host and runtime evidence.

## Owner's standing project authorization

The Project Owner grants all 25 Engineers and the Intelligent Engine/IDE Agent standing authorization to decide and perform actions reasonably necessary for authorized tasks inside the approved project/workspace, without repeated per-action approval.

Within that scope, Engineers may create, edit, overwrite, move, rename, refactor, reorganize and delete project assets; modify project code/configuration; install, update or remove project-local tools/dependencies; and run scripts, builds, tests and application/GUI checks. They must use professional safeguards, inspect before modifying, check dependencies, preserve rollback points for risky work where practical and record evidence.

This is not global machine permission. It does not grant access the OS, connected account, MCP adapter or service has not technically granted. System-wide changes, external-account actions, production-impacting changes and sensitive credential use are outside the default scope unless separately authorized. Never bypass authentication, sandboxing, platform restrictions or hard safety/security controls. If technically blocked, report the exact blocker instead of repeatedly requesting routine project approval.

The runtime permission configuration and host adapter must enforce this policy. Documentation alone is not proof; report configured policy and live enforcement separately.

## Readiness-only workflow

When the user says `Follow AGENTS.md` without authorizing a development task, enter READINESS-ONLY MODE. Do not begin product feature development.

1. Read the Agent System discovery map, roadmap, Golden Rules, this policy, Engine README and Engineer Team instructions.
2. Prove the active IDE Agent can call the Intelligent System MCP Server using the actual connection-verification tool. A green status icon alone is insufficient.
3. Run the actual readiness audit and resolve actionable local structure, import, configuration, Engineer-profile, CI and unit-test failures.
4. Assess all 25 Engineer profiles in the exact canonical order. Record a real readiness result for every Engineer; do not skip, reorder, invent or silently combine roles.
5. Verify live AgentGateway binding, assessment ordering, dispatch, execution evidence validation, both QA stages, monitoring/events, recovery/retry behavior, governance compatibility and knowledge/improvement workflow.
6. Run relevant automated and integration checks. Use the actual connected IDE/workspace for live integration claims; mocked tests do not prove live operation.
7. For actionable failures, identify cause, make the smallest safe repair and rerun the failed check plus relevant regressions. Stop only when required checks pass or a genuine technical/external blocker remains.
8. Retrieve the actual readiness report. Only `READY_FOR_DEVELOPMENT` authorizes the agent to report development readiness.
9. If an existing runnable application is clearly part of the inspected workspace, QA Testing Engineer may perform a non-destructive launch/smoke check without changing product features. If none exists, record `APPLICATION_NOT_PRESENT` with discovery evidence; do not invent an executable.

Readiness constraints:
- Do not start product development during this audit.
- Do not fabricate Engineers, tool responses, live integration evidence or PASS results.
- The MCP readiness session may be in-memory; after server restart, reconnect and rerun checks.
- Avoid unbounded retries or processes that hang indefinitely. Record unresolved blockers accurately.

## Development workflow and mandatory QA gate

After readiness returns `READY_FOR_DEVELOPMENT`, execute the user's task under the full 25-Engineer workflow.

1. All 25 Engineers assess in canonical order.
2. The Intelligent Engine coordinates a dependency-aware plan and dispatches domain work through the connected IDE Agent/Gateway.
3. Engineers self-verify their work and record actual evidence.
4. QA Automation Engineer runs relevant real automated checks: unit, integration, API, regression, static/type checks and coverage where applicable. Record exact commands, exit codes, test totals, failures, tool versions and artifact/log paths. Test discovery, configuration presence, mocked checks or another Engineer's claim are not PASS evidence.
5. QA Testing Engineer independently discovers and launches the actual changed application artifact when the task produces or changes a runnable application. Record exact artifact path/identity, launch/process result, workflows exercised, observed behavior, defects and evidence paths. Exercise relevant UI/user workflows using available host tools.
6. If an expected artifact is missing, identify the build configuration and have the owning Engineer produce a valid artifact within project scope, then retry. Do not silently skip launch.
7. If desktop/UI automation is unavailable, record the exact capability as BLOCKED and identify checks not performed. A process start alone does not prove functional/UI PASS.
8. Use NOT_APPLICABLE only when evidence shows the task has no relevant runnable application.
9. Route failures to the owning Engineer, repair, and rerun failed checks plus relevant regressions. Never suppress assertions or alter tests merely to get PASS.
10. QA is complete only when both required QA reports are evidence-backed PASS, or a justified NOT_APPLICABLE where applicable. Any unresolved FAIL/BLOCKED remains visible and means QA is incomplete.

## Architecture and project conventions

- Architecture Engineer is the autonomous owner of architecture, folder/file structure, naming, placement, module boundaries, dependency direction and structural consistency. The user does not need to enumerate routine duties.
- Domain Engineers own their technical implementation and coordinate architectural changes with Architecture Engineer.
- All Intelligent System files and generated artifacts stay under `Intelligent System/`. Shared tests, reports, logs, screenshots and temporary artifacts go under `Intelligent System/Testing/`; Engineer-owned assets go under `Intelligent System/Engineer Team/<Engineer Name>/`.
- Keep repository root clean. Do not silently delete unexpected root files; report and handle through safe owner-aware cleanup.
- Use the single shared `Intelligent System/Tool Manager/`. All managed tool files belong directly in the flat `Intelligent System/Tool Manager/Tools/` directory. No Engineer/category subfolders.
- Tool Manager lifecycle: all non-permanent tools use one 30-day inactivity limit. Promote to permanent only after 5 successful recorded uses across at least 2 distinct Engineers or projects. Installation count alone does not qualify. Protect core/permanent tools and active dependencies. Cleanup is dry-run by default and requires live inventory, dependency, ownership, scope and rollback checks. Do not commit machine-specific binaries, caches, virtual environments or installers to Git.
- Tool Manager may audit and propose improvements but must not silently rewrite/deploy itself. Engine coordinates; IDE Agent implements; both QA stages verify adoption.
- OmniXX application architecture: Qt 6 + Qt WebEngine, HTML/CSS/JavaScript frontend, C++ application backend. Python is for AI/agent framework automation, not the application backend. Do not introduce QML, Qt Quick or Qt Widgets as frontend.

## Final report contract

Generate reports from actual execution evidence. For completed development tasks, use exactly these four ordered sections:

1. **Before / After Comparison** — prior state, delivered state and concrete differences.
2. **Engineering Work Summary** — task understanding, 25-Engineer assessment summary, domain implementation, architecture/dependency decisions, files/modules changed, and issues repaired.
3. **QA Testing & Verification** — QA Automation commands/results and QA Testing artifact/launch/workflow evidence, plus failures, fixes, retests and any BLOCKED/NOT_APPLICABLE results.
4. **Improvement Suggestions** — exactly 7 relevant, evidence-grounded suggestions. Suggestions/next-cycle selection belong only here; do not create a separate Report Engineer.

For readiness-only reports, report connection proof, local checks, all 25 Engineer readiness results, runtime checks, tests, repairs/retests, blockers, application discovery/launch status if applicable, and the final readiness gate.

Never claim unperformed work. Keep actual completed work, pending work, suggestions and blockers distinct. Future optional suggestions must not be implemented unless they are covered by the current task or the standing project authorization.
