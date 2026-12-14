# Agent Operating Instructions

## 1. Project Engineering Rules

- Follow the architecture already established in this repository.
- Keep frontend and backend code separate. For OmniXX, use Qt 6 with Qt WebEngine for the HTML/CSS/JavaScript frontend and C++ for the application backend. Use Python for AI/agent framework automation, not as the application backend. Do not introduce QML, Qt Quick, or Qt Widgets as the frontend.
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
5. Run the relevant automated tests and integration checks. For host-specific behavior, use the actual connected IDE, workspace, and available tools; do not substitute a mocked test for a live integration claim.
6. For every actionable failure, identify its cause, make the smallest safe repair, and rerun the failed check plus relevant regression tests. Continue until the required checks pass or a genuine external/approval blocker prevents progress.
7. Call `get_readiness_report` and verify every required gate. Only `READY_FOR_DEVELOPMENT` authorizes the agent to report development readiness.

### Readiness safety

- Do not start the user's product-development task during this audit.
- Do not create fake Engineers, fake tool responses, mock PASS evidence for live integrations, or mark an untested component as activated.
- Never bypass authentication, permission, governance, or approval boundaries.
- Ask before destructive or irreversible changes, production changes, system-wide installs, credential access, external side effects, security/privacy boundary changes, or changes outside the approved workspace.
- Retry safe, actionable failures. Do not run an unbounded process that hangs forever. If a required capability is unavailable or approval is needed, stop that check as `BLOCKED`, explain the exact blocker, and keep development readiness false.
- The MCP readiness session is in-memory. If the MCP server restarts, reconnect and rerun the audit.

## 4. Development Mode

Only after the readiness report returns `READY_FOR_DEVELOPMENT` may the agent begin the user's requested development task. Then follow all applicable Engineer instructions, architecture rules, testing requirements, and approval boundaries.

## 5. Evidence-Based Final Report

Generate the final report from actual execution evidence. Clearly separate:
- verified PASS checks;
- failed checks and their fixes;
- BLOCKED or NOT_VERIFIED checks;
- Engineers that actually completed readiness assessment;
- tests actually executed and their real results;
- any remaining limitations.

Never convert missing evidence into PASS. Do not report the system as development-ready while any mandatory gate is failed, blocked, or unverified.
