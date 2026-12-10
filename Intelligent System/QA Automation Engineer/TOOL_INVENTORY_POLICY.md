# QA Tool Inventory and Lifecycle Policy

## Inventory ceiling
Maximum 500 distinct managed QA tool packages. This is a hard ceiling, not a target. Count distinct managed package/tool identities, not every dependency file or test case. Define counting identity consistently and record package name, ecosystem and version.

## Ownership
Only tools installed and registered by QA Tool Manager are eligible for automatic removal. Existing user tools, project dependencies, shared runtimes and other agent tools are not owned by QA.

## Install/update
- Reuse before install.
- Trusted official package sources only.
- Prefer project-local/isolated environment.
- Record package identity, version, source, install date, purpose, scope, dependencies, last used, owner and pinned/core state.
- Do not silently upgrade project dependencies or alter lockfiles outside task scope.

## Cleanup
- Trigger only when a required install would exceed capacity or a managed tool is obsolete/unused.
- Check active task, pinned/core status, reverse dependencies and shared usage first.
- Remove least-recently-used eligible managed tool first.
- If ownership or dependency safety is uncertain, do not uninstall; report BLOCKED and request direction.
- Never delete project source files, user-installed tools, shared runtimes, other-agent tools or active dependencies.
- Log every install/update/uninstall with reason and outcome.

## Permissions
Routine task-scoped tool lifecycle actions may proceed within existing approval policy. Admin/elevated privileges, system-wide changes, firewall/security changes, secrets, paid services, production data or cleanup outside owned inventory require user approval.
