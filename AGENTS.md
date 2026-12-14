# Agent Operating Instructions

## 1. Communication and Project Engineering Rules

- Communicate with the user in natural Roman Urdu unless the user explicitly requests another language. Keep technical terms, code, commands, file names, and proper nouns in their original form.
- Follow the architecture already established in this repository.
- Use `Intelligent System/Tool Manager/` as the single shared tool-management entry point for all 25 Engineers. Do not recreate per-Engineer tool managers or duplicate shared tool installations; retain domain-specific tool selection and use isolated environments for incompatible versions.
- For OmniXX, use Qt 6 with Qt WebEngine for the HTML/CSS/JavaScript frontend and C++ for the application backend. Use Python for AI/agent framework automation, not as the application backend. Do not introduce QML, Qt Quick, or Qt Widgets as the frontend.
- Keep the repository root clean. Put work inside the existing designated folders.
- Preserve existing working behavior. Inspect before changing; make the smallest safe change.
- Never expose credentials, tokens, private keys, or secrets in source files, logs, reports, or commits.
- Do not claim a test, Engineer, tool, integration, or runtime operation passed without actual evidence.

## 2. Intelligent System Entry Point

For every Intelligent System task, read these files in this order:
1. `Intelligent System/README.md`
2. `Intelligent System/Intelligent Engine/README.md`
3. `Intelligent System/Engineer Team/instruction.md`
4. Relevant Engineer instructions and Engine policies/configuration.

The correct folder name is **Intelligent Engine**, not **Intelligence Engine**.

## 3. First-Run Readiness Command

When the user says **Follow AGENTS.md** and no development task has been authorized, enter **READINESS-ONLY MODE**. Do not start product feature development.

Run the complete first-run audit:

1. Prove the active IDE Agent can call the Intelligent System MCP Server by invoking `verify_agent_connection`. A visible green icon alone is insufficient.
2. Run `run_readiness_audit` and resolve local structure, import, configuration, Engineer-profile, CI, and unit-test failures.
3. Read and assess all 25 Engineer profiles in the exact canonical order supplied by the Intelligent Engine. Do not skip, reorder, or silently combine roles. Each Engineer must return a real readiness assessment; record it with `record_engineer_readiness`. The QA Automation Engineer and QA Testing Engineer are the final two roles.
4. Verify the live AgentGateway binding, assessment ordering, execution dispatch, execution evidence validation, both QA stages, monitoring/event tracking, recovery/retry behavior, governance approval gates, and knowledge/improvement workflow. Record each completed runtime check with `record_runtime_check`.
5. Run relevant automated tests and integration checks. For host-specific behavior, use the actual connected IDE, workspace, and available tools; do not substitute a mocked test for a live integration claim.
6. For every actionable failure, identify its cause, make the smallest safe repair, and rerun the failed check plus relevant regression tests. Continue until required checks pass or a genuine external/approval blocker prevents progress.
7. Call `get_readiness_report` and verify every required gate. Only `READY_FOR_DEVELOPMENT` authorizes the agent to report development readiness.

### Readiness safety

- Do not start the user's product-development task during this audit.
- Do not create fake Engineers, fake tool responses, mock PASS evidence for live integrations, or mark an untested component as activated.
- Never bypass authentication, permission, governance, or approval boundaries.
- Ask before destructive or irreversible changes, production changes, system-wide installs, credential access, external side effects, security/privacy boundary changes, or changes outside the approved workspace.
- Record checks as `BLOCKED` when a required capability is unavailable or approval is needed. Retry safe, actionable failures, but do not run an unbounded process that hangs forever.
- The MCP readiness session is in-memory. If the MCP server restarts, reconnect and rerun the audit.

## 4. Development Mode

Only after the readiness report returns `READY_FOR_DEVELOPMENT` may the agent begin the user's requested development task. Then follow all applicable Engineer instructions, architecture rules, testing requirements, and approval boundaries.

## 5. Evidence-Based Final Report

Generate the final report from actual execution evidence. Never convert missing evidence into PASS.

For readiness audits, report:
- local audit and unit-test results;
- IDE Agent-to-MCP connection result;
- all 25 Engineer readiness results in canonical order;
- every required runtime/integration check;
- actual failures, fixes, retest results, and BLOCKED/NOT_VERIFIED items;
- final development gate status.

For development tasks, include these sections:
- **BEFORE:** each relevant pre-existing feature, one per line; use `Missing` only when absent.
- **AFTER:** each feature actually added or integrated, one per line.
- **ENGINEER SUMMARY:** exact registered Engineer titles and actual contributions; include only Engineers that performed work.
- **TESTING SUMMARY:** actual tools, testing types, tested features, measured results, test count, and PASS/FAIL; keep these categories separate.
- **EXECUTION SUMMARY:** each actual app/build launch, exact mode and executable name, measured elapsed time, and PASS/FAIL.
- **PROBLEM & SOLUTION:** each real problem paired with its actual resolution; use `Pending` when unresolved.
- **SUGGESTION SUMMARY:** exactly 7 relevant improvement suggestions, each with a title and short description. Applying suggestions requires the user's approval.

All report values must be dynamic and supported by actual execution evidence. Do not use fixed, placeholder, assumed, or invented values.
