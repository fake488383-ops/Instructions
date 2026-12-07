# Continuous 14-Engineer Development and Quality Workflow

## Purpose
This workflow defines how the canonical 14 specialist roles collaborate throughout the host project's development. It is designed to keep work moving through implementation, verification, defect correction, retesting, integration, and evidence-based completion.

This is an operating contract for the coding-agent runtime and project coordinator. It is not proof that the local runtime already supports every capability. Runtime features become operational only after end-to-end verification in the actual configured environment.

## 1. Team activation and execution policy
- Keep exactly the canonical 14 specialist Engineer roles. The Governance Engine is a separate supervisory subsystem, not a 36th Engineer or a replacement for either QA role.
- For every task, Governance Engine evaluates the capability profiles of all 14 canonical Engineers against task scope, project evidence, dependencies and risk. Governance—not the user or Engineer Team—owns the selection decision and activates only relevant Engineers through real provider sessions. It validates each selected role against its complete charter before dispatch. Do not activate unrelated Engineers merely to obtain 14 sessions. A full 14-session audit is a separate mode, used only when explicitly requested or required by a verified readiness/audit trigger. Do not let irrelevant Engineers make unnecessary changes. Serial execution is the default; parallelize implementation only when assignments are independent, file ownership is isolated and host support is verified.
- Every activated Engineer must receive its complete ENGINEER.md and CAPABILITY_PROFILE.json, plus relevant shared governance and project context.
- Each activated Engineer owns a bounded work item, domain decisions, self-checks, and a traceable handoff. Each Engineer must complete its inspection, owned work, self-check, evidence and handoff. Do not proceed past unresolved work except for a documented dependency or blocker.
- Enforce strict specialist boundaries: one accountable owner per domain work item. Engineers perform only their own specialist work plus basic local checks of their changes; they hand off out-of-domain concerns instead of doing another Engineer's specialist analysis, implementation, profiling, optimization, audit, or sign-off.
- Governance Engine owns role ranking, selection approval, activation order and runtime dispatch. Architecture Engineer coordinates architecture-level integration and resolves structural ownership conflicts; Governance retains supervisory authority, while each domain Engineer remains accountable for its own deliverables.
- A full 14-role independent audit is a separate mode. It must dispatch 14 real, distinct runtime sessions; reading 14 profiles or writing 14 role-labelled summaries is not an audit pass.

## 2. Continuous implementation loop
Repeat this sequence for each task and meaningful implementation increment:
1. Build/update the task coverage matrix from the original request, acceptance criteria, dependencies, initialized project index and all 14 capability profiles.
2. Governance independently evaluates all 14 profiles, validates relevance and ownership, then activates only selected Engineers sequentially using real provider sessions. Load each selected Engineer's complete charter and profile, record its real session ID and assign a bounded work item. Do not dispatch non-selected roles. Use serial execution by default and parallel execution only under the safeguards in Section 1.
3. Let the active Engineer independently inspect its complete relevant domain, derive routine responsibilities, subtasks, edge cases and worthwhile improvements, compare solutions, and complete all justified in-scope domain work without waiting for repeated instructions. It owns implementation/deliverables, interface integration, documentation, basic checks, domain defect fixes and evidence. It must not expand into unrelated features or another Engineer's ownership.
4. Require a complete handoff: changed files/artifacts, actual checks/results, remaining risks, and explicit `MET`, `PARTIALLY MET`, `NOT MET`, `BLOCKED` or `NOT APPLICABLE` status. Only then proceed to the next relevant Engineer.
5. Route cross-domain findings to their owner and place that owner in the sequence; do not silently fix another domain's work.
6. For Qt/CMake GUI projects, Release Engineer owns the discovered build/launch matrix and must build and launch every supported relevant target. If the project defines four runnable targets, all four actual targets must be checked; do not assume Debug, Release, MinSizeRel and RelWithDebInfo are the four targets. Record each actual target path and startup result. The Engineer implementing a Qt/UI change must also launch the affected application/configuration and perform a basic visual/interaction self-check (UI appears, changed control is present, basic action works) before handoff. These checks are domain self-checks, not independent QA.
7. Every implementation/domain Engineer first completes its own basic domain checks and fixes its own failures. After all relevant implementation/review Engineers finish, QA Testing Engineer performs independent manual testing first, including exploratory, functional, integration, end-to-end, acceptance/regression scenarios, real GUI/user journeys and relevant executable configurations. Only after the applicable manual QA stage, QA Automation Engineer runs/updates automated unit/component, integration and regression suites and quality gates.
8. Route each reproducible defect to its accountable Engineer. Re-enter the serial Engineer queue for the fix and self-check; then require QA Testing Engineer manual retest and QA Automation Engineer automated/regression retest.
9. Integrate only verified changes. Governance Engine independently audits the coverage matrix, every Engineer's responsibility/evidence, QA results, build/runtime outcomes and unresolved risks before completion.

