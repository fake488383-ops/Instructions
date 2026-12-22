# Engineer Reporting Contract

Intelligent Brain is the single operational owner of task-brief analysis, Engineer activation, assessment collection, coordination, implementation routing, recovery and final evidence validation. It does not decide domain applicability or create/replace technical plans. Each Engineer independently decides its own applicability and creates its own domain-specific technical plan when APPLICABLE. MCP Server only transports authorized capability requests and stores raw evidence. No Engineer reports to another Engineer or takes cross-domain ownership.

## Individual activation and readiness-inspection report (mandatory)

During initial `READINESS_ONLY`, Intelligent Brain broadcasts activation to all 25 Engineers simultaneously. Each Engineer independently inspects only its own domain and submits one separate report directly to Intelligent Brain. The connected IDE AI Agent may dispatch the 25 requests concurrently; it must not wait for one Engineer before activating another. Intelligent Brain waits until all 25 individual reports have been received and validated (25/25).

Every readiness report contains these three main parts, plus the structured evolution-probe and tool-needs evidence described below:
- `activation_status`: `ACTIVATED` or `ACTIVATION_FAILED`;
- `inspection`: the Engineer's `domain`, `inspected_paths`, `existing_assets`, and `missing_items`;
- `findings`: clear evidence-backed statements about what exists, what is missing, and any risks or blockers.

Also include `engineer_name` (matching `engineer`), a unique `execution_id`, non-empty inspectable `evidence`, `risks`, `missing_requirements`, `improvement_proposals`, and `no_product_changes: true`. The `inspection.inspected_paths` list must identify the paths actually inspected; empty asset/missing-item lists are valid when supported by the findings. Empty folders, absent source code, absent tests, or absent runnable applications are recorded as findings; they are not activation failures and do not require separate READY/NOT_READY or APPLICABLE/NOT_APPLICABLE readiness labels. An Engineer is counted as activated only when its actual role-specific inspection report and evidence validate. A missing or failed activation/report remains outstanding and must be retried or reported as blocked with exact evidence.

Each of the 25 reports also carries two readiness-only fields:

- `evolution_probe`: `status` is `PASS` or evidence-backed `NO_GAP`; include the discovery/validation `method`, inspectable `evidence`, and `persistent_changes: []`. This is a non-persistent dry-run proving the Engineer can inspect its own capability gaps and validate a proposed improvement path. Do not mutate product files, permanent capabilities, instructions or permissions during READINESS_ONLY.
- `tool_needs`: an explicit list of genuinely required tools, or an empty list. Each need includes a unique `tool_id`, task/domain `reason`, and exact `package` plus pinned `version` for a managed Python package. Host tools identify their actual host capability and version where available. Brain deduplicates shared requests. Brain reuses existing tools and validates only missing justified requests. Kilo Code executes the install contract directly into `Intelligent Agent/Tools/<tool-id>/`, verifies the pinned version and real invocation, then submits evidence through `submit_tool_install_result`; Brain registers only verified tools.

The 25 Engineer activation check, evolution-probe check and tool-needs check are separate evidence gates. All three require 25 unique canonical Engineer reports. A successful dispatch request alone does not prove activation; each individual report and observable broadcast evidence are required.

This simplified readiness report applies only to initial `READINESS_ONLY`. During a separately authorized DEVELOPMENT task, each Engineer still makes its own task-specific `APPLICABLE`/`NOT_APPLICABLE` assessment and supplies its own technical plan when applicable.

## Mandatory 25/25 assessment gate
All 25 Engineers first submit independent assessments containing their own APPLICABLE/NOT_APPLICABLE decision, domain findings, risks, missing requirements and improvement proposals. Every APPLICABLE Engineer must include a non-empty `technical_plan` that it created for its own domain; NOT_APPLICABLE Engineers submit a rationale and no implementation plan. Intelligent Brain validates and coordinates these independent decisions/plans but must not author or override them. No implementation begins until all 25 independent assessments are collected and validated (25/25 global start gate). After that gate, each APPLICABLE Domain Engineer still requires its own dependency-based READY_TO_START clearance. An APPLICABLE Domain Engineer may begin only its own deliverable after its valid domain plan and dependency declaration are accepted and Intelligent Agent issues `READY_TO_START` clearance for that deliverable. Only APPLICABLE Domain Engineers follow their own plans and implement.

