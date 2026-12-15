# Tool Manager

Centralized shared tool storage and lifecycle owner for all 25 Engineers.

## Ownership

Tool Manager is the only component authorized to install, update, store, register, move, or uninstall managed tools. Engineers discover tools, explain their domain need, request them, and use authorized shared installations. Intelligent Engine coordinates requests and enforces policy; MCP Server remains only the connection gateway.

## Layout

- `Tools/<Domain or shared category>/`: centralized managed tool locations. QA baseline references are documented under `Tools/QA Automation/` and `Tools/QA Testing/`.
- `Registry/`: canonical tool inventory, versions, install scope/path, supported domains, dependencies, permissions, last-used timestamp, verification evidence, and status.
- `Installation/`: Tool Manager installation/update/uninstall workflow metadata and safe staging. Do not commit installers, binaries, caches, virtual environments, or generated runtime payloads.
- `Configuration/`: managed tool configuration templates and non-secret settings.

## Rules

1. Check host and Tool Manager installations for a compatible version before installing; reuse rather than duplicate.
2. All Engineer tool requests route to Tool Manager. Engineers never independently install, update, move, or delete managed tools.
3. Tool Manager validates domain relevance, compatibility, security, licensing, dependencies, host constraints, and whether the installation can be shared.
4. Use shared installations and least-privilege access. A tool may be exposed to multiple Engineers only when their domain permissions allow it.
5. Paid subscriptions, license purchases, credentials, and high-risk/system-wide changes require Owner approval unless already explicitly authorized.
6. Some desktop apps require host-level installation. Tool Manager still owns their registry entry, version/verification evidence, configuration ownership, and uninstall decision; do not pretend such apps are portable folder installs.
7. Every install/update/remove operation records actor/requesting Engineer, tool/version, action, timestamp, scope/path, result, and verification evidence.
8. Deletion is centralized: only Tool Manager may remove a managed tool. Check active tasks, consumers, dependencies, mandatory QA baseline, and rollback requirements first. A 30-day unused tool is only a cleanup candidate, never an automatic deletion trigger by itself.
9. Secrets, private user data, installers, binaries, caches, virtual environments, recordings, and generated runtime payloads must not be committed to Git. Keep actual runtime-managed payloads in designated local Tool Manager storage and keep only safe source/configuration/metadata in the repository.
10. If the host cannot support a shared folder install, record the actual host installation path and manage it centrally. Never duplicate a tool just to make its folder appear under Tool Manager.

## QA baseline

- QA Automation: pytest; Playwright + Chromium; Node.js + Newman; allure-pytest + Allure Commandline.
- QA Testing: Postman desktop; Fiddler Everywhere; OBS Studio; Chrome or Edge with verified built-in DevTools.
- Robot Framework and Appium remain optional.

Both QA Engineers retain their independent testing responsibilities. Their tool ownership is centralized here; their Engineer folders must not contain a `Tools/` directory.

## Current implementation boundary

This directory and policy establish centralized ownership and storage layout. A live installer/runtime adapter and actual host-side migration must be separately verified before claiming tools have physically moved or automated install/uninstall is operational.
