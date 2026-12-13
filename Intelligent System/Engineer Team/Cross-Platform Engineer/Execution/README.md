# Cross-Platform Engineer — Execution System

This directory holds actual executable implementations for the OS discovery, platform behavior, dependency compatibility, filesystem/process differences, packaging and portability domain. Documentation alone is not an execution capability.

## Expected implementation types
- platform detection
- compatibility checks
- OS adapters
- packaging/environment scripts

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.