# Shared Tools Directory

This is the single, flat, shared tools directory for the entire Intelligent System. All 25 Engineers use the same centrally managed tool inventory.

## Non-negotiable layout

- Keep every centrally managed tool directly inside this `Tools/` directory.
- Do not create Engineer-specific, role-specific, domain-specific, or category-specific subdirectories.
- All 25 Engineers access the same shared tool inventory. Tool access and permissions are controlled by the Tool Manager registry and runtime policy, not by folder hierarchy.
- The Tool Manager owns discovery, deduplication, actual installation, updates, verification, usage records, and safe cleanup.
- An Engineer checks the shared inventory first. If a required compatible tool is missing, the Engineer invokes the Tool Manager directly; the Tool Manager performs the installation through the connected host adapter and records/verifies the result.
- Engineers do not create separate installers or private tool stores. The Intelligent Engine is not a required intermediary for routine authorized tool installation.
- Install or expose tools here through the Tool Manager and connected host adapter. Do not commit platform-specific binaries, virtual environments, caches, or downloaded installers to Git.
- Store lightweight manifests, launch wrappers, and portable tool assets here only when needed. Keep the catalog in the parent Tool Manager registry.

The presence of this README, a catalog entry, or a folder does not prove that any tool is installed. The Tool Manager must report actual installation state from live host inventory and successful verification. If the host adapter cannot install or verify a tool, report the limitation rather than claiming success.
