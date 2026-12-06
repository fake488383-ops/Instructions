# Diagnosis and Incident Resolution

This module diagnoses problems across Agent/Engineer connectivity, dispatch, runtime sessions, orchestration, adapters, execution, configuration, evidence collection and workflow progress.

For each issue record:
- unique incident ID, severity and current state;
- observed symptoms and timestamps;
- affected AI Agent, Engineer role, work item and runtime session;
- reproduction steps, expected and actual state;
- logs, outputs, repository references and other evidence;
- likely root cause, confidence and accountable owner;
- recovery/fix action, retry history and final verification evidence.

The Governance Engine owns incident supervision, coordination and safe operational recovery within its authorized scope. It identifies the accountable owner, tracks corrective actions and verifies evidence before closure. If the root cause requires programming or specialist technical implementation, route it to the relevant domain Engineer. QA Testing Engineer independently retests product behavior when required; QA Automation Engineer owns repeatable automated test coverage. Governance does not become a product-testing role or an additional Engineer.

Failure classes include AGENT_ENGINEER_CONNECTIVITY, DISPATCH_FAILURE, SESSION_STALLED, SESSION_FAILURE, ADAPTER_FAILURE, ORCHESTRATION_FAILURE, CONFIGURATION_FAILURE, EVIDENCE_FAILURE, PRODUCT_DEFECT, TEST_DEFECT, ENVIRONMENT_FAILURE, TOOLCHAIN_FAILURE, PROVIDER_FAILURE, PERMISSION_BLOCK, TIMEOUT and UNKNOWN.

## Corrective Ownership and Intervention Ladder

Assign every incident a clear accountable owner: AI Agent, named Engineer role, QA role, adapter/runtime, Governance Engine component, environment/provider or operator. Keep incident ownership separate from the Governance Engine's supervisor responsibility.

Apply interventions in order: Level 1 supported health recheck, bounded retry/reconnect, timeout handling and safe state/queue reconciliation; Level 2 instruct the Agent to perform an omitted action or use a verified available tool/adapter, then inspect actual invocation/output; Level 3 route code/domain defects or incomplete deliverables to the accountable Engineer with reproducible evidence and acceptance criteria, then monitor and reassess; Level 4 coordinate supported adapter configuration repair or workflow reconstruction only through authorized documented interfaces; Level 5 stop and request applicable authorization for secrets, credentials, OAuth, privilege escalation, destructive changes, deployment or irreversible/external actions.

Do not close an incident when a corrective message was sent. Close only after the owner completes the correction and independent verification confirms resolution. The Governance Engine supervises and coordinates; it does not take over Engineer implementation or independent QA sign-off.
