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

## 4 Intelligent System Entry Point

- **Root Discovery Contract:** The project root must contain these two framework items side by side: this `AGENTS.md` file and the `Intelligent System/` directory. Treat them as one framework pair. Do not expect the user to provide another path or manually explain where the framework is.
- **Automatic Discovery:** Resolve the directory containing this `AGENTS.md` as the project root, then check for `Intelligent System/README.md`, `Intelligent System/MCP Server/server.py`, `Intelligent System/Core/`, `Intelligent System/Adapters/`, `Intelligent System/Tool Manager/` and `Intelligent System/Governance/`. Read the framework README and inspect the actual implementation before using it. Never silently substitute a similarly named folder elsewhere.
- **MCP Discovery and Connection:** Use the existing host-managed MCP stdio connection. A successful call to an Intelligent System tool is proof that the transport is live; never report the server as unconfigured while its tools are callable. If tools truly cannot be invoked, diagnose the actual host configuration, process and approval state. Never launch a detached/background stdio process or create a duplicate MCP server.
- **Single-Command Startup:** When the user says `Follow AGENTS.md`, independently complete all safe local discovery, connection, capability-probe, bootstrap and readiness steps described in `Intelligent System/README.md`. Re-check after repairing locally actionable issues. Ask the user only for a genuine approval, credential, unavailable host capability or other blocker that the agent cannot resolve.
- **Missing or Invalid Framework:** If either root item is missing, unreadable or structurally invalid, report `BLOCKED` with the exact path and reason. Do not generate a replacement framework, copy random files, or create duplicate root folders without explicit authorization.

- **Single Entry Point:** This `AGENTS.md` is the project's primary entry point and roadmap. Start here, then inspect and analyze the complete `Intelligent System/` before planning or changing the framework.
- **Mandatory System Analysis:** Read `Intelligent System/README.md` and inspect its actual folders, source files, configuration, MCP Server, Tool Manager, dependencies and available runtime evidence. Identify what is working, missing, incomplete, duplicated or broken. Do not assume that documented or configured capabilities are operational without verification.
- **Framework Ownership:** All detailed architecture, internal rules, setup, universal MCP integration, development-readiness initialization, specialist-role planning, tool discovery and governance procedures belong inside `Intelligent System/`. Treat its README and implementation as the framework authority; do not duplicate its internal manual in this root file. The framework prepares and coordinates development; it does not run project tests, builds or problem-solving as part of startup.
- **Analysis Before Action:** Compare the user's request with the analyzed system, reuse existing components and make only the smallest necessary changes. Keep framework changes inside `Intelligent System/`. Do not create duplicate modules, external framework folders or unnecessary root files.
- **Execution and Evidence:** The connected AI Agent uses its own verified tools and permissions for application source-code changes, builds, EXE launches and UI interaction. The Intelligent System coordinates task-scoped work and records evidence. Do not claim unsupported capabilities or successful checks without evidence.
- **Task Final Report:** After completing a task, generate the Task Final Report using Section 5 below. Keep the report concise, evidence-based and appropriate to the task size.

### Automatic development-readiness bootstrap

When the user says `Follow AGENTS.md`, treat it as the single command to start the complete workflow. Do not ask the user to repeat setup or health-check prompts.

