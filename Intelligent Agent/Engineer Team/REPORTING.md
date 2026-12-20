# Engineer Reporting Contract

Intelligent Brain is the single operational owner of task-brief analysis, Engineer activation, assessment collection, coordination, implementation routing, recovery and final evidence validation. It does not decide domain applicability or create/replace technical plans. Each Engineer independently decides its own applicability and creates its own domain-specific technical plan when APPLICABLE. MCP Server only transports authorized capability requests and stores raw evidence. No Engineer reports to another Engineer or takes cross-domain ownership.

## Individual activation acknowledgement (mandatory)
Every Engineer reports its activation result **directly to Intelligent Brain**, not to another Engineer. The connected IDE AI Agent carries the response through the available MCP/reporting channel; MCP transports/records it and does not decide readiness. This acknowledgement is separate from the later APPLICABLE/NOT_APPLICABLE task assessment.

Each activation response must contain:
- `engineer_name`: exact canonical Engineer role;
- `activation_status`: exactly one of `ACTIVATED`, `READY`, `NOT_READY`, `ACTIVATION_FAILED`;
- `domain`: assigned domain;
- `identity_confirmed`, `instructions_loaded`, `responsibilities_understood`, `domain_boundaries_acknowledged`, `permissions_checked`: explicit true/false results;
- `required_dependencies`: checked dependencies and their availability/status;
- `blockers`: concrete missing requirements or an empty list;
- `readiness_declaration`: concise statement explaining whether the Engineer can begin task assessment.

Status meaning:
- `ACTIVATED`: profile/runtime/instructions loaded; readiness checks are not yet complete. This is not READY.
- `READY`: all required activation checks passed, no unresolved blocker exists, and the Engineer is ready to receive/analyze a task brief. This is not permission to implement before its task plan and execution clearance.
- `NOT_READY`: activation completed, but a required check/dependency/permission is missing or failed. Include blocker and evidence.
- `ACTIVATION_FAILED`: the Engineer could not be activated; include the failure evidence.

A READY response must include inspectable check results/evidence. An Engineer cannot self-certify READY solely by writing a declaration. Intelligent Brain validates the response, records the status and requests correction/re-activation where safe. Missing, malformed, duplicate, stale or unverifiable responses remain PENDING/NOT_READY and do not count as READY. Track all 25 individually in canonical order; do not collapse them into one team-level acknowledgement.

## Mandatory 25/25 assessment gate
All 25 Engineers first submit independent assessments containing their own APPLICABLE/NOT_APPLICABLE decision, domain findings, risks, missing requirements and improvement proposals. Every APPLICABLE Engineer must include a non-empty `technical_plan` that it created for its own domain; NOT_APPLICABLE Engineers submit a rationale and no implementation plan. Intelligent Brain validates and coordinates these independent decisions/plans but must not author or override them. No implementation action or project-file write may begin before Intelligent Brain confirms all 25 valid assessments and `ASSESSMENT_GATE=PASS`. Only APPLICABLE Domain Engineers then follow their own plans and implement.

## Domain Engineer reports
Each selected Domain Engineer submits a structured report through MCP tool `submit_engineer_report`:
- `task_id`, `engineer_name`, `status`
- `completed_work`, `files_changed`
- `self_test_outcome`, `self_test_checks`, `self_test_evidence`
- `evidence`, `issues`, and `rationale` where applicable

PASS requires actual completed work, executed self-tests, and evidence. NO_CHANGE requires a reason. FAIL and BLOCKED require evidence. The Engine decides whether the report is accepted and what happens next.

## Independent QA reports
- QA Automation Engineer submits through `record_automation_qa`.
- QA Testing Engineer submits through `record_manual_qa`.
- Both include actual executed `checks`, `evidence`, and structured `findings` when a defect is found.
- QA reports only to Intelligent Brain. QA does not assign Engineers or repair product code outside QA-owned test assets.

## Repair and host-operation ownership
- Intelligent Brain diagnoses reports, selects the responsible Domain Engineer for product/domain defects, and assigns repairs.
- The assigned Engineer repairs, rebuilds where applicable, self-tests, and submits an updated report.
- QA independently reruns affected checks and reports again to Intelligent Brain.
- Host/OS/CLI/process/MCP/Intelligent Brain infrastructure work is coordinated by Intelligent Brain and carried out by the connected AI Agent through authorized MCP capabilities. Do not misroute host-only work to a Domain Engineer.
- MCP stores raw reports and evidence only. It does not orchestrate or decide outcomes.

## Final report
Intelligent Brain evaluates all Engineer and QA reports and produces the Task Final Report table in the connected AI Agent CLI/conversation. Do not create a report file unless the user explicitly asks for one.
