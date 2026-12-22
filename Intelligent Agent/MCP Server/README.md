# MCP Server

MCP Server is the thin stdio gateway between a compatible IDE AI client and Intelligent Brain. It forwards requests only; readiness state, task orchestration, validation and recovery remain in Intelligent Brain.

## Exposed tools

| Tool | Purpose |
|---|---|
| intelligent_brain_status | Verify Brain API health and create/resume the READINESS_ONLY run. |
| create_readiness_plan | Start a persisted READINESS_ONLY run without creating a development task. |
| get_readiness_next | Return every dependency-ready action in the next parallel wave, including dynamic Engineer-discovered checks. |
| get_readiness_status | Read readiness gate and evidence history. |
| record_runtime_check | Persist actual host-observed readiness evidence. |
| submit_task | Create a normal development task and dispatch 25 assessments. |
| submit_engineer_assessment | Record Engineer decision and Engineer-owned technical plan. |
| authorize_engineer_implementation | Request per-Engineer READY_TO_START clearance. |
| submit_engineer_result | Record Engineer progress/PASS/FAIL evidence. |
| submit_qa_result | Record independent QA result; PROJECT routes to the Domain Engineer and SYSTEM routes to Brain recovery. |
| submit_system_recovery_result | Record host-executed progress/result for Brain-owned infrastructure recovery. |
| get_task_status | Read task state. |
| get_task_report | Read Task Final Report and consolidated evidence needed for its exact sections. |
| request_tool | Validate a pinned package request and return a Kilo Code host-installation contract for the shared Tools folder. |
| retry_tool_install | Return a fresh host-installation contract after a failed or interrupted host attempt. |
| submit_tool_install_result | Submit Kilo Code's actual install, version, invocation and artifact evidence; Brain registers only verified results. |
| get_tool_registry | List centrally installed tools. |
| get_tool_request_status | Read a tool request and installation history. |

## Startup

Use the active AI client's existing MCP configuration. It must point to this repository's `server.py` with the actual Python interpreter and absolute workspace path. The connected client is responsible for safe configuration discovery, preserving unrelated entries, reloading, and verifying a live MCP handshake.

Start the Brain API on loopback before connecting the MCP gateway:

    python "Intelligent Agent/Intelligent Brain/server.py"

Then launch the stdio gateway:

    python "Intelligent Agent/MCP Server/server.py"

Install only declared dependencies when missing:

    python -m pip install -r "Intelligent Agent/MCP Server/requirements.txt"

## Readiness tools

After live MCP handshake and a successful `intelligent_brain_status` invocation, Brain automatically creates/resumes the active READINESS_ONLY run. The client repeatedly calls `get_readiness_next`, executes every action returned in its parallel wave concurrently where dependencies permit, submits each observed result separately through `record_runtime_check`, and checks `get_readiness_status`. Continue through recoverable failures using owner-routed repair; stop only at READY or a proven external/approval-required blocker. A tool listing is not proof that Brain runtime or the host workflow is healthy.

The 25-Engineer readiness check requires 25 distinct reports, one from each canonical Engineer, with every activation marked ACTIVATED before that check can PASS. Every report must include `tool_needs` and `domain_readiness_checks` (explicitly `[]` when empty). Valid domain checks are registered dynamically with the proposing Engineer as owner and executed after activation. The project structure/file ownership/cleanliness audit belongs to Architecture Engineer, supported by Governance Engineer for protected-file boundaries and Sustaining Engineer for project hygiene; Brain only validates submitted metadata/evidence and never inspects project files. Dynamic check PASS requires matching owner, executor, session_id, actual commands, zero exit code, inspectable artifacts and named PASS checks.

## Failure ownership boundary

MCP Server remains a passive gateway and never repairs, orchestrates or decides ownership.

- Product/project defects are assigned by Intelligent Brain to the exact responsible Domain Engineer, who implements and self-tests; QA independently retests.
- MCP/Brain/Engineer activation/discovery/orchestration/readiness/evidence-framework defects belong to Intelligent Brain for diagnosis, repair decisions, coordination and re-audit. The connected IDE AI Agent performs authorized host-side configuration, process, file and command operations.
- If MCP is disconnected, Brain tools cannot be called through MCP. The IDE AI Agent must use an already available authorized local/host channel to restore connectivity. If Brain itself is down, restricted bootstrap recovery may be performed by the IDE AI Agent, then Brain resumes and verifies. If no alternate authorized channel or required permission exists, report the exact blocker and preserve the checkpoint.

