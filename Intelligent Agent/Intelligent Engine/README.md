# Intelligent Engine

Intelligent Engine is the single central coordinator of Intelligent Agent. It owns workflow preparation, task coordination policy, architecture-aware decisions, QA gating, and evidence-based reporting. It does not replace the connected IDE AI Agent as the reasoning and host-execution actor, and it does not turn the MCP Server into a second brain.

## Component boundaries

- **Intelligent Engine:** Owns task lifecycle, readiness decisions, Engineer selection/coordination, QA gates, repair/retest decisions, and evidence-based completion.
- **Connected IDE AI Agent:** Performs contextual reasoning, code editing, commands, builds, tests, and other authorized host-side operations.
- **MCP Server:** Provides the MCP connection and authorized host-capability gateway. It may store raw readiness/task evidence, but it does not plan tasks, select/coordinate Engineers, enforce QA gates, decide completion, or generate report files.
- **Engineer Team:** Provides domain ownership and specialist assessment. Final QA owners are QA Automation Engineer and QA Testing Engineer.

## Problem ownership

The 25 Engineers solve development-task problems only within their own domains, including coding defects and corrections. They do not troubleshoot or repair Intelligent Agent infrastructure. Intelligent Engine handles system-level and host-side issues such as Engineer activation, dispatch, MCP/Engine communication, workflow and configuration, and coordinates authorized repairs through the connected IDE AI Agent.

## Module map

| File or directory | Current responsibility |
|---|---|
| agent.py | CLI entry point for readiness-only checks and task workflow preparation |
| workflow.py | Routes Follow AGENTS.md to readiness-only evaluation; prepares normal task requests and invokes due lifecycle cleanup |
| planner.py | Validates the prompt and creates a task identity/request |
| Core/task_manager.py | Creates task IDs and initial task metadata |
| executor.py | Validates structured results returned by direct MCP host-tool calls; no Agent Adapter layer |
| architecture_manager.py | Inspects project layout and validates destination containment |
| tool_manager.py | Assesses task-driven tool needs, records verified usage metadata, and identifies safe 30-day-unused candidates; the folder itself is passive |
| qa_manager.py | Gates final QA on selected Engineer self-tests, routes structured QA findings to Engine-owned repair assignments, and creates two-role retest plans |
| report_manager.py | Builds a CLI Markdown Task Final Report string; never writes a report file |
| readiness_manager.py | Evaluates raw MCP readiness evidence and owns the Development Ready decision |\n| learning_manager.py | Stores verified lessons and gates self-improvement proposals on regression evidence and rollback references |
| config.py | Resolves Core, Engineer Team, MCP Server, and runtime paths |

## Reporting and execution contract\n\n- Every selected Domain Engineer submits one structured, evidence-backed work report to Intelligent Engine through the MCP report tool. Engineers do not report to one another or to QA.\n- QA Automation Engineer and QA Testing Engineer submit independent reports to Intelligent Engine through their QA evidence tools.\n- MCP stores raw task evidence only. Intelligent Engine reads and evaluates the evidence, assigns repairs, decides the next stage, and owns the final result.\n- Host/operating-system/CLI/MCP/Intelligent Agent infrastructure issues are diagnosed and coordinated by Intelligent Engine, then carried out by the connected AI Agent through authorized MCP host capabilities. They are not assigned to a Domain Engineer unless evidence identifies a genuine product-domain defect.\n- The connected AI Agent performs the actual contextual Engineer activation, command execution, builds, launches, tool installation/removal, and QA interaction. Engine modules validate evidence and return the next required action; their presence alone is not proof of live execution.\n- The final Task Final Report is rendered in the AI Agent CLI/conversation, not written as a report file.\n\n## Fast development workflow

Normal development tasks use the `FAST_SELECTIVE_PARALLEL` policy returned by `workflow.py`.

1. Inspect only the project areas relevant to the request; reuse findings during the task instead of repeating broad scans.
2. Select the minimum relevant Domain Engineers. Do not activate all 23 for an ordinary development task.
3. Decompose work into owned deliverables and identify file/resource conflicts and dependencies.
4. Dispatch independent work in parallel when host capacity and non-overlapping ownership permit it. Keep dependent or conflicting work sequential.
5. Reuse concise shared context and batch independent MCP calls. Avoid per-action polling, duplicate tool discovery, repeated planning, and unnecessary round trips.
6. Each selected Domain Engineer performs its basic self-test. Final QA starts after selected Engineer self-tests are resolved.
7. QA Automation Engineer and QA Testing Engineer run their independent final-QA tracks in parallel when their activities do not conflict.
8. Route only evidenced defects to the responsible Domain Engineer. After the fix and its self-test, retest both QA tracks for affected acceptance criteria; broaden regression only when risk or shared changes justify it.
9. Diagnose failures before retrying. A hard blocker is reported with evidence rather than repeatedly executing the same failed action.

