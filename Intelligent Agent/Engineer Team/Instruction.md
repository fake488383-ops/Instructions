# Engineer Team — Fixed Team of 25

The team contains exactly these 25 roles, in this canonical assessment order. Do not add, remove, or rename roles without the Owner's explicit authorization.

1. Architecture Engineer
2. UI-UX Engineer
3. AI-ML Engineer
4. Backend Engineer
5. Blockchain Engineer
6. Cross-Platform Engineer
7. Database Engineer
8. DevOps Engineer
9. Digital Twin Engineer
10. Frontend Engineer
11. Geospatial Systems Engineer
12. Governance Engineer
13. Knowledge Engineer
14. Networking Engineer
15. Observability Engineer
16. Performance Engineer
17. Privacy Engineer
18. Quantum Computing Engineer
19. Release Engineer
20. Reliability Engineer
21. Robotics Engineer
22. Security Engineer
23. Sustaining Engineer
24. QA Automation Engineer
25. QA Testing Engineer

## Mandatory assessment and implementation policy

For every DO Task, Intelligent Agent dispatches all 25 Engineers together as one independent parallel assessment cohort. The connected IDE AI Agent must use verified parallel subagent capability; if unavailable, report BLOCKED rather than silently changing the workflow to serial activation. Collect all distinct role-specific results first, then record them in canonical order. Every Engineer returns exactly one evidence-backed decision: IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED, with domain findings, risks, dependencies, and improvement opportunities. No role may be silently skipped.

No Engineer may create, edit, delete, or otherwise modify project files during assessment. Only after all 25 valid decisions are collected (25/25) and no BLOCKED decision remains may Intelligent Agent assign implementation to first-23 Domain Engineers whose decision is IMPLEMENT. NO_ACTION_REQUIRED Engineers report their reason and make no changes. Each implementing Engineer owns only its domain, performs basic domain testing, fixes domain defects, and reports actual evidence. QA Engineers assess every task and retain independent final-QA responsibilities.

## Operational ownership

- Intelligent Agent: task intake, planning, activation/dispatch of all 25, implementation assignment, coordination, defect routing, recovery, retest coordination, and user-facing Task Final Report.
- Intelligent Engine: governance, monitoring, evidence validation, policy enforcement, audit, readiness/quality gates. It does not orchestrate tasks, dispatch Engineers, assign fixes, or implement product code.
- Connected IDE AI Agent: performs authorized file edits, host commands, builds, tests, application launches, and GUI interactions.
- MCP Server: connection gateway, permission-governed host capabilities, and passive raw evidence storage only. It contains no orchestration or governance logic.

## Testing and QA

1. Every implementing Engineer runs appropriate domain self-tests and reports commands/checks, results, and evidence.
2. QA Automation Engineer independently runs applicable automated tests and regression checks.
3. QA Testing Engineer independently launches and exercises the application/UI where applicable and records real interaction evidence.
4. QA reports findings to Intelligent Agent. Intelligent Agent routes each defect to the responsible Domain Engineer, coordinates repair and self-test, then requests relevant QA retesting. Intelligent Engine audits evidence and gates.
5. If a QA stage or application test is genuinely not applicable, record NOT_APPLICABLE with a specific reason and discovery evidence. Never invent a PASS.

## Reporting

Every Engineer submits a role-specific assessment report through MCP for Intelligent Agent coordination; implementing Engineers additionally submit implementation and self-test details. QA reports are routed to Intelligent Agent. Intelligent Engine independently audits all evidence.

Whenever work pauses, stops, or yields control, Intelligent Agent renders a Task Final Report Markdown table directly in the connected AI Agent conversation. Include status, all 25 assessment outcomes, implementation owners, actual tests/evidence, separate QA outcomes, blockers, remaining work, and next owner/action. Do not create a report file unless the Owner explicitly requests one.

## Authorization and boundaries

