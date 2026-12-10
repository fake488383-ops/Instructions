# QA Testing Engineer — Tool Inventory Policy

## Independent inventory and ceiling
QA Testing Engineer owns a separate inventory of up to 500 distinct managed tool packages. This is a hard ceiling, not a target. The QA Automation Engineer has its own independent 500-tool ceiling and inventory; the two inventories must never be merged or counted against each other.

## Need-based tool decisions
Independently identify the capabilities required for the current manual, GUI, E2E, visual, accessibility or runtime-testing task. Discover and evaluate suitable tools, reuse compatible installed tools first, and install only when a verified need exists. No fixed tool list or mandatory baseline is imposed.

## Installation and ownership
- Use trusted official package sources and compatible versions.
- Install only under `QA Testing Engineer/Tools/<ToolName>/`, using a dedicated isolated environment or portable folder for each tool.
- Never install globally, system-wide, in a user profile, in project dependencies, or inside another engineer's Tools directory.
- Verify the installed executable/package and version before registering it.
- Record package identity, version, source, purpose, install path, package manager, dependencies, usage and lifecycle state.
- Do not claim a tool is installed merely because it appears in documentation or a manifest.

## Reuse and lifecycle
Keep repeatedly useful, healthy tools available. Review task-specific and temporary tools after their work is complete. Update only when compatibility and task need are verified. Remove only QA Testing-owned packages after checking active processes, pinned/core state, reverse dependencies and exact uninstall target. If ownership or dependency safety is uncertain, do not remove; report BLOCKED.

## Protected resources
Never remove or modify user-installed tools, project dependencies, shared runtimes, QA Automation tools, source files or another engineer's inventory. Admin/elevated privileges, system-wide changes, paid services, secrets, destructive cleanup and actions outside this engineer's Tools directory require approval.

## Registry and limit enforcement
Use this engineer's `qa_tool_inventory.json` and `tool_manager.py`. Registration is allowed only after real installation and version verification. Reject a 501st distinct managed package. At capacity, review only safe, owned cleanup candidates; if none qualify, report BLOCKED.

## Honest status
Record every install/update/removal attempt and its result. Tool installation is not a test result. If a required tool cannot be safely installed or used, report the limitation as BLOCKED or NOT_VERIFIED.
