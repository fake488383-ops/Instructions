# Observability Engineer — Execution System

This directory holds actual executable implementations for the logging, metrics, tracing, correlation IDs, alerting, dashboards, health signals and diagnostics domain. Documentation alone is not an execution capability.

## Expected implementation types
- instrumentation
- telemetry collectors
- health endpoints
- alert rules
- diagnostic dashboards

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.