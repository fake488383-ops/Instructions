# Connect Intelligent Agent

## Manual readiness trigger — `Follow AGENTS.md`

The complete Intelligent Agent connection and READINESS_ONLY verification workflow starts when the user explicitly says `Follow AGENTS.md` (or clearly instructs the AI Agent to follow the repository instructions). Do not start this readiness workflow automatically on workspace open, session start, or an unrelated first task. The trigger is the same for every compatible IDE AI client; client-specific MCP setup and host execution capabilities must be discovered and verified rather than assumed.

After the trigger, the connected AI Agent reads the protected repository-root `AGENTS.md`, follows `Intelligent Agent/CONNECT.md`, establishes and verifies the live MCP connection, then follows this README through the complete readiness audit. Reading `AGENTS.md` never authorizes editing, moving, renaming, deleting or regenerating it. If the active client cannot perform a required setup or verification action, report the exact limitation and evidence; never claim success.

## Objective

After the explicit `Follow AGENTS.md` trigger, establish and verify the current compatible AI client's live MCP connection, start/resume Intelligent Brain READINESS_ONLY, run the complete system and actual-project readiness audit, and render the evidence-backed Task Final Report. Do not start product development during readiness verification.

## Required bootstrap procedure

1. Read the repository-root `AGENTS.md` as the protected discovery entry point. Never edit, move, rename or delete it.
2. Identify the actual workspace root and locate:
   - `Intelligent Agent/MCP Server/server.py`
   - `Intelligent Agent/MCP Server/requirements.txt`
   - `Intelligent Agent/Intelligent Brain/server.py`
   - `Intelligent Agent/Intelligent Brain/Runtime/Brain.py`
3. Identify the active AI client from the running environment. Inspect its documented MCP configuration location(s) and existing configuration before making changes. Do not guess a client or write multiple competing config files.
4. Resolve absolute paths from the actual workspace root and the active Python interpreter. Do not hardcode a user-specific drive, username or installation path.
5. Reuse an existing correct MCP entry. Otherwise add exactly one entry for this repository's Intelligent Agent MCP server using the active client's supported stdio format. Preserve all unrelated entries/settings. Do not create duplicate entries, examples, templates or backups.
6. Install only missing packages from `Intelligent Agent/MCP Server/requirements.txt`, using the selected Python interpreter and only where installation is permitted. If permission is denied, report the exact command and blocker; never bypass host policy.
7. Start `Intelligent Agent/Intelligent Brain/server.py` as a managed local dependency when it is not already healthy, then launch/reload the MCP server using the active client's supported workflow. Keep the Brain API on loopback unless the owner has explicitly configured a secured remote deployment. A failure here is Intelligent Agent infrastructure recovery owned by Brain (host execution by the IDE Agent), not a product Engineer task.
8. Verify, in order:
   - Brain API health response;
   - MCP process launch;
   - actual MCP initialize/handshake;
   - tools/list response;
   - successful invocation of `intelligent_brain_status`.
   A saved config or running process alone is not a successful connection.
