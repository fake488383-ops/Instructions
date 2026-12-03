# Continuous 35-Engineer Development and Quality Workflow

## Purpose
This workflow defines how the canonical 35 specialist roles collaborate throughout Agentic AI / OMNIXX development. It is designed to keep work moving through implementation, verification, defect correction, retesting, integration, and evidence-based completion.

This is an operating contract for the coding-agent runtime and project coordinator. It is not proof that the local runtime already supports every capability. Runtime features become operational only after end-to-end verification in the actual configured environment.

## 1. Team activation policy
- Keep exactly the canonical 35 specialist Engineer roles. The Governance Engine is a separate supervisory subsystem, not a 36th Engineer or a replacement for either QA role.
- For each normal task, assess all 35 roles for relevance, then activate the smallest sufficient set based on scope, risk, dependencies, and affected components.
- Every activated Engineer must receive its complete ENGINEER.md and CAPABILITY_PROFILE.json, plus relevant shared governance and project context.
- Each activated Engineer owns a bounded work item, domain decisions, self-checks, and a traceable handoff.
- Enforce strict specialist boundaries: one accountable owner per domain work item. Engineers perform only their own specialist work plus basic local checks of their changes; they hand off out-of-domain concerns instead of doing another Engineer's specialist analysis, implementation, profiling, optimization, audit, or sign-off.
- The Technical Lead Engineer coordinates the overall task, resolves ownership/dependency conflicts, and remains accountable for integration.
- A full 35-role independent audit is a separate mode. It must dispatch 35 real, distinct runtime sessions; reading 35 profiles or writing 35 role-labelled summaries is not an audit pass.

## 2. Continuous implementation loop
Repeat this loop for each meaningful implementation increment:
1. Update the task plan, acceptance criteria, dependencies, owners, and file boundaries when evidence changes.
2. Let each active implementation Engineer inspect before editing and work only within its assigned scope.
3. Each Development Engineer performs basic self-testing/initial verification of its own changes and records the actual checks and results. This is not independent QA.
4. QA Testing Engineer independently performs manual/functional verification against the original user requirements and acceptance criteria.
5. QA Automation Engineer then runs or updates the relevant automated tests, integration checks, and regression suites. Coordinate test coverage with QA Testing Engineer without duplicating test ownership.
6. If either QA role identifies a reproducible defect, route it to the accountable Development Engineer with evidence and expected behavior. Keep the work item open.
7. The Development Engineer diagnoses and fixes the defect, performs its basic self-check again, and records the fix evidence.
8. QA Testing Engineer and QA Automation Engineer each rerun their relevant tests after the fix; expand regression checks when the change affects related behavior.
9. Re-run affected integration checks after cross-domain changes, then integrate only verified changes. Preserve unresolved defects and blocked checks in the task record.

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
- **G4 — Regression and runtime:** rerun impacted regression suites; for runnable Windows application changes, build and launch the correct target and verify actual executable behavior when the environment permits.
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
- Use dependency-aware execution waves and bounded concurrency. Select limits based on provider quotas and machine resources.
- Do not launch all 35 agents for ordinary localized tasks.
- Respect provider retry-after values; do not bypass quotas, rotate identities, invent credentials, or retry non-retryable quota/auth failures.
- Retry only bounded, genuinely retryable failures and preserve original failure evidence.
- Use isolated workspaces/branches or verified file-scope controls for parallel write tasks. Do not treat advisory locks as security boundaries.
- Keep audits read-only by default.
- Protect user data, secrets, unrelated files, OS boundaries, and external systems.
- Do not deploy, publish, perform irreversible changes, or alter external services without the required authorization.
- If independent dispatch is unavailable, report BLOCKED and do not simulate Engineer execution.

## 9. Completion definition
A task is complete only when its acceptance criteria are met, relevant domain checks pass, required independent QA and regression checks pass, accepted work is integrated, and the final report includes evidence and remaining limitations.

The 35-Engineer framework is **35-AGENT VERIFIED** only when all 35 distinct runtime sessions complete and return independently verifiable, role-specific outputs in a full-team audit. Framework CI passing alone does not establish this status.
