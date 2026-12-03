# Continuous 35-Engineer Development and Quality Workflow

## Purpose
This workflow defines how the canonical 35 specialist roles collaborate throughout Agentic AI / OMNIXX development. It is designed to keep work moving through implementation, verification, defect correction, retesting, integration, and evidence-based completion.

This is an operating contract for the coding-agent runtime and project coordinator. It is not proof that the local runtime already supports every capability. Runtime features become operational only after end-to-end verification in the actual configured environment.

## 1. Team activation and sequential specialist execution policy
- Keep exactly the canonical 35 specialist Engineer roles. The Governance Engine is a separate supervisory subsystem, not a 36th Engineer or a replacement for either QA role.
- For every task, assess all 35 canonical roles using the initialized role index and project context. Process roles in a deterministic, dependency-aware sequence, one relevant Engineer at a time. Each role must independently decide whether it has a concrete responsibility; record `NOT APPLICABLE` with a reason when it does not. Activate every relevant role and never silently omit one. Do not dispatch an AI session for a genuinely irrelevant role during an ordinary task; a formal full-team audit still requires 35 genuine separate sessions.
- Every activated Engineer must receive its complete ENGINEER.md and CAPABILITY_PROFILE.json, plus relevant shared governance and project context.
- Each activated Engineer owns a bounded work item, domain decisions, self-checks, and a traceable handoff. Complete that Engineer's inspection, implementation/review, domain self-check, evidence and handoff before activating the next relevant Engineer. Do not move on with unresolved work except for a documented dependency or blocker.
- Enforce strict specialist boundaries: one accountable owner per domain work item. Engineers perform only their own specialist work plus basic local checks of their changes; they hand off out-of-domain concerns instead of doing another Engineer's specialist analysis, implementation, profiling, optimization, audit, or sign-off.
- The Technical Lead Engineer coordinates the overall task, resolves ownership/dependency conflicts, and remains accountable for integration.
- A full 35-role independent audit is a separate mode. It must dispatch 35 real, distinct runtime sessions; reading 35 profiles or writing 35 role-labelled summaries is not an audit pass.

## 2. Continuous implementation loop
Repeat this sequence for each task and meaningful implementation increment:
1. Build/update the task coverage matrix from the original request, acceptance criteria, dependencies, initialized project index and all 35 role profiles.
2. Assess all 35 domains in canonical order. For each relevant Engineer, activate only that Engineer; provide its full role instructions and bounded assignment.
3. Let the active Engineer inspect its owned scope, compare reasonable solutions, implement the requested work and necessary in-domain improvements, and perform its own domain checks. It must not expand into unrelated features or another Engineer's ownership.
4. Require a complete handoff: changed files/artifacts, actual checks/results, remaining risks, and explicit `MET`, `PARTIALLY MET`, `NOT MET`, `BLOCKED` or `NOT APPLICABLE` status. Only then proceed to the next relevant Engineer.
5. Route cross-domain findings to their owner and place that owner in the sequence; do not silently fix another domain's work.
6. After all implementation/review Engineers finish, QA Testing Engineer performs independent manual testing first, including real GUI/user journeys and relevant executable configurations. QA Automation Engineer then runs/updates relevant automated, integration and regression suites.
7. Route each reproducible defect to its accountable Engineer. Re-enter the serial Engineer queue for the fix and self-check; then require QA Testing Engineer manual retest and QA Automation Engineer automated/regression retest.
8. Integrate only verified changes. Governance Engine independently audits the coverage matrix, every Engineer's responsibility/evidence, QA results, build/runtime outcomes and unresolved risks before completion.

A feature is verified only after the required independent manual and automated QA checks pass and no unresolved critical defect remains. A Development Engineer's self-test never substitutes for either QA role. If a QA role is genuinely not applicable, record the reason and obtain the task's applicable acceptance decision rather than silently skipping it.

Continuous means throughout the task lifecycle and at meaningful checkpoints. It does not mean launching every test or all 35 agents after every keystroke.

## 3. QA ownership — no additional Engineer
### QA Automation Engineer
Owns automated test strategy, test harnesses, repeatable suites, fixtures, CI quality gates, automation maintenance, and machine-readable test evidence.

### QA Testing Engineer
Owns independent test planning, functional/manual/exploratory testing, integration and regression testing, end-to-end journeys, defect reproduction, independent retesting, and QA acceptance findings.

### Domain Engineers
Own and run relevant unit/component/domain checks before handoff. They do not approve their own work as independent QA.

### Release Engineer
Checks release readiness, packaging, versioning, release artifacts, and release gates when a task is intended for release.

QA Testing Engineer and QA Automation Engineer are existing roles in the canonical 35. Do not create another QA role or a separate Governance Engine.

## 4. Verification gates
Apply gates proportionately to task risk and scope:

- **G0 — Framework integrity:** exactly 35 canonical role folders; required role files present; every capability profile parses and validates; shared schemas and governance references are consistent.
- **G1 — Engineer handoff:** each activated Engineer has an accountable work item, inspected scope, changed-file list, self-check evidence, and explicit status.
- **G2 — Automated quality:** QA Automation runs the relevant unit/component/integration suites and the repository/project quality gate. Record exact command, environment, counts, and artifacts.
- **G3 — Independent QA:** QA Testing verifies acceptance criteria, positive/negative/boundary cases, error/recovery paths, integration, and user journeys relevant to the change.
- **G4 — Regression and runtime:** rerun impacted regression suites; discover the actual Qt/CMake build matrix and target paths. For affected runnable Windows application changes, build and launch every supported/relevant configuration among Debug, Release, MinSizeRel and RelWithDebInfo, then exercise the changed GUI journey. These are configuration variants and may produce the same named target in separate build directories; do not assume four distinct EXE names. Record unavailable variants as BLOCKED/NOT VERIFIED.
- **G5 — Integration/release:** resolve ownership conflicts, confirm required checks and QA sign-off, and involve Release Engineer for release-bound work.
- **G6 — Full-team health audit:** when explicitly requested, after material framework/runtime changes, or on the configured health-audit cadence, dispatch all 35 roles as separate real sessions and verify their role-specific outputs.

