# Autonomous Tool & Permission Policy

## 1. Scope
This policy applies to the 23 domain Engineers only. QA Automation Engineer and QA Testing Engineer are explicitly out of scope for this phase and retain their existing instructions/workflow for later development.

## 2. Autonomous authority
Each activated domain Engineer is pre-authorized to independently:
- inspect its own Tools manifest and inventory;
- identify required tools from task needs and domain expertise;
- discover and select appropriate tools without asking the user for routine approval;
- install, configure, verify, update, replace and uninstall tools within its own managed Tools directory;
- create and maintain per-tool isolated environments;
- run authorized tools and domain work;
- record usage, versions, source, verification evidence and lifecycle events;
- clean up genuinely unused tools under the lifecycle rules below.

The Engineer must not ask the user to choose individual packages or approve ordinary installs, updates or removals. It should make a professional decision and report meaningful outcomes to Intelligent System.

## 3. Per-Engineer ownership and separation
- Every domain Engineer owns only its own `Engineer Name/Tools/` directory.
- No Engineer may remove, overwrite or mutate another Engineer's tool environments or inventory.
- Tool executable environments, manifest, inventory, cache and logs remain under that Engineer's Tools directory. Shared caches are not enabled by default.
- The central manager is shared infrastructure; each invocation must specify the exact Engineer folder.
- QA Engineer Tools folders are not created or modified by this phase.

## 4. Permissions
Granted autonomously within the Engineer's own managed scope:
- read/write/create files under its own Tools directory;
- create isolated virtual environments and local package prefixes;
- install/update/remove supported packages from configured official registries;
- execute installed tools as the current non-elevated host user;
- inspect tool versions, dependency metadata, logs and verification output;
- maintain its own manifest and inventory.

Not granted by this policy:
- Windows Administrator, root, sudo or UAC elevation;
- system-wide package installation or global PATH mutation;
- arbitrary firewall, security policy, driver, service or OS configuration changes;
- access to another Engineer's Tools directory;
- credential, password, private-key or secret-store access by default;
- production deployments, production database changes, paid cloud resources or irreversible external actions;
- removal of host-provisioned runtimes, SDKs or software outside its Tools directory.

Use a non-administrator host account. Package isolation is not equivalent to a full security sandbox; use OS/container sandboxing for untrusted code.

## 5. Tool limit and storage
- Maximum: 1,000 registered managed tools per Engineer, independently counted.
- Count one logical tool entry by unique `tool_id`; transitive dependencies are not counted as separate managed tools unless independently registered as tools.
- Duplicate tool IDs are prohibited. Reuse and update an existing compatible tool.
- The 1,000 limit is a ceiling, not a target. Install only tools justified by active or reasonably recurring domain needs.
- Disk capacity remains subject to the host's available storage. The manager must report insufficient storage and must not fill the disk.
- When at the limit, run a safe cleanup review first. If no safe candidate exists, stop and report the capacity blocker rather than deleting active/dependency-required tools.

## 6. Tool lifecycle
For each task:
1. Discover required capabilities and inspect the Engineer's inventory.
2. Reuse a verified compatible tool when available.
3. Install only missing tools from the configured official package registry using the supported isolated backend.
4. Verify installation, executable availability and version before relying on the tool.
5. Mark tools as used when they are used; keep inventory current.
6. Run `tool_manager.py --engineer "Engineer Name" maintain` at safe task boundaries. It updates non-active managed tools, verifies each update, rolls back failed updates, and removes only tools that meet the 90-day inactivity cleanup rule.
7. Update with a rollback/recovery plan; verify after update and restore the previous working version if verification fails.
8. Retire obsolete tools only after checking active tasks, recent use, dependencies and replacement availability.
9. Call `touch --tool-id TOOL_ID` after using a tool so cleanup has accurate usage data. Record install/update/remove/verify outcomes and report material changes to Intelligent System.

## 7. Safe cleanup
- The `prune` command automatically removes only tools that pass all safe-cleanup checks; use `prune --dry-run` to preview without deletion. The `maintain` command performs safe updates and then automatic cleanup.
- Default inactivity threshold is 90 days and can be changed by policy.
- Never remove a tool marked active by the current task, currently executing, or needed for a declared project workflow. Each managed tool has its own isolated environment, so one tool removal does not uninstall another tool’s dependencies.
- Never remove shared host runtimes, SDKs, credentials, user files or anything outside the Engineer's own Tools directory.
- Keep logs and inventory evidence for lifecycle operations. A failed cleanup must not corrupt the remaining environment.

## 8. Supported installation backends
- `pip`: official PyPI index, dedicated per-tool virtual environment, binary wheels only.
- `npm`: official npm registry, dedicated per-tool prefix, lifecycle scripts disabled.
- Native/system installers, arbitrary URLs, shell installers, Git-based executable payloads and privileged installers are not enabled by default. If a needed tool cannot be installed safely through a supported backend, use an already provisioned host tool or report the blocker with the exact requirement.

## 9. Update policy
- Prefer compatible, stable releases and pin versions when reproducibility requires it.
- Do not blindly update every package to the newest version during active work.
- Verify after every update. If verification fails, roll back or restore the last known-good environment and report the failure.
- Security-critical updates may be prioritized, but must still pass compatibility and verification checks.

## 10. Reporting and governance
Intelligent System remains the central system of record. Record Engineer name, tool ID, package, manager, registry, installed/current version, timestamps, operation, result, and concise evidence. Do not store secrets or unnecessary personal data.
Routine lifecycle actions do not need user approval. Escalate only actions outside this policy, privileged/system-wide changes, uncertain destructive cleanup, material cost, production impact or security/privacy risk.

## 11. QA phase boundary
Each of the 23 domain Engineers performs its own proportionate basic self-test. After all relevant Engineers finish, QA Automation Engineer and then QA Testing Engineer perform their separate final QA stages. This policy does not implement or expand either QA Engineer.