1. Resolve the actual project root from this `AGENTS.md` and locate the paired `Intelligent System/` directory.
2. Read `Intelligent System/README.md` and inspect the actual framework implementation, dependencies and existing runtime state before taking action.
3. Use the already-configured MCP server. Confirm that `intelligent-system` tools are discovered and invoke `system_health` once. A successful tool invocation proves that the MCP transport is live; do not ask the user to configure it again or claim it is absent while tools are callable. Never launch a detached/background stdio server or create a second MCP server.
4. Identify the active host and autonomously run harmless probes: read a project file, create and delete a uniquely named temporary file in an approved project location, and run a harmless terminal version command. Verify native build/browser capabilities only when the detected project requires them. Record the actual result of each probe; never infer permissions from capability labels.
5. Call `bootstrap_agent_session` once with the absolute project root, actual host identity, declared capabilities and evidence for host-side probes. The successful MCP invocation itself supplies transport evidence, and the framework automatically records `mcp_tools` evidence. This single call internally runs `initialize_development`, the framework self-audit, adapter registration and the supervisor readiness gate. Do not separately call `initialize_development`, `register_agent_adapter` or `supervisor_readiness_check` during normal first-run bootstrap; that repeats the same work.
6. If bootstrap returns `REPAIR_REQUIRED`, this is NOT task completion and MUST NOT trigger a Task Final Report. Enter the mandatory autonomous self-repair loop:
   - Read every failed check, traceback, assertion, command, exit code and test output; identify the actual root cause before editing.
   - Activate the relevant framework-owning specialist role(s) and repair the implementation/configuration or incorrect test contract. Never weaken, skip, delete, xfail, mock away or rewrite a valid test merely to obtain PASS.
   - Run the smallest affected test first, then the complete framework self-test suite. Repeat diagnosis → concrete repair → affected test → full regression suite while any locally actionable failure remains.
   - If the first repair fails, inspect the new evidence and choose a materially different, safe alternative. Do not repeat an unchanged attempt or merely call bootstrap repeatedly without changing/fixing anything.
   - Re-run only affected host probes, refresh evidence, then invoke `bootstrap_agent_session` again. Continue until the live result is `READY_FOR_DEVELOPMENT`.
   - Keep intermediate failures internal to the active task; do not stop to ask the user for another `Follow AGENTS.md` prompt and do not generate a final report while repair work remains.
   - Stop only for a proven external blocker (required user approval/credential, denied permission, unavailable host capability/transport, provider quota, or external service). State the exact evidence and the one action needed from the user; never bypass security or fabricate PASS.
   - Use progress-aware retries: preserve each attempt's diagnosis, change, test result and next strategy. No arbitrary small retry cap for actionable defects, but detect cycles/no-progress and switch strategy rather than looping unchanged forever.
   - **Agent-owned decisions and revisions:** The AI Agent must independently choose the next diagnostic step, repair strategy, code revision, test command and recovery path. Never ask the user to choose `continue`, `stop`, `repair`, `start development`, select an implementation, approve an ordinary reversible code revision, or provide another prompt for locally actionable work. Never present a decision menu when the framework can decide safely. Keep revising and verifying autonomously; do not mark readiness manually. Generate the final report only after the live bootstrap and required Governance gates return verified PASS. If a genuine external blocker prevents progress, stop with its exact evidence and the single unavoidable user action; do not disguise an internal code defect or tool-execution bug as an external blocker.

7. Report `READY_FOR_DEVELOPMENT` only when the live bootstrap result confirms it. Include any unresolved blocker. Do not run target-project tests, builds, EXE launches, UI automation, install project packages or edit application source during startup; those belong to an actual development request. Framework-owned self-tests are mandatory at startup and are not target-project QA.

Use one standard MCP server, not duplicate servers. Each CLI host requires its own one-time local MCP server configuration (command, arguments and environment); after it is configured and approved, `Follow AGENTS.md` triggers the workflow above. MCP does not standardize provider-specific config files, permission grants, skill stores or native subagent dispatch. The host agent must use its own supported tools and must report its identity/capabilities truthfully. Optional `.env` is not a startup failure while no mandatory secret keys are defined; never create, expose or commit real secrets. Do not install arbitrary software or bypass approvals. Django integration and GitHub Actions/CI automation are outside scope unless explicitly requested.

