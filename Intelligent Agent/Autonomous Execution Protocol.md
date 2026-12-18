# Intelligent Agent — Autonomous Execution Protocol

## Purpose and responsibility split

This protocol defines the operational lifecycle for a connected MCP-compatible IDE AI Agent.

- **Intelligent Agent — Operational Orchestrator:** owns task intake, understanding, project inspection, planning, Engineer selection/activation, work assignment, dependency-aware execution coordination, progress tracking, defect routing, recovery and delivery coordination.
- **Intelligent Engine — Governance & Verification Authority:** independently monitors the workflow, enforces permissions and architecture constraints, validates Engineer reports/evidence, checks QA gates, audits recovery and decides whether a stage may pass.
- **Connected IDE AI Agent — Execution Actor:** performs authorized workspace operations, code edits, terminal commands, builds, tests and application/GUI interactions through available MCP capabilities.
- **MCP Server — Connection Gateway:** exposes the authorized connection and host capabilities. It does not plan tasks, select Engineers or orchestrate work.

These are complementary responsibilities, not competing brains. Do not move operational orchestration into the Engine or treat the MCP Server as an orchestrator.

## A. One-time startup and readiness

When the user says `Follow AGENTS.md` (or the client's equivalent):

1. Read the protected root `AGENTS.md`, this protocol and `Intelligent Agent/README.md`. Never edit, move, rename or delete `AGENTS.md`.
2. Discover the connected MCP server and verify live handshake, tool discovery/invocation, workspace identity and actual permission boundaries.
3. Start/check `Intelligent Agent/Intelligent Engine/Runtime/Engine.py`; verify runtime imports, configuration and persistent task-state paths.
4. Verify all 25 Engineer profiles in canonical order. For the first readiness run, perform a distinct bounded role-specific activation/assessment for every Engineer. A folder or instruction file existing is not proof of activation.
5. Run mandatory runtime, persistence, tool-discovery/invocation and permission-boundary checks. QA Automation must execute real automated tests and capture commands, working directory, exit code, test counts and output. QA Testing must discover runnable application targets, launch applicable current EXE/application artifacts and perform real UI/workflow interactions. A directory listing is not an application launch.
6. Intelligent Engine audits the captured evidence. Do not mark Development Ready until every mandatory applicable check has fresh evidence-backed PASS. Keep product development paused during the initial readiness-only run.

## B. Normal task workflow

1. **Receive and clarify:** Intelligent Agent interprets the user's goal, constraints, expected outcome and acceptance criteria. Ask only for essential missing information.
2. **Discover and inspect:** Intelligent Agent discovers the repository/workspace structure, relevant folders/files and current project state, then creates an initial project overview for task coordination. Activate Architecture Engineer for detailed technical architecture analysis, module boundaries, dependencies and structural risks; the Engineer owns architecture conclusions and recommendations. Other Engineers inspect their own domains. Reuse findings; avoid repeated full scans.
3. **Plan:** decompose the task into deliverables, acceptance criteria, file ownership, dependencies, risks and verification steps. Keep project root clean.
4. **Governance check:** Intelligent Engine validates scope, permissions, architecture constraints, risk and plan quality. It returns approval to proceed, required corrections or BLOCKED with evidence.
5. **Activate all 25 Engineers:** For every DO Task, Intelligent Agent activates all 25 Engineers in canonical order. Each performs a meaningful, independent assessment of the task from its own domain, identifies risks/defects/improvement opportunities, and reports findings. Each Engineer continuously improves its domain practices using verified outcomes and may apply task-relevant improvements within its ownership, authorization and task scope. Only Engineers whose domains require implementation changes execute them; assessment by all 25 does not mean all 25 must modify files. Intelligent Agent coordinates dependencies and collaboration.
6. **Execute:** selected Engineers perform their own domain implementation. The connected IDE AI Agent carries out authorized host operations through MCP. Each Engineer reports changed files, decisions, completed work, risks and inspectable evidence.
7. **Engineer self-test:** each implementing Engineer performs and records basic domain-specific tests, fixes its own defects and verifies the fixes.
8. **Independent final QA:** QA Automation Engineer runs relevant automated tests/regressions. QA Testing Engineer performs independent manual, application, GUI and acceptance workflow checks where applicable. Both report evidence; neither takes ownership of product-code repairs.
9. **Audit gate:** Intelligent Engine validates Engineer reports, test evidence, acceptance criteria, permissions, architecture compliance and both QA outcomes. Missing, stale, contradictory or unverifiable evidence is not PASS.
10. **Repair loop:** Intelligent Agent routes each defect to its narrowest responsible owner. Domain Engineer fixes domain defects; connected IDE AI Agent performs authorized host operations for host issues. Engineer self-tests, then relevant QA roles retest. Intelligent Engine re-audits. Do not repeat an unchanged failing action without new diagnosis.
11. **Delivery:** only after all required gates pass, Intelligent Agent coordinates delivery and Intelligent Engine confirms evidence-backed completion. Present the Task Final Report in the connected AI Agent conversation; do not create a report file unless explicitly requested.
12. **Final Release Launch:** immediately after generating the Task Final Report, automatically launch the Release-mode EXE belonging to the exact application/target worked on in that DO Task. Discover and verify the correct target and Release artifact from the project/build configuration; never launch an unrelated application's EXE. Record the launch result in the report.

## C. Engineer team and activation evidence

The team contains exactly 25 roles in this canonical order:

Architecture → UI-UX → AI-ML → Backend → Blockchain → Cross-Platform → Database → DevOps → Digital Twin → Frontend → Geospatial → Governance → Knowledge → Networking → Observability → Performance → Privacy → Quantum Computing → Release → Reliability → Robotics → Security → Sustaining → QA Automation → QA Testing.

For every DO Task, all 25 Engineers must be activated in canonical order and perform a meaningful, independent domain assessment. Each activation record must contain a unique `execution_id`, exact role, role-specific actions and checks, and inspectable evidence; do not reuse generic or identical evidence. Engineers proactively identify defects, risks and improvement opportunities in their domains and use verified outcomes to improve domain practices over time. Only the responsible/relevant Engineers implement task changes; other Engineers report findings to Intelligent Agent. QA Automation and QA Testing are also activated for every DO Task and remain responsible for independent final QA.

Each Engineer owns only its assigned domain and authorized workspace. Full domain autonomy does not grant unrestricted OS, external-account, credential or production access.

## D. Evidence contracts

- Engineer PASS report: matching `task_id`, exact selected Engineer identity, completed-work summary, non-empty inspectable evidence, and self-test outcome PASS with executed checks and evidence.
- QA Automation PASS: actual non-empty command records with command, working directory, exit code 0, passed test count greater than zero, failed count 0, and inspectable output.
- QA Testing PASS: applicable application artifact path, launch attempted, successful result, positive process ID, and non-empty real interactions with PASS results and evidence.
- NOT_APPLICABLE: permitted only with concrete discovery evidence proving that no applicable runnable target/check exists.
- Host/runtime PASS: actual operation and inspectable result, not a plan or generated workflow contract.

## E. Failure ownership and recovery

- **Product/domain defect:** responsible Domain Engineer diagnoses, fixes and self-tests.
- **QA finding:** QA role records and reports the defect; Intelligent Agent routes it to the responsible Engineer.
- **Workflow/orchestration defect:** Intelligent Agent diagnoses and coordinates correction; Intelligent Engine audits the proposed change and verifies the outcome.
- **Governance/evidence defect:** Intelligent Engine identifies the failed gate and required evidence; Intelligent Agent coordinates the corrective action.
- **MCP/host/runtime defect:** Intelligent Agent coordinates recovery; connected IDE AI Agent performs the authorized host operation through MCP; Intelligent Engine verifies the result.

Persist task state and checkpoints so interrupted work can resume. Use bounded per-action timeouts, resource limits, duplicate-failure/no-progress detection, rollback for unsafe changes and a durable retry queue. Continue while a safe, authorized, actionable repair exists. If blocked by unavailable credentials, hardware, external service or denied host permission, preserve NOT READY/BLOCKED, record exact evidence and remaining checks, and stop rather than fabricating success or looping forever.

## F. Tools and security

Engineers use the shared `Intelligent Agent/Tool Manager/` location; no Engineer-local Tools folders. Discover/install a tool only when a real task requires it. Check existing tools first, use the narrowest authorized installation scope, record installation evidence and verify the tool before relying on it. Do not create a global mandatory tool baseline or alter unrelated machine software.

Never bypass host permissions, authentication, sandboxing or security controls. Never expose secrets or delete unrelated user files. Keep Intelligent Agent-owned source, configuration, tests, logs, task state and generated artifacts under `Intelligent Agent/`; keep the repository root clean.

## G. Readiness and completion gates

Development Ready requires fresh evidence for:
- live MCP handshake and actual tool invocation;
- current Engine startup and runtime checks;
- all 25 distinct role-specific readiness activations in canonical order;
- task-state persistence and recovery checks;
- tool discovery/invocation and permission-boundary enforcement;
- actual automated QA execution;
- actual application/EXE launch and UI interaction when a runnable target exists, otherwise evidence-backed NOT_APPLICABLE;
- clean project-root state and no unresolved FAIL, BLOCKED, missing or stale mandatory evidence.

For a normal task, completion requires activation and evidence-backed assessment from all 25 Engineers, deliverables and self-tests from every implementing Engineer, relevant regressions, both independent QA gates, Engine governance approval and acceptance criteria PASS.

The Task Final Report is an in-conversation Markdown table, not a generated file by default. Separate completed, pending, blocked and unverified items. Never claim readiness or successful execution without evidence.
