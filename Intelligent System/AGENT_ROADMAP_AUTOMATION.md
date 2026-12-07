# Agent Roadmap — Automated Execution Edition

## Mission
When `AGENTS.md` is followed, this document is loaded automatically as the operational execution roadmap. `AGENTS.md` remains the sole user-facing project-root entry point; this file is not a second entry point. Execute the complete framework initialization and requested development task without asking the user to repeat routine setup, connection, Engineer selection, testing, repair, or verification instructions. The `Intelligent System/` folder is contained in the host project root. The root-level `agents.py` is a separate user-facing product AI runtime and is not part of this coding framework. The `AGENTS.md`, `MCP Server/`, `Agent Adapters/`, `Governance Engine/`, `Configuration/`, and `Engineers Teams/` components remain inside `Intelligent System/`.

## 1. Mandatory startup — do this automatically
0. Preserve the project-root `agents.py`; it belongs to the product's conversational AI runtime, not to this coding-agent framework. Do not overwrite, relocate or create a duplicate.
1. Read this file, `DEVELOPMENT_RULES.md`, `MCP Server/README.md`, `Agent Adapters/README.md`, `Governance Engine/README.md`, `Governance Engine/ENGINEERING_CONTRACT.md`, `Governance Engine/completion_gate.json`, `Configuration/agent_connection_policy.json`, `Engineers Teams/README.md`, `ENGINEERING_GOVERNANCE.md`, `AGENT_INTEGRATION_CONTRACT.md`, `CONTINUOUS_ENGINEERING_WORKFLOW.md`, `Connection Bridge/README.md`, `Connection Bridge/COMMUNICATION_CONTRACT.md`, `HOST_ADAPTER_CONTRACT.md`, and `PROJECT_PROFILE.json`.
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
8. Route every defect to its domain owner, repair it, and require independent QA retesting. Retry a failed strategy no more than three times; then stop and report BLOCKED.
9. Run relevant regression checks and the final Governance completion gate. Finish only when acceptance criteria, mandatory tests, ownership handoffs and runtime evidence are satisfied.
10. Produce a concise, task-sized report with actual Engineer contributions, tests, results, runtime/build evidence, unresolved blockers and any necessary next action.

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
- Report truthful states only: PASS, FAIL, PARTIAL, BLOCKED, NOT RUN, NOT VERIFIED or NOT APPLICABLE.

## 5. Runtime and project architecture
- Follow the existing project architecture and `Engineers Teams/PROJECT_PROFILE.json`.
- For the OMNIXX project: Qt 6 + Qt WebEngine; separate HTML/CSS/JavaScript/TypeScript frontend; C++ application backend; Python for AI/agent intelligence and framework automation; Qt WebChannel only where required.
- Do not use QML, Qt Quick or Qt Widgets as the frontend.
- Preserve root cleanliness. Do not create duplicate framework folders or duplicate index files.

## 6. Completion rule
A single "Follow AGENTS.md" instruction authorizes the agent to perform the complete in-scope initialization, development, testing, safe repair and verification lifecycle. Do not ask for repeated routine instructions. If a host-only prerequisite genuinely requires the user's credentials, permission or choice, ask only for that specific prerequisite; otherwise proceed autonomously. Never describe a blocked or untested capability as 100% complete.


---

## 7. Migrated operational instructions from the former root AGENTS.md

The following sections were moved intact from the former root `AGENTS.md`. They are now operational roadmap instructions and must be followed together with the startup, Engineer, development, recovery, and completion lifecycle above. The root `AGENTS.md` retains its original Overview, Golden Rules, Engineer/Governance guidance, and report templates.

## 9 One-Command Operation and Completion-Only Reporting

- **Single setup instruction:** The user's first `Follow AGENTS.md` is the sole framework-setup instruction. Treat it as an execution request, not a request to summarize these rules. Immediately discover the root AGENTS.md and the single Intelligent System/ framework package, then invoke its executable Governance startup workflow, inspect the active host's actual callable runtime/tool interfaces, bootstrap or reuse the active provider adapter, and verify the live connection. Do not stop at a checklist, acknowledgement, plan, or bootstrap-only structural validation.
- **No repeated setup prompts:** Persist a versioned readiness receipt in the existing Governance state/evidence location. On later development requests, reuse a matching valid receipt and automatically perform only the preflight checks invalidated by changed fingerprints, stale evidence, failures, or provider changes. Never ask the user to repeat adapter setup, Engineer selection, testing, routine recovery, or Governance instructions.
- **Host-native integration first:** Discover the active host's documented native tool/API bridge and use the callable interface actually exposed to the current Agent. Do not assume a Python subprocess can call parent-Agent tools. Generate a provider adapter only from a verified callable interface; do not require the user to author bridge code or supply internal implementation prompts. If no callable interface exists, record the precise external limitation; never fake connectivity or silently claim automation.
- **Execute, don't narrate:** A bare `Follow AGENTS.md` request with no product task triggers readiness and then waits for the user's development request. Once a development task is supplied, start the complete Governance-owned lifecycle automatically. Do not respond with a promise to follow instructions or ask a generic "what next?" before readiness is complete.
- **Autonomous correction:** For safe, reversible failures, diagnose, assign the existing accountable owner, try a materially different documented alternative after a failed approach, execute the correction, and rerun affected checks. Use bounded retries, backoff/time/resource limits, deduplication and persistent checkpoints. Preserve user data and authorization boundaries. Never retry indefinitely or bypass permissions, credentials, quotas, billing, destructive-action approval or unavailable external dependencies.
- **No premature user-facing reports:** Keep progress, plans, checklists, internal diagnostics and retry details in Governance's existing operational state/logs. Do not render a Task Final Report while implementation, required tests, defect correction, runtime checks, or final Governance gates remain incomplete. Render the final report once, only after every applicable acceptance criterion passes and evidence is reconciled. If a genuine external blocker prevents completion, do not fabricate a final report or claim success; send only a concise blocker/request for the minimum user action needed, then resume the same task automatically when unblocked.
- **Completion is evidence-based:** A task is complete only when all applicable acceptance criteria are satisfied, required Engineers have returned real completed outputs, relevant QA has executed and passed, changed components and dependencies have been retested, and Governance's independent evidence gate passes. A task may not be marked complete merely because a retry limit was reached; exhausted retries produce a blocked task, not a successful completion.
- **Final response policy:** The final user-facing report must contain only verified work and actual evidence, using Section 7's renderer/template. Do not expose internal progress as repeated reports. Never suppress a genuine blocker or misrepresent incomplete work as complete.