9. If any bootstrap check fails, do not start product development. Trigger Intelligent Agent infrastructure recovery: use an already available authorized local/host route to repair Brain/MCP startup or configuration, retry the failed checks, and continue until the live Brain health invocation and MCP handshake pass. If no alternate authorized route, required permission or external dependency is available, preserve the checkpoint and report `NOT CONNECTED` or `CONFIGURED — NOT VERIFIED` with the exact proven blocker.
10. **Mandatory post-MCP handoff:** after MCP initialize/handshake, `tools/list` and `intelligent_brain_status` succeed, the MCP gateway invokes Brain's idempotent `ensure_readiness_plan` endpoint. Do not call `create_readiness_plan` again for the same triggered verification run. Do not treat the connection report as the end of readiness; do not ask the user whether to continue.
11. Execute READINESS_ONLY through dependency-aware parallel waves: call `get_readiness_next`, run every returned independent action concurrently, and submit each actual result through `record_runtime_check`. Poll `get_readiness_status` and `get_readiness_next` until READY or a proven external/unsafe blocker. Failed checks trigger targeted owner-routed recovery while unrelated work continues; successful checks remain preserved. ACTION_REQUIRED, ACTIONS_IN_PROGRESS and RECOVERY_REQUIRED are continuation states, not terminal results. Never create a development task or change product files during READINESS_ONLY.
12. The 25 Engineer readiness broadcast is one parallel dispatch, not a sequential invitation. Collect exactly one independently produced report from every canonical Engineer. Each report includes domain findings, risks, improvement proposals, a capability-evolution dry-run/NO_GAP result, a tool-needs list (empty when no extra tool is needed), and `domain_readiness_checks` (empty list when no extra domain check is needed). Every proposed check must include an owner-prefixed unique ID, title, actionable verification instruction and evidence_refs. Brain registers valid proposals as additional readiness checks but never invents project checks or performs project inspection. A dynamic check PASS requires `details.domain_check_execution` with the matching owner, executor, session_id, actual commands, `exit_code: 0`, inspectable artifacts and named PASS checks; planned work alone cannot pass a gate. Do not claim parallel activation unless dispatch and individual activation evidence are present.
13. Brain owns the consolidated readiness evidence and recovery routing. Each Engineer owns its domain decisions; QA Engineers independently choose relevant checks from project context. When a relevant desktop application has a runnable EXE/build target, QA Testing must launch and manually verify it when safe and permitted. If no desktop EXE exists but another relevant testable target is available, QA Testing verifies that target manually. `NOT_APPLICABLE` is reserved for cases with no relevant testable target; a discovered EXE that cannot safely or successfully launch must be reported with its exact blocker/failure evidence, never marked PASS.
14. Before reporting readiness, obtain the full evidence history from `get_readiness_status` and render the Task Final Report using the exact sections and table structure required by the protected `AGENTS.md`. Clearly separate READINESS_ONLY checks from development implementation. Include only actual tests, tools, launches and Engineer contributions; mark unavailable data accurately.
12. PASS on MCP connection, workspace environment and 25-Engineer activation requires `host_execution` evidence (executor, session_id, actual commands and inspectable artifacts). Never claim automatic configuration, launch, handshake, tool invocation, Engineer activation or readiness success unless the current host returned observable evidence.

## Failure ownership and recovery boundary

## Standard development execution — Hybrid Parallel Workflow

For a normal development task, use this fast dependency-aware lifecycle:

1. Broadcast the same task brief to all 25 Engineers concurrently.
2. Validate each concise independent assessment as it arrives; keep the mandatory 25/25 gate before any implementation.
3. Once the gate closes, request READY_TO_START for all APPLICABLE Engineers with satisfied dependencies concurrently. Start independent, non-conflicting work together.
4. Release dependent Engineers in waves immediately after their prerequisites PASS. Do not serialize unrelated work.
5. Each Engineer owns its files, implementation and focused self-tests. Integrate safe completed deliverables as they finish.
6. After all APPLICABLE work passes, run independent QA Automation and QA Testing gates.
7. On a PROJECT failure, route only the affected deliverable to its owner. Keep unrelated cleared Engineers running; preserve successful work and retest only affected checks plus justified regression coverage. SYSTEM failures go to Brain recovery.
8. Finish every task with exactly one **Task Final Report** Markdown table, regardless of success, partial completion, failure, blocker, cancellation or pause. Put all user-facing task-result values (work, Engineer contributions, tests, both QA outcomes, evidence, changed files, blockers, remaining work and next action/owner) inside the table; never substitute prose-only reporting or put result details outside it. Follow the mandatory table schema in `Engineer Team/Instruction.md`. Do not create a report file unless the user explicitly requests one.

Do not create long per-step narratives, repeat successful work, reset task state or restart the full workflow for a localized failure. Use bounded concurrency, real dependency/file-conflict checks, independent repair ownership and no-progress detection. The 25/25 assessment gate, domain ownership, Engineer self-tests and independent QA are never bypassed.


## Evidence ownership, activation proof and recovery

