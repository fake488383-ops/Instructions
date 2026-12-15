# Central Tool Manager

One central Tool Manager provides a shared tool service and lifecycle for all 25 Engineers. There is only one Intelligent Engine; the Tool Manager is a management component, not another reasoning engine.

## Direct Engineer access and installation ownership

Engineers are autonomous consumers of the central Tool Manager. An Engineer that needs a tool must:

1. Check the central registry and live installed-tool inventory.
2. Reuse the shared tool immediately when it is already installed and compatible.
3. If it is missing, invoke the Tool Manager installation interface directly. Do not route routine installation through the Intelligent Engine and do not ask the user for repeated approval for authorized project-local operations.
4. Let the Tool Manager discover the appropriate package, resolve dependencies, install or expose it in the shared `Tools/` location, record the result, and verify the actual installed state through available host-adapter capabilities.
5. Use the tool only after successful installation/verification. If installation or verification cannot be performed, report the exact limitation and do not claim success.

**The Tool Manager performs the actual installation, update, removal, registry, verification, and lifecycle operations.** Engineers identify the need, invoke the central manager, and use the resulting shared tool; they do not implement separate installation systems or maintain private tool directories. The Intelligent Engine coordinates overall work and governance but is not a mandatory hop for every routine tool request.

The connected IDE/host Agent adapter is the execution bridge used by the Tool Manager to perform real host operations. This does not transfer installation ownership to individual Engineers or make the adapter a separate manager.

## One shared, flat Tools directory

`Tools/` is the only shared directory for centrally managed tools. Every tool belongs directly inside `Tools/`; do not create Engineer-, role-, domain-, or category-specific subdirectories. All 25 Engineers access the same tools library. The Tool Manager registry and runtime policy control access, not folder structure.

- `Tools/catalog.json` is a flat catalog; it must not introduce category folders.
- Tool Manager owns discovery, deduplication, installation, updates, usage records, verification, and safe cleanup.
- The host adapter must install or expose managed tools in the shared `Tools/` location when the host and package support it, and report the actual installed state.
- Do not commit platform-specific binaries, virtual environments, caches, or downloaded installers to Git. The tracked directory contains portable manifests/wrappers; host-installed packages and binaries are provisioned at runtime.
- A catalog entry or directory presence is not proof that a tool is installed. Only live host inventory and a successful verification establish installation.

## Strict file placement

All Tool Manager code, configuration, manifests, registries, logs, test scripts, test data, reports, and generated artifacts must remain inside `Intelligent System/Tool Manager/`.

- Managed tool files must remain directly inside the flat `Tools/` directory; do not create nested folders there.
- Never create Tool Manager or test files in the repository root.
- Use explicit, validated paths for every file write. Never let the current working directory or an implicit relative path choose an output location.
- Temporary files and caches must use designated locations under `Intelligent System/`; do not place them in the repository root.
- Do not silently delete unexpected files. Verify ownership and dependencies before cleanup.

## Lifecycle

- Discover and deduplicate tools by name and version.
- Track successful installations, Engineer requests, successful usage, last-used time, scope, and dependencies.
- Automatically promote a tool to permanent after 5 successful uses across at least 2 distinct Engineers or projects (configurable by policy). Permanent/core tools are protected from automatic cleanup.
- Check installed inventory and updates through adapter capabilities.
- Manage compatible updates, verification, rollback readiness, cleanup plans, and improvement proposals centrally.
- Maintain and improve the Tool Manager itself through the governed project workflow: propose changes, have the IDE Agent implement them, run both QA stages, and adopt only verified changes. The manager must not silently rewrite or self-deploy its own code.

## Retention

- Every non-permanent tool has the same inactivity limit: 30 days, regardless of whether it was temporary, standard, or shared.
- If a non-permanent tool has no successful recorded use for 30 days, it becomes a cleanup candidate.
- Five successful recorded uses plus reuse across at least 2 distinct Engineers or projects automatically promote a tool to permanent. Installation/reinstallation count alone never promotes it; missing context metadata means it stays non-permanent.
- Core/permanent tools are never automatically removed.
- Active dependents or missing activity timestamps protect a tool.

Age alone never authorizes deletion. Cleanup is dry-run by default. Actual removal requires a live installed-tool inventory, an explicit dependency-safety result, an uninstall adapter, confirmed rollback readiness, and policy authorization. User/system-wide removal requires explicit approval. A tool still required by any Engineer must be represented as an active dependency and is protected.

## Updates and verification

- Engineers may directly request a tool installation or update through the Tool Manager interface as part of their authorized task.
- Tool Manager checks current version and compatibility, performs the update through the host adapter, preserves rollback where supported, and records the outcome.
- After installation or update, Tool Manager requires `list_installed_tools` and an exact name/version match in live host inventory before reporting success or marking the registry entry verified. If available, `verify_tool` must also return a successful health result. Missing inventory, mismatched versions, failed health checks, or adapter errors must remain blocked/verification-failed and must not be recorded as installed/verified.
- If a required adapter capability is unavailable, return `NOT_AVAILABLE` or a clear blocked result; never infer success from configuration, registry entries, or folder presence.
- Successful updates must be followed by relevant regression checks before continued use where compatibility risk exists.

## Adapter contract

Required for a successful install/update verification: `list_installed_tools`. Optional capabilities: `verify_tool` (live health check), `check_tool_dependencies`, `check_tool_updates`, `update_tool`, `uninstall_tool`, and `get_tool_storage`. Existing `discover_tools` and `install_tool` remain supported. The adapter must resolve the shared Tools directory as the install/exposure destination when the host supports it. Capability presence is not proof of a successful live operation; unavailable features must be reported as `NOT_AVAILABLE`.

## Tests

Run from repository root:
`python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v`

Test scripts, test data, reports, logs, and temporary outputs must be stored under `Intelligent System/`, never in the repository root.
