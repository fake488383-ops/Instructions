# QA Testing Engineer

**Domain:** independent final manual and practical application QA.

- `instruction.md`: autonomy, launch, real-user workflow and evidence rules.
- `engine.py`: creates a repository-relative task request for Intelligent Engine.
- `decision_engine.py`: manual application and GUI test planning.
- `execution.py`: validates task/result data; it does not open another connection.
- `verification.py` / `reporter.py`: evidence-based QA result validation/reporting.
- `permissions.json`, `capabilities.json`, `configuration.json`: current domain scope.
- `tests/`: Engineer-specific runtime and policy tests.
- `logs/` and `tests/artifacts/`: optional screenshots/recordings/evidence locations.

**Execution:** Intelligent Engine -> Agent Gateway -> Kilo Code -> existing MCP tools.

Tool Manager is a passive shared folder/reference at `Intelligent Agent/Tool Manager/Tools/`, not a service or installer. No default tools are installed. Resolve paths from the actual checkout and report repository-relative paths. Never generate QA artifacts in repository root.
