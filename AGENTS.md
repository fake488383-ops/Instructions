# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6 as the application framework and Qt WebEngine to render the frontend. Keep frontend code separate: HTML for structure, CSS for styling, JavaScript for browser-side behavior, and TypeScript where the established frontend build supports it. Use C++ for the core application backend, native/system operations, and performance-critical processing. Use Python for AI/agent intelligence and framework automation, never as the application backend. Keep all layers modular and communicate through explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when required. Allow additional frontend languages, frameworks, and libraries when useful, while keeping Qt 6, the C++ backend, and the Python AI layer unchanged; Qt WebEngine remains rendering-only. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.
- **File & Folder Destination Governance:** Before creating a file, determine its correct system, purpose, and destination. Reuse an existing suitable folder; if none exists and separation is appropriate, create the properly named folder first, then place it inside the owning system directory.
- **Naming Standards:** Use clear, consistent, purpose-based names; every file and folder name must accurately reflect its actual responsibility, contents, and work.
- **Project Root Cleanliness:** Keep the project root clean. All Intelligent System-owned source, adapters, configurations, tool catalogs, virtual environments, installed tools, runtime state, logs and QA artifacts must remain inside `Intelligent System/`. Never create, install, cache or redirect Intelligent System-owned files outside that directory. Do not use environment overrides to move its runtime data elsewhere.

## 4 Automatic Roadmap Execution

- **Primary Entry Point:** This `AGENTS.md` is the original primary entry point. Whenever an AI Agent follows it, the agent must read and follow `Intelligent System/README.md` as the single authority for framework architecture, MCP connection, manual QA, automated QA, implementation, testing, verification and recovery.
- **Framework Location:** Keep every Intelligent System component and every file it owns inside `Intelligent System/`, including all installed QA tools and runtime data. Its core modules are `Tool Manager/`, `QA Engineer/`, `QA Automation Engineer/`, and `MCP Server/`. Keep all tool-manager source, documentation, catalog/configuration, isolated installations, caches, inventory, logs and runtime data inside `Tool Manager/`; QA test files remain in `QA Automation Engineer/`. Do not create a separate Engineer Team, permanent domain-Engineer roster, per-domain Engineer folders, Connection Bridge, duplicate MCP Server, or external framework/tool folder.
- **Automatic Specialist Roles:** Do not ask the user to name or manually select UI, backend, audio, security, performance, architecture or other specialist Engineers. For each task, the connected AI Agent must identify the required technical domains and automatically adopt/assign matching specialist role(s) as task-scoped responsibilities. These are dynamic work roles, not pre-created folders, permanent agents or a fixed Engineer roster. Reuse the same role across related subtasks; do not create a new role for every small action. If a task spans multiple domains, coordinate the roles and optionally designate one task-scoped lead. Provider-native subagents may be spawned only when the connected host actually supports and verifies that capability; otherwise the host AI Agent performs the roles itself.
- **Role Reporting:** In Task Final Report, list only the specialist role(s) actually applied to the work; never imply a separate registered Engineer or folder existed unless verified.
- **MCP Role-Planning Sequence:** When Intelligent System MCP tools are connected, call `submit_task` for a new task (or `analyze_task_request` for analysis only), inspect the actual project, then call `submit_specialist_plan` with the final task-scoped roles. After implementation, submit actual test outcomes with `record_qa_result` and assess every declared acceptance criterion with `record_acceptance_criterion`; call `evaluate_task` and keep completion NOT VERIFIED until all criteria and required checks have evidence-backed PASS results.
- **Execution Ownership:** The connected AI Agent performs actual source-code edits, shell commands, builds, application launches and fixes using its own tools and permissions. Intelligent System coordinates the workflow and records evidence; MCP is the communication interface and does not independently perform arbitrary project execution or spawn provider-native subagents unless a real supported integration provides that capability.
- **Autonomous QA Loop:** After implementation, use `auto_test_project(project_directory)` for automatic Python QA setup and checks. The Tool Manager must automatically install missing tools from its reviewed allowlist, verify them, and run applicable checks without asking the user for a separate installation approval. QA Engineer performs manual application/UI verification where host interaction is available. QA roles report failures; the connected AI Agent fixes production code and reruns affected checks.
- **Tool Safety and Scope:** Automatic installation is pre-authorized only for the fixed allowlisted Python QA packages maintained by Intelligent System. Never install arbitrary packages, URLs, executables or system-wide software automatically. Keep every installed package and tool-manager state under `Intelligent System/Tool Manager/data/`. Manual installs outside the automatic QA flow still require explicit approval.
- **No False Capability Claims:** Configuration examples and scaffolding are not proof of a working MCP runtime, live agent connection, manual test or automated test. Verify each capability in its actual host environment before marking it operational.
- **Intelligent Workflow:** Follow task understanding, planning, QA orchestration, feedback/recovery, failure prioritization, evidence and health monitoring in `Intelligent System/README.md`. Keep planning proportional to task size.
- **QA Ownership:** `QA Engineer/` performs real manual application/UI checks; `QA Automation Engineer/` performs automated and regression checks. Both report findings and evidence; the connected AI Agent owns code fixes.
- **Feedback Loop:** After implementation, coordinate applicable QA, return actionable failures to the AI Agent, apply fixes through the AI Agent, and rerun affected tests plus relevant regression coverage. Stop and report blockers honestly.
- **Evidence Gate:** Record actual commands/scenarios, environment/build identity, results and evidence references where available. Use only PASS, FAIL or NOT VERIFIED; never infer a successful runtime, MCP handshake, test or application launch from documentation or configuration alone.
- **Health and Learning:** Check MCP/host/module/test-tool availability only where observable. Use verified failures to suggest targeted regression coverage; do not silently change project code, policies, security settings or user-approved configuration as a learning side effect.

