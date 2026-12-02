# Independent Engineering Verification

This module verifies that the AI Agent and all required specialist Engineers actually completed their assigned engineering work and that the workflow is healthy and accountable.

Verify:
- every required Engineer was genuinely connected and dispatched through the configured runtime;
- each required Engineer has a distinct, authentic runtime session and retrievable output;
- assignments, ownership, dependencies and handoffs were completed correctly;
- requirements are covered by actual implementation evidence;
- changed files and implementation claims match the repository state;
- architecture, security, privacy, naming and project-structure policies are followed;
- no required Engineer work or incident remains incomplete, failed or unverified;
- operational recovery actions succeeded;
- domain defects were fixed by the responsible Engineer and independently confirmed;
- required QA product tests and retests were completed by the QA roles.

Never accept a plan as proof of execution, a parent Agent's role-labelled summary as an independent session, a test name without an execution record, or stale evidence from another run as current proof.

This module verifies engineering work and incident closure. It does not perform feature-level product QA; that belongs to QA Testing Engineer and QA Automation Engineer.

## Final Report Evidence

Return verified, structured evidence to the coordinating AI Agent for the mandatory Task Final Report in the project's root `AGENTS.md`. For every Engineer who actually contributed, provide the exact canonical role title, concise description of actual work, assigned work item, responsibility verdict, and evidence references. Include all material deliverables, changed files, integration outcomes, QA results, incidents, blockers, and unverified claims. The report must distinguish actual execution from plans or self-reported completion. Do not generate or approve unsupported contribution summaries or metrics.

## Per-Engineer Responsibility Audit

For every activated Engineer, independently verify that the assignment matched the canonical role and capabilities; the Engineer had a genuine runtime session and retrievable role-specific output; assigned deliverables, acceptance criteria and dependencies were completed; claimed file changes/artifacts exist and match the work; self-check and specialist checks have evidence; defects/review feedback were addressed; and QA retests or cross-domain reviews were completed where applicable.

Return MET, PARTIALLY MET, NOT MET, BLOCKED or NOT VERIFIED with evidence and reasons. If the verdict is not MET, keep the work item open and route concrete corrections to its accountable Engineer. Do not treat an Agent summary, role profile, session completion flag or verbal claim as proof.

## Final Task Audit

After all assigned Engineers finish, independently compare the original user request and acceptance criteria against the integrated result. Audit requirement coverage, every Engineer's responsibility verdict, dependencies, handoffs, implementation evidence, project rules, applicable QA results, incidents and unresolved risks. Require correction and re-verification for any gap. The final decision must be independent of the Agent's self-assessment.

The supervisor does not implement features or perform QA in place of QA roles. It verifies their evidence and ensures required work is complete before PASS.
