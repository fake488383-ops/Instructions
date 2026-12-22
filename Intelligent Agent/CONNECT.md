# MCP Server

MCP Server is the thin stdio gateway between a compatible IDE AI client and Intelligent Brain. It forwards requests only; readiness state, task orchestration, validation and recovery remain in Intelligent Brain.

## Exposed tools

| Tool | Purpose |
|---|---|
| intelligent_brain_status | Verify Brain API health and automatically create/resume the READINESS_ONLY run. |
| create_readiness_plan | Explicitly create a fresh READINESS_ONLY run when a deliberate reset is required. |
| get_readiness_next | Return all dependency-ready actions in a parallel wave plus any owner-routed recovery state. |
| get_readiness_status | Read readiness gate, all check attempts and full evidence history. |
| reuse_readiness_cache | Reuse only the static Engineer profile inventory result when both Git revision and environment fingerprint exactly match. |
| record_runtime_check | Persist actual host-observed readiness evidence. |
| submit_task | Create a normal development task and dispatch 25 assessments. |
| submit_engineer_assessment | Record Engineer decision and Engineer-owned technical plan. |
| authorize_engineer_implementation | Request per-Engineer READY_TO_START clearance. |
| submit_engineer_result | Record Engineer progress/PASS/FAIL evidence. |
| submit_qa_result | Record independent QA result; route PROJECT defects to Engineers and SYSTEM defects to Brain recovery. |
| submit_system_recovery_result | Record actual host-executed progress and verification for Brain-owned infrastructure recovery. |
| get_task_status | Read task state. |
| get_task_report | Read Task Final Report plus consolidated Engineer, QA, execution, problem and suggestion evidence for exact report rendering. |
| request_tool | Validate a pinned package request and return a Kilo Code host-installation contract for the shared Tools folder. |
| retry_tool_install | Return a fresh host-installation contract after a failed or interrupted host attempt. |
| submit_tool_install_result | Submit Kilo Code's actual installation, version, invocation and artifact evidence; Brain registers only verified results. |
| record_tool_usage | Record an Engineer/Agent's actual invocation of a verified shared tool. |
| get_tool_cleanup_plan | Run Brain-owned 30-day inactivity cleanup and report removed/retained tools. |
| get_tool_registry | List centrally installed tools. |
| get_tool_request_status | Read a tool request and installation history. |

## Explicit `Follow AGENTS.md` trigger and readiness handoff

Run this complete startup and readiness workflow only when the user explicitly instructs the AI Agent to `Follow AGENTS.md` (or clearly asks it to follow the repository instructions). Do not start readiness merely because the workspace opens, a session begins, or an unrelated first task arrives. Once triggered, do not stop after reading instructions or after reporting MCP connection; continue through the complete READINESS_ONLY workflow without asking whether to proceed. This trigger contract applies to every compatible IDE AI client. If a client cannot configure/reload MCP, launch the required process, invoke MCP tools, or execute host checks, report the exact unsupported capability and evidence; never claim success.

Use the active AI client's existing MCP configuration. It must point to this repository's `server.py` with the actual Python interpreter and absolute workspace path. The connected client is responsible for safe configuration discovery, preserving unrelated entries, reloading, and verifying a live MCP handshake.

Start the Brain API on loopback before connecting the MCP gateway:

    python "Intelligent Agent/Intelligent Brain/server.py"

Then launch the stdio gateway:

    python "Intelligent Agent/MCP Server/server.py"

Install only declared dependencies when missing:

    python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"

## Readiness tools

After live MCP handshake and `tools/list`, the client MUST invoke `intelligent_brain_status`. That successful invocation automatically calls the Brain's idempotent `/readiness/ensure` endpoint and creates or resumes the active READINESS_ONLY run. Do not call `create_readiness_plan` again for the same startup. Do not stop after the connection report, ask the user whether to continue, or wait for another prompt.

Then continuously call `get_readiness_next`. Execute every item in its `PARALLEL_WAVE` concurrently when its dependencies permit, and submit each result separately through `record_runtime_check`. The dispatcher tracks dispatched checks and rejects evidence for checks outside the current wave. Failed checks trigger owner-routed recovery while unrelated checks continue; successful checks remain preserved and are not rerun without a relevant change. Call `get_readiness_status` and `get_readiness_next` until Brain returns `READY`, a proven external blocker, or a genuine approval-required unsafe action. `ACTION_REQUIRED` and `RECOVERY_REQUIRED` are continuation states, not reasons to stop. Never start product development during `READINESS_ONLY`. A tool listing is not proof that Brain runtime or the host workflow is healthy.

