# Intelligent Development Framework — Autonomous Execution Roadmap

## Mission
The framework's canonical display name is **Intelligent Development Framework**. The existing on-disk folder remains `Intelligent System/` for path compatibility; do not rename it or break existing references. When the user says `Follow AGENTS.md`, this document is loaded automatically as the single unified authority and the agent must execute the complete workflow, not merely summarize these instructions. `AGENTS.md` remains the sole user-facing project-root entry point; this file is not a second entry point. This document contains the complete development-framework rules; no separate development-rules file is maintained. Execute the complete framework initialization and requested development task without asking the user to repeat routine setup, connection, Engineer selection, testing, repair, or verification instructions. The `Intelligent System/` folder is contained in the host project root. The root-level `agents.py` is a separate user-facing product AI runtime and is not part of this coding framework. The `AGENTS.md`, `MCP Server/`, `Agent Adapters/`, `Governance Engine/`, `Configuration/`, and `Engineers Teams/` components remain inside `Intelligent System/`. The active `../Development Engineers/` roster is at the repository root, alongside `Intelligent System/`.

## 1. Mandatory startup — do this automatically
0. Preserve the project-root `agents.py`; it belongs to the product's conversational AI runtime, not to this coding-agent framework. Do not overwrite, relocate or create a duplicate.
1. Read this roadmap, `MCP Server/README.md`, `Agent Adapters/README.md`, the Governance Engine contracts and completion gate, `Engineers Teams/README.md`, `../Development Engineers/README.md`, and `../Development Engineers/ORCHESTRATION_CONTRACT.md`, `ENGINEERING_GOVERNANCE.md`, `AGENT_INTEGRATION_CONTRACT.md`, `CONTINUOUS_ENGINEERING_WORKFLOW.md`, and `PROJECT_PROFILE.json`.
2. Inspect the active host's documented MCP support, project root and available native tools. Do not infer capabilities from installed CLI tools.
3. Run the framework bootstrap from the project root:
   `python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .`
4. Bootstrap validates the preserved source roster in `Engineers Teams/`. The active MCP roster is the 14 copied Engineer folders in `../Development Engineers/`; `framework_status` validates that active roster.
5. Connect to the single shared MCP service using the active host's native MCP client. Call `framework_status` and `list_engineers`; verify all 14 active roles in `../Development Engineers/` and the configured framework root.
6. Do not create or configure a separate MCP Server, host-native subagent capability, second server or duplicate connection. Use host-native subagent tools directly when available. If they are unavailable, coordinate role-scoped work in the active Agent session and report that it is not independent subagent execution.
7. Do not begin requested development until local framework gates pass and the MCP tools are verified. Never claim MCP connection or native subagent execution without actual evidence.

## 1.1 Single shared MCP connection
- The only framework connection is `Intelligent System/MCP Server/server.py`, implemented with the official MCP Python SDK and local STDIO transport by default.
- Configure compatible AI Agents as MCP clients using examples in `Agent Adapters/config_templates/`. Reuse the same server implementation and framework root; never create duplicate servers or parallel connection layers.
- Use MCP for shared Engineer discovery, task assessment, task ledger, domain handoffs, verification records and evidence-based completion gates. The ledger is persisted under `MCP Server/.runtime/` and shared by clients on the same machine.
- MCP is a tool-connection and coordination standard, not a universal subagent-dispatch API. Use the active host's documented native subagent tools directly when available. If unavailable, the active Agent performs role-scoped work in its own session and must not fabricate independent sessions or outputs.
- Keep local STDIO as the default. Do not expose an unauthenticated network MCP endpoint. Remote hosting requires secured Streamable HTTP and explicit authentication.
- The MCP service does not run arbitrary shell commands or modify product source files. The active AI Agent remains responsible for implementation, builds, tests and application launch; it records actual results through MCP tools.

