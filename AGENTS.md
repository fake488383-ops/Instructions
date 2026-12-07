# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6 as the application framework and Qt WebEngine to render the frontend. Keep frontend code separate: HTML for structure, CSS for styling, JavaScript for browser-side behavior, and TypeScript where the established frontend build supports it. Use C++ for the core application backend, native/system operations, and performance-critical processing. Use Python for AI/agent intelligence and framework automation, never as the application backend. Keep all layers modular and communicate through explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when required. Allow additional frontend languages, frameworks, and libraries when useful, while keeping Qt 6, the C++ backend, and the Python AI layer unchanged; Qt WebEngine remains rendering-only. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 First Priority

- **Roman Urdu:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.
- **File & Folder Destination Governance:** Before creating a file, determine its correct system, purpose, and destination. Reuse an existing suitable folder; if none exists and separation is appropriate, create the properly named folder first, then place the file inside it. Never place files arbitrarily or create unnecessary folders.
- **Naming Standards:** Use clear, consistent, purpose-based names; every file and folder name must accurately reflect its actual responsibility, contents, and work.
- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 4 Automatic Roadmap Execution

- **Primary Entry Point:** This `AGENTS.md` is the original primary entry point. Whenever an AI Agent follows it, the agent must read and follow `Intelligent System/README.md` as the single authority for framework architecture, MCP connection, manual QA, automated QA, implementation, testing, verification and recovery.
- **Framework Location:** Keep all framework components inside `Intelligent System/`. Its core modules are `QA Engineer/`, `QA Automation Engineer/`, and `MCP Server/`. Do not create a separate Engineer Team, permanent domain-Engineer roster, per-domain Engineer folders, Connection Bridge, or duplicate MCP Server.
- **Automatic Specialist Roles:** Do not ask the user to name or manually select UI, backend, audio, security, performance, architecture or other specialist Engineers. For each task, the connected AI Agent must identify the required technical domains and automatically adopt/assign the matching specialist role(s) as task-scoped responsibilities. These are dynamic work roles, not pre-created folders, permanent agents or a fixed Engineer roster. Reuse the same role across related subtasks; do not create a new role for every small action. If a task spans multiple domains, the AI Agent coordinates the roles and may designate one task-scoped lead responsibility for sequencing and integration. No permanent `Engineering Team Lead` role or 36th Engineer is implied. Provider-native subagents may be spawned only when the connected host actually supports and verifies that capability; otherwise the host AI Agent performs the roles itself.
- **Role Reporting:** In Task Final Report, list only the specialist role(s) actually applied to the work, clearly as task-scoped roles; never imply that a separate agent, registered Engineer or folder existed unless verified.
- **MCP Role-Planning Sequence:** When the Intelligent System MCP tools are connected, call `submit_task` for a new task (or `analyze_task_request` for analysis only), inspect the actual project, then call `submit_specialist_plan` with the final task-scoped roles, rationale, responsibilities, dependencies, execution order and optional task-only lead. Do not treat the keyword fallback as final AI reasoning. After implementation, submit actual test outcomes with `record_qa_result` and assess every declared acceptance criterion with `record_acceptance_criterion`; call `evaluate_task` and keep completion `NOT VERIFIED` until all criteria and required checks have evidence-backed PASS results.
- **Execution Ownership:** The connected AI Agent performs actual source-code edits, shell commands, builds, application launches and fixes using its own tools and permissions. The Intelligent System coordinates the workflow and records evidence; MCP is the communication interface and does not independently perform arbitrary project execution or spawn provider-native subagents unless a real supported integration explicitly provides that capability.
- **Autonomous QA Loop:** After implementation, run applicable manual and automated checks. QA Engineers report reproducible failures and evidence; the AI Agent performs the fixes. Re-run the relevant tests after fixes. Do not report PASS without actual evidence, and clearly mark checks that were not run as NOT VERIFIED.
- **No False Capability Claims:** Configuration examples and scaffolding are not proof of a working MCP runtime, live agent connection, manual test, or automated test. Verify each capability in its actual host environment before marking it operational.
- **No Routine Confirmation:** Automatically perform applicable roadmap, setup and verification steps. Ask only when genuinely required permissions, credentials, or user decisions are missing.

- **Intelligent Workflow:** Follow the task-understanding, planning, QA orchestration, feedback/recovery, failure-prioritization, evidence, health-monitoring and continuous-improvement procedures in `Intelligent System/README.md`. Keep planning proportional to task size.
- **QA Ownership:** `QA Engineer/` performs real manual application/UI checks; `QA Automation Engineer/` performs automated and regression checks. Both report findings and evidence; the connected AI Agent owns code fixes.
- **Feedback Loop:** After implementation, coordinate applicable QA, return actionable failures to the AI Agent, apply fixes through the AI Agent, and rerun affected checks plus relevant regression coverage. Stop and report blockers honestly when progress is not possible.
- **Evidence Gate:** Record actual commands/scenarios, environment/build identity, results and evidence references where available. Use only `PASS`, `FAIL` or `NOT VERIFIED`; never infer a successful runtime, MCP handshake, test or application launch from documentation or configuration alone.
- **Health and Learning:** Check MCP/host/module/test-tool availability only where observable. Use prior verified failures to suggest targeted regression coverage and improvements; do not silently change project code, policies, security settings or user-approved configuration as a learning side effect.

