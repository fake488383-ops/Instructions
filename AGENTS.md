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

- **TASK FINAL REPORT:** Har completed task ke foran baad sirf ek combined Task Final Report table render karo. Tamam report sections isi ek table ke andar hon; alag-alag tables ya separate report blocks mat banao. Table width stable/full-width rakho aur height sirf actual rows ke mutabiq grow kare. Task chhota ho to sirf relevant rows rakho.
- **REPORT ORDER:** Report ki tamam instructions aur section rules table se pehle hon. In rules ko table ke neeche dobara ya alag paragraphs mein mat likho. Neeche diya gaya table tamam instructions ke baad report ka aakhri hissa hoga.
- **VISUAL LAYOUT:** Section header rows black background aur white bold text ke saath hon. Table borders consistent hon, text centered ho, columns readable hon aur content short ho.
- **LIVE EVIDENCE:** Sirf current task ki actual activity aur verified evidence use karo. Roles, features, tests, metrics, problems, solutions ya suggestions invent mat karo. Unavailable measurements omit karo; unperformed checks ko PASS mat dikhao.
- **BEFORE / AFTER:** Sirf short main feature titles dikhao. BEFORE mein feature pehle se na ho to Missing likho; AFTER mein sirf actual added/updated feature.
- **ENGINEER SUMMARY:** Sirf task mein waqai apply kiye gaye task-scoped specialist roles dikhao. 3 horizontal columns rakho; zaroorat ke mutabiq unused columns omit ya relevant columns adjust karo.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release aur doosre relevant Qt run targets ke launch/runtime results dikhao. MATRIX mein measured start time, CPU %, GPU %, RAM MB aur relevant runtime metrics hon. Build/launch verify na hua ho to NOT VERIFIED.
- **TESTING SUMMARY:** Columns ka order TESTING TYPE, TESTING FEATURE, MATRIX, TEST, STATUS rakho. Sirf actual executed tests, measured metrics aur real counts dikhao.
- **PROBLEM AND SOLUTION:** Har actual problem aur uska matching solution same row mein side-by-side ho. Unresolved issue clearly mark karo; koi problem na ho to None.
- **SUGGESTION SUMMARY:** Relevant evidence-based feature-title suggestions aur short benefits dikhao. Saat suggestions tabhi jab saat relevant suggestions waqai hon; warna rows task ke mutabiq hon. Apply all sirf tab action ho jab report interface waqai support kare.
- **RENDERER:** OpenCode ke liye GFM tables use karo, raw HTML output nahi; Cline ke liye ASCII table; Kilo Code ke liye native Markdown table. Kisi bhi doosre agent ke liye uska supported standard renderer use karo. Kisi renderer mein sections ko alag report tables mein split mat karo.
- **STATUS & EVIDENCE:** Status sirf PASS, FAIL ya NOT VERIFIED ho. Documentation/configuration success ka proof nahi. Empty/filler rows aur guessed values mat dikhana.

<p align="center"><strong>TASK FINAL REPORT</strong></p>

