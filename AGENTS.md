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

- **Single Entry Point:** This `AGENTS.md` is the project's primary entry point and roadmap. Start here, then inspect and analyze the complete `Intelligent System/` before planning or changing the framework.
- **Mandatory System Analysis:** Read `Intelligent System/README.md` and inspect its actual folders, source files, configuration, MCP Server, Tool Manager, QA modules, dependencies, tests and available runtime evidence. Identify what is working, missing, incomplete, duplicated or broken. Do not assume that documented or configured capabilities are operational without verification.
- **Framework Ownership:** All detailed architecture, internal rules, setup, MCP integration, specialist-role planning, tool discovery and installation, QA, testing, monitoring, recovery and verification procedures belong inside `Intelligent System/`. Treat its README and implementation as the framework authority; do not duplicate its internal manual in this root file.
- **Analysis Before Action:** Compare the user's request with the analyzed system, reuse existing components and make only the smallest necessary changes. Keep framework changes inside `Intelligent System/`. Do not create duplicate modules, external framework folders or unnecessary root files.
- **Execution and Evidence:** The connected AI Agent uses its own verified tools and permissions for application source-code changes, builds, EXE launches and UI interaction. The Intelligent System coordinates task-scoped work and records evidence. Do not claim unsupported capabilities or successful checks without evidence.
- **Task Final Report:** After completing a task, generate the Task Final Report using Section 5 below. Keep the report concise, evidence-based and appropriate to the task size.

## 5 Task Final Report

- **TASK FINAL REPORT:** Har task complete karne ke foran baad neeche diye gaye Markdown table format mein Task Final Report lazmi generate karo. Yeh original report template permanent framework requirement hai: isay kabhi delete, omit, replace ya kisi temporary template se downgrade na karo. Report real task activity aur verified evidence se dynamically banao. Rows, Engineers, features, tests ya metrics ki koi fixed tadaad nahi. Sirf actual verified work dikhao. Har entry short title/value mein ho; lambi descriptions na likho. Jo section ya result apply nahi hota, usay invent na karo.
- **REPORT RENDERER:** Active agent ka supported native Markdown table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo. Agar native Markdown table supported na ho, agent ke supported standard table renderer ka istemal karo.
- **BEFORE / AFTER:** `BEFORE` mein sirf woh feature title ho jo task se pehle project mein maujood tha. `AFTER` mein woh feature title ho jis par agent ne actual kaam karke add/update kiya. Naya feature ho to `BEFORE: Missing`. Sirf short feature titles; koi description nahi.
- **ENGINEER SUMMARY:** Sirf woh task-scoped Engineers/roles dikhao jinhon ne waqai task par kaam kiya. 4-column horizontal layout rakho aur zaroorat par rows barhao. Har cell mein pehle `ENGINEER TITLE` heading, uske neeche exact role title, aur phir us feature/work ka bohat short contribution ho. Koi inactive role nahi.
- **EXECUTION SUMMARY:** Sirf actual Debug/Release ya relevant application run-target EXE launch/runtime results dikhao. `MATRIX` mein measured startup time, CPU %, GPU %, RAM MB aur zaroori runtime metrics short units ke sath hon. Metrics sirf tab likho jab waqai measure hue hon. Build ya launch na hua ho to successful execution claim na karo.
- **TESTING SUMMARY:** Sirf waqai run kiye gaye tests dikhao. Columns isi order mein hon: `TESTING TYPE`, `TESTING TOOL`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. `TESTING TYPE` mein test ki category/method, `TESTING TOOL` mein actual tool/framework/command, aur `TESTING FEATURE` mein tested feature ka short title ho. Matrix mein short measured metric ho. Test count actual numeric count ho. `PASS`/`FAIL` sirf evidence ke mutabiq; jo test nahi hua usay performed na dikhao.
- **PROBLEM AND SOLUTION:** Kaam ke dauran aane wali har actual problem aur uska matching solution side-by-side likho; dono short hon. Unresolved problem ko clearly mark karo. Koi problem na ho to `None` likho.
- **SUGGESTION SUMMARY:** Har suggestion mein sirf short `FEATURE TITLE` aur neeche ek short line ho ke feature add karne se kya faida hoga. Sirf relevant, evidence-based suggestions; fixed count nahi. Approval ke baghair implement na karo.

<table align="center" width="100%" bgcolor="#000000" style="width: 100%; table-layout: fixed; overflow-wrap: anywhere; white-space: normal;">
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">Task Final Report</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">BEFORE</th><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">AFTER</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6" width="50%">[Verified Existing Feature Titles / Missing]</td><td color="#FFFFFF" align="center" colspan="6" width="50%">[Verified Added / Updated Feature Titles]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">ENGINEER SUMMARY</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="3">ENGINEER TITLE<br>[Actual Engineer Title]<br>[Verified contribution]</td>
    <td color="#FFFFFF" align="center" colspan="3">ENGINEER TITLE<br>[Actual Engineer Title]<br>[Verified contribution]</td>
    <td color="#FFFFFF" align="center" colspan="3">ENGINEER TITLE<br>[Actual Engineer Title]<br>[Verified contribution]</td>
    <td color="#FFFFFF" align="center" colspan="3">ENGINEER TITLE<br>[Actual Engineer Title]<br>[Verified contribution]</td>
  </tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">TESTING SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TYPE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TOOL</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING FEATURE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TEST</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="2">[Test Type]</td><td color="#FFFFFF" align="center" colspan="2">[Actual Testing Tool]</td><td color="#FFFFFF" align="center" colspan="2">[Feature Title]</td><td color="#FFFFFF" align="center" colspan="2">[Performance / Result + Unit]</td><td color="#FFFFFF" align="center" colspan="2">[Test Count]</td><td color="#FFFFFF" align="center" colspan="2">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">EXECUTION SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">EXECUTION</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="4">[Debug / Release EXE Launch]</td><td color="#FFFFFF" align="center" colspan="4">[Measured Time / CPU / GPU / RAM / Runtime]</td><td color="#FFFFFF" align="center" colspan="4">[PASS / FAIL / NOT VERIFIED]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">PROBLEM AND SOLUTION</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">PROBLEM</th><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">SOLUTION</th></tr>
  <tr><td color="#FFFFFF" align="center" valign="top" colspan="6">[Problems / None]</td><td color="#FFFFFF" align="center" valign="top" colspan="6">[Solutions / Unresolved]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">SUGGESTION SUMMARY</th></tr>
  <tr><td color="#FFFFFF" align="left" colspan="12">[1] <strong>[FEATURE TITLE]</strong><br>[Short evidence-based improvement and benefit]</td></tr>
</table>
