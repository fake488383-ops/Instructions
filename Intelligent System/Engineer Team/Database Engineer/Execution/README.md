# Database Engineer — Execution System

This directory holds actual executable implementations for the data modeling, schema evolution, migrations, query design, indexing, transactions, backup and recovery domain. Documentation alone is not an execution capability.

## Expected implementation types
- database adapters
- migration scripts
- backup/restore automation
- query diagnostics

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.