# Intelligent Agent — Autonomous Execution Protocol

## Purpose and responsibility split

This protocol defines the operational lifecycle for a connected MCP-compatible IDE AI Agent.

- **Intelligent Brain — Single Central Brain:** owns task intake and task-brief analysis, all-25 Engineer activation, assessment/report collection, coordination, execution routing, monitoring, governance, evidence verification, auditing, QA gates, recovery and completion reporting. It does not create Engineers' technical plans, replace specialist decisions or directly execute host operations.
- **Connected IDE AI Agent — Execution Actor:** performs authorized workspace operations, code edits, terminal commands, builds, tests and application/GUI interactions through available MCP capabilities.
- **MCP Server — Connection Gateway:** exposes the authorized connection and host capabilities. It does not plan tasks, select Engineers or orchestrate work.

Intelligent Brain is the single central brain. Monitoring, governance, evidence verification, audit and quality gates are internal Brain responsibilities; no separate Monitor component exists. MCP Server remains a connection gateway only.

## A. One-time startup and readiness

When the user says `Follow AGENTS.md` (or the client's equivalent), enter `READINESS_ONLY` mode. This is a one-time framework-and-environment verification, not a product development task.

1. **Project environment and protected entry point:** read the protected root `AGENTS.md`, this protocol and `Intelligent Agent/README.md`. Never edit, move, rename or delete `AGENTS.md`. Confirm the connected workspace identity, exact project root, path resolution, workspace access, runtime locations and actual host permission boundaries.
2. **MCP connection:** discover the configured MCP server and verify that it starts, completes a live handshake, exposes the expected tools, and successfully performs real tool discovery and invocation. A saved config or green status alone is not sufficient evidence.
3. **Intelligent Brain:** verify discovery/startup, task intake, readiness-mode control, orchestration boundaries, progress/state handling and reporting. Do not create a development task.
4. **Intelligent Brain:** start/check `Intelligent Agent/Intelligent Brain/Runtime/Brain.py`; verify imports, configuration, persistent task-state paths, governance rules and evidence validation. Invoke the real readiness entry point and capture the structured READINESS_ONLY verification plan with checks, owners, dependencies, evidence requirements and repair/retest order. A callable function, import PASS or proposed contract is not proof of generated plan output. Intelligent Brain generates the verification plan, validates its evidence and owns dispatch and execution.
5. **All 25 Engineers:** verify all profiles, then activate every Engineer individually in canonical order for a bounded readiness self-check. Each must load its own instructions, return a real response, confirm its own domain identity/boundaries and permission awareness, and provide inspectable activation evidence. Do not assign product implementation during this initial inventory or treat file presence as activation proof.
6. **Tool Management:** discover existing tools; identify only genuinely required missing tools from Intelligent Brain, Engineer and QA runtime needs; install only those within authorized managed scope; verify versions and real invocation; then perform the cleanup audit and consumer/dependency safety checks. Do not install an arbitrary baseline or automatically delete candidates.
7. **File ownership and project cleanliness:** verify task-scoped single-writer file claims and release behavior, workspace containment, approved locations for tests/logs/state/artifacts, clean project-root state and unchanged `AGENTS.md`. No product/application source edits are permitted during READINESS_ONLY.
8. **QA Automation:** run the Intelligent Agent framework's actual automated tests and record exact commands, working directories, exit codes, pass/fail/error counts and inspectable output. For each failure/error, diagnose implementation-vs-test-fixture/import/assertion mismatch with evidence. QA does not silently rewrite tests or own product repairs; Intelligent Brain routes the diagnosed issue to the owning Engineer, who repairs within domain and self-tests. Rerun targeted tests and the relevant regression suite; stale-test claims without a passing retest remain FAIL.
9. **QA Testing:** independently inspect the project, enumerate existing build targets and determine the applicable application/UI verification requirements. Record artifact identity, launch state and actual interaction evidence. If launch fails, report the launch blocker to Intelligent Brain; GUI interactions are dependent on a successful stable launch and must not be claimed before it.
10. **Build and application:** execute every discovered applicable existing build target with command/exit-code evidence. If a runnable application exists, launch the correct existing artifact, verify that it remains alive and responsive, then perform real GUI/workflow interactions. If the project is empty or no runnable target exists, record evidence-backed `NOT_APPLICABLE`; never invent a build or claim a launch.

**Failure handling and internal verification:** Intelligent Brain owns recovery orchestration, governance and evidence verification. Engineers perform domain repairs; the connected IDE AI Agent performs authorized host operations through MCP. For framework, test, MCP and verification failures, Intelligent Brain must diagnose from actual logs/output, activate the narrowest owning Engineer, obtain an authorized repair and Engineer self-test, rerun targeted and regression checks, then obtain a fresh internal verification. A stale-test mismatch is only a diagnosis until corrected tests pass. Demonstrate self-healing using a controlled fault in a disposable Intelligent Brain test/runtime fixture and persist the complete loop: failure detection → root-cause diagnosis → owning Engineer/host actor assignment → repair → Engineer self-test → QA retest → Intelligent Brain re-audit → fixture cleanup. Use bounded retries and stop on genuine external blockers.

For an existing product/application build or EXE failure during READINESS_ONLY, activate the relevant Domain Engineer for diagnosis and route host launch actions to the connected IDE AI Agent through MCP. Do not modify product/application source during this mode. Repairs may cover Intelligent Brain/MCP/QA infrastructure, launch harnesses, packaging/test configuration and authorized environment setup; if the product itself requires code changes, record the precise blocker and wait for a separately authorized development task. GUI testing is a dependent check: it starts only after the correct EXE is proven stably running; otherwise report GUI as BLOCKED_BY_LAUNCH, not as an independently failed test or a completed interaction. Intelligent Brain verifies all captured evidence internally. Any mandatory check that is FAIL, BLOCKED, missing, stale or unverifiable keeps the result NOT READY. A check is `NOT_APPLICABLE` only with concrete discovery evidence. Keep product development paused throughout.

If the project is empty, report applicable build/application checks as evidence-backed `NOT_APPLICABLE` and present three choices: provide existing project files, separately authorize a new development task, or leave the project empty. Never choose automatically.

## B. Normal task workflow

1. **Receive and analyze:** Intelligent Brain analyzes the user's task brief to understand the goal, explicit constraints, expected outcome and acceptance criteria. It may clarify essential ambiguity, but must not decide domain applicability, decompose technical deliverables or create technical implementation plans.
2. **Inspect:** inspect the relevant project architecture, existing implementation, conventions, dependencies and current state before changing files. Reuse findings; avoid repeated full scans.
3. **Prepare and broadcast task context:** Intelligent Brain captures the analyzed user goal, explicit constraints, acceptance criteria and relevant project context, then gives the same brief to all 25 Engineers. It does not preselect eligible domains or prescribe technical solutions.
4. **Independent assessments and per-Engineer start gate:** all 25 Engineers independently decide whether their own domain is APPLICABLE or NOT_APPLICABLE and submit findings, risks, missing requirements and improvement proposals. Each APPLICABLE Domain Engineer creates its own domain-specific technical plan; NOT_APPLICABLE Engineers explain why their domain has no contribution and create no implementation plan. QA Engineers assess QA scope but do not implement product code. An APPLICABLE Domain Engineer may begin its own implementation and self-testing immediately after its own valid assessment and non-empty technical plan are recorded. It must not wait for the other 24 assessments. The Brain tracks all assessments independently; 25/25 is a final QA/completion prerequisite, not a global implementation-start gate. Missing assessments must be collected before final QA/completion, but do not stop already-cleared domain work.
5. **Engineer-owned parallel planning and implementation:** each APPLICABLE Domain Engineer follows and owns its own technical plan, then implements and self-tests within its own domain as soon as its own assessment/plan is valid; it does not wait for a global 25/25 gate. Intelligent Brain coordinates dependencies and genuine conflicts but must not rewrite, replace or generate the Engineer's technical plan. NOT_APPLICABLE Engineers do not make changes. QA Engineers remain independent and do not implement product code. The connected IDE AI Agent performs authorized host operations through MCP.
6. **Engineer self-test:** each implementing Engineer performs and records basic domain-specific tests, fixes its own defects and verifies the fixes.
7. **Independent final QA:** QA Automation Engineer runs relevant automated tests/regressions. QA Testing Engineer performs independent manual, application, GUI and acceptance workflow checks where applicable. Both report evidence; neither takes ownership of product-code repairs.
8. **Audit gate:** Intelligent Brain validates Engineer reports, test evidence, acceptance criteria, permissions, architecture compliance and both QA outcomes. Missing, stale, contradictory or unverifiable evidence is not PASS.
9. **Repair loop:** Intelligent Brain routes each defect to its narrowest responsible owner. Domain Engineer fixes domain defects; connected IDE AI Agent performs authorized host operations for host issues. Engineer self-tests, then relevant QA roles retest. Intelligent Brain re-audits. Do not repeat an unchanged failing action without new diagnosis.
10. **Delivery:** only after all required gates pass, Intelligent Brain coordinates delivery and Intelligent Brain confirms evidence-backed completion. Present the Task Final Report in the connected AI Agent conversation; do not create a report file unless explicitly requested.
11. **Conditional Release Launch:** launch a Release-mode EXE only when the task produced or changed a runnable application and a matching Release artifact exists. Otherwise record `NOT_APPLICABLE` with discovery evidence; never invent an artifact or launch an unrelated application.

## C. Engineer team and activation evidence

The team contains exactly 25 roles in this canonical order:

Architecture → UI-UX → AI-ML → Backend → Blockchain → Cross-Platform → Database → DevOps → Digital Twin → Frontend → Geospatial → Governance → Knowledge → Networking → Observability → Performance → Privacy → Quantum Computing → Release → Reliability → Robotics → Security → Sustaining → QA Automation → QA Testing.

For every normal DO Task, Intelligent Brain activates all 25 Engineers in canonical order and broadcasts the same brief. Each Engineer independently decides APPLICABLE/NOT_APPLICABLE. An APPLICABLE Domain Engineer includes its own non-empty domain-specific technical plan and may start its own implementation/self-test as soon as that assessment and plan are valid; it does not wait for other Engineers' assessments. A NOT_APPLICABLE Engineer submits its rationale and does no implementation. The Brain validates and coordinates decisions but must not author, merge or dictate Engineers' technical plans. All 25 assessments must be collected and validated before final QA/completion, but are not a global implementation gate. QA Automation and QA Testing assess QA scope first, then perform independent final QA after all applicable domain implementation reports/self-tests are complete.

Each Engineer independently decides its own domain contribution but owns only its assigned domain. Full autonomy does not grant unrestricted OS, external-account, credential or production access. Architecture Engineer owns architecture; Performance Engineer owns performance engineering; every specialist discipline belongs to its named Engineer. Out-of-domain findings are reported, never self-implemented.

## STRICT DOMAIN OWNERSHIP — MANDATORY EXECUTION RULE

Every Engineer must declare its assigned domain, in-scope deliverable and out-of-scope responsibilities before acting. It may analyze, plan, decide, implement, test, debug and improve only work that belongs to its own role-specific domain. Specialist-wide responsibilities have one designated owner: Architecture Engineer owns architecture; Performance Engineer owns performance engineering; Security Engineer owns security; Privacy Engineer owns privacy; Reliability Engineer owns reliability; and the same exclusive-ownership rule applies to every other specialist role.

An Engineer may perform routine local implementation choices and self-tests required by its own deliverable, but may not take over another Engineer's specialist analysis, design, implementation, optimization, approval or repair. If it detects an out-of-domain issue, it records evidence and routes it to Intelligent Brain, which activates the responsible Engineer. Architecture changes must be proposed to and owned by Architecture Engineer. Performance profiling, benchmarking, bottleneck diagnosis and performance optimization must be owned by Performance Engineer. No task wording, technical ability, shared file or dependency grants an exception. QA Engineers verify independently and do not implement product fixes. Intelligent Brain enforces this boundary as a governance gate; out-of-domain changes are rejected and must be reverted or reassigned.

Full autonomy applies only inside the Engineer's assigned domain; it is not cross-domain authority.

## D. Evidence contracts

- All 25 roles must provide structured independent assessments before final QA/completion. Each assessment must contain `decision` (APPLICABLE/NOT_APPLICABLE), `findings`, `risks`, `missing_requirements`, and `improvement_proposals`; APPLICABLE Domain Engineers also provide a non-empty `technical_plan`. A Domain Engineer may claim files, implement and self-test after its own valid APPLICABLE assessment/plan; no other Engineer's assessment is a prerequisite. QA roles later submit independent final-QA evidence. The Brain validates the complete 25/25 assessment set before final QA/completion.
- Before writing a project file, a Domain Engineer must claim it using MCP `claim_task_file`; release the claim using `release_task_file` after the write/test cycle. A file may have only one active Engineer writer. A failed claim means do not edit that file. Claims are task-scoped and recorded as evidence.


- Engineer PASS report: matching `task_id`, exact selected Engineer identity, explicit `domain_scope` (`assigned_domain`, non-empty `in_scope_deliverables`, `out_of_scope_domains`, empty `cross_domain_changes`, and `scope_violation: false`), completed-work summary, non-empty inspectable evidence, and self-test outcome PASS with executed checks and evidence. Missing scope declarations or any cross-domain changes are rejected.
- QA Automation PASS: actual non-empty command records with command, working directory, exit code 0, passed test count greater than zero, failed count 0, inspectable output, and a read-only project inventory record stating whether product source/build assets exist.
- QA Testing PASS: applicable application artifact path, launch attempted, successful result, positive process ID, and non-empty real interactions with PASS results and evidence.
- NOT_APPLICABLE: permitted only with concrete discovery evidence proving that no applicable runnable target/check exists.
- Host/runtime PASS: actual operation and inspectable result, not a plan or generated workflow contract.

## E. Failure ownership and recovery

- **Product/domain defect:** responsible Domain Engineer diagnoses, fixes and self-tests.
- **QA finding:** QA role records and reports the defect; Intelligent Brain routes it to the responsible Engineer.
- **Workflow/orchestration defect:** Intelligent Brain diagnoses and coordinates correction; internal verifications the proposed change and verifies the outcome.
- **Governance/evidence defect:** Intelligent Brain identifies the failed gate and required evidence; Intelligent Brain coordinates the corrective action.
- **MCP/host/runtime defect:** Intelligent Brain coordinates recovery; connected IDE AI Agent performs the authorized host operation through MCP; Intelligent Brain verifies the result.

Persist task state and checkpoints so interrupted work can resume. Use bounded per-action timeouts, resource limits, duplicate-failure/no-progress detection, rollback for unsafe changes and a durable retry queue. Continue while a safe, authorized, actionable repair exists. If blocked by unavailable credentials, hardware, external service or denied host permission, preserve NOT READY/BLOCKED, record exact evidence and remaining checks, and stop rather than fabricating success or looping forever.

## F. Tools and security

Engineers use the shared `Intelligent Agent/Tool Manager/` location; no Engineer-local Tools folders. Discover/install a tool only when a real task requires it. Check existing tools first, use the narrowest authorized installation scope, record installation evidence and verify the tool before relying on it. Do not create a global mandatory tool baseline or alter unrelated machine software.

Never bypass host permissions, authentication, sandboxing or security controls. Never expose secrets or delete unrelated user files. Keep Intelligent Agent-owned source, configuration, tests, logs, task state and generated artifacts under `Intelligent Agent/`; keep the repository root clean.

## G. Readiness and completion gates

Development Ready requires fresh evidence for:
- live MCP handshake and actual tool invocation;
- current Intelligent Brain startup and a generated verification plan that remains READINESS_ONLY and creates/executes no development task;
- discovery and individual successful activation/response evidence for all 25 Engineers, one by one in canonical order;
- verification-state persistence and recovery checks using verification-only data;
- Tool Manager discovery, installation/invocation of only genuinely required missing tools, and cleanup audit with consumer/dependency safety checks;
- actual automated QA execution against the Intelligent Agent framework;
- actual existing application/build target execution and UI interaction when targets exist, otherwise evidence-backed NOT_APPLICABLE with project discovery evidence;
- clean project-root state, unchanged AGENTS.md, no product/application source edits, and no unresolved FAIL, BLOCKED, missing or stale mandatory evidence.

For a normal task, completion requires all 23 Domain Engineer reports, passing self-tests for implemented work, reasoned NOT_APPLICABLE reports for irrelevant domains, both independent QA gates, Intelligent Brain governance approval and acceptance criteria PASS.

The Task Final Report is an in-conversation Markdown table, not a generated file by default. Separate completed, pending, blocked and unverified items. Never claim readiness or successful execution without evidence.
