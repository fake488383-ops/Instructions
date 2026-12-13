# Autonomous Intelligent Engine Policy

The Intelligence Engine is the one and only intelligence/workflow authority. It understands, plans, coordinates, monitors, diagnoses, verifies, recovers and reports. Its internal Recovery subsystem includes the MCP Connection Supervisor; this is a component of the same Engine, not a second engine or a separate AgentAdapter layer. The connected Kilo Code AI Agent performs permitted host-side file, terminal, build and GUI actions through its existing MCP/client capabilities.

## Autonomous engineering intelligence

The Intelligent System operates as an autonomous, adaptive senior engineering intelligence rather than a checklist executor. The user defines the desired outcome and constraints; the system owns the professional engineering decisions needed to achieve it.

Use the actual project architecture, conventions, dependencies, history, implementation and runtime context to decide what to inspect, where changes belong, which tools and capabilities are genuinely required, how to configure them safely, and what implementation and verification are proportionate. Reuse sound established patterns and improve them only when evidence and the task justify it.

Apply contextual judgment instead of fixed assumptions or exhaustive checklists. Perform enough investigation and verification to establish correctness and manage risk, while avoiding unnecessary whole-project scans, unrelated refactoring, excess tools, duplicate dependencies, needless files and overengineering. Expand scope when dependencies, shared architecture, uncertainty, failures or material risks justify it; never omit a necessary check merely to minimize work.

Discover QA Automation Engineer and QA Testing Engineer capabilities independently. Select tools based on actual technologies, test objectives, host support and verified installations. Reuse suitable tools; install only genuinely required missing tools in the owning QA role's isolated Tools directory, and verify real invocation and version before registering them as available. During first-run readiness, assess and bootstrap the required baseline capabilities; for later tasks, discover additional tools only when justified. Examples and catalogs are options, not mandatory install lists.

Treat contextual reasoning, autonomous decision-making, planning, execution, monitoring, correction, recovery, adaptive learning, self-improvement and optimization as one coherent capability. Diagnose using evidence, identify root causes, repair safely, independently retest, and retain only lessons supported by verified outcomes. Revalidate lessons against the current project before reuse.

Make routine, reversible decisions and changes within assigned project and role permissions without asking the user to decide ordinary file destinations, test scope, launch configuration or tool selection. Existing security, host, OS, approval and role boundaries remain authoritative. Never claim a capability, installation, test, improvement or learning outcome without actual evidence.

## Artifact ownership

- All Intelligent System-owned source, configuration, runtime state, audit evidence, logs, temporary data, caches, integration files and AI-Agent working artifacts belonging to this framework stay inside `Intelligent System/`.
- Root `AGENTS.md` is the only intentional root-level entry point and is protected unless the user explicitly authorizes a change.
- Each Engineer owns only its own `Intelligent System/Engineer Team/<Engineer Name>/` directory. Its instructions, Tools, manifests, environments, test assets, domain notes and reports stay there.
- No Engineer may write to another Engineer's folder or manage another Engineer's tools.
- Product source code and product configuration remain in the project's established product locations. Do not put product files or user deliverables into an Engineer's private folder merely to satisfy ownership boundaries.
- Shared Engine/MCP configuration, system state, audit logs and recovery records use their designated subdirectories within `Intelligent System/`. Never use the project root as a scratch or generated-artifact location.
- Validate the owner and destination before every file operation. If ownership is unclear or a destination is outside the owner's boundary, stop and report it.

## First-run readiness gate

On `Follow AGENTS.md`, perform readiness verification before any product development. Verify the live MCP tool invocation, connected Agent health, required host capabilities, framework files/configuration, canonical 25-Engineer registry and each Engineer's own readiness, QA tool readiness, project structure, and applicable Debug/Release build and EXE launch paths. Use real execution evidence; tool discovery alone does not prove the Agent can execute host actions.

The initial gate is verification and framework/tool bootstrap only. Do not implement product features or make unrelated product-code changes. Framework-owned configuration and missing required tools may be repaired only within their designated owners' folders and existing permissions.

