# Engineer Reporting Contract

Only task-selected Engineers submit reports to Intelligent Engine for evidence validation. Intelligent Agent owns task coordination and repair dispatch. No Engineer reports to another Engineer or takes cross-domain ownership.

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
- QA reports only to Intelligent Engine. QA does not assign Engineers or repair product code outside QA-owned test assets.

## Repair and host-operation ownership
- Intelligent Engine diagnoses reports, selects the responsible Domain Engineer for product/domain defects, and assigns repairs.
- The assigned Engineer repairs, rebuilds where applicable, self-tests, and submits an updated report.
- QA independently reruns affected checks and reports again to Intelligent Engine.
- Host/OS/CLI/process/MCP/Intelligent Agent infrastructure work is coordinated by Intelligent Engine and carried out by the connected AI Agent through authorized MCP capabilities. Do not misroute host-only work to a Domain Engineer.
- MCP stores raw reports and evidence only. It does not orchestrate or decide outcomes.

## Final report
Intelligent Engine evaluates all Engineer and QA reports and produces the Task Final Report table in the connected AI Agent CLI/conversation. Do not create a report file unless the user explicitly asks for one.
