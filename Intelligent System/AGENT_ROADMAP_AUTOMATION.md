# Intelligent Development Framework — Autonomous Execution Roadmap

## Mission
The framework's canonical display name is **Intelligent Development Framework**. The existing on-disk folder remains `Intelligent System/` for path compatibility; do not rename it or break existing references. When the user says `Follow AGENTS.md`, this document is loaded automatically as the single unified authority and the agent must execute the complete workflow, not merely summarize these instructions. `AGENTS.md` remains the sole user-facing project-root entry point; this file is not a second entry point. This document contains the complete development-framework rules; no separate development-rules file is maintained. Execute the complete framework initialization and requested development task without asking the user to repeat routine setup, connection, Engineer selection, testing, repair, or verification instructions. The `Intelligent System/` folder is contained in the host project root. The root-level `agents.py` is a separate user-facing product AI runtime and is not part of this coding framework. The `AGENTS.md`, `MCP Server/`, `Agent Adapters/`, `Governance Engine/`, `Configuration/`, and `Engineers Teams/` components remain inside `Intelligent System/`.

## 1. Mandatory startup — do this automatically
0. Preserve the project-root `agents.py`; it belongs to the product's conversational AI runtime, not to this coding-agent framework. Do not overwrite, relocate or create a duplicate.
1. Read this file, `MCP Server/README.md`, `Agent Adapters/README.md`, `Governance Engine/README.md`, `Governance Engine/ENGINEERING_CONTRACT.md`, `Governance Engine/completion_gate.json`, `Configuration/agent_connection_policy.json`, `Engineers Teams/README.md`, `ENGINEERING_GOVERNANCE.md`, `AGENT_INTEGRATION_CONTRACT.md`, `CONTINUOUS_ENGINEERING_WORKFLOW.md`, `Engineers Teams/Connection Bridge/README.md`, `Engineers Teams/Connection Bridge/COMMUNICATION_CONTRACT.md`, `HOST_ADAPTER_CONTRACT.md`, and `PROJECT_PROFILE.json`.
2. Inspect the active host's actual capabilities, available subagent/session tools, permissions, provider identity, and project root. Do not infer support from an installed CLI alone.
3. Run the framework bootstrap from the project root:
   `python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .`
   Use the active Python interpreter and the host's native terminal/tool. Do not ask the user to run this command.
4. Bootstrap must validate all 14 Engineer folders, charters and capability profiles; rebuild the derived role index; discover the project; execute the framework's unit-test suites; initialize framework-owned runtime state; and verify the Connection Bridge.
5. On the first successful setup, Connection Bridge must perform a live handshake and sequentially test all 14 Engineers, one independent host session per role. Each test is read-only and must retrieve that exact session's completed output. Require unique provider-issued session IDs, matching Engineer identity, charter/profile read confirmations and domain-understanding evidence. No mock, dry-run, parent-agent summary or locally generated role label counts.
6. Save verified readiness and the charter/profile fingerprint only after every mandatory gate passes. On every later startup, repeat the live handshake. Re-run all 14 role checks if the fingerprint changes or prior readiness is not READY. Do not repeat the expensive 14-session sweep when the verified fingerprint is unchanged.
7. Do not start normal development until required Connection Bridge and local framework gates are READY. If a required host capability is missing, automatically inspect native host APIs/tools, implement the provider-specific adapter under `Intelligent System/Engineers Teams/runtime/adapters/`, and persist the provider/module in `Engineers Teams/runtime/host_adapter.json` when a documented, permitted interface exists. Run the real handshake and role checks again. Do not ask the user to issue separate setup/test prompts.
8. If no supported dispatch/session/output interface exists, or credentials/permissions require user action, report one concise BLOCKED reason and the exact external prerequisite. Never claim the bridge is connected or ready when it is not.


## 1.1 Shared MCP service and multi-agent connection
- The shared service is `Intelligent System/MCP Server/server.py`, implemented with the official MCP Python SDK and local STDIO transport by default.
- Install dependencies from `MCP Server/requirements.txt` and configure each compatible host using the matching example in `Agent Adapters/config_templates/`. Keep the same service implementation and framework root across all hosts.
- Use MCP for shared Engineer discovery, task ledger, domain handoffs, verification records, and evidence-based completion gates. The ledger is persisted under `MCP Server/.runtime/` and is shared by clients on the same machine.
- MCP is a tool-connection standard, not a universal subagent-dispatch API. Independent Engineer dispatch, session polling, and output retrieval still require a verified provider-native capability. If unavailable, report dispatch as BLOCKED; never fabricate sessions.
- Keep local STDIO as the default. Do not expose an unauthenticated network MCP endpoint. Remote hosting requires secured Streamable HTTP and explicit authentication.
- The MCP service does not run arbitrary shell commands or modify product source files. The active AI Agent remains responsible for implementation, builds, tests, and application launch; it records actual results through MCP tools.

