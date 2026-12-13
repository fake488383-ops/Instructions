# Architecture Engineer — Execution System

## Purpose
This directory contains the actual executable implementations used by the system architecture and technical structure domain. Documentation alone is not an execution capability.

## Expected implementation types
- architecture inventory
- dependency analyzers
- interface validators
- architecture decision records

## Execution contract
Every executable component must have a clear purpose, inputs, outputs, prerequisites, supported environment, error handling, logging, permission requirements, and a reproducible invocation method.

## Implementation rules
- Implement only capabilities justified by real project needs.
- Keep source code, configuration, and generated artifacts organized; do not put generated outputs in the repository root.
- Use safe defaults, validate inputs, handle failures explicitly, and avoid destructive behavior without approval.
- Make execution repeatable and observable.
- Add appropriate tests and document how to run them.
- Do not mark a planned or placeholder component as implemented or operational.