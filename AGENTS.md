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


## 4 Framework Instructions

These three framework components work together: this `AGENTS.md` is the entry point, `Engineering Team/` is the authority for all 35 specialist Engineers, and `Governance Engine/` is the authority for AI Agent operations and framework supervision. Do not treat this file or a README summary as a substitute for the full authoritative instructions.

### First-Time Framework Initialization

When this framework is first introduced, or when `Follow AGENTS.md` is invoked and no valid initialization state exists, the AI Agent must coordinate one complete framework analysis before ordinary task execution:

1. Read this complete `AGENTS.md`.
2. Analyze the complete `Engineering Team/` framework: shared governance and project context, the canonical 35-role registry, and **every one of the 35 Engineers' complete `ENGINEER.md` and `CAPABILITY_PROFILE.json` files**. Understand each role's domain, full responsibility, capabilities, boundaries, collaboration, dependencies, and verification ownership. Do not analyze only the roles expected for the first task.
3. Analyze the complete `Governance Engine/` instructions and relevant implementation: mission, responsibility boundaries, lifecycle, contracts, policies, bootstrap, registries/state, adapters, runtime integration, execution, monitoring, verification, evidence, and safety. Inspect existing mechanisms rather than assuming documented capabilities are already implemented.
4. Follow the Governance Engine's authoritative bootstrap, host-discovery, adapter-integration, and verification procedures. Use only real host capabilities and granted permissions; never claim a connection or execution that has not been verified.
5. Build or refresh the persistent framework-knowledge index using the existing Governance Engine registry/state mechanisms, as directed by Governance Engine. Preserve authoritative source references and source fingerprints. Do not create a duplicate registry or replace the original role instructions with cached summaries.
6. Mark initialization complete only after the required analysis, validation, and available runtime checks have actual evidence. Clearly record anything blocked, unsupported, or not verified.

### Subsequent Task Execution

After successful initialization, use the verified framework knowledge and change-detection state rather than repeating the complete framework analysis on every task. For each task, identify and activate **every Engineer relevant to the actual scope and dependencies**—not automatically all 35, and not fewer than the task requires. Give every activated Engineer its complete authoritative role instructions and assign work according to the existing domain-ownership rules in `Engineering Team/`. Each Engineer independently completes its own specialist responsibility; do not duplicate, merge, or transfer domain ownership.

Use the Governance Engine's fast-task procedure: check initialization validity and source fingerprints, refresh only changed or invalidated framework entries, and perform only the operational checks required for the current task. Do not rerun full bootstrap, full framework analysis, or adapter setup without a concrete trigger. Repeat full initialization when required by first use, material framework changes, invalid/corrupt state, a relevant host/provider change, an explicit full audit, or a genuine integrity/security concern.

### Authority and Non-Duplication

- `Engineering Team/` exclusively owns specialist role definitions, domain responsibilities, professional execution, collaboration, and engineering procedures.
- `Governance Engine/` exclusively owns AI Agent governance, initialization, persistent framework knowledge, adapters, runtime operations, supervision, monitoring, and operational verification.
- This file only establishes the entry point, mandatory reading sequence, and routing between those packages. Do not restate their detailed rules here.

## 7 Task Final Report

- **Owner / format:** AI Agent generates one complete report after each task, using only pure GFM headings and tables. Output nothing before or after it; no HTML, CSS, separate testing report, or extra commentary.
- **BEFORE / AFTER:** One feature title per row. BEFORE shows its existing title or `Missing`; AFTER shows its resulting title only. No descriptions or implementation details.
- **TESTING SUMMARY:** Keep exactly five columns: `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. Report actual testing methods performed (e.g. Unit, Integration, End-to-End, Regression) against actual user-facing features—not code, files, syntax, lint, or builds. One row per tested feature/type. Use verified outcomes/measurements with units, executed test counts, and PASS/FAIL only. Governance Engine provides verified records; QA Engineers retain test execution ownership. Never invent or infer results.
- **EXECUTION ENGINEER SUMMARY:** Two columns: `ENGINEER`, `ACTUAL CONTRIBUTION`. List only Engineers who contributed, using canonical titles and short descriptions of completed work.
- **EXECUTION SUMMARY:** Three columns: `EXECUTION`, `METRIC`, `STATUS`. Show applicable Debug, Release, RelWithDebInfo, and MinSizeRel Build, EXE Launch, and Runtime Verification results. Include only measured values with units (e.g. duration, CPU, RAM, GPU, FPS, end-to-end time, storage, stability). Mark unrun or unverified checks honestly; never estimate or fabricate.
- **PROBLEM AND SOLUTION:** Two columns: `PROBLEM`, `SOLUTION`. Include verified task-related issues and actual fixes or unresolved blockers; keep entries concise and in Roman Urdu.
- **SUGGESTION SUMMARY:** Two columns: `#`, `SUGGESTION`. Give seven concise, evidence-based suggestions. Option 8, `Apply Everything`, requires user approval.
- **Evidence rule:** Use project records for changes and contributions, QA Engineer evidence for product-feature test results, Governance Engine evidence for AI Agent/framework operational verification, and actual build/runtime evidence for execution metrics. Omit unavailable measurements; never add placeholders, unsupported claims, or text outside the report.

## 8 Project Health Report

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