## 5 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad report lazmi generate karo. Report sirf actual task activity aur verified evidence se dynamically banao. Report ka width stable rakho aur height rows ke mutabiq grow kare. Task chhota ho to report bhi chhoti ho. Fixed rows, fake metrics, lambi descriptions ya unnecessary text mat add karo. Jo section apply nahi hota usay omit karo.
- **REPORT LAYOUT:** Neeche diye gaye section headings aur unke table layouts isi order mein use karo. Report ke andar extra explanatory paragraphs na likho; zaroori details table cells mein short rakho.

### BEFORE / AFTER

| BEFORE | AFTER |
|---|---|
| [Pehle ka feature title; naya feature ho to Missing] | [Woh feature title jis par actual kaam hua] |

### ENGINEER SUMMARY

| SPECIALIST ROLE 1 | SPECIALIST ROLE 2 | SPECIALIST ROLE 3 |
|---|---|---|
| [Short actual contribution] | [Short actual contribution] | [Short actual contribution] |

- Sirf task-scoped specialist roles dikhao jo AI Agent ne waqai apply kiye. Zaroorat ke mutabiq columns add/remove karo; role ya engineer invent mat karo.

### EXECUTION SUMMARY

| EXECUTION ITEM | MATRIX | STATUS |
|---|---|---|
| Debug EXE launch | Start time: [measured]; CPU: [measured]%; GPU: [measured]%; RAM: [measured] MB; Runtime: [measured] | [PASS / FAIL / NOT VERIFIED] |
| Release EXE launch | Start time: [measured]; CPU: [measured]%; GPU: [measured]%; RAM: [measured] MB; Runtime: [measured] | [PASS / FAIL / NOT VERIFIED] |

- Sirf woh Debug/Release ya doosre actual Qt run targets include karo jinhein launch karke verify kiya gaya ho ya jinki verification explicitly NOT VERIFIED ho. Unavailable metrics ko omit karo; guess mat karo.

### TESTING SUMMARY

| TESTING TYPE | TESTING TOOL | TESTING FEATURE | MATRIX | TEST | STATUS |
|---|---|---|---|---|---|
| [Actual test type] | [Actual tool name] | [Short feature title] | [Actual measured metrics] | [Actual test/count] | [PASS / FAIL / NOT VERIFIED] |