## Boundary

MCP Server contains no orchestration or installation logic. Brain validates tool requests, issues host-installation contracts, validates returned evidence and registers verified tools. Kilo Code performs package installation and all host commands. The connected IDE AI client performs workspace inspection, configuration changes, command execution, Engineer dispatch, file operations and tests. No readiness result may be fabricated. Do not edit the protected root `AGENTS.md`.


## Shared Tools library

Tool requests are routed to Intelligent Brain through `request_tool`. Brain validates the package/version/requester and returns a pinned wheel-only host-install contract. Kilo Code executes the command and installs every package file directly into `Intelligent Agent/Tools/<tool-id>/`, verifies the installed version and a real invocation, creates `intelligent-tool.json`, and submits evidence through `submit_tool_install_result`. Brain registers only evidence-verified tools. MCP Server only forwards requests/results and registry/status calls; it never installs packages or owns tool-management state.


## Autonomous Evolution forwarding tools

The MCP Server remains a thin gateway. It forwards these Brain-owned lifecycle operations and contains no evolution decisions or state:

- get_evolution_status
- invoke_brain_capability (ACTIVE registry entries only; Brain verifies source hash and module identity)
- discover_brain_capability_gaps
- propose_brain_capability
- record_brain_evolution_assessments
- approve_high_risk_brain_evolution (HIGH/CRITICAL proposals only)
- mark_brain_evolution_implementation_started
- submit_brain_evolution_validation
- submit_brain_evolution_qa
- integrate_brain_capability
- rollback_brain_capability
- get_brain_evolution_request

The Brain API owns persistence, 25/25 assessment enforcement, evidence validation, QA gates and capability registration. The connected IDE AI Agent performs authorized code changes and tests. These tools must be verified through a live MCP handshake and actual invocation; source definitions alone are not proof of connectivity.


## READINESS_ONLY, Engineer broadcast aur contextual QA

MCP Server sirf requests forward karta hai. Brain ke readiness loop mein 25 Engineers aik parallel broadcast se activate hote hain; unke individual inspection, evolution dry-run/NO_GAP aur tool-needs reports Brain ko submit hoti hain. Tool request Brain validate karta hai; Kilo Code shared `Tools/<tool-id>/` folder mein install aur invocation verify karta hai; Brain evidence ke baad registry update karta hai. MCP Server khud install nahi karta. Tool PASS ke liye actual invocation evidence zaroori hai.

READINESS_ONLY product development nahi hai. Empty project par QA Testing complete discovery ke baad NOT_APPLICABLE de sakta hai. Agar relevant desktop application ka runnable EXE/build target ho to QA Testing usay launch karke manually startup, UI aur relevant workflows verify karega jab safe aur permitted ho. Agar target na ho ya launch genuinely unsafe/unavailable/irrelevant ho to complete discovery evidence aur reason report karega. QA Automation framework test suites ko independently run karta hai.

Readiness complete hone ke baad hi user ka explicit development task normal 25/25 assessment, applicable-owner implementation, Engineer self-tests, independent QA Automation/QA Testing aur Brain final report workflow start karta hai.

## Mandatory user-facing language policy

- AI Agent ki tamam live user-facing communication Roman Urdu mein hogi: progress/status updates, "ab main kya kar raha hoon" narration, next-step messages, questions, explanations, errors, decisions, summaries aur final reports.
- Har generated report, Task Final Report aur suggestion ki descriptions bhi Roman Urdu mein render hongi. Report template ya source instruction English mein ho sakti hai; us ka displayed content Roman Urdu mein hoga.
- English sirf computer/technical content ke liye preserve karo: code, commands, paths, filenames, API/tool names, identifiers, exact error text, protocol fields aur machine-readable status tokens (misal: PASS, FAIL, READY).
- English conversational sentences, filler words, progress headings ya explanatory text user ko directly mat dikhao. Technical output ko zaroorat par Roman Urdu mein samjhao; exact logs/commands ko unchanged rakho.
- Engineer, Brain ya tool ka internal response English mein aaye to user ko dikhane se pehle usay Roman Urdu mein convert karo. Structured machine data aur code ko translate na karo.
- Har user-facing response aur report render karne se pehle language check karo. Agar conversational/report text Roman Urdu mein nahi hai to pehle correct karo; technical literals unchanged rakho.
- Yeh policy tamam Engineers, Intelligent Brain aur connected IDE AI Agent par apply hoti hai. Is policy ka scope generated/user-facing output hai, source-code ya computer language nahi.