## Standard execution model — Hybrid Parallel Workflow

This is the required workflow for every normal development task. It is parallel by default and dependency-aware; it is not a 25-step sequential pipeline.

1. **One task broadcast:** Intelligent Brain sends the same task brief, constraints, acceptance criteria and project context to all 25 Engineers concurrently.
2. **Fast independent assessment:** Each Engineer immediately inspects only its own domain and returns one concise, evidence-backed assessment: APPLICABLE, REVIEW_ONLY or NOT_APPLICABLE; findings, risks, missing requirements, planned files and explicit execution dependencies where applicable. Brain validates reports as they arrive and updates the task state immediately. Do not wait to begin report validation or dependency analysis. However, no implementation starts before the complete, validated 25/25 gate.
3. **Parallel start after the gate:** As soon as 25/25 is valid, Intelligent Agent submits READY_TO_START clearance requests concurrently for every APPLICABLE Engineer whose declared dependencies are already PASS. Do not request or grant clearance one Engineer at a time. All independent, non-conflicting deliverables start together.
4. **Dependency waves only where needed:** An Engineer with unfinished declared prerequisites waits; unrelated ready Engineers continue. When a prerequisite reports PASS, immediately request clearance for its waiting dependants. Never make an independent Engineer wait for an unrelated deliverable.
5. **File ownership and integration:** Before dispatch, validate planned-file ownership. Overlapping planned files must be resolved by the Engineers through revised domain-owned plans before either writes the conflicting file. Integrate completed independent deliverables as they finish; do not wait for unrelated work to finish before integrating safe, non-conflicting results.
6. **Self-test and compact progress:** Each implementing Engineer performs its own focused tests and submits concise progress/evidence updates. Brain tracks completion centrally; do not generate long narrative reports for every small step.
7. **Independent final QA:** After all APPLICABLE deliverables and their self-tests pass, run QA Automation and QA Testing as separate independent QA gates. Each chooses checks appropriate to the actual task and reports evidence to Brain.
8. **Targeted repair loop:** A QA or Engineer failure is routed to the exact owning Domain Engineer. Only that owner repairs and self-tests the affected deliverable; unrelated completed work is preserved. Re-run affected tests plus relevant regression checks, then repeat the required independent QA gates. A SYSTEM/infrastructure failure is routed to Intelligent Brain, with authorized host execution by the connected IDE AI Agent.
9. **Completion:** Finish only when all APPLICABLE deliverables pass, all required dependencies are satisfied, both required QA gates pass, and Brain validates fresh evidence. Report one concise Task Final Report.

### Concurrency and recovery rules

- The 25/25 assessment gate is mandatory; it must never be bypassed to gain speed.
- Parallelize independent assessments, READY_TO_START requests, implementation deliverables, Engineer self-tests and independent checks. Use bounded concurrency based on available host resources.
- Serialize only genuine dependencies, conflicting file ownership, shared non-concurrent resources or safety constraints.
- A failure by one Engineer must not globally pause unrelated Engineers. Maintain independent repair ownership per affected Engineer; permit already-cleared unrelated deliverables to continue.
- Do not restart the whole task, repeat successful work, reset the task database or rerun every test for a localized defect. Preserve checkpoints and successful evidence; rerun the smallest affected test set plus justified regression coverage.
- Do not blindly retry an unchanged failed action. Change the diagnosis/strategy, apply operation timeouts/backoff and detect no-progress loops.
- QA findings are routed by Intelligent Brain, not by QA Engineers. QA never repairs product code or directly assigns another Engineer.
- Keep the existing single Brain orchestrator, 25 canonical Engineers, thin MCP gateway, domain ownership and protected-file rules. This workflow adds no extra Engineer or orchestration service.

