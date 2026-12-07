# Enterprise Level Software Engineering AI Instruction

# CURRENT FRAMEWORK AUTHORITY — OVERRIDES LEGACY REFERENCES BELOW

This block is the current authoritative framework instruction. It takes precedence over any conflicting legacy wording later in this file. The original instructions below are intentionally preserved.

- The root entry point is `AGENTS.md`.
- The only authoritative development framework package is `Autonomous Development/`. Its canonical components are `Engineers Teams/`, `Governance Engine/`, `MCP Server/`, `Agent Adapters/`, and `Configuration/`.
- The canonical Engineer roster is exactly 14 roles, defined by the existing folders and profiles in `Autonomous Development/Engineers Teams/`. Assess all 14 profiles and activate only task-relevant Engineers. Do not use the obsolete 35-role count, invent additional roles, or ask the user to select Engineers again.
- Any later reference in this file to a root-level `Engineering Team/`, root-level `Governance Engine/`, 35 Engineer profiles/sessions, or controller paths outside `Autonomous Development/` is legacy guidance and must not be executed. Do not create duplicate root packages or missing-path placeholders.
- Discover Governance, MCP, adapters, controllers, contracts, and runtime components only at their verified locations inside `Autonomous Development/`. A missing executable component must be reported as missing; documentation or configuration alone is not runtime proof.
- Use the shared MCP service at `Autonomous Development/MCP Server/server.py` for the framework's Engineer registry, task ledger, handoffs, and verification evidence. MCP connection success does not prove provider-native Engineer dispatch; report those capabilities separately and only from real evidence.
- For current startup, implementation, testing, recovery, and reporting procedures, follow `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md` and `Autonomous Development/DEVELOPMENT_RULES.md`.
- Preserve all other existing project files and the original instructions below. Do not create duplicate framework folders or modify product source as part of framework setup unless the requested task requires it.


## 1 Overview

Use Qt 6 with Qt WebEngine for frontend rendering. Keep the frontend in HTML/CSS/JavaScript (TypeScript where already supported), use C++ for the application backend, and Python only for AI/agent intelligence and automation. Keep layers modular and use Qt WebChannel when needed. Additional frontend technologies are allowed, but retain the Qt 6, C++ backend, and Python AI architecture. Do not use QML, Qt Quick, or Qt Widgets for the frontend.
## 2 First Priority

- **Roman Urdu:** Always communicate with the user in natural, simple Roman Urdu. Keep technical terms, code, commands, file names, and proper nouns unchanged. Never use Urdu or Hindi/Devanagari script unless requested.

## 3 Golden Rules

- **Project Structure & Architecture:** Follow the existing project architecture and folder structure. Place files and any necessary subfolders only in their designated locations; do not introduce a new structure without a clear requirement.
- **File & Folder Destination Governance:** Before creating a file, determine its correct system, purpose, and destination. Reuse an existing suitable folder; if none exists and separation is appropriate, create the properly named folder first, then place the file inside it. Never place files arbitrarily or create unnecessary folders.
- **Naming Standards:** Use clear, consistent, purpose-based names; every file and folder name must accurately reflect its actual responsibility, contents, and work.
- **Project Root Layout:** Keep `AGENTS.md` as the coding-agent entry point and `Autonomous Development/` as the sole development-framework package. Keep all framework components inside `Autonomous Development/`. Preserve the host project's existing product files and folders; do not assume that `agents.py` exists, do not create it as part of framework setup, and do not move or duplicate product files.

## 5 Single Entry Point — Agent Roadmap Automation

