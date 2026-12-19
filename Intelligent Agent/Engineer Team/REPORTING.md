# Engineer Reporting Contract

## Reporting and coordination ownership

All 25 Engineers submit task-scoped, role-specific reports through MCP to Intelligent Agent for operational coordination. Intelligent Engine independently audits evidence and enforces governance/readiness gates; it does not coordinate tasks, dispatch Engineers, assign repairs, or own the workflow.

## Mandatory assessment report

Every DO Task requires one independent parallel assessment cohort containing all 25 Engineers. Dispatch them together through verified parallel subagents, collect all responses, then record the results in canonical order. Each record must include task ID, role, explicit decision (IMPLEMENT, NO_ACTION_REQUIRED, or BLOCKED), timestamp, domain inspected, concise findings, risks, dependencies, defects, improvement opportunities, and evidence. A generic, duplicated, missing, or unsupported report is invalid. No implementation begins before 25/25 valid decisions; any BLOCKED decision holds the gate.

## Implementation report

Only relevant Domain Engineers (first 23 roles) implement. Each implementing Engineer reports task_id, engineer_name, status, completed_work, files_changed, self_test_outcome, self_test_checks, self_test_evidence, evidence, issues, and rationale where applicable. PASS requires actual completed work, executed self-tests, and evidence. FAIL and BLOCKED require evidence. NO_ACTION_REQUIRED is recorded only as an assessment decision; an Engineer selected for IMPLEMENT must submit an implementation outcome, not NO_ACTION_REQUIRED. Assessment and implementation are separate records: an Engineer may assess without being selected to implement.

## Independent QA reports

- QA Automation Engineer submits through record_automation_qa.
- QA Testing Engineer submits through record_manual_qa.
- Both include actual executed checks, evidence, and structured findings.
- QA findings go to Intelligent Agent, which routes defects to the responsible Domain Engineer and coordinates repair, self-test, and QA retest.
- QA Engineers do not assign Engineers or repair product code outside QA-owned test assets.

## Ownership boundaries

- Intelligent Agent owns task lifecycle, planning, all-25 activation, implementation dispatch, coordination, defect routing, and recovery.
- Intelligent Engine owns independent evidence audit, governance, monitoring, and readiness/quality gates.
- Connected IDE AI Agent executes authorized host operations.
- MCP stores raw task evidence and exposes controlled capabilities only; it does not orchestrate or decide outcomes.

## Final report

Intelligent Agent renders the Task Final Report table directly in the connected AI Agent conversation whenever work pauses, stops, or yields control. Include all 25 assessments, implementation/self-test outcomes, separate QA outcomes, evidence, blockers, and next action. Do not create a report file unless explicitly requested.