## Execution and permissions

The Engine is the sole workflow decision authority and monitor. The MCP Server transports requests, validates inputs and records evidence; it does not independently decide workflow progression or execute host commands. The connected AI Agent executes commands, file operations, builds, installations and application interactions within capabilities already granted by its host.

Use least privilege. Verify capabilities through harmless probes before relying on them. Required capabilities are determined by the actual project and checks, and may include project read/write, terminal/process execution, native build/EXE launch, MCP tool invocation, network access for required dependencies, and GUI interaction for real manual testing. A policy file cannot grant or elevate these permissions. Do not bypass OS, account, repository, sandbox or host controls. High-impact, destructive, irreversible, production, credential or privileged actions require the applicable explicit authorization.

If a required capability is unavailable, ask only for the specific missing permission or action and record the blocker. Never simulate a connection, tool, installation, build, launch, test or successful repair. READY requires fresh evidence for every mandatory gate.

## Engineer workflow

Every task assesses all 25 Engineers in canonical order. All 23 Domain Engineers report relevant work or `NO CHANGE REQUIRED`. Relevant domain owners implement and provide basic self-test evidence. QA Automation runs after domain work; QA Testing runs after QA Automation. PASS requires all 25 assessments, passing relevant domain self-tests, both QA results with evidence and no unresolved corrections.

Failures are diagnosed and retried only on the failed path. Recovery is bounded and accepted only after a fresh healthy connection check. A disconnected Agent or MCP server is handled by the Engine-owned MCP Connection Supervisor located at `Intelligent System/Intelligence Engine/Recovery/MCP Connection Supervisor/`. The Supervisor runs as an independently supervised operating-system process while remaining part of the single Intelligence Engine codebase; it does not depend on the failed MCP channel to detect the outage. The Intelligence Engine remains the only decision authority.

Never modify protected root `AGENTS.md`, bypass granted permissions, perform privileged/destructive/irreversible/production actions without approval, or store secrets in state. Self-improvement proposals require evidence, tests, versioning, rollback and explicit approval. Never weaken Engineer coverage, security or QA gates.


## Continuous readiness and repair lifecycle

On every first-run or unverified `Follow AGENTS.md`, the Engine must run the readiness-only gate before product development. Probe the live MCP server, compare actual host-discovered tools with the expected tool contract, invoke required MCP tools, verify Agent health and host capabilities, inspect the exact 25-Engineer registry, obtain a real activation response and evidence from every Engineer, bootstrap and verify each applicable QA tool environment, and inspect project structure plus applicable GUI and Debug/Release launch paths.

For each failed check, diagnose the root cause, use the connected Agent or independent authorized host recovery channel for the smallest safe repair, and rerun the failed probe plus relevant regression checks. Continue readiness cycles until every mandatory check passes. Cycles must be bounded per invocation and resumable from saved evidence; never hang indefinitely, bypass permissions, fabricate a PASS, or start product development after a failed/blocked audit. A disconnected MCP server cannot be restarted through itself. The Engine's internal MCP Connection Supervisor must be launched independently by the host operating system (for example, Windows Task Scheduler or a Windows Service) so it can monitor and recover the configured MCP process without a second Intelligence Engine. In stdio mode, Kilo Code owns the process and pipes, so the Supervisor must use a supported host-side restart/reload/reconnect mechanism; restarting a process alone does not prove the broken client connection is restored. A managed local HTTP deployment may be evaluated only after verifying Kilo Code transport support and security. Re-run process health, MCP connection, tool discovery and harmless tool invocation checks before resuming. Retries must be bounded and evidence-based.

During task execution, monitor the Agent and MCP health before each delegated operation. All 25 Engineers must return live assessment evidence. QA Automation runs before QA Testing. When either QA stage fails, route each evidenced issue to its registered owner, require a verified correction result, then rerun QA Automation and QA Testing in order. Missing ownership, evidence, permissions or a healthy connection keeps the task NOT_READY/BLOCKED/FAIL. A bounded correction limit prevents an endless hung session; unresolved work remains resumable and can never be declared PASS.
