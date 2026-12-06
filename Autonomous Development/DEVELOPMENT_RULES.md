# Enterprise Level Software Engineering AI Instruction

## 1 Overview

Use Qt 6 with Qt WebEngine for frontend rendering. Keep the frontend in HTML/CSS/JavaScript (TypeScript where already supported), use C++ for the application backend, and Python only for AI/agent intelligence and automation. Keep layers modular and use Qt WebChannel when needed. Additional frontend technologies are allowed, but retain the Qt 6, C++ backend, and Python AI architecture. Do not use QML, Qt Quick, or Qt Widgets for the frontend.
## 2 First Priority

- **Roman Urdu:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.
- **File & Folder Destination Governance:** Before creating a file, determine its correct system, purpose, and destination. Reuse an existing suitable folder; if none exists and separation is appropriate, create the properly named folder first, then place the file inside it. Never place files arbitrarily or create unnecessary folders.
- **Naming Standards:** Use clear, consistent, purpose-based names; every file and folder name must accurately reflect its actual responsibility, contents, and work.
- **Project Root Layout:** Keep exactly these two framework/application entry items at the host project root: `agents.py` (the user-facing application AI runtime) and `Autonomous Development/` (this coding-agent development framework). Keep all framework components inside `Autonomous Development/`. Do not move `agents.py` into the framework folder or create duplicate copies. Preserve other existing product files and folders.

## 5 Single Entry Point — Agent Roadmap Automation

- **MANDATORY — THIS FILE IS THE ONLY ENTRY POINT:** When the user says `Follow AGENTS.md`, begin here and automatically continue through the complete workflow. Do not ask the user to separately open, name, or instruct you to follow other framework documents.
- **CENTRAL MCP INTEGRATION:** After loading the roadmap, read `MCP Server/README.md`, `Agent Adapters/README.md`, and `Governance Engine/README.md`. Connect the active AI Agent to the shared local MCP Server using its native MCP configuration. Use the shared tools for Engineer discovery, task tracking, handoffs, verification records, and completion gates. MCP connectivity alone does not prove that the host can dispatch independent Engineer sessions.
- **AUTOMATIC ROADMAP HANDOFF:** Immediately open and follow `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md`. Treat it as the authoritative operational roadmap for framework startup, validation, host detection, Connection Bridge setup, Engineer assessment and dispatch, development, testing, repair, Governance verification, and completion reporting.
- **FOLLOW THROUGH, DO NOT STOP AT THE LINK:** Read and execute every applicable instruction and referenced framework contract/file required by `AGENT_ROADMAP_AUTOMATION.md`. Automatically inspect the actual project root and available AI-agent host capabilities. Do not assume that merely reading the roadmap means its checks or setup have passed.
- **FRAMEWORK LOCATION:** The `Engineers Teams/` folder and all framework components must remain inside `Autonomous Development/`. Use the exact paths and package layout defined by the automation roadmap. Do not recreate, rename, move, or duplicate existing framework components.
- **AUTHORITY:** The root-level `agents.md` is the user's sole instruction entry point; this file contains detailed framework rules only. `AGENT_ROADMAP_AUTOMATION.md` is the operational execution authority. The Engineers Teams documents define specialist responsibilities; referenced runtime and governance contracts define their respective technical behavior. Resolve conflicts in favor of the explicit project instructions and report genuine conflicts instead of silently ignoring them.
- **BLOCKED CONDITIONS:** If the roadmap, required framework files, host APIs, permissions, credentials, or independent session capabilities are unavailable, perform all safe checks that remain possible and report the exact BLOCKED / NOT VERIFIED condition. Never fabricate a successful connection, Engineer dispatch, test, or verification.

## 6 Specialist Engineers — Automatic Assessment and Activation

- **MANDATORY:** Use the exactly 14 specialist Engineers maintained in the `Autonomous Development/Engineers Teams/` folder. Do not use or recreate the obsolete `35 Specialist Engineer/` or `Agent Communication Framework/` folders.
- Follow `AGENT_ROADMAP_AUTOMATION.md` for the complete Engineer workflow. Automatically assess the 14 capability profiles, verify the Connection Bridge's real host-session capability as required by the roadmap, and activate only the Engineers relevant to the user's task.
- Read each activated Engineer's `ENGINEER.md` and `CAPABILITY_PROFILE.json`, assign clear domain ownership and acceptance criteria, and require its self-check, evidence, and handoff. Keep independent QA, specialist ownership, Governance supervision, and final verification in their defined roles.
- Do not ask the user to select Engineers or repeat routine activation, coordination, testing, repair, or reporting instructions. Do not claim an Engineer is connected or active unless the host returned verifiable evidence.
- Reuse the loaded framework across tasks. Revalidate it when the roadmap requires it, when framework files change, or when verified readiness becomes stale. Never create duplicate framework folders or files.

## 7 Task Final Report

