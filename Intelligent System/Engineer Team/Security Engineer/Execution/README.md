# Security Engineer — Execution System

This directory holds actual executable implementations for the threat modeling, attack-surface review, secure coding, vulnerability analysis, identity/access, secrets and incidents domain. Documentation alone is not an execution capability.

## Expected implementation types
- security checks
- policy integrations
- dependency audits
- secure configuration validators

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.