A feature is verified only after the required independent manual and automated QA checks pass and no unresolved critical defect remains. A Development Engineer's self-test never substitutes for either QA role. If a QA role is genuinely not applicable, record the reason and obtain the task's applicable acceptance decision rather than silently skipping it.

Continuous means throughout the task lifecycle and at meaningful checkpoints. It does not mean launching every test or all 14 agents after every keystroke.

## 3. QA ownership — no additional Engineer
### QA Automation Engineer
Owns the complete automated test engineering domain: independently derives automation coverage, test strategy, harnesses, fixtures, repeatable unit/component/integration/regression suites, CI quality gates, automation maintenance and machine-readable test evidence. Runs the automated QA stage after QA Testing Engineer's independent manual stage.

### QA Testing Engineer
Owns the complete independent manual QA domain: independently derives test plans and scenarios; performs functional/manual/exploratory, integration, end-to-end, acceptance and relevant regression testing; reproduces defects; routes them to domain owners; independently retests fixes; and records QA acceptance findings. Runs before QA Automation Engineer.

### Domain Engineers
Own and run relevant unit/component/domain checks before handoff. They do not approve their own work as independent QA.

### Release Engineer
Owns Qt/CMake toolchain and build-matrix discovery. For affected runnable Qt applications, discovers and builds/launches every supported relevant target in the actual project build/launch matrix (all four when the project defines four), records executable paths and startup/smoke-test evidence, and reports unavailable targets as BLOCKED/NOT VERIFIED. This does not replace the implementing Engineer's UI self-check or QA Testing Engineer's independent manual GUI testing.

Also checks release readiness, packaging, versioning, release artifacts and release gates when a task is intended for release.

QA Testing Engineer and QA Automation Engineer are existing roles in the canonical 14. Do not create another QA role or a separate Governance Engine.

## 4. Verification gates
Apply gates proportionately to task risk and scope, in this order:

- **G0 — Framework integrity:** exactly 14 canonical role folders; required role files present; every capability profile parses and validates; shared schemas and governance references are consistent.
- **G1 — Engineer handoff and self-check:** each activated Engineer has an accountable work item, inspected scope, changed-file list, relevant domain self-check evidence, and explicit status.
- **G2 — Qt/CMake build and runtime self-check:** for affected runnable Qt/CMake applications, Release Engineer discovers the actual build/launch matrix, builds and launches every supported relevant target (all four when the project defines four), and records each executable path and startup result. The Engineer implementing the Qt/UI change separately launches the affected app and checks that the UI, changed control and basic interaction work. These configuration variants may use the same target name in separate build directories; do not assume four distinct EXE names.
- **G3 — Independent manual QA (after every relevant domain Engineer's basic self-check):** QA Testing Engineer verifies acceptance criteria, positive/negative/boundary cases, error/recovery paths, integration, real GUI/user journeys and relevant executable configurations. Record exact environment and evidence.
- **G4 — Automated QA:** after G3 manual QA passes for the applicable scope, QA Automation Engineer runs the relevant unit/component/integration/UI/regression suites and repository/project quality gate. Record exact commands, environment, counts and artifacts.
- **G5 — Defect correction and retest:** route each defect to its accountable Engineer for correction and self-check, then repeat affected QA Testing manual checks and QA Automation regression checks. Keep the task open while required checks fail or remain unverified.
- **G6 — Integration/release:** resolve ownership conflicts, confirm required checks and QA sign-off, and involve Release Engineer for release-bound work.
- **G7 — Full-team health audit:** when explicitly requested, after material framework/runtime changes, or on the configured health-audit cadence, dispatch all 14 roles as separate real sessions and verify their role-specific outputs.

A gate may be NOT APPLICABLE only with a recorded reason. If an environment, provider, quota, credential, executable, or permission blocks a check, mark it BLOCKED or NOT VERIFIED; never convert it to PASS.

## 5. Continuous framework health checks
The repository includes `.github/workflows/quality-gate.yml`, which compiles all Intelligent System Python modules, runs the 14-Engineer quality gate, framework runtime tests, Governance controller tests and MCP Server contract tests on Windows. A workflow file being present does not prove that its latest run passed; inspect the actual Actions run before claiming CI PASS. A passing CI workflow confirms only the committed checks; it does not prove live provider connectivity, independent Engineer dispatch, continuous monitoring, or the host project's application runtime. The active Agent must still run relevant local and end-to-end checks in the actual project environment.

The host project's agent runtime must separately monitor:
- canonical role count and folder/file integrity;
- charter/profile load success for every selected role;
- detected OpenCode version, provider/model availability, and actual dispatch capability;
- real session IDs, dispatch/status/result collection, timeouts, and failures;
- per-role completion, verification, and integration states;
- QA Automation and QA Testing activity and evidence;
- unresolved defects, blocked checks, and regression results;
- concurrency/resource limits and provider quota exhaustion.

A full runtime health audit must use actual independent sessions. A mocked test, dry-run record, static profile scan, or parent-agent role assessment is not evidence of a real Engineer session.

## 6. Required task and audit records
For every task, preserve:
- parent task ID, request, scope, acceptance criteria, and execution mode;
- all 14 roles assessed and the selected/activated roles;
- accountable owner, work-item ID, dependencies, and file boundaries;
- runtime provider, model (when exposed), real session ID, dispatch and final state;
- charter/profile version or hash loaded for each session;
- a concise contribution summary for each Engineer who actually worked, using the exact canonical Engineer title and a short description of the work performed;
- inspected and changed files;
- commands, test names, environment, timestamps, counts, logs, artifacts, and evidence references;
- defects, responsible owners, fixes, independent retest results, and regression outcomes;
- discovered, loaded, assessed, dispatched, completed, verified, and integrated counts;
- final risks, blocked/unverified items, and next actions.

Do not expose secrets, API keys, access tokens, or private data in reports.

## 7. Project-Growth Development and Continuous Self-Improvement

The workflow must evolve with the actual project rather than remain fixed at its initial scope. At meaningful milestones and material changes to requirements, architecture, features, integrations, dependencies or risk, reassess domain ownership, Engineer capability needs, development priorities, acceptance criteria and verification coverage. Each of the 14 Engineers continuously improves its own domain knowledge, methods, tools and deliverable quality, and develops/maintains its owned project areas as the project grows. Improvements must be evidence-led, relevant to the Engineer's domain and coordinated across dependencies; they must not duplicate another specialist's ownership or create unnecessary work.

QA Testing Engineer updates independent test strategy, scenarios and regression coverage as user-facing behavior and risks change. QA Automation Engineer evolves automation, fixtures, suites and quality gates alongside those changes. Relevant manual and automated testing remains integrated into meaningful development increments, cross-domain integration and defect fixes. The Governance Engine verifies this ongoing development and testing from real work/session/test evidence; it also checks and improves its own health, monitoring coverage and verification effectiveness. Do not interpret continuous improvement as running every test or dispatching all 14 Engineers after every keystroke.

## 7. Status vocabulary
Use these states consistently:
- **PASS:** the required check actually ran and passed with evidence.
- **FAIL:** the check ran and found a failure.
- **PARTIAL:** some required work/checks passed, but completion criteria remain unmet.
- **BLOCKED:** execution could not proceed because of a concrete dependency, provider/quota, permission, environment, or runtime limitation.
- **NOT RUN:** the check was not attempted.
- **NOT VERIFIED:** there is insufficient evidence to confirm the claim.
- **NOT APPLICABLE:** the check genuinely does not apply, with a reason.

For each Engineer distinguish discovered, loaded, assessed, dispatched, running, completed, verified, and integrated. A selected Engineer is not automatically dispatched; a dispatched Engineer is not automatically completed or verified.

## 8. Resource, safety, and recovery rules
- Use dependency-aware ordering. Serial activation is the default; parallelize only independent work with isolated file ownership, clear interfaces and verified runtime support. Record the reason and integration checks.
- Every task requires Governance to evaluate all 14 capability profiles; it does not require 14 real sessions. Only relevant selected Engineers receive real dispatches. A full-team audit is the separate mode that activates all 14.
- Respect provider retry-after values; do not bypass quotas, rotate identities, invent credentials, or retry non-retryable quota/auth failures.
- Retry only bounded, genuinely retryable failures and preserve original failure evidence.
- Use isolated workspaces/branches or verified file-scope controls for parallel write tasks. Do not treat advisory locks as security boundaries.
- Keep audits read-only by default.
- Protect user data, secrets, unrelated files, OS boundaries, and external systems.
- The user has granted standing approval for actions necessary to complete an explicitly requested task within its scope; do not pause for repeated step-by-step approval. Do not expand into unrelated work, expose credentials, bypass host/security permissions, or incur paid commitments. External deployments, publications, or shared-service changes must be directly within the user's explicit task intent.
- QA Testing Engineer and QA Automation Engineer share a hard cap of 150 installed testing tools. Maintain one verified inventory, reuse working tools, and install only tools justified by the task. Before reaching the cap, remove only tools proven obsolete/unused/redundant after dependency and active-workflow checks; never remove shared/system tools or bypass permissions. If safe capacity cannot be freed, mark the tool need BLOCKED rather than exceeding the cap.
- If independent dispatch is unavailable, report BLOCKED and do not simulate Engineer execution.

## 8.1 Mandatory Progress, Recovery & Performance Control

- All 14 role profiles must be evaluated by Governance, and every selected Engineer session must be completed and verified. Every relevant implementation Engineer must finish its owned work, basic self-check, evidence and handoff. Non-selected roles do not need runtime sessions.
- Keep the task open until all required implementation, integration, defect fixes, manual QA, automation, retests and Governance verification pass.
- When work stalls or fails, Governance identifies the cause and owner, issues a specific supported corrective direction, monitors actual progress, coordinates dependencies and authorized bounded recovery, then requires owner verification and both applicable QA retests. Never leave a blocker as a passive note or report success without evidence.
- Engineers perform safe, reversible in-domain self-repair and evidence-led, task-relevant self-improvement. Assess impact/dependencies, protect recovery points, verify changes and avoid scope creep or unauthorized destructive actions.
- Optimize speed through valid cache/index reuse, incremental changed-area analysis, relevant-context loading, existing-tool reuse, duplicate-work prevention and measured bottleneck removal. Parallelize only independent work with isolated ownership; never trade away required role coverage, QA or safety.
- Apply the centralized configurable log-retention policy: daily cleanup; defaults of 30 days for routine logs, 90 days for error logs and 180 days for critical audit evidence; preserve active tasks, unresolved incidents and protected evidence.

## 9. Completion definition
A task is complete only when its acceptance criteria are met, relevant domain checks pass, required independent QA and regression checks pass, accepted work is integrated, and the final report includes evidence and remaining limitations.

The 14-Engineer framework is **14-ENGINEER VERIFIED** only when all 14 distinct runtime sessions complete and return independently verifiable, role-specific outputs in a full-team audit. Framework CI passing alone does not establish this status.
