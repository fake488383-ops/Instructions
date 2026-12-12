# QA Tool Inventory and Lifecycle Policy

## Inventory management
There is no fixed numerical ceiling for managed QA tools. Keep the inventory as small as practical while meeting verified project needs. Track distinct package/tool identities consistently, including package name, ecosystem, version, purpose, owner, install scope, dependencies and usage.

## Ownership
Only tools installed and registered by QA Tool Manager are eligible for automatic removal. Existing user tools, project dependencies, shared runtimes and other agent tools are not owned by QA.

## Install/update
- Reuse before install.
- Trusted official package sources only.
- Prefer project-local/isolated environment.
- Record package identity, version, source, install date, purpose, scope, dependencies, last used, owner and pinned/core state.
- Do not silently upgrade project dependencies or alter lockfiles outside task scope.

## Cleanup
- Review when a required capability is missing, a managed tool becomes obsolete/unused, or inventory health, resource use or dependency risk indicates cleanup is warranted.
- Check active task, pinned/core status, reverse dependencies and shared usage first.
- Remove least-recently-used eligible managed tool first.
- If ownership or dependency safety is uncertain, do not uninstall; report BLOCKED and request direction.
- Never delete project source files, user-installed tools, shared runtimes, other-agent tools or active dependencies.
- Log every install/update/uninstall with reason and outcome.

## Permissions
Routine task-scoped tool lifecycle actions may proceed within existing approval policy. Admin/elevated privileges, system-wide changes, firewall/security changes, secrets, paid services, production data or cleanup outside owned inventory require user approval.


## Core vs adaptive lifecycle
- Classify tools as CORE, ADAPTIVE, TEMPORARY or PROTECTED.
- CORE tools are repeatedly used, healthy and compatible; pinned/core tools are never automatically evicted.
- ADAPTIVE tools are task-scoped and may become cleanup candidates after 45 days without verified use.
- TEMPORARY tools are eligible only after their task closes and evidence is preserved.
- PROTECTED includes project dependencies, shared runtimes, user tools, other-agent tools, active tools and uncertain ownership/dependencies.
- Record real invocations, usage count, last-used timestamp, task/test references and lifecycle decisions. Installation does not count as usage.

## Safe cleanup gate
All ownership, inactivity, task-closure, process, reverse-dependency, package-manager target and evidence-retention checks must pass. Unknown means skip/BLOCKED. Never force uninstall or remove project/user files.

## Self-improvement and scheduling
Reconcile inventory when tools are added, updated, used or removed; run deeper review when inventory health, resource use or dependency risk warrants it. Evaluate reliability, test coverage, execution time and maintenance cost—not frequency alone. Propose changes with evidence and rollback path. Never interrupt active tasks.

## Artifact retention
- Ephemeral QA scratch/cache/temp data: eligible 24 hours after task closure, only inside an allow-listed QA temp root.
- Operational logs: 30 days after task closure unless an open defect/investigation needs them.
- Final reports, test evidence, screenshots needed for reproduction and lifecycle audit: retain indefinitely by default.
- Project/user data and shared dependencies: never remove through QA cleanup.
- Generate a dry-run deletion manifest and validate resolved paths before any future deletion adapter is enabled.

The lifecycle Python module currently records usage and produces dry-run recommendations only. Real package install/uninstall and scheduled artifact deletion require separately tested local runtime adapters; do not report those actions as implemented until verified.
