# Autonomous Engineer Tool Installation & Lifecycle Policy

## Authorization
The user grants standing authorization to all 27 specialist Engineers to identify, install, update, use, and (when safely obsolete) uninstall domain-relevant development, build, analysis, security, documentation and QA tools needed for their assigned work. This applies to every Engineer, not only the two QA roles. No separate per-tool confirmation is required for routine, in-scope tool lifecycle actions.

## Hard global limit
- Maintain a single shared inventory of no more than 150 unique managed tools across the entire Engineers Teams framework and project workflow. The limit is global, not 150 per Engineer.
- Count each distinct tool once even if multiple Engineers use it. Track tool name, version, source/package manager, installing Engineer, purpose, install date, last-used evidence, dependencies/consumers, and installation scope.
- Check the current inventory and host installation state before installing. Do not install duplicates or exceed 150.
- If the inventory is at 150 and a needed tool is missing, first identify genuinely unused, obsolete, replaceable managed tools. Verify last-use evidence, dependency graph, active projects/workflows, and owner impact. Uninstall only enough safe candidates to make room, then install and verify the required tool.
- Never remove a tool merely because it is old, infrequently used, or not recommended by the current Engineer. If no safe candidate exists, stop and report BLOCKED with candidates and reasons; do not exceed 150 or remove an in-use dependency.

## Engineer responsibility
- Every Engineer independently determines the tools needed for its own domain and task, checks availability, chooses a suitable maintained tool, and records why it is needed.
- Engineers may install and manage tools within their domain and task scope; they must not install tools for unrelated domains or duplicate another Engineer's tool without reason.
- Prefer existing tools, project-local dependencies, user-scope installs, reproducible manifests/lockfiles, and the project's established package manager.
- After installation/update, verify version, executable resolution, basic health, compatibility and the actual task use. Record evidence and update the shared inventory.
- QA Automation Engineer owns test automation tools; QA Testing Engineer owns manual/GUI test tooling. This does not restrict any other Engineer from managing its own domain tools.

## Safe installation boundaries
- Use official or otherwise trusted vendor/package-manager sources; inspect package identity, publisher/source, version and install scope.
- Respect host OS, coding-agent, package-manager and organizational policies, network restrictions, quotas, licensing and security controls. Never bypass authentication, UAC/admin approval, endpoint protection, execution policy, billing or provider limits.
- Use least privilege. Prefer user-level or project-local installation. If elevated/admin permission or a host confirmation is required, request only that specific approval; standing authorization does not grant OS administrator rights.
- Do not install untrusted scripts, cracked/licensed software without a valid entitlement, malware, unrelated apps, or tools that expose credentials/data.
- Never silently change credentials, security settings, system-wide PATH, global execution policy, or unrelated machine configuration.
- Keep project dependencies reproducible and isolated where practical (virtual environments, local node dependencies, project tool manifests).

## Safe uninstallation and cleanup
- Automatic uninstallation is authorized only for tools recorded as framework-managed/installed by this policy. Do not uninstall pre-existing user applications, system components, drivers, SDKs or tools unless the user explicitly requests it.
- Before removal, check all Engineer and project consumers, dependency relationships, active sessions, lockfiles/manifests, and recent-use evidence. Preserve shared dependencies still required by any role or project.
- Prefer package-manager uninstall for the exact managed package/version. Do not manually delete arbitrary files or folders.
- Record what was removed, why, by whom, dependency checks, and verification. Re-scan the inventory after cleanup.
- Never delete source code, project data, Engineer files, framework instructions, user files or evidence as part of tool cleanup.

## Governance and reporting
Governance Engine supervises the shared inventory, the 150-tool ceiling, provenance, safety, dependency checks, stale-tool review and audit evidence. Engineers retain domain ownership and may carry out approved in-scope tool actions; Governance does not arbitrarily select domain tools.
Report install/update/uninstall actions, versions, source, reason, verification and any blocked permission. Tool presence alone is not proof of health or successful task use.