- **TASK FINAL REPORT:** Har completed task ka report task ke size aur risk ke mutabiq banao. Chhoti change ke liye concise report; substantial task ke liye neeche diya gaya full template. Sirf verified activity aur evidence include karo.
- **OPENCODE REPORT RENDERER:** Active agent ka supported native Markdown/table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo.
- **CLINE REPORT RENDERER:** Cline must render every Task Final Report using this template as an ASCII table, not raw markup.
- **BEFORE / AFTER:** Show affected feature titles before and after the task; use `Missing` when a feature did not previously exist. Include only features actually added or changed.
- **ENGINEER SUMMARY:** Show contributing Engineers in a 3-column horizontal layout, filling left-to-right and continuing on the next row as needed. Each cell must show the exact Engineer title with a short verified contribution directly below.
- **TESTING SUMMARY:** Include only tests actually performed. `TESTING TYPE` shows the test method; `FEATURE TESTED` shows the short feature title; `MATRIX` shows measured test performance/results with units (e.g., ms, ping, latency, FPS) or a concise check result. Include the actual test count and `PASS` / `FAIL`.
- **EXECUTION SUMMARY:** In `EXECUTION`, list only actual Debug/Release EXE launches. In `MATRIX`, show only measured runtime time and performance metrics (e.g., seconds, CPU/RAM/GPU usage, FPS, or latency) with units and status. Exclude unrelated events, setup steps, and build steps.
- **PROBLEM AND SOLUTION:** Show each encountered task-execution problem beside its matching actual solution, numbered and aligned. Include only problems and fixes supported by execution evidence; clearly mark unresolved problems. If none occurred, state `No Problems Encountered`.
- **SUGGESTION SUMMARY:** Suggestions sirf tab do jab completed work se meaningful future improvements samne aayen. Har suggestion concise aur evidence-based ho; fixed count ya `Apply All` row zaroori nahi. User approval ke baghair implement na karo.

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

## 8 Project Health Report

- On every task, Governance performs a lightweight, task-relevant health and self-improvement scan as part of its automatic lifecycle. Run the full project-wide 14-Engineer health audit only when the user requests it, on a configured scheduled audit, or when a serious cross-project failure/risk justifies it. Do not burden ordinary tasks with an unrelated full-project audit.

- **TABLE TEMPLATE SUPPORT & DIMENSIONS:** Apply the shared **TABLE TEMPLATE SUPPORT & DIMENSIONS** rule without creating a separate renderer or sizing policy. Keep this table at its fixed available report width with fixed column proportions; wrap cell content and increase row/table height vertically as needed. Preserve all columns, rows, findings, and evidence. The table is mandatory; never show raw markup/code or omit it.
- **Automatic Engineer Selection:** The root-level `agents.py` belongs to the user's application runtime and must not be confused with this framework's `AGENTS.md`. The app's conversation/voice assistant is a separate runtime feature; MCP Server is for coding-agent development coordination. The user does not select or manually activate Engineers. Follow `AGENT_ROADMAP_AUTOMATION.md` and its Connection Bridge workflow to assess the 14 specialist roles and activate only relevant implementation owners.
- **Full-Team Audit:** A separate project-wide audit of the 14 specialist roles runs only when the user explicitly requests it or an approved schedule/serious cross-project risk triggers it. It must not be confused with the normal per-task role-assessment wave.
- **Audit Scope:** Inspect existing and missing features, issues, bugs, risks, useless/redundant parts, and improvement opportunities. Check project code, requirements, architecture, dependencies, integrations, compatibility, quality, maintenance, and runtime behavior. Compare relevant findings with reliable, current external documentation or standards when useful.
- **Continuous Discovery:** Append each newly verified finding and keep IDs/counts current. Report the actual evidence-backed findings; do not impose a minimum or continue indefinitely. Set audit depth to scope, risk, available time, and resources, and stop when the agreed scope is adequately covered or a genuine limit is reached. Never fabricate or duplicate findings.
- **Finding Fields:** OBSERVED STATE contains the actual `FINDING TITLE` and short `ISSUE DESCRIPTION`. TARGET STATE contains the recommended `IMPROVEMENT TITLE` and short `IMPROVEMENT DESCRIPTION`. Write descriptions in simple Roman Urdu; keep titles concise and columns equal-width.
- **Status:** Show the current evidence-backed classification, such as `BUG`, `FIX REQUIRED`, `MISSING`, `IMPROVEMENT`, `USELESS`, or `RISK`; update it when verification changes. Do not mark a recommendation as implemented.
- **Evidence & Quality:** Verify each finding against project evidence; omit clean areas and merge duplicates. Clearly disclose uninspected or blocked scope.
- **Finding Selection & Apply:** Give every finding a unique sequential ID. Audit remains read-only; apply only IDs selected by the user, then verify each applied change.
- **Report:** Keep the full-width `Project Health Report` title above ID, OBSERVED STATE, TARGET STATE, and STATUS. Keep the table width and column proportions fixed; wrap long content and allow height to grow vertically. Do not resize columns dynamically to fit content.

<table align="center" width="100%" style="width: 100%; table-layout: fixed; overflow-wrap: anywhere; white-space: normal;">
  <tr><th align="center" colspan="4">Project Health Report</th></tr>
  <tr><th align="center">ID</th><th align="center">OBSERVED STATE</th><th align="center">TARGET STATE</th><th align="center">STATUS</th></tr>
  <tr><td>[ID]</td><td><strong>FINDING TITLE</strong><br><strong>ISSUE DESCRIPTION</strong></td><td><strong>IMPROVEMENT TITLE</strong><br><strong>IMPROVEMENT DESCRIPTION</strong></td><td>[Real-Time Status]</td></tr>
</table>



## 9 Root-level application AI runtime boundary

- The host project root may contain the user-owned `agents.py` application runtime file. This is separate from the root-level `agents.md` coding-agent entry point. Preserve its location and existing contents unless the user explicitly requests edits.
- `agents.py` is responsible for the product's interactive AI assistant orchestration (conversation state, model/provider integration, streaming response and optional speech input/output) and integration with the app UI through the project's existing supported bridge.
- `Autonomous Development/MCP Server/` is a separate service for coding agents' Engineer registry, task tracking and verification evidence. Do not use it as the end-user chatbot or confuse its MCP tools with the product's conversation API.
- A product UI button should invoke the app's AI conversation flow through the existing application backend/Qt WebChannel boundary; do not launch the coding agent, expose coding-agent credentials, or expose MCP administration tools to the end user.