## Domain Engineer reports
Each selected Domain Engineer submits a structured report through MCP tool `submit_engineer_report`:
- `task_id`, `engineer_name`, `status`
- `completed_work`, `files_changed`
- `self_test_outcome`, `self_test_checks`, `self_test_evidence`
- `evidence`, `issues`, and `rationale` where applicable

PASS requires actual completed work, executed self-tests, and evidence. NO_CHANGE requires a reason. FAIL and BLOCKED require evidence. The Engine decides whether the report is accepted and what happens next.

## Independent QA reports
- QA Automation Engineer submits through `record_automation_qa`.
- QA Testing Engineer submits through `record_manual_qa`.
- Both include actual executed `checks`, `evidence`, and structured `findings` when a defect is found.
- QA reports only to Intelligent Brain. QA does not assign Engineers or repair product code outside QA-owned test assets.

### QA Testing — desktop application evidence

QA Testing Engineer owns independent manual/application verification. Its PASS report includes actual executed commands, complete `application_discovery` (`complete: true`, `targets`, and non-empty `searched_paths`) and named manual checks. If discovery identifies a relevant desktop application or `.exe` target, QA Testing must launch that exact target when safe and permitted. The report must include `application_launch.status: PASS`, the exact `target_path`, the actual launch command (also present in the top-level executed `commands`), inspectable launch/log artifacts, and named PASS `manual_checks` for startup, UI/controls and task-relevant user workflows. Brain rejects a desktop-application PASS without this launch evidence. If no desktop EXE exists but another relevant testable target is available, verify that target manually. `NOT_APPLICABLE` is reserved for cases with no relevant testable target. If a discovered EXE cannot safely or successfully launch, report the exact blocker/failure evidence and do not claim PASS.

## Repair and host-operation ownership

**Mandatory ownership split:**
- Product/project defects (domain source, product configuration, application behavior, product build or product tests) are repaired by the exact responsible Domain Engineer. Intelligent Brain diagnoses the evidence, routes/reactivates that Engineer, coordinates and verifies; the Engineer implements and self-tests.
- Intelligent Agent infrastructure defects (MCP integration/server, Brain runtime/API/dispatcher/state, Engineer discovery/activation, orchestration, readiness framework, shared evidence pipeline or shared tool-management framework) are owned by Intelligent Brain. Brain diagnoses, decides the repair, coordinates recovery and re-audits; the connected IDE AI Agent performs authorized host/file/process/command operations. Never route these infrastructure defects to a product Engineer.
- If MCP is disconnected, MCP tools are unavailable through that connection. Restore it only through an already available authorized local/host route; if Brain is down, the IDE AI Agent may perform restricted bootstrap recovery and then hand control back to Brain for verification. Without an alternate authorized route or required permission, preserve the checkpoint and report the exact hard blocker.
- A BLOCKED status is terminal for the current recovery attempt only when evidence proves a genuinely external missing credential, permission, administrator authority, hardware, external service or host capability. An ordinary failed connection/activation is a recoverable system failure and must be diagnosed, repaired and reverified.

A failure report is an internal recovery signal, not a terminal response to the user; the system must continue recovery rather than stop at reporting the failure.
- The assigned Engineer repairs, rebuilds where applicable, self-tests, and submits an updated report.
- QA independently reruns affected checks and reports again to Intelligent Brain. If any check still fails, Brain diagnoses the new evidence, changes the repair strategy/owner as needed, and repeats repair, self-test and QA retest until all mandatory checks pass or a genuine hard blocker is proven.
- Host/OS/CLI/process/MCP/Intelligent Brain infrastructure work is coordinated by Intelligent Brain and carried out by the connected AI Agent through authorized MCP capabilities. Do not misroute host-only work to a Domain Engineer. If the Brain runtime itself is unavailable, the connected IDE AI Agent may perform restricted bootstrap recovery using already available authorized host capabilities, then must hand control back to the Brain for verification. If MCP is unavailable, use only an already available authorized alternate channel to restore it; never claim unavailable operations succeeded.
- MCP stores raw reports and evidence only. It does not orchestrate or decide outcomes.

