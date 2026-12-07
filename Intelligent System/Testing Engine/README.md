# Testing Engine

The Testing Engine creates a task-specific verification plan.

## Current capability
- Baseline automated tests, manual QA, automated QA and acceptance gates.
- Conditional build and runtime gates.
- Explicit evidence requirements for every gate.

## Boundary
This component plans verification; it does not run tests. The connected host Agent and the assigned QA Engineers perform the actual checks and record evidence through the MCP Server.

MCP entry: get_quality_plan.
