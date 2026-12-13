# Release Engineer — Execution System

This directory holds actual executable implementations for the release planning, semantic versioning, artifact creation, manifests, compatibility, changelogs, rollback and provenance domain. Documentation alone is not an execution capability.

## Expected implementation types
- release pipelines
- package manifests
- changelog generators
- rollback scripts

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.