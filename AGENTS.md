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

## 4 Engineering Team

Follow the complete `Engineering Team/` framework in the project root for Engineer roles, responsibilities, domain ownership, collaboration, implementation procedures, and professional standards.

## 5 Governance Engine

Follow the complete `Governance Engine/` framework in the project root for governance rules, orchestration, coordination, supervision, runtime oversight, and verification responsibilities.

- **AUTONOMOUS FRAMEWORK IMPLEMENTATION:** Treat the `Engineering Team/` and `Governance Engine/` frameworks as operational requirements, not merely documentation. For every task that requires their functionality, independently inspect the existing implementation, identify all missing components and dependencies, and implement the complete required solution without waiting for the user to name individual files, folders, adapters, or integration steps.
- **ADAPTER & RUNTIME COMPLETENESS:** When integration with the application, AI Agent, tools, or external systems is required, determine and build the appropriate real adapters, interfaces, contracts, manifests, configuration, bootstrap/registration, runtime connections, dispatch/monitoring hooks, and error handling as applicable. Connect them to the actual runtime and verify the end-to-end flow. A document, protocol description, placeholder, sample manifest, or unconnected adapter does not count as completed integration.
- **AUTOMATIC GAP CLOSURE:** If a required framework component or designated folder is missing, create and implement it in the correct existing architectural location, following the framework's conventions. Reuse and extend existing components; do not create duplicate or parallel systems. Resolve routine technical decisions autonomously using the best-fit professional approach, and ask the user only when a genuine requirement, authorization, or consequential product decision cannot safely be inferred.
- **END-TO-END VERIFICATION:** Verify that every newly created or modified adapter and integration is registered, reachable, correctly configured, and functioning through the real execution path. Report anything that cannot be run or verified honestly; never claim operational integration based only on files or documentation.
- **ONE-TIME USER SETUP — MANDATORY:** The first `Follow AGENTS.md` runs complete framework readiness once: validate all three packages, bootstrap Governance, detect the host, configure/verify its supported adapter, complete the 35-role readiness wave, run validators, and save a versioned receipt. Do not modify product files during setup. Afterward, the user gives ordinary development prompts only; never ask them to run internal commands, activate Engineers, request tests, fix routine errors, or prepare reports.
- **READINESS REUSE:** On later tasks, reuse the receipt while framework, host, adapter, and capability fingerprints match. Do not repeat first-time bootstrap, adapter setup, or readiness probes. Revalidate only changed/invalidated layers. The separate task-specific 35-role assessment remains part of the normal task workflow.
- **AUTOMATIC TASK LIFECYCLE — MANDATORY:** On every subsequent user task, the active AI Agent MUST itself load and follow this file and both root framework packages, then automatically invoke the existing Governance Engine controller through its own supported terminal/Python/runtime tool. It must pass the current task context internally, complete the required serial 35-Engineer read-only assessment wave, select only relevant implementation Engineers, and coordinate implementation without waiting for another user instruction. The Agent—not the user—owns all internal commands, tool calls, adapter setup, dispatch, monitoring, QA, retesting, and reporting.
- **AUTOMATIC QUALITY OWNERSHIP — MANDATORY:** For every task, derive verification from the actual requirements and changed implementation. Domain Engineers perform their own basic checks; QA Testing Engineer performs relevant manual/UI/acceptance/E2E verification; QA Automation Engineer performs relevant automated/backend/regression checks. For runnable product changes, discover and verify all relevant supported build/launch targets, including Debug and Release where configured. Diagnose failures, assign fixes to the correct Engineer, and repeat affected tests until verified or a genuine blocker is reached. The user must never need to say "test it", "check the UI", "fix errors", or similar.
- **AUTOMATIC GOVERNANCE SUPERVISION:** Governance supervises the Agent and each required Engineer throughout execution, diagnoses connection/dispatch failures, checks alternate configured adapters safely, issues corrective directions only through real supported controls, and independently audits assignments and final evidence. Keep work open until required corrections and retests are verified. A script that is not invoked by the host is not autonomous integration. Monitoring is continuous only when a real host loop/event subscription is running; snapshots are not live monitoring.
- **NO USER-FACING SETUP OR FALSE AUTONOMY:** The Agent must execute all available setup and lifecycle steps itself using tools the host actually exposes. If a host cannot execute Python, launch its terminal, dispatch independent sessions, retrieve outputs, or control a required QA workflow, the Agent must implement a supported integration when feasible; otherwise report the exact capability as BLOCKED/NOT VERIFIED and continue every other task step it can safely complete. Never ask the user to compensate for missing routine orchestration with repeated prompts, and never claim a capability is operational without runtime evidence.

## 5A MANDATORY PRE-CODING EXECUTION ORDER AND CHANGE GATE

