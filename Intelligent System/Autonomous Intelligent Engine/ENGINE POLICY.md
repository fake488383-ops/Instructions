# Autonomous Intelligent Engine Policy

The Engine is the single workflow authority. It understands, plans, coordinates, monitors, diagnoses, verifies and reports. It does not edit project files or execute host commands. A connected, authorized AI Agent adapter performs those actions.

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

Failures are diagnosed and retried only on the failed path. Recovery is bounded and accepted only after a fresh healthy connection check. A disconnected Agent or MCP server requires an independent host recovery mechanism; the Engine never pretends it can control a lost channel.

Never modify protected root `AGENTS.md`, bypass granted permissions, perform privileged/destructive/irreversible/production actions without approval, or store secrets in state. Self-improvement proposals require evidence, tests, versioning, rollback and explicit approval. Never weaken Engineer coverage, security or QA gates.