## 2. MCP coordination and Engineers Teams
- The shared MCP Server is the single communication connection between the active AI Agent and the framework. Its active 14-role registry is loaded from `../Development Engineers/`; the original `Engineers Teams/` source folder remains preserved.
- Exactly 14 specialist Engineer copies exist in `../Development Engineers/`. Assess all 14 capability profiles for every task. Architecture Engineer opens the workflow, only relevant domain Engineers are selected, then QA Testing Engineer and QA Automation Engineer run in that order.
- Read the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for every activated Engineer. Give each work item one accountable owner, clear scope, dependencies, acceptance criteria and file boundaries.
- Use native host subagents when the host explicitly supports them. Otherwise, the active Agent performs each selected role's bounded work in its own session; never claim that this is an independent subagent session.
- Each Engineer implements only its own domain work, performs its own basic checks, and returns evidence plus a traceable handoff recorded through MCP. The task ledger enforces sequential PASS handoffs: a later Engineer cannot PASS before all earlier assigned Engineers have passed.
- QA Testing Engineer independently verifies product behavior. QA Automation Engineer owns automated tests. Keep Security, UI/UX and Frontend responsibilities separate; QA roles retain independent testing ownership.
- Do not dispatch all 14 for ordinary development tasks. The initial local bootstrap validates the roster; it is not a feature-development assignment.

## 3. Automatic development and quality lifecycle
For the user's requested development task, automatically:
1. Derive scope, acceptance criteria, constraints and affected components from the request and repository.
2. Inspect existing architecture, files, tests, build configurations and Git changes before editing.
3. Evaluate all 14 profiles from `../Development Engineers/`, start with Architecture Engineer, select relevant domain Engineers, and append QA Testing Engineer then QA Automation Engineer. The MCP task ledger enforces this sequence.
4. Implement the requested work without unrelated scope expansion. Keep project source in the project's existing architecture; keep Engineer role files inside `../Development Engineers/` and shared roster/bootstrap resources inside `Engineers Teams/`.
5. Require each Engineer's focused self-check and evidence before allowing the next Engineer handoff. Route cross-domain findings to their actual owner.
6. Always run QA Testing Engineer's independent functional/manual checks, followed by QA Automation Engineer's automated/integration/regression checks and testing report.
7. For application/build changes, discover the actual supported targets and configurations. Build and launch affected Debug/Release or other configured targets; perform real UI/user-journey checks when relevant. Do not assume four configurations or claim an EXE launch without evidence.
8. Route every defect to its domain owner, repair it, and require independent QA retesting. Use a recovery loop rather than stopping after a fixed number of prompts: diagnose the exact failure, try a safe repair, verify it, then select a genuinely different strategy/provider/model/adapter when appropriate. Bound retries per individual strategy to prevent waste, but continue with other safe strategies and persist deferred work when a provider's Retry-After window has not elapsed. Never busy-loop, duplicate a dispatched session, evade quotas, or bypass authentication, billing, permission or security controls. Stop only when no safe supported strategy remains or a user-only prerequisite is required.
9. Run relevant regression checks and the final Governance completion gate. Finish only when acceptance criteria, mandatory tests, ownership handoffs and runtime evidence are satisfied.
10. Produce one concise, task-sized final report only after all applicable acceptance criteria, required tests, defect retests and Governance evidence gates pass. Include actual Engineer contributions, tests, results and runtime/build evidence. Do not issue repeated progress/final reports. If a genuine external blocker prevents completion, report only the exact blocker and minimum required user action; preserve the task as incomplete and resume it when unblocked.

## 4. Self-automation, tool lifecycle and safe recovery

