# Intelligent Engine

System-wide operating instructions and roadmap are maintained in `../README.md`. Read that guide and the relevant component instructions before operating the Engine. This README documents Engine-specific runtime behavior and implementation boundaries.

The **Intelligent Engine is the one and only system-level Engine**. It coordinates task intake, self-evaluation, system-wide evaluation, planning, the canonical 25-Engineer workflow, execution, evidence validation, QA, monitoring, recovery, knowledge, and controlled improvement.

These are internal capabilities/modules of the same Engine. Do not create a separate Autonomous Evolution Engine, Monitoring Engine, Evaluation Engine, or competing coordinator. Add or reorganize internal modules only when the existing architecture needs them.

## Self-evaluation and autonomous improvement

When the connected AgentGateway exposes `evaluate_system(workspace, scope=...)`, every normal Engine task begins with a structured inspection of the entire Intelligent System, explicitly including the Intelligent Engine itself. The Engine validates the inspection report, records evidence, and includes discovered findings in the work context so all 25 Engineers can assess their own domains and implement relevant improvements through the normal workflow.

Use `IntelligentEngine.evaluate_and_improve(workspace, gateway)` to initiate a dedicated full-system maintenance cycle. It uses this same Engine, the same 25 Engineers in canonical order, and the same two final QA stages.

The AgentGateway/IDE Agent performs actual repository and host operations. The Engine validates reports and orchestrates work; it is not itself an LLM or an unrestricted filesystem process. If the gateway lacks `evaluate_system`, the Engine records self-evaluation as unavailable rather than claiming it happened. A live adapter must implement this method for automatic workspace evaluation to operate.

## Core responsibilities

- **Self-check:** inspect the Engine itself as part of every full-system evaluation.
- **System-check:** inspect architecture, files, modules, Engineers, permissions, tools, workflows, tests, and operational gaps.
- **Decision-making:** route evidence-backed findings to the responsible Engineers; each Engineer decides whether action or justified `NO_CHANGE` is appropriate.
- **Self-improvement:** coordinate implementation through the existing 25-Engineer workflow, not through a second Engine.
- **Self-healing:** coordinate repair and retesting through the owning Engineer and QA workflow; never report recovery without evidence.
- **Continuous improvement:** run evaluation automatically at task intake when the gateway supports it, and on demand through `evaluate_and_improve`. A background schedule requires an actual host scheduler; it is not implied by this package.

## Canonical workflow

All 25 Engineers assess in the fixed canonical order. The coordinator creates a dependency-aware plan, executes work through the AgentGateway, validates execution evidence, then runs QA Automation Engineer followed by QA Testing Engineer. No Engineer may be skipped or reordered. Both QA stages must pass with evidence for the task to pass.

## Mandatory file and artifact placement

All Intelligent System files and generated artifacts must stay under `Intelligent System/`. Never create testing or runtime files in the repository root.

- Shared framework-level tests, test data, reports, logs, screenshots, recordings, and temporary artifacts belong under `Intelligent System/Engineer Team/<Engineer Name>/`.
- Engineer-owned scripts, tests, configurations, reports, and evidence belong inside that Engineer's own directory under `Intelligent System/Engineer Team/<Engineer Name>/`.
- Tool Manager-managed tool files belong directly inside its shared flat `Intelligent System/Tool Manager/Tools/` directory; do not create subdirectories there.
- Every file-writing operation must use an explicitly validated destination inside the correct owner directory. Never rely on `Path.cwd()`, an implicit relative path, or the process working directory as an output destination.
- Test commands may be launched from the repository root when necessary, but every generated output path must still point inside `Intelligent System/`.
- Configure temporary directories and test-runner output locations explicitly. Clean up only known temporary artifacts safely.
- Include a root-cleanliness check in verification. Do not silently delete unexpected root files; report their paths and handle them through safe, owner-aware cleanup.

## Readiness-first operation

When the user says Follow AGENTS.md, the IDE AI Agent enters readiness-only mode and must not begin product development until the report returns READY_FOR_DEVELOPMENT. The MCP audit verifies local files and tests; live IDE Agent, AgentGateway, Engineer activation, desktop UI, and external integrations require actual host-side evidence.

A readiness audit is not a substitute for application QA. If an existing runnable application is clearly part of the inspected workspace, QA Testing Engineer may perform a non-destructive launch/smoke check without changing product features. If no runnable application exists, record discovery evidence and APPLICATION_NOT_PRESENT; do not invent an artifact or claim launch success.

## Central Autonomous Tool Lifecycle

All 25 Engineers use Intelligent System/Tool Manager/ as their shared entry point. Engineers choose their domain tools; the manager handles shared discovery, deduplication, usage records, retention, update checks, and cleanup planning.

Core/pinned tools are protected permanently. Every non-permanent tool becomes a cleanup candidate after 30 inactive days. A tool is automatically promoted to permanent only after 5 successful recorded uses across at least 2 distinct Engineers or projects; installation count alone is not enough. Cleanup is dry-run by default and must check active dependencies, scope, authorization, and rollback before removal. Binaries and virtual environments stay in managed runtime/project environments, not Git.

Tool Manager improvements are coordinated by this single Engine through the responsible Engineers and QA; no component silently deploys unverified self-modifications.

## QA ownership and evidence

- QA Automation Engineer independently runs relevant real automated checks and records exact commands, exit codes, counts, tool versions, failures, and artifact locations.
- QA Testing Engineer independently discovers and launches the actual changed application artifact, exercises relevant real UI/user workflows, and records artifact identity, launch/process status, observed behavior, defects, and evidence.
- QA-owned scripts, test configurations, and Engineer-specific evidence remain in the respective QA Engineer's folder. QA Automation Engineer and QA Testing Engineer manage their QA assets in their respective Engineer folders.
- A successful process start alone is not proof of functional/UI success. If desktop access or an expected artifact is unavailable, report BLOCKED and the precise reason. Use NOT_APPLICABLE only with evidence that the task has no relevant runnable application.
- The coordinator must not mark QA complete while either required QA stage is FAIL or BLOCKED. Failures return to the owning Engineer for repair and retest.

## Execution boundary

The Engine coordinates; the connected IDE AI Agent supplies reasoning and host tool execution through an AgentGateway. Host adapters enforce real workspace, credential, security, and approval boundaries. Documentation or a gateway method contract does not prove that a live adapter implements it.

## Runtime

Python 3.10+, standard library only.

Run unit tests from repository root:
`python -m unittest discover -s "Intelligent System/Intelligent Engine/tests" -v`

Test output and generated artifacts must still be explicitly directed under `Intelligent System/`.
