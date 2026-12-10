# QA Artifact and Log Retention Policy

## Artifact classes
- **Ephemeral:** temporary scratch files, disposable caches, transient browser profiles and temporary test data under an explicitly QA-owned temp root.
- **Operational:** routine diagnostic logs and intermediate outputs used for active task troubleshooting.
- **Durable evidence:** final reports, test result summaries, screenshots/reproduction evidence, defect records, audit logs and tool lifecycle history.
- **User/project data:** source files, project assets, user documents, build outputs required by the project, and shared dependencies.

## Default lifecycle
- Ephemeral artifacts: eligible for cleanup after the owning task closes and a short configurable grace period (default 24 hours).
- Operational logs: retain for 30 days after task closure, unless an open defect, investigation, compliance requirement or user request needs them longer.
- Durable evidence: retain indefinitely by default; archive/compress when appropriate, but do not silently delete.
- User/project data: never delete through QA retention cleanup.

## Mandatory safeguards
- Cleanup only within explicitly configured QA-owned directories.
- Resolve and validate every target path; reject symlinks/reparse points and any path escaping the allowed root.
- Never delete active files, files referenced by open defects, current-task artifacts, or files under investigation.
- Produce a dry-run manifest first; record exact paths, sizes, timestamps, reasons and policy class.
- Delete only after all checks pass; record each result. If uncertain, skip and report.
- Never include secrets, tokens, passwords or personal data in logs. Redact sensitive values.