- Sirf waqai run kiye gaye tests aur unke actual results dikhao. Tool, metric, test count ya PASS status invent mat karo.

### PROBLEM AND SOLUTION

| PROBLEM | SOLUTION |
|---|---|
| [Actual short problem, ya None] | [Applied fix, ya unresolved status] |

- Har problem ko uske matching solution ke saath rakho. Unresolved issue ko clearly mark karo.

### SUGGESTION SUMMARY

| SUGGESTION | BENEFIT |
|---|---|
| [Relevant feature-title suggestion] | [Short expected benefit] |

- Sirf relevant, evidence-based suggestions dikhao. Suggestions ko approval ke baghair implement mat karo. Agar report UI mein supported ho to **Apply all** action suggestions ke saath dikhaya ja sakta hai; warna plain table text hi rakho.

- **RENDERER PRIORITY:** Pehle agent ka supported native Markdown table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo, raw HTML nahi. Agar native Markdown table supported na ho to OpenCode GFM, phir ASCII double-line table fallback use karo. Cline ke liye ASCII table use karo. Kilo Code ke liye Markdown Table (Native) use karo. Kisi bhi doosre agent ke liye uska supported standard table renderer use karo.
- **VERIFICATION:** Har status sirf PASS, FAIL ya NOT VERIFIED ho. Documentation/configuration ko live connection, build, test, EXE launch ya UI verification ka proof na samjho.
- **REPORT SCOPE:** Task ke size aur actual work ke mutabiq rows/columns rakho. Empty sections, fixed filler rows aur unsupported claims mat dikhao.

## 6 Executable Intelligent System Runtime

Before claiming framework coordination operational, install and run `Intelligent System/requirements.txt`, execute its core unit tests, and configure the host MCP stdio process using `Intelligent System/MCP Server/server.py`. Use the exposed tools for task records, automatic QA and evidence. The host AI Agent must still execute project builds, application launches, UI interactions and fixes; report those capabilities only when actually available and verified.


- **Centralized Tool Reuse & Cleanup:** Before installing any allowlisted QA tool, check and reuse a verified installation in the single Intelligent System tool environment. Track version, install time, last use, usage count and pin status. Enforce a maximum of 250 managed installed catalog tools (separate from the 250-entry catalog limit). Protect tools required by the current task. When capacity is reached, attempt safe removal only of unpinned managed tools unused for at least 30 days; never remove active/protected tools, unknown packages, shared dependencies, project files or evidence. Cleanup must preview by default unless invoked by the capacity manager. If no safe candidate exists, stop and report the capacity blocker. Keep audit history bounded and all manager data inside Intelligent System/.


- **Intelligent Tool Discovery & Selection:** Before QA, call the Intelligent System project technology detector and tool planner. Use the returned evidence to select only relevant checks. Reuse verified tools; install missing tools automatically only from the reviewed allowlisted Python catalog inside Intelligent System/. Native C++/Qt, MSVC, CMake, Node.js and browser/UI tools remain host-managed and must be verified before use.
- **Tool Health & Security:** Check Tool Manager registry/environment health when relevant. Keep shell execution disabled, timeouts bounded, and package sources allowlisted. Do not claim a security scan passed unless a real scanner ran and produced evidence. Never silently install system toolchains or arbitrary packages.
- **Resource & Dependency Safety:** Use resource metrics only when actually available. Preserve pinned/current-task tools, unknown packages, shared dependencies, project files and evidence. Capacity cleanup may remove only eligible stale managed allowlist packages under the documented retention policy.
- **Learning & Recovery:** Use recorded outcomes to recommend regression coverage. For failed checks, return evidence-backed recovery guidance to the connected AI Agent, which owns production-code fixes and retesting. Do not silently modify project code or policies as a learning side effect.
- **Tool Evidence:** Include detected stack, selected tools, versions, commands, exit codes and outputs where available. A recommendation, health report or discovery result is not proof of a build, test, security scan, application launch or live UI verification.
