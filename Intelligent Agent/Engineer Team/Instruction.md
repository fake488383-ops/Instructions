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

For every DO Task, Intelligent Agent activates all 25 Engineers exactly once in canonical order for an independent, meaningful assessment. Each Engineer returns domain-specific findings, risks, dependencies, improvement opportunities, or an evidence-backed NO_CHANGE rationale. No role may be silently skipped. Assessment does not mean every Engineer must edit files.

After collecting all 25 assessments, Intelligent Agent assigns implementation only to relevant Domain Engineers (the first 23 roles). Each Engineer owns only its domain, performs its own basic testing, fixes domain defects, and reports actual evidence. QA Engineers assess every task but perform final QA only where applicable.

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

There is no mandatory global tool baseline. Each Engineer checks compatible existing host/shared tools first and discovers or installs a tool only when its current task genuinely requires it. Reuse existing installations and avoid duplicates. Tool installation must use the connected IDE AI Agent and authorized MCP capability; verify actual result and path. Do not create Engineer-local Tools directories. The Tool Manager, if present, is only a shared storage/reference location—not an actor, orchestrator, installer, or decision-maker.

## Verification and generated files

All Intelligent Agent-owned tests, logs, evidence, and generated artifacts stay inside Intelligent Agent/, never the project root. Product files stay in their designated product directories. Documentation is not proof of runtime capability: verify live activation, execution, permissions, and results before claiming PASS.