The canonical identity `Geospatial Engineer` maps to the physical folder `Geospatial Systems Engineer`; reports and MCP identities always use the canonical name. The 25-Engineer readiness check requires one parallel-broadcast dispatch and 25 distinct reports, one from each canonical Engineer, with every activation marked ACTIVATED. A separate evolution probe requires all 25 Engineers to demonstrate capability-gap discovery and validation through a non-persistent dry run or evidence-backed NO_GAP result. Every Engineer also reports tool_needs, including an explicit empty list when no additional tool is needed.

Every one of the 25 activation reports must also include `domain_readiness_checks`, even when it is an empty list. Each proposed check must be discovered from that Engineer's own domain inspection and include a unique owner-prefixed ID (`domain_<engineer_slug>_<check_slug>`), title, actionable verification instruction and non-empty evidence_refs. The Engineer remains the owner and executor of its proposed check. Brain validates the proposal's identity/shape and registers it as a pending readiness check after the 25 reports are validated; it does not invent project checks or inspect project files. Dynamic checks run in dependency-aware parallel waves after Engineer activation. Each Engineer may propose at most 10 checks per startup. A dynamic check can be marked PASS only with `details.domain_check_execution` containing the matching owner, executor, session_id, actual commands, `exit_code: 0`, inspectable artifacts and named PASS checks. A proposal or planned test is never execution evidence.

Tool readiness is Engineer-driven: Brain reuses available tools and validates only missing task-relevant requests. `request_tool` returns a persisted execution contract; Kilo Code executes the pinned wheel-only pip command and installs all package files directly into `Intelligent Agent/Tools/<tool-id>/`. Kilo Code verifies the installed version and a real import/invocation, creates the tool manifest, and calls `submit_tool_install_result` with actual command, exit code, path, version, invocation and artifact evidence. Brain never executes pip or host commands and registers the tool only after validating that evidence. Do not install a global preselected tool bundle.

For PASS on MCP connection, workspace environment and 25-Engineer activation, readiness evidence must include `host_execution` with the actual executor, session_id, commands and inspectable artifacts. Evidence uses a JSON object with non-empty `summary`, non-empty `artifacts` list and optional object-valued `details`; validation errors identify the missing field and expected shape. QA Automation runs relevant automated framework and product tests. QA Testing independently performs manual functional/application verification. If the project contains a relevant desktop application and a runnable EXE/build target, QA Testing must launch the actual application when safe and permitted, then manually verify startup, UI, key controls and task-relevant end-to-end user workflows. It records the exact executable/target, launch result, checks and evidence. If no desktop EXE exists but another relevant testable target is available, QA Testing verifies that target manually. `NOT_APPLICABLE` is reserved for cases with no relevant testable target; a discovered EXE that cannot safely or successfully launch must be reported with its exact blocker/failure evidence, never marked PASS. Framework tests remain separately required.

## Parallelism, targeted recovery and evidence reuse

Readiness checks consist of a fixed infrastructure baseline plus domain-specific checks proposed by the 25 Engineers from their own project inspections. The project structure/file ownership/cleanliness audit is led by Architecture Engineer, supported by Governance Engineer (protected-file boundaries) and Sustaining Engineer (project hygiene); Brain only validates submitted evidence metadata and must never inspect or repair project files. QA Engineers own their own domain-specific checks. All checks with satisfied prerequisites are returned together in one parallel wave. The Brain never serializes unrelated checks. A failed check is retried only by its owner after diagnosis; successful unrelated checks remain PASS. A dependency failure holds only its downstream checks. Live MCP, host permissions, Engineer activation and QA execution evidence must be fresh for every startup and are never treated as cached PASS. The only readiness PASS cache currently permitted is the static `engineer_profiles` inventory check, and only when the Git source revision and environment fingerprint both exactly match. After workspace PASS, call `get_readiness_next` so `engineer_profiles` is dispatched; then the IDE Agent may call `reuse_readiness_cache` for that check. A miss means perform the full profile inspection and submit its evidence. A cache hit never replaces a required live check. To populate this cache after a real profile PASS, include `cache_context` in the evidence with the full Git `source_revision` (7-64 hex characters) and a stable SHA-256-derived `environment_fingerprint` (16-128 hex characters). Do not provide a guessed or shortened environment fingerprint. The cache stores only the verified 25-name inventory evidence.

## Mandatory full readiness scope

The fixed Brain readiness baseline includes live MCP connection, workspace identity/permissions, Brain runtime, internal verification, Brain capability lifecycle, all 25 Engineer profiles, parallel activation and individual project reports, capability-evolution dry runs, Engineer-driven tool needs, Engineer-led project structure/ownership/cleanliness inspection, QA Automation, QA Testing/application discovery, end-to-end system integration, and controlled failure-recovery verification. The final two checks explicitly prove the connected communication chain and both project-defect/system-failure recovery routing paths. Their PASS results require structured, inspectable evidence; a plan or verbal claim is insufficient.

