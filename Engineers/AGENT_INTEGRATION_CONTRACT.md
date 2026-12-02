# Coding-Agent Integration Contract

## Purpose
This contract defines how the supported coding-agent host should use the 35-Engineer framework when working on the Agentic AI project. The framework is a specialist instruction and governance system; the coding agent remains the execution runtime.

The required architecture for real independent specialist execution is defined in `MULTI_AGENT_EXECUTION_ARCHITECTURE.md`. Read that document together with this contract before implementing or claiming multi-agent runtime capabilities.

## Mandatory context loading
Before implementation:
1. Read the project's root `AGENTS.md` when present and supported by the selected agent.
2. Read `PROJECT_PROFILE.json`, `AGENTIC_AI_ENGINEERING_MAP.md`, `ENGINEERING_GOVERNANCE.md`, `AGENT_CAPABILITIES.md`, `AUTONOMOUS_DOMAIN_OWNERSHIP.md`, `MULTI_AGENT_EXECUTION_ARCHITECTURE.md`, and `CONTINUOUS_ENGINEERING_WORKFLOW.md`.
3. Discover the actual project structure and relevant existing implementation.
4. Identify the applicable Engineer folders from the canonical 35-role registry.
5. Read the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for every activated Engineer. Do not rely on folder names or profile summaries alone.
6. Read related Engineer charters when dependencies or risks cross domains.

## Team operating model
- The Technical Lead Engineer coordinates the work and resolves ownership/dependency conflicts.
- The Requirements Engineer defines scope and acceptance criteria when needed.
- The Architecture Engineer and Systems Engineer handle system-level decisions when the task warrants them.
- Each implementation Engineer owns its own domain and changes.
- **Strict boundary:** each work item has one accountable specialist owner. An Engineer performs only its own domain work and basic local self-checks; it must route other specialist analysis, implementation, profiling, optimization, audits, and sign-offs to the correct Engineer. Finding a cross-domain concern does not authorize taking it over.
- **Every Engineer must autonomously discover and handle the full set of responsibilities reasonably belonging to its domain; listed duties and capability keywords are not exhaustive.** Apply `AUTONOMOUS_DOMAIN_OWNERSHIP.md` to every role, merge overlapping guidance, and do not wait for the user to spell out routine domain work.
- QA Automation Engineer owns repeatable automation, test harnesses and CI.
- QA Testing Engineer independently verifies behavior and retests defects. For meaningful feature/code changes, involve both QA roles according to the continuous workflow. The separate Central Testing Engine supervises dispatch, progress, evidence and closure; it does not perform product QA or add another Engineer role.
- Release Engineer evaluates release readiness when relevant.
- Activate only relevant roles for localized tasks. A full 35-role audit is a distinct, explicitly requested workflow.
- For a full 35-role audit, all 35 roles must receive real separate runtime sessions, including roles that may conclude NOT APPLICABLE. A role-based assessment written by the parent agent is not independent Engineer execution.

## Work execution
For each task, produce a bounded plan containing outcomes, acceptance criteria, affected components, selected Engineers, one accountable owner per work item, dependencies, file boundaries, risks, and verification steps. Compare alternatives when the trade-off is material. Each Engineer must expand its own domain task plan by analyzing implicit responsibilities, edge cases, standards, downstream impacts, and lifecycle obligations. Execute through configured agent tools and permissions. Integrate changes only after ownership and interface conflicts are resolved.

For every Engineer counted as independently executed:
- Dispatch through the configured runtime's real agent/subagent mechanism.
- Record the runtime-generated session/run ID and actual runtime state.
- Collect that session's own output and role-specific evidence.
- Validate the result before counting it as completed.
- Do not substitute parent-agent analysis, role-labelled prose, mocks, or profile reads for a real session.

If independent dispatch is unavailable, return BLOCKED with the detected runtime capabilities. Do not silently fall back to simulated or parent-agent-only role work.

## Runtime integration requirements
The Agentic AI project must implement a provider-specific Agent Execution Adapter around the actual active coding-agent runtime. Inspect the installed runtime and its supported interfaces before implementation; do not guess tool names or assume capabilities.

The execution adapter and coordinator must support capability detection, real dispatch, session identity, status retrieval, result collection, bounded concurrency, timeouts, cancellation where supported, error handling, scope controls, result validation, and auditable reporting. Preserve the read-only Instructions Adapter and safe repository sync boundary. GitHub remains the canonical source, while the complete `Engineers/` directory is synchronized as the single local runtime package at the Agentic AI project root. Do not copy the entire Instructions repository into the project and do not keep duplicate active Engineer-package trees. The adapter must load the project-root `Engineers/` package.

The existing Python task planner/candidate selector is not itself an execution adapter. Extend or integrate the existing Engineering Coordination Engine after inspecting its current implementation; do not create duplicate orchestrators or overwrite working components without justification.

