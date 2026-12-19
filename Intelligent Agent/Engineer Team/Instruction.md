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