## 2. Connection Bridge and Engineers Teams
- Connection Bridge is the runtime communication and supervision layer, not an Engineer and not QA.
- Exactly 14 specialist Engineers exist. Assess all 14 capability profiles for every task; activate only relevant roles through real independent host sessions.
- Read the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for every activated Engineer. Give each work item one accountable owner, clear scope, dependencies, acceptance criteria and file boundaries.
- Use serial execution by default. Parallelize only when work is independent, file ownership is isolated and the host supports it.
- Each Engineer implements only its own domain work, performs its own basic checks, and returns evidence plus a traceable handoff.
- QA Testing Engineer independently verifies product behavior. QA Automation Engineer owns automated tests. Keep Security, UI/UX and Frontend responsibilities separate; QA roles retain independent testing ownership.
- Do not dispatch all 14 for ordinary development tasks. The initial readiness sweep is not a feature-development assignment.

## 3. Automatic development and quality lifecycle
For the user's requested development task, automatically:
1. Derive scope, acceptance criteria, constraints and affected components from the request and repository.
2. Inspect existing architecture, files, tests, build configurations and Git changes before editing.
3. Evaluate all 14 profiles, select relevant Engineers, verify ownership/dependencies and dispatch them through Connection Bridge.
4. Implement the requested work without unrelated scope expansion. Keep project source in the project's existing architecture; keep framework runtime files inside `Engineers Teams/`.
5. Require each Engineer's focused self-check and evidence. Route cross-domain findings to their actual owner.
6. Run QA Testing Engineer's independent functional/manual checks and QA Automation Engineer's automated/integration/regression checks when applicable.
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
- Automatically detect missing framework files, invalid JSON, stale role indexes, missing host adapter, failed handshakes, unavailable dispatch/output retrieval, test failures and incomplete handoffs.
- Automatically repair framework-owned derived state and reversible configuration defects within the authorized framework scope; rerun the affected checks and then the complete quality gate.
- Provider-specific adapters may be created/updated only against documented host APIs and available authorized tools. Never fabricate a provider API or bypass host permission, quota, billing, authentication or rate limits.
- Keep runtime reports, caches and transient logs under `Engineers Teams/.runtime/`; never put operational artifacts in the project root. Preserve source files, Engineer charters, profiles and user evidence.
- Diagnose failures at the exact stage (host detection, adapter discovery/import, authentication, handshake, dispatch, session polling, output retrieval, MCP operation, test execution or host UI). Record exact errors, provider/version, operation, timestamps, retries and results in the existing Governance runtime/evidence store. A CLI being installed, an adapter file existing, or an import succeeding is not proof of a working connection.
- Report truthful states only: PASS, FAIL, PARTIAL, BLOCKED, NOT RUN, NOT VERIFIED or NOT APPLICABLE.

## 5. Runtime and project architecture
- Follow the existing project architecture and `Engineers Teams/PROJECT_PROFILE.json`.
- For the OMNIXX project: Qt 6 + Qt WebEngine; separate HTML/CSS/JavaScript/TypeScript frontend; C++ application backend; Python for AI/agent intelligence and framework automation; Qt WebChannel only where required.
- Do not use QML, Qt Quick or Qt Widgets as the frontend.
- Preserve root cleanliness. Do not create duplicate framework folders or duplicate index files.

## 6. Completion rule
A single "Follow AGENTS.md" instruction authorizes the agent to perform the complete in-scope initialization, development, testing, safe repair and verification lifecycle. Treat it as an execution request, not a request to summarize the rules. Do not ask for repeated routine instructions or expose internal progress/checklists as repeated reports. Persist and reuse a versioned readiness receipt in the existing Governance evidence location; rerun only checks invalidated by changed fingerprints, stale evidence, failures or provider changes.

A task is complete only when all applicable acceptance criteria pass, required Engineers return real completed outputs, relevant QA passes, changed components/dependencies are retested, and the independent Governance evidence gate passes. A single strategy exhausting its bounded retries does not end the overall recovery loop: try another documented, safe strategy or compatible provider/model, and persist delayed retries until Retry-After expires. Mark BLOCKED only when no safe supported alternative remains or a host-only credential, permission, billing, consent or user decision is required. Never report PASS while any mandatory gate is unresolved. Resume the same task automatically when the blocker clears. Never bypass permissions, authentication, quotas, billing, consent or security controls. Never claim 100% completion without evidence.

The repository includes `Governance Engine/governance_controller.py`, a fail-closed executable completion evaluator integrated into MCP `close_task`. Its unit tests are part of bootstrap and CI. This controller validates recorded handoffs, provider session ID fields, evidence references, required verification gates and acceptance. It does not itself authenticate provider sessions or retrieve artifacts; Connection Bridge and the active host must establish that evidence is genuine and retrievable. Do not claim live provider verification from controller execution alone.

## 1.2 One-time autonomous host, adapter and MCP setup

Treat the user's instruction to follow the root AGENTS.md as standing authorization to complete the entire in-scope first-time integration. Do not ask the user to repeat routine setup or approve each ordinary step.

Execute this idempotent setup sequence automatically:

