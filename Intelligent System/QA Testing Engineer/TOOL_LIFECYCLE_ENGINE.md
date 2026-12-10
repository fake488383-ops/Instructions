# QA Testing Engineer — Tool Lifecycle & Self-Management

## Purpose
Manage only the QA Testing Engineer's own isolated manual-testing tools. This lifecycle is independent from QA Automation Engineer's inventory and lifecycle.

## Lifecycle decisions
- Reuse a compatible available tool before installing another.
- Discover and select tools based on the actual task; the examples in other documents are not a mandatory or exhaustive list.
- Keep repeatedly used, healthy tools available as CORE.
- Treat task-specific tools as ADAPTIVE and short-lived tools as TEMPORARY.
- Treat user tools, project dependencies, shared runtimes, other-engineer tools, active tools and uncertain ownership as PROTECTED.

## Usage intelligence
Record package/ecosystem identity, exact version, trusted source, isolated install path, package manager, owner, install/use timestamps, usage count, tasks/tests using it, lifecycle class, pinned/core/active state and dependency references. Count usage only after a real invocation.

## Safe installation
Inspect existing tools, project compatibility, trust, license/cost and isolation support. Install the minimum required capability under `QA Testing Engineer/Tools/<ToolName>/`. Verify the actual installed version and basic invocation before registering it. Never silently modify project dependencies or global/system configuration.

## Safe cleanup
A tool may be considered for cleanup only when it is registered as owned by QA Testing Engineer, not CORE/pinned/active, no active process or test depends on it, reverse dependencies are clear, the task is closed, evidence is retained and the exact isolated uninstall target is verified. Unknown means skip and report BLOCKED. Never use wildcard deletion or force uninstall.

## Capacity
The independent managed inventory ceiling is 500 distinct packages. It is not a target. When full, review safe owned cleanup candidates; never evict protected tools just to make room.

## Self-improvement
Use verified tool reliability, compatibility, coverage contribution, execution time and maintenance cost to recommend improvements. Validate replacements before retiring existing tools and retain a rollback path. Do not weaken governance, security or approval requirements.

## Implementation boundary
The policy and registry define ownership and safe decisions. They do not prove that a package is installed or that real install/uninstall automation works. Record only actions actually executed and verified by the local runtime.
