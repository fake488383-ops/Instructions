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
- required QA product tests and retests were completed by the QA roles;
- all 35 Engineer domains were assessed, every relevant Engineer completed its sequential assignment/self-check/handoff, and every skipped role has an evidence-based NOT APPLICABLE reason;
- QA manual testing preceded QA automation for final acceptance, and both roles completed their respective retests after fixes;
- the actual supported Qt/CMake build matrix was discovered and every relevant available configuration/target was built, launched and exercised, or explicitly marked BLOCKED/NOT VERIFIED;
- QA tool selection was justified; PATH availability checks respected the 150-unique-tool cap. Installation, actual use and removal claims require independent host evidence; PATH presence alone is not proof.

Never accept a plan as proof of execution, a parent Agent's role-labelled summary as an independent session, a test name without an execution record, or stale evidence from another run as current proof.

This module verifies engineering work and incident closure. It does not perform feature-level product QA; that belongs to QA Testing Engineer and QA Automation Engineer.

## Final Report Handoff

Provide a concise summary of the Engineers who actually contributed, their short work descriptions, testing outcomes, relevant problems and solutions, and useful suggestions. The coordinating AI Agent presents these items in the report table defined in the root `AGENTS.md`. Keep internal evidence and session details out of the user-facing report.

## Per-Engineer Responsibility Audit

For every activated Engineer, independently verify that the assignment matched the canonical role and capabilities; the Engineer had a genuine runtime session and retrievable role-specific output; assigned deliverables, acceptance criteria and dependencies were completed; claimed file changes/artifacts exist and match the work; self-check and specialist checks have evidence; defects/review feedback were addressed; and QA retests or cross-domain reviews were completed where applicable.

Return MET, PARTIALLY MET, NOT MET, BLOCKED or NOT VERIFIED with evidence and reasons. If the verdict is not MET, keep the work item open and route concrete corrections to its accountable Engineer. Do not treat an Agent summary, role profile, session completion flag or verbal claim as proof.

## Final Task Audit

After all assigned Engineers finish, independently compare the original user request and acceptance criteria against the integrated result. Confirm that no relevant Engineer was omitted, each role completed its responsibility before the next was activated, and QA was not bypassed. Audit requirement coverage, every Engineer's responsibility verdict, dependencies, handoffs, implementation evidence, project rules, applicable QA results, incidents and unresolved risks. Require correction and re-verification for any gap. The final decision must be independent of the Agent's self-assessment.

The supervisor does not implement features or perform QA in place of QA roles. It verifies their evidence and ensures required work is complete before PASS. If a required action is missing, issue a specific corrective command through the real host, monitor the target's actual response, and repeat the independent check. The Governance Engine may repair its own safe operational components; product/domain fixes remain with their owning Engineers and product tests remain with QA.


## Mandatory Completion and Recovery Audit

Before PASS, verify that all 35 roles were assessed, every relevant Engineer completed its full responsibility/self-check/handoff, and every skipped role has a justified NOT APPLICABLE reason. Confirm no required work item, handoff, integration, blocker, defect, QA test or retest remains open. If any gap exists, return it to its accountable Engineer through supported controls, keep the task open, monitor the correction, and require relevant manual and automated QA retests before re-auditing. Verify evidence-led self-repair and in-domain improvements without scope creep. Check that performance optimization did not bypass required work or quality gates. A status message or planned action is not proof.


## VS Code Diagnostic Acceptance Gate

Final audit must inspect the actual VS Code Terminal, Problems panel and Debug Console for relevant project/build/test sessions. Require zero project-related errors and zero warnings in all three. Route every finding to its accountable Engineer, keep the task open, monitor correction, rerun affected checks and QA where applicable, then independently recheck all three surfaces. Never suppress diagnostics or weaken checks to fake a clean result. Disclose unrelated pre-existing/environment messages; inaccessible panels or missing evidence mean NOT VERIFIED/BLOCKED, not PASS.
