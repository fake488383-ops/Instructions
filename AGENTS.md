# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6 as the application framework and Qt WebEngine to render the frontend. Keep frontend code separate: HTML for structure, CSS for styling, JavaScript for browser-side behavior, and TypeScript where the established frontend build supports it. Use C++ for the core application backend, native/system operations, and performance-critical processing. Use Python for AI/agent intelligence and framework automation, never as the application backend. Keep all layers modular and communicate through explicit interfaces; use Qt WebChannel for JavaScript-to-C++ communication when required. Do not use QML, Qt Quick, or Qt Widgets for the frontend.

## 2 Communication

- **Roman Urdu:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **First-Time & As-Needed Project Analysis:** Analyze only the project areas required by the task. Reuse verified findings, inspect related dependencies and references when needed, and expand to broader or full-project analysis only when task scope, cross-component impact, uncertainty, or risk genuinely requires it. Do not repeat analysis without a concrete reason.
- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.
- **File & Folder Destination Governance:** Before creating a file, determine its correct system, purpose, and destination. Reuse an existing suitable folder; if none exists and separation is appropriate, create the properly named folder first, then place the file inside it. Never place files arbitrarily or create unnecessary folders.
- **Naming Standards:** Use clear, consistent, purpose-based names; every file and folder name must accurately reflect its actual responsibility, contents, and work.
- **Project Root Cleanliness:** Keep the entire project root clean. Do not create extra files or folders directly in the root. Keep all project work within the existing designated locations and create only root-level items explicitly required by the established project structure.

## 4 Engineering Team

The AI Agent must verify that the `Engineering Team/` folder exists directly in the project root, then fully follow its complete framework, including all applicable engineering governance, rules, instructions, procedures, Engineer roles, responsibilities, domain ownership, collaboration requirements, and professional standards. Do not skip, bypass, or contradict its authoritative instructions.

## 5 Governance Engine

The AI Agent must verify that the `Governance Engine/` folder exists directly in the project root, then fully follow its complete framework, including all applicable governance rules, instructions, operational procedures, coordination requirements, supervision processes, and defined responsibilities. Do not skip, bypass, or contradict its authoritative instructions.

## 6 Task Final Report

- **TESTING SUMMARY:** Report actual tests performed by QA and other Engineers. `TESTING TYPE` = real test type used; `TESTING FEATURE` = exact user-facing feature or child feature tested, not code/module names; `MATRIX` = brief measured performance (e.g. ms, s, ping); `TEST` = actual test count; `STATUS` = `PASS` or `FAIL`. Use concise entries and never invent tests or results.

- **BEFORE:** Show each affected feature's existing main title; write `Missing` if it does not exist.
- **AFTER:** Show only the main titles of features added or updated. Keep both sides short; no descriptions.
- **PROBLEM AND SOLUTION:** List each actual task-execution problem as a separate numbered, short description in `PROBLEM`; show its matching numbered solution on the same row in `SOLUTION`. Keep both as horizontal side-by-side lists, aligned point by point. Report only encountered problems and actual resolutions; mark unresolved problems clearly and never invent issues or fixes.
- **ENGINEER SUMMARY:** List only Engineers who actually contributed, using each exact official title and a brief description of completed work beneath it. Match entries to contributors; omit non-contributors and never invent work.
- **EXECUTION SUMMARY:** List only actual executable/runtime events (e.g. Debug EXE Launch, Release EXE Launch, CPU Usage, RAM Usage, GPU Usage, GPU Memory Usage, Runtime Performance). `MATRIX` = actual real-time measured value with unit (e.g. startup seconds, CPU/GPU %, RAM/VRAM MB, response ms); `STATUS` = `PASS` or `FAIL`. Never list configuration/build steps or invent measurements.
- **SUGGESTION SUMMARY:** Provide exactly seven project-relevant future improvement suggestions based on completed work. Show each in a numbered list with a concise `FEATURE TITLE` and a short description of the recommended improvement and its benefit. Item 8 must be `Apply All`; never apply suggestions without the user's explicit approval. Do not use a table.

