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


## 4 Engineering Discipline and Framework

- Follow the complete Engineering Discipline Framework maintained in the project-root `Engineers/` directory. This root-level framework is the authoritative source for the 35 Engineers, their specialist roles, responsibilities, capabilities, collaboration, governance, and engineering procedures. Read and follow all applicable framework instructions before assigning or performing engineering work.

## 5 Testing Engine

- Follow the complete Testing Engineering framework maintained in the project-root `Testing Engineering/` directory. This root-level framework is the authoritative source for the Testing Engine's architecture, responsibilities, instructions, operating procedures, supervision, and verification requirements. Read and follow all applicable instructions before using or activating the Testing Engine.

## 6 Task Final Report

After every task, automatically generate one clear, concise report table in the AI Agent's response. Include only actual work and relevant results. Do not include evidence references, session IDs, internal logs, lengthy explanations, or empty sections.

- **BEFORE / AFTER:** Show the relevant feature or component names before and after the task.
- **TESTING SUMMARY:** Include the columns `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, and `STATUS`. `MATRIX` shows the actual test setup, such as platform, build configuration, device, or browser. `TEST` briefly states what was tested. `STATUS` shows the actual result.
- **ENGINEER SUMMARY:** List each Engineer who actually worked, using the exact canonical Engineer title and one short description of the work performed. Do not list Engineers who did not contribute.
- **PROBLEM / SOLUTION:** Briefly state the relevant problem and the solution applied. If no problem occurred, say `None`.
- **SUGGESTIONS:** Include only useful, relevant improvement suggestions. Do not invent suggestions or force a fixed number.

Always show the report as a properly rendered table. If the preferred table renderer is unavailable, use a supported Markdown table. Keep the report simple and readable; never omit it because a task is partial, failed, blocked, or stopped.

<table align="center" width="100%" style="table-layout: fixed;">
  <tr><th align="center" colspan="2">TASK FINAL REPORT</th></tr>
  <tr><th align="center" width="50%">BEFORE</th><th align="center" width="50%">AFTER</th></tr>
  <tr><td align="center">[Relevant existing features]</td><td align="center">[Features changed or added]</td></tr>
  <tr><th align="center" colspan="2">TESTING SUMMARY</th></tr>
  <tr><th>TESTING TYPE</th><th>TESTING FEATURE</th><th>MATRIX</th><th>TEST</th><th>STATUS</th></tr>
  <tr><td>[Testing type]</td><td>[Feature tested]</td><td>[Platform / configuration / device / browser]</td><td>[Short test description]</td><td>[PASS / FAIL / NOT RUN]</td></tr>
  <tr><th align="center" colspan="2">ENGINEER SUMMARY</th></tr>
  <tr><th>ENGINEER TITLE</th><th colspan="4">SHORT CONTRIBUTION</th></tr>
  <tr><td>[Exact Engineer title]</td><td colspan="4">[Short description of actual work]</td></tr>
  <tr><th align="center" colspan="5">PROBLEM / SOLUTION</th></tr>
  <tr><th colspan="2">PROBLEM</th><th colspan="3">SOLUTION</th></tr>
  <tr><td colspan="2">[Problem or None]</td><td colspan="3">[Solution or Not required]</td></tr>
  <tr><th align="center" colspan="5">SUGGESTIONS</th></tr>
  <tr><td colspan="5">[Relevant suggestions, or None]</td></tr>
</table>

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
