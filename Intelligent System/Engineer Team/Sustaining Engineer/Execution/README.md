# Sustaining Engineer — Execution System

This directory holds actual executable implementations for the technical debt, dependency lifecycle, compatibility, deprecation, refactoring, maintenance risk and safe upgrades domain. Documentation alone is not an execution capability.

## Expected implementation types
- maintenance scripts
- migration helpers
- deprecation checks
- compatibility adapters

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.