<table align="center" width="100%" bgcolor="#000000" style="table-layout: fixed;">
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">Task Final Report</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">BEFORE</th><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">AFTER</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6" width="50%">[Existing Feature Titles / Missing]</td><td color="#FFFFFF" align="center" colspan="6" width="50%">[Added / Updated Feature Titles]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">ENGINEER SUMMARY</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="4">Engineer Title<br>[Short actual contribution in English]</td>
    <td color="#FFFFFF" align="center" colspan="4">Engineer Title<br>[Short actual contribution in English]</td>
    <td color="#FFFFFF" align="center" colspan="4">Engineer Title<br>[Short actual contribution in English]</td>
  </tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">TESTING SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TYPE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING FEATURE</th><th color="#FFFFFF" align="center" colspan="3" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TEST</th><th color="#FFFFFF" align="center" colspan="3" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="2">[Full actual Testing Type]</td><td color="#FFFFFF" align="center" colspan="2">[Actual tested child feature]</td><td color="#FFFFFF" align="center" colspan="3">[Short measured value + unit, or concise actual check result]</td><td color="#FFFFFF" align="center" colspan="2">[Actual count, e.g. 4 tests]</td><td color="#FFFFFF" align="center" colspan="3">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">EXECUTION SUMMARY</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">EXECUTION</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">STATUS</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="4">[Actual EXE launch / resource usage / runtime event]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Actual real-time measured value + unit, e.g. 0.8 s / 12% / 180 MB / 45 ms]</td>
    <td color="#FFFFFF" align="center" colspan="4">[PASS / FAIL]</td>
  </tr>
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">PROBLEM AND SOLUTION</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">PROBLEM</th><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">SOLUTION</th></tr>
  <tr><td color="#FFFFFF" align="left" valign="top" colspan="6">1. [Short description of actual problem]<br>2. [Short description of next actual problem]</td><td color="#FFFFFF" align="left" valign="top" colspan="6">1. [Matching solution for problem 1]<br>2. [Matching solution for problem 2]</td></tr>
  </table>

### SUGGESTION SUMMARY

1. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
2. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
3. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
4. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
5. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
6. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
7. **[FEATURE TITLE]** — [Short description of the recommended improvement and its project benefit]
8. **Apply All** — Apply all seven suggestions only after the user's explicit approval.

## 7 Project Health Report

- **Rendering Fallback:** If the agent or response renderer cannot render the required visual/HTML table, automatically use a **GitHub-flavored Markdown table** as the fallback. Ensure the table is valid and renders correctly in the agent's response; preserve the report's columns, rows, finding fields, and evidence. Do not output raw HTML table code, omit the table, or substitute an unrelated format when GitHub-flavored Markdown tables are supported.
- **Rendering:** Always render an actual unified full-width visual table (`width="100%"`) with equal-width OBSERVED STATE and TARGET STATE columns. If the current renderer does not support tables, automatically use another available supported renderer while preserving the report's structure; never omit the table or show only raw code/Markdown.
- **Engineer Selection:** `0` lists all 35 engineers vertically (`1`–`35`). Selecting a number + Enter starts a scoped audit of that engineer's discipline, bounded by relevant scope and available resources; stop when coverage is sufficient or a genuine limit is reached.
- **Full-Team Audit:** `00` + Enter activates all 35 engineers together. They coordinate a continuous, project-wide audit, covering their respective disciplines and sharing findings without duplicates.
- **Audit Scope:** Inspect existing and missing features, issues, bugs, risks, useless/redundant parts, and improvement opportunities. Check project code, requirements, architecture, dependencies, integrations, compatibility, quality, maintenance, and runtime behavior. Compare relevant findings with reliable, current external documentation or standards when useful.
- **Continuous Discovery:** Append each newly verified finding and keep IDs/counts current. Report the actual evidence-backed findings; do not impose a minimum or continue indefinitely. Set audit depth to scope, risk, available time, and resources, and stop when the agreed scope is adequately covered or a genuine limit is reached. Never fabricate or duplicate findings.
- **Finding Fields:** OBSERVED STATE contains the actual `FINDING TITLE` and short `ISSUE DESCRIPTION`. TARGET STATE contains the recommended `IMPROVEMENT TITLE` and short `IMPROVEMENT DESCRIPTION`. Write descriptions in simple Roman Urdu; keep titles concise and columns equal-width.
- **Status:** Show the current evidence-backed classification, such as `BUG`, `FIX REQUIRED`, `MISSING`, `IMPROVEMENT`, `USELESS`, or `RISK`; update it when verification changes. Do not mark a recommendation as implemented.
- **Evidence & Quality:** Verify each finding against project evidence; omit clean areas and merge duplicates. Clearly disclose uninspected or blocked scope.
- **Finding Selection & Apply:** Give every finding a unique sequential ID. Audit remains read-only; apply only IDs selected by the user, then verify each applied change.
- **Report:** Keep the full-width `Project Health Report` title above ID, OBSERVED STATE, TARGET STATE, and STATUS. Fit ID width dynamically to its longest value; do not reserve excess space.

<table align="center" width="100%" style="table-layout: fixed;">
  <tr><th align="center" colspan="4">Project Health Report</th></tr>
  <tr><th align="center">ID</th><th align="center">OBSERVED STATE</th><th align="center">TARGET STATE</th><th align="center">STATUS</th></tr>
  <tr><td>[ID]</td><td><strong>FINDING TITLE</strong><br><strong>ISSUE DESCRIPTION</strong></td><td><strong>IMPROVEMENT TITLE</strong><br><strong>IMPROVEMENT DESCRIPTION</strong></td><td>[Real-Time Status]</td></tr>
</table>
