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
All 25 Engineers first submit independent assessments containing their own APPLICABLE/NOT_APPLICABLE decision, domain findings, risks, missing requirements and improvement proposals. Every APPLICABLE Engineer must include a non-empty `technical_plan` that it created for its own domain; NOT_APPLICABLE Engineers submit a rationale and no implementation plan. Intelligent Brain validates and coordinates these independent decisions/plans but must not author or override them. All 25 valid assessments are required before final QA/completion, but this is not a global implementation-start gate. An APPLICABLE Domain Engineer may begin only its own deliverable after its valid domain plan and dependency declaration are accepted and Intelligent Agent issues `READY_TO_START` clearance for that deliverable. Only APPLICABLE Domain Engineers follow their own plans and implement.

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
- Intelligent Brain diagnoses reports, selects the responsible Domain Engineer for product/domain defects, and assigns repairs. A failure report is an internal recovery signal, not a terminal response to the user; the system must continue recovery rather than stop at reporting the failure.
- The assigned Engineer repairs, rebuilds where applicable, self-tests, and submits an updated report.
- QA independently reruns affected checks and reports again to Intelligent Brain. If any check still fails, Brain diagnoses the new evidence, changes the repair strategy/owner as needed, and repeats repair, self-test and QA retest until all mandatory checks pass or a genuine hard blocker is proven.
- Host/OS/CLI/process/MCP/Intelligent Brain infrastructure work is coordinated by Intelligent Brain and carried out by the connected AI Agent through authorized MCP capabilities. Do not misroute host-only work to a Domain Engineer. If the Brain runtime itself is unavailable, the connected IDE AI Agent may perform restricted bootstrap recovery using already available authorized host capabilities, then must hand control back to the Brain for verification. If MCP is unavailable, use only an already available authorized alternate channel to restore it; never claim unavailable operations succeeded.
- MCP stores raw reports and evidence only. It does not orchestrate or decide outcomes.

## Final report
Intelligent Brain evaluates all Engineer and QA reports and produces the Task Final Report table in the connected AI Agent CLI/conversation. Do not create a report file unless the user explicitly asks for one.


## Mandatory autonomous recovery-until-PASS policy

A FAIL, timeout, missing activation acknowledgement, failed Engineer, MCP disconnection, Brain/runtime startup failure, failed build or failed test is a recovery trigger—not an automatic terminal outcome.

For every recoverable failure, the system must continue this cycle:
1. Capture exact logs, command output, status and evidence.
2. Diagnose the root cause; do not repeat an unchanged failed action.
3. Assign the repair to the owning Domain Engineer or the connected IDE AI Agent for authorized host/MCP/runtime work.
4. Apply a safe, authorized repair; preserve checkpoints and roll back unsafe changes.
5. Run the owner's self-test, then targeted tests and relevant regression tests.
6. Run independent QA/re-audit where applicable and validate fresh evidence.
7. If anything still fails, update the diagnosis/repair strategy and repeat.

There is no fixed retry-count limit for recoverable failures. Use backoff, per-operation timeouts, resource limits and no-progress detection to prevent busy loops. Do not stop simply because an initial attempt failed. The task reaches READY/PASS only when every mandatory check has fresh, inspectable PASS evidence.

If Intelligent Brain cannot start, the connected IDE AI Agent enters restricted bootstrap recovery to restore the Brain runtime through already available authorized capabilities; once restored, the Brain resumes ownership and verifies the recovery. If a required MCP/host capability, credential, administrator permission, physical resource or external service is genuinely unavailable, or further action would be unsafe, mark the affected gate BLOCKED, state the exact intervention needed and preserve all remaining work/checkpoints. This is a genuine hard blocker, not a successful completion. Never fabricate PASS, hide a failure or silently abandon the recovery loop.

Failure reports remain internal control/evidence records during recovery. The user receives the final Task Final Report after all mandatory checks pass, or a truthful BLOCKED report only when a genuine hard blocker prevents further authorized progress.
