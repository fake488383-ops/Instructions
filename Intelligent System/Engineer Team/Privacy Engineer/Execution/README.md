# Privacy Engineer — Execution System

This directory holds actual executable implementations for the data mapping/classification, minimization, purpose limitation, retention, consent/rights and privacy risk analysis domain. Documentation alone is not an execution capability.

## Expected implementation types
- data-flow inventories
- privacy checks
- minimization/redaction utilities
- retention validators

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.