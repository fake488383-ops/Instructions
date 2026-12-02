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
- **File Cleanliness:** Review project files when relevant to identify unused, obsolete, redundant, or unnecessary files. Verify references, dependencies, build configurations, and runtime use before classifying any file as unnecessary. Remove a file only when its lack of need is confirmed and deletion is safe. Never delete required, user-owned, or uncertain files.
- **Duplicate File Prevention:** Never create duplicate files anywhere in the project. Before creating a file, check whether the required file already exists; reuse or update the existing file when appropriate. Avoid copies with alternate names or unnecessary suffixes.
- **Meaningful Code Comments:** Add concise comments where they clarify non-obvious logic, decisions, or warnings; avoid comments that merely repeat the code.


## 4 Engineering Discipline and Framework

- The canonical engineering discipline, specialist ownership, collaboration, quality, safety and evidence rules are maintained in `Engineers/ENGINEERING_GOVERNANCE.md`.
- Agent integration and required context loading are defined in `Engineers/AGENT_INTEGRATION_CONTRACT.md`.
- The continuous implementation and QA lifecycle is defined in `Engineers/CONTINUOUS_ENGINEERING_WORKFLOW.md`.
- Real multi-agent execution requirements are defined in `Engineers/MULTI_AGENT_EXECUTION_ARCHITECTURE.md`.
- The canonical 35-Engineer framework is the project-root `Engineers/` directory. The separate Central Testing Engine is maintained under `Testing/`; it is not a 36th Engineer and does not replace either QA role.
- Before implementation, follow the applicable canonical documents and load the complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` for every activated Engineer.


### 4.1 Testing Engine

- **Canonical Location:** The Central Testing Engine is maintained separately in the project-root `Testing/` directory. It is a supervisory system, not a 36th Engineer, and must not replace the 35-Engineer framework or the QA Testing and QA Automation Engineers.
- **Mandatory Context Loading:** Before using or activating the Testing Engine for a task, read `Testing/README.md` and the relevant instructions, contracts, configuration and schemas under `Testing/`. Follow the documented folder responsibilities and operating lifecycle; do not assume that reading this entry point alone is sufficient.
- **When to Involve It:** Use the Testing Engine when the task requires supervision or coordination of the Agent/Engineer workflow, runtime/session monitoring, dispatch verification, operational diagnosis/recovery, independent completion verification, or audit evidence. For ordinary feature work, follow the applicable engineering workflow and involve the Engine wherever its documented gates or supervisory checks apply.
- **Role Separation:** The Testing Engine supervises, coordinates, monitors and verifies workflow execution. Assign implementation and specialist fixes to the accountable domain Engineer. Assign product testing/retesting to QA Testing Engineer and test automation to QA Automation Engineer. Never let the Testing Engine take over these specialist responsibilities.
- **Evidence-Based Execution:** Verify actual Engineer dispatch, session identity, progress, outputs, changed files, required checks and completion evidence through supported runtime integrations. A role profile, planned dispatch, instruction or agent claim is not proof of execution. Report unavailable signals and unverified capabilities honestly.
- **Safe Operations:** Operate autonomously only within the authorized project workspace and configured capabilities. Use bounded, reversible recovery where supported. Respect OS/provider permissions and required approvals; do not bypass access controls or perform restricted, destructive, irreversible or externally consequential actions without authorization.
- **Completion Gate:** Apply the Testing Engine's relevant verification and evidence gates before declaring the task complete. Report PASS only when required work and checks are actually verified; otherwise use the appropriate PARTIAL, FAIL, BLOCKED or NOT VERIFIED status. Never claim runtime monitoring, dispatch or recovery is operational until the real host/adapter integration has been implemented and tested.

## 5 Task Final Report

- **Rendering Fallback:** If the agent or response renderer cannot render the required visual/HTML table, automatically use a **GitHub-flavored Markdown table** as the fallback. Ensure the table is valid and renders correctly in the agent's response; preserve all required columns, rows, and report data. Do not output raw HTML table code, omit the table, or substitute an unrelated format when GitHub-flavored Markdown tables are supported.
- **Background:** Prefer a solid black (`#000000`) background when the response renderer supports it; otherwise use a clean, readable supported style without breaking the report.
- **Rendering Style:** Always render an actual full-width, fixed-layout visual table with equal 50% BEFORE/AFTER columns and centered content. If the current renderer does not support tables, automatically use another available supported renderer; never omit the table or show only raw code/Markdown.
- **Automatic Task Completion Report:** After all task implementation, integration, testing, and verification are complete, automatically generate the Task Final Report table in the agent's response. Never generate it prematurely or require a user command or confirmation.
- **In-Agent Rendering:** Render the report directly in the AI agent's response; never create a report file unless explicitly requested.
- **Dynamic Table:** Show only relevant, actual results; add rows as needed. Replace every template placeholder with verified content and never display unresolved placeholders, unrelated items, or empty rows.
- **BEFORE / AFTER:** Show only feature titles in BEFORE and AFTER, one feature per cell; use `Missing` when no prior feature exists. Never add descriptions, versions, or unrelated details.
- **ENGINEER SUMMARY:** List only contributing engineers, using the exact canonical Engineer titles from the activated `Engineers/` profiles and a short English contribution.
- **TESTING SUMMARY:** Use exactly five columns in this order: `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. For every AFTER feature, list each actually tested child feature separately and use full Testing Type names. `MATRIX` shows the relevant short, live-measured performance value with its unit (e.g., `420 ms`, `3.5 s`, `60 FPS`, `18% CPU`, `640 MB RAM`), or a concise actual check result when no numeric metric applies. `TEST` shows the actual number of test cases/checks executed for that row (e.g., `4 tests`); never count planned or skipped tests. `STATUS` shows the evidence-based `PASS`/`FAIL`. Show only tests actually run; never invent values or rows.
- **EXECUTION SUMMARY:** Show each applicable configuration separately: `Debug`, `Release`, `RelWithDebInfo`, and `MinSizeRel`. For each, report actual build result, EXE launch result (launched successfully or failed), and runtime verification in chronological execution order. In `METRIC`, show short measured values and units such as build duration (`4.2 s`), EXE startup time (`1.8 s`), CPU (`18%`), RAM (`640 MB`), GPU, FPS, or stability where relevant. Put verified `PASS`/`FAIL` in `STATUS`; use `BLOCKED`/`UNVERIFIED` when a configuration or check cannot be tested. Never imply an EXE launched if it did not; omit unavailable or irrelevant measurements.
- **PROBLEM AND SOLUTION:** Report verified problems related to the task and their actual fixes; include unrelated issues only when materially important, clearly labeling them separately. List unresolved task blockers. Use equal-width columns and concise Roman Urdu.
- **SUGGESTION SUMMARY:** Provide exactly seven concise, useful, evidence-based feature suggestions. If fewer than seven strong opportunities are found, derive additional relevant suggestions from other genuine project improvement areas; never invent or duplicate suggestions. Number them 1–7 in one full-width cell, with each short description below its title. Include **Apply Everything** as option 8 to apply all seven suggestions together, only after user approval.
- **METRIC:** Keep values compact and readable, always with units (`420 ms`, `3.5 s`, `60 FPS`, `18%`, `640 MB`). In Testing Summary, `MATRIX` contains the relevant test measurement; in Execution Summary, `METRIC` contains build duration, launch/startup time, and relevant runtime performance. Never fabricate or substitute estimates for measured values.
- **EXECUTION STATUS:** Use the evidence-backed status `PASS`, `FAIL`, `UNVERIFIED`, or `BLOCKED`, consistent with Section 5. Never report incomplete or unverified work as PASS.
- **LIVE DATA & REAL-TIME METRICS:** Dynamically refresh runtime metrics, child-feature test measurements, and test `PASS`/`FAIL` statuses as execution progresses. Show actual values with relevant units; never use static, fabricated, or example results in a real report.
<table align="center" width="100%" bgcolor="#000000" style="table-layout: fixed;">
  <tr><th color="#FFFFFF" colspan="12" align="center" bgcolor="#000000">Task Final Report</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">BEFORE</th><th color="#FFFFFF" align="center" colspan="6" width="50%" bgcolor="#000000">AFTER</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6" width="50%">[Existing Features]</td><td color="#FFFFFF" align="center" colspan="6" width="50%">[Updated Features]</td></tr>
  <tr><th color="#FFFFFF" align="center" colspan="12" bgcolor="#000000">ENGINEER SUMMARY</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="4">[Engineer Title]<br>[Short contribution in English]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Engineer Title]<br>[Short contribution in English]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Engineer Title]<br>[Short contribution in English]</td>
  </tr>
  <tr><th color="#FFFFFF" align="center" colspan="12" bgcolor="#000000">Testing Summary</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING TYPE</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TESTING FEATURE</th><th color="#FFFFFF" align="center" colspan="3" bgcolor="#000000">MATRIX</th><th color="#FFFFFF" align="center" colspan="2" bgcolor="#000000">TEST</th><th color="#FFFFFF" align="center" colspan="3" bgcolor="#000000">STATUS</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="2">[Full actual Testing Type]</td><td color="#FFFFFF" align="center" colspan="2">[Actual tested child feature]</td><td color="#FFFFFF" align="center" colspan="3">[Short measured value + unit, or concise actual check result]</td><td color="#FFFFFF" align="center" colspan="2">[Actual count, e.g. 4 tests]</td><td color="#FFFFFF" align="center" colspan="3">[PASS / FAIL]</td></tr>
  <tr><th color="#FFFFFF" align="center" colspan="12" bgcolor="#000000">Execution Summary</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">EXECUTION</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">METRIC</th><th color="#FFFFFF" align="center" colspan="4" bgcolor="#000000">STATUS</th></tr>
  <tr>
    <td color="#FFFFFF" align="center" colspan="4">[Configuration + Build / EXE Launch / Runtime, one event per row]</td>
    <td color="#FFFFFF" align="center" colspan="4">[Actual short value + unit, e.g. 4.2 s build / 1.8 s startup / 18% CPU]</td>
    <td color="#FFFFFF" align="center" colspan="4">[PASS / FAIL / BLOCKED / UNVERIFIED]</td>
  </tr>
  <tr><th color="#FFFFFF" align="center" colspan="12" bgcolor="#000000">PROBLEM AND SOLUTION</th></tr>
  <tr><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">PROBLEM</th><th color="#FFFFFF" align="center" colspan="6" bgcolor="#000000">SOLUTION</th></tr>
  <tr><td color="#FFFFFF" align="center" colspan="6">[Short Roman Urdu problem description]</td><td color="#FFFFFF" align="center" colspan="6">[Short Roman Urdu solution description]</td></tr>
  <tr><th color="#FFFFFF" align="center" colspan="12" bgcolor="#000000">SUGGESTION SUMMARY</th></tr>
  <tr><td color="#FFFFFF" align="left" colspan="12">1.&nbsp;&nbsp;<strong>[Feature Title]</strong><br>&nbsp;&nbsp;&nbsp;&nbsp;[Short description of the recommended feature and its expected benefit]</td></tr>
</table>

## 6 Project Health Report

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
