# Logs

Stores operational and audit records for the Testing Engine.

Recommended event fields: timestamp (UTC), run_id, correlation_id, component, event_type, severity, actor/session ID, work_item_id, status, evidence_refs and redacted details.

Rules:
- append events; do not rewrite history to hide failures;
- redact credentials, tokens, private keys and sensitive payloads;
- bound log size and define retention explicitly;
- keep raw tool output separate from normalized audit events;
- record clock/time source and correlation IDs;
- never log secrets.
