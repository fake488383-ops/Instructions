# Tool Lifecycle & Self-Improvement Engine

## Purpose
Continuously classify, measure and safely manage QA Automation tools. The goal is a small, reliable permanent core plus task-scoped adaptive tools—not a large inventory. There is no fixed numerical tool-count ceiling; actual need, compatibility, security, resources, ownership and dependency safety govern inventory size.

## Lifecycle classes
1. **CORE** — frequently used, foundational tools explicitly approved by observed usage and compatibility. Keep installed; mark pinned/core and protect from automatic eviction.
2. **ADAPTIVE** — task-specific tools installed for a verified need. Reuse while useful; consider cleanup only after the inactivity window and all safety checks pass.
3. **TEMPORARY** — short-lived tools or isolated environments created for one task. Remove only after the task closes, evidence is preserved, and dependent processes/tests are finished.
4. **PROTECTED** — project dependencies, shared runtimes, user-installed tools, other-agent tools, active-task tools, and anything with uncertain ownership/dependencies. Never auto-remove.

## Usage intelligence
Record for each QA-managed tool: ecosystem/package identity, exact version, source, install scope, owner, first/last install and use timestamps, usage count, tasks/tests using it, duration where available, failure/health observations, lifecycle class, pinned/core/active flags, and dependency references. Update last-used and usage count only after a real invocation; do not infer use from installation.

## Core promotion and demotion
- Promote a tool to CORE only after repeated real use across distinct tasks, successful health checks, project compatibility, and a recorded rationale.
- A user-pinned or explicitly designated core tool remains protected.
- Never demote a pinned tool automatically.
- Demote an automatically promoted core tool only after a review window, no active dependents, a replacement/rollback path, and a recorded decision. Prefer a recommendation/dry-run over silent demotion.

## Install/update decisions
- Inspect project stack, lockfiles, installed packages, tool compatibility, security/trust, license/cost and existing versions first.
- Reuse a compatible installed tool before installing anything.
- Install only the minimum required tool from an official/trusted source into a project-local or isolated environment where possible.
- Do not silently change application dependencies, lockfiles, global packages or system configuration.
- Record install/update intent, exact command/source, result, version and verification evidence. Installation alone is not a test PASS.
- Before installation, reuse a suitable existing tool. Remove only obsolete or unused QA Automation-owned tools after verifying ownership, active tasks and dependency safety; if cleanup safety is uncertain, do not uninstall and report the blocker.

## Automatic cleanup gates
A package is eligible for cleanup only when ALL are true:
- It is explicitly registered as owned by QA Automation Engineer / QA Tool Manager.
- It is ADAPTIVE or TEMPORARY, not pinned or CORE.
- It is outside the active-task protection window and has no running QA process.
- No active test, project dependency, reverse dependency, shared runtime or other tool depends on it.
- It is unused beyond the configured inactivity window, or its temporary task has closed.
- The exact package manager/environment and uninstall target are verified.
- Usage history and required evidence are safely retained.
If any check is unknown, skip removal and report the reason. Never use broad wildcard deletion or force uninstall.

## Artifact and log retention
- Temporary scratch output and disposable caches may have short retention windows, but only inside explicitly owned QA temp directories.
- Routine diagnostic logs may be rotated/expired after the configured retention period once task status is closed and no investigation depends on them.
- Final reports, PASS/FAIL evidence, screenshots needed to reproduce defects, test results, audit trails, install/uninstall history and user-requested deliverables are durable records. Do not delete them merely because they are old.
- Redact secrets before storage; never log credentials or tokens.
- Cleanup must use an allow-listed directory root, resolve paths, reject paths outside that root, and produce a deletion manifest before removal.

## Self-improvement loop
1. Collect real tool usage, test outcomes, duration, reliability and maintenance cost.
2. Compare tools against the same feature/test objective; do not rank tools from raw frequency alone.
3. Identify duplication, flaky tooling, slow suites, unused packages and missing capabilities.
4. Recommend tool/core changes with evidence and expected impact.
5. Apply only policy-authorized low-risk changes; require approval for paid tools, admin/system-wide changes, broad dependency upgrades or uncertain destructive actions.
6. Verify tool health and rerun impacted tests after every lifecycle change.
7. Keep an auditable before/after decision record and rollback path.

## Scheduling
Run a lightweight usage/inventory reconciliation at task start and task close. Run a deeper cleanup review on a configurable schedule (default weekly) and when capacity is needed. Do not interrupt active tasks. Cleanup should be idempotent and safe to rerun.

## Current implementation boundary
The lifecycle policy and usage-decision module are framework resources. Package installation/uninstallation adapters and scheduled Windows execution must be verified in the local runtime before claiming end-to-end automation. Until then, the engine may record usage and produce cleanup recommendations, but must not claim that packages were actually installed or removed.


## Mandatory per-tool installation root
Every QA Automation tool must live under `QA Automation Engineer/Tools/<ToolName>/` with its own isolated environment. Do not install globally, system-wide, in the user profile, in the application dependency environment, or in another engineer's Tools folder. Python venvs and Node package prefixes must be rooted inside the tool's dedicated folder. If isolation is unsupported, stop and report BLOCKED. Record exact install path and package manager in the inventory. Cleanup may target only that verified tool directory after active-use and dependency checks.

## Implemented lifecycle commands
`tool_lifecycle_engine.py` now provides `install`, `update`, `uninstall` and `record-use` operations for Python packages in dedicated virtual environments and npm packages in a dedicated `--prefix` directory. It writes verified ownership/version/path metadata to the QA Automation inventory and appends an audit record. All package paths are restricted to `QA Automation Engineer/Tools/`; global/system installs are not supported. Uninstall refuses unregistered, pinned, core, active, dependent or task-referenced tools. The connected Agent must inspect inventory before install, verify installed versions and test invocation after changes, and only mark tools inactive after confirming no task/process uses them.

Artifact retention scheduling is separate from package lifecycle. Do not claim scheduled artifact deletion is implemented until a real scheduler and safe retention executor are added and tested. Durable evidence and project/user data must remain protected.