For every task, complete these separate framework responsibilities in the stated order. Product implementation must not begin until the applicable pre-coding gates are complete.

### Governance Engine

1. **Load and locate frameworks:** Read this `AGENTS.md` and the relevant contracts in both root frameworks. Confirm the existing framework locations; never create replacement or duplicate packages.
2. **Initialize or reuse Governance:** On first activation, bootstrap Governance, detect the host, verify a real adapter handshake, and complete first-time readiness. On later tasks, reuse the valid receipt and verify fingerprints; repeat only invalidated checks. A manifest or CLI presence is not a connection.
3. **Resolve runtime limits:** If an adapter/capability is missing or stale, inspect documented host interfaces and implement only a genuinely supported adapter inside `Governance Engine/Adapters/<provider-id>/`. Never invent APIs, duplicate controllers, fabricate sessions, or bypass a blocked gate.
4. **Governance oversight:** Track task progress, framework compliance, Engineer coordination, runtime/dispatch health, and blockers throughout execution. Do not claim live monitoring unless a real host loop/event subscription is running.

### Engineering Team

5. **Assess the task:** For each development task, complete the required real, serial, read-only assessment of all 35 canonical Engineers. Collect authentic session IDs and retrievable outputs, then select only relevant implementation owners. This task assessment is separate from the one-time readiness wave.
6. **Inspect the project before changing it:** Use the existing project inventory/profile and inspect the actual folder tree, relevant source files, build configuration, tests, naming conventions, and file ownership. Identify the exact existing file and designated destination for every proposed change. Refresh stale inventory before relying on it.
7. **Approve a minimal change plan:** Map each requested outcome to existing files and the accountable Engineer. Prefer editing/reusing existing files and folders. Create a new file or folder only when the requested feature or a verified technical requirement genuinely needs it, no suitable existing location exists, and the responsible Engineer records the reason and destination.
8. **Implement only the requested scope:** Do not create demo/prototype/mock HTML, CSS, JavaScript, or other product files merely to explore, test, satisfy a generic stack description, or demonstrate progress. Never create a second `JS`/`JavaScript` folder when one already exists. QA discovery is read-only; QA Testing Engineer tests the real existing product and does not implement product features. QA Automation Engineer may add only necessary automated test assets in the project's existing test structure after inspecting it; no duplicate test folders or dummy UI files.
9. **Domain self-checks:** Each Engineer performs the checks relevant to their own changes and records the actual results. Engineers must stay within their defined domain ownership and hand off work that belongs to another role.

### Governance Engine — Final Verification and Closure

10. **Verify and close:** Governance checks the evidence for relevant manual product QA, relevant automation/regression, Engineer self-checks, and required runtime launches. Assign verified defects to the appropriate Engineer and require fixes and retests. Report blocked capabilities honestly and render the final report in the Agent interface.

**Hard stop against premature file creation:** No product file/folder may be created or moved until Governance has completed the applicable runtime/framework gates and the Engineering Team has established the project architecture, ownership, necessity, and exact destination. Existing architecture always takes precedence over generic examples in these frameworks.

## 6 Task Final Report

- **TASK FINAL REPORT:** Har completed task ka report task ke size aur risk ke mutabiq banao. Chhoti change ke liye concise report; substantial task ke liye neeche diya gaya full template. Sirf verified activity aur evidence include karo.
- **OPENCODE REPORT RENDERER:** Active agent ka supported native Markdown/table renderer use karo. OpenCode ke liye GitHub-Flavored Markdown (GFM) use karo; raw HTML/markup output na karo.
- **CLINE REPORT RENDERER:** Cline must render every Task Final Report using this template as an ASCII table, not raw markup.
- **BEFORE / AFTER:** Show affected feature titles before and after the task; use `Missing` when a feature did not previously exist. Include only features actually added or changed.
- **ENGINEER SUMMARY:** Show contributing Engineers in a 3-column horizontal layout, filling left-to-right and continuing on the next row as needed. Each cell must show the exact Engineer title with a short verified contribution directly below.
- **TESTING SUMMARY:** Include only tests actually performed. `TESTING TYPE` shows the test method; `FEATURE TESTED` shows the short feature title; `MATRIX` shows measured test performance/results with units (e.g., ms, ping, latency, FPS) or a concise check result. Include the actual test count and `PASS` / `FAIL`.
- **EXECUTION SUMMARY:** In `EXECUTION`, list only actual Debug/Release EXE launches. In `MATRIX`, show measured runtime/performance metrics with units and status. After preparing the report, launch the configured Release EXE as the final runtime check and update the report with its observed result. If no Release target exists or launch is blocked, say so honestly.
- **PROBLEM AND SOLUTION:** Show each encountered task-execution problem beside its matching actual solution, numbered and aligned. Include only problems and fixes supported by execution evidence; clearly mark unresolved problems. If none occurred, state `No Problems Encountered`.
- **SUGGESTION SUMMARY:** Suggestions sirf tab do jab completed work se meaningful future improvements samne aayen. Har suggestion concise aur evidence-based ho; fixed count ya `Apply All` row zaroori nahi. User approval ke baghair implement na karo.

