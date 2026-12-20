# Intelligent Agent — Autonomous Execution Protocol

## Purpose and responsibility split

This protocol defines the operational lifecycle for a connected MCP-compatible IDE AI Agent.

- **Intelligent Agent — Operational Orchestrator:** owns task intake, understanding, project inspection, broadcast activation of all 23 Domain Engineers, progress tracking, concrete file-collision/dependency coordination, defect routing, recovery and delivery coordination. It does not preselect which domains are relevant or prescribe Engineer solutions.
- **Intelligent Engine — Governance & Verification Authority:** independently monitors the workflow, enforces permissions and architecture constraints, validates Engineer reports/evidence, checks QA gates, audits recovery and decides whether a stage may pass.
- **Connected IDE AI Agent — Execution Actor:** performs authorized workspace operations, code edits, terminal commands, builds, tests and application/GUI interactions through available MCP capabilities.
- **MCP Server — Connection Gateway:** exposes the authorized connection and host capabilities. It does not plan tasks, select Engineers or orchestrate work.

These are complementary responsibilities, not competing brains. Do not move operational orchestration into the Engine or treat the MCP Server as an orchestrator.

## A. One-time startup and readiness

When the user says `Follow AGENTS.md` (or the client's equivalent):

1. Read the protected root `AGENTS.md`, this protocol and `Intelligent Agent/README.md`. Never edit, move, rename or delete `AGENTS.md`.
2. Discover the connected MCP server and verify live handshake, tool discovery/invocation, workspace identity and actual permission boundaries.
3. Start/check `Intelligent Agent/Intelligent Engine/Runtime/Engine.py`; verify runtime imports, configuration and persistent task-state paths.
4. Verify all 25 Engineer profiles, then activate every Engineer individually in canonical order for a readiness-only self-check. Each must load its own instructions, respond to a bounded verification prompt, report its activation result and provide inspectable evidence. This is not a development task and does not authorize product implementation.
5. Intelligent Engine must generate a structured verification plan only: checks, owners, evidence requirements and repair/retest order. The plan must not create a product task, dispatch implementation work or execute a development task. Do not edit product/application source code or add product features.
6. Verify Tool Manager: discover existing tools, identify only genuinely required missing tools from Intelligent Engine, each Engineer profile and QA runtime needs, install only those within authorized managed scope, verify versions and real invocation, then run the cleanup audit and safe-removal candidate/dependency checks. Do not install an arbitrary tool baseline.
7. QA Automation Engineer runs the Intelligent Agent framework's actual automated tests and performs a read-only project inventory to confirm whether product source/build assets exist. QA Testing Engineer independently enumerates and executes every discovered existing build target, recording command/exit code/evidence; if a runnable application exists, launch it and perform interactions. If the project is empty or has no runnable target, report evidence-backed NOT_APPLICABLE and state that the project is empty/no runnable target; do not invent a build. For an empty project, present three choices: provide existing project files, separately authorize a new development task, or leave the project empty; never choose automatically.
8. Prove recovery capability with a controlled fault inside a disposable Intelligent Agent test/runtime fixture: detect it, diagnose root cause, apply a framework-only repair and retest. If an existing product build fails, activate the responsible Domain Engineer in DIAGNOSTIC_ONLY mode to report root cause and proposed fix; do not modify product/application source code. Retest every permitted framework repair.
9. Intelligent Engine audits the captured evidence. Do not mark Development Ready until all 25 Engineer activations, the verification-only planning check and every other mandatory applicable check have fresh evidence-backed PASS. Keep product development paused throughout this run.

## B. Normal task workflow

1. **Receive and clarify:** Intelligent Agent interprets the user's goal, constraints, expected outcome and acceptance criteria. Ask only for essential missing information.
2. **Inspect:** inspect the relevant project architecture, existing implementation, conventions, dependencies and current state before changing files. Reuse findings; avoid repeated full scans.
3. **Prepare task context:** capture the user goal, acceptance criteria and relevant project context; do not pre-decide domain assignments or technical solutions.
4. **Activate all Domain Engineers:** For every normal DO Task, Intelligent Agent activates all 23 Domain Engineers with the same task brief and relevant project context. It does not preselect relevant domains or prescribe solutions. Each Engineer independently decides what, if anything, its own domain should contribute, then immediately implements and self-tests justified work within that domain. If no work applies, it submits NOT_APPLICABLE with a reason. All 23 must report. QA Automation and QA Testing acknowledge the task as part of the 25-role activation, then perform independent final QA after domain implementation; they never implement product code.
5. **Execute:** each Engineer performs only its own domain implementation. The connected IDE AI Agent carries out authorized host operations through MCP. Each Engineer reports changed files, decisions, completed work, risks and inspectable evidence.
6. **Engineer self-test:** each implementing Engineer performs and records basic domain-specific tests, fixes its own defects and verifies the fixes.
7. **Independent final QA:** QA Automation Engineer runs relevant automated tests/regressions. QA Testing Engineer performs independent manual, application, GUI and acceptance workflow checks where applicable. Both report evidence; neither takes ownership of product-code repairs.
8. **Audit gate:** Intelligent Engine validates Engineer reports, test evidence, acceptance criteria, permissions, architecture compliance and both QA outcomes. Missing, stale, contradictory or unverifiable evidence is not PASS.
9. **Repair loop:** Intelligent Agent routes each defect to its narrowest responsible owner. Domain Engineer fixes domain defects; connected IDE AI Agent performs authorized host operations for host issues. Engineer self-tests, then relevant QA roles retest. Intelligent Engine re-audits. Do not repeat an unchanged failing action without new diagnosis.
10. **Delivery:** only after all required gates pass, Intelligent Agent coordinates delivery and Intelligent Engine confirms evidence-backed completion. Present the Task Final Report in the connected AI Agent conversation; do not create a report file unless explicitly requested.
11. **Final Release Launch:** immediately after generating the Task Final Report, automatically launch the Release-mode EXE belonging to the exact application/target worked on in that DO Task. Discover and verify the correct target and Release artifact from the project/build configuration; never launch an unrelated application's EXE. Record the launch result in the report.

## C. Engineer team and activation evidence

The team contains exactly 25 roles in this canonical order:

Architecture → UI-UX → AI-ML → Backend → Blockchain → Cross-Platform → Database → DevOps → Digital Twin → Frontend → Geospatial → Governance → Knowledge → Networking → Observability → Performance → Privacy → Quantum Computing → Release → Reliability → Robotics → Security → Sustaining → QA Automation → QA Testing.

For every DO Task, Intelligent Agent activates all 23 Domain Engineers with the same task brief and project context. Each of all 23 Domain Engineers independently decides whether its own domain has justified work and immediately implements and self-tests it during that same activation. If not applicable, it submits NOT_APPLICABLE with a clear reason. All 23 reports are required. QA Automation and QA Testing are also activated with the task, acknowledge their QA scope, then perform independent final QA after implementation.

Each Engineer independently decides its own domain contribution but owns only its assigned domain. Full autonomy does not grant unrestricted OS, external-account, credential or production access. Architecture Engineer owns architecture; Performance Engineer owns performance engineering; every specialist discipline belongs to its named Engineer. Out-of-domain findings are reported, never self-implemented.

## STRICT DOMAIN OWNERSHIP — MANDATORY EXECUTION RULE

Every Engineer must declare its assigned domain, in-scope deliverable and out-of-scope responsibilities before acting. It may analyze, plan, decide, implement, test, debug and improve only work that belongs to its own role-specific domain. Specialist-wide responsibilities have one designated owner: Architecture Engineer owns architecture; Performance Engineer owns performance engineering; Security Engineer owns security; Privacy Engineer owns privacy; Reliability Engineer owns reliability; and the same exclusive-ownership rule applies to every other specialist role.

An Engineer may perform routine local implementation choices and self-tests required by its own deliverable, but may not take over another Engineer's specialist analysis, design, implementation, optimization, approval or repair. If it detects an out-of-domain issue, it records evidence and routes it to Intelligent Agent, which activates the responsible Engineer. Architecture changes must be proposed to and owned by Architecture Engineer. Performance profiling, benchmarking, bottleneck diagnosis and performance optimization must be owned by Performance Engineer. No task wording, technical ability, shared file or dependency grants an exception. QA Engineers verify independently and do not implement product fixes. Intelligent Engine enforces this boundary as a governance gate; out-of-domain changes are rejected and must be reverted or reassigned.

Full autonomy applies only inside the Engineer's assigned domain; it is not cross-domain authority.

## D. Evidence contracts

- All 25 roles must provide activation acknowledgement. The 23 Domain Engineers must each submit a structured implementation or NOT_APPLICABLE report. QA roles acknowledge the initial task broadcast and later submit independent final-QA evidence.
- Before writing a project file, a Domain Engineer must claim it using MCP `claim_task_file`; release the claim using `release_task_file` after the write/test cycle. A file may have only one active Engineer writer. A failed claim means do not edit that file. Claims are task-scoped and recorded as evidence.


- Engineer PASS report: matching `task_id`, exact selected Engineer identity, explicit `domain_scope` (`assigned_domain`, non-empty `in_scope_deliverables`, `out_of_scope_domains`, empty `cross_domain_changes`, and `scope_violation: false`), completed-work summary, non-empty inspectable evidence, and self-test outcome PASS with executed checks and evidence. Missing scope declarations or any cross-domain changes are rejected.
- QA Automation PASS: actual non-empty command records with command, working directory, exit code 0, passed test count greater than zero, failed count 0, inspectable output, and a read-only project inventory record stating whether product source/build assets exist.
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
- current Intelligent Engine startup and a generated verification plan that remains READINESS_ONLY and creates/executes no development task;
- discovery and individual successful activation/response evidence for all 25 Engineers, one by one in canonical order;
- verification-state persistence and recovery checks using verification-only data;
- Tool Manager discovery, installation/invocation of only genuinely required missing tools, and cleanup audit with consumer/dependency safety checks;
- actual automated QA execution against the Intelligent Agent framework;
- actual existing application/build target execution and UI interaction when targets exist, otherwise evidence-backed NOT_APPLICABLE with project discovery evidence;
- clean project-root state, unchanged AGENTS.md, no product/application source edits, and no unresolved FAIL, BLOCKED, missing or stale mandatory evidence.

For a normal task, completion requires all 23 Domain Engineer reports, passing self-tests for implemented work, reasoned NOT_APPLICABLE reports for irrelevant domains, both independent QA gates, Engine governance approval and acceptance criteria PASS.

The Task Final Report is an in-conversation Markdown table, not a generated file by default. Separate completed, pending, blocked and unverified items. Never claim readiness or successful execution without evidence.