Parallel execution must never violate dependencies, shared-file ownership, project permissions, or host resource limits. Speed must not be achieved by skipping tests or weakening evidence requirements.

## Current implementation status

The MCP Server now exposes `autonomous_workflow_contract`, bounded project test/build commands, managed Python package installation and workspace-contained EXE launch. The connected IDE client must execute these tools and perform GUI interactions; these capabilities do not force a client model to continue if it ignores MCP instructions. Live end-to-end autonomy still requires verification on the user's host.

- readiness_manager.py evaluates the MCP session's raw evidence; all 25 Engineer records must be PASS and all mandatory runtime checks must pass before Development Ready. NO_CHANGE does not count as initial activation proof. QA Automation PASS now requires structured command/exit-code/pass/fail evidence. QA Testing PASS and desktop GUI PASS require a real artifact launch plus successful interaction evidence. Project inspection or a PASS label alone is rejected.
- workflow.py routes Follow AGENTS.md into readiness-only evaluation. For normal prompts it returns a FAST_SELECTIVE_PARALLEL execution contract: minimum relevant Engineer selection, dependency-aware parallel groups, batched independent MCP calls, scoped context, checkpoint-based evidence collection, parallel final QA, and targeted repair/retest. The contract is consumed by the connected IDE AI Agent; the presence of the contract is not proof of live dispatch or execution.
- planner.py records a task request; detailed reasoning and plan refinement are supplied by the connected IDE AI Agent.
- executor.py validates structured results after the connected IDE AI Agent invokes MCP tools directly. There is no separate Agent Adapter layer. The IDE client remains the actor that reasons, selects tools and performs host operations.
- coordination_manager.py validates Engineer report envelopes, checks the Engineer self-test gate, checks both QA reports, routes domain defects back to Engine-owned assignments, and distinguishes host-level operations for the connected AI Agent. It makes decisions from evidence; it does not perform host actions.\n- qa_manager.py validates evidence supplied for selected domain Engineer self-tests and both final-QA results; it accepts NOT_APPLICABLE only with a reason and evidence. It converts structured QA findings into Engine-owned Domain Engineer assignments and requires both QA roles to retest after evidence-backed fixes. It does not itself dispatch or launch Engineers. Normal tasks include only relevant domain Engineers; all 25 are checked during initial readiness only.
- Initial Follow Agent readiness verification does not install a predefined QA toolset. QA tools are selected and installed only when the actual project/task requires them; the connected IDE AI Agent performs permitted host operations and supplies evidence.
- report_manager.py builds and renders a Markdown Task Final Report string for the connected AI Agent to print in its CLI. It never writes a report file and does not independently verify host execution.
- `Tool Manager/` is the shared tool storage location, not a second brain. Engineers discover tools first; task-required Python packages can be installed through MCP `install_python_packages` into `Tool Manager/python-packages/`, never globally. `tool_manager.py` records verified usage and identifies safe 30-day-unused candidates; deletion still requires dependency/consumer checks. Actual installation and use require captured host execution evidence.
- QA Automation Engineer owns final end-to-end automated testing; QA Testing Engineer owns final end-to-end manual/application testing. These are the designated final QA gates, distinct from each Domain Engineer's basic self-tests. If a runnable EXE/application exists, QA Testing must launch the current build and perform real interactions; if the artifact is missing but a supported build target exists, Engine must route a build task before accepting QA. QA Automation must execute real test commands. Neither role can pass by inspecting project structure or merely writing a report.

## Mandatory Task Final Report

Whenever the Intelligent Agent pauses, stops, or yields control after performing task work—including implementation, initial Follow Agent verification, QA, a blocked attempt, or an interrupted workflow—it must render a **Task Final Report** as a clearly formatted Markdown table directly in the connected AI Agent's CLI/conversation output. This is a permanent display requirement, not an optional summary. **Do not create, save, or update a report file** (`TASK_FINAL_REPORT.md` or otherwise) unless the user explicitly requests a file.

The table must be displayed even when the task is incomplete, blocked, failed, or awaiting an external action. It must never imply success without evidence. Render it before yielding control; do not write it to disk by default. Include, where applicable:

| Report field | Required information |
|---|---|
| Task | Task ID and concise task description |
| Overall status | COMPLETED, PARTIALLY COMPLETED, BLOCKED, FAILED, or IN PROGRESS / PAUSED |
| Work performed | Actual changes/actions and responsible Engineer(s) |
| Verification | Checks/tests run and evidence-backed PASS/FAIL/BLOCKED results |
| QA Automation | Result and evidence, or explicit NOT RUN / NOT APPLICABLE reason |
| QA Testing | Result and evidence, or explicit NOT RUN / NOT APPLICABLE reason |
| Blockers | Exact unresolved issue, missing capability, or dependency; write NONE if none |
| Remaining work | What is still required, or NONE |
| Next action | The next concrete action and its owner, or WAITING / NONE |

