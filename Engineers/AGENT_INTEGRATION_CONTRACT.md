# Coding-Agent Integration Contract

## Purpose
This contract defines how OpenCode or Claude Code should use the 35-Engineer framework when working on the Agentic AI project. The framework is a specialist instruction and governance system; the coding agent remains the execution runtime.

## Mandatory context loading
Before implementation:
1. Read the project's root `AGENTS.md` when present and supported by the selected agent.
2. Read `PROJECT_PROFILE.json`, `AGENTIC_AI_ENGINEERING_MAP.md`, and `ENGINEERING_GOVERNANCE.md`.
3. Discover the actual project structure and relevant existing implementation.
4. Identify the applicable Engineer folders from the canonical 35-role registry.
5. Read the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for every activated Engineer. Do not rely on folder names or profile summaries alone.
6. Read related Engineer charters when dependencies or risks cross domains.

## Team operating model
- The Technical Lead Engineer coordinates the work and resolves ownership/dependency conflicts.
- The Requirements Engineer defines scope and acceptance criteria when needed.
- The Architecture Engineer and Systems Engineer handle system-level decisions when the task warrants them.
- Each implementation Engineer owns its own domain and changes.
- QA Automation Engineer owns repeatable automation, test harnesses and CI.
- QA Testing Engineer independently verifies behavior and retests defects.
- Release Engineer evaluates release readiness when relevant.
- Activate only relevant roles for localized tasks. A full 35-role audit is a distinct, explicitly requested workflow.

## Work execution
For each task, produce a bounded plan containing outcomes, acceptance criteria, affected components, selected Engineers, one accountable owner per work item, dependencies, file boundaries, risks, and verification steps. Compare alternatives when the trade-off is material. Execute through the configured agent tools and permissions. Integrate changes only after ownership and interface conflicts are resolved.

## Project technology constraints
Use the project's `PROJECT_PROFILE.json` as the source of truth. Current primary environment is Windows 11. Current stack is Qt 6 + Qt WebEngine, HTML/CSS/JavaScript/TypeScript frontend, C++ application backend, and Python AI layer. Do not use QML, Qt Quick, Qt Widgets, or Ubuntu/Linux CI unless the user explicitly changes the project requirements.

## Verification and evidence
Run relevant checks during implementation, then independent QA. For runnable Windows application changes, build and launch the correct executable and test the changed user journey when the environment is available. Report unavailable checks as BLOCKED, NOT RUN, or NOT VERIFIED. Preserve commands, environment, test counts, logs, artifacts, and defect/retest links.

## Honest implementation status
A documented contract, capability profile, or planning script does not itself dispatch specialist agents or execute code. Each coding-agent integration must be configured for that agent and verified in its actual runtime before it is described as operational. Do not claim autonomous multi-agent execution, parallelism, tool health, or successful application runtime without direct evidence.

## What the 35 Engineers represent
The 35 Engineers are specialist engineering roles with separate ownership, charters, capability profiles and responsibilities. Their existence does not automatically create 35 independent AI model instances or 35 parallel processes. A configured coding agent may apply the selected roles as coordinated specialist workstreams; true parallel subagent execution is available only if the chosen runtime explicitly supports it and the adapter is configured and tested. The Python task planner currently prepares a plan and candidate list only.
