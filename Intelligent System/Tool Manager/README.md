# Central Tool Manager

One shared lifecycle service for all 25 Engineers. Engineers choose domain tools; the Intelligent Engine coordinates policy; the connected IDE Agent adapter performs real host operations.

## Lifecycle

- Discover and deduplicate tools by name and version.
- Track successful installations, Engineer requests, successful usage, last-used time, scope, and dependencies.
- Automatically promote a tool to permanent after 5 successful uses across at least 2 distinct Engineers or projects (configurable by policy). Permanent/core tools are protected from automatic cleanup.
- Check installed inventory and updates through adapter capabilities.
- Generate cleanup plans and improvement proposals.
- Keep binaries and virtual environments in managed runtime/project environments, never in Git.

## Retention

- Every non-permanent tool has the same inactivity limit: 30 days, regardless of whether it was temporary, standard, or shared.
- If a non-permanent tool has no successful recorded use for 30 days, it becomes a cleanup candidate.
- Five successful recorded uses plus reuse across at least 2 distinct Engineers or projects automatically promote a tool to permanent. Installation/reinstallation count alone never promotes a tool; missing context metadata means it stays non-permanent.
- Core/permanent tools are never automatically removed.
- Active dependents or missing activity timestamps protect a tool.

Age alone never authorizes deletion. Cleanup is dry-run by default. Actual removal requires a live installed-tool inventory, an explicit dependency-safety result, an uninstall adapter, confirmed rollback readiness, and policy authorization. User/system-wide removal requires explicit approval. A tool still required by any Engineer must be represented as an active dependency and is protected.

## Updates and self-improvement

The manager can discover updates and request compatibility-aware updates through the adapter. Successful updates must preserve rollback and be followed by regression tests. The manager does not rewrite or deploy its own code. It reports improvement proposals; the Engine coordinates Engineers, the IDE Agent implements approved changes, and both QA stages verify before adoption.

## Adapter contract

Optional capabilities: list_installed_tools, check_tool_dependencies, check_tool_updates, update_tool, uninstall_tool, and get_tool_storage. Existing discover_tools and install_tool remain supported. Capability presence is not proof of a successful live operation; unavailable features must be reported as NOT_AVAILABLE.

## Tests

Run from repository root:
python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v