- The Brain validates workflow state, report structure, required fields, evidence references, gate order and consistency between submitted records. It does not independently scan or analyze the VS Code project, inspect project files, discover build outputs, or perform project QA.
- QA Testing Engineer owns project/build/application discovery. It must record the canonical workspace root, searched paths, safe exclusions with reasons, discovered target paths and discovery completeness. It decides whether a relevant testable target exists and performs manual verification when safe and permitted.
- QA Automation Engineer owns the automation strategy and actual automated quality checks. Both QA Engineers report their own scope, findings, evidence and result to Brain.
- `NOT_APPLICABLE` is valid only when the responsible QA Engineer supplies complete domain discovery evidence showing no relevant testable target exists. If discovery is incomplete, Brain rejects the report as incomplete; it does not perform the missing project scan itself. If an EXE/build target is found but cannot launch, QA Testing reports the exact failure/blocker and must not mark the target PASS or NOT_APPLICABLE.
- Brain may reject missing, malformed, contradictory or unverifiable evidence metadata and return the report to its owner. It may compare reported paths, statuses and evidence references for consistency, but must not independently judge project architecture, source, dependencies, build or application behavior.
- For a PROJECT failure, Brain routes/reactivates the responsible Domain Engineer or QA owner. That owner diagnoses, repairs, self-tests and submits fresh evidence. Brain tracks the workflow and reopens the required QA gates; it does not repair the project.
- For a SYSTEM failure inside Intelligent Agent, Brain, dispatcher, MCP integration or internal communication, Brain owns diagnosis and recovery coordination. If Brain/MCP is unavailable, the connected IDE AI Agent uses an already available authorized host-side bootstrap route to restore service, then hands control back to Brain for verification. If no alternate route or permission exists, report the exact blocker; do not claim recovery.
- Activation is not proven by a dispatch request, folder presence, tool listing or a single aggregate count. Each of the exactly 25 canonical Engineers must return an individual live activation acknowledgement and its required domain/readiness report. Brain records the identity, response, status and evidence for each Engineer. QA Automation and QA Testing reports are separately required. If the current runtime cannot persist or expose distinct activation acknowledgements, report that as a runtime gap rather than treating assessment receipt as activation proof.
- The 25/25 assessment gate remains mandatory for development: no implementation before all 25 independent assessments are received and validated. Readiness activation/report collection is a separate gate and must not be confused with development assessment completion.
- Tool ownership is split cleanly: Engineers identify project-specific tool/dependency needs; Brain validates and tracks installation requests and the shared registry; the connected IDE AI Agent performs authorized installation and real invocation verification. Brain does not choose project dependencies or install packages itself.
- User-facing reporting chain is Engineers/QA → Brain (consolidated evidence and gate state) → Intelligent Agent/connected IDE AI Agent → user. Reports must identify individual owners and evidence; aggregate PASS must never hide missing individual responses.
- Readiness checks use two sources: fixed mandatory checks for Intelligent Agent/MCP/Brain infrastructure, plus dynamically registered domain-specific checks proposed and performed by Engineers/QA from their own project inspection. Every Engineer explicitly returns `domain_readiness_checks: []` when it has no additional check. Brain validates proposal identity/shape and coordinates both sets; it must not invent project checks or replace the domain owners.
- The project structure/file ownership/cleanliness audit is led by Architecture Engineer, supported by Governance Engineer for protected-file boundaries and Sustaining Engineer for project hygiene. Brain only validates the submitted reports/evidence metadata and never scans, classifies or repairs VS Code project files.
- A completed readiness check is immutable within that run. Preserve prior attempts and use supported Brain APIs for retries; never patch SQLite state or silently reset history. Continue recoverable failures through owner-routed repair, owner self-test, targeted regression/QA and fresh evidence. Stop only at PASS or a proven external/unsafe blocker.

## Client and permission boundary

Automatic setup is supported only when the connected AI client can inspect and edit its own MCP configuration, resolve workspace paths, install permitted declared dependencies, launch/reload the server and expose live MCP handshake/tool results. If one of these host capabilities is unavailable, do not pretend it happened: report the missing capability and the exact manual action required. Never bypass approvals, OS permissions, authentication or security controls.

## Connection completion report

Report the detected AI client, config path reused/changed, resolved Python and server paths, dependency result, Brain health, MCP launch, handshake, discovered tool count, successful health-tool invocation and final connection status.

## Safety

This file is connection/bootstrap logic only. Task orchestration, readiness dispatch, Engineer activation, evidence validation and recovery belong to Intelligent Brain. MCP Server remains a thin gateway. Do not create a development task during connection verification.


## Shared Tools

All managed tools are shared from `Intelligent Agent/Tools/`. When an Engineer or the connected AI Agent needs a missing Python package, invoke MCP `request_tool` with a unique lowercase tool ID, exact package name, pinned version, requester identity and task-specific reason. Intelligent Brain validates the request and returns a host-installation contract. Kilo Code executes the pinned wheel-only install command directly into `Tools/<tool-id>/`, verifies the installed version and a real import/invocation, then submits evidence through `submit_tool_install_result`; Brain updates the central registry only after validating that evidence. Use `get_tool_registry` and `get_tool_request_status` to inspect the result. Never install a second Engineer-local copy. A tool is not considered ready until its installed version and real invocation have been verified. Kilo Code's managed host-install contract currently supports pinned PyPI Python wheels only.


