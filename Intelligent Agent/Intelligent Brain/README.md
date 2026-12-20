# Intelligent Brain

Intelligent Brain is the operational runtime inside the Intelligent Agent domain. It owns task orchestration, Engineer activation, report collection, execution routing, recovery coordination and completion reporting.

## Responsibilities
1. Receive and track a task from the connected IDE AI Agent.
2. Activate all exactly 25 Engineers for each normal development task.
3. Collect all 25 independent assessments before implementation (25/25 gate).
4. Let the 23 Domain Engineers determine applicability within their own domains; only applicable Engineers implement.
5. Coordinate domain execution, Engineer self-tests, dependencies and file ownership through the connected host/MCP adapter.
6. Collect independent QA Automation and QA Testing results after implementation.
7. Route defects to the owning Engineer, coordinate repair and QA retest, then request a fresh Monitor audit.
8. Produce a truthful final task report with completed, pending, blocked and unverified items.

## Boundaries
- Intelligent Brain is the operational orchestrator; it does not replace the Engineers.
- Monitor independently handles monitoring, governance, evidence verification, auditing and quality gates. Monitor does not activate Engineers or perform repairs.
- MCP Server remains a connection and authorized-capability gateway only.
- Engineer Team, MCP Server and Tool Manager remain independent components.

Actual activation and execution require explicit host adapters. A plan or dispatch request is not proof of execution; every operation must return inspectable evidence.

Runtime entry point: Runtime/Brain.py