## Execution modes
### Normal task
Assess all 35 roles, then select the minimum relevant Engineers based on actual scope, risks and dependencies. Do not launch all 35 for every small task. Run domain checks during implementation, automated checks at meaningful checkpoints, and independent QA before declaring a meaningful feature complete. Follow `CONTINUOUS_ENGINEERING_WORKFLOW.md`.

### Explicit full-team audit
Assess and dispatch all 35 canonical roles as separate sessions. Each role must independently assess applicability and return a role-specific result. NOT APPLICABLE is allowed only as the result of a real completed session with justification. The audit passes only when all 35 have distinct, completed, verifiable session outputs.

## Project technology constraints
Use the project's `PROJECT_PROFILE.json` as the source of truth. Current primary environment is Windows 11. Current stack is Qt 6 + Qt WebEngine, HTML/CSS/JavaScript/TypeScript frontend, C++ application backend, and Python AI layer. Do not use QML, Qt Quick, Qt Widgets, or Ubuntu/Linux CI unless the user explicitly changes the project requirements.

## Verification and evidence
Run relevant checks during implementation, then independent QA. For runnable Windows application changes, build and launch the correct executable and test the changed user journey when the environment is available. Report unavailable checks as BLOCKED, NOT RUN, or NOT VERIFIED. Preserve commands, environment, test counts, logs, artifacts, and defect/retest links.

For multi-agent execution, record each Engineer's canonical identity, work-item ID, real runtime session ID, dispatch/final state, charter/profile version or hash, assigned responsibility, inspected/changed files, findings, tests, evidence references, handoffs, and final status. Parent task reports must separate discovered, loaded, assessed, dispatched, completed, verified, and integrated counts.

## Honest implementation status
A documented contract, capability profile, or planning script does not itself dispatch specialist agents or execute code. Each coding-agent integration must be configured for that agent and verified in its actual runtime before it is described as operational. Do not claim autonomous multi-agent execution, parallelism, tool health, or successful application runtime without direct evidence.

The 35 Engineers are specialist engineering roles with separate ownership, charters, capability profiles and responsibilities. Their existence does not automatically create 35 independent AI model instances or 35 parallel processes. A configured coding agent may apply selected roles as coordinated specialist workstreams; actual independent execution exists only when the configured runtime creates separate agent sessions and returns verifiable outputs for them.

Report capability maturity separately:
- DOCUMENTED: architecture and contract exist.
- IMPLEMENTED: runtime adapter, orchestration, controls, validation and audit recording exist in code.
- RUNTIME-INTEGRATED: the configured provider environment successfully dispatches and collects real independent sessions.
- 35-AGENT VERIFIED: all 35 sessions pass the full-team audit acceptance criteria.

Do not report a higher maturity state than evidence supports.

## What the 35 Engineers represent
The 35 Engineers are the canonical specialist role library, not 35 pre-existing OpenAI model instances. Their instructions guide the coding-agent runtime. The runtime must create separate sessions when independent Engineer execution is required. The full execution architecture, evidence requirements, failure behavior and acceptance tests are specified in `MULTI_AGENT_EXECUTION_ARCHITECTURE.md`.


## Mandatory First-Use and Provider-Switch Bootstrap

The user's single instruction `Follow AGENTS.md` is the trigger for complete framework initialization. The active coding agent must not stop after reading this contract or printing a plan.

- Start with `python "Testing Engine/bootstrap.py" --root .` from the project root, then validate `Engineers/capability_registry.py`.
- Identify the active host from the actual session, not from guesses based on installed VS Code extensions. Inspect the host's supported native tools, agent/subagent mechanism, CLI/API, version and permission model.
- Build or finish the host-specific adapter under `Testing Engine/Adapters/<provider-id>/`; keep the shared adapter protocol provider-neutral. Reuse existing adapters and do not create duplicates.
- Configure only documented, supported integration points. Preserve secrets in secure stores; do not write credentials into the repository.
- Verify real connectivity and, where supported, at least two independent runtime sessions with distinct provider-generated IDs and independently retrieved outputs/status. Record sanitized evidence in `Testing Engine/Logs/`.
- Validate all 35 Engineer profiles, role routing, ownership boundaries, Testing Engine contracts, QA workflows and applicable project tests. Fix safe local problems autonomously and rerun failed checks.
- On a host switch, reuse all shared framework work and only discover/configure/test the new provider adapter.
- Do not declare runtime integration or development readiness based on documentation, extension presence, a prompt, a parent summary, a mock, or a simulated session. Unsupported capabilities must be explicit.

The adapter implementation is the responsibility of the appropriate integration workstream and may be implemented by the active coding agent using its own exposed tools. The Central Testing Engine supervises and verifies this work; it does not fabricate provider capabilities or bypass provider controls.