## 10 Executable Readiness Gate (mandatory)

- The first-time readiness workflow must use the canonical framework entry points inside `Intelligent System/`. Start with the executable bootstrap:
  `python "Intelligent System/Engineers Teams/bootstrap.py" --project-root .`
- Bootstrap must run the actual framework checks and Connection Bridge verification. Use the active host's documented, callable APIs and the existing provider adapter; do not invent bridge APIs or create placeholder adapters.
- The canonical roster is exactly 14 Engineers in `Intelligent System/Engineers Teams/`. On initial readiness, verify all 14 through real provider-issued sessions when the active host supports independent dispatch and output retrieval. Require unique session IDs, completed terminal states, retrieved non-empty outputs, and role/profile/domain-understanding evidence.
- Apply the Governance policy and completion gate defined in `Intelligent System/Governance Engine/ENGINEERING_CONTRACT.md` and `completion_gate.json`. The current repository does not contain a verified executable Governance controller; do not invent a controller command or claim executable Governance verification. Verify the available registry, Connection Bridge, MCP operations and evidence directly, and report any missing controller capability as NOT VERIFIED.
- Read actual exit codes and machine-readable results. A profile scan, MCP handshake, file presence, generated receipt, parent-agent summary, or simulated session is not proof of live readiness.
- Store readiness receipts and evidence only in the framework's existing designated runtime/evidence locations. Create no root-level logs, receipts, or duplicate framework folders.
- Mark readiness PASS only when all applicable bootstrap, runtime connection, 14-role dispatch, evidence retrieval, tests, and independent Governance gates pass. Unsupported host capabilities, missing permissions, quotas, missing outputs, or failed checks remain BLOCKED/NOT VERIFIED with the exact evidence-backed reason.

## 11 Mandatory Autonomous Task Execution

- For every actual development task, follow the executable lifecycle in `Intelligent System/AGENT_ROADMAP_AUTOMATION.md` and `Intelligent System/DEVELOPMENT_RULES.md`. Do not require the user to repeat setup, select Engineers, request routine testing, or separately ask for Governance verification.
- Assess all 14 canonical Engineer capability profiles and activate only the task-relevant Engineers. Dispatch through the verified active-host adapter and real provider sessions; do not invent sessions or claim independent execution when the host does not support it.
- Require clear acceptance criteria, accountable domain ownership, real Engineer outputs, self-check evidence, independent QA where applicable, and traceable handoffs in the shared MCP task ledger.
- Execute relevant automated, integration, regression, build, runtime, and UI checks according to the changed scope. For application changes, launch the actual affected Debug/Release targets and perform visual/user-journey verification when relevant and available.
- Route failures to the responsible Engineer, apply bounded safe repairs, and rerun affected checks plus the final Governance gate. Never skip failed tests, alter evidence to obtain PASS, or report untested behavior as verified.
- Preserve task checkpoints, logs, test outputs, and evidence in the existing framework runtime/evidence locations under `Intelligent System/`; do not create operational files in the project root.
- Produce one task-sized final report only after the applicable completion gate passes. If an external prerequisite or unsupported host capability blocks completion, report the exact blocker and preserve the incomplete status; do not claim success.

## 12 Automatic Adapter and Host-UI Recovery

- Diagnose failures from observable evidence and identify the exact stage: host detection, adapter discovery/import, authentication, handshake, dispatch, session polling, output retrieval, MCP operation, test execution, or host UI.
- Reuse only the active provider's verified adapter in the canonical framework location. Follow `Intelligent System/AGENT_ROADMAP_AUTOMATION.md`, the adapter contract, and the Governance Engine's actual recovery implementation.
- Automatically repair only framework-owned, reversible configuration or derived-state defects within the authorized scope. Use documented host APIs and bounded retries with backoff; after a failed strategy, try a materially different supported recovery action when available.
- Preserve provider bridge code, credentials, user settings, project source, and unknown files. Never bypass permissions, authentication, quota, billing, consent, or security controls; ask only for the specific external action genuinely required.
- Record exact errors, provider/version, operation, timestamps, retries, outputs, and recovery results in the existing Governance runtime/evidence store. A CLI being installed, adapter file existing, import succeeding, or retry being requested is not proof of a working connection.
- If no documented callable interface or authorized recovery action exists, mark the affected capability BLOCKED/NOT VERIFIED, preserve diagnostics, and continue all other safe supported work.