1. Identify the exact active coding-agent host and version from its native runtime context. Do not guess from a product name, CLI, or similarly named extension.
2. Inspect the host's documented native MCP configuration mechanism, active permissions, available subagent/session APIs, and existing configuration before changing anything.
3. MCP service: reuse an existing healthy framework virtual environment and installed dependencies. Otherwise create the framework-local MCP Server/.venv and install MCP Server/requirements.txt. Merge the shared server entry into the host's existing MCP configuration using absolute paths and local STDIO transport. Preserve unrelated entries and settings; never replace the whole host config. Set the framework root as documented, reload/restart the MCP client using supported host controls, then call framework_status and list_engineers and verify all 14 roles.
4. Provider adapter reuse: if runtime/host_adapter.json points to an existing adapter, validate its module, required methods, provider identity, version compatibility and real live probe. If healthy and compatible, reuse it; do not create a duplicate or reconnect by reinstalling it. Perform the required fresh handshake.
5. Provider adapter creation/repair: if no adapter exists, or the configured adapter is missing, incompatible or broken, inspect the host's documented native APIs/session tools. Implement or repair runtime/adapters/<provider>_adapter.py and focused tests only when a supported callable interface exists. Persist provider/module configuration, then run real probe, independent dispatch, completion wait and exact-session output retrieval tests. Do not create a guessed adapter from CLI presence or private UI scraping.
6. Configure only host settings required for MCP and provider-native session access. Reuse existing valid credentials and permissions; never print, copy into repository files, or invent secrets. Do not ask for routine confirmations again.
7. Repeat bootstrap without --skip-host-dispatch after setup. Resolve framework-owned failures, adapter failures and MCP configuration issues within the authorized scope, then rerun affected checks and the full readiness gate. Do not stop at the first expected BLOCKED result caused by a missing adapter when a documented implementation path is available.
8. Persist a verified readiness receipt only after MCP tool calls, provider handshake and required 14 real Engineer readiness sessions pass. Report DEVELOPMENT READY only when every mandatory gate is evidenced. Otherwise report the exact BLOCKED or NOT VERIFIED boundary and minimum external action needed.

This setup is idempotent: an existing healthy MCP installation/configuration and adapter are reused; only missing, stale or failed framework-owned components are created or repaired. Once the host is connected and verified, do not recreate its adapter on later runs. On later runs, revalidate and reconnect through the existing configuration, then repeat only checks invalidated by changed state or stale evidence.

## 7. Project Health and Continuous Improvement
- During each task, Governance performs only a lightweight, task-relevant health and self-improvement scan. Run a full project-wide 14-Engineer audit only when the user requests it, an approved schedule triggers it, or a serious cross-project failure/risk justifies it.
- Audit scope may include existing/missing features, bugs, risks, redundant or useless parts, architecture, dependencies, integrations, compatibility, quality, maintenance and runtime behavior. Compare with reliable current external documentation or standards when useful.
- Record only distinct, verified findings. Merge duplicates, omit clean areas, and disclose uninspected or blocked scope. Set audit depth according to task scope, risk and available resources; stop when the agreed scope is adequately covered or a genuine limit is reached.
- Each finding must have a unique sequential ID, an observed state (short finding title and issue description), a target state (short improvement title and description), and an evidence-backed status such as `BUG`, `FIX REQUIRED`, `MISSING`, `IMPROVEMENT`, `USELESS` or `RISK`.
- Keep the audit read-only. Apply only findings explicitly selected by the user, then verify each applied change. Never present a recommendation as implemented.
- When a health report is requested or triggered, use this compact structure:

| ID | OBSERVED STATE | TARGET STATE | STATUS |
|---|---|---|---|
| [ID] | **FINDING TITLE** — [Short issue description] | **IMPROVEMENT TITLE** — [Short improvement description] | [Evidence-backed status] |

- Keep columns consistent, wrap long content and allow rows to grow vertically. Write descriptions in simple Roman Urdu; keep titles concise.

## 8. Product AI Runtime Boundary
- The host project root may contain the user-owned `agents.py`. It is separate from `AGENTS.md` and this coding-agent framework. Preserve its location and contents unless the user explicitly requests changes.
- `agents.py` owns the product's interactive AI assistant orchestration, including conversation state, model/provider integration, streaming responses and optional speech input/output, using the application's existing supported bridge.
- `Intelligent System/MCP Server/` is only for coding-agent Engineer discovery, task tracking, handoffs and verification evidence. Never use it as the end-user chatbot or confuse its MCP tools with the product conversation API.
- A product UI button must enter the app's AI conversation flow through the existing application backend/Qt WebChannel boundary. Do not launch a coding agent, expose coding-agent credentials, or expose MCP administration tools to end users.

## 9. Single Source of Development Rules
- This file is the sole authoritative source for the operational roadmap and all detailed development-framework rules.
- The separate development-rules file has been retired; its required rules are consolidated here.
- Add or update all development-framework rules in this file. Do not recreate a duplicate rules file. Root `AGENTS.md` remains authoritative for project-wide entry-point, architecture and Task Final Report requirements.
