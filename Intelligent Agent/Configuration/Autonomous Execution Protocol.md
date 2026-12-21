# Intelligent Agent — Autonomous Execution Protocol

## Purpose and responsibility split

This protocol defines the operational lifecycle for a connected MCP-compatible IDE AI Agent.

- **Intelligent Brain — Single Central Brain:** owns task intake and task-brief analysis, all-25 Engineer activation, assessment/report collection, coordination, execution routing, monitoring, governance, evidence verification, auditing, QA gates, recovery and completion reporting. It owns and drives repairs to Intelligent Agent's own connection, activation, dispatcher, evidence, state and readiness infrastructure. It does not take over product-domain implementation or directly execute host operations.
- **Connected IDE AI Agent — Execution Actor:** performs authorized workspace operations, code edits, terminal commands, builds, tests and application/GUI interactions through available MCP capabilities.
- **MCP Server — Connection Gateway:** exposes the authorized connection and host capabilities. It does not plan tasks, select Engineers or orchestrate work.

Intelligent Brain is the single central brain. Monitoring, governance, evidence verification, audit and quality gates are Brain-owned responsibilities; no separate Monitor or Evaluation Engine exists. MCP Server remains a connection gateway only.

### Mandatory Brain dispatcher loop

A readiness plan or `VERIFICATION_INCOMPLETE` status is a work queue, not a terminal result. The connected IDE AI Agent MUST:

- Run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --readiness-plan` and persist the actual structured plan using `record_runtime_check`.
- Repeatedly run `python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --readiness-next`, execute exactly the returned next action through the named MCP capability or authorized host operation, and persist its actual result.
- Re-evaluate with `--readiness-status` at checkpoints. Continue until the dispatcher reports `COMPLETE` and the fresh readiness gate reports READY, or an evidenced external hard blocker prevents further authorized work.
- Treat `RECOVERY_REQUIRED` as an instruction to classify the demonstrated root cause first. Use exactly one primary ownership keyword: `PROJECT_DEFECT` → exact owning Domain Engineer diagnoses, repairs and self-tests the product/application deliverable; `INTELLIGENT_AGENT_DEFECT` → Intelligent Brain owns diagnosis, repair decisions, dispatch, verification and closure for framework defects (including Brain, Engineer activation, dispatcher/state, internal tests/configuration, MCP Server/gateway integration and evidence/readiness infrastructure). The connected IDE AI Agent executes authorized host changes; if Brain itself is unavailable, it may perform restricted bootstrap recovery and then return control to Brain. MCP remains passive. QA independently retests as applicable. Follow `Failure Ownership and Autonomous Recovery Policy.md`. Never convert a failure to PASS without successful retest evidence.

Do not stop after reading documentation, generating the plan, printing a directive, discovering tools or running a status-only command. The dispatcher owns sequencing; the connected IDE AI Agent executes host work; MCP only exposes capabilities and stores raw evidence. READINESS_ONLY never authorizes product/application source changes, and `AGENTS.md` remains protected.



### MCP bootstrap and autonomous recovery preflight

When the required MCP tools are not exposed, the connected IDE AI Agent must first run:

```powershell
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --recovery-preflight
```

The Brain-owned Recovery Controller inspects supported workspace/user MCP config locations, parses the configured Intelligent Agent server entry, resolves the command and script path, detects disabled entries and case-only filename mismatches, and writes a resumable checkpoint inside `Intelligent Agent/Intelligent Brain/runtime/recovery/`. It supports both `mcpServers`/command-plus-args and OpenCode `mcp`/command-array entry shapes.

After the IDE client has actually loaded the server, pass its observed tool-name inventory to:

```powershell
python "Intelligent Agent/Intelligent Brain/Runtime/Brain.py" --recovery-session-tools start_task record_runtime_check claim_task_file release_task_file record_host_operation get_workflow_status
```

Use only names genuinely reported by the active client. Missing capabilities keep the gate blocked and trigger a revised recovery action. A locally valid configuration never counts as a successful handshake. Only actual client-side tool exposure and successful invocation prove connection.

**Execution boundary:** an MCP stdio server is launched and handshaken by the IDE MCP client. If that client/session is absent, Brain cannot call its own unavailable MCP tools or force the client to reload itself. Brain remains the recovery owner; the connected IDE actor performs authorized config/host repairs and client reload. If no such actor/session exists, preserve the checkpoint and report the exact external handoff needed. Never fake a connection or PASS.

## A. One-time startup and readiness

When the user says `Follow AGENTS.md` (or the client's equivalent), enter `READINESS_ONLY` mode. This is a one-time framework-and-environment verification, not a product development task.

### Mandatory 25-Engineer readiness inspection contract

Intelligent Brain broadcasts activation to all 25 Engineers **simultaneously** in canonical roster order. The connected IDE AI Agent dispatches all role requests concurrently. No Engineer waits for another Engineer's activation or inspection to finish.

Each Engineer independently loads its own instructions and performs a read-only inspection limited to its own domain. Each submits one separate report containing:
- `activation_status`: `ACTIVATED` or `ACTIVATION_FAILED`;
- `inspection`: assigned domain, inspected paths, existing assets and missing items;
- `findings`: evidence-backed statements describing existing state, missing components, risks and blockers.

The report also contains the Engineer identity, unique execution ID, evidence, profile/activation/inspection/findings/no-project-change checks, and confirmation that no product files were changed. Intelligent Brain collects and validates all 25 individual reports (25/25) before continuing.

Readiness inspection does not use `READY`, `NOT_READY`, `APPLICABLE` or `NOT_APPLICABLE` as statuses. An empty domain, missing source code, missing tests or missing runnable application is an inspection finding, not an activation failure. These simplified readiness reports are separate from task-specific APPLICABLE/NOT_APPLICABLE assessments in a later DEVELOPMENT task.

QA Automation Engineer inventories product test assets and still runs the existing Intelligent Agent framework tests. QA Testing Engineer inventories all existing EXE files and other runnable targets, launches each existing artifact and records actual results. Neither QA role creates product tests, builds or product artifacts during READINESS_ONLY.

No Engineer receives a product implementation task during READINESS_ONLY. No product/application source, tests, build outputs or deliverable files may be created, edited, deleted or generated. Only approved Intelligent Agent-owned runtime/state and evidence/report records may be written inside `Intelligent Agent/`. These inspection reports establish current state only; real implementation and task-specific assessments belong to a separately authorized DEVELOPMENT task.

1. **Project environment and protected entry point:** read the protected root `AGENTS.md`, this protocol and `Intelligent Agent/README.md`. Never edit, move, rename or delete `AGENTS.md`. Confirm the connected workspace identity, exact project root, path resolution, workspace access, runtime locations and actual host permission boundaries.
2. **MCP connection:** discover the configured MCP server and verify that it starts, completes a live handshake, exposes the expected tools, and successfully performs real tool discovery and invocation. A saved config or green status alone is not sufficient evidence.
3. **Intelligent Brain:** verify discovery/startup, task intake, readiness-mode control, orchestration boundaries, progress/state handling and reporting. Do not create a development task.
4. **Intelligent Brain:** start/check `Intelligent Agent/Intelligent Brain/Runtime/Brain.py`; verify imports, configuration, persistent task-state paths, governance rules and evidence validation. Invoke the real readiness entry point and capture the structured READINESS_ONLY verification plan with checks, owners, dependencies, evidence requirements and repair/retest order. A callable function, import PASS or proposed contract is not proof of generated plan output. Intelligent Brain generates the verification plan, validates its evidence and owns dispatch and execution.
5. **All 25 Engineers — parallel activation and individual inspection reports:** broadcast activation to all 25 Engineers simultaneously. Each Engineer submits its own separate report with `activation_status` (`ACTIVATED` or `ACTIVATION_FAILED`), its read-only domain inspection (inspected paths, existing assets and missing items), findings and evidence. Intelligent Brain validates 25/25 reports. Do not use READY/NOT_READY or APPLICABLE/NOT_APPLICABLE as Engineer readiness statuses. Empty domains and missing product assets are findings, not activation failures. No product implementation is assigned during this initial inventory, and file presence alone is not activation proof.
6. **Tool Management:** discover existing tools; identify only genuinely required missing tools from Intelligent Brain, Engineer and QA runtime needs; install only those within authorized managed scope; verify versions and real invocation; then perform the cleanup audit and consumer/dependency safety checks. Do not install an arbitrary baseline or automatically delete candidates.
7. **File ownership and project cleanliness:** verify task-scoped single-writer file claims and release behavior, workspace containment, approved locations for tests/logs/state/artifacts, clean project-root state and unchanged `AGENTS.md`. No product/application source edits are permitted during READINESS_ONLY.
8. **QA Automation:** run the Intelligent Agent framework's actual automated tests and record exact commands, working directories, exit codes, pass/fail/error counts and inspectable output. For each failure/error, diagnose implementation-vs-test-fixture/import/assertion mismatch with evidence. QA does not silently rewrite tests or own product repairs; Intelligent Brain routes the diagnosed issue to the owning Engineer, who repairs within domain and self-tests. Rerun targeted tests and the relevant regression suite; stale-test claims without a passing retest remain FAIL.
9. **QA Testing:** read-only inspect the project, inventory every existing prebuilt EXE/application artifact and record build definitions without executing them. Launch every existing EXE/artifact and capture exact path, process result and real GUI interactions. If launch fails, report the blocker; do not claim GUI success.
10. **Build and application:** do not compile, run build commands or generate project artifacts during READINESS_ONLY. Launch only existing prebuilt application artifacts in a safe isolated context. If no prebuilt runnable artifact exists, record evidence-backed `NOT_APPLICABLE`; never invent an executable or claim a launch.

**Failure handling and internal verification:** Apply `Failure Ownership and Autonomous Recovery Policy.md` as the mandatory owner-classification contract. Product/application defects are repaired by the exact owning Domain Engineer; QA does not implement fixes. Intelligent Agent operational/framework defects—including MCP connectivity, Engineer discovery/activation, Brain dispatcher/state, evidence schemas, internal tests/configuration and readiness gates—are owned and driven by Intelligent Brain. Brain diagnoses from actual logs/output, chooses the narrowest internal correction and dispatches authorized host operations to the connected IDE AI Agent through MCP. It must not offload an internal activation/connection defect to an unrelated Domain Engineer. MCP remains passive. A stale-test mismatch is only a diagnosis until corrected tests pass. Demonstrate self-healing using a controlled fault in a disposable Intelligent Brain test/runtime fixture and persist the complete loop: failure detection → root-cause classification → correct owner → repair → owner self-test → QA retest → Intelligent Brain re-audit → fixture cleanup. Do not impose a fixed retry count on recoverable failures. Keep the task in an active recovery loop until every mandatory check passes. Use backoff, per-operation timeouts, resource limits, checkpoints and no-progress detection to prevent a hot loop; after a failed attempt, change the diagnosis or repair strategy rather than repeating the same action blindly. Stop only when a genuine blocker requires unavailable user/administrator authority, credentials, hardware, host capability or an external service, or when further action would be unsafe.

For an existing product/application build or EXE failure during READINESS_ONLY, classify the root cause first. If it is a product/application defect, the relevant Domain Engineer may perform DIAGNOSTIC_ONLY analysis and report the exact cause; route host launch actions to the connected IDE AI Agent through MCP. Do not modify product/application source during this mode. If the failure is in Intelligent Agent's own build/test/launch harness or runtime, Intelligent Brain owns the framework repair. Repairs may cover Intelligent Brain/MCP/QA infrastructure, launch harnesses, packaging/test configuration and authorized environment setup; if the product itself requires code changes, record the precise blocker and wait for a separately authorized development task. GUI testing is a dependent check: it starts only after the correct EXE is proven stably running; otherwise report GUI as BLOCKED_BY_LAUNCH, not as an independently failed test or a completed interaction. Intelligent Brain verifies all captured evidence internally. Any mandatory check that is FAIL, BLOCKED, missing, stale or unverifiable keeps the result NOT READY. A check is `NOT_APPLICABLE` only with concrete discovery evidence. Keep product development paused throughout.

If the project is empty, report applicable build/application checks as evidence-backed `NOT_APPLICABLE` and present three choices: provide existing project files, separately authorize a new development task, or leave the project empty. Never choose automatically.

## B. Normal task workflow

1. **Receive and analyze:** Intelligent Brain records the user's goal, constraints, expected outcome and acceptance criteria. It may clarify essential ambiguity, but does not decide domain applicability or create specialist technical plans.
2. **Inspect and broadcast:** inspect relevant project context once, then activate all 25 Engineers together with the same task brief. Do not preselect domains or prescribe technical solutions.
3. **Independent assessment and planning:** all 25 Engineers independently decide APPLICABLE/NOT_APPLICABLE. Each APPLICABLE Domain Engineer creates its own domain-specific technical plan. Each plan must identify deliverables, implementation steps, a `planned_files` list (empty only when no project files will change), tests/expected results, and an explicit `execution_dependencies` list. An empty list means the Engineer has assessed its deliverable as independent. NOT_APPLICABLE Engineers provide rationale and do not create implementation plans. QA Engineers assess QA scope but do not implement product code.
4. **Plan coordination and dependency graph:** after plans arrive, Intelligent Agent coordinates them without rewriting or replacing them. It checks Engineer-declared dependencies and independently inferred cross-plan dependencies. Intelligent Agent may add a coordination-only dependency edge when evidence shows a prerequisite that an Engineer did not list; this does not rewrite the Engineer's technical plan. Every inferred edge must include a reason and inspectable evidence. It checks:
   - required architecture decisions and approved interfaces;
   - prerequisite deliverables and their owning Engineers;
   - shared files, APIs, schemas, contracts and other conflicting resources;
   - cross-domain ordering, circular dependencies and missing prerequisites;
   - which deliverables can safely run independently.
   Intelligent Agent records the combined dependency graph and issues a separate execution clearance for each deliverable. A pending unrelated assessment does not block a deliverable whose relevant plan/dependency set is sufficiently known and whose prerequisites are satisfied. If architecture is required, Architecture Engineer's relevant architecture deliverable must be completed and approved before dependent implementation begins. Architecture is not an automatic blocker for unrelated work.
5. **Dependency-based execution:** an Engineer starts only after its own plan is valid and Intelligent Agent confirms all declared prerequisites are satisfied. Independent deliverables may execute in parallel. Dependent deliverables wait for their named prerequisite to reach the required completed/approved state. Same-file or conflicting-resource writes are serialized under single-writer ownership. A newly discovered dependency pauses only the affected deliverable; unrelated cleared work continues.
6. **Engineer ownership and self-test:** each APPLICABLE Engineer implements only its own domain deliverables, claims files before writing, performs basic domain-specific tests, fixes its own defects and submits evidence. The Engineer remains owner of its technical decisions; Intelligent Agent owns coordination and sequencing, not technical plan authorship.
7. **Assessment completeness and implementation gate:** all 25 valid independent assessments must be collected and validated before any implementation begins (25/25 global start gate). After this gate, dependency-based READY_TO_START clearance is still required separately for each applicable deliverable.
8. **Independent final QA:** after all applicable domain deliverables and Engineer self-tests are complete, QA Automation Engineer performs independent automated QA and QA Testing Engineer performs independent manual/application QA. Neither implements product fixes.
9. **Repair and retest:** Intelligent Agent routes each evidenced defect to the responsible Domain Engineer. That Engineer repairs and self-tests; relevant QA roles retest. Re-evaluate only dependencies affected by the repair and continue the recovery-and-retest loop until the affected checks pass or a genuine hard blocker is proven.
10. **Audit and delivery:** Intelligent Brain validates all 25 assessments, execution clearances, dependency completion, Engineer reports, scope, tests, acceptance criteria and both QA outcomes. Deliver only with fresh evidence and render the Task Final Report.

### Dependency declaration and clearance contract

Every APPLICABLE Engineer must explicitly declare `planned_files` and `execution_dependencies` in its assessment/technical plan. Each dependency identifies the prerequisite Engineer (or external/project prerequisite), exact deliverable/resource, and required state (for example `COMPLETED` or `APPROVED`). Do not silently assume a dependency is absent. Missing, ambiguous or circular dependencies keep the affected deliverable in `WAITING_FOR_COORDINATION` or `BLOCKED`; they do not authorize implementation.

Intelligent Agent coordinates the dependency graph and publishes per-deliverable states: `WAITING_FOR_PLAN`, `WAITING_FOR_DEPENDENCIES`, `READY_TO_START`, `IN_PROGRESS`, `COMPLETED`, or `BLOCKED`. Only `READY_TO_START` authorizes implementation/file claims for that deliverable. A completion/approval state must be supported by the owning Engineer's evidence, not a verbal assumption.

## C. Engineer team and activation evidence

The team contains exactly 25 roles in this canonical order:

Architecture → UI-UX → AI-ML → Backend → Blockchain → Cross-Platform → Database → DevOps → Digital Twin → Frontend → Geospatial → Governance → Knowledge → Networking → Observability → Performance → Privacy → Quantum Computing → Release → Reliability → Robotics → Security → Sustaining → QA Automation → QA Testing.

For every normal DO Task, Intelligent Brain broadcasts the same brief and activation to all 25 Engineers simultaneously in canonical roster order. **Every activation must first produce an individual activation acknowledgement to Intelligent Brain** using the activation response contract in `Engineer Team/REPORTING.md`. Each Engineer reports only `ACTIVATED` or `ACTIVATION_FAILED` for activation, then submits its separate task-specific assessment. Intelligent Brain records one response per Engineer and does not treat silence, folder presence, or a generic "activated" message as proof of a completed domain assessment. Only after the activation handshake does each Engineer independently decide APPLICABLE/NOT_APPLICABLE. An APPLICABLE Domain Engineer includes its own non-empty domain-specific technical plan and explicit execution_dependencies; it starts only after Intelligent Agent issues dependency-based execution clearance. A NOT_APPLICABLE Engineer submits its rationale and does no implementation. The Brain validates and coordinates decisions but must not author, merge or dictate Engineers' technical plans. All 25 assessments must be collected and validated before implementation begins. After this global 25/25 gate, each APPLICABLE Domain Engineer still needs its own dependency-based READY_TO_START clearance before implementation. The Brain also rechecks all assessments before final QA/completion. QA Automation and QA Testing assess QA scope first, then perform independent final QA after all applicable domain implementation reports/self-tests are complete.

Each Engineer independently decides its own domain contribution but owns only its assigned domain. Full autonomy does not grant unrestricted OS, external-account, credential or production access. Architecture Engineer owns architecture; Performance Engineer owns performance engineering; every specialist discipline belongs to its named Engineer. Out-of-domain findings are reported, never self-implemented.

## STRICT DOMAIN OWNERSHIP — MANDATORY EXECUTION RULE

Every Engineer must declare its assigned domain, in-scope deliverable and out-of-scope responsibilities before acting. It may analyze, plan, decide, implement, test, debug and improve only work that belongs to its own role-specific domain. Specialist-wide responsibilities have one designated owner: Architecture Engineer owns architecture; Performance Engineer owns performance engineering; Security Engineer owns security; Privacy Engineer owns privacy; Reliability Engineer owns reliability; and the same exclusive-ownership rule applies to every other specialist role.

An Engineer may perform routine local implementation choices and self-tests required by its own deliverable, but may not take over another Engineer's specialist analysis, design, implementation, optimization, approval or repair. If it detects an out-of-domain issue, it records evidence and routes it to Intelligent Brain, which activates the responsible Engineer. Architecture changes must be proposed to and owned by Architecture Engineer. Performance profiling, benchmarking, bottleneck diagnosis and performance optimization must be owned by Performance Engineer. No task wording, technical ability, shared file or dependency grants an exception. QA Engineers verify independently and do not implement product fixes. Intelligent Brain enforces this boundary as a governance gate; out-of-domain changes are rejected and must be reverted or reassigned.

Full autonomy applies only inside the Engineer's assigned domain; it is not cross-domain authority.

## D. Evidence contracts

- All 25 roles must provide structured independent assessments before final QA/completion. Each assessment must contain `decision` (APPLICABLE/NOT_APPLICABLE), `findings`, `risks`, `missing_requirements`, and `improvement_proposals`; APPLICABLE Domain Engineers also provide a non-empty `technical_plan`, a `planned_files` list and an `execution_dependencies` list. No Domain Engineer may claim a project file or begin implementation until Intelligent Brain has collected and validated all 25 independent assessments (25/25 global start gate). After 25/25, each APPLICABLE Domain Engineer may claim files, implement and self-test only when its own valid plan has explicit dependencies and Intelligent Agent has issued READY_TO_START clearance. QA roles submit their activation/applicability assessments before the gate and perform independent final-QA only after applicable implementation and self-tests are complete.
- Before writing a project file, a Domain Engineer must claim it using MCP `claim_task_file`; release the claim using `release_task_file` after the write/test cycle. A file may have only one active Engineer writer. A failed claim means do not edit that file. Claims are task-scoped and recorded as evidence.


- Engineer PASS report: matching `task_id`, exact selected Engineer identity, explicit `domain_scope` (`assigned_domain`, non-empty `in_scope_deliverables`, `out_of_scope_domains`, empty `cross_domain_changes`, and `scope_violation: false`), completed-work summary, non-empty inspectable evidence, and self-test outcome PASS with executed checks and evidence. Missing scope declarations or any cross-domain changes are rejected.
- QA Automation PASS: actual non-empty command records with command, working directory, exit code 0, passed test count greater than zero, failed count 0, explicit error count 0, inspectable output, and a read-only project inventory record stating whether product source/build assets exist. Persist the combined suite outcome through MCP `record_runtime_check`; any non-zero exit, failed test or error must be recorded as FAIL, never PASS.
- QA Testing PASS: applicable application artifact path, launch attempted, successful result, positive process ID, and non-empty real interactions with PASS results and evidence.
- NOT_APPLICABLE: permitted only with concrete discovery evidence proving that no applicable runnable target/check exists.
- Host/runtime PASS: actual operation and inspectable result, not a plan or generated workflow contract.

## E. Failure ownership and recovery

- **PROJECT_DEFECT:** the defect is in the user's product/application. The exact responsible Domain Engineer diagnoses, implements the correction and self-tests within its domain.
- **INTELLIGENT_AGENT_DEFECT:** the defect is in the Intelligent Agent framework or its operation, including Brain runtime, Engineer profiles/activation, dispatcher/state, internal tests/configuration, evidence/readiness mechanisms, MCP Server/gateway integration or Tool Manager coordination. Intelligent Brain owns diagnosis, repair decisions, dispatch, verification and closure.
- **QA finding:** QA records and reports evidence; Intelligent Brain classifies the root cause and routes it to the correct owner. QA does not implement product fixes.
- **Execution boundary:** the connected IDE AI Agent executes authorized host/file/command operations. If Brain itself cannot start, the connected IDE AI Agent may perform restricted bootstrap recovery only, then return control to Brain. This does not transfer ownership from Brain.
- **MCP boundary:** MCP Server remains a passive gateway/evidence interface. Even when its own framework code is defective, Intelligent Brain owns the recovery decision and the connected IDE AI Agent performs authorized changes; MCP does not orchestrate.

Persist task state and checkpoints so interrupted work can resume. For every recoverable failure, Intelligent Brain/Intelligent Agent must own a persistent autonomous recovery loop: detect → collect exact evidence → diagnose root cause → assign the correct Engineer or authorized host-operation actor → prepare a minimal reversible repair → execute → owner self-test → targeted retest → relevant regression tests → independent QA where applicable → persist attempt evidence → fresh Brain audit → immediately request and execute the next Brain action. The connected IDE AI Agent is the execution worker and MUST continue this controller cycle without returning control to the user after an ordinary FAIL, ERROR, recoverable BLOCKED result, or unsuccessful repair attempt. Repeat without a fixed retry-count limit until every mandatory check is evidence-backed PASS. A failed attempt must trigger a materially improved diagnosis or repair strategy; do not repeat an unchanged failing action. Use per-operation timeouts, exponential backoff, resource limits, duplicate-failure/no-progress detection, durable checkpoints and safe rollback to prevent runaway loops and preserve recoverability. If Intelligent Brain itself fails to start, the connected IDE AI Agent enters restricted bootstrap recovery using already available authorized host capabilities, restores/checks the Brain runtime, then returns control to the Brain for full verification. If MCP is unavailable, use only an already available authorized alternate host channel to restore it; never pretend an MCP operation succeeded. Pause only when required authority, credentials, permission, host capability, hardware or external service is genuinely unavailable, or further action is unsafe. Preserve NOT READY/BLOCKED with exact evidence, intervention required and resumable checkpoint. Never fabricate PASS or silently abandon the task. Self-evolution of Brain-owned code, policies, schemas and tests follows the same checkpoint → minimal change → focused tests → full relevant regression → independent QA → retain-or-rollback gate; only evidence-verified lessons may be stored and reused.

## F. Tools and security

Engineers use the shared `Intelligent Agent/Tool Manager/` location; no Engineer-local Tools folders. Discover/install a tool only when a real task requires it. Check existing tools first, use the narrowest authorized installation scope, record installation evidence and verify the tool before relying on it. Do not create a global mandatory tool baseline or alter unrelated machine software.

Never bypass host permissions, authentication, sandboxing or security controls. Never expose secrets or delete unrelated user files. Keep Intelligent Agent-owned source, configuration, tests, logs, task state and generated artifacts under `Intelligent Agent/`; keep the repository root clean.

## G. Readiness and completion gates

Development Ready requires fresh evidence for:
- live MCP handshake and actual tool invocation;
- current Intelligent Brain startup and a generated verification plan that remains READINESS_ONLY and creates/executes no development task;
- discovery and successful parallel activation plus individual inspection-report evidence for all 25 Engineers (25/25);
- verification-state persistence and recovery checks using verification-only data;
- Tool Manager discovery, installation/invocation of only genuinely required missing tools, and cleanup audit with consumer/dependency safety checks;
- actual automated QA execution against the Intelligent Agent framework;
- actual existing application/build target execution and UI interaction when targets exist, otherwise evidence-backed NOT_APPLICABLE with project discovery evidence;
- clean project-root state, unchanged AGENTS.md, no product/application source edits, and no unresolved FAIL, BLOCKED, missing or stale mandatory evidence.

For a normal task, completion requires all 23 Domain Engineer reports, passing self-tests for implemented work, reasoned NOT_APPLICABLE reports for irrelevant domains, both independent QA gates, Intelligent Brain governance approval and acceptance criteria PASS.

The Task Final Report is an in-conversation Markdown table, not a generated file by default. Separate completed, pending, blocked and unverified items. Never claim readiness or successful execution without evidence.
