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
3. Start/check `Intelligent Agent/Intelligent Engine/Runtime/Engine.py`; verify runtime imports, configuration and persistent task-state paths. Inspect `lifecycle_maintenance.tool_cleanup_candidates`; for each eligible package invoke MCP `cleanup_unused_managed_tools` with verified active-task, running-consumer/process, rollback and task-requirement lists plus non-empty safety evidence. Retain any package whose checks are unknown or unsafe.
4. Verify all 25 Engineer profiles in canonical order and actually activate every Engineer one by one. Each Engineer must inspect the real project state in its own domain and submit an individual readiness report; merely finding its folder or instruction file is not activation.
5. Each Engineer report must state: unique execution ID and activation proof; role-specific actions/checks and evidence; what exists and what is missing in its domain; implementation status (PRESENT/NOT_PRESENT/PARTIAL); domain readiness (READY/READY_WITH_CONDITIONS/NOT_READY); domain test status (PASS/NOT_APPLICABLE/FAIL/BLOCKED/NOT_TESTED); exact reason and discovery evidence when a capability, component or test target is unavailable; and any required repair or recommendation. Activation success is separate from product implementation and test applicability: an Engineer may be ACTIVATED while its domain implementation is NOT_PRESENT and its domain test is NOT_APPLICABLE.
6. Discover the real project architecture and all declared application/build targets from authoritative project files (for example CMakeLists.txt, CMakePresets.json, solution/project files, build scripts and existing build manifests). Build a target inventory from evidence, not guessed executable names. For every existing applicable application target, discover available Debug and Release configurations and verify each configuration separately: use the project's existing build system, established output layout and declared build commands; build only targets that the project actually declares; then launch the resulting matching executable and capture its exact path, configuration, PID, exit/launch result and real application interactions. Do not let one launcher (for example a mode selector) stand in for separate applications or modes. Do not treat unit-test executables as GUI applications; execute them through the test runner. If a configuration or target is absent, record NOT_APPLICABLE or BLOCKED with the exact searched files/paths and reason. Never create a new build directory/configuration or overwrite an existing artifact merely to make a check appear complete; use the architecture/build owner's established output layout and request/coordinate a justified build-layout change with the owning Engineer. Do not create product features during readiness-only verification.
7. Intelligent Engine audits every individual report and captured result. Repair fixable system/readiness failures and repeat verification until PASS or a genuine external blocker. Do not mark Development Ready while any mandatory applicable check is failed, blocked, missing or unverified. Keep product development paused during the initial readiness-only run.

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
11. **Final Release smoke run — exactly once:** After all required Engineer self-tests, QA tests/retests and Intelligent Engine audit gates PASS, launch the project's designated primary Release Mode EXE exactly once as the final completion smoke check. This final single launch is additional to (and does not replace) the earlier per-target Debug/Release matrix verification required when a user explicitly requests a readiness/build matrix or when the task acceptance criteria require it. Capture its real launch/result evidence; do not launch an unrelated EXE. If no valid Release EXE exists or launch is blocked, record that honestly and do not claim PASS.
12. **Capture Release performance evidence:** After the single Release launch, capture available runtime measurements for Startup Time, CPU Usage, RAM Usage, GPU Usage and Disk I/O, with units and measurement context where available. Use actual observed data only. If a metric cannot be measured or the host does not expose it, mark it `NOT MEASURED` or `NOT AVAILABLE`; never estimate, infer or fabricate a value. Preserve the launch and measurement evidence for the report.
13. **Final report — only after Release run:** Once the single Release launch has completed its verification and performance-evidence capture, render the mandatory Task Final Report Markdown table in the connected AI Agent conversation. Populate Execution Summary with the actual Release EXE and captured metrics. The report must end with exactly one concise `Release Mode: <EXE name> — PASS/FAIL/BLOCKED` line based on the single launch result. If launch fails or is blocked, still generate the report with the actual available evidence and clearly show FAIL/BLOCKED; do not hide the result. Do not create a report file unless explicitly requested.

## C. Engineer team and activation evidence

The team contains exactly 25 roles in this canonical order:

Architecture → UI-UX → AI-ML → Backend → Blockchain → Cross-Platform → Database → DevOps → Digital Twin → Frontend → Geospatial → Governance → Knowledge → Networking → Observability → Performance → Privacy → Quantum Computing → Release → Reliability → Robotics → Security → Sustaining → QA Automation → QA Testing.

For every DO Task, all 25 Engineers must be activated in canonical order and perform a meaningful, independent domain assessment. Each activation record must contain a unique `execution_id`, exact role, role-specific actions and checks, and inspectable evidence; do not reuse generic or identical evidence. Engineers proactively identify defects, risks and improvement opportunities in their domains and use verified outcomes to improve domain practices over time. Only the responsible/relevant Engineers implement task changes; other Engineers report findings to Intelligent Agent. QA Automation and QA Testing are also activated for every DO Task and remain responsible for independent final QA.

Each Engineer owns only its assigned domain and authorized workspace. Full domain autonomy does not grant unrestricted OS, external-account, credential or production access.

## D. Evidence contracts

