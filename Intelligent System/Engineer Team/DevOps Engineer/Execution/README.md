# DevOps Engineer — Execution System

This directory holds actual executable implementations for the CI/CD, reproducible builds, environment provisioning, deployment automation, artifacts and infrastructure domain. Documentation alone is not an execution capability.

## Expected implementation types
- pipeline definitions
- build/deploy scripts
- environment setup
- infrastructure modules

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.