# Shared Tools Directory

This is the single, flat, shared tools directory for the entire Intelligent System.

## Non-negotiable layout

- Keep every centrally managed tool directly inside this `Tools/` directory.
- Do not create Engineer-specific, role-specific, domain-specific, or category-specific subdirectories.
- All 25 Engineers access the same shared tool inventory. Tool access and permissions are controlled by the Tool Manager registry and runtime policy, not by folder hierarchy.
- The Tool Manager owns discovery, deduplication, installation, updates, usage records, verification, and safe cleanup.
- Install or expose tools here through the connected host adapter. Do not commit platform-specific binaries, virtual environments, caches, or downloaded installers to Git.
- Store lightweight manifests, launch wrappers, and portable tool assets here only when needed. Keep the catalog in the parent Tool Manager registry.

The presence of this README proves the directory exists; it does not claim that any tool is installed. The manager must report actual installation state from the live host inventory.