## Final report
Intelligent Brain evaluates all Engineer and QA reports and produces the Task Final Report table in the connected AI Agent CLI/conversation. Do not create a report file unless the user explicitly asks for one.


## Mandatory autonomous recovery-until-PASS policy

A FAIL, timeout, missing activation acknowledgement, failed Engineer, MCP disconnection, Brain/runtime startup failure, failed build or failed test is a recovery trigger—not an automatic terminal outcome.

For every recoverable failure, the system must continue this cycle:
1. Capture exact logs, command output, status and evidence.
2. Diagnose the root cause; do not repeat an unchanged failed action.
3. Assign the repair to the owning Domain Engineer or the connected IDE AI Agent for authorized host/MCP/runtime work.
4. Apply a safe, authorized repair; preserve checkpoints and roll back unsafe changes.
5. Run the owner's self-test, then targeted tests and relevant regression tests.
6. Run independent QA/re-audit where applicable and validate fresh evidence.
7. If anything still fails, update the diagnosis/repair strategy and repeat.

There is no fixed retry-count limit for recoverable failures. Use backoff, per-operation timeouts, resource limits and no-progress detection to prevent busy loops. Do not stop simply because an initial attempt failed. The task reaches READY/PASS only when every mandatory check has fresh, inspectable PASS evidence.

If Intelligent Brain cannot start, the connected IDE AI Agent enters restricted bootstrap recovery to restore the Brain runtime through already available authorized capabilities; once restored, the Brain resumes ownership and verifies the recovery. If a required MCP/host capability, credential, administrator permission, physical resource or external service is genuinely unavailable, or further action would be unsafe, mark the affected gate BLOCKED, state the exact intervention needed and preserve all remaining work/checkpoints. This is a genuine hard blocker, not a successful completion. Never fabricate PASS, hide a failure or silently abandon the recovery loop.

Failure reports remain internal control/evidence records during recovery. The user receives the final Task Final Report after all mandatory checks pass, or a truthful BLOCKED report only when a genuine hard blocker prevents further authorized progress.

## Mandatory user-facing language policy

- AI Agent ki tamam live user-facing communication Roman Urdu mein hogi: progress/status updates, "ab main kya kar raha hoon" narration, next-step messages, questions, explanations, errors, decisions, summaries aur final reports.
- Har generated report, Task Final Report aur suggestion ki descriptions bhi Roman Urdu mein render hongi. Report template ya source instruction English mein ho sakti hai; us ka displayed content Roman Urdu mein hoga.
- English sirf computer/technical content ke liye preserve karo: code, commands, paths, filenames, API/tool names, identifiers, exact error text, protocol fields aur machine-readable status tokens (misal: PASS, FAIL, READY).
- English conversational sentences, filler words, progress headings ya explanatory text user ko directly mat dikhao. Technical output ko zaroorat par Roman Urdu mein samjhao; exact logs/commands ko unchanged rakho.
- Engineer, Brain ya tool ka internal response English mein aaye to user ko dikhane se pehle usay Roman Urdu mein convert karo. Structured machine data aur code ko translate na karo.
- Har user-facing response aur report render karne se pehle language check karo. Agar conversational/report text Roman Urdu mein nahi hai to pehle correct karo; technical literals unchanged rakho.
- Yeh policy tamam Engineers, Intelligent Brain aur connected IDE AI Agent par apply hoti hai. Is policy ka scope generated/user-facing output hai, source-code ya computer language nahi.