A gate may be NOT APPLICABLE only with a recorded reason. If an environment, provider, quota, credential, executable, or permission blocks a check, mark it BLOCKED or NOT VERIFIED; never convert it to PASS.

## 5. Continuous framework health checks
The current repository tree does not contain a committed `.github/workflows/` workflow, so an active GitHub Actions quality gate must not be assumed. The Governance Engine bootstrap can run the registry and local contract tests when the active coding agent executes it. These checks validate package integrity; they do not prove that local provider agents can dispatch.

The Agentic AI project runtime must separately monitor:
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
- all 35 roles assessed and the selected/activated roles;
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

The workflow must evolve with the actual project rather than remain fixed at its initial scope. At meaningful milestones and material changes to requirements, architecture, features, integrations, dependencies or risk, reassess domain ownership, Engineer capability needs, development priorities, acceptance criteria and verification coverage. Each of the 35 Engineers continuously improves its own domain knowledge, methods, tools and deliverable quality, and develops/maintains its owned project areas as the project grows. Improvements must be evidence-led, relevant to the Engineer's domain and coordinated across dependencies; they must not duplicate another specialist's ownership or create unnecessary work.

QA Testing Engineer updates independent test strategy, scenarios and regression coverage as user-facing behavior and risks change. QA Automation Engineer evolves automation, fixtures, suites and quality gates alongside those changes. Relevant manual and automated testing remains integrated into meaningful development increments, cross-domain integration and defect fixes. The Governance Engine verifies this ongoing development and testing from real work/session/test evidence; it also checks and improves its own health, monitoring coverage and verification effectiveness. Do not interpret continuous improvement as running every test or dispatching all 35 Engineers after every keystroke.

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
- Use dependency-aware ordering and serial Engineer activation by default: one relevant Engineer completes its assigned work, self-check and handoff before the next relevant Engineer starts. Parallelize only when a proven dependency/throughput need justifies it and file ownership is isolated; record the reason.
- Assess all 35 roles, but do not launch sessions for genuinely irrelevant roles during ordinary tasks. A formal full-team audit remains a separate 35-session mode.
- Respect provider retry-after values; do not bypass quotas, rotate identities, invent credentials, or retry non-retryable quota/auth failures.
- Retry only bounded, genuinely retryable failures and preserve original failure evidence.
- Use isolated workspaces/branches or verified file-scope controls for parallel write tasks. Do not treat advisory locks as security boundaries.
- Keep audits read-only by default.
- Protect user data, secrets, unrelated files, OS boundaries, and external systems.
- Do not deploy, publish, perform irreversible changes, or alter external services without the required authorization.
- QA Testing Engineer and QA Automation Engineer share a hard cap of 150 installed testing tools. Maintain one verified inventory, reuse working tools, and install only tools justified by the task. Before reaching the cap, remove only tools proven obsolete/unused/redundant after dependency and active-workflow checks; never remove shared/system tools or bypass permissions. If safe capacity cannot be freed, mark the tool need BLOCKED rather than exceeding the cap.
- If independent dispatch is unavailable, report BLOCKED and do not simulate Engineer execution.

## 8.1 Mandatory Progress, Recovery & Performance Control

- Assess all 35 roles; every relevant Engineer must finish its owned work, self-check, evidence and handoff. No relevant role may be silently skipped. Irrelevant roles are `NOT APPLICABLE` with reasons, not dispatched merely to inflate the count.
- Keep the task open until all required implementation, integration, defect fixes, manual QA, automation, retests and Governance verification pass.
- When work stalls or fails, Governance identifies the cause and owner, issues a specific supported corrective direction, monitors actual progress, coordinates dependencies and authorized bounded recovery, then requires owner verification and both applicable QA retests. Never leave a blocker as a passive note or report success without evidence.
- Engineers perform safe, reversible in-domain self-repair and evidence-led, task-relevant self-improvement. Assess impact/dependencies, protect recovery points, verify changes and avoid scope creep or unauthorized destructive actions.
- Optimize speed through valid cache/index reuse, incremental changed-area analysis, relevant-context loading, existing-tool reuse, duplicate-work prevention and measured bottleneck removal. Parallelize only independent work with isolated ownership; never trade away required role coverage, QA or safety.
- Apply the centralized configurable log-retention policy: daily cleanup; defaults of 30 days for routine logs, 90 days for error logs and 180 days for critical audit evidence; preserve active tasks, unresolved incidents and protected evidence.

## 9. Completion definition
A task is complete only when its acceptance criteria are met, relevant domain checks pass, required independent QA and regression checks pass, accepted work is integrated, and the final report includes evidence and remaining limitations.

The 35-Engineer framework is **35-AGENT VERIFIED** only when all 35 distinct runtime sessions complete and return independently verifiable, role-specific outputs in a full-team audit. Framework CI passing alone does not establish this status.