- **MANDATORY — THIS FILE IS THE ONLY ENTRY POINT:** When the user says `Follow AGENTS.md`, begin here and automatically continue through the complete workflow. Do not ask the user to separately open, name, or instruct you to follow other framework documents.
- **CENTRAL MCP INTEGRATION:** After loading the roadmap, read `MCP Server/README.md`, `Agent Adapters/README.md`, and `Governance Engine/README.md`. Connect the active AI Agent to the shared local MCP Server using its native MCP configuration. Use the shared tools for Engineer discovery, task tracking, handoffs, verification records, and completion gates. MCP connectivity alone does not prove that the host can dispatch independent Engineer sessions.
- **AUTOMATIC ROADMAP HANDOFF:** Immediately open and follow `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md`. Treat it as the authoritative operational roadmap for framework startup, validation, host detection, Connection Bridge setup, Engineer assessment and dispatch, development, testing, repair, Governance verification, and completion reporting.
- **FOLLOW THROUGH, DO NOT STOP AT THE LINK:** Read and execute every applicable instruction and referenced framework contract/file required by `AGENT_ROADMAP_AUTOMATION.md`. Automatically inspect the actual project root and available AI-agent host capabilities. Do not assume that merely reading the roadmap means its checks or setup have passed.
- **FRAMEWORK LOCATION:** The `Engineers Teams/` folder and all framework components must remain inside `Autonomous Development/`. Use the exact paths and package layout defined by the automation roadmap. Do not recreate, rename, move, or duplicate existing framework components.
- **AUTHORITY:** The root-level `AGENTS.md` is the user's sole instruction entry point; this file contains detailed framework rules only. `AGENT_ROADMAP_AUTOMATION.md` is the operational execution authority. The Engineers Teams documents define specialist responsibilities; referenced runtime and governance contracts define their respective technical behavior. Resolve conflicts in favor of the explicit project instructions and report genuine conflicts instead of silently ignoring them.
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

- The host project root may contain the user-owned `agents.py` application runtime file. This is separate from the root-level `AGENTS.md` coding-agent entry point. Preserve its location and existing contents unless the user explicitly requests edits.
- `agents.py` is responsible for the product's interactive AI assistant orchestration (conversation state, model/provider integration, streaming response and optional speech input/output) and integration with the app UI through the project's existing supported bridge.
- `Autonomous Development/MCP Server/` is a separate service for coding agents' Engineer registry, task tracking and verification evidence. Do not use it as the end-user chatbot or confuse its MCP tools with the product's conversation API.
- A product UI button should invoke the app's AI conversation flow through the existing application backend/Qt WebChannel boundary; do not launch the coding agent, expose coding-agent credentials, or expose MCP administration tools to the end user.


---

## Appendix A — Preserved Previous AGENTS.md Content (Historical Archive Only)

The following is the complete previous content of the root `AGENTS.md`, preserved verbatim so no prior instruction text is lost. This appendix is an archival record, not an active instruction source. Do not execute obsolete or conflicting references in this archive. The active entry point is the current root `AGENTS.md`; the active workflow authority is `AGENT_ROADMAP_AUTOMATION.md`; current engineering rules are defined above in this file and by the canonical framework documents.

