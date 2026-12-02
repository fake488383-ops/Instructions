# Diagnosis and Incident Resolution

This module diagnoses problems across Agent/Engineer connectivity, dispatch, runtime sessions, orchestration, adapters, execution, configuration, evidence collection and workflow progress.

For each issue record:
- unique incident ID, severity and current state;
- observed symptoms and timestamps;
- affected Agent, Engineer role, work item and runtime session;
- reproduction steps, expected and actual state;
- logs, outputs, repository references and other evidence;
- likely root cause, confidence and accountable owner;
- recovery/fix action, retry history and final verification evidence.

The Central Testing Engine owns incident coordination and safe operational recovery. It should resolve issues within its authorized operational scope. If the root cause requires programming or specialist technical implementation, route it to the relevant domain Engineer; monitor the fix, coordinate QA retesting where needed and keep the incident open until evidence confirms closure.

Failure classes include AGENT_ENGINEER_CONNECTIVITY, DISPATCH_FAILURE, SESSION_STALLED, SESSION_FAILURE, ADAPTER_FAILURE, ORCHESTRATION_FAILURE, CONFIGURATION_FAILURE, EVIDENCE_FAILURE, PRODUCT_DEFECT, TEST_DEFECT, ENVIRONMENT_FAILURE, TOOLCHAIN_FAILURE, PROVIDER_FAILURE, PERMISSION_BLOCK, TIMEOUT and UNKNOWN.