| TASK RESULT | [Passed]/[Total] TESTS PASS |

| **BEFORE** | **AFTER** |
| [Verified Existing Feature Titles / Missing] | [Verified Added / Updated Feature Titles] |

**ENGINEER SUMMARY**

| Engineer 1 | Engineer 2 | Engineer 3 |
|---|---|---|
| [Actual Engineer Title]<br>[Verified contribution] | [Actual Engineer Title]<br>[Verified contribution] | [Actual Engineer Title]<br>[Verified contribution] |

**TESTING SUMMARY**

| TESTING TYPE | TESTING FEATURE | MATRIX | TEST | STATUS |
|---|---|---|---|---|
| [Test Type] | [Feature Title] | [Measured result + unit] | [Test Count] | [PASS / FAIL] |

**EXECUTION SUMMARY**

| EXECUTION | MATRIX | STATUS |
|---|---|---|
| [Actual EXE Launch] | [Measured time / performance + unit] | [PASS / FAIL] |

**PROBLEM AND SOLUTION**

| PROBLEM | SOLUTION |
|---|---|
| [Actual problem / None] | [Verified solution / Unresolved] |

**SUGGESTION SUMMARY**

| FEATURE TITLE | SUGGESTION |
|---|---|
| [Only if evidence-based] | [Short improvement and benefit] |

## 7 Project Health Report

- On every task, Governance performs a lightweight, task-relevant health and self-improvement scan as part of its automatic lifecycle. Run the full project-wide 35-Engineer health audit only when the user requests it, on a configured scheduled audit, or when a serious cross-project failure/risk justifies it. Do not burden ordinary tasks with an unrelated full-project audit.

- **TABLE TEMPLATE SUPPORT & DIMENSIONS:** Apply Section 6's shared **TABLE TEMPLATE SUPPORT & DIMENSIONS** rule without creating a separate renderer or sizing policy. Keep this table at its fixed available report width with fixed column proportions; wrap cell content and increase row/table height vertically as needed. Preserve all columns, rows, findings, and evidence. The table is mandatory; never show raw markup/code or omit it.
- **Automatic Engineer Selection:** The user does not select or manually activate Engineers. Governance automatically assesses all 35 roles in the required serial read-only wave for each task, then selects only relevant implementation owners.
- **Full-Team Audit:** A separate project-wide audit runs only when the user explicitly requests it or an approved schedule/serious cross-project risk triggers it. It must not be confused with the normal per-task role-assessment wave.
- **Audit Scope:** Inspect existing and missing features, issues, bugs, risks, useless/redundant parts, and improvement opportunities. Check project code, requirements, architecture, dependencies, integrations, compatibility, quality, maintenance, and runtime behavior. Compare relevant findings with reliable, current external documentation or standards when useful.
- **Continuous Discovery:** Append each newly verified finding and keep IDs/counts current. Report the actual evidence-backed findings; do not impose a minimum or continue indefinitely. Set audit depth to scope, risk, available time, and resources, and stop when the agreed scope is adequately covered or a genuine limit is reached. Never fabricate or duplicate findings.
- **Finding Fields:** OBSERVED STATE contains the actual `FINDING TITLE` and short `ISSUE DESCRIPTION`. TARGET STATE contains the recommended `IMPROVEMENT TITLE` and short `IMPROVEMENT DESCRIPTION`. Write descriptions in simple Roman Urdu; keep titles concise and columns equal-width.
- **Status:** Show the current evidence-backed classification, such as `BUG`, `FIX REQUIRED`, `MISSING`, `IMPROVEMENT`, `USELESS`, or `RISK`; update it when verification changes. Do not mark a recommendation as implemented.
- **Evidence & Quality:** Verify each finding against project evidence; omit clean areas and merge duplicates. Clearly disclose uninspected or blocked scope.
- **Finding Selection & Apply:** Give every finding a unique sequential ID. Audit remains read-only; apply only IDs selected by the user, then verify each applied change.
- **Report:** Keep the full-width `Project Health Report` title above ID, OBSERVED STATE, TARGET STATE, and STATUS. Keep the table width and column proportions fixed; wrap long content and allow height to grow vertically. Do not resize columns dynamically to fit content.

| Project Health Report | OBSERVED STATE | TARGET STATE | STATUS |
|---|---|---|---|
| [ID] | **FINDING TITLE** — [Short issue description] | **IMPROVEMENT TITLE** — [Short improvement description] | [Evidence-backed status] |