- Assessment PASS: matching `task_id`, exact canonical Engineer role, role-specific assessment findings, and non-empty inspectable evidence. Every one of the 25 roles must assess before implementation dispatch.
- MCP task sequence: call `start_task` without implementation owners; submit all 25 role assessments through `record_agent_activity` in canonical order; only after 25/25 call `assign_implementation_engineers` with relevant first-23 Domain Engineers. MCP rejects early assignment, implementation activity, self-tests, or implementation reports.
- Implementation PASS: matching `task_id`, exact selected Domain Engineer identity, completed-work summary, non-empty inspectable evidence, and self-test outcome PASS with executed checks and evidence.
- QA Automation PASS: actual non-empty command records with command, working directory, exit code 0, passed test count greater than zero, failed count 0, and inspectable output.
- QA Testing PASS: applicable application artifact path, launch attempted, successful result, positive process ID, and non-empty real interactions with PASS results and evidence.
- NOT_APPLICABLE: permitted only with concrete discovery evidence proving that no applicable component, test suite, runnable target or check exists. Record what was searched, where it was searched, and why no test can apply. This is not an Engineer activation failure.
- Readiness Engineer report: include unique execution ID, exact role, activation proof, role-specific actions/checks, current domain state, implementation status, domain readiness, test applicability/status, evidence, blockers and repair/recommendation. Keep activation, implementation presence, readiness and test status as separate fields.
- Host/runtime PASS: actual operation and inspectable result, not a plan or generated workflow contract.

## E. Failure ownership and recovery

- **Product/domain defect:** responsible Domain Engineer diagnoses, fixes and self-tests.
- **QA finding:** QA role records and reports the defect; Intelligent Agent routes it to the responsible Engineer.
- **Workflow/orchestration defect:** Intelligent Agent diagnoses and coordinates correction; Intelligent Engine audits the proposed change and verifies the outcome.
- **Governance/evidence defect:** Intelligent Engine identifies the failed gate and required evidence; Intelligent Agent coordinates the corrective action.
- **MCP/host/runtime defect:** Intelligent Agent coordinates recovery; connected IDE AI Agent performs the authorized host operation through MCP; Intelligent Engine verifies the result.

Persist task state and checkpoints so interrupted work can resume. Use bounded per-action timeouts, resource limits, duplicate-failure/no-progress detection, rollback for unsafe changes and a durable retry queue. Continue while a safe, authorized, actionable repair exists. If blocked by unavailable credentials, hardware, external service or denied host permission, preserve NOT READY/BLOCKED, record exact evidence and remaining checks, and stop rather than fabricating success or looping forever.

## F. Tools and security

Engineers use `Intelligent Agent/Tool Manager/` as the single flat shared tool location; no Engineer-local Tools folders and no category/domain subfolders. **At initial `Follow AGENTS.md` readiness, every Engineer must independently infer the relevant starter tools from the actual project architecture and its own domain, even when product source folders are empty.** Empty code is not a reason to skip discovery. First inspect host tools and Tool Manager for compatible versions; then install only missing tools justified by the discovered stack and immediate readiness checks. Do not install a universal or speculative package bundle. The current managed installer supports Python packages; use it for genuinely required Python packages (including the configured test runner when missing). Native compilers, CMake, Qt SDKs and desktop applications must be discovered on the host; if missing, use a separately supported authorized installer or report the exact host prerequisite as BLOCKED. Never claim the Python package installer installed native tools or modify global machine software through an unsupported path. Avoid duplicate package versions and do not silently overwrite a working version.

After every actual managed-tool invocation, call MCP `record_managed_tool_usage` with the exact tool name, Engineer, task ID and real invocation evidence. On Engine startup/workflow entry, inspect the 30-day cleanup candidates and call `cleanup_unused_managed_tools` with evidence-based active-task, active-consumer, rollback and current-task requirement lists. Include non-empty evidence of the live safety checks, and provide empty lists only when each check is confirmed clear. The cleanup operation also checks reverse dependencies and project dependency manifests, and removes only verified Tool Manager-owned Python distribution files. Unknown or unsafe cases are retained. Global/system tools and desktop applications are never removed by this managed cleanup.

The inactivity limit is exactly 30 days from the last recorded real use (or installation timestamp if the tool has never been used). Cleanup runs when the Engine/connected workflow is invoked; it is not a background Windows service and cannot run while the host is stopped. Baseline discovery is mandatory; baseline installation is selective and project-derived. Do not create a speculative package bundle or alter unrelated machine software.

Never bypass host permissions, authentication, sandboxing or security controls. Never expose secrets or delete unrelated user files. Keep Intelligent Agent-owned source, configuration, tests, logs, task state and generated artifacts under `Intelligent Agent/`; keep the repository root clean.

## G. Readiness and completion gates

Development Ready requires fresh evidence for:
- live MCP handshake and actual tool invocation;
- current Engine startup and runtime checks;
- all 25 distinct role-specific readiness activations in canonical order;
- task-state persistence and recovery checks;
- tool discovery/invocation and permission-boundary enforcement;
- actual automated QA execution when an applicable test suite exists, otherwise evidence-backed NOT_APPLICABLE;
- actual application/EXE launch and UI interaction for every applicable declared target/configuration required by the task; for an explicit Debug/Release readiness matrix, each existing application target must be built/launched/tested separately in both configurations. A missing target/configuration requires concrete discovery evidence and NOT_APPLICABLE/BLOCKED, never substitution by another EXE;
- clean project-root state and no unresolved FAIL, BLOCKED, missing or stale mandatory evidence.

For a normal task, completion requires activation and evidence-backed assessment from all 25 Engineers, deliverables and self-tests from every implementing Engineer, relevant regressions, both independent QA gates, Engine governance approval and acceptance criteria PASS.

The Task Final Report is an in-conversation Markdown table, not a generated file by default. Separate completed, pending, blocked and unverified items. Never claim readiness or successful execution without evidence.