## 5 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad Task Final Report lazmi generate karo. Report real task activity se dynamically banao; rows, Engineers, features, tests ya metrics ki koi fixed tadaad nahi. Sirf actual verified work aur evidence dikhao. Har entry short title/value mein ho; lambi descriptions na likho. Jo section ya result apply nahi hota, usay invent na karo.
- **OPENCODE REPORT RENDERER:** Active agent ka supported native Markdown/table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo.
- **CLINE REPORT RENDERER:** Cline must render every Task Final Report using this template as an ASCII table, not raw markup.
- **BEFORE / AFTER:** `BEFORE` mein sirf woh feature title ho jo task se pehle project mein maujood tha. `AFTER` mein woh feature title ho jis par agent ne actual kaam karke add/update kiya. Naya feature ho to `BEFORE: Missing`. Sirf short feature titles; koi description nahi.
- **ENGINEER SUMMARY:** Sirf woh task-scoped specialist role(s) dikhao jo AI Agent ne waqai apply kiye. 3-column horizontal layout rakho aur zaroorat par rows barhao. Har cell mein role title aur neeche us feature/work ka bohat short contribution ho. In roles ko permanent/registered Engineers ya separate subagents na dikhayo jab tak woh asal mein maujood aur verified na hon. QA roles ko sirf tab include karo jab unhon ne waqai task par kaam kiya ho.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests dikhao. Column order: `TESTING TYPE` (test method/type), `TESTING TOOL` (actual tool ka exact naam), `TESTING FEATURE` (main feature ke andar tested child-feature title, jaise STT/TTS/microphone), `MATRIX` (short measured metric, jaise response time/latency in ms), `TEST` (actual numeric test count), `STATUS` (`PASS`/`FAIL`). Tool ya metric guess na karo. Pehle se maujood test/result ko evidence ke mutabiq rehne do; jo test nahi hua usay performed na dikhao.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release build ke EXE launch/runtime results dikhao. `EXECUTION` mein build/configuration aur EXE title ho. `MATRIX` mein measured start time, CPU %, GPU %, RAM MB aur zaroori runtime metrics short units ke sath hon. `STATUS` sirf evidence-backed `PASS`/`FAIL` ho. Build ya launch na hua ho to successful execution claim na karo.
- **PROBLEM AND SOLUTION:** Kaam ke dauran aane wali har actual problem aur uska matching solution side-by-side likho; dono short hon. Unresolved problem ko clearly mark karo. Koi problem na ho to `None` likho.
- **SUGGESTION SUMMARY:** Har suggestion mein sirf short `FEATURE TITLE` aur neeche ek short line ho ke feature add karne se kya faida hoga. Sirf relevant, evidence-based suggestions; fixed count nahi. Approval ke baghair implement na karo.

<table align="center" width="100%" bgcolor="#000000" style="width: 100%; table-layout: fixed; overflow-wrap: anywhere; white-space: normal;">
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">Task Final Report</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">BEFORE</th><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">AFTER</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6" width="50%">[Verified Existing Feature Titles / Missing]</td><td color="#FFFFFF" align="center" colspan="6" width="50%">[Verified Added / Updated Feature Titles]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">ENGINEER SUMMARY</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="4">[Actual Engineer Title]<br>[Verified contribution]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Actual Engineer Title]<br>[Verified contribution]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Actual Engineer Title]<br>[Verified contribution]</td>
  </tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">TESTING SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TYPE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING FEATURE</th><th color="#FFFFFF" align="center" colspan="3" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TEST</th><th color="#FFFFFF" align="center" colspan="3" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="2">[Test Type]</td><td color="#FFFFFF" align="center" colspan="2">[Feature Title]</td><td color="#FFFFFF" align="center" colspan="3">[Performance / Result + Unit]</td><td color="#FFFFFF" align="center" colspan="2">[Test Count]</td><td color="#FFFFFF" align="center" colspan="3">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">EXECUTION SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">EXECUTION</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="4">[EXE Launch]</td><td color="#FFFFFF" align="center" colspan="4">[Time / Performance + Unit]</td><td color="#FFFFFF" align="center" colspan="4">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">PROBLEM AND SOLUTION</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">PROBLEM</th><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">SOLUTION</th></tr>
  <tr><td color="#FFFFFF" align="center" valign="top" colspan="6">[Problems / None]</td><td color="#FFFFFF" align="center" valign="top" colspan="6">[Solutions / Unresolved]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">SUGGESTION SUMMARY</th></tr>
  <tr><td color="#FFFFFF" align="left" colspan="12">1.&nbsp;&nbsp;<strong>[FEATURE TITLE]</strong><br>&nbsp;&nbsp;&nbsp;&nbsp;[Short evidence-based improvement and benefit]</td></tr>
</table>


- **Executable Intelligent System Runtime:** Before claiming framework coordination is operational, install and run `Intelligent System/requirements.txt`, execute its core unit tests, and configure the host MCP stdio process using `Intelligent System/MCP Server/server.py`. Use the exposed tools for task records, QA evidence and feedback. The host AI Agent must still execute project builds, application launches, UI interactions and fixes; report those capabilities only when actually available and verified.


## Tool Installation and Usage

- Read `Intelligent System/tool_manager.py` and the Tool Manager sections in `Intelligent System/README.md` and `QA Automation Engineer/README.md` before requesting or installing test tools.
- QA Engineers request tools; the Tool Manager owns catalog checks, installation planning, isolated installation, verification and supported CLI execution.
- Check the approved catalog and current installation before installing anything. Never install arbitrary packages, URLs or executables.
- Installation must be planned first. Show the package and environment impact and obtain explicit user approval before calling the MCP `install_tool` operation with its approval token.
- Use only verified tools through the MCP `run_tool` operation where supported. Capture command, version, working directory, exit code and output as evidence.
- Python packages are installed in the Tool Manager's dedicated virtual environment, not system Python. The initial catalog does not install Node.js, browsers, Qt, CMake or MSVC; do not claim those are supported.
- Do not uninstall or upgrade tools automatically. Respect the 150-entry catalog ceiling and review additions for security, compatibility and necessity.
