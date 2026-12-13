# Reliability Engineer — Execution System

This directory holds actual executable implementations for the failure-mode analysis, fault isolation, health checks, retry/timeouts, graceful degradation and recovery domain. Documentation alone is not an execution capability.

## Expected implementation types
- recovery handlers
- health checks
- retry/circuit-breaker modules
- fault scenarios

Every executable component must document purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permissions and reproducible invocation. Implement only justified capabilities. Validate inputs, use safe defaults, avoid unapproved destructive actions, keep generated artifacts out of the repository root, and add appropriate tests. Never label placeholders as operational.