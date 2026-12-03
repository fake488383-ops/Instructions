# Phase 1–5 Engineering Workflow

Yeh workflow existing 35-Engineer framework ka hissa hai. Ismein koi 36th Engineer ya separate Governance Engine package introduce nahi hota. Testing ownership `QA Governance Engineer` aur `QA Automation Engineer` ke paas rahegi; shared coordination utilities `Engineering Team/` root mein limited aur documented hain.

## Phase 1 — Task Analysis and Decomposition
**Lead:** Requirements Engineer, Technical Lead Engineer, Systems Engineer; Orchestrator coordinates.

- User request ko outcome, scope, acceptance criteria, constraints aur assumptions mein convert karo.
- Existing project architecture aur relevant files inspect karo.
- Dependencies, risks, unknowns aur affected components identify karo.
- Task ko bounded work items mein divide karo.
- Completion ke liye measurable acceptance criteria define karo.

**Deliverables:** task brief, acceptance criteria, scope/dependency map, risk notes.

## Phase 2 — 35-Engineer Responsibility Assessment
**Lead:** Technical Lead Engineer and Orchestrator; relevant specialists own their assessments.

- Canonical 35 Engineer registry/folders inspect karo.
- Task ke liye relevant Engineers select karo; har small task par tamam 35 ko activate karna zaroori nahi.
- Har selected Engineer apni complete charter aur domain knowledge se task-specific responsibilities khud derive kare.
- Har work item ka single accountable domain owner aur explicit dependencies assign karo.
- Har meaningful feature/code change ke liye QA Automation Engineer ko relevant automated checks aur QA Governance Engineer ko independent verification/retesting mein involve karo. Sirf documentation ya low-risk non-functional changes mein QA scope ko proportionately reduce kiya ja sakta hai, reason record karo.

**Deliverables:** selected Engineer list, ownership map, task-specific responsibility/checklist, handoff graph.

## Phase 3 — Continuous Monitoring and Safe Execution
**Lead:** Technical Lead Engineer and relevant domain owners; QA Automation supports repeatable checks.

- Work ke dauran changed files, ownership, scope aur dependencies monitor karo.
- Shared-file edits se pehle advisory file-scope lock use karo where supported.
- Scope conflict ho to pause, report aur owner coordination karo; lock mechanism OS security boundary nahi hai.
- Har Engineer apne changes ka self-review aur domain checks kare.
- Implementation ke saath relevant tests run karo; testing ko end tak postpone na karo.
- Kisi Engineer ko doosre Engineer ke domain ka silent owner na banao.

**Deliverables:** change inventory, progress/evidence events, conflict notes, per-owner self-check results.

## Phase 4 — Risk-Based Verification
**Lead:** QA Governance Engineer (independent testing); QA Automation Engineer (automated suites).

Select only applicable tests, but assess these ten categories for relevance:
1. UI/UX and accessibility
2. C++/native and build/toolchain
3. AI/ML behavior
4. Live runtime and actual executable behavior
5. API and cross-component integration
6. Security and privacy
7. Performance and resource usage
8. Reliability, recovery and failure handling
9. Regression and compatibility
10. End-to-end user journeys

- Verify complete expected user journeys, not merely compilation or a single click.
- Run automated tests and relevant manual/exploratory tests.
- Build and launch the correct EXE when the task affects a runnable Windows application and the environment supports it.
- Route defects to the responsible domain Engineer; QA retests after the fix.
- If a check cannot run, mark it BLOCKED/NOT RUN with reason. Never claim a pass without evidence.

**Deliverables:** test plan, automated results, manual findings, defect records, retest/regression evidence.

## Phase 5 — Evidence-Based Final Audit and Report
**Lead:** QA Governance Engineer, QA Automation Engineer, Release Engineer; Technical Lead coordinates.

- Verify acceptance criteria against actual evidence.
- Check changed-file ownership, required documentation, tests, build/runtime evidence and unresolved defects.
- Distinguish PASS, FAIL, PARTIAL, BLOCKED and NOT VERIFIED.
- Include actual commands, environment, test counts, timestamps, artifacts and limitations.
- Release readiness cannot bypass failed security, QA, build or required runtime gates.

**Deliverables:** final audit, machine-readable JSON result, human-readable report, unresolved-risk list and next actions.

## Continuous QA Policy\nDevelopment ke dauran domain checks ko coherent implementation increments par run karo; QA Automation ko repeatable test suites aur CI quality gate chalane do; QA Governance Engineer se independent acceptance, integration, regression aur defect retesting karwao. Har defect responsible domain owner ko return hoga aur fix ke baad QA independently retest karega. Full 35-role audit normal feature task ka substitute nahi hai; use explicit, project-wide, ya scheduled health audit ke liye alag real sessions mein chalaya jayega. Detailed rules: `CONTINUOUS_ENGINEERING_WORKFLOW.md`.\n\n## Execution Entry Points
- Task plan: `python "Engineering Team/QA Automation Engineer/scripts/task_orchestrator.py" "Describe the task"`
- Quality gate: `python "Engineering Team/QA Automation Engineer/scripts/test_runner.py"`
- Self-test alias: `python "Engineering Team/QA Automation Engineer/scripts/run_selftest.py"`
- Defect routing: `python Engineering Team/defect_route.py defect.json --roles-root "Engineering Team"`
- Advisory file lock: `python Engineering Team/file_scope_lock.py --help`

These scripts provide local planning and framework-level checks. They do not claim to run OpenCode/Claude Code, build the OMNIXX application, or verify a Windows EXE unless those integrations and environments are explicitly configured and actually executed.
