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

- Follow the complete Testing Engineering framework maintained in the project-root `Testing Engine/` directory. This root-level framework is the authoritative source for the Testing Engine's architecture, responsibilities, instructions, operating procedures, supervision, and verification requirements. Read and follow all applicable instructions before using or activating the Testing Engine.


## 6 Mandatory Framework Activation and Coordination

When the user says **"Follow AGENTS.md"**, or this reusable framework is first introduced into a project or the active coding-agent host changes, the AI Agent must activate and coordinate the three framework components before ordinary development.

- Read this file and load the applicable authoritative instructions from both project-root packages: `Engineers/` and `Testing Engine/`.
- Follow the ownership boundary strictly:
  - **Engineer responsibilities, specialist role definitions, domain decisions, engineering procedures, and Engineer capability/profile requirements** must be governed by `Engineers/`.
  - **Testing Engine architecture, bootstrap/preflight, host and adapter discovery, runtime connectivity, session monitoring, operational diagnosis/recovery, testing coordination, evidence, and readiness verification** must be governed by `Testing Engine/`.
  - The AI Agent coordinates both packages, assigns work to the correct owner, supplies the required project context, follows their instructions, and verifies that their responsibilities are fulfilled. It must not move one component's operational rules into the other component.
- Let the Testing Engine perform its documented first-use bootstrap and runtime-integration procedure. Let the Engineers framework define and govern the canonical 35 specialist roles. The AI Agent must not replace either procedure with an informal summary or claim that a documented capability is operational without evidence.
- For each task, select the relevant Engineers according to their framework, and use the Testing Engine for the supervision, verification, and operational duties defined by its own contract. Preserve QA Testing Engineer and QA Automation Engineer as specialist Engineer roles; the Testing Engine supervises their work but does not replace them.
- Follow the active host's real supported capabilities and permissions. If a required runtime capability is unavailable, unsupported, or permission-blocked, report the exact limitation honestly. Never fabricate dispatch, session activity, test results, or readiness.

**Ownership and non-duplication:** Each component's detailed instructions belong in its own package. Keep `AGENTS.md` as the central entry point and coordination contract only. Preserve the portable root package as exactly `AGENTS.md`, `Engineers/`, and `Testing Engine/`; do not add unrelated root-level files or folders.

## 7 Task Final Report

- **Owner and output:** After every completed task, the AI Agent alone generates one complete `Task Final Report`. The final response must contain only the report title, section headings, and Markdown tables below—no introduction, explanation, status paragraph, or text after the report. Use pure GitHub Flavored Markdown (GFM) tables only; do not use HTML, CSS, raw table markup, or unsupported styling. Do not generate a separate testing report.
- **BEFORE / AFTER:** Include only feature titles from the user's task scope, one feature per row. BEFORE shows the feature title if it existed before the task; otherwise write `Missing`. AFTER shows the feature title as it exists after the task. No descriptions, implementation details, file names, code checks, or version commentary in these cells.
- **TESTING SUMMARY:** Use exactly these five columns, in this order: `TESTING TYPE`, `TESTING FEATURE`, `MATRIX`, `TEST`, `STATUS`. This section is exclusively about actual product/user-facing feature behavior—not source-code, syntax, lint, static-analysis, compilation, or build checks. Testing Type is the full name of a testing method actually performed (for example Unit Testing, Integration Testing, End-to-End Testing, Regression Testing, Acceptance Testing, Performance Testing, Accessibility Testing, or Compatibility Testing). Testing Feature is the actual feature from the task scope that was tested (not a programming language, file, function, code fragment, or implementation activity). Create a separate row for each actually tested feature and testing type. MATRIX contains the actual feature result and relevant measured values with units where available; TEST is the number of test cases actually executed for that feature/type; STATUS is evidence-based PASS or FAIL. The Central Testing Engine supplies the verified testing records; QA Testing Engineer and QA Automation Engineer retain responsibility for their respective product-testing work. Include only executed tests; never infer coverage or invent types, feature results, measurements, counts, or statuses. Disclose missing evidence accurately and never turn unknown results into PASS.
- **EXECUTION ENGINEER SUMMARY:** Use a Markdown table with exactly two columns: `ENGINEER` and `ACTUAL CONTRIBUTION`. List only Engineers who actually contributed, using each exact canonical title from `ENGINEER.md` and one short English description of the work actually completed. Do not list merely selected, planned, or inactive Engineers.
- **EXECUTION SUMMARY:** Use exactly three columns: `EXECUTION`, `METRIC`, `STATUS`. Report each applicable configuration separately: `Debug`, `Release`, `RelWithDebInfo`, and `MinSizeRel`. Show actual Build, EXE Launch, and Runtime Verification outcomes in execution order. Include only measured, relevant values with units: build duration, launch/startup time, runtime, CPU, RAM, GPU, FPS, end-to-end flow/response time, storage usage or artifact size, and stability where available. Group runtime measurements compactly in the relevant configuration's runtime row. Use evidence-backed PASS, FAIL, NOT RUN, NOT VERIFIED, or BLOCKED as appropriate. Never imply a build, launch, or runtime check occurred when it did not. Omit unavailable and irrelevant metrics; never estimate or fabricate values.
- **PROBLEM AND SOLUTION:** Use a two-column Markdown table: `PROBLEM` and `SOLUTION`. Include only verified task-related problems and their actual fixes; include an unresolved blocker when relevant. Keep each entry concise and in Roman Urdu.
- **SUGGESTION SUMMARY:** Use a Markdown table with `#` and `SUGGESTION`. Provide seven concise, useful, evidence-based suggestions; do not invent or duplicate them. Add `8 — Apply Everything` only as an approval-gated option, and do not apply suggestions without the user's approval.
- **Evidence and formatting:** Obtain task changes and Engineer contributions from actual project/work records; obtain Testing Summary rows from the Testing Engine's verified handoff; obtain execution measurements from actual build, launch, and runtime evidence. Keep all values dynamic and evidence-based. Use no HTML table, custom background/color, merged cells, or placeholder rows. If a value or check is unavailable, state that honestly in the relevant table row or omit a non-applicable measurement. Do not append explanatory prose below the final report.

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
