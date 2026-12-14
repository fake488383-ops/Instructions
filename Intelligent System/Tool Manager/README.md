# Central Tool Manager

One shared lifecycle service for all 25 Engineers. Engineers choose domain tools; the Intelligent Engine coordinates policy; the connected IDE Agent adapter performs real host operations.

## Lifecycle

- Discover and deduplicate tools by name and version.
- Track Engineer requests, successful usage, last-used time, scope, and retention class.
- Pin mandatory/core tools so cleanup cannot remove them.
- Check installed inventory and updates through adapter capabilities.
- Generate cleanup plans and improvement proposals.
- Keep binaries and virtual environments in managed runtime/project environments, never in Git.

## Retention

- Core/permanent: pinned mandatory tools; never automatically removed.
- Frequent: tools with recorded successful use; re-evaluated after 60 days inactive.
- Temporary: task-specific tools; eligible for cleanup evaluation after 30 days inactive.
- Other non-core tools: eligible for cleanup evaluation after 60 days inactive.

Age alone never authorizes deletion. Active dependents, missing timestamps, unknown scopes, and pinned status protect a tool. Cleanup is dry-run by default. Actual removal requires a live installed-tool inventory, an explicit dependency-safety result, an uninstall adapter, confirmed rollback readiness, and policy authorization. User/system-wide removal requires explicit approval.

## Updates and self-improvement

The manager can discover updates and request compatibility-aware updates through the adapter. Successful updates must preserve rollback and be followed by regression tests. The manager does not rewrite or deploy its own code. It reports improvement proposals; the Engine coordinates Engineers, the IDE Agent implements approved changes, and both QA stages verify before adoption.

## Adapter contract

Optional capabilities: list_installed_tools, check_tool_dependencies, check_tool_updates, update_tool, uninstall_tool, and get_tool_storage. Existing discover_tools and install_tool remain supported. Capability presence is not proof of a successful live operation; unavailable features must be reported as NOT_AVAILABLE.

## Tests

Run from repository root:
python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v