## Intelligent Brain — continuous Autonomous Evolution

After every completed development, maintenance or recovery task, Intelligent Agent must review the actual Brain/framework-related findings, repeated failures, manual bottlenecks and verified lessons for reusable capability gaps. Use the Brain MCP tools discover_brain_capability_gaps and get_evolution_status. This review concerns Intelligent Brain capabilities only; do not turn ordinary product feature requests into Brain capabilities.

When evidence supports a reusable improvement, create a proposal with propose_brain_capability. Do not ask the user to choose routine capability names, files or domain owners. Collect independent assessments from all 25 Engineers through record_brain_evolution_assessments before any implementation. Only the applicable owner implements through the connected IDE AI Agent. LOW/MEDIUM risk work can proceed after the 25/25 gate; HIGH/CRITICAL work must remain blocked until explicit user approval through approve_high_risk_brain_evolution.

The implementation owner self-tests, then the capability must pass focused acceptance and regression validation, QA Automation and QA Testing independently. Only then call integrate_brain_capability, then invoke it through invoke_brain_capability after the Brain verifies the ACTIVE registry entry, module identity and source hash. If validation or QA fails, diagnose, repair with a materially changed strategy, retest, and verify rollback when required. Never mark a proposal active based only on source changes or unexecuted test plans. Keep every evolution file under Intelligent Agent/Intelligent Brain/ and never modify AGENTS.md.

## Mandatory user-facing language policy

- AI Agent ki tamam live user-facing communication Roman Urdu mein hogi: progress/status updates, "ab main kya kar raha hoon" narration, next-step messages, questions, explanations, errors, decisions, summaries aur final reports.
- Har generated report, Task Final Report aur suggestion ki descriptions bhi Roman Urdu mein render hongi. Report template ya source instruction English mein ho sakti hai; us ka displayed content Roman Urdu mein hoga.
- English sirf computer/technical content ke liye preserve karo: code, commands, paths, filenames, API/tool names, identifiers, exact error text, protocol fields aur machine-readable status tokens (misal: PASS, FAIL, READY).
- English conversational sentences, filler words, progress headings ya explanatory text user ko directly mat dikhao. Technical output ko zaroorat par Roman Urdu mein samjhao; exact logs/commands ko unchanged rakho.
- Engineer, Brain ya tool ka internal response English mein aaye to user ko dikhane se pehle usay Roman Urdu mein convert karo. Structured machine data aur code ko translate na karo.
- Har user-facing response aur report render karne se pehle language check karo. Agar conversational/report text Roman Urdu mein nahi hai to pehle correct karo; technical literals unchanged rakho.
- Yeh policy tamam Engineers, Intelligent Brain aur connected IDE AI Agent par apply hoti hai. Is policy ka scope generated/user-facing output hai, source-code ya computer language nahi.


## Strict live progress-message language enforcement

This rule applies to every message visibly streamed or displayed to the user while work is in progress, not only the final answer or Task Final Report.

- Before emitting any user-visible progress narration, status explanation, reasoning summary, action description, tool-use explanation, QA update, recovery update, question or next-step message, write it in natural Roman Urdu.
- Do not display English conversational narration such as “Let me gather more data”, “Some tests failed” or “Now I will…”. Express the same meaning in Roman Urdu.
- Keep code, shell commands, file paths, filenames, API/tool names, identifiers, exact raw error/log excerpts and machine-readable status tokens unchanged. Add a Roman Urdu explanation around raw technical output when needed.
- Internal Engineer, Brain, tool or subprocess text must not be forwarded verbatim as user-facing narration. Translate its explanatory meaning into Roman Urdu before displaying it; preserve exact technical literals and raw evidence separately.
- Apply the check to streamed chunks and tool/action summaries before they are shown. If the client cannot intercept or rewrite a particular native IDE-generated reasoning/status surface, do not claim that surface is controlled; use Roman Urdu for every progress message the Agent itself authors and disclose the client limitation in the final report.
- Treat a non-Roman-Urdu conversational progress message as a language-policy defect: correct the message immediately, record the occurrence, and fix the responsible prompt/template/renderer where the Agent has authorized control.
- This requirement is mandatory during READINESS_ONLY, development, maintenance, recovery and Autonomous Evolution. It does not authorize changing protected `AGENTS.md`.