### 4.1 Autonomous Engineer tool installation
- All 14 Engineers have standing user authorization to identify, install, update, use and safely uninstall tools needed for their own domain and assigned task. This applies to every Engineer, not only QA.
- No separate per-tool confirmation is required for routine, in-scope tool actions.
- Maintain one shared global inventory of no more than **150 unique managed tools** across all Engineers and projects using this framework. Count each distinct tool once, even when shared by multiple Engineers.
- Before installing, check whether a suitable tool already exists, whether it is healthy, and whether the inventory has capacity. Prefer existing tools, project-local dependencies, reproducible manifests and least-privilege user-scope installs.
- If the inventory is at 150, review usage evidence, ownership, dependencies and active consumers. Uninstall only obsolete framework-managed tools that are proven safe to remove; then install and verify the required replacement. Never exceed 150.
- Never uninstall pre-existing user applications, Windows/system components, drivers, SDKs or tools unless the user explicitly requests it. Never remove an active dependency or delete project data/source files.
- Use trusted official sources/package managers. Respect licensing, authentication, quotas, UAC/admin prompts, host permissions and security controls. Do not bypass them; request only the specific external approval if genuinely required.
- Record tool name/version/source, installing Engineer, purpose, install date, last-use evidence, dependencies, scope and post-install verification in the shared inventory.
- Follow `Engineers Teams/TOOL_INSTALLATION_POLICY.md`. Governance Engine supervises the 150-tool ceiling, inventory, provenance and safe cleanup; each Engineer retains tool selection and domain ownership.

### 4.2 Framework self-automation and safe recovery
- Automatically detect missing framework files, invalid JSON, stale role indexes, missing host-native subagent capability, failed MCP tool verifications, unavailable dispatch/output retrieval, test failures and incomplete handoffs.
- Automatically repair framework-owned derived state and reversible configuration defects within the authorized framework scope; rerun the affected checks and then the complete quality gate.
- Provider-specific adapters may be created/updated only against documented host APIs and available authorized tools. Never fabricate a provider API or bypass host permission, quota, billing, authentication or rate limits.
- Keep runtime reports, caches and transient logs under `Engineers Teams/.runtime/`; never put operational artifacts in the project root. Preserve source files, Engineer charters, profiles and user evidence.
- Diagnose failures at the exact stage (host detection, adapter discovery/import, authentication, MCP tool verification, dispatch, session polling, output retrieval, MCP operation, test execution or host UI). Record exact errors, provider/version, operation, timestamps, retries and results in the existing Governance runtime/evidence store. A CLI being installed, an adapter file existing, or an import succeeding is not proof of a working connection.
- Report truthful states only: PASS, FAIL, PARTIAL, BLOCKED, NOT RUN, NOT VERIFIED or NOT APPLICABLE.

## 5. Runtime and project architecture
- Follow the existing project architecture and `Engineers Teams/PROJECT_PROFILE.json`.
- For the OMNIXX project: Qt 6 + Qt WebEngine; separate HTML/CSS/JavaScript/TypeScript frontend; C++ application backend; Python for AI/agent intelligence and framework automation; Qt WebChannel only where required.
- Do not use QML, Qt Quick or Qt Widgets as the frontend.
- Preserve root cleanliness. Do not create duplicate framework folders or duplicate index files.

## 6. Completion rule
A single "Follow AGENTS.md" instruction authorizes the agent to perform the complete in-scope initialization, development, testing, safe repair and verification lifecycle. Treat it as an execution request, not a request to summarize the rules. Do not ask for repeated routine instructions or expose internal progress/checklists as repeated reports. Persist and reuse a versioned readiness receipt in the existing Governance evidence location; rerun only checks invalidated by changed fingerprints, stale evidence, failures or provider changes.

A task is complete only when all applicable acceptance criteria pass, required Engineers return real completed outputs, relevant QA passes, changed components/dependencies are retested, and the independent Governance evidence gate passes. A single strategy exhausting its bounded retries does not end the overall recovery loop: try another documented, safe strategy or compatible provider/model, and persist delayed retries until Retry-After expires. Mark BLOCKED only when no safe supported alternative remains or a host-only credential, permission, billing, consent or user decision is required. Never report PASS while any mandatory gate is unresolved. Resume the same task automatically when the blocker clears. Never bypass permissions, authentication, quotas, billing, consent or security controls. Never claim 100% completion without evidence.