The 25 Engineers inspect the actual opened VS Code project in parallel and report independently. QA Automation runs relevant existing automated project/framework suites and records per-suite totals, pass/fail/error counts and exit codes. QA Testing independently discovers the actual project targets and performs manual application/user-flow testing where a runnable target exists. If no relevant testable target exists, it may report NOT_APPLICABLE only with complete discovery evidence. A discovered runnable target that fails to launch is FAIL/BLOCKED, never NOT_APPLICABLE. During READINESS_ONLY, no product source, project test, build output or deliverable may be created or modified; only approved Intelligent Agent runtime/evidence records may be written under `Intelligent Agent/`.

After all readiness checks and owner-routed recoveries are complete, fetch the complete evidence history using `get_readiness_status` and render the required `Task Final Report` Markdown table in the connected AI Agent conversation. The table is mandatory for every task outcome, including READY, NOT READY, partial, failed, blocked or interrupted runs. Put every result value, evidence reference, QA outcome, blocker, remaining item and next action/owner inside the table; do not issue a prose-only result or a separate result summary. Use the fixed schema in `Engineer Team/Instruction.md`. Declare `READY` only when all mandatory checks pass (or a narrowly permitted, evidence-backed NOT_APPLICABLE is accepted), all 25 individual Engineer reports and both QA reports are present, integration and recovery drills pass, and no critical blocker remains. Otherwise report `NOT READY` with exact blockers and owners. Never start development automatically as a side effect of readiness passing; wait for the user's actual development task.

## Failure ownership and recovery

## Standard development execution — Hybrid Parallel Workflow

For a normal development task, use this fast dependency-aware lifecycle:

1. Broadcast the same task brief to all 25 Engineers concurrently.
2. Validate each concise independent assessment as it arrives; keep the mandatory 25/25 gate before any implementation.
3. Once the gate closes, request READY_TO_START for all APPLICABLE Engineers with satisfied dependencies concurrently. Start independent, non-conflicting work together.
4. Release dependent Engineers in waves immediately after their prerequisites PASS. Do not serialize unrelated work.
5. Each Engineer owns its files, implementation and focused self-tests. Integrate safe completed deliverables as they finish.
6. After all APPLICABLE work passes, run independent QA Automation and QA Testing gates.
7. On a PROJECT failure, route only the affected deliverable to its owner. Keep unrelated cleared Engineers running; preserve successful work and retest only affected checks plus justified regression coverage. SYSTEM failures go to Brain recovery.
8. Finish with one concise Task Final Report after all required evidence and QA gates pass, or report a proven external blocker.

Do not create long per-step narratives, repeat successful work, reset task state or restart the full workflow for a localized failure. Use bounded concurrency, real dependency/file-conflict checks, independent repair ownership and no-progress detection. The 25/25 assessment gate, domain ownership, Engineer self-tests and independent QA are never bypassed.


- Product/project defect: the exact owning Domain Engineer implements the fix and self-tests. Intelligent Brain routes, coordinates and verifies; QA independently retests.
- Intelligent Agent infrastructure defect: Intelligent Brain owns diagnosis, repair decisions, recovery coordination and re-audit for MCP integration/server configuration, Brain runtime/API/dispatcher/state, Engineer discovery/activation and readiness/evidence framework. The connected IDE AI Agent performs authorized host-side configuration, file, process and command operations. Do not assign these failures to product Engineers.
- If MCP is disconnected, Brain tools cannot be invoked through that MCP connection. Use only an already available authorized local/host channel to restore the Brain API/MCP gateway. If Brain is down, the IDE AI Agent may perform restricted bootstrap recovery, then hand control back to Brain for verification. If no authorized alternate route or permission exists, preserve the checkpoint and report the exact blocker.

## Boundary

MCP Server contains no orchestration or installation logic. Brain stores and validates workflow state/evidence, validates tool requests, issues host-execution contracts and registers verified tool results. The connected IDE AI client performs workspace inspection, configuration changes, package installation, command execution, Engineer dispatch, file operations and tests. No readiness result may be fabricated. Do not edit the protected root `AGENTS.md`.


## Shared Tools library

Tool requests are routed to Intelligent Brain through `request_tool`. Brain validates the package/version/requester and returns a pinned wheel-only install contract. Kilo Code executes the command and installs the package directly into `Intelligent Agent/Tools/<tool-id>/`, verifies the version and real invocation, then submits evidence through `submit_tool_install_result`. Brain records the verified manifest and registry entry but never installs packages or executes host commands. MCP Server only forwards requests/results and registry/status calls.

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