## 5 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad neeche diye gaye Markdown table format mein Task Final Report lazmi generate karo. Yeh original report template permanent framework requirement hai: isay kabhi delete, omit, replace ya kisi temporary template se downgrade na karo. Report real task activity aur verified evidence se dynamically banao. Rows, Engineers, features, tests ya metrics ki koi fixed tadaad nahi. Sirf actual verified work dikhao. Har entry short title/value mein ho; lambi descriptions na likho. Jo section ya result apply nahi hota, usay invent na karo.
- **REPORT RENDERER:** Active agent ka supported native Markdown table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo. Agar native Markdown table supported na ho, agent ke supported standard table renderer ka istemal karo.
- **BEFORE / AFTER:** `BEFORE` mein sirf woh feature title ho jo task se pehle project mein maujood tha. `AFTER` mein woh feature title ho jis par agent ne actual kaam karke add/update kiya. Naya feature ho to `BEFORE: Missing`. Sirf short feature titles; koi description nahi.
- **ENGINEER SUMMARY:** Sirf woh task-scoped Engineers/roles dikhao jinhon ne waqai task par kaam kiya. 4-column horizontal layout rakho aur zaroorat par rows barhao. Har cell mein `ENGINEER TITLE` ke neeche exact role title aur uske neeche us feature/work ka bohat short contribution ho. Koi inactive role nahi.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release ya relevant application run-target EXE launch/runtime results dikhao. `MATRIX` mein measured startup time, CPU %, GPU %, RAM MB aur zaroori runtime metrics short units ke sath hon. Metrics sirf tab likho jab waqai measure hue hon. Build ya launch na hua ho to successful execution claim na karo.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests dikhao. Columns isi order mein hon: `TESTING TOOL`, `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. `TESTING TOOL` mein actual tool/framework/command, `TESTING TYPE` mein test ki category/method, aur `TESTING FEATURE` mein tested feature ka short title ho. Matrix mein short measured metric ho. Test count actual numeric count ho. `PASS`/`FAIL` sirf evidence ke mutabiq; jo test nahi hua usay performed na dikhao.
- **PROBLEM AND SOLUTION:** Kaam ke dauran aane wali har actual problem aur uska matching solution side-by-side likho; dono short hon. Unresolved problem ko clearly mark karo. Koi problem na ho to `None` likho.
- **SUGGESTION SUMMARY:** Har suggestion mein sirf short `FEATURE TITLE` aur neeche ek short line ho ke feature add karne se kya faida hoga. Sirf relevant, evidence-based suggestions; fixed count nahi. Approval ke baghair implement na karo.

<table align="center" width="100%" bgcolor="#000000" style="width: 100%; table-layout: fixed; overflow-wrap: anywhere; white-space: normal;">
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">Task Final Report</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">BEFORE</th><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">AFTER</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6" width="50%">[Verified Existing Feature Titles / Missing]</td><td color="#FFFFFF" align="center" colspan="6" width="50%">[Verified Added / Updated Feature Titles]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">ENGINEER SUMMARY</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="3">[ENGINEER TITLE]<br>[Contribution]</td>
    <td color="#FFFFFF" align="center" colspan="3">[ENGINEER TITLE]<br>[Contribution]</td>
    <td color="#FFFFFF" align="center" colspan="3">[ENGINEER TITLE]<br>[Contribution]</td>
    <td color="#FFFFFF" align="center" colspan="3">[ENGINEER TITLE]<br>[Contribution]</td>
  </tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">TESTING SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TOOL</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TYPE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING FEATURE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TEST</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="2">[Actual Testing Tool]</td><td color="#FFFFFF" align="center" colspan="2">[Test Type]</td><td color="#FFFFFF" align="center" colspan="2">[Feature Title]</td><td color="#FFFFFF" align="center" colspan="2">[Performance / Result + Unit]</td><td color="#FFFFFF" align="center" colspan="2">[Test Count]</td><td color="#FFFFFF" align="center" colspan="2">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">EXECUTION SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">EXECUTION</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="4">[Debug / Release EXE Launch]</td><td color="#FFFFFF" align="center" colspan="4">[Measured Time / CPU / GPU / RAM / Runtime]</td><td color="#FFFFFF" align="center" colspan="4">[PASS / FAIL / NOT VERIFIED]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">PROBLEM AND SOLUTION</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">PROBLEM</th><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">SOLUTION</th></tr>
  <tr><td color="#FFFFFF" align="center" valign="top" colspan="6">[Problems / None]</td><td color="#FFFFFF" align="center" valign="top" colspan="6">[Solutions / Unresolved]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">SUGGESTION SUMMARY</th></tr>
  <tr><td color="#FFFFFF" align="left" colspan="12">[1] <strong>[FEATURE TITLE]</strong><br>[Short evidence-based improvement and benefit]</td></tr>
</table>