The repository includes `Governance Engine/governance_controller.py`, a fail-closed executable completion evaluator integrated into MCP `close_task`. Its unit tests are part of bootstrap and CI. This controller validates recorded handoffs, any supplied native session identifiers, evidence references, required verification gates and acceptance. It does not itself authenticate external sessions or retrieve artifacts; the active host must establish that evidence is genuine and retrievable. Do not claim native subagent execution from MCP connectivity alone.

## 1.2 One-time autonomous MCP setup

Treat the user's instruction to follow the root AGENTS.md as standing authorization to complete the in-scope MCP setup. Do not ask the user to repeat routine setup.

1. Identify the exact active coding-agent host and version from its native runtime context.
2. Inspect the host's documented MCP configuration and existing settings before changing anything.
3. Reuse a healthy framework-local MCP virtual environment and existing server configuration. Otherwise install the declared requirements and merge one MCP Server entry using absolute paths and local STDIO transport.
4. Preserve unrelated host settings and existing MCP servers. Never replace the entire host configuration just to add this service.
5. Reload the host MCP client using supported controls, then call `framework_status` and `list_engineers` and verify the canonical 14-role registry.
6. Do not create a separate Connection Bridge, provider adapter, duplicate server or secondary framework connection.
7. Use host-native subagent tools directly only when the host documents and exposes them. If unavailable, continue with role-scoped work in the active Agent session and disclose the limitation; do not fabricate independent sessions.
8. Respect host authentication, credentials, permissions, quotas, billing, UAC and security controls. Ask only for a genuinely user-only action that cannot be completed through an authorized interface.

This setup is idempotent: reuse a healthy MCP installation and configuration. Once connected and verified, do not recreate the server or add duplicate entries.


## 7. Project Health and Continuous Improvement
- During each task, Governance performs only a lightweight, task-relevant health and self-improvement scan. Run a full project-wide 14-Engineer audit only when the user requests it, an approved schedule triggers it, or a serious cross-project failure/risk justifies it.
- Audit scope may include existing/missing features, bugs, risks, redundant or useless parts, architecture, dependencies, integrations, compatibility, quality, maintenance and runtime behavior. Compare with reliable current external documentation or standards when useful.
- Record only distinct, verified findings. Merge duplicates, omit clean areas, and disclose uninspected or blocked scope. Set audit depth according to task scope, risk and available resources; stop when the agreed scope is adequately covered or a genuine limit is reached.
- Each finding must have a unique sequential ID, an observed state (short finding title and issue description), a target state (short improvement title and description), and an evidence-backed status such as `BUG`, `FIX REQUIRED`, `MISSING`, `IMPROVEMENT`, `USELESS` or `RISK`.
- Keep the audit read-only. Apply only findings explicitly selected by the user, then verify each applied change. Never present a recommendation as implemented.
- Do not generate a separate Project Health Report table during ordinary task completion. Report only task-relevant verified health findings in the Task Final Report's existing Problem and Solution section, unless the user explicitly requests a separate health audit.

## 8. Product AI Runtime Boundary
- The host project root may contain the user-owned `agents.py`. It is separate from `AGENTS.md` and this coding-agent framework. Preserve its location and contents unless the user explicitly requests changes.
- `agents.py` owns the product's interactive AI assistant orchestration, including conversation state, model/provider integration, streaming responses and optional speech input/output, using the application's existing supported bridge.
- `Intelligent System/MCP Server/` is only for coding-agent Engineer discovery, task tracking, handoffs and verification evidence. Never use it as the end-user chatbot or confuse its MCP tools with the product conversation API.
- A product UI button must enter the app's AI conversation flow through the existing application backend/Qt WebChannel boundary. Do not launch a coding agent, expose coding-agent credentials, or expose MCP administration tools to end users.

