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

- **Owner / format:** AI Agent generates one complete report after each task, using exactly one continuous, unified GFM table. All report sections and their columns must remain inside this single table; never split them into separate tables. Output nothing before or after it; no HTML, CSS, separate testing report, or extra commentary.
- **Unified table columns:** Keep this exact single header row: `REPORT SECTION`, `ITEM`, `BEFORE`, `AFTER`, `DETAILS / MATRIX / METRIC`, `TEST / STATUS`, `ENGINEER / PROBLEM / #`, `CONTRIBUTION / SOLUTION / SUGGESTION`. Use the relevant columns for each report section and `—` in inapplicable cells. Do not create section-specific tables or change the unified column structure.
- **BEFORE / AFTER:** One feature title per row. BEFORE shows its existing title or `Missing`; AFTER shows its resulting title only. No descriptions or implementation details.
- **TESTING SUMMARY:** Report actual testing methods (e.g. Unit, Integration, End-to-End, Regression) against actual user-facing features—not code, files, syntax, lint, or builds. One row per tested feature/type. DETAILS / MATRIX / METRIC contains verified outcomes and measured values with units; TEST / STATUS contains executed test count and PASS/FAIL. Governance Engine provides verified records; QA Engineers retain test execution ownership. Never invent or infer results.
- **EXECUTION ENGINEER SUMMARY:** List only Engineers who contributed, using canonical titles in ENGINEER / PROBLEM / # and short descriptions of completed work in CONTRIBUTION / SOLUTION / SUGGESTION.
- **EXECUTION SUMMARY:** Show applicable Debug, Release, RelWithDebInfo, and MinSizeRel Build, EXE Launch, and Runtime Verification results. Include only measured values with units (e.g. duration, CPU, RAM, GPU, FPS, end-to-end time, storage, stability). Mark unrun or unverified checks honestly in TEST / STATUS; never estimate or fabricate.
- **PROBLEM AND SOLUTION:** Put verified task-related issues in ENGINEER / PROBLEM / # and actual fixes or unresolved blockers in CONTRIBUTION / SOLUTION / SUGGESTION; keep entries concise and in Roman Urdu.
- **SUGGESTION SUMMARY:** Put suggestion numbers in ENGINEER / PROBLEM / # and seven concise, evidence-based suggestions in CONTRIBUTION / SOLUTION / SUGGESTION. Option 8, `Apply Everything`, requires user approval.
- **Evidence rule:** Use project records for changes and contributions, QA Engineer evidence for product-feature test results, Governance Engine evidence for AI Agent/framework operational verification, and actual build/runtime evidence for execution metrics. Omit unavailable measurements; never add placeholders, unsupported claims, or text outside the report.

### Unified Task Final Report

| REPORT SECTION | ITEM | BEFORE | AFTER | DETAILS / MATRIX / METRIC | TEST / STATUS | ENGINEER / PROBLEM / # | CONTRIBUTION / SOLUTION / SUGGESTION |
|---|---|---|---|---|---|---|---|
| BEFORE / AFTER | [Feature title] | [Existing title or Missing] | [Resulting title] | — | — | — | — |
| TESTING SUMMARY | [User-facing feature] | — | — | [Testing type; verified result and measured values with units] | [Executed test count; PASS / FAIL] | — | — |
| EXECUTION ENGINEER SUMMARY | — | — | — | — | — | [Canonical Engineer title] | [Actual completed contribution] |
| EXECUTION SUMMARY | [Configuration and step: Debug/Release/etc. — Build/EXE Launch/Runtime Verification] | — | — | [Actual measured value with unit, if available] | [PASS / FAIL / NOT RUN / NOT VERIFIED / BLOCKED] | — | — |
| PROBLEM AND SOLUTION | — | — | — | — | — | [Verified task-related problem] | [Actual fix or unresolved blocker] |
| SUGGESTION SUMMARY | — | — | — | — | — | 1 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 2 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 3 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 4 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 5 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 6 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 7 | [Evidence-based suggestion] |
| SUGGESTION SUMMARY | — | — | — | — | — | 8 | Apply Everything — requires user approval |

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