Use the exact heading **Task Final Report**. Put the report table at the end of each work session before yielding control. For initial Follow Agent verification, include the live MCP/Engine/25-Engineer checks. Do not install or report a predefined QA tool baseline; identify task-specific tools only when relevant. A report is required even if verification cannot get past the first check. Do not replace the table with a prose-only response.

## Path and runtime rules

All Intelligent Agent-owned source, configuration, test scripts, test cases, fixtures, test data, QA evidence, logs, temporary files, and generated artifacts must remain under `Intelligent Agent/` in their designated subfolders. Product source code remains in its established product directories. Never create test-related or generated files in the repository root. A Task Final Report is CLI output only, not a persisted artifact unless explicitly requested.

Paths are derived from this directory through config.py:

- AGENT_ROOT: this Intelligent Engine directory.
- SYSTEM_ROOT: parent Intelligent Agent directory.
- REPOSITORY_ROOT: repository root.
- ENGINEER_TEAM_ROOT: Intelligent Agent/Engineer Team/.
- MCP_SERVER_ROOT: Intelligent Agent/MCP Server/.
- Internal runtime task metadata and operational records remain under Intelligent Engine/runtime/. Do not persist Task Final Report tables as files.

Do not hardcode the old Central Brain path. Tool Manager is the canonical shared tool directory described above. Keep the root AGENTS.md unchanged.

## Verification boundary

A successful import, unit test, MCP tool response, or generated plan is evidence only for that specific check. Do not report live AI-agent connectivity, Engineer execution, final QA, or end-to-end completion unless the corresponding operation has actually run and produced evidence.

Run Engine unit tests from this directory with `python -m unittest discover -s tests -v`. Run MCP Server unit tests from `MCP Server/` with the same command. Passing unit tests do not replace live Kilo Code, Engineer activation, application launch, or end-to-end QA verification.

## Automatic resource and lifecycle management

Intelligent Engine owns ongoing cleanup and resource-lifecycle coordination. The retention limit is **30 calendar days only**; do not configure 60-day, 90-day, or indefinite retention for routine operational data.

- Automatically remove Intelligent Agent runtime logs, temporary files, transient execution artifacts, and routine task/QA reports once they are older than 30 days.
- Run the due check at workflow boundaries and execute cleanup when at least 24 hours have elapsed since the last successful run. Record cleanup summaries and failures. A host-level scheduled task is not currently claimed.
- Intelligent Engine reviews tool usage continuously. After 30 consecutive days without use, it may delete/uninstall the tool only after checking active tasks, all Engineer consumers, project references, dependencies, rollback needs, and actual task requirements. The Engineer or Intelligent Engine performs the actual host-side deletion; the Tool Manager folder performs no action.
- `tool_manager.py` provides `record_tool_usage()` and `unused_tool_candidates()` for verified usage metadata under `Intelligent Engine/runtime/tool_usage.json`. The functions record only when called with evidence after a real host invocation; they do not independently observe all host tool usage. Do not delete a shared tool while any Engineer or active project task needs it.
- Cleanup is strictly limited to Intelligent Agent-managed runtime data and approved managed tool installations/environments. Intelligent Engine authorizes and coordinates tool cleanup; an Engineer or Intelligent Engine executes it through the connected host agent. Never delete project source, user files, credentials, unrelated machine software, active-task evidence, or data outside authorized managed roots.
- A 30-day retention limit does not mean deleting a still-open defect's only evidence: preserve the minimum required evidence while the task is active, then apply the 30-day expiry from task closure. Do not preserve routine data indefinitely.
- Report cleanup counts, reclaimed storage, retained active items, tool removals, and blockers to the Intelligent Engine. Failed cleanup must be reported, not silently ignored.


## Automatic Follow AGENTS.md execution handoff

Follow AGENTS.md is the only user trigger. prepare_workflow() returns a structured execution_directive for the connected VS Code AI Agent: live MCP verification, local audit, all 25 Engineer role assessments in canonical order, every required runtime check, evidence submission, Engine checkpoint evaluation, and the repair/retest loop. The connected AI Agent must consume and execute this directive in the same task; it must not stop after printing a readiness snapshot or ask the user for a second prompt.

After each evidence batch, the connected agent runs the Intelligent Engine CLI with --readiness-status. Intelligent Engine evaluates persisted MCP evidence and returns the exact remaining Engineer roles, runtime checks, and next action. This checkpoint does not itself execute host operations; those are performed by the connected VS Code AI Agent through MCP.

The initial flow is readiness-only. AGENTS.md is protected and must never be edited, moved, renamed, or deleted. No product feature development or report-file creation is allowed during this stage. The Task Final Report is rendered in the conversation only.