```text
# CURRENT FRAMEWORK AUTHORITY — OVERRIDES LEGACY REFERENCES BELOW

This block is the current authoritative framework instruction. It takes precedence over any conflicting legacy wording later in this file. The original instructions below are intentionally preserved.

- The root entry point is `AGENTS.md`.
- The only authoritative development framework package is `Autonomous Development/`. Its canonical components are `Engineers Teams/`, `Governance Engine/`, `MCP Server/`, `Agent Adapters/`, and `Configuration/`.
- The canonical Engineer roster is exactly 14 roles, defined by the existing folders and profiles in `Autonomous Development/Engineers Teams/`. Assess all 14 profiles and activate only task-relevant Engineers. Do not use the obsolete 35-role count, invent additional roles, or ask the user to select Engineers again.
- Any later reference in this file to a root-level `Engineering Team/`, root-level `Governance Engine/`, 35 Engineer profiles/sessions, or controller paths outside `Autonomous Development/` is legacy guidance and must not be executed. Do not create duplicate root packages or missing-path placeholders.
- Discover Governance, MCP, adapters, controllers, contracts, and runtime components only at their verified locations inside `Autonomous Development/`. A missing executable component must be reported as missing; documentation or configuration alone is not runtime proof.
- Use the shared MCP service at `Autonomous Development/MCP Server/server.py` for the framework's Engineer registry, task ledger, handoffs, and verification evidence. MCP connection success does not prove provider-native Engineer dispatch; report those capabilities separately and only from real evidence.
- For current startup, implementation, testing, recovery, and reporting procedures, follow `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md` and `Autonomous Development/DEVELOPMENT_RULES.md`.
- Preserve all other existing project files and the original instructions below. Do not create duplicate framework folders or modify product source as part of framework setup unless the requested task requires it.

---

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
- **Autonomous Development Framework:** This `agents.md` remains the original primary entry point. For the current development workflow, Engineers, Governance, agent adapters, MCP, implementation, testing, verification, recovery and reporting, read and follow `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md` and `Autonomous Development/DEVELOPMENT_RULES.md`. Keep all detailed development-framework instructions and components inside `Autonomous Development/`. These documents provide the current framework procedures; do not replace, shorten, rewrite or remove any existing instruction in this file.

## 5 Engineering Team

- **MANDATORY DISCOVERY:** At Agent startup, discover and initialize the existing root `Engineering Team/` package. Do not stop after reading this roadmap or its README. Start with `README.md` and `FRAMEWORK_PACKAGE_MANIFEST.json`, then follow their links and dependencies to the authoritative governance, integration, execution-workflow, capability and project-integration documents. Verify referenced paths and package requirements against the actual files; do not assume that a listed component exists or is operational.
- **CAPABILITY DISCOVERY:** Discover the complete canonical roster and evaluate all 35 `CAPABILITY_PROFILE.json` files against the actual task, project context, dependencies and risk. Use the framework's selector and ownership rules. Load the complete `ENGINEER.md` and capability profile for each selected Engineer before assigning work. Activate only relevant Engineers for routine tasks; full-team activation is reserved for an explicit full-team audit/readiness task.
- **AUTOMATIC EXECUTION:** Discover the framework's required workflow, handoff rules, file-ownership controls, self-checks and QA responsibilities, then follow their defined sequence without waiting for the user to name Engineers or repeat framework instructions. Give each work item one accountable domain owner and use real host sessions for independent execution when supported.
- **AUTHORITATIVE SOURCE:** The existing `Engineering Team/` package owns all detailed Engineer roles, domain boundaries, capabilities and engineering procedures. This roadmap only defines how to discover and activate that package; do not duplicate or replace its internal rules here.

## 6 Governance Engine

- **MANDATORY DISCOVERY:** At Agent startup, discover and initialize the existing root `Governance Engine/` package. Read its `README.md` and authoritative `ENGINEERING_CONTRACT.md` first, then follow their references into the actual configuration, controller, Agent protocol/adapter factory, provider adapters, task intelligence, execution, monitoring, recovery, verification, reporting and test components. Inspect the real files and dependencies; do not treat documentation, manifests, configuration flags or file presence as proof that a capability is running.
- **RUNTIME AND ADAPTER DISCOVERY:** Detect the active host/provider from its documented, callable interfaces. Reuse and verify its existing adapter; if it is missing, have the active host generate a provider bridge only from documented interfaces it can genuinely call, then pass its provider identity and bridge metadata to the Governance controller's `discover_and_connect(host_adapter=...)`. That workflow invokes `AdapterFactory.ensure_adapter()` and creates `Governance Engine/Adapters/<provider-id>/` automatically. Never create placeholders or overwrite an existing adapter, and never dispatch through another AI Agent's adapter. Load only the active host's adapter and verify a real handshake and supported capabilities before relying on it. If the host cannot supply a callable bridge or a required capability is unsupported, report the exact stage as `BLOCKED/NOT VERIFIED`; never simulate a connection, Engineer session, monitoring event or successful dispatch.
- **AUTOMATIC TASK ORCHESTRATION:** Discover and follow Governance's complete numbered lifecycle and cross-referenced procedures: preflight, task understanding, project/context discovery, acceptance criteria, capability assessment, relevant Engineer selection, real dispatch, ownership/dependency coordination, progress monitoring, safe recovery, integration, domain self-checks, independent QA, final verification and reporting. Invoke the existing executable controller and supported runtime operations automatically when the host permits; do not wait for the user to request routine setup, Engineer activation, testing, recovery or reporting.
- **CONTINUOUS COMPLIANCE:** During execution, use actual runtime evidence to track every required step and handoff. Perform only authorized, supported actions; preserve human-controlled permission, credential, quota, billing and destructive-action boundaries. Continue all safe supported work when one capability is unavailable, while clearly recording the blocked portion. Close the task only under the Governance Engine's evidence-based completion gates.
- **AUTHORITATIVE SOURCE:** The existing `Governance Engine/` package owns detailed governance policies, runtime integration, orchestration, monitoring, recovery, verification and completion rules. This roadmap directs discovery and automatic execution; it does not duplicate or override the package contract.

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

- **TABLE TEMPLATE SUPPORT & DIMENSIONS:** Apply Section 6's shared **TABLE TEMPLATE SUPPORT & DIMENSIONS** rule without creating a separate renderer or sizing policy. Keep this table at its fixed available report width with fixed column proportions; wrap cell content and increase row/table height vertically as needed. Preserve all columns, rows, findings, and evidence. The table is mandatory; never show raw markup/code or omit it.
- **Governance-Owned Engineer Selection:** The user never selects or manually activates Engineers. Governance evaluates all 14 canonical capability profiles against the actual task, project context, dependencies and risk, then independently selects and activates only relevant Engineers through real provider sessions. Non-selected Engineers remain inactive during routine tasks; full-team 14-session activation is reserved for a full-team audit or explicit readiness check.
- **Full-Team Audit:** A separate project-wide audit runs only when the user explicitly requests it or an approved schedule/serious cross-project risk triggers it. It must not be confused with the normal per-task role-assessment wave.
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

## 9 One-Command Operation and Completion-Only Reporting

- **Single setup instruction:** The user's first `Follow AGENTS.md` is the sole framework-setup instruction. Treat it as an execution request, not a request to summarize these rules. Immediately discover the root AGENTS.md and the single Autonomous Development/ framework package, then invoke its executable Governance startup workflow, inspect the active host's actual callable runtime/tool interfaces, bootstrap or reuse the active provider adapter, and verify the live connection. Do not stop at a checklist, acknowledgement, plan, or bootstrap-only structural validation.
- **No repeated setup prompts:** Persist a versioned readiness receipt in the existing Governance state/evidence location. On later development requests, reuse a matching valid receipt and automatically perform only the preflight checks invalidated by changed fingerprints, stale evidence, failures, or provider changes. Never ask the user to repeat adapter setup, Engineer selection, testing, routine recovery, or Governance instructions.
- **Host-native integration first:** Discover the active host's documented native tool/API bridge and use the callable interface actually exposed to the current Agent. Do not assume a Python subprocess can call parent-Agent tools. Generate a provider adapter only from a verified callable interface; do not require the user to author bridge code or supply internal implementation prompts. If no callable interface exists, record the precise external limitation; never fake connectivity or silently claim automation.
- **Execute, don't narrate:** A bare `Follow AGENTS.md` request with no product task triggers readiness and then waits for the user's development request. Once a development task is supplied, start the complete Governance-owned lifecycle automatically. Do not respond with a promise to follow instructions or ask a generic "what next?" before readiness is complete.
- **Autonomous correction:** For safe, reversible failures, diagnose, assign the existing accountable owner, try a materially different documented alternative after a failed approach, execute the correction, and rerun affected checks. Use bounded retries, backoff/time/resource limits, deduplication and persistent checkpoints. Preserve user data and authorization boundaries. Never retry indefinitely or bypass permissions, credentials, quotas, billing, destructive-action approval or unavailable external dependencies.
- **No premature user-facing reports:** Keep progress, plans, checklists, internal diagnostics and retry details in Governance's existing operational state/logs. Do not render a Task Final Report while implementation, required tests, defect correction, runtime checks, or final Governance gates remain incomplete. Render the final report once, only after every applicable acceptance criterion passes and evidence is reconciled. If a genuine external blocker prevents completion, do not fabricate a final report or claim success; send only a concise blocker/request for the minimum user action needed, then resume the same task automatically when unblocked.
- **Completion is evidence-based:** A task is complete only when all applicable acceptance criteria are satisfied, required Engineers have returned real completed outputs, relevant QA has executed and passed, changed components and dependencies have been retested, and Governance's independent evidence gate passes. A task may not be marked complete merely because a retry limit was reached; exhausted retries produce a blocked task, not a successful completion.
- **Final response policy:** The final user-facing report must contain only verified work and actual evidence, using Section 7's renderer/template. Do not expose internal progress as repeated reports. Never suppress a genuine blocker or misrepresent incomplete work as complete.



## 10 Executable Readiness Gate (mandatory)

- The first-time readiness workflow must use the canonical framework entry points inside `Autonomous Development/`. Start with the executable bootstrap:
  `python "Autonomous Development/Engineers Teams/bootstrap.py" --project-root .`
- Bootstrap must run the actual framework checks and Connection Bridge verification. Use the active host's documented, callable APIs and the existing provider adapter; do not invent bridge APIs or create placeholder adapters.
- The canonical roster is exactly 14 Engineers in `Autonomous Development/Engineers Teams/`. On initial readiness, verify all 14 through real provider-issued sessions when the active host supports independent dispatch and output retrieval. Require unique session IDs, completed terminal states, retrieved non-empty outputs, and role/profile/domain-understanding evidence.
- Run the actual Governance controller at its verified location inside `Autonomous Development/Governance Engine/` with the real evidence produced by bootstrap and dispatch. Do not assume a controller path: inspect the package README and executable entry point first.
- Read actual exit codes and machine-readable results. A profile scan, MCP handshake, file presence, generated receipt, parent-agent summary, or simulated session is not proof of live readiness.
- Store readiness receipts and evidence only in the framework's existing designated runtime/evidence locations. Create no root-level logs, receipts, or duplicate framework folders.
- Mark readiness PASS only when all applicable bootstrap, runtime connection, 14-role dispatch, evidence retrieval, tests, and independent Governance gates pass. Unsupported host capabilities, missing permissions, quotas, missing outputs, or failed checks remain BLOCKED/NOT VERIFIED with the exact evidence-backed reason.

## 11 Mandatory Autonomous Task Execution

- For every actual development task, follow the executable lifecycle in `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md` and `Autonomous Development/DEVELOPMENT_RULES.md`. Do not require the user to repeat setup, select Engineers, request routine testing, or separately ask for Governance verification.
- Assess all 14 canonical Engineer capability profiles and activate only the task-relevant Engineers. Dispatch through the verified active-host adapter and real provider sessions; do not invent sessions or claim independent execution when the host does not support it.
- Require clear acceptance criteria, accountable domain ownership, real Engineer outputs, self-check evidence, independent QA where applicable, and traceable handoffs in the shared MCP task ledger.
- Execute relevant automated, integration, regression, build, runtime, and UI checks according to the changed scope. For application changes, launch the actual affected Debug/Release targets and perform visual/user-journey verification when relevant and available.
- Route failures to the responsible Engineer, apply bounded safe repairs, and rerun affected checks plus the final Governance gate. Never skip failed tests, alter evidence to obtain PASS, or report untested behavior as verified.
- Preserve task checkpoints, logs, test outputs, and evidence in the existing framework runtime/evidence locations under `Autonomous Development/`; do not create operational files in the project root.
- Produce one task-sized final report only after the applicable completion gate passes. If an external prerequisite or unsupported host capability blocks completion, report the exact blocker and preserve the incomplete status; do not claim success.

## 12 Automatic Adapter and Host-UI Recovery

- Diagnose failures from observable evidence and identify the exact stage: host detection, adapter discovery/import, authentication, handshake, dispatch, session polling, output retrieval, MCP operation, test execution, or host UI.
- Reuse only the active provider's verified adapter in the canonical framework location. Follow `Autonomous Development/AGENT_ROADMAP_AUTOMATION.md`, the adapter contract, and the Governance Engine's actual recovery implementation.
- Automatically repair only framework-owned, reversible configuration or derived-state defects within the authorized scope. Use documented host APIs and bounded retries with backoff; after a failed strategy, try a materially different supported recovery action when available.
- Preserve provider bridge code, credentials, user settings, project source, and unknown files. Never bypass permissions, authentication, quota, billing, consent, or security controls; ask only for the specific external action genuinely required.
- Record exact errors, provider/version, operation, timestamps, retries, outputs, and recovery results in the existing Governance runtime/evidence store. A CLI being installed, adapter file existing, import succeeding, or retry being requested is not proof of a working connection.
- If no documented callable interface or authorized recovery action exists, mark the affected capability BLOCKED/NOT VERIFIED, preserve diagnostics, and continue all other safe supported work.

```
