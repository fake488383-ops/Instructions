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

## 4 AGENTS Roadmap — Intelligent System Entry Point

- **Single Entry Point:** This `AGENTS.md` is the project's primary entry point and roadmap. When an AI Agent receives a task, it must start here, then inspect and analyze the complete `Intelligent System/` before planning or changing framework behavior.
- **Mandatory System Analysis:** Read `Intelligent System/README.md` and inspect the actual framework structure, source files, configuration, MCP server, Tool Manager, QA modules, dependencies, tests and available runtime evidence. Identify what already works, what is missing, what is incomplete, and what is broken. Do not assume documented or configured capabilities are operational.
- **Framework Ownership:** All detailed architecture, internal rules, setup, MCP integration, specialist-role planning, tool discovery/installation, QA, testing, monitoring, recovery and verification procedures belong inside `Intelligent System/`. Treat its README and implementation as the authority for those details. Do not duplicate its internal operating manual in this root roadmap.
- **Analysis Before Action:** Compare the user's request with the analyzed framework state. Reuse existing components, identify the smallest required changes, and make Intelligent System changes only inside `Intelligent System/`. Do not create duplicate modules, external framework folders or unnecessary root files.
- **Execution and Evidence:** The connected AI Agent uses its own verified tools and permissions to edit project code, run builds, launch the app and perform UI checks. Intelligent System coordinates and records the workflow according to its internal documentation. Never claim a capability or result without live evidence.
- **Task Final Report:** After completing the task, generate the report using Section 5 below. Keep this root report-format requirement here; all framework implementation and operational details remain inside `Intelligent System/`.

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