## 9. Single Source of Development Rules
- This file is the sole authoritative source for the operational roadmap and all detailed development-framework rules.
- The separate development-rules file has been retired; its required rules are consolidated here.
- Add or update all development-framework rules in this file. Do not recreate a duplicate rules file. Root `AGENTS.md` remains authoritative for project-wide entry-point, architecture and Task Final Report requirements.

## 10. Universal AI Development Core

The existing Intelligent System is the single shared development framework for compatible AI coding Agents. Extend this framework in place; do not create a duplicate framework or alter the canonical Engineer folders under Engineers Teams.

### Core components
- **Universal Connection:** The MCP Server is the primary shared connection. Agent Adapters contains documented per-host MCP client configuration templates plus `agentix_cli.py`, an alternate local CLI interface that calls the same core functions and shares the same task ledger and knowledge store. Additional API/native integrations may be added only when implemented and verified; they must not create a duplicate task ledger or second framework service.
- **Intelligence Engine:** Converts requests and canonical Engineer capability profiles into a structured plan, recommended role assignments, work packets, development phases and quality gates. Current planner is deterministic profile matching, not an LLM. The connected Agent must review project context and final Engineer scope.
- **Execution Engine:** Defines role-scoped work packets, allowed work categories, execution ownership and evidence requirements. The connected host Agent performs actual file edits, terminal operations, builds and launches using its own permitted tools.
- **Testing Engine:** Produces task-specific test and QA gates. The connected Agent and QA Engineers execute tests and record actual evidence. A test plan is not a test result.
- **Memory & Knowledge Engine:** Defines trusted project sources and stores verified, non-secret facts with evidence references in a persistent local JSON store; MCP provides lexical search across sessions. Semantic embeddings/vector retrieval and automatic knowledge extraction are not implemented.
- **Governance Engine:** Enforces fail-closed completion, evidence, defects, acceptance and verification requirements. It supervises framework work; it is not a product QA Engineer.
- **MCP Server:** Exposes the shared Engineer registry, planning, execution contracts, quality plans, task ledger, handoffs, evidence and governance completion tools.

### Required autonomous task lifecycle
1. Read project-root AGENTS.md and this roadmap; verify framework status and canonical Engineer registry.
2. Inspect the target project and understand the requested outcome, constraints and acceptance criteria.
3. Call plan_development; inspect full charters for relevant Engineers and confirm the final assignment scope.
4. Create a task record and obtain the execution contract and quality plan.
5. Use host-native independent subagents only when the active Agent has verified that capability. Otherwise coordinate role-scoped Engineer work in the active Agent session using execution_mode same_session.
6. Each assigned Engineer completes its domain work and self-check; QA Testing Engineer performs independent manual verification and QA Automation Engineer owns automated verification.
7. Run applicable tests, builds and application runtime checks through the host Agent's permitted tools. Record only observed results and retrievable evidence.
8. Governance evaluates handoffs, acceptance, required gates, defects and blockers. Return failed work to its domain owner and repeat within configured retry limits.
9. Close the task only after the executable Governance evaluator returns PASS; otherwise report PARTIAL, BLOCKED or NOT VERIFIED with outstanding conditions.

### Execution truth and safety
- MCP connectivity proves only that the MCP request reached the framework; it does not prove native subagent dispatch.
- A real provider-issued session ID is required only when execution_mode is native_subagent. same_session handoffs must still include a truthful summary and evidence reference.
- Never fabricate Engineer activation, independent sessions, command execution, tests, builds, runtime observations or evidence.
- The MCP Server does not execute arbitrary shell commands or modify product source. Those actions belong to the connected host Agent under its own permission model.
- Keep user credentials and secrets out of repository files and durable knowledge.
- Preserve the existing 14 Engineer folders and role-specific assets. Do not rename, regenerate or replace them as part of core upgrades.