<table align="center" width="100%" style="width:100%; table-layout:fixed; border-collapse:collapse; text-align:center;">
  <tr style="background:#000; color:#fff;"><th colspan="10">BEFORE</th><th colspan="10" style="border-left:2px solid #fff;">AFTER</th></tr>
  <tr><td colspan="10">[Existing main feature title; new feature ho to Missing]</td><td colspan="10" style="border-left:1px solid;">[Added/updated main feature title]</td></tr>
  <tr style="background:#000; color:#fff;"><th colspan="20">ENGINEER SUMMARY</th></tr>
  <tr><td colspan="6">[Actual specialist role 1]<br>[Short contribution]</td><td colspan="7">[Actual specialist role 2]<br>[Short contribution]</td><td colspan="7">[Actual specialist role 3]<br>[Short contribution]</td></tr>
  <tr style="background:#000; color:#fff;"><th colspan="20">EXECUTION SUMMARY</th></tr>
  <tr style="background:#000; color:#fff;"><th colspan="6">EXECUTION ITEM</th><th colspan="8">MATRIX</th><th colspan="6">STATUS</th></tr>
  <tr><td colspan="6">[Actual Debug/Release EXE launch]</td><td colspan="8">[Measured start time, CPU %, GPU %, RAM MB, runtime]</td><td colspan="6">[PASS / FAIL / NOT VERIFIED]</td></tr>
  <tr style="background:#000; color:#fff;"><th colspan="20">TESTING SUMMARY</th></tr>
  <tr style="background:#000; color:#fff;"><th colspan="4">TESTING TYPE</th><th colspan="4">TESTING FEATURE</th><th colspan="4">MATRIX</th><th colspan="4">TEST</th><th colspan="4">STATUS</th></tr>
  <tr><td colspan="4">[Actual test type]</td><td colspan="4">[Short feature title]</td><td colspan="4">[Actual measured metrics]</td><td colspan="4">[Actual test/count]</td><td colspan="4">[PASS / FAIL / NOT VERIFIED]</td></tr>
  <tr style="background:#000; color:#fff;"><th colspan="10">PROBLEM</th><th colspan="10" style="border-left:2px solid #fff;">SOLUTION</th></tr>
  <tr><td colspan="10">[Actual problem, or None]</td><td colspan="10" style="border-left:1px solid;">[Matching applied fix or unresolved status]</td></tr>
  <tr style="background:#000; color:#fff;"><th colspan="20">SUGGESTION SUMMARY</th></tr>
  <tr><td colspan="20">1. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20">2. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20">3. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20">4. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20">5. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20">6. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20">7. [Feature title] — [Short benefit]</td></tr>
  <tr><td colspan="20"><strong>Apply all</strong> — [Only when the report UI supports an actual apply action]</td></tr>
</table>

## 6 Executable Intelligent System Runtime

Before claiming framework coordination operational, install and run `Intelligent System/requirements.txt`, execute its core unit tests, and configure the host MCP stdio process using `Intelligent System/MCP Server/server.py`. Use the exposed tools for task records, automatic QA and evidence. The host AI Agent must still execute project builds, application launches, UI interactions and fixes; report those capabilities only when actually available and verified.


- **Centralized Tool Reuse & Cleanup:** Before installing any allowlisted QA tool, check and reuse a verified installation in the single Intelligent System tool environment. Track version, install time, last use, usage count and pin status. Enforce a maximum of 250 managed installed catalog tools (separate from the 250-entry catalog limit). Protect tools required by the current task. When capacity is reached, attempt safe removal only of unpinned managed tools unused for at least 30 days; never remove active/protected tools, unknown packages, shared dependencies, project files or evidence. Cleanup must preview by default unless invoked by the capacity manager. If no safe candidate exists, stop and report the capacity blocker. Keep audit history bounded and all manager data inside Intelligent System/.


- **Intelligent Tool Discovery & Selection:** Before QA, call the Intelligent System project technology detector and tool planner. Use the returned evidence to select only relevant checks. Reuse verified tools; install missing tools automatically only from the reviewed allowlisted Python catalog inside Intelligent System/. Native C++/Qt, MSVC, CMake, Node.js and browser/UI tools remain host-managed and must be verified before use.
- **Tool Health & Security:** Check Tool Manager registry/environment health when relevant. Keep shell execution disabled, timeouts bounded, and package sources allowlisted. Do not claim a security scan passed unless a real scanner ran and produced evidence. Never silently install system toolchains or arbitrary packages.
- **Resource & Dependency Safety:** Use resource metrics only when actually available. Preserve pinned/current-task tools, unknown packages, shared dependencies, project files and evidence. Capacity cleanup may remove only eligible stale managed allowlist packages under the documented retention policy.
- **Learning & Recovery:** Use recorded outcomes to recommend regression coverage. For failed checks, return evidence-backed recovery guidance to the connected AI Agent, which owns production-code fixes and retesting. Do not silently modify project code or policies as a learning side effect.
- **Tool Evidence:** Include detected stack, selected tools, versions, commands, exit codes and outputs where available. A recommendation, health report or discovery result is not proof of a build, test, security scan, application launch or live UI verification.