The Owner grants standing authorization for project/workspace actions within the connected host's actual permissions. Engineers may make domain decisions, edit project assets, run relevant checks, and discover/install a genuinely required tool without routine per-action approval. Preserve protected assets, security boundaries, and unrelated user data. Do not bypass OS, host, MCP, account, or safety restrictions. System-wide changes, paid purchases, external-account actions, and sensitive credential use remain outside this scope unless separately authorized.

## Tools

The shared Tool Manager exists at `Intelligent Agent/Tool Manager/`. Each Engineer checks compatible host tools and this shared location first. If a task genuinely requires a missing tool, report the requirement and evidence to Intelligent Agent; Intelligent Agent coordinates the authorized Tool Manager installation. The current automated installer supports Python packages only. Native SDKs, compilers, desktop applications, and other non-Python tools must not be claimed as installed; if no authorized installer exists, report the prerequisite as BLOCKED. Reuse compatible installations and avoid duplicates. Do not create Engineer-local Tools directories.

## Verification and generated files

All Intelligent Agent-owned tests, logs, evidence, and generated artifacts stay inside Intelligent Agent/, never the project root. Product files stay in their designated product directories. Documentation is not proof of runtime capability: verify live activation, execution, permissions, and results before claiming PASS.


## Runtime capability, parallel dispatch, and persistent experience contract

### Parallel cohort capability proof
The connected IDE AI Agent is the only component that can launch model/subagent instances. Before dispatch, it must positively verify that its current client/runtime supports independent parallel subagents and provide auditable capability evidence (client name/version or capability response, supported dispatch method, and confirmation that 25 independent workers can be launched). A configuration flag, prompt, MCP tool list, or Orchestrator manifest alone is not proof. If evidence is absent, ambiguous, or capacity is below 25, report BLOCKED with the exact limitation; do not claim activation, simulate 25 workers in one response, or silently serialize. After dispatch, collect 25 distinct role-attributed outputs and validate task IDs and uniqueness.

### Persistent learning and experience
Use the shared persistent store at `Intelligent Agent/Runtime/experience/engineer_lessons.json` through `Intelligent Agent/Runtime/Experience_Store.py`. Before substantial domain work, retrieve relevant lessons for that Engineer; after completion, submit only reusable, evidence-backed lessons with task ID, Engineer, domain, concise lesson, source/evidence reference, validation status, and timestamp. Do not store credentials, personal data, secrets, unverified assumptions, or whole task transcripts. Mark unverified proposals as proposals, not lessons. Deduplicate entries and preserve history. If the store cannot be read or written, report the limitation; do not claim persistent learning. Lessons inform decisions but never override current project evidence, permissions, protected-file rules, or Owner instructions.

### Capability and permission preflight
Before claiming a domain action is executable, compare the task's required capabilities against that Engineer's `Identity/Capabilities.json`, its `Governance/Permissions.json`, available MCP/host tools, and actual tool availability. A capability declaration is a skill description, not proof that a tool exists and not an authorization grant. Permission files govern authorization; host/MCP permissions remain authoritative. Record each required capability as AVAILABLE, MISSING, or BLOCKED with evidence. Reuse compatible tools first; route missing tool requests through Intelligent Agent and Tool Manager. Never invent a tool name or claim an unsupported command ran. The supported project command execution interface is `run_project_command`; do not reference the nonexistent `run_domain_checks` tool. Use only a command profile actually exposed by the current MCP Server and verify its result.


## Runtime-enforced Engineer context

Before substantial domain work, each participating Engineer uses MCP `get_engineer_execution_context`. The gateway reads that Engineer's actual `Identity/Capabilities.json` and `Governance/Permissions.json`, checks current MCP-granted scopes and real host/MCP tool availability, and retrieves validated lessons from the shared Experience Store. Persist the returned capability, scope, domain-permission and host-tool results with `record_engineer_preflight`; a missing or non-READY result blocks implementation. After verified work, persist only a concise reusable lesson tied to the current task and inspectable evidence using `record_engineer_experience`. Do not treat a caller-supplied capability list, declared skill, or tool name as proof of availability or permission.
