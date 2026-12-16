# Operational Logs

Keep task-scoped execution, diagnostics, recovery and verification records here when persistent logs are required. Include task ID, timestamps, tool versions, outcomes and evidence references. Never record secrets or unnecessary personal data, and never alter audit evidence to conceal failures. Follow project retention/rotation policy; do not commit generated runtime logs unless they are intentional project artifacts.

## Capability and improvement audit trail
When capability registration or an authorized self-improvement occurs, record the capability identifier or changed file, prior and new status/version where available, source, validation result, evidence reference, timestamp and outcome. Record rejected, failed and rolled-back attempts as well as successful ones. Do not copy sensitive evidence into logs; reference its approved location. Logs are an audit trail, not the source of truth for capability data or permissions.
