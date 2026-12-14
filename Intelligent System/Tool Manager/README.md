# Central Tool Manager

One shared lifecycle service for all 25 Engineers. Engineers choose domain tools; the Intelligent Engine coordinates policy; the connected IDE Agent adapter performs real host operations.

## One shared, flat Tools directory

`Tools/` is the only shared directory for centrally managed tools. Every tool belongs directly inside `Tools/`; do not create Engineer-, role-, domain-, or category-specific subdirectories. All 25 Engineers access the same tools library. The Tool Manager registry and runtime policy control access, not folder structure.

- `Tools/catalog.json` is a flat catalog; it must not introduce category folders.
- Tool Manager owns discovery, deduplication, installation, updates, usage records, verification, and safe cleanup.
- The connected host adapter must install or expose managed tools in the shared `Tools/` location and report the actual installed state.
- Do not commit platform-specific binaries, virtual environments, caches, or downloaded installers to Git. The tracked directory contains portable manifests/wrappers; host-installed packages and binaries are provisioned at runtime.
- A catalog entry or directory presence is not proof that a tool is installed. Only live host inventory and a successful verification establish installation.

## Strict file placement

All Tool Manager code, configuration, manifests, registries, logs, test scripts, test data, reports, and generated artifacts must remain inside `Intelligent System/Tool Manager/`, except shared framework-level tests/artifacts which belong under `Intelligent System/Testing/`.

- Managed tool files must remain directly inside the flat `Tools/` directory; do not create nested folders there.
- Never create Tool Manager or testing files in the repository root.
- Use explicit, validated paths for every file write. Never let the current working directory or an implicit relative path choose an output location.
- Temporary files and caches must use designated locations under `Intelligent System/`; do not place them in the repository root.
- Do not silently delete unexpected files. Verify ownership and dependencies before cleanup.

## Lifecycle

- Discover and deduplicate tools by name and version.
- Track successful installations, Engineer requests, successful usage, last-used time, scope, and dependencies.
- Automatically promote a tool to permanent after 5 successful uses across at least 2 distinct Engineers or projects (configurable by policy). Permanent/core tools are protected from automatic cleanup.
- Check installed inventory and updates through adapter capabilities.
- Generate cleanup plans and improvement proposals.

## Retention

- Every non-permanent tool has the same inactivity limit: 30 days, regardless of whether it was temporary, standard, or shared.
- If a non-permanent tool has no successful recorded use for 30 days, it becomes a cleanup candidate.
- Five successful recorded uses plus reuse across at least 2 distinct Engineers or projects automatically promote a tool to permanent. Installation/reinstallation count alone never promotes it; missing context metadata means it stays non-permanent.
- Core/permanent tools are never automatically removed.
- Active dependents or missing activity timestamps protect a tool.

Age alone never authorizes deletion. Cleanup is dry-run by default. Actual removal requires a live installed-tool inventory, an explicit dependency-safety result, an uninstall adapter, confirmed rollback readiness, and policy authorization. User/system-wide removal requires explicit approval. A tool still required by any Engineer must be represented as an active dependency and is protected.

## Updates and self-improvement

The manager can discover updates and request compatibility-aware updates through the adapter. Successful updates must preserve rollback and be followed by regression tests. The manager does not rewrite or deploy its own code. It reports improvement proposals; the Engine coordinates Engineers, the IDE Agent implements approved changes, and both QA stages verify before adoption.

## Adapter contract

Optional capabilities: list_installed_tools, check_tool_dependencies, check_tool_updates, update_tool, uninstall_tool, and get_tool_storage. Existing discover_tools and install_tool remain supported. The adapter must resolve the shared Tools directory as the install/exposure destination when the host supports it. Capability presence is not proof of a successful live operation; unavailable features must be reported as NOT_AVAILABLE.

## Tests

Run from repository root:
`python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v`

Test scripts, test data, reports, logs, and temporary outputs must be stored under `Intelligent System/`, never in the repository root